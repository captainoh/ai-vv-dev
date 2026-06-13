#!/usr/bin/env bash
# ai_agent_skills 배포기 (macOS / Linux). manifest.yaml을 읽어 각 AI CLI 글로벌 경로로 멱등 배포.
# 설계: documents/unified_skill_git_project/typed_manifest_design.md (rev.2)
# Windows는 install.ps1(Junction) 사용. 본 스크립트는 symlink 사용.
#
# 의존: yq (https://github.com/mikefarah/yq) — YAML 파서.
# 사용:
#   bash install/install.sh --dry-run
#   bash install/install.sh
#   bash install/install.sh --validate
set -euo pipefail

REPO_ROOT="$(cd "$(dirname "$0")/.." && pwd)"
MANIFEST="$REPO_ROOT/manifest.yaml"
DRY_RUN=0; VALIDATE=0
for a in "$@"; do
  case "$a" in
    --dry-run)  DRY_RUN=1 ;;
    --validate) VALIDATE=1 ;;
    *) echo "unknown arg: $a"; exit 2 ;;
  esac
done

command -v yq >/dev/null || { echo "yq 필요. brew install yq / snap install yq"; exit 1; }

step() { printf '\033[32m[ai-skills]\033[0m %s\n' "$1"; }
plan() { printf '    - %s\n' "$1"; }
skip() { printf '    (skip) %s\n' "$1"; }

resolve_home() { echo "${1/#\~/$HOME}"; }

# 멱등 symlink
link_idem() {
  local link="$1" target="$2"
  [ -e "$target" ] || { plan "target 없음(스킵): $target"; return; }
  if [ -L "$link" ]; then skip "symlink 이미 존재: $link"; return; fi
  if [ -e "$link" ]; then
    plan "기존 실폴더 백업($link.bak-pre-aiskills) 후 symlink: $link -> $target"
    [ "$DRY_RUN" -eq 1 ] || mv "$link" "$link.bak-pre-aiskills"
  else
    plan "symlink 생성: $link -> $target"
  fi
  if [ "$DRY_RUN" -eq 0 ]; then mkdir -p "$(dirname "$link")"; ln -s "$target" "$link"; fi
}

# merge-block
merge_block() {
  local src="$1" dest="$2" begin="$3" end="$4" overlay="$5"
  [ -f "$src" ] || { plan "merge src 없음(스킵): $src"; return; }
  local block; block="$(cat "$src")"
  [ -n "$overlay" ] && [ -f "$overlay" ] && block="$block"$'\n\n'"$(cat "$overlay")"
  local wrapped="$begin"$'\n'"$block"$'\n'"$end"
  plan "merge-block: $dest"
  if [ "$DRY_RUN" -eq 0 ]; then
    mkdir -p "$(dirname "$dest")"; touch "$dest"
    if grep -qF "$begin" "$dest"; then
      awk -v b="$begin" -v e="$end" -v repl="$wrapped" '
        $0==b {print repl; skip=1; next} $0==e {skip=0; next} skip!=1 {print}
      ' "$dest" > "$dest.tmp" && mv "$dest.tmp" "$dest"
    else
      printf '\n%s\n' "$wrapped" >> "$dest"
    fi
  fi
}

if [ "$VALIDATE" -eq 1 ]; then
  step "검증: skills/*/SKILL.md frontmatter"
  while IFS= read -r f; do
    grep -qE '^name:[[:space:]]*\S' "$f"        || echo "name 누락: $f"
    grep -qE '^description:[[:space:]]*\S' "$f"  || echo "description 누락: $f"
  done < <(find "$REPO_ROOT/skills" -name SKILL.md 2>/dev/null)
  step "검증 완료"
  exit 0
fi

# 규칙 적용 (yq로 파싱)
n_rules="$(yq '.rules | length' "$MANIFEST")"
for i in $(seq 0 $((n_rules-1))); do
  id="$(yq ".rules[$i].id" "$MANIFEST")"
  mode="$(yq ".rules[$i].mode" "$MANIFEST")"
  src="$REPO_ROOT/$(yq ".rules[$i].src" "$MANIFEST")"
  step "rule '$id' (mode=$mode)"
  for cli in $(yq ".rules[$i].map | keys | .[]" "$MANIFEST"); do
    enabled="$(yq ".clis.$cli.enabled" "$MANIFEST")"
    [ "$enabled" = "true" ] || { skip "$cli 비활성"; continue; }
    [ "$cli" = "claude" ] && [ "$id" = "skills" ] && { skip "claude skills=plugin"; continue; }
    root="$(resolve_home "$(yq ".clis.$cli.root" "$MANIFEST")")"
    rel="$(yq ".rules[$i].map.$cli" "$MANIFEST")"
    dest="$root/$rel"
    case "$mode" in
      junction)    link_idem "$dest" "$src" ;;  # POSIX는 symlink
      merge-block)
        begin="$(yq ".rules[$i].markers.begin" "$MANIFEST")"
        end="$(yq ".rules[$i].markers.end" "$MANIFEST")"
        ov="$(yq ".rules[$i].overlay.$cli // \"\"" "$MANIFEST")"
        [ -n "$ov" ] && ov="$REPO_ROOT/$ov"
        merge_block "$src" "$dest" "$begin" "$end" "$ov" ;;
      transform)
        h="$REPO_ROOT/$(yq ".rules[$i].handler" "$MANIFEST")/handler.sh"
        if [ -x "$h" ]; then plan "transform: $h"; [ "$DRY_RUN" -eq 0 ] && "$h" "$src" "$dest";
        else plan "TODO transform 핸들러 미구현(스킵): $h"; fi ;;
      *) echo "알 수 없는 mode: $mode" ;;
    esac
  done
done
step "완료. Claude 스킬은 '/plugin install ai-agent-skills' 로 설치 (README 참조)."
