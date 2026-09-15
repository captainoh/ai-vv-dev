#!/usr/bin/env bash
# ai_agent_skills 배포기 (macOS / Linux). manifest.yaml을 읽어 각 AI CLI 글로벌 경로로 멱등 배포.
# 설계: documents/SDD/010_SDD_deploy.md (rev.2)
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
    # 인식 규칙은 PowerShell 판(install/lib/merge_block.ps1)과 같다 — 설계 DD-TM-05.
    #   마커는 «줄 전체» 만 — 앞뒤 공백·탭·CR 허용 · 줄바꿈은 마커에 넣지 않는다.
    #   🔴 줄을 다시 찍지 않고 «바이트 위치» 로 잘라 붙인다 — awk 로 다시 찍으면
    #      CRLF 가 LF 로 바뀌거나 끝 줄바꿈이 없던 파일에 줄바꿈이 붙는다(2026-09-15 재현).
    #   🔴 끝 마커가 없으면 고치지 않는다 — 종전에는 시작 마커 뒤 사용자 내용을 끝까지 지웠다.
    local span; span="$(LC_ALL=C awk -v BINMODE=3 -v b="$begin" -v e="$end" '
      function trim(s) { sub(/^[ \t]+/, "", s); sub(/[ \t\r]+$/, "", s); return s }
      BEGIN { pos = 0 }   # 🔴 첫 줄이 시작 마커면 start 가 빈 문자열이 되어 자를 자리를 잃는다
      {
        t = trim($0)
        if (!inb && !done && t == b) { start = pos; inb = 1 }
        else if (inb && t == e) { stop = pos + length($0); inb = 0; done = 1 }
        pos += length($0) + 1
      }
      END { if (done) print "pair " start " " stop; else if (inb) print "broken"; else print "none" }
    ' "$dest")"
    case "$span" in
      pair\ *)
        set -- $span
        { head -c "$2" "$dest"; printf '%s' "$wrapped"; tail -c +"$(( $3 + 1 ))" "$dest"; } > "$dest.tmp" \
          && mv "$dest.tmp" "$dest" ;;
      broken)
        echo "    (!) merge-block 건너뜀 — 시작 마커는 있는데 끝 마커가 없다(파일을 고치지 않는다): $dest" >&2 ;;
      *)
        printf '\n%s\n' "$wrapped" >> "$dest" ;;
    esac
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
