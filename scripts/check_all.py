#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""문서 검사 셋을 «한 명령» 으로 돌린다 — 빠뜨릴 자리를 없앤다.

  python scripts/check_all.py [--root .]

**왜 묶는가** — `CLAUDE.md` §0 이 셋을 나란히 적어 두었는데 <!--tag:no_check,fixed-->
2026-08-04 에 «둘만» 도는 습관이 굳어 `check_change_contract` 가 여러 턴 빠졌다.
그 사이 진척서를 4회 고치는 동안 `Project_Task` 등재 3건이 밀렸고,
🔴 **변경 계약은 «미커밋» 변경만 보므로 커밋 뒤에는 되돌아가 잡을 수도 없다.**

세 검사가 «다른 것» 을 본다. 하나를 빼면 그 축이 통째로 안 보인다.

🔴 **순서에 뜻이 있다 — [doc-work §2.7]<!--r633340905776--> 이 정한 차례를 그대로 쓴다.**
   1·2 는 *"더 고칠 것이 있나"* 를 묻고 3 은 *"고친 것이 규격에 맞나"* 를 묻는다.
   **3 을 먼저 돌리면 뒤에 더 고치게 되어 두 번 돌린다.**

🔴 **그 차례는 «읽는 순서» 다 — 실행은 병렬이다** (2026-09-10 · `Works/check_parallelism`).
   단계끼리 서로의 결과를 읽지 않고 **전부 읽기 전용**이라, 동시에 돌려도 같은 것을 낸다.
   **출력과 요약은 위 차례 그대로** 내므로 사람이 읽는 순서는 달라지지 않는다.
   **실측(2026-09-10)**: 순차 128초 → 병렬 68초. 한 단계씩 돌리면 코어 32개 중 1개만 쓴다.
   비교·디버깅이 필요하면 `--serial` 로 종전 동작을 낸다.

  1) check_change_contract  파일 «사이» 의 약속        여기를 고쳤으면 저기도 봐라
  2) check_doc_staleness    문서가 «근거로 삼은 것»    그 근거가 바뀌었나
  3) check_docs             한 문서의 «상태»          서식 · frontmatter · 배치 · 가독성
                            + 경고가 «늘었나»          기준선 대조 ([SDD_RM §5.2]<!--r571050023468-->)
  4) gen_changelog_index    «생성물» 이 원본과 맞나    체계 변경이력 색인 (--check)
  15) gen_migration_table   이행표의 «빈 칸» 과 «끊김»    규격버전 이행표 (--check)
  10) gen_tags              Tag 사전이 실물과 맞나     documents/Tag.md (--check)
                            + 생성기가 고칠 몫이 남았나  파일 닻 · 링크 열쇠 (DD-TT-15)
  11) gen_works_index       Works 색인이 issue 와 맞나 documents/Works/README.md (--check)
  12) gen_traceability      사슬 집계가 사슬과 맞나  documents/Traceability.md (--check)
  17) gen_code_map_index    박제 지도 색인이 지도·코드와 맞나  Analysis/code_map/README.md (--check)
  18) gen_undecided         «미정» 목록이 설계 문서와 맞나  documents/metrics.md (--check)
  19) repo_plugin status    이 저장소 세션에 꾸러미가 켜지나  알리기만 한다 — 늘 통과(DD-RM-69)

🔴 `--update` 는 묶지 «않는다» — 신선도 기준선은 **문서를 읽고 고친 뒤에만** 갱신한다.
   묶으면 「거짓 신선」이 자동이 된다. 보고만 하고 갱신은 사람이 따로 부른다.

**4 를 «변경 계약» 에 두지 않은 이유 (2026-08-05)**
   변경 계약은 *"이것도 봐라"* 라고 **알릴** 뿐 어긋났는지는 모른다.
   색인은 생성물이라 **기계가 대조할 수 있다** — 알림보다 검증이 강하고 노이즈도 0 이다.
   `change_contract.common.yaml` 머리말이 *"규칙을 상상으로 늘리지 않는다 ·
   노이즈가 되는 순간 이 장치는 죽는다"* 라고 못 박은 것과 같은 판단이다.
   그 저장소에 색인이 없으면 4 는 **조용히 건너뛴다**(다른 프로젝트에는 이 파일이 없다).
