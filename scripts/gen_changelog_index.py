#!/usr/bin/env python
"""체계 변경이력 «색인» 생성기 — Changelog/ 의 로그 파일에서 CHANGELOG.md 표를 만든다.

왜 생성기인가
  색인을 손으로 쓰면 로그 파일의 제목·대상을 고칠 때마다 두 곳이 갈라진다(작업 원칙 WP-21).
  기계가 매번 다시 뽑으면 사본이 생기지 않아 낡을 몸이 없다.

로그 파일에서 읽는 것 (형식은 [체계 §5.1]<!--r682374265893--> 머리글 표 규약을 따른다)
  H1        `# <날짜> · <판> — <제목>`   (판은 없을 수 있다: `# <날짜> · <제목>`)
  머리글 표 `| **대상** | <절 목록> |`

대상을 어떻게 찾나 (2026-08-08 일반화 · Project_Task 예정 16(a))
  기본은 «자동 발견» 이다 — `<root>/documents/**/Changelog/` 중
  **형제에 `CHANGELOG.md` 가 있는** 폴더만 받는다.
  🔴 색인이 없는 폴더에 색인을 «만들어 주지» 않는다 — 그 폴더는 이 구조가 아니다
     ([체계 §2.1]<!--r675127520621--> 「빈 폴더 금지」와 같은 방향).
  하나만 처리하려면 `--doc <문서 폴더>` 를 준다.

  왜 자동 발견이 기본인가 — `check_all.py` 가 `--root . --check` 로 부른다.
  인자를 안 바꾸고도 «대상이 늘면 함께 검사» 되어야 한다.

사용
  python scripts/gen_changelog_index.py --root <저장소 루트>
  python scripts/gen_changelog_index.py --root . --check   # 갱신이 필요한지만 본다(exit 1)
  python scripts/gen_changelog_index.py --root . --doc documents/documentation_system
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path
import display_language as DL  # noqa: E402
from gen_common import same_ignoring_updated, write_generated  # noqa: E402
from doc_scope import iter_docs  # noqa: E402


# 제목이 링크의 «표시 글자» 가 되므로 Tag 를 그대로 두면 «링크 안의 Tag» 가 된다
#   ([체계 §5.3.1]<!--r813540782699--> · v8.111 이 금지한 모양). 보이는 별명만 남기고 열쇠를 뗀다.
#   🔴 별명을 통째로 지우지 않는다 — 제목의 «내용» 이라 지우면 문장이 무너진다.
TAG_IN_TITLE = re.compile(r"\[([^\[\]\n]+)\](?:\([^)\n]*\))?<!--[tr]\d{12,}-->")


def plain_title(title: str) -> str:
    """제목에서 Tag 표기를 «별명만» 남기고 편다 ([체계 §5.3.1]<!--r813540782699-->)."""
    return TAG_IN_TITLE.sub(r"\1", title)


FM_TAG = re.compile(r"^tag: (t\d{12,})$", re.M)


def _key_of(path: Path) -> str:
    """그 로그 파일의 «파일 닻» — 없으면 빈 문자열 ([체계 §5.3.1]<!--r813540782699--> · v8.128).

    🔴 생성기가 «규격에 맞는» 링크를 내야 한다. 열쇠 없이 내면 **아무도 못 붙인다** —
       색인은 생성물이라 `gen_tags --convert-links` 가 건너뛰고, 손으로 붙이면
       다음 생성에 지워진다. 실측: 그래서 168행이 열쇠 없이 남아 있었다(2026-08-24).
    🔴 목적지에 닻이 «없으면» 안 붙인다 — `검사 D15` 도 같은 사실로 판정하므로
       둘이 저절로 맞는다. 그 자리는 규격상 「바닥」이라 검사도 조용하다.
    """
    raw = path.read_text(encoding="utf-8")
    if not raw.startswith("---\n"):
        return ""
    end = raw.find("\n---\n", 3)
    m = FM_TAG.search(raw[:end + 1]) if end > 0 else None
    return f"<!--r{m.group(1)[1:]}-->" if m else ""

DOCS = "documents"
LOG_DIR = "Changelog"
INDEX = "CHANGELOG.md"

# 표 위쪽(머리글·주의)은 사람이 쓴다. 생성기는 «표 본문» 만 갈아 끼운다.
TABLE_HEAD = "| 날짜 | 판 | 제목 | 대상 |\n|---|---|---|---|\n"

H1 = re.compile(r"^#\s+(20\d\d-\d\d-\d\d)\s*·\s*(?:([^\s—]+)\s*—\s*)?(.+?)\s*$", re.M)
TARGET = re.compile(r"^\|\s*\*\*대상\*\*\s*\|\s*(.+?)\s*\|\s*$", re.M)


def parse(path: Path) -> tuple[str, str, str, str] | None:
    text = path.read_text(encoding="utf-8")
    m = H1.search(text)
    if not m:
        return None
    date, ver, title = m.group(1), (m.group(2) or ""), m.group(3)
    t = TARGET.search(text)
    return date, ver, title, (t.group(1) if t else "—")


def find_targets(root: Path, only: str | None = None) -> list[Path]:
    """색인을 만들 «문서 폴더» 들 — `Changelog/` 와 `CHANGELOG.md` 를 «둘 다» 가진 곳.

    🔴 둘 다를 요구하는 것이 이 함수의 핵심이다.
       `Changelog/` 만 있으면 아직 이 구조가 아니고, 색인만 있으면 로그가 없다.
       한쪽만 보고 만들어 주면 «빈 색인» 이 생겨 [체계 §2.1]<!--r675127520621--> 을 흉내 내게 된다.

    `only` 를 주면 그 폴더 하나만 본다 — 조건은 같다.
    """
    base = root / DOCS
    if not base.is_dir():
        return []
    cands = [root / only] if only else sorted(     # 비밀 등급 폴더는 훑지 않는다(DD-RM-61)
        d.parent for d in iter_docs(base, LOG_DIR) if d.is_dir())
    return [d for d in cands if (d / LOG_DIR).is_dir() and (d / INDEX).is_file()]


def build(root: Path, doc: Path) -> str:
    rows: list[tuple[str, str, str, str, str, str]] = []
    for f in sorted((doc / LOG_DIR).glob("change_log_*.md")):
        got = parse(f)
        if not got:
            print(DL.t("gen_changelog.skip_bad_head", file=f.name), file=sys.stderr)
            continue
        date, ver, title, target = got
        rows.append((date, ver, title, target, f.name, _key_of(f)))
    # 날짜 내림차순 · 같은 날은 «판 번호» 내림차순.
    #   🔴 문자열로 비교하면 v7.9 > v7.11 이 된다 — 숫자 조각으로 갈라 비교한다.
    def vkey(ver: str) -> tuple:
        nums = [int(x) for x in re.findall(r"\d+", ver)]
        return (1 if ver.startswith("v") else 0, nums)

    rows.sort(key=lambda r: (r[0], vkey(r[1]), r[4]), reverse=True)
    out = [TABLE_HEAD]
    for date, ver, title, target, name, key in rows:
        v = f"`{ver}`" if ver else "—"
        out.append(f"| {date} | {v} | "
                   f"[{plain_title(title)}](Changelog/{name}){key} | {target} |\n")
    return "".join(out)


# 🔴 «루트마다» 돈다 (Q-125 · 2026-08-27) — 흡수한 하위 저장소의 `documents/` 도 본다.
#    판정을 **베끼지 않는다** — `check_docs.doc_roots_or_self` 가 정본이다.
#    사본을 두면 도구마다 «다른 루트 집합» 을 보게 된다.
def _doc_roots(root: Path) -> list[Path]:
    try:
        sys.path.insert(0, str(Path(__file__).resolve().parent))
        from check_docs import doc_roots_or_self
        return doc_roots_or_self(root, DOCS)
    except Exception:
        return [root]


def discover(root: Path) -> list[Path]:
    """자동 발견 — 모든 문서 루트에서 색인 폴더를 모은다.

    🔴 `check_all` 4단계가 «건너뛸지» 를 이것으로 가른다 (`Q-250` · [SDD_DS §3.11]<!--r190707131827-->).
       그쪽이 고정 경로로 건너뛰던 때는 따르는 저장소의 색인이 어긋나도 «해당 없음» 이었다 —
       같은 판정을 두 벌 두지 않으려고 여기 한 곳에 둔다.
    """
    return [t for r in _doc_roots(root) for t in find_targets(r, None)]


def main() -> int:
    DL.bind_from_argv()  # 도움말도 표시 언어로 — 만들기 «전» 에 묶는다(DD-RM-88)
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default=".")
    ap.add_argument("--check", action="store_true", help=DL.t("gen_changelog.help.check"))
    ap.add_argument("--doc", default=None,
                    help=DL.t("gen_changelog.help.doc"))
    a = ap.parse_args()
    root = Path(a.root).resolve()
    DL.bind(root)

    targets = discover(root) if a.doc is None else find_targets(root, a.doc)
    if not targets:
        where = a.doc or f"{DOCS}/**/{LOG_DIR}"
        print(DL.t("gen_changelog.no_target", where=where, log_dir=LOG_DIR, index=INDEX),
              file=sys.stderr)
        return 2

    stale, wrote = [], []
    for doc in targets:
        idx = doc / INDEX
        # 🔴 «바이트로» 읽고 «바이트로» 비교한다 (2026-08-08).
        #    read_text 는 CRLF 를 LF 로 바꿔 읽으므로, 디스크가 CRLF 여도
        #    "이미 최신" 으로 판정되어 write_bytes 가 영영 호출되지 않는다 —
        #    실측: 전환 직후 색인이 CRLF 95줄 · LF 0 인 채로 왕복 4단계를 통과했다.
        #    파싱은 LF 로 정규화해서 한다(TABLE_HEAD 가 \n 을 갖는다).
        raw = idx.read_bytes()
        cur = raw.decode("utf-8").replace("\r\n", "\n")
        head = cur.split(TABLE_HEAD)[0] if TABLE_HEAD in cur else cur
        new = head + build(root, doc)
        if same_ignoring_updated(cur, new) and raw == cur.encode("utf-8"):
            continue
        rel = idx.relative_to(root).as_posix()
        if a.check:
            stale.append(rel)
            continue
        # 🔴 write_bytes 다 — write_text 는 Windows 에서 LF 를 CRLF 로 바꾼다.
        #    2026-08-08 실측: 이 생성기가 만든 색인이 CRLF 95줄 · LF 0 이었다.
        #    같은 원인의 사고가 두 번 있었다(Project_Task 예정 15).
        write_generated(idx, new)
        wrote.append(rel)

    if stale:
        for rel in stale:
            print(DL.t("gen_changelog.stale", path=rel))
        print(DL.t("gen_common.rerun_without_check"))
        return 1
    if wrote:
        for rel in wrote:
            print(DL.t("gen_changelog.updated", path=rel))
        return 0
    print(DL.t("gen_changelog.up_to_date", count=len(targets)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
