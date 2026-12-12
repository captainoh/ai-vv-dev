#!/usr/bin/env python
"""`feature_task` Phase «색인» 생성기 — feature_task/ 의 Phase 파일에서 진입점 표를 만든다.

왜 생성기인가
  색인을 손으로 쓰면 Phase 파일의 제목·상태를 고칠 때마다 두 곳이 갈라진다(작업 원칙 WP-21).
  기계가 매번 다시 뽑으면 사본이 생기지 않아 낡을 몸이 없다.
  🔴 상태의 «정본» 은 Phase 파일의 frontmatter 다 — 색인은 그것을 비출 뿐이다([체계 §4.13.3]<!--r781179298565-->).

Phase 파일에서 읽는 것
  파일명   `phase_NN_<slug>.md`      NN 이 Phase 번호다
  H1       `# Phase NN — <제목>`     (없으면 slug 를 제목으로 쓴다)
  frontmatter `status:`             skeleton=⬜ 예정 · draft=🟡 진행중 · closed=🟢 완료

대상을 어떻게 찾나
  `<root>/documents/Implementation/**/feature_task/` 중
  **형제에 `feature_task.md` 가 있는** 폴더만 받는다.
  🔴 진입점이 없는 폴더에 색인을 «만들어 주지» 않는다 — 그 폴더는 이 구조가 아니다
     ([체계 §2.1]<!--r675127520621--> 「빈 폴더 금지」와 같은 방향 · gen_changelog_index 와 같은 규율).

사용
  python scripts/gen_work_task_index.py --root <저장소 루트>
  python scripts/gen_work_task_index.py --root . --check   # 갱신이 필요한지만 본다(exit 1)
  python scripts/gen_work_task_index.py --root . --doc documents/Implementation/…/hooks
  python scripts/gen_work_task_index.py --root . --next documents/Implementation/…/hooks   # 다음 빈 Phase 번호
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path
import display_language as DL  # noqa: E402
import struct_words as SW  # noqa: E402 — 쓰는 구조 낱말은 문서 언어 표의 첫째(DD-RM-91)
from gen_common import same_ignoring_updated, write_generated  # noqa: E402


# 제목이 링크의 «표시 글자» 가 되므로 Tag 를 그대로 두면 «링크 안의 Tag» 가 된다
#   ([체계 §5.3.1]<!--r813540782699--> · v8.111 이 금지한 모양). 보이는 별명만 남기고 열쇠를 뗀다.
#   🔴 별명을 통째로 지우지 않는다 — 제목의 «내용» 이라 지우면 문장이 무너진다.
TAG_IN_TITLE = re.compile(r"\[([^\[\]\n]+)\](?:\([^)\n]*\))?<!--[tr]\d{12,}-->")


def plain_title(title: str) -> str:
    """제목에서 Tag 표기를 «별명만» 남기고 편다 ([체계 §5.3.1]<!--r813540782699-->)."""
    return TAG_IN_TITLE.sub(r"\1", title)

DOCS = "documents"
IMPL = "Implementation"
# (Phase 폴더, 진입점) 짝. 🔴 짝으로 두는 이유: 폴더만 새 이름이고 진입점이
#   옛 이름인 «반쪽» 상태가 개명 도중 실제로 생겼고, 그때 색인이 조용히 안 만들어진다.
#   회수 뒤에도 짝 구조를 남긴 것은 «다음 개명» 이 같은 자리를 지나기 때문이다.
PHASE_PAIRS = (("feature_task", "feature_task.md"),)
PHASE_DIR, INDEX = PHASE_PAIRS[0]


def pair_of(doc):
    """그 Feature 폴더가 «어느 이름 짝» 을 쓰나."""
    for pd, ix in PHASE_PAIRS:
        if (doc / pd).is_dir() and (doc / ix).is_file():
            return pd, ix
    return PHASE_PAIRS[0]

# 표 위쪽(머리글·기호 정의)은 사람이 쓴다. 생성기는 «표 본문» 만 갈아 끼운다.
# 🔴 표 머리는 그 루트의 문서 언어로 쓰고, 다시 찾을 때는 문서 언어 꼴과 한국어 꼴을 다 받는다
#    (DD-RM-91 «생성기가 쓰고 다시 찾는 표 머리» · Q-592) — 한 꼴만 찾으면 언어를 바꾼 project 에서
#    옛 표를 못 찾아 머리 끝에 새 표를 넣어 두 벌이 된다. 심는 도구도 이 머리를 문서 언어로 심는다.
TABLE_SEP = "|--:|---|:--:|\n"


def table_head(lang: str | None = None) -> str:
    """Phase 색인 표 머리 두 줄 — 그 언어(안 주면 묶인 문서 언어)의 낱말로."""
    return SW.table_head("phase_index", lang) + "\n" + TABLE_SEP


def table_heads() -> list[str]:
    """다시 찾을 때 받는 표 머리 — 문서 언어 꼴 먼저, 그다음 한국어 꼴. 같으면 한 번."""
    return [h + "\n" + TABLE_SEP for h in SW.table_heads("phase_index")]


TABLE_HEAD = table_head(SW.BASE_LANGUAGE)            # 한국어 꼴 — 옛 표 · 시험이 쓴다

FNAME = re.compile(r"^phase_(\d+)(?:_(.+))?\.md$")
# 🔴 `#` 과 `##` 을 «둘 다» 받는다 — 잘라 낸 Phase 절은 `## Phase N — …` 으로 시작한다.
H1 = re.compile(r"^#{1,2}\s+(?:Phase\s+\d+\s*[—-]\s*)?(.+?)\s*$", re.M)
# 🔴 `(\S+)` 로는 목록을 못 읽는다 — `[closed, corrected]` 에 공백이 있다([체계 §5.2.1]<!--r497268568364-->).
STATUS = re.compile(r"^status:\s*(.+?)\s*$", re.M)

# 🔴 색 원은 «상태» 전용이다([체계 §1.2.1]<!--r136815639996-->) — 이 표의 상태 칸이 그 정당한 자리다.
MARK = {"skeleton": "⬜", "draft": "🟡", "closed": "🟢"}
FALLBACK = "⬜"
# 🔴 `status` 가 «목록» 일 때 칸은 하나다 — 우선순위로 고른다 ([체계 §5.2.1]<!--r497268568364--> 축 4).
#    닫힌 것이 «최종 상태» 이므로 그쪽이 이긴다.
MARK_ORDER = ("closed", "draft", "skeleton")


def frontmatter(text: str) -> str:
    """첫 `---` 블록만 본다. 본문의 `status:` 를 잡지 않기 위해서다."""
    if not text.startswith("---"):
        return ""
    end = text.find("\n---", 3)
    return text[:end] if end != -1 else ""


def parse(path: Path) -> tuple[int, str, str] | None:
    m = FNAME.match(path.name)
    if not m:
        return None
    num = int(m.group(1))
    text = path.read_text(encoding="utf-8")
    h = H1.search(text[len(frontmatter(text)):])
    title = h.group(1) if h else (m.group(2) or "").replace("_", " ")
    s = STATUS.search(frontmatter(text))
    raw = (s.group(1) if s else "").strip()
    vals = {v.strip() for v in raw.strip("[]").split(",")} if raw else set()
    return num, title, next((k for k in MARK_ORDER if k in vals), raw)


def find_targets(root: Path, only: str | None = None) -> list[Path]:
    """색인을 만들 «Feature 폴더» 들 — `feature_task/` 와 `feature_task.md` 를 «둘 다» 가진 곳."""
    base = root / DOCS / IMPL
    if not base.is_dir():
        return []
    if only:
        cands = [root / only]
    else:
        cands = sorted({d.parent for pd, _ in PHASE_PAIRS
                        for d in base.rglob(pd) if d.is_dir()})
    return [d for d in cands
            if any((d / pd).is_dir() and (d / ix).is_file() for pd, ix in PHASE_PAIRS)]


def skipped_targets(root: Path) -> list[Path]:
    """Phase 폴더는 있는데 «진입점» 이 없어 건너뛴 Feature — 침묵을 통과로 읽게 두지 않는다.

    🔴 2026-08-29 실사고 — 새 Feature 를 열며 진입점을 빠뜨렸는데 이 도구가
       «이미 최신» 이라고만 말했다. `검사 D2` 가 나중에 잡지만 빠진 것은 «시점» 이다
       (SR-68 「건너뛴 검사는 왜를 밝힌다」와 같은 원칙).
    """
    base = root / DOCS / IMPL
    if not base.is_dir():
        return []
    out = []
    for pd, ix in PHASE_PAIRS:
        for d in base.rglob(pd):
            if d.is_dir() and not (d.parent / ix).is_file():
                out.append(d.parent)
    return sorted(set(out))


FM_TAG = re.compile(r"^tag: (t\d{12,})$", re.M)


def _key_of(f: Path) -> str:
    """그 Phase 파일의 «파일 닻» — 없으면 빈 문자열 ([체계 §5.3.1]<!--r813540782699--> · ADR-DS-0021).

    🔴 생성기가 «규격에 맞는» 링크를 내야 한다. 열쇠 없이 내면
       `gen_tags --convert-links` 가 뒤에서 붙이고, 그러면 두 생성기가
       같은 자리를 다투어 색인이 영영 「어긋난다」로 뜬다(2026-08-23 실측).
    """
    raw = f.read_bytes().decode("utf-8")
    if not raw.startswith("---\n"):
        return ""
    end = raw.find("\n---\n", 3)
    m = FM_TAG.search(raw[:end + 1]) if end > 0 else None
    return f"<!--r{m.group(1)[1:]}-->" if m else ""


def build(doc: Path) -> str:
    rows = []
    pdir = pair_of(doc)[0]
    for f in sorted((doc / pdir).glob("phase_*.md")):
        got = parse(f)
        if not got:
            print(DL.t("gen_work_task.skip_bad_name", file=f.name), file=sys.stderr)
            continue
        num, title, status = got
        rows.append((num, title, MARK.get(status, FALLBACK), f.name, _key_of(f)))
    rows.sort()                      # Phase 번호 오름차순 — 시간 순서다
    out = [table_head()]                             # 묶인 문서 언어로 쓴다(Q-592)
    for num, title, mark, name, key in rows:
        out.append(f"| {num} | [{plain_title(title)}]({pdir}/{name}){key} | {mark} |\n")
    return "".join(out)


def splice(cur: str, table: str) -> str:
    """진입점의 «표 구간만» 갈아 끼운다.

    🔴 `gen_changelog_index` 처럼 «표가 마지막» 을 전제하면 안 된다 —
       `feature_task` 진입점은 색인 **뒤에** 「앞으로」·「관찰 기록」 같은 절을 갖는다.
       표 뒤를 잘라 버리면 그 절들이 조용히 사라진다.
    표가 아직 없으면 **첫 `---` 구분선 뒤**(머리 끝)에 새로 넣는다.
    """
    found = next((h for h in table_heads() if h in cur), None)     # 문서 언어 꼴 · 한국어 꼴(Q-592)
    if found is not None:
        head, rest = cur.split(found, 1)
        # 표 본문은 `|` 로 시작하는 연속 줄이다 — 거기까지만 걷어낸다
        lines = rest.split("\n")
        i = 0
        while i < len(lines) and lines[i].startswith("|"):
            i += 1
        return head + table + "\n".join(lines[i:])
    marker = "\n---\n"
    at = cur.find(marker, cur.find(marker) + 1)      # 두 번째 `---` = frontmatter 다음
    block = SW.localize("\n## Phase 목록\n\n") + table           # 쓰는 구조 낱말은 문서 언어로(DD-RM-91)
    if at == -1:
        return cur.rstrip("\n") + "\n" + block
    at += len(marker)
    return cur[:at] + block + "\n" + cur[at:].lstrip("\n")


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


def next_phase(path: Path) -> tuple[int, str]:
    """그 Feature 의 «다음 빈» Phase 번호와 파일 이름 ([체계 §4.13.3]<!--r781179298565--> · Q-272).

    🔴 번호는 «숫자로» 센다 — `ls` 의 사전순은 `phase_99` 를 끝으로 보여 이미 있는 100 을 고르게 한다.
       2026-09-19 에 그렇게 골라 같은 이름으로 쓰자 옛 Phase 100 이 사라졌다.
    🔴 답은 «최대 + 1» 이다 — 비어 있는 중간 번호를 메우지 않는다. 지운 번호는 재사용하지 않는다.
    받는 경로: Feature 폴더 · 진입점(`feature_task.md`) · Phase 폴더(`feature_task/`) 어느 것이나.
    """
    p = Path(path)
    if p.is_file():
        p = p.parent                               # 진입점 → Feature 폴더
    if p.name in {pd for pd, _ in PHASE_PAIRS}:
        p = p.parent                               # Phase 폴더 → Feature 폴더
    nums = [int(m.group(1)) for f in (p / pair_of(p)[0]).glob("*.md")
            if (m := FNAME.match(f.name))]
    n = max(nums, default=0) + 1
    return n, f"phase_{n:02d}.md"


def main() -> int:
    DL.bind_from_argv()  # 도움말도 표시 언어로 — 만들기 «전» 에 묶는다(DD-RM-88)
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default=".")
    ap.add_argument("--check", action="store_true", help=DL.t("gen_work_task.help.check"))
    ap.add_argument("--doc", default=None,
                    help=DL.t("gen_work_task.help.doc"))
    ap.add_argument("--next", default=None, metavar="FEATURE",
                    help=DL.t("gen_work_task.help.next"))
    a = ap.parse_args()
    root = Path(a.root).resolve()
    DL.bind(root)
    SW.bind_root(root)                                  # 쓰는 구조 낱말의 문서 언어(DD-RM-91)

    if a.next is not None:
        feat = Path(a.next) if Path(a.next).is_absolute() else root / a.next
        if not (feat.exists()):
            print(DL.t("gen_work_task.no_such_path", path=a.next), file=sys.stderr)
            return 2
        n, name = next_phase(feat)
        phase_dir = (feat.parent if feat.is_file() else feat)
        if phase_dir.name not in {pd for pd, _ in PHASE_PAIRS}:
            phase_dir = phase_dir / pair_of(phase_dir)[0]
        path = f"{phase_dir.relative_to(root).as_posix()}/{name}"
        print(DL.t("gen_work_task.next_phase", n=n, path=path))
        print(DL.t("gen_work_task.next_phase_note"))
        return 0

    # 🔴 표 머리는 «그 루트» 의 문서 언어다 — 흡수한 하위 저장소는 언어가 다를 수 있다(Q-592 · gen_traceability 와 같은 결)
    targets = ([(r, t) for r in _doc_roots(root) for t in find_targets(r, None)]
               if a.doc is None else [(root, t) for t in find_targets(root, a.doc)])
    if not targets:
        where = a.doc or f"{DOCS}/{IMPL}/**/{PHASE_DIR}"
        print(DL.t("gen_work_task.no_target", where=where, phase_dir=PHASE_DIR, index=INDEX),
              file=sys.stderr)
        return 0                     # 🔴 아직 분할 전이면 «정상» 이다 — 2 로 죽지 않는다

    stale, wrote = [], []
    for base, doc in targets:
        SW.bind_root(base)                              # 표 머리를 그 루트의 문서 언어로(DD-RM-91 · Q-592)
        idx = doc / pair_of(doc)[1]
        # 🔴 «바이트로» 읽고 «바이트로» 비교한다 — read_text 는 CRLF 를 LF 로 바꿔 읽어
        #    디스크가 CRLF 여도 "이미 최신" 으로 판정된다(gen_changelog_index 와 같은 함정).
        raw = idx.read_bytes()
        cur = raw.decode("utf-8").replace("\r\n", "\n")
        new = splice(cur, build(doc))
        if same_ignoring_updated(cur, new) and raw == cur.encode("utf-8"):
            continue
        rel = idx.relative_to(root).as_posix()
        if a.check:
            stale.append(rel)
            continue
        # 🔴 write_bytes 다 — write_text 는 Windows 에서 LF 를 CRLF 로 바꾼다.
        write_generated(idx, new)
        wrote.append(rel)

    if stale:
        for rel in stale:
            print(DL.t("gen_work_task.stale", path=rel))
        print(DL.t("gen_common.rerun_without_check"))
        return 1
    if wrote:
        for rel in wrote:
            print(DL.t("gen_work_task.updated", path=rel))
    else:
        print(DL.t("gen_work_task.up_to_date", count=len(targets)))
    for d in skipped_targets(root):
        print(DL.t("gen_work_task.no_entry", path=d.relative_to(root)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
