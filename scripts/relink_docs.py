#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""문서 경로 일괄 갱신기 (마이그레이션 전용 · 공용).

규칙: ai_agent_skills/documents/documentation_system/050_format.md ([체계 §5.10]<!--r591963742349-->)
      ai_agent_skills/documents/documentation_system/110_adoption.md ([체계 §11.2]<!--r978976547801--> · [체계 §11.4]<!--r963246034778-->)
절차: ai_agent_skills/documents/Guide/doc_migration.md

무엇을 하나 — 문서를 옮긴 뒤 **저장소 전체의 참조를 갱신**한다.

  옛 경로는 `documents/` 기준으로 유일하므로, 참조 문자열에서
  `../`·`./`·`documents/`·`<저장소명>/documents/` 접두를 벗겨 낸 나머지를 대응표에서 찾는다.
  찾으면 **참조하는 파일의 위치에서 상대경로를 다시 계산**해 갈아 끼운다.

🔴 왜 손으로 하지 않나 — 참조하는 파일도 함께 옮겨졌으므로
   같은 대상을 가리키는 상대경로가 **파일마다 다르다**.

🔴 «가리키는 것» 과 «이야기하는 것» 을 가른다
   대부분의 문서는 경로를 가리킨다 → 고쳐야 한다.
   마이그레이션 계획서의 대응표는 경로를 **이야기한다** → 고치면 주제가 사라진다.
   → `--exclude` 로 반드시 빼라. 빠뜨리면 표의 왼쪽 열이 오른쪽 열과 같아진다
     (2026-07-30 md_to_video 실측 피해 31곳).

🔴 «파일 기준» 과 «루트 기준» 을 가른다
   markdown 링크·코드 주석      → 파일 기준 (`../documents/x.md`)
   설정 파일 · frontmatter `source:` → **저장소 루트 기준** (`documents/x.md`)
   기계가 읽는 경로를 파일 기준으로 계산하면 가드 테스트가 깨진다(실측 11건).

대응표 파일 (`--map`) — YAML 또는 JSON

  # 값은 «저장소 루트» 기준. 저장소 밖은 ../ 로 시작한다.
  files:
    task.md: documents/Project_Task.md
    decisions/0001-audio-as-master-clock.md: documents/Decisions/0001_audio_as_master_clock.md
    documents/session_handoff/session_handoff.md: ../Works/x/work_plan.md
  dirs:                       # 끝에 / 가 붙은 폴더 참조
    decisions: documents/Decisions
    plans/gui_frontend_strategy: documents/Implementation/GUI/studio_frontend
  tokens:                     # 옛 최상위 폴더 이름 — 경로 탐지 정규식에 쓴다
    [plans, architecture_design, decisions, analysis, handoff, install, testing]
  bare:                       # 파일명만 적힌 링크 (옛 형제 문서) — 파일별로 다르다
    documents/Implementation/GUI/studio_frontend/implementation_plan.md:
      conti_editor_design.md: documents/Implementation/GUI/conti_editor/implementation_plan.md

쓰는 법
  python relink_docs.py --repo <저장소> --map <대응표>              # DRY-RUN
  python relink_docs.py --repo <저장소> --map <대응표> --apply
  python relink_docs.py --repo <저장소> --map <대응표> \
         --exclude doc_system_migration --apply
