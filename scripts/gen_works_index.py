#!/usr/bin/env python
"""`Works/` issue «색인» 생성기 — 각 issue 의 walkthrough 에서 README.md 표를 만든다.

왜 생성기인가
  색인을 손으로 쓰면 issue 가 늘 때마다 빠뜨린다(작업 원칙 WP-21 · [체계 §5.5]<!--r486376480671-->).
  기계가 매번 다시 뽑으면 사본이 생기지 않아 낡을 몸이 없다.

왜 «이름순» 인가 ([체계 §4.8.9]<!--r837563644203-->)
  완료 이력(`Project_Task/completed_<구간>.md`)이 이미 **차수 순**으로 같은 issue 를 센다.
  🔴 그것과 겹치는 색인을 또 만드는 것이 아니다 — **축이 다르다.**
  차수 순은 *"언제 했나"* 에 답하고 이름순은 *"무엇에 관한 것인가"* 에 답한다.
  실측(2026-08-26): 완료 이력은 구간 파일 **11개**에 흩어져 있어 주제로 훑을 수 없었다.

제목을 어디서 읽나
  그 issue 의 `walkthrough.md` **H1** 이다. 머리글 표가 «아니다» —
  🔴 실측(2026-08-26 · 173건 전수): 머리글 표에 「교훈」 필드는 **0건**이고
     `templates.md` 예시의 첫 행(`무엇을 했나`)조차 **92건(53%)** 뿐이다.
     H1 은 **173/173** 이 갖는다. 있는 자리에서 뽑는다.

사용
  python scripts/gen_works_index.py --root <저장소 루트>
  python scripts/gen_works_index.py --root . --check   # 갱신이 필요한지만 본다(exit 1)
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path
import display_language as DL  # noqa: E402
import struct_words as SW  # noqa: E402
from gen_common import same_ignoring_updated, write_generated  # noqa: E402

DOCS = "documents"
WORKS = "Works"
INDEX = "README.md"
REPORT = "walkthrough.md"

# 표 위쪽(머리글 표·주의)은 사람이 쓴다. 생성기는 «표 본문» 만 갈아 끼운다.
#   🔴 표 머리는 그 루트의 문서 언어 낱말로 쓴다 — 구조 낱말표의 `column.works_index.*`
#      (DD-RM-91 «생성기가 쓰고 다시 찾는 표 머리»). 자를 때는 문서 언어 꼴과 한국어 꼴을 다 받는다 —
#      언어를 바꾼 project 에서 옛 표를 못 찾으면 새 표가 덧붙어 색인이 두 벌이 된다.
WORKS_COLUMNS = ("column.works_index.issue", "column.works_index.summary", "column.works_index.closed")


def table_head(lang: str | None = None) -> str:
    """그 언어의 표 머리 두 줄 — 언어를 안 주면 지금 묶인 문서 언어."""
    return "| " + " | ".join(SW.written(n, lang) for n in WORKS_COLUMNS) + " |\n|---|---|---|\n"


TABLE_HEAD = table_head(SW.BASE_LANGUAGE)   # 한국어 꼴 — 옛 색인 · 시험이 쓴다

H1 = re.compile(r"^#\s+(.+?)\s*$", re.M)
FM_TAG = re.compile(r"^tag: (t\d{12,})$", re.M)
FM_UPDATED = re.compile(r"^updated: (\d{4}-\d\d-\d\d)$", re.M)

# 제목이 링크의 «표시 글자» 가 되므로 Tag 를 그대로 두면 «링크 안의 Tag» 가 된다
#   ([체계 §5.3.1]<!--r813540782699--> · v8.111 이 금지한 모양). 보이는 별명만 남기고 열쇠를 뗀다.
TAG_IN_TITLE = re.compile(r"\[([^\[\]\n]+)\](?:\([^)\n]*\))?<!--[tr]\d{12,}-->")

# 「보고」 껍질 — 뜻을 담지 않으므로 벗긴다. 안 벗기면 색인이 「보고」로 정렬된다.
#   🔴 꼴이 «둘» 이다 (2026-08-26 · 173건 전수: 앞 123 · 뒤 47 · 그 밖 3).
#      「보고서」는 옛 표기라 `서?` 로 함께 받는다.
SHELL_HEAD = re.compile(r"^\s*(?:완료|결과|최종)?\s*보고서?\s*[—–-]\s*")
SHELL_TAIL = re.compile(r"\s*[—–-]\s*(?:완료|결과|최종)?\s*보고서?\s*$")


def plain_title(title: str) -> str:
    """제목에서 Tag 표기를 «별명만» 남기고 편다 ([체계 §5.3.1]<!--r813540782699-->)."""
    return TAG_IN_TITLE.sub(r"\1", title)


def strip_shell(title: str) -> str:
    """「보고」 껍질을 벗긴다 — 벗겨서 «빈 제목» 이 되면 원본을 돌려준다.

    🔴 빈 제목 방지가 이 함수의 핵심이다. 실측에서는 0건이었으나,
       규칙이 아니라 «지금 자료» 가 0 이었을 뿐이라 방어를 둔다.
    """
    for pat in (SHELL_HEAD, SHELL_TAIL):
        if pat.search(title):
            out = pat.sub("", title).strip()
            return out or title
    return title


def _key_of(path: Path, fm: str) -> str:
    """그 walkthrough 의 «파일 닻» — 없으면 빈 문자열 ([체계 §5.3.1]<!--r813540782699--> · v8.128).

    🔴 생성기가 «규격에 맞는» 링크를 내야 한다. 열쇠 없이 내면 아무도 못 붙인다 —
       색인은 생성물이라 `gen_tags --convert-links` 가 건너뛰고, 손으로 붙이면
       다음 생성에 지워진다.
    """
    m = FM_TAG.search(fm)
    return f"<!--r{m.group(1)[1:]}-->" if m else ""


def parse(path: Path) -> tuple[str, str, str] | None:
    """`(제목, 마감일, 열쇠)` — H1 이 없으면 None."""
    text = path.read_text(encoding="utf-8")
    fm = text[: text.find("\n---\n", 3) + 1] if text.startswith("---\n") else ""
    body = text[len(fm):] if fm else text
    m = H1.search(body)
    if not m:
        return None
    d = FM_UPDATED.search(fm)
    return strip_shell(plain_title(m.group(1))), (d.group(1) if d else "—"), _key_of(path, fm)


def find_targets(root: Path) -> list[Path]:
    """색인을 만들 `Works/` 폴더 — `README.md` 가 **이미 있는** 곳만.

    🔴 씨앗을 요구하는 것이 이 함수의 핵심이다([체계 §4.8.9]<!--r837563644203-->).
       색인이 없는 폴더에 색인을 «만들어 주지» 않는다 — `gen_changelog_index` 와 같은 규약이고
       근거도 같다. 내용 없는 폴더를 기계가 세우면 [체계 §2.1]<!--r675127520621--> 「빈 폴더 금지」를 흉내 낸다.
    """
    base = root / DOCS / WORKS
    return [base] if base.is_dir() and (base / INDEX).is_file() else []


def split_head(cur: str) -> str:
    """표 머리 «앞» 의 사람 몫 — 문서 언어 꼴 · 한국어 꼴 중 먼저 나오는 머리에서 자른다. 없으면 통째."""
    heads = dict.fromkeys((table_head(), TABLE_HEAD))
    at = min((cur.find(h) for h in heads if h in cur), default=-1)
    return cur[:at] if at >= 0 else cur


def build(works: Path) -> tuple[str, list[str]]:
    """`(표 본문, 결손 issue 목록)`.

    🔴 결손을 색인에 «빈 행» 으로 넣지 않는다 — 넣으면 결손이 색인에 흡수되어
       `검사 D2`(작업 문서 3종)의 몫을 가로챈다. 건너뛰고 «알린다».
    """
    rows, missing = [], []
    for d in sorted(p for p in works.iterdir() if p.is_dir()):
        rep = d / REPORT
        if not rep.is_file():
            missing.append(d.name)
            continue
        got = parse(rep)
        if not got:
            missing.append(DL.t("gen_works.no_h1", file=d.name))
            continue
        title, done, key = got
        rows.append(f"| `{d.name}` | [{title}]({d.name}/{REPORT}){key} | {done} |\n")
    return table_head() + "".join(rows), missing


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


def main() -> int:
    DL.bind_from_argv()  # 도움말도 표시 언어로 — 만들기 «전» 에 묶는다(DD-RM-88)
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default=".")
    ap.add_argument("--check", action="store_true", help=DL.t("gen_works.help.check"))
    a = ap.parse_args()
    root = Path(a.root).resolve()
    DL.bind(root)

    targets = [t for r in _doc_roots(root) for t in find_targets(r)]
    if not targets:
        print(DL.t("gen_works.no_target", path=f"{DOCS}/{WORKS}/{INDEX}"),
              file=sys.stderr)
        return 0

    works = targets[0]
    SW.bind_root(works.parent.parent)      # 그 문서 루트의 문서 언어로 표 머리를 쓴다
    idx = works / INDEX
    # 🔴 «바이트로» 읽고 «바이트로» 비교한다 — read_text 는 CRLF 를 LF 로 바꿔 읽으므로
    #    디스크가 CRLF 여도 "이미 최신" 으로 판정되어 영영 안 쓰인다(2026-08-08 실사고).
    raw = idx.read_bytes()
    cur = raw.decode("utf-8").replace("\r\n", "\n")
    head = split_head(cur)
    table, missing = build(works)
    new = head + table

    for name in missing:
        print(DL.t("gen_works.skip_report", report=REPORT, file=name), file=sys.stderr)

    rel = idx.relative_to(root).as_posix()
    count = table.count(chr(10)) - 2
    if same_ignoring_updated(cur, new) and raw == cur.encode("utf-8"):
        print(DL.t("gen_works.up_to_date", count=count))
        return 0
    if a.check:
        print(DL.t("gen_works.stale", path=rel))
        print(DL.t("gen_common.rerun_without_check"))
        return 1
    # 🔴 write_bytes 다 — write_text 는 Windows 에서 LF 를 CRLF 로 바꾼다.
    write_generated(idx, new)
    print(DL.t("gen_works.updated", path=rel, count=count))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
