#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""시험이 «실제로 잡는가» 를 확인한다 — 코드를 일부러 망가뜨려 본다.

  python tests/mutate.py

**초록인 시험과 무언가를 지키는 시험은 다르다.** 검사를 넓히다 보면
「돌긴 도는데 아무것도 확인하지 않는」 시험이 남는데, 그것은 있는 것보다 나쁘다 —
안전망이 없는데 있다고 믿게 만든다.

각 뮤테이션은 **과거에 실제로 났던 결함**을 되살린다.
그 자리를 지키던 시험이 실패하지 않으면 그 시험은 비어 있는 것이다.

🔴 시험을 새로 쓰거나 검사기를 크게 고친 뒤에 돌린다. 매번 돌릴 것은 아니다.
"""

from __future__ import annotations

import io
import sys
import unittest
from pathlib import Path

TESTS = Path(__file__).resolve().parent
sys.path.insert(0, str(TESTS))

import helpers  # noqa: E402,F401 — scripts/ · hooks/ 를 sys.path 에 넣는다
import check_all as A  # noqa: E402
import check_doc_staleness as W  # noqa: E402
import check_docs as C  # noqa: E402
import check_surface as K  # noqa: E402
import doc_check_notice as D  # noqa: E402
import gen_changelog_index as G  # noqa: E402
import gen_tags as T  # noqa: E402
import gen_undecided as U  # noqa: E402
import session_close_notice as H  # noqa: E402
import surface_check_notice as S  # noqa: E402


def failures(*names: str) -> int:
    """그 시험들을 돌려 «실패 + 오류» 개수를 센다."""
    suite = unittest.TestLoader().loadTestsFromNames(list(names))
    r = unittest.TextTestRunner(stream=io.StringIO(), verbosity=0).run(suite)
    return len(r.failures) + len(r.errors)


def narrow_classify(paths: list[str]) -> dict:
    """2026-08-03 결함 재현 — `documents/` 밖의 `.md` 를 코드로 센다."""
    g: dict[str, list[str]] = {"docs": [], "handoff": [], "other": []}
    for p in paths:
        if any(k.replace("\\", "/") in p for k in H.IGNORE_PARTS):
            continue
        if "/session_handoff/" in p:
            g["handoff"].append(p)
        elif "/documents/" in p and p.endswith(".md"):
            g["docs"].append(p)
        else:
            g["other"].append(p)
    return g


def main() -> int:
    rows = []

    def mutate(label: str, target: str, value, *tests: str) -> None:
        """`H`·`C`·`D` 의 이름 하나를 바꿔 끼우고 시험을 돌린 뒤 되돌린다.

        🔴 먼저 «가진» 모듈을 고른다 — 셋 다 없으면 `AttributeError` 로 즉시 죽는다.
           조용히 넘기면 «뮤테이션을 걸었다고 믿는데 아무것도 안 바뀐» 상태가 된다.
        """
        mod = next((m for m in (H, C, D, G, S, U, K, W, T, A) if hasattr(m, target)), None)
        if mod is None:
            raise AttributeError(f"어느 모듈에도 없다: {target}")
        orig = getattr(mod, target)
        setattr(mod, target, value)
        try:
            rows.append((label, failures(*tests)))
        finally:
            setattr(mod, target, orig)

    # (1) 턴 경계를 못 찾게 한다 — H3 가 «그 뒤 모든 턴에» 발화하던 결함(2026-08-04)
    mutate("턴 경계 무력화", "is_real_user_turn", lambda e: False,
           "test_hook_h3.TestTurnScope")

    # (2) 분류를 좁힌다 — documents/ 밖의 .md 를 코드로 셈(2026-08-03)
    mutate("분류를 documents/ 로 좁힘", "classify", narrow_classify,
           "test_hook_h3.TestClassify")

    # (3) 문턱을 없앤다 — 작은 변경에도 발화해 곧 무시된다
    mutate("문턱 제거", "MIN_NONDOC_EDITS", 0, "test_hook_h3.TestModeStop")

    # (4)(5) 검사 하나를 통째로 죽인다 — 「검사기가 조용히 아무것도 안 하는」 상태
    mutate("W9 무력화", "check_circle_emphasis", lambda doc: [],
           "test_check_docs.TestCircleEmphasis")
    mutate("R1 무력화", "check_references", lambda doc: [],
           "test_check_docs.TestReferences")
    mutate("R2 무력화", "check_section_refs", lambda doc, root, docs="documents": [],
           "test_check_docs.TestSectionRefs")
    mutate("E1 무력화", "check_tables", lambda doc: [],
           "test_check_docs.TestTables")

    # (7) 전수 목록 검사를 죽인다 — 「목록이 낡는 것」이 다시 안 보이게 된다
    mutate("D3 무력화", "check_code_registry", lambda root: [],
           "test_check_docs.TestCodeRegistry")

    # (8) 이름 판정을 죽인다 — 한 지점이라 `run` 과 `run_one` 이 함께 멎는다
    mutate("W10 무력화", "name_finding", lambda root, p: None,
           "test_check_docs.TestAsciiNames")

    # (9) 「진행 중인데 끝나 있다」를 죽인다 — 변경 계약이 못 보는 자리가 다시 열린다
    mutate("W11 무력화", "_closed_while_running",
           lambda root, docs_dir, rel, line_no, line: [],
           "test_check_docs.TestClosedWhileRunning")

    # (9b) 「열린 채 오래됐다」를 죽인다 — `W11` 과 «반대» 조건이라 저쪽 시험은 초록이다
    mutate("W15 무력화", "_stale_while_running",
           lambda root, docs_dir, rel, line_no, line, th: [],
           "test_check_docs.TestStaleWhileRunning")

    # (10)~(12) H7 은 «남의 문자열» 셋에 묶여 있다 — 하나라도 어긋나면 조용히 멎는다.
    #    🔴 2026-08-06 에 `검사 W9` 가 정확히 이렇게 깨졌다 — 문서가 주어를 바꾸자
    #       문구에 결합된 예외가 «조용히» 사라졌다. 같은 종류의 결합이라 셋 다 건다.
    mutate("H7 — 환기 표지 어긋남", "NEW_DIR_MARK", "이 폴더의 첫 문서입니다",
           "test_hook_h7.TestUnfollowedPlacement")
    mutate("H7 — skill 표지 어긋남", "SKILL_MARK", "doc_place",
           "test_hook_h7.TestUnfollowedPlacement")
    mutate("H7 — 자기 출력 표지 어긋남", "H7_HEAD", "[H7]",
           "test_hook_h7.TestNoRefire")

    # (13) H7 을 통째로 죽인다 — 「이행을 아무도 안 센다」는 원래 상태로 되돌아간다
    mutate("H7 무력화", "unfollowed_placement", lambda tp: [],
           "test_hook_h7.TestIndependentOfH3")

    # (14) 신설 환기에서 skill 이름을 빼 본다 — 「지목」이 비면 떠오를 수가 없다(2026-08-08)
    mutate("신설 환기의 지목 제거", "new_doc_notice",
           lambda rel, target: [f"[doc_check] {rel} — 새 문서다."],
           "test_hook_h2_new_doc.TestNotice")

    # (16) 색인 생성기를 «첫 대상 하나» 만 보게 되돌린다 — 일반화 이전 상태다.
    #    🔴 대상이 늘어도 나머지가 «조용히» 낡는다. 이 저장소엔 아직 대상이 하나뿐이라
    #       합성 fixture 로 둘을 만들지 않으면 이 결함이 보이지 않는다.
    mutate("색인 생성기 — 첫 대상만", "find_targets",
           lambda root, only=None: G.find_targets.__wrapped__(root, only)[:1]
           if hasattr(G.find_targets, "__wrapped__") else
           [d for d in [root / "documents" / "documentation_system"]
            if (d / "Changelog").is_dir() and (d / "CHANGELOG.md").is_file()],
           "test_changelog_index.TestGenerate")

    # (15) Project_Task 를 «파일 하나» 로만 보게 되돌린다 — 분할 순간 조용히 반쪽만 본다.
    #    🔴 W4 는 오탐이 아니라 «침묵» 쪽으로 깨진다. 그것을 시험이 잡는지 본다.
    mutate("Project_Task 폴더 인식 제거", "project_task_files",
           lambda docs_dir: ([docs_dir / "Project_Task.md"]
                             if (docs_dir / "Project_Task.md").is_file() else []),
           "test_check_docs.TestProjectTaskFolder")

    # (18) CLI 규격 면제를 지워 본다 — 오탐 63건이 되돌아온다(2026-08-08 · Phase 58)
    #      🔴 이 뮤테이션은 «시끄러운» 방향이라 눈에 띈다. 그래도 시험을 두는 이유는
    #         오탐이 45% 를 넘으면 검사기 자체를 «안 돌리게» 되기 때문이다.
    #      🔴 대상이 상수에서 «판정 함수» 로 옮겨졌다(2026-09-02 · Q-81) — 종전에는
    #         `SKILL_FILE` 을 없는 이름으로 바꿨는데, 모양 면제에서는 이름이 판정에
    #         안 쓰여 그 뮤테이션이 «아무것도 안 바꾸는» 것이 된다.
    mutate("CLI 규격 frontmatter 면제 해제", "_is_cli_spec", lambda doc: False,
           "test_check_docs.TestCliSpecExempt")

    # (19)~(22) 조정자 AI 세션의 «본 줄» 막기(`DD-RM-24` · 2026-11-07).
    #      슬래시 갈래가 없으면 슬래시 명령뿐인 세션이 빠지고, 이름 대신 문자열을 찾으면
    #      `doc-place` 인자에 그 이름이 든 일하는 세션을 조정자 AI 세션으로 읽는다(둘 다 2026-11-06 실측).
    coord = "test_surface_hook.TestCoordinatorSeenLines"
    mutate("H10 — 슬래시 호출을 못 본다", "_called_by_slash", lambda e: False, coord)
    mutate("H10 — 이름 대신 문자열 찾기", "_called_by_name",
           lambda e: e.get("type") == "assistant" and any(
               isinstance(b, dict) and b.get("name") == "Skill" and S.COORD_SKILL in str(b.get("input"))
               for b in e.get("message", {}).get("content", [])), coord)
    mutate("H10 — 표지 줄이 샌다", "STATE_MARK", "[없는 표지]", coord)
    mutate("H10 — 늘 --defer-state", "coordinator_session", lambda p: True, coord)

    # (23)~(25) 품은 저장소의 «미정» 목록(대기열 `Q-372` · 2026-11-07).
    #      첫째가 옛 결함이다 — 날이 바뀌면 표지가 그대로인 module 의 파일까지 고쳤다.
    host = "test_undecided.HostRun"
    mutate("미정 — module 도 오늘로 쓴다", "_reads_recorded_date", lambda c, d, t: c, host)
    mutate("미정 — 부른 루트도 적힌 날로", "_reads_recorded_date", lambda c, d, t: True, host)
    mutate("미정 — --check 가 오늘로 견준다", "_reads_recorded_date",
           lambda c, d, t: d.resolve() != t, "test_undecided.Writer")

    # (26)~(30) 표면 검토기의 기록과 재검토(대기열 `Q-369` · 2026-11-07).
    #      앞의 셋이 옛 결함이다 — 실패 줄에 섞였고 · 회전이 답을 밀어냈고 · 앞머리만 가리켰다.
    recheck = "test_surface_log_recheck."
    mutate("표면 — 건너뜀을 실패로 남긴다", "SKIPPED_KEY", "failure", recheck + "SkippedRow")
    mutate("표면 — 회전이 건너뜀을 안 가린다", "_is_skipped_row", lambda line: False, recheck + "Rotation")
    mutate("표면 — 이번 편집을 안 본다", "edited_lines", lambda r, x: set(), recheck + "ChangedLines")
    mutate("표면 — 지적 낸 줄을 안 적는다", "answer_flagged", lambda t, a: set(), recheck + "FlaggedLines")
    mutate("표면 — 지운 줄을 안 센다", "deleted_count", lambda t, e, d="": 0, recheck + "DeletedLines")

    # (31)~(32) 신선도 기준선의 고아 키(대기열 `Q-341` · `Q-363` · 2026-11-07).
    #      첫째가 옛 결함이다 — 옛 경로 · 박제 · 선언에서 빠진 근거의 키가 쌓였다.
    orphan = "test_doc_staleness.PruneOrphans"
    mutate("신선도 — 고아 키를 안 걷는다", "_orphan_doc", lambda r, d, s: False, orphan)
    mutate("신선도 — 산 키까지 걷는다", "_orphan_doc", lambda r, d, s: True, orphan)

    # (33)~(39) 신선도 해시의 줄끝과 옮기기(대기열 `Q-347` · 2026-11-07).
    #      첫째가 옛 결함이다 — 줄끝만 달라도 STALE 이 떴다. 나머지는 거짓 신선을 막는 대조군이다.
    eol, old_value, move = ("test_doc_staleness." + x for x in
                            ("EolFolding", "OldValueAccepted", "MigrateBaseline"))
    mutate("신선도 — 줄끝을 안 접는다", "_fold_eol", lambda d: d, eol)
    mutate("신선도 — 바이너리도 접는다", "_fold_eol", lambda d: d.replace(b"\r\n", b"\n"), eol)
    mutate("신선도 — 옛 값을 안 받는다", "_is_current", lambda v, p: v == W.sha256_of(p), old_value)
    mutate("신선도 — 무엇이든 맞다고 본다", "_is_current", lambda v, p: True, old_value)
    mutate("신선도 — STALE 도 옮긴다", "_may_move", lambda v, p: True, move)
    mutate("신선도 — 옮기기가 안 옮긴다", "_may_move", lambda v, p: False, move)
    mutate("신선도 — 앞뒤 대조를 뺀다", "_stale_count", lambda r, d, b: 0, move)

    # (40)~(41) 닻 접기의 표시 글자(2026-11-07).
    #      첫째가 옛 결함이다 — 한 줄의 대기열 번호 둘을 접어 옛 칸 글의 번호가 바뀌었다.
    fuse = "test_fuse_anchors."
    mutate("접기 — 표시를 안 가린다", "_fuse_groups", lambda spans: {"": spans},
           fuse + "TestFuseLeavesOtherDisplay")
    mutate("접기 — 아무것도 안 접는다", "_fuse_groups",
           lambda spans: {str(i): [m] for i, m in enumerate(spans)}, fuse + "TestFuseAnchors")

    # (42)~ 판 거름(DD-RM-65 · 대기열 `Q-364` · 2026-11-07).
    #      첫째가 옛 결함이다 — 안 밟은 판의 새 대조가 따르는 저장소를 실패시켰다.
    #      나머지는 거짓 통과 · 가림 쪽이다 — 거름이 다 숨겨도 종료 코드는 초록이다.
    held = "test_edition_filter."
    step, roots, nums, code, mark = (held + x for x in ("TestStepHeld", "TestManyRoots", "TestEditionNumbers",
                                                        "TestCodeHeld", "TestCodeMarkInSummary"))
    real_split = C.split_held
    mutate("판 거름 — 단계 표가 없다", "STEP_SINCE", {}, step)
    mutate("판 거름 — 밟은 뒤에도 거른다", "step_held", lambda label, rc, out, rows: bool(rc), step)
    mutate("판 거름 — 판을 글자로 견준다", "edition_num", lambda t: str(t or "").strip() or None, nums)
    mutate("판 거름 — 규격 저장소도 거른다", "is_spec_repo", lambda r: False, step)
    mutate("판 거름 — 규격 저장소 코드도", "_is_spec_root", lambda r: False, code)
    mutate("판 거름 — 모름을 낮게 접는다", "root_edition", lambda r: (0, 0), step, code)
    mutate("판 거름 — 깨짐도 거른다", "crashed", lambda out: False, step)
    mutate("판 거름 — 단계 표지가 통과다", "step_mark", lambda label, rc, rows: "통과", step)
    mutate("판 거름 — 코드 표지가 통과다", "code_mark", lambda c: "통과", mark)
    mutate("판 거름 — 부른 루트만 읽는다", "doc_roots_or_self", lambda root, docs="documents": [root], roots)
    mutate("판 거름 — 낮은 루트를 안 짚는다", "low_roots", lambda root, rows, sinces: [], roots)
    mutate("판 거름 — 코드를 안 거른다", "split_held", lambda r, fs: (fs, []), code)
    mutate("판 거름 — 거른 코드를 함께 센다", "split_held", lambda r, fs: (fs, real_split(r, fs)[1]), code)
    mutate("판 거름 — 코드도 가장 낮은 판", "root_edition",
           lambda r: min(n for n in (C.edition_num(C._config_data(p).get(C.EDITION_KEY, ""))
                                     for p in C.doc_roots_or_self(r)) if n), code)

    # (57)~ 박제 지도를 가리키는 살아 있는 참조(`D60` · DD-RM-66 · DD-RM-67 · 대기열 `Q-362` · 2026-11-08).
    #      거름마다 하나 — 끄면 그 씨앗이 울어야 한다. 앞 둘은 과녁, 나머지는 출처 · 과도기다.
    d60 = "test_check_d60."
    tg, warn, quiet, rnd, sib, ed = (d60 + x for x in ("TestTargets", "TestWarns", "TestQuiet",
                                                       "TestRound", "TestSiblingRoots", "TestEditionTable"))
    mutate("지도 참조 — 색인도 과녁", "CODE_MAP_INDEX", "", tg)
    mutate("지도 참조 — 같은 번호 둘을 고른다", "_one_owner", lambda files: sorted(files)[0], sib)
    mutate("지도 참조 — 형제 루트를 안 본다", "_map_roots", lambda root_str: (str(Path(root_str).resolve()),), sib)
    mutate("지도 참조 — 박제 · 누적도 본다", "_map_ref_source", lambda doc: True, quiet)
    mutate("지도 참조 — 이력 · 펜스도 본다", "_map_ref_skip_line", lambda doc, i: i <= doc.fm_end, quiet)
    mutate("지도 참조 — 바퀴 전도 운다", "_round_done", lambda entry: True, rnd)
    mutate("지도 참조 — 조각이 진입을 안 읽는다", "_design_entry", lambda path, docs_dir: path, rnd)
    mutate("지도 참조 — 소스 입구가 없다", "check_map_section_refs_src", lambda root, docs, targets: [], warn)
    mutate("지도 참조 — 판이 코드 표에 없다", "CODE_SINCE", {}, ed)

    # (66) 건너뛴 단계의 이유(SR-68 · DD-DS-14 · 대기열 `Q-385` · 2026-11-08) — 옛 결함이다:
    #      빈 저장소에서 12단계 중 7이 이유 없이 «건너뜀» 만 남겨 통과와 구별되지 않았다(2026-08-29).
    mutate("건너뜀 — 이유를 안 낸다", "skip_mark", lambda out: "건너뜀", "test_check_all.TestSkipReason")

    print()
    holes = [n for n, f in rows if not f]
    for name, f in rows:
        print(f"  {name:26} 실패 {f:>2}건  {'잡음' if f else '!! 못 잡음'}")
    print()
    if holes:
        print("🔴 못 잡은 뮤테이션이 있다 — 그 자리의 시험은 비어 있다:")
        for n in holes:
            print(f"     - {n}")
        return 1
    print(f"모든 뮤테이션({len(rows)}종)이 잡혔다.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