"""
import argparse
import json
import pathlib
import posixpath
import re
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import display_language as DL  # noqa: E402

# 기계가 읽는 자리 — 여기의 경로는 «저장소 루트 기준» 이다
MACHINE_SUFFIX = {".yaml", ".yml", ".json", ".toml"}
SKIP_DIR_DEFAULT = {"wiki", ".git", "cache", "output", "node_modules", "__pycache__"}
SCAN_GLOB = ("*.md", "*.py", "*.yaml", "*.yml", "*.ps1", "*.psd1", "*.json", "*.txt")


def load_map(p):
    txt = pathlib.Path(p).read_text(encoding="utf-8")
    if p.suffix.lower() == ".json":
        return json.loads(txt)
    try:
        import yaml
    except ImportError:
        print(DL.t("relink.need_pyyaml"))
        raise SystemExit(2)
    return yaml.safe_load(txt)


def strip_prefix(s, repo_name):
    """`../`·`./`·`documents/`·`<저장소명>/documents/` 접두를 벗긴다."""
    t = s
    if repo_name and t.startswith(f"{repo_name}/"):
        t = t[len(repo_name) + 1:]
    while t.startswith("../") or t.startswith("./"):
        t = t[3:] if t.startswith("../") else t[2:]
    if t.startswith("documents/"):
        t = t[len("documents/"):]
    return t


def build_regex(tokens):
    """옛 최상위 폴더 이름으로 «경로처럼 생긴 것» 탐지 정규식을 만든다.

    🔴 `(?<![\\w.\\-/])` 가 필수다 — 없으면 `session_handoff.md` 안의
       `handoff.md` 가 잡혀 파일명 중간을 갈아 끼운다(실측 4건).
    """
    tok = "|".join(re.escape(t) for t in tokens)
    return re.compile(
        r"(?<![\w.\-/])"
        r"((?:\.{1,2}/)*(?:[\w.\-]+/)?(?:documents/)?"
        rf"(?:{tok})(?:/[\w.\-]+)*\.md"
        rf"|(?:\.{{1,2}}/)*(?:documents/)?(?:{tok})(?:/[\w.\-]+)*/)"
    )


class Relinker:
    def __init__(self, repo, mapping, exclude, skip_dirs, map_path=None):
        self.repo = repo
        self.repo_name = repo.name
        # 🔴 대응표 자신은 절대 건드리지 않는다 — 옛 경로를 «이야기하는» 데이터다.
        #    빠뜨리면 표의 왼쪽 열(옛 경로)이 오른쪽 열로 덮여 대응표가 무의미해진다.
        self.map_file = None
        if map_path is not None:
            try:
                self.map_file = pathlib.Path(map_path).resolve()
            except OSError:
                self.map_file = None
        self.files = mapping.get("files", {}) or {}
        self.dirs = mapping.get("dirs", {}) or {}
        self.bare = mapping.get("bare", {}) or {}
        self.re_path = build_regex(mapping.get("tokens") or list(self.dirs.keys()))
        self.exclude = set(exclude or [])
        self.skip = set(skip_dirs)
        self.unresolved = {}

    def target(self, old_ref):
        """옛 참조 → (저장소 루트 기준 대상, 폴더인가). 대응표에 없으면 (None, _)."""
        key = strip_prefix(old_ref, self.repo_name)
        is_dir = key.endswith("/")
        lookup = key.rstrip("/")
        if not is_dir and lookup in self.files:
            return self.files[lookup], False
        if lookup in self.dirs:
            return self.dirs[lookup], True
        return None, is_dir

    def rewrite(self, text, rel, root_based):
        """한 파일의 본문을 갈아 끼운다. root_based 면 루트 기준 경로를 쓴다."""
        from_dir = posixpath.dirname(rel)
        n = 0

        def repl(m):
            nonlocal n
            old = m.group(1)
            tgt, is_dir = self.target(old)
            if tgt is None:
                k = strip_prefix(old, self.repo_name)
                self.unresolved[k] = self.unresolved.get(k, 0) + 1
                return old
            new = tgt if root_based else posixpath.relpath(tgt, from_dir or ".")
            if is_dir and not new.endswith("/"):
                new += "/"
            if new == old:
                return old
            n += 1
            return new

        return self.re_path.sub(repl, text), n

    def rewrite_bare(self, text, rel):
        """파일명만 적힌 형제 링크 — 파일별 규칙이라 대응표가 파일 단위다."""
        rules = self.bare.get(rel)
        if not rules:
            return text, 0
        from_dir = posixpath.dirname(rel)
        n = 0
        for old, tgt in rules.items():
            new = posixpath.relpath(tgt, from_dir or ".")
            # 🔴 링크·백틱 안만 바꾼다 — 산문의 같은 문자열은 건드리지 않는다
            for a, b in ((f"]({old})", f"]({new})"), (f"`{old}`", f"`{new}`")):
                n += text.count(a)
                text = text.replace(a, b)
        return text, n

    def rewrite_source_block(self, text, rel):
        """frontmatter `source:` — 🔴 루트 기준이다. 파일 기준으로 두면 신선도 검사가 깨진다."""
        lines = text.split("\n")
        if not lines or lines[0].strip() != "---":
            return text, 0
        end = next((i for i in range(1, len(lines)) if lines[i].strip() == "---"), None)
        if end is None:
            return text, 0
        from_dir = posixpath.dirname(rel)
        insrc, n = False, 0
        for i in range(1, end):
            if re.match(r"^source:", lines[i]):
                insrc = True
                continue
            if insrc and re.match(r"^[a-z_]+:", lines[i]):
                insrc = False
            if not insrc:
                continue
            m = re.match(r"^(\s*-\s+)(.*)$", lines[i])
            if not m:
                continue
            val = m.group(2).strip()
            val = re.sub(r"^-\s+", "", val)              # `- ` 누출 방지
            if val.startswith("../") or val.startswith("./"):
                val = posixpath.normpath(posixpath.join(from_dir, val))
                n += 1
            lines[i] = m.group(1) + val
        return "\n".join(lines), n

    def run(self, apply):
        total = 0
        for p in sorted({q for g in SCAN_GLOB for q in self.repo.rglob(g)}):
            parts = set(p.relative_to(self.repo).parts)
            if parts & self.skip or parts & self.exclude:
                continue
            if self.map_file is not None and p.resolve() == self.map_file:
                continue
            try:
                t = p.read_text(encoding="utf-8")
            except (UnicodeDecodeError, OSError):
                continue
            rel = p.relative_to(self.repo).as_posix()
            root_based = p.suffix.lower() in MACHINE_SUFFIX
            t2, n = self.rewrite(t, rel, root_based)
            t2, n2 = self.rewrite_bare(t2, rel)
            t3, n3 = (self.rewrite_source_block(t2, rel)
                      if p.suffix.lower() == ".md" else (t2, 0))
            tot = n + n2 + n3
            if tot:
                total += tot
                mark = DL.t("relink.root_based") if root_based else ""
                print(DL.t("relink.file_count", file=rel, count=tot, mark=mark))
                if apply:
                    # 🔴 write_bytes 다 — write_text 가 LF 를 CRLF 로 바꾼다(Windows).
                    #    경위: documents/Works/crlf_write_fix/walkthrough.md
                    p.write_bytes(t3.encode("utf-8"))
        return total


def main():
    DL.bind_from_argv(flags=("--repo",))  # 도움말도 표시 언어로 — 만들기 «전» 에 묶는다(DD-RM-88)
    ap = argparse.ArgumentParser(
        description=DL.t("relink.help.description"))
    ap.add_argument("--repo", required=True, help=DL.t("relink.help.repo"))
    ap.add_argument("--map", required=True, type=pathlib.Path,
                    help=DL.t("relink.help.map"))
    ap.add_argument("--apply", action="store_true", help=DL.t("relink.help.apply"))
    ap.add_argument("--exclude", nargs="*", default=[],
                    help=DL.t("relink.help.exclude"))
    ap.add_argument("--skip-dirs", nargs="*", default=sorted(SKIP_DIR_DEFAULT),
                    help=DL.t("relink.help.skip_dirs", dirs=' '.join(sorted(SKIP_DIR_DEFAULT))))
    a = ap.parse_args()

    repo = pathlib.Path(a.repo).resolve()
    DL.bind(repo)
    if not repo.is_dir():
        print(DL.t("relink.not_dir", repo=repo))
        return 2
    mapping = load_map(a.map)

    if not a.exclude:
        print(DL.t("relink.no_exclude"))

    r = Relinker(repo, mapping, a.exclude, a.skip_dirs, map_path=a.map)
    total = r.run(a.apply)
    print(DL.t("relink.total_applied" if a.apply else "relink.total_dry", total=total))

    if r.unresolved:
        print(DL.t("relink.unresolved_title"))
        for k, v in sorted(r.unresolved.items(), key=lambda x: -x[1]):
            print(f"    {v:>4}  {k}")
        print(DL.t("relink.unresolved_hint"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
