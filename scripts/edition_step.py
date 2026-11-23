#!/usr/bin/env python
"""규격버전 이행 — «한 판씩» 밟게 하는 진행 관리자 ([SDD_DS §3.15]<!--r816493811618--> · [SDD_DS §3.17]<!--r557608713267--> · [SDD_DS §3.18]<!--r534190083239-->).

🔴 이 도구는 절차를 «밟지» 않는다.
   이행 절차는 «이 파일을 저 이름으로 바꾸고 절 번호를 한 칸 민다» 처럼 판단이 섞인
   일이라 기계가 못 한다 — v8.188 의 절 이동에서 정규식 하나가 저장소를 절반
   망가뜨린 적이 있다. 밟는 것도 커밋하는 것도 도구가 아니다(OC-0025 6·9단계 · 누가는 WP-3.11).

이 도구가 잡는 것은 «양쪽 끝» 이다
  시작 전  — 여기서 시작해도 되나 (트리가 깨끗한가 · 지금 어느 판인가)
  마친 뒤  — 여기까지 왔다 (그 판을 설정에 적는다)
  🔴 끝을 기계가 잡으면 «짝이 갈릴» 수 없다 — 그것이 SR-94 의 최소 장치다.

세 모드
  (기본)          지금 상태 — 저장된 규격버전 · 남은 구간 · 트리 청결
  --next          다음 밟을 판 «하나» 와 그 실행 절차   (트리가 깨끗해야 한다)
  --done vN.N     그 판을 마쳤다고 설정에 적는다        (트리는 더러운 것이 정상이다)

규격 저장소는 «찾지» 않는다 (SR-84 · gen_tags.spec_dict 와 같은 방식)
  이 도구가 규격 저장소 «안» 에 살고 scripts/ 는 배포되지 않는다.
  그 저장소가 없으면 이 도구 자체가 없다 — 그래서 설정 자리를 두지 않는다.

사용
  python scripts/edition_step.py --root <대상 저장소>
  python scripts/edition_step.py --root <대상 저장소> --next
  python scripts/edition_step.py --root <대상 저장소> --done v8.190
"""
from __future__ import annotations

import argparse
import json
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import display_language as DL              # noqa: E402  화면 문장은 사전에서 꺼낸다
import gen_migration_table as M            # noqa: E402  구간·이행표 — SSOT
import struct_words as SW                  # noqa: E402  곁 대응 — 규격 문장의 구조 낱말 → 문서 언어 낱말(DD-RM-92)
from check_docs import (CONFIG_NAME, EDITION_KEY, _config_data,   # noqa: E402
                        doc_roots_or_self)


def spec_root() -> Path:
    """규격 저장소 — 도구 «자기 자리» 에서 얻는다 (SR-84)."""
    return Path(__file__).resolve().parent.parent


def stored(root: Path) -> str:
    """그 저장소가 «따라온» 규격버전. 없으면 빈 문자열 — «모름» 이지 «최신» 이 아니다."""
    return str(_config_data(root).get(EDITION_KEY, "")).strip()


def record(root: Path, version: str) -> None:
    """그 «열쇠만» 바꿔 다시 쓴다 — 이 파일은 사람이 쓰는 자리다 — 이 열쇠만 예외로 기계도 쓴다([SDD_RM §5.2]<!--r571050023468-->).

    🔴 통째로 만들지 않는다 — 다른 열쇠를 잃으면 그 저장소의 검사 설정이 사라진다.
    """
    p = root / CONFIG_NAME
    data = _config_data(root) if p.is_file() else {}
    data[EDITION_KEY] = version
    body = json.dumps(data, ensure_ascii=False, indent=2) + "\n"
    p.write_bytes(body.encode("utf-8"))     # 🔴 write_text 는 Windows 에서 CRLF 가 된다


