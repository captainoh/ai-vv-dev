#!/usr/bin/env python
"""사슬 집계 생성기 — `documents/Traceability.md` 의 «표 본문» 만 갈아 끼운다.

설계: [SDD_RM §10]<!--r199281884634--> · [체계 §5.2.0]<!--r227778700382-->(`traceability` · v8.152)

왜 생성기인가
  정본은 이미 기계가 읽는 자리에 있다 — `implements`·`verifies`·이행표.
  손으로 적으면 사본이 되어 반드시 갈라진다(체계 §5.3 · 작업 원칙 WP-21).

무엇을 «안» 하나
  🔴 계산을 새로 짜지 «않는다» — `check_docs` 의 것을 그대로 부른다.
     따로 짜면 `검사 D25` 와 답이 갈릴 때 «둘 중 어느 쪽이 옳은지» 문서가 답하지 못한다.

  🔴 씨앗을 건드리지 «않는다» — 표 머리 두 줄을 찾아 «그 아래 표 행만» 바꾼다.
     머리글 표·판단·변경이력은 사람의 것이다.

사용
  python scripts/gen_traceability.py --root .
  python scripts/gen_traceability.py --root . --check   # 어긋나는지만 본다(exit 1)
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import check_docs as C  # noqa: E402
import display_language as DL  # noqa: E402
import struct_words as SW  # noqa: E402 — 표 머리 · 칸 값은 문서 언어로(DD-RM-91 · Q-590)
from gen_common import same_ignoring_updated, write_generated  # noqa: E402

SHEET = "Traceability.md"
SEP_STAGE = "|---|---:|---:|---:|\n"
SEP_BROKEN = "|---|---|\n"


def head_stage(lang: str | None = None) -> str:
    """단별 현황 표 머리 두 줄 — 언어를 안 주면 지금 묶인 문서 언어."""
    return SW.table_head("traceability_stages", lang) + "\n" + SEP_STAGE


def head_broken(lang: str | None = None) -> str:
    """끊긴 자리 표 머리 두 줄."""
    return SW.table_head("traceability_breaks", lang) + "\n" + SEP_BROKEN


#: 한국어 꼴 — 옛 표 · 시험 · `gen_tags.PARTIAL` 이 쓴다(`gen_works_index.TABLE_HEAD` 와 같은 꼴).
#:    🔴 표 머리는 생성기가 다시 찾는 표지다 — 찾을 때는 문서 언어 꼴과 이 꼴을 다 받는다(`_heads`).
HEAD_STAGE = head_stage(SW.BASE_LANGUAGE)
HEAD_BROKEN = head_broken(SW.BASE_LANGUAGE)


def _heads(head: str) -> list[str]:
    """찾을 때 받는 표 머리 — 한국어 꼴 `head` 의 문서 언어 꼴 먼저, 그다음 고를 수 있는 모든 언어 꼴.

    🔴 모든 언어를 받는다 — `gen_tags` 는 한 루트의 언어로 묶인 채 다른 루트의 사슬 집계를 읽는다(`PARTIAL`).
    """
    make = head_stage if head == HEAD_STAGE else head_broken if head == HEAD_BROKEN else None
    if make is None:
        return [head]
    return list(dict.fromkeys([make(), head, *(make(lg) for lg in SW.available())]))

#: 사슬의 «단» — 위에서 아래로. 🔴 한 행이 한 단이라 `MRS` 는 «행 하나» 로 얹힌다.
#:    체계 §4.1 이 `MRS-nnnn` · `documents/MRS/MRS.md` · 갱신으로 규격화해 두었다.
#:    도구형에는 `MRS/` 가 없으므로 «없는 것이 정상» 이다 ([체계 §2.1]<!--r675127520621-->).
STAGES = ("MRS", "OCD", "SyRS", "SDD", "Impl", "Test")

#: 🔴 «아래가 있는» 단만 끊김을 잰다. 마지막 단은 받을 아래가 없으므로
#:    0 으로 적으면 «다 이어졌다» 로, 전부로 적으면 «다 끊겼다» 로 거짓이 된다.
#:    간선이 모델에 «없는» 단도 같다 — 「끊김」이 아니라 「안 잰다」다.
HAS_BELOW = frozenset({"MRS", "OCD", "SyRS", "SDD", "Impl"})


def _load(root: Path, rel: str):
    p = root / rel
    return C.load(p, root) if p.is_file() else None


def collect(root: Path, docs: Path) -> dict:
    """단별 «항목» 과 «아래가 받은 것». 없는 단은 키를 두지 않는다."""
    items: dict[str, list] = {}
    taken: dict[str, set] = {}

    # 🔴 파일 «이름» 을 박지 않는다 (2026-09-06) — 진입점은 선언이 정한다.
    #    박아 두면 개명이 이 단을 «조용히» 지운다.
    mrs = C.entry_dirs(root, docs).get(docs / "MRS")
    if mrs is not None:                       # 🔴 없으면 그 단을 «아예 안 낸다»
        # 🔴 정의는 «소제목» 이다(체계 §4.1 · v8.208) — 표 첫 칸에서 거두어 실물이 0 으로 집계됐다(Q-310)
        items["MRS"] = C._market_reqs(root, docs)

    scen = C._scenarios(root, docs)
    if scen:
        items["OCD"] = list(dict.fromkeys(scen))

    syrs = C.syrs_entry(root, docs)          # 나눈 SyRS 도 찾는다([DD-RM-58]<!--r631566135488-->)
    if syrs is not None:
        items["SyRS"] = list(dict.fromkeys(C._live_reqs(root, docs)))
        # 🔴 선언은 `Traceability.md` §4 가 갖는다 — 없으면 옛 자리(병행 수용)
        taken["OCD"] = C.upper_of(syrs, ("OC-",), root, docs.name)

    # 🔴 `MRS` 를 받는 아래는 «운용» 이다 — 4.0 선언이 갖는다([체계 §4.4.2]<!--r399211200371--> · Q-310).
    #    종전에는 `SyRS` 표에서 찾아, `OCD` 가 사이에 든 뒤의 사슬을 못 읽었다.
    #    «운용이 없다» 고 적은 행(아래가 빈 것)은 받은 것이 아니다 — 끊김으로 남긴다.
    ocd = C.ocd_entry(root, docs)            # 나눈 OCD 도 찾는다([DD-RM-87]<!--r448901216770-->)
    if "MRS" in items and ocd is not None:
        taken["MRS"] = {m for m, ocs in C.decl_mapping(ocd, root, docs.name).items() if ocs}
    elif "MRS" in items and syrs is not None:
        taken["MRS"] = C._upper_ids(syrs, ("MRS-",))   # `OCD` 가 없는 제품형 — 실물 0 이라 종전 자리

    # 🔴 «살아 있는» 것만 센다 — 철회는 사슬이 이어질 필요가 없다.
    #    `검사 D25` 가 침묵시키는 자리와 같은 규칙이다(Q-152 · 2026-08-28).
    live_dd = C.live_design_ids(root, docs)
    if live_dd:
        items["SDD"] = sorted(live_dd)
    covered: set = set()
    for f in (docs / "SDD").rglob("*.md") if (docs / "SDD").is_dir() else []:
        d = C.load(f, root)
        if (d.frontmatter.get("type") or "").strip() == "sdd":
            covered |= set(C.mapping_of(d, root, docs.name))
    taken["SyRS"] = covered | C._boundary_reqs(root, docs)

    feats, dd_taken = [], set()
    for f in (docs / "Implementation").rglob("feature_plan.md"):
        d = C.load(f, root)
        feats.append(f.parent.relative_to(docs).as_posix())
        dd_taken |= {x for x in C.fm_list(d, "implements") if str(x).startswith("DD-")}
    if feats:
        items["Impl"] = sorted(feats)
    taken["SDD"] = dd_taken

    test = _load(root, "documents/Integration_Test/Integration_Test.md")
    if test is not None:
        items["Test"] = sorted(C._upper_ids(test, ("IT-",)))
        # 🔴 `implements` 다 — 시험 문서의 그 값이 «어느 Feature 를 도는가» 이고,
        #    `verifies` 는 «어느 요구를 검증하나»(`검사 D13` 의 축)라 방향이 다르다.
        taken["Impl"] = {str(x) for x in C.fm_list(test, "implements")}

    return {"items": items, "taken": taken}


def tables(data: dict) -> tuple[str, str]:
    items, taken = data["items"], data["taken"]
    rows, broken = [], []
    for s in STAGES:
        if s not in items:                    # 없는 단 — 빈칸을 두지 «않는다»
            continue
        if s not in HAS_BELOW or s not in taken:
            rows.append(f"| {s} | {len(items[s])} | — | — |\n")
            continue
        got = taken[s]
        cut = [x for x in items[s] if x not in got]
        rows.append(f"| {s} | {len(items[s])} | {len(items[s]) - len(cut)} | {len(cut)} |\n")
        for x in cut:
            broken.append(f"| `{x}` | {s} — {SW.written('value.traceability.not_taken')} |\n")
    if not broken:
        broken.append(f"| — | {SW.written('value.traceability.no_breaks')} |\n")
    return head_stage() + "".join(rows), head_broken() + "".join(broken)


def _span(cur: str, head: str) -> tuple[int, int] | None:
    """표 머리 두 줄과 «그 아래 이어지는 표 행» 의 글자 범위 — 이 생성기가 쓰는 자리다.

    🔴 `splice()` 와 `generated_lines()` 가 «이 하나» 를 쓴다 — 경계를 두 곳에 적으면 갈린다.
    🔴 `head` 는 한국어 꼴로 받고 문서 언어 꼴 · 한국어 꼴 중 먼저 나오는 것을 찾는다 —
       언어를 바꾼 project 에서 옛 표를 못 찾으면 생성이 멈춘다(Q-590).
    """
    found = [(cur.index(h), h) for h in _heads(head) if h in cur]
    if not found:
        return None
    a, hit = min(found)
    b = a + len(hit)
    while b < len(cur):
        nl = cur.find("\n", b)
        line = cur[b:nl if nl >= 0 else len(cur)]
        if not line.startswith("|"):
            break
        b = (nl + 1) if nl >= 0 else len(cur)
    return a, b


def splice(cur: str, head: str, table: str) -> str:
    """표 머리 두 줄을 찾아 «그 아래 이어지는 표 행» 만 갈아 끼운다."""
    span = _span(cur, head)
    if span is None:
        raise SystemExit(DL.t("gen_trace.no_head", head=head))
    a, b = span
    return cur[:a] + table + cur[b:]


def generated_lines(text: str) -> set[int]:
    """생성 구간의 줄 번호(0부터) — Tag 도구가 이 줄은 읽지도 쓰지도 않는다([SDD_tag_tool §3.6]<!--r808002707771-->).

    🔴 나머지는 사람이 쓴다 — `Traceability §4` 의 이행 선언 링크가 거기 있다(`Q-315`).
    🔴 표 머리를 못 찾으면 빈 집합이다 — 막는 것은 `splice()` 의 몫이다.
    """
    out: set[int] = set()
    for head in (HEAD_STAGE, HEAD_BROKEN):
        span = _span(text, head)
        if span is None:
            continue
        a, b = span
        last = text.count("\n", 0, b)
        if b == len(text) and not text.endswith("\n"):
            last += 1                    # 표가 파일 끝에서 개행 없이 끝난다
        out.update(range(text.count("\n", 0, a), last))
    return out


def main() -> int:
    DL.bind_from_argv()  # 도움말도 표시 언어로 — 만들기 «전» 에 묶는다(DD-RM-88)
    ap = argparse.ArgumentParser(description=DL.t("gen_trace.help.description"))
    ap.add_argument("--root", required=True, type=Path)
    ap.add_argument("--check", action="store_true", help=DL.t("gen_trace.help.check"))
    a = ap.parse_args()
    root = a.root.resolve()
    DL.bind(root)

    # 🔴 `doc_roots_or_self` 는 «저장소 루트» 를 준다 — 문서 폴더는 그 아래다.
    for base in C.doc_roots_or_self(root):
        docs = base / "documents"
        SW.bind_root(base)                              # 표 머리 · 칸 값은 그 루트의 문서 언어(DD-RM-91 · Q-590)
        #   🔴 읽기는 묶지 않아도 맞다 — `load` 가 닿는 정규식은 모든 언어를 받는다(Q-584 잼).
        sheet = docs / SHEET
        if not sheet.is_file():
            print(DL.t("gen_trace.no_sheet", sheet=SHEET))
            continue
        # 🔴 «바이트로» 읽고 «바이트로» 비교한다 — CRLF 를 접어 읽으면 영영 안 쓰인다.
        raw = sheet.read_bytes()
        cur = raw.decode("utf-8").replace("\r\n", "\n")
        stage, broken = tables(collect(root, docs))
        new = splice(splice(cur, HEAD_STAGE, stage), HEAD_BROKEN, broken)

        rel = sheet.relative_to(root).as_posix()
        count = stage.count(chr(10)) - 2
        if same_ignoring_updated(cur, new) and raw == cur.encode("utf-8"):
            print(DL.t("gen_trace.up_to_date", count=count))
            continue
        if a.check:
            print(DL.t("gen_trace.stale", path=rel))
            print(DL.t("gen_common.rerun_without_check"))
            return 1
        # 🔴 write_bytes 다 — write_text 는 Windows 에서 LF 를 CRLF 로 바꾼다.
        write_generated(sheet, new)
        print(DL.t("gen_trace.updated", path=rel, count=count))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
