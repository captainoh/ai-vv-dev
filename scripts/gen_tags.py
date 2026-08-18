#!/usr/bin/env python
"""Tag 사전 `Tag.md` 생성기 — 문서에 심은 «닻» 을 훑어 별명·번호 사전을 만든다 (체계 §4.3.2).

왜 생성기인가
  사전을 손으로 쓰면 닻을 옮기거나 별명을 고칠 때마다 두 곳이 갈라진다(작업 원칙 [21]).
  기계가 매번 다시 뽑으면 사본이 생기지 않아 낡을 몸이 없다.
  🔴 «정본» 은 문서에 심은 닻이다 — 이 파일은 그것을 비출 뿐이다.

왜 사전이 필요한가
  번호는 읽는 화면에서 «안 보인다». 참조를 «쓰려는» 사람은 번호를 알 길이 없으므로
  여기서 찾는다. 읽을 때는 검색이면 되고, 쓸 때 이 파일이 창구다.

문서에서 읽는 것
  닻   `[별명]<!--tNNNNNNNNNNNN-->`   접두 t · 12자리 이상 · 하이픈 없음
  참조 `[별명]<!--rNNNNNNNNNNNN-->`   접두 r · 같은 번호
  🔴 코드 펜스 안은 «예시» 라 세지 않는다 — 체계 문서가 자기 규격을 예시로 적는다.

사용
  python scripts/gen_tags.py --root <저장소 루트>
  python scripts/gen_tags.py --root . --check     # 갱신이 필요한지만 본다(exit 1)
  python scripts/gen_tags.py --root . --rename    # Tag.md 의 별명을 전 문서에 반영
"""
from __future__ import annotations

import argparse
import posixpath
import re
import sys
from pathlib import Path

DOCS = "documents"
INDEX = "Tag.md"
NL = chr(10)

# 닻과 참조. 별명은 «같은 줄» 바로 앞 대괄호에 있다.
TAG = re.compile(r"\[([^\]\n]{1,30})\]<!--([tr])(\d{12,})-->")
HEADING = re.compile(r"^#{1,6}\s+(.*?)\s*$")
# 절 제목에 붙은 닻 표기 — 사전의 「절」 칸에서는 뗀다
TAG_IN_TITLE = re.compile(r"\s*\[[^\]]{1,30}\]<!--[tr]\d{12,}-->")

HEADER = """---
type: tag_index
updated: {date}
status: reviewed
---

# Tag — 절 이름 사전

| 항목 | 내용 |
|------|------|
| **진입점** | [문서 지도]({readme}) |
| **성격** | **생성물** — `gen_tags.py` 가 만든다. 손으로 고치지 않는다(체계 §4.5) |

> **규격은 [체계 §4.3.2]({spec}) 가 갖는다.**
> 여기는 «어디에 무엇이 있나» 만 비춘다.
>
> **읽을 때는 검색이면 된다** — 접두 `t` + 번호로 원문 하나, `r` + 번호로 참조 전부.
> 이 사전은 참조를 **쓸 때** 번호를 찾는 창구다.
>
> **「절」 칸이 무엇을 가리키는지 말한다** — 파일만으로는 그 안 어디인지 모른다.
> **「참조」 는 그 번호를 가리키는 곳의 수**다. `0` 이면 아직 아무도 안 쓴다.

---
"""


def _live_text(text: str) -> str:
    """코드 펜스 안을 비운다 — 길이는 유지해 줄 번호가 어긋나지 않게 한다."""
    out, fence = [], False
    for line in text.split("\n"):
        if line.lstrip().startswith("```"):
            fence = not fence
            out.append("")
            continue
        out.append("" if fence else line)
    return "\n".join(out)


def _section_of(lines: list[str], i: int) -> str:
    """그 줄이 속한 «가장 가까운 위쪽 제목»."""
    for k in range(i, -1, -1):
        m = HEADING.match(lines[k])
        if m:
            return m.group(1)
    return "—"


def scan(root: Path) -> tuple[list[dict], list[dict]]:
    """닻과 참조를 모은다. 반환은 (닻, 참조)."""
    base = root / DOCS
    anchors: list[dict] = []
    refs: list[dict] = []
    for path in sorted(base.rglob("*.md")):
        if path.name == INDEX:
            continue
        raw = path.read_bytes().decode("utf-8").replace("\r\n", "\n")
        lines = _live_text(raw).split("\n")
        for i, line in enumerate(lines):
            for m in TAG.finditer(line):
                item = {
                    "alias": m.group(1), "num": m.group(3),
                    "file": path.relative_to(base).as_posix(),
                    "section": _section_of(lines, i),
                }
                (anchors if m.group(2) == "t" else refs).append(item)
    return anchors, refs