def dirty(root: Path) -> list[str] | None:
    """미커밋 변경. None 이면 git 을 못 읽었다 — «모른다» 와 «깨끗하다» 를 가른다."""
    try:
        p = subprocess.run(["git", "status", "--porcelain", "--untracked-files=all"],
                           cwd=str(root), capture_output=True, text=True,
                           encoding="utf-8", errors="replace", timeout=20)
    except Exception:
        return None
    if p.returncode != 0:
        return None
    return [l[3:].strip() for l in p.stdout.splitlines() if l.strip()]


def remaining(root: Path) -> list[str]:
    """저장된 판 «다음» 부터 최신까지 — 「이행 없음」은 빠진다."""
    cur = stored(root)
    return M.span(spec_root(), cur) if cur else []


def other_roots(root: Path) -> list[tuple[Path, str, int]]:
    """이 저장소의 «다른» 문서 루트 — (경로, 저장된 판, 남은 판 수).

    🔴 «알리기만» 한다 — 밟지 않는다. 루트마다 이행 여부가 갈리기 때문이다
       (실측: `v8.193` 은 `SyRS` 가 없는 subtree 에 해당이 없었다).
       한 번에 찍으면 «안 밟은 것을 밟았다» 고 기록하게 된다.
    🔴 판정은 `check_docs.doc_roots_or_self()` 를 그대로 쓴다 — 새 규칙을 만들지 않는다.
    """
    try:
        roots = doc_roots_or_self(root)
    except Exception:
        return []
    me = root.resolve()
    return [(r, stored(r), len(remaining(r)))
            for r in roots if r.resolve() != me]


def _behind(others: list[tuple[Path, str, int]]) -> list[tuple[Path, str, int]]:
    """밀린 루트만 — 판이 «없는» 것도 든다(「모름」은 「최신」이 아니다)."""
    return [x for x in others if x[2] or not x[1]]


def print_roots(root: Path, others: list[tuple[Path, str, int]]) -> None:
    """루트가 여럿일 때만 찍는다 — 하나뿐인 저장소의 화면을 늘리지 않는다."""
    if not others:
        return
    behind = _behind(others)
    n = len(others) + 1
    print(DL.t("edition.roots_behind" if behind else "edition.roots_current", count=n))
    for r, v, rest in others:
        try:
            name = str(r.relative_to(root))
        except ValueError:
            name = r.name
        mark = (DL.t("edition.root_mark_rest", count=rest) if rest
                else (DL.t("edition.root_mark_unknown") if not v else ""))
        shown = v or DL.t("edition.root_none")
        print(f"     {name:<12} {shown}{mark}")

_MARKS = (("«", "»"), ("「", "」"), ("`", "`"), ("**", "**"))


def struct_pairs(text: str, lang: str) -> list[tuple[str, str]]:
    """규격 문장이 표시로 감싸 가리킨 구조 낱말의 «한국어 → 그 언어의 쓰는 낱말» 짝 — 곁 대응(DD-RM-92).

    🔴 문장은 바꾸지 않는다 — 짝만 돌려준다. 표시(«» · 「」 · 백틱 · 굵은 글씨) 안의 낱말만 본다 — 맨 글자는 본문일 수 있다.
    🔴 문서 언어가 한국어이거나 고를 수 없는 언어면 빈 목록이다.
    """
    if lang == SW.BASE_LANGUAGE or lang not in SW.available():
        return []
    out: list[tuple[str, str]] = []
    for name, words in SW.table(SW.BASE_LANGUAGE).items():
        for w in words:
            if any(f"{a}{w}{b}" in text for a, b in _MARKS):
                pair = (w, SW.written(name, lang))
                if pair not in out and pair[0] != pair[1]:
                    out.append(pair)
    return out


def procedure(version: str) -> str:
    """이행표에서 그 판의 실행 절차 칸."""
    return M.existing(spec_root() / M.TABLE_REL).get(version, "").strip()