"""

from __future__ import annotations

import argparse
import re
import shutil
import tempfile
import json
import os
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import display_language as DL  # noqa: E402 — 화면 문장은 사전에서 꺼낸다
from migration_table_path import TABLE_REL as MIGRATION_TABLE_REL  # noqa: E402 — 이행표 경로(DD-RM-86) · 표준 라이브러리만 — 생성기를 싣지 않는다

CHECKS = (                                  # 🔴 차례를 바꾸지 말 것 — [doc-work §2.7]<!--r633340905776-->
    ("1) 변경 계약", "check_change_contract.py", ["--root"]),
    # 🔴 여기만 `--all-roots` 를 «단계를 늘리지 않고» 켠다 — 신선도는 기준선이
    #    루트마다 파일로 갈리므로 대조를 잃지 않는다. 3단계(check_docs)는 반대라
    #    같은 옵션이 기준선 대조를 꺼서 8단계를 따로 두었다(Phase 85).
    ("2) 신선도", "check_doc_staleness.py", ["--all-roots", "--root"]),
    # 🔴 3 은 «배포된 자리» 도 함께 잰다 — 배포본에 닻이 남으면 알린다([SDD_RM §13]<!--r484801294454--> · DD-RM-11).
    #    작업공간을 못 찾으면 그 인자를 붙이지 않고, 검사는 그 판정을 조용히 건너뛴다.
    #    «후검증» 이다 — 배포하지 않은 자리에서 우는 것이 오히려 결함이다.
    ("3) 서식·규격", "check_docs.py", ["--root"]),
    ("4) 생성물 대조", "gen_changelog_index.py", ["--check", "--root"]),
    # 🔴 15 는 «생성물 대조» 계열이라 4 곁에 두지만 번호는 «끝» 을 받는다 (v8.189).
    #    4 뒤에 15 를 끼워 번호를 당기면 8~14 를 인용한 문서가 전부 어긋난다.
    #    이행표는 줄을 기계가 세우고 «칸» 을 사람이 채우므로, 빈 칸과 끊김을 함께 잰다(DD-DS-19).
    ("15) 이행표 대조", "gen_migration_table.py", ["--check", "--root"]),
    # 🔴 16 도 «생성물 대조» 계열이라 여기 두고 번호는 «끝» 을 받는다 (v8.246 · Q-297).
    #    `Project_Task.md` 의 «완료» 절을 구간 파일과 맞댄다 — 이 단계가 검사 D30 을 대체한다.
    #    D30 은 «항목 수» 만, 그것도 초기 구간을 빼고 쟀다([체계 §4.13.2]<!--r263143846134-->).
    ("16) 완료 색인", "gen_completed_index.py", ["--check", "--root"]),
    # 🔴 17 · 18 도 «생성물 대조» 계열이라 여기 두고 번호는 «끝» 을 받는다 (2026-11-04 · DD-DS-33 · DD-DS-34).
    #    17 은 박제 지도 색인 — 씨앗(`Analysis/code_map/README.md`)이 없는 저장소는 조용히 건너뛴다.
    #    18 은 «미정» 목록 — `metrics.md` 를 «자기» 생성기가 쓰는 저장소는 건너뛴다(그 생성기가 싣는다).
    #    견주기는 그 파일에 적힌 기준일로 하므로 날이 바뀌어도 표지가 같으면 조용하다.
    ("17) 지도 색인", "gen_code_map_index.py", ["--check", "--root"]),
    ("18) «미정» 목록", "gen_undecided.py", ["--check", "--root"]),
    # 🔴 19 는 «알리기만» 한다 — 표지가 있는 저장소에 꾸러미가 꺼져 있으면 한 줄을 내고 늘 통과로 끝난다
    #    ([DD-RM-69]<!--r701609159687--> · [SR-195]). 경고 기준선에 묶으면 사람이 일부러 끈 저장소가 늘 실패한다.
    ("19) 꾸러미 켜짐", "repo_plugin.py", ["status", "--root"]),
    # 🔴 5 는 «분할된 feature_task 가 있을 때만» 뜻이 있다 (v8.38 · [체계 §4.13.3]<!--r781179298565-->).
    #    아직 나뉘지 않았으면 대상 0 으로 조용히 통과한다 — 그래서 지금 넣어도 무해하다.
    #    빠뜨리면 Phase 파일을 고치고 색인을 안 돌린 상태가 «검사 없이» 지나간다.
    ("5) Phase 색인", "gen_work_task_index.py", ["--check", "--root"]),
    # 🔴 6 은 «문서가 아닌 자리» 를 본다 — skills/ 는 documents/ 밖이라 3 이 못 본다.
    #    실측(2026-08-13): 경고가 81 → 92 로 늘었는데 «늘었다» 를 아무도 못 봤다.
    #    기준선이 있으므로 평소에는 「늘지 않았다」 한 줄로 조용하다.
    ("6) skills 축", "check_docs.py", ["--docs", "skills", "--root"]),
    # 🔴 «7) 작업공간 축» 은 v8.169 에 회수됐다 — 재개 문서가 저장소 안으로 와
    #    3단계(주 축)가 그대로 받는다([체계 §2.4]<!--r531007037728--> · ADR-DS-0023).
    #    🔴 번호를 «당기지» 않는다 — 8~14 를 다시 매기면 그 번호를 인용한 문서가 전부 어긋난다.
    # 🔴 8 은 «흡수된 하위 저장소» 를 본다 — 3 은 root 의 documents/ 하나만 본다.
    #    실측(2026-08-15): triangle_game 을 3 으로만 재면 backend·hosting 의 문서
    #    89개가 통째로 빠진다(그 두 루트에서 W9 6건이 그렇게 숨어 있었다).
    #    🔴 «기준선이 없는 단계» 다 — --all-roots 는 루트마다 기준선이 갈려
    #       check_docs 가 대조를 끈다([SDD_RM §5.2]<!--r571050023468-->). 그래서 3 을 이것으로 «바꾸지» 않았다.
    #       바꾸면 「경고가 늘었나」를 통째로 잃는다.
    #    🔴 주 루트는 «빼고» 넘긴다(`--subroots-only` · 2026-11-13 · Q-240) — 3 이 이미 기준선과 함께 본다.
    #       실측: triangle_game 사본에서 8 의 27초 중 하위 루트 몫이 3.7초였다. 손으로 부르는 `--all-roots` 는 그대로다.
    ("8) 다중 루트", "check_docs.py", ["--all-roots", "--subroots-only", "--root"]),
    # 🔴 9 는 «흡수한 module 이 있을 때만» 뜻이 있다 (체계 §4.14.2 · v8.63).
    #    발췌는 이제 생성물이라 «옮겼나» 가 아니라 «최신인가» 를 묻는다 —
    #    이 단계가 검사 D7 을 대체한다. 빠뜨리면 그 감시가 통째로 사라진다.
    ("9) module 발췌", "gen_module_task.py", ["--check", "--root"]),
    # 🔴 10 은 «번호를 뒤에» 붙였다 — 4 옆이 논리적이나 끼워 넣으면 5~9 가 밀리고,
    #    바깥이 「check_all 4단계」처럼 «번호로» 인용한다(검사 D4 · [doc-work §2.7]<!--r633340905776-->).
    #    Tag 를 안 쓰는 저장소에서는 생성기가 조용히 0 으로 통과한다.
    ("10) Tag 사전", "gen_tags.py", ["--check", "--root"]),
    # 🔴 11 도 «뒤에» 붙였다 — 4 옆이 논리적이나 끼워 넣으면 5~10 이 밀린다.
    #    10 과 같은 근거다. `Works/README.md` 씨앗이 없는 저장소는 조용히 건너뛴다.
    ("11) Works 색인", "gen_works_index.py", ["--check", "--root"]),
    ("12) 사슬 집계", "gen_traceability.py", ["--check", "--root"]),
    # 🔴 14 는 «배포 조각» 을 본다 — profiles/ 는 documents/ 밖이라 3 이 못 본다.
    #    실측(2026-09-02 · ADR-0034): 축이 닫힌 동안 W9 가 11 → 16 으로 늘었다.
    #    아무도 고치지 않았는데 늘었다 — 알려 주는 것이 없었기 때문이다.
    # 🔴 «번호가 실행 순서와 어긋난다» — 13 은 회귀 시험이 갖고 있고 밀 수 없다.
    #    박제 ADR-0026 §과 Guide 변경이력이 이미 「13단계」로 인용한다(WP-21).
    #    그래서 10·11 과 같은 근거로 «뒤에» 붙이되, 실행은 무거운 13 앞에 둔다.
    ("14) 배포 조각 축", "check_docs.py", ["--docs", "profiles", "--root"]),
    # 🔴 20 은 «등록된 병렬 가지» 에서만 강제한다([SDD_RM §25]<!--r220421373998--> · DD-RM-79 · [SR-209]).
    #    장부가 없거나 병렬 가지가 아니면 «건너뜀» 이유와 함께 빠진다 — 통과와 구별된다(아래 LEDGER_STEP).
    ("20) 장부 대조", "number_ledger.py", ["check", "--root"]),
)
LEDGER_STEP = "20) 장부 대조"

# 🔴 단계 이름은 «열쇠» 이기도 하다 — 표(SKIP_IF_MISSING · STEP_SINCE …)와 시험이 그 글자로 잡는다.
#    그래서 열쇠는 그대로 두고 «화면에 보일 때만» 사전의 이름으로 바꾼다. 없는 열쇠는 그대로 낸다.
STEP_NAMES = {
    "1) 변경 계약": "check_all.step_contract",
    "2) 신선도": "check_all.step_staleness",
    "3) 서식·규격": "check_all.step_format",
    "4) 생성물 대조": "check_all.step_changelog",
    "15) 이행표 대조": "check_all.step_migration",
    "16) 완료 색인": "check_all.step_completed",
    "17) 지도 색인": "check_all.step_code_map",
    "18) «미정» 목록": "check_all.step_undecided",
    "19) 꾸러미 켜짐": "check_all.step_plugin",
    "5) Phase 색인": "check_all.step_phase",
    "6) skills 축": "check_all.step_skills",
    "8) 다중 루트": "check_all.step_multi_root",
    "9) module 발췌": "check_all.step_module",
    "10) Tag 사전": "check_all.step_tags",
    "11) Works 색인": "check_all.step_works",
    "12) 사슬 집계": "check_all.step_traceability",
    "13) 회귀 시험": "check_all.step_tests",
    "14) 배포 조각 축": "check_all.step_profiles",
    "20) 장부 대조": "check_all.step_ledger",
}


def shown(label: str) -> str:
    """단계 열쇠를 화면 이름으로 — 표시 언어를 따른다."""
    name = STEP_NAMES.get(label)
    return DL.t(name) if name else label

# 🔴 작업공간을 «배포 산출물» 로 찾는다 (v8.169).
#    종전 표지는 `session_handoff/` 였으나 그 폴더가 저장소 안으로 들어가 사라졌다.
#    부트스트랩은 작업공간 루트에 `CLAUDE.md` «와» `GEMINI.md` 를 «쌍» 으로 심는다 —
#    프로젝트는 `CLAUDE.md` 만 갖는다(실측 2026-09-03: 쌍은 작업공간 루트 하나뿐).
#    🔴 절대경로를 박지 않는다 — 장치마다 작업공간 위치가 다르다(요구 SR-10).
WORKSPACE_MARKS = ("CLAUDE.md", "GEMINI.md")


def find_workspace(start: Path) -> Path | None:
    """배포 쌍을 가진 가장 가까운 상위 디렉터리."""
    try:
        start = start.resolve()
    except OSError:
        return None
    for d in [start, *start.parents]:
        if all((d / m).is_file() for m in WORKSPACE_MARKS):
            return d
    return None


# 🔴 «배포된 자리» 를 함께 받는 단계 — 저장소 밖의 사본을 잰다([SDD_RM §13]<!--r484801294454-->).
#    7 과 달리 root 는 저장소 그대로다. 배포 자리만 인자로 더한다.
DEPLOY_STEPS = {"3) 서식·규격"}

# 🔴 «자기 축이 열린 폴더» 를 받는 단계 — 주 축이 그 자리를 두 번 판정하지 않게 한다
#    (2026-09-02 · Q-200 · ADR-0035). 실측: profiles/ 에 결함 하나를 심자
#    같은 D15 가 3단계와 14단계에 각각 떴다 — 축마다 기준선이 따로라 굳으면 둘 다 남는다.
AXIS_STEPS = {"3) 서식·규격"}


def axis_dirs() -> list[str]:
    """`--docs <X>` 로 열린 축의 폴더 이름들 — CHECKS 가 정본이다.

    🔴 목록을 «따로» 적지 않는다. 축을 열거나 닫으면 이 값이 저절로 따라온다 —
       리터럴을 두면 그때마다 두 벌을 사람이 맞춰야 하고, 한쪽만 고치면 갈라진다.
    🔴 주 축 자신(`--docs` 없는 3단계)은 여기 안 들어간다 — 뽑는 축이 `--docs` 뿐이다.
    """
    out = []
    for _label, _script, opts in CHECKS:
        if "--docs" in opts:
            out.append(opts[opts.index("--docs") + 1])
    return out

# «그 저장소에 그것이 있을 때만» 뜻이 있는 단계. 없으면 조용히 건너뛴다.
# 🔴 열쇠는 «스크립트» 가 아니라 «단계 이름» 이다 (2026-08-13) —
#    6 이 check_docs.py 를 두 번째로 쓰므로, 스크립트를 열쇠로 두면
#    skills/ 가 없는 저장소에서 3 까지 함께 건너뛴다. 단계 이름은 유일하다.
# 🔴 그 «없음» 이 seed 로 메워지나 (2026-08-29 · [SDD_DS §3.11]<!--r190707131827-->).
#    「해당 없음」과 「아직 안 갖췄다」를 가르는 것이 이 집합의 일이다 —
#    `skills/` 는 이 저장소의 것이라 남의 project 에는 «없는 것이 정상» 이다.
SEEDABLE = {"11) Works 색인", "12) 사슬 집계"}

# 🔴 회귀 시험은 «조건부» 다 (2026-08-29 · SR-73 · [SDD_RM §2.5]<!--r933993586605--> · DD-RM-21).
#    제약 둘이 부딪힌다 — 커밋 직전에 돌아야 하는데(SR-73) 묶음이 무거워지면
#    사람이 안 부른다([SDD_RM §3.11.1]<!--r507957193423--> 의 「20초」). 실측: 17.0s + 36.9s = 54.0s.
#    그래서 «그 대가가 값을 하는 작업» 에만 물린다 — 코드를 고친 작업 트리.
#    조건의 축은 변경 계약(1단계)과 «같다» — 미커밋 변경을 본다.
TEST_STEP = "13) 회귀 시험"

# 🔴 기준은 «코드인가» 가 아니라 «어느 시험이 무엇을 읽나» 다 (2026-08-29 · 곁가지).
#    처음엔 scripts·tests·hooks·adapters 넷만 두었는데, `test_integration` 이
#    배포 매트릭스(manifest.yaml)를 읽어 `skills/`·`commands/`·`agents/`·`profiles/`
#    의 실물과 배포본을 맞댄다. 그것들이 빠지면 **skill 을 새로 만든 그 커밋에서
#    13단계가 조용하다** — 2026-08-29 오전에 실제로 그 사고가 났고(doc-migrate 배포 누락)
#    오후에 넣은 이 단계가 그것을 «못 잡는» 상태였다.
#    🔴 확장자를 자리마다 다르게 둔다 — `skills/` 는 skill 폴더 안의 `.md` · `.py` · `.yaml` 이 입력이다
#       (`Q-462` · DD-RM-21 — 배포 해시 시험이 skill 폴더 안 파일을 읽는다 · 2026-11-17 에 꼴이 이 셋이다).
#       `skills/` 바로 아래 생성물(`.doc_warnings.json`)은 확장자로 걸러진다 — 기준선 갱신이 회귀를 부르지 않는다.
TEST_DIRS = {
    "scripts/": (".py",),
    "tests/": (".py",),
    "hooks/": (".py", ".json"),
    "adapters/": (".py", ".ps1"),
    "skills/": (".md", ".py", ".yaml"),  # test_integration — 배포 대상 집합 · 해시 대조(Q-462)
    "commands/": (".md",),        # 〃
    "agents/": (".md",),          # 〃 (codex TOML 로 변환된다)
    "profiles/": (".md", ".json"),  # 〃 — 플레이스홀더 잔존 검사
    "packaging/": (".json",),     # 〃
    "manifest.yaml": ("",),       # 🔴 «파일» 이다 — 매트릭스 자신
    "install/": (".ps1",),        # 배포기 — 시험이 그 선언을 읽는다
    "obsidian/": (".ts", ".json", ".mjs", ".js", ".css"),  # 형제 플러그인 — test_chain_review_plugin(DD-SK-13) · test_tag_peek_plugin(DD-TT-14 · 빌드 없는 main.js · styles.css)
}
#    🔴 4 는 여기 없다 — `documentation_system/` 은 «체계를 호스팅하는 저장소» 의 것이라
#       배포받는 project 에는 없는 것이 정상이다. seed 가 심지 않는다.

# 🔴 값의 꼴은 «정본이 어디인가» 로 가른다 (2026-12-05 · Q-564).
#    온전한 경로가 «표준 라이브러리만 쓰는 공유 상수 모듈» 에 있으면 그 상수를 쓴다 — 지금은 15 하나다.
#    나머지는 정본이 이 파일(6 · 14 의 축)이거나 생성기 안의 조각(4 · 11 · 12 · 16)이라 문자열로 둔다 —
#    생성기를 들여오면 이 묶음이 시작할 때 `gen_common` 까지 싣는다(지금은 하위 프로세스로만 부른다).
#    다른 경로가 공유 상수 모듈을 얻으면 그 행도 이 규칙으로 바꾼다.
SKIP_IF_MISSING = {
    "4) 생성물 대조": "documents/documentation_system/CHANGELOG.md",
    "6) skills 축": "skills",
    # 배포 조각을 가진 저장소가 아직 여기뿐이다 — 없으면 조용히 건너뛴다(ADR-0034).
    "14) 배포 조각 축": "profiles",
    # 씨앗이 «없으면» 그 저장소는 이 색인을 안 쓴다([체계 §4.8.9]<!--r837563644203-->).
    "11) Works 색인": "documents/Works/README.md",
    "12) 사슬 집계": "documents/Traceability.md",
    # 🔴 이행표는 «규격 저장소» 에만 있다 (2026-09-07) — 따르는 쪽은 «읽기만» 한다.
    #    없는 자리에서 울리면 그 저장소는 만들 수 없는 것을 요구받는다.
    "15) 이행표 대조": MIGRATION_TABLE_REL,
    # `Project_Task.md` 가 없는 저장소는 그 색인을 안 쓴다 — 생성기도 조용히 0 이다.
    "16) 완료 색인": "documents/Project_Task.md",
}

# 🔴 «경로» 가 아니라 «모양» 으로 대상을 찾는 단계 (`Q-250` · [SDD_DS §3.11]<!--r190707131827--> · 2026-09-14).
#    4단계는 규격 저장소의 고정 경로로 건너뛰었는데 그 단계가 부르는 생성기는
#    `Changelog/` + `CHANGELOG.md` 모양으로 찾는다 — 따르는 저장소에 그 모양을 두고
#    색인을 어긋나게 하자 생성기는 잡았고 이 묶음은 «해당 없음» 이었다(실측).
SHAPE_STEPS = {"4) 생성물 대조"}


def found_by_shape(label: str, root: Path) -> bool:
    """그 단계의 대상이 «모양» 으로 있나 — 생성기의 발견 규칙을 그대로 쓴다.

    🔴 저장소 이름으로 가르지 않는다 — 이름에 묶으면 그 저장소가 가진 성질이 이름에 묶인다.
    🔴 못 재면 «있다» 쪽이다 — 건너뛰는 쪽으로 깨지면 침묵이 된다(`has_subtree` 와 같다).
    """
    if label not in SHAPE_STEPS:
        return False
    try:
        import gen_changelog_index as G
        return bool(G.discover(root))
    except Exception:
        return True


def config_gaps(format_out: str) -> list[str]:
    """서식 단계 출력에서 `검사 D35` 가 짚은 자리를 뽑는다 (`Q-250` · [SDD_DS §3.11]<!--r190707131827-->).

    🔴 `D35` 는 경고라 종료 코드를 안 바꾸고 `--quiet` 는 본문을 숨긴다 —
       빈 project 에서 설정 셋이 빠진 채 요약이 «통과» 로 끝났다(2026-09-14 실측).
    🔴 `D35` 하나만 올린다 — 다른 경고까지 올리면 요약이 본문이 된다.
    🔴 래칫 줄(`🔴 [D35] … 0 → 2`)은 지적 묶음이 아니다 — 머리가 «두 칸 + 대괄호» 인 것만 본다.
    """
    out: list[str] = []
    inside = False
    for line in format_out.splitlines():
        if line.startswith("  ["):
            inside = line.startswith("  [D35]")
            continue
        if not inside:
            continue
        if not line.strip():
            inside = False
        elif line.startswith("     ") and not line.startswith("      "):
            out.append(line.strip())
    return out


# 흡수된 하위 저장소가 «없으면» 뜻이 없는 단계. 문서 루트가 하나뿐이라
# 3 단계와 «같은 것을 두 번» 보게 된다 — 조용히 건너뛴다(2026-08-15 사용자 결정).
SUBTREE_STEPS = {"8) 다중 루트", "9) module 발췌"}

# ── 판 거름 — 아직 밟지 않은 판의 단계 ([SDD_RM §5.9]<!--r731524318750--> · DD-RM-65) ──
#   값은 «이 단계가 지금 꼴로 서는 판» 하나다 — 새 단계와 생성물 꼴 변경을 한 값으로 받는다.
#   🔴 코드와 «같은 커밋» 에 적는다. 값은 변경로그에 있거나 바로 다음 판이다.
#   🔴 새 단계는 여기 적어야 들어온다 — 시험이 지금 단계 이름을 얼렸다.
STEP_SINCE = {
    "17) 지도 색인": "v8.279",
    "18) «미정» 목록": "v8.279",
    "19) 꾸러미 켜짐": "v8.289",
    "20) 장부 대조": "v8.299",
}
CRASH_MARK = "Traceback (most recent call last)"
#   🔴 `check_docs.report_held` 의 첫 줄을 읽는다 — 꼴을 바꾸면 함께 고친다.
# 🔴 `check_docs` 의 판 거름 줄은 언어와 무관한 표지로 찾는다 — 문장은 표시 언어를 따라 바뀐다
#    ([DD-RM-89]<!--r100471352443--> «다시 찾는 표지» · `check_docs.HELD_TAG`). 못 찾으면 거른 지적이 요약에서 빠져
#    통과로 보인다. 표지를 달기 전의 한국어 줄도 받는다(`HELD_LINE_OLD`).
# 🔴 `gen_tags` 의 거른 남은 몫도 같은 꼴로 읽는다(`gen_tags.HELD_TAG` · DD-TT-15) — 못 읽으면 그 단계가 «통과» 로 보인다.
HELD_LINE = re.compile(r"\[(?:check_docs|gen_tags):held count=(\d+) have=(v\d+\.\d+) early=(v\d+\.\d+)\]")
HELD_LINE_OLD = re.compile(r"\[판 거름\] 거른 지적 (\d+)건 · 이 저장소 (v\d+\.\d+) · 가장 이른 판 (v\d+\.\d+) 부터")


# 🔴 «없음» 은 저장소 역할에 따라 뜻이 갈린다 ([SR-97] (1) · 판정 차례는 [SDD_RM §14.3]<!--r717259728628-->).
#    배포받는 저장소에 그 축이 없는 것은 «정상» 이고, 규격 저장소에서 없는 것은
#    «옮겼거나 없어졌다» 다. 한쪽으로만 보면 전자는 매번 울고 후자는 통과와
#    구별되지 않는다 — 2026-09-08 까지 뒤엣것이었다.
def is_spec_repo(root: Path) -> bool:
    """규격 저장소인가 — 체계를 «호스팅하는» 쪽이다 ([SR-84]).

    🔴 판정을 `documentation_system/` 하나로 한다 — 그 폴더가 곧 규격 실물이고,
       `SKIP_IF_MISSING` 이 가리키는 것 대부분이 그 저장소의 것이다.
    """
    return (root / "documents" / "documentation_system").is_dir()


def root_editions(root: Path) -> list[tuple[Path, tuple[int, int]]] | None:
    """문서 루트마다 (경로, 판) — 거르지 않을 자리면 None ([SDD_RM §5.9]<!--r731524318750-->).

    🔴 규격 저장소는 거르지 않는다 — 코드와 판 커밋 사이에 자기 열쇠가 한 판 낮다.
    🔴 한 루트라도 판을 모르면 거르지 않는다([SR-91]<!--r920698034488-->).
    🔴 루트 판정과 판 읽기를 새로 짓지 않는다 — `edition_step` · `검사 D46` 과 같은 읽기다.
       «늦게» 부른다 — 지적 없는 묶음은 `check_docs` 를 읽을 일이 없다.
    """
    if is_spec_repo(root):
        return None
    from check_docs import doc_roots_or_self, root_edition  # noqa: PLC0415
    rows = []
    for r in doc_roots_or_self(root):
        n = root_edition(r)
        if n is None:
            return None
        rows.append((r, n))
    return rows


def crashed(out: str) -> bool:
    """검사기 자체가 죽었나 — 판과 무관한 결함이라 거르지 않는다.

    🔴 한계: 스스로 잡아 깔끔히 내는 깨짐은 못 가른다. 본문이 남으므로 사람이 본다.
    """
    return CRASH_MARK in (out or "")


def step_held(label: str, rc: int, out: str, rows) -> bool:
    """이 단계의 실패를 세지 않나 — 문서 루트 전부의 «가장 낮은» 판이 그 단계보다 낮을 때만.

    🔴 단계는 여러 루트를 함께 잰다 — 지적이 어느 루트 것인지 모른다. 그래서 가장 낮은 판이다.
    """
    since = STEP_SINCE.get(label)
    if not since or not rc or not rows or crashed(out):
        return False
    from check_docs import edition_num  # noqa: PLC0415
    return min(n for _, n in rows) < edition_num(since)


def _fmt_edition(n: tuple[int, int]) -> str:
    return f"v{n[0]}.{n[1]}"


def step_mark(label: str, rc: int, rows) -> str:
    """거른 단계의 요약 표지 — 🔴 `통과` 가 들면 안 된다([SR-189]<!--r928319159156-->)."""
    low = _fmt_edition(min(n for _, n in rows))
    return DL.t("check_all.step_held", rc=rc, low=low, since=STEP_SINCE[label])


def code_held(out: str) -> tuple[int, str, str] | None:
    """`check_docs` 가 거른 지적 — (건수, 이 저장소, 가장 이른 판). `--all-roots` 면 루트마다 나와 합친다."""
    hits = HELD_LINE.findall(out or "") or HELD_LINE_OLD.findall(out or "")
    if not hits:
        return None
    from check_docs import edition_num  # noqa: PLC0415
    return (sum(int(h[0]) for h in hits),
            min((h[1] for h in hits), key=edition_num),
            min((h[2] for h in hits), key=edition_num))


def code_mark(held: tuple[int, str, str]) -> str:
    """코드 층의 요약 표지 — 🔴 나머지가 통과여도 `통과` 를 쓰지 않는다([SR-189]<!--r928319159156-->)."""
    n, have, early = held
    return DL.t("check_all.code_held", count=n, have=have, early=early)


def skip_mark(out: str) -> str:
    """건너뛴 단계의 요약 표지 — «왜» 를 함께 낸다 (2026-08-29 · SR-68 · [SDD_DS §3.11]<!--r190707131827-->).

    🔴 이유 없는 건너뜀은 화면에서 통과와 구별되지 않는다 — 빈 저장소에서 12단계 중 7이 그렇게 사라졌다(실측).
    이유는 건너뛴 단계가 남긴 출력의 첫 줄이다 — «해당 없음» 과 «seed 를 심으면 살아난다» 를 그 줄이 가른다.
    """
    why = (out or "").strip().splitlines()
    return DL.t("check_all.skipped_why", why=why[0]) if why else DL.t("check_all.skipped")


def low_roots(root: Path, rows, sinces: list[str]) -> list[str]:
    """부른 루트 말고 판이 낮은 루트 — «그 루트를 밟은 뒤 여기서 다시 돌린다» 의 재료.

    🔴 module 회차는 위 루트를 안 본다 — 위 루트의 단계가 온전히 도는 때는 모든 루트를 밟은 뒤뿐이다.
    """
    from check_docs import edition_num  # noqa: PLC0415
    top = max((edition_num(s) for s in sinces), default=None)
    if top is None or not rows:
        return []
    return [f"{r.relative_to(root).as_posix()} ({_fmt_edition(n)})"
            for r, n in rows if r.resolve() != root.resolve() and n < top]


def has_subtree(root: Path) -> bool:
    """`git subtree add` 가 남긴 트레일러가 있나.

    🔴 «문서 루트가 여럿인가» 를 직접 세지 않는다 — 그 판정은 check_docs 의
       `find_doc_roots` 가 갖고, 여기서 다시 구현하면 두 벌이 되어 갈라진다.
       트레일러는 «여기부터 남의 저장소다» 를 말하므로 근사로 충분하다.
    🔴 실패하면 «있다» 쪽으로 기운다 — 건너뛰는 쪽으로 깨지면 침묵이 된다(SR-27).
    """
    try:
        p = subprocess.run(["git", "log", "--grep=git-subtree-dir", "--format=%H", "-1"],
                           cwd=str(root), capture_output=True, text=True, timeout=10)
    except Exception:
        return True
    return bool(p.stdout.strip())


def code_changed(root: Path) -> list[str]:
    """미커밋 변경 중 «코드» 인 것 — 없으면 회귀를 돌리지 않는다 (SR-73 · [SDD_RM §2.5]<!--r933993586605-->).

    🔴 커밋된 것은 안 본다 — 1단계(변경 계약)와 «같은 축» 이다. 값을 하는 자리가
       커밋 직전이고 그 순간에는 반드시 미커밋 변경이 있다.
    🔴 실패하면 «돈다» 쪽으로 기운다 — 안 도는 쪽으로 깨지면 침묵이 된다(SR-27).
    """
    try:
        p = subprocess.run(["git", "status", "--porcelain", "--untracked-files=all"],
                           cwd=str(root), capture_output=True, text=True,
                           encoding="utf-8", errors="replace", timeout=20)
    except Exception:
        return ["(git 을 못 읽었다)"]
    if p.returncode != 0:
        return ["(git 저장소가 아니다)"]
    hit = []
    for line in p.stdout.splitlines():
        rel = line[3:].split(" -> ")[-1].strip().strip('"')
        for prefix, exts in TEST_DIRS.items():
            if rel.startswith(prefix) and any(rel.endswith(e) for e in exts):
                hit.append(rel)
                break
    return hit


# 🔴 조각 수의 상한 — 조각마다 pytest 가 새로 뜨는 값(대략 1초)이 있어
#    무한정 늘리면 그 값이 이득을 먹는다. 실측(2026-09-10)에서 8 이면 충분했다.
TEST_SHARDS_MAX = 8
SHARDS_ENV = "CHECK_ALL_TEST_SHARDS"  # 조각에 넘기는 조각 수 — 2 이상이면 «나란히 돈다»
SHARD_GAP = chr(10) * 2          # 조각 출력 사이의 빈 줄
TALLY = re.compile(r"(\d+) (passed|failed|skipped|xfailed|xpassed|error(?:s)?)")


def test_files(root: str) -> list[str]:
    """`tests/` 의 시험 파일 — 조각을 나누는 단위다.

    🔴 `test_*.py` 만 센다 — `helpers.py`·`mutate.py` 는 수집 대상이 아니다.
    """
    d = Path(root) / "tests"
    return sorted(str(f.relative_to(root)).replace("\\", "/")
                  for f in d.glob("test_*.py"))


TEST_PYTHON_KEY = "test_python"     # `.doccheck.json` 의 열쇠 — 회귀 시험의 실행 환경([DD-RM-78]<!--r116480448600-->)
RESOLVE_PY = "import sys; print(sys.executable)"


def test_python(root: Path) -> tuple[str | None, str]:
    """회귀 시험을 돌릴 python 실행 파일 — (경로, 못 풀었으면 그 이유) ([DD-RM-78]<!--r116480448600--> · SR-205).

    `.doccheck.json` 에 `test_python`(명령의 앞부분 목록)이 없으면 이 묶음을 띄운 python 이다.
    있으면 그 명령으로 «한 번» 실행 파일을 풀고 조각은 그 실행 파일로 띄운다.

    🔴 감싸개 명령(`conda run` 꼴)을 조각마다 부르지 «않는다» — 동시에 여럿 띄우면 같은 이름의
       임시 파일을 두고 부딪쳐 한 조각만 산다(2026-11-14 측정 — 2 · 4 · 8 조각 모두).
    🔴 알려진 한계(2026-11-14): 풀어 둔 실행 파일로 직접 띄우면 환경을 활성화하지 않는다 —
       활성화가 넣던 실행 경로(`Library\\bin` 꼴)가 빠진다.
    """
    try:
        cfg = json.loads((root / ".doccheck.json").read_text(encoding="utf-8"))
    except (OSError, ValueError):
        cfg = {}
    head = cfg.get(TEST_PYTHON_KEY) if isinstance(cfg, dict) else None
    if not head:
        return sys.executable, ""
    if not (isinstance(head, list) and all(isinstance(x, str) and x for x in head)):
        return None, DL.t("check_all.test_python_not_list", key=TEST_PYTHON_KEY)
    try:
        p = subprocess.run([*head, "-c", RESOLVE_PY], cwd=root, capture_output=True,
                           text=True, encoding="utf-8", errors="replace", timeout=120)
    except (OSError, subprocess.TimeoutExpired) as e:
        return None, DL.t("check_all.test_python_exc", key=TEST_PYTHON_KEY, error=e.__class__.__name__)
    lines = [ln.strip() for ln in (p.stdout or "").splitlines() if ln.strip()]
    exe = lines[-1] if lines else ""
    if p.returncode != 0 or not exe or not Path(exe).is_file():
        err = ((p.stderr or "").strip().splitlines() or [""])[-1][:160]
        return None, (DL.t("check_all.test_python_rc_err", key=TEST_PYTHON_KEY, rc=p.returncode, err=err)
                      if err else DL.t("check_all.test_python_rc", key=TEST_PYTHON_KEY, rc=p.returncode))
    return exe, ""


def run_tests(root: str) -> tuple[str, int, str]:
    """`pytest` — 시험 파일을 «조각으로 나눠 동시에» 돌린다 (2026-09-10).

    🔴 `pytest-xdist` 를 쓰지 «않는다» — 이 저장소는 **의존성을 선언하지 않고**(PyYAML 은 변경 계약 도구가 쓰며 없으면 그 도구가 알리고 멈춘다)
       `check_all` 은 다른 project 에서도 불린다([doc-work §2.7]<!--r633340905776-->). 하나를 들이면
       그 저장소 전부가 그것을 갖춰야 하고, 안 갖춘 곳에서는 이 단계가 죽는다.
       표준 라이브러리로 같은 것을 얻으므로 그 대가를 치를 이유가 없다.

    🔴 `-p no:cacheprovider` 가 «필수» 다 — 조각들이 `.pytest_cache` 를
       동시에 쓰면 다툰다. 캐시는 이 자리에서 쓰이지도 않는다.

    경위: `Works/check_parallelism` Phase C
    """
    py, why = test_python(Path(root))
    if py is None:
        # 🔴 «실패» 로 세지 않고 이유를 낸다 — 장치에 환경이 없는 것은 받는 쪽이 고칠 회귀가 아니다
        #    ([DD-RM-78]<!--r116480448600--> · SR-205 · 경보양 (2)).
        return TEST_STEP, None, why
    files = test_files(root)
    # 🔴 조각마다 따로 쓰는 임시 폴더 — 시험 도구의 사용자 임시 폴더를 함께 쓰지 않는다([DD-RM-21]<!--r933993586605--> · Q-539 (3)).
    #    함께 쓰면 먼저 끝난 쪽이 오래된 임시 폴더를 정리하며 다른 쪽이 쓰던 것을 건드려,
    #    정리 경고가 한쪽에만 붙었다(2026-11-30 · 공개본 관문 — 두 회귀가 같은 장치에서 함께 돌았다).
    base_tmp = Path(tempfile.mkdtemp(prefix="check_all_tests_"))
    try:
        return _run_test_shards(root, py, files, base_tmp)
    finally:
        shutil.rmtree(base_tmp, ignore_errors=True)


def _run_test_shards(root: str, py: str, files: list[str], base_tmp: Path) -> tuple[str, int, str]:
    """조각을 나눠 돌린다 — `run_tests` 의 몸통. 조각 `k` 는 `<base_tmp>/s<k>` 를 임시 폴더로 쓴다."""
    if len(files) < 2:                      # 조각을 나눌 것이 없다 — 종전대로
        p = subprocess.run([py, "-m", "pytest", "tests", "-q", f"--basetemp={base_tmp / 's0'}"],
                           cwd=root, capture_output=True, text=True,
                           encoding="utf-8", errors="replace")
        return TEST_STEP, p.returncode, (p.stdout or "") + (p.stderr or "")

    n = min(TEST_SHARDS_MAX, len(files))
    # 🔴 라운드로빈으로 나눈다 — 파일 크기가 고르지 않아 앞뒤로 자르면 한 조각만 길어진다.
    shards = [files[i::n] for i in range(n)]

    # 조각에 «나란히 돈다» 를 알린다 — 시간 «기록» 이 그때만 건너뛴다(tag-peek timing_gate.js).
    #    2026-12-01 부터 시간은 판정하지 않는다(Q-539 (1) · [DD-TT-14]<!--r678006650716-->) — 나란히면 값이 뜻이 없어 남기지도 않는다.
    env = {**os.environ, SHARDS_ENV: str(n)}

    def one(k: int, shard: list[str]) -> tuple[int, str]:
        p = subprocess.run([py, "-m", "pytest", *shard, "-q",
                            "-p", "no:cacheprovider", f"--basetemp={base_tmp / f's{k}'}"],
                           cwd=root, env=env, capture_output=True, text=True,
                           encoding="utf-8", errors="replace")
        return p.returncode, (p.stdout or "") + (p.stderr or "")

    with ThreadPoolExecutor(max_workers=n) as ex:
        got = list(ex.map(one, range(n), shards))

    rc = max(r for r, _ in got)
    tally: dict[str, int] = {}
    for _, out in got:
        for num, kind in TALLY.findall(out):
            tally[kind] = tally.get(kind, 0) + int(num)
    line = " · ".join(f"{v} {k}" for k, v in sorted(tally.items())) or DL.t("check_all.tally_none")
    head = DL.t("check_all.shards", count=n, tally=line)

    # 🔴 통과하면 «합계 한 줄» 만 낸다 — 조각마다 점 무더기를 내면 화면이 여덟 배가 된다.
    #    깨진 조각은 «전문» 을 낸다. 어느 조각인지 몰라 다시 돌리는 일이 없게 한다.
    if rc == 0:
        return TEST_STEP, rc, head
    bad = SHARD_GAP.join(out.rstrip() for r, out in got if r != 0)
    return TEST_STEP, rc, head + SHARD_GAP + bad


def run_one(label: str, script: str, args: list[str], root: str) -> tuple[str, int, str]:
    cmd = [sys.executable, str(HERE / script)] + args + [root]
    p = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")
    return label, p.returncode, (p.stdout or "") + (p.stderr or "")


def main() -> int:
    DL.bind_from_argv()  # 도움말도 표시 언어로 — 만들기 «전» 에 묶는다(DD-RM-88)
    ap = argparse.ArgumentParser(description=DL.t("check_all.help.description"))
    ap.add_argument("--root", default=".", help=DL.t("check_all.help.root"))
    ap.add_argument("--quiet", action="store_true", help=DL.t("check_all.help.quiet"))
    ap.add_argument("--serial", action="store_true",
                    help=DL.t("check_all.help.serial"))
    # 🔴 부르는 쪽이 «늘 돌라» 고 고를 수 있다 — 기본은 그대로(코드가 바뀐 때만)다([DD-RM-21]<!--r933993586605--> · Q-539 (3)).
    #    공개본 자체 관문이 변경 없는 clone 에서 회귀를 돌아야 해 조각 실행을 따로 지었다(2026-12-01 까지).
    ap.add_argument("--tests", action="store_true", help=DL.t("check_all.help.tests"))
    args = ap.parse_args()
    DL.bind(Path(args.root).resolve())

    ws = find_workspace(Path(args.root))
    # 🔴 «자리» 를 먼저 잡고 결과를 그 자리에 꽂는다 — 끝난 순서와 무관하게
    #    출력이 CHECKS 차례를 지킨다. 13단계 몫으로 한 칸을 더 둔다.
    slots: list[tuple[str, int | None, str] | None] = [None] * (len(CHECKS) + 1)
    jobs: list[tuple[int, str, str, list[str], str]] = []
    for idx, (label, script, opts) in enumerate(CHECKS):
        if not (HERE / script).is_file():
            slots[idx] = (label, None, DL.t("check_all.script_missing", script=script))
            continue
        root = args.root
        need = SKIP_IF_MISSING.get(label)
        if need and not (Path(root) / need).exists():
            if is_spec_repo(Path(root)):
                # 🔴 규격 저장소에는 그것이 «있어야 한다» — 없으면 개명·이동이다.
                #    건너뛰면 그 단계가 꺼진 것과 통과가 화면에서 같아진다 ([SR-97]).
                slots[idx] = (label, 1, DL.t("check_all.spec_missing", need=need))
                continue
            if not found_by_shape(label, Path(root)):
                why = DL.t("check_all.missing_seedable" if label in SEEDABLE
                           else "check_all.missing_na", need=need)
                slots[idx] = (label, None, why)
                continue
            # 🔴 그 모양이 다른 자리에 있으면 «돈다» — 생성기가 찾는 대상이 곧 이 단계의 대상이다
        if label == LEDGER_STEP:
            # 🔴 장부를 안 쓰거나 병렬 가지가 아니면 «건너뜀» 이다 — 통과로 읽히지 않게 이유를 남긴다
            #    ([SDD_RM §25]<!--r220421373998--> 25.4 · 못 보면 통과로 세지 않는다).
            try:
                from number_ledger import skip_reason  # noqa: PLC0415
                why = skip_reason(Path(root).resolve())
            except Exception as e:                 # noqa: BLE001 — 판정을 못 하면 이유와 함께 건너뛴다
                why = DL.t("check_all.ledger_judge_failed", error=e)
            if why:
                slots[idx] = (label, None, why)
                continue
        if label in SUBTREE_STEPS and not has_subtree(Path(root)):
            slots[idx] = (label, None, DL.t("check_all.no_subtree"))
            continue
        if label in DEPLOY_STEPS and ws is not None:
            opts = ["--deploy-root", str(ws), *opts]
        if label in AXIS_STEPS:
            # 🔴 «그 폴더가 실재할 때만» 넘긴다 — 없는 이름을 주면 인자만 길어진다
            live = [d for d in axis_dirs() if (Path(root) / d).is_dir()]
            if live:
                opts = ["--axis-dirs", *live, *opts]
        jobs.append((idx, label, script, opts, root))

    # 🔴 13단계는 «스크립트가 아니라 pytest» 라 CHECKS 루프 밖이다 — 코드의 갈래이고 설계가 정한 말이 아니다([SDD_RM §2.5]<!--r933993586605--> 는 차례와 «코드가 바뀐 때만» 을 정한다).
    #    자리는 마지막이다 — 앞 열둘이 문서를 보고, 이것만 «코드» 를 본다.
    #    🔴 그러나 실행은 «함께 던진다» (2026-09-10) — 이것이 가장 무거워
    #       뒤에 붙여 두면 나머지 열넷이 그 시간 안에 숨지 못한다.
    #       요약에서의 자리는 그대로 마지막이다.
    test_idx = len(CHECKS)
    run_test = False
    if not (Path(args.root) / "tests").is_dir():
        slots[test_idx] = (TEST_STEP, None, DL.t("check_all.no_tests"))
    else:
        touched = args.tests or code_changed(Path(args.root))
        if not touched:
            slots[test_idx] = (TEST_STEP, None, DL.t("check_all.no_code_change"))
        else:
            run_test = True

    if args.serial:
        for idx, label, script, opts, root in jobs:
            slots[idx] = run_one(label, script, opts, root)
        if run_test:
            slots[test_idx] = run_tests(args.root)
    else:
        # 🔴 스레드로 충분하다 — 각 단계가 이미 «별 프로세스» 라 여기서 하는 일은
        #    그것이 끝나기를 기다리는 것뿐이다. 프로세스 풀을 쓰면 인자를 절이는
        #    비용만 더 든다.
        with ThreadPoolExecutor(max_workers=max(len(jobs) + 1, 2)) as ex:
            futs = {ex.submit(run_one, label, script, opts, root): idx
                    for idx, label, script, opts, root in jobs}
            if run_test:
                futs[ex.submit(run_tests, args.root)] = test_idx
            for f in as_completed(futs):
                slots[futs[f]] = f.result()

    # 🔴 자리 순서 그대로 거둔다 — 건너뛴 칸은 빠지고 «차례» 는 남는다.
    results = [s for s in slots if s is not None]

    for label, rc, out in results:
        if not args.quiet and out.strip():
            print(f"\n{'=' * 8} {shown(label)} {'=' * 8}")
            print(out.rstrip())

    print()
    print(DL.t("check_all.summary_head"))
    worst = 0
    here = Path(args.root).resolve()
    rows: list | None = None                 # 판 거름 — 지적이 난 단계가 있을 때만 읽는다
    rows_read = False
    held_rows: list[str] = []
    held_sinces: list[str] = []
    for label, rc, out in results:
        code = code_held(out) if rc is not None else None
        if rc and label in STEP_SINCE and not rows_read:
            rows, rows_read = root_editions(here), True
        if rc is None:
            mark = skip_mark(out)             # 🔴 «왜» 를 함께 낸다 — SR-68
        elif rc == 0:
            mark = code_mark(code) if code else DL.t("check_all.pass")
            if code:
                held_rows.append(f"{shown(label)} — {mark}")
        elif step_held(label, rc, out, rows):
            mark = step_mark(label, rc, rows)
            held_rows.append(f"{shown(label)} — {mark}")
            held_sinces.append(STEP_SINCE[label])
        else:
            mark = (DL.t("check_all.findings_held", rc=rc, count=code[0]) if code
                    else DL.t("check_all.findings", rc=rc))
            worst = max(worst, rc)
            if code:
                held_rows.append(f"{shown(label)} — {code_mark(code)}")
        print(f"  {shown(label):<13} {mark}")

    # 🔴 경고로 숨은 «아직 안 갖췄다» 를 요약에 올린다 (`Q-250` · [SDD_DS §3.11]<!--r190707131827-->).
    fmt = next((o for lb, _, o in results if lb == "3) 서식·규격"), "") or ""
    gaps = config_gaps(fmt)
    if gaps:
        print()
        print(DL.t("check_all.d35_gaps", count=len(gaps), items=" · ".join(gaps)))
        print(DL.t("check_all.d35_hint"))

    # 🔴 끝 블록 — 거른 것을 통과로 읽지 않게 한다 ([SR-189]<!--r928319159156--> · [SDD_RM §5.9]<!--r731524318750-->).
    if held_rows:
        print()
        print(DL.t("check_all.held_head", count=len(held_rows)))
        for line in held_rows:
            print(f"     {line}")
        print(DL.t("check_all.held_next", root=args.root))
        low = low_roots(here, rows, held_sinces)
        if low:
            print(DL.t("check_all.low_roots", roots=" · ".join(low)))

    print()
    print(DL.t("check_all.baseline_note"))
    # 🔴 전량 --update 를 권하지 않는다 (2026-09-26) — 읽은 쌍만 찍는 부분 갱신과 반대였다.
    print(DL.t("check_all.baseline_staleness"))
    print(DL.t("check_all.baseline_warnings"))
    print(DL.t("check_all.baseline_unread"))
    return worst


if __name__ == "__main__":
    raise SystemExit(main())