def build(anchors: list[dict], refs: list[dict], date: str, here: str = "") -> str:
    from collections import Counter
    cnt = Counter(r["num"] for r in refs)
    rows = ["| 별명 | 번호 | 파일 | 절 | 참조 |", "|---|---|---|---|--:|"]
    for a in sorted(anchors, key=lambda x: (x["alias"], x["num"])):
        # 🔴 절 제목에서 «별명 표기» 를 뗀다 — 닻이 그 제목에 붙어 있어 그대로 두면 겹쳐 보인다.
        sec = TAG_IN_TITLE.sub("", a["section"]).strip() or "—"
        # 🔴 파일 열«만» 그 사전 자리 기준이다 — 나머지 열은 모든 사전이 같다(SR-53).
        #    posixpath 를 쓴다: os.path 는 Windows 에서 `\` 를 섞는다.
        rel = posixpath.relpath(a["file"], here) if here else a["file"]
        rows.append(f"| {a['alias']} | `{a['num']}` | "
                    f"[{rel}]({rel}) | {sec} | {cnt.get(a['num'], 0)} |")
    body = "\n".join(rows) if anchors else "**아직 심은 Tag 가 없다.**"
    # 🔴 머리글의 링크도 «그 사전 자리» 기준이다 — 표만 고치면
    #    검사 E3 가 중첩 사전에서 그 자리를 잡는다(2026-08-18 실측).
    def fix(q: str) -> str:
        return posixpath.relpath(q, here) if here else q

    head = HEADER.format(date=date, readme=fix("README.md"),
                         spec=fix("documentation_system/04_format.md"))
    return head + NL + body + NL


def find_dicts(base: Path) -> list[Path]:
    """사전이 놓인 자리를 «발견» 한다 (체계 §4.3.2 · `SR-53`).

    🔴 목록을 선언하지 않는다 — 사람이 `documents/` 아래 **임의의 자리**에 두면
       그 자리가 대상이 된다. 선언이 아니라 **발견**이 규격이다.
    🔴 정본(`documents/Tag.md`)은 없으면 만든다 — 그것이 없는 저장소는
       사전을 어디서도 못 찾는다.
    """
    found = sorted(base.rglob(INDEX))
    top = base / INDEX
    if top not in found:
        found.insert(0, top)
    return found


def rename(root: Path, anchors: list[dict]) -> list[str]:
    """`Tag.md` 의 별명을 정본으로 삼아 참조 쪽 별명을 맞춘다."""
    want = {a["num"]: a["alias"] for a in anchors}
    changed: list[str] = []
    for path in sorted((root / DOCS).rglob("*.md")):
        if path.name == INDEX:
            continue
        raw = path.read_bytes()
        text = raw.decode("utf-8").replace("\r\n", "\n")

        def fix(m: re.Match) -> str:
            new = want.get(m.group(3))
            if not new or new == m.group(1):
                return m.group(0)
            return f"[{new}]<!--{m.group(2)}{m.group(3)}-->"

        out = TAG.sub(fix, text)
        if out.encode("utf-8") != raw:
            path.write_bytes(out.encode("utf-8"))
            changed.append(path.relative_to(root).as_posix())
    return changed


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default=".")
    ap.add_argument("--check", action="store_true", help="갱신 필요 여부만 본다")
    ap.add_argument("--rename", action="store_true",
                    help="Tag.md 의 별명을 전 문서에 반영한다")
    ap.add_argument("--date", default=None, help="머리 frontmatter 의 updated")
    a = ap.parse_args()
    root = Path(a.root).resolve()
    base = root / DOCS
    if not base.is_dir():
        print(f"[gen_tags] 문서 루트가 없다: {base}", file=sys.stderr)
        return 0

    anchors, refs = scan(root)

    if a.rename:
        changed = rename(root, anchors)
        for rel in changed:
            print(f"[gen_tags] 별명 반영: {rel}")
        if not changed:
            print("[gen_tags] 별명이 이미 맞다")
        anchors, refs = scan(root)

    dicts = find_dicts(base)
    # 🔴 Tag 를 아직 안 쓰는 저장소에 사전을 «만들어 주지» 않는다.
    #    닻이 0 이고 사전 파일도 없으면 «정상» 이다 — 없는 것을 만들라고 매번 울면
    #    체계 §6 이 경고한 «경보만 쌓이고 아무도 안 본다» 가 그대로 일어난다.
    if not anchors and not any(d.exists() for d in dicts):
        print("[gen_tags] Tag 를 쓰지 않는 저장소다 — 사전을 만들지 않는다")
        return 0

    stale, wrote = [], []
    for idx in dicts:
        prev = idx.read_bytes() if idx.exists() else b""
        # 🔴 날짜를 새로 찍지 않는다 — 내용이 같은데 updated 만 바뀌면 매번 «갱신» 이 된다.
        keep = re.search(r"^updated: (\S+)", prev.decode("utf-8"), re.M) if prev else None
        date = a.date or (keep.group(1) if keep else "2026-08-18")
        here = idx.parent.relative_to(base).as_posix()
        new = build(anchors, refs, date, here).encode("utf-8")
        if new == prev:
            continue
        rel = idx.relative_to(root).as_posix()
        if a.check:
            stale.append(rel)
            continue
        idx.parent.mkdir(parents=True, exist_ok=True)
        # 🔴 write_bytes 다 — write_text 는 Windows 에서 LF 를 CRLF 로 바꾼다.
        idx.write_bytes(new)
        wrote.append(rel)

    if stale:
        for rel in stale:
            print(f"[gen_tags] 사전이 실물과 어긋난다: {rel}")
        print("  --check 없이 다시 실행할 것")
        return 1
    if wrote:
        for rel in wrote:
            print(f"[gen_tags] 사전 갱신: {rel}")
        print(f"  닻 {len(anchors)} · 참조 {len(refs)} · 사전 {len(dicts)}")
    else:
        print(f"[gen_tags] 이미 최신 (닻 {len(anchors)} · 참조 {len(refs)} · 사전 {len(dicts)})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