def show(root: Path) -> int:
    cur = stored(root)
    print(DL.t("edition.target", repo=root.name))
    if not cur:
        print(DL.t("edition.no_edition", config=CONFIG_NAME, key=EDITION_KEY))
        print(DL.t("edition.no_edition_why"))
        return 1
    rest = remaining(root)
    others = other_roots(root)
    print(DL.t("edition.stored", version=cur))
    # 🔴 「최신이다」는 «모든 루트» 가 최신일 때만 말한다 — 주 루트만 보고 끝냈다가
    #    subtree 둘이 열두 판 밀린 채 남은 적이 있다(2026-09-10 · `triangle_game`).
    if rest:
        print(DL.t("edition.remaining_next", count=len(rest), next=rest[0]))
    elif _behind(others):
        print(DL.t("edition.remaining_only_this", count=len(rest)))
    else:
        print(DL.t("edition.remaining_latest", count=len(rest)))
    d = dirty(root)
    print(DL.t("edition.tree_unreadable") if d is None
          else DL.t("edition.tree_clean") if not d
          else DL.t("edition.tree_dirty", count=len(d)))
    print_roots(root, others)
    return 0


def warn_other_roots(root: Path) -> None:
    """다른 루트가 밀렸으면 한 줄 알린다 — 막지 «않는다»([SR-27])."""
    behind = _behind(other_roots(root))
    if behind:
        print(DL.t("edition.others_behind", count=len(behind)))

def nxt(root: Path) -> int:
    cur = stored(root)
    if not cur:
        return show(root)
    d = dirty(root)
    if d:
        print(DL.t("edition.dirty", count=len(d)))
        print(DL.t("edition.dirty_why"))
        return 1
    rest = remaining(root)
    if not rest:
        print(DL.t("edition.nothing", version=cur))
        warn_other_roots(root)
        return 0
    v = rest[0]                              # 🔴 «하나만» 낸다 — 몰아 밟으면 한 커밋이 커진다
    print(DL.t("edition.next", version=v, count=len(rest)))
    proc = procedure(v)
    print(DL.t("edition.procedure", procedure=proc) if proc else
          DL.t("edition.procedure_empty"))
    # 🔴 규격 문장은 한국어 그대로 보인다 — 문서 언어가 한국어가 아니면 곁에 구조 낱말 대응을 함께(DD-RM-92 «규격 문서 문장»)
    pairs = struct_pairs(proc, SW.doc_language(root)) if proc else []
    if pairs:
        print(DL.t("edition.struct_pairs", pairs=" · ".join(f"{k} → {v}" for k, v in pairs)))
    print(DL.t("edition.when_done", root=root, version=v))
    warn_other_roots(root)
    return 0


def done(root: Path, version: str) -> int:
    known = {M.fmt(v) for v in M.versions(spec_root())}
    if version not in known:
        print(DL.t("edition.unknown_version", version=version), file=sys.stderr)
        return 2
    record(root, version)
    print(DL.t("edition.recorded", version=version, config=CONFIG_NAME))
    rest = remaining(root)
    print(DL.t("edition.done_remaining_next", count=len(rest), next=rest[0]) if rest
          else DL.t("edition.done_remaining_latest", count=len(rest)))
    warn_other_roots(root)
    # 🔴 «지금이 커밋할 때다» 를 걷었다 — 판을 적은 «뒤» 라야 그 판의 검사가 선다([SDD_RM §5.9]<!--r731524318750-->).
    print(DL.t("edition.after_done", root=root))
    print(DL.t("edition.held_is_not_pass"))
    return 0


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default=".")
    ap.add_argument("--next", action="store_true", dest="nxt")
    ap.add_argument("--done", metavar="vN.N")
    a = ap.parse_args()
    root = Path(a.root).resolve()
    DL.bind(root)
    if a.done:
        return done(root, a.done)
    return nxt(root) if a.nxt else show(root)


if __name__ == "__main__":
    raise SystemExit(main())
