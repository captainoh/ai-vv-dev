#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""문서 서식·정합성 검사기 (공용).

명세: ai_agent_skills/documents/Works/skillization/work_plan.md — [skillization 계획서 §4]<!--r511337892158-->
규칙: ai_agent_skills/documents/documentation_system/ — 🔴 한 파일이 아니다 (2026-08-30 정정)
  [체계 §5.1.1]<!--r561244327749--> 머리글 · [체계 §5.9]<!--r333758366061--> 상위 링크                             050_format.md
  [체계 §5.2]<!--r703342184161--> frontmatter                                              053_frontmatter.md
  [체계 §5.3.1]<!--r813540782699--> Tag                                                     052_reference.md
  체계 §5.6 검사 목록 · [체계 §5.6.1]<!--r337233200915--> 골격과 사건 트리거                      051_checks.md
  [체계 §6.2]<!--r311804512308--> 구역별 수명주기 · [체계 §6.3]<!--r667619027834--> 정정 · [체계 §6.4]<!--r612884306329--> 손댈 때 함께       060_lifecycle.md
  🔴 번호는 «체계 §N» 꼴로 적는다 (2026-09-14) — 그 꼴이어야 검사 R3 가 죽은 절을 짚는다.
     파일 이름 뒤에 번호를 붙였더니 R3 가 못 읽어, 파일 분할(v8.0) 뒤에도 옛 번호가 조용히 남았다.

  E1  고아 표 행          표가 끊겨 파이프가 글자 그대로 찍힌다
  E2  안 닫힌 코드블록     뒷부분이 통째로 코드로 렌더된다
  E3  깨진 상대 링크·앵커   클릭해도 열리지 않는다 · 앵커는 제목이 바뀌면 조용히 깨진다 ([체계 §5.3.1]<!--r813540782699-->)
  W1  표 칸 수 불일치      내용이 한 칸씩 밀린다
  W2  모호 폭 문자         뷰어마다 폭이 갈린다 ([체계 §1.1]<!--r157026667174-->)
  W3  골격 문서            사슬은 이어졌으나 내용이 비었다 ([체계 §5.6.1]<!--r337233200915-->)
  W4  closed 누락          종료된 issue 인데 status 가 closed 가 아니다 ([체계 §5.2.1]<!--r497268568364-->)
  W5  볼드 과다            전부 강조하면 강조가 사라진다 (작업 원칙 WP-28)
  W6  폭 초과              접힌 줄은 들여쓰기를 잃어 계층이 끊긴다 (작업 원칙 WP-28)
  W7  표 열 과다           100칸에서 열이 많으면 셀 안에서 다시 접힌다 (작업 원칙 WP-28)
  R1  표지 없는 지칭어      번호·기호가 어느 계열인지 알 수 없다 (작업 원칙 WP-29)
  R2  가리키는 절이 없다    표지는 맞는데 그 문서에 그 절이 없다 ([체계 §5.3.1]<!--r813540782699-->) — E3 는 파일까지만 본다
  R4  없는 코드 심볼       문서가 «지금 있는 것처럼» 적은 이름이 코드에 없다 (SR-46)
  L1  type ↔ 폴더 불일치   수명주기를 type 에서 유도하므로 뒤바뀐다 ([체계 §5.2.2]<!--r724679467044-->)
  L2  상위 링크 표기 누락   계획서·사슬 문서·phase 가 셋 중 하나를 안 밝혔다 ([체계 §5.9]<!--r333758366061--> · v8.160)
  L3  정정 배너 누락       status: corrected 인데 배너가 없다 ([체계 §6.3]<!--r667619027834-->)
  F1  frontmatter 누락     type·updated·status
  F2  status 규격 밖       [체계 §5.2.1]<!--r497268568364--> 목록 밖의 값
  F3  frontmatter 필드 규격 밖  [체계 §5.2]<!--r703342184161--> 목록 밖의 «키» (F2 는 값만 본다)
  D1  빈 폴더              [체계 §2.1]<!--r675127520621--> 이 금지

  🔴 위는 «맏이들» 이다 — 전량이 아니다 (2026-08-30 정정).
     정본은 `CODE_ORDER` 이고 설명은 `CODE_DESC` 가 갖는다. 규격은 체계 §5.6(`051_checks.md`)이다.
     여기 전량을 적으면 코드가 늘 때마다 이 목록이 낡는다 — 실제로 그렇게 낡았다.

수명주기 판정 (v7.12 · [체계 §5.2.2]<!--r724679467044-->):
  경로 문자열이 아니라 **type + status** 로 판정한다.
  경로에는 종료 여부가 적혀 있지 않아, 종료된 Works/ 계획서를 갱신형으로 오판했다.
  2026-07-30 실측 — W2 48건 중 17건(35%)이 그 오탐이었다.

  한계 — 구역 단위([체계 §6.2]<!--r311804512308-->)는 아직 문서 단위로 근사한다.
  누적형 문서의 '머리글 표'(갱신 구역)는 검사에서 빠진다. 작은 구역이라 감수한다.

설계 원칙 ([skillization 계획서 §4.2]<!--r196404732546-->):
  오탐이 이 스크립트의 최대 적이다. 과잉 보고는 경고를 죽이고,
  더 나쁘게는 '잘못된 수정'을 부른다.
  그래서 "애매하면 보고하지 않는다"가 아니라 **"애매한 이유를 함께 보고한다"**.

읽기 전용이다. --fix 는 없다.
  근거: 자동으로 채우면 근거 없는 값(예: 오늘 날짜)이 들어간다. 명세 8.
"""

from __future__ import annotations

import argparse
import datetime
import json
import os
import re
import subprocess
import sys
import unicodedata
import contextlib
from concurrent.futures import ProcessPoolExecutor   # 명령줄 입구의 흩기(`run_scattered`) — 시험이 바꿔 끼운다
from collections.abc import Mapping
from dataclasses import dataclass, field, replace
from functools import lru_cache
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from struct_words import GLOSS, strip_gloss  # noqa: E402 — 구조 낱말의 병기를 떼고 견준다(DD-RM-59)
import struct_words as SW  # noqa: E402 — 구조 낱말은 표에서 고른다(DD-RM-91)
# 문서 루트를 훑는 자리는 비밀 등급 폴더를 빼고 훑는다(DD-RM-61) — 자리마다 거르지 않는다
from doc_scope import is_secret, read_policy, secret_link_target  # noqa: E402
from doc_scope import iter_docs as _walk_docs  # noqa: E402 — 이 모듈은 아래 `iter_docs` 로 감싸 쓴다(한 실행 캐시)
import device_config  # noqa: E402 — 장치 설정을 찾는 함수 «하나»(DD-RM-77)
import display_language as DL  # noqa: E402 — 지적 · 화면 문장은 사전에서 꺼낸다(DD-RM-89)
from migration_table_path import TABLE_REL as MIGRATION_TABLE_REL  # noqa: E402 — 이행표 경로(DD-RM-86) · 생성기에서 들여오지 않는다(gen_common 경계)

# ── [체계 §5.2.1]<!--r497268568364--> status 전체 목록 ───────────────────────────────
VALID_STATUS = {
    "draft", "reviewed", "stale", "skeleton",
    "accepted", "proposed", "superseded",
    "closed", "corrected",          # `withdrawn` 은 v8.58 이 삭제했다 (사용 0건)
}
REQUIRED_FM = ("type", "updated", "status")

# ── CLI 규격 frontmatter 를 쓰는 파일 — 문서 체계 규격이 «적용되지 않는다» ──
#   (2026-08-08 · Phase 58). SKILL.md 는 AI CLI 로더가 읽는 산출물이고
#   name·description 이 그 규격이다(`version` 은 2026-08-29 에 회수됐다 — `ADR-0024`).
#   type·updated·status 를 요구하면
#   🔴 «CLI 가 못 읽는 것» 을 강요하게 된다 — 규격이 둘인 것이지 위반이 아니다.
#   실측: --docs skills 에서 F1 33 + F3 30 = 오탐 63건(전체의 45%).
#
#   🔴 판정을 «이름» 에서 «모양» 으로 옮겼다 (2026-09-02 · Q-81).
#      이름으로 걸면 같은 규격을 쓰는 다른 산출물이 못 들어온다 —
#      `profiles/claude/output-styles/*.md` 가 그 자리이고, 그 탓에 그 폴더는
#      검사 축을 열 수 없어 서식이 흘렀다(W9 11 → 16 · 2026-08-21 → 09-02).
#      🔴 폴더로 넓히는 것은 «여전히» 금지다 — `references/` 아래가 통째로 침묵한다.
#         2026-08-14 에 넓히려다 그 시험(`test_sibling_md_is_not_exempt`)에 걸려 되돌렸다.
#         모양은 그 시험을 통과한다 — 옆 파일은 CLI 규격을 쓰지 않기 때문이다.
CLI_SPEC_KEYS = ("name", "description")
DOCS_HOME = "documents"          # 문서 규격이 «서는» 축 — 그 안에서는 모양 면제를 걸지 않는다


def _is_cli_spec(doc: "Doc") -> bool:
    """AI CLI 로더가 읽는 frontmatter 인가 — `name`·`description` 이 있고 `type` 이 없다.

    🔴 `documents/` 안에서는 «언제나 False» 다. 면제에 폴더 구분이 없으면
       문서가 `type` 을 빼고 `name`·`description` 을 쓰는 것만으로 F1·F3·F4 가
       통째로 조용해진다 — 검사가 지키려던 바로 그 자리다.
    """
    if doc.rel.split("/", 1)[0] == DOCS_HOME:
        return False
    fm = doc.frontmatter
    return "type" not in fm and all(k in fm for k in CLI_SPEC_KEYS)

# ── [체계 §5.2]<!--r703342184161--> frontmatter 필드 전체 목록 (F3) ──────────────────
#   F2 는 status 의 '값'만 본다. 키를 안 보면 규격 밖 필드가 조용히 늘어난다.
#   2026-07-30 실측: lifecycle(중복 2건) · relates(미등재 6건) 이 그렇게 쌓여 있었다.
VALID_FIELDS = {
    "type", "updated", "status", "source", "id",
    # 🔴 «무엇의» 진입점인가 — `type` 과 축이 다르다 ([체계 §5.2]<!--r703342184161--> · v8.181 · ADR-DS-0028).
    #    값은 `file`(자기 폴더) · `directory`(옆 폴더). 없으면 진입점이 «아니다» —
    #    `none` 을 두지 않는 것이 규격이다(적으면 부착이 76 → 2,674건).
    "entrypoint",
    "implements", "verifies", "verdict",
    # 🔴 `session` 은 회수됐다 ([체계 §2.4]<!--r531007037728--> · v8.169) — 재개 문서가 저장소 안으로 와서
    #    폴더가 곧 프로젝트다. 매칭 키가 필요 없고, 남기면 규격 밖 필드다(2026-09-14 걷음).
    "supersedes", "relates", "generated_by",
    # 🔴 «발췌 대상» — gen_module_task.py 가 읽는다 ([체계 §5.2]<!--r703342184161--> · v8.167).
    #    규격에 없던 동안 쓰면 F3 이 울고 안 쓰면 발췌가 안 서는 딜레마였다.
    "modules",
    # 🔴 «파일 닻» — 기계가 심는 유일한 필드다 ([체계 §5.3.1]<!--r813540782699--> · ADR-DS-0021).
    #    자리가 종류를 정한다: frontmatter 면 파일 닻, 본문이면 절 닻이다.
    "tag",
    # 🔴 박제 지도의 두 필드 ([체계 §5.2]<!--r703342184161--> · [박제지도]<!--r519830492315--> · 2026-11-04).
    #    `basis_commit` — 그 지도의 서술을 코드와 대조한 마지막 커밋 · `covers` — 그 지도가 읽은 코드 파일.
    #    지도는 박제라 `source:` 를 두지 않는다 — 낡음은 지도 색인(`gen_code_map_index.py`)이 센다.
    "basis_commit", "covers",
}

# ── [체계 §5.2]<!--r703342184161--> type 전체 목록 (F4) ──────────────────────────────
#   F2 는 status 의 '값', F3 는 '키' 를 본다. type 의 '값' 은 아무도 안 봤다.
#   2026-07-30 감사: 규격 밖 type 을 써도 조용히 통과했고,
#   TYPE_LIFECYCLE 에 없는 값은 .get(t, UPDATE) 로 갱신형이 되어 박제 판정이 뒤집힌다.
VALID_TYPE = {
    "mrs", "ocd", "syrs", "sdd", "test", "test_result",
    "decision", "analysis", "reference", "guide",
    "runbook", "moc", "stub",
    # 완료 이력 — 항목 하나 = 파일 하나 ([체계 §4.13.2]<!--r263143846134--> · v8.63)
    "completed", "completed_entry",
    # task 진입점 (체계 §4.14 · v8.63). 🔴 «규격에 더한 것» 과 «코드가 받는 것» 은
    #    다른 일이다 — v8.63 이 앞엣것만 해서 실물에 붙이자 F4 가 울었다(실측 2건).
    "project_task", "module_task",
    # ── 체계 v8.58 이 정한 «문서 종류» 12개 (2026-08-16 · 예정 50) ──────────
    #   🔴 옛 값 넷(index·log·plan·report)은 **2026-08-16 에 회수했다**(예정 51).
    #      순서가 있었다 — «부착 뒤에» 걷었다. 먼저 걷으면 실물 695건이 그 자리에서 F4 다.
    "feature_plan", "feature_task", "phase",
    "work_plan", "work_task", "walkthrough",
    "rule_file", "glossary", "metrics",
    "changelog", "changelog_index", "changelog_entry",
    # 「폴더가 된 문서」의 짝 문서 — 작성예시 ([체계 §5.2.0]<!--r227778700382--> · v8.69).
    #   🔴 `rule_file` 을 재사용하지 «않는다» — 그 값의 정의는 「규칙 파일」인데
    #      짝 문서는 *"규칙의 정본은 체계 §4 이다"* 라고 스스로 적는다.
    #      이름 규칙(`NN_<slug>.md`)도 머리글 4행([체계 §5.2.4]<!--r105895485722-->)도 맞지 않는다.
    "template",
    # Tag 사전 — 절 이름의 «생성물» 사전 ([체계 §5.3.1]<!--r813540782699--> · v8.82).
    "tag_index",
    # 밖 이름 «캐시» — 다른 저장소의 번호. 🔴 git 미추적이다 ([체계 §5.3.1]<!--r813540782699--> · v8.174).
    "tag_external",
    # `Works/README.md` — issue 이름순 색인의 «생성물» ([체계 §4.8.9]<!--r837563644203--> · v8.148).
    "works_index",
    # 층을 가로지르는 사슬 집계 — «생성물» ([체계 §5.2.0]<!--r227778700382--> · v8.152).
    #   🔴 `moc` 을 재사용하지 «않는다» — 저쪽은 사람이 쓰는 지도라
    #      GENERATED_INDEX_TYPES 의 가독성 면제가 안 걸린다(`works_index` 와 같은 판단).
    "traceability",
    # 비밀 등급 정책 — `secret/policy.md` 한 자리에만 선다 ([DD-DS-31]<!--r162171137738--> · `L4` 가 자리를 잠근다).
    "secret_policy",
    # 박제 지도 색인 — `Analysis/code_map/README.md` 의 «생성물» ([박제지도]<!--r519830492315--> · [DD-DS-33]<!--r441646677868-->).
    #   🔴 `works_index` 를 재사용하지 «않는다» — 그 값은 `Works/` 에 잠긴 이름이고 자리 판정(L1)이 갈린다.
    "code_map_index",
}

# 옛 값 — 🔴 «비어 있는 것이 정상» 이다 (2026-08-16 회수 완료).
#   병행 수용 동안 F5·W14 가 이 집합을 보고 «물러섰다» — `log` 하나가 다섯 종류를
#   덮어 축을 알 수 없었기 때문이다. 부착이 끝나 그 회피가 필요 없어졌다.
#   🔴 **집합을 지우지 않고 비운다** — 다음 전환에서 같은 장치를 다시 쓴다.
LEGACY_TYPE: set[str] = set()

# 모호 폭 문자 — 원문자류 ([체계 §1.1]<!--r157026667174-->)
AMBIGUOUS = re.compile(r"[\u2460-\u2473\u2776-\u277F\u278A-\u2793\u24F5-\u24FE]")

# ── 수명주기 유도 — type 이 정본이다 ([체계 §5.2.2]<!--r724679467044-->) ──────────────
#   v7.11 까지는 경로 문자열로 박제를 판정했다. 경로에는 종료 여부가 없어
#   종료된 Works/ 계획서를 갱신형으로 오판했다 (2026-07-30 실측: W2 48건 중 17건 오탐).
UPDATE, APPEND, FROZEN = "갱신", "누적", "박제"

TYPE_LIFECYCLE = {
    "mrs": UPDATE, "ocd": UPDATE, "syrs": UPDATE, "sdd": UPDATE,
    "test": UPDATE, "reference": UPDATE, "guide": UPDATE, "moc": UPDATE,
    # `SDD_Top.md` 는 전체 구조·배치다 — `sub`·단층 설계(`sdd`)와 역할이 다르다(v8.73).
    #   🔴 사슬형/지도형은 «머리글 형태 행» 이 가른다 — `type` 을 둘로 쪼개지 않았다:
    #      같은 파일 이름이 두 값을 가지면 `L4` 이름 잠금을 걸 수 없고, 설계를 쪼개면
    #      형태가 «바뀌어» 값이 조용히 낡는다([체계 §4.4.1]<!--r750361799249-->).
    "stub": UPDATE,
    # 색인은 «생성물» 이라 매번 통째로 덮어써진다 — 누적(기존 항목 불변)과 정반대다.
    #   옛 `index` 가 한때 `log` 였고, 그러면 frozen_lines 가 True 가 되어
    #   W2 같은 «기존 줄» 검사를 건너뛴다 — 매번 새로 쓰이는 파일인데도.
    "decision": FROZEN, "analysis": FROZEN, "test_result": FROZEN,
    # 구간 색인은 «누적»(항목이 더해진다) · 항목 파일은 «박제»(그때의 사실이다)
    "completed": APPEND, "completed_entry": FROZEN,
    # 🔴 진입점도 여기 넣는다 — 없으면 `.get(t, UPDATE)` 로 «갱신형» 이 되어
    #    `§3` 완료(누적)의 옛 항목에까지 「기존 줄」 검사가 걸린다.
    #    `project_task` 는 규격상 «구역별»([체계 §4.13.1]<!--r498091526149-->)이나, 줄 단위 판정은
    #    `_completed_zone()` 이 따로 하므로 여기서는 «누적» 으로 둔다.
    "project_task": APPEND, "module_task": APPEND,
    # ── 새 12개 ([체계 §5.2.0]<!--r227778700382--> 셋째 열 · 2026-08-16) ────────────────────
    #   🔴 세 자리 규칙(ADR-DS-0010) — 여기를 빠뜨리면 `.get(t, UPDATE)` 가
    #      누적·박제를 «갱신» 으로 뒤집는다. 값을 더하는 것과 같은 판에서 한다.
    "feature_plan": UPDATE, "feature_task": APPEND,
    "work_task": APPEND, "walkthrough": FROZEN,
    "rule_file": UPDATE, "glossary": APPEND, "metrics": UPDATE,
    # 박제 지도 색인 — 생성물이고 «갱신» 이다. 지도는 박제지만 색인은 낡음을 다시 센다([DD-DS-33]<!--r441646677868-->).
    "code_map_index": UPDATE,
    # 사슬 집계 — 생성물이고 «갱신» 이다. 사슬이 바뀌면 다시 쓰인다 (v8.152).
    "traceability": UPDATE,
    # 짝 문서는 규칙 파일과 같은 «갱신» 이다 — 규칙이 바뀌면 예시도 바뀐다(v8.69).
    "template": UPDATE,
    # 정책은 등급이 바뀌면 고친다 — 갱신형이다(DD-DS-31).
    "secret_policy": UPDATE,
    "changelog": APPEND, "changelog_index": UPDATE, "changelog_entry": FROZEN,
    # "runbook"·"work_plan"·"phase" 는 «전이» 라 status 로 가른다 (아래 lifecycle)
#   🔴 옛 값 `plan` 은 2026-08-16 에 회수됐다 — 목록에서 뺐다(2026-08-30 정정).
    #   runbook 은 [체계 §5.2]<!--r703342184161--> 에 처음부터 있었으나 이 표에 없어 .get(t, UPDATE) 로
    #   갱신형이 됐다 — 닫힌 세션 handoff 가 박제로 판정되지 않았다 (2026-07-30 감사).
}

# 갱신 → 닫히면 박제 ([체계 §5.2.2]<!--r724679467044--> 「남은 예외는 전이 셋뿐이다」).
TRANSITIONAL = ("runbook", "work_plan", "phase")

# 파일명 예외 — 🔴 «비었다». `v8.58` 의 `glossary` 값이 이 예외를 없앴고,
#   2026-08-16 에 실물 7건에 그 값을 붙여 **이름으로 되묻을 일이 사라졌다**(예정 51).
#   [체계 §5.2.2]<!--r724679467044--> 가 *"v8.58 이 없앤 예외 셋"* 이라 적은 것 중 하나가 이것이다.
NAME_LIFECYCLE: dict[str, str] = {}

# 변경이력의 자리 — 폴더 type 규칙(L1)에서 «어느 폴더든» 예외다 (2026-08-08 · 체계 §4.15)
CHANGELOG_FILE = "CHANGELOG.md"
CHANGELOG_DIR = "Changelog"

# 폴더 → 허용 type (L1). 'stub' 은 어디에나 놓일 수 있다 ([체계 §5.10]<!--r591963742349-->)
FOLDER_TYPES = {
    "MRS": {"mrs"}, "OCD": {"ocd"}, "SyRS": {"syrs"},
    "SDD": {"sdd"},
    # 🔴 «3종 밖 산출물» 이 실재한다 (2026-08-16 · 예정 51 실측 38건) —
    #    설계 메모·이슈 기록이 Feature 폴더 안에 산다. 옮기면 링크가 깨지고 맥락이 끊기므로
    #    `reference`(조회용)·`analysis`(그때의 사실)를 함께 받는다.
    #    `Works` 가 같은 이유로 `reference` 를 받아 온 것이 선례다.
    "Implementation": {"feature_plan", "feature_task", "phase", "reference", "analysis"},
    "Integration_Test": {"test", "test_result"},
    # `reference` 추가 — issue 가 «조회용 산출물» 을 낼 수 있다(대응표·후보 목록 등).
    #    수명주기가 `plan` 과 같은 «갱신» 이라 박제/갱신이 뒤바뀔 위험이 없다.
    #    실측(2026-07-30 triangle_game): 마이그레이션 issue 의 `분류표.md`.
    "Works": {"reference", "analysis", "work_plan", "work_task", "walkthrough",
              # 폴더의 «진입점» — 생성기가 쓴다 ([체계 §4.8.9]<!--r837563644203--> · v8.148).
              #   🔴 `moc` 을 재사용하지 «않는다» — 그 값은 사람이 쓰는 지도라
              #      아래 GENERATED_INDEX_TYPES 의 가독성 면제가 안 걸린다.
              "works_index"},
    "Decisions": {"decision"},
    # 박제 지도 색인이 `Analysis/code_map/` 안에 선다 ([DD-DS-33]<!--r441646677868-->) — 지도 자체는 `analysis` 다.
    "Analysis": {"analysis", "code_map_index"},
    "Reference": {"reference"},
    "Guide": {"guide"},
    # 세션 재개 문서 — 저장소 «안» 이다 ([체계 §2.4]<!--r531007037728--> · v8.169 · ADR-DS-0023).
    #   🔴 `done/` 까지 함께 받는다 — L1 이 parts[1] 만 보므로
    #      `documents/session_handoff/done/x.md` 도 같은 값으로 떨어진다.
    "session_handoff": {"runbook"},
}
# 🔴 `project_task`·`module_task` 는 문서 루트 «바로 아래» 진입점이다 (체계 §4.14).
# 기계가 만드는 색인 — 「사람이 그 줄을 고칠 수 있나」가 «아니오» 인 검사만 끈다.
#   끄는 것: 가독성 지표(W5·W6·W7) · 모호 폭 문자(W2)
#   🔴 «끄지 않는» 것: `검사 D15` 의 자리 판정(v8.128) — 고칠 자리가 «생성기 안» 에 있다.
#      한 상수로 전부 끄면 방향이 다른 판정까지 함께 덮인다(2026-08-24 실사고).
GENERATED_INDEX_TYPES = {"changelog_index", "tag_index", "tag_external",
                         "works_index", "traceability",
                         # 박제 지도 색인 — 표 본문을 매번 다시 쓴다 ([DD-DS-33]<!--r441646677868-->).
                         "code_map_index",
                         # 🔴 `metrics` 는 «매번 통째로» 다시 쓰인다 ([체계 §5.5]<!--r486376480671--> · v8.213).
                         #    붙인 열쇠·닻·머리글표 선언이 다음 생성에 사라져 «왕복» 이 난다
                         #    — 실측(2026-09-12 · `triangle_game`): 다섯이 되돌아갔다.
                         #    🔴 `module_task` 는 «넣지 않는다» — 같은 실측에서
                         #       `gen_module_task.py --check` 가 「이미 최신」이었다.
                         "metrics"}

ROOT_TYPES = {"moc", "reference", "guide", "project_task", "module_task", "tag_index",
              # 밖 이름 캐시 — 사전과 같은 자리다 ([체계 §5.3.1]<!--r813540782699--> · v8.174)
              "tag_external",
              # 사슬 집계 — 층을 가로지르므로 루트 «바로 아래» 다 (v8.152).
              "traceability",
              # 문서 루트에 실재하는 것 — `glossary.md`·`metrics.md` (체계 §4.12 · §4.5)
              "glossary", "metrics"}

# L4 파일명 ↔ type ([체계 §5.2.2]<!--r724679467044-->) — `L1` 이 «폴더» 로만 보는 자리를 «이름» 으로 좁힌다.
#   🔴 «좁게 시작한다»([체계 §5.6.2]<!--r502275761147-->) — 이름이 규격으로 «고정된» 셋만 본다.
#      그 밖의 파일은 키가 없어 그대로 통과한다.
#   근거 실측(2026-08-14 · 6개 저장소):
#      implementation_plan.md  plan   53/53
#      Work_Task.md            log    53/53
#      walkthrough.md          report 46 + 예외 7 (plan 6 · log 1)
#   그 예외 7건이 이 검사를 만든 계기다 — templates.md 가 `plan` 을 예시로 갖고 있어
#   하루에 6건이 복제됐다. `L1` 은 Works 가 넷을 다 받으므로 잡지 못했다.
#   🔴 위 실측의 `plan`·`log`·`report` 는 «그때의» type 이다 — 2026-08-16 에 회수됐고
#      아래 표는 새 값(`work_plan`·`feature_plan`…)을 받는다. 실측 줄은 그때의 사실이라 두었다.
FILENAME_TYPES = {
    "feature_plan.md": {"feature_plan"},
    "work_plan.md": {"work_plan"},
    "feature_task.md": {"feature_task"},
    "work_task.md": {"work_task"},
    "Project_Task.md": {"project_task"},
    "module_task.md": {"module_task"},
    "walkthrough.md": {"walkthrough"},
    "glossary.md": {"glossary"},
    "metrics.md": {"metrics"},
    # 🔴 이름이 값을 «잠근다» — 이 자리가 비어 있어 짝 문서가 `guide` 인 채로
    #    반년을 살았다(2026-08-17 감사). `L1` 은 체계 폴더를 몰라 조용했다.
    "templates.md": {"template"},
    "Tag.md": {"tag_index"},
    "Tag_external.md": {"tag_external"},
    "Traceability.md": {"traceability"},
    # 🔴 `SDD_Top.md` 잠금은 «회수했다» (v8.183) — 이름이 더는 고정이 아니다.
    #    그 잠금이 막던 것(«그 자리에 다른 설계가 오는 것»)은 `검사 D38` 이 받는다 —
    #    폴더마다 진입점은 하나라는 규칙이 이름보다 넓게 덮는다(ADR-DS-0028).
    # 활성 재개 문서 — 이름이 고정이다 ([체계 §2.4]<!--r531007037728--> · v8.169).
    #   🔴 `done/` 안의 파일은 «잠그지 않는다» — 날짜·주제가 매번 달라
    #      이름을 적을 수 없다. 좁게 시작한다([체계 §5.6.2]<!--r502275761147-->).
    "session_handoff.md": {"runbook"},
}

# 폐기된 이름 → 새 이름 (L4). 🔴 «지우기» 가 아니라 «옮기기» 다 —
#   관용을 걷으면서 이름을 그냥 빼면 `L4` 가 판정하지 않고 통과시켜,
#   회수한 자리가 «검사 없는 자리» 가 된다. 되살아나는 경로가 실재한다:
#   `subtree pull` 이 하위 저장소의 옛 파일을 «추가» 로 되돌려 놓는다(실측 2건).
# 🔴 이 표의 «왼쪽» 은 옛 이름이다 — 일괄 치환의 대상이 아니다.
#    2026-08-16 에 `Unit_Task → module_task` 일괄 치환이 이 키를 덮어
#    새 이름 `module_task.md` 가 «폐기» 로 판정됐다. 시험이 그 자리에서 잡았다.
LEGACY_NAMES = {
    "implementation_plan.md": "feature_plan.md · work_plan.md",
    "Work_Task.md": "feature_task.md · work_task.md",
    "Unit_Task.md": "module_task.md",
}
# 🔴 `walkthrough.md` 만 «Works/ 안» 으로 한정한다 (2026-08-14 · V4 가 잡았다).
#    `Implementation/` 아래에도 그 이름이 실재하고(triangle_game 9건),
#    그쪽은 `walkthrough` 로 바꿀 수 «없다» — FOLDER_TYPES["Implementation"] 이 그 값을
#    안 받아 고치는 순간 `L1` 이 걸린다. 두 검사가 서로 반대를 요구하게 된다.
#    🔴 2026-08-30 정정 — 종전 주석이 그 집합을 `{plan, log}` 로 적고 있었다.
#       2026-08-16 에 값이 회수돼 지금은 `{feature_plan, feature_task, phase, reference, analysis}` 다.
#    그 배치가 옳은가는 «다른 판단» 이다(체계는 Implementation 을 2종으로 규정한다).
#    여기서는 좁게 간다([체계 §5.6.2]<!--r502275761147-->) — 규격이 확정된 `Works/` 만 본다.
FILENAME_TYPES_WORKS_ONLY = {"walkthrough.md"}

# ── W10 이름 꼴 — 「지도에 있나」 한 축 ([체계 §5.7]<!--r329403770371--> · v8.170 · ADR-DS-0024) ──────
#   🔴 «열거» 다. 꼴로 유도하지 않는다 — `SDD` 는 대문자고 `documentation_system` 은
#      소문자인데 둘 다 옳다. 앞은 V-model 약어고 뒤는 지도가 «제품이 아니다» 로 적는다.
#   지도가 이름을 정한 것은 이 목록이 받고, 나머지는 아래 기본 꼴이 받는다.
NAME_VOCAB_FILES = frozenset({
    "README.md", "CHANGELOG.md", "Tag.md", "Tag_external.md",
    "Traceability.md", "Project_Task.md",
    "metrics.md", "glossary.md", "module_task.md",
    # 🔴 `SDD_Top.md` 를 뺐다 (v8.183) — 진입점은 «선언» 이 면제를 준다.

})
# 부속 구역 — 문서가 아니라 «나누기 위한» 하위 폴더 ([체계 §5.7.4]<!--r751197828005-->).
#   🔴 `Changelog`·`Decisions` 는 관례 파일·계열 이름이 안쪽에 다시 놓인 것이다.
CACHE_DIR = "__pycache__"   # 도구 산출물 — 이름 판정 «밖» 이다
NAME_SUB_DIRS = frozenset({"sub", "done", "results", "feature_task", "Changelog", "Decisions"})
# 기본 꼴 — 소문자 + 밑줄. `-`·`.` 은 «날짜·판 번호» 때문에 연다 ([체계 §5.7.3]<!--r884230376688-->).
#   🔴 이 둘을 안 열면 실물 472건이 걸린다(2026-09-03 전수 분류) — 거의 다
#      `change_log_2026-07-28_v7.1_….md` 꼴이라 규칙이 실물보다 좁았던 것이다.
NAME_SHAPE = re.compile(r"^[a-z0-9][a-z0-9_.\-]*$")

# 접두 → 허용 type (L4). 🔴 «이름이 고정된» 것은 위 FILENAME_TYPES 가 맡는다.
#   `entry_*` 는 slug 가 매번 달라 이름을 적을 수 없어 접두로 판정한다.
#   순서가 있다 — `completed_` 가 `completed_entry` 를 삼키지 않도록 «긴 것부터» 본다.
PREFIX_TYPES = {
    "entry_": {"completed_entry"},
    "completed_": {"completed"},
}

# 🔴 `WORKSPACE_DOC_DIR`·`WORKSPACE_DOC_TYPES` 는 v8.169 에 회수됐다 —
#   재개 문서가 `<project>/documents/session_handoff/` 로 들어와
#   FOLDER_TYPES 가 그대로 받는다 ([체계 §2.4]<!--r531007037728--> · ADR-DS-0023).

# 🔴 `done/` 은 검사하지 «않는다» (2026-08-14 · [체계 §2.4]<!--r531007037728-->).
#    닫으면서 한 단계 아래로 옮기므로 그 파일의 «상대 링크가 반드시 깨진다» —
#    설계상 필연이고, 박제라 고칠 수도 없다(체계 §6 는 본문 덮어쓰기를 막는다).
#    빼지 않으면 E3 가 39건(2026-08-14 실측) 영구히 붉게 남아 이 축이 통째로 죽는다.
#    hook H1 도 같은 이유로 `done/` 을 목록에서 뺀다 — 판정 대상이 아니다.
HANDOFF_DIR = "session_handoff"      # <project>/documents/session_handoff/ ([체계 §2.4]<!--r531007037728-->)
CLOSED_HANDOFF_DIR = "done"

# 정정 배너 — status: corrected 는 배너를 함께 가져야 한다 ([체계 §6.3]<!--r667619027834--> · L3)
CORRECTION_BANNER = re.compile(r"^\s*>.*정정")

# 변경이력 구역 — 어느 문서든 이 구역은 누적이다 ([체계 §5.1]<!--r682374265893--> · [체계 §5.2]<!--r703342184161-->)
# 🔴 이 둘은 «짝» 이다 — 함께 넓히지 않으면 구역이 안 닫힌다 (2026-09-02 · Q-193).
#    앞엣것이 변경이력 구역을 «열고» 뒤엣것이 다음 제목에서 «닫는다».
#    앞만 넓히면 들여쓴 변경이력이 문서 «끝까지» 열린 채 남아 뒤 본문이 통째로
#    검사에서 빠진다. 실측: 그 상태에서 `R1` 지적 한 건이 «사라졌다» —
#    🔴 지적이 줄어 고쳐진 것처럼 보이는 가장 위험한 형태다.
# 🔴 여는 쪽은 «##» 이하만 — 문서 제목(`#`)은 구역을 열지 않는다 (2026-12-03 · Q-549 · SDD_RM `검사 W14` 표).
#    H1 도 열던 때는 제목이 «변경이력…» 으로 시작하는 문서의 본문 전체가 구역이 되어 구역을 빼는 검사들이 침묵했다.
#    닫는 쪽(`ANY_HEADING`)은 «#{1,6}» 그대로다 — 구역 안에서 H1 을 만나면 닫힌다.
CHANGELOG_HEADING = re.compile(r"^ {0,3}(#{2,6})\s*(변경\s*이력|변경이력|개정\s*이력|Change\s*log|Changelog)", re.I)
ANY_HEADING = re.compile(r"^ {0,3}(#{1,6})\s")

SEVERITY_ERROR = "E"

# 🔴 접두가 «E» 가 아닌데도 «오류» 인 코드 (체계 v8.176)
#    D26 의 필수 여섯은 «있고 없음» 이라 판정이 아니다 — SR-28 의 경계를 넘지 않는다.
#    경고로 두면 기준선이 흡수해 «늘지 않았다» 로 조용해지고, 규격이 있으나 없으나 같아진다.
#    🔴 코드 이름을 «E»로 바꾸지 않은 근거는 인용처다 — `D26` 지칭이 열한 곳에 있다.
# 🔴 «접두 E» 밖의 오류 — 규칙이 접두 하나가 아니게 된 뒤로 목록이 정본이다.
ERROR_CODES = frozenset({"D26", "D38", "D39", "D41", "D42", "D44", "D48", "D50", "D57", "D58"})


def is_error_code(code: str) -> bool:
    """등급 판정 — 접두가 «E» 이거나 `ERROR_CODES` 에 든 것."""
    return code.startswith(SEVERITY_ERROR) or code in ERROR_CODES


# 코드 펜스 여는·닫는 줄 — 인용 접두(`>`)와 펜스 문자·길이를 함께 거둔다
FENCE_LINE = re.compile(r"^(?P<quote>(?:\s*>)*)\s*(?P<ticks>`{3,}|~{3,})")


def fence_mask(lines: list[str]) -> list[bool]:
    """줄별 «코드 펜스 안인가» — 세 도구의 «정본» 이다 ([체계 §5.3.1]<!--r813540782699--> · 명세 1).

    🔴 여기가 유일한 판정처다. 사본을 만들지 않는다 —
       종전에는 같은 토글이 여섯 자리에 흩어져 있어 한 곳을 고쳐도 나머지가 안 따라왔다
       (2026-08-22 · Works/fence_mask_unification).

    토글이 아니라 «여는 줄을 기억한다». 옛 방식(`lstrip().startswith`)이 못 보던 둘:

      인용부호 안 펜스   `> ```text` — lstrip 결과가 `>` 라 펜스로 안 잡혔다.
                        그 안의 열쇠에 도구가 손을 댔고, 펜스 안이라 «화면에 드러났다».
      중첩 펜스         4백틱 안의 3백틱이 바깥을 닫아 마스크가 뒤집혔다.

    CommonMark 를 그대로 옮기지 않는다 — 들여쓰기 4칸 코드블록·목록 안 펜스는 안 본다.
    저장소에 그런 자리가 없고, 넓히면 오탐이 는다(설계 원칙: 애매하면 좁게).

    펜스 «줄 자체» 도 '안' 으로 본다 — 여는 줄의 언어 표시(```python)는 본문이 아니다.
    """
    return _fence_scan(lines)[0]


def fence_unclosed(lines: list[str]) -> bool:
    """마지막 줄까지 갔는데 «아직 열려 있나» — E2 가 이것으로 판정한다.

    🔴 마스크의 끝 값으로는 못 판정한다 — 닫는 줄 자체가 '안' 이라 True 이기 때문이다.
    """
    return _fence_scan(lines)[1]


def _fence_scan(lines: list[str]) -> tuple[list[bool], bool]:
    """마스크와 «끝 상태» 를 한 번에 낸다. 두 값이 같은 훑기에서 나와야 갈라지지 않는다."""
    out: list[bool] = []
    open_ticks: str | None = None
    open_quote = 0
    for line in lines:
        m = FENCE_LINE.match(line)
        depth = m.group("quote").count(">") if m else 0
        if m and open_ticks is None:
            open_ticks, open_quote = m.group("ticks"), depth
            out.append(True)
            continue
        if m and open_ticks is not None:
            ticks = m.group("ticks")
            # 같은 문자 · 여는 길이 이상 · 같은 인용 깊이라야 짝이 된다
            if (ticks[0] == open_ticks[0] and len(ticks) >= len(open_ticks)
                    and depth == open_quote):
                open_ticks = None
                out.append(True)
                continue
        out.append(open_ticks is not None)
    return out, open_ticks is not None


@dataclass
class Finding:
    code: str
    path: str
    line: int
    message: str
    note: str = ""          # 애매한 이유를 함께 보고한다 ([skillization 계획서 §4.2]<!--r196404732546-->)
    name: str = ""          # 알림 이름 `<검사 코드>.<갈래>` — 시험은 문장이 아니라 이것을 단언한다(DD-RM-89 · DD-RM-90)

    @property
    def is_error(self) -> bool:
        return is_error_code(self.code)


def finding(name: str, path: str, line: int, note: str = "", /, **values: object) -> Finding:
    """알림 이름으로 지적을 만든다 — 문장은 표시 언어 사전에서 꺼낸다([DD-RM-89]<!--r100471352443-->).

    검사 코드는 이름의 앞마디다 — 기준선은 그대로 검사 코드로 센다.
    🔴 앞 넷은 위치 전용이다 — 자리표시 이름(`path` · `line` 같은)과 부딪히지 않게.
    """
    return Finding(name.partition(".")[0], path, line, DL.t(name, **values), note, name)


@dataclass
class Doc:
    """한 문서를 검사에 필요한 형태로 미리 훑어 둔 것."""
    path: Path
    rel: str
    lines: list[str]
    in_fence: list[bool] = field(default_factory=list)      # 줄별: 코드 펜스 안인가 (명세 1)
    in_changelog: list[bool] = field(default_factory=list)   # 줄별: 변경이력 구역인가 (명세 2)
    frontmatter: dict[str, str] = field(default_factory=dict)
    fm_end: int = 0
    # 🔴 «방금 만들어진 문서인가» — 검사기가 «판정하지 않고» 넘겨받는다([SDD_RM §2.3]<!--r132571989905-->).
    #    git 을 여기서 부르면 순수 상태 검사기가 아니게 되어 저장소 밖·시험 fixture 에서 못 돈다.
    #    신규 판정은 hook 이 이미 갖고 있다([SDD_RM §3.7]<!--r624051512088-->).
    is_new: bool = False

    @property
    def name(self) -> str:
        return self.rel.rsplit("/", 1)[-1]

    @property
    def status(self) -> frozenset[str]:
        """`status` 를 «집합» 으로 읽는다 — 스칼라도 원소 하나짜리다 ([체계 §5.2.1]<!--r497268568364--> 축 4).

        🔴 **파서는 고치지 않는다.** `load()` 는 원문을 그대로 담고 해석은 여기서 한다 —
           파서를 건드리면 `type`·`updated` 까지 값 모양이 바뀌어 무관한 자리가 흔들린다.

        [체계 §5.2.1]<!--r497268568364--> 이 `status: [closed, corrected]` 를 허용한다. 종전에는 그것이
        문자열 `"[closed, corrected]"` 로 들어와 **등호 비교 열 자리가 전부 어긋났다.**
        """
        return _status_of(self.frontmatter)

    @property
    def lifecycle(self) -> str:
        """수명주기를 type + status 에서 유도한다 ([체계 §5.2.2]<!--r724679467044-->)."""
        if self.name in NAME_LIFECYCLE:
            return NAME_LIFECYCLE[self.name]
        t = self.frontmatter.get("type", "")
        if t in TRANSITIONAL:
            # work_plan — Works/ 는 종료 시 박제, Implementation/ 은 갱신 ([체계 §4.5]<!--r942332757555--> · [체계 §4.8.1]<!--r437816781805-->)
            # phase          — 그 Phase 가 닫히면 박제 ([체계 §4.13.3]<!--r781179298565-->)
            # runbook        — 세션 handoff 는 살아 있는 동안 갱신, 닫히면 박제 ([체계 §2.4]<!--r531007037728-->)
            return FROZEN if "closed" in self.status else UPDATE
        return TYPE_LIFECYCLE.get(t, UPDATE)

    @property
    def frozen_lines(self) -> bool:
        """이미 쓴 줄을 고치지 않는 문서인가 — W2 를 보고하지 않는다.

        박제와 누적 모두 '기존 줄 불변'이다 (체계 §6).
        누적형의 '머리글 표'(갱신 구역)는 이 근사에서 빠진다 — 모듈 docstring 의 한계 참조.

        🔴 신설은 예외다 (2026-08-06 · [SDD_RM §2.3]<!--r132571989905-->). 면제 논리는 "고칠 수 없으니 소음" 인데
           방금 쓰는 중인 문서는 고칠 수 있고, 그 문서 «전체가 손대는 중» 이라
           [체계 §6.4]<!--r612884306329--> 의 「손댈 때 함께」(미루는 쪽)가 그대로 걸린다.
           실측: 갓 만든 ADR(type: decision)이 「문제 없음」인데 원문자가 11건 있었다.
        """
        # 🔴 «구역 단위» 로 좁히지 «않는다» (2026-08-26 · Q-101 · 296차 판정).
        #    누적형의 규칙은 "기존 줄을 고치지 않는다" 이지 "이 파일을 안 본다" 가 아니라
        #    구역만 면제하면 되지 않나를 물었다. 재고 «안 좁혔다» — 근거 셋이다.
        #      (1) 새 지적의 «99%가 고칠 수 없는 기존 줄» 이다 — 715 중 709
        #          (work_task 429 · changelog 189 · completed 91).
        #      (2) 「열어야 할 것」 6건 중 «4가 파일 단위 밀도» 라 구역을 가르면 «더 크게 운다» —
        #          밀도는 비율이라 분모가 줄면 값이 오른다(Project_Task 볼드 42.4 → 64.7).
        #      (3) 🔴 «「구역」의 규격이 하나뿐이다» — project_task 만 [체계 §4.13.1]<!--r498091526149--> 이 절마다
        #          정한다. 나머지 다섯에는 구역 경계를 정한 곳이 «없다».
        #    세는 규칙: scripts/measure/count_append_exempt.py
        #    🔴 절대값이 아니라 «전후 차이» 로 잰다 — 절대값은 남의 작업으로도 움직인다.
        if self.is_new:
            return False
        return self.lifecycle in (FROZEN, APPEND)


# ── 한 실행 안의 캐시 — 수명은 «한 실행» 이다([SDD_RM §2.3]<!--r132571989905--> «한 실행 안의 캐시») ──
#   🔴 켜는 자리는 `run_scope()` 하나다 — `run` · `run_one` 이 입구에서 켜고 나갈 때 끈다. 켜고 끌 때 비운다.
#      실행 밖에서 부르는 `load`(생성기 · hook)는 매번 새로 읽는다 — 그쪽은 읽은 뒤 파일을 고쳐 쓴다.
#   🔴 `load` 는 «사본» 을 돌려준다 — `run_one` 이 `is_new` 를, 배포 자리 검사가 `rel` 을 고쳐 쓴다.
#      줄 · 마스크 · frontmatter 는 나눠 쓴다 — 고쳐 쓰는 검사가 없다(2026-11-13 grep).
#   실측(2026-11-13 프로파일): `load` 56,477회 · `section_node_dirs` 6,477회 — 둘이 시간의 약 58% 였다.
#   🔴 경로 풀기 · 문서 훑기도 같은 수명이다(2026-11-14 · `Q-417`) — 전제는 «한 실행 안에서 검사기는
#      파일을 쓰지 않는다» 이다. 실측(2026-11-14 프로파일): `Path.resolve` 55,439회(서로 다른 경로 11,277개)
#      · 같은 루트 훑기 44회 — 합쳐 약 36% 였다.
_LOAD_CACHE: dict = {}
_SECTION_NODE_CACHE: dict = {}
_RESOLVE_CACHE: dict = {}
_WALK_CACHE: dict = {}
_CACHE_ON = False


def resolved(p) -> Path:
    """`Path(p).resolve()` — 한 실행 안에서는 경로 글자마다 한 번만 푼다([SDD_RM §2.3]<!--r132571989905-->).

    🔴 검사 함수는 맨 `.resolve()` 를 쓰지 않고 이것을 부른다 — 시험이 지킨다(`test_check_docs_path_cache`).
       실행 밖(생성기 · hook)에서는 매번 푼다. 값은 바뀌지 않는 `Path` 라 나눠 줘도 된다.
    """
    if not _CACHE_ON:
        return Path(p).resolve()
    k = str(p)
    v = _RESOLVE_CACHE.get(k)
    if v is None:
        v = _RESOLVE_CACHE[k] = Path(p).resolve()
    return v


def iter_docs(docs_root: Path, pattern: str = "*.md") -> list[Path]:
    """`doc_scope.iter_docs` — 한 실행 안에서는 (루트, 무늬)마다 한 번만 훑고 «사본» 을 준다.

    🔴 받은 쪽이 목록을 고쳐도 다음 훑기에 번지지 않게 사본이다. 실행 밖에서는 매번 훑는다.
    """
    if not _CACHE_ON:
        return _walk_docs(docs_root, pattern)
    k = (str(docs_root), pattern)
    v = _WALK_CACHE.get(k)
    if v is None:
        v = _WALK_CACHE[k] = _walk_docs(docs_root, pattern)
    return list(v)


def _reset_run_caches(on: bool) -> None:
    global _CACHE_ON
    _LOAD_CACHE.clear()
    _ENTRY_CACHE.clear()
    _SECTION_NODE_CACHE.clear()
    _RESOLVE_CACHE.clear()
    _WALK_CACHE.clear()
    _D71_REQ_CACHE.clear()
    _LAYER_CACHE.clear()
    # 🔴 이 모듈의 `lru_cache` 도 함께 비운다 — 그 기억도 문서 내용에서 나온다(`_node_folders` 는
    #    `section_node_dirs` 의 결과를 다시 기억한다). 셋만 비우면 다음 실행이 여전히 낡은 판정을 받는다.
    for v in list(globals().values()):
        if callable(getattr(v, "cache_clear", None)) and getattr(v, "__module__", None) == __name__:
            v.cache_clear()
    _CACHE_ON = on


@contextlib.contextmanager
def run_scope():
    """한 실행의 캐시를 켠다 — 들어갈 때와 나갈 때 비운다(겹쳐 부르면 바깥 것이 이긴다)."""
    if _CACHE_ON:
        yield
        return
    _reset_run_caches(True)
    try:
        yield
    finally:
        _reset_run_caches(False)


def load(path: Path, root: Path) -> Doc:
    if not _CACHE_ON:
        return _load(path, root)
    key = (str(path), str(root))
    doc = _LOAD_CACHE.get(key)
    if doc is None:
        doc = _LOAD_CACHE[key] = _load(path, root)
    return replace(doc)


def _load(path: Path, root: Path) -> Doc:
    text = path.read_text(encoding="utf-8")
    lines = text.splitlines()
    doc = Doc(path=path, rel=str(path.relative_to(root)).replace("\\", "/"), lines=lines)

    # 코드 펜스 — 판정의 정본은 fence_mask() 하나다 (2026-08-22)
    doc.in_fence = fence_mask(lines)

    # 변경이력 구역 — 줄 앵커로 판정한다 (명세 4)
    #   본문에 인용된 '변경이력' 이라는 낱말을 제목으로 오인하지 않으려면 ^# 로 앵커해야 한다.
    in_log, log_level = False, 0
    for i, line in enumerate(lines):
        if doc.in_fence[i]:
            doc.in_changelog.append(in_log)
            continue
        m = CHANGELOG_HEADING.match(line)
        if m:
            in_log, log_level = True, len(m.group(1))
            doc.in_changelog.append(True)
            continue
        h = ANY_HEADING.match(line)
        if h and in_log and len(h.group(1)) <= log_level:
            in_log = False
        doc.in_changelog.append(in_log)

    # frontmatter — 첫 줄이 --- 일 때만
    if lines and lines[0].strip() == "---":
        for i in range(1, len(lines)):
            if lines[i].strip() == "---":
                doc.fm_end = i
                break
        for line in lines[1:doc.fm_end]:
            m = re.match(r"^([A-Za-z_]+):\s*(.*)$", line)
            if m:
                doc.frontmatter[m.group(1)] = m.group(2).strip()
    return doc


# ── 개별 검사 ──────────────────────────────────────────────────

def strip_quote(s: str) -> str:
    """인용(>) 접두를 벗긴다 — 인용 안의 표도 표다."""
    while s.startswith(">"):
        s = s[1:].lstrip()
    return s


# 🔴 CommonMark 는 제목·표에 «앞 공백 셋» 까지 허용한다 (2026-09-02 · Q-193).
#    넷부터는 «코드 블록» 이라 걷어내면 안 된다 — 그래서 `lstrip()` 을 쓰지 «않는다».
INDENT3 = re.compile(r"^ {1,3}(?=\S)")


def flat(s: str) -> str:
    """앞 공백 셋까지만 걷어낸 줄. 넷 이상은 코드 블록이라 그대로 둔다."""
    return INDENT3.sub("", s, count=1)


def count_cells(s: str) -> int:
    r"""칸 구분 파이프만 센다. 이스케이프된 \| 는 글자다 (명세 7)."""
    return s.count("|") - s.count("\\|")


def is_separator(s: str) -> bool:
    return bool(re.fullmatch(r"\|[\s:\-|]+\|", s))


def _cell_note(t: str, width: int) -> str:
    """W1 의 «원인» 을 가려 안내를 바꾼다 (301차 · 2026-08-26).

    🔴 **백틱 안을 지우고 다시 세어 칸이 맞으면 원인이 «인라인 코드 안 파이프» 다.**
       마크다운 표는 백틱을 모르므로 `` `a|b` `` 의 파이프가 칸을 쪼갠다.
    🔴 **맞을 때만 바꾼다** — 원인이 다른 W1(헤더·본문 불일치)에 이 문구가 붙으면
       «틀린 안내» 가 되어 헤더를 두고 본문을 고치는 실수를 부른다(실측 사례가 있다).
    🟡 실측(2026-08-26): 하루에 넷을 물렸고 **넷 다** 이 원인이었다.
       반대로 이스케이프해 통과한 표 줄이 **41** 이라 상시로 물리는 자리는 아니다 —
       그래서 절차에 규칙을 더하지 «않고» 지적받은 자리에서만 말한다(`Q-139`).
    """
    if count_cells(INLINE_CODE.sub(lambda m: " " * len(m.group(0)), t)) == width:
        return DL.t("W1.pipe_in_code")
    return t[:60]


def check_tables(doc: Doc) -> list[Finding]:
    """E1 고아 표 행 · W1 칸 수 불일치."""
    out: list[Finding] = []
    block: list[tuple[int, str]] = []

    def flush() -> None:
        if not block:
            return
        rows = [(n, strip_quote(t)) for n, t in block]
        has_sep = any(is_separator(t) for _, t in rows)
        if not has_sep:
            # 표가 아니다 — 구분행이 없으면 파이프가 글자로 찍힌다
            for n, t in rows:
                out.append(finding("E1.orphan_table_row", doc.rel, n, t[:60]))
        else:
            width = count_cells(rows[0][1])
            for n, t in rows:
                if is_separator(t):
                    continue
                c = count_cells(t)
                if c != width:
                    out.append(finding("W1.cell_count_mismatch", doc.rel, n, _cell_note(t, width),
                                       width=width,
                                       c=c))
        block.clear()

    for i, line in enumerate(doc.lines, 1):
        if doc.in_fence[i - 1]:
            flush()
            continue
        t = strip_quote(line.strip())
        if t.startswith("|") and t.endswith("|") and len(t) > 1:
            block.append((i, line.strip()))
        else:
            flush()
    flush()
    return out


def check_fence(doc: Doc) -> list[Finding]:
    """E2 안 닫힌 코드블록.

    🔴 «홀짝» 이 아니라 «끝 상태» 로 본다 (2026-08-22).
       중첩이 있으면 펜스 줄이 짝수여도 안 닫힐 수 있고, 인용 안 펜스는 세어지지도 않았다.
    """
    if fence_unclosed(doc.lines):
        return [finding("E2.unclosed_code_fence", doc.rel, len(doc.lines))]
    return []


INLINE_CODE = re.compile(r"`[^`]*`")
LINK_OPEN = re.compile(r"\]\(")


CR_BYTE = bytes([13])               # E5 — 이스케이프를 쓰지 않는다(문서로 옮길 때 실제 바이트가 된다)


def check_line_endings(path: Path, rel: str) -> list[Finding]:
    """E5 — 문서에 CR 바이트가 있나 (체계 §5.6 v8.151 · Q-148 · 2026-08-28).

    🔴 `load()` 를 «못 쓴다» — `read_text()` 는 universal newlines 라
       CRLF 를 조용히 LF 로 접어 준다. 이 검사만 바이트를 그대로 본다.
    🔴 요구 SR-66 (문서 파일에 CR 바이트가 없다 — «결과» 축)을 잰다 — 원인 축(요구 SR-18 · `write_text` 호출 금지)은 저장소 «소스» 만 덮고,
       세션이 즉석에서 돌린 코드는 소스로 남지 않아 그 그물에 안 걸린다.
    🔴 «혼합» 도 잡는다 — 실물이 125줄 중 2줄만 CRLF 였다(2026-08-27 실사고).
    """
    raw = path.read_bytes()
    if CR_BYTE not in raw:
        return []
    n = raw.count(CR_BYTE)
    line = raw[:raw.index(CR_BYTE)].count(b"\n") + 1
    return [finding("E5.cr_bytes", rel, line, DL.t("E5.cr_bytes_fix"), n=n)]


def check_unclosed_links(doc: Doc) -> list[Finding]:
    """E4 링크 괄호가 닫히지 않았다 (2026-08-26 · 298차).

    🔴 «E3 가 못 보는 자리» 다 — 괄호가 안 닫히면 마크다운이 링크로 «파싱하지 않으므로»
       목적지 검사의 대상이 아예 아니다. `검사 D15` 도 열쇠의 닻이 실재하면 통과한다.
       실사고: `0cd4f338`(v8.122)이 링크 2993건을 일괄 부착하며 15줄을 먹었고
       **사흘간 어느 검사도 울지 않았다**.
    🔴 «인라인 코드» 를 지우고 본다 — 안 지우면 오탐이 여섯이고 «여섯 다» 백틱 안이다.
       실측(2026-08-26): 마스킹 전 20건 중 6 오탐 → 마스킹 후 15건 «전부 진짜».
    🔴 «다음 `](` 까지» 만 본다 — 한 줄에 링크가 여럿이면 뒤 링크의 `)` 를
       앞 링크의 것으로 오인한다.
    """
    out: list[Finding] = []
    for i, line in enumerate(doc.lines, 1):
        if doc.in_fence[i - 1]:
            continue
        masked = INLINE_CODE.sub(lambda m: " " * len(m.group(0)), line)
        for m in LINK_OPEN.finditer(masked):
            rest = masked[m.end():]
            nxt = LINK_OPEN.search(rest)
            seg = rest[:nxt.start()] if nxt else rest
            if ")" not in seg:
                out.append(finding("E4.unclosed_link_paren", doc.rel, i, DL.t("E4.unclosed_link_paren_why"),
                                   v1=seg.strip()[:40]))
    return out


LINK = re.compile(r"\[[^\]]*\]\(([^)]+)\)")
# 링크와 그 바로 뒤의 숨은 열쇠 — 열쇠는 링크 바로 뒤의 `<!--r…-->` 로만 짝짓는다([SDD_tag_tool §11.5]<!--r877519856652-->)
LINK_KEYED = re.compile(r"\[[^\]]*\]\(([^)]+)\)(?:<!--r(\d{12,})-->)?")


def _secret_dest(doc: Doc, href: str, root: Path, docs_dir: Path | None = None) -> Path | None:
    """링크 목적지가 비밀 등급 폴더면 그 절대경로, 아니면 None ([DD-RM-62]<!--r524222906977--> · DD-RM-62).

    🔴 비밀 참조는 «경로» 로 알아본다 — 사람이 붙이는 고정 표시에 기대지 않는다(붙이기를 잊으면 샌다).
    문서 루트를 안 주면 그 문서가 든 첫 폴더로 본다 — 한 파일 검사(`run_one`)도 같은 판정을 받게.
    """
    base = docs_dir or root / Path(doc.rel).parts[0]
    rel = secret_link_target(href, doc.path, base)
    return base / rel if rel else None


def check_links(doc: Doc, root: Path) -> list[Finding]:
    """E3 깨진 상대 링크 + 앵커 금지. 코드 펜스 안은 건너뛴다 (명세 1).

    🔴 앵커(`#제목`)는 «렌더는 멀쩡하고 이동만 실패» 한다 ([체계 §5.3.1]<!--r813540782699-->).
       종전에는 `#` 뒤를 버려서, 규칙이 있는데도 재는 장치가 없었다 (2026-08-19).
    """
    out: list[Finding] = []
    for i, line in enumerate(doc.lines, 1):
        if doc.in_fence[i - 1]:
            continue
        # 인라인 코드 안의 링크 예시는 링크가 아니다
        bare = re.sub(r"`[^`]*`", "", line)
        for m in LINK_KEYED.finditer(bare):
            target, key = m.group(1), m.group(2)
            head, sep, frag = target.partition("#")
            t = head.strip()
            if re.match(r"^(https?|mailto|file):", t):
                continue                   # 외부 URL 의 조각은 우리 규칙 밖이다
            if sep and frag.strip():
                out.append(finding("E3.anchor_link", doc.rel, i, DL.t("E3.anchor_link_fix"),
                                   v1=target.strip()))
            if not t:
                continue                   # 같은 파일 안 앵커 — 위에서 이미 알렸다
            kind, src = judge_link(doc, t, key, root)
            if kind == LINK_OK:
                continue
            if kind == LINK_OUTSIDE:
                out.append(finding(NOTICE_E3, doc.rel, i, t=t, src=src))
                continue
            if kind == LINK_PENDING:
                out.append(finding(PENDING_E3, doc.rel, i, t=t))
                continue
            # 🔴 종전 단서(«sub repo 단독이면 정상»)를 걷었다 (2026-08-25 · 예정 117).
            #    목적지가 실재하면 위에서 이미 넘어가므로, 이 자리는 정의상
            #    «어디에도 없는 경로» 다 — 실측에서 오탐이 10/10 이었고
            #    그 문구 때문에 진짜 깨진 링크가 묵살됐다.
            #    대신 «상위에서 같은 꼬리가 사는가» 를 실제로 찾아 근거를 준다.
            note = _depth_hint(root, t) if kind == LINK_BROKEN_OUT else ""
            out.append(finding("E3.broken_link", doc.rel, i, note, t=t))
    return out


# ── 링크 하나의 갈래 — `E3` 와 `D65` 가 함께 쓴다 ([SR-275]<!--r797912766133--> · [SDD_tag_tool §11.5]<!--r877519856652--> · DD-RM-76) ──
#   🔴 경로가 루트 «밖» 이고 파일이 없을 때만 열쇠를 해소 흐름에 넣는다 — 루트 안의 끊긴 링크는
#      열쇠가 어디서 풀리든 깨진 링크다(그 파일은 이 저장소의 것이다).
#   🔴 층을 합친 집합으로 판정하지 않는다 — 어느 층에서 풀렸는지가 갈래를 정한다([SDD_tag_tool §11.4]<!--r425251845748-->).
LINK_OK = "ok"                     # 파일이 있다 · 비밀 참조
LINK_BROKEN_IN = "broken_in"       # 루트 안의 끊긴 링크
LINK_BROKEN_OUT = "broken_out"     # 루트 밖 — 열쇠가 없거나 (1) · (1b)에서 풀리거나 어디서도 안 풀린다
LINK_OUTSIDE = "outside"           # 루트 밖 — 열쇠가 (2) 규격 사전 · (3) 밖 캐시에서 풀린다
LINK_PENDING = "pending"           # 루트 밖 — (1) · (1b) · (2)에서 안 풀리고 밖 캐시 파일이 없다


def judge_link(doc: "Doc", t: str, key: str | None, root: Path,
               docs_dir: Path | None = None) -> tuple[str, str]:
    """링크 경로 하나를 판정한다 — (갈래, 출처). 출처는 `LINK_OUTSIDE` 일 때만 찬다.

    `docs_dir` — 비밀 참조를 알아볼 문서 루트. 안 주면 그 문서가 든 첫 폴더다(`_secret_dest`).
    🔴 저장소 루트의 파일(`CLAUDE.md`)은 든 폴더가 없어 꼭 준다 — 안 주면 비밀 판정이 늘 서지 않는다(DD-RM-76).
    """
    dest = resolved(doc.path.parent / t)
    if dest.exists():
        return LINK_OK, ""
    if _secret_dest(doc, t, root, docs_dir):
        return LINK_OK, ""             # 비밀 참조 — 대상이 없는 것은 «의도된 부재» 다(DD-RM-62)
    try:
        dest.relative_to(resolved(root))
        return LINK_BROKEN_IN, ""
    except ValueError:
        pass
    if not key:
        return LINK_BROKEN_OUT, ""
    rs = str(resolved(root))
    if key in (_local_anchor_numbers(rs) or ()) or key in _sibling_numbers(rs):
        return LINK_BROKEN_OUT, ""     # (1) · (1b) — 원본이 곁에 있으니 경로를 고칠 수 있다
    spec, cache = _external_layers(rs)
    if key in spec:
        return LINK_OUTSIDE, DL.t("E3.spec_source")
    if key in cache:
        return LINK_OUTSIDE, cache[key]
    if not _has_external_cache(Path(rs)):
        return LINK_PENDING, ""
    return LINK_BROKEN_OUT, ""


def _depth_hint(root: Path, target: str) -> str:
    """root 밖으로 나간 링크의 «꼬리» 가 상위 한 단계 안에 사는가.

    산다면 깨진 이유는 «없는 파일» 이 아니라 «어긋난 깊이» 다 — 그것을 짚어 준다.
    🔴 상위 «한 단계» 까지만 본다 — 계속 올라가면 남의 저장소 파일을 근거로 삼는다.
    """
    tail = target.lstrip("./")
    while tail.startswith("../"):
        tail = tail[3:]
    if not tail:
        return ""
    parent = resolved(root).parent
    for base in (parent, *(d for d in parent.iterdir() if d.is_dir())):
        try:
            if (base / tail).exists():
                # 🔴 «어디에» 있는지 밝힌다 — 안 밝히면 그것이 새 면죄부가 된다.
                #    남의 저장소에 같은 경로가 있을 수 있고, 그때 읽는 사람은
                #    「괜찮다」가 아니라 「남의 파일을 가리켰다」로 읽어야 한다.
                where = DL.t("E3.depth_parent") if base == parent else base.name + "/"
                return DL.t("E3.depth_hint", where=where)
        except OSError:
            continue
    return ""


def check_ambiguous(doc: Doc) -> list[Finding]:
    """W2 모호 폭 문자. 박제·누적 문서·변경이력 구역·설명용 예시는 제외 (명세 2 · 체계 §6).

    🔴 «생성 색인» 도 제외한다 (체계 §5.6 `W2` 행 · 2026-08-24).
       손으로 못 고치고, 원본이 하필 **그 문자를 «다룬» 제목**일 수 있다 —
       실측: `v7.5` 「단계 번호에서 원문자(①)를 뺐다」가 색인에서 울었는데,
       색인은 생성물이고 원본 제목의 `①` 은 «무엇을 뺐는지» 가리키는 글자라
       어느 쪽도 고칠 수 없었다. `검사 D15` 와 방향이 반대인 판정이다.
    """
    if doc.frozen_lines or doc.frontmatter.get("type", "") in GENERATED_INDEX_TYPES:
        return []
    out: list[Finding] = []
    for i, line in enumerate(doc.lines, 1):
        if doc.in_changelog[i - 1] or not AMBIGUOUS.search(line):
            continue
        # 백틱 안에만 있으면 '그 문자를 설명하는 예시'다 — 정당하다
        outside = re.sub(r"`[^`]*`", "", line)
        if not AMBIGUOUS.search(outside):
            continue
        found = "".join(sorted(set(AMBIGUOUS.findall(line))))
        out.append(finding("W2.ambiguous_width_char", doc.rel, i, line.strip()[:60], found=found))
    return out


CIRCLE_HEAD = re.compile(
    r"^(?:\s*(?:>\s*)?(?:[-*]\s+|\d+\.\s+|#{1,6}\s+)?)[\U0001F534\U0001F7E1\U0001F7E2⬜]\s")


def check_circle_emphasis(doc: Doc) -> list[Finding]:
    """W9 색 원이 줄 «머리» 에 장식으로 붙었다 ([체계 §1.2.1]<!--r136815639996-->).

    🔴 «줄 머리» 만 본다. 표 안과 문장 중간은 빼는데, 그 둘은 기계로 못 가른다 —
       표는 상태·가부 열이 흔하고(부정 값에는 색을 안 붙인다), 문장 중간은
       기호를 «언급» 하는 자리가 섞인다. 2026-08-04 실측에서 표 판정은 오판이 셋이었고
       줄 머리는 50건 처리에 오판이 0 이었다. **잡을 수 있는 것만 잡는다.**
    """
    if doc.frozen_lines:
        return []
    out: list[Finding] = []
    symdef = 0
    for i, line in enumerate(doc.lines, 1):
        in_code = doc.in_fence[i - 1]
        # 🔴 기호 «정의» 는 그 문구 다음 줄에 온다 — 같은 줄만 보면 오탐이 난다(실측 3건)
        # 🔴 주어를 넣지 않는다 — 「이 문서가/이 설계가/이 파일이 쓰는 기호」가 다 같은 자리다.
        #    2026-08-06 에 문서가 주어를 바꾸자 예외가 조용히 깨졌다(SDD 분할).
        if any(k in line for k in ("쓰는 기호", "표기 규칙", "기호를 쓰면")):
            symdef = 4
        elif symdef:
            symdef -= 1
        # 코드 블록은 열 정렬이 걸려 있고, 정의처는 그 기호를 설명하는 자리다
        if in_code or symdef or doc.in_changelog[i - 1] or not CIRCLE_HEAD.match(line):
            continue
        out.append(finding("W9.color_dot_line_head", doc.rel, i, line.strip()[:60]))
    return out


def _is_progress_doc(rel: str) -> bool:
    """진척·보고 계열인가 — W3 골격 예외의 대상 ([체계 §5.6.1]<!--r337233200915--> · [체계 §4.13.3]<!--r781179298565-->).

    🔴 이름 하나가 아니라 «자리» 로 판정한다. `feature_task` 가 폴더로 나뉘면
       골격이 `feature_task/phase_NN_….md` 로 내려가는데(v8.38), 이름만 보면
       그 골격이 예외에서 빠져 오탐이 된다.
    """
    p = Path(rel)
    return p.name in PROGRESS_NAMES or p.parent.name in PHASE_DIRS


def _status_of(fm: dict) -> frozenset[str]:
    """frontmatter «사전» 에서 status 를 집합으로 — `Doc` 없이 읽는 자리용.

    `Doc.status` 와 같은 규칙이다. 두 벌이 된 이유는 이 자리가 `load()` 를 거치지
    않고 사전만 들고 있기 때문이다 — 규칙이 갈리지 않도록 한 함수를 부른다.
    """
    raw = fm.get("status", "").strip()
    if raw.startswith("[") and raw.endswith("]"):
        return frozenset(v.strip() for v in raw[1:-1].split(",") if v.strip())
    return frozenset([raw]) if raw else frozenset()


def check_frontmatter(doc: Doc) -> list[Finding]:
    """F1 누락 · F2 status 규격 · W3 골격 문서 (명세 3·5·6).

    🔴 CLI 규격 파일은 통째로 면제다 (2026-08-08 · Phase 58) — 그 frontmatter 는
       CLI 로더의 것이라 이 절의 규격이 «적용 대상이 아니다».
       판정은 이름이 아니라 «모양» 이다(`_is_cli_spec` · 2026-09-02 · Q-81).
    """
    if _is_cli_spec(doc):
        return []
    out: list[Finding] = []
    if not doc.frontmatter:
        return [finding("F1.missing_frontmatter", doc.rel, 1)]
    for key in REQUIRED_FM:
        if key not in doc.frontmatter:
            out.append(finding("F1.missing_key", doc.rel, 1, "", key=key))
    # F3 — 규격 밖 «키». F2 는 status 의 값만 본다 ([체계 §5.2]<!--r703342184161-->)
    for key in doc.frontmatter:
        if key not in VALID_FIELDS:
            out.append(finding("F3.field_not_listed", doc.rel, 1, DL.t("F3.field_not_listed_fix"), key=key))
    # F2 — status 의 «값». 🔴 목록 표기(`[closed, corrected]`)는 «원소마다» 본다
    #      ([체계 §5.2.1]<!--r497268568364--> 축 4). 통째로 비교하면 규격이 허용한 표기가 그 자리에서 걸린다.
    bad = sorted(s for s in doc.status if s and s not in VALID_STATUS)
    if bad:
        out.append(finding("F2.status_not_listed", doc.rel, 1, DL.t("F2.status_not_listed_fix"),
                           v1=' · '.join((repr(s) for s in bad))))
    # F4 — 규격 밖 «type 값». 수명주기를 여기서 유도하므로([체계 §5.2.2]<!--r724679467044-->) 틀리면 박제 판정이 뒤집힌다
    doctype = doc.frontmatter.get("type", "")
    if doctype and doctype not in VALID_TYPE:
        out.append(finding("F4.type_not_listed", doc.rel, 1, DL.t("F4.type_not_listed_fix"), doctype=doctype))
    # W3 — frontmatter 만 본다. 본문에서 규칙을 설명하는 줄은 골격이 아니다 (명세 6)
    #   v7.23 — «형식 골격»은 뺀다 ([체계 §5.6.1]<!--r337233200915-->). W3 의 목적은 [체계 §5.9]<!--r333758366061--> 상위 링크 탐지기가
    #   빈 문서에 속는 것을 막는 일인데, 진척서·walkthrough 는 그 사슬 밖이다.
    #   사슬은 계획서가 잇는다. 대신 «없는 것»을 D2 가 잡는다.
    #   v8.38 — Phase 파일도 뺀다. feature_task 가 폴더로 나뉘면 «형식 골격» 이
    #   feature_task/phase_01_skeleton.md 로 내려간다([체계 §4.13.3]<!--r781179298565-->). 이름만 보면
    #   그 골격이 예외에서 빠져 오탐이 된다 — 사슬 밖인 것은 그대로다.
    if "skeleton" in doc.status and not _is_progress_doc(doc.rel):
        out.append(finding("W3.skeleton_doc", doc.rel, 1, DL.t("W3.check_trigger")))
    # L3 — 정정은 배너와 함께여야 한다. 없으면 틀린 본문이 먼저 읽힌다 ([체계 §6.3]<!--r667619027834-->)
    if "corrected" in doc.status:
        head = doc.lines[doc.fm_end + 1:doc.fm_end + 26]
        if not any(CORRECTION_BANNER.match(l) for l in head):
            out.append(finding("L3.missing_correction_banner", doc.rel, doc.fm_end + 1,
                               DL.t("L3.place_banner")))
    return out


# ── [체계 §5.2.1]<!--r497268568364--> status 의 «축» 넷 ─────────────────────────────
#   한 축에서 값을 «둘» 고르면 모순이다 — `[draft, reviewed]` 는 작성 중이면서 검토 완료다.
#   🔴 종전 규격은 「목록을 허용한다」고만 적어 이것을 막지 않았다(v8.67 에서 한 줄을 더했다).
STATUS_AXIS = {
    "draft": "진행도", "reviewed": "진행도", "stale": "진행도", "skeleton": "진행도",
    "closed": "종료",
    "accepted": "결정", "proposed": "결정", "superseded": "결정",
    "corrected": "정정",
}
# 축 2(`closed`)·축 3(결정)을 쓸 수 있는 type — [체계 §5.2.3]<!--r565838243793--> 표를 그대로 옮긴 것이다.
CLOSED_TYPES = {"work_plan", "work_task", "walkthrough", "phase", "runbook"}
DECISION_TYPES = {"decision"}


def check_type_status(doc: Doc) -> list[Finding]:
    """F5 `type` × `status` 허용 조합 ([체계 §5.2.3]<!--r565838243793--> · 2026-08-16).

    🔴 «모르는 것은 판정하지 않는다» — 옛 값(`LEGACY_TYPE`)은 건너뛴다.
       `log` 하나가 다섯 종류를 덮으므로 그 문서가 작업 문서인지 알 수 없다.
       그래서 이 검사의 값은 **예정 51 이 새 값을 붙일수록 자란다.**

    보는 것 둘 — (1) 축 2·3 을 쓸 자격이 있나 (2) 같은 축에서 둘을 골랐나.
    """
    t = doc.frontmatter.get("type", "")
    if not t or t in LEGACY_TYPE or t not in VALID_TYPE:
        return []                       # 규격 밖 값은 `F4` 가 이미 짚는다
    out: list[Finding] = []
    seen: dict[str, str] = {}
    for s in sorted(doc.status):
        axis = STATUS_AXIS.get(s)
        if axis is None:
            continue                    # 규격 밖 값은 `F2` 의 몫이다
        if axis in seen:
            out.append(finding("F5.two_on_one_axis", doc.rel, 1, DL.t("F5.two_on_one_axis_fix"),
                               axis=axis,
                               v1=seen[axis],
                               s=s))
        else:
            seen[axis] = s
    if "closed" in doc.status and t not in CLOSED_TYPES:
        out.append(finding("F5.closed_not_allowed", doc.rel, 1, DL.t("F5.closed_not_allowed_fix"), t=t))
    dec = sorted(doc.status & set(DECISION_STATUS))
    if dec and t not in DECISION_TYPES:
        out.append(finding("F5.decision_state_not_allowed", doc.rel, 1,
                           DL.t("F5.decision_state_not_allowed_fix"),
                           t=t,
                           v1=dec[0]))
    return out


DECISION_STATUS = ("accepted", "proposed", "superseded")

# ── W14 최상위 구역 ([체계 §5.2.4]<!--r105895485722-->) ──────────────────────────────
#   🔴 «필수» 인 것만 본다. 표의 「없다」는 **금지가 아니라 «요구하지 않는다»** 로 읽는다 —
#      금지로 읽으면 이미 이력을 가진 Phase 파일이 그 자리에서 위반이 된다.
CHAIN_TYPES = {"mrs", "ocd", "syrs", "sdd", "test"}
NEEDS_CHANGELOG = CHAIN_TYPES | {
    "feature_plan", "work_plan", "rule_file", "feature_task", "work_task",
    "project_task", "module_task", "walkthrough", "analysis", "decision",
    "moc", "reference", "guide", "glossary",
    "template",          # [체계 §5.2.4]<!--r105895485722--> — `moc`·`reference`·`guide` 와 같은 줄이다(v8.69)
    # 🔴 사슬 집계는 «생성 색인» 과 다르다 (v8.152) — 표 본문만 생성물이고
    #    판단 구역은 사람이 쓴다. 그래서 변경이력을 «갖는다».
    "traceability",
}
NEEDS_GLOSSARY = CHAIN_TYPES | {"feature_plan", "work_plan"}
GLOSSARY_HEADING = re.compile(r"^ {0,3}#{1,6}\s*(?:📖\s*)?(?:용어|단어)")
# 🔴 사슬 문서는 «이름» 까지 규격이다 ([체계 §5.2.4]<!--r105895485722--> · v8.143).
#    「개정 이력」·「Changelog」로 적으면 위치 규정도 `grep` 도 그 구역을 못 찾는다.
#    실사고: `typed_manifest_design` 이 `### 개정 이력` 으로 «넉 달» 어겼고
#    그 구역이 문서 «맨 앞» 에서 36.6% 를 차지하고 있었다.
#    🔴 사슬 «밖» 은 느슨하게 둔다 — 옛 표기를 가진 다른 계열까지 깨우면 경보 피로다([체계 §5.6.3]<!--r384691331686-->).
# 🔴 `sdd_top` 을 회수하며 `sdd` 를 `CHAIN_TYPES` 로 올렸다 (v8.184).
STRICT_CHANGELOG_TYPES = CHAIN_TYPES
STRICT_CHANGELOG = re.compile(rf"^ {{0,3}}#{{1,6}}\s*변경\s*이력{GLOSS}\s*$")   # 병기를 받는다(DD-RM-59)
TABLE_RULE = re.compile(r"^\s*\|[\s:|-]*-[\s:|-]*\|\s*$")   # 표의 «구분선» 한 줄
ANY_HEAD = re.compile(r"^#{1,6}\s")        # 제목 — «층 무관» 이다 (Q-228 · 2026-09-09)
BODY_START = re.compile(                   # 여기부터는 본문이다 — 머리글 표가 설 자리가 아니다
    r"^(?:[-*+]\s|\d+\.\s|```|~~~|---\s*$|===)")


def head_table_span(lines: list[str],
                    in_fence: list[bool] | None = None) -> tuple[int, int] | None:
    """머리글 표의 줄 범위 — 첫 «제목» 과 «본문 시작» 사이의 첫 표 ([체계 §5.1.1]<!--r561244327749-->).

    🔴 «크기» 가 아니라 «경계» 다 — frontmatter 가 자라도 창이 안 먹힌다.
       460차가 frontmatter 를 닫는 `---` 로 끊은 것과 같은 꼴이나, 머리글 표에는
       종결 기호가 없어 **«본문이 시작되는 자리» 에서 끝을 빌려 온다.**

    🔴 «어디서 멈추나» 가 «어디서 시작하나» 보다 어렵다 — 두 갈래를 거쳐 왔다(Q-228).
       (1) 「frontmatter 뒤 첫 표」는 머리글 표가 «없는» 문서에서 본문 표를 문다(30건 이상).
       (2) 「첫 제목 ~ 다음 제목」은 본문이 «목록으로» 시작하는 문서에서 문다 —
           `phase_19.md` 가 실물이다. 제목만 보면 목록 안의 표까지 내려간다.
       그래서 목록·코드펜스·수평선을 **본문의 시작**으로 함께 센다.

    🔴 인용 블록(`>`)과 빈 줄은 지나간다 — `> [!WARNING]` 배너가 제목과 표 사이에 흔하다.
    🔴 시작점은 `#` 만이 아니다 — `## Phase 16` 처럼 «두 단계» 로 시작하는 문서가
       235건이다(2026-09-09 · 문서 2,093개). 종전 규칙은 그 전부에서 `None` 을 냈다.
    🔴 못 찾으면 `None` — 「머리글 표가 없다」가 답이다(`검사 W14` 가 그것을 묻는다).
    """
    def live(i: int) -> bool:
        return in_fence is None or i >= len(in_fence) or not in_fence[i]

    start = None
    for i, line in enumerate(lines):
        if live(i) and ANY_HEAD.match(line):
            start = i
            break
    if start is None:
        return None
    seen_body = False                      # 제목이 연달으면 아직 «머리» 다
    for i in range(start + 1, len(lines)):
        if not live(i):
            continue
        line = lines[i]
        if TABLE_RULE.match(line):
            a = i - 1
            while a > start and lines[a - 1].strip().startswith("|"):
                a -= 1
            b = i + 1
            while b < len(lines) and lines[b].strip().startswith("|"):
                b += 1
            return a, b
        if ANY_HEAD.match(line):
            if seen_body:
                return None                # 머리 구역이 표 없이 끝났다
            continue
        if BODY_START.match(line.strip()):
            return None                    # 본문이 시작됐다 — 아래 표는 본문의 것이다
        if line.strip() and not line.strip().startswith(">"):
            seen_body = True


def head_table_lines(doc: "Doc") -> list[int]:
    """`Doc` 의 머리글 표 줄 번호 — 펜스 밖만.

    🔴 못 찾으면 «빈 목록» 이다 — 종전에는 30줄 창으로 떨어졌는데,
       그 창이 «본문 표» 를 머리글 표로 집어 진짜 누락을 가렸다(Q-228 · 25건).
       「없다」가 답인 자리이므로 감추지 않는다.
    """
    span = head_table_span(doc.lines, doc.in_fence)
    if span is None:
        return []                          # 머리글 표가 «없다» — 볼 행이 없는 것이 답이다
    return [i for i in range(*span) if not doc.in_fence[i]]


def check_zones(doc: Doc, root: Path | None = None) -> list[Finding]:
    """W14 최상위 구역이 빠졌다 ([체계 §5.2.4]<!--r105895485722--> · 2026-08-16).

    🔴 «래칫» 이다 — 새 임계값을 만들지 않고 **기존 경고 기준선**이 그 일을 한다.
       실측(2026-08-16 · 5루트): 값이 이미 붙은 350건 중 **255건에 변경이력이 없다.**
       목표치로 켜면 경고가 죽으므로 기준선이 옛것을 흡수하고 **새것만** 막는다.

    🔴 옛 값은 건너뛴다 — `log` 하나가 다섯 종류를 덮어 어느 행인지 모른다.
    """
    t = doc.frontmatter.get("type", "")
    if not t or t in LEGACY_TYPE or t == "stub" or t not in VALID_TYPE:
        return []
    out: list[Finding] = []
    body = doc.lines[doc.fm_end + 1:]
    if head_table_span(doc.lines, doc.in_fence) is None:
        out.append(finding("W14.missing_head_table", doc.rel, doc.fm_end + 1, DL.t("W14.head_table_purpose")))
    # 🔴 «머리글 행으로 위임» 은 규격이 «아니다» (2026-08-17 되돌림). [체계 §5.2.4]<!--r105895485722--> 는
    #    `rule_file` 도 **구역을 두고 그 안에 색인 포인터**를 넣으라고 정한다 — 구역 제목이
    #    있어야 `grep '^## 변경이력'` 이 찾는다([체계 §5.1]<!--r682374265893-->). 머리글 행만으로 빼면
    #    **검사가 규격보다 느슨해져** 진짜 누락이 숨는다. 실측 10건은 오탐이 아니라 미이행이었다.
    if t in NEEDS_CHANGELOG and not any(
            CHANGELOG_HEADING.match(l) for i, l in enumerate(body)
            if not doc.in_fence[doc.fm_end + 1 + i]):
        out.append(finding("W14.missing_changelog", doc.rel, 1, DL.t("W14.type_requires_changelog", t=t)))
    if t in STRICT_CHANGELOG_TYPES:
        live = [l for i, l in enumerate(body) if not doc.in_fence[doc.fm_end + 1 + i]]
        heads = [l for l in live if CHANGELOG_HEADING.match(l)]
        if heads and not any(STRICT_CHANGELOG.match(l) for l in heads):
            out.append(finding("W14.changelog_name", doc.rel, 1, DL.t("W14.exact_changelog_name"),
                               v1=f'{heads[0].strip()!r}'))
    # 🔴 «절 노드» 의 조각은 용어표를 진입점에 위임한다 (v8.181 · ADR-DS-0028).
    #    [체계 §5.2.4]<!--r105895485722--> 가 `rule_file` 에 선택으로 둔 근거가 그대로 적용된다 —
    #    조각마다 표를 두면 정본이 열넷으로 갈린다. 판정은 «선언» 이 한다.
    fragment = False
    if root is not None:
        try:
            fragment = in_section_node(root, root / doc.rel.split("/")[0], doc)
        except Exception:
            fragment = False
    if t in NEEDS_GLOSSARY and not fragment and not any(GLOSSARY_HEADING.match(l) for l in body):
        out.append(finding("W14.missing_glossary", doc.rel, 1, DL.t("W14.type_requires_glossary", t=t)))
    return out

SECTION_NAME = re.compile(r"^completed_(\d+)_(\d+)\.md$")
EARLY_NAME = "completed_000_early.md"
NTH_ITEM = re.compile(r"\((\d+)차\)")
NTH_CELL = re.compile(r"^\|\s*(\d+)\s*\|")      # 색인 표의 «차수» 열 ([체계 §4.13.2]<!--r263143846134-->)


def _nth_numbers(doc: Doc) -> set[int]:
    """그 구간 파일이 담은 차수 — 표기가 «둘» 이라 둘 다 읽는다.

    🔴 종전에는 `(169차)` 라는 괄호 표기만 읽었다. 그런데 항목이 파일로 빠지면
       구간 파일은 «색인» 이 되고 차수는 **표의 첫 칸**에만 남는다([체계 §4.13.2]<!--r263143846134--> 예시).
       **한쪽만 읽으면 폴더로 옮기는 순간 이 검사가 눈을 감는다** —
       자기가 권고한 이행(*"새 구간부터는 폴더"*)을 마치는 자리에서 죽는 셈이었다.

    🔴 코드블록 안은 세지 않는다 — 작성예시가 차수를 담고 있어 그대로 걸린다.
    """
    out: set[int] = set()
    for i, line in enumerate(doc.lines):
        if doc.in_fence[i]:
            continue
        out |= {int(n) for n in NTH_ITEM.findall(line)}
        m = NTH_CELL.match(line)
        if m:
            out.add(int(m.group(1)))
    return out


def check_section_rollover(doc: Doc) -> list[Finding]:
    """W12 완료 구간이 찼다 ([체계 §4.13.2]<!--r263143846134-->).

    **파일 이름이 상한을 말한다** — `completed_121_150.md` 는 150차까지다.

    🔴 «문서 단위» 다. 판정에 다른 파일과의 대조가 없으므로 `run_one` 에서 돌고,
       그래야 `hook H2` 가 **항목을 적는 그 자리에서** 잡는다.
       종전에는 이 판정 자체가 없어 **16건이 밀렸다**(121~150 파일에 166차까지).
       `검사 W10` 이 같은 이유로 문서 단위에 있다([SDD_RM §2.3]<!--r132571989905-->).

    🔴 초기 구간(`completed_000_early`)은 «나누는 날» 닫힌다([초기구간]<!--r555925399849--> · v8.247) —
       폭이 없어 «찼다» 가 되지 않으므로, 옆에 번호 구간이 없으면 새 항목이 거기로 간다.
       실측(2026-10-11): `triangle_game` 에서 나눈 뒤의 항목 160건이 그렇게 쌓였다.
       형제 파일의 «이름» 만 보므로 문서 단위가 그대로다.
       `module_task/` 의 구간은 경계를 상위에서 물려받아 대상 밖이다.
    """
    if doc.name == EARLY_NAME:
        if doc.path.parent.name != "Project_Task":
            return []
        if any(SECTION_NAME.match(p.name) for p in doc.path.parent.iterdir()):
            return []
        return [finding("W12.no_numbered_range", doc.rel, 1, DL.t("W12.open_first_range"))]
    m = SECTION_NAME.match(doc.name)
    if not m:
        return []
    hi = int(m.group(2))
    over = sorted(n for n in _nth_numbers(doc) if n > hi)
    if not over:
        return []
    return [finding("W12.range_full", doc.rel, 1,
                    DL.t("W12.open_next_range", v1=f'{hi + 1:03d}', v2=f'{hi + 30:03d}'),
                    hi=hi,
                    v1=over[0],
                    v2=over[-1])]


def check_completed_split(doc: Doc) -> list[Finding]:
    """W13 완료 구역을 «안 나눴다» ([체계 §4.13.2]<!--r263143846134--> · 2026-08-16).

    규격은 *"만들 때부터 · 조건이 없다"* 인데 **「나누었는가」를 묻는 자리가 없었다.**
    `W8` 은 `§3` 에서 항목의 «링크와 길이» 만 보므로, 진입점에 그대로 쌓아도 조용했다.

    🔴 «문서 단위» 다 — 이름과 절 구조만으로 판정되고 대조가 없다(`SDD §2.3`).
       그래서 `run_one` 에서 돌고 `hook H2` 가 **항목을 적는 그 자리에서** 잡는다.

    🔴 문서 하나에 «한 번만» 낸다. 항목마다 내면 안 나눈 문서에서 수십 건이 쏟아져
       나머지 지적을 덮는다 — 경보 피로가 검사를 죽이는 흔한 경로다.

    🔴 `module_task.md` 도 대상이다 — 부모 구간이 하나여도 진입점은 «색인» 이다
       (체계 §4.14.2 · 이 규격은 v8.64 가 정했다).
    """
    if doc.name not in TASK_FILES:
        return []
    sec = 0
    for i, line in enumerate(doc.lines, 1):
        if doc.in_fence[i - 1]:
            continue
        s = task_section_of(line)
        if s is not None:
            sec = s
            continue
        if line.startswith("## "):
            sec = 0                     # 번호 없는 `##` 에서 구역을 닫는다 (W8 과 같다)
            continue
        if sec != 3:
            continue
        # 🔴 모양이 둘이다 — 날짜 «불릿» 과 표 «행». 앞만 보면 표로 바꿔 우회된다.
        #    색인 표의 행은 반드시 `completed_…` 를 가리키므로 그것으로 가른다.
        table_item = (line.startswith("|") and LINK.search(line)
                      and "completed_" not in line)
        if DATE_ITEM.match(line) or table_item:
            return [finding("W13.not_split", doc.rel, i, DL.t("W13.index_table", stem=doc.path.stem))]
    return []


def check_filename_type(doc: Doc) -> list[Finding]:
    """L4 파일명 ↔ type 불일치 ([체계 §5.2.2]<!--r724679467044-->).

    `L1` 과 «축이 다르다» — 저쪽은 폴더, 이쪽은 이름이다.
    한 함수에 합치면 어느 축에서 걸렸는지 출력으로 갈리지 않는다.
    """
    # 🔴 폐기된 이름은 «침묵» 이 아니라 «지적» 이다 (2026-08-16 회수).
    #    개명 뒤 옛 이름을 그냥 지우면 `L4` 는 판정하지 않고 통과시킨다 —
    #    관용을 걷은 자리가 «검사 없는 자리» 로 바뀌어 옛 이름이 조용히 되살아난다.
    #    되살아나는 경로가 실재한다: `subtree pull` 이 하위 저장소의 옛 파일을
    #    «추가» 로 되돌려 놓는다(2026-08-16 실측 2건).
    # 🔴 이름이 «고정» 이 아니라 «접두» 인 계열 ([체계 §5.2.0]<!--r227778700382--> · v8.63).
    #    `entry_<날짜>_<slug>.md` 는 slug 가 매번 달라 FILENAME_TYPES 로 못 적는다.
    for pre, want in PREFIX_TYPES.items():
        if doc.name.startswith(pre):
            t = doc.frontmatter.get("type", "")
            if not t or t == "stub" or t in want:
                return []
            return [finding("L4.prefix_type_mismatch", doc.rel, 1,
                            DL.t("L4.prefix_expects_type", v1=' · '.join(sorted(want))),
                            pre=pre,
                            t=t)]
    if doc.name in LEGACY_NAMES:
        return [finding("L4.retired_name", doc.rel, 1, DL.t("L4.rename_to", v1=LEGACY_NAMES[doc.name]),
                        name=doc.name)]
    # 🔴 정책 문서는 «자리» 로 잠근다 ([DD-DS-31]<!--r162171137738-->) — `policy.md` 는 흔한 이름이라
    #    이름만으로 잠그면 다른 폴더의 같은 이름이 걸린다. 양쪽을 다 본다 — 자리 ↔ type.
    t = doc.frontmatter.get("type", "")
    at_policy = tuple(Path(doc.rel).parts[-2:]) == ("secret", "policy.md")
    if t and t != "stub" and at_policy != (t == "secret_policy"):
        return [finding("L4.secret_policy_mismatch", doc.rel, 1, DL.t("L4.secret_policy_rule"), t=t)]
    allowed = FILENAME_TYPES.get(doc.name)
    if not allowed:
        return []                       # 이름이 규격에 없으면 판정하지 않는다
    if doc.name in FILENAME_TYPES_WORKS_ONLY and "Works" not in doc.rel.split("/"):
        return []                       # 위 주석 — `L1` 과 충돌하는 자리를 뺀다
    t = doc.frontmatter.get("type", "")
    if not t or t == "stub":            # stub 은 어디에나 놓인다 ([체계 §5.10]<!--r591963742349-->)
        return []
    if t in allowed:
        return []
    want = " · ".join(sorted(allowed))
    return [finding("L4.name_type_mismatch", doc.rel, 1, DL.t("L4.name_expects_type", want=want),
                    name=doc.name,
                    t=t)]


def check_placement(doc: Doc) -> list[Finding]:
    """L1 type ↔ 폴더 불일치 ([체계 §5.2.2]<!--r724679467044-->).

    수명주기를 type 에서 유도하므로, type 이 틀리면 박제와 갱신이 뒤바뀐다.
    """
    t = doc.frontmatter.get("type", "")
    if not t or t == "stub":            # stub 은 어디에나 놓인다 ([체계 §5.10]<!--r591963742349-->)
        return []
    # README.md 는 «어느 폴더에 있어도» 그 폴더의 문서 지도다 → moc 을 허용한다.
    #    실측(2026-07-30 triangle_game): Implementation/<Unit>/README.md 8건이
    #    Unit 색인 역할인데 L1 이 걸렸다. 폴더 규칙보다 «파일의 역할» 이 우선한다.
    name = doc.rel.split("/")[-1]
    if name == "README.md" and t == "moc":
        return []
    # 🔴 «어느 폴더에나 오는» 종류가 셋 있다 (2026-08-16 예정 51 · `template` 은 v8.69).
    #    glossary  — Unit 단위 용어집이 `Implementation/<Unit>/glossary.md` 로 산다.
    #    rule_file — 「폴더가 된 문서」의 규칙 파일이라 그 폴더가 어디든 따라간다(체계 §4.15).
    #    template  — 그 짝 문서다. 규칙 파일과 «같은 자리» 에 사므로 같이 따라간다.
    #    폴더 표에 값마다 더하면 새 폴더가 생길 때마다 또 더해야 한다 — 예외로 둔다.
    #    🔴 실물이 그것을 요구한다 — `documents/SDD/020_SDD_rule_monitoring/` 처럼 «등록된 폴더 안» 에
    #       폴더가 된 문서가 선다. 폴더 표로 갔다면 SDD 에 `rule_file`·`template` 을 더해야 했다.
    #    🔴 두 꼴을 함께 받는다 — 체계 조각은 `980_`(v8.182 관행)이고
    #       SDD 조각은 아직 `98_` 다(개명은 예정 `Q-212`).
    #    🔴 이름을 «정확히» 본다 — `startswith` 로 넓히면 `glossary_candidates.md`
    #       같은 «후보 목록» 이 용어집으로 잡힌다(실측 1건).
    #   옛 이름 `98_glossary.md` 는 «안 옮긴» 저장소를 받으려고 남긴다(SR-55 예외).
    if t == "glossary" and name in ("glossary.md", "980_glossary.md",
                                    "98_glossary.md"):   # 옛 이름 — 안 옮긴 저장소
        return []
    if t in ("rule_file", "template"):
        return []
    parts = doc.rel.split("/")          # 예: documents/Works/<issue>/plan.md
    if len(parts) < 3:
        allowed, where = ROOT_TYPES, "문서 루트"
    else:
        folder = parts[1]
        if folder not in FOLDER_TYPES:
            return []                   # 모르는 폴더는 판정하지 않는다 (오탐 방지 — [skillization 계획서 §4.2]<!--r196404732546-->)
        # 🔴 «어느 폴더든 변경이력을 가질 수 있다» (2026-08-08 · Project_Task 예정 16(b)).
        #    폴더 type 규칙은 «그 폴더가 담는 문서» 를 정하는 것이지 변경이력을 막는 것이 아니다.
        #    막으면 우회가 생긴다 — SDD/ 의 변경이력이 `type: sdd` 로 있는 것이 그 예다.
        #    체계 documentation_system/ 은 폴더가 미등록이라 «우연히» 통과하고 있었다.
        if doc.path.name == CHANGELOG_FILE or doc.path.parent.name == CHANGELOG_DIR:
            return []
        allowed, where = FOLDER_TYPES[folder], f"{folder}/"
    if t in allowed:
        return []
    return [finding("L1.type_folder_mismatch", doc.rel, 1,
                    DL.t("L1.allowed_types", v1=', '.join(sorted(allowed))),
                    t=t,
                    where=where)]


COMPLETED_SECTION = re.compile(r"^#{2,3}\s*\d*\.?\s*완료")


def in_completed_archive(path: Path) -> bool:
    """그 파일이 «완료 아카이브» 안에 있나 — 파일 전체가 완료 구역이다.

    🔴 `parent.name` 으로 물으면 구간이 «폴더» 가 된 뒤 항목 파일을 놓친다
       ([체계 §4.13.2]<!--r263143846134--> · v8.63). 그때 `W4` 는 «침묵» 쪽으로 깨진다 —
       완료 등재를 못 찾으면 종료된 issue 를 영영 짚지 않는다.
    """
    return any(part in TASK_DIRS for part in path.parts)


# ── W4 가 «종료 표시» 를 묻는 계열 ([체계 §5.2.2]<!--r724679467044-->) ──────────────
#   🔴 «회수된 값을 쓰면 조건이 성립하지 않는다.» 2026-08-16 에 옛 type 넷이 걷혔는데
#      이 자리가 `plan`·`log` 에 묶인 채 남아 **검사가 조용히 죽어 있었다**
#      (2026-08-21 확인 · 대상 문서 0건 · 보고 0건 · 예정 97).
#      시험도 같은 «화석 fixture» 를 써서 초록이었다 — 그래서 아래 불변식을 시험이 단언한다:
#      CLOSURE_TYPES ⊆ VALID_TYPE (tests: TestTypeSetsAreWithinSpec).
#   🔴 `walkthrough` 는 넣지 «않는다» — type 만으로 박제가 확정되어 W2 오탐이 원리적으로 없다.
#      실측(2026-08-21): 넣으면 22건이 뜨고 그중 **9건이 골격** 이라 「종료로 바꿔라」가 답이 아니다
#      (그 9건은 별도 항목이 갖는다). `work_task` 는 넣어도 0건이라 좁게 둔다([체계 §5.6.2]<!--r502275761147-->).
CLOSURE_TYPES = ("work_plan",)


def check_closed_issues(root: Path, docs_dir: Path) -> list[Finding]:
    """W4 종료된 issue 인데 status 가 closed 가 아니다 ([체계 §5.2.1]<!--r497268568364-->).

    종료 판정의 정본은 Project_Task 의 '완료' 구역이다 (체계 §4.14).
    폴더 구조로는 종료를 알 수 없다 — 그것이 v7.11 오탐의 원인이었다.

    🔴 완료 구역은 «여러 파일에» 있을 수 있다 (2026-08-08) — project_task_files() 를 본다.
    🔴 «진행 중» 표가 가리키는 묶음은 뺀다 (Q-566 · 2026-12-05) — 완료 링크가 열린 묶음의
       폴더를 가리킬 수 있다(착수 때 닻이 옮겨 경로가 따라 바뀐다). 그 침묵은 W11 · W15 가 받는다.
    🔴 완료 링크는 «자리» 로 거둔다 (Q-616 · 2026-12-16) — 흡수가 없는 저장소에서도 같다 · 자기 진입점이 없는
       흡수 module 의 폴더는 이 루트가 판정한다(`_works_folder`).
    """
    files = project_task_files(docs_dir)
    if not files:
        return []
    from enclosing_root import join_link  # noqa: PLC0415 — 표준 라이브러리만 쓰는 공용 함수(W11 의 풀이와 같은 꼴)
    found: dict[str, Path] = {}
    for task in files:
        done, level = False, 0
        for line in task.read_text(encoding="utf-8").splitlines():
            h = ANY_HEADING.match(line)
            if h:
                if COMPLETED_SECTION.match(line):
                    done, level = True, len(h.group(1))
                    continue
                if done and len(h.group(1)) <= level:
                    done = False
            # 🔴 아카이브 파일은 «전체가» 완료 구역이다 — 진입점만 절 머리를 갖는다
            if not done and not in_completed_archive(task):
                continue
            # 🔴 이름이 아니라 «자리» 로 거둔다 (Q-616 · 2026-12-16) — 링크를 적힌 파일 기준으로 잇고 `..` 를 접는다.
            #    이름만 뽑으면 흡수한 module · 다른 저장소의 같은 이름 폴더가 이 루트의 판정으로 읽혔다.
            for target in LINK.findall(line):
                link = target.split("#")[0].strip().strip("<>")
                if not link or "://" in link:
                    continue
                folder = _works_folder(root, docs_dir, join_link(link, task))
                if folder is not None:
                    found.setdefault(_place_key(folder), folder)
    for key in _open_issues(root, docs_dir):
        found.pop(key, None)

    out: list[Finding] = []
    for key in sorted(found):
        for path in sorted(found[key].glob("*.md")):
            fm = load(path, root).frontmatter
            # 수명주기가 status 로 갈리는 계열만 본다 ([체계 §5.2.2]<!--r724679467044-->) —
            #   그 밖은 type 만으로 박제가 확정되어 closed 가 필요 없다.
            if fm.get("type") not in CLOSURE_TYPES:
                continue
            if "closed" not in _status_of(fm):
                out.append(finding("W4.not_closed", str(path.relative_to(root)).replace('\\', '/'), 1,
                                   DL.t("W4.set_closed"),
                                   v1=fm.get('status')))
    return out


def _place_key(folder: Path) -> str:
    """작업 폴더를 견줄 꼴 — 받은 루트의 글자 그대로 `..` 만 접는다.

    🔴 견주는 두 쪽은 접지 않는다(대소문자 · 실경로) — 둘 다 같은 루트 글자에서 나온다([DD-RM-14]<!--r566646774720-->).
       대소문자를 접는 것은 «module 안인가» 판정(공용 함수)뿐이다 — 둘을 섞지 않는다.
    """
    return os.path.normpath(os.path.abspath(folder))


def _works_folder(root: Path, docs_dir: Path, place: str) -> Path | None:
    """풀린 자리가 거둘 작업 폴더 — 이 루트의 `Works/<이름>/` 안이거나, 자기 진입점이 없는 흡수 module 의 `Works/<이름>/` 안([DD-RM-14]<!--r566646774720-->).

    🔴 진입점이 있는 module 안이면 거두지 않는다 — 그 module 루트가 판정한다(두 번 울지 않는다 · [DD-RM-106]<!--r830442507092-->).
    🔴 `Works/` 바로 아래 마디를 폴더 이름으로 쓴다 — 그 마디가 파일(`Works/README.md`)이면 거두지 않는다 · 꼬리 `/` 없는 폴더 링크도 거둔다.
    """
    from enclosing_root import absorbed_module_root  # noqa: PLC0415 — 표준 라이브러리만 쓰는 공용 함수
    base = docs_dir
    module = absorbed_module_root(root, place)
    if module is not None:
        base = module / docs_dir.name
        if project_task_files(base):
            return None
    works = _place_key(base / "Works")
    p = os.path.normpath(place)
    if not p.startswith(works + os.sep):
        return None
    folder = base / "Works" / p[len(works) + 1:].split(os.sep)[0]
    return None if folder.is_file() else folder


def _open_issues(root: Path, docs_dir: Path) -> set[str]:
    """«진행 중» 표가 가리키는 작업 폴더(자리 · `_place_key` 꼴) — W4 가 종료로 읽지 않는다([DD-RM-14]<!--r566646774720-->).

    🔴 `module_task.md` 는 보지 않는다 — 완료 행만 담는 발췌본이다(체계 §4.14.2 · W16 과 같은 자리).
    🔴 판정 루트에 품은 상위가 있으면 그 상위의 «진행 중» 표도 본다 — 흡수된 채로 연 일의 행은 상위에만 있다(W16 과 같다).
    """
    from enclosing_root import enclosing_task_root  # noqa: PLC0415 — 표준 라이브러리만 쓰는 공용 함수
    tables = [docs_dir]
    top = enclosing_task_root(root)
    if top is not None:
        tables.append(top / docs_dir.name)
    out: set[str] = set()
    for docs in tables:
        for target in _in_progress_targets(docs / TASK_FILE, docs):
            folder = _works_folder(root, docs_dir, os.path.abspath(target))
            if folder is not None:
                out.add(_place_key(folder))
    return out


TASK_FILE = "Project_Task.md"
TASK_DIR = "Project_Task"          # 같은 이름의 폴더가 공존한다 (체계 §4.15)

# 🔴 `module_task.md` 는 top `Project_Task` 의 «발췌본» 이다 (체계 §4.14.2 · v8.51).
#    새 층이 아니라 «같은 층의 부분집합» 이므로 **같은 규격**을 받는다.
#    집합으로 둔 이유: 이름 하나를 비교하던 자리가 일곱이라, 하나라도 빠뜨리면
#    그 파일에서 검사가 «조용히» 빈다 — 경고가 아니라 침묵으로 깨진다.
TASK_FILES = (TASK_FILE, "module_task.md")
TASK_DIRS = (TASK_DIR, "module_task")


def project_task_files(docs_dir: Path) -> list[Path]:
    """task 진입점«들» + 완료 아카이브 (2026-08-08 · 체계 §4.15 · v8.52 확장).

    🔴 «Project_Task» 만이 아니다 — `TASK_FILES`·`TASK_DIRS` 를 돌므로
       `module_task` 계열도 함께 돌려준다(체계 §4.14.2). 이름 하나로 비교하던
       자리가 일곱이었고, 하나라도 빠뜨리면 그 파일에서 검사가 «조용히» 빈다.

    🔴 이 함수가 없으면 분할 순간 세 검사가 «조용히» 반쪽만 본다 —
       W8(양식) · W4(closed 누락) · _completed_zone(면제 구역).
       그중 W4 는 오탐을 «내는» 쪽이 아니라 **못 내는** 쪽으로 깨진다:
       완료 등재를 못 찾으면 종료된 issue 를 영영 짚지 않는다.

    🔴 문서가 «아직 안 나뉜» 상태에서도 종전과 똑같이 동작해야 한다 —
       폴더가 없으면 진입점 하나만 돌려주므로 이 함수는 선행 배포가 무해하다.

    순서를 지킨다 — 진입점이 먼저다. 아카이브는 이름순(차수 구간이 곧 정렬 키다).
    """
    out: list[Path] = []
    for name, folder in zip(TASK_FILES, TASK_DIRS):
        entry = docs_dir / name
        if entry.is_file():
            out.append(entry)
        d = docs_dir / folder
        if d.is_dir():
            out += sorted(p for p in d.glob("completed_*.md") if p.is_file())
            # 🔴 구간이 «폴더» 가 된 뒤에는 항목이 그 안에 있다 ([체계 §4.13.2]<!--r263143846134--> · v8.63).
            #    안 보면 W4 가 완료 등재를 «못 찾아» 종료된 issue 를 영영 안 짚는다 —
            #    경보가 느는 것이 아니라 «침묵» 쪽으로 깨지는 자리다.
            out += sorted(p for sec in d.glob("completed_*")
                          if sec.is_dir()
                          for p in sec.glob("entry_*.md") if p.is_file())
    return out


# ── 개명 과도기: 이름 집합 (Phase 90 · [체계 §5.2.0]<!--r227778700382-->) ──────────────────────
#   🔴 저장소 셋이 «다른 속도로» 옮겨 가므로 코드가 옛 이름과 새 이름을 둘 다 받는다.
#      한쪽만 알면 아직 안 옮긴 저장소가 즉시 깨진다.
#   🔴 회수(옛 이름 제거)는 셋이 다 끝난 «뒤에만» 한다 — 시험은 TestRenameTolerance.
PLAN_NAMES = ("feature_plan.md", "work_plan.md")
TASKDOC_NAMES = ("feature_task.md", "work_task.md")
PHASE_DIRS = ("feature_task",)
PROGRESS_NAMES = TASKDOC_NAMES + ("walkthrough.md",)

#   3종 판정(D2)은 «있어야 할 것» 을 묻는다 — 셋 중 하나라도 있으면 그 몫은 찼다.
WORK_SET = (PLAN_NAMES, TASKDOC_NAMES, ("walkthrough.md",))

# 🔴 `feature_task/` 는 «작업 폴더가 아니라 한 문서의 조각» 이다 (v8.38 · [체계 §4.13.3]<!--r781179298565-->).
#    이름을 안 빼면 두 방향으로 깨진다 —
#      (1) 그 폴더가 새 작업 폴더로 잡혀 3종을 요구한다(실측: D2 0 → 14)
#      (2) 부모 Feature 가 «묶음 폴더» 로 오인되어 **정작 그쪽 3종 검사가 사라진다**
#    (2)가 더 나쁘다 — 경보가 늘어나는 것이 아니라 **침묵** 이기 때문이다.
PHASE_DIR = PHASE_DIRS[0]


def _work_folders(docs_dir: Path) -> list[Path]:
    """작업 폴더를 찾는다 — Works/<issue>/ · Implementation/**/<Feature>/ ([체계 §4.8.3]<!--r478213905566-->).

    🔴 «md 를 직접 담은 잎 폴더» 만 본다. 상위 묶음 폴더(Implementation/skills/)는
       그 자체가 작업이 아니므로 3종을 물으면 오탐이 된다.
    """
    out: list[Path] = []
    for base in ("Works", "Implementation"):
        top = docs_dir / base
        if not top.is_dir():
            continue
        for d in sorted(p for p in top.rglob("*") if p.is_dir()):
            if d.name in PHASE_DIRS:
                continue                      # 🔴 Phase 조각 폴더다 — 아래 주석
            if not any(d.glob("*.md")):
                continue                      # md 가 없으면 작업 폴더가 아니다
            if any(p.is_dir() and p.name not in PHASE_DIRS and any(p.glob("*.md"))
                   for p in d.iterdir()):
                continue                      # 하위에 또 작업 폴더가 있으면 묶음 폴더다
            out.append(d)
    return out


def check_work_set(root: Path, docs_dir: Path) -> list[Finding]:
    """D2 작업 문서 3종 중 빠진 것 ([체계 §4.8.3]<!--r478213905566--> · v7.23).

    🔴 규모를 판정하지 않으므로 «없는 것이 곧 결함»이다.
       계획서 부재는 더 무겁다 — [체계 §5.9]<!--r333758366061--> 상위 링크 사슬을 잇는 것이 계획서다.
    """
    out: list[Finding] = []
    for d in _work_folders(docs_dir):
        # 🔴 Implementation/ 에는 walkthrough 가 없다 ([체계 §4.8.3]<!--r478213905566--> · v7.24).
        #   완료 보고는 «작업 후 한 번» 쓰는데 Feature 는 종료되지 않는다([체계 §4.8.1]<!--r437816781805-->).
        #   끝나지 않는 것에 만들면 영원히 비어 있는 골격이 된다.
        in_impl = "Implementation" in d.parts
        rel = str(d.relative_to(root)).replace("\\", "/")
        # ── D8 «있으면 안 되는 것» — D2 와 방향이 반대다 ──────────────
        #   🔴 «금지된 이름» 으로 잡는다. 「규격에 없는 것 전부」로 넓히면
        #      README.md 처럼 어디에나 허용되는 것이 걸린다(실측 triangle_game 7건).
        #      체계가 실제로 "두지 않는다" 고 쓴 이름은 walkthrough 하나다.
        #   🔴 변종까지 본다 — 실측에서 `walkthrough_scene_badge.md` 로 남아 있었다.
        if in_impl:
            for f in sorted(d.glob("walkthrough*.md")):
                out.append(finding("D8.completion_report_in_implementation", f'{rel}/{f.name}', 0,
                                   DL.t("D8.move_to_phase_file")))
        expect = WORK_SET[:2] if in_impl else WORK_SET
        # 🔴 한 «묶음» 안의 이름은 서로 대체한다 (개명 과도기 · Phase 90) —
        #    옛 이름이든 새 이름이든 하나만 있으면 그 몫은 찬 것이다.
        missing = [g[0] for g in expect if not any((d / n).is_file() for n in g)]
        if not missing:
            continue
        plan_gone = WORK_SET[0][0] in missing
        out.append(finding("D2.missing_plan" if plan_gone else "D2.missing_docs", rel, 0,
                           DL.t("D2.missing_docs_fix"), docs=" · ".join(missing)))
    return out


TASK_SECTION = re.compile(r"^##\s+(\d+)\.")
# 🔴 `module_task.md` 는 «번호 없는» `## 완료` 다 (체계 §4.14.2 — `§1`·`§2` 가 없다).
#    `TASK_SECTION` 만 보면 `sec == 3` 이 **참이 될 수 없어** W13·W8 이 그 파일에서
#    영영 침묵한다 — 규격은 「대상이다」라고 적는데 장치는 비어 있던 자리다(2026-08-17 실측).
#    [체계 §4.13.1]<!--r498091526149--> 이 같은 모양을 이미 적었다: *"조건이 성립할 수 없는 검사는 실패하지 않고,
#    실패하지 않는 검사는 «일하고 있는 것처럼» 보인다."*
COMPLETED_HEAD = re.compile(r"^##\s+(?:\d+\.\s*)?완료")


def task_section_of(line: str) -> "int | None":
    """그 제목이 여는 구역 번호 — 번호 없는 `## 완료` 는 **3** 으로 읽는다."""
    m = TASK_SECTION.match(line)
    if m:
        return int(m.group(1))
    return 3 if COMPLETED_HEAD.match(line) else None
DATE_ITEM = re.compile(r"^\s*[-*]\s+\*\*\d{4}-\d{2}-\d{2}")
LINK_FULL = re.compile(r"\[([^\]]*)\]\(([^)]+)\)")   # 표시 텍스트 · target


def item_length(line: str) -> int:
    """W8 항목 길이 — 링크를 «표시 텍스트» 로 바꾼 뒤 센다 (2026-08-15).

    🔴 재려는 것은 «사람이 읽는 분량» 이지 URL 길이가 아니다.
       원문으로 세면 링크 하나가 60자를 먹어, 뜻이 드러나는 파일 이름을 요구하는
       [체계 §5.7.1]<!--r674405830696--> 과 «반대 방향으로» 민다 — 이름을 잘 지을수록 걸린다.
    🔴 표시 텍스트는 «남긴다» — 그 글자도 사람이 읽는다. 지우면 과소 계측이다.
    🔴 «숨은 번호» 는 뺀다 — 읽는 화면에 없는 것이라 분량이 아니다(2026-08-18).
       빼지 않으면 Tag 를 붙였다는 이유만으로 항목이 상한을 넘는다(실측 +5건).

    실측(2026-08-15): 원문 p50 264 · 본문 p50 209 — 차이 55자.
       완료 구역 분리로 붙는 `../` 는 3자뿐이라, 원인은 분리가 아니라 URL 이었다.
       근거: documents/Analysis/task_item_length_metric.md
    """
    return len(LINK_FULL.sub(lambda m: m.group(1), strip_tags(line)))


# W11 이 상태를 물을 수 있는 «닫히는 단위» ([체계 §4.13.1]<!--r498091526149--> · v8.57).
#   Works/<issue>/work_task.md                — issue 가 종료된다
#   Implementation/…/feature_task/phase_NN.md — Phase 가 닫힌다
# 🔴 Feature 의 feature_task.md 진입점도 같은 어간이라 이 정규식으로는 안 갈린다.
#    갈릴 필요가 없다 — 진입점은 status 가 늘 draft 라 아래 판정이 조용히 넘어간다.
#    «걸지 말라» 는 규칙 쪽이 막고, 여기는 «닫혔으면 알린다» 만 한다.
CLOSING_UNIT = re.compile(
    r"(?:work_task|feature_task)(?:\.md|/phase_[^/]+\.md)$")


def _closed_while_running(root: Path, docs_dir: Path,
                          rel: str, line_no: int, line: str) -> list[Finding]:
    """W11 `§1` 진행 중인데 그 작업의 진척서가 이미 `closed` 다 (체계 §4.14).

    🔴 변경 계약이 «원리적으로» 못 잡는 자리다 — `work-task-updated` 는
       `Project_Task.md` 가 이번 변경에 «들어 있는가» 만 본다.
       완료 목록에 한 줄 더하기만 해도 만족되어, 그 옆의 진행 중 표는 안 봐도 통과한다.
       실측(2026-08-07): 최근 40커밋 중 진척서를 고친 18건 가운데 13건이 함께 고쳐졌다.
    🔴 «행에 링크가 있다» 는 전제는 `W8` 이 지켜 준다 — 없으면 그쪽이 먼저 보고한다.
    🔴 «확인하라» 이지 «틀렸다» 가 아니다 — 한 행이 여러 작업을 묶고 그중 하나만
       끝났으면 남는 것이 옳다. 그래서 경고 등급에 머문다.
    🔴 Phase 파일도 본다 (2026-08-16 · 체계 v8.57). 판정 축은 «폴더» 가 아니라
       **«그 링크가 닫히는가»** 다 — `work_task.md` 는 `Works/` 에서 닫히고,
       `Implementation/` 에서는 **Phase 가 닫힌다**([체계 §4.8.7]<!--r336404081098-->).
       종전에는 `endswith("Work_Task.md")` 라 Phase 링크를 «건너뛰었다»:
       규칙만 넓히면 감시가 0 인 채로 남는다.
    """
    out: list[Finding] = []
    for target in LINK.findall(line):
        if not CLOSING_UNIT.search(target.split("#")[0]):
            continue
        # 🔴 `resolve()` 하지 않는다 — `..` 만 접는다. 루트는 풀지 않은 채라, symlink 아래(macOS `/var`)에서
        #    `load()` 의 상대경로가 «루트 밖» 으로 죽었다(2026-10-28 Mac 회차 · 아래 W15 도 같다).
        f = Path(os.path.normpath(docs_dir / target.split("#")[0]))
        if not f.is_file():
            continue                       # 깨진 링크는 E3 가 본다
        if "closed" not in load(f, root).status:
            continue
        out.append(finding("W11.already_finished", rel, line_no, DL.t("W11.move_or_keep"), target=target))
    return out



def _today() -> datetime.date:
    """오늘 — 시험이 날짜를 고정할 수 있게 함수로 감싼다."""
    return datetime.date.today()


def _stale_while_running(root: Path, docs_dir: Path, rel: str, line_no: int,
                         line: str, th: "Thresholds") -> list[Finding]:
    """W15 `§1` 진행 중인데 그 작업이 «열린 채 오래됐다» (SR-48 · [SDD_RM §2.3]<!--r132571989905--> · 2026-08-30).

    🔴 `W11` 과 «같은 줄에서» 갈린다 — 저쪽은 `closed` 인 것을, 이쪽은 «그 밖» 을 본다.
       한쪽이 발화하면 다른 쪽은 침묵하므로 겹쳐 울지 않는다.
    🔴 `updated` 를 못 읽으면 «침묵한다» — 「없는 것」과 「오래된 것」은 다르다.
       없는 것은 `F1` 이 본다.
    🔴 «확인하라» 이지 «틀렸다» 가 아니다 — 오래 걸리는 작업이 정상일 수 있다.
       그래서 경고이고, 옛것은 기준선이 흡수한다(래칫).
    🔴 문턱을 여기 박지 않는다 — 저장소마다 작업 호흡이 다르다([체계 §5.6.2]<!--r502275761147-->).
    """
    out: list[Finding] = []
    for target in LINK.findall(line):
        if not CLOSING_UNIT.search(target.split("#")[0]):
            continue
        f = Path(os.path.normpath(docs_dir / target.split("#")[0]))   # W11 과 같은 까닭으로 풀지 않는다
        if not f.is_file():
            continue                       # 깨진 링크는 E3 가 본다
        doc = load(f, root)
        if "closed" in doc.status:
            continue                       # 닫힌 것은 W11 의 몫이다
        raw = str(doc.frontmatter.get("updated", "")).strip()
        try:
            age = (_today() - datetime.date.fromisoformat(raw)).days
        except ValueError:
            continue                       # 날짜를 못 읽으면 묻지 않는다
        if age < th.task_stale_days:
            continue
        out.append(finding("W15.stale_in_progress", rel, line_no,
                           DL.t("W15.threshold", task_stale_days=th.task_stale_days),
                           age=age,
                           target=target))
    return out

# 차단 요소 칸 — «첫머리» 만 재는 값 셋 ([체계 §4.13.1]<!--r498091526149--> · v8.139)
BLOCK_MARKUP = re.compile(r"<[^>]*>|[*`]")
# 🔴 값 셋은 낱말표의 정의 밖 갈래가 갖는다(DD-RM-91 · SR-231) — 문서 언어 낱말과 한국어 낱말을 다 받는다.
def _block_value() -> "re.Pattern":
    none = [re.escape(w) for w in SW.words("value.blocker.none")]
    lead = [re.escape(w) + ":" for n in ("value.blocker.blocked", "value.blocker.trigger") for w in SW.words(n)]
    return re.compile("(" + "|".join(sorted(none + lead, key=len, reverse=True)) + ")")
# 🔴 «두 표기» 를 다 받는다 ([체계 §4.13.1]<!--r498091526149--> · v8.141) — 첫 칸이 `[Q-3]<!--t…-->` 로 바뀌었고
#    박제에는 평문 「예정 3」이 1000건 넘게 남는다. 한쪽만 받으면 그쪽이 통째로 안 보인다.
#    🔴 `Q-` 에 낱말 경계를 둔다 — 없으면 다른 계열의 «안쪽» 을 함께 문다.
QUEUE_ROW = re.compile(r"^\|\s*\**(?:\[\s*\bQ-)?(\d+)\]?\**")   # `§2` 예정 표의 «첫 칸» = 항목 번호
# 🔴 `§1` 로 «올라간» 번호도 살아 있다 (v8.73) — 착수하면 `§2` 에서 지우고 `§1` 에 한 줄을 쓰므로
#    `§2` 만 읽으면 «진행 중인 번호» 가 죽은 것으로 보인다. 실측: 예정 57 을 `§1` 로 옮기자
# ── D55 새 대기열 번호가 «발급한 것 다음» 인가 ([SR-125] · DD-RM-57) ──────────
#   🔴 정적 상태로는 위반이 보이지 않는다 — 예정 표의 번호는 전부 닻을 가지므로
#      그 최대가 발급 최대를 넘는 일이 «정의상» 없다. 어긋남은 «새 행을 쓰는 순간» 에만 있다.
#      그래서 커밋된 판을 함께 읽는다([SDD_RM §21.3]<!--r234337271269-->).
QUEUE_ANCHOR = re.compile(r"\[Q-(\d+)\]<!--t(\d{12,})-->")
# 사전 한 행 — 별명 · 번호 · (문서명 · auto) · 파일 링크 · 절
# 🔴 «정본» 이다 — `gen_tags.py` 가 여기서 가져다 쓴다 ([DD-RM-57]<!--r722696399683--> · Q-291).
#    두 입구가 사전 행을 다른 규칙으로 가르면 한 입구만 «발급됨» 으로 세는 행이 생긴다 —
#    검사 입구가 `| Q-n |` 첫 칸만 보던 동안 경로 링크가 없는 행을 혼자 읽었다(2026-10-08 재현).
DICT_FULL = re.compile(
    r"^\|\s*(?P<alias>[^|]+?)\s*\|\s*`(?P<num>\d{12,})`\s*\|"
    # 🔴 사람 칸이 «둘»(v2)일 수도 «셋»(v3)일 수도 있다 — 개수를 박지 않는다.
    r"(?:[^|]*\|){2,3}?\s*\[[^\]]*\]\((?P<path>[^)\s]+)\)\s*\|\s*(?P<sec>[^|]*?)\s*\|")
QUEUE_ALIAS = re.compile(r"^Q-(\d+)$")
QUEUE_FILES = ("Project_Task.md", "Tag.md")


def _git_show(root: Path, rel: str) -> str | None:
    """커밋된 판의 내용. 판정할 수 없으면 None, HEAD 에 없으면 빈 글."""
    try:
        r = subprocess.run(["git", "show", f"HEAD:./{rel}"], cwd=str(root),
                           capture_output=True, timeout=10)
    except Exception:
        return None
    if r.returncode != 0:
        return ""
    return r.stdout.decode("utf-8", "replace").replace("\r\n", "\n")


def _queue_numbers(text: str) -> set[int]:
    """그 글에서 «발급한» 번호를 거둔다 — 절 닻과 사전 행. 맨 번호는 세지 않는다."""
    out = {int(m.group(1)) for m in QUEUE_ANCHOR.finditer(text)}
    out |= {n for _, n, _ in _queue_dict_rows(text)}
    return out


def _queue_dict_rows(text: str) -> list[tuple[int, int, str]]:
    """사전에서 별명이 `Q-n` 인 행 — (줄, 번호, 닻). 조회 입구(`gen_tags.queue_issued`)와 같은 읽기다."""
    out: list[tuple[int, int, str]] = []
    for i, line in enumerate(text.split("\n"), 1):
        m = DICT_FULL.match(line)
        q = QUEUE_ALIAS.match(m["alias"].strip()) if m else None
        if q:
            out.append((i, int(q.group(1)), m["num"]))
    return out


def _known_anchors(text: str) -> set[str]:
    """그 글에 있는 닻 번호 — 예정 표의 절 닻과 사전 행 «전부». 별명은 묻지 않는다.

    🔴 별명을 물으면 닫을 때 빠뜨린 `Q-n` 을 뒤늦게 적은 것이 «새 발급» 이 된다 ([SDD_RM §21.3]<!--r234337271269-->).
    """
    out = {m.group(2) for m in QUEUE_ANCHOR.finditer(text)}
    for line in text.split("\n"):
        m = DICT_FULL.match(line)
        if m:
            out.add(m["num"])
    return out


def check_queue_issue(root: Path, docs_dir: Path) -> list[Finding]:
    """D55 새 대기열 번호가 «이 저장소가 발급한 것» 다음인가.

    보는 자리는 둘이다 — 예정 표에 «새로 쓴 줄» 과, 사전에 «새로 생긴 `Q-n` 닻»(같은 변경에서 발급하고 닫은 번호).
    🔴 이미 적혀 있던 번호에서는 침묵한다 — 그때의 사실이다(작업 원칙 WP-21).
    🔴 git 이 답하지 못하면 판정하지 않는다 — 줄 전부를 새 것으로 치면 누적이 쏟아진다.
    """
    task = docs_dir / "Project_Task.md"
    if not task.is_file():
        return []
    rels = [f"{docs_dir.name}/{n}" for n in QUEUE_FILES]
    olds = [_git_show(root, r) for r in rels]
    if any(o is None for o in olds):
        return []                                  # 판정하지 않는다
    prev: set[int] = set()
    known: set[str] = set()                    # 커밋된 판에 «있던» 닻 — 별명이 무엇이든
    for o in olds:
        prev |= _queue_numbers(o)
        known |= _known_anchors(o)
    if not prev:
        return []                                  # 거둘 것이 없으면 «없다» 가 아니라 «안 보인다»
    old_lines = {l.strip() for l in olds[0].split("\n") if l.strip()}
    top = max(prev)
    fresh: list[tuple[int, int]] = []          # (줄, 번호) — 새로 쓴 줄에서 거둔 «발급하지 않은» 번호
    anchor_of: dict[tuple[str, int, int], str] = {}  # (자리, 줄, 번호) → 닻 — 이력 조회(Q-607)가 «번호 · 닻» 짝으로 찾는다
    on_lines: set[str] = set()                 # 새로 쓴 줄의 닻 — 그 사전 행은 «닫은 번호» 가 아니다
    reissued: list[tuple[int, int]] = []       # (줄, 번호) — 이미 발급된 번호에 «새 닻»
    for i, line in enumerate(task.read_text(encoding="utf-8").splitlines(), 1):
        if line.strip() in old_lines:
            continue                               # 커밋된 판에 같은 글자가 있다 — 새 줄이 아니다
        for m in QUEUE_ANCHOR.finditer(line):
            on_lines.add(m.group(2))
            n = int(m.group(1))
            if n not in prev:
                fresh.append((i, n))
                anchor_of[("줄", i, n)] = m.group(2)
            # 🔴 이미 발급된 번호라도 «닻이 새것» 이면 이 변경에서 발급한 것이다 ([SDD_RM §21.3]<!--r234337271269--> · Q-293).
            #    번호로만 거르면 그 줄이 판정에서 빠져 [SR-125] 의 «같거나 작은 번호» 를 못 지킨다.
            #    닻이 같으면(옛 행을 고쳐 쓴 줄) 새 발급이 아니다 — 종전 거르기는 그대로 두고 «넓힌다».
            elif m.group(2) not in known:
                reissued.append((i, n))
    # 🔴 같은 변경에서 발급하고 닫은 번호는 «사전» 에서 거둔다 ([SDD_RM §21.3]<!--r234337271269--> · Q-291).
    #    예정 표 행은 닫을 때 지워져 새로 쓴 줄에 없고, 남는 흔적은 사전 행 하나다.
    #    못 보면 그 뒤에 낸 번호가 «건너뛰었다» 로 울고(오탐), 그 번호 자체가 틀려도 침묵한다(미탐).
    # 🔴 «번호» 로 가르지 않는다 — 커밋된 판의 번호와 견주면 이미 쓴 번호를 다시 닫은 것이 묻히고,
    #    작업 트리의 번호를 최대에 넣으면 생성기를 돌린 뒤의 사전에 새 줄의 행도 있어 새 번호가 전부 묻힌다.
    tag = docs_dir / QUEUE_FILES[1]
    closed: list[tuple[int, int]] = []         # (사전 줄, 번호)
    if tag.is_file():
        for i, n, num in _queue_dict_rows(tag.read_text(encoding="utf-8")):
            if num not in known and num not in on_lines:
                closed.append((i, n))
                anchor_of[("사전", i, n)] = num
    # 🔴 한 변경에서 여럿을 내면 «이어진 만큼» 받는다 ([SDD_RM §21.3]<!--r234337271269--> · Q-276).
    #    발급 도구(`--next-queue`)는 작업 트리를 읽어 하나씩 답하고 이 검사는 커밋된 판과 견준다 —
    #    «+ 1 하나» 만 받으면 도구가 차례로 답한 둘째 번호가 «건너뛰었다» 로 읽혔다(2026-09-22 실물).
    # 🔴 되돌아간 번호(≤ 발급 최대)는 이어짐 판정에서 뗀다 — 정렬하면 맨 앞에 와서 뒤를 다 막는다.
    # 🔴 닫은 번호도 함께 든다 — 이어지면 그 뒤에 낸 번호의 빈틈을 메운다.
    # 🔴 번호 장부가 발급한 번호는 «발급됨» 이다 ([SDD_RM §25]<!--r220421373998--> · DD-RM-79).
    #    병렬 가지 B 가 A 보다 먼저 들이면 A 몫 번호가 빈틈으로 보인다 — 장부가 그 빈틈을 메운다.
    #    장부가 없는 자리에서는 빈 집합이라 종전 판정 그대로다.
    try:
        from number_ledger import ledger_queue_numbers  # noqa: PLC0415
        ledger = ledger_queue_numbers(root)
    except Exception:                              # noqa: BLE001 — 못 읽으면 종전 판정
        ledger = set()
    issued_elsewhere = {n for n in ledger if n > top}
    # 🔴 발급 최대 «이하» 의 장부 번호도 «발급됨» 이다 ([SDD_RM §21.3]<!--r234337271269--> · DD-RM-79).
    #    앞 번호가 뒤 번호보다 늦게 들어오면 발급 최대 이하로 보인다 — «되돌아갔다» 로 울지 않는다.
    #    «이 가지 몫» 인지는 보지 않는다 — 다른 가지 몫은 들이기 검사(`number_ledger.py check`)가 오류로 막는다.
    ledger_low = {n for n in ledger if n <= top and n not in prev}
    # 🔴 커밋된 판에 없어도 Project_Task.md «이력» 에 같은 «번호 · 닻» 짝 글자가 있던 것은 이어받은 것이다 ([SDD_RM §21.3]<!--r234337271269--> · Q-607).
    #    병렬 묶음의 착수 커밋이 예정 행을 먼저 지우면 닫기 때 그 닻은 이력에만 남는다 — 커밋된 판 한 장만 보면
    #    닫기가 이어받은 닻을 «되돌아갔다» 로 읽었다(2026-12-13 md_to_video 의 `Q-225` · aas 대기열 `Q-607`). 장부 `history_closed` 와 같은 자리다.
    #    짝으로 찾으므로 옛 행의 «번호» 를 바꾼 줄은 종전대로다. 울려는 후보에만 묻는다 — 평소 회차는 0 회다.
    #    git 이 답하지 못하면 그 후보는 그대로 운다.
    # 🔴 «건너뛰었다» 후보도 묻는다 — 착수가 맨 위 번호를 걷으면 커밋된 판의 발급 최대가 내려가
    #    이어받은 번호가 그 위로 떨어진다(2026-12-13 조정자 재현). 이어받은 번호는 이력에서 발급된 것이라
    #    발급 최대를 그 번호까지 올린다 — 발급은 차례로 하므로 그 아래도 이미 발급됐다.
    def _run_on(base: int, nums: set[int]) -> set[int]:
        got, nx = set(), base + 1
        for k in sorted(nums):
            if k != nx:
                break
            got.add(k)
            nx += 1
        return got

    ok0 = _run_on(top, {n for _, n in fresh + closed if n > top} | issued_elsewhere)
    doubt = [(w, i, n) for w, items in (("줄", fresh), ("사전", closed)) for i, n in items
             if (n <= top and n not in ledger_low) or (n > top and n not in ok0)]
    inherited_top = top
    if doubt:
        try:
            from number_ledger import in_history  # noqa: PLC0415
        except Exception:                          # noqa: BLE001 — 못 읽으면 종전 판정
            in_history = None
        inherited = {(w, i, n) for w, i, n in doubt if in_history and in_history(
            root, f"[Q-{n}]<!--t{anchor_of[(w, i, n)]}-->", "HEAD", (rels[0],))}
        fresh = [(i, n) for i, n in fresh if ("줄", i, n) not in inherited]
        closed = [(i, n) for i, n in closed if ("사전", i, n) not in inherited]
        inherited_top = max([top] + [n for _, _, n in inherited])
    # 이어받은 번호가 발급 최대를 올리면 그 위로 다시 잇는다 — 앞서 이어진 번호(ok0)는 그대로 받는다.
    #    🔴 장부 번호는 올린 최대로 다시 가른다 — 옛 최대로 가른 채 두면 올린 최대 아래의 장부 번호가
    #       이어짐을 끊거나(«건너뛰었다») 그 번호를 쓴 줄이 «되돌아갔다» 로 운다(2026-12-13 조정자 지적).
    ok: set[int] = set(ok0)
    if inherited_top != top:
        top = inherited_top
        issued_elsewhere = {n for n in ledger if n > top}
        ledger_low = {n for n in ledger if n <= top and n not in prev}
    ok |= _run_on(top, {n for _, n in fresh + closed if n > top} | issued_elsewhere)
    nxt = max([top, *ok]) + 1                      # 첫 빈틈 — 그 뒤는 전부 건너뛴 것이다
    # 🔴 같은 번호를 두 줄에 쓰면 «둘째 줄부터» 운다 ([SDD_RM §21.3]<!--r234337271269--> · Q-277).
    #    이어짐 판정은 번호를 집합으로 다뤄 중복을 함께 받는다 — 그래서 따로 센다.
    #    처음 줄은 이어짐 판정에 맡긴다. 되돌아간 번호(≤ 발급 최대)는 이미 줄마다 우므로 뗀다.
    #    🔴 닫은 번호를 «먼저» 센다 — 새로 쓴 줄과 겹치면 새로 쓴 줄이 운다.
    #       닫은 쪽은 완료 항목·색인이 이미 그 번호를 쓰고, 열린 줄은 번호만 바꾸면 된다.
    first: dict[int, tuple[str, int]] = {}     # 번호 → (자리, 줄) — 자리는 "사전" | "줄"
    dup: dict[tuple[str, int], tuple[str, int]] = {}   # 둘째 이후 → 먼저 쓴 곳
    for where, i, n in [("사전", i, n) for i, n in closed] + [("줄", i, n) for i, n in fresh]:
        if n <= top and n not in ledger_low and n not in ok:   # 장부가 발급한 작은 번호 · 이어진 번호는 중복 셈에 든다
            continue
        if n in first:
            dup[(where, i)] = first[n]
        else:
            first[n] = (where, i)
    rel = str(task.relative_to(root)).replace(os.sep, "/")
    trel = str(tag.relative_to(root)).replace(os.sep, "/")
    dup_note = DL.t("D55.dup_fix", nxt=nxt)
    out: list[Finding] = []
    for i, n in fresh:
        if ("줄", i) in dup:
            src, at = dup[("줄", i)]
            was = DL.t("D55.was_line" if src == "줄" else "D55.was_closed", at=at)
            out.append(finding("D55.queue_issued_twice", rel, i, dup_note, n=n, was=was))
            continue
        if n in ok or n in ledger_low:
            continue
        how = DL.t("D55.how_skipped" if n > top else "D55.how_back")
        out.append(finding("D55.queue_number_not_next", rel, i,
                           DL.t("D55.queue_number_not_next_fix", nxt=nxt),
                           n=n,
                           how=how,
                           top=top))
    # 🔴 «이미 발급된 번호에 새 닻» 은 «되돌아갔다» 와 가른다 — 번호는 그대로라 그 말은 틀린다.
    #    두 번 발급한 것과 닻을 바꾼 것은 같은 얼굴이라 기계가 못 가른다 — 안내가 둘을 다 준다.
    #    닻 수정을 빼지 않는다: 바꾸면 그 닻을 가리키던 참조가 죽는다(2026-10-08 측정 908커밋 중 1건).
    reissue = DL.t("D55.reissue")
    for i, n in reissued:
        out.append(finding("D55.queue_anchor_reissued", rel, i,
                           DL.t("D55.queue_anchor_reissued_fix", nxt=nxt),
                           reissue=reissue,
                           n=n))
    # 🔴 닫은 번호는 «사전의 그 행» 에 알린다 — `Project_Task.md` 에는 그 번호의 줄이 없다.
    fix = DL.t("D55.closed_fix")
    for i, n in closed:
        if ("사전", i) in dup:
            out.append(finding("D55.closed_queue_issued_twice", trel, i, f"{dup_note}. {fix}",
                               n=n, at=dup[("사전", i)][1]))
            continue
        if n in ok or n in ledger_low:
            continue
        if n in prev:                              # 승계하지 않고 닻을 새로 뽑아 닫았거나 두 번 발급했다
            out.append(finding("D55.closed_queue_reissued", trel, i,
                               DL.t("D55.closed_queue_reissued_fix", nxt=nxt, fix=fix),
                               reissue=reissue,
                               n=n))
            continue
        how = DL.t("D55.how_skipped" if n > top else "D55.how_back")
        out.append(finding("D55.closed_queue_not_next", trel, i,
                           DL.t("D55.closed_queue_not_next_fix", nxt=nxt, fix=fix),
                           n=n,
                           how=how,
                           top=top))
    return out


#    그 번호를 가리키던 3곳이 그 자리에서 D6 가 됐다. `§1` 은 첫 칸이 제목이라 «본문» 에서 찾는다.
RUNNING_REF = re.compile(r"(?:예정\s*|\bQ-)(\d+)")
QUEUE_REF = re.compile(r"(?:예정 |\bQ-)(\d+)")
# 🔴 밖 저장소의 번호 — «저장소 이름 + 의 + `Q-n`» ([항목닻]<!--r403408924054--> · v8.236 · Q-274).
#    번호는 저장소마다 따로 센다([SR-125]<!--r749227337056-->) — 이 꼴이면 이 저장소의 번호가 아니다.
#    백틱은 있어도 없어도 된다. 조사는 «의» 하나다 — 표기를 좁혀야 기계가 확실히 가른다.
CROSS_QUEUE_REF = re.compile(r"`?([A-Za-z0-9_.-]+)`?\s+의\s+`?Q-\d+`?")


@lru_cache(maxsize=16)
def _worktree_layout(root_s: str) -> tuple[Path, frozenset, Path]:
    """(작업공간, 같은 저장소의 worktree 들, 내 worktree 의 맨 위) — [SDD_tag_tool §11.13]<!--r311048614776--> · `Q-373`.

    작업공간은 «루트의 부모» 다. 🔴 단, 루트가 딸린 worktree(떼어 낸 작업 폴더)의 «맨 위» 이면
    그 저장소 «원래 작업 폴더» 의 부모다 — 떼어 낸 폴더의 부모에는 형제 저장소가 없다.
    🔴 그 worktree «안» 의 흡수한 module 루트는 부모 한 겹 그대로다(`Q-623` · 2026-12-17) —
       원래 폴더의 부모로 잡으면 내 worktree 의 맨 위가 작업공간 밖에 놓여 사전 발견에서 빠진다.
       이 판정은 작업공간 값만 가른다 — 같은 저장소 집합은 바꾸지 않는다(`D6` 자기 이름이 품은 저장소를 잃는다).
    같은 저장소의 worktree(원래 폴더 포함)는 형제가 아니다 — 같은 사전이 한 벌 더 잡힌다.
    git 이 답하지 못하면 종전 그대로(루트의 부모 · 자기만 · 맨 위는 루트).
    """
    here = resolved(Path(root_s))
    same = {here}
    try:
        r = subprocess.run(["git", "-C", str(here), "rev-parse", "--git-dir", "--git-common-dir",
                            "--show-toplevel"],
                           capture_output=True, text=True, timeout=10)
        w = subprocess.run(["git", "-C", str(here), "worktree", "list", "--porcelain"],
                           capture_output=True, text=True, timeout=10)
    except (OSError, subprocess.TimeoutExpired):
        return here.parent, frozenset(same), here
    if r.returncode != 0:
        return here.parent, frozenset(same), here
    for line in w.stdout.splitlines():
        if line.startswith("worktree "):
            same.add(resolved(Path(line[len("worktree "):].strip())))
    out = r.stdout.split(chr(10))
    git_dir, common = (here / p for p in out[:2])
    git_dir, common = resolved(git_dir), resolved(common)
    top = resolved(Path(out[2].strip())) if len(out) > 2 and out[2].strip() else None
    if (git_dir != common and common.name == ".git"      # 딸린 worktree — 원래 폴더는 공통 `.git` 의 부모
            and top == here):                            # 그 «맨 위» 일 때만 — 안의 module 루트는 부모 한 겹
        return common.parent.parent, frozenset(same), here
    return here.parent, frozenset(same), top or here


def workspace_of(root: Path) -> Path:
    """작업공간 — 사전 발견과 밖 저장소 이름(`D23` · 공개본)이 함께 쓴다(두 벌로 구하지 않는다 · `Q-373`)."""
    return _worktree_layout(str(root))[0]


def same_repo_trees(root: Path) -> frozenset:
    """같은 저장소의 worktree 경로들(자기 · 원래 폴더 · 다른 떼어 낸 폴더) — 형제가 아니다."""
    return _worktree_layout(str(root))[1]


def worktree_top(root: Path) -> Path:
    """내 worktree 의 맨 위(`--show-toplevel`) — 흡수한 module 루트면 그것을 품은 작업 트리다(`Q-623`)."""
    return _worktree_layout(str(root))[2]


def _sibling_repo_names(root: Path) -> set[str]:
    """작업공간에서 `documents/` 를 가진 다른 저장소 이름 — `D23` 밖 번호 · 공개본(`export_public`)용.

    🔴 `D6` 은 이것을 쓰지 않는다 — 2026-12-01 부터 자기 이름(`_own_repo_names`)만 본다(`Q-373` · [SDD_tag_tool §11.13]<!--r311048614776-->).

    🔴 목록을 선언하지 않는다 — `gen_tags.workspace_dicts` 와 같은 자리에서 «발견» 한다.
    🔴 자기 이름은 넣지 않는다 — 자기 이름을 밝혀도 자기 번호다. 같은 저장소의 다른 worktree 도 뺀다.
    🔴 작업공간은 `workspace_of()` 가 푼다 — 떼어 낸 작업 폴더이면 원래 폴더의 부모다(`Q-373`).
    """
    mine = same_repo_trees(root)
    try:
        return {d.name for d in workspace_of(root).iterdir()
                if d.is_dir() and resolved(d) not in mine and (d / DOCS_HOME).is_dir()}
    except OSError:
        return set()


def _strip_sibling_repo(line: str, names_of) -> str:
    """`D23` 의 밖 번호 — 곁 폴더에 있는 저장소 이름일 때만 뗀다(종전 동작 · v8.236 · Q-292).

    🔴 `D6` 은 2026-12-01 부터 곁 폴더 없이도 뗀다(`_strip_cross_repo` · Q-373) — 승인된 설계가 `D6` 줄만 바꿨으므로
       `D23` 은 옛 동작 그대로다 — 조정자 결정(2026-12-01 · 사람 위임): 관측된 차이가 `D6`(공개본 1겹 검증 +2)뿐이라 넓히지 않았다.
       🔴 두 함수를 다시 합치지 않는다 — 합치면 `D23` 의 «모르는 이름은 센다» 가 조용히 바뀐다. 곁 저장소 없는 clone 에서 `D23` 이 울면 그때 `D6` 처럼 바꾼다.
    """
    if not CROSS_QUEUE_REF.search(line):
        return line
    names = names_of()
    return CROSS_QUEUE_REF.sub(lambda m: "" if m.group(1) in names else m.group(0), line)


def _own_repo_names(root: Path) -> set[str]:
    """자기 이름 — 이 루트와 같은 저장소의 worktree 들(원래 폴더 포함)의 폴더 이름 (`D6` · Q-373).

    🔴 «자기 이름을 무엇으로 알아보나» 는 설계 «미정»(2026-12-01 · [상태검사집합]<!--r132571989905-->) —
       정할 때까지 지금 동작(폴더 이름)을 그대로 쓴다. 떼어 낸 작업 폴더는 원래 폴더 이름도 자기 이름이다.
    """
    return {Path(root).name} | {Path(p).name for p in same_repo_trees(root)}


def _strip_cross_repo(line: str, own_of) -> str:
    """밖 저장소의 번호 구간을 지운다 — «이름 + 의 + `Q-n`» 꼴이고 그 이름이 자기 이름이 아닐 때다.

    🔴 곁 폴더에 그 저장소가 없어도 뗀다(2026-12-01 · Q-373 · [상태검사집합]<!--r132571989905-->) —
       이름을 밝혀 적은 것 자체가 «이 저장소의 번호가 아니다» 라는 선언이다(번호는 저장소마다 따로 센다).
       곁 폴더가 있을 때만 떼던 종전에는 곁 저장소가 없는 clone(공개본 · CI)에서 밖 번호를 «내 번호» 로 읽어 울었다.
    🔴 자기 이름은 떼지 않는다 — 자기 이름을 밝혀도 자기 번호다.
    """
    if not CROSS_QUEUE_REF.search(line):
        return line
    own = own_of()
    return CROSS_QUEUE_REF.sub(lambda m: m.group(0) if m.group(1) in own else "", line)


def _live_queue_rows(lines: list[str]) -> dict[str, tuple[int, int]]:
    """«지금 살아 있는» 항목 번호 → (구역, 줄 번호) — `Project_Task` 의 예정 표 + 진행 중 첫 칸.

    구역 값은 `task_section_of()` 의 번호다 — 진행 중 1 · 예정 2.
    🔴 번호와 «그 행의 자리» 를 한 번에 읽는다 (Q-290 · 2026-09-30).
       종전에는 `D23` 이 번호는 이 함수로, 보고할 줄은 예정 표만 따로 읽어
       진행 중 번호가 1행에 «예정에 남았다» 로 떨어졌다.
    🔴 표 행만 센다 — 완료 구역에도 표가 있어 구역을 안 가르면 섞인다.
    """
    rows: dict[str, tuple[int, int]] = {}
    sec = 0
    for i, line in enumerate(lines, 1):
        s = task_section_of(line)
        if s is not None:
            sec = s
            continue
        if line.startswith("## "):
            sec = 0
            continue
        if sec == 2:
            r = QUEUE_ROW.match(line)
            if r:
                rows.setdefault(r.group(1), (2, i))
        elif sec == 1 and line.startswith("|"):
            # 🔴 «첫 칸» 만 본다 — 첫 칸은 규격이 「작업」 으로 정한 자리다([체계 §4.14.1]<!--r402119987912-->).
            #    행 전체를 보면 `§1` 이 «남의» 죽은 번호를 가리켜도 스스로 면제된다.
            for n in RUNNING_REF.findall(line.split("|")[1] if "|" in line[1:] else ""):
                rows.setdefault(n, (1, i))
    return rows


def _live_queue_numbers(lines: list[str]) -> set[str]:
    """«지금 살아 있는» 항목 번호 (D6 · 2026-08-14) — 자리는 `_live_queue_rows` 가 갖는다."""
    return set(_live_queue_rows(lines))


def _task_family(docs: Path) -> list[Path]:
    """진입점«들» + 완료 아카이브 — 한 `documents/` 안의 task 파일 전부."""
    out: list[Path] = []
    for name, folder in zip(TASK_FILES, TASK_DIRS):
        out.append(docs / name)
        d = docs / folder
        if d.is_dir():
            out += sorted(d.glob("completed_*.md"))
    return [p for p in out if p.is_file()]


def _link_target(path: Path, root: Path, target: str) -> str | None:
    """링크를 «저장소 루트 기준» 경로로 편다. 못 펴면 None.

    🔴 정규화가 이 검사의 전부다 — top 은 `../backend/documents/…` 로,
       Unit 은 `Works/…` 로 같은 파일을 가리킨다. **문자열로 대조하면 전건이 어긋난다.**
    """
    t = target.split("#")[0].strip()
    if not t or "://" in t:
        return None
    try:
        return str(resolved(path.parent / t).relative_to(resolved(root))).replace("\\", "/")
    except (ValueError, OSError):
        return None


def check_project_task(root: Path, docs_dir: Path, th: "Thresholds") -> list[Finding]:
    """진입점«들» + 완료 아카이브 (2026-08-15 · 체계 §4.14.2).

    🔴 `module_task.md` 는 **같은 규격**을 받는다 — top `Project_Task` 의 발췌본이라
       절 구조도 항목 규칙도 같다. 안 돌리면 그 파일에서 여섯 검사가 «조용히» 빈다.
    """
    out = [f for name in TASK_FILES for f in _task_entry(root, docs_dir, docs_dir / name, th)]
    return out + _completed_archive(root, docs_dir, th)


def _git_lines(root: Path, *args: str) -> list[str] | None:
    """git 의 줄 출력 — 답하지 못하면 None(판정하지 않는다)."""
    try:
        r = subprocess.run(["git", "-C", str(root), "-c", "core.quotepath=false", *args],
                           capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=30)
    except (OSError, subprocess.TimeoutExpired):
        return None
    if r.returncode != 0:
        return None
    return [l for l in r.stdout.splitlines() if l.strip()]


def _changed_since_base(root: Path) -> tuple[set[str] | None, bool]:
    """(«이번 변경» 의 파일 — 저장소 맨 위 기준 경로, 기준 가지를 찾았나) — `W16` 의 범위([DD-RM-14]<!--r566646774720-->).

    «이번 변경» = 커밋하지 않은 변경(추적 안 된 새 파일 포함) + `merge-base(기준 가지, HEAD)` 뒤로 이 가지의 커밋이 손댄 파일.
    🔴 기준 가지는 번호 장부의 정의를 그대로 쓴다(`number_ledger.base_branch` · DD-RM-79) — 원래 작업 폴더가 꺼낸 가지다.
       `origin/HEAD` · upstream 은 쓰지 않는다 — 많은 저장소에 없고, 떼어 낸 가지에는 upstream 이 없다(2026-11-27).
    🔴 git 저장소가 아니면 (None, True) — 판정하지 않고 알리지도 않는다(시험 fixture · 저장소 밖).
    """
    status = _git_lines(root, "status", "--porcelain=v1", "--untracked-files=all")
    if status is None:
        return None, True
    files: set[str] = set()
    for line in status:
        path = line[3:]
        if " -> " in path:                         # 이름 바꿈은 새 이름을 본다
            path = path.split(" -> ", 1)[1]
        files.add(path.strip().strip('"'))
    try:
        sys.path.insert(0, str(Path(__file__).resolve().parent))
        from number_ledger import base_branch  # noqa: PLC0415 — 기준 가지의 정의는 한 벌이다
        bb = base_branch(root)
    except Exception:                              # noqa: BLE001 — 못 읽으면 기준을 모른다
        bb = None
    base = _git_lines(root, "merge-base", bb, "HEAD") if bb else None
    if not base:
        return files, False
    diff = _git_lines(root, "diff", "--name-only", base[0].strip(), "HEAD")
    if diff is None:
        return files, False
    return files | {d.strip() for d in diff}, True


def _in_progress_targets(task: Path, docs_dir: Path) -> set[Path]:
    """`Project_Task.md` «진행 중» 표의 행이 가리키는 파일 — 링크 풀이는 `W11` 과 같다(풀지 않고 `..` 만 접는다)."""
    out: set[Path] = set()
    try:
        lines = task.read_text(encoding="utf-8").splitlines()
    except OSError:
        return out
    sec = 0
    for line in lines:
        s = task_section_of(line)
        if s is not None:
            sec = s
            continue
        if line.startswith("## "):
            sec = 0
            continue
        if sec == 1 and line.startswith("|"):
            for target in LINK.findall(line):
                out.add(Path(os.path.normpath(docs_dir / target.split("#")[0])))
    return out


def _module_unit_without_task(root: Path, root_real: Path, p: Path) -> Path | None:
    """이 루트가 묻는 흡수 module 의 파일 — 그 module 에 자기 `Project_Task.md` 가 없을 때만 (Q-617 · [DD-RM-106]<!--r830442507092-->).

    🔴 진입점은 «이 검사가 읽는 파일» 로 가린다 — `module_task.md` 만 있는 module 도 맨 위가 묻는다(«진행 중» 표가 없다).
    🔴 자기 `Project_Task.md` 가 있으면 그 module 루트가 묻는다 — 두 루트가 함께 묻지 않는다.
    """
    from enclosing_root import absorbed_module_root  # noqa: PLC0415 — 표준 라이브러리만 쓰는 공용 함수
    try:
        f = root / p.relative_to(root_real)
    except ValueError:
        return None
    module = absorbed_module_root(root, str(f))
    if module is None or (module / "documents" / TASK_FILE).is_file():
        return None
    return f


def check_unregistered_units(root: Path, docs_dir: Path) -> list[Finding]:
    """W16 이번 변경에서 연 작업이 «진행 중» 에 없다 ([SR-247]<!--r139490310639--> · [DD-RM-14]<!--r566646774720-->).

    🔴 `W11` · `W15` 와 방향이 반대다 — 저쪽은 진행 중 표의 행에서 진척 파일로 가고, 이쪽은 이번 변경의 진척 파일에서 진행 중 표로 간다.
    🔴 이번 변경만 본다 — 옛 열린 단위는 묻지 않는다(저장소 전체를 보면 첫날부터 무더기로 운다).
    🔴 기준 가지를 못 찾으면 커밋하지 않은 변경만 보고, 그 사실을 정보 한 줄로 알린다 — 지적이 아니라 기준선에 들지 않는다.
       출력은 stderr 다 — 검사가 여러 프로세스로 흩어져 돌고 기계용 출력(JSON)은 stdout 을 쓴다.
    🔴 닫힌 단위 · Feature 진입점 · 골격 Phase 는 침묵한다 — 닫힌 것은 `W11` 의 몫이다.
    🔴 자기 `Project_Task.md` 가 없는 흡수 module 안의 단위도 이 루트가 묻는다 (Q-617 · `_module_unit_without_task`).
    """
    task = docs_dir / TASK_FILE
    if not task.is_file():
        return []
    changed, base_known = _changed_since_base(root)
    if changed is None:
        return []
    if not base_known:
        print(DL.t("W16.base_unknown"), file=sys.stderr)
    top = _git_lines(root, "rev-parse", "--show-toplevel")
    # 🔴 git 은 실경로를 낸다 — 받은 루트가 링크를 지나면(macOS 의 `/var` → `/private/var`) 앞머리가 갈려
    #    모든 파일이 «문서 폴더 밖» 이 된다(2026-11-30 Mac 회차). 실경로끼리 맞대고, 이어지는 판정 · 지적은 받은 루트 기준으로 낸다.
    repo_top = resolved(Path(top[0]) if top else root)
    docs_real = resolved(docs_dir)
    root_real = resolved(root)
    units: set[Path] = set()
    for rel in changed:
        p = Path(os.path.normpath(repo_top / rel))
        try:
            f = docs_dir / p.relative_to(docs_real)
        except ValueError:
            f = _module_unit_without_task(root, root_real, p)
            if f is None:
                continue
        if f.name == "work_plan.md" and f.parent.parent.name == "Works":
            f = f.parent / "work_task.md"           # 계획서만 손대도 그 폴더를 본다
        if not CLOSING_UNIT.search(f.as_posix()) or f.name == "feature_task.md":
            continue                                # Feature 진입점은 «걸지 말라» 규칙이 막는다
        units.add(f)
    if not units:
        return []
    linked = {resolved(p) for p in _in_progress_targets(task, docs_dir)}
    # 🔴 흡수한 module 의 루트이면 품은 상위의 «진행 중» 표도 본다 — 어느 한쪽에라도 있으면 등록된 것이다([DD-RM-106]<!--r830442507092--> · [SR-272]<!--r170968611060-->).
    #    맞대기는 이미 «자리» 다(링크를 풀어 실경로로) — 같은 이름 폴더가 섞이지 않는다. 흡수가 없으면 이 줄은 아무것도 더하지 않는다.
    from enclosing_root import enclosing_task_root  # noqa: PLC0415 — 표준 라이브러리만 쓰는 공용 함수(hook H11 과 한 벌)
    top = enclosing_task_root(root)
    if top is not None:
        linked |= {resolved(p) for p in _in_progress_targets(top / docs_dir.name / TASK_FILE, top / docs_dir.name)}
    out: list[Finding] = []
    for f in sorted(units):
        if not f.is_file():
            continue
        status = load(f, root).status
        if "closed" in status or "skeleton" in status:
            continue
        if resolved(f) in linked:
            continue
        rel = str(f.relative_to(root)).replace("\\", "/") if f.is_relative_to(root) else f.as_posix()
        out.append(finding("W16.not_in_progress", rel, 1, DL.t("W16.register"), target=rel))
    return out


def _task_entry(root: Path, docs_dir: Path, path: Path, th: "Thresholds") -> list[Finding]:
    """W8 Project_Task.md 양식 ([체계 §4.13.1]<!--r498091526149--> · v7.23) · D6 죽은 예정 참조.

    절마다 형태가 정해져 있다 — `§1` 표만 · `§2` 표만 · `§3` 색인 표만([체계 §4.13.2]<!--r263143846134--> · v8.28).
    완료 구역을 나누기 전의 저장소는 `§3` 에 날짜 목록이 남아 있다 — 그 줄은 링크와 길이를 본다.
    🔴 `§1` 에 날짜 목록이 있으면 «완료인데 진행 중에 있는» 항목이 생긴다.

    🔴 v8.6 에서 `§2` 와 `§3` 이 «자리를 바꿨다» — 예정이 위, 완료가 아래다.
       완료는 누적이라 계속 자라 «진행 중» 과 «예정» 사이를 벌린다.
       [체계 §5.1]<!--r682374265893--> 이 변경이력을 끝으로 옮긴 것과 같은 이유다(누적 구역은 끝에).
    """
    if not path.is_file():
        return []
    rel = str(path.relative_to(root)).replace("\\", "/")
    out: list[Finding] = []
    queue_prev: int | None = None
    doc = load(path, root)
    sec = 0
    # 🔴 D6 — «닫힌 번호를 가리키는가». 새 순회를 만들지 않고 아래 순회에 얹는다(D5 와 같다).
    #    `§3` 완료는 보지 않는다 — 거기 죽은 번호는 «그때의 사실» 이라 정상이다.
    live = _live_queue_numbers(doc.lines)
    # 🔴 밖 저장소 이름은 «그 꼴이 나올 때만» 한 번 모은다 — 작업공간을 매번 훑지 않는다.
    _names: list[set[str]] = []
    def names_of() -> set[str]:
        if not _names:
            _names.append(_own_repo_names(root))
        return _names[0]
    # 🔴 진입점만 본다 (2026-08-08). 아카이브는 절 구조가 없는 «완료 목록» 이라
    #    `§1`·`§2` 규칙이 성립하지 않는다. 항목 길이·링크는 아래 completed_archive_findings 가 본다.
    for i, line in enumerate(doc.lines, 1):
        if doc.in_fence[i - 1]:
            continue
        s = task_section_of(line)
        if s is not None:
            sec = s
            continue
        if sec in (1, 2):
            mine = _strip_cross_repo(line, names_of)        # 밖 저장소의 번호는 뗀다 (Q-274)
            dead = sorted({n for n in QUEUE_REF.findall(mine) if n not in live}, key=int)
            if dead:
                out.append(finding("D6.closed_queue_ref", rel, i, DL.t("D6.closed_queue_ref_fix"),
                                   refs=" · ".join(f"예정 {n}" for n in dead)))
        if line.startswith("## "):
            # 🔴 번호 없는 `##`(변경이력·용어 요약표)에서 구역을 «닫는다».
            #    닫지 않으면 마지막 번호가 그대로 이어져 변경이력 항목이
            #    «완료 항목» 으로 검사된다(2026-08-05 v8.6 에서 드러났다 —
            #    종전에는 `§3` 에 규칙이 없어 무해했을 뿐 같은 결함이 있었다).
            sec = 0
            continue
        if sec == 1:
            queue_prev = None
            if DATE_ITEM.match(line):
                out.append(finding("W8.in_progress_date_list", rel, i, DL.t("W8.in_progress_table_only")))
            elif (line.startswith("|") and LINK.search(line)
                  and not any(n in line for n in ("work_task", "feature_task"))):
                out.append(finding("W8.in_progress_no_link", rel, i, DL.t("W8.link_closing_unit")))
            elif line.startswith("|"):
                out += _closed_while_running(root, docs_dir, rel, i, line)
                out += _stale_while_running(root, docs_dir, rel, i, line, th)
        elif sec == 2 and QUEUE_ROW.match(line):
            # 🔴 «번호 오름차순» — [체계 §4.13.1]<!--r498091526149--> (v8.131).
            #    번호는 늘 커지므로 «끝에 붙이는 것» 이 곧 번호순 유지다.
            #    이 저장소 규칙 중 «전부 기계» 인 드문 자리라 조건 하나로 끝난다.
            n = int(QUEUE_ROW.match(line).group(1))
            if queue_prev is not None and n < queue_prev:
                out.append(finding("W8.queue_order_reversed", rel, i, DL.t("W8.append_last"),
                                   queue_prev=queue_prev,
                                   n=n))
            queue_prev = n
            # 🔴 «차단 요소 칸» 의 첫머리 — [체계 §4.13.1]<!--r498091526149--> (v8.139 · 예정 88).
            #    값 셋으로 시작해야 한다. «첫머리만» 본다 — 뒤 문장은 자유다.
            #    값의 «내용» 은 재지 않는다(정말 차단인가는 읽어야 안다 · SR-28).
            cells = line.strip().strip("|").split("|")
            if len(cells) > 2:
                head = BLOCK_MARKUP.sub("", cells[2]).strip()
                if head and not _block_value().match(head):
                    out.append(finding("W8.blocker_head_invalid", rel, i, DL.t("W8.blocker_forms"),
                                       v1=head[:20]))
        elif sec == 2 and DATE_ITEM.match(line):
            out.append(finding("W8.queue_date_list", rel, i, DL.t("W8.queue_table_only")))
        elif sec == 3 and DATE_ITEM.match(line):
            if not LINK.search(line):
                out.append(finding("W8.section3_no_link", rel, i, DL.t("W8.one_line_link")))
            if item_length(line) > th.task_item_chars:
                out.append(finding("W8.item_too_long", rel, i, DL.t("W8.detail_in_linked"),
                                   v1=item_length(line),
                                   task_item_chars=th.task_item_chars))
    return out


# ── D5 완료 등재가 «경위» 를 가리키는가 ────────────────────────
#   계기: 2026-08-13 · 작업 폴더 없이 끝낸 작업이 «등재» 에만 흔적을 남겼다(112차).
#   🔴 만들지 «않은» 폴더는 어느 검사의 대상도 아니다 —
#      D2 는 폴더가 있어야 3종을 세고, W4 는 그 폴더의 status 를 보며,
#      hook H7 은 «폴더 첫 문서» 일 때만 되짚는다. 그 사각지대를 등재 시점에서 메운다.
#   🔴 «판정» 이 아니라 «대조» 다 — 등재 자체가 「이것은 작업이었다」는 선언이므로,
#      그 항목이 경위를 못 가리키면 절차가 빠진 것이 거의 확실하다.
#   🔴 예외 목록이 곧 규칙이 된다. 새 형태가 생기면 오탐이 나므로 한곳에 둔다.
#   🔴 변경이력은 «두 꼴» 이다 — 폴더형(TRACE_DIRS 의 /Changelog/)과 한 파일형(CHANGELOG.md).
#      폴더형만 보던 탓에 SDD/020_SDD_rule_monitoring/CHANGELOG.md 를 가리킨 항목이
#      «산출물만 링크됐다» 로 잘못 걸렸다 (2026-08-28 · 317차).
TRACE_FILES = ("walkthrough.md", "CHANGELOG.md") + TASKDOC_NAMES + PLAN_NAMES
# 🔴 Phase 파일 이름에는 «slug 변종» 이 있다 — `phase_14_changed_first.md`
#    (2026-08-28 실측: 324개 중 16개). 숫자로 끝나는 꼴만 보면
#    그 Feature 의 완료 항목이 통째로 «경위 없음» 이 된다.
TRACE_PHASE = re.compile(r"(?:work_task|feature_task)/phase_\d+[^/]*\.md")
TRACE_DIRS = ("/Changelog/", "/Decisions/", "/Analysis/")   # 변경이력 · ADR · 조사
LINK_TARGET = re.compile(r"\]\(([^)]+)\)")


def _has_trace(line: str) -> bool:
    """항목의 링크 «하나라도» 경위 문서를 가리키면 참."""
    for t in LINK_TARGET.findall(line):
        if t.endswith(TRACE_FILES) or TRACE_PHASE.search(t):
            return True
        if any(d in f"/{t}" for d in TRACE_DIRS):
            return True
    return False


def _completed_archive(root: Path, docs_dir: Path, th: "Thresholds") -> list[Finding]:
    """W8 — 완료 아카이브의 «항목» 규칙 (2026-08-08 · 체계 §4.15).

    🔴 진입점에서 `§3` 이 색인 표가 되면 «한 줄 + 링크» 와 «길이 상한» 을 볼 자리가 사라진다.
       규칙은 그대로이고 대상만 옮겨 간 것이라, 검사도 함께 옮긴다.

    절 구조는 보지 «않는다» — 아카이브는 완료 항목만 담는 목록이라 `§1`·`§2` 규칙이 없다.
    """
    out: list[Finding] = []
    for path in project_task_files(docs_dir):
        if not in_completed_archive(path):
            continue                                   # 진입점은 위에서 이미 봤다
        rel = str(path.relative_to(root)).replace("\\", "/")
        doc = load(path, root)
        for i, line in enumerate(doc.lines, 1):
            if doc.in_fence[i - 1] or doc.in_changelog[i - 1]:
                continue
            if not DATE_ITEM.match(line):
                continue
            if not LINK.search(line):
                out.append(finding("W8.done_item_no_link", rel, i, DL.t("W8.one_line_link")))
            elif not _has_trace(line):
                out.append(finding("D5.completion_links_output_only", rel, i, DL.t("D5.link_history_source")))
            if item_length(line) > th.task_item_chars:
                out.append(finding("W8.item_too_long", rel, i, DL.t("W8.detail_in_linked"),
                                   v1=item_length(line),
                                   task_item_chars=th.task_item_chars))
    out += _entry_files(root, docs_dir)
    return out


TRACE_ROW = re.compile(r"^\|\s*\**경위\**\s*\|(.*)\|")     # 항목 파일 머리글의 「경위」 행
NONE_MARK = "value.completed.none"   # 낱말표 이름(DD-RM-91) — 낱말은 `SW.words` 가 고른다


def _entry_files(root: Path, docs_dir: Path) -> list[Finding]:
    """D5 — «항목 파일» 은 머리글 「경위」 행을 본다 ([체계 §4.13.2]<!--r263143846134--> · 2026-08-17).

    🔴 인라인 갈래를 «끄지 않는다» — 옛 형태는 규격이 그대로라 소급 이행이 0 이다.
       위 순회가 날짜 불릿을 보고, 이 순회가 항목 파일을 본다.

    🔴 이 갈래가 없으면 D5 는 폴더형에서 통째로 조용해진다 — 항목이 파일이 되면
       「날짜 불릿」이라는 «모양» 이 사라지기 때문이다(실측: 폴더형 0 · 인라인 1).
       근거를 «모양» 이 아니라 규격이 정한 «자리» 로 옮겼다.

    🔴 `module_task/` 의 발췌본은 대상 밖이다 (2026-10-11 · v8.248) — 경위는 상위 원본이 갖고,
       생성기가 저장소 밖 링크를 «평문» 으로 낮추므로([체계 §4.14.2]<!--r183608548257-->) 발췌본에서 재면
       상위 작업 문서를 가리키던 경위가 전부 «산출물만 링크됐다» 로 뜬다(`backend` 18건).
    """
    out: list[Finding] = []
    for path in project_task_files(docs_dir):
        if not path.name.startswith("entry_"):
            continue
        rel = str(path.relative_to(root)).replace("\\", "/")
        if f"/{TASK_DIRS[1]}/" in f"/{rel}":
            continue                    # 발췌본 — 원본이 따로 있다
        doc = load(path, root)
        row = None
        for j in head_table_lines(doc):
            m = TRACE_ROW.match(doc.lines[j])
            if m:
                row = m.group(1)
                break
        if row is None:
            out.append(finding("D5.missing_history_row", rel, 1, DL.t("D5.add_history_row")))
        elif not (_has_trace(row) or any(n in row for n in SW.words(NONE_MARK))):
            out.append(finding("D5.history_row_links_output_only", rel, 1, DL.t("D5.write_none_with_reason")))
    return out


def check_entry_index(root: Path, docs_dir: Path) -> list[Finding]:
    """D9 — 항목 파일이 «구간 색인» 에 없다 ([체계 §4.13.2]<!--r263143846134--> · 2026-08-17).

    🔴 방향이 「아카이브 → 색인」이다. 반대로 «색인이 비었나» 를 물으면
       완료 0건인 정상 상태와 구별되지 않아 새 프로젝트마다 뜬다.
       그래서 «파일이 있는데 줄이 없나» 만 본다 — 오탐이 원리적으로 0 이다.
    """
    out: list[Finding] = []
    for folder in TASK_DIRS:
        d = docs_dir / folder
        if not d.is_dir():
            continue
        for sec in sorted(x for x in d.glob("completed_*") if x.is_dir()):
            entries = sorted(sec.glob("entry_*.md"))
            if not entries:
                continue
            index = sec.with_name(sec.name + ".md")
            rel_sec = str(sec.relative_to(root)).replace("\\", "/")
            if not index.is_file():
                out.append(finding("D9.missing_range_index", rel_sec, 0, DL.t("D9.add_range_index")))
                continue
            text = index.read_text(encoding="utf-8", errors="replace")
            for e in entries:
                if e.name not in text:
                    out.append(finding("D9.item_not_in_range_index", str(e.relative_to(root)).replace('\\', '/'), 1,
                                       DL.t("D9.add_index_row")))
    return out


def check_empty_dirs(root: Path, docs_dir: Path) -> list[Finding]:
    """D1 빈 폴더 — [체계 §2.1]<!--r675127520621--> 이 금지한다."""
    out = []
    for d in iter_docs(docs_dir, "*"):
        if d.is_dir() and not any(d.iterdir()):
            out.append(finding("D1.empty_folder", str(d.relative_to(root)).replace('\\', '/'), 0))
    return out


def in_doc_axis(root: Path, p: Path) -> bool:
    """그 자리가 «문서 축» 인가 — 꼴 판정의 범위다 ([체계 §5.7]<!--r329403770371--> · v8.170).

    🔴 `skills/`·`profiles/` 는 «남이 정한 이름» 이다 — `SKILL.md` 는 CLI 규격이고
       `CLAUDE.template.md` 는 배포 조각이다. [체계 §5.7]<!--r329403770371--> 이 겨냥한 것은 «문서» 의 이름이라
       그 축까지 넓히면 근거 없이 커진다(`검사 W10` 의 «`.md` 와 폴더만» 과 같은 규율).
    🔴 «영문인가»([체계 §5.7.1]<!--r674405830696-->)는 축을 가리지 않는다 — git·URL 이 깨지는 것은 어디서나 같다.
    """
    try:
        parts = p.relative_to(root).parts
    except ValueError:
        return False
    return bool(parts) and parts[0] == ANCHOR_HOME_DEFAULT


# 번호 접두 — 두 자리(옛것)와 세 자리(v8.182 관행)를 함께 받는다.
NUM_PREFIX = re.compile(r"^\d{2,3}[a-z]?_")


ENTRYPOINT_LINE = re.compile(r"^entrypoint:\s*(file|directory)\s*$")
FM_FENCE = "---"


def _declares_entrypoint(p: Path) -> bool:
    """그 파일이 `entrypoint` 를 선언했나 — frontmatter «끝» 까지만 읽는다.

    🔴 이름으로 «유도하지» 않는다 (v8.181 · ADR-DS-0028).
       종전에는 `n[:-3] == p.parent.name` 한 줄이었는데, 실측(2026-09-06)에서
       그 유도가 파일 둘 이상인 폴더 **325개 중 32개**만 덮었다.

    🔴 «크기» 가 아니라 «경계» 로 끊는다 (2026-09-08 · Q-221 · Phase 209).
       종전에는 머리 400바이트만 읽었는데, frontmatter 가 자라면 선언이 창 밖으로
       밀려 `검사 W10` 이 **엉뚱하게 파일명을 짚었다** — 2026-09-07·09-08 두 번 났다.
       frontmatter 에는 이미 끝이 있으므로 닫는 `---` 까지만 읽으면 크기 물음이 사라진다.
       상한을 다시 두지 않는다 — 안 닫힌 frontmatter 는 `검사 F1` 의 자리다.
    """
    try:
        with p.open(encoding="utf-8", errors="replace") as f:
            if f.readline().rstrip("\r\n") != FM_FENCE:
                return False              # frontmatter 가 없다 — 첫 줄에서 끝난다
            for line in f:
                line = line.rstrip("\r\n")
                if line == FM_FENCE:
                    return False          # 경계에 닿았다 — 본문은 안 본다
                if ENTRYPOINT_LINE.match(line):
                    return True
    except OSError:
        pass
    return False


def name_shape_ok(root: Path, p: Path) -> bool:
    """이름이 [체계 §5.7]<!--r329403770371--> 의 꼴에 맞나 — «지도에 있나» 한 축이다 (v8.170).

    🔴 판정이 «조회» 다. 지도가 이름을 정한 것은 목록이 받고, 나머지는 기본 꼴이 받는다.
       그래서 제3자는 목록을 외울 필요가 없다 — 지도에 없으면 언제나 소문자다.
    """
    if not in_doc_axis(root, p):
        return True
    n = p.name
    if p.is_dir():
        if n in FOLDER_TYPES or n in NAME_SUB_DIRS:
            return True
        if (p.parent / (n + ".md")).is_file():
            return True                      # 문서가 폴더가 된 것 ([체계 §5.7.4]<!--r751197828005-->)
    else:
        if n in NAME_VOCAB_FILES or n.startswith("ADR-"):
            return True
        if _declares_entrypoint(p):
            return True                      # 진입점 — «선언» 이 정한다 (v8.181)
        n = NUM_PREFIX.sub("", n)            # 번호 접두 뒤만 본다 ([체계 §5.7.2]<!--r443776816272-->)
        if n.startswith("SDD_"):
            n = n[4:]                        # 약어 접두 뒤만 본다 ([체계 §5.7.5]<!--r374691477882-->)
    for a in abbr_names(root):               # 등록된 약어를 걷는다 ([체계 §5.7.6]<!--r925302106430-->)
        n = n.replace(a, "x")
    return bool(NAME_SHAPE.match(n))


def name_finding(root: Path, p: Path) -> Finding | None:
    """W10 이름 하나를 판정한다 — 파일이든 폴더든 같은 잣대다 ([체계 §5.7]<!--r329403770371-->).

    🔴 «내용» 을 보지 않으므로 파일 하나만으로 판정이 끝난다.
       그래서 저장소 단위 검사와 달리 `run_one`(hook `H2`)에도 넣는다 —
       신설 직후가 이름을 고치기 가장 싼 시점이다.
    🔴 두 가지를 본다 — «영문인가»([체계 §5.7.1]<!--r674405830696-->)와 «꼴이 맞나»([체계 §5.7.3]<!--r884230376688-->~[체계 §5.7.6]<!--r925302106430--> · v8.170).
       종전에는 앞엣것만 봤다. 대소문자를 못 본 이유는 규칙이 「단계 폴더」라는
       «정의 없는 낱말» 로 대상을 가리켜 코드가 물을 데가 없었기 때문이다.
    """
    kind = DL.t("W10.kind_dir" if p.is_dir() else "W10.kind_file")
    rel = str(p.relative_to(root)).replace("\\", "/")
    if not p.name.isascii():
        return finding("W10.non_english_name", rel, 0, DL.t("W10.meaning_in_doc"), kind=kind)
    if not name_shape_ok(root, p):
        return finding("W10.name_form", rel, 0, DL.t("W10.register_abbr"), kind=kind)
    return None


def check_ascii_names(root: Path, docs_dir: Path) -> list[Finding]:
    """W10 파일명·폴더명은 영문으로 ([체계 §5.7.1]<!--r674405830696-->).

    🔴 대상은 `.md` 와 «폴더» 뿐이다. 이미지·데이터 파일까지 넓히지 않는다 —
       [체계 §5.7.1]<!--r674405830696--> 이 겨냥한 것은 «문서» 의 이름이고, 넓히면 근거 없이 커진다.
    🔴 ASCII 통과가 «좋은 이름» 을 뜻하지 않는다. 공백·대문자·길이는 보지 않는다.
    """
    out: list[Finding] = []
    for p in iter_docs(docs_dir, "*"):
        # 🔴 도구가 만든 캐시는 «문서가 아니다» — git 도 무시한다.
        #    꼴 판정을 넓히자 그 자리에서 8건이 떴다(2026-09-03).
        if CACHE_DIR in p.parts:
            continue
        if p.is_dir() or p.suffix == ".md":
            f = name_finding(root, p)
            if f:
                out.append(f)
    return out


# ── D3 검사 코드 전수 목록 ─────────────────────────────────────
#   「목록이 낡는 것」을 잡는다 — SyRS SR-35 가 비워 둔 자리(2026-08-03 실측).
#   🔴 변경 계약은 «새것이 생겼을 때» 를 원리적으로 못 잡는다 —
#      검사를 하나 더한 커밋은 검사기와 정본을 «함께» 고치므로 약속이 지켜진 것처럼 보인다.
#      실제로 2026-08-04 에 W9 를 신설하고 두 skill 표에 넣지 않아 22·21·20 으로 갈렸다.
#      계획서가 *"v7.17 의 «부분집합» 사고를 되풀이하지 않는다"* 고 적어 둔 자리에서 났다.
# ── 계열 지도 — 그 코드의 «지적이 찍히는» 문서 계열 (체계 §5.6 · v8.146) ──────
#   🔴 «빈 집합» 은 «가리지 않는다» 는 뜻이다 — 모든 계열에 걸리거나, 폴더·진입점 단위라
#      계열로 답할 수 없는 것이 여기 온다. `검사 D28` 은 «비어 있지 않은» 것만 요구한다.
#   🔴 기계가 «유도하지 못한다» — 게이트가 상수가 아니라 경로 깊이·타입·박제에 흩어져 있다.
#      `L2` 가 그 예다(`Works/` · 단층 `Implementation/` · 사슬 `type` · `phase` 를 함께 본다).
#      그래서 손으로 쓰고 «완전성만» 기계가 강제한다.
ANY_TYPE: frozenset = frozenset()


# 🔴 «가리지 않는» 코드도 이름을 «적는다» — 자동 기본값을 두지 않는다.
#    기본값을 두면 새 코드가 «조용히» 보편으로 분류되어 완전성 검사가 헛돈다
#    (2026-08-26: 그렇게 짰다가 시험이 잡았다).
UNIVERSAL_CODES = (
    "E1", "E2", "E3", "E4", "E5", "F1", "F2", "F3", "F4", "F5",
    "W1", "W2", "W3", "W5", "W6", "W7", "W8", "W9",
    "W10", "W11", "W12", "W13", "W14", "W15", "W16", "W17", "L1", "L3", "L4",
    "R1", "R2", "R3", "R4", "R5", "R6", "D1", "D2", "D3", "D4", "D5", "D35",
    "D6", "D8", "D9", "D11", "D14", "D15", "D16", "D17",
    "D18", "D19", "D22", "D23", "D24", "D28", "D29",
    "D41", "D42", "D43", "D44",   # 선언·머리말 검사 — 문서 계열을 가리지 않는다
    "D46",                 # 저장소 «상태» — 문서 계열과 무관하다
    "D47",                 # 배포되는 «자리» 로 거른다 — 문서 계열이 아니다
    "D52",                 # 소스를 본다 — 문서 계열과 무관하다
    "D54",                 # 인용은 어느 문서에나 산다 — 박제·누적도 본다
    "D55",                 # 대기열 번호는 «저장소» 의 것이다 — 문서 계열과 무관하다
    "D60",                 # 출처는 «수명주기» 로 가른다 — 문서 계열로 답하지 않는다(DD-RM-66)
    "D64",                 # `skills/<이름>/SKILL.md` 라는 «자리» 로 거른다 — 문서 계열이 아니다(DD-RM-75)
    "D73",                 # 같은 «자리» 의 frontmatter `description` — 문서 계열이 아니다(DD-RM-104)
    "D65",                 # 저장소 루트 파일 하나 — 문서 계열과 무관하다(DD-RM-76)
    "D66",                 # 장치 설정 두 벌 — 문서 계열과 무관하다(DD-RM-77)
    "D69",                 # «수명주기» 로 거른다 — 문서 계열이 아니다(DD-RM-86)
)


def _code_types() -> dict:
    """코드 → 걸리는 계열. 상수를 «가져다» 써서 두 벌이 되지 않게 한다."""
    m = {c: ANY_TYPE for c in UNIVERSAL_CODES}
    m.update({
        "D10": frozenset(CHAIN_SERIES) | frozenset(IMPL_TABLE_TYPES),
        "D12": frozenset(HEADER_ROWS),
        "D13": frozenset({"test"}),
        "D70": frozenset(TRACE_DEF_HEAD),   # 사슬 항목을 «정의» 하는 계열 넷(DD-RM-99)
        "W18": frozenset({"feature_plan"}),  # Feature 계획서와 그 짝 변경이력 — 층 skill 은 `doc-impl`(DD-RM-105)
        "D71": frozenset({"sdd"}),          # 설계 줄만 — 과녁은 같은 루트의 `SyRS` 다(DD-RM-101)
        "D72": frozenset(CHAIN_TYPES),      # 사슬 문서의 본문만 — 제목은 D54 가 모든 문서에서 본다(DD-RM-102)
        "D61": frozenset({"test"}),     # 한 시험 문서 안 두 선언 — `D13` 과 같은 대상(DD-RM-71)
        "D20": frozenset(PLAN_TYPES),
        "D21": frozenset(UPSTREAM_CHAIN_TYPES),
        "D25": frozenset({"ocd", "syrs"}),   # 지적이 찍히는 자리 — 고치는 자리는 `SDD` 다
        "D26": frozenset({"ocd"}),
        "D48": frozenset({"syrs"}),   # 요구 소제목의 필수 항목 — D26 의 짝이다
        "D50": frozenset({"syrs"}),   # 요구를 표 행으로 적었다 — D48 의 짝이다
        "D53": frozenset(CHAIN_TYPES),   # 정의처는 사슬 문서에만 산다 — D54 의 짝이다
        # 🔴 저장소 «전체» 를 보고 문서 지도에 찍는다 — 계열로 답할 수 없다
        "D51": ANY_TYPE,
        # 🔴 `D49` 는 «계열이 없다» — 규격 문서 하나를 재므로 층에 안 매인다.
        #    빈 집합을 두면 `D28` 이 «어느 층 skill 에도 요구하지 않는다» 로 읽는다.
        "D49": frozenset(),          # 규격의 작성예시 — 층 밖이다
        # 비밀 등급 정책 — 정책 표와 저장소 상태를 잰다. 층에 안 매인다(DD-RM-63)
        "D57": frozenset(), "D58": frozenset(), "D59": frozenset(),
        "D31": frozenset({"sdd"}),   # 지적은 지도에 찍히고 고치는 자리도 거기다
        # 🔴 «조각» 이 대상이나 계열은 하나가 아니다 — 규칙서는 `rule_file`,
        #    설계는 `sdd` 다. 분모는 «선언» 이 정한다(v8.181).
        "D32": frozenset({"rule_file", "sdd"}),
        # 🔴 «전 계열» 이다 — 닻은 어느 문서에나 산다([체계 §5.3.1]<!--r813540782699-->)
        "D36": frozenset(),
        "D37": frozenset(),
        # 🔴 «전 계열» 이다 — 진입점은 어느 종류에나 선다(v8.181)
        "D38": frozenset(),
        "D39": frozenset(),
        "D40": frozenset(),
        "D62": frozenset(),          # 지도는 어느 종류의 진입 파일에나 선다 — D38 ~ D40 과 같다(DD-RM-73)
        "D63": frozenset({"sdd"}),   # 표를 둔 설계에 찍고 고치는 자리도 거기다(DD-RM-74)
        "D33": frozenset({"sdd"}),  # 선언이 있는 자리에 찍는다
        # 🔴 지적은 `Traceability.md` 에 찍히나 그 표의 쓰는 법은 `doc-sdd` 가 갖는다 — `D33` 과 같은 층이다
        "D56": frozenset({"sdd"}),
        "D67": frozenset({"sdd"}),   # 이행 선언 «이행물» 빈칸 — D56 과 같은 자리(DD-RM-83)
        "D68": frozenset({"sdd"}),   # 설계 제목에만 있는 요구 — D33 과 같은 대상(DD-RM-84)
        "D34": frozenset({"moc"}),  # 「제외」 행은 문서 지도가 갖는다
        "D27": frozenset(CHAIN_SERIES),
        "L2":  frozenset(UPSTREAM_LINK_TYPES) | frozenset(PLAN_TYPES) | {"phase"},
        "W4":  frozenset({"work_plan", "work_task", "walkthrough"}),
    })
    return m


# 층별 skill 과 그 skill 이 맡는 계열 (체계 §5.6 · v8.146).
#   🔴 `CODE_REGISTRIES` 와 «축이 다르다» — 저쪽은 전수 목록, 이쪽은 선별 목록이다.
LAYER_SKILLS = (
    ("skills/doc-ocd/SKILL.md",  "doc-ocd",  frozenset({"ocd"})),
    ("skills/doc-syrs/SKILL.md", "doc-syrs", frozenset({"syrs"})),
    ("skills/doc-sdd/SKILL.md",  "doc-sdd",  frozenset({"sdd"})),
    ("skills/doc-impl/SKILL.md", "doc-impl", frozenset({"feature_plan"})),
)
SELFCHECK_HEAD = re.compile(r"^#{2,3}\s.*자기검사")


def check_layer_codes(root: Path) -> list[Finding]:
    """D28 층 전용 검사 코드가 그 층의 skill 에 없다 (체계 §5.6 · 2026-08-26).

    🔴 «요구» 만 하고 «금지» 하지 않는다 — 그 층에 안 걸리는 코드를 적어 두는 것은
       작성자의 재량이다(`doc-sdd` 가 `D13` 을 적는 것처럼).
    🔴 파일이 없으면 조용히 건너뛴다 — 이 검사기는 다른 저장소에도 배포된다(`D3` 와 같다).
    """
    types = _code_types()
    out: list[Finding] = []
    # 🔴 기준이 «소스» 다 (Q-141) — CODE_ORDER 를 기준으로 삼으면 그 목록이
    #    빈 새 코드는 이 검사에게도 존재하지 않는다(`D3` 와 같은 사각지대였다).
    hole = sorted(source_codes(root) - set(types), key=lambda c: (c[0], int(c[1:])))
    if hole:
        out.append(finding("D28.code_not_in_family_map", 'scripts/check_docs.py', 0,
                           DL.t("D28.code_not_in_family_map_fix"),
                           n_hole=len(hole),
                           v1=' · '.join(hole)))
    for rel, label, layer in LAYER_SKILLS:
        f = root / rel
        if not f.is_file():
            continue
        try:
            lines = f.read_text(encoding="utf-8").splitlines()
        except OSError:
            continue
        seg, on = [], False
        for line in lines:
            if line.startswith("#") and not on:
                on = bool(SELFCHECK_HEAD.match(line))
                continue
            if on and line.startswith("## "):
                break
            if on:
                seg.append(line)
        if not seg:
            out.append(finding("D28.no_self_check_section", rel, 0, DL.t("D28.no_self_check_section_fix"),
                               label=label))
            continue
        found: set = set()
        for line in seg:
            if line.lstrip().startswith("|") and line.count("|") >= 2:
                found |= set(CELL_CODE.findall(line.split("|")[1]))
        need = sorted(c for c in CODE_ORDER if types.get(c) and types[c] & layer)
        missing = [c for c in need if c not in found]
        if missing:
            out.append(finding("D28.layer_codes_missing", rel, 0, DL.t("D28.layer_codes_missing_fix"),
                               label=label,
                               n_missing=len(missing),
                               v1=' · '.join(missing)))
    return out


# 🔴 셋째 값은 «추출 방식» 이다 (Q-141 · 2026-08-27).
#    `cell1` — 표의 첫 칸만 본다. 본문에 코드가 나오는 것은 등재가 아니다.
#    `line`  — 줄 전체를 보고 범위 표기(`D1`~`D6`)를 «펼친다».
#    🔴 형태를 통일하지 «않는» 것이 싸다 — SDD 는 둘째 칸에 나열하고
#       Guide 는 범위로 적는다. 문서를 고치는 쪽이 아니라 읽는 쪽을 넓혔다.
# 🔴 «루트마다 도는» 생성기가 공통으로 부르는 자리다 (Q-125 · 2026-08-27).
#    종전에는 `gen_tags` 가 자기 안에 사본을 두었고, 나머지 넷은 루트 하나만 봤다.
#    넷에 각각 사본을 더하면 **다섯 벌**이 되어 «다른 루트 집합» 을 볼 위험이 생긴다.
#    판정의 정본은 `find_doc_roots` 이고 이 함수는 그것을 «안전하게» 감쌀 뿐이다.
def doc_roots_or_self(root: Path, docs: str = "documents") -> list[Path]:
    """`documents/` 를 가진 루트 «전부» — 하나면 그것 하나.

    🔴 못 찾아도 «막지 않는다» — 루트 하나로 돈다([SR-27] 과 같은 선).
    """
    try:
        found = [p for p in find_doc_roots(root, docs) if (p / docs).is_dir()]
        return sorted(found) or [root]
    except Exception:
        return [root]


CODE_REGISTRIES = (
    # 🔴 2026-08-14 — 지금의 [체계 §5.6]<!--r111260224460--> 이 050_format.md 에서 051_checks.md 로 «파일만» 옮겨졌다(체계 v8.45).
    #    절 번호는 그대로다. 이 경로를 안 고치면 v8.3 이 넣은 「없어도 알린다」가 발화한다.
    ("documents/documentation_system/051_checks.md", "체계 §5.6", "cell1"),
    ("skills/doc-verify/SKILL.md", "doc-verify §3", "cell1"),
    # 🔴 `doc-work` 는 2026-09-10 에 «뺐다»(v8.201) — [doc-work §4]<!--r117155417855--> 가 전수 표를 걷고
    #    [doc-verify §3]<!--r210846598718--> 을 지목한다. 남겨 두면 여기서만 75종을 요구해 D3 이 쏟는다.
    #    라벨이 「`doc-work §3`」이었던 것도 드리프트였다 — 표는 [doc-work §4]<!--r117155417855--> 에 있었다.
    # 🔴 [SDD_RM §2.3]<!--r132571989905--> 은 «등재처가 아니다» (2026-08-27 착수 실측) — 그 표의 「문서 단위」
    #    행은 코드를 나열하지 않고 «서식 · 링크 · 가독성» 처럼 낱말로 묶어 적는다.
    #    전수로 대조하면 13종이 «항상» 빠진 것으로 남는 원리적 오탐이다.
    #    그 문서가 지는 몫은 «계열 배정» 이고 그 완전성은 `D28` 이 본다.
    ("documents/Guide/system_internals.md", "Guide 코드 표", "line"),
)

# 🔴 «소스» 가 전수의 정본이다 (Q-141 · 2026-08-27 · 298차의 실사고).
#    종전에는 `CODE_ORDER` 가 정본이었고, 그러면 «그 목록에 없는 코드» 는
#    이 검사에게 존재하지 «않는다» — E4 를 두 자리에만 넣었을 때 여섯 자리가
#    빈 채로 조용했고, `CODE_ORDER` 에 넣자마자 기존 시험 여섯이 KeyError 로 잡았다.
#    실측(2026-08-27): scripts/ 에서 뽑은 59종이 CODE_ORDER 와 «완전히 일치» 했고
#    tests/ 에만 있는 코드는 0, `Finding(` 호출 104개가 «전부» 리터럴이었다.
#    🔴 tests/ 는 보지 않는다 — 시험이 나중에 가짜 코드를 픽스처로 쓸 수 있다.
#    🔴 지적은 알림 이름으로도 만든다 — `finding("D6.갈래"` 의 앞마디가 그 코드다(DD-RM-89 · 2026-11-20).
FINDING_CALL = re.compile(r'(?:Finding|finding)\(\s*"([EFWLDR]\d+)[".]')
CODE_SPAN = re.compile(r"([EFWLDR])(\d+)\s*~\s*[EFWLDR]?(\d+)")


def source_codes(root: Path) -> set[str]:
    """검사기 소스가 «실제로 내는» 코드 — 전수의 정본이다."""
    out: set[str] = set()
    d = root / "scripts"
    if not d.is_dir():
        return out
    for f in sorted(d.glob("*.py")):
        try:
            out |= set(FINDING_CALL.findall(f.read_text(encoding="utf-8", errors="replace")))
        except OSError:
            continue
    return out


def _inline_registries() -> tuple:
    """코드 «안» 의 등재처 — 파일을 파싱하지 않고 값을 그대로 읽는다.

    🔴 `_code_types()` 는 여기 «없다» — 그 자리는 `D28` 이 본다(축이 갈린다).
    """
    return (("CODE_ORDER", set(CODE_ORDER)),
            ("CODE_DESC", set(CODE_DESC)))


def _codes_in_line(line: str, universe: set[str]) -> set[str]:
    """줄 하나에서 코드를 거둔다 — 범위 표기를 «펼친다».

    🔴 펼친 것은 `universe`(소스가 내는 코드)로 «거른다» — `D1`~`D6` 에서
       실재하지 않는 번호를 만들어 내면 그 자리가 영영 「빠졌다」로 남는다.
    """
    t = line.replace("`", "")
    got = set(CELL_CODE.findall(t))
    for pre, lo, hi in CODE_SPAN.findall(t):
        a, b = int(lo), int(hi)
        if a <= b:
            got |= {f"{pre}{n}" for n in range(a, b + 1)} & universe
    return got
# 🔴 `\d+` 다 — 2026-08-07 에 W10 이 생기며 «두 자리» 가 처음 나왔다.
#    `\d` 였다면 표의 「W10」을 「W1」로 읽어, 등재해 두고도 «빠졌다» 고 보고한다.
CELL_CODE = re.compile(r"[EFWLDR]\d+")


DESIGN_ID = re.compile(r"\bDD-[A-Z][A-Z0-9]*-\d+\b")
# 🔴 값이 «하나» 로 돌아왔다 (v8.184) — `sdd_top` 이 하던 일 셋은 `entrypoint` 가 받는다.
DESIGN_TYPES = ("sdd",)


def check_design_ids(root: Path, docs_dir: Path) -> list[Finding]:
    """D11 — 설계 항목 ID 가 «있는가» · «유일한가» ([체계 §5.2.5]<!--r619387331328--> · `ADR-DS-0014`).

    🔴 저장소 «단위» 다 — `D10` 과 갈라 둔 이유가 이것이다. 저쪽은 값을 열어 보지 않고
       계열만 보므로 파일 하나로 판정되지만, 이 검사는 **상대 설계 문서를 읽어야** 한다
       ([SDD_RM §2]<!--r711883871262--> 의 「한 파일만 봐서 판정할 수 있는가」).

    🔴 ID 는 «절 제목» 에서만 거둔다 — 본문에 언급된 것은 부여가 아니다.
       거짓 «음성» 은 나올 수 있어도 거짓 «양성» 은 드문 방향으로 잡았다(`D3` 와 같은 방침).

    ID 가 하나도 없는 저장소에서는 두 갈래가 모두 조용하다 — 아직 도입하지 않은 것이
    결함은 아니다([체계 §6.4]<!--r612884306329--> 「미뤄도 되는 경우」).
    """
    where = _design_id_census(root, docs_dir)
    out: list[Finding] = []
    for did, places in sorted(where.items()):
        if len(places) > 1:
            out.append(finding("D11.duplicate_design_id", places[0], 1, DL.t("D11.unique_in_document"),
                               did=did,
                               n_places=len(places),
                               v1=' · '.join(places[1:])))
    for f in iter_docs(docs_dir):
        doc = load(f, root)
        raw = (doc.frontmatter.get("implements") or "").strip().strip("[]")
        for item in (x.strip() for x in raw.split(",")):
            if item.startswith("DD-") and item not in where:
                out.append(finding("D11.implements_unknown_item", doc.rel, 1, DL.t("D11.add_id_or_fix_value"),
                                   item=item))
    return out


def _design_id_census(root: Path, docs_dir: Path) -> dict[str, list[str]]:
    """설계 항목 ID 명부 — «절 제목» 에서만 거둔다.

    🔴 `D11`(유일한가)과 `D19`(범위가 낡았나)가 **같은 정답지**를 쓴다.
       두 벌을 만들면 한쪽만 고쳐져 서로 다른 답을 낸다(체계 §5.3 SSOT).
    """
    where: dict[str, list[str]] = {}
    for f in iter_docs(docs_dir):
        doc = load(f, root)
        kind = (doc.frontmatter.get("type") or "").strip()
        # 🔴 «경로 의존» 을 걷었다 (2026-09-06 · v8.181 · [ADR-DS-0028 §5]<!--r374689345904-->).
        #    종전에는 `"SDD" not in doc.rel` 을 함께 봤다 — 폴더가 된 설계의 조각이
        #    `type: rule_file` 이라 종류가 지워졌고, 그것을 되찾으려고 경로를 봤다.
        #    [ADR-DS-0016 §4]<!--r604812337951--> 가 기각한 「`type` + 경로」 조합이 그렇게 되살아나 있었다.
        #    조각이 `sdd` 로 돌아오면서 값 하나로 판정된다.
        if kind not in DESIGN_TYPES:
            continue
        for n, line in enumerate(doc.lines, 1):
            if line.startswith("#"):
                # 🔴 닻의 «별명» 은 부여가 아니다 — `(DD-DS-04) [DD-DS-04]<!--t…-->` 는 한 번 센다(v8.92).
                #    `strip_tags` 는 숨은 번호만 뗀다 — 대괄호 별명까지 함께 떼야 두 번 세지 않는다.
                for did in DESIGN_ID.findall(TAG_ALIAS.sub("", line)):
                    where.setdefault(did, []).append(f"{doc.rel}:{n}")
    return where



# ── D19 설계 항목 «범위» 표기 (예정 109) ──────────────────────────
#: `DD-TT-01`~`07` 꼴. 🔴 **백틱이 낀 형태가 실물이다** — 안 다루면 2026-08-23 실측에서
#: 35건 중 3건만 잡혔다.
#: 🔴 **열쇠 붙은 링크도 실물이다** (2026-08-27 · `Q-144`) —
#:    `[DD-RM-01]<!--r…-->~[DD-RM-14]<!--r…-->` 꼴이다. 대괄호와 Tag 주석이 사이에 껴
#:    종전 정규식이 **통째로 못 봤고**, 그 사이 `DD-RM` 은 14 → 19 가 됐다.
#:    표면 검사(외부 모델)가 먼저 짚었다 — **정규식이 못 보는 자리를 사람이 아니라 그쪽이 찾았다.**
DESIGN_RANGE = re.compile(
    r"[`\[]?(DD-[A-Z][A-Z0-9]*)-(\d{2})(?:\]<!--[rt]\d+-->|`)?"
    r"\s*[~∼]\s*"
    r"[`\[]?(?:DD-[A-Z][A-Z0-9]*-)?(\d{2})(?:\]<!--[rt]\d+-->|`)?")

#: 「그때의 사실」을 담는 `type` — 여기 범위 표기는 낡어도 고칠 대상이 아니다.
FROZEN_TYPES_FOR_RANGE = frozenset({
    "analysis", "decision", "walkthrough", "completed", "completed_entry",
    "changelog", "changelog_entry", "changelog_index", "phase",
    "work_task", "work_plan",
})

# 여는 쪽은 «##» 이하 — 문서 제목은 구역을 열지 않는다(2026-12-03 · Q-549 · `CHANGELOG_HEADING` 주석)
CHANGELOG_HEAD = re.compile(r"^#{2,3}\s*(변경\s?이력|📝)")


def check_design_ranges(root: Path, docs_dir: Path) -> list[Finding]:
    """D19 — 설계 항목 «범위» 표기가 항목 수를 따라오지 못했다 (예정 109).

    🔴 **개별 참조는 대상이 아니다** — `DD-TT-03` 은 항목이 늘어도 그대로다.
       낡는 것은 **끝 번호를 적은 범위**뿐이라 표적을 거기로 좁힌다.

    🔴 **박제와 «변경이력 구역» 을 뺀다.** 안 빼면 잘못 잡는 것이 훨씬 많다 —
       2026-08-23 실측에서 전체 35건 중 고칠 수 있는 것은 **4건**이고
       나머지 31건은 그때의 사실이다(박제 28 · 갱신형의 변경이력 3).
       그것을 알리면 **경보 피로**가 되어 이 검사 자체가 무시된다([체계 §5.6.3]<!--r384691331686-->).

    정답지는 `_design_id_census` 다 — `D11` 과 **같은 것**을 쓴다.
    """
    census = _design_id_census(root, docs_dir)
    top: dict[str, int] = {}
    for did in census:
        pre, _, num = did.rpartition("-")
        if num.isdigit():
            top[pre] = max(top.get(pre, 0), int(num))
    if not top:
        return []                      # ID 를 아직 안 쓰는 저장소 — 조용하다
    out: list[Finding] = []
    for f in iter_docs(docs_dir):
        doc = load(f, root)
        if (doc.frontmatter.get("type") or "").strip() in FROZEN_TYPES_FOR_RANGE:
            continue
        for i, line in enumerate(doc.lines, 1):
            if CHANGELOG_HEAD.match(line):
                break                  # 여기서부터 아래는 «그때의 사실» 이다
            if doc.in_fence[i - 1]:
                continue
            for m in DESIGN_RANGE.finditer(line):
                pre, hi = m.group(1), int(m.group(3))
                real = top.get(pre)
                if real is not None and hi != real:
                    out.append(finding("D19.range_end_short", doc.rel, i, DL.t("D19.fix_end_or_list"),
                                       v1=m.group(0),
                                       hi=hi,
                                       pre=pre,
                                       real=real))
    return out

# ── D13 사슬 대조 ([SDD_RM §10]<!--r199281884634--> · SR-42) ──────────────────────────────
REQ_ID = re.compile(r"SR-\d+")
# 🔴 항목 표의 «Feature 칸» — 열을 못 늘려 「검증 대상」에 «병기» 한다([체계 §4.7.1]<!--r735190863423-->).
#    `Implementation/` 접두는 있어도 되고 없어도 된다 — 아래에서 붙여 맞춘다.
# 🔴 Unit 이름을 «박지» 않는다 (2026-08-29). 종전에는 이 저장소의 다섯을 정규식에 적어
#    다른 저장소에서 «0행» 을 잡고 조용했다 — 이 저장소에서는 맞아서 한 번도 안 울었다.
#    실물에서 거둔다. 폴더 이름이 곧 정답이라 설정보다 갈릴 자리가 적다.
#    실측(2026-08-29): 박힌 것과 거둔 것이 이 저장소에서 «같은 33행» 을 잡는다.
_FEATURE_CELL_CACHE: dict = {}

# ── entrypoint 선언 — «무엇의» 진입점인가 ([체계 §5.2]<!--r703342184161--> · v8.181 · ADR-DS-0028) ──────
#   🔴 이름으로 «유도하지» 않는다 — 실측(2026-09-06)에서 그 유도가 열에 하나만 덮었다
#      (파일 둘 이상 폴더 325 중 32). 선언이라야 나머지가 판정 대상이 된다.
# 진입점 대응표의 «절 노드» 행 — 첫 칸이 `§N` 이고 **그 폴더의 조각으로 가는 링크**를 갖는다.
#   🔴 링크를 함께 요구한다 (2026-09-06 · triangle_game 오탐 2건).
#      첫 칸만 보면 `SDD_Top` 의 «점검 표»(`| §1 계층 | lib/ | ls lib/ |`)가 걸려
#      독립 설계 둘을 한 절 번호 공간으로 묶는다.
#   🔴 첫 칸 앞머리의 백틱도 받는다 (2026-10-31 · Q-345) — 규칙은 «`§N` 꼴» 만 정하고 감싸는 표시는 정하지 않는다.
#      triangle_game 의 나뉜 설계 넷이 `` `§3 · §9` `` 로 적어 절 노드로 안 잡혔고, 조각의 절을 가리킨 소스 줄 67 이 «없는 절» 로 울었다.
SECTION_ROW = re.compile(r"^\|\s*[*`]*§\d[^|]*\|.*\]\([^)]+\.md")
_ENTRY_CACHE: dict = {}


def entry_dirs(root: Path, docs_dir: Path) -> dict:
    """폴더 → 그 폴더의 진입점 문서. 선언이 정한다 — 이름으로 유도하지 않는다.

    | 선언 | 어느 폴더의 진입점인가 |
    |---|---|
    | `file` | **자기가 든** 폴더 |
    | `directory` | **옆** 폴더 — 이름이 같은 것 |

    🔴 짝 이름은 «규격» 이다(ADR-DS-0028 판단 5) — 한 폴더에 `directory` 가
       둘일 수 있어 「옆 폴더 하나」로 좁힐 수 없다.
    """
    key = str(docs_dir)
    if _CACHE_ON and key in _ENTRY_CACHE:      # 🔴 한 실행 안에서만 — 종전에는 비우는 자리가 없었다(Q-240)
        return _ENTRY_CACHE[key]
    out: dict = {}
    for f in iter_docs(docs_dir):
        if CACHE_DIR in f.parts:
            continue
        try:
            doc = load(f, root)
        except Exception:
            continue
        v = (doc.frontmatter.get("entrypoint") or "").strip()
        if v == "file":
            out[f.parent] = doc
        elif v == "directory":
            pair = f.parent / f.name[:-3]
            if pair.is_dir():
                out[pair] = doc
    if _CACHE_ON:
        _ENTRY_CACHE[key] = out
    return out


def section_node_dirs(root: Path, docs_dir: Path) -> set:
    """«절 노드» 폴더 — 한 문서가 쪼개져 절 번호 공간 «하나» 를 나눠 갖는 자리.

    🔴 «목록 노드» 와 가른다 — `Project_Task/` 는 독립 항목의 모음이라
       저마다 `§1` 을 갖는다. 가르는 열쇠는 진입점 대응표의 «첫 칸» 이다
       (체계 §4.15 · ADR-DS-0028 판단 6) — `§N` 꼴이면 절 노드다.
    🔴 한 실행 안에서는 폴더마다 한 번만 센다 — 진입점 문서의 모든 줄에 정규식을 다시 맞추던 자리다.
    """
    key = str(docs_dir)
    if _CACHE_ON and key in _SECTION_NODE_CACHE:
        return _SECTION_NODE_CACHE[key]
    out = {d for d, doc in entry_dirs(root, docs_dir).items()
           if any(SECTION_ROW.match(l) for l in doc.lines)}
    if _CACHE_ON:
        _SECTION_NODE_CACHE[key] = out
    return out


def in_section_node(root: Path, docs_dir: Path, doc: Doc) -> bool:
    """그 문서가 «절 노드» 폴더의 조각인가 — 진입점 자신은 아니다."""
    parent = (root / doc.rel).parent
    if parent not in section_node_dirs(root, docs_dir):
        return False
    entry = entry_dirs(root, docs_dir).get(parent)
    return entry is None or entry.rel != doc.rel


def is_flat_feature(d: Path) -> bool:
    """`Implementation/<Feature>/` 한 단 Feature 인가 — 제 계획서를 갖고 아래에 Feature 폴더가 없다.

    🔴 «계획서가 있나» 만으로 가르지 않는다 — Unit 도 제 계획서를 둔다(`triangle_game` 의 `Ad` 등).
    """
    if not (d / "feature_plan.md").is_file():
        return False
    return not any((c / "feature_plan.md").is_file() for c in d.iterdir() if c.is_dir())


def implementation_units(root: Path) -> list[str]:
    """`documents/Implementation/<Unit>/` 의 Unit 이름 — «분모» 다.

    🔴 없는 것을 세려면 분모가 있어야 한다. 이 목록이 `검사 D13`·`D31` 의 분모다.
    🔴 한 단 Feature 는 Unit 이 아니다 (2026-10-21 · Q-312) — 규격은 한 단을 기본으로 둔다
       ([체계 §2.1]<!--r675127520621-->). 폴더 전부를 세던 동안 한 단 Feature 가 «지도에 없는 Unit» 으로 짚였다.
       계획서 없이 비어 있는 폴더는 Unit 으로 남긴다 — 막 연 Unit 을 놓치지 않는다.
    """
    base = root / "documents" / "Implementation"
    if not base.is_dir():
        return []
    return sorted(d.name for d in base.iterdir()
                  if d.is_dir() and not d.name.startswith(".") and not is_flat_feature(d))


def feature_cell_re(root: Path) -> re.Pattern:
    """항목 표의 «Feature 칸» 정규식 — Unit 목록을 실물에서 거둬 만든다.

    🔴 Unit 이 하나도 없으면 «아무것도 안 잡는» 정규식을 준다 — 조용히 0 이 되는 것과
       구별하려고 `검사 D13` 쪽에서 `in_rows` 가 비면 침묵한다(그 판단은 그대로 둔다).
    """
    units = implementation_units(root)
    key = tuple(units)
    if key not in _FEATURE_CELL_CACHE:
        alt = "|".join(re.escape(u) for u in units) or r"(?!)"
        _FEATURE_CELL_CACHE[key] = re.compile(
            r"`(?:Implementation/)?((?:" + alt + r")/[a-z_]+)`")
    return _FEATURE_CELL_CACHE[key]


# 🔴 첫 칸에 «닻» 이 붙는다 — `| **IT-01**[IT-01]<!--t…--> |` (2026-08-28 · 338차).
#    종전 정규식은 닻을 못 넘겨 **0행**을 잡았고, 그래서 이 검사의 «표» 축이
#    조용히 죽어 있었다. 닻 부착이 검사를 끈 것을 아무도 몰랐다.
IT_ROW = re.compile(r"^\|\s*\**(IT-\d+)\**[^|]*\|[^|]*\|([^|]*)\|")
BOUNDARY_HEAD = re.compile(r"^##+\s+\d+\.\s*`?boundary")

# ── `SyRS` 요구 한 건을 «소제목» 으로도 읽는다 (체계 v8.193) ──────────────
#   🔴 표 갈래를 «회수하지 않는다» — 따르는 저장소가 아직 표 꼴이라 둘 다 영구히 받는다.
#      과도기가 아니므로 뒤에 지울 것으로 적지 않는다.
#   🔴 이 helper 를 «먼저» 세운 뒤에 문서를 옮긴다 — 순서가 반대면
#      `_live_reqs()` 가 «빈 목록» 을 내고 그것이 「요구가 없다」로 읽힌다.
#      사슬 집계가 0 이 되는데 아무 검사도 울지 않는다(조용한 파괴).
SYRS_ITEM_HEAD = re.compile(r"^#{3,4}\s+(~~)?\*{0,2}(SR-\d+)")


def _syrs_head(line: str) -> tuple[str, bool] | None:
    """소제목 꼴의 요구 한 건 — `(ID, 철회인가)`. 아니면 `None`.

    `### SR-30 · 제목 [SR-30]<!--t번호-->` 를 받는다.
    철회는 `### ~~SR-104~~ · …` 처럼 **ID 를 취소선으로** 감싼다 —
    표 꼴에서 첫 칸이 `~~` 로 시작하던 것과 같은 규칙이다.
    """
    m = SYRS_ITEM_HEAD.match(line)
    return (m.group(2), bool(m.group(1))) if m else None


# ── 사슬 층은 «진입 파일 + 조각» 이다 ([DD-RM-58]<!--r631566135488--> · [DD-RM-87]<!--r448901216770-->) ──
#   🔴 층을 읽는 자리가 저마다 진입점을 찾지 않는다 — 한 자리가 빠지면 그 검사만 조용히 꺼진다.
#   🔴 층마다 베끼지 않는다 — 도우미는 층 이름과 `type` 을 받는 한 짝이다(2026-11-17 · `OCD` 를 나눌 때 일반화).
def layer_entry(root: Path, docs_dir: Path, layer: str, kind: str) -> Doc | None:
    """사슬 층의 진입 파일 — `<layer>/` 의 `file` 진입점, 없으면 그 폴더에서 `directory` 를 선언한 `kind`.

    🔴 층 폴더의 진입점만 보지 않는다 — 나누면 진입 파일이 `directory` 를 선언해
       `<layer>/` 의 `file` 진입점이 없어진다. 그러면 그 층을 읽는 검사가 «오류 없이» 빈다.
    """
    folder = docs_dir / layer
    ents = entry_dirs(root, docs_dir)
    if folder in ents:
        return ents[folder]
    for d in sorted(ents):
        doc = ents[d]
        if (d.parent == folder and (root / doc.rel).parent == folder
                and (doc.frontmatter.get("type") or "").strip() == kind):
            return doc
    return None


def layer_docs(root: Path, docs_dir: Path, layer: str, kind: str) -> list:
    """그 층을 이루는 문서 — 진입 파일 + `directory` 면 짝 폴더의 `type: <kind>` 조각(이름순).

    🔴 이어 붙이지 않고 «문서마다» 돌려준다 — 진입 파일에 남는 끝 절(`SyRS` 의 `§4` 이하 ·
       변경이력 제목)이 이어 붙이면 뒤의 조각을 통째로 가린다.
    """
    entry = layer_entry(root, docs_dir, layer, kind)
    if entry is None:
        return []
    out = [entry]
    if (entry.frontmatter.get("entrypoint") or "").strip() != "directory":
        return out
    f = root / entry.rel
    for g in sorted((f.parent / f.name[:-3]).rglob("*.md")):
        if CACHE_DIR in g.parts:
            continue
        try:
            doc = load(g, root)
        except Exception:
            continue
        if (doc.frontmatter.get("type") or "").strip() == kind:
            out.append(doc)
    return out


def syrs_entry(root: Path, docs_dir: Path) -> Doc | None:
    """SyRS 진입 파일 ([DD-RM-58]<!--r631566135488-->)."""
    return layer_entry(root, docs_dir, "SyRS", "syrs")


def syrs_docs(root: Path, docs_dir: Path) -> list:
    """그 SyRS 를 이루는 문서 ([DD-RM-58]<!--r631566135488-->)."""
    return layer_docs(root, docs_dir, "SyRS", "syrs")


def ocd_entry(root: Path, docs_dir: Path) -> Doc | None:
    """OCD 진입 파일 ([DD-RM-87]<!--r448901216770-->)."""
    return layer_entry(root, docs_dir, "OCD", "ocd")


def ocd_docs(root: Path, docs_dir: Path) -> list:
    """그 OCD 를 이루는 문서 ([DD-RM-87]<!--r448901216770-->)."""
    return layer_docs(root, docs_dir, "OCD", "ocd")


def _boundary_reqs(root: Path, docs_dir: Path) -> set:
    """`boundary` 요구 — 설계·시험이 없는 것이 «정상» 이다 ([SDD_RM §10.2]<!--r819891945824-->).

    🔴 «정의» 만 센다 — 행 머리(표의 첫 칸)에 있는 것만이다 (2026-09-09 · Q-232).
       종전에는 줄 «전체» 를 긁어, `boundary` 절이 다른 요구를 **가리키기만 해도**
       그것까지 boundary 로 셌다. 그러면 받는 설계가 없는 요구가
       «이어짐» 으로 세어져 `검사 D25` 가 조용해진다.
       실측(2026-09-09): 22 를 냈고 실제 정의는 15 다 — [SDD_RM §10]<!--r199281884634--> 이 적어 둔 값과 같다.
       🔴 «틀린 답을 낸 적이 없어» 오래 살아남았다 — 섞여 든 일곱 중 다섯은
       어차피 설계가 받고 있었다. 침묵을 재는 시험은 «과잉 침묵» 을 못 본다.
    """
    out: set = set()
    # 🔴 파일 «이름» 을 박지 않는다 (2026-09-06) — 진입점은 선언이 정한다.
    #    종전에는 `SyRS/SyRS.md` 를 박아 두어, 이름을 바꾸면 이 함수가
    #    «빈 집합» 을 내고 `검사 D25` 가 `boundary` 요구를 오탐으로 짚었다.
    # 🔴 문서마다 «절 밖» 에서 시작한다 ([DD-RM-58]<!--r631566135488-->) — 이어 읽으면
    #    앞 문서의 절 상태가 다음 조각으로 샌다.
    for doc in syrs_docs(root, docs_dir):
        out |= _boundary_in(doc.lines)
    return out


def _boundary_in(lines: list) -> set:
    """한 문서의 `boundary` 정의 — `_boundary_reqs` 가 문서마다 부른다."""
    out: set = set()
    inside = False
    for line in lines:
        # 🔴 요구 소제목은 «절 제목이 아니다» — 여기서 걸러 내지 않으면
        #    `### SR-20 …` 이 `inside` 를 꺼 버려 boundary 가 통째로 빈다.
        if line.startswith("##") and _syrs_head(line) is None:
            inside = bool(BOUNDARY_HEAD.match(line))
            continue
        if not inside:
            continue
        got = _syrs_head(line)
        if got:
            out.add(got[0])          # 철회도 함께 — 아래 표 갈래와 같은 규칙이다
            continue
        if not line.startswith("|"):
            continue
        # 🔴 `_live_reqs()` 와 «같은 모양» 이다 — 행 머리만 본다.
        #    철회 행(`~~SR-nn~~`)도 여기서 잡히나, 살아 있는 요구 목록에
        #    애초에 없으므로 `검사 D25` 의 판정에는 영향이 없다.
        m = REQ_ID.search(line.split("|")[1].strip())
        if m:
            out.add(m.group(0))
    return out


# ── D20 작업 문서가 «자기 진행 상태» 를 근거로 걸었나 ([체계 §5.5.3]<!--r378925760456-->) ────────
#   🔴 파일이 아니라 «누가» 가 판정 축이다 — 그 파일을 «재는» 문서는 정당하다.
#      실측(2026-08-25): 8건 중 7건이 작업 문서였고, 나머지 하나는 항목 길이를 «재는» 분석이다.
PROGRESS_SOURCES = ("Project_Task.md", "work_task.md", "module_task.md")
PLAN_TYPES = frozenset({"work_plan", "feature_plan"})


def check_source_progress(doc: Doc) -> list[Finding]:
    """D20 계획서가 자기 진행 상태를 `source:` 로 삼았다.

    걸면 단을 올릴 때마다 그 계획서가 `STALE` 로 뜨고 열어 보면 고칠 것이 없다.
    어느 대기열 항목에서 왔나는 머리글 「대기열」 행이 갖는다.
    """
    if (doc.frontmatter.get("type") or "").strip() not in PLAN_TYPES:
        return []
    out: list[Finding] = []
    for i, line in enumerate(doc.lines[:doc.fm_end], 1):
        m = re.match(r"^\s*-\s*(\S+)", line)
        path = m.group(1).strip("'\"") if m else ""
        if not path and re.match(r"^source:", line):
            path = line.split(":", 1)[1].strip().strip("[]'\"")
        if not path:
            continue
        name = path.rstrip("/").rsplit("/", 1)[-1]
        if name in PROGRESS_SOURCES:
            out.append(finding("D20.plan_cites_own_progress", doc.rel, i, DL.t("D20.use_queue_row"),
                               name=name))
    return out


# ── D29 별명과 목적지가 어긋났다 (체계 §5.6 · v8.147) ─────────────
#   🔴 `--sync-refs` 는 «경로를» 닻에 맞추고 «별명은 절 이름 꼴일 때만» 고친다.
#      그래서 파일 별명은 어긋난 채 남고 «그럴듯하게» 읽힌다(2026-08-26 실사고 1건).
#   🔴 `frozen_lines` 를 «안 본다» — 축이 다르다. 기록 행 면제는 «그 줄이 그때의 사실»
#      이라 거는 것인데, 별명 오배정은 «처음부터 틀린 것» 이다.
#      실측: 면제를 걸면 분모가 1,036 → 233 이고 실사고가 난 `Project_Task.md` 가 빠진다.
ALIAS_LINK = re.compile(r"\[([^\]]+)\]\(([^)#]+\.md)(?:#[^)]*)?\)")
FILEISH_ALIAS = re.compile(r"^[a-z0-9][a-z0-9_-]*$")


def check_alias_target(doc: Doc, root: Path) -> list[Finding]:
    """D29 링크 별명이 그 경로의 «어느 조각과도» 안 맞는다.

    🔴 허용 규칙 넷이 곧 규격이다 (체계 §5.6) — 조상 폴더 · 접두·부분 · 숫자 · 깨진 링크.
       좁히지 않으면 이 저장소의 관행 615건이 통째로 뜬다(2026-08-26 실측).
    """
    base = (root / doc.rel).parent
    out: list[Finding] = []
    for i, line in enumerate(doc.lines, 1):
        if doc.in_fence[i - 1]:
            continue
        for alias, target in ALIAS_LINK.findall(line):
            a = alias.strip().strip("`").strip("*").strip()
            if not FILEISH_ALIAS.match(a) or a.isdigit():
                continue           # 자유 별명·Phase 번호는 대조하지 않는다
            if _secret_dest(doc, target, root):
                continue           # 비밀 참조 — 표시 글자는 사람이 쓴다(DD-RM-62)
            try:
                if not (base / target).is_file():
                    continue       # 깨진 링크는 `E3` 의 몫이다
            except OSError:
                continue
            parts = [p for p in target.split("/") if p not in (".", "..", "")]
            if not parts:
                continue
            names = parts[:-1] + [parts[-1][:-3]]
            if any(a in n or n in a for n in names):
                continue
            out.append(finding("D29.alias_mismatch", doc.rel, i, DL.t("D29.alias_mismatch_fix"),
                               a=a,
                               target=target))
    return out


# ── D21 사슬 문서의 «존재» 검사 ([체계 §5.1.1]<!--r561244327749--> · 층 규율) ────────────────────
#   🔴 세 skill 이 이름 대어 적어 둔 위반인데 «재는 자리» 가 없어 남아 있었다.
#      실측(2026-08-25): 머리글 「하위」 1건 · 정본 포인터 2건.
DOWN_ROW = re.compile(r"^\|\s*\*\*하위\*\*\s*\|(.*)\|")
MD_LINK = re.compile(r"\]\(")
POINTER = re.compile(r"정본은.*\]\([^)]+\.md\).{0,12}§\d")

# 🔴 넓힌 자리 둘 (v8.145) — 배정표의 칸과 «소재 선언» 문장이다.
#    자르는 축은 문법이 아니라 «무엇을 말하는 문장인가» 다 — 소유를 선언하며
#    절 번호를 못 박으면 하위 구조가 바뀔 때 그 선언이 «거짓» 이 된다.
#    단순 참조는 대상이 아니다(`검사 R2` 의 몫). 실측(2026-08-26): 5건 · 통째로는 10건.
DOWN_DOCS = {
    "mrs":      ("OCD", "SyRS"),
    "ocd":      ("SyRS", "SDD", "Implementation", "Integration_Test"),
    "syrs":     ("SDD", "Implementation", "Integration_Test"),
    "sdd":      ("Implementation", "Integration_Test"),
}
OWNS = re.compile(r"갖는다|정본|맡는다|답한다|가진다")
ALLOC_HEAD = "어디가 갖나"

# 🔴 재기 «전» 에 보이지 않는 글자를 걷는다 (2026-09-03 · Q-202).
#    창 14칸은 «읽는 사람이 보는 거리» 를 재려던 값인데 소스 글자를 세고 있었다 —
#    링크 경로와 숨은 열쇠가 끼면 같은 문장이 60칸이 된다.
#    `strip_tags()` 가 폭 계산에서 쓰는 원리와 같다([체계 §5.3.1]<!--r813540782699-->). D21 만 안 받고 있었다.
#    🔴 이름 토큰도 넓힌다 — `v8.168` 이 설계를 `SDD_<Unit>` 으로 쪼갠 뒤
#       `SDD` 뒤 14칸 안에 `§N` 이 오는 일이 «구조적으로» 없어졌다.
#    실측(2026-09-03): 잡는 것 1 → 3 · 진짜 0 → 2. 창을 60 으로 넓히면 3건에 진짜 1 뿐이다.
# 🔴 이름을 `LINK_TEXT` 로 두지 «않는다» — 그 이름은 아래에서 이미 쓴다(닫는 괄호를 안 문다).
#    같은 이름을 두면 «나중 정의가 이긴다» — 2026-09-03 에 실제로 그렇게 조용히 어긋났다.
MD_LINK_WHOLE = re.compile(r"\[([^\]]*)\]\([^)]*\)")


def _visible(line: str) -> str:
    """링크를 «표시 텍스트» 로 접고 숨은 열쇠를 걷는다 — 읽는 화면만 남긴다."""
    return MD_LINK_WHOLE.sub(r"\1", re.sub(r"<!--.*?-->", "", line))


def _cells(line: str) -> list[str]:
    """표 행이면 «칸» 으로 쪼갠다 — 아니면 통째로 하나다.

    🔴 한 행이 한 «줄» 이라 다른 칸의 낱말끼리 짝지어진다(2026-09-03 실측).
       요구 표에서 «요구» 칸의 「갖는다」와 «검증» 칸의 인용 `§5.2` 가 붙어
       소유 선언으로 오판됐다. 칸을 가르면 그 짝이 성립하지 않는다.
    """
    return line.split("|") if line.lstrip().startswith("|") else [line]


def check_chain_existence(doc: Doc) -> list[Finding]:
    """D21 사슬 문서가 «하위 목록» 이나 «절 번호 붙은 정본 포인터» 를 담았다.

    자리 셋이다(v8.145) — 머리글 「하위」 행 · 정본 선언 · **배정표와 소재 선언**.
    전부 층 규율 위반이다 — 하위가 바뀌면 상위가 낡는다.
    🔴 단순 참조는 대상이 «아니다» — 그냥 절을 가리키는 것은 `R2` 의 몫이다.
       자르는 축은 «무엇을 말하는 문장인가» 다 (체계 §5.6).
    """
    if (doc.frontmatter.get("type") or "").strip() not in UPSTREAM_CHAIN_TYPES:
        return []
    out: list[Finding] = []
    head = [doc.lines[i] for i in head_table_lines(doc)]
    for line in head:
        m = DOWN_ROW.match(line)
        if m and len(MD_LINK.findall(m.group(1))) > 1:
            out.append(finding("D21.lower_row_many_docs", doc.rel, doc.fm_end + 1,
                               DL.t("D21.single_entry_point"),
                               v1=len(MD_LINK.findall(m.group(1)))))
    kind = (doc.frontmatter.get("type") or "").strip()
    down = DOWN_DOCS.get(kind, ())
    hit = (re.compile("|".join(re.escape(d) + r"[\w]*.{0,14}§\d" for d in down))
           if down else None)
    alloc = False
    for i, line in enumerate(doc.lines, 1):
        if doc.in_fence[i - 1]:
            continue
        if STRICT_CHANGELOG.match(line):
            break                                  # 변경이력은 그때의 사실이다
        # 🔴 정규화가 «둘» 이다 — `POINTER` 는 링크 «모양» 을 보므로 접으면 못 본다.
        #    2026-09-03 에 하나로 합쳤다가 그 시험이 깨져 갈랐다.
        bare = re.sub(r"<!--.*?-->", "", line)   # 열쇠만 걷는다 — POINTER 용
        vis = _visible(line)                     # 링크까지 접는다 — 거리 판정용
        if POINTER.search(bare):
            out.append(finding("D21.pointer_has_section_number", doc.rel, i, DL.t("D21.document_name_only")))
            continue
        if not hit:
            continue
        if line.startswith("|") and ALLOC_HEAD in line:
            alloc = True
            continue
        if alloc and not line.startswith("|"):
            alloc = False
        if not any(hit.search(c) and OWNS.search(c) for c in _cells(vis)) \
                and not (alloc and hit.search(vis)):
            continue
        if alloc:
            out.append(finding("D21.assignment_cell_section_number", doc.rel, i, DL.t("D21.owner_only")))
        elif OWNS.search(vis):
            out.append(finding("D21.location_claim_section_number", doc.rel, i,
                               DL.t("D21.claim_to_document_name")))
    return out


def fm_list(doc: Doc, key: str) -> list:
    """frontmatter 의 «대괄호 목록» 을 읽는다 — 여러 줄에 걸쳐도 이어 붙인다.

    🔴 `doc.frontmatter` 는 «한 줄 = 한 값» 이라 여러 줄 목록에서 **뒷줄을 잃는다**.
       실측(2026-08-17): `Integration_Test.md` 의 `implements` 7건 중 **2건만** 읽혀
       `D13` 이 그 때문에 조용했다. 목록을 보는 검사는 이 helper 를 쓴다.
    """
    buf, on = [], False
    for line in doc.lines[:doc.fm_end]:
        if not on and line.startswith(key + ":"):
            buf.append(line.split(":", 1)[1]); on = True
        elif on:
            if re.match(r"^\S+:", line):
                break
            buf.append(line)
        if on and "]" in buf[-1]:
            break
    if not buf:
        return []
    raw = " ".join(buf).strip()
    if "[" in raw:
        raw = raw[raw.find("[") + 1:]
    if "]" in raw:
        raw = raw[:raw.rfind("]")]
    return [x.strip() for x in raw.split(",") if x.strip()]


MAP_CELLS = re.compile(r"^\|([^|]*)\|([^|]*)\|")     # 이행표 행 — 요구 칸 · 절 칸
SEC_REF = re.compile(r"§(\d+(?:\.\d+)*)")            # `§3.9` 의 번호
HEAD_SEC = re.compile(r"^#{1,4}\s+§?(\d+(?:\.\d+)*)\.?\s")   # `## 5. …` · `# §10 — …`


REQ_RANGE = re.compile(r"SR-(\d+)[^|]{0,60}?~[^|]{0,40}?(?:SR-)?(\d+)")
RANGE_MAX = 40          # 펼침 상한 — 오탐이 나도 40건을 넘지 않는다


def _expand_req_range(cell: str) -> list:
    """이행표 첫 칸의 요구 — «범위 표기» 를 펼친다 (2026-08-26 · 체계 v8.144).

    🔴 실물이 범위로 적는다 — `SR-10~SR-12` · `SR-01~09`. 펼치지 않으면
       가운데 번호가 «어디에도 없는 요구» 로 보여 `검사 D25` 가 오탐을 낸다
       (실측 1건: `SR-11`).
    🔴 자릿수를 맞춰 되돌린다 — `SR-01~09` 는 `SR-02`…`SR-08` 이지 `SR-2` 가 아니다.
    """
    out = list(REQ_ID.findall(cell))
    for m in REQ_RANGE.finditer(cell):
        lo, hi = int(m.group(1)), int(m.group(2))
        if not 0 <= hi - lo <= RANGE_MAX:
            continue
        width = len(m.group(1))
        out += [f"SR-{n:0{width}d}" for n in range(lo, hi + 1)]
    return list(dict.fromkeys(out))


def _mapping_table(doc: Doc) -> dict:
    """이행표를 읽는다 — 요구 → 절 번호 ([체계 §4.4.2]<!--r399211200371-->).

    첫 칸에서 `SR-NN`, 둘째 칸에서 `§N` 을 뽑아 곱한다. 「미충족」 행은 절이 없어 빈다.
    🔴 서식이 규격이 된 근거가 여기 있다 — 변형이 오면 매핑이 «조용히» 빈다.
    """
    out: dict = {}
    # 🔴 «자리» 로 한정한다 ([체계 §4.4.2]<!--r399211200371--> · v8.143). 종전에는 문서 «전체» 를 훑어
    #    본문의 무관한 표가 이행표 행으로 읽혔다(실측 1건 · `documentation_system_design` L321).
    #    🔴 `§0` 이 «없으면» 문서 전체로 물러선다 — 넓지만 살아 있다(조용해지는 것보다 낫다).
    lo, hi = None, len(doc.lines)
    for i, line in enumerate(doc.lines):
        m = HEAD_SEC.match(line)
        if not m:
            continue
        if m.group(1).split(".")[0] == "0":
            if lo is None:
                lo = i
        elif lo is not None:
            hi = i
            break
    scope = doc.lines[lo:hi] if lo is not None else doc.lines
    for line in scope:
        m = MAP_CELLS.match(line)
        if not m:
            continue
        reqs = _expand_req_range(m.group(1))
        if not reqs:
            continue
        secs = set(SEC_REF.findall(m.group(2)))
        for r in reqs:
            out.setdefault(r, set()).update(secs)
    return out


# ── 이행 «선언» — 정본은 `Traceability.md` §4 다 ([체계 §4.4.2]<!--r399211200371--> · 2026-08-28 이동) ──
#   🔴 옮긴 근거는 두 벌이다 — 진입점에 표를 남긴 채 모으면 같은 내용이 두 곳이 되어
#      한쪽만 고쳐진다. 진입점에는 «포인터» 만 두고 표는 한 자리에만 산다.
#   🔴 «생성물이 아니다» — 요구·절은 파일이 아니라 «표의 행» 이라 frontmatter 를 붙일
#      자리가 없다. 모아 올릴 아래가 없으므로 이 표가 사슬의 «가장 아래 선언» 이다.
SCEN_ID = re.compile(r"OC-\d+")
MARKET_ID = re.compile(r"MRS-\d+")
DECL_REL = "Traceability.md"      # 문서 루트 기준
DECL_OC, DECL_SR = "4.1", "4.2"   # 운용 → 요구 · 요구 → 설계
# 🔴 시장 요구 → 운용 — `MRS` 를 둔 프로젝트에서만 선다([체계 §4.4.2]<!--r399211200371--> · Q-310).
#    종전에는 아무도 안 읽어, 사슬 집계가 `MRS` 를 받은 운용을 `SyRS` 표에서 찾고 있었다.
DECL_MRS = "4.0"


@lru_cache(maxsize=8)
def _declaration(root_s: str, docs: str) -> tuple:
    """`§4` 를 읽어 세 축을 돌려준다 — `((oc, (sr,…)),…), ((sr, ((설계, (§N,…)),…)),…), ((mrs, (oc,…)),…)`.

    🔴 파일·절이 없으면 «빈 것» 을 돌려준다 — 부르는 쪽이 옛 자리로 물러선다.
       이행기 동안 두 자리가 함께 서고, 다 옮긴 뒤 옛 갈래를 걷는다.
    🔴 셋째 축(4.0)은 «운용이 없다» 고 적은 행도 키로 남긴다 — 아래가 빈 것을
       «받았다» 로 셀지는 부르는 쪽이 정한다(사슬 집계는 세지 않는다 · Q-310).
    """
    root = Path(root_s)
    f = root / docs / DECL_REL
    if not f.is_file():
        return ((), (), ())
    doc = load(f, root)
    oc: dict = {}
    sr: dict = {}
    mrs: dict = {}
    cur = None
    for i, line in enumerate(doc.lines):
        m = HEAD_SEC.match(line)
        if m:
            cur = m.group(1)
            continue
        if doc.in_fence[i] or not line.startswith("|") or line.count("|") < 3:
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if cur == DECL_OC:
            ups = SCEN_ID.findall(cells[0])
            if not ups:
                continue
            downs = _expand_req_range(cells[1])
            for u in ups:
                oc.setdefault(u, set()).update(downs)
        elif cur == DECL_SR and len(cells) >= 3:
            reqs = _expand_req_range(cells[0])
            if not reqs:
                continue
            design = cells[1].strip("`* []")
            secs = set(SEC_REF.findall(cells[2]))
            for r in reqs:
                sr.setdefault(r, {}).setdefault(design, set()).update(secs)
        elif cur == DECL_MRS and len(cells) >= 2:
            downs = SCEN_ID.findall(cells[1])
            for u in MARKET_ID.findall(cells[0]):
                mrs.setdefault(u, set()).update(downs)
    return (tuple(sorted((k, tuple(sorted(v))) for k, v in oc.items())),
            tuple(sorted((k, tuple(sorted((d, tuple(sorted(s)))
                                          for d, s in v.items())))
                         for k, v in sr.items())),
            tuple(sorted((k, tuple(sorted(v))) for k, v in mrs.items())))


def decl_scenarios(root: Path, docs: str = "documents") -> dict:
    """`§4.1` — 시나리오 → 그것을 이행하는 요구들."""
    return {k: list(v) for k, v in _declaration(str(root), docs)[0]}


def decl_designs(root: Path, docs: str = "documents") -> dict:
    """`§4.2` — 요구 → {설계 이름: 절 목록}."""
    return {k: {d: list(s) for d, s in v} for k, v in _declaration(str(root), docs)[1]}


def decl_market(root: Path, docs: str = "documents") -> dict:
    """`§4.0` — 시장 요구 → 그것을 이행하는 운용들. «운용이 없다» 고 적은 행은 빈 목록이다."""
    return {k: list(v) for k, v in _declaration(str(root), docs)[2]}


def _design_key(doc: Doc) -> str:
    """설계 진입점의 «이름» — `§4.2` 둘째 칸이 이 값을 쓴다."""
    return doc.rel.split("/")[-1][:-3]


def _unknown_design_names(root: Path, docs: str = "documents") -> list:
    """`§4.2` 둘째 칸 중 어느 설계 문서 이름과도 맞지 않는 것 ([SDD_RM §10.8]<!--r914058460555-->)."""
    named = {d for per in decl_designs(root, docs).values() for d in per}
    if not named:
        return []
    stems = {f.stem for f in iter_docs(Path(root) / docs) if _doc_type(str(f)) == "sdd"}
    return sorted(named - stems)


def decl_mapping(doc: Doc, root: Path, docs: str = "documents") -> dict:
    """그 문서가 «선언에서» 받는 상위 → 아래 (`_mapping_table` 의 새 자리 판).

    🔴 빈 dict 는 «선언이 아직 안 옮겨졌다» 는 뜻이다 — 부르는 쪽이 옛 자리를 본다.
    """
    kind = (doc.frontmatter.get("type") or "").strip()
    if kind == "ocd":
        # 🔴 이 갈래를 더해도 `D10` · `D27` · `D33` 은 반응하지 않는다 — 셋 다 `syrs` · `sdd` 만 본다
        #    (`IMPL_TABLE_TYPES`). `ocd` 를 그 목록에 넣는 것은 따로 판정할 일이다.
        return decl_market(root, docs)
    if kind == "syrs":
        return decl_scenarios(root, docs)
    if kind == "sdd":
        me = _design_key(doc)
        return {r: secs for r, per in decl_designs(root, docs).items()
                for d, secs in per.items() if d == me}
    return {}


def mapping_of(doc: Doc, root: Path, docs: str = "documents") -> dict:
    """이행 매핑 — 정본은 `Traceability.md` §4 다.

    🔴 **옛 자리(그 문서의 `§0`)로 물러서지 «않는다»** — 2026-08-28 회수.
       이행기에는 물러섰고, 실물 다섯을 다 옮긴 «뒤» 걷었다.
       남겨 두면 진입점에 표를 되살려도 조용히 도는 «두 벌» 이 생긴다.
    """
    return decl_mapping(doc, root, docs)


def upper_of(doc: Doc, prefixes: tuple, root: Path, docs: str = "documents") -> set:
    """상위 ID 집합 — 정본은 `Traceability.md` §4 다 (2026-08-28 회수).

    🔴 `_upper_ids` 는 살아 있다 — `IT-` 처럼 «이행표가 아닌» 표를 읽는다.
       `MRS-` 는 정의가 소제목이라 `_market_reqs` 가 읽는다(`v8.208` · Q-310).
    """
    return set(decl_mapping(doc, root, docs))

def _section_ids(root: Path, docs_dir: Path, entry_rel: str) -> dict:
    """절 번호 → 항목 ID — 진입점과 «그 폴더» 의 절 파일을 함께 본다.

    🔴 분할 폴더는 «진입점 옆» 이다 — `SDD/` 를 박지 않는다 (2026-09-02 · 체계 v8.168).
       종전에는 `docs_dir/"SDD"/folder` 로 박아 두어, 설계가 `SDD/` 로 내려가자
       폴더를 못 찾고 **오류 없이 빈 결과**를 냈다. 그 손실은 여기서 안 보이고
       `검사 D13` 이 «시험 문서» 에 「선언에만 있는 요구 16건」으로 찍었다.
       실측(2026-09-02): 옮긴 직후 `DD-RM-*` 가 통째로 사라져 사슬이 끊겼다.
    """
    stem = entry_rel.split("/")[-1][:-3]
    folder = stem[:-len("_design")] if stem.endswith("_design") else stem
    entry = docs_dir.parent / entry_rel
    files = [entry]
    sub = entry.parent / folder
    if sub.is_dir():
        files += sorted(sub.glob("*.md"))
    out: dict = {}
    for f in files:
        if not f.is_file():
            continue
        for line in load(f, root).lines:
            if not line.startswith("#"):
                continue
            ids = DESIGN_ID.findall(line)
            m = HEAD_SEC.match(line)
            if ids and m:
                out.setdefault(m.group(1), set()).update(ids)
    return out


def _fold(sec: str, table: dict) -> set:
    """접두 접기 — `§13.4` 는 ID 가 붙은 «상위 절» 로 올려 본다([체계 §4.4.2]<!--r399211200371-->)."""
    parts = sec.split(".")
    while parts:
        hit = table.get(".".join(parts))
        if hit:
            return hit
        parts.pop()
    return set()


def _chain_up(root: Path, docs_dir: Path) -> dict:
    """구현 경로 → 요구 — `feature_plan` → `sdd` 를 «한 칸씩» 거꾸로 탄다.

    🔴 계산값의 입도는 «이행표» 가 정한다([체계 §4.4.2]<!--r399211200371--> · v8.79) — 그 표가 요구를 절에 배정하고
       절 제목의 ID 가 그 절을 항목으로 만든다. 표가 없으면 **문서 단위로 물러선다** —
       넓지만 살아 있다(조용해지는 것보다 낫다).
    """
    item_to_req: dict = {}                       # DD-XX-NN → {SR-..}
    path_to_items: dict = {}                     # Implementation/<Unit>/<Feature> → {DD-..}
    for f in iter_docs(docs_dir):
        doc = load(f, root)
        kind = (doc.frontmatter.get("type") or "").strip()
        items = fm_list(doc, "implements")
        if kind == "sdd":
            reqs = {x for x in items if REQ_ID.fullmatch(x)}
            sec_ids = _section_ids(root, docs_dir, doc.rel)
            table = mapping_of(doc, root, docs_dir.name)
            if table:                             # 절 단위 — 이행표가 배정한다
                for r, secs in table.items():
                    if r not in reqs:
                        continue                  # 그 설계가 받지 않은 요구는 세지 않는다
                    for sec in secs:
                        for did in _fold(sec, sec_ids):
                            item_to_req.setdefault(did, set()).add(r)
            else:                                 # 문서 단위 — fallback
                for dids in sec_ids.values():
                    for did in dids:
                        item_to_req.setdefault(did, set()).update(reqs)
        if kind == "feature_plan":
            key = "/".join(doc.rel.split("/")[1:-1])          # documents/ 를 뗀다
            path_to_items.setdefault(key, set()).update(
                x for x in items if x.startswith("DD-"))
    out: dict = {}
    for path, items in path_to_items.items():
        reqs: set = set()
        for did in items:
            reqs |= item_to_req.get(did, set())
        out[path] = reqs
    return out


# ── D25 요구가 사슬에서 «멎는다» (SR-52 · [SDD_RM §10.5]<!--r786231764031-->) ──────────────
#   🔴 `D13` 과 «방향이 반대» 다 — 저쪽은 「시험이 주장하는데 안 닿는다」,
#      이쪽은 「요구가 섰는데 받는 설계가 없다」. 그래서 한 검사로 묶지 않았다.
#   🔴 침묵해야 하는 자리([SDD_RM §10.5]<!--r786231764031-->) — `boundary` · 철회 · **`DD-` 미부여** · `implements` 를 안 가진 저장소.
#      셋째를 결함으로 내면 `ADR-DS-0014`(전수 부여 기각)와 부딪힌다.
SYRS_REQ_SEC = re.compile(r"^##\s+([0-9]+)")


def _live_reqs(root: Path, docs_dir: Path) -> list:
    """`SyRS §1~§3` 의 «살아 있는» 요구 — 철회(취소선)는 뺀다.

    🔴 절 경계로 자른다 — `§5` 충족 현황에도 첫 칸이 `SR-` 인 표가 있어
       문서 전체를 훑으면 그쪽이 섞인다. 진입 파일에서 요구 절을 못 찾으면 «빈 목록» 을 낸다
       (넓게 잡아 오탐을 내느니 조용한 편이 낫다 · SR-28 의 경계).
    🔴 문서마다 따로 읽는다 ([DD-RM-58]<!--r631566135488-->) — 진입 파일은 첫 절 제목 «앞» 을
       절 밖으로, 조각은 **요구 절 안** 으로 본다. 요구 묶음만 받은 조각은 절 제목이 없다.
    """
    # 🔴 진입점은 «선언» 이 정한다 (2026-09-06) — 이름을 박으면 개명이 검사를 끈다.
    docs = syrs_docs(root, docs_dir)
    out: list = []
    for doc in docs:
        out += _live_in(doc.lines, inside=doc is not docs[0])
    return out


def _live_in(lines: list, inside: bool) -> list:
    """한 문서의 살아 있는 요구 — `## 1`~`## 3` 안만 센다. `## 0` · `## 4` 이하는 밖이다."""
    out = []
    for line in lines:
        m = SYRS_REQ_SEC.match(line)
        if m:
            inside = 1 <= int(m.group(1)) <= 3
            continue
        if not inside:
            continue
        got = _syrs_head(line)               # 소제목 꼴 (체계 v8.193)
        if got:
            if not got[1]:                   # 철회 — 지우지 않고 남긴 것이다
                out.append(got[0])
            continue
        if not line.startswith("|") or line.count("|") < 4:
            continue
        head = line.split("|")[1].strip()
        if head.startswith("~~"):          # 철회 — 지우지 않고 남긴 것이다
            continue
        m = REQ_ID.search(head)
        if m:
            out.append(m.group(0))
    return out


SCENARIO_HEAD = re.compile(r"^#{2,4}\s+(OC-\d+)")


def _scenarios(root: Path, docs_dir: Path) -> list:
    """`OCD` 의 운용 시나리오 ID — 절 제목이 정의처다 (체계 §4.2).

    🔴 취소선은 뺀다 — 없어진 시나리오는 ID 를 지우지 않고 남긴다([doc-ocd §8]<!--r359804971088-->).
    """
    # 🔴 파일 «이름» 을 박지 않는다 (2026-09-06) — 진입점은 선언이 정한다.
    #    2026-09-06 에 `SyRS` 만 고치고 이 세 줄 위를 안 봤다.
    # 🔴 진입 파일 «하나» 만 읽지 않는다 — 나뉜 `OCD` 는 정의가 조각에 있다([DD-RM-87]<!--r448901216770-->).
    out = []
    for doc in ocd_docs(root, docs_dir):
        for i, line in enumerate(doc.lines):
            if doc.in_fence[i] or "~~" in line:
                continue
            m = SCENARIO_HEAD.match(line)
            if m:
                out.append(m.group(1))
    return out


def _market_reqs(root: Path, docs_dir: Path) -> list:
    """`MRS` 의 «살아 있는» 시장 요구 ID — 절 제목이 정의처다 ([체계 §4.1]<!--r940905576882--> · `v8.208`).

    🔴 정의 규칙을 새로 짜지 않는다 — `검사 D53` 이 쓰는 `_trace_definition()` 을 그대로 부른다.
       표 첫 칸에서 거두던 종전 방식은 정의를 못 읽고 «인용» 을 항목으로 셌다(Q-310 · 2026-10-21 실측).
    🔴 취소선은 뺀다 — 철회한 요구는 ID 를 지우지 않고 남긴다([체계 §4.1]<!--r940905576882-->).
    """
    doc = entry_dirs(root, docs_dir).get(docs_dir / "MRS")
    if doc is None:
        return []
    out = []
    for i, line in enumerate(doc.lines):
        if doc.in_fence[i] or "~~" in line:
            continue
        m = TRACE_HEADING.match(line)
        d = _trace_definition("mrs", m.group(1)) if m else None
        if d:
            out.append(d[0])
    return list(dict.fromkeys(out))


def check_chain_gap(root: Path, docs_dir: Path) -> list:
    """D25 상위 항목이 사슬에서 «멎는다» (SR-52 · 2026-08-26 · 축 둘은 v8.145).

    축 셋을 한 코드로 본다 — 셋 다 «상위가 섰는데 받는 아래가 없다» 는 한 사실이다([SDD_RM §10.5]<!--r786231764031-->).
    여기서는 앞 둘을 보고, 셋째(`DD` → `feature_plan` 의 `implements`)는 `_design_gap` 이 본다.
      (1) `SR` → `SDD` 이행표
      (2) `OC` → `SyRS` 이행표
    🔴 침묵해야 하는 자리 — `boundary` · 철회 · `DD-` 미부여 · **상위 문서가 아예 없을 때**.
    """
    out: list = []
    scen = _scenarios(root, docs_dir)
    if scen:
        # 🔴 파일 «이름» 을 박지 않는다 (2026-09-06) — 진입점은 선언이 정한다.
        #    박아 두면 개명이 이 검사를 «오류 없이» 끈다.
        syrs = syrs_entry(root, docs_dir)
        taken = (upper_of(syrs, ("OC-",), root, docs_dir.name)
                 if syrs is not None else set())
        if taken:                                # 이행표가 없으면 `D10` 의 몫이다
            orphan = [x for x in dict.fromkeys(scen) if x not in taken]
            if orphan:
                ocd = ocd_entry(root, docs_dir)          # 지적은 진입 파일에 찍는다([DD-RM-87]<!--r448901216770-->)
                out.append(finding("D25.orphan_scenario", ocd.rel if ocd else 'documents/OCD', 1,
                                   DL.t("D25.orphan_scenario_fix"),
                                   n_orphan=len(orphan),
                                   v1=' · '.join(orphan)))
    reqs = _live_reqs(root, docs_dir)
    if not reqs:
        return out
    covered = set()
    for f in iter_docs(docs_dir):
        doc = load(f, root)
        if (doc.frontmatter.get("type") or "").strip() == "sdd":
            covered |= set(mapping_of(doc, root, docs_dir.name))
    boundary = _boundary_reqs(root, docs_dir)
    dead = [r for r in dict.fromkeys(reqs) if r not in covered and r not in boundary]
    if dead:
        sy = syrs_entry(root, docs_dir)
        out.append(finding("D25.requirement_not_in_design", sy.rel if sy else 'documents/SyRS', 1,
                           DL.t("D25.requirement_not_in_design_fix"),
                           n_dead=len(dead),
                           v1=' · '.join(dead)))
    out += _design_gap(root, docs_dir)
    return out


def _design_gap(root: Path, docs_dir: Path) -> list:
    """D25 셋째 축 — «설계 항목이 섰는데 받는 구현이 없다» (v8.209 · [SDD_RM §10.5]<!--r786231764031-->).

    🔴 **정본은 `feature_plan` 의 frontmatter `implements` 하나다** —
       `사슬집계 §4.3` 이 그렇게 정했다. `phase` 의 「상위」 행은 세지 «않는다»:
       정본이 둘이 되면 답이 갈리고, 어느 쪽이 옳은지 문서가 답하지 못한다.

    🔴 **선언이 하나도 없으면 통째로 침묵한다** — `Implementation/` 을 안 쓰는
       저장소가 있다. 울리면 «빈 선언» 을 유도하게 된다(`D12` 의 ID 접두와 같은 규율).

    🔴 **철회된 설계 항목은 세지 않는다** — `live_design_ids` 가 그 규칙을 갖는다.
    """
    items = live_design_ids(root, docs_dir)
    if not items:
        return []                              # `SDD` 가 없거나 항목이 안 붙은 저장소
    impl = docs_dir / "Implementation"
    claimed: set = set()
    saw_decl = False
    for f in impl.rglob("feature_plan.md") if impl.is_dir() else []:
        got = set(fm_list(load(f, root), "implements"))
        if got:
            saw_decl = True
            claimed |= got
    if not saw_decl:
        return []                              # 그 계열을 안 쓰는 저장소 — 조용하다
    dead = sorted(items - claimed, key=lambda x: (x[:-len(x.split("-")[-1])], int(x.split("-")[-1])))
    if not dead:
        return []
    ent = entry_dirs(root, docs_dir).get(docs_dir / "Implementation")
    where = ent.rel if ent else f"{docs_dir.name}/Implementation"
    return [finding("D25.design_item_unimplemented", where, 1, DL.t("D25.design_item_unimplemented_fix"),
                    n_dead=len(dead),
                    v1=' · '.join(dead))]


# ── D27 상위 항목 ID 가 실재하지 않는다 (체계 §5.6 · v8.145) ──────────
#   🔴 `D15` 와 축이 다르다 — 저쪽은 Tag 닻, 이쪽은 «추적 ID» 다.
#   🔴 상위 문서가 아예 없으면 조용하다 — 도구형에 `MRS` 가 없는 것이 정상이다.
DD_DECL = re.compile(r"DD-[A-Z]+-\d+")


def _known_ids(root: Path, docs_dir: Path) -> dict:
    """추적 ID 의 «정의처» 를 모은다 — 접두별 집합."""
    out = {"OC-": set(_scenarios(root, docs_dir)), "SR-": set(), "DD-": set()}
    # 🔴 진입점은 «선언» 이 정한다 (2026-09-06) · 진입 파일과 조각이 «모두» 정의처다 ([DD-RM-58]<!--r631566135488-->)
    for doc in syrs_docs(root, docs_dir):
        for i, line in enumerate(doc.lines):
            if doc.in_fence[i]:
                continue
            got = _syrs_head(line)                                  # 소제목 꼴 (v8.193)
            if got:
                out["SR-"].add(got[0])                              # 철회도 «실재» 다
                continue
            if not line.startswith("|") or line.count("|") < 3:
                continue
            out["SR-"] |= set(REQ_ID.findall(line.split("|")[1]))   # 철회도 «실재» 다
    # 🔴 `_section_ids` 를 쓰지 «않는다» — 저쪽은 «절 번호가 붙은» 제목만 키로 잡아
    #    번호 없는 제목의 ID 를 떨군다. 이 검사가 묻는 것은 «사슬이 탈 수 있나» 가 아니라
    #    «그 ID 가 문서에 있나» 다. 실측(2026-08-26): `DD-RM-16` 이 그 자리라 오탐이 났다.
    #    `type` 으로 «거르지도» 않는다 — 쪼갠 설계의 하위 파일은 `rule_file` 이라
    #    걸러 내면 그 파일이 정의한 ID 가 통째로 사라진다(실측: `DD-RM-*` 17건).
    #    자리는 `SDD/` 아래로 «위치» 가 정한다 ([체계 §4.4.1]<!--r750361799249-->).
    sdd_dir = docs_dir / "SDD"
    for g in sdd_dir.rglob("*.md") if sdd_dir.is_dir() else []:
        d = load(g, root)
        for i, line in enumerate(d.lines):
            if not d.in_fence[i] and line.startswith("#"):
                out["DD-"] |= set(DD_DECL.findall(line))
    return out



def live_design_ids(root: Path, docs_dir: Path) -> set:
    """«살아 있는» 설계 항목 ID — 철회(취소선)는 뺀다.

    🔴 `_known_ids` 와 축이 다르다 — 저쪽은 «그 ID 가 문서에 있나»(`D27` 의 물음)라
       철회된 것도 «실재» 로 세야 한다. 이쪽은 «사슬이 이어져야 하나» 다.
    🔴 `_live_reqs`·`_scenarios` 와 같은 규칙이다 — 취소선이면 뺀다.
       규칙을 두 벌로 두면 「끊김」의 뜻이 자리마다 갈린다(2026-08-28 · Q-152).
    """
    out: set = set()
    sdd = docs_dir / "SDD"
    for g in sdd.rglob("*.md") if sdd.is_dir() else []:
        d = load(g, root)
        for i, line in enumerate(d.lines):
            if d.in_fence[i] or not line.startswith("#") or "~~" in line:
                continue
            out |= set(DD_DECL.findall(line))
    return out

def check_dangling(root: Path, docs_dir: Path) -> list[Finding]:
    """D27 `implements` 나 이행표가 가리킨 상위 항목이 그 문서에 없다."""
    known = _known_ids(root, docs_dir)
    out: list[Finding] = []
    for f in iter_docs(docs_dir):
        doc = load(f, root)
        kind = (doc.frontmatter.get("type") or "").strip()
        if kind not in CHAIN_SERIES or doc.frozen_lines:
            continue
        pre = CHAIN_SERIES[kind][0]
        seen: set = set(fm_list(doc, "implements"))
        if kind in IMPL_TABLE_TYPES:
            seen |= upper_of(doc, pre, root, docs_dir.name)
        bad = []
        for x in sorted(seen):
            for k, pool in known.items():
                if not x.startswith(k) or not pool:      # 상위가 없으면 조용하다
                    continue
                if x not in pool:
                    bad.append(x)
        if bad:
            out.append(finding("D27.nonexistent_parent", doc.rel, 1, DL.t("D27.nonexistent_parent_fix"),
                               v1=' · '.join(bad[:MISMATCH_SHOW])))
    return out


# ── D26 시나리오 절이 규격 밖이다 ([체계 §4.2.1]<!--r405384134579--> · v8.145) ────────────
#   🔴 «절반만» 잰다 — 줄의 종류는 보지만 흐름 줄 «안» 의 갈래는 못 본다.
#      그 몫은 표면 검사 `O1` 이 갖는다 ([체계 §4.2.1]<!--r405384134579-->).
#   🔴 세는 단위는 «항목» 이다 — 라벨 하나가 이끄는 덩어리이고 «길이를 묻지 않는다»
#      (체계 v8.175). 그래서 여러 줄에 걸친 전제도 하나로 센다.
# 🔴 «흐름» 도 라벨이다 (2026-09-05 · 체계 `v8.178`) — 종전에는 번호 목록으로만
#    짐작해, 여섯 중 하나만 «이름이 없는» 항목이었다.
# 🔴 줄머리 낱말은 낱말표의 정의 밖 갈래가 갖는다(DD-RM-91 · SR-231) — 이름만 여기 둔다.
SCEN_MUST = ("line.scenario.actors", "line.scenario.trigger", "line.scenario.precondition",
             "line.scenario.flow", "line.scenario.when_off")
# 🔴 배경만 «꼴» 이 다르다 (v8.190) — 본문이 아니라 «읽기 전에 두는 틀» 이라
#    인용 블록으로 쓴다. 인용 표시가 없어도 받는다 — 있는데 «꼴» 로 거절하면
#    빠진 것과 구별이 안 된다. 꼴 판정은 표면 검사 `O1` 의 몫이다.
SCEN_CTX = "line.scenario.context"
SCEN_SKIP = ("line.scenario.case", "line.scenario.example")
#   항목이 시작되는 자리 — 위 일곱 라벨과 번호 매긴 흐름
def _bold(*names: str) -> tuple[str, ...]:
    """그 이름들의 받는 낱말을 굵은 줄머리 꼴(`**낱말**`)로."""
    return tuple(f"**{w}**" for n in names for w in SW.words(n))


def _scen_label() -> "re.Pattern":
    """항목이 시작되는 자리 — 줄머리 일곱과 번호 매긴 흐름(낱말은 표가 고른다)."""
    return re.compile(r"^(?:\*\*" + SW.alt(*SCEN_MUST, *SCEN_SKIP) + r"\*\*|\d+\.\s)")


def _scen_ctx() -> "re.Pattern":
    return re.compile(r"^>?\s*\*\*" + SW.alt(SCEN_CTX))


def _scen_skip_mask(body: list[str]) -> list[bool]:
    """`**case**:`·`**예시항목**:` 항목의 «범위» 를 True 로 칠한다.

    🔴 라벨부터 «다음 라벨 직전» 까지다 — 빈 줄은 항목을 끊지 않는다([체계 §4.2.1]<!--r405384134579-->).
       그 구간의 표·펜스는 규격이 허용한 것이라 검사에서 뺀다.
    """
    mask, cur = [], False
    label, skip = _scen_label(), _bold(*SCEN_SKIP)
    for line in body:
        if label.match(line):
            cur = line.startswith(skip)
        mask.append(cur)
    return mask


def check_scenario_form(doc: Doc) -> list[Finding]:
    """D26 시나리오 절에 «규격 밖 항목» 이 있거나 «필수 항목» 이 없다.

    🔴 «오류» 등급이다(체계 v8.176) — 필수 여섯은 있고 없음이라 판정이 아니다.
    🔴 「어떤 상황인가」는 v8.190 에 올랐다 — 나머지와 «꼴» 이 다르다(인용 블록).
    """
    if (doc.frontmatter.get("type") or "").strip() != "ocd" or doc.frozen_lines:
        return []
    heads = [i for i, l in enumerate(doc.lines)
             if not doc.in_fence[i] and SCENARIO_HEAD.match(l)]
    if not heads:
        return []
    end = next((i for i, l in enumerate(doc.lines)
                if STRICT_CHANGELOG.match(l)), len(doc.lines))
    bounds = [(a, b) for a, b in zip(heads, heads[1:] + [end])]
    out: list[Finding] = []
    for a, b in bounds:
        body = doc.lines[a:b]
        name = SCENARIO_HEAD.match(doc.lines[a]).group(1)
        skip = _scen_skip_mask(body)
        rows = sum(1 for i, l in enumerate(body)
                   if not skip[i] and not doc.in_fence[a + i] and l.startswith("|"))
        fences = sum(1 for i, l in enumerate(body)
                     if not skip[i] and re.match(r"^`{3,}", l))
        if rows or fences:
            out.append(finding("D26.unlabeled_table_fence", doc.rel, a + 1,
                               DL.t("D26.unlabeled_table_fence_fix"),
                               name=name,
                               rows=rows,
                               fences=fences))
        miss = [f"**{SW.written(n)}**" for n in SCEN_MUST
                if not any(l.startswith(_bold(n)) for l in body)]
        if not any(_scen_ctx().match(l) for l in body):
            miss.insert(0, f"**{SW.written(SCEN_CTX)}**")   # 차례대로 — 배경이 맨 앞이다
        if miss:
            out.append(finding("D26.missing_fields", doc.rel, a + 1, DL.t("D26.missing_fields_fix"),
                               name=name,
                               v1=' · '.join(miss)))
    return out


SYRS_MUST = ("line.requirement.requirement",)   # 낱말표 이름(DD-RM-91 · SR-231)
# 🔴 「검증」이 아니라 「근거」를 갖는 계열이 있다 — `boundary` 는 «왜 안 하나» 를 적는다.
#    한쪽만 요구하면 `§3` 이 통째로 걸려, 없는 검증 절차를 지어내게 만든다.
SYRS_EITHER = ("line.requirement.verification", "line.requirement.rationale")


def check_req_form(doc: Doc) -> list[Finding]:
    """D48 요구 소제목에 «필수 항목» 이 없다 (체계 v8.193).

    필수는 `**요구**` 하나이고, 그 다음은 `**검증**` 이거나 `**근거**` 다.

    🔴 «오류» 등급이다 — 필수 둘은 있고 없음이라 판정이 아니다(`검사 D26` 과 같은 선).
    🔴 **표 꼴은 대상이 아니다** — 아직 표로 적은 저장소가 있고, 그 꼴에서는
       열 자체가 항목이라 빠질 수가 없다. 옮긴 자리만 잰다.
    🔴 **철회는 건너뛴다** — 철회 항목에는 검증이 없는 것이 «정상» 이다.
       표 꼴에서 그 칸을 `—` 로 두던 것과 같다.
    """
    if (doc.frontmatter.get("type") or "").strip() != "syrs" or doc.frozen_lines:
        return []
    heads = [i for i, l in enumerate(doc.lines)
             if not doc.in_fence[i] and _syrs_head(l)]
    if not heads:
        return []
    end = next((i for i, l in enumerate(doc.lines) if STRICT_CHANGELOG.match(l)),
               len(doc.lines))
    heads = [i for i in heads if i < end]
    out: list[Finding] = []
    for a, b in zip(heads, heads[1:] + [end]):
        name, withdrawn = _syrs_head(doc.lines[a])
        if withdrawn:
            continue
        body = doc.lines[a:b]
        miss = [f"**{SW.written(n)}**" for n in SYRS_MUST
                if not any(l.startswith(_bold(n)) for l in body)]
        if not any(l.startswith(_bold(*SYRS_EITHER)) for l in body):
            miss.append(DL.t("check_docs.or").join(f"**{SW.written(n)}**" for n in SYRS_EITHER))
        if miss:
            out.append(finding("D48.missing_fields", doc.rel, a + 1, DL.t("D48.missing_fields_fix"),
                               name=name,
                               v1=' · '.join(miss)))
    return out


def check_req_table_form(doc: Doc) -> list[Finding]:
    """D50 요구를 «표 행» 으로 적었다 (체계 v8.207).

    요구 한 건은 **소제목 절**이다(체계 §4.3). `ID · 요구 · 검증` 3열은
    `v8.193`~`v8.206` 동안 함께 받았으나 `v8.207` 에 규격 밖이 됐다.

    🔴 «오류» 등급이다 — `검사 D48` 과 같은 선이다. 두 꼴이 함께 살면
       읽는 쪽이 «어느 쪽이 정본인가» 를 매번 되묻는다.
    🔴 **`§1`~`§3` 만 본다** — `§5 충족 현황`에도 첫 칸이 `SR-` 인 표가 있어
       문서 전체를 훑으면 그쪽이 걸린다(`_live_reqs()` 와 같은 경계다).
    🔴 **철회도 대상이다** — 표 꼴로 남은 철회 행은 옮길 때 함께 옮긴다.
       `검사 D48` 이 철회를 건너뛰는 것은 «검증이 없는 것이 정상» 이기 때문이고,
       이 검사가 묻는 것은 «꼴» 이라 축이 다르다.
    """
    if (doc.frontmatter.get("type") or "").strip() != "syrs" or doc.frozen_lines:
        return []
    lo = hi = None
    for i, line in enumerate(doc.lines):
        if doc.in_fence[i]:
            continue
        m = SYRS_REQ_SEC.match(line)
        if not m:
            continue
        if m.group(1) == "1" and lo is None:
            lo = i
        elif lo is not None and int(m.group(1)) >= 4:
            hi = i
            break
    if lo is None:
        return []
    out: list[Finding] = []
    for i in range(lo, hi or len(doc.lines)):
        line = doc.lines[i]
        if doc.in_fence[i] or not line.startswith("|") or line.count("|") < 4:
            continue
        head = line.split("|")[1].strip().strip("*").strip("~").strip("*")
        m = REQ_ID.match(head)
        if not m:
            continue
        out.append(finding("D50.requirement_as_table_row", doc.rel, i + 1,
                           DL.t("D50.requirement_as_table_row_fix"),
                           v1=m.group(0)))
    return out


def check_declaration_mismatch(root: Path, docs_dir: Path) -> list[Finding]:
    """D33 이행표와 설계의 `implements` 가 갈렸다 (`Q-174` · 2026-09-01).

    🔴 **어느 쪽이 옳은지 판정하지 않는다** — 다른 것만 알린다([SR-28] 의 경계).

    🔴 **왜 이 검사가 필요한가 — 어긋남이 «엉뚱한 문서» 로 나타난다.**
       `_chain_up()` 은 이행표를 훑되 그 설계의 `implements` 에 없는 요구를 **버린다**.
       그러면 사슬이 조용히 줄고, 그 결과가 `D13` 의 지적으로 **시험 문서**에 찍힌다.
       실증(2026-09-01): `rule_monitoring_design` 에서 `SR-17` 하나를 빼자
       사슬이 12 → 11 로 줄고 `Integration_Test.md` 에 「선언에만 있는 요구」가 떴다.

    🔴 **방향을 갈라 적는다** — 성격이 다르다.
       이행표에만 있으면 «사슬이 준다», 선언에만 있으면 «자리를 안 적었다» 다.

    🔴 침묵해야 하는 자리 둘 — 이행표가 없는 저장소(그 절 미도입) ·
       `boundary` 요구(이행표에 안 오르는 것이 정상이다).
       종전에는 «`mapping_of` 가 안 준다» 를 믿었으나 `decl_mapping` 은 거르지 않아
       `boundary` 요구가 한쪽에만 있으면 울었다 — 차집합에서 직접 뺀다
       (2026-11-12 `W4` · 감시 설계 [선언대조]<!--r743178289787-->).
    """
    out: list[Finding] = []
    boundary = _boundary_reqs(root, docs_dir)
    for f in sorted((docs_dir / "SDD").rglob("*.md")) if (docs_dir / "SDD").is_dir() else []:
        doc = load(f, root)
        if (doc.frontmatter.get("type") or "").strip() != "sdd":
            continue
        table = set(mapping_of(doc, root, docs_dir.name))
        if not table:
            continue                     # 이행표가 그 설계를 안 적었다 — 이 검사 밖이다
        reqs = {x for x in fm_list(doc, "implements") if REQ_ID.fullmatch(x)}
        gone = sorted(table - reqs - boundary)
        if gone:
            out.append(finding("D33.trace_table_only", doc.rel, doc.fm_end + 1,
                               DL.t("D33.trace_table_only_fix"),
                               v1=' · '.join(gone[:MISMATCH_SHOW])))
        extra = sorted(reqs - table - boundary)
        if extra:
            out.append(finding("D33.declaration_only", doc.rel, doc.fm_end + 1,
                               DL.t("D33.declaration_only_fix"),
                               v1=' · '.join(extra[:MISMATCH_SHOW])))
    return out


def check_decl_section_numbers(root: Path, docs: str = "documents") -> list[Finding]:
    """D56 이행 선언 «절» 칸의 보이는 번호가 열쇠의 지금 절 번호와 갈렸다 ([SDD_RM §10.10]<!--r475879152131--> · Q-317).

    🔴 «절» 칸도 두 벌이다 — 보이는 `§N` 과 열쇠. `_chain_up()` 은 보이는 `§N` 만 읽는데(`_fold()`),
       Tag 도구는 이 칸의 별명을 일부러 안 맞춘다([SDD_tag_tool §3.6]<!--r808002707771-->) —
       절 번호가 바뀌면 사슬이 «조용히» 틀어진다. 재현(2026-10-23 · git worktree): `§3.17` → `§3.99` 에서
       `SR-93` 이 엉뚱한 Feature 로 옮겨 갔고 다른 검사의 지적은 전후로 같았다.
    🔴 판독기는 `R3` 의 것을 그대로 쓴다 — `_keyed_numbers()` · `_anchor_heads()`.
       코드는 가른다: `R3` 는 «문서는 `--sync-refs` 가 고친다» 를 전제로 소스만 본다.
    🔴 선언 자리는 `_declaration()` 과 같은 경계다 — 소제목 번호가 `4.2` 인 구간의 셋째 칸.
    🔴 판정할 수 없으면 침묵한다 — 열쇠 없는 평문 `§N` · 번호 없는 제목의 닻 · 둘 이상의 번호에 걸린 닻.
    """
    f = root / docs / DECL_REL
    if not f.is_file():
        return []
    doc = load(f, root)
    heads = _anchor_heads(str(root))
    out: list[Finding] = []
    cur = None
    for i, line in enumerate(doc.lines):
        m = HEAD_SEC.match(line)
        if m:
            cur = m.group(1)
            continue
        if cur != DECL_SR or doc.in_fence[i] or not line.startswith("|") or line.count("|") < 4:
            continue
        cells = line.strip().strip("|").split("|")
        stale = []
        for shown, num, key, _ in _keyed_numbers(cells[2]):
            now = heads.get(key)
            if now and len(now) == 1 and now[0] != num:
                stale.append(DL.t("check_docs.stale_to_now", shown=shown, now=now[0]))
        if stale:
            out.append(finding("D56.stale_section_number", doc.rel, i + 1,
                               DL.t("D56.stale_section_number_fix"),
                               v1=' · '.join(stale[:MISMATCH_SHOW])))
    return out


DECL_BLANK = {"", "—", "-", "–"}          # «이행물» 이 «없다» 로 읽히는 꼴 (D67)
REQ_WORD = re.compile(r"\bSR-\d+\b")
STRIKE = re.compile(r"~~.*?~~")


def check_decl_blank_products(root: Path, docs: str = "documents") -> list[Finding]:
    """D67 이행 선언 행의 «이행물» 칸이 비었다 ([SDD_RM §10.12]<!--r888416594577--> · SR-216 · Q-443).

    🔴 선언 자리는 `D56` 과 같은 경계다 — 소제목 번호가 `4.2` 인 구간의 표 행.
       `_declaration()` 은 «이행물» 칸을 버리고 읽어 사슬 계산에 쓰므로, 그 판독기는 건드리지 않고 행을 따로 읽는다.
    🔴 «절» 칸이 «미충족» 이면 침묵한다 — 그 행의 «—» 는 규격이 보인 꼴이다.
    """
    f = root / docs / DECL_REL
    if not f.is_file():
        return []
    doc = load(f, root)
    out: list[Finding] = []
    cur = None
    for i, line in enumerate(doc.lines):
        m = HEAD_SEC.match(line)
        if m:
            cur = m.group(1)
            continue
        if cur != DECL_SR or doc.in_fence[i] or not line.startswith("|") or line.count("|") < 5:
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        reqs = REQ_WORD.findall(cells[0])
        if len(cells) < 4 or not reqs or any(w in cells[2] for w in SW.words("value.declaration.unmet")):
            continue
        if cells[3].strip("*` ") in DECL_BLANK:
            out.append(finding("D67.empty_deliverable_cell", doc.rel, i + 1,
                               DL.t("D67.empty_deliverable_cell_fix"),
                               v1=' · '.join(reqs[:MISMATCH_SHOW]),
                               v2=cells[1]))
    return out


def check_heading_reqs(root: Path, docs_dir: Path) -> list[Finding]:
    """D68 설계 항목 제목에 병기한 요구가 `implements` · 이행 선언에 없다 ([SDD_RM §10.13]<!--r573520322140--> · SR-216).

    🔴 `D33` 을 넓히지 않는다 — 새 코드여야 `CODE_SINCE` 로 판을 거른다(따르는 저장소가 판 전에 울지 않는다).
    🔴 짝 폴더 조각의 제목은 그 진입 파일의 것으로 센다 — 받는 요구의 정본(`implements`)이 진입 파일에 있다.
    🔴 침묵: 코드 펜스 · 취소선(`~~`) 안 · `boundary` 요구 · [Traceability §4.2]<!--r770347958625--> 에 그 설계 행이 하나도 없으면 이행 선언 쪽(`D33` 과 같은 선).
    """
    sdd = docs_dir / "SDD"
    if not sdd.is_dir():
        return []
    boundary = _boundary_reqs(root, docs_dir)
    out: list[Finding] = []
    for f in sorted(sdd.rglob("*.md")):
        doc = load(f, root)
        if (doc.frontmatter.get("type") or "").strip() != "sdd" or "implements" not in doc.frontmatter:
            continue
        files = [f] + (sorted((f.parent / f.stem).rglob("*.md")) if (f.parent / f.stem).is_dir() else [])
        heads: dict[str, tuple[str, int]] = {}
        for g in files:
            d = doc if g == f else load(g, root)
            for i, line in enumerate(d.lines):
                if d.in_fence[i] or not line.startswith("#"):
                    continue
                for r in REQ_WORD.findall(STRIKE.sub("", line)):
                    heads.setdefault(r, (d.rel, i + 1))
        impl = {x for x in fm_list(doc, "implements") if REQ_ID.fullmatch(x)}
        table = set(mapping_of(doc, root, docs_dir.name))
        for r in sorted(heads, key=lambda x: int(x[3:])):
            if r in boundary:
                continue
            miss = (["implements"] if r not in impl else []) + (["이행 선언"] if table and r not in table else [])
            if miss:
                rel, ln = heads[r]
                out.append(finding("D68.requirement_only_in_heading", doc.rel, doc.fm_end + 1,
                                   DL.t("D68.requirement_only_in_heading_fix"),
                                   r=r,
                                   v1=' · '.join(miss),
                                   rel=rel,
                                   ln=ln))
    return out


def check_chain_consistency(root: Path, docs_dir: Path) -> list[Finding]:
    """D13 시험의 «선언» 과 사슬 «계산값» 이 어긋난다 (`SR-42` · [SDD_RM §10]<!--r199281884634-->).

    🔴 **어느 쪽이 옳은지 판정하지 않는다** — 다른 것만 알린다(`SR-28` 의 경계).
    🔴 침묵해야 하는 자리가 셋이다([SDD_RM §10.2]<!--r819891945824-->) — `boundary` 요구 · 선언이 없는 항목 ·
       사슬이 애초에 없는 요구. 끊김은 `SR-52` 의 몫이고 이 검사는 «어긋남» 만 본다.
    """
    up = _chain_up(root, docs_dir)
    boundary = _boundary_reqs(root, docs_dir)
    out: list[Finding] = []
    for f in iter_docs(docs_dir):
        doc = load(f, root)
        if (doc.frontmatter.get("type") or "").strip() != "test":
            continue
        header = {x for x in fm_list(doc, "verifies") if REQ_ID.fullmatch(x)}
        declared = set(header)
        first_row: dict[str, int] = {}               # 요구 → 처음 나온 행 (D61)
        for i, line in enumerate(doc.lines, 1):
            m = IT_ROW.match(line)
            if m:
                for req in REQ_ID.findall(m.group(2)):
                    declared.add(req)
                    first_row.setdefault(req, i)
        # 🔴 D61 — 항목 표에만 있고 머리글에 없는 요구 ([DD-RM-71]<!--r407229113227--> · `SR-198`).
        #    판독기는 위 D13 것을 그대로 쓴다(두 벌로 읽지 않는다) · 머리글에만 있는 것은 «행이 아직 없다» 라 안 본다.
        #    `D13` 의 «사슬이 없으면 건너뜀» 보다 «앞» 이다 — 이 판정은 사슬과 무관하다.
        missing = sorted(set(first_row) - header, key=lambda r: (first_row[r], r))
        if missing:
            out.append(finding("D61.req_not_in_verifies", doc.rel, first_row[missing[0]],
                               DL.t("D61.req_not_in_verifies_fix"),
                               reqs=" · ".join(DL.t("D61.req_at", req=r, line=first_row[r])
                                               for r in missing[:MISMATCH_SHOW])))
        paths = fm_list(doc, "implements")
        computed: set = set()
        for p in paths:
            computed |= up.get(p, set())
        # 🔴 «Feature 축» 도 함께 본다 (2026-08-28 · 338차). 종전에는 «요구» 만 봤다.
        #    `implements` 는 문서 단위라 목록에 한 줄 더하면 사슬이 이어진 것으로 세어지는데,
        #    그 Feature 를 «도는 시험이 없어도» 아무도 몰랐다 — «거짓 이어짐» 이다.
        #    항목 표가 그 자리를 적으므로([체계 §4.7.1]<!--r735190863423-->) 둘을 맞댄다.
        in_rows: set = set()
        for line in doc.lines:
            if IT_ROW.match(line):
                in_rows |= {"Implementation/" + m
                            for m in feature_cell_re(root).findall(line)}
        if in_rows:                              # 안 적는 프로젝트에서는 조용하다
            ghost = sorted({str(p) for p in paths} - in_rows)
            if ghost:
                out.append(finding("D13.feature_without_running_test", doc.rel, 1,
                                   DL.t("D13.falsely_linked_chain"),
                                   v1=' · '.join(ghost[:MISMATCH_SHOW])))
        if not computed:
            continue                             # 사슬이 아직 없다 — `SR-52` 의 몫이다
        only_declared = sorted(declared - computed - boundary)
        # 🔴 «사슬에만 있는 요구» 는 보지 않는다 ([SDD_RM §10.2.1]<!--r936442499336-->) — 그것은 «시험이 아직 안 덮은 것»,
        #    곧 커버리지이고 `SR-52`(끊김)의 몫이다. 실측(2026-08-17)에서 그 방향이 3건 떴고
        #    셋 다 「시험 미작성」이었다 — 어긋남이 아니다.
        if only_declared:
            out.append(finding("D13.declared_only_requirement", doc.rel, 1,
                               DL.t("D13.not_traceable_by_chain"),
                               v1=' · '.join(only_declared)))
    return out


# ── D14 판 번호 ↔ 변경로그 ([체계 §5.1]<!--r682374265893-->) ──────────────────────────────
BODY_VER = re.compile(r"이 문서 v(\d+\.\d+)")   # 🔴 옛 `SELF_VERSION`(2026-08-02 제거)과
                                                 #    헷갈리지 않게 이름을 달리했다
LOG_VER = re.compile(r"_v(\d+\.\d+)[_.]")


def check_version_entries(root: Path, docs_dir: Path) -> list[Finding]:
    """D14 본문이 쓴 «판 번호» 에 변경로그가 없다 ([체계 §5.1]<!--r682374265893--> · 2026-08-17).

    🔴 방향은 하나다 — «본문 → 파일» 만 본다. 반대(*"파일은 있는데 본문에 판이 없다"*)는
       정상이다: 모든 변경이 본문에 판을 남기지는 않는다.
    🔴 `Changelog/` 폴더가 없는 계열은 조용하다 — 그쪽은 한 파일(`CHANGELOG.md`)에 모은다.
       판 번호를 안 쓰는 저장소에서도 조용하다(집합이 비면 차집합도 빈다).

    실측(2026-08-17): `v8.77`·`v8.79` 가 규격 본문에만 있고 파일이 없었다 —
    **작다고 느낀 「한 구절 추가」에서 빠졌다.**
    """
    out: list[Finding] = []
    for folder in sorted({p.parent for p in iter_docs(docs_dir, "Changelog") if p.is_dir()}):
        logs = {m.group(1) for f in (folder / "Changelog").glob("*.md")
                if (m := LOG_VER.search(f.name))}
        seen: dict = {}
        for f in sorted(folder.glob("*.md")):
            doc = load(f, root)
            for n, line in enumerate(doc.lines, 1):
                if doc.in_fence[n - 1]:
                    continue          # 🔴 코드 펜스 안은 «예시» 다 — 짝 문서의 가짜 판(`v3.2`)이 걸렸다
                for ver in BODY_VER.findall(line):
                    seen.setdefault(ver, f"{doc.rel}:{n}")
        for ver, where in sorted(seen.items()):
            if ver not in logs:
                out.append(finding("D14.edition_without_changelog", where.split(':')[0], int(where.split(':')[-1]),
                                   DL.t("D14.create_changelog"),
                                   ver=ver))
    return out


# ── D15 Tag 표기와 참조 무결성 ([체계 §5.3.1]<!--r813540782699-->) ─────────────────────────
# 규격대로 쓴 것 · 규격에서 «벗어난» 것을 함께 본다. 뒤엣것이 없으면
#   틀린 표기가 «Tag 가 아닌 글자» 로 읽혀 조용히 지나간다.
# 🔴 별명에 `[` 를 허용하지 않는다([체계 §5.3.1]<!--r813540782699--> · v8.106) — 허용하면 «바깥» 대괄호부터
#    잡아 `[체계 §5.6[검사목록]<!--r…-->](경로)` 를 통째로 삼킨다(2026-08-20 실사고 · 문서 44개).
# 🔴 경로는 «선택» 이다(v8.103) — 파일을 가리킬 때만 붙는다.
TAG_OK = re.compile(
    r"\[[^\[\]\n]+\](?:\([^)\n]*\))?<!--([tr])(\d{12,})-->")
TAG_BAD = re.compile(
    r"\[[^\[\]\n]+\](?:\([^)\n]*\))?<!--([tr])([0-9\-]{1,40})-->")


# 🔴 «볼드가 별명과 열쇠 사이에 낀» 형태 (2026-09-05 · `Q-209` 실측 2건).
#    `**[SR-75]**<!--r…-->` 는 화면에는 별명형으로 보이는데 `TAG` 가 «매치되지 않아»
#    `--sync-refs` 가 못 본다 — 사실상 평문형이다. **조용히 새는 갈래** 라 짚는다.
#    고치는 법은 강조를 열쇠 «밖» 으로 옮기는 것이다 — `**[SR-75]<!--r…-->**`.
TAG_WRAPPED = re.compile(
    r"\[[^\[\]\n]+\](\*{1,2}|_{1,2}|`)<!--[tr]\d{12,}-->")

# 🔴 «별명이 아예 없는» 평문형 (2026-09-12 · `Q-209` 마감 · [SDD_RM §13.2]<!--r847302615594--> 판정 11).
#    위 볼드 낌과 «같은 실패» 다 — `TAG` 가 매치되지 않아 `--sync-refs` 가 건너뛴다.
#    대상은 «밖 참조» 뿐이다 — 안의 열쇠 없음은 `검사 D22` 가 갖는다.
#    「대상」 기록 행에서는 평문형이 «규격» 이라 그 행을 먼저 뺀다([체계 §6.2.1]<!--r827212297369-->).
BARE_REF = re.compile(r"(?<!\])(?<!\))<!--r(\d{12,})-->")

# 🔴 판정 2 의 «문» — 참조 열쇠가 하나라도 있는 줄 ([SDD_RM §13.2]<!--r847302615594--> · Q-316 · 2026-10-23).
#    정상 Tag(`TAG_OK`)만 문으로 두면 깨진 링크가 «홀로» 놓인 줄이 문 앞에서 돌아간다 —
#    `--sync-refs` 가 인덱스를 밀어 만든 `[별명../경로.mdch.md)<!--r…-->` 가 그 꼴이다.
REF_KEY = re.compile(r"<!--r\d{12,}-->")

INLINE_SPAN = re.compile(r"`[^`\n]*`")   # 인라인 코드 span — 그 안은 «글자» 다


def _unbalanced(s: str) -> bool:
    """그 줄의 대괄호가 짝을 못 찾는가.

       (`](파일.md#앵커)` 처럼). 세면 오탐이 된다(2026-08-21).
    """
    s = INLINE_SPAN.sub("", s)
    d = 0
    for ch in s:
        if ch == "[":
            d += 1
        elif ch == "]":
            d -= 1
            if d < 0:
                return True
    return d != 0


# 🔴 `TAG_NEST` 를 2026-08-22 에 지웠다 — 부르는 곳이 «없었다».
#    그 판정은 `v8.111` 이 «자리» 로 옮겼다(`LINK_TEXT` + `TAG_OK`).
#    안 부르는 정규식을 고치면 «고쳤다는 착각» 만 남는다.
# 열쇠가 «두 번» 붙은 표기 — 한 자리에 주석이 둘이면 하나는 죽은 글자다
#   «같은 번호» 일 때만이다 — 다른 번호가 나란히 오는 것은 정상이다(실측 10건).
TAG_TWICE = re.compile(
    r"[\]\)]<!--[tr](\d{12,})-->"
    r"\[[^\[\]\n]+\](?:\([^)\n]*\))?<!--[tr]\1-->")
# 별명 → 번호 ([체계 §5.3.1]<!--r813540782699--> · v8.109 — 별명은 «겹칠 수 있다»)
#   이름을 `TAG_ALIAS` 로 두지 않는다 — 아래에 같은 이름이 있어 «덮인다».
TAG_ALIAS_KEY = re.compile(r"\[([^\[\]\n]+)\](?:\([^)\n]*\))?<!--[tr](\d{12,})-->")
# 링크의 «표시 글자» — `[…](` 의 대괄호 안. 한 겹 중첩까지 받는다
#   🔴 평평한 중첩 패턴으로 재면 «한 줄에 따로 있는» 정상 표기와 링크를 함께 삼킨다
#      (2026-08-21 실측 오탐). 링크를 먼저 떼고 그 «안» 만 본다.
LINK_TEXT = re.compile(r"\[((?:[^\[\]\n]|\[[^\[\]\n]*\])*)\]\(")
# 열쇠 «없는» `.md` 링크 — 판정 축이 목적지다 ([체계 §5.3.1]<!--r813540782699--> · v8.122)
PATHED_REF = re.compile(r"\]\([^)\n]*\)<!--r")   # 경로가 붙은 참조 — 별명이 아니다
PLAIN_MD_LINK = re.compile(r"\]\(([^)\n]+\.md)\)(?!<!--[tr]\d)")
TAG_DIRECTIVE = re.compile(r"<!--tag:([a-z_]+(?:,[a-z_]+)*)-->")


def strip_code_spans(line: str) -> str:
    """인라인 코드 span 을 «길이를 지키며» 지운다 — 자리 판정의 전처리.

    🔴 자리를 밀지 않는다 — 같은 길이의 공백으로 덮으므로 구간 인덱스가 원문과 같다.
    """
    return INLINE_SPAN.sub(lambda m: " " * len(m.group(0)), line)


def link_text_spans(line: str) -> list[tuple[int, int]]:
    """링크의 «표시 글자» 구간 `[시작, 끝)` — 자리 판정의 정본 ([체계 §5.3.1]<!--r813540782699--> · DD-TT-07).

    🔴 «재는 쪽» 과 «만드는 쪽» 이 같은 값을 봐야 한다 — `검사 D15` 와 `gen_tags` 다.
       사본을 두면 한쪽만 고쳐졌을 때 검사가 통과시킨 것을 도구가 막거나 그 반대가 된다.
    🔴 코드 span 안의 `[…](…)` 는 링크가 아니라 «글자» 다 — 먼저 지운다.
    """
    return [(m.start(1), m.end(1)) for m in LINK_TEXT.finditer(strip_code_spans(line))]


def directives(line: str) -> set[str]:
    """그 줄에 걸린 기계 지시 — 없으면 빈 집합 ([체계 §5.3.1]<!--r813540782699--> · v8.114)."""
    out: set[str] = set()
    for m in TAG_DIRECTIVE.finditer(line):
        for word in m.group(1).split(","):
            out.add(word)
    return out


# 🔴 지시 «바로 앞» 의 링크·별명 토큰 — 공백 없이 붙어야 인접이다 (Q-104).
DIRECTIVE_ADJ = re.compile(r"\[(?:[^\[\]\n]|\[[^\[\]\n]*\])*\](?:\([^)\n]*\))?\Z")
# 표에서는 닫는 파이프가 뒤에 와 «줄 맨끝» 이 될 수 없다 — 칸 끝이 같은 자리다(체계 v8.93).
DIRECTIVE_CELL_END = re.compile(r"[ \t]*\|")


def directive_spans(line: str, word: str) -> list[tuple[int, int]] | None:
    """그 지시가 걸리는 «범위» ([체계 §5.3.1]<!--r813540782699--> · Q-104).

    `None` = 줄 전체 · `[]` = 안 걸림 · `[(시작, 끝)…]` = 그 구간만.

    🔴 판정 순서가 곧 규칙이다 — 줄 끝 · 칸 끝 · 인접 · 미정의.
       앞의 둘이 «우선순위 최상» 이라 인접보다 «먼저» 본다.
    🔴 미정의는 «줄 전체» 로 받는다 — 역호환이 먼저다.
       경고를 내면 실물 3건이 그 자리에서 소음이 된다.
    """
    spans: list[tuple[int, int]] = []
    for m in TAG_DIRECTIVE.finditer(line):
        if word not in m.group(1).split(","):
            continue
        after = line[m.end():]
        before = line[:m.start()]
        # 🔴 «홀로 선 줄» 은 다음 요소를 가리킨다 ([체계 §5.3.1]<!--r813540782699--> · v8.191).
        #    앞뒤가 다 비었으면 「줄 전체」로 받아도 뜻이 없다 — 그 줄에 지시밖에 없다.
        #    🔴 이 갈래를 «줄 끝» 보다 먼저 본다 — 뒤에 두면 1 이 먼저 걸려 영영 안 돈다.
        if before.strip() == "" and after.strip() == "":
            return []                         # 그 줄에는 안 걸린다 — 소비자가 다음 블록을 본다
        if after.strip() == "" or DIRECTIVE_CELL_END.match(after):
            return None                       # 줄 끝 · 칸 끝
        # 🔴 백틱 «안» 은 인용이지 부착이 아니다 — 줄 전체로 받는다(역호환).
        #    종전 `directives()` 도 백틱을 안 보아 그 줄을 통째로 건너뛰었다.
        if any(s.start() <= m.start() < s.end() for s in INLINE_SPAN.finditer(line)):
            return None
        adj = DIRECTIVE_ADJ.search(line[:m.start()])
        if adj is None:
            return None                       # 미정의
        spans.append((adj.start(), adj.end()))
    return spans


def mask_spans(line: str, spans: list[tuple[int, int]]) -> str:
    """그 구간들을 «길이를 지키며» 가린다 (Q-104).

    🔴 자리를 밀지 않는다 — 같은 길이의 공백으로 덮으므로 인덱스가 원문과 같다.
    """
    if not spans:
        return line
    out = list(line)
    for a, b in spans:
        for k in range(a, min(b, len(out))):
            out[k] = " "
    return "".join(out)



# ── 저장소 «밖» 참조를 푸는 두 층 ([체계 §5.3.1]<!--r813540782699--> · ADR-DS-0026 · `검사 D37`) ──
#   🔴 `gen_tags` 를 부르지 «않는다» — 저쪽이 이 파일을 부르므로 순환이 된다.
#      읽는 일은 표 한 줄 파싱이라 여기서 다시 해도 두 벌이 되지 않는다.
_DICT_NUM = re.compile(r"^\|\s*[^|]+?\s*\|\s*`(\d{12,})`\s*\|")


EXTERNAL_CACHE_REL = ("documents", "Tag_external.md")   # 밖 이름 캐시 — `_external_index` 가 읽는 자리
PENDING_D37 = "D37.pending_no_cache"
PENDING_R3 = "R3.pending_no_cache"
PENDING_E3 = "E3.pending_no_cache"      # 경로가 끊긴 루트 밖 링크 — 밖 캐시가 없다([SR-275]<!--r797912766133-->)
PENDING_D65 = "D65.pending_no_cache"    # 같은 갈래를 `CLAUDE.md` 에서(DD-RM-76)
PENDING_NAMES = frozenset({PENDING_D37, PENDING_R3, PENDING_E3, PENDING_D65})
# 🔴 알림 — 세지 않는다 · 링크마다 한 줄 · hook 은 되먹이지 않는다([SDD_tag_tool §11.5]<!--r877519856652-->)
NOTICE_E3 = "E3.outside_repo"
NOTICE_D65 = "D65.outside_repo"
NOTICE_NAMES = frozenset({NOTICE_E3, NOTICE_D65})
QUIET_NAMES = PENDING_NAMES | NOTICE_NAMES


def _has_external_cache(root: Path) -> bool:
    """밖 캐시 «파일» 이 있나 — 비어 있어도 있으면 참이다(Q-373 · [SDD_tag_tool §11.5]<!--r877519856652-->)."""
    return Path(root).joinpath(*EXTERNAL_CACHE_REL).is_file()


def split_pending(findings: list[Finding]) -> tuple[list[Finding], list[Finding]]:
    """(세는 지적, 판정 보류와 알림) — 둘 다 실패에도 기준선에도 안 든다. 부르는 쪽이 `report_pending` 으로 낸다.

    🔴 모든 입구가 이것으로 거른다 — 전체 · `--file` · `--all-roots` · hook `H2` 의 한 파일 검사([SDD_tag_tool §11.5]<!--r877519856652-->).
    """
    live = [f for f in findings if f.name not in QUIET_NAMES]
    return live, [f for f in findings if f.name in QUIET_NAMES]


def report_pending(pending: list[Finding], file=None) -> None:
    """알림은 링크마다 한 줄 · 보류는 검사 코드마다 «판정 보류 N 건» 한 줄 — 번호마다 짚지 않는다.

    `file` — `--json` 이면 stderr 로 낸다(기계용 출력의 꼴을 바꾸지 않는다).
    """
    out = file or sys.stdout
    for f in pending:
        if f.name in NOTICE_NAMES:
            print(DL.t("check_docs.outside_repo_notice", path=f.path, line=f.line, message=f.message), file=out)
    by_code: dict[str, int] = {}
    for f in pending:
        if f.name in PENDING_NAMES:
            by_code[f.code] = by_code.get(f.code, 0) + 1
    for code, n in sorted(by_code.items()):
        print(DL.t("check_docs.pending_no_cache", code=code, count=n, cache="/".join(EXTERNAL_CACHE_REL)), file=out)


def _external_index(root: Path) -> set:
    """밖에서 풀리는 번호 — 1층 규격 사전 + 2층 캐시(층을 합친 집합 — «풀리나» 만 묻는 자리가 쓴다).

    🔴 «어느 층에서» 풀렸나가 갈래를 정하는 자리(`judge_link`)는 이것을 쓰지 않는다 — `_external_layers` 를 쓴다.
    """
    spec, cache = _external_layers(str(root))
    return set(spec) | set(cache)


_LAYER_CACHE: dict = {}


def _external_layers(root_str: str) -> tuple[frozenset, dict]:
    """(1층 규격 사전 번호, 2층 캐시 번호 → 출처) — 실행 안에서는 루트마다 한 번 짓는다([SDD_tag_tool §11.5]<!--r877519856652-->).

    🔴 1층은 «도구 자기 자리» 에서 얻는다 — 설정을 두지 않는다([SR-84]).
       그 저장소가 없으면 이 파일 자체가 없으므로 «없을 때» 를 다루지 않는다.
    🔴 실행 밖(시험이 함수를 바로 부를 때)에서는 매번 읽는다 — 그 사이 캐시 파일이 생길 수 있다.
    """
    if _CACHE_ON and root_str in _LAYER_CACHE:
        return _LAYER_CACHE[root_str]
    spec_nums: set = set()
    cache: dict = {}
    spec = Path(__file__).resolve().parent.parent / "documents" / "Tag.md"
    for src, is_spec in ((spec, True), (Path(root_str).joinpath(*EXTERNAL_CACHE_REL), False)):
        if not src.is_file():
            continue
        try:
            text = src.read_bytes().decode("utf-8")
        except OSError:
            continue
        for line in text.replace(chr(13) + chr(10), chr(10)).split(chr(10)):
            m = _DICT_NUM.match(line)
            if not m:
                continue
            if is_spec:
                spec_nums.add(m.group(1))
            else:
                cells = [c.strip() for c in line.strip().strip("|").split("|")]
                cache[m.group(1)] = cells[2] if len(cells) > 2 else ""   # 별명 | 번호 | 출처 | 파일 | 절
    got = (frozenset(spec_nums), cache)
    if _CACHE_ON:
        _LAYER_CACHE[root_str] = got
    return got


SECRET_REF = re.compile(r"\]\(([^)\s]+)\)<!--r(\d{12,})-->")   # 경로가 붙은 참조 — 경로로 비밀을 가른다


def check_secret_policy(root: Path, docs_dir: Path) -> list[Finding]:
    """D57 · D58 · D59 비밀 등급 정책 ([DD-RM-63]<!--r573048126142--> · DD-RM-63).

    D57 오류 — 한 등급이 «커밋 안 함» 과 «내보냄» 을 함께 갖는다(정책 안의 모순).
    D58 오류 — «커밋 안 함» 등급 폴더의 파일이 추적 대상이다(`git ls-files`).
    D59 경고 — 그 등급 폴더가 무시 규칙 밖이다(`git check-ignore`) — SR-158 이 서 있는지 잰다.

    🔴 정책 문서가 없으면 침묵한다 — 어느 등급이 «커밋 안 함» 인지 알 수 없다.
    🔴 git 밖이면 D58 · D59 를 건너뛰고 «왜» 를 밝힌다(SR-68) — 침묵은 통과와 구별되지 않는다.
    🔴 D58 과 D59 를 한 코드에 두지 않는다 — 등급은 코드마다 하나다(`is_error_code`).
    """
    policy = read_policy(docs_dir)
    if not policy:
        return []
    pfile = docs_dir / "secret" / "policy.md"
    prel = pfile.relative_to(root).as_posix()
    lines = pfile.read_bytes().decode("utf-8", "replace").splitlines()
    out: list[Finding] = []
    for grade, g in sorted(policy.items()):
        if g.commit is False and g.export:
            at = next((n for n, ln in enumerate(lines, 1) if f"`{grade}`" in ln), 1)
            out.append(finding("D57.uncommitted_grade_exported", prel, at,
                               DL.t("D57.uncommitted_grade_exported_fix"),
                               grade=grade))
    closed = sorted(grade for grade, g in policy.items() if g.commit is False)
    if not closed:
        return out
    inside = subprocess.run(["git", "rev-parse", "--is-inside-work-tree"], cwd=str(root),
                            capture_output=True, text=True)
    if inside.returncode != 0 or inside.stdout.strip() != "true":
        print(DL.t("check_docs.secret_skip", grades=" · ".join(closed)))
        return out
    for grade in closed:
        frel = (docs_dir / "secret" / grade).relative_to(root).as_posix()
        tracked = subprocess.run(["git", "-c", "core.quotepath=false", "ls-files", "-z", "--", frel],
                                 cwd=str(root), capture_output=True, text=True)
        for t in sorted(x for x in tracked.stdout.split("\0") if x):
            out.append(finding("D58.uncommitted_grade_tracked", t, 1,
                               DL.t("D58.uncommitted_grade_tracked_fix"),
                               grade=grade))
        ignored = subprocess.run(["git", "check-ignore", "-q", "--", frel + "/"],
                                 cwd=str(root), capture_output=True)
        if ignored.returncode == 1:
            out.append(finding("D59.uncommitted_grade_not_ignored", frel, 1,
                               DL.t("D59.uncommitted_grade_not_ignored_fix", frel=frel),
                               grade=grade))
    return out


def _secret_ref_anchor(rel: str, line: int, num: str, dest: Path) -> list[Finding]:
    """비밀 참조의 대상이 «있을 때만» 닻을 잰다 — 없으면 의도된 부재다 ([DD-RM-62]<!--r524222906977-->)."""
    if not dest.is_file():
        return []
    try:
        text = dest.read_bytes().decode("utf-8", "replace")
    except OSError:
        return []
    if f"<!--t{num}-->" in text or re.search(rf"^tag:\s*t{num}\s*$", text, re.M):
        return []
    return [finding("D15.private_anchor_missing", rel, line, DL.t("D15.private_anchor_lookup"), num=num)]


def check_tags(root: Path, docs_dir: Path,
               deploy_root: Path | None = None,
               axis_dirs: tuple[str, ...] = ()) -> list[Finding]:
    """D15 Tag 표기가 규격 밖이거나 참조가 닻을 못 찾는다 ([체계 §5.3.1]<!--r813540782699--> · 2026-08-18).

    🔴 «사전이 최신인가» 와 «생성기가 고칠 몫이 남았나»(파일 닻 · 링크 열쇠 · DD-TT-15)는 보지 않는다 —
       `check_all` 10단계(`gen_tags.py --check`)의 몫이다. 두 곳에서 같은 것을 재면 한쪽만 고쳤을 때 갈라진다(체계 §5.3).
    🔴 코드 펜스 안은 «예시» 다 — 체계 문서가 자기 규격을 적는다.
    """
    out: list[Finding] = []
    anchors: dict[str, list[str]] = {}
    refs: list[tuple[str, str, int]] = []
    plain_refs: list[tuple[str, str, int]] = []   # 별명 없는 참조 — 밖의 것만 판정한다(판정 11)
    by_alias: dict[str, set] = {}       # 별명 → 번호 집합 (v8.109 — 겹치면 «알린다»)
    # 🔴 닻과 참조가 «다른 축» 에 있을 수 있다 — `skills/` 의 참조가 `documents/` 의 닻을 본다.
    #    닻만 따로 한 번 더 훑는다. 안 그러면 그 축에서 참조 전량이 «닻이 없다» 로 보고된다
    #    (2026-08-18 실측 127건). 참조는 이 축만 본다 — 두 번 세지 않기 위해서다.
    _home_name, _extra_names = anchor_dirs(root)
    home = root / _home_name
    # 🔴 닻은 `documents/` 밖에도 있다 — `WP`(작업 원칙)의 집은 `profiles/` 다([체계 §5.3.1]<!--r813540782699--> · v8.92).
    #    여기 넣지 않으면 그 ID 를 가리키는 참조 «전량» 이 「닻이 없다」로 보고된다.
    extra_anchor_dirs = [root / d for d in _extra_names]
    # 🔴 «본 파일» 을 적어 둔다 — 판정 축과 보충 축이 겹칠 수 있다(2026-08-21).
    #    `--docs profiles` 처럼 판정 축이 보충 축과 같으면 그 폴더를 두 번 훑어
    #    닻이 저마다 «2곳에 있다» 로 뜬다(실측 오탐 33건). 폴더 비교로는 모자라다 —
    #    한쪽이 다른 쪽 «안» 에 있을 수도 있어 파일 단위로 센다.
    seen: set = set()
    # 🔴 닻이 사는 자리 가운데 «자기 축이 없는» 것은 «주» 축이 맡는다 (SR-64 · DD-RM-12).
    #    `profiles/` 는 `--docs` 로 열리는 축이 없어 지금까지 판정을 못 받았다 —
    #    결함을 넷 심어 보니 넷 다 통과했다(2026-08-21).
    #    🔴 «모든» 축에 붙이지 않는다 — 축마다 기준선이 따로여서 같은 위반이
    #       3단계·6단계·7단계에 세 번 뜬다. 한 자리는 «한 번만» 판정받는다.
    #    🔴 축을 «여는» 것과 다르다 — 넓어지는 것은 이 검사뿐이고 서식 검사는 따라오지
    #       않는다(ADR-0019). 배포 조각은 frontmatter 규격이 맞지 않는다(ADR-0015).
    #    🔴 «자기 축이 열린» 자리는 뺀다 (2026-09-02 · Q-200 · ADR-0035).
    #       `profiles/` 가 `check_all` 14단계를 얻자 같은 D15 가 두 축에서 떴다
    #       (실측: 결함 하나 → 3단계 1건 · 14단계 1건). 축마다 기준선이 따로라
    #       굳히면 두 곳에 남는다. 목록은 `check_all` 이 자기 CHECKS 에서 뽑아 준다 —
    #       여기 리터럴로 두면 축을 열고 닫을 때 두 벌이 갈라진다.
    #    🔴 파일 칸도 폴더 칸과 같이 맡는다 (2026-09-15 · Q-261 · [SDD_RM §13.3.1]<!--r196456795896-->).
    judged = [docs_dir]
    is_main = resolved(docs_dir) == resolved(home) or not home.is_dir()
    if is_main:
        judged += [d for d in extra_anchor_dirs
                   if anchor_spot_files(d) and d.name not in axis_dirs]
    # 🔴 «파일 닻» 은 frontmatter 에 산다 ([체계 §5.3.1]<!--r813540782699--> · ADR-DS-0021).
    #    본문만 훑으면 그 번호를 가리키는 참조가 통째로 «닻이 없다» 로 보고된다.
    #    `Tag.md` 도 담는다 — 본문은 건너뛰지만 그 파일 «자신» 은 가리킴의 대상이다.
    FM_ANCHOR = re.compile(r"^t(\d{12,})$")

    anchored: set = set()          # 닻을 «가진» 파일 — 목적지 판정의 사전이다

    def _fm_anchors(where: list) -> None:
        # 🔴 «파일» 단위로 거른다 — 판정 축과 보충 축이 같은 폴더일 수 있어
        #    폴더 비교로는 모자라다. 한 자리는 «한 번만» 센다(2026-08-21 선례).
        picked: set = set()
        for f in [x for d in where for x in anchor_spot_files(d)]:
            if resolved(f) in picked:
                continue
            picked.add(resolved(f))
            d = load(f, root)
            m = FM_ANCHOR.match(str(d.frontmatter.get("tag", "")).strip())
            if m:
                anchors.setdefault(m.group(1), []).append(f"{d.rel}:1")
                anchored.add(resolved(f))

    _fm_anchors(judged + [home] + extra_anchor_dirs)

    for f in [x for d in judged for x in anchor_spot_files(d)]:
        if f.name == "Tag.md" or resolved(f) in seen:
            continue
        seen.add(resolved(f))
        doc = load(f, root)
        for i, line in enumerate(doc.lines, 1):
            if doc.in_fence[i - 1]:
                continue
            # 🔴 사람이 «보지 마라» 고 적었다 ([체계 §5.3.1]<!--r813540782699--> · v8.114).
            #    닻·참조 수집까지 건너뛴다 — 일부러 틀린 예가 사전을 더럽히면 안 된다.
            _sp = directive_spans(line, "no_check")
            if _sp is None:
                continue                  # 줄 끝·칸 끝·미정의 — 줄 전체
            line = mask_spans(line, _sp)  # 인접 — 그 구간만 가린다
            # 🔴 별명에 `[` 가 든 표기 — 링크를 삼킨다(v8.106)
            # 🔴 «괄호 균형» 으로 잰다 — 중첩 패턴으로 재면 링크의 표시 글자 안에 든
            #    정상 표기를 함께 잡는다(2026-08-21 실측 오탐 47/63).
            #    표기가 있는 줄에서 `[` 가 짝을 못 찾으면 그것이 자국이다.
            # 🔴 문은 «정상 Tag 또는 참조 열쇠» 다 (Q-316) — 홀로 깨진 링크는 정상 Tag 가 없다.
            if (TAG_OK.search(line) or REF_KEY.search(line)) and _unbalanced(line):
                out.append(finding("D15.unclosed_bracket_key", doc.rel, i, DL.t("D15.old_auto_attach_trace")))
            # 🔴 열쇠가 두 번 붙은 표기 — 하나는 죽은 글자다
            for m in TAG_TWICE.finditer(line):
                out.append(finding("D15.key_attached_twice", doc.rel, i, DL.t("D15.remove_first_comment")))
            # 🔴 링크의 «표시 글자» 안에 Tag 를 넣지 않는다 ([체계 §5.3.1]<!--r813540782699--> · v8.111)
            #    괄호가 균형을 이루어 렌더는 깨지지 않는다 — 그래서 «자리» 로 잰다.
            #    박제는 면제한다 — 고칠 수 없는 자리라 경고가 영구히 남는다([체계 §6.4]<!--r612884306329-->).
            # 🔴 «생성 색인» 은 면제하지 «않는다» ([체계 §5.3.1]<!--r813540782699--> · v8.128).
            #    종전 근거는 *"원본이 박제라 못 고친다"* 였는데 「대상」 열에만 맞았다 —
            #    제목 열은 생성기가 «만드는» 값이라 고칠 자리가 생성기 안에 있다.
            #    파일 단위 면제라 사람이 고칠 수 있는 머리글 표까지 함께 덮였다.
            #    실측: 그 사이 제목 열 168행이 열쇠 없이 쌓였고 아무도 몰랐다(2026-08-24).
            # 🔴 박제 · 누적 문서를 건너뛰는 것은 손으로 고칠 자리가 아니라서다 — 기계 몫(닻 · 열쇠)은
            #    «Tag 사전» 단계가 잰다(`gen_tags --check` · DD-TT-15 · [링크보수]<!--r827212297369-->(체계 §6.2.1<!--r827212297369-->)).
            #    이 면제를 «아무도 안 잰다» 로 읽으면 박제 문서의 열쇠 없는 링크가 다시 빈틈이 된다.
            if not doc.frozen_lines:
                # 🔴 인라인 코드 span 안은 «글자» 다 — 규격 문서가 옛 표기를 본보기로 적는다
                #    ([체계 §5.3.1]<!--r813540782699--> · v8.95). 안 거르면 그 본보기가 위반으로 잡힌다.
                bare = strip_code_spans(line)
                # 🔴 「대상」 기록 행은 «평문형이 규격» 이다 — 그때의 사실이라 갱신하지 않는다.
                #    `--sync-refs` 가 쓰는 것과 «같은 판정» 이다(사본을 두면 갈라진다).
                if not RECORD_ROW.match(line.strip()):
                    # 판정 10 이 이미 무는 자리는 «두 번» 울지 않는다 — 신호가 갉힌다.
                    _wr = [(w.start(), w.end()) for w in TAG_WRAPPED.finditer(bare)]
                    for m in BARE_REF.finditer(bare):
                        if any(a <= m.start() < b for a, b in _wr):
                            continue
                        plain_refs.append((m.group(1), doc.rel, i))
                for a, b in link_text_spans(line):
                    if TAG_OK.search(bare[a:b]):
                        out.append(finding("D15.tag_in_link_text", doc.rel, i, DL.t("D15.key_outside_link")))
                # 🔴 판정 축은 «목적지» 다 ([체계 §5.3.1]<!--r813540782699--> · v8.122).
                #    종전의 「표지 낱말 + §번호」는 표기의 «모양» 을 재어,
                #    문서명을 백틱으로 감싸면 그대로 빠져나갔다(실측 19건).
                #    목적지는 링크가 이미 담은 «사실» 이라 표기와 무관하다.
                #    🔴 닻이 «없는» 목적지는 대상이 아니다 — 그것이 규격상 «바닥» 이다
                #       (폴더 · 비-`.md` · 저장소 밖 · 배포 자산).
                for m in PLAIN_MD_LINK.finditer(bare):
                    tgt = resolved(doc.path.parent / m.group(1).split("#")[0])
                    if tgt in anchored:
                        out.append(finding("D15.md_link_without_key", doc.rel, i, DL.t("D15.write_with_key")))
            # 🔴 «경로가 붙은 참조» 는 별명을 주장하지 않는다 ([체계 §5.3.1]<!--r813540782699--> · v8.122).
            #    파일 닻은 별명을 갖지 않으므로, 그 자리의 표시 글자는 «관계어» 다 —
            #    `경위`·`계획서`·`진척` 처럼 그 링크가 무슨 역할인지 말할 뿐이다.
            #    세면 관계어마다 「번호 여럿」이 떠 알림이 죽는다(실측 146건).
            for m in TAG_ALIAS_KEY.finditer(line):
                if PATHED_REF.search(m.group(0)):
                    continue
                # 🔴 앞머리 빈 별명(`[§N]`)은 세지 않는다 (2026-09-14 · [SDD_RM §13.2]<!--r847302615594--> · SR-117) —
                #    문서마다 «자기» 절을 가리키므로 번호 여럿이 규격이다. 세면 규격 꼴을 쓸수록 알림이 는다.
                if m.group(1).startswith("§"):
                    continue
                by_alias.setdefault(m.group(1), set()).add(m.group(2))
            ok = {(m.group(1), m.group(2)) for m in TAG_OK.finditer(line)}
            # 🔴 비밀 참조는 사전으로 풀지 않는다 ([DD-RM-62]<!--r524222906977--> · DD-RM-62) —
            #    비밀 문서의 닻은 사전에 없다. 대상이 있으면 그 파일 하나만 열고, 없으면 침묵한다.
            secret = {num: dest for href, num in SECRET_REF.findall(line)
                      if (dest := _secret_dest(doc, href, root, home))}
            for m in TAG_BAD.finditer(line):
                kind, num = m.group(1), m.group(2)
                if (kind, num) in ok:
                    if kind == "t":
                        anchors.setdefault(num, []).append(f"{doc.rel}:{i}")
                    elif num in secret:
                        out += _secret_ref_anchor(doc.rel, i, num, secret[num])
                    else:
                        refs.append((num, doc.rel, i))
                    continue
                why = (DL.t("D15.hyphen_why") if "-" in num
                       else DL.t("D15.short_number_why", digits=len(num)))
                out.append(finding("D15.tag_out_of_spec", doc.rel, i, why, kind=kind, num=num))
            for m in TAG_WRAPPED.finditer(line):
                out.append(finding("D15.text_between_alias_and_key", doc.rel, i,
                                   DL.t("D15.move_emphasis_outside"),
                                   v1=m.group(1)))
    # 🔴 보충 축은 «판정보다 먼저» 훑는다 (2026-08-21).
    #    종전에는 닻 중복·별명 판정이 «끝난 뒤» 담겨, 축을 걸친 닻 중복이 통째로
    #    빠져나갔다 — 미해소 판정만 이 뒤에 있어 그것 하나만 축을 넘고 있었다.
    for base in [d for d in (*extra_anchor_dirs, home) if d.is_dir()]:
        for f in iter_docs(base):
            if f.name == "Tag.md" or resolved(f) in seen:
                continue                       # 판정 축에서 이미 봤다 — 두 번 세지 않는다
            seen.add(resolved(f))
            doc = load(f, root)
            for i, line in enumerate(doc.lines, 1):
                if doc.in_fence[i - 1]:
                    continue
                for m in TAG_OK.finditer(line):
                    if m.group(1) == "t":
                        anchors.setdefault(m.group(2), []).append(f"{doc.rel}:{i}")
    # 🔴 «닻의 성질» 을 묻는 판정 둘은 «주» 축에서만 낸다 (2026-08-21).
    #    닻은 여러 자리에 살고 그 관계는 저장소 전체의 것이라, 축마다 내면 같은 위반이
    #    3단계·6단계에 두 번 뜬다 — 그 자리 중 어느 것도 그 축에 없는데도 그렇다.
    #    미해소 판정은 아래에 그대로 둔다 — 그것은 «그 축의 참조» 를 묻기 때문이다.
    # 🔴 «알림» 이다 — 위반이 아니다 ([체계 §5.3.1]<!--r813540782699--> · v8.109).
    #    별명은 겹칠 수 있고 가르는 것은 숨은 번호다. `subtree` 합류로 추적 ID 가
    #    충돌하는 것이 정상 상황이고, 그것을 가르라고 번호를 12자리로 둔 것이다
    #    (ADR-DS-0020). 둘이 같은 것을 뜻하는지는 맥락을 읽어야 갈리므로
    #    기계는 «자리만» 가리키고 판정은 사람·AI 가 한다(SR-56 · SR-59).
    if is_main:
        for alias, nums in sorted(by_alias.items()):
            if len(nums) > 1:
                out.append(finding("D15.alias_multiple_numbers", docs_dir.name, 1,
                                   DL.t("D15.overlap_not_violation", v1=' · '.join(sorted(nums))),
                                   alias=alias,
                                   n_nums=len(nums)))
        for num, places in sorted(anchors.items()):
            if len(places) > 1:
                out.append(finding("D15.duplicate_anchor", places[0].split(':')[0], int(places[0].split(':')[-1]),
                                   DL.t("D15.number_points_one_source", v1=' · '.join(places[1:])),
                                   num=num,
                                   n_places=len(places)))
    # 🔴 닻을 «하나도» 못 거뒀으면 해소를 판정하지 않는다 (SR-65 · DD-RM-13).
    #    닻이 0 이라는 것은 «다 없다» 가 아니라 «여기서는 안 보인다» 는 뜻일 때가 많다 —
    #    검사 축이 저장소 밖이면(session_handoff/) 닻이 사는 자리가 함께 오지 않는다.
    #    그때 판정하면 그 축의 참조가 «전량» 고아로 뜨고, 첫 목격자는 검사가 고장 난 줄 알고
    #    그 축을 끈다. 모르는 것을 아는 것처럼 보고하지 않는다(SR-28 과 같은 선).
    #    🔴 조건을 넓혀 늘 조용해지는 것도 결함이다 — 닻을 «하나라도» 거뒀으면 판정한다.
    #    🔴 «닻이 0 인가» 가 아니라 «거둘 자리가 있었나» 로 잰다. 앞엣것으로 재면
    #       닻을 아직 안 심은 저장소에서 오타 난 참조까지 함께 조용해진다.
    if [d for d in (home, *extra_anchor_dirs) if d.is_dir() or anchor_spot_files(d)]:
        # 🔴 «밖» 을 두 층으로 먼저 푼다 ([체계 §5.3.1]<!--r813540782699--> 「저장소 «밖» 참조」 · ADR-DS-0026).
        #    1층 규격 저장소는 도구와 함께 오므로 «없을 수 없다».
        #    2층 캐시는 있을 수도 없을 수도 있다 — 없으면 조용히 빈 dict 다.
        #    풀리면 «살아 있는 참조» 이므로 아무 지적도 내지 않는다.
        outside = _external_index(root)
        # 🔴 형제 루트가 «네째» 층이다 (v8.250 · [SR-131]<!--r504035265959-->) — `R3` 와 같은 층을 쓴다(`_resolvable_numbers`).
        sibling = _sibling_numbers(str(root))
        # 🔴 밖 캐시 «파일» 이 없으면 못 푼 번호를 하나씩 세지 않는다 — 보류로 돌려 부르는 쪽이 한 줄로 낸다
        #    (2026-12-01 · Q-373 · [SDD_tag_tool §11.5]<!--r877519856652-->). 캐시는 git 밖이라 깨끗한 clone 에는 없고,
        #    그러면 밖 번호와 정말 끊긴 번호를 가를 재료가 없다. 캐시가 있으면(비어 있어도) 그대로 번호마다 낸다.
        cache_ok = _has_external_cache(root)
        for num, rel, i in refs:
            if num in anchors or num in sibling or num in outside:
                continue
            out.append(finding("D37.unresolved_ref", rel, i, DL.t("D37.unresolved_ref_fix"), num=num) if cache_ok
                       else finding("D37.pending_no_cache", rel, i, num=num))
    elif refs:
        out.append(finding("D15.no_anchor_root", docs_dir.name, 1, DL.t("D15.run_from_anchor_root"),
                           n_refs=len(refs)))
    # 🔴 판정 11 — «밖» 참조가 별명 없이 적혔다 ([SDD_RM §13.2]<!--r847302615594--> · v8.212).
    #    안의 것은 대상이 아니다 — 그 자리는 `검사 D22` 가 갖는다.
    #    밖 판정은 «이 루트의 닻에 없다» 하나로 선다(경로는 규격상 안 붙는다).
    for num, rel, i in plain_refs:
        if num in anchors:
            continue
        out.append(finding("D15.external_ref_without_alias", rel, i, DL.t("D15.use_alias_form"), num=num))
    out += check_deploy_tags(root, deploy_root)
    return out


def check_deploy_tags(root: Path, deploy_root: Path | None) -> list[Finding]:
    """D15 배포된 자리에 «닻» 이 있다 ([SDD_RM §13]<!--r484801294454--> · DD-RM-11).

    🔴 «국소» 판정이다 — 저장소와 견주지 않는다. 배포본은 닻을 갖지 않는다는
       것이 요구(SR-61)이므로 그 파일 하나만으로 판정이 선다.
       교차로 재면 사본에만 «손으로» 적어 넣은 닻이 번호가 달라 빠져나간다.
    🔴 «후검증» 이다 — 배포가 이루어진 뒤 그 산출물을 잰다. 배포 전 자산은 대상이 아니다.
    🔴 비재귀다 — 아래는 남의 저장소다. 재귀하면 이 검사가 남의 문서를 판정한다.
    🔴 자리를 «하나 더» 연다 — 배포된 `skills/` 아래다 (2026-09-09 · [SDD_RM §16.3.2]<!--r927843897583--> · DD-RM-36).
       종전에는 배포 루트만 봐서 **skill 사본이 범위 밖**이었다. 재귀로 바꾸지 «않는다» —
       비재귀의 근거(남의 저장소)는 그대로 살리고 **아는 자리 하나를 더 훑는다**.
    """
    if deploy_root is None or not deploy_root.is_dir():
        return []                                  # 안 주거나 자리가 없으면 조용하다
    targets = sorted(deploy_root.glob("*.md"))     # 비재귀
    skills_dir = deploy_root / "skills"
    if skills_dir.is_dir():
        targets += sorted(skills_dir.rglob("*.md"))   # 배포된 skill 폴더 «만»
    out: list[Finding] = []
    for f in targets:
        try:
            # 🔴 배포 자리는 root «밖» 이라 relative_to 가 서지 않는다 — 자기 폴더 기준으로
            #    읽고 rel 만 저장소 기준으로 고쳐 «../» 가 보이게 한다([SDD_RM §13.7]<!--r887766361035-->).
            doc = load(f, deploy_root)
            doc.rel = os.path.relpath(f, root).replace("\\", "/")
        except OSError:
            continue                               # 읽을 수 없으면 건너뛴다 — 검사가 죽지 않는다
        for i, line in enumerate(doc.lines, 1):
            if doc.in_fence[i - 1]:
                continue
            for m in TAG_OK.finditer(line):
                if m.group(1) != "t":
                    continue                       # 참조(r)는 사본에서도 유효하다
                out.append(finding("D15.anchor_in_deployed_copy", doc.rel, i,
                                   DL.t("D15.original_in_source_asset"),
                                   v1=m.group(2)))
    return out


def check_code_registry(root: Path) -> list[Finding]:
    """D3 — 이 검사기가 내는 코드가 «전수 목록» 에서 빠졌다.

    🔴 파일이 없으면 조용히 건너뛴다 — 이 검사기는 다른 저장소에도 배포되고
       그쪽에는 skill 이 없다. 없는 것을 결함으로 보고하면 곧 무시된다.
    🔴 표의 «첫 칸» 만 본다. 본문에 코드가 나오는 것은 등재가 아니다.
       거짓 «음성» 은 나올 수 있어도 거짓 «양성» 은 드문 방향으로 잡았다.
    """
    codes = source_codes(root)
    out: list[Finding] = []
    if not codes:                       # 소스를 못 읽으면 판정하지 않는다
        return out
    order = [c for c in CODE_ORDER if c in codes] + sorted(codes - set(CODE_ORDER))

    # 🔴 코드 «안» 의 등재처가 먼저다 — 여기가 비면 종전 정본이 통째로 빈다.
    for name, have in _inline_registries():
        gap = [c for c in order if c not in have]
        if gap:
            out.append(finding("D3.missing_codes_in_registry", 'scripts/check_docs.py', 0,
                               DL.t("D3.add_to_all_registries"),
                               name=name,
                               n_gap=len(gap),
                               v1=' · '.join(gap)))

    for rel, label, mode in CODE_REGISTRIES:
        f = root / rel
        if not f.is_file():
            # 🔴 «없음» 에는 두 가지가 섞여 있다 (2026-08-05).
            #   (1) 다른 저장소라 애초에 그 문서가 없다 → 건너뛴다(원래 의도)
            #   (2) 이 저장소인데 파일이 옮겨지거나 이름이 바뀌었다 → 검사가 «조용히 꺼진다»
            #   부모 폴더의 존재로 가른다. 실사고: 04_공통형식.md → 04_format.md 개명 때
            #   코드 23종 등재 검사가 아무 말 없이 멈춰 있었다.
            if f.parent.is_dir():
                out.append(finding("D3.registry_file_missing", rel, 0, DL.t("D3.fix_registry_path"),
                                   label=label))
            continue
        try:
            lines = f.read_text(encoding="utf-8").splitlines()
        except OSError:
            continue
        found: set[str] = set()
        for line in lines:
            if mode == "cell1":
                if not line.lstrip().startswith("|") or line.count("|") < 2:
                    continue
                found |= set(CELL_CODE.findall(line.split("|")[1]))
            else:
                found |= _codes_in_line(line, codes)
        missing = [c for c in order if c not in found]
        if missing:
            out.append(finding("D3.missing_codes_in_label", rel, 0, DL.t("D3.add_to_all_registries"),
                               label=label,
                               n_missing=len(missing),
                               v1=' · '.join(missing)))
    return out


# ── D4 check_all «단계» 전수 목록 ──────────────────────────────
#   「목록이 낡는 것」의 둘째 자리다 — SyRS 가 SR-35 의 빈자리로 적어 둔 그것이다.
#   🔴 D3 와 다르다 — D3 는 검사 «코드»(W1·D2…)를 세고 이것은 «단계» 를 본다.
#      단계가 늘어도 D3 는 조용하다. 2026-08-09 에 5단계를 넣고 doc-work 가
#      「넷」에 멈춘 채 지나간 것이 그 침묵이다.
#   🔴 변경 계약(checker-to-skill)이 있어도 필요하다 — 계약은 «미커밋 변경» 만 보므로
#      이미 커밋된 낡음에는 영영 발화하지 않는다. 대조는 «현재 상태» 를 본다.
#   🔴 문서 전체가 아니라 «절 안» 만 본다 — doc-work 는 gen_work_task_index 를
#      색인 생성 절에서 이미 두 번 쓴다. 전체를 보면 그것이 등재로 읽혀 샌다.
STEP_REGISTRIES = (
    ("skills/doc-verify/SKILL.md", "## 1.", "doc-verify §1"),
    ("skills/doc-work/SKILL.md", "### 2.7", "doc-work §2.7"),
)


def _section_body(lines: list[str], marker: str) -> list[str] | None:
    """제목 표지로 절 하나를 잘라 낸다. 못 찾으면 None — 부르는 쪽이 «알린다»."""
    depth = len(marker) - len(marker.lstrip("#"))
    start = None
    for i, line in enumerate(lines):
        if line.startswith(marker):
            start = i + 1
            break
    if start is None:
        return None
    body: list[str] = []
    for line in lines[start:]:
        if line.startswith("#"):
            if len(line) - len(line.lstrip("#")) <= depth:
                break
        body.append(line)
    return body


# ── D36 한 줄에 닻이 여럿인데 접히지 않았다 ([체계 §5.3.1]<!--r813540782699--> 「다중 닻」 · ADR-DS-0025) ──
#   🔴 «검사 D15 와 축이 반대다» — 저쪽은 «한 번호가 두 자리»(겹친 닻)를 세고
#      이쪽은 «한 자리에 번호 둘» 을 센다. 낱말이 같아 한 검사로 묶으면 판정이 갈린다.
#   🔴 «규격 밖» 이라 우는 것이 아니다 — 규격 «안» 이되 통과 상태라, 굳었음을 알린다.
#   🔴 코드 펜스 안은 «예시» 다 — `검사 D14`·`D32` 와 같은 규율이다.
MULTI_ANCHOR = re.compile(r"\[[^\[\]\n]+\](?:\([^)\n]*\))?<!--t\d{12,}-->")


def check_multi_anchor(root: Path, docs_dir: Path) -> list[Finding]:
    """D36 한 줄에 닻이 둘 이상 남아 있다 — 합류가 남긴 통과 상태다."""
    out: list[Finding] = []
    for path in iter_docs(docs_dir):
        try:
            d = load(path, root)
        except Exception:
            continue
        if path.name == "Tag.md":
            continue                      # 사전은 생성물이다
        for i, line in enumerate(d.lines, 1):
            if d.in_fence[i - 1]:
                continue
            # 🔴 `no_check` 와 인라인 코드 안은 세지 않는다 (2026-11-12 `W4` · 사람의 답 «4 (가)» ·
            #    [SDD_RM §13.12]<!--r718614984227-->) — «예시 · 판정 밖» 을 밝힌 자리라 코드 펜스를 빼는 것과 같다.
            #    보충 닻 자리는 보지 않는다 — `D15` 와 범위가 다르다.
            quiet = directive_spans(line, "no_check")
            if quiet is None:
                continue
            line = mask_spans(re.sub(r"`[^`]*`", lambda m: " " * len(m.group(0)), line), quiet)
            hits = MULTI_ANCHOR.findall(line)
            if len(hits) < 2:
                continue
            out.append(finding("D36.unfused_anchors", d.rel, i, DL.t("D36.unfused_anchors_fix"),
                               n_hits=len(hits)))
    return out


# ── D32 폴더가 된 문서 안에서 절 번호가 겹쳤다 (체계 §4.15 · v8.161) ─────────
#   🔴 «문서 하나 = 절 번호 공간 하나» 다(Phase 308 · 체계 v8.327 — 종전 «폴더 하나»). 짝 폴더가 겹쳐도
#      맨 바깥 짝 폴더로 묶는다. 진입 파일은 세지 않는다 — 지도 제목이 조각 번호와 겹친다(실측 오탐 4).
#      조각을 열면 그 파일의 번호만 보여
#      다른 조각과 겹쳤는지는 «구조적으로» 안 보인다 — 열네 파일을 함께 펼쳐야 안다.
#   🔴 대상을 진입점이 «절 노드» 로 선언한 폴더의 조각으로 «좁히는 것» 이 이 검사의 전부다(v8.181 · `type` 을 보지 않는다). 문서마다 독립인
#      `Analysis/`·`Decisions/` 를 함께 세면 각 문서의 `§1`~`§7` 이 전부 걸려
#      실측 3건이 **1,248건**이 된다(2026-08-30).
#   🔴 코드 펜스 안은 «예시» 라 세지 않는다 — `검사 D14` 와 같은 규율이다.
SEC_TITLE = re.compile(r"^#{2,6}\s+§?(\d+(?:\.\d+)*)[\s.]")


def check_section_numbers(root: Path, docs_dir: Path) -> list[Finding]:
    """D32 «폴더가 된 문서» 안에서 한 절 번호를 둘 이상이 썼다 (체계 §4.15).

    🔴 «폴더» 로 묶는다 — 파일 하나로 보면 정상이라 아무도 못 본다.
    🔴 조각 하나뿐인 폴더도 본다 — 한 파일 «안» 의 중복이 실측 2건이었다.
    """
    groups: dict[str, list[tuple[str, str, int]]] = {}
    nodes = _node_folders(str(root), os.path.relpath(docs_dir, root))
    root_res = resolved(root)
    for path in iter_docs(docs_dir):
        try:
            d = load(path, root)
        except Exception:
            continue
        # 🔴 분모가 «선언» 으로 옮겨졌다 (v8.181 · ADR-DS-0028 판단 6).
        #    종전에는 `type: rule_file` 이 분모였는데, 그 값이 규칙서와 설계
        #    «두 종류» 를 덮고 있었다(실측 26건 = 13 + 13). 조각의 종류가
        #    제 것으로 돌아가면 이 검사가 눈을 감으므로 축을 바꿨다 —
        #    가르는 열쇠는 진입점 대응표의 첫 칸이 `§N` 꼴인가다.
        if not in_section_node(root, docs_dir, d):
            continue
        # 🔴 «문서 하나» 로 묶는다 (Phase 308) — 겹친 짝 폴더의 조각은 맨 바깥 짝 폴더와 한 무리다.
        #    폴더마다 묶으면 바깥 조각과 하위 조각이 같은 번호를 써도 못 본다.
        top = _doc_top(resolved((root / d.rel).parent), nodes)
        try:
            key = top.relative_to(root_res).as_posix()
        except ValueError:
            key = d.rel.rsplit("/", 1)[0]
        for i, line in enumerate(d.lines, 1):
            if d.in_fence[i - 1]:
                continue
            m = SEC_TITLE.match(line)
            if m:
                groups.setdefault(key, []).append((m.group(1), d.rel, i))
    out: list[Finding] = []
    for key, items in sorted(groups.items()):
        seen: dict[str, tuple[str, int]] = {}
        for num, rel, i in items:
            if num in seen:
                first = seen[num]
                out.append(finding("D32.duplicate_section_number", rel, i,
                                   DL.t("D32.duplicate_section_number_fix"),
                                   num=num,
                                   v1=first[0],
                                   v2=first[1]))
            else:
                seen[num] = (rel, i)
    return out


def check_step_registry(root: Path) -> list[Finding]:
    """D4 — `check_all` 의 단계가 skill 의 «그 절» 에서 빠졌다.

    🔴 단계 목록을 여기 베끼지 않는다 — 정본은 check_all.CHECKS 다.
       베끼면 이 검사기 자신이 「목록이 낡는 것」의 다음 사례가 된다.
    🔴 파일이 없으면 조용히 건너뛴다 — 다른 저장소에는 skills/ 가 없다.
       단 부모 폴더가 있으면 개명·이동으로 보고 알린다(D3 와 같은 규율).
    """
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    try:
        from check_all import CHECKS      # noqa: E402 — 단계 목록의 정본은 저쪽이다
    except ImportError:
        return []
    steps = [script for _, script, _ in CHECKS]

    out: list[Finding] = []
    for rel, marker, label in STEP_REGISTRIES:
        f = root / rel
        if not f.is_file():
            if f.parent.is_dir():
                out.append(finding("D4.registry_file_missing", rel, 0, DL.t("D4.fix_step_registry_path"),
                                   label=label))
            continue
        try:
            lines = f.read_text(encoding="utf-8").splitlines()
        except OSError:
            continue
        body = _section_body(lines, marker)
        if body is None:
            # 🔴 침묵하면 «등재됐다» 와 «검사가 꺼졌다» 가 같은 초록으로 보인다.
            #    D3 가 04_공통형식.md 개명 때 겪은 자리다.
            out.append(finding("D4.section_marker_not_found", rel, 0, DL.t("D4.fix_step_marker"),
                               label=label,
                               marker=marker))
            continue
        text = chr(10).join(body)
        # 🔴 «확장자를 뗀 이름» 으로 찾는다 (2026-08-13 실측으로 완화).
        #    [doc-verify §1]<!--r846239545048--> 은 앞의 셋을 `check_change_contract` 처럼 .py 없이 적는다.
        #    파일명 그대로 찾으면 «등재돼 있는데 빠졌다» 고 보고한다 — 거짓 양성이다.
        #    낡음은 이 완화로도 잡힌다 — 낡은 절에는 그 이름이 «아예» 없다.
        missing = [s for s in steps if Path(s).stem not in text]
        if missing:
            out.append(finding("D4.missing_steps", rel, 0, DL.t("D4.register_in_both_skills"),
                               label=label,
                               n_missing=len(missing),
                               v1=' · '.join(missing)))
    return out


# ── D41·D42 선언이 «없는 실물» 을 가리킨다 (`SR-96`·`SR-97` · [SDD_RM §14.4]<!--r202157233201-->) ──────
#   🔴 「없음」을 갈라 본다 (`SR-97`) — 그 축이 없으면 침묵하고, 부모 폴더가 있으면
#      알린다. 열쇠가 없는 자리라 「옮겼다」와 「없어졌다」는 갈리지 «않는다»
#      ([SDD_RM §14.3]<!--r717259728628--> 넷째 줄). 잣대는 `D3` 가 이미 쓰는 것과 같다.
#   🔴 «선언 슬롯» 만 본다 — 주석이 «이야기하는» 이름은 세지 않는다.
#      경로형 문자열 전수 훑기는 오탐이 진탐을 덮는다(2026-09-07 실측 15:2 · `SR-98`).
HOOK_DECL = "hooks/hooks.json"
MANIFEST_DECL = "manifest.yaml"
PLUGIN_PATH = re.compile(r"\$\{CLAUDE_PLUGIN_ROOT\}/([A-Za-z0-9_./-]+)")


def _hook_commands(node) -> list:
    """`hooks` 트리의 `command` 값만 걷는다 — `$comment` 는 보지 않는다."""
    out: list = []
    if isinstance(node, dict):
        for k, v in node.items():
            if k == "command" and isinstance(v, str):
                out.append(v)
            else:
                out += _hook_commands(v)
    elif isinstance(node, list):
        for v in node:
            out += _hook_commands(v)
    return out


def check_hook_commands(root: Path) -> list[Finding]:
    """D41 hook 선언이 «없는» script 를 부른다 (`SR-96` · [SDD_RM §14.4]<!--r202157233201-->).

    🔴 이 파일의 명령 경로를 읽는 검사가 2026-09-07 실측에서 «하나도» 없었다.
       hook 이 죽으면 감시 장치 «전체» 가 말없이 꺼진다 — 파급이 가장 크다.
    🔴 `$comment` 를 보지 않는다 — 그 배열은 script 이름을 «이야기» 한다.
       세면 되돌리기 안내가 전부 지적이 된다(`SR-98` 의 「추측 금지」와 같은 자).
    """
    f = root / HOOK_DECL
    if not f.is_file():
        if f.parent.is_dir():          # 축은 있는데 파일만 없다 (`SR-97` (2)·(3))
            return [finding("D41.decl_missing", HOOK_DECL, 0, DL.t("D41.decl_missing_fix"))]
        return []                      # 그 축이 없는 저장소다 (`SR-97` (1))
    try:
        data = json.loads(f.read_text(encoding="utf-8"))
    except (OSError, ValueError) as exc:
        return [finding("D41.decl_unreadable", HOOK_DECL, 0, DL.t("D41.decl_unreadable_fix"), exc=exc)]
    out: list[Finding] = []
    for cmd in _hook_commands(data.get("hooks")):
        for rel in PLUGIN_PATH.findall(cmd):
            if not (root / rel).exists():
                out.append(finding("D41.missing_target", HOOK_DECL, 0, DL.t("D41.missing_target_fix"),
                                   rel=rel))
    return out


def _manifest_paths(rules) -> list:
    """배포 규칙이 «저장소 안» 을 가리키는 자리 — (열쇠, 경로).

    🔴 `map` 의 목적지는 걷지 않는다 — 저장소 «밖» 이라 여기서 판정할 수 없다.
    """
    out: list = []
    for r in rules or []:
        if not isinstance(r, dict):
            continue
        for key in ("src", "handler"):
            v = r.get(key)
            if isinstance(v, str) and v.strip():
                out.append((key, v.strip().rstrip("/")))
        ov = r.get("overlay")
        if isinstance(ov, dict):
            for v in ov.values():
                if isinstance(v, str) and v.strip():
                    out.append(("overlay", v.strip()))
    return out


def check_deploy_declarations(root: Path) -> list[Finding]:
    """D42 배포 선언의 `src`·`handler`·`overlay` 가 실물을 안 가리킨다 (`SR-96`).

    🔴 배포기는 «없으면 스킵» 한다 — 한 줄을 찍고 정상 종료하므로, 개명이
       배포처에 옛 이름을 남긴 채 조용히 지나간다.
    🔴 `handler` 는 «폴더» 로 본다 — 그 안의 `handler.ps1` 이 없는 것은
       배포기가 「미구현(스킵)」으로 받는 정상 상태다.
    """
    f = root / MANIFEST_DECL
    if not f.is_file():
        return []                      # 배포 매니페스트가 없는 저장소다 (`SR-97` (1))
    try:
        import yaml                    # 이 축이 없는 저장소도 있어 여기서 부른다
    except ImportError:
        return [finding("D42.no_pyyaml", MANIFEST_DECL, 0, DL.t("D42.no_pyyaml_fix"))]
    try:
        data = yaml.safe_load(f.read_text(encoding="utf-8")) or {}
    except (OSError, yaml.YAMLError) as exc:
        return [finding("D42.decl_unreadable", MANIFEST_DECL, 0, '', exc=exc)]
    out: list[Finding] = []
    for key, rel in _manifest_paths(data.get("rules")):
        if not (root / rel).exists():
            out.append(finding("D42.missing_target", MANIFEST_DECL, 0, DL.t("D42.missing_target_fix"),
                               key=key,
                               rel=rel))
    return out


# ── D43 소스 머리말이 «죽은 문서» 를 가리킨다 (`SR-96` · [SDD_RM §14.4]<!--r202157233201-->) ──────────
#   🔴 «슬롯» 만 훑는다 — 머리말의 정해진 낱말 뒤만 본다. 경로형 문자열을 전수로
#      훑으면 오탐이 진탐을 덮는다(2026-09-07 실측 15:2 · `SR-98`).
#      같은 날 슬롯 훑기는 13건 중 진탐 3 · **오탐 0** 이었다.
#   🔴 `R3` 의 «짝» 이다 — 저쪽은 소스가 가리키는 «절», 이쪽은 «파일» 이다.
HEAD_SLOT = re.compile(
    r"(설계|규칙|절차|경위|엔진)\s*:\s*`?([A-Za-z0-9_./-]+\.(?:md|py|ps1|sh|yaml|json))")


def _slot_target(root: Path, rel: str) -> bool:
    """그 경로가 «어느 기준으로든» 실물을 가리키나.

    🔴 기준이 하나가 아니다 — 머리말은 저장소 루트 · `documents/` · 저장소명 접두를
       섞어 쓴다. 하나만 재면 나머지가 «죽었다» 로 잘못 뜬다.
    """
    cands = [root / rel, root / "documents" / rel]
    if "/" in rel:                       # `<저장소명>/documents/...` 꼴을 받는다
        tail = rel.split("/", 1)[1]
        cands += [root / tail, root / "documents" / tail]
    return any(c.exists() for c in cands)


def check_head_slots(root: Path, docs: str = "documents") -> list[Finding]:
    """D43 소스 머리말의 «문서 참조» 가 죽었다 (`SR-96`).

    🔴 «경고» 다 — 머리말은 다른 저장소를 가리킬 수 있고(`<이름>/` 꼴),
       그 자리는 여기서 판정할 수 없다. 판정할 수 없으면 침묵한다(`R2`·`R3` 와 같은 선).
    🔴 판정 못 하는 꼴은 «정규식이» 거른다 — `<...>` 플레이스홀더는 안 걸린다.
    """
    if docs != "documents":
        return []                        # 축마다 재면 같은 지적이 세 번 뜬다
    out: list[Finding] = []
    for f in source_files(root):
        rel = str(f.relative_to(root)).replace(chr(92), "/")
        try:
            lines = f.read_text(encoding="utf-8", errors="replace").splitlines()
        except OSError:
            continue
        for i, line in enumerate(lines, 1):
            for m in HEAD_SLOT.finditer(line):
                slot, target = m.group(1), m.group(2)
                if not _slot_target(root, target):
                    out.append(finding("D43.missing_doc", rel, i, DL.t("D43.missing_doc_fix"),
                                       slot=slot,
                                       target=target))
    return out


# ── 가독성 지표(W5·W6·W7)와 지칭어 표지(R1) ────────────────────
#   근거: documents/Analysis/answer_format_readability.md (2026-07-31 박제)
#   규칙: 작업 원칙 WP-28(강조 예산·폭 규율) · WP-29(지칭어 표지)
#
#   🔴 임계값은 «전 문서 분포를 재고 나서» 정했다. --metrics 로 분포만 다시 뽑을 수 있다.
#      표본 몇 건으로 정하면 그 값에 근거가 없다.

TERM_WIDTH = 100                 # 터미널 폭. 한글은 2칸 (체계 부록 A-3 와 같은 기준)
BOLD = re.compile(r"\*\*[^*\n]+\*\*")

# ── 임계값 — 🔴 «목표치»가 아니라 «지금 손댈 것을 고르는 선»이다 ──
#
#   측정 (2026-07-31 · 4개 저장소 갱신형 문서 · 이후 갱신하지 않는 스냅샷)
#
#     지표          중앙값      90분위      목표치
#     볼드/10줄     3.9~5.7    6.1~9.1     3
#     폭 초과 %     20~27      36~44       10
#     표 최대 열    0~4        4~5         4
#
#   🔴 목표치를 그대로 임계값에 넣으면 «거의 모든 갱신형 문서»가 걸린다.
#      그러면 [체계 §5.6.3]<!--r384691331686--> (1) 이 막는 «평소에 우는 경보» 가 되어 곧 무시된다.
#
#   그래서 래칫(ratchet)으로 간다 — 1차는 **90분위 근처**에 두어 가장 나쁜 10%만 잡고,
#   문서가 나아지면 값을 조인다. 목표치는 작업 원칙 WP-28 과 output style 이 갖는다.
#   조일 때는 --metrics 로 분포를 다시 재고 나서 정한다.
#   🔴 기본값은 «측정에서 나온 값»이다. 사용자가 조정할 수 있다 — 아래 Thresholds.
MAX_BOLD_PER_10 = 8.0            # W5 볼드 과다   (목표 3 · 1차 래칫)
MAX_OVERFLOW_PCT = 40.0          # W6 폭 초과     (목표 10 · 1차 래칫)
MAX_TABLE_COLS = 5               # W7 표 열 과다  (목표 4 · 1차 래칫)
MIN_LINES_FOR_METRIC = 20        # 이보다 짧은 문서는 밀도가 요동쳐 판정하지 않는다
MAX_TASK_ITEM_CHARS = 300        # W8 Project_Task 항목 길이 ([체계 §4.13.1]<!--r498091526149--> · 목표 200 · 1차 래칫)
MAX_TASK_STALE_DAYS = 7          # W15 진행 중 항목이 열린 채 며칠인가 (SR-48 · 사용자 결정)
HANDOFF_STALE_DAYS = 14          # 재개 문서가 열린 채 며칠인가 — `hook H1` (Q-227)
MAX_SKILL_READ_BYTES = 51500     # D64 SKILL.md 한 번 읽기 상한 25,000 토큰의 바이트 어림 (Q-384 · DD-RM-75 · 추정)
MAX_SKILL_DESC_CHARS = 400      # D73 skill 설명 글자 수 — 우리 몫의 어림(도구의 한 skill 상한보다 낮게 · Q-582 · DD-RM-104 · 추정)
MAX_DOC_READ_BYTES = 103000      # D69 고쳐 나가는 문서의 문턱 — 래칫 1차(한 번 읽기 상한의 두 배) · 목표 51,500 (Q-329 · DD-RM-86)
                                 #   🔴 2026-11-17 실측: 상한 그대로면 네 저장소 32 건 · 두 배면 6 건 — 조이는 때는 사람이 정한다
                                 #   🔴 2026-08-02 실측: 최장 647자 · 200자 초과 24줄 / 232줄
                                 #   🔴 2026-08-15: 세는 것을 «본문» 으로 바꿨다(item_length).
                                 #      값은 그대로 300 이다 — 고친 것은 «재는 방식» 이다.
                                 #      원문 기준이던 동안 목표 200 은 «도달 불가» 였다:
                                 #      링크 하나가 60자를 먹어 본문이 140자여야 했다.
                                 #      본문 기준 p50 209 · p90 242 라 이제 조일 수 있다.

ANCHOR_HOME_DEFAULT = "documents"        # 닻이 사는 «주» 축
ANCHOR_EXTRA_DEFAULT = ("profiles",)     # 자기 축이 없는 보충 자리


def _config_data(root: Path) -> dict:
    """`<root>/.doccheck.json` 을 읽는다 — 없거나 깨졌으면 빈 dict.

    🔴 «어긴 것을 알리는» 몫은 `Thresholds.load` 가 진다 — 여기서 두 번 알리지 않는다.
    🔴 두 곳이 같은 파일을 읽으므로 여기 하나로 모은다(작업 원칙 WP-3.7).
    """
    cfg = root / CONFIG_NAME
    if not cfg.is_file():
        return {}
    try:
        data = json.loads(cfg.read_text(encoding="utf-8"))
    except Exception:
        return {}
    return data if isinstance(data, dict) else {}


def abbr_names(root: Path) -> frozenset[str]:
    """그 저장소가 등록한 약어 — `<root>/.doccheck.json` 의 `names.abbr` ([체계 §5.7.6]<!--r925302106430-->).

    🔴 «모양» 으로 열지 않는 이유는 판정이 안 되기 때문이다 — `Ad` 가
       *Advertisement* 의 약어인지 기계가 못 가른다. 모양으로 열면 `AD` 와 `ad` 가
       둘 다 옳아져 표기가 갈리고, 그것이 이 규칙이 고치려는 실패 자체다.
    🔴 검사기를 안 고치고 저장소가 «등록» 한다 — 받는 열쇠 전수는 `config_keys()` 가 갖는다.
    """
    v = (_config_data(root).get("names") or {}).get("abbr")
    if not isinstance(v, list):
        return frozenset()
    return frozenset(str(x) for x in v if isinstance(x, str) and x)


def anchor_dirs(root: Path) -> tuple[str, tuple[str, ...]]:
    """닻이 사는 자리 — `<root>/.doccheck.json` 의 `anchor_home`·`anchor_extra` 로 덮는다.

    🔴 **두 도구가 이 하나를 읽는다** (2026-08-29). `gen_tags` 가 여기서 가져다 쓴다 —
       한쪽만 설정을 읽고 한쪽이 리터럴을 가지면 «반쪽» 이 된다.
    🔴 기본값이 곧 «지금 동작» 이다 — 설정 파일이 없어도 결과가 바뀌지 않아야 한다.
    🔴 «속성 열» 을 두지 않는다 — 한 폴더의 역할은 검사 축에 따라 바뀌므로
       실행 시점에 정해진다(Phase 133). 목록만 있으면 된다.
    """
    home, extra = ANCHOR_HOME_DEFAULT, ANCHOR_EXTRA_DEFAULT
    data = _config_data(root)         # 깨진 설정은 Thresholds.load 가 알린다
    home = str(data.get("anchor_home", home))
    if isinstance(data.get("anchor_extra"), list):
        extra = tuple(str(x) for x in data["anchor_extra"])
    return home, extra


EXT_CACHE = "Tag_external.md"   # 밖 이름 캐시 — git 밖 생성물이라 닻 자리가 아니다


def anchor_spot_files(spot: Path) -> list[Path]:
    """닻 자리 한 칸의 `.md` — 폴더면 그 아래 전부, `.md` 파일이면 그 하나, 아니면 없다.

    🔴 **세 읽는 쪽이 이 하나를 쓴다** (2026-09-15 · Q-261 · [SDD_RM §13.3.1]<!--r196456795896-->) —
       Tag 판정 · 판독기의 닻 수집 · `gen_tags` 훑기. 각자 가르면 칸 모양을 더할 때 두 벌이 갈린다.
    🔴 파일 칸은 «파일 하나짜리 폴더» 다 — 루트 `README.md` 처럼 닻을 가진 파일만 밝힌다.
    🔴 비밀 등급 폴더의 닻은 거두지 않는다 ([SDD_RM §23]<!--r988001389307--> · DD-TT-13) — 세 읽는 쪽이 함께 빠진다.
       `skills/`·`profiles/` 칸에는 `secret/<등급>/` 이 없어 걸러지는 것이 없다.
    🔴 밖 이름 캐시(`Tag_external.md`)도 뺀다 ([SDD_tag_tool §11.7]<!--r756746961095--> · 2026-10-27) — git 밖이라 새 clone 에 없다.
       그 닻을 거두면 사전이 clone 마다 갈려 새 clone 이 «사전이 실물과 어긋난다» 로 울었다.
    """
    if spot.is_dir():
        return [p for p in iter_docs(spot) if p.name != EXT_CACHE]
    if spot.is_file() and spot.suffix == ".md":
        return [spot]
    return []


def anchor_origins(root: Path) -> dict[str, str]:
    """닻 자리 두 키가 «어디서 왔나» (SR-72 · [SDD_RM §5.3]<!--r882477268766-->).

    🔴 `anchor_dirs` 의 반환형을 바꾸지 «않는다» — 부르는 쪽이 둘(여기·`gen_tags`)이라
       바꾸면 남의 스크립트가 함께 깨진다. 묻는 것이 다르므로 함수를 나눈다.
    """
    data = _config_data(root)
    return {k: (ORIGIN_FILE if k in data else ORIGIN_DEFAULT)
            for k in ("anchor_home", "anchor_extra")}


CONFIG_NAME = ".doccheck.json"   # 프로젝트별 임계값 (선택). 없으면 기본값을 쓴다
# 그 저장소가 «따라온» 문서 규격 버전 — 임계값이 아니라 «상태» 다 (v8.189 · [SR-91]).
#   🔴 기본값을 두지 않는다 — 모르는 것을 최신으로 접으면 밀린 저장소가 영영 안 드러난다.
EDITION_KEY = "doc_system_version"

# 값이 «어느 단» 에서 왔나 — `--print-config` 의 출처 열 (SR-72 · [SDD_RM §5.3]<!--r882477268766-->).
#   🔴 값과 출처를 함께 내지 않으면 «내가 정한 값» 과 «기본값» 이 화면에서 같아 보인다.
ORIGIN_CLI = "명령 인자"
ORIGIN_FILE = CONFIG_NAME
ORIGIN_DEFAULT = "코드 기본값"
#   🔴 «상태» 열쇠에는 기본값이 «아예 없다» — 안 두면 «모름» 이지 최신이 아니다.
#      「코드 기본값」이라 적으면 안 둔 저장소가 «맞춰진 것» 처럼 보인다.
ORIGIN_ABSENT = "없다 — 모름"


@dataclass
class Thresholds:
    """가독성 임계값. 기본값 = 2026-07-31 측정에서 나온 1차 래칫 값.

    우선순위: 명령 인자 > <root>/.doccheck.json > 기본값
    🔴 저장소마다 분포가 다르므로 «공용 검사기에 한 값을 박지 않는다».
       조일 때는 --metrics 로 그 저장소 분포를 다시 재고 정한다.
    """
    bold_per10: float = MAX_BOLD_PER_10
    overflow_pct: float = MAX_OVERFLOW_PCT
    table_cols: int = MAX_TABLE_COLS
    min_lines: int = MIN_LINES_FOR_METRIC
    task_item_chars: int = MAX_TASK_ITEM_CHARS      # W8 — Project_Task 항목 길이 ([체계 §4.13.1]<!--r498091526149-->)
    task_stale_days: int = MAX_TASK_STALE_DAYS      # W15 — 진행 중 항목의 나이 ([SDD_RM §5.1]<!--r284756006030-->)
    # 🔴 `task_stale_days` 와 «축이 다르다» — 저쪽은 진행 중 «항목», 이쪽은 «재개 문서» 다.
    #    재는 대상이 다르므로 값이 갈려도 된다. 쓰는 쪽은 검사기가 아니라 hook 이다.
    handoff_stale_days: int = HANDOFF_STALE_DAYS    # 재개 문서의 나이 (Q-227 · [SDD_RM §5.1]<!--r284756006030-->)
    skill_read_bytes: int = MAX_SKILL_READ_BYTES    # D64 — SKILL.md 한 번 읽기 상한의 바이트 ([SDD_RM §5.1]<!--r284756006030-->)
    skill_desc_chars: int = MAX_SKILL_DESC_CHARS    # D73 — skill 설명이 목록에 실리기에 길다고 볼 글자 수 ([SDD_RM §5.1]<!--r284756006030-->)
    doc_read_bytes: int = MAX_DOC_READ_BYTES        # D69 — 고쳐 나가는 문서가 나눌 만큼 커졌다고 볼 바이트 ([SDD_RM §5.1]<!--r284756006030-->)
    # 🔴 «값 필드가 아니다» — 키마다 어느 단에서 왔나 (SR-72 · [SDD_RM §5.3]<!--r882477268766-->).
    #    설정 파일이 이 이름을 주더라도 받지 않는다(아래 VALUE_FIELDS 가 거른다).
    origin: dict = field(default_factory=dict, compare=False, repr=False)

    @classmethod
    def value_fields(cls) -> tuple[str, ...]:
        """설정으로 «받는» 필드 — `origin` 은 값이 아니라 그 값의 내력이다."""
        return tuple(f for f in cls.__dataclass_fields__ if f != "origin")

    @classmethod
    def load(cls, root: Path, cli: dict) -> "Thresholds":
        data: dict = {}
        cfg = root / CONFIG_NAME
        if cfg.is_file():
            try:
                data = json.loads(cfg.read_text(encoding="utf-8"))
            except Exception as e:                      # 설정이 깨졌으면 조용히 넘기지 않는다
                print(DL.t("check_docs.config_unreadable", name=CONFIG_NAME, error=e),
                      file=sys.stderr)
        from_file = set(data)
        given = {k: v for k, v in cli.items() if v is not None}
        data.update(given)
        fields = cls.value_fields()
        known = {f: data[f] for f in fields if f in data}
        # 🔴 겹치는 «이 자리» 가 어느 단이 이겼는지 이미 안다 — 버리지 않는다(SR-72).
        origin = {f: (ORIGIN_CLI if f in given
                      else ORIGIN_FILE if f in from_file
                      else ORIGIN_DEFAULT) for f in fields}
        return cls(**known, origin=origin)

    def describe(self) -> str:
        return DL.t("check_docs.thresholds", bold=f"{self.bold_per10:g}",
                    overflow=f"{self.overflow_pct:g}", cols=self.table_cols, lines=self.min_lines)

def _pad(s: str, width: int) -> str:
    """«읽는 화면» 기준으로 채운다 — 한글은 두 칸이라 `ljust` 가 어긋난다."""
    return s + " " * max(1, width - display_width(s))


def _marks_brief(v: object) -> str:
    """`ref_marks` 를 «계열(낱말 수)» 로 줄인다 — 낱말을 다 펴면 한 줄이 안 된다.

    🔴 개수를 «함께» 낸다 — 무엇을 넓혔나와 몇 낱말인가가 둘 다 필요하다.
    """
    if not isinstance(v, dict) or not v:
        return DL.t("check_docs.config_none")
    return " · ".join(f"{k}({len(x) if isinstance(x, list) else 0})"
                      for k, x in v.items())


def _seclist(root: Path) -> list:
    """저장소가 «더한» 절 표지만 — 공용 아홉은 뺀다(더하기 전용)."""
    v = _config_data(root).get("section_marks")
    return list(v) if isinstance(v, list) else []


# ── «이 파일이 받는 열쇠» — 한 곳에서만 센다 (SR-72 · [SDD_RM §5.3]<!--r882477268766--> · Phase 204) ────
#   🔴 손으로 적으면 열쇠를 더할 때마다 출력이 «뒤처진다» — 실제로 세 번 그랬다
#      (09-02 저장소 사실 셋 · `task_stale_days` · 09-07 `doc_system_version`).
#      임계값 절반은 `Thresholds` 가 이미 알므로 «나머지만» 여기 둔다.
#   🔴 시험도 이 함수를 부른다 — 오라클을 따로 적으면 «같은 자리에서 함께» 낡는다.
#   🔴 `names.abbr` 만 «2단» 이다 — 점 표기로 적고 `abbr_origins` 가 그 자리를 본다.
#      2026-09-10 까지 빠져 있었다: 코드가 «읽는» 열쇠인데 화면에 안 나와,
#      [SR-72] 가 말한 «전수» 가 아니었다([SDD_RM §5.1]<!--r284756006030-->).
ABBR_KEY = "names.abbr"
CONFIG_EXTRA_KEYS = ("anchor_home", "anchor_extra",
                     "src_dirs", "test_dirs", "ref_marks", "section_marks",
                     ABBR_KEY, EDITION_KEY, "test_python", "chain_id_scheme")


def config_keys() -> tuple:
    """`.doccheck.json` 이 받는 열쇠 «전수» — 출력과 시험이 «함께» 쓴다 (SR-72)."""
    return Thresholds.value_fields() + CONFIG_EXTRA_KEYS


def abbr_origins(root: Path) -> dict[str, str]:
    """`names.abbr` 이 «어디서 왔나» — 2단이라 바깥 열쇠부터 본다 (SR-72)."""
    v = (_config_data(root).get("names") or {}).get("abbr")
    return {ABBR_KEY: (ORIGIN_FILE if isinstance(v, list) else ORIGIN_DEFAULT)}


def edition_origin(root: Path) -> dict[str, str]:
    """`doc_system_version` 이 «어디서 왔나» — 인자로 안 받으므로 두 단뿐이다."""
    return {EDITION_KEY: (ORIGIN_FILE if EDITION_KEY in _config_data(root)
                          else ORIGIN_ABSENT)}


def _fmt_value(v: object) -> str:
    """임계값을 화면 문자열로 — `:g` 가 `8.0` 을 `8` 로 줄인다."""
    return f"{v:g}" if isinstance(v, (int, float)) else str(v)


def print_config(root: Path, cli: dict) -> int:
    """`--print-config` — 실효 설정을 «자리·출처» 와 함께 찍는다 (SR-72 · [SDD_RM §5.3]<!--r882477268766-->).

    🔴 **디스크에 쓰지 않는다.** 값을 파일로 심으면 그 저장소가 «심은 날» 값에 고정되고
       코드 기본값이 바뀌어도 따라오지 않는다(작업 원칙 WP-21). 답하는 것은
       «무엇을 조정할 수 있나» 이지 «무엇을 심어 두나» 가 아니다.
    🔴 **파일이 없으면 «없음» 이라고 적는다** — 빈칸은 「안 적었다」와 구별되지 않는다
       ([체계 §4.13.2]<!--r263143846134--> 의 「없음 + 이유」와 같은 규율).
    """
    th = Thresholds.load(root, cli)
    home, extra = anchor_dirs(root)
    origin = dict(th.origin)
    origin.update(anchor_origins(root))
    origin.update(ref_mark_origins(root))
    origin.update(src_dir_origins(root))
    origin.update(abbr_origins(root))
    origin.update(edition_origin(root))
    origin["test_python"] = ORIGIN_FILE if "test_python" in _config_data(root) else ORIGIN_DEFAULT
    origin["chain_id_scheme"] = ORIGIN_FILE if "chain_id_scheme" in _config_data(root) else ORIGIN_DEFAULT   # 없으면 끈 것 — «모름» 이 아니다(DD-RM-97)
    cfg = root / CONFIG_NAME
    found = cfg.is_file()

    none = DL.t("check_docs.config_none")
    print(DL.t("check_docs.config_head", root=root))
    print()
    print(DL.t("check_docs.config_file", name=CONFIG_NAME))
    print(DL.t("check_docs.config_where", path=cfg))
    print(DL.t("check_docs.config_found" if found else "check_docs.config_missing"))
    print()
    data = _config_data(root)
    # 🔴 여기 두는 것은 «값 내는 법» 뿐이다 — «무엇을 내나» 는 `config_keys()` 가 정한다.
    #    임계값은 `Thresholds` 에서 그대로 꺼내므로 이 표에 적지 않는다.
    shown = {
        "anchor_home": home,
        "anchor_extra": " · ".join(extra) if extra else none,
        # 🔴 «저장소 사실» 축 — 임계값과 성격이 다르다 (2026-09-02 · SR-75·SR-77).
        #    안 두면 기본값이 «틀린다». 그래서 조정 가능한 것으로 함께 보여야 한다.
        "src_dirs": " · ".join(src_dirs(root)),
        "test_dirs": " · ".join(testing_dirs(root)),
        "ref_marks": _marks_brief(data.get("ref_marks")),
        "section_marks": " · ".join(str(x) for x in _seclist(root)) or none,
        # 🔴 «2단» 열쇠 — 나머지와 읽는 법이 다르다 (2026-09-10 · SR-72).
        ABBR_KEY: " · ".join(sorted(abbr_names(root))) or none,
        # 🔴 «저장소 상태» 축 — 기본값이 아예 없다 (2026-09-07 · SR-91 · Phase 204).
        EDITION_KEY: str(data.get(EDITION_KEY, "")).strip() or none,
        # 🔴 회귀 시험의 실행 환경 — 없으면 `check_all` 을 띄운 python 이다([DD-RM-78]<!--r116480448600--> · 2026-11-14).
        # 🔴 사슬 ID 분류 번호 — 없으면 끈 것이다([DD-RM-97]<!--r908782207240--> · 2026-12-03).
        "chain_id_scheme": str(data.get("chain_id_scheme", "")).strip() or none,
        "test_python": (" ".join(str(x) for x in data["test_python"])
                        if isinstance(data.get("test_python"), list) and data.get("test_python")
                        else DL.t("check_docs.config_test_python_none")),
    }
    rows = [(k, shown[k] if k in shown else _fmt_value(getattr(th, k)))
            for k in config_keys()]
    # 🔴 «값» 칸을 실물에 맞춘다 (2026-09-02) — 저장소 사실 축은 목록이라 16칸을 넘고,
    #    고정폭이면 출처 열이 행마다 다른 자리로 밀려 «갈리는지» 를 눈으로 못 읽는다.
    wide = max([16] + [display_width(v) + 2 for _k, v in rows])
    print("  " + _pad(DL.t("check_docs.config_col_key"), 20)
          + _pad(DL.t("check_docs.config_col_value"), wide) + DL.t("check_docs.config_col_origin"))
    for key, val in rows:
        print("  " + _pad(key, 20) + _pad(val, wide) + _origin_shown(origin.get(key, ORIGIN_DEFAULT)))
    print()
    print(DL.t("check_docs.config_no_plant"))
    print(DL.t("check_docs.config_answer_root", name=CONFIG_NAME))
    return 0


def _origin_shown(origin: str) -> str:
    """출처 값을 화면 문장으로 — 값 자체는 시험 · 다른 자리가 견주는 상수라 그대로 둔다."""
    name = {ORIGIN_CLI: "check_docs.origin_cli", ORIGIN_DEFAULT: "check_docs.origin_default",
            ORIGIN_ABSENT: "check_docs.origin_absent"}.get(origin)
    return DL.t(name) if name else origin


# 지칭어 계열 — 🔴 «자기 설명이 되는 것»(ADR-·SR-·IT-·Phase)은 넣지 않는다.
#   작업 원칙 WP-29 판정 질문 1 이 그것을 그대로 둔다고 정했다.
#   오탐이 이 스크립트의 최대 적이므로 보수적으로 잡는다.
REF_CLASSES = [
    ("작업 원칙", re.compile(r"\[\d{1,2}(?:\.\d{1,2})?\](?!\()"), ("작업 원칙", "원칙"), "작업 원칙 WP-28"),
    # 🔴 뒤에 «점» 이 오면 물지 않는다 (2026-09-02 · SR-32) — 진짜 검사 코드에는 점이 안 붙고,
    #    `F1.2k`(기능 번호)·`L1.3` 처럼 «점이 이어지는» 것은 남의 저장소 식별자다.
    #    실측: md_to_video 76 → 29 · triangle_game 변화 없음 · 이 저장소 35 → 35(영향 0).
    ("검사 코드", re.compile(r"(?<![0-9A-Za-z])[EWFLDR]\d(?![0-9A-Za-z.])"), ("검사", "코드"), "검사 W2"),
    ("hook", re.compile(r"(?<![0-9A-Za-z])H[1-9](?![0-9A-Za-z])"), ("hook", "훅"), "hook H1"),
    ("변종·표본", re.compile(r"(?<![0-9A-Za-z])[VTC]\d(?![0-9A-Za-z])"), ("변종", "표본"), "변종 V1"),
    # 🔴 「이 문서」를 표지로 인정한다 (2026-08-02) — 자기 판 번호 면제를 없애는 대신
    #    자기 문서 안에서 «이 문서 v7.11» 로 쓸 길을 연다. 자기를 3인칭으로 부르게 하지 않는다.
    ("판 번호", re.compile(r"(?<![0-9A-Za-z])(?:v\d+\.\d+|rev\.\d+)(?![0-9A-Za-z])"),
     ("체계", "설계도", "SDD", "이 문서"), "체계 v7.18"),
]
SECTION_REF = re.compile(r"§\d+(?:\.\d+)*")
# 🔴 `ADR` 은 «식별자가 종류를 말하는» 계열이다 — `ADR-DS-0001 §9.5`(작업 원칙 `WP-29` · 2026-08-18).
#    없을 때는 링크 면제로 «우회» 할 수밖에 없어 제목·코드 펜스에서는 쓰지 못했다.
SECTION_MARKS = ("체계", "SyRS", "SDD", "MRS", "OCD", "계획서", "명세", "이 문서", "ADR")
# 🔴 들여쓴 제목도 절이다 (2026-09-02 · Q-193) — 소비자가 셋이다:
#    `R1` 자기 절 예외 · `R2` 대상 절 목록 · `D22` 닻 조회. 앞 둘은 지적을 줄이고
#    `D22` 만 늘리는 쪽인데, 전량 확장 사본에서 네 저장소 `D22` 변화가 0이었다.
# 🔴 번호 뒤에 점 · 공백 · 줄 끝이 와야 절이다 (2026-09-14 · [체계 §5.3.1]<!--r813540782699--> · [SDD_RM §19.2]<!--r923014578080--> · Q-251) —
#    `### 2단계` · `### 1-1.` · `### 3.9b` 를 절로 읽어 없는 `§N` 이 산 것처럼 지나갔다.
#    이스케이프한 점(`## 1\. 제목`)은 점이다.
#    🔴 번호 조각은 «한 벌» 이다 — 생성기의 `SEC_NO` 가 이 조각을 가져다 쓴다. 사본을 두면 사전의 별명과 검사가 갈린다.
SECTION_NUM_PAT = r"(\d+(?:\.\d+)*)(?:\\?\.)?(?=\s|$)"
HEADING_NUM = re.compile(r"^ {0,3}#{1,6}\s+" + SECTION_NUM_PAT)

# ── 표지 사전을 «저장소가» 넓힌다 (SR-77 · [SDD_RM §5.6]<!--r957812193192-->) ─────────────────
#   🔴 상수(REF_CLASSES·SECTION_MARKS)를 «바꾸지» 않는다 — 부르는 쪽이 둘이라
#      반환형을 건드리면 남의 스크립트가 함께 깨진다(`anchor_dirs` 가 적은 함정).
#      상수는 «기본값이자 지금 동작» 이고, 아래 둘이 설정을 얹어 돌려준다.
#   🔴 «더하기 전용» 이다 — 공용 낱말은 덮이지 않는다. 덮으면 남의 저장소 식별자를
#      인용할 때의 규율이 그 저장소에서 조용히 사라진다.
def ref_classes(root: Path) -> list:
    """`<root>/.doccheck.json` 의 `ref_marks` 를 계열별로 «더해» 돌려준다."""
    extra = _config_data(root).get("ref_marks")
    if not isinstance(extra, dict):
        return REF_CLASSES
    out = []
    for name, pat, marks, want in REF_CLASSES:
        more = extra.get(name)
        add = tuple(str(x) for x in more) if isinstance(more, list) else ()
        out.append((name, pat, tuple(marks) + add, want))
    return out


def section_marks(root: Path) -> tuple:
    """절 표지 아홉 낱말에 그 저장소의 문서 이름을 «더해» 돌려준다."""
    extra = _config_data(root).get("section_marks")
    if not isinstance(extra, list):
        return SECTION_MARKS
    return SECTION_MARKS + tuple(str(x) for x in extra)


def ref_mark_origins(root: Path) -> dict:
    """두 키가 «어디서 왔나» — `--print-config` 의 출처 열 (SR-72)."""
    data = _config_data(root)
    return {k: (ORIGIN_FILE if k in data else ORIGIN_DEFAULT)
            for k in ("ref_marks", "section_marks")}


def workspace_marks(ws: Path) -> tuple[list, tuple]:
    """작업공간 «한 겹» 을 훑어 저장소들의 표지 낱말을 모은다 — 답변 축 ([SDD_RM §5.6]<!--r957812193192-->).

    🔴 «파일로 안 남긴다» — 합집합은 파생값이다. 저장하면 저장소가 낱말을 더한 순간
       낡는다(작업 원칙 WP-21). 실측 0.72ms 라 매 턴 모아도 된다
       (`find_doc_roots` 는 같은 자리에서 791ms 다).
    🔴 답변은 «저장소에 안 속한다» — 한 답변이 여러 저장소를 함께 말하므로
       어느 잣대로 잴지 정할 수 없다(OC-0015 둘째 「어긋날 때」).
    """
    marks: dict[str, list[str]] = {}
    secs: list[str] = []
    seen: list[Path] = [ws]
    if ws.is_dir():
        seen += [d for d in sorted(ws.iterdir()) if d.is_dir()]
    for d in seen:
        data = _config_data(d)
        rm = data.get("ref_marks")
        if isinstance(rm, dict):
            for k, v in rm.items():
                if isinstance(v, list):
                    marks.setdefault(k, []).extend(str(x) for x in v)
        sm = data.get("section_marks")
        if isinstance(sm, list):
            secs.extend(str(x) for x in sm)
    out = [(n, pat, tuple(m) + tuple(dict.fromkeys(marks.get(n, []))), w)
           for n, pat, m, w in REF_CLASSES]
    return out, SECTION_MARKS + tuple(dict.fromkeys(secs))


def unknown_ref_classes(root: Path) -> list[str]:
    """설정이 «없는 계열 이름» 을 적었나 — 오타를 조용히 넘기지 않는다."""
    extra = _config_data(root).get("ref_marks")
    if not isinstance(extra, dict):
        return []
    known = {n for n, _p, _m, _w in REF_CLASSES}
    return sorted(k for k in extra if k not in known)

LOOKBACK = 16                    # 앞 16자 안에 표지가 있으면 표기된 것으로 본다


def display_width(s: str) -> int:
    return sum(2 if unicodedata.east_asian_width(c) in ("W", "F") else 1 for c in s)


# Tag 의 «숨은 번호» ([체계 §5.3.1]<!--r813540782699--> · v8.82) — 닻 `t` · 참조 `r` · 12자리 이상.
#   🔴 하이픈을 받지 않는다 — 검색이 깨져 규격이 금지했다.
# 🔴 «읽는 화면에 없는 글자» 를 폭·식별자 계산에서 뺀다.
#   Tag 닻·참조와 «표면 표시»([SDD_RM §3.11]<!--r286005509756-->) 둘 다 렌더에서 사라진다.
#   표시를 안 빼면 그 줄이 폭 초과로 잡히는데, 사람이 보는 줄은 그대로다.
TAG_HIDDEN = re.compile(r"<!--(?:[tr]\d{12,}|surface:[^>]*)-->")
# 별명 + 숨은 번호를 통째로 — 식별자를 «셀 때» 는 이쪽을 쓴다(닻이 이름을 두 번 보이게 하므로).
# 🔴 「대상」 기록 행 — 그 줄의 절 번호는 «그때의 사실» 이다([체계 §6.2.1]<!--r827212297369-->).
#    이 상수가 «정본» 이다 — `gen_tags.py` 가 여기서 가져다 쓴다(2026-08-22 일원화).
# 🔴 낱말을 «넷으로 고정» 한 것은 설계다 — 자동 유지를 «끄는» 쪽에서 보면
#    넓히는 것이 더 잡는 것이 아니라 더 «안 보게» 되는 일이다(양방향인 것은 아래). 실측: 「대상」 이 든 표 라벨
#    103건 중 거의 전부가 기록 행이 «아니다»(「분석 대상」·「제외 대상」 같은 산문 표).
# 🔴 «열 방향» 기록 표는 «일부러» 안 본다 (2026-08-26 · Q-105 판정).
#    머리글이 「어디」인 표는 데이터 행의 첫 칸이 라벨이 아니라 «참조 자체» 라 여기 안 걸린다.
#    실측: 그런 표 103(문서 92) · 데이터 행 304 — Tag 참조 79 · 열쇠 없는 § 34.
#    그래도 «안 넓혔다». 근거 셋이다.
#      (1) 해악이 실증되지 않았다 — v8.107 일괄 개명(2026-08-21) 뒤 129 커밋 동안
#          «닻 그대로 · 별명만 바뀐» 자리가 «의도적 개편 4건 밖에서 0» 이다.
#      (2) 갱신형 문서 안의 실익이 0 이다 — 열쇠 없는 § 행 34 중 갱신형은 «2» 이고
#          둘 다 자기 절 참조·일반 지칭이라 애초에 `검사 D16` 대상이 아니다.
#      (3) 넓히면 박제 32건이 우는데 소급은 금지다([체계 §6.4]<!--r612884306329-->) — 순수한 «경보 피로» 다.
#    🔴 이 상수는 «양방향» 이다 — `검사 D16` 은 켜고(열쇠를 요구), `gen_tags` 의
#       `--sync-refs`·`--convert-links` 는 끈다(자동 유지에서 뺀다). 넓히기의 비용이
#       한 축으로 계산되지 않는다. 항목이 「끄는 쪽」만 적고 있었다.
#    세는 규칙: `scripts/measure/count_record_tables.py`
RECORD_ROW = re.compile(r"^\|\s*\*{0,2}(대상|변경 대상|바뀐 곳|적용 대상)\*{0,2}\s*\|")
RECORD_HEAD = RECORD_ROW          # 옛 이름 — 부르는 곳이 남아 있다
# 별명에 `[` 를 허용하지 않는다([체계 §5.3.1]<!--r813540782699--> · v8.106) — 바깥 대괄호를 삼킨다
TAG_ALIAS = re.compile(r"\[[^\[\]\n]+\](?:\([^)\n]*\))?<!--[tr]\d{12,}-->")


def visible_width(s: str) -> int:
    """읽는 화면에서 그 줄이 차지하는 폭 — `W6` 이 쓴다 (2026-09-16 · `Q-266`).

    🔴 «링크 주소» 를 빼는 것이 `W8` 의 `item_length()` 와 같은 규칙이다 —
       재려는 것은 «사람이 읽는 폭» 이지 URL 길이가 아니다.
       빼지 않으면 뜻이 드러나는 파일 이름을 요구하는 [체계 §5.7.1]<!--r674405830696--> 과
       **반대 방향으로** 민다 — 이름을 잘 지을수록 걸린다.
    🔴 숨은 번호는 `strip_tags` 가 이미 뺀다. 표시 «글자» 는 남긴다 — 그것은 사람이 읽는다.
    실측(2026-09-16): 네 저장소에서 `W6` 지적이 60 → 37 로 준다. 줄어든 23 이 URL 몫이다.
    """
    return display_width(LINK_FULL.sub(lambda m: m.group(1), strip_tags(s)))


def strip_tags(s: str) -> str:
    """폭·식별자 계산에서 «숨은 번호» 를 뺀다 — 읽는 화면에 없는 글자다 ([체계 §5.3.1]<!--r813540782699-->).

    🔴 `display_width` 자체는 고치지 않는다. 그 함수는 «글자의 폭» 만 아는 순수 함수라
       markdown 지식을 넣으면 다른 데서 쓸 때 조용히 틀린다.
    """
    return TAG_HIDDEN.sub("", s)


# 열쇠가 바로 뒤에 붙은 별명(+경로) — 닻·참조를 가리지 않는다. 열쇠 자체는 구간에 넣지 않는다.
KEYED_ALIAS = re.compile(r"\[[^\[\]\n]*\](?:\([^)\n]*\))?(?=<!--[tr]\d{12,}-->)")


def keyed_alias_view(s: str) -> tuple[str, list[tuple[int, int]]]:
    """숨은 번호를 뺀 줄과, 그 줄에서 «열쇠 붙은 별명» 이 차지하는 구간 (체계 §5.6 `R1` 예외 7).

    🔴 문서 검사(`R1`·`D51`)와 답변 검사가 «같은 함수» 를 쓴다 (2026-09-14 · [SDD_RM §3.2]<!--r198367223677--> · Q-251).
       답변 쪽만 숨은번호를 안 지워 뒤 번호의 표지 거리를 먹은 적이 있다 — 사본을 두면 다시 갈린다.
    🔴 구간은 «찾는 글자» 에서만 비운다. 표지를 «읽는 글자» 에는 남긴다 —
       `[체계 §5.2]<!--r…-->·§4.4` 의 둘째는 별명 안의 `체계` 로 표지를 얻는다.
    """
    spans = [(m.start(), m.end()) for m in KEYED_ALIAS.finditer(s)]
    cuts = [(m.start(), m.end()) for m in TAG_HIDDEN.finditer(s)]

    def shift(p: int) -> int:
        return p - sum(e - b for b, e in cuts if e <= p)
    return TAG_HIDDEN.sub("", s), [(shift(a), shift(b)) for a, b in spans]


# 🔴 자기 판 번호 면제를 2026-08-02 에 없앴다 — 근거: Analysis/self_reference_marker_policy.md
#   면제 셋(자기 절 참조·자기 판 번호·자기 정의 식별자) 중 **판 번호만** 해제했다.
#   가른 기준은 «인용될 때 표지가 따라오는가» 다 —
#     절 참조는 「체계 §5.6」처럼 문서명과 함께 인용되어 표지가 자연히 붙는다.
#     판 번호는 「(v7.11)」로 괄호 안에 홀로 인용되어 **표지가 떨어져 나간다.**
#   실제로 2026-08-02 세션에서 그 인용 전이가 일어났다(한 답변에 6회).
#   대신 REF_CLASSES 판 번호 표지에 「이 문서」를 열어 자기 참조를 쓸 길을 남겼다.
#   이행 비용은 저장소 전체 +21건이다(절 참조를 함께 풀면 +113건이라 감당되지 않는다).


def own_sections(doc: Doc) -> set[str]:
    """이 문서가 스스로 가진 절 번호 — 자기 절 참조 판정용 (작업 원칙 WP-29 질문 2)."""
    out: set[str] = set()
    for i, line in enumerate(doc.lines):
        if doc.in_fence[i]:
            continue
        m = HEADING_NUM.match(line)
        if m:
            out.add(m.group(1))
    return out


# 표 첫 칸이나 제목에 나오는 식별자 = 이 문서가 «정의하는» 것이다.
#   그것을 본문에서 부를 때는 자기 참조이므로 표지가 필요 없다 (작업 원칙 WP-29 질문 2).
#   🔴 이 예외가 없으면 검사 코드를 정의하는 체계 문서가 자기 코드마다 걸린다 (2026-07-31 실측).
#   🔴 «앞 공백 셋» 까지 받는다 — CommonMark 규격이다 (2026-09-02 · Q-191).
#      목록 항목 «아래» 에 중첩된 표가 정의처인 경우가 실제로 있다 —
#      `- [x] **검증 7종**` 아래 두 칸 들여쓴 표가 `V1`~`V4` 를 정의한다(hooks/phase_16).
#      🔴 그 들여쓰기는 «옳다» — 빼면 표가 항목에서 떨어져 나간다. 문서 쪽은 고칠 수 없다.
#      🔴 `^\s*` 로 쓰지 «않는다» — 공백 넷이면 CommonMark 상 «코드 블록» 이라 정의가 아니다.
#      실측(2026-09-02): 네 저장소 전체 검사에서 `R1` 만 26→22 · 84→81 로 «줄기만» 한다.
#
#   🔴 «자기 절» 앵커(`HEADING_NUM`)는 405차에 미뤘다가 Q-193 에서 함께 넓혔다.
#      미룬 근거는 `D22` 가 «늘어나는» 쪽이라는 것이었는데, 전량 확장 사본으로
#      네 저장소를 재니 `D22` 는 0이었다 — 근거가 측정으로 풀렸다.
DEFINED_IN_CELL = re.compile(r"^ {0,3}\|\s*\*{0,2}`?([A-Za-z]+[\-.]?\d[\w.\-]*)`?\*{0,2}\s*\|")
DEFINED_IN_HEAD = re.compile(r"^ {0,3}#{1,6}\s+.*?\b([A-Za-z]+[\-.]?\d[\w.\-]*)\b")

# 🔴 목록 항목의 «그 자리 정의» — `- **잠금 L1 소프트**:` 꼴 (2026-09-02 · Q-189).
#    표 첫 칸과 제목만 보던 탓에, 갈래를 목록으로 늘어놓는 계획서가 자기 식별자마다 걸렸다.
#    🔴 **콜론이 조건이다** — 정의는 콜론을 달고 인용은 안 단다.
#       조건 없이 볼드만 보면 `- **작업 원칙 WP-28** 을 따른다` 같은 인용까지 정의가 된다.
#    실측(2026-09-02): 이 예외를 켜도 네 저장소의 `R1` 이 그대로다(26·4·84·18) —
#    실물이 이미 «표지 사전에 낱말을 더하는» 우회로 덮여 있었다. 값은 그 우회를 걷는 데 있다.
DEFINED_IN_ITEM = re.compile(r"^\s*[-*+]\s+\*\*([^*]+)\*\*\s*:")
ITEM_ID = re.compile(r"\b([A-Za-z]+[\-.]?\d[\w.\-]*)\b")


def own_identifiers(doc: Doc) -> set[str]:
    out: set[str] = set()
    for i, line in enumerate(doc.lines):
        if doc.in_fence[i]:
            continue
        s = strip_tags(strip_quote(line))
        for pat in (DEFINED_IN_CELL, DEFINED_IN_HEAD):
            m = pat.match(s)
            if m:
                out.add(m.group(1))
        # 🔴 볼드 «안» 에 식별자가 여럿일 수 있다 — `- **L1·L2 소프트**:` 는 둘 다 정의다.
        m = DEFINED_IN_ITEM.match(s)
        if m:
            out.update(ITEM_ID.findall(m.group(1)))
    return out


def _live_lines(doc: Doc):
    """검사 대상 줄만 — 코드 펜스·변경이력·frontmatter 를 뺀다."""
    for i, line in enumerate(doc.lines, 1):
        if doc.in_fence[i - 1] or doc.in_changelog[i - 1] or i <= doc.fm_end:
            continue
        yield i, line


def metrics_of(doc: Doc) -> dict:
    """가독성 대리 지표. 임계값 판정 없이 값만 낸다 (--metrics)."""
    live = list(_live_lines(doc))
    body = [l for _, l in live if l.strip()]
    n = max(len(body), 1)
    bold = sum(len(BOLD.findall(l)) for l in body)
    # 🔴 분모와 «같은 집합» 에서 센다 (2026-09-16 · `Q-266`) — 종전에는 분자가 빈 줄까지
    #    포함한 live 였고 분모는 빈 줄을 뺀 본문이라, 비율이 실제보다 낮게 나왔다.
    # 🔴 표 행은 «넘친 줄» 로 세지 않는다 — 센 줄(분모)에는 남긴다 (2026-11-12 `W4` · `Q-371` ·
    #    규격 `W6` 행 · [DD-RM-07]<!--r297807378910-->) — 표 칸은 줄을 나눌 수 없어 넘쳐도 고칠 길이 없다.
    #    분모에서까지 빼면 표가 많은 문서의 비율이 올라 오히려 새로 운다(이 저장소 실측 4 → 11).
    over = [l for l in body if visible_width(l) > TERM_WIDTH
            and not flat(strip_quote(l)).startswith("|")]
    cols = 0
    for _, l in live:
        s = flat(strip_quote(l))
        if s.startswith("|"):
            cols = max(cols, count_cells(s) - 1)
    return {
        "file": doc.rel, "lines": len(body), "frozen": doc.frozen_lines,
        "bold_per10": bold / n * 10,
        "overflow_pct": len(over) / n * 100,
        "max_cols": cols,
    }


def check_readability(doc: Doc, th: Thresholds) -> list[Finding]:
    """W5 볼드 과다 · W6 폭 초과 · W7 표 열 과다 (작업 원칙 WP-28).

    박제·누적 문서는 제외한다 — W2 와 같은 근거다(기존 줄을 고치지 않는다 · 체계 §6).
    """
    if doc.frozen_lines:
        return []
    # 🔴 «생성물 색인» 은 재지 않는다 (2026-08-18).
    #    사람이 손으로 못 고치는 문서에 «고쳐라» 를 내면 [체계 §5.6.3]<!--r384691331686--> 의 경보 피로가 된다 —
    #    줄이려면 정보를 버려야 하고, 그 판단은 생성기가 갖는다.
    #    실측: CHANGELOG.md 가 폭 초과 83%, Tag.md 가 54% 다. 둘 다 표가 본체다.
    if doc.frontmatter.get("type", "") in GENERATED_INDEX_TYPES:
        return []
    m = metrics_of(doc)
    out: list[Finding] = []
    long_enough = m["lines"] >= th.min_lines
    if long_enough and m["bold_per10"] > th.bold_per10:
        out.append(finding("W5.bold_density", doc.rel, 1, DL.t("W5.why"),
                           v1=f"{m['bold_per10']:.1f}",
                           v2=f'{th.bold_per10:g}'))
    if long_enough and m["overflow_pct"] > th.overflow_pct:
        out.append(finding("W6.width_overflow", doc.rel, 1, DL.t("W6.why"),
                           TERM_WIDTH=TERM_WIDTH,
                           v1=f"{m['overflow_pct']:.1f}",
                           v2=f'{th.overflow_pct:g}'))
    if m["max_cols"] > th.table_cols:
        out.append(finding("W7.too_many_columns", doc.rel, 1,
                           DL.t("W7.why", TERM_WIDTH=TERM_WIDTH, v1=TERM_WIDTH // m['max_cols']),
                           v1=m['max_cols'],
                           table_cols=th.table_cols))
    return out


# L2 — Works 계획서의 상위 링크 표기 ([체계 §5.9]<!--r333758366061--> · v7.10·v7.16)
#   세 가지 중 하나는 반드시 있어야 한다: 상위(이행) · 변경 대상(설계 변경) · 없는 이유.
#
#   🔴 «표기가 있는가»는 A 범주(정규식)이고 «그 링크가 진짜 이행인가»는 C 범주(판단)다.
#      2026-07-31 조사에서 이 둘을 처음에 섞었다 — 실제로 부족한 것은 판단이 아니라 표기였다.
#      3개 저장소 계획서 29건 중 23건이 미표기였다(ai_agent_skills 9 · triangle_game 11 · md_to_video 3).
#
#   🔴 머리글 구역(앞 40줄)의 «라벨»만 인정한다. 본문 낱말을 세면 오탐이 난다 —
#      실측에서 「상위 버전 대기」·「상위 링크는 E3 예외」가 잡혔다.
UPSTREAM_LABEL = re.compile(rf"^[|>].*\*\*(상위|변경 대상){GLOSS}\*\*")   # 병기를 받는다(DD-RM-59)
UPSTREAM_CHAIN_TYPES = frozenset({"mrs", "ocd", "syrs", "sdd"})
# 🔴 `검사 L2` 는 시험 계획(`test`)도 본다 (체계 v8.264 · 2026-10-28) — `verifies` 로 요구를 받는 사슬 문서라
#    되돌아갈 `상위` 가 머리글에 있어야 한다. 시험 결과(`test_result`)는 박제라 재지 않는다.
#    `D21`(하위 목록 금지)은 옛 집합 그대로다 — 시험은 사슬의 끝이라 담을 하위가 없다. 그래서 집합을 갈랐다.
UPSTREAM_LINK_TYPES = UPSTREAM_CHAIN_TYPES | {"test"}
UPSTREAM_NONE = re.compile(r"(상위|상향)\s*(링크)?\s*(가|는|를)?\s*(없|불필요|해당 없)")
HEADER_LINES = 40


def _head_window(doc: Doc) -> list[str]:
    """머리글 구역 창 — frontmatter «다음 줄» 부터 `HEADER_LINES` 줄 (Q-294 · 2026-10-09).

    🔴 파일 첫 줄부터 세지 «않는다» — frontmatter 가 길면 머리글 표의 `상위` 행이 창 밖으로 밀려
       «상위 링크 표기 없음» 으로 운다(실물: `triangle_game` 의 `SDD/020_SDD_Auth.md` · 41번째 줄).
    🔴 머리글 표 구역으로 좁히지 «않는다» — 인용(`>`) 줄의 라벨과 «상위 없음» 산문을 받아 주던 자리를 잃는다.
       `검사 D23` 의 ADR 창(`Q-226`)과 같은 꼴이다 — 새 규칙이 아니라 합류다.
    """
    off = doc.fm_end + 1 if doc.fm_end else 0      # frontmatter 가 없으면(`fm_end` 0) 첫 줄부터 — 종전과 같다
    return doc.lines[off:off + HEADER_LINES]


def _is_entry(doc: Doc) -> bool:
    """그 문서가 «진입점» 을 선언했나 — `sdd_top` 이 하던 일을 받는다 (v8.184)."""
    return (doc.frontmatter.get("entrypoint") or "").strip() in ("file", "directory")


def _is_fragment(root: Path | None, doc: Doc) -> bool:
    """«절 노드» 폴더의 조각인가 — 위임 면제의 공통 열쇠다 (v8.181)."""
    if root is None:
        return False
    try:
        return in_section_node(root, root / doc.rel.split("/")[0], doc)
    except Exception:
        return False


def check_upstream(doc: Doc, root: Path | None = None) -> list[Finding]:
    """L2 상위 링크 표기 누락 — 계획서 · 사슬 문서 · `phase` 가 대상이다 ([체계 §5.9]<!--r333758366061-->)."""
    if doc.frozen_lines:
        return []
    # 🔴 «절 노드» 의 조각은 상위를 진입점에 위임한다 (v8.181) — 조각마다 적으면
    #    같은 상위가 열넷에 복제되고, 상위가 바뀔 때 한쪽만 고쳐진다.
    if _is_fragment(root, doc):
        return []
    parts = doc.rel.split("/")
    # v7.19 — 도구형의 `Implementation/<기능>/`(단층)도 본다. 사슬을 잇는 것이 그쪽이기 때문이다.
    #   🔴 제품형의 `Implementation/<Unit>/<Feature>/`(2단)는 «제외»한다 — 이유가 둘이다.
    #      (1) 추적성 표현이 다르다. [체계 §4.8.1]<!--r437816781805--> 은 그쪽에 frontmatter `implements:` 를 규정한다.
    #      (2) 실측(2026-07-31): 켜면 triangle_game 36 + md_to_video 33 = 69건이 한꺼번에 뜬다.
    #          L 계열은 hook H2 가 «되먹이므로», 그 저장소에서 계획서를 고칠 때마다 exit 2 가 난다.
    #          체계 §7 — 자리 잡기 전에 켜면 경보만 쌓인다. 그쪽은 별도 판단으로 연다.
    #   🔴 깊이로 유형을 «추정»한다 — 검사기는 프로젝트 유형을 모른다. 대리 지표임을 밝혀 둔다.
    is_works = "Works" in parts
    is_tool_impl = "Implementation" in parts and len(parts) == 4
    # 🔴 사슬 문서도 본다 (2026-08-25 · [체계 §5.1.1]<!--r561244327749--> 계열 표).
    #    규격은 「사슬 문서 · Works 계획서 → `상위` 또는 `변경 대상`」인데
    #    재는 자리가 «Works 쪽에만» 있어 진입점급 8건이 어느 검사에도 안 걸렸다.
    #    폴더가 된 설계 조각은 `rule_file` 이라 여기 오지 않는다 — `D12` 가 본다.
    kind = (doc.frontmatter.get("type") or "").strip()
    is_chain = kind in UPSTREAM_LINK_TYPES
    # 🔴 `phase` 도 본다 (체계 v8.160 · 2026-08-30) — 사슬의 «잎» 이라 그것만 열면 위가 안 보인다.
    #    🔴 `v8.158` 이 「`검사 L2` 가 이미 잰다」로 적었으나 «거짓» 이었다 — 그때 이 함수는
    #       그 계열을 한 건도 보지 않았다(실측: 지적 0건 · 두 행이 다 없는 문서 104건).
    #    `검사 D12` 로 받지 «않는» 이유는 AND 이기 때문이다 — 「상위」와 「변경 대상」이 둘 다 옳다.
    #    박제를 건너뛰므로 실물 361건 중 «살아 있는» 11건만 받는다 — 늘어난 지적 8건.
    is_leaf = kind == "phase"
    if not (is_chain or is_leaf) and (doc.name not in PLAN_NAMES or not (is_works or is_tool_impl)):
        return []
    window = _head_window(doc)
    head = "\n".join(window)
    if any(UPSTREAM_LABEL.match(l) for l in window):
        return []
    if UPSTREAM_NONE.search(head):
        return []                                  # 「없다」를 밝힌 것도 규격을 지킨 것이다
    return [finding("L2.missing_upstream_link", doc.rel, 1, DL.t("L2.three_forms"))]


FORM_ROW = re.compile(rf"^\|\s*\**형태{GLOSS}\**\s*\|(.*)\|")      # `SDD_Top` 머리글의 「형태」 행

# type → `implements` 가 가리켜야 할 «계열» ([체계 §5.2.5]<!--r619387331328-->). 🔴 «있으면 대조» 다 —
#   「없으면 지적」은 오탐이 확실하다: 도구형 `SyRS` 는 꼭대기라 위가 없고,
#   지도형 `SDD_Top` 은 요구를 직접 받지 않으며, `MRS` 는 사슬의 시작이다.
CHAIN_SERIES = {
    "ocd":          (("MRS-",),            "`MRS` 항목"),
    "syrs":         (("OC-", "MRS-"),      "`OCD` 시나리오 (없으면 `MRS`)"),
    "sdd":          (("SR-",),             "`SyRS` 요구"),
    # 🔴 과도기 `SDD` 를 «뺐다» (v8.74 · 5단) — 실물 10건이 붙은 뒤에 좁혔다.
    #    되돌릴 때는 `"SDD"` 를 다시 넣는다. 순서를 뒤집으면 `feature_plan` 6건이 그 자리에서 운다.
    "feature_plan": (("DD-",),             "설계 항목 — `DD-<약칭>-NN`"),
    "test":         (("Implementation/",), "구현 — `Implementation/<Unit>/<Feature>`"),
}


# 이행표를 «갖는» 계열 — [체계 §4.4.2]<!--r399211200371-->. `Implementation` 은 `implements` 가 정본이라 뺀다.
#   🔴 `ocd` 는 «저장소에 MRS 가 있을 때만» 이라 문서 하나로 판정할 수 없다 — 지금은 안 잰다.
IMPL_TABLE_TYPES = ("syrs", "sdd")
MISMATCH_SHOW = 6          # 어긋난 ID 를 몇 개까지 보이나 — 줄이 길어지면 안 읽힌다


def _upper_ids(doc: Doc, prefixes: tuple) -> set:
    """첫 칸에 든 «상위 계열» ID 집합 — 이행표의 일반형 ([체계 §4.4.2]<!--r399211200371-->).

    🔴 «행 수» 가 아니라 «집합» 이다(v8.145) — `implements` 와 맞대려면 값이 필요하다.
       종전 `_upper_rows` 는 세기만 해서 *"표가 있나"* 까지만 답할 수 있었다.
    """
    pat = re.compile("|".join(re.escape(p) + r"\d+" for p in prefixes))
    out: set = set()
    for i, line in enumerate(doc.lines):
        if doc.in_fence[i] or not line.startswith("|") or line.count("|") < 3:
            continue
        out |= set(pat.findall(line.split("|")[1]))
    return out


def check_chain(doc: Doc, root: Path = None,
                docs: str = "documents") -> list[Finding]:
    """D10 `implements` 가 사슬 규격과 어긋난다 ([체계 §5.2.5]<!--r619387331328--> · [체계 §4.4.1]<!--r750361799249-->).

    두 갈래를 한 코드로 본다 — 둘 다 «사슬 선언이 규격과 어긋났다» 는 한 사실이다.
      (1) 계열 대조 — 그 층이 가리켜야 할 «바로 위» 계열인가. 값이 있을 때만 본다.
      (2) 형태 대조 — **사슬형** `SDD_Top` 인데 `implements` 가 없다.

    🔴 (2) 는 «형태 행» 을 근거로 삼는다 — `sub/` 유무로 유도하지 «않는다»(v8.58 기각).
       경로로 유도하면 폴더를 옮기는 것이 판정을 바꾼다.
    """
    if doc.frozen_lines:
        return []
    kind = (doc.frontmatter.get("type") or "").strip()
    # 🔴 `fm_list` 를 쓴다 — `doc.frontmatter` 는 «한 줄 = 한 값» 이라 여러 줄 목록에서
    #    뒷줄을 잃는다. 실측(2026-08-26): `SyRS` 의 `implements` 9건 중 5건만 읽혀
    #    이행표 대조가 «없는 어긋남» 을 냈다.
    items = fm_list(doc, "implements")
    out: list[Finding] = []
    if items and kind in CHAIN_SERIES:
        prefixes, what = CHAIN_SERIES[kind]
        bad = [x for x in items if not x.startswith(prefixes)]
        if bad:
            out.append(finding("D10.implements_off_lineage", doc.rel, 1, DL.t("D10.link_one_step"),
                               v1=' · '.join((repr(x) for x in bad)),
                               kind=kind,
                               what=what))
    # 🔴 상위를 «선언» 했으면 어느 항목이 받는지 표로 밝힌다 ([체계 §4.4.2]<!--r399211200371--> · v8.144).
    #    형태는 층마다 다르고 공통은 «첫 칸이 상위» 라는 것뿐이다 —
    #    `SDD` 는 `SR- | §N`, `SyRS` 는 `OC- | SR-` 다. 그래서 «첫 칸» 만 본다.
    if kind in IMPL_TABLE_TYPES and items:
        pre = CHAIN_SERIES[kind][0]
        # 🔴 새 자리 우선 — 없으면 그 문서의 표 첫 칸(병행 수용 · 2026-08-28)
        rows = upper_of(doc, pre, root, docs) if root else _upper_ids(doc, pre)
        mine = {x for x in items if x.startswith(pre)}   # 계열 밖은 위에서 이미 지적했다
        if not rows:
            # 🔴 표가 있어도 «어느 설계» 칸이 옛 이름이면 0 이 된다 — 원인을 함께 말한다
            #    ([SDD_RM §10.8]<!--r914058460555-->). 이름은 고치지 않는다 — 옛 이름이 어느 파일인지는 개명 이력이 안다.
            unknown = _unknown_design_names(root, docs) if root and kind == "sdd" else []
            if unknown:
                out.append(finding("D10.no_declaration_unknown_design", doc.rel, 1, DL.t("D10.use_file_name"),
                                   v1=' · '.join((f'«{n}»' for n in unknown[:MISMATCH_SHOW]))))
            else:
                out.append(finding("D10.no_declaration_zero_rows", doc.rel, 1, DL.t("D10.write_in_section4")))
        elif mine != rows:
            # 🔴 어느 쪽이 옳은지 판정하지 «않는다» — 다른 것만 알린다 (SR-28 · [체계 §4.4.2]<!--r399211200371-->).
            gap = []
            if mine - rows:
                gap.append(DL.t("D10.only_in_list", ids=" · ".join(sorted(mine - rows)[:MISMATCH_SHOW])))
            if rows - mine:
                gap.append(DL.t("D10.only_in_declaration", ids=" · ".join(sorted(rows - mine)[:MISMATCH_SHOW])))
            out.append(finding("D10.implements_declaration_mismatch", doc.rel, 1, DL.t("D10.align_both"),
                               v1=' / '.join(gap)))
    # 🔴 「형태」 판정은 «진입점 선언» 이 연다 (v8.184) — 종전에는 `type: sdd_top` 이었다.
    if kind == "sdd" and _is_entry(doc) and not items:
        form = next((m for m in (FORM_ROW.match(l) for l in _head_window(doc)) if m), None)
        cell = form.group(1).strip() if form else ""          # 빈 칸 · 없는 행은 `D12` 의 몫이다
        value = SW.first_named(cell, *SW.FORM_VALUES)
        if value == "value.form.chain":
            out.append(finding("D10.chain_top_without_implements", doc.rel, 1,
                               DL.t("D10.state_received_requirement")))
        elif cell and value is None:
            # 🔴 뜻을 짐작하지 않는다 — 조용하면 이 대조가 꺼진 것을 «통과» 로 읽는다([DD-RM-91]<!--r358318052856-->).
            out.append(finding("D10.form_value_unread", doc.rel, 1,
                               DL.t("D10.form_value_unread_fix"), v1=cell.replace("**", "")))
    return out


# ── D12 계열별 필수 행 ([체계 §5.1.1]<!--r561244327749-->) ──────────────────────────────
# 🔴 이 표는 [체계 §5.1.1]<!--r561244327749--> 의 «계열 표» 를 옮긴 것이다 — 두 곳에 있으므로 드리프트 위험이 있다.
#    계열을 늘릴 때 «양쪽을 함께» 고친다. 기계 대조는 두지 않았다(지금은 과설계다).
# 🔴 라벨은 «낱말 포함» 으로 본다 — 「이 절의 변경 이력」도 「변경이력」 행이다([체계 §5.1.1]<!--r561244327749-->).
#    실측(2026-08-17): 같은 `rule_file` 에서 두 표기가 12 : 10 으로 갈려 있었다.
HEADER_ROWS = {   # 값은 구조 낱말표의 이름이다(DD-RM-91) — 낱말은 `SW.has` 가 문서 언어로 고른다
    "rule_file":       ("label.entry_point", "label.this_file", "label.terms", "label.changes"),
    "moc":             ("label.entry_point", "label.nature"),
    "glossary":        ("label.entry_point", "label.nature"),
    "changelog":       ("label.entry_point", "label.nature"),
    "changelog_index": ("label.entry_point", "label.nature"),
    "changelog_entry": ("label.target", "label.index", "label.nature"),
    "decision":        ("label.nature",),
    "completed":       ("label.entry_point", "label.nature"),
    "completed_entry": ("label.range", "label.background", "label.nature"),
    "sdd":             ("label.entry_point",),               # 「ID 접두」는 조건부 — 아래
    # Implementation 계열 (v8.158) — 「상위」·「변경 대상」은 `검사 L2` 가 재므로 겹쳐 넣지 않는다.
    # 🔴 `phase` 는 «일부러» 없다 — 그 계열의 최다 행 「변경 대상」을 L2 가 이미 잰다.
    "feature_plan":    ("label.progress",),                 # 진척서로 내려가는 길
    "feature_task":    ("label.entry_point",),               # 계획서로 올라가는 길
    # 씨앗과 생성 구역의 경계를 머리글이 밝힌다 (v8.152).
    "traceability":    ("label.nature", "label.generated"),
}
ROW_LABEL = re.compile(rf"^\|\s*\**([^|*]+?)\**{GLOSS}\s*\|")


def row_label(line: str) -> str | None:
    """머리글 표 첫 칸의 열쇠 — 병기를 뗀 뒤 20자 안이어야 열쇠로 본다(DD-RM-59).

    🔴 종전에는 칸의 «앞 20자» 만 읽어, 병기를 붙인 열쇠(`완료 이력 (Completed History)`)를 못 읽었다.
       길이는 병기를 «뗀 뒤» 잰다 — 20자 제한의 뜻(본문 문장을 열쇠로 오인하지 않는다)은 그대로다.
    """
    m = ROW_LABEL.match(line)
    if not m:
        return None
    label = strip_gloss(m.group(1).strip())
    return label if len(label) <= 20 else None


# 🔴 «두면 안 되는» 행 — 축이 `D12` 와 반대다 ([체계 §5.1.1]<!--r561244327749--> · v8.143).
#    「수명주기」는 `type` 에서 «유도된다»([체계 §5.2.2]<!--r724679467044-->). 표에 또 적으면 두 곳이 갈린다 —
#    실측(v8.58): 판정 가능한 125건 중 29건이 유도값과 어긋나 있었다.
#    🔴 «낱말 포함» 으로 본다 — `D12` 의 라벨 판정과 같은 규율이다.
FORBIDDEN_ROWS = ("수명주기",)


HEAD_TABLE_MARK = "head_table"          # `<!--tag:head_table-->` — 머리글 표 «선언»


def _declares_head_table(line: str) -> bool:
    """그 줄이 머리글 표를 «선언» 하나 — 판정은 `_declares_mark` 가 갖는다."""
    return _declares_mark(line, HEAD_TABLE_MARK)


def _declares_mark(line: str, mark: str) -> bool:
    """그 줄이 표지 `mark` 를 «선언» 하나 — 백틱 «안» 은 인용이지 선언이 아니다.

    🔴 머리글 표(`head_table`)와 분류표(`category_table` · [DD-RM-98]<!--r315226277865-->)가 같은 규율을 쓴다 —
       두 벌로 두면 «홀로 선 줄» 판정이 한쪽만 고쳐진다(작업 원칙 WP-3.7).

    🔴 실물에서 바로 물렸다 — `Project_Task` 의 `Q-229` 칸이 이 표기를 «설명» 하고 있어
       거르지 않으면 그 줄이 선언으로 잡힌다(2026-09-09 착수 당일 · 3건).
       `directive_spans` 가 같은 이유로 `INLINE_SPAN` 을 본다.
    """
    for m in TAG_DIRECTIVE.finditer(line):
        if mark not in m.group(1).split(","):
            continue
        if any(s.start() <= m.start() < s.end() for s in INLINE_SPAN.finditer(line)):
            continue                       # 인용이다
        # 🔴 «홀로 선 줄» 이어야 선언이다 ([체계 §5.3.1]<!--r813540782699--> 범위 4 · v8.191).
        #    줄 안에 다른 내용이 있으면 그것은 «그 줄» 을 말하는 것이라 선언이 아니다.
        if line[:m.start()].strip() or line[m.end():].strip():
            continue
        return True
    return False


def check_head_table_mark(doc: Doc) -> list[Finding]:
    """D44 머리글 표 «선언» 과 «추론» 이 다른 표를 가리킨다 (Q-229 · 2026-09-09).

    🔴 «대체» 가 아니라 «대조» 다 — 선언이 추론을 밀어내면 그 판정이 굳어
       **되물을 수 없게 된다.** 둘을 나란히 두고 갈릴 때만 짚는다.
       `검사 D33`(이행표와 설계 선언)이 같은 꼴이다.
    🔴 어느 쪽이 옳은지는 «판정하지 않는다» — 사람이 읽는다([SR-28]).
       추론이 틀렸으면 규칙을 고치고, 선언이 틀렸으면 그 한 줄을 옮긴다.
       **고치는 단위가 «규칙» 에서 «문서» 로 내려가는 것**이 이 검사의 값이다.
    🔴 «선언이 없다» 는 안 잰다 — 심는 것은 생성기 몫이고
       밖 저장소·새 문서에는 없는 것이 정상이다. 있는데 어긋날 때만 운다.
    """
    marks = [i for i, l in enumerate(doc.lines)
             if not doc.in_fence[i] and _declares_head_table(l)]
    span = head_table_span(doc.lines, doc.in_fence)
    out: list[Finding] = []
    if not marks:
        # 🔴 «없다» 도 잡는다 — 오류다 (사용자 결정 2026-09-09 · 체계 v8.191).
        #    선언이 «원칙» 이 된 이상 없는 것은 결함이지 «아직 안 한 것» 이 아니다.
        #    🔴 «생성물» 은 뺀다 — 다시 만들면 사라져 붙일 수 없다([체계 §5.1.1]<!--r561244327749-->).
        if span is None or (doc.frontmatter.get("type") or "").strip() in GENERATED_INDEX_TYPES:
            return []
        return [finding("D44.no_declaration", doc.rel, span[0] + 1, DL.t("D44.no_declaration_fix"))]
    if len(marks) > 1:
        out.append(finding("D44.multiple_declarations", doc.rel, marks[1] + 1,
                           DL.t("D44.multiple_declarations_fix"),
                           n_marks=len(marks)))
    if span is None:
        out.append(finding("D44.inference_not_found", doc.rel, marks[0] + 1, DL.t("D44.mismatch_fix")))
        return out
    if marks[0] != span[0] - 1:
        out.append(finding("D44.inference_differs", doc.rel, marks[0] + 1, DL.t("D44.mismatch_fix"),
                           v1=span[0] + 1))
    return out


def check_forbidden_rows(doc: Doc) -> list[Finding]:
    """D24 머리글 표에 «두면 안 되는» 행이 있다 ([체계 §5.1.1]<!--r561244327749--> · 2026-08-26).

    🔴 «문서 단위» 다 — 머리글 표만 보므로 파일 하나로 판정된다.
    🔴 래칫이다 — 실측 137건·20계열을 기준선이 흡수하고 새것만 막는다.
       고치는 것은 [체계 §6.4]<!--r612884306329--> 의 「손댈 때 함께」가 맡는다.
    """
    kind = (doc.frontmatter.get("type") or "").strip()
    if not kind or kind in LEGACY_TYPE or kind == "stub" or kind not in VALID_TYPE:
        return []
    head = [doc.lines[i] for i in head_table_lines(doc)]
    out: list[Finding] = []
    for off, line in enumerate(head):
        label = row_label(line)
        if label is None:
            continue
        for bad in FORBIDDEN_ROWS:
            if bad in label:
                out.append(finding("D24.derived_row", doc.rel, doc.fm_end + 2 + off,
                                   DL.t("D24.derived_row_fix"),
                                   label=label))
                break
    return out


# ── D34 「제외」 행의 규격 ([체계 §5.1.1]<!--r561244327749--> · 2026-09-01) ─────────────
#   🔴 «있을 때만» 잰다 — 제외할 것이 없는 저장소가 있다.
#      필수 행으로 두면 그런 저장소에서 «빈 선언» 을 유도한다(`검사 D12` 의 ID 접두와 같은 규율).
EXCLUSION_LABEL = "label.excluded"           # 구조 낱말표의 이름(DD-RM-91)
# 🔴 값은 낱말표의 정의 밖 갈래가 갖는다(DD-RM-91 · SR-231) — 이름만 여기 둔다.
EXCLUSION_KIND = ("value.exclusion.by_definition", "value.exclusion.by_scope", "value.exclusion.conditional")
EXCLUSION_TRIGGER = "value.exclusion.trigger"
# 선언 안에서 «경로» 로 읽을 것 — 사슬 산출물의 이름이다.
EXCLUDED_PATH = re.compile(r"`([A-Za-z_][A-Za-z0-9_]*)/?`")


def check_exclusion_row(doc: Doc, root: Path) -> list[Finding]:
    """D34 「제외」 행이 성격·트리거를 밝혔나 · 그 경로가 실재하지 않나.

    🔴 셋을 한 코드로 묶었다 — 같은 행을 세 번 읽지 않는다.
    🔴 실재 대조가 이 검사의 값이다 — 2026-08-24 에 `README` 가 `OCD/` 를
       채택 범위와 제외 «양쪽» 에 적었고, 넷이 다 참이라 아무것도 울지 않았다.
    🔴 «문서 단위» 다 — 실재 대조가 파일 밖을 보지만 묻는 것은 «경로가 있나» 이지
       «다른 문서가 무엇을 말하나» 가 아니다. `검사 E3`(링크 목적지)와 같은 모양이라
       `run_one` 에도 넣는다.
    🔴 «계열» 로 가른다 — 규격이 정하는 자리는 **문서 지도의 행 하나뿐**이다.
       낱말로만 보면 「백틱 제외」·「숫자 제외」 같은 «다른 뜻» 의 표 행을 문다
       (2026-09-01 실측 3건).
    """
    if (doc.frontmatter.get("type") or "").strip() != "moc":
        return []
    head = [doc.lines[i] for i in head_table_lines(doc)]
    out: list[Finding] = []
    for off, line in enumerate(head):
        label = row_label(line)
        if label is None or not SW.has(label, EXCLUSION_LABEL):
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        body = cells[1] if len(cells) >= 2 else ""
        at = doc.fm_end + 2 + off
        if not any(w in body for n in EXCLUSION_KIND for w in SW.words(n)):
            out.append(finding("D34.no_kind", doc.rel, at, DL.t("D34.no_kind_fix")))
        elif (any(w in body for w in SW.words("value.exclusion.conditional"))
              and not any(t in body for t in SW.words(EXCLUSION_TRIGGER))):
            out.append(finding("D34.conditional_no_trigger", doc.rel, at,
                               DL.t("D34.conditional_no_trigger_fix")))
        # 🔴 실재 대조 — 「제외」했다는 것이 있으면 그 선언은 거짓이다.
        for name in EXCLUDED_PATH.findall(body):
            for cand in (root / "documents" / name, root / name):
                if cand.exists():
                    out.append(finding("D34.excluded_exists", doc.rel, at, DL.t("D34.excluded_exists_fix"),
                                       name=name))
                    break
        break                                  # 「제외」 행은 하나다
    return out


def check_header_rows(doc: Doc, root: Path | None = None) -> list[Finding]:
    """D12 계열별 «필수 행» 이 빠졌다 ([체계 §5.1.1]<!--r561244327749-->).

    🔴 «문서 단위» 다 — 머리글 표만 보므로 파일 하나로 판정된다.
    🔴 「ID 접두」는 **조건부** 다 — 항목 ID(`DD-`)를 하나라도 부여한 설계에만 걸린다.
       조건 없이 걸면 항목이 0 인 설계에서 «빈 선언» 을 유도한다(`ADR-DS-0014` 가 금한다).
    """
    kind = (doc.frontmatter.get("type") or "").strip()
    if not kind or kind in LEGACY_TYPE or kind == "stub" or kind not in VALID_TYPE:
        return []
    if kind not in HEADER_ROWS:
        return []
    head = [doc.lines[i] for i in head_table_lines(doc)]
    labels = [lb for lb in (row_label(l) for l in head) if lb is not None]
    need = list(HEADER_ROWS[kind])
    # 🔴 자기가 «진입점» 이면 「진입점」 행 대신 「형태」다 (v8.184 · [체계 §5.1.1]<!--r561244327749-->).
    #    가리킬 위가 없고, 사슬형/지도형을 그 행이 가른다([체계 §4.4.1]<!--r750361799249-->).
    #    종전에는 `type: sdd_top` 이 이 갈림을 담았다.
    #    🔴 `file` 만이다 — 「형태」는 «계열의 진입점»(사슬형/지도형)이 밝히는 것이고,
    #       `directory`(폴더가 된 설계의 진입점)는 그 갈림을 갖지 않는다.
    if kind == "sdd" and (doc.frontmatter.get("entrypoint") or "").strip() == "file":
        need = ["label.form"]
    # 🔴 «절 노드» 의 조각은 「ID 접두」를 진입점에 위임한다 (v8.181 · ADR-DS-0028).
    #    조각마다 선언을 두면 정본이 열넷으로 갈린다 — 용어표를 위임한 것과 같은 축이다.
    if kind == "sdd" and not _is_fragment(root, doc)             and any(DESIGN_ID.search(l) for l in doc.lines if l.startswith("#")):
        need.append("label.id_prefix")                    # 항목을 부여한 설계만
    out: list[Finding] = []
    # 🔴 라벨만 보면 «있는데 빈» 행을 통과시킨다 (2026-08-25).
    #    `—` 는 「해당 없음」을 밝힌 것이라 빈 칸이 아니다.
    for line in head:
        label = row_label(line)
        if label is None:
            continue
        if not SW.has(label, *need):
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) >= 2 and not cells[1]:
            out.append(finding("D12.empty_head_cell", doc.rel, doc.fm_end + 1,
                               DL.t("D12.mark_not_applicable"),
                               label=label))
    missing = [SW.written(n) for n in need if not any(SW.has(x, n) for x in labels)]
    if missing:
        out.append(finding("D12.missing_head_row", doc.rel, doc.fm_end + 1,
                           DL.t("D12.required_row", kind=kind),
                           v1='」·「'.join(missing)))
    return out


def check_references(doc: Doc, root: Path | None = None) -> list[Finding]:
    """R1 표지 없는 지칭어 (작업 원칙 WP-29).

    제외 — 박제·누적 문서 · 코드 펜스 · 변경이력 · 백틱 안 · 자기 절 참조 ·
           표에서 그 열 전체가 한 계열인 경우는 근사가 어려워 «표 행 전체»를 뺀다.

    🔴 「백틱 안 제외」는 «지칭어» 에만 걸고 «표지» 에는 걸지 않는다 (2026-08-04).
       종전에는 한 문자열로 둘을 다 처리해 `SDD` §3.4 가 걸렸다 — <!--tag:no_check,fixed-->
       백틱을 지울 때 표지까지 함께 지워졌기 때문이다. 오탐이 아니라 «부작용» 이었고,
       한 세션에서 세 번 걸린 뒤 원인을 찾았다.
       두 문자열의 «길이를 맞춰» 인덱스를 공유한다 — 하나는 내용을 비우고 하나는 백틱만 지운다.
    """
    if doc.frozen_lines:
        return []
    # 🔴 문서 언어가 한국어가 아닌 루트에서는 재지 않는다 — 표지 사전이 한국어뿐이다(DD-RM-60).
    #    건너뛴 사실은 `main` 이 한 줄로 남긴다(`[R1:skip]`) — 조용히 사라지면 «통과» 로 읽힌다.
    if SW.bound() != SW.BASE_LANGUAGE:
        return []
    mine = own_sections(doc)
    defined = own_identifiers(doc)
    # 🔴 root 가 없으면 상수 그대로다 — 설정을 «안 읽는» 것이 기본 동작이다 ([SDD_RM §5.6]<!--r957812193192-->)
    classes = ref_classes(root) if root is not None else REF_CLASSES
    sec_marks = section_marks(root) if root is not None else SECTION_MARKS
    # 🔴 창이 표지보다 좁으면 «넣어도 안 읽힌다» (2026-09-02) — 저장소가 더한 문서 이름은
    #    `conti_editor_design`(19자)처럼 기본 16자를 넘는다. 창은 「가까이 있나」를 재는
    #    것이지 「길이를 제한」하는 것이 아니므로, 더한 낱말이 들어갈 만큼만 넓힌다.
    back = max([LOOKBACK] + [len(k) + 2 for k in sec_marks]
               + [len(k) + 2 for _n, _p, ms, _w in classes for k in ms])
    out: list[Finding] = []
    for i, line in _live_lines(doc):
        # 🔴 숨은 번호는 «보이지 않는» 것이라 표지 거리(LOOKBACK)를 먹으면 안 된다.
        #    2026-08-18 실측: `체계 §2.1[적용범위]<!--r675…-->` 뒤의 `§1.3` 이 밀려 걸렸다.
        # 🔴 열쇠 붙은 별명 «안» 은 찾지 않는다 (2026-09-14 · 체계 §5.6 예외 7 · Q-251) —
        #    앞머리는 사전이 채운 값이다. `[doc-work §2.7]<!--r…-->` · `[H3코드환기]<!--r…-->` 가 걸렸다.
        line, keyed = keyed_alias_view(line)
        # 사람이 «예시» 로 표시한 자리는 빼고 본다 ([체계 §5.6]<!--r111260224460--> `R1` 예외 8 · Q-267).
        #   규칙을 가르치는 문서에는 «일부러 틀린 예» 가 있고, 그 줄은 박제라 문장을 고칠 수 없다.
        #   🔴 숨은번호를 «뺀» 줄에서 재야 아래 text·marked 와 인덱스가 같다 —
        #      keyed_alias_view 가 지운 것은 `<!--t/r번호-->` 뿐이고 지시 주석은 남는다.
        #   None = 줄 전체 · 구간 = 그 자리만 · [] = 안 걸림 (directive_spans 가 정본).
        quiet = directive_spans(line, "no_check")
        if quiet is None:
            continue
        bare = strip_quote(line)
        if bare.startswith("|"):        # 표는 헤더가 표지 노릇을 한다 (작업 원칙 WP-29 예외 2)
            continue
        # 지칭어를 «찾는» 대상 — 백틱 안은 표기 예시라 비운다. 길이는 유지한다(인덱스 공유)
        text = mask_spans(re.sub(r"`[^`]*`", lambda m: " " * len(m.group(0)), line), keyed + quiet)
        # 표지를 «읽는» 대상 — 백틱 문자만 지운다. `SDD` 도 표지로 인정한다
        marked = line.replace("`", " ")
        hits: list[str] = []
        for _name, pat, marks, want in classes:
            for mt in pat.finditer(text):
                tok = mt.group(0)
                if tok.strip("[]") in defined or tok in defined:
                    continue                      # 이 문서가 정의하는 식별자 — 자기 참조다
                # 🔴 `[11.6]` 처럼 «자기 절» 을 대괄호로 적은 것 (2026-09-02 · SR-32).
                #    § 참조에는 이 예외가 있었는데 대괄호 표기에만 없었다 —
                #    한 문서가 자기 `§11.6` 을 가리키는 것을 「작업 원칙」으로 읽었다.
                if tok.startswith("[") and tok.strip("[]") in mine:
                    continue
                pre = marked[max(0, mt.start() - back):mt.start()]
                if any(k in pre for k in marks):
                    continue
                hits.append(DL.t("R1.hit_form", tok=tok, want=want))
        for mt in SECTION_REF.finditer(text):
            num = mt.group(0)[1:]
            if any(s == num or s.startswith(num + ".") for s in mine):
                continue                          # 자기 절 참조 — 문맥이 종류를 정한다
            pre = marked[max(0, mt.start() - back):mt.start()]
            if any(k in pre for k in sec_marks):
                continue
            if ".md" in pre or pre.rstrip().endswith(")"):
                continue                          # 바로 앞 링크의 문서명이 표지 노릇을 한다
            hits.append(DL.t("R1.hit_which_doc", ref=mt.group(0)))
        if hits:
            out.append(finding("R1.unmarked_reference", doc.rel, i, line.strip()[:60],
                               v1=' · '.join(dict.fromkeys(hits))[:70]))
    return out


# ── D51 표지 사전에 없는 «되풀이 앞말» (SR-80 · [SDD_RM §5.7]<!--r296132464827--> · v8.210) ──────
#   🔴 `R1` 과 «같은 순회» 를 쓴다 — 저쪽이 안 보는 자리(박제·표·백틱)를 여기도 안 본다.
#      다르게 훑으면 「검사가 짚은 자리」와 「후보를 센 자리」가 갈려 답을 맞댈 수 없다.
#   🔴 **판정하지 않는다**(SR-28) — «이 저장소 어휘» 인지 «표지 누락» 인지는 사람이 읽는다.
#      내는 것은 후보 낱말과 그 횟수뿐이다.
PREV_WORD = re.compile(r"([가-힣A-Za-z_][가-힣A-Za-z0-9_]*)\W*$")
CAND_MIN = 3            # 🔴 «되풀이» 의 문턱 — 2 는 우연이 흔하다(좁게 시작한다)
CAND_TOP = 4            # 계열마다 몇 개까지 보일까 — 줄이 길어지면 안 읽힌다


D51_WHERE_SHOW = 3          # 후보 하나에 보일 자리 수 — 넘치면 «외 N»


def _where_list(places: list) -> str:
    """후보 하나의 자리 — 앞의 몇 곳만 보이고 나머지는 수로 줄인다."""
    head = places[:D51_WHERE_SHOW]
    rest = len(places) - len(head)
    return ", ".join(head) + (DL.t("check_docs.and_more", rest=rest) if rest > 0 else "")


def check_ref_mark_gap(root: Path, docs_dir: Path) -> list[Finding]:
    """D51 표지 사전에 없는 «되풀이 앞말» 이 있다 (SR-80).

    되풀이되는 앞말은 **그 저장소의 어휘**일 때가 많다 — 2026-09-11 실측에서
    두 저장소가 손으로 선언한 낱말 여덟이 이 신호로 전부 떠올랐다(오탐 0).
    흩어진 앞말은 **표지 누락**이며 그 자리는 `검사 R1` 이 이미 짚는다.
    """
    classes = ref_classes(root)
    sec = section_marks(root)
    back = max([LOOKBACK] + [len(k) + 2 for k in sec]
               + [len(k) + 2 for _n, _p, ms, _w in classes for k in ms])
    pre_of: dict = {}
    # 🔴 자리를 함께 모은다 (2026-11-12 `W4` · [DD-RM-48]<!--r296132464827-->) — 규격 · 설계 · ADR-0039 는
    #    «후보와 그 자리» 를 낸다. 종전에는 횟수만 모아 사람이 자리를 다시 찾았다.
    #    지적은 저장소마다 «한 건» 으로 둔다 — 경고 기준선이 건수를 센다.
    where_of: dict = {}
    for f in iter_docs(docs_dir):
        doc = load(f, root)
        if doc.frozen_lines:
            continue                              # `R1` 과 같다 — 박제는 안 본다
        mine, defined = own_sections(doc), own_identifiers(doc)
        for i, line in _live_lines(doc):
            line, keyed = keyed_alias_view(line)  # `R1` 과 같다 — 열쇠 붙은 별명 안은 후보가 아니다
            quiet = directive_spans(line, "no_check")   # `R1` 과 같다 — 예시로 표시한 자리(Q-267)
            if quiet is None:
                continue
            if strip_quote(line).startswith("|"):
                continue                          # 표는 헤더가 표지 노릇을 한다
            text = mask_spans(re.sub(r"`[^`]*`", lambda m: " " * len(m.group(0)), line), keyed + quiet)
            marked = line.replace("`", " ")
            for name, pat, marks, _w in classes:
                for mt in pat.finditer(text):
                    tok = mt.group(0)
                    if tok.strip("[]") in defined or tok in defined:
                        continue
                    if tok.startswith("[") and tok.strip("[]") in mine:
                        continue
                    pre = marked[max(0, mt.start() - back):mt.start()]
                    if any(k in pre for k in marks):
                        continue                  # 이미 표지가 붙었다 — 후보가 아니다
                    m = PREV_WORD.search(pre)
                    if m is None:
                        continue                  # 앞말이 없다 — 되풀이를 셀 수 없다
                    pre_of.setdefault(name, {}).setdefault(m.group(1), 0)
                    pre_of[name][m.group(1)] += 1
                    where_of.setdefault((name, m.group(1)), []).append(f"{doc.rel}:{i}")
    said = []
    for name in sorted(pre_of):
        top = sorted(pre_of[name].items(), key=lambda x: (-x[1], x[0]))
        rep = [(w, n) for w, n in top if n >= CAND_MIN][:CAND_TOP]
        if rep:
            said.append(f"{name}: " + " · ".join(
                DL.t("D51.word_count", word=w, n=n, where=_where_list(where_of.get((name, w), [])))
                for w, n in rep))
    if not said:
        return []
    ent = entry_dirs(root, docs_dir).get(docs_dir)
    where = ent.rel if ent else f"{docs_dir.name}"
    return [finding("D51.unknown_repeated_prefix", where, 1, DL.t("D51.unknown_repeated_prefix_fix"),
                    n_said=len(said),
                    v1=' / '.join(said))]


# ── R2: 가리키는 절이 실재하는가 ────────────────────────────────
#
# 🔴 E3 는 «그 경로에 파일이 있나» 까지만 본다. 절이 옮겨지면 링크는 살아 있는 채로
#    엉뚱한 곳을 가리키고, 클릭하면 파일은 열리는데 그 절이 없다.
#    2026-08-06 실측: 절 하나를 옮기자 «잔여 참조» 5건이 그렇게 남았고 검사 4종이 전부 통과했다.
#
# 🔴 R1 과 묻는 것이 다르다 — R1 은 «표지가 있나», R2 는 «그 표지가 맞나» 다.
#    같은 줄을 보면서 질문이 한 단계 깊다.

SEC_ONLY = re.compile(r"^\s*§[\d.]+(?:\s*·\s*§[\d.]+)*\s*$")
LINK_URL = re.compile(r"\]\(([^)#]+)")
REF_SEC = re.compile(r"(체계|짝 문서|SyRS|이 문서)\s*§(\d+(?:\.\d+)*)")


# 🔴 라벨을 «박지» 않는다 (2026-09-09 · [SDD_RM §16]<!--r266441506876--> · DD-RM-35).
#    skill 이름은 «폴더 이름» 이라 파일시스템에서 얻는다 — 표를 두면 skill 이 늘 때 낡는다.
@lru_cache(maxsize=None)
def _skill_labels(root_str: str) -> tuple:
    d = Path(root_str) / "skills"
    if not d.is_dir():
        return ()
    return tuple(sorted(p.parent.name for p in d.glob("*/SKILL.md")))


def unwrap_ref_labels(line: str, root_str: str) -> str:
    """코드 스팬을 지우되 «라벨만 든» 스팬은 살린다 (2026-09-09 · DD-RM-35).

    🔴 지배적 표기가 ``​`doc-work`​ §2.7`` 라, 통째로 지우면 **라벨만 사라져** <!--tag:no_check,fixed-->
       짝을 못 찾는다. 그렇다고 안 지우면 코드 예시가 지칭으로 잡힌다.
    그래서 «안이 라벨 하나뿐인» 스팬만 벗긴다 — 나머지는 종전처럼 지운다.
    """
    labs = set(("체계", "짝 문서", "SyRS", "이 문서")) | set(_skill_labels(root_str))

    def rep(m: "re.Match") -> str:
        inner = m.group(0)[1:-1]
        return inner if inner.strip() in labs else " " * len(m.group(0))

    return re.sub(r"`[^`]*`", rep, line)


@lru_cache(maxsize=None)
def ref_sec_re(root_str: str) -> "re.Pattern":
    """표지 + `§번호` — 라벨이 «백틱 안» 에 있어도 읽는다.

    🔴 종전에는 코드 스팬을 공백으로 지우고 봤다. 그런데 지배적 표기가
       ``​`doc-work`​ §2.7`` 라 **라벨만 지워져** 짝을 못 찾았다 — <!--tag:no_check,fixed-->
       백틱이 문제가 아니라 «라벨» 이 넷으로 박혀 있던 것이 먼저다.
    라벨 양옆의 백틱 «하나» 를 선택으로 둔다. 코드 펜스 «안» 은 부르는 쪽이 이미 뺀다.
    """
    labs = ("체계", "짝 문서", "SyRS", "이 문서") + _skill_labels(root_str)
    alt = "|".join(re.escape(x) for x in labs)
    return re.compile("`?(" + alt + ")`?" + r"\s*§(\d+(?:\.\d+)*)")


@lru_cache(maxsize=None)
def _section_index(path_str: str) -> frozenset[str] | None:
    """그 파일이 «번호 붙은 제목» 으로 갖는 절 번호. 파일이 없으면 None."""
    p = Path(path_str)
    if not p.is_file():
        return None
    out: set[str] = set()
    lines = p.read_text(encoding="utf-8", errors="replace").splitlines()
    mask = fence_mask(lines)
    for i, line in enumerate(lines):
        if mask[i]:
            continue
        m = HEADING_NUM.match(line)
        if m:
            out.add(m.group(1))
    return frozenset(out)


@lru_cache(maxsize=None)
def _ref_targets(root_str: str, docs: str) -> dict:
    """표지 → 대상 파일.

    🔴 대응표를 «하드코딩하지 않는다» — 진입점의 「절 → 파일 대응」 표에서 읽는다.
       체계가 파일을 다시 가르면 그 표만 고치면 되고 검사기는 그대로다.
       박아 두면 D3 가 겪은 «조용히 꺼짐» 이 여기서 되풀이된다.
    """
    root = Path(root_str)
    entry = root / docs / "documentation_system" / "README.md"
    if not entry.is_file():
        # 🔴 «같은 저장소의 다른 폴더» 와 «체계를 안 쓰는 저장소» 는 다르다.
        #    skills 축은 진입점이 documents/ 에 있다 — 포기 전에 그 자리를 한 번 더 본다.
        #    2026-08-18 실측: 이것이 없어 SKILL.md 의 절 참조 126건이 R2 를 못 받았다.
        entry = root / "documents" / "documentation_system" / "README.md"
    sysmap: dict[str, str] = {}
    pair: str | None = None
    if entry.is_file():
        for line in entry.read_text(encoding="utf-8", errors="replace").splitlines():
            if not line.startswith("|"):
                continue
            cells = [c.strip() for c in line.strip("|").split("|")]
            if len(cells) < 3:
                continue
            url = LINK_URL.search(cells[-1])
            if not url:
                continue
            tgt = str(resolved(entry.parent / url.group(1)))
            if SEC_ONLY.match(cells[0]):
                for num in re.findall(r"§([\d.]+)", cells[0]):
                    sysmap.setdefault(num, tgt)     # 「`§3 짝`」 은 위 정규식에서 걸러진다
            elif "짝" in cells[0]:
                pair = tgt
    syrs = sorted((root / docs).glob("SyRS/*SyRS*.md"))   # 개명 뒤 `000_SyRS_…` 도 문다
    out = {"체계": sysmap, "짝 문서": pair,
           "SyRS": str(syrs[0]) if len(syrs) == 1 else None}
    # 🔴 skill 은 «이름이 곧 자리» 다 (2026-09-09 · DD-RM-35) — 대응표를 두지 않는다.
    for name in _skill_labels(str(root)):
        out.setdefault(name, str(root / "skills" / name / "SKILL.md"))
    return out


def _completed_zone(doc: Doc) -> list[bool]:
    """`Project_Task` 의 «완료» 구역 — 누적이라 그때의 절 번호가 그대로 남는다([체계 §6.2]<!--r311804512308-->).

    🔴 아카이브 파일은 «전체가» 완료 구역이다 (2026-08-08) —
       절 머리 없이 항목만 담기므로 `## 완료` 를 찾는 방식이 통하지 않는다.
       놓치면 옛 항목이 면제를 잃어 R1·W2 경고가 한꺼번에 늘어난다.
    """
    flags = [False] * len(doc.lines)
    if in_completed_archive(doc.path) and doc.path.name.startswith(
            ("completed_", "entry_")):
        return [True] * len(doc.lines)
    if doc.name not in TASK_FILES:
        return flags
    on = False
    for i, line in enumerate(doc.lines):
        if line.startswith("## "):
            on = SW.has(line[3:], "section.done")
        flags[i] = on
    return flags



def _section_live(lab: str, num: str, tgts: dict, path: Path) -> bool | None:
    """그 표지·번호가 «지금 실재하는 절» 인가. 판정할 수 없으면 None ([체계 §5.3.1]<!--r813540782699-->).

    🔴 `R2` 와 `D16` 이 같은 물음을 쓴다 — 두 벌로 두면 한쪽만 고쳐져 갈라진다.
    """
    if lab == "이 문서":
        idx = _section_index(str(path))
    elif lab == "체계":
        parts = num.split(".")
        head, t = parts[0], None
        for k in range(len(parts), 0, -1):
            key = ".".join(parts[:k])
            t = tgts["체계"].get(key)
            if t:
                head = key
                break
        if not t or num == head:
            return None          # 「§N = 그 파일 전체」 — 판정하지 않는다
        idx = _section_index(t)
    else:
        t = tgts.get(lab)
        idx = _section_index(t) if t else None
    if not idx:
        return None
    return any(s == num or s.startswith(num + ".") for s in idx)


def check_record_row_keys(doc: Doc, root: Path,
                          docs: str = "documents") -> list[Finding]:
    """D16 기록 행의 «살아 있는» 절 참조에 열쇠가 없다 ([체계 §6.2.1]<!--r827212297369--> · v8.116).

    기록 행의 절 번호는 «그때의 사실» 이라 고치지 않는다. 그래서 그 절이 이사하면
    **어디로 갔는지 영원히 알 수 없다** — 실측(2026-08-22): 죽은 번호 19건.
    평문은 그대로 두고 **숨은 열쇠만** 덧붙여 다리를 남긴다.

    🔴 «죽은 번호» 에는 울지 «않는다» — 붙일 닻이 없어 고칠 수 없다.
       고칠 수 없는 것을 요구하면 경보 피로가 되고, 그러면 살아 있는 것도 안 보게 된다.
    🔴 박제도 «본다» — 기록 행이 사는 자리가 대개 박제다. 여기서 물러서면 판정이 비는다.
    """
    tgts = _ref_targets(str(root), docs)
    out: list[Finding] = []
    for i, line in _live_lines(doc):
        if not RECORD_ROW.match(line.strip()):
            continue
        if TAG_HIDDEN.search(line):
            continue                      # 이미 열쇠가 있다 (별명이 있든 없든)
        text = unwrap_ref_labels(line, str(root))
        for mt in ref_sec_re(str(root)).finditer(text):
            if _section_live(mt.group(1), mt.group(2), tgts, doc.path) is True:
                out.append(finding("D16.record_ref_without_key", doc.rel, i, DL.t("D16.append_key"),
                                   v1=mt.group(1),
                                   v2=mt.group(2)))
                break
    return out

# ── D23 판정이 난 대기열 항목이 예정·진행 중에 남았나 (예정 98 · 2026-08-25 · Q-290) ──
#   🔴 «막으려는 경로가 도는가» 로 판정했다 — `ADR-0020` 이 세운 축이다.
#      그 항목이 낸 검사는 경로가 안 돌아 기각됐고, 이것은 ADR 로 닫을 때마다 돈다.
#      실측(2026-08-25): 기각형 ADR 다섯 중 «하나» 가 `§2` 에 남아 있었다(오탐 0).
#   🔴 대리 지표다 — «기각형 낱말» 로 판정하므로 ADR 이 다른 말로 닫으면 조용하다.
#      낱말을 넓히면 「경위: 예정 98 에서 왔다」 같은 줄까지 삼킨다.
#   🔴 머리글 표가 «닫지 않음» 을 밝힌 번호는 재지 않는다 (Q-290 · 2026-09-30 · [체계 §4.13.1]<!--r498091526149-->).
#      판정 낱말이 «장치 하나» 를 두고 한 말이어도 창 안의 번호를 전부 «닫힌 것» 으로 읽었다 —
#      `triangle_game` ADR-0008 이 «진행 중» 항목을 «닫았다» 로 보고됐다.
#      실측(세 저장소 18쌍): «다른 작업이 닫은» 다섯이 전부 작업 안의 결정이었고
#      넷은 이미 「계기」·「경위」 행에 있었다. 이 규칙으로 ADR 이 닫은 12쌍 중 놓치는 것 0.
#      🔴 「대기열」 행«만» 보지 않는다 — 이 저장소 ADR 73건에 그 행이 0건이라 판정이 통째로 꺼진다.
#      🔴 «같은 줄» 로 좁히지 않는다 — 판정 낱말이 제목·「결정」 행에 있어 진짜 기각 3쌍을 놓친다.
QUEUE_CELL = re.compile(r"^\|\s*\*{0,2}대기열\*{0,2}\s*\|")
ADR_ORIGIN_CELL = re.compile(r"^\|\s*\*{0,2}(?:계기|경위)\*{0,2}\s*\|")
PARTIAL = re.compile(r"(선행|부분|일부)")
ADR_VERDICT = re.compile(r"(기각|지운다|닫는다|닫힌다|두지 않는다|만들지 않는다)")
ADR_HEAD_LINES = 30


# ── D30 은퇴 (2026-10-10 · v8.246 · Q-297) ─────────────────────────────────
#   진입점 «완료» 절을 이제 생성기가 쓴다 — `gen_completed_index.py --check` 가
#   `check_all` 16단계에서 «항목 수» 와 함께 기간 · «찼다» · 순서까지 맞댄다([체계 §4.13.2]<!--r263143846134-->).
#   🔴 이 검사는 «서로 다른 차수 번호» 를 세어 `366차` 겹침(항목 31)을 30 으로 통과시켰고,
#      초기 구간을 빼서 그 구간 하나뿐인 저장소(`triangle_game`)를 통째로 못 봤다.
#   생성기가 `check_all` 에 든 «뒤에» 지웠다 — `검사 D7` 과 같은 차례다. 번호는 다시 쓰지 않는다.


def check_entrypoint_integrity(root: Path, docs_dir: Path) -> list[Finding]:
    """D38·D39·D40 진입점 «선언» 의 무결성 ([체계 §5.2]<!--r703342184161--> · v8.181 · ADR-DS-0028).

    | 코드 | 무엇 | 등급 |
    |---|---|---|
    | `D38` | 한 폴더에 `file` 이 **둘 이상** | 오류 |
    | `D39` | `directory` 인데 **짝 폴더가 없다** | 오류 |
    | `D40` | 짝 폴더가 있는데 **선언이 없다** | 경고 |

    🔴 «폴더에 진입점이 없다» 는 만들지 «않는다» — 계열 폴더(`Analysis/` 43 ·
       `Decisions/` 35 · `Guide/` 6)와 못 갈라 **293건짜리 오탐**이 된다.
       그것을 선언할 축이 생기기 전에는 열지 않는다([체계 §5.6.2]<!--r502275761147--> 좁게 시작한다).
    """
    out: list[Finding] = []
    files: dict[Path, list] = {}
    declared: set = set()
    for f in iter_docs(docs_dir):
        if CACHE_DIR in f.parts:
            continue
        try:
            doc = load(f, root)
        except Exception:
            continue
        v = (doc.frontmatter.get("entrypoint") or "").strip()
        if v == "file":
            files.setdefault(f.parent, []).append(doc)
        elif v == "directory":
            pair = f.parent / f.name[:-3]
            if pair.is_dir():
                declared.add(pair)
            else:
                out.append(finding("D39.pair_folder_missing", doc.rel, 1, DL.t("D39.pair_folder_missing_fix"),
                                   v1=f.name[:-3]))
    for folder, docs in sorted(files.items()):
        if len(docs) > 1:
            names = " · ".join(sorted(d.rel.rsplit("/", 1)[-1] for d in docs))
            out.append(finding("D38.multiple_entrypoints", sorted((d.rel for d in docs))[0], 1,
                               DL.t("D38.multiple_entrypoints_fix"),
                               n_docs=len(docs),
                               names=names))
    # 짝 폴더가 있는데 아무도 «자기 것» 이라 선언하지 않았다
    for f in iter_docs(docs_dir):
        if CACHE_DIR in f.parts:
            continue
        pair = f.parent / f.name[:-3]
        if not pair.is_dir() or pair in declared:
            continue
        try:
            doc = load(f, root)
        except Exception:
            continue
        if (doc.frontmatter.get("entrypoint") or "").strip():
            continue
        out.append(finding("D40.undeclared_pair_folder", doc.rel, 1, DL.t("D40.undeclared_pair_folder_fix"),
                           name=pair.name))
    return out


def _name_in(name: str, text: str) -> bool:
    """이름이 낱말 경계로 나오나 — `020_b` 가 `020_bb` 안에서 잡히지 않게 한다."""
    return re.search(r"(?<![\w\-])" + re.escape(name) + r"(?![\w\-])", text) is not None


def check_entry_maps(root: Path, docs_dir: Path) -> list[Finding]:
    """D62 짝 폴더의 조각이 진입 파일의 지도에 없다 ([DD-RM-73]<!--r429803589467--> · SR-200 · 2026-11-13).

    🔴 이름이 «나오기만» 하면 된다 — 링크만 세면 트리 글로 지도를 둔 꼴이 통째로 운다
       (2026-11-13 실측: 따르는 저장소 하나에서 22건). 펜스 안도 센다 — 트리가 거기 있다.
    🔴 변경이력 구역은 세지 않는다 — «더했다» 는 기록이 지도는 아니다.
    🔴 `entrypoint: file` 폴더 진입점은 보지 않는다 — 나뉜 문서가 아니라 지도 의무가 없다
       (넓히면 2026-11-13 실측 44건 — `D38` 이 «폴더에 진입점이 없다» 를 버린 것과 같은 자리).
    🔴 방향은 하나다 — 지도에 있는데 조각이 없는 링크는 `E3` 가 받는다.
    """
    out: list[Finding] = []
    for f in iter_docs(docs_dir):
        if CACHE_DIR in f.parts:
            continue
        try:
            doc = load(f, root)
        except Exception:
            continue
        if (doc.frontmatter.get("entrypoint") or "").strip() != "directory":
            continue
        pair = f.parent / f.name[:-3]
        if not pair.is_dir():
            continue                         # 짝 폴더가 없는 것은 `D39` 다
        text = chr(10).join(line for i, line in enumerate(doc.lines)
                            if i > doc.fm_end and not doc.in_changelog[i])
        for k in sorted(pair.glob("*.md")):
            if k.is_file() and not (_name_in(k.name, text) or _name_in(k.stem, text)):
                out.append(finding("D62.piece_missing_from_map", doc.rel, 1,
                                   DL.t("D62.piece_missing_from_map_fix"),
                                   name=pair.name,
                                   name2=k.name))
    return out


FEATURE_TASK_LINK = re.compile(r"\]\([^)#\s]*?Implementation/([^/)\s]+)/([^/)\s]+)/feature_task\.md\)")


def check_feature_tables(root: Path, docs_dir: Path) -> list[Finding]:
    """D63 설계의 Feature 표에 그 Unit 의 Feature 가 빠졌다 ([DD-RM-74]<!--r607084416161--> · SR-201 · 2026-11-13).

    🔴 표를 «두라» 는 검사가 아니다 — `feature_task.md` 를 하나도 안 가리키는 설계는 침묵한다.
       설계가 하위 문서의 목록을 담지 않는 것이 기본이다([체계 §5.9]<!--r333758366061--> (1)).
    🔴 Unit 은 링크 경로가 정한다 — `D31` 의 지도 표를 읽지 않는다. Unit 마다 따로 맞댄다.
    """
    impl = docs_dir / "Implementation"
    if not impl.is_dir():
        return []
    out: list[Finding] = []
    for f in iter_docs(docs_dir):
        if CACHE_DIR in f.parts:
            continue
        try:
            doc = load(f, root)
        except Exception:
            continue
        if (doc.frontmatter.get("type") or "").strip() != "sdd":
            continue
        linked: dict[str, set] = {}
        for i, line in enumerate(doc.lines):
            if doc.in_fence[i] or doc.in_changelog[i]:
                continue
            for m in FEATURE_TASK_LINK.finditer(line):
                linked.setdefault(m.group(1), set()).add(m.group(2))
        for unit, feats in sorted(linked.items()):
            ud = impl / unit
            if not ud.is_dir():
                continue
            real = {p.parent.name for p in ud.glob("*/feature_task.md")}
            miss = sorted(real - feats)
            if miss:
                out.append(finding("D63.features_missing_from_table", doc.rel, 1,
                                   DL.t("D63.features_missing_from_table_fix"),
                                   unit=unit,
                                   n_miss=len(miss),
                                   v1=' · '.join(miss)))
    return out


# ── D64 `SKILL.md` 가 한 번 읽기 상한을 넘었다 ([DD-RM-75]<!--r499009739818--> · SR-202 · 2026-11-13) ──
#   🔴 바이트로 잰다 — 검사기에 토크나이저를 들이지 않는다. 어림 토큰은 알림에만 쓴다.
#   🔴 문서 단위다 — `run` 과 `run_one` 둘 다 부른다. hook `H2` 가 `skills/` 편집을 본다.
SKILL_BODY = re.compile(r"^skills/[^/]+/SKILL\.md$")
SKILL_TOKENS_PER_BYTE = 0.4849   # 알림의 어림 토큰에만 — 2026-11-07 읽기 도구 실측 0.482 ~ 0.489(추정)


def check_skill_size(doc: Doc, th: "Thresholds") -> list[Finding]:
    """D64 skill 본문이 상한(`skill_read_bytes`)을 넘었다 — 곁 문서 · 다른 문서는 보지 않는다."""
    if not SKILL_BODY.match(doc.rel):
        return []
    n = doc.path.stat().st_size
    if n <= th.skill_read_bytes:
        return []
    return [finding("D64.skill_over_read_limit", doc.rel, 1, DL.t("D64.skill_over_read_limit_fix"),
                    v1=f'{n:,}',
                    v2=f'{int(n * SKILL_TOKENS_PER_BYTE):,}',
                    v3=f'{th.skill_read_bytes:,}')]


# ── D73 skill 의 설명이 정한 길이를 넘었다 ([DD-RM-104]<!--r489399932377--> · SR-265 · 2026-12-11) ──
#   🔴 글자로 잰다 — 설명은 읽기 도구가 아니라 skill 목록에 실리고, 그 예산이 글자로 정해져 있다.
#   🔴 문서 단위다 — `D64` 와 같은 자리에서 `run` 과 `run_one` 둘 다 부른다.
#   🔴 «꼴»(첫 문장에 무엇을 · 언제)은 재지 않는다 — 잘려 남는 길이는 관측값이다(DD-RM-104).
_FM_KEY = re.compile(r"^[A-Za-z_][\w-]*:")


def skill_description(doc: Doc) -> str | None:
    """frontmatter `description` 의 값을 한 문자열로 — 따옴표 한 줄 · 맨 값 · `>` · `|` 블록을 받는다.

    🔴 `doc.frontmatter` 는 «한 줄 = 한 값» 이라 블록 값(`>-`)에서 뒷줄을 잃는다 — 여기서 따로 읽는다.
    """
    lines = doc.lines[:doc.fm_end]
    for i, line in enumerate(lines):
        if not line.startswith("description:"):
            continue
        head = line.split(":", 1)[1].strip()
        rest = []
        for nxt in lines[i + 1:]:
            if _FM_KEY.match(nxt) or nxt.strip() == "---":
                break
            rest.append(nxt.strip())
        if head[:1] in (">", "|"):
            sep = "\n" if head[0] == "|" else " "
            return sep.join(x for x in rest if x)
        if head[:1] in ('"', "'"):
            q = head[0]
            body = " ".join([head] + [x for x in rest if x])
            body = body[1:-1] if body.endswith(q) and len(body) > 1 else body[1:]
            return body.replace('\\"', '"') if q == '"' else body.replace("''", "'")
        return " ".join([head] + [x for x in rest if x])
    return None


def check_skill_desc(doc: Doc, th: "Thresholds") -> list[Finding]:
    """D73 skill 설명이 상한(`skill_desc_chars`)을 넘었다 — 본문 · 곁 문서는 보지 않는다."""
    if not SKILL_BODY.match(doc.rel):
        return []
    desc = skill_description(doc)
    if desc is None:                     # 빠짐은 이 검사의 몫이 아니다(DD-RM-104 «침묵하는 자리»)
        return []
    n = len(desc)
    if n <= th.skill_desc_chars:
        return []
    return [finding("D73.skill_desc_over_limit", doc.rel, 1, DL.t("D73.skill_desc_over_limit_fix"),
                    v1=doc.rel.split("/")[1], v2=f'{n:,}', v3=f'{th.skill_desc_chars:,}')]


# ── D69 고쳐 나가는 문서가 나눌 만큼 커졌다 ([DD-RM-86]<!--r252669589737--> · SR-220 · 2026-11-17) ──
#   🔴 `D64` 와 같은 자리다 — 바이트로 재고, 문서 단위로 `run` 과 `run_one` 둘 다 부른다.
#   🔴 빼는 것 넷은 «새 표지» 를 만들지 않고 이미 있는 판정에 잇는다(skill `doc-split` 의 «나눌 문서인가»).
#      넷째(닫힌 작업 묶음 안)는 2026-11-17 실측에서 더했다 — 묶음 안 표는 `type: reference` 라 «갱신» 으로 읽힌다.
def _in_closed_bundle(doc: Doc) -> bool:
    """그 문서가 `Works/<묶음>/` 아래이고 그 묶음의 `work_plan.md` 가 `closed` 인가."""
    parts = Path(doc.rel).parts
    if "Works" not in parts:
        return False
    i = parts.index("Works")
    if len(parts) < i + 3:                 # `Works/README.md` 처럼 묶음 폴더 밖
        return False
    plan = doc.path.parents[len(parts) - i - 3] / "work_plan.md"
    if not plan.is_file():
        return False
    m = re.search(r"^status:\s*(.+)$", plan.read_text(encoding="utf-8", errors="replace")[:2000], re.M)
    return bool(m) and "closed" in m.group(1)


def check_doc_size(doc: Doc, th: "Thresholds") -> list[Finding]:
    """D69 고쳐 나가는 문서가 문턱(`doc_read_bytes`)을 넘었다 — 나눌지는 사람이 정한다."""
    if "documents" not in Path(doc.rel).parts:      # 문서 루트 밖 — `SKILL.md` 는 D64 가 갖는다
        return []
    if doc.lifecycle != UPDATE:                      # 박제 · 누적
        return []
    if doc.frontmatter.get("type", "") in GENERATED_INDEX_TYPES or "generated_by" in doc.frontmatter:
        return []
    # 🔴 이행표도 «기계가 만드는 문서» 다 — 줄은 생성기가 세우고 칸은 사람이 채운다(Q-551).
    #    `generated_by` 는 «사람이 고치면 안 된다» 라 못 쓰고, 생성물 `type` 은 칸의 가독성 검사까지 끈다.
    #    그래서 생성기와 `check_all` 15단계가 쓰는 그 경로로 알아본다 — 경로는 `migration_table_path` 한 곳이다.
    if doc.rel == MIGRATION_TABLE_REL:
        return []
    n = doc.path.stat().st_size
    if n <= th.doc_read_bytes:
        return []
    if _in_closed_bundle(doc):
        return []
    return [finding("D69.doc_large_enough_to_split", doc.rel, 1, DL.t("D69.doc_large_enough_to_split_fix"),
                    v1=f'{n:,}',
                    v2=f'{int(n * SKILL_TOKENS_PER_BYTE):,}',
                    v3=f'{th.doc_read_bytes:,}')]


# ── W17 변경이력 항목이 날짜로 시작하지 않는다 ([DD-RM-96]<!--r361789063150--> · SR-251 · 2026-12-02) ──
#   🔴 `D69` 와 같은 자리다 — 문서 하나로 판정이 끝나 `run` 과 `run_one` 둘 다 부른다.
#   🔴 구역은 `Doc.in_changelog` 를 그대로 쓴다 — 구역 판정을 여기서 따로 짓지 않는다(설계의 «바꾸지 않는다»).
#      `type: changelog` 파일은 본문 전체가 변경이력이다 — 제목이 «`SyRS` 변경이력» 처럼 구역 낱말로 열리지 않는다.
#   🔴 빼는 것 셋은 새 표지를 만들지 않는다 — 박제 · 생성물은 `D69` 와 같은 판정, 안내 줄은 «첫 날짜 항목 앞».
CHANGELOG_DATED_ITEM = re.compile(r"^[-*]\s+(?:\*\*|__)?\s*\d{4}-\d{2}-\d{2}")
CHANGELOG_TOP_ITEM = re.compile(r"^[-*]\s+\S")
CHANGELOG_SUBHEAD = re.compile(r"^ {0,3}(#{2,6})\s+(.*)$")
CHANGELOG_DATED_HEAD = re.compile(r"^(?:\*\*|__)?\s*\d{4}-\d{2}-\d{2}")


def check_changelog_entry_date(doc: Doc) -> list[Finding]:
    """W17 변경이력 항목(맨 바깥 목록 · `##` 이하 제목)이 날짜로 시작하지 않는다 — 문서마다 한 번 모아 알린다."""
    if doc.lifecycle == FROZEN:
        return []
    t = doc.frontmatter.get("type", "")
    if t in GENERATED_INDEX_TYPES or "generated_by" in doc.frontmatter:
        return []
    whole = t == "changelog"
    bad: list[int] = []
    seen_dated = under_dated = was_in = False
    dated_level = 0
    for i, line in enumerate(doc.lines):
        if i <= doc.fm_end and doc.fm_end:
            continue
        in_log = whole or doc.in_changelog[i]
        if not in_log:
            was_in = False
            continue
        if doc.in_fence[i]:
            continue
        if whole and GLOSSARY_HEADING.match(line):        # 변경이력 파일도 말미에 용어 요약표를 둔다 — 거기서 끝난다
            break
        if not whole and (not was_in or CHANGELOG_HEADING.match(line)):
            # 새 변경이력 구역이 열렸다 — «첫 날짜 항목 앞» 을 구역마다 다시 센다
            was_in = True
            seen_dated = under_dated = False
            if CHANGELOG_HEADING.match(line):
                continue
        h = CHANGELOG_SUBHEAD.match(line)
        if h:
            level = len(h.group(1))
            if under_dated and level > dated_level:      # 날짜 제목 아래의 작은 제목 — 그 날짜를 받는다
                continue
            under_dated = bool(CHANGELOG_DATED_HEAD.match(h.group(2)))
            if under_dated:
                seen_dated, dated_level = True, level
            elif seen_dated:
                bad.append(i + 1)
            continue
        if not CHANGELOG_TOP_ITEM.match(line):
            continue
        if CHANGELOG_DATED_ITEM.match(line):
            seen_dated = True
        elif seen_dated and not under_dated:
            bad.append(i + 1)
    if not bad:
        return []
    return [finding("W17.entry_without_date", doc.rel, bad[0], DL.t("W17.entry_without_date_fix"),
                    v1=len(bad),
                    v2=", ".join(str(n) for n in bad[:8]) + (" …" if len(bad) > 8 else ""))]


# ── W18 Feature 계획서 변경이력에 Phase 줄이 새로 쓰였다 ([DD-RM-105]<!--r930071486202--> · SR-266 · 2026-12-12) ──
#   🔴 `W17` 과 같은 자리다 — 문서 하나로 판정이 끝나 `run` 과 `run_one` 둘 다 부른다.
#   🔴 구역은 `Doc.in_changelog` 를 그대로 쓴다 — 짝 `CHANGELOG.md` 는 본문 전체가 변경이력이다(`W17` 과 같다).
#   🔴 «머리꼴» 로 가른다 — 날짜 머리 바로 뒤 첫 글이 Phase 링크인 항목. 2026-12-12 실측 117 개가 모두 이 꼴이었다.
#      섞인 항목(머리가 Phase 링크 · 꼬리에 계획서 고침)은 운다 · 머리 «뒤» 에서 Phase 를 가리키는 고침 항목은 침묵한다.
#   🔴 기준일 «당일» 과 그 앞은 세지 않는다 — 지우지 않는 그때의 사실이고(`ADR-DS-0033`), 판 전후가 섞이는 날이다.
#      값은 판 `v8.345` 변경로그 날짜다 — 저장소 설정으로 바꾸지 않는다(DD-RM-105).
#   🔴 «항목 단위» 다 — 문서마다 하나로 모으면 옛 줄이 있는 계획서에 새 줄이 더해져도 기준선이 못 잡는다.
PHASE_LINE_SINCE = "2026-12-12"
PHASE_LINE_HEAD = re.compile(
    r"^[-*]\s+(?:(?:\*\*|__)\s*(\d{4}-\d{2}-\d{2}).*?(?:\*\*|__)|(\d{4}-\d{2}-\d{2})(?:\s*\([^)]*\))?)"
    r"\s*(?:—|–|-|:)?\s*\[[^\]]*\]\((?:\./)?feature_task/phase_")


def _is_feature_plan_log(doc: Doc) -> bool:
    """Feature 계획서이거나, 같은 폴더에 `feature_plan.md` 를 둔 짝 `CHANGELOG.md` 인가."""
    t = doc.frontmatter.get("type", "")
    if t == "feature_plan":
        return True
    return (t == "changelog" and doc.name == "CHANGELOG.md"
            and (doc.path.parent / "feature_plan.md").is_file())


def check_feature_plan_phase_line(doc: Doc) -> list[Finding]:
    """W18 Feature 계획서 변경이력에 기준일 뒤 날짜의 Phase 줄이 있다 — 항목마다 하나씩 알린다."""
    if doc.lifecycle == FROZEN or "generated_by" in doc.frontmatter:
        return []
    if not _is_feature_plan_log(doc):
        return []
    whole = doc.frontmatter.get("type", "") == "changelog"
    out: list[Finding] = []
    for i, line in enumerate(doc.lines):
        if i <= doc.fm_end and doc.fm_end:
            continue
        if doc.in_fence[i] or not (whole or doc.in_changelog[i]):
            continue
        m = PHASE_LINE_HEAD.match(line)
        if not m:
            continue
        day = m.group(1) or m.group(2)
        if day <= PHASE_LINE_SINCE:
            continue
        out.append(finding("W18.phase_line", doc.rel, i + 1, DL.t("W18.phase_line_fix"), v1=day))
    return out


# ── D70 사슬 ID 분류 번호를 켠 project 의 번호 꼴 ([DD-RM-97]<!--r908782207240--> ~ [DD-RM-99]<!--r502980351306--> · SR-254 · 2026-12-03) ──
#   🔴 열쇠가 없으면 아무것도 읽지 않는다 — 기존 project 는 그대로다(사람 결정 «새 Project에서부터»).
#   🔴 정의처(닻이 있는 제목)만 잰다 — 정의 판정은 `_trace_definition`(D53) 을 그대로 쓴다.
#      인용까지 보면 한 어김이 인용 수만큼 운다.
#   🔴 분류표는 그 계열 진입 파일의 표지 `<!--tag:category_table-->` 아래 표다 — 열 이름(언어)에 기대지 않고 첫 열 두 자리만 읽는다.
#   🔴 순번 문턱의 알림은 자릿수를 늘리라고 권하지 않는다 — 새 분류를 연다(사람 결정 2026-12-03).
CHAIN_ID_SCHEME_KEY = "chain_id_scheme"
CHAIN_ID_SCHEMES = ("category2_serial2",)
CATEGORY_TABLE_MARK = "category_table"
CATEGORY_SERIAL_THRESHOLD = 90          # 한 분류의 순번 최대가 이 값 «이상» 이면 운다(DD-RM-99)
CATEGORY_CELL = re.compile(r"^\|\s*`?(\d{2})`?\s*\|")


def chain_id_scheme(root: Path) -> str | None:
    """켜진 번호 꼴 — 열쇠가 없거나 모르는 값이면 None(끈 것)."""
    v = _config_data(root).get(CHAIN_ID_SCHEME_KEY)
    return v if v in CHAIN_ID_SCHEMES else None


def check_chain_id_scheme_config(root: Path) -> list[Finding]:
    """D70 열쇠에 모르는 값이 있다 — 켜지 않고 한 줄 알린다(DD-RM-97 «모르는 값»)."""
    data = _config_data(root)
    if CHAIN_ID_SCHEME_KEY not in data or data[CHAIN_ID_SCHEME_KEY] in CHAIN_ID_SCHEMES:
        return []
    return [finding("D70.unknown_value", CONFIG_NAME, 1, DL.t("D70.unknown_value_fix",
                                                              known=" · ".join(CHAIN_ID_SCHEMES)),
                    value=data[CHAIN_ID_SCHEME_KEY])]


def _chain_entry_file(doc: Doc, root: Path) -> Path:
    """그 문서가 속한 사슬 문서의 진입 파일 — 폴더가 된 문서면 가장 가까운 `<폴더>.md`, 아니면 그 문서."""
    stop = resolved(root)
    for d in resolved(doc.path).parents:
        if d == stop or d.parent == d:
            break
        entry = d.parent / (d.name + ".md")
        if entry.is_file():
            return entry
    return doc.path


def _category_table(path: Path) -> frozenset | None:
    """진입 파일의 분류표 첫 열 두 자리들 — 선언 표지가 없으면 None."""
    try:
        lines = path.read_text(encoding="utf-8", errors="replace").splitlines()
    except OSError:
        return None
    fence = False
    for i, line in enumerate(lines):
        if line.lstrip().startswith(("```", "~~~")):
            fence = not fence
            continue
        if fence or not _declares_mark(line, CATEGORY_TABLE_MARK):
            continue
        cats = set()
        for row in lines[i + 1:]:
            if not row.lstrip().startswith("|"):
                break
            m = CATEGORY_CELL.match(row.strip())
            if m:
                cats.add(m.group(1))
        return frozenset(cats)
    return None


def check_chain_id_scheme(doc: Doc, root: Path) -> list[Finding]:
    """D70 켠 project 의 사슬 항목 정의처가 번호 꼴 넷 중 하나를 어긴다 — 경고 (DD-RM-99)."""
    kind = (doc.frontmatter.get("type") or "").strip()
    if kind not in TRACE_DEF_HEAD or chain_id_scheme(root) is None:
        return []
    # 🔴 골격 문서는 재지 않는다 — 작성예시 번호는 «항목» 이 아니라 형식 본보기다(DD-RM-99 · Q-579).
    #    골격이 남은 것은 검사 W3 이 알리고, 채우며 status 를 걷는 순간부터 잰다.
    if "skeleton" in doc.status:
        return []
    prefix = TRACE_DEF_HEAD[kind]
    table = None
    defs: list[tuple[int, str, str]] = []           # (줄, ID, 번호)
    for i, line in enumerate(doc.lines):
        if i < doc.fm_end or doc.in_fence[i]:
            continue
        hm = TRACE_HEADING.match(line)
        if not hm:
            continue
        text = hm.group(1)
        if text.lstrip().startswith("~~"):          # 철회 — 번호를 바꿀 수 없는 항목이다
            continue
        d = _trace_definition(kind, text)
        if d and d[0].startswith(prefix):
            defs.append((i + 1, d[0], d[0][len(prefix):]))
    if not defs:
        return []
    table = _category_table(_chain_entry_file(doc, root))
    out: list[Finding] = []
    if table is None:
        out.append(finding("D70.no_category_table", doc.rel, defs[0][0], DL.t("D70.no_category_table_fix"),
                           family=prefix.rstrip("-")))
    top: dict[str, tuple[int, int, str]] = {}       # 분류 → (순번 최대, 줄, ID)
    for ln, tid, num in defs:
        if len(num) != 4 or num[:2] == "00" or num[2:] == "00":
            out.append(finding("D70.not_four_digits", doc.rel, ln, DL.t("D70.not_four_digits_fix"), tid=tid))
            continue
        cat, serial = num[:2], int(num[2:])
        if table is not None and cat not in table:
            out.append(finding("D70.category_not_in_table", doc.rel, ln,
                               DL.t("D70.category_not_in_table_fix"), tid=tid, cat=cat))
        if serial > top.get(cat, (0, 0, ""))[0]:
            top[cat] = (serial, ln, tid)
    for cat, (serial, ln, tid) in sorted(top.items()):
        if serial >= CATEGORY_SERIAL_THRESHOLD:
            out.append(finding("D70.serial_threshold", doc.rel, ln, DL.t("D70.serial_threshold_fix"),
                               cat=cat, tid=tid, limit=CATEGORY_SERIAL_THRESHOLD))
    return out


# ── D71 설계 줄이 가리킨 요구의 문장을 거의 그대로 다시 적었다 ([DD-RM-101]<!--r237092263954--> · SR-258 · 2026-12-04) ──
#   🔴 맞대는 것은 그 줄이 «ID 로 가리킨» 요구뿐이다 — 모든 요구와 맞대면 같은 낱말을 쓰는 다른 요구에 걸린다.
#   🔴 과녁은 요구의 «요구» 단락(그 줄에서 빈 줄 앞까지)이다 — «왜» · «검증» 은 아니다.
#   🔴 포함률은 «요구 쪽 조각 가운데 설계 줄에 든 몫» 이다 — 합집합 몫(Jaccard)은 설계 몫을 덧붙일수록 작아진다.
#   🔴 요구 단락은 줄마다 맞대어 가장 큰 값을 잡는다 · 씻은 뒤 조각이 하한보다 적은 줄은 재지 않는다.
#   값 둘(문턱 · 하한)은 사람이 고른 값이다(2026-12-04 «Q-556 실측 — B 하한 12 (Recommended)» · 계획 6.4 (가)).
D71_GRAM = 4
D71_THRESHOLD = 0.5
D71_MIN_GRAMS = 12
_D71_HIDDEN = re.compile(r"<!--.*?-->")
_D71_LINK = re.compile(r"\]\([^)]*\)")
_D71_NONWORD = re.compile(r"[\W_]+")
_D71_REQ_CACHE: dict = {}


def _d71_clean(text: str) -> str:
    """두 쪽을 같은 꼴로 씻는다 — 숨은 표지 · 링크 주소 · 요구 ID · 공백 · 문장 부호 · 강조 표지를 뗀다."""
    text = _D71_HIDDEN.sub("", text)
    text = _D71_LINK.sub("]", text)
    text = REQ_ID.sub("", text)
    return _D71_NONWORD.sub("", text)


def _d71_grams(text: str) -> frozenset:
    return frozenset(text[i:i + D71_GRAM] for i in range(len(text) - D71_GRAM + 1))


def _d71_containment(req: str, line: str) -> float:
    """요구 쪽 조각 가운데 설계 줄에 든 몫 — 씻은 글자를 받는다."""
    g = _d71_grams(req)
    return len(g & _d71_grams(line)) / len(g) if g else 0.0


def _d71_docs_dir(doc: Doc) -> Path | None:
    """그 설계가 속한 문서 루트 — 가장 가까운 `SDD` 폴더의 부모. 없으면 None(침묵)."""
    for d in resolved(doc.path).parents:
        if d.name == "SDD":
            return d.parent
    return None


def _d71_requirements(root: Path, docs_dir: Path) -> dict:
    """같은 문서 루트 `SyRS` 의 살아 있는 요구 — ID → «요구» 단락 줄마다의 조각(하한 이상만)."""
    key = (str(root), str(docs_dir))
    if _CACHE_ON and key in _D71_REQ_CACHE:
        return _D71_REQ_CACHE[key]
    label = _bold(*SYRS_MUST)
    out: dict = {}
    for d in syrs_docs(root, docs_dir):
        lines = d.lines
        for i, line in enumerate(lines):
            if d.in_fence[i]:
                continue
            got = _syrs_head(line)
            if not got or got[1]:                     # 철회 — 지금 규칙이 아니다
                continue
            j = i + 1
            while j < len(lines) and not lines[j].startswith("#"):
                head = next((b for b in label if lines[j].startswith(b)), None)
                if head:
                    para = [lines[j][len(head):]]
                    k = j + 1
                    while k < len(lines) and lines[k].strip() and not lines[k].startswith("#"):
                        para.append(lines[k])
                        k += 1
                    grams = [g for g in (_d71_grams(_d71_clean(p)) for p in para) if len(g) >= D71_MIN_GRAMS]
                    if grams:
                        out[got[0]] = grams
                    break
                j += 1
    if _CACHE_ON:
        _D71_REQ_CACHE[key] = out
    return out


def check_requirement_restatement(doc: Doc, root: Path) -> list[Finding]:
    """D71 설계 줄이 ID 로 가리킨 요구의 «요구» 문장을 거의 그대로 옮겼다 — 경고 (DD-RM-101)."""
    if (doc.frontmatter.get("type") or "").strip() != "sdd" or doc.lifecycle == FROZEN \
            or "generated_by" in doc.frontmatter:
        return []
    docs_dir = _d71_docs_dir(doc)
    if docs_dir is None:
        return []
    reqs = None
    out: list[Finding] = []
    for i, line in enumerate(doc.lines):
        if (doc.fm_end and i <= doc.fm_end) or doc.in_fence[i] or doc.in_changelog[i]:
            continue
        ids = sorted(set(REQ_ID.findall(line)))
        if not ids:
            continue
        if reqs is None:
            reqs = _d71_requirements(root, docs_dir)
        mine = _d71_grams(_d71_clean(line))
        for rid in ids:
            parts = reqs.get(rid)
            if not parts:                             # 못 푼 ID 는 검사 D27 의 몫이다
                continue
            best = max(len(g & mine) / len(g) for g in parts)
            if best >= D71_THRESHOLD:
                out.append(finding("D71.restated_requirement", doc.rel, i + 1,
                                   DL.t("D71.restated_requirement_fix", tid=rid),
                                   tid=rid, ratio=f"{best:.2f}"))
    return out


def check_unit_design(root: Path, docs_dir: Path) -> list[Finding]:
    """D31 Unit 이 생겼는데 그 Unit 을 받는 설계가 없다 (SR-32 · 2026-08-29).

    🔴 «없는 것» 을 보는 검사다 — 그래서 분모가 필요하고, 그 분모가
       `implementation_units()` 다. 검사 서른은 대부분 «있는 것» 을 본다.

    🔴 방향은 하나다 — 「폴더에 있는데 지도에 없다」만 본다.
       반대(지도에 있는데 폴더가 없다)는 «아직 안 만든 것» 이라 결함이 아니다
       (`검사 D13` 이 방향을 하나로 둔 것과 같은 규율).

    🔴 이름으로 못 맞춘다 — 저장소마다 갈릴 수 있다(이 저장소는 `v8.168` 에 `SDD_<Unit>` 으로 맞췄다).
       그래서 «지도 표» 가 곧 선언이다. 선언된 `SDD` 진입점이 없거나 Unit 이 없는 저장소에서는 침묵한다 —
       진입점은 있는데 지도 표가 없으면 Unit 마다 «지도에 없다» 로 운다.
    """
    # 🔴 파일 «이름» 을 박지 않는다 (v8.181 · ADR-DS-0028) — 진입점은 선언이 정한다.
    #    종전에는 `SDD/SDD_Top.md` 를 박아 두어, 이름을 바꾸면 이 검사가
    #    «오류 없이» 꺼졌다(파일이 없으면 `return []` 이다).
    entry = entry_dirs(root, docs_dir).get(docs_dir / "SDD")
    units = implementation_units(root)
    if not units or entry is None:
        return []                        # 안 쓰는 저장소에서는 조용하다
    text = chr(10).join(entry.lines)
    rel = entry.rel
    missing = [u for u in units if f"`{u}/`" not in text]
    if not missing:
        return []
    return [finding("D31.unit_not_in_design_map", rel, 1, DL.t("D31.unit_not_in_design_map_fix"),
                    n_missing=len(missing),
                    v1=' · '.join(missing))]


# D23 이 보고하는 구역 — `_live_queue_rows()` 의 구역 번호 → (구역 제목의 중립 이름, 할 일) (Q-290).
#   🔴 알림에 끼우는 구역 이름은 그 루트의 문서 언어 낱말이다 — 표의 이름으로 고른다(DD-RM-92 · Q-509 3-3)
D23_ZONE = {
    1: ("section.in_progress", "D23.zone_running_fix"),   # (구역 제목 — 표의 이름, 할 일 — 알림 이름)
    2: ("section.planned", "D23.zone_queue_fix"),
}


def _adr_not_closing(a: "Doc", names_of) -> set[str]:
    """ADR 머리글 표가 «닫지 않음» 을 밝힌 번호 (Q-290 · [체계 §4.13.1]<!--r498091526149-->).

    | 행 | 뜻 |
    |---|---|
    | 「계기」·「경위」 | 이 ADR 이 그 항목에서 «나왔다» — 닫는 것은 그 작업이다 |
    | 「대기열」 + 「선행·부분·일부」 | 항목의 «일부» 를 정했다 — 계획서 갈래와 같은 규칙 |

    🔴 표가 밝힌 관계가 30줄 창의 판정 낱말보다 «먼저» 다 — 낱말은 대리 지표이고 표는 선언이다.
    🔴 밖 저장소의 번호는 뗀다 (Q-292) — 안 떼면 밖 번호가 이 저장소의 같은 번호를 판정에서 «빼 버린다».
    """
    out: set[str] = set()
    for j in head_table_lines(a):
        s = a.lines[j].strip()
        origin = ADR_ORIGIN_CELL.match(s)
        if not origin and not QUEUE_CELL.match(s):
            continue
        cell = _strip_sibling_repo(s.strip("|").split("|")[1], names_of)
        if origin or PARTIAL.search(cell):
            out.update(QUEUE_REF.findall(cell))
    return out


def check_closed_queue_rows(root: Path, docs_dir: Path) -> list[Finding]:
    """D23 판정이 난 번호가 `Project_Task` 의 예정·진행 중에 살아 있다 — 근거 둘 ([체계 §4.13.1]<!--r498091526149-->).

    남으면 그 항목이 **두 곳에 있다** — 한쪽이 반드시 낡는다([체계 §6.2]<!--r311804512308-->).
    보고는 그 번호가 «있는 행» 에 낸다 — 문구가 구역을 밝힌다(Q-290).

    | 근거 | 무엇을 읽나 |
    |---|---|
    | **기각** | ADR 머리 30줄의 「예정 N」 + 기각형 낱말 — 머리글 표가 «닫지 않음» 을 밝힌 번호는 뺀다 |
    | **이행 완료** | `Works/*/work_plan.md` 의 「대기열」 행 + `status: closed` |

    🔴 규격은 처음부터 둘을 적었는데(체계 `v8.138`) 검사가 한쪽만 보았다 —
       만든 다음 항목에서 바로 물렸다(예정 88 · 2026-08-25).
    🔴 «부분» 은 건너뛴다 — 한 항목이 여러 작업으로 나뉘면 계획서가 «먼저» 닫힌다.
       실물 1건: `chain_surface_check` 의 대기열 행이 「예정 91 의 «선행 실측»」이다.
       **대리 지표다** — 다른 말로 적으면 그 자리에서 운다.
    """
    task = docs_dir / "Project_Task.md"
    if not task.is_file():
        return []
    doc = load(task, root)
    live = _live_queue_rows(doc.lines)
    if not live:
        return []
    rel = str(task.relative_to(root)).replace(chr(92), "/")
    out: list[Finding] = []
    seen: set[str] = set()
    # 🔴 밖 저장소의 번호는 «세 자리 모두» 뗀다 ([SDD_RM §2.3]<!--r132571989905--> · Q-292).
    #    같은 «번호가 살아 있나» 를 묻는 `D6` 이 `v8.236` 부터 떼고 있었다 — 같은 함수를 쓴다.
    #    이름은 «그 꼴이 나올 때만» 한 번 모은다 — 작업공간을 매번 훑지 않는다(D6 과 같다).
    _names: list[set[str]] = []
    def names_of() -> set[str]:
        if not _names:
            _names.append(_sibling_repo_names(root))
        return _names[0]
    for adr in iter_docs(docs_dir, "Decisions/*.md"):
        a = load(adr, root)
        # 🔴 «크기» 를 frontmatter «뒤» 부터 센다 (Q-226 · 2026-09-08).
        #    종전에는 원시 줄이라 frontmatter 가 자라면 판정 낱말이 창 밖으로 밀려
        #    그 ADR 이 «기각이 아닌 것» 으로 조용히 분류됐다.
        #    🔴 «머리글 표» 로 좁히지 «않는다» — 461차가 그 처방을 썼으나 여기는 대상이 다르다.
        #       저쪽이 찾는 것은 표의 «한 행» 이고 이쪽은 판정 낱말 «아무 데나» 라,
        #       표로 좁히면 `## 결정` 절의 산문을 놓쳐 탐지가 «좁아진다»(실측 12건).
        #    이 꼴이 `HEAD_TABLE_SCAN` 을 쓰는 다른 다섯 자리와 같다 — 새 규칙이 아니라 합류다.
        off = a.fm_end + 1
        head = [l for j, l in enumerate(a.lines[off:off + ADR_HEAD_LINES])
                if not a.in_fence[off + j]]
        text = chr(10).join(head)
        if not ADR_VERDICT.search(text):
            continue
        for n in set(QUEUE_REF.findall(_strip_sibling_repo(text, names_of))) - _adr_not_closing(a, names_of):
            if n not in live or n in seen:
                continue
            seen.add(n)
            zone, line_no = live[n]
            where, act = D23_ZONE[zone]
            where = SW.written(where)
            out.append(finding("D23.adr_closed_item_left", rel, line_no,
                               DL.t("D23.adr_closed_item_fix", act=DL.t(act)),
                               where=where,
                               n=n,
                               name=adr.name))
    # 🔴 근거 둘째 — 닫힌 작업 계획서가 부른 번호 (2026-08-25).
    #    `feature_plan` 은 대상이 아니다 — 「대기열」 행이 0건이고 Feature 는 닫히지 않는다.
    for plan in sorted((docs_dir / "Works").glob("*/work_plan.md")):
        d = load(plan, root)
        if "closed" not in (d.frontmatter.get("status") or ""):
            continue
        for j in head_table_lines(d):
            line = d.lines[j]
            if not QUEUE_CELL.match(line.strip()):
                continue
            cell = line.strip().strip("|").split("|")[1]
            if PARTIAL.search(cell):
                break                      # 한 항목의 «일부» 다 — 그 번호는 살아 있어야 한다
            for n in QUEUE_REF.findall(_strip_sibling_repo(cell, names_of)):
                if n not in live or n in seen:
                    continue
                seen.add(n)
                zone, line_no = live[n]
                where, act = D23_ZONE[zone]
                where = SW.written(where)
                out.append(finding("D23.closed_work_item_left", rel, line_no,
                                   DL.t("D23.closed_work_item_fix", act=DL.t(act)),
                                   where=where,
                                   n=n,
                                   name=plan.parent.name))
            break
    return out


SEC_ANCHOR = re.compile(r"<!--t\d{12,}-->")


def _section_anchored(lab: str, num: str, tgts: dict, path: Path) -> bool:
    """그 절의 «제목» 이 닻을 갖는가 — 붙일 열쇠가 실재하나 ([체계 §5.3.1]<!--r813540782699-->).

    🔴 「없으면 조용하다」가 `검사 D22` 의 뼈대다 — `D16` 이 죽은 번호에
       침묵하는 것과 같은 규율이다. 고칠 수 없는 것을 요구하면 경보 피로가 된다.
    """
    if lab == "이 문서":
        return False                      # 자기 절 참조는 대상이 아니다
    if lab == "체계":
        parts, t = num.split("."), None
        for k in range(len(parts), 0, -1):
            t = tgts["체계"].get(".".join(parts[:k]))
            if t:
                break
    else:
        t = tgts.get(lab)
    if not t:
        return False
    f = Path(t)
    if not f.is_file():
        return False
    lines = f.read_text(encoding="utf-8", errors="replace").splitlines()
    mask = fence_mask(lines)
    for i, line in enumerate(lines):
        if mask[i]:
            continue
        m = HEADING_NUM.match(line)
        if m and m.group(1) == num and SEC_ANCHOR.search(line):
            return True
    return False


# ── D47 배포되는 자산이 «파일» 을 열쇠 없이 가리킨다 ([SDD_RM §16.4]<!--r248945495204--> · DD-RM-37) ─────
#   🔴 «절» 지목은 `검사 D22` 가 받는다 — 겹쳐 재면 같은 자리가 두 번 울어
#      사람이 하나를 오탐으로 판정한다. 여기는 «파일» 지목만 본다.
#   🔴 링크 꼴은 대상이 아니다 — `--convert-links` 가 열쇠를 붙이고 `검사 E3` 가 지킨다.
#      남는 것은 «링크가 아닌 표기» 이고 그것이 이 검사의 자리다.
ASSET_DIRS = ("skills/", "profiles/")
DOC_PATH = re.compile(r"(?<![\w/.-])(?:([\w.-]+)/)?(documents/[\w./-]+)")


def check_asset_doc_paths(doc: Doc, root: Path,
                          docs: str = "documents") -> list[Finding]:
    """D47 배포되는 자산의 «파일» 지목이 열쇠가 없거나 죽었다 (SR-106 · DD-RM-37).

    🔴 침묵해야 하는 자리가 넷이다([SDD_RM §16.4.1]<!--r398201415710-->) —
       폴더 지목 · 플레이스홀더 · 밖 저장소 · 닻이 없는 파일.
       넷을 안 거르면 오탐이 대상을 넘어서 검사가 그 자리에서 죽는다.
    🔴 «경고» 다 — 약속은 「조용히 지나가지 않는다」이지 「막는다」가 아니다.
    """
    if not doc.rel.startswith(ASSET_DIRS):
        return []
    out: list[Finding] = []
    for i, line in _live_lines(doc):
        for m in DOC_PATH.finditer(line):
            head, rel = m.group(1), m.group(2)
            if head is not None and head != root.name:
                continue                       # 밖 저장소 — 이 루트가 판정할 수 없다
            if not rel.endswith(".md"):
                continue                       # 폴더 지목 — 붙일 닻이 없다
            if "<" in rel or ">" in rel:
                continue                       # 플레이스홀더 — 실물이 아니다
            start = m.start()
            if line.rfind("](", 0, start) > line.rfind(")", 0, start):
                continue                       # 링크 «안» — E3 가 본다
            tgt = root / rel
            if not tgt.is_file():
                out.append(finding("D47.target_missing", doc.rel, i, DL.t("D47.target_missing_fix"), rel=rel))
                continue
            # 🔴 열쇠는 코드 스팬 «밖» 에 붙는다 — 안에 넣으면 경로의 일부가 된다.
            tail = line[m.end():m.end() + 8]
            if tail.startswith("<!--r") or tail.startswith("`<!--r"):
                continue                       # 이미 열쇠가 있다
            if not str(load(tgt, root).frontmatter.get("tag", "")).strip():
                continue                       # 닻이 없는 파일 — 붙일 번호가 없다
            out.append(finding("D47.no_key", doc.rel, i, DL.t("D47.no_key_fix"), rel=rel))
    return out


# ── 평문 절 참조 판독기 ([SDD_RM §19]<!--r960543003900--> · DD-RM-49 · 2026-09-13) ─────────────────────
# 🔴 `검사 R2`(가리킨 절이 있나)와 `검사 D22`(숨은번호가 붙었나)가 «같은» 판독기를 쓴다.
#    한쪽만 넓히면 다른 쪽이 그 꼴을 못 본다 — `R2` 가 표지 사전의 낱말 뒤만 읽어
#    파일 링크 뒤의 죽은 번호를 못 본 것이 바로 그 갈래였다(2026-09-13 실측).
# 🔴 «못 풀면 침묵» 이 뼈대다 — 파일명 모양의 낱말이 풀리지 않으면 그 뒤 `§N` 을
#    자기 절로 넘기지 «않는다». 넘기면 `SDD_tag_tool §13` 이 «`자기 §13`» 으로 읽혀
#    새 검사가 가장 먼저 내는 알림이 틀린 알림이 된다.

#: 종류 표지 → «자기 문서의 종류» 로 인정하는 `type`. 비어 있으면 늘 침묵한다.
#: 🔴 사전 «문서명» 을 이름 출처로 쓰지 않는다 — 닻마다 붙는 사람 칸이라 종류 표지가
#:    섞인다(실측 2026-09-13: 문서명 `SDD` 한 닻이 283건을 «한 파일» 로 보이게 했다).
KIND_TYPES = {"SDD": ("sdd",), "OCD": ("ocd",), "MRS": ("mrs",),
              "계획서": ("work_plan", "feature_plan"), "ADR": ("decision",), "명세": ()}

# 🔴 꼬리 붙은 번호(`§7.2-A`)는 «한 토큰» 이다 (2026-11-17 · Q-346 · [DD-RM-49]<!--r960543003900--> «꼬리 붙은 번호» 소절).
#    그룹 1 = 번호 · 그룹 2 = 꼬리(없으면 빈 글자). 꼬리는 줄표 뒤 «로마자로 시작» 하는 영숫자뿐이다 —
#    `§3-5` 는 범위로도 읽혀 꼬리로 받지 않는다.
#    꼬리를 버리고 `§7.2` 로 읽으면 다른 절의 숨은번호를 권했다. 절 번호 문법(`HEADING_NUM`)은 넓히지 않는다.
#    🔴 미리보기는 «꼬리 안» 에만 둔다 — 번호 뒤에 두면 `§7.2a` 에서 번호가 `§7` 로 물러나고 `§12b` 는 아예 안 읽혔다
#       (2026-11-17 조정자 AI 세션 검토). 그래서 꼬리 없는 번호의 판독은 옛 정규식과 글자 하나 다르지 않다.
PLAIN_SEC = re.compile(r"§(\d+(?:\.\d+)*)((?:-[A-Za-z][A-Za-z0-9]*(?![A-Za-z0-9]))?)")
TAIL_HEADING = re.compile(r"^ {0,3}#{1,6}\s+(\d+(?:\.\d+)*-[A-Za-z][A-Za-z0-9]*)(?:\\?\.)?(?=\s|$)")
_KEYED_SPAN = re.compile(r"\[[^\[\]\n]*\](?:\([^)\n]*\))?<!--r\d{12,}-->")
_KEY_AFTER = re.compile(r"`?<!--r\d{12,}-->")
_KEY_NUM = re.compile(r"<!--r(\d{12,})-->")
_LINK_TAIL = re.compile(r"\]\(([^)#\s]+\.md)\)(?:<!--r\d{12,}-->)?[`*]{0,2}\s*\(?[`*]{0,2}$")
_KIND_TAIL = re.compile(r"(?<![\w가-힣])[`*]{0,2}(SDD|OCD|MRS|ADR|계획서|명세)[`*]{0,2}\s*\(?[`*]{0,2}$")
_NAME_TAIL = re.compile(r"(?<![\w.\-/])[`*]{0,2}((?:\.{1,2}/)*[A-Za-z0-9_][\w.\-/]*)[`*]{0,2}\s*\(?[`*]{0,2}$")
# 🔴 «칸 전체가 절 번호뿐» 인 표 칸 — 열 머리가 표지 노릇을 한다(작업 원칙 WP-29 예외 2).
#    실측(2026-09-13): 이행 선언 표의 「절」 칸 `§1.1` 을 자기 절로 읽어 «없는 절» 로 짚었다.
_SEC_ONLY_CELL = re.compile(r"^§\d+(?:\.\d+)*(?:\s*[·,/~]\s*§?\d+(?:\.\d+)*)*(?:\s*\([^()]*\))?$")
_CONT_SEG = re.compile(r"^[`*]{0,2}(?:\s*\([^()\n]{0,40}\))?\s*(?:[·,~/–\-]|및|와|과|또는)?\s*[`*]{0,2}$")
_HEADING_LINE = re.compile(r"^ {0,3}#")


@dataclass
class PlainRef:
    """숨은번호 없이 적은 절 참조 하나. `files` 가 `None` 이면 «판정할 수 없다»."""
    line: int
    shown: str
    num: str
    files: tuple | None
    form: str = ""          # 표지 · 링크 · 이름 · 종류 · 자기 — 실측과 알림이 쓴다
    col: int = -1           # `§` 의 열 — 소스 입구에서 «주석 안인가» 를 가른다
    undecided: bool = False  # 소스 입구 — 어느 문서인지 사람이 정해야 한다(표지 없는 번호 · 종류 표지 · 못 푼 이름)


@lru_cache(maxsize=None)
def _label_tail(root_str: str) -> "re.Pattern":
    labs = sorted(("체계", "짝 문서", "SyRS", "이 문서") + _skill_labels(root_str),
                  key=len, reverse=True)
    alt = "|".join(re.escape(x) for x in labs)
    return re.compile(r"(?<![\w가-힣])[`*]{0,2}(" + alt + r")[`*]{0,2}\s*\(?[`*]{0,2}$")


@lru_cache(maxsize=None)
def _name_index(root_str: str) -> dict:
    """파일 이름·확장자 뺀 이름 → 그 이름의 파일들. «하나일 때만» 풀린다."""
    root = Path(root_str)
    out: dict = {}
    for sub in ("documents", "skills", "profiles"):
        d = root / sub
        if not d.is_dir():
            continue
        for f in (iter_docs(d) if sub == "documents" else d.rglob("*.md")):
            if CACHE_DIR in f.parts:
                continue
            out.setdefault(f.name, set()).add(str(f))
            out.setdefault(f.stem, set()).add(str(f))
            # 🔴 숫자 접두를 뗀 이름도 같은 칸에 넣는다 (2026-09-13 사용자 결정) — `SDD_Quiz` → `020_SDD_Quiz.md`.
            #    실측: 저장소 셋에서 겹침 없이 95건이 풀렸다. 겹치면 칸에 둘이 들어 «여럿» 이 되어 침묵한다.
            bare = re.sub(r"^\d+_", "", f.stem)
            if bare != f.stem:
                out.setdefault(bare, set()).add(str(f))
                out.setdefault(bare + ".md", set()).add(str(f))
    return {k: tuple(sorted(v)) for k, v in out.items()}


@lru_cache(maxsize=None)
def _anchored_nums(path_str: str) -> frozenset:
    """그 파일에서 «닻을 가진» 번호 붙은 제목의 번호."""
    p = Path(path_str)
    if not p.is_file():
        return frozenset()
    lines = p.read_text(encoding="utf-8", errors="replace").splitlines()
    mask = fence_mask(lines)
    out = set()
    for i, line in enumerate(lines):
        if mask[i]:
            continue
        m = HEADING_NUM.match(line)
        if m and SEC_ANCHOR.search(line):
            out.add(m.group(1))
    return frozenset(out)


@lru_cache(maxsize=None)
def _node_folders(root_str: str, docs: str) -> dict:
    """절 노드 폴더(풀린 경로) → 그 진입점(풀린 경로 · 없으면 None)."""
    root = Path(root_str)
    docs_dir = root / docs
    try:
        nodes = section_node_dirs(root, docs_dir)
        entries = entry_dirs(root, docs_dir)
    except Exception:
        return {}
    out: dict = {}
    for d in nodes:
        e = entries.get(d)
        out[str(resolved(Path(d)))] = str(resolved(root / e.rel)) if e is not None else None
    return out


def _doc_top(folder: Path, nodes: dict) -> Path:
    """그 절 노드 폴더가 속한 문서의 «맨 바깥» 절 노드 폴더 — 겹친 짝 폴더를 거슬러 오른다(Phase 308).

    🔴 진입의 부모가 «다른» 절 노드 폴더일 때만 오른다 — `entrypoint: file` 진입은 자기 폴더 안에 있어
       부모가 곧 자기라 제자리를 돈다(2026-11-26 시제품이 멈췄다). 한 번 본 폴더로는 다시 오르지 않는다.
    """
    seen = {str(folder)}
    while True:
        e = nodes.get(str(folder))
        if not e:
            return folder
        up = Path(e).parent
        if str(up) in seen or str(up) not in nodes:
            return folder
        seen.add(str(up))
        folder = up


def _doc_files(top: Path, nodes: dict) -> set:
    """맨 바깥 폴더 `top` 의 문서 한 벌 — 맨 바깥 진입 + 모든 단의 절 노드 폴더에 든 조각."""
    files: set = set()
    for d in nodes:
        if _doc_top(Path(d), nodes) == top:
            files |= {str(resolved(x)) for x in Path(d).glob("*.md")}
    if nodes.get(str(top)):
        files.add(nodes[str(top)])
    return files


def _space_of_path(root: Path, docs: str, here: Path) -> tuple:
    """그 파일의 번호 공간 — 한 파일, 또는 «문서 하나» 의 진입점과 모든 단의 조각 ([SDD_RM §19.2]<!--r923014578080-->).

    🔴 문서 하나가 한 공간이다(Phase 308 · 체계 §4.15) — 짝 폴더가 겹쳐도 맨 바깥 진입까지 올라가 함께 센다.
    """
    here = resolved(Path(here))
    nodes = _node_folders(str(root), docs)
    folder = None
    if str(here.parent) in nodes:
        folder = here.parent
    else:
        pair = here.parent / here.name[:-3]
        if nodes.get(str(pair)) == str(here):
            folder = pair
    if folder is None:
        return (str(here),)
    return tuple(sorted(_doc_files(_doc_top(folder, nodes), nodes)))


def _number_space(root: Path, docs: str, doc: Doc) -> tuple:
    """자기 번호 공간 — `_space_of_path` 의 «자기» 판."""
    return _space_of_path(root, docs, root / doc.rel)


@lru_cache(maxsize=None)
def _doc_type(path_str: str) -> str:
    """frontmatter 의 `type` — 머리만 읽는다."""
    try:
        head = Path(path_str).read_bytes()[:800].decode("utf-8", "replace")
    except OSError:
        return ""
    m = re.search(r"^type:\s*(\S+)", head, re.M)
    return m.group(1) if m else ""


@lru_cache(maxsize=None)
def _tail_heads(path_str: str) -> dict:
    """그 파일의 «꼬리 붙은 번호» 제목(`### 7.2-A …`) → 그 제목의 첫 닻 번호(없으면 빈 글자).

    🔴 번호 붙은 제목의 색인(`_section_index`)에 넣지 않는다 — 절 번호 문법은 넓히지 않는다
       ([DD-RM-49]<!--r960543003900--> «꼬리 붙은 번호» 소절 · 체계 «줄표 번호 절은 이름표 닻으로 가리킨다»).
    """
    p = Path(path_str)
    if not p.is_file():
        return {}
    lines = p.read_text(encoding="utf-8", errors="replace").splitlines()
    mask = fence_mask(lines)
    out: dict = {}
    for i, line in enumerate(lines):
        if mask[i]:
            continue
        m = TAIL_HEADING.match(line)
        if m and m.group(1) not in out:
            t = _ANCHOR_T.search(line)
            out[m.group(1)] = t.group(1) if t else ""
    return out


def _is_tail(num: str) -> bool:
    return "-" in num


def _has_heading(files: tuple, num: str) -> bool:
    """그 번호의 제목이 있나 — 꼬리 붙은 번호는 꼬리 제목에서 찾는다."""
    if _is_tail(num):
        return any(num in _tail_heads(x) for x in files)
    return any(num in (_section_index(x) or ()) for x in files)


def _ref_live(files: tuple, num: str) -> bool | None:
    idx: set = set()
    for f in files:
        idx |= set(_section_index(f) or ())
    if _is_tail(num):
        if not idx and not any(_tail_heads(f) for f in files):
            return None
        return _has_heading(files, num)
    if not idx:
        return None
    return any(s == num or s.startswith(num + ".") for s in idx)


def plain_section_refs(doc: Doc, root: Path, docs: str = "documents") -> list[PlainRef]:
    """숨은번호 없이 절을 가리킨 참조 — 적은 꼴과 무관하게 ([SDD_RM §19.1]<!--r426441778768--> · [체계 §5.3.1]<!--r813540782699-->).

    읽는 꼴: 표지 뒤 · 파일 링크 뒤 · 파일 이름 뒤 · 종류 표지 뒤 · 표지 없는 자기 절 · `이 문서` 뒤.
    조용한 자리: 기록 행 · 제목 줄 · 번호까지 백틱 안 · 링크 표시 글자 안 · `no_check` · 이미 열쇠가 있다.

    «문서 입구» 다 — 핵심은 `_plain_refs_core` 한 벌이고 소스 입구와 나눠 쓴다([DD-RM-52]<!--r118656983546-->).
    """
    rows = ((i, raw) for i, raw in _live_lines(doc)
            if not (RECORD_ROW.match(raw.strip()) or _HEADING_LINE.match(raw)))
    return _plain_refs_core(rows, root, docs, root / doc.rel,
                            (doc.frontmatter.get("type") or "").strip(),
                            lambda: _number_space(root, docs, doc))


def source_section_refs(path: Path, root: Path, lines: list,
                        docs: str = "documents", only: set | None = None) -> list[PlainRef]:
    """«소스 입구» — `#` 줄을 주석으로 읽고, 자기 번호 공간이 없다([DD-RM-52]<!--r118656983546-->).

    표지 없는 번호 · 종류 표지 뒤 · 이 루트에서 못 푼 이름 뒤는 `undecided` 로 낸다 — 사람이 문서를 정한다.
    자리(주석 · 문자열)는 가리지 않는다 — 가르는 것은 부르는 쪽이다.
    `only` 를 주면 그 줄만 읽는다 — 판독은 줄 안에서 닫히므로 결과가 같다(쓰는 순간 되먹임이 쓴다).
    """
    rows = ((i, l) for i, l in enumerate(lines, 1) if only is None or i in only)
    return _plain_refs_core(rows, root, docs, Path(path), "", None)


def _plain_refs_core(rows, root: Path, docs: str, here: Path, dtype: str,
                     space_fn) -> list[PlainRef]:
    """두 입구가 함께 쓰는 핵심 — `(줄 번호, 줄)` 목록을 받는다. `space_fn` 이 `None` 이면 소스 입구다.

    🔴 사본을 두지 않는다 — 두면 두 입구가 읽는 꼴이 갈라진다(`R2`·`D22` 공용과 같은 선).
    """
    rs = str(root)
    tgts = _ref_targets(rs, docs)
    label_tail = _label_tail(rs)
    names = _name_index(rs)
    root_res = resolved(root)
    source = space_fn is None
    space: tuple | None = None

    def self_space() -> tuple | None:
        nonlocal space
        if space_fn is None:
            return None                  # 소스에는 자기 절이 없다 — 어느 문서인지 모른다
        if space is None:
            space = space_fn()
        return space

    def entry_space(key: str) -> tuple:
        # 🔴 진입점을 가리키면 «그 설계» 다 — 조각은 그 파일만 본다(링크가 틀린 조각이면 알린다)
        nodes = _node_folders(rs, docs)
        return _space_of_path(root, docs, Path(key)) if str(resolved(Path(key))) in nodes.values() else (key,)

    def resolve(kind: str, key: str, num: str) -> tuple | None:
        if kind == "self":
            return self_space()
        if kind == "space":
            return _space_of_path(root, docs, Path(key))   # 열쇠가 정한 문서 — 조각이면 그 번호 공간 전부
        if kind == "file":
            return entry_space(key)
        if kind == "label":
            if key == "이 문서":
                return self_space()
            if key == "체계":
                parts, t, head = num.split("-", 1)[0].split("."), None, ""   # 꼬리는 파일 고르기에 안 쓴다(Q-346)
                for k in range(len(parts), 0, -1):
                    head = ".".join(parts[:k])
                    t = tgts["체계"].get(head)
                    if t:
                        break
                if not t or num == head:
                    return None          # 「§N = 그 파일 전체」 — 판정하지 않는다
                return (t,)
            t = tgts.get(key)
            # 🔴 표지가 가리킨 것도 진입점이면 «그 문서» 다 (2026-10-31 · Q-345) — 나뉜 `SyRS` 의 `SyRS §3` 이 진입 파일만 봤다
            return entry_space(t) if t else None
        return None                      # silent

    out: list[PlainRef] = []
    for i, raw in rows:
        sp = directive_spans(raw, "no_check")
        if sp is None:
            continue
        line = mask_spans(raw, sp)
        if "§" not in line:
            continue
        codes = [(m.start(), m.end()) for m in INLINE_SPAN.finditer(line)]
        keyed = [(m.start(), m.end()) for m in _KEYED_SPAN.finditer(line)]
        texts = link_text_spans(line)
        prev: tuple | None = None        # (kind, key, 보이는 표지, 끝 위치, 꼴, 문서 모름)
        for m in PLAIN_SEC.finditer(line):
            a, num = m.start(), m.group(1) + m.group(2)   # 꼬리까지 한 토큰(Q-346)
            inside = lambda spans: any(s <= a < e for s, e in spans)  # noqa: E731
            if inside(codes) or inside(texts):
                prev = None
                continue
            if raw.lstrip().startswith("|"):
                left, right = line.rfind("|", 0, a), line.find("|", a)
                cell = re.sub(r"[*`]", "", line[left + 1:right if right >= 0 else len(line)]).strip()
                if _SEC_ONLY_CELL.match(cell):
                    prev = None
                    continue
            ka = None if inside(keyed) else _KEY_AFTER.match(line, m.end())
            if inside(keyed) or ka:
                # 🔴 열쇠 붙은 참조도 «앞 참조» 가 된다 — `[체계 §5.2]<!--r…-->·§4.4` 의 둘째는 체계다
                #    (재표본 2026-09-13 · 종전에는 이어짐이 끊겨 자기 절로 넘겼다).
                # 🔴 «열쇠가 먼저» 문서를 정한다 (2026-09-14 · [SDD_RM §19.1]<!--r426441778768--> · Q-251) — 닻이 사는 파일 → 표지.
                #    2026-09-14 전에는 맨 열쇠의 끝을 번호 끝으로 잡고 앞머리를 표지로만 찾아,
                #    `SyRS §1<!--r…-->~§3` · `[SDD_RM §19.1]<!--r…-->~§19.3` 의 뒤 번호를 자기 절로 넘겼다.
                span = next(((s2, e) for s2, e in keyed if s2 <= a < e), None)
                sp_end = span[1] if span else ka.end()
                kn = _KEY_NUM.search(line[span[0]:span[1]] if span else ka.group(0))
                hit = _anchor_files(rs).get(kn.group(1)) if kn else None
                lm2 = label_tail.search(line[:a])
                if hit and len(hit) == 1:
                    head = (line[span[0] + 1:a] if span else (lm2.group(1) if lm2 else "")).strip(" `*")
                    prev = ("space", hit[0], head or Path(hit[0]).stem, sp_end, "표지", False)
                else:
                    prev = ("label", lm2.group(1), lm2.group(1), sp_end, "표지", False) if lm2 else None
                continue
            pre = line[:a]
            if prev is not None and _CONT_SEG.match(line[prev[3]:a]):
                kind, key, lab, form, und = prev[0], prev[1], prev[2], prev[4], prev[5]
            elif (lm := label_tail.search(pre)):
                kind, key, lab, form, und = "label", lm.group(1), lm.group(1), "표지", False
            elif (km := _LINK_TAIL.search(pre)):
                und = False
                f = resolved(here.parent / km.group(1))
                form = "링크"
                kind, key, lab = ("file", str(f), km.group(1).rsplit("/", 1)[-1]) \
                    if f.is_file() and f.is_relative_to(root_res) else ("silent", "", km.group(1))
            elif (km := _KIND_TAIL.search(pre)):
                ok = dtype in KIND_TYPES.get(km.group(1), ())
                kind, key, lab, form = ("self" if ok else "silent"), "", km.group(1), "종류"
                und = source
            elif (nm := _NAME_TAIL.search(pre)):
                form = "이름"
                tok = nm.group(1)
                cand = None
                if "/" in tok:
                    p = resolved(here.parent / (tok if tok.endswith(".md") else tok + ".md"))
                    cand = (str(p),) if p.is_file() else names.get(tok.rsplit("/", 1)[-1])
                else:
                    cand = names.get(tok)
                ok1 = bool(cand) and len(cand) == 1 and resolved(Path(cand[0])).is_relative_to(root_res)
                kind, key, lab = (("file", str(resolved(Path(cand[0]))), tok) if ok1
                                  else ("silent", "", tok))
                lab = lab.rsplit("/", 1)[-1]      # 알림에는 파일 이름만 — 긴 경로가 번호를 잘라 먹는다
                # 🔴 «하나로 풀렸는데 루트 밖» 은 판정할 수 없는 것이지 모르는 것이 아니다 — 조용하다
                und = source and not ok1 and not (bool(cand) and len(cand) == 1)
            else:
                kind, key, lab, form, und = "self", "", "", "자기", source
            prev = (kind, key, lab, m.end(), form, und)
            shown = f"{lab} §{num}".strip()
            out.append(PlainRef(i, shown, num, resolve(kind, key, num), form, a, und))
    return out


def check_body_section_keys(doc: Doc, root: Path,
                            docs: str = "documents") -> list[Finding]:
    """D22 갱신형 본문의 절 참조에 열쇠가 없다 ([체계 §5.3.1]<!--r813540782699--> · [SDD_RM §19]<!--r960543003900--> · DD-RM-49).

    `D16` 과 «근거» 가 다르다 — 저쪽은 기록 행이라 번호를 고칠 수 «없어» 다리를 남기고,
    이쪽은 고칠 수 있지만 `--sync-refs` 의 자동 유지 «밖» 에 남는 것이 문제다.
    그래서 기준선을 나눈다 — 섞으면 어느 쪽이 늘었는지 못 가른다.

    🔴 2026-09-13 에 조용한 자리 둘을 걷었다 — **닻 없는 절**과 **자기 절 참조**다.
       닻은 `--mint` 로 번호를 받아 심을 수 있고, 자기 절은 문서 «안» 에서 번호가 바뀌면 틀린다.
    🔴 가리킨 절이 **없으면** 조용하다 — `R2` 의 몫이다. 두 번 울면 하나를 오탐으로 판정한다.
    """
    if doc.lifecycle != UPDATE:
        return []                         # 박제·누적은 「손댈 때 함께」([체계 §6.4]<!--r612884306329-->)
    if (doc.frontmatter.get("type") or "").strip() in GENERATED_INDEX_TYPES:
        return []                         # 손으로 고치는 자리가 아니다
    groups: dict = {}
    for r in plain_section_refs(doc, root, docs):
        if r.files is None or _ref_live(r.files, r.num) is not True:
            continue
        if not _has_heading(r.files, r.num):
            continue                      # 그 번호의 제목이 없다 — 붙일 자리가 없다
        if any(_doc_type(f) in GENERATED_INDEX_TYPES for f in r.files):
            continue                      # 생성물의 닻은 다음 생성에 지워진다 — 붙일 수 없다
        tail = _is_tail(r.num)
        anchored = (any(_tail_heads(f).get(r.num) for f in r.files) if tail
                    else any(r.num in _anchored_nums(f) for f in r.files))
        groups.setdefault((r.line, anchored, tail), []).append(r.shown)
    out: list[Finding] = []
    for (i, anchored, tail), shown in sorted(groups.items()):
        what = " · ".join(list(dict.fromkeys(shown))[:4])
        if tail and not anchored:
            # 🔴 꼬리 붙은 번호는 절 번호가 아니다 — 이름표 닻을 심어 토큰 뒤에 붙인다(Q-346 · [DD-RM-49]<!--r960543003900-->)
            out.append(finding("D22.no_key_heading_tail_anchor", doc.rel, i, DL.t("D22.plant_label_anchor"),
                               what=what))
        elif anchored:
            out.append(finding("D22.no_key", doc.rel, i, DL.t("D22.attach_key"), what=what))
        else:
            out.append(finding("D22.no_key_section_no_anchor", doc.rel, i, DL.t("D22.plant_section_anchor"),
                               what=what))
    return out


MARKER = re.compile("Tag" + chr(92) + "[r(" + chr(92) + "d{12,})" + chr(92) + "]")   # 대괄호는 «글자» 다
MARKER_DEF = re.compile(MARKER.pattern + ".{0,6}=")   # 볼드 표시를 사이에 둘 수 있다



@lru_cache(maxsize=None)
def _anchor_files(root_str: str) -> dict:
    """절 닻의 번호 → 그 닻이 사는 파일들(풀린 경로).

    🔴 훑기는 하나다 (2026-09-14 · [SDD_RM §19.1]<!--r426441778768-->) — `D17` 은 번호만, 판독기는 «열쇠가 정한 문서» 를 쓴다.
       두 벌로 훑으면 자리 목록이 갈린다. 파일이 둘 이상인 번호는 부르는 쪽이 «못 푼다» 로 읽는다.
    🔴 자리는 설정의 닻 자리다 (2026-09-15 · Q-261 · [SDD_RM §13.3.1]<!--r196456795896-->) — 종전에는 폴더 넷을 여기 적어
       Tag 판정 · 사전 생성기와 목록이 갈렸다. 그날 세 저장소에서 설정 밖 그 폴더에 닻이 0 이라 잃는 것이 없었다.
    """
    root = Path(root_str)
    pat = re.compile("<!--t(" + chr(92) + "d{12,})-->")
    out: dict = {}
    home, extra = anchor_dirs(root)
    for f in {resolved(x) for name in (home, *extra) for x in anchor_spot_files(root / name)}:
        for num in pat.findall(f.read_text(encoding="utf-8", errors="replace")):
            out.setdefault(num, set()).add(str(f))
    return {k: tuple(sorted(v)) for k, v in out.items()}


_FM_TAG_LINE = re.compile(r"^tag:[ \t]*t(\d{12,})[ \t]*$", re.M)


@lru_cache(maxsize=None)
def _local_anchor_numbers(root_str: str) -> frozenset | None:
    """그 루트 닻 자리의 절 닻 · 파일 닻 번호 — 밖 층은 넣지 않는다. `None` = 닻 자리가 없다."""
    root = Path(root_str)
    home, extra = anchor_dirs(root)
    spots = [root / name for name in (home, *extra)]
    if not [s for s in spots if s.is_dir() or anchor_spot_files(s)]:
        return None
    nums = set(_anchor_files(root_str))
    for f in {resolved(x) for s in spots for x in anchor_spot_files(s)}:
        head = f.read_text(encoding="utf-8", errors="replace").replace(chr(13), "")
        if head.startswith("---" + chr(10)):
            end = head.find(chr(10) + "---", 3)
            nums |= set(_FM_TAG_LINE.findall(head[:end if end >= 0 else 0]))
    return frozenset(nums)


# 그 실행의 루트 목록 — `main()` 이 정한다. 비어 있으면 그 루트 «아래» 의 문서 루트로 정한다(훅이 `run_one` 만 부를 때).
_RUN_ROOTS: tuple[str, ...] = ()


def set_run_roots(roots) -> None:
    """형제 루트 층의 범위를 정한다 — `gen_tags` 의 `main()` 이 루트 목록을 넘기는 것과 같은 자다."""
    global _RUN_ROOTS
    _RUN_ROOTS = tuple(str(resolved(Path(r))) for r in roots)
    _sibling_numbers.cache_clear()
    _code_map_targets.cache_clear()


@lru_cache(maxsize=None)
def _sibling_numbers(root_str: str) -> frozenset:
    """같은 작업 트리의 «형제 루트» 에서 풀리는 번호 ([SR-131]<!--r504035265959--> · [SDD_RM §20.3.1]<!--r244029596230-->).

    🔴 형제 둘 이상에 있는 번호는 뺀다 — 어느 쪽인지 정할 수 없다.
    🔴 `--root <module>` 로 부르면 형제가 없다 — 단독 저장소는 캐시가 맡는다(전과 같다).
    """
    here = str(resolved(Path(root_str)))
    roots = _RUN_ROOTS or tuple(str(resolved(p)) for p in doc_roots_or_self(Path(root_str)))
    count: dict[str, int] = {}
    for q in roots:
        if q == here:
            continue
        for n in _local_anchor_numbers(q) or ():
            count[n] = count.get(n, 0) + 1
    return frozenset(n for n, k in count.items() if k == 1)


@lru_cache(maxsize=None)
def _resolvable_numbers(root_str: str) -> frozenset | None:
    """이 루트에서 «풀리는» 숨은번호 — 닻 자리 + 형제 루트 + 규격 사전 + 밖 캐시 (`R3` · [SDD_RM §20.3.1]<!--r244029596230-->).

    `None` = 닻 자리가 하나도 없다 — «없다» 가 아니라 «안 보인다» 라 판정하지 않는다(SR-65).
    🔴 네 층은 `D37` 과 같다 — 다섯째 층을 두면 같은 번호가 문서에서는 살고 소스에서는 죽는다.
       형제 루트(v8.250 · [SR-131]<!--r504035265959-->)는 두 입구에 함께 더했다.
    🔴 루트마다 한 번 짓는다 — 규격 사전은 수천 행이라 소스 파일마다 읽으면 쓰는 순간의 되먹임이 편집을 붙잡는다.
    """
    local = _local_anchor_numbers(root_str)
    if local is None:
        return None
    return local | _sibling_numbers(root_str) | _external_index(Path(root_str))


# ── D60 박제 지도를 가리키는 살아 있는 참조 ([DD-RM-66]<!--r290967559566--> · [DD-RM-67]<!--r315570368058--> · SR-190 · SR-191) ──
#   🔴 닻 훑기를 새로 두지 않는다 — `_anchor_files` 하나를 루트마다 부른다([SDD_RM §19.1]<!--r426441778768-->).
#   🔴 범위는 형제 루트 풀이와 같은 자다 — 그 실행의 루트 목록(`_RUN_ROOTS`).
CODE_MAP_PARTS = ("documents", "Analysis", "code_map")
CODE_MAP_INDEX = "README.md"
NARRATIVE_MAP_ROW = re.compile(rf"^\|\s*\**\s*서술 지도{GLOSS}\s*\**\s*\|")
MAP_REF = re.compile(r"<!--r(\d{12,})-->")
MAP_REF_FIX = "D60.map_ref_fix"           # 알림 이름 — 쓰는 자리에서 DL.t 로 꺼낸다


@lru_cache(maxsize=None)
def _code_map_targets(root_str: str) -> dict:
    """지도 본문 닻의 번호 → 그 지도 파일(풀린 경로) — 이 루트와 형제 루트 ([DD-RM-66]<!--r290967559566--> 과녁).

    🔴 번호가 두 파일 이상에 있으면 뺀다 — 루트 안이든 형제 사이든 어느 쪽인지 정할 수 없다.
    🔴 밖 이름 캐시는 보지 않는다 — 장치마다 결과가 갈린다.
    🔴 색인(`README.md`)은 과녁이 아니다 — 생성물이라 다시 지어지면 그 줄이 바뀐다.
    """
    roots = _map_roots(root_str)
    owners: dict = {}
    for q in roots:
        for num, files in _anchor_files(q).items():
            owners.setdefault(num, set()).update(files)
    map_dirs = [resolved(Path(q).joinpath(*CODE_MAP_PARTS)) for q in roots]
    out: dict = {}
    for num, files in owners.items():
        owner = _one_owner(files)
        if owner is None:
            continue
        f = Path(owner)
        if f.name != CODE_MAP_INDEX and any(d in f.parents for d in map_dirs):
            out[num] = str(f)
    return out


def _map_roots(root_str: str) -> tuple:
    """과녁을 찾는 루트 — 그 루트와 그 실행의 루트 목록(형제 루트 풀이와 같은 자)."""
    here = str(resolved(Path(root_str)))
    roots = _RUN_ROOTS or tuple(str(resolved(p)) for p in doc_roots_or_self(Path(root_str)))
    return roots if here in roots else (here, *roots)


def _one_owner(files) -> str | None:
    """번호의 주인 파일 — 둘 이상이면 «정할 수 없다» 로 None."""
    return next(iter(files)) if len(files) == 1 else None


def _map_ref_source(doc) -> bool:
    """출처가 되는 문서인가 — 수명주기 «갱신» 만([DD-RM-66]<!--r290967559566--> 24.2)."""
    return doc.lifecycle == UPDATE


def _map_ref_skip_line(doc, i: int) -> bool:
    """그 줄을 안 보나 — frontmatter · 코드 펜스 · 변경이력 구역."""
    return i <= doc.fm_end or doc.in_fence[i] or doc.in_changelog[i]


def _design_entry(path: Path, docs_dir: Path) -> Path:
    """폴더가 된 설계의 조각이면 그 진입 파일 — 가장 바깥 «같은 이름의 `.md`» 다. 아니면 자기 자신."""
    entry = path
    p = path.parent
    while p != docs_dir and docs_dir in p.parents:
        cand = p.parent / (p.name + ".md")
        if cand.is_file():
            entry = cand
        p = p.parent
    return entry


@lru_cache(maxsize=None)
def _round_done(entry_str: str) -> bool:
    """그 설계가 바퀴를 마쳤나 — 진입 파일 머리글에 «서술 지도» 행이 있나 ([DD-RM-67]<!--r315570368058-->).

    🔴 `status` 로 가르지 않는다 — 바퀴가 생기기 전에 `reviewed` 가 된 설계가 있다.
    🔴 행 값이 «없다» 여도 바퀴를 마친 것이다 — 지도가 없는 Unit 의 자리다.
    """
    try:
        lines = Path(entry_str).read_text(encoding="utf-8", errors="replace").splitlines()
    except OSError:
        return False
    span = head_table_span(lines, fence_mask(lines))
    if span is None:
        return False
    a, b = span
    return any(NARRATIVE_MAP_ROW.match(l) for l in lines[a:b + 1])


def _map_shown(root: Path, target: str) -> str:
    return os.path.relpath(target, str(root)).replace(chr(92), "/")


def check_map_section_refs(doc, root: Path, docs: str, targets: dict) -> list[Finding]:
    """D60 — 살아 있는 문서가 박제 지도의 절을 닻으로 가리킨다 ([DD-RM-66]<!--r290967559566--> 출처).

    🔴 수명주기 «갱신» 만 본다 — 박제 · 누적은 쓴 때의 사실이다. 유도값을 그대로 쓴다([체계 §5.2.2]<!--r724679467044-->).
    🔴 변경이력 구역 · 코드 펜스 · frontmatter 줄은 보지 않는다 — 이력 줄과 예시는 지금의 가리킴이 아니다.
    🔴 바퀴 전 설계는 거른다 ([DD-RM-67]<!--r315570368058-->) — 예외는 `type: sdd` 에만 있다.
    """
    if not targets or not _map_ref_source(doc):
        return []
    if doc.frontmatter.get("type") == "sdd" and not _round_done(
            str(_design_entry(resolved(doc.path), resolved(root / docs)))):
        return []
    out: list[Finding] = []
    for i, line in enumerate(doc.lines):
        if _map_ref_skip_line(doc, i):
            continue
        for m in MAP_REF.finditer(line):
            t = targets.get(m.group(1))
            if t and Path(t) != resolved(doc.path):
                out.append(finding("D60.anchor_to_frozen_map", doc.rel, i + 1, DL.t(MAP_REF_FIX),
                                   v1=_map_shown(root, t)))
    return out


def check_map_section_refs_src(root: Path, docs: str, targets: dict) -> list[Finding]:
    """D60 의 소스 입구 — 코드 주석의 숨은번호가 지도 절을 가리킨다 ([DD-RM-66]<!--r290967559566-->).

    🔴 문서 축에서 한 번만 돈다 — 축마다 재면 같은 지적이 세 번 뜬다(`R3` 와 같은 선).
    🔴 시험 폴더는 보지 않는다 — 시험 자료가 씨앗 번호를 품는다.
    """
    if docs != "documents" or not targets:
        return []
    out: list[Finding] = []
    for f in source_files(root):
        text = f.read_text(encoding="utf-8", errors="replace")
        if "<!--r" not in text:
            continue
        rel = f.relative_to(root).as_posix()
        for n, line in enumerate(text.splitlines(), 1):
            for m in MAP_REF.finditer(line):
                t = targets.get(m.group(1))
                if t:
                    out.append(finding("D60.anchor_to_frozen_map", rel, n, DL.t(MAP_REF_FIX),
                                       v1=_map_shown(root, t)))
    return out


@lru_cache(maxsize=None)
def _anchor_numbers_cached(root_str: str) -> frozenset:
    """저장소에 심긴 닻의 번호 전부 — D17 이 마커를 대조한다."""
    return frozenset(_anchor_files(root_str))


def _anchor_numbers(root: Path) -> frozenset:
    return _anchor_numbers_cached(str(root))


# 추적 ID — 계열 다섯 ([SDD_RM §13.13]<!--r104840435013--> 13.13.1 · DD-RM-54).
#   🔴 앞 경계는 «영문자·숫자·밑줄·하이픈·`[`», 뒤 경계는 «영문자·숫자·밑줄·하이픈» 이다 —
#      한글 조사가 붙어도(`SR-17을`) 읽는다. `[` 뒤는 이미 별명 안이다(닻 · 참조 Tag).
#      뒤쪽은 `[` 를 막지 않는다 — `SR-17[` 은 읽힌다(Q-483 `C53` · 2026-11-19 주석을 코드에 맞춤).
TRACE_ID = re.compile(r"(?<![A-Za-z0-9_\-\[])(MRS-\d+|OC-\d+|SR-\d+|IT-\d+|DD-[A-Za-z][A-Za-z0-9]*-\d+)"
                      r"(?![A-Za-z0-9_\-])")
# 정의 계열 — 문서 종류가 정한다(13.13.2). `sdd` 는 «제목 끝 괄호» 라 자리 규칙이 다르다.
TRACE_DEF_HEAD = {"mrs": "MRS-", "ocd": "OC-", "syrs": "SR-", "test": "IT-"}
TRACE_HEADING = re.compile(r"^ {0,3}#{1,6}\s+(.*)$")
#   🔴 주석 안을 `[^<>]*` 로 막는다 — `.*?` 면 앞의 참조 Tag 에서 시작해 끝 괄호까지 삼킨다.
TRACE_TAIL = re.compile(r"(?:\s*(?:\[[^\[\]\n]*\](?:\([^)\n]*\))?)?<!--[^<>]*-->)+\s*$")
TRACE_REF_ALIAS = re.compile(r"\[([^\[\]\n]+)\](?:\([^)\n]*\))?<!--r\d{12,}-->")
TRACE_ANCHOR_ALIAS = re.compile(r"\[([^\[\]\n]+)\]<!--t\d{12,}-->")


def _trace_in_band(text: str, m: re.Match) -> bool:
    """번호 구간(`SR-0001`~`0019` · `SR-10 ~ SR-12`)의 ID 인가 — 대역은 항목을 가리키지 않는다(13.13.1).

    🔴 취소선 `~~` 는 구간이 아니다 — 철회 제목 `~~SR-35~~ ·` 을 놓치면 D53 이 조용해진다.
    """
    after = text[m.end(1):].lstrip("` ")
    before = text[:m.start(1)].rstrip("` ")
    return ((after.startswith(("~", "〜")) and not after.startswith("~~"))
            or (before.endswith(("~", "〜")) and not before.endswith("~~")))


@lru_cache(maxsize=None)
def _id_anchor_numbers(root_str: str) -> dict:
    """추적 ID → 그 ID 를 별명으로 한 절 닻의 번호들.

    🔴 알림에 «붙일 표기» 를 보이는 데만 쓴다 — 참조를 푸는 입력이 아니다(ADR-DS-0020).
       `_anchor_files` 와 같은 자리를 훑는다 — 자리 목록이 갈리면 한쪽만 번호를 찾는다.
    """
    root = Path(root_str)
    pat = re.compile(r"\[([^\[\]\n]+)\]<!--t(\d{12,})-->")
    out: dict = {}
    for sub in ("documents", "skills", "profiles", "directives"):
        d = root / sub
        if not d.is_dir():
            continue
        for f in (iter_docs(d) if sub == "documents" else d.rglob("*.md")):
            for alias, num in pat.findall(f.read_text(encoding="utf-8", errors="replace")):
                key = alias.strip().strip("`~* ")
                if TRACE_ID.fullmatch(key):
                    out.setdefault(key, set()).add(num)
    return {k: tuple(sorted(v)) for k, v in out.items()}


def _trace_definition(kind: str, text: str) -> tuple[str, int] | None:
    """제목 글에서 «정의» 인 ID 와 그 자리 — 없으면 None (13.13.2).

    🔴 모양만 보지 않는다 — 계열과 자리가 «둘 다» 맞아야 정의다.
       모양으로만 세면 다섯 중 넷이 변경로그 제목이나 코드 블록 안 인용이었다(2026-09-14).
    """
    if kind in TRACE_DEF_HEAD:
        m = re.match(r"[~*`\s]*(" + TRACE_ID.pattern + r")[~*`]*\s*·", text)
        if m and m.group(1).startswith(TRACE_DEF_HEAD[kind]):
            return m.group(1), m.start(1)
        return None
    if kind == "sdd":
        body = TRACE_TAIL.sub("", text)
        m = re.search(r"\(([^()]*)\)\s*$", body)
        if not m:
            return None
        ids = list(TRACE_ID.finditer(m.group(1)))
        if ids and ids[-1].group(1).startswith("DD-"):
            return ids[-1].group(1), m.start(1) + ids[-1].start(1)
    return None


def check_trace_id_headings(doc: Doc, root: Path,
                            docs: str = "documents") -> list[Finding]:
    """D53 정의처에 닻이 없다 · D54 인용에 참조 Tag 가 없다 ([SR-122]<!--r747599549951--> · [SR-123]<!--r886363611705--> · DD-RM-54).

    🔴 박제·누적도 본다 — `check_body_section_keys`(D22)의 조용한 자리를 빌리지 «않는다».
       굳은 문서의 옛 꼴이 본보기로 남아 AI 가 따라 쓴다(2026-09-15 사용자 결정).
       빼는 것은 코드 블록 · `tag:no_check` · 생성물뿐이다(13.13.3).
    🔴 쓰지 않는다 — 붙일 표기를 알림에 보이는 데서 멈춘다([SR-59]<!--r646308525683-->).
    """
    kind = (doc.frontmatter.get("type") or "").strip()
    if kind in GENERATED_INDEX_TYPES:
        return []
    numbers = None
    out: list[Finding] = []
    for i, line in enumerate(doc.lines):
        if i < doc.fm_end or doc.in_fence[i]:
            continue
        hm = TRACE_HEADING.match(line)
        if not hm:
            continue
        spans = directive_spans(line, "no_check")
        if spans is None:
            continue
        text, off = hm.group(1), hm.start(1)
        found = [m for m in TRACE_ID.finditer(text)
                 if not any(a <= off + m.start(1) < b for a, b in spans)
                 and not _trace_in_band(text, m)]
        if not found:
            continue
        definition = _trace_definition(kind, text)
        keyed = {a.strip().strip("`~* ") for a in TRACE_REF_ALIAS.findall(line)}
        cited: list[str] = []
        for m in found:
            tid = m.group(1)
            if definition and (tid, m.start(1)) == definition:
                aliases = [a.strip().strip("`~* ") for a in TRACE_ANCHOR_ALIAS.findall(line)]
                if not re.search(r"<!--t\d{12,}-->", line):
                    out.append(finding("D53.trace_id_heading_no_anchor", doc.rel, i + 1,
                                       DL.t("D53.trace_id_heading_no_anchor_fix", tid=tid),
                                       tid=tid))
                elif tid not in aliases:
                    # 🔴 사전과 대괄호를 «함께» 고친다 — 참조 별명은 사전 «문서명» 을 따르고(SR-107),
                    #    닻은 원문이라 생성기가 다시 쓰지 않는다. 한쪽만 고치면 다른 쪽이 옛 이름으로 남는다.
                    shown = DL.t("D53.alias_shown", alias=aliases[0]) if aliases else ""
                    out.append(finding("D53.trace_id_anchor_alias_mismatch", doc.rel, i + 1,
                                       DL.t("D53.trace_id_anchor_alias_mismatch_fix", tid=tid),
                                       tid=tid,
                                       shown=shown))
            elif tid not in keyed and tid not in cited:
                cited.append(tid)
        if not cited:
            continue
        if numbers is None:
            numbers = _id_anchor_numbers(str(root))
        shown, missing, ambiguous = [], False, False
        for tid in cited[:MISMATCH_SHOW]:
            nums = numbers.get(tid, ())
            if len(nums) == 1:
                shown.append(f"[{tid}]<!--r{nums[0]}-->")
                continue
            shown.append(tid)
            missing |= not nums
            ambiguous |= len(nums) > 1
        note = DL.t("D54.fix")
        if ambiguous:
            note += DL.t("D54.fix_ambiguous")
        if missing:
            # 🔴 까닭 셋을 «가르지 않고» 함께 적는다 — 밖 저장소의 ID 와 걷힌 정의는 이 루트만 봐서는 안 갈린다.
            #    밖 이름 캐시로 가르면 캐시가 없는 저장소에서 «걷혔다» 가 거짓으로 뜬다([SDD_RM §13.13]<!--r104840435013--> 13.13.6).
            note += DL.t("D54.fix_missing")
        out.append(finding("D54.cited_trace_id_no_ref_tag", doc.rel, i + 1, note + ' (SDD_RM §13.13)',
                           v1=' · '.join(shown)))
    return out


# ── D72 사슬 문서 본문의 추적 ID ([DD-RM-102]<!--r498806328453--> · SR-259 · 2026-12-04) ──
#   🔴 판독은 `TRACE_ID` · `_trace_in_band` 하나다 — 제목(D53 · D54)과 두 벌로 두지 않는다(13.14).
#   🔴 «» 안은 원문 인용과 강조를 가르지 않고 함께 뺀다 — 원문을 고치는 사고가 빠짐보다 무겁다(13.14.1).
TRACE_QUOTE = re.compile(r"«[^«»\n]*»")
#   ID 바로 뒤에 같은 ID 의 Tag — `SR-02[SR-02]<!--r…-->` · `**IT-01**[IT-01]<!--t…-->`. 이미 보인다.
TRACE_SELF_TAG = re.compile(r"[`*~]*\[([^\[\]\n]+)\](?:\([^)\n]*\))?<!--[rt]\d{12,}-->")
#   링크 표시 글자가 끝난 자리부터 «그 링크 바로 뒤» 까지 — 경로 괄호 · 그 링크의 열쇠 · 빈칸만 건넌다(13.14.1).
#   🔴 낱말 · 줄표가 끼면 «바로 뒤» 가 아니다 — 그 Tag 가 링크 안의 ID 를 받는다고 기계가 가를 수 없다.
TRACE_LINK_TAIL = re.compile(r"\]\([^)\n]*\)(?:<!--[rt]\d{12,}-->)?[ \t]*")
# 줄임꼴 `SR-14·15` — 머리 ID(맨 글자이거나 별명) 뒤에 `·` · `,` 로 이은 맨 숫자([SDD_RM §13.14]<!--r498806328453--> 13.14.2).
#   🔴 계열은 `TRACE_ID` 와 같아야 한다 — 하나를 더하면 둘 다 고친다(13.14 «판독은 하나»).
#   머리는 별명 안(`[` 뒤)도 읽는다 — `[SR-14]<!--r…-->·15` 의 앞 번호는 이미 Tag 라도 뒤 번호는 맨 글자다.
TRACE_SHORT_HEAD = re.compile(r"(?<![A-Za-z0-9_\-])((MRS|OC|SR|IT|DD-[A-Za-z][A-Za-z0-9]*)-(\d+))(?![A-Za-z0-9_\-])")
#   머리와 구분자 사이에 올 수 있는 것 — 별명의 닫는 괄호 · 경로 괄호 · Tag 주석 · 백틱 · 굵게.
TRACE_SHORT_DECOR = re.compile(r"(?:\]|\([^)\n]*\)|<!--[rt]\d{12,}-->|[`*])*")
#   🔴 구분자는 `·` · `,` 뿐이다 — `/` · `와` · `과` · `및` 은 비율 · 낱말과 섞인다(13.14.2 실측 `3/3`).
TRACE_SHORT_SEP = re.compile(r"[ \t]*[·,][ \t]*")
TRACE_SHORT_NUM = re.compile(r"(`?)(\d+)\1")
#   숫자 바로 뒤가 이것이면 ID 가 아니다 — 영숫자 · `-`(날짜 · 다른 ID) · `.`(판 번호 · 소수) · 단위.
TRACE_SHORT_STOP = re.compile(r"[A-Za-z0-9_\-.]|쪽|건|개|회|차|%|줄|행|번째|년|월|일|초|분|자|칸|판|단계|명|배|[ \t]?(?:MB|KB|GB)\b")


def _trace_short_forms(line: str):
    """줄임꼴의 뒤쪽 번호 — (구분자 시작, 번호 시작(백틱 뺌), 끝(백틱 포함), 펼친 ID) · 13.14.2.

    🔴 오탐보다 놓침을 받는다 — 자릿수가 머리보다 짧으면 · 번호 구간이면 읽지 않는다(13.14.2).
    """
    for m in TRACE_SHORT_HEAD.finditer(line):
        head_before = line[:m.start(1)].rstrip("`[ ")   # 별명 머리 `~ [SR-12]<!--r…-->` 도 구간 끝이다
        if _trace_in_band(line, m) or (head_before.endswith(("~", "〜")) and not head_before.endswith("~~")):
            continue                                   # `SR-10 ~ SR-12 · 15` — 구간 끝 뒤의 나열
        family, width = m.group(2), len(m.group(3))
        pos = TRACE_SHORT_DECOR.match(line, m.end(1)).end()
        while True:
            sep = TRACE_SHORT_SEP.match(line, pos)
            if not sep:
                break
            num = TRACE_SHORT_NUM.match(line, sep.end())
            if not num or len(num.group(2)) < width or TRACE_SHORT_STOP.match(line, num.end()):
                break
            if line[num.end():].lstrip(" `").startswith(("~", "〜")):
                break                                  # 구간의 앞 끝 — `` · `09` ~ `12` ``
            yield sep.start(), num.start(2), num.end(), f"{family}-{num.group(2)}"
            pos = TRACE_SHORT_DECOR.match(line, num.end()).end()


def trace_body_hits(doc: Doc) -> list[tuple[int, int, int, str, bool, str]]:
    """사슬 문서 본문의 맨 추적 ID — (줄 0-based, 시작, 끝, ID, 링크 표시 글자 안인가, 남길 앞 글자) · DD-RM-102.

    `검사 D72` 와 `gen_tags.py --suggest-refs` 가 «같은 자리» 를 읽는다 — 두 벌이면 알림과 후보가 갈린다.
    시작 · 끝은 «바꿀 글자» 의 범위다 — ID 를 백틱이 바로 감쌌으면 백틱까지 든다(바꿀 때 걷는다 · SR-234).
    🔴 조용한 자리 아홉([SDD_RM §13.14]<!--r498806328453--> 13.14.1) — 코드 펜스 · frontmatter · 제목 · 번호 구간 ·
       `tag:no_check` · 변경이력 구역 · «» 안 · 바로 뒤에 같은 ID 의 Tag(링크 표시 글자 안이면 그 링크 바로 뒤) ·
       그 절의 정의 ID · 생성물.
    🔴 링크 표시 글자 안의 ID 는 짚되 표시로 가른다 — 처방은 «링크 뒤에 Tag» 이고 후보로는 내지 않는다(13.14).
       표시 글자 판정은 `검사 D15` 와 같은 `link_text_spans` 다 — 두 벌이면 한쪽만 고쳐져 둘이 다시 갈린다.
    🔴 줄임꼴의 뒤쪽 번호(`SR-14·15` 의 `15`)도 펼친 ID 로 낸다(13.14.2) — 시작은 «구분자» 부터이고
       «남길 앞 글자» 가 그 구분자다. 바꿀 글자가 숫자만이면 같은 줄 앞쪽의 같은 숫자를 바꾼다(13.14).
       맨 ID 는 «남길 앞 글자» 가 빈 글자다.
    """
    kind = (doc.frontmatter.get("type") or "").strip()
    if kind not in CHAIN_TYPES or kind in GENERATED_INDEX_TYPES:
        return []
    own: str | None = None
    out: list[tuple[int, int, int, str, bool]] = []
    for i, line in enumerate(doc.lines):
        if i < doc.fm_end or doc.in_fence[i]:
            continue
        hm = TRACE_HEADING.match(line)
        if hm:
            # 절의 정의 ID 는 다음 제목까지 산다 — 자기 가리킴은 짚지 않는다
            d = _trace_definition(kind, hm.group(1))
            own = d[0] if d else None
            continue
        if doc.in_changelog[i]:
            continue
        spans = directive_spans(line, "no_check")
        if spans is None:
            continue
        quiet = spans + [(q.start(), q.end()) for q in TRACE_QUOTE.finditer(line)]
        links = link_text_spans(line)
        found: list[tuple[int, int, int, str, str]] = []   # (자리, 바꿀 시작, 끝, ID, 남길 앞 글자)
        for m in TRACE_ID.finditer(line):
            if _trace_in_band(line, m):
                continue
            s, e = m.start(1), m.end(1)
            if s > 0 and line[s - 1] == "`" and line[e:e + 1] == "`":
                found.append((s, s - 1, e + 1, m.group(1), ""))
            else:
                found.append((s, s, e, m.group(1), ""))
        for sep_s, num_s, e, tid in _trace_short_forms(line):
            found.append((num_s, sep_s, e, tid, line[sep_s:num_s].rstrip("`")))
        for pos, s, e, tid, keep in sorted(found):
            if tid == own or any(a <= pos < b for a, b in quiet):
                continue
            link_end = next((b for a, b in links if a <= pos < b), None)
            if link_end is None:
                after = e                              # 백틱은 바꿀 글자에 들었다 — 끝이 곧 «바로 뒤» 다
            else:
                tail = TRACE_LINK_TAIL.match(line, link_end)
                after = tail.end() if tail else None
            t = TRACE_SELF_TAG.match(line, after) if after is not None else None
            if t and t.group(1).strip().strip("`~* ") == tid:
                continue
            out.append((i, s, e, tid, link_end is not None, keep))
    return out


def check_trace_id_body(doc: Doc, root: Path) -> list[Finding]:
    """D72 사슬 문서 본문의 추적 ID 에 참조 Tag 가 없다 — 경고 ([SR-259]<!--r407809822659--> · DD-RM-102).

    🔴 `D54` 를 넓히지 않는다 — 처방은 같지만 대상(사슬 문서의 본문)과 기준선이 다르다(13.14).
    🔴 쓰지 않는다 — 붙일 표기를 알림에 보이는 데서 멈춘다([SR-59]<!--r646308525683-->).
       고치는 길은 `gen_tags.py --suggest-refs` → 판별 → `--apply-refs` 다(DD-DS-11).
    """
    hits = trace_body_hits(doc)
    if not hits:
        return []
    numbers = _id_anchor_numbers(str(root))
    by_line: dict[int, list[str]] = {}
    in_link: dict[int, list[str]] = {}
    short: dict[int, list[str]] = {}
    for i, _s, _e, tid, linked, keep in hits:
        ids = by_line.setdefault(i, [])
        if tid not in ids:
            ids.append(tid)
        if linked and tid not in in_link.setdefault(i, []):
            in_link[i].append(tid)
        if keep and tid not in short.setdefault(i, []):
            short[i].append(tid)
    out: list[Finding] = []
    for i, ids in by_line.items():
        shown, missing, ambiguous = [], False, False
        for tid in ids[:MISMATCH_SHOW]:
            nums = numbers.get(tid, ())
            if len(nums) == 1:
                shown.append(f"[{tid}]<!--r{nums[0]}-->")
                continue
            shown.append(tid)
            missing |= not nums
            ambiguous |= len(nums) > 1
        note = DL.t("D72.fix")
        if in_link.get(i):
            # 처방이 갈린다 — 표시 글자 안을 바꾸면 `검사 D15` 가 운다(13.14)
            note += DL.t("D72.fix_link_text", v1=' · '.join(in_link[i]))
        if short.get(i):
            # 줄임꼴의 뒤쪽 번호 — 펼쳐 쓴다(13.14.2)
            note += DL.t("D72.fix_short_form", v1=' · '.join(short[i]))
        if ambiguous:
            note += DL.t("D54.fix_ambiguous")
        if missing:
            note += DL.t("D54.fix_missing")   # 까닭 셋은 제목과 같다(13.13.6)
        out.append(finding("D72.body_trace_id_no_ref_tag", doc.rel, i + 1, note + ' (SDD_RM §13.14)',
                           v1=' · '.join(shown)))
    return out


def check_markers(doc: Doc, anchors: set[str] | None = None) -> list[Finding]:
    """D17·D18 마커 — 번호가 사전에 있나 · 그 블록에 정의 줄이 있나 ([체계 §5.3.1]<!--r813540782699--> · v8.120).

    🔴 «펜스 안» 만 본다. 마커는 숨을 수 없는 자리의 표기이고, 펜스 밖에서는
       형태 2~4 를 쓴다. 밖의 `Tag[r…]` 는 정의 줄이거나 그 표기를 «설명하는» 글이다.

    D17  번호가 닻에 없다   — 조회가 막힌다. 마커는 번호가 전부라 잃으면 복구할 길이 없다
    D18  정의 줄이 없다     — 그 블록이 «읽을 수 없는 글» 이 된다. 사람에게 숫자는 뜻이 없다

    정의 줄은 «같은 문서» 어디에나 둘 수 있다(펜스 위·아래). 블록마다 요구하지 않는다 —
    한 문서가 같은 절을 여러 블록에서 가리키면 정의를 되풀이하게 되어 본문이 정의로 덮인다.
    """
    if doc.frozen_lines:
        return []                            # 박제·누적 — 고칠 수 없는 자리다
    out: list[Finding] = []
    # 🔴 정의 줄은 «펜스 안에도» 있을 수 있다 — 규격이 자기 표기를 블록째 보인다
    defined = {m.group(1) for line in doc.lines for m in MARKER_DEF.finditer(line)}
    seen: set[str] = set()
    for i, line in enumerate(doc.lines, 1):
        if not doc.in_fence[i - 1]:
            continue
        for m in MARKER.finditer(line):
            num = m.group(1)
            if anchors is not None and num not in anchors:
                out.append(finding("D17.marker_number_no_anchor", doc.rel, i, line.strip()[:60], num=num))
            if num not in defined and num not in seen:
                seen.add(num)
                out.append(finding("D18.marker_no_definition", doc.rel, i, line.strip()[:60], num=num))
    return out



SRC_DIRS_DEFAULT = ("scripts", "hooks", "install")
TEST_DIRS_DEFAULT = ("tests", "test")  # 시험 폴더 — Python 은 `tests`, Dart 는 `test` ([SDD_RM §20.4.1]<!--r408728618760-->)
OUT_OF_LIST_MIN = 10   # 목록 «밖» 소스가 이보다 적으면 알리지 않는다 ([SDD_RM §5.4]<!--r159520905471--> 실측)
SRC_SKIP = ("node_modules", ".git", "__pycache__", "cache", "output",
            ".venv", "build", ".dart_tool", "tests", "documents")


def src_dirs(root: Path) -> tuple:
    """소스를 찾는 폴더 — `<root>/.doccheck.json` 의 `src_dirs` 로 덮는다 ([SR-75])。

    🔴 `anchor_dirs` 와 «같은 형태» 다 — 기본값이 곧 지금 동작이라
       설정 파일이 없어도 이 저장소의 결과가 바뀌지 않는다.
    🔴 **읽는 곳이 하나여야 한다** — `source_files` 를 쓰는 검사가 모두 이것을 본다.
       한쪽만 설정을 읽고 한쪽이 리터럴을 가지면 «반쪽» 이 된다(`anchor_dirs` 주석).
    """
    v = _config_data(root).get("src_dirs")
    if isinstance(v, list) and v:
        return tuple(str(x) for x in v)
    return SRC_DIRS_DEFAULT

def src_dir_origins(root: Path) -> dict[str, str]:
    """`src_dirs` 가 «어디서 왔나» — `--print-config` 의 출처 열 (SR-72 · [SDD_RM §5.3]<!--r882477268766-->).

    🔴 `src_dirs` 의 반환형을 바꾸지 «않는다» — `anchor_origins` 와 같은 근거다.
       읽는 쪽이 여럿이라 반환형을 건드리면 남의 검사가 함께 깨진다.
    """
    data = _config_data(root)
    return {k: (ORIGIN_FILE if k in data else ORIGIN_DEFAULT) for k in ("src_dirs", "test_dirs")}


def testing_dirs(root: Path) -> tuple:
    """시험 폴더 — `<root>/.doccheck.json` 의 `test_dirs` 로 덮는다 (2026-09-15 · Q-262 · [SDD_RM §20.4.1]<!--r408728618760-->).

    🔴 **읽는 곳이 하나다** — `R3` 시험 갈래 · `R4` 선언 수집 · `R6` 건너뛸 폴더 · `hook H2` 가 이것을 본다.
       종전에는 `R4`·`R6` 가 `tests` 를 코드에 적어 Dart 의 `test` 가 빠졌다.
    """
    v = _config_data(root).get("test_dirs")
    if isinstance(v, list) and v:
        return tuple(str(x) for x in v)
    return TEST_DIRS_DEFAULT


# ── 언어 표 — 소스를 읽는 검사가 «함께» 쓴다 (SR-19 · [SDD_RM §2]<!--r711883871262-->) ──────────────
#   🔴 확장자를 코드 «안» 에 흩어 두면 언어가 늘 때마다 찾아 고쳐야 하고,
#      빠뜨리면 검사가 «조용히 꺼진다». 실물: `install/` 은 SRC_DIRS 에 있는데
#      `.py` 가 0개라 R3 가 `.ps1` 세 파일을 한 번도 안 봤다(2026-08-28).
#   🔴 이 표에 없는 언어는 «없다» 가 아니라 «안 본다» 다 — `check_lang_coverage` 가 알린다.
SCRIPT_BLOCK = re.compile("<script[^>]*>(.*?)</script>", re.S | re.I)


def _html_harvest(text: str) -> set:
    """`<script>` 블록을 뽑아 js 규칙으로 읽는다 (Phase 185 · 2026-09-01).

    🔴 `html` 은 «선언» 이 없다 — `id`·`class` 는 속성이고 함수는 스크립트 안에 있다.
       정규식 하나로 표현할 수 없어 **절차** 가 필요하고, 그 자리를 Phase 184 가 만들었다.
    🔴 js 규칙을 «빌려 쓴다» — 같은 패턴을 두 벌 두면 한쪽이 낡는다.
    """
    js = HARVEST_BY_EXT.get(".js")
    if js is None:
        return set()
    out: set = set()
    for m in SCRIPT_BLOCK.finditer(text):
        out |= js(m.group(1))
    return out


def _rx(pats: tuple, reads: tuple = (), note: str | None = None):
    """정규식 목록으로 심볼을 거두는 기본 구현 (Phase 100 · 2026-09-01).

    🔴 «거두는 것» 을 언어가 «갖게» 하는 것이 이 갈래의 요지다.
       종전에는 모든 언어의 정규식을 평평하게 모아 «모든 파일에» 적용했다 —
       지금 두 언어는 서로 배타적이라 결과가 같지만(실측 차이 0),
       `html` 처럼 «선언이 없는» 언어는 정규식 하나로 표현할 수 없다.
       그 언어는 자기 `harvest` 를 갖는다 — `<script>` 를 뽑아 js 규칙으로 읽는 식이다.
    🔴 `reads` 는 환경 변수의 «읽는 자리» 다 (2026-10-30 · Phase 265) — 한 줄에 둘 이상일 수 있어
       줄 머리에서 한 번만 맞추는 선언 규칙과 따로 «모두» 거둔다. `note` 로 시작하는 줄
       (그 언어의 줄 주석)은 건너뛴다 — 주석의 언급은 선언이 아니다.
       읽기는 «주석 줄을 뺀 본문 전체» 에 맞춘다 — 인자가 다음 줄로 넘어가는 읽기(`String.fromEnvironment(` ↵ `'X'`)가 있다.
    """
    rxs = tuple(re.compile(x) for x in pats)
    rds = tuple(re.compile(x) for x in reads)

    def harvest(text: str) -> set:
        out: set = set()
        lines = text.splitlines()
        for line in lines:
            for rx in rxs:
                m = rx.match(line)
                if m:
                    out.add(m.group(1))
        if rds:
            body = chr(10).join(x for x in lines if not (note and x.lstrip().startswith(note)))
            for rx in rds:
                out.update(m.group(1) for m in rx.finditer(body))
        return out

    return harvest


def _dart_harvest(base):
    """dart 거두기에 «그 파일 클래스의 이름 붙은 생성자» 를 더한다 (2026-10-30 · Phase 265).

    🔴 `Foo.bar(` 로 시작하는 줄은 호출일 수도 있다 — 그 파일이 `class Foo` 를 선언할 때만 생성자로 읽는다.
       남의 클래스를 부르는 줄(`Navigator.pop(`)은 거두지 않는다.
    """
    ctor = re.compile(r"^\s*(?:const\s+)?([A-Z][\w$]*)\.([A-Za-z_$][\w$]*)\s*\(")
    cls = re.compile(r"^\s*(?:(?:abstract|sealed|base|final|interface|mixin)\s+)*class\s+([A-Za-z_$][\w$]*)")

    def harvest(text: str) -> set:
        out = base(text)
        lines = text.splitlines()
        mine = {m.group(1) for x in lines if (m := cls.match(x))}
        for x in lines:
            m = ctor.match(x)
            if m and m.group(1) in mine:
                out.add(m.group(2))
        return out

    return harvest


# ── 주석 · 문서 문자열 가르기 — `검사 D52` 가 «붙일 자리» 를 고른다 ─────────────
#    규격: [SDD_RM §20.2]<!--r135103897472--> · 돌려주는 값은 {줄 번호: [(시작 열, 끝 열)…]}.
#    🔴 `None` 과 `{}` 는 다르다 — `None` 은 «가르지 못했다» 라 그 파일에서 `D52` 가 조용하고,
#       `{}` 는 «주석이 없다» 다. 틀린 알림보다 조용한 편이 낫다.

def _py_notes(text: str) -> dict | None:
    """Python — 주석은 토큰, 문서 문자열은 구문 트리에서 «모듈 · 클래스 · 함수의 첫 문장» 인 문자열.

    🔴 따옴표 셋으로 가르지 않는다 — 따옴표 셋으로 쓴 여러 줄 «출력» 문자열이 있다.
    🔴 모듈이 `__doc__` 를 «읽으면» 모듈 문서 문자열은 뺀다 — `--help` 에 찍히는 글이다([SDD_RM §20.2]<!--r135103897472-->).
       판정은 이름 `__doc__` 를 읽는 자리가 있나 하나다. 통째로 빼면 안 찍히는 설계 머리말까지 조용해진다.
    """
    import ast       # noqa: PLC0415 — `D52` 가 돌 때만 필요하다
    import io        # noqa: PLC0415
    import tokenize  # noqa: PLC0415
    try:
        tree = ast.parse(text)
        toks = list(tokenize.generate_tokens(io.StringIO(text).readline))
    except Exception:
        return None
    lines = text.split(chr(10))          # 🔴 토큰 분해기와 같은 줄 나누기 — `splitlines()` 는 폼 피드에서도 나눈다
    out: dict = {}

    def add(n: int, a: int, b: int) -> None:
        out.setdefault(n, []).append((a, b))

    def char_col(n: int, byte_col: int) -> int:
        # 🔴 구문 트리의 열은 «UTF-8 바이트» 다 — 판독기의 열은 글자라 옮겨 잰다
        raw = lines[n - 1].encode("utf-8") if 0 < n <= len(lines) else b""
        return len(raw[:byte_col].decode("utf-8", "ignore"))

    for t in toks:
        if t.type == tokenize.COMMENT:
            add(t.start[0], t.start[1], t.end[1])
    shown_doc = any(isinstance(n, ast.Name) and n.id == "__doc__" and isinstance(n.ctx, ast.Load)
                    for n in ast.walk(tree))
    for node in ast.walk(tree):
        if not isinstance(node, (ast.Module, ast.ClassDef, ast.FunctionDef, ast.AsyncFunctionDef)):
            continue
        if shown_doc and isinstance(node, ast.Module):
            continue                     # 화면에 찍히는 주석 — 출력 문자열과 같은 자리다
        body = node.body
        if not body or not isinstance(body[0], ast.Expr):
            continue
        v = body[0].value
        if not (isinstance(v, ast.Constant) and isinstance(v.value, str)):
            continue
        first, last = v.lineno, v.end_lineno or v.lineno
        for n in range(first, last + 1):
            width = len(lines[n - 1]) if 0 < n <= len(lines) else 0
            a = char_col(n, v.col_offset) if n == first else 0
            b = char_col(n, v.end_col_offset) if n == last and v.end_col_offset is not None else width
            add(n, a, b)
    return out


def _line_notes(prefixes: tuple, block: tuple | None = None, shown_block=None):
    """줄 모양 — «줄 전체가 주석» 인 줄만 본다. 표준 문법 분해가 없는 언어의 자리다.

    🔴 코드 뒤에 붙은 주석(`x = 1  # …`)은 조용하다 — 문자열 안의 표시와 못 가른다.
    🔴 `shown_block` 이 블록 안 한 줄에라도 맞으면 그 블록은 통째로 뺀다 — 화면에 찍히는 주석이다
       (PowerShell 도움말 · [SDD_RM §20.2]<!--r135103897472-->). 블록이 닫힐 때까지 모아 두었다가 정한다.
    """
    def split(text: str) -> dict:
        out: dict = {}
        inside = False
        held: list = []

        def close() -> None:
            if shown_block is None or not any(shown_block.match(h.strip()) for _, h in held):
                for k, h in held:
                    out[k] = [(0, len(h))]
            held.clear()

        for n, line in enumerate(text.split(chr(10)), 1):
            s = line.lstrip()
            if block and not inside and s.startswith(block[0]):
                held.append((n, line))
                inside = block[1] not in s[len(block[0]):]
                if not inside:
                    close()
            elif inside:
                held.append((n, line))
                inside = block[1] not in s
                if not inside:
                    close()
            elif s.startswith(prefixes):
                out[n] = [(0, len(line))]
        if held:
            close()                      # 닫히지 않은 블록 — 종전처럼 끝까지 주석으로 읽는다
        return out
    return split


# PowerShell 도움말 표지 — `Get-Help` 가 이 줄이 든 블록을 도움말로 읽는다
PS_HELP_KEYWORD = re.compile(
    r"^(?:<#)?\s*\.(?:SYNOPSIS|DESCRIPTION|PARAMETER|EXAMPLE|INPUTS|OUTPUTS|NOTES|LINK|COMPONENT|ROLE"
    r"|FUNCTIONALITY|FORWARDHELPTARGETNAME|FORWARDHELPCATEGORY|REMOTEHELPRUNSPACE|EXTERNALHELP)\b",
    re.IGNORECASE)


# Dart 선언 꼴의 조각 (2026-10-30 · Phase 265) — 줄 머리의 «형 + 이름» 이 선언이다.
#   🔴 형 자리에 예약어가 오면 선언이 아니다 — `return x;` · `await f();` · `const Foo(` 는 언급 · 호출이다.
#   🔴 형 없이 `이름(` 으로 시작하는 줄은 거두지 않는다 — 호출이라 바깥 API 이름이 «선언» 으로 섞인다.
_DART_KW = ("return|await|yield|throw|new|const|final|var|late|static|external|abstract|covariant"
            "|case|else|if|for|while|switch|do|try|catch|assert|break|continue|import|export|part|library"
            "|show|hide|in|is|as|super|this|required|default|with|on|async|sync|get|set|factory|operator"
            "|extends|implements|typedef|enum|class|mixin|extension")
_DART_TYPE = (r"(?:\([^()]*\)\??"                         # 레코드 형 `({int a, String b})`
              r"|(?!(?:" + _DART_KW + r")\b)[A-Za-z_$][\w$]*(?:\.[A-Za-z_$][\w$]*)*(?:<[^;=(){}]*>)?\??)")
_DART_MOD = r"(?:@\w+(?:\([^)]*\))?\s+)*(?:(?:static|external|abstract|covariant)\s+)*"
_DART_ID = r"([A-Za-z_$][\w$]*)"
# Kotlin 앞머리 — 애너테이션 · 가시성 · 상속 · 종류 수식어 (2026-10-31 · Phase 266)
_KT_MOD = (r"(?:@[\w.]+(?:\([^)]*\))?\s+)*"
           r"(?:(?:public|private|internal|protected|override|open|abstract|final|data|sealed|inline|noinline"
           r"|suspend|const|lateinit|companion|enum|annotation|inner|value|external|operator|infix|tailrec"
           r"|expect|actual)\s+)*")


SOURCE_LANGS = (
    # 이름            확장자                        선언을 «만드는» 줄 · 주석 가르기(없으면 `D52` 가 조용하다)
    ("python", (".py",),
     _rx((r"^\s*(?:def|class)\s+([A-Za-z_]\w*)",
      r"^\s*([A-Za-z_]\w*)\s*(?::[^=]+)?=[^=]",
      # 🔴 환경 변수는 «읽는 자리» 가 선언이다 (2026-10-11) — 이름이 문자열로만 있어 위 둘이 못 거둔다.
      #    주석 줄은 빼고(언급은 선언이 아니다), 안내 문자열에 이름이 «나오는» 것도 읽기가 아니다.
      r"^(?!\s*#).*?\bos\.(?:environ\.get|getenv)\(\s*[\"']([A-Z][A-Z0-9_]*)[\"']",
      r"^(?!\s*#).*?\bos\.environ\[\s*[\"']([A-Z][A-Z0-9_]*)[\"']\s*\]")),
     _py_notes),
    # 🔴 환경 변수의 «읽는 자리» 를 더했다 (2026-10-30 · Phase 265) — `$env:X` · `[Environment]::GetEnvironmentVariable('X')`.
    ("powershell", (".ps1", ".psm1", ".psd1"),
     _rx((r"^\s*function\s+([A-Za-z][\w-]*)",
          r"^\s*\$([A-Za-z_]\w*)\s*=[^=]"),
         reads=(r"\$env:([A-Za-z_]\w*)",
                r"\[(?:System\.)?Environment\]::GetEnvironmentVariable\(\s*['\"]([A-Za-z_]\w*)['\"]"),
         note="#"),
     _line_notes(("#",), ("<#", "#>"), PS_HELP_KEYWORD)),
    # 🔴 Dart 선언 꼴을 넓혔다 (2026-10-30 · Phase 265) — 종전에는 `void|Future<…>|int|double|bool|String` 으로
    #    시작하는 메서드만 읽어 `static` · 형을 앞에 둔 필드 · 다른 반환형이 «없는 심볼» 로 울었다
    #    (triangle_game 사본 `R4` 409 중 358 의 이름이 소스에 글자로 있었다). «선언 문법» 만 더한다 — 호출 · 언급은 안 거둔다.
    #    설정 키 문자열 상수(`static const String keyX = 'X_Y';`)는 값이 그 키의 이름이라 값을 거둔다.
    #    읽는 자리는 `bool|int|String.fromEnvironment('X')` · `Platform.environment['X']` 다.
    ("dart", (".dart",),
     _dart_harvest(_rx((r"^\s*(?:(?:abstract|sealed|base|final|interface|mixin)\s+)*class\s+" + _DART_ID,
          r"^\s*(?:base\s+)?mixin\s+(?!class\b)" + _DART_ID,
          r"^\s*enum\s+" + _DART_ID,
          r"^\s*extension\s+(?:type\s+)?(?!on\b)" + _DART_ID,
          r"^\s*typedef\s+" + _DART_ID + r"\s*(?:<[^=]*>)?\s*=",
          r"^\s*typedef\s+" + _DART_TYPE + r"\s+" + _DART_ID + r"\s*\(",
          r"^\s*" + _DART_MOD + r"(?:const|final)\s+(?:String\s+)?[A-Za-z_$][\w$]*\s*=\s*['\"]([A-Z][A-Z0-9]*(?:_[A-Z0-9]+)+)['\"]\s*;",
          r"^\s*" + _DART_MOD + r"(?:late\s+)?(?:final|const|var)\s+(?:" + _DART_TYPE + r"\s+)?" + _DART_ID + r"\s*(?:=(?!=)|;|,)",
          r"^\s*" + _DART_MOD + r"late\s+" + _DART_TYPE + r"\s+" + _DART_ID + r"\s*(?:=(?!=)|;)",
          r"^\s*" + _DART_MOD + r"(?:" + _DART_TYPE + r"\s+)?(?:get|set)\s+" + _DART_ID + r"\s*(?:=>|\{|\()",
          r"^\s*" + _DART_MOD + _DART_TYPE + r"\s+" + _DART_ID + r"\s*(?:<[^>]*>)?\s*\(",
          r"^\s*" + _DART_MOD + _DART_TYPE + r"\s+" + _DART_ID + r"\s*(?:=(?!=)|;|,)",
          r"^\s*(?:const\s+)?factory\s+[A-Za-z_$][\w$]*\.([A-Za-z_$][\w$]*)\s*\("),
         reads=(r"\b(?:bool|int|String)\.fromEnvironment\(\s*['\"]([A-Za-z_]\w*)['\"]",
                r"\bPlatform\.environment\[\s*['\"]([A-Za-z_]\w*)['\"]\s*\]"),
         note="//")),
     _line_notes(("//",))),
    ("sql", (".sql",),
     # 🔴 스키마를 붙인 이름(`public.get_my_peer_ids`)은 스키마를 건너 이름을 거둔다 (2026-10-30 · Phase 265)
     _rx((r"(?i)^\s*create\s+(?:or\s+replace\s+)?(?:table|view|function|index|type|policy|trigger)\s+(?:if\s+not\s+exists\s+)?(?:['`\"]?[A-Za-z_]\w*['`\"]?\.)?['`\"]?([A-Za-z_]\w*)",)),
     _line_notes(("--",))),
    # 🔴 TypeScript 선언 꼴도 거둔다 (2026-10-28 · Q-320) — 종전에는 `const 이름 =` 만 읽어
    #    `export const X: 형 =` 과 `declare const X: 형;`(`.d.ts`)을 놓쳤고, 따르는 저장소가
    #    맞는 이름의 백틱을 벗겨 `R4` 를 피했다. «선언 문법» 만 더한다 — 언급은 여전히 안 거둔다.
    ("javascript", (".js", ".mjs", ".cjs", ".ts", ".tsx", ".jsx"),
     _rx((r"^\s*(?:export\s+)?(?:default\s+)?(?:declare\s+)?(?:async\s+)?function\*?\s+([A-Za-z_$][\w$]*)",
          r"^\s*(?:export\s+)?(?:declare\s+)?(?:const|let|var)\s+([A-Za-z_$][\w$]*)\s*(?::[^=;]+)?(?:=[^=]|;)",
          r"^\s*(?:export\s+)?(?:default\s+)?(?:declare\s+)?(?:abstract\s+)?class\s+([A-Za-z_$][\w$]*)",
          r"^\s*(?:export\s+)?(?:declare\s+)?interface\s+([A-Za-z_$][\w$]*)",
          r"^\s*(?:export\s+)?(?:declare\s+)?type\s+([A-Za-z_$][\w$]*)\s*(?:<[^=]*>)?\s*=",
          r"^\s*(?:export\s+)?(?:declare\s+)?(?:const\s+)?enum\s+([A-Za-z_$][\w$]*)"),
         # 🔴 환경 변수의 «읽는 자리» (2026-10-30 · Phase 265) — `Deno.env.get('X')` · `process.env.X` · `import.meta.env.X`
         reads=(r"\bDeno\.env\.get\(\s*['\"`]([A-Za-z_]\w*)['\"`]",
                r"\bprocess\.env\.([A-Za-z_]\w*)",
                r"\bprocess\.env\[\s*['\"`]([A-Za-z_]\w*)['\"`]\s*\]",
                r"\bimport\.meta\.env\.([A-Za-z_]\w*)"),
         note="//"),
     _line_notes(("//",))),
    # 🔴 HTML 은 주석을 가르지 않는다 — 숨은번호의 `-->` 가 감싼 주석을 먼저 닫아 문서를 깨뜨린다
    ("html", (".html", ".htm"), _html_harvest, None),
    # 🔴 2026-10-31 에 넣었다 (Phase 266 · Q-345) — 안 넣으면 `android/` 를 소스 폴더에 넣는 순간 `R5` 가 울어
    #    검사 범위를 못 넓힌다. 빌드 설정(`build.gradle.kts`)의 읽는 자리 `System.getenv("X")` 도 거둔다.
    #    Groovy `.gradle` 은 넣지 않는다 — 앱의 빌드 설정은 `.kts` 이고, triangle_game 의 `.gradle` 은 가져온 플러그인뿐이었다.
    ("kotlin", (".kt", ".kts"),
     _rx((r"^\s*" + _KT_MOD + r"(?:class|interface|object)\s+([A-Za-z_]\w*)",
          r"^\s*" + _KT_MOD + r"fun\s+(?:<[^>]*>\s*)?(?:[\w.<>?]+\.)?([A-Za-z_]\w*)\s*\(",
          r"^\s*" + _KT_MOD + r"(?:val|var)\s+([A-Za-z_]\w*)",
          r"^\s*" + _KT_MOD + r"typealias\s+([A-Za-z_]\w*)"),
         reads=(r"\bSystem\.getenv\(\s*\"([A-Za-z_]\w*)\"",),
         note="//"),
     _line_notes(("//",))),
    # 🔴 2026-09-08 에 넣었다 ([SR-19]) — `install/install.sh` 가 목록 밖이라
    #    그 파일의 «두 세대 전» 머리말을 `D43` 이 못 봤다. 언어가 목록에 없으면
    #    그 파일을 읽는 검사가 통째로 «조용히 꺼진다».
    ("shell", (".sh", ".bash"),
     _rx((r"^\s*(?:function\s+)?([A-Za-z_]\w*)\s*\(\)",
          r"^\s*(?:export\s+|readonly\s+)?([A-Za-z_]\w*)=[^=]")),
     _line_notes(("#",))),
)
LANG_EXTS = frozenset(e for _, exts, *_ in SOURCE_LANGS for e in exts)
# 🔴 확장자로 «언어» 를 고르고 그 언어의 규칙만 쓴다 — 평평하게 모으지 않는다
HARVEST_BY_EXT = {e: h for _, exts, h, _ in SOURCE_LANGS for e in exts}
NOTES_BY_EXT = {e: n for _, exts, _, n in SOURCE_LANGS for e in exts}


def source_files(root: Path, subs: tuple | None = None) -> list:
    """`SOURCE_LANGS` 가 아는 확장자만 모은다 — 언어를 코드에 박지 않는다(SR-19).

    🔴 git 이 보는 파일만 낸다 (2026-10-31 · Q-345) — `R6` 이 쓰는 같은 조회(`_git_visible`)다.
       폴더를 통째로 훑자 `.gitignore` 에 든 백업 덤프가 소스로 읽혀 `D52` 가 울었다(triangle_game 356).
       git 밖이면 지금처럼 다 낸다 — 거를 근거가 없다.
    """
    visible = _git_visible(root)
    out: list = []
    for sub in (subs if subs is not None else src_dirs(root)):
        d = root / sub
        if not d.is_dir():
            continue
        out += [f for f in sorted(d.rglob("*"))
                if f.is_file() and f.suffix in LANG_EXTS
                and (visible is None or f.relative_to(root).as_posix() in visible)]
    return out


def check_lang_coverage(root: Path, docs: str = "documents") -> list[Finding]:
    """R5 소스가 있는데 «아는 언어가 하나도 없다» (SR-19).

    🔴 침묵과 통과를 가르는 것이 이 조각의 전부다 — 확장자 목록이 대상 저장소와
       어긋나면 검사는 0건을 내고, 그 0건은 «깨끗함» 과 구별되지 않는다.
       2026-08-05 에 `D3` 가 목록 파일 개명으로 같은 꼴로 꺼진 적이 있다.
    🔴 2026-09-10 까지 `R4` 로 냈다 — 한 코드가 «뜻이 다른 셋» 을 싣고 있었고
       등재처는 심볼 쪽만 정의해, 화면의 코드를 규격에서 찾으면 다른 설명이 나왔다.
       래칫이 셋을 «합산» 하던 것이 더 조용한 갈래다([SDD_RM §2.3]<!--r132571989905-->).
    """
    if docs != "documents":
        return []                       # 축마다 재면 같은 지적이 세 번 뜬다
    out: list[Finding] = []
    for sub in src_dirs(root):
        d = root / sub
        if not d.is_dir():
            continue
        seen = known = 0
        for f in d.rglob("*"):
            if not f.is_file() or "__pycache__" in f.parts or f.name.startswith("."):
                continue
            seen += 1
            known += f.suffix in LANG_EXTS
        if seen and not known:
            out.append(finding("R5.no_known_language", f'{sub}/', 0, DL.t("R5.add_source_lang"),
                               seen=seen,
                               v1=' · '.join((n for n, *_ in SOURCE_LANGS))))
    return out


REQUIRED_CONFIGS = (
    # 자리                              없으면 무엇이 일어나나(알림 이름)          사슬만  장치 설정
    (".gitattributes", "D35.why_gitattributes", False, False),
    ("documents/change_contract.yaml", "D35.why_change_contract", False, False),
    (".surface_check.json", "D35.why_surface_check", True, True),
    ("documents/.doc_warnings.json", "D35.why_warning_baseline", False, False),
)
# 경고 기준선 — 없으면 «늘었나» 판정이 조용히 멎는다 ([SR-264] · [SDD_RM §5.5]<!--r806728040674--> · 2026-12-11).
#   🔴 알리기는 한다 · 경고 기준선의 «늘었나» 에서만 뺀다 — 쓰는 순간 한 건이 굳고 다음 실행이 «줄었다» 를 찍는다.
#   🔴 자리는 `baseline_path(root, "documents")` 와 같다 — 아래 `BASELINE_NAME` 정의 곁의 assert 가 묶는다.
WARNING_BASELINE = "documents/.doc_warnings.json"
# 장치마다 두는 git 밖 설정 — 새 clone 이면 어느 장치든 빠져 있다 ([SDD_RM §5.5]<!--r806728040674--> · 2026-10-27).
#   🔴 알리기는 한다([SR-76]) · 경고 기준선의 «늘었나» 에서만 뺀다 — 세면 새 clone 의 `check_all` 이 실패한다.
DEVICE_CONFIGS = frozenset(rel for rel, *_, device in REQUIRED_CONFIGS if device)


def check_config_presence(root: Path, docs: str = "documents") -> list[Finding]:
    """D35 갖춰야 할 것이 빠졌나 ([SR-76] · [SDD_RM §5.5]<!--r806728040674--> · 2026-09-01).

    🔴 «존재» 만 잰다 — `.gitattributes` 의 옳은 범위는 저장소마다 다르다.
       이 저장소는 전체이고 `md_to_video` 는 `documents/**` 뿐이다.
       내용을 판정하면 [SR-28] 을 넘는다.
    🔴 «자리마다 실패 양상이 다르다» — 그래서 메시지를 하나로 묶지 않고 자리마다 적는다.
       `.gitattributes` 는 «예방이 아니라 지금 결함» 이다 — 메시지에 실측(2026-09-01)을 함께 적는다.
    🔴 `.doccheck.json` 의 «파일» 은 안 본다 — 선택 사항이라 없어도 오류가 아니고,
       `check_src_coverage`([SR-75]) 가 그 자리를 갖는다.
    🔴 그러나 «열쇠» `doc_system_version` 은 «본다» (v8.189 · [SR-91]).
       임계값은 안 두면 기본값이 맞지만 «어디까지 따라왔나» 는 대신할 값이 없다 —
       없으면 «모름» 이지 «최신» 이 아니다.
    """
    if docs != "documents":
        return []                       # 축마다 재면 같은 지적이 세 번 뜬다
    # 🔴 표면 검토 대상의 폴더다 — `MRS` 를 더했다 (체계 v8.264 · 2026-10-28 · `SDD §5` 게이트와 짝).
    chain = any((root / docs / d).is_dir() for d in ("MRS", "OCD", "SyRS", "SDD"))
    out: list[Finding] = []
    for rel, why, chain_only, device in REQUIRED_CONFIGS:
        if chain_only and not chain:
            continue                    # 표면 검토 대상이 없으면 표면 검토가 설 자리도 없다
        if (root / rel).exists():
            continue
        # 🔴 장치 설정은 품은 저장소에서 물려받은 것도 «있음» 이다 ([DD-RM-77]<!--r170893669089--> · 2026-11-14) —
        #    hook · 표면 검사기와 같은 함수로 찾는다. 안 그러면 사본을 지운 module 루트에서 늘 운다.
        if device and device_config.find(root, rel) is not None:
            continue
        # 🔴 기준선은 «읽고 고친 뒤 굳힌다» 를 붙인다 — 옮기는 중 project 에서 «지금 굳혀라» 로 읽히면
        #    고칠 경고가 기준에 묻힌다(거짓 신선 · [SDD_RM §5.5]<!--r806728040674-->).
        if rel == WARNING_BASELINE:
            out.append(finding("D35.missing_baseline", rel, 0,
                               DL.t("D35.missing_baseline_fix"), why=DL.t(why)))
            continue
        out.append(finding("D35.missing_device" if device else "D35.missing", rel, 0,
                           DL.t("D35.missing_fix"), why=DL.t(why)))
    if not str(_config_data(root).get(EDITION_KEY, "")).strip():
        out.append(finding("D35.no_edition_key", CONFIG_NAME, 0, DL.t("D35.no_edition_key_fix"),
                           EDITION_KEY=EDITION_KEY))
    return out


# ── D66 module 루트와 품은 저장소의 장치 설정이 다르다 ([DD-RM-77]<!--r170893669089--> · SR-204 · 2026-11-14) ──
def check_device_config_split(root: Path, docs: str = "documents") -> list[Finding]:
    """D66 흡수한 module 루트와 품은 저장소에 장치 설정이 «둘 다» 있고 값이 다르다.

    🔴 알리기만 한다 — 어느 쪽이 맞는지는 사람이 안다([SR-28]). 기계가 하나를 고르면 맞는 쪽을 지울 수 있다.
    🔴 값은 JSON 으로 견준다 — 공백 · 열쇠 차례만 다른 것은 같다.
    🔴 장치 설정이라 경고 기준선의 «늘었나» 에 세지 않는다(`count_warnings`) — 새 clone 이면 늘 다르게 생긴다.
    """
    if docs != "documents":
        return []                       # 축마다 재면 같은 지적이 세 번 뜬다(D35 와 같다)
    out: list[Finding] = []
    for rel in sorted(DEVICE_CONFIGS):
        pair = device_config.both(root, rel)
        if pair is None:
            continue                    # 한쪽만 있다 · 둘 다 없다 · 그 루트가 git 최상위다
        own, up = pair
        try:
            same = (json.loads(own.read_text(encoding="utf-8"))
                    == json.loads(up.read_text(encoding="utf-8")))
        except (OSError, ValueError):
            same = own.read_bytes() == up.read_bytes()   # 못 읽는 JSON 은 바이트로 견준다
        if not same:
            out.append(finding("D66.config_differs_from_host", rel, 0,
                               DL.t("D66.config_differs_from_host_fix"),
                               v1=up.as_posix()))
    return out


# ── D65 세션이 저절로 읽는 파일 ([DD-RM-76]<!--r718028165068--> · SR-203 · 2026-11-13) ──────────
#   🔴 인정하는 이름은 `CLAUDE.md` 하나다 — `AGENTS.md` 는 git 밖이라 clone 마다 다르다.
ROOT_INSTRUCTION = "CLAUDE.md"


def check_root_instruction(root: Path, docs: str = "documents") -> list[Finding]:
    """D65 저장소 루트의 자동 로드 파일이 없거나 그 안의 길이 끊겼나 ([DD-RM-76]<!--r718028165068-->).

    🔴 무엇을 적었나는 재지 않는다([SR-28]) — 있나 · 링크와 열쇠가 풀리나만 본다.
    🔴 링크는 `check_links`(E3)와 같은 풀이 · 열쇠는 닻 사전과 밖 이름 캐시로 푼다 —
       그 파일만 다른 잣대로 재면 같은 링크가 자리에 따라 다르게 판정된다.
    """
    if docs != "documents":
        return []                       # 축마다 재면 같은 지적이 세 번 뜬다(D35 와 같다)
    if not (root / CONFIG_NAME).is_file():
        return []                       # 체계를 채택하지 않은 저장소 — 이 검사 밖이다(SR-203)
    path = root / ROOT_INSTRUCTION
    if not path.is_file():
        return [finding("D65.no_session_file", ROOT_INSTRUCTION, 0, DL.t("D65.no_session_file_why"))]
    doc = load(path, root)
    docs_dir = root / docs              # 비밀 참조는 그 루트의 `documents/` 를 기준으로 경로로 알아본다(DD-RM-76)
    rs = str(resolved(root))
    known: frozenset | None = None
    looked = False
    out: list[Finding] = []
    for i, line in enumerate(doc.lines, 1):
        if doc.in_fence[i - 1]:
            continue
        bare = re.sub(r"`[^`]*`", "", line)
        held: set[int] = set()          # 링크 쪽이 해소 흐름에 넣은 열쇠의 자리 — 열쇠 쪽은 다시 재지 않는다
        secret: dict[int, Path] = {}    # 비밀 참조 링크의 열쇠 자리 → 대상
        for m in LINK_KEYED.finditer(bare):
            t = m.group(1).partition("#")[0].strip()
            if not t or re.match(r"^(https?|mailto|file):", t):
                continue                # 같은 파일 안 · 바깥 주소 — 이 검사 밖이다
            key = m.group(2)
            if key and (sd := _secret_dest(doc, t, root, docs_dir)):
                secret[m.start(2)] = sd
            # 🔴 `E3` 와 같은 갈래다 — 루트 밖이라 열리지 않는 링크의 알림 · 보류도 같다(DD-RM-76 · [SR-275]<!--r797912766133-->)
            kind, src = judge_link(doc, t, key, root, docs_dir)
            if key and kind in (LINK_OUTSIDE, LINK_PENDING, LINK_BROKEN_OUT):
                held.add(m.start(2))    # 경로가 루트 밖이고 파일이 없어 열쇠를 이미 봤다
            if kind == LINK_OUTSIDE:
                out.append(finding(NOTICE_D65, doc.rel, i, t=t, src=src))
            elif kind == LINK_PENDING:
                out.append(finding(PENDING_D65, doc.rel, i, t=t))
            elif kind != LINK_OK:
                out.append(finding("D65.target_missing", doc.rel, i, DL.t("D65.target_missing_why"), t=t))
        # 🔴 열쇠는 문서 쪽 참조와 같은 층으로 푼다 — 닻 자리 · 형제 루트 · 규격 사전 · 밖 캐시(DD-RM-76 · [SDD_tag_tool §11.5]<!--r877519856652-->)
        for m in re.finditer(r"<!--r(\d{12,})-->", bare):
            num = m.group(1)
            if m.start(1) in held:
                continue
            if m.start(1) in secret:    # 사전을 쓰지 않고 그 파일 하나에서 닻을 찾는다 — 대상이 없으면 침묵(DD-RM-62)
                if _secret_ref_anchor(doc.rel, i, num, secret[m.start(1)]):
                    out.append(finding("D65.private_anchor_missing", doc.rel, i,
                                       DL.t("D65.private_anchor_missing_why"), v1=num))
                continue
            if not looked:
                known, looked = _resolvable_numbers(rs), True
            if known is None or num in known:
                continue                # 닻 자리가 없으면 판정하지 않는다(`R3` 와 같다)
            if _has_external_cache(Path(rs)):
                out.append(finding("D65.section_key_unresolved", doc.rel, i,
                                   DL.t("D65.section_key_unresolved_why"), v1=num))
            else:
                out.append(finding(PENDING_D65, doc.rel, i, t=f"r{num}"))
    return out


# ── D46 규격버전이 «밀렸나» (SR-99 · [SDD_RM §5.8]<!--r416328829223--> · DD-RM-31 · 2026-09-08) ────────
#   🔴 설정을 두지 않는다 — 이 검사기가 규격 저장소 «안» 에 살고 `scripts/` 는
#      배포되지 않으므로, 그 저장소가 없으면 이 검사 자체가 없다(SR-84 와 같은 방식).
SPEC_LOG_REL = "documents/documentation_system/Changelog"
SPEC_VER = re.compile(r"_v(\d+)\.(\d+)_")
EDITION_SHAPE = re.compile(r"v(\d+)\.(\d+)$")


def edition_num(text) -> tuple[int, int] | None:
    """판을 숫자 둘로 읽는다 — 꼴이 어긋나면 None(«모름»).

    🔴 글자로 견주면 `v8.100` 이 `v8.99` 보다 낮아진다([SDD_RM §5.9]<!--r731524318750-->).
    """
    m = EDITION_SHAPE.match(str(text or "").strip())
    return (int(m.group(1)), int(m.group(2))) if m else None


def spec_versions() -> list:
    """규격이 가진 판을 «차례대로» 낸다 — 변경로그 파일 이름이 재료다."""
    d = Path(__file__).resolve().parent.parent / SPEC_LOG_REL
    if not d.is_dir():
        return []
    out = set()
    for f in d.glob("*.md"):
        m = SPEC_VER.search(f.name)
        if m:
            out.add((int(m.group(1)), int(m.group(2))))
    return sorted(out)


def check_edition_drift(root: Path, docs: str = "documents") -> list[Finding]:
    """D46 규격버전이 «밀렸나» (SR-99 · [SDD_RM §5.8]<!--r416328829223--> · DD-RM-31).

    🔴 «열쇠가 없으면 침묵한다» — 그 자리는 `D35` 가 짚는다(SR-91).
       두 번 울면 신호가 갉힌다.
    🔴 «알리기만 한다» — 올리는 것은 SR-93·SR-94 의 몫이라 경고 등급이다.
       밀린 것은 결함이 아니라 «상태» 이고, 오류로 올리면 그 저장소가 그 자리에서 선다.
    🔴 규격의 판을 못 읽으면 «조용히 통과시키지 않는다» — 견줄 대상이 없다는 것은
       «최신이다» 가 아니라 «모른다» 다.
    """
    if docs != "documents":
        return []                       # 축마다 재면 같은 지적이 세 번 뜬다
    cur = str(_config_data(root).get(EDITION_KEY, "")).strip()
    if not cur:
        return []                       # `D35` 의 자리다 — 겹쳐 울지 않는다
    have = edition_num(cur)
    if have is None:
        return [finding("D46.bad_format", CONFIG_NAME, 0, DL.t("D46.bad_format_fix"), cur=cur)]
    vs = spec_versions()
    if not vs:
        return [finding("D46.spec_unreadable", CONFIG_NAME, 0, DL.t("D46.spec_unreadable_fix"))]
    rest = [v for v in vs if v > have]
    if not rest:
        return []
    top = vs[-1]
    return [finding("D46.behind", CONFIG_NAME, 0, DL.t("D46.behind_fix"),
                    cur=cur,
                    v1=top[0],
                    v2=top[1],
                    n_rest=len(rest))]


def _git_visible(root: Path) -> set | None:
    """git 이 보는 파일 — 추적 중이거나, 새로 생겼지만 무시 규칙에 걸리지 않은 것([SDD_RM §5.4]<!--r159520905471-->).

    🔴 `.gitignore` 는 저장소가 «우리 소스가 아니다» 라고 밝힌 선언이다 — 그것을 따른다 (2026-10-28 · Q-321).
       이름 목록(`SRC_SKIP`)은 빌드 도구마다 새 이름이 나와 `dist/` 산출물을 소스로 셌다.
    🔴 선례는 신선도 검사의 폴더 근거(`check_doc_staleness._dir_files` · 체계 v8.263)다 — 같은 조회다.
    🔴 경로는 `root` 기준이다 — git 은 «실행한 폴더 아래» 만, 그 폴더 기준으로 낸다(subtree 루트도 그대로 된다).
    🔴 git 이 없거나 저장소 밖이면 `None` — 부르는 쪽이 이름 목록으로 물러선다.
    """
    try:
        r = subprocess.run(["git", "-c", "core.quotepath=false", "ls-files", "-co", "--exclude-standard", "-z"],
                           cwd=str(root), capture_output=True)
    except OSError:
        return None
    if r.returncode != 0:
        return None
    return {x for x in r.stdout.decode("utf-8").split("\0") if x}


def check_src_coverage(root: Path, docs: str = "documents") -> list[Finding]:
    """R6 소스가 «목록 밖» 에 있다 ([SR-75] · [SDD_RM §5.4]<!--r159520905471-->).

    🔴 2026-09-10 까지 `R4` 로 냈다 — 갈라 낸 근거는 `check_lang_coverage` 와 같다.

    🔴 `check_lang_coverage` 가 이 갈래를 못 본다 — 그쪽은 목록 «안» 만 순회하므로
       목록에 없는 폴더는 **순회조차 되지 않는다.**
    🔴 나타나는 방향이 반대다 — 저쪽은 «침묵»(0건)이고 이쪽은 «거짓 경보» 다.
       소스를 못 찾으면 `R4` 가 「심볼이 없다」로 판정해 무더기로 운다
       (2026-09-01 실측: `md_to_video` 154건 중 87%가 오탐).
    🔴 문턱을 두는 근거도 실측이다 — 이 저장소의 목록 밖은 **3개**(주변부)이고
       `md_to_video` 28 · `supabase2` 23 · `triangle_game` 280 이다.
    """
    if docs != "documents":
        return []                       # 축마다 재면 같은 지적이 세 번 뜬다
    known = set(src_dirs(root))
    visible = _git_visible(root)           # 🔴 git 이 무시하는 파일은 세지 않는다 (2026-10-28 · Q-321) — git 밖이면 None
    # 🔴 이름 목록(`SRC_SKIP`)은 git 밖일 때만 쓴다 (2026-11-19 · Q-501 · [SDD_RM §5.4]<!--r159520905471-->) —
    #    git 이 보면 `.gitignore` 가 판정한다. 시험 폴더(2026-09-15 · Q-262)와 문서 폴더는 git 과 무관하게 건너뛴다 —
    #    문서 폴더의 추적되는 측정 스크립트를 세면 이 저장소가 7 → 24 로 문턱을 넘었다(2026-11-19 실측).
    skip = (SRC_SKIP if visible is None else (docs,)) + testing_dirs(root)
    seen: dict = {}
    for f in root.rglob("*"):
        if not f.is_file() or f.suffix not in LANG_EXTS:
            continue
        rel = f.relative_to(root).parts
        if not rel or rel[0] in known or rel[0].startswith("."):
            continue
        if any(x in rel for x in skip):
            continue
        if visible is not None and "/".join(rel) not in visible:
            continue
        seen[rel[0]] = seen.get(rel[0], 0) + 1
    total = sum(seen.values())
    if total < OUT_OF_LIST_MIN:
        return []
    top = " · ".join(f"{k}/({v})" for k, v in
                     sorted(seen.items(), key=lambda kv: -kv[1])[:3])
    return [finding("R6.outside_scope", '.doccheck.json', 0, DL.t("R6.add_src_dirs"), total=total, top=top)]


def check_source_refs(root: Path, docs: str = "documents") -> list[Finding]:
    """R3 소스의 절 참조가 «죽은 절» 을 가리키거나, 숨은번호가 붙었는데 «보이는 번호» 가 낡았다 ([체계 §5.3.1]<!--r813540782699--> · SyRS SR-60).

    소스 주석·docstring 은 그 코드가 «어느 규격을 따르는지» 밝히는 자리다.
    곁에 사전이 없어 사람이 열쇠로 조회할 수 없으므로, 절이 이사하면
    **읽는 쪽에 확인할 방법이 없다.** 그래서 기계가 대신 짚는다.

    🔴 «기계는 표기를 바꾸지 않는다» — 마커로 갈음하면 절 번호가 사라져 소스가 읽히지 않는다.
       실측(2026-08-22): `check_docs.py` 하나에 서로 다른 절이 48개라 정의 줄이 그만큼 필요하고,
       57개 고유 절 가운데 14개는 닻이 없어 마커를 붙일 수조차 없다.
       **낡는 것을 막는 대신 «낡으면 알린다» 로 간다.**
    🔴 2026-09-14 부터 문서 쪽과 «같은 판독기» 의 소스 입구로 읽는다([DD-RM-52]<!--r118656983546-->).
       종전에는 표지 «바로 뒤» 번호만 읽어 이어진 번호 · 파일 이름 꼴의 죽은 참조 9건을 놓쳤고,
       번호까지 백틱 안인 예시에는 틀리게 울었다.
    🔴 자리를 가리지 않는다 — 죽은 번호는 출력 문자열 안에서도 틀린 글이다.
    🔴 «보이는 번호» 는 소스에만 있는 갈래다 — 문서는 `--sync-refs` 가 따라 고치지만 소스는 아무도 안 고친다.
    🔴 시험 폴더는 주석 · 문서 문자열만 본다 — 시험 자료 문자열은 고치면 그 시험이 깨진다(SR-60 · 2026-09-15 · Q-262).
    🔴 판정할 수 없으면 침묵한다 — `R2` 와 같은 선이다.
    """
    if docs != "documents":
        return []                            # 축마다 재면 같은 위반이 세 번 뜬다
    out: list[Finding] = []
    # 🔴 언어는 `SOURCE_LANGS` 가 갖는다 (2026-08-28 · SR-19) — 종전에는 `.py` 만
    #    훑어 `install/` 의 `.ps1` 세 파일을 한 번도 안 봤다.
    src = source_files(root)
    for f in src:
        out += source_file_refs(root, f, docs)
    # 🔴 시험 폴더는 «주석 · 문서 문자열» 만 읽는다 (2026-09-15 · Q-262 · [SDD_RM §20.4.1]<!--r408728618760--> · SR-60).
    #    종전에는 폴더를 통째로 뺐다 — 요구가 빼는 것은 시험 «자산» 이고 주석은 자산이 아니다.
    #    소스 폴더 목록에 이미 든 파일은 소스로 한 번만 읽는다.
    seen = {resolved(x) for x in src}
    for f in source_files(root, testing_dirs(root)):
        if resolved(f) not in seen:
            out += source_file_refs(root, f, docs, notes_only=True)
    return out


def source_file_refs(root: Path, f: Path, docs: str = "documents",
                     only: set | None = None, notes_only: bool = False) -> list[Finding]:
    """`R3` 를 소스 «한 파일» 에 — 저장소 검사와 쓰는 순간 되먹임이 함께 쓴다.

    🔴 대상인지(소스 · 시험 폴더 안 · 아는 언어)는 부르는 쪽이 가린다.
    `only` 를 주면 그 줄만 본다 — 큰 소스를 고칠 때마다 전부 읽으면 편집이 2초씩 붙잡힌다(2026-09-14 실측).
    `notes_only` 면 주석 · 문서 문자열 구간 안만 본다 — 시험 파일이다. 판별기가 없거나 실패하면 조용하다
    ([SDD_RM §20.4.1]<!--r408728618760-->) — 시험 폴더에서는 문자열이 곧 시험 자료라 가르지 못하면 오탐이 된다.
    """
    rs = str(root)
    out: list[Finding] = []
    text = f.read_text(encoding="utf-8", errors="replace")
    # 🔴 `§` 가 없어도 숨은번호가 있으면 읽는다 (2026-09-15 · Q-261) — 설계 이름만 가리킨 줄에는 `§` 가 없다.
    if "§" not in text and "<!--r" not in text:
        return out
    notes = None
    if notes_only:
        split = NOTES_BY_EXT.get(f.suffix)
        notes = split(text) if split else None
        if notes is None:
            return out

    def in_notes(line_no: int, col: int) -> bool:
        return notes is None or any(a <= col < b for a, b in notes.get(line_no, ()))

    rel = str(f.relative_to(root)).replace(chr(92), "/")
    lines = text.split(chr(10))          # `D52` 의 주석 가르기와 같은 줄 번호
    dead: dict = {}
    for r in source_section_refs(f, root, lines, docs, only):
        if r.files is not None and _ref_live(r.files, r.num) is False and in_notes(r.line, r.col):
            dead.setdefault(r.line, []).append(r.shown)
    stale: dict = {}
    for i, line in enumerate(lines, 1):
        if "<!--r" not in line or (only is not None and i not in only):
            continue
        codes = [(m.start(), m.end()) for m in INLINE_SPAN.finditer(line)]
        for shown, num, key, at in _keyed_numbers(line):
            if any(a <= at < b for a, b in codes) or not in_notes(i, at):
                continue                 # 백틱 안은 예시다 · 시험 파일은 주석 밖이 시험 자료다
            cur = _anchor_heads(rs).get(key)
            if cur and len(cur) == 1 and cur[0] != num:
                stale.setdefault(i, []).append(DL.t("check_docs.stale_to_now", shown=shown, now=cur[0]))
    # 🔴 숨은번호가 «어디서도» 안 풀린다 (2026-09-15 · Q-261 · [SDD_RM §20.3.1]<!--r244029596230--> · SR-60).
    #    위 갈래는 닻을 «찾은» 번호만 견준다 — 못 찾으면 잘못 친 번호도 조용히 남았다.
    #    겹치지 않는다: 없는 절은 평문 참조만, 낡은 번호는 닻을 찾은 번호만 본다.
    lost: dict = {}
    known = _resolvable_numbers(rs) if "<!--r" in text else None
    for i, line in enumerate(lines if known is not None else [], 1):
        if "<!--r" not in line or (only is not None and i not in only):
            continue
        sp = directive_spans(line, "no_check")
        if sp is None:
            continue                     # 사람이 «가리킴이 아니다» 로 판정한 줄
        line = mask_spans(line, sp)
        codes = [(m.start(), m.end()) for m in INLINE_SPAN.finditer(line)]
        for m in _KEY_ANY.finditer(line):
            if (m.group(1) not in known and not any(a <= m.start() < b for a, b in codes)
                    and in_notes(i, m.start())):
                lost.setdefault(i, []).append(f"r{m.group(1)}")
    for i, shown in sorted(dead.items()):
        out.append(finding("R3.missing_section", rel, i, lines[i - 1].strip()[:60],
                           v1=' · '.join(list(dict.fromkeys(shown))[:4])))
    for i, shown in sorted(stale.items()):
        out.append(finding("R3.stale_visible_number", rel, i, DL.t("R3.fix_visible_number"),
                           v1=' · '.join(shown[:4])))
    # 🔴 밖 캐시 «파일» 이 없으면 보류다 — `D37` 과 같은 층이라 같다(2026-12-01 · Q-373 · [SDD_tag_tool §11.5]<!--r877519856652-->)
    cache_ok = _has_external_cache(Path(rs))
    for i, nums in sorted(lost.items()):
        shown = ' · '.join((f'`{n}`' for n in list(dict.fromkeys(nums))[:4]))
        out.append(finding("R3.unresolved_hidden_number", rel, i, DL.t("R3.resolve_options"), v1=shown) if cache_ok
                   else finding("R3.pending_no_cache", rel, i, v1=shown))
    return out


_KEY_ANY = re.compile(r"<!--r(\d{12,})-->")
_KEYED_ALIAS =re.compile(r"\[([^\[\]\n]*)\](?:\([^)\n]*\))?<!--r(\d{12,})-->")
_BARE_KEYED = re.compile(r"§(\d+(?:\.\d+)*)`?<!--r(\d{12,})-->")
_ANCHOR_T = re.compile(r"<!--t(\d{12,})-->")


def _keyed_numbers(line: str):
    """숨은번호가 붙은 절 참조의 «보이는 번호» — `(보이는 글자, 번호, 숨은번호, 열)`. 번호 없는 별명은 건너뛴다."""
    for m in _KEYED_ALIAS.finditer(line):
        nums = ["".join(g) for g in PLAIN_SEC.findall(m.group(1))]   # 꼬리까지 한 토큰(Q-346)
        if nums:
            yield f"[{m.group(1)}]", nums[-1], m.group(2), m.start()
    for m in _BARE_KEYED.finditer(line):
        yield f"§{m.group(1)}", m.group(1), m.group(2), m.start()


@lru_cache(maxsize=None)
def _heading_anchors(path_str: str) -> tuple:
    """그 파일의 «번호 붙은 제목» 과 그 제목의 닻 — `((절 번호, 닻 번호), …)`."""
    p = Path(path_str)
    if not p.is_file():
        return ()
    lines = p.read_text(encoding="utf-8", errors="replace").splitlines()
    mask = fence_mask(lines)
    out = []
    for i, line in enumerate(lines):
        if mask[i]:
            continue
        m = HEADING_NUM.match(line)
        if m:
            out += [(m.group(1), n) for n in _ANCHOR_T.findall(line)]
    return tuple(out)


@lru_cache(maxsize=None)
def _anchor_heads(root_str: str) -> dict:
    """절 닻 번호 → 그 닻이 선 제목의 번호들. 번호 없는 제목의 닻은 없다 — 견줄 번호가 없다."""
    out: dict = {}
    for f in sorted({x for fs in _anchor_files(root_str).values() for x in fs}):
        for sec, n in _heading_anchors(f):
            out.setdefault(n, set()).add(sec)
    return {k: tuple(sorted(v)) for k, v in out.items()}


@lru_cache(maxsize=None)
def _frozen_file_key(path_str: str) -> str:
    """박제 문서면 그 «파일 닻» 번호, 아니면 빈 문자열 — `D52` 가 박제의 절에 권할 열쇠다.

    🔴 박제 판정은 수명주기 유도를 그대로 쓴다([체계 §5.2.2]<!--r724679467044-->) — 여기서 새로 짓지 않는다.
    """
    p = Path(path_str)
    try:
        doc = load(p, p.parent)
    except (OSError, UnicodeDecodeError, ValueError):
        return ""
    if doc.lifecycle != FROZEN:
        return ""
    m = re.fullmatch(r"t(\d{12,})", (doc.frontmatter.get("tag") or "").strip())
    return m.group(1) if m else ""


def check_source_section_keys(root: Path, docs: str = "documents") -> list[Finding]:
    """D52 소스 «주석 · 문서 문자열» 의 절 참조에 숨은번호가 없다 ([SR-118]<!--r253011835071--> · [DD-RM-52]<!--r118656983546-->).

    소스에는 자동 유지가 없어 절이 이사하면 어디로 갔는지 알 수 없다 — 숨은번호가 그 다리다.
    알림이 할 일을 가른다 — 닻이 있으면 붙일 숨은번호를 보여 주고, 닻이 없으면 `--mint` 로 보내고,
    어느 문서인지 모르면 제안하지 않는다.

    🔴 기계는 알리고 번호를 보여 줄 뿐 소스를 고치지 않는다 — 출력이 바뀌고 시험이 깨진다.
    🔴 주석 · 문서 문자열만 본다 — 출력 문자열에 넣으면 화면에 그대로 찍힌다.
    🔴 없는 절에는 조용하다 — `R3` 의 몫이다. 같은 자리가 두 번 울면 하나를 오탐으로 판정한다.
    🔴 가르지 못한 파일(구문 분해 실패 · 주석 칸이 빈 언어)에서는 조용하다 — 틀린 알림보다 낫다.
    """
    if docs != "documents":
        return []                            # 축마다 재면 같은 위반이 세 번 뜬다
    out: list[Finding] = []
    for f in source_files(root):
        out += source_file_keys(root, f, docs)
    return out


def source_file_keys(root: Path, f: Path, docs: str = "documents",
                     only: set | None = None) -> list[Finding]:
    """`D52` 를 소스 «한 파일» 에 — 저장소 검사와 쓰는 순간 되먹임이 함께 쓴다.

    🔴 대상인지(`src_dirs` 안 · `tests/` 밖 · 아는 언어)는 부르는 쪽이 가린다.
    `only` 를 주면 그 줄만 본다 — 주석 가르기는 문서 문자열 때문에 파일 전체로 한다.
    """
    out: list[Finding] = []
    split = NOTES_BY_EXT.get(f.suffix)
    if split is None:
        return out
    text = f.read_text(encoding="utf-8", errors="replace")
    if "§" not in text:
        return out
    notes = split(text)
    if notes is None:
        return out
    rel = str(f.relative_to(root)).replace(chr(92), "/")
    groups: dict = {}
    for r in source_section_refs(f, root, text.split(chr(10)), docs, only):
        if not any(a <= r.col < b for a, b in notes.get(r.line, ())):
            continue
        if r.files is None:
            if r.undecided:
                groups.setdefault((r.line, 3), []).append(r.shown)
            continue
        if _ref_live(r.files, r.num) is not True:
            continue
        if not _has_heading(r.files, r.num):
            continue                     # 그 번호의 제목이 없다 — 붙일 자리가 없다
        if any(_doc_type(x) in GENERATED_INDEX_TYPES for x in r.files):
            continue                     # 생성물의 닻은 다음 생성에 지워진다
        if _is_tail(r.num):              # 꼬리 붙은 번호 — 그 제목의 이름표 닻(Q-346 · [DD-RM-52]<!--r118656983546-->)
            key = next((k for x in r.files if (k := _tail_heads(x).get(r.num))), None)
        else:
            key = next((n for x in r.files for sec, n in _heading_anchors(x) if sec == r.num), None)
        if key:
            groups.setdefault((r.line, 1), []).append(f"{r.shown} → <!--r{key}-->")
            continue
        # 🔴 박제의 절에는 닻을 권하지 «않는다» — 규격이 새로 심지 말라 한다([SDD_RM §20.3]<!--r564340529944-->)
        frozen = next((k for x in r.files if (k := _frozen_file_key(x))), "")
        if frozen:
            groups.setdefault((r.line, 4), []).append(f"{r.shown} → [{r.shown}]<!--r{frozen}-->")
        else:
            groups.setdefault((r.line, 5 if _is_tail(r.num) else 2), []).append(r.shown)
    for (i, kind), shown in sorted(groups.items()):
        what = " · ".join(list(dict.fromkeys(shown))[:4])
        if kind == 1:
            out.append(finding("D52.source_ref_no_tag", rel, i, DL.t("D52.source_ref_no_tag_fix"), what=what))
        elif kind == 2:
            out.append(finding("D52.source_ref_section_no_anchor", rel, i,
                               DL.t("D52.source_ref_section_no_anchor_fix"),
                               what=what))
        elif kind == 5:
            out.append(finding("D52.source_ref_heading_no_anchor_suffixed", rel, i,
                               DL.t("D52.source_ref_heading_no_anchor_suffixed_fix"),
                               what=what))
        elif kind == 4:
            out.append(finding("D52.source_ref_frozen_doc", rel, i, DL.t("D52.source_ref_frozen_doc_fix"),
                               what=what))
        else:
            out.append(finding("D52.source_ref_unknown_doc", rel, i, DL.t("D52.source_ref_unknown_doc_fix"),
                               what=what))
    return out


# ── R4: 문서가 «없는 코드 심볼» 을 가리킨다 (SR-46 · [SDD_RM §2]<!--r711883871262-->) ──────────────
#   🔴 `R3` 의 «거울상» 이다 — 저쪽은 소스 → 문서 절, 이쪽은 문서 → 코드 심볼.
SYM_SPAN = re.compile(r"`([^`\n]{2,60})`")
SYM_SHAPES = (
    re.compile(r"^(_[A-Za-z]\w*)$"),                       # 선행 밑줄 `_is_home`
    re.compile(r"^([A-Z][A-Z0-9]*(?:_[A-Z0-9]+)+)$"),      # 전대문자 `ID_PATTERNS`
    re.compile(r"^([A-Za-z_]\w*)\(\)$"),                   # 호출 표기 `scan_ids()`
)


def _declared_symbols(root: Path) -> set:
    """소스가 «선언» 하는 이름 — 주석의 «언급» 은 세지 않는다.

    🔴 `grep` 으로 대신할 수 없다 — `SKILL_REF`·`TAG_NEST` 는 주석이
       *«지웠다»* 라고 말하는 자리에만 남아 있어, 언급을 세면 「있다」가 되고
       이 검사가 그 자리에서 침묵한다(2026-08-28 실측).

    🔴 `tests/` 를 «포함» 한다 — 문서가 시험 helper 를 정당하게 부른다
       (`hook_attachment_turn()` 은 `tests/helpers.py` 의 실물이다).
       `R3` 가 `tests/` 를 빼는 것과 축이 다르다 — 저쪽은 «표기를 고치면 시험이
       깨진다» 이고 이쪽은 «문서가 가리키는 실물이 거기 있다» 다.
    """
    out: set = set()
    # 🔴 시험 폴더는 설정의 목록을 읽는다 (2026-09-15 · Q-262) — 종전에는 `tests` 를 여기 적어 Dart 의 `test` 가 빠졌다
    # 🔴 소스 폴더에 소스가 없으면 시험 폴더만으로 판정을 열지 않는다 ([SDD_RM §20.4.1]<!--r408728618760-->) —
    #    시험 helper 만 거두면 제품 코드 이름이 전부 «없다» 로 뜬다(2026-09-15 `triangle_game` R4 0 → 330).
    src = source_files(root, src_dirs(root))
    if not src:
        return out
    seen = set(src)
    for f in src + [x for x in source_files(root, testing_dirs(root)) if x not in seen]:
        harvest = HARVEST_BY_EXT.get(f.suffix)
        if harvest is None:
            continue                    # 아는 언어가 아니다 — `check_lang_coverage` 가 잰다
        out |= harvest(f.read_text(encoding="utf-8", errors="replace"))
    return out


def _stdlib_names() -> frozenset:
    """표준 라이브러리·내장 이름 — 이 저장소가 선언하지 않는다.

    실측(2026-08-28): 이것을 안 빼면 `Path` 의 읽기·쓰기 메서드가 호출 표기
    지적의 **전건**을 차지한다.
    🔴 그 이름을 여기 «리터럴로» 적지 않는다 — `SR-18` 의 금지 검사가 문 적이 있다.
    """
    import builtins
    import json
    import os
    import pathlib
    import subprocess
    names = set(dir(builtins))
    for obj in (pathlib.Path, str, bytes, dict, list, set, re, json, os, subprocess):
        names |= {n for n in dir(obj) if not n.startswith("__")}
    return frozenset(names)


DOC_NUM_PREFIX = re.compile(r"^\d+_")


def _doc_names(files: list) -> frozenset:
    """문서 이름 — 문서 파일 이름과 거기서 번호 앞머리를 뗀 것(`070_SDD_UI.md` → `SDD_UI`).

    🔴 세 꼴의 전제(«파일 이름이 결코 갖지 않는 꼴»)가 여기서 깨진다 —
       번호를 뗀 문서 이름은 전대문자 · 밑줄 꼴이 된다.
       실측(2026-10-30 · Phase 265): triangle_game 사본의 남은 `R4` 83 중 18 이 문서 이름 하나였다.
    """
    out: set = set()
    for f in files:
        out.add(f.stem)
        out.add(DOC_NUM_PREFIX.sub("", f.stem))
    return frozenset(out)


def check_doc_symbols(root: Path, docs_dir: Path,
                      docs: str = "documents") -> list[Finding]:
    """R4 문서가 «없는 코드 심볼» 을 살아 있는 것처럼 가리킨다 (SR-46).

    🔴 «모양을 좁히는 것» 이 이 검사의 전부다. 백틱 스팬을 다 보면 문서·폴더
       이름(`check_all`·`Project_Task`·`md_to_video`)이 쏟아진다 —
       실측 512건이 **전건 오탐**이었고, 파일 이름이 «결코 갖지 않는» 세 꼴만
       남기면 15건이 된다.

    🔴 역사 서술은 «낱말» 이 아니라 «구역» 으로 뺀다 — *「지웠다」*·*「옛 ~」* 로
       거르면 변종을 놓친다(작업 원칙 WP-31 이 2026-08-19 에 그 실패를 박제했다).
       빼는 구역은 셋이다 — 변경이력 · 생성물 · 대기열.

    🔴 박제는 대상이 아니다 — 그때의 사실이다. 실측(2026-08-24): 죽은 심볼 언급
       8건 중 6건이 `phase`·`closed` 였다.

    🔴 문서 이름도 뺀다 — 번호 앞머리를 떼면 세 꼴이 된다(`_doc_names` · 2026-10-30).
    """
    declared = _declared_symbols(root)
    if not declared:
        return []                      # 읽을 소스가 없다 — 판정하지 않는다(R2 와 같은 선)
    std = _stdlib_names()
    files = iter_docs(docs_dir)
    names = _doc_names(files)                          # 문서 이름 — 코드 이름이 아니다
    out: list[Finding] = []
    for f in files:
        doc = load(f, root)
        if doc.frozen_lines:
            continue                                   # 박제·누적
        ty = (doc.frontmatter.get("type") or "").strip()
        if ty in GENERATED_INDEX_TYPES or "generated_by" in doc.frontmatter:
            continue                                   # 생성물
        if doc.name in TASK_FILES:
            continue                                   # 대기열 — 사건을 서술한다
        for i, line in enumerate(doc.lines, 1):
            if doc.in_fence[i - 1] or doc.in_changelog[i - 1]:
                continue
            for m in SYM_SPAN.finditer(line):
                for rx in SYM_SHAPES:
                    g = rx.match(m.group(1))
                    if not g:
                        continue
                    sym = g.group(1)
                    if sym in declared or sym in std or sym in names:
                        continue
                    out.append(finding("R4.missing_symbol", doc.rel, i, DL.t("R4.fix_or_unbacktick"),
                                       v1=m.group(1)))
    return out

def check_section_refs(doc: Doc, root: Path, docs: str = "documents") -> list[Finding]:
    """R2 가리키는 절이 그 문서에 없다 ([체계 §5.3.1]<!--r813540782699--> · [SDD_RM §19]<!--r960543003900--> · DD-RM-49).

    제외 — 박제 문서 · 변경이력 구역 · 코드 펜스 · 백틱 안 ·
           변경이력 «색인»(생성물이자 로그의 사본) · `Project_Task` 완료 구역.

    🔴 «대상을 못 찾으면 판정하지 않는다.» 체계 문서가 없는 저장소에서 전량 경고를 내면
       [체계 §5.6.3]<!--r384691331686--> (2) 가 막는 «해당 없는 것에 우는 경보» 가 되어 곧 무시된다.
    🔴 2026-09-13 부터 `검사 D22` 와 «같은 판독기» 를 쓴다 — 표지 뒤만이 아니라
       파일 링크·파일 이름 뒤 · 자기 문서의 종류 표지 뒤 · 표지 없는 자기 절도 읽는다.
       못 푼 이름 뒤는 판정하지 않는다.
    """
    if doc.frozen_lines or doc.name == "CHANGELOG.md":
        return []
    if (doc.frontmatter.get("type") or "").strip() in GENERATED_INDEX_TYPES:
        return []                         # 🔴 `D22` 와 같은 면제 (2026-09-14 · [SDD_RM §19.4]<!--r316012727914-->) — 사전의 별명 글자는 참조가 아니다
    done = _completed_zone(doc)
    bad: dict = {}
    for r in plain_section_refs(doc, root, docs):
        if done[r.line - 1] or r.files is None:
            continue
        if r.form == "종류":
            continue                      # 🔴 남의 설계를 가리킨 `SDD §N` 이 흔하다 — 없으면 판정 불가다
        if _ref_live(r.files, r.num) is False:
            bad.setdefault(r.line, []).append(r.shown)
    return [finding("R2.missing_section", doc.rel, i, doc.lines[i - 1].strip()[:60],
                    v1=' · '.join(list(dict.fromkeys(shown))[:4]))
            for i, shown in sorted(bad.items())]


# ── 실행 ───────────────────────────────────────────────────────

def run_one(root: Path, target: Path, th: Thresholds | None = None,
            is_new: bool = False) -> list[Finding]:
    """실행 입구 — 한 실행의 캐시를 켠다([SDD_RM §2.3]<!--r132571989905--> «한 실행 안의 캐시»). 본체는 `_run_one`."""
    with run_scope():
        return _run_one(root, target, th, is_new)


def _run_one(root: Path, target: Path, th: Thresholds | None = None,
             is_new: bool = False) -> list[Finding]:
    """파일 하나만 검사한다 — `PostToolUse` hook 이 방금 고친 문서를 즉시 보기 위한 것.

    🔴 저장소 단위 검사(W4 closed 누락 · D1 빈 폴더)는 **뺀다.**
       한 파일만 보고는 판정할 수 없고, 억지로 넣으면 파일을 고칠 때마다
       무관한 경고가 따라붙어 «경보 피로»가 된다.

    is_new — 방금 «만들어진» 문서인가. 참이면 박제·누적 면제를 끈다([SDD_RM §2.3]<!--r132571989905-->).
       판정은 부르는 쪽이 한다 — 이 함수는 git 을 모른다.
    """
    th = th or Thresholds()
    doc = load(target, root)
    doc.is_new = is_new
    out: list[Finding] = []
    out += check_fence(doc)
    out += check_tables(doc)
    out += check_unclosed_links(doc)
    out += check_links(doc, root)
    out += check_ambiguous(doc)
    out += check_frontmatter(doc)
    out += check_placement(doc)
    out += check_filename_type(doc)
    out += check_section_rollover(doc)
    out += check_completed_split(doc)
    out += check_type_status(doc)
    out += check_zones(doc, root)
    out += check_upstream(doc, root)
    # 🔴 `root` 를 넘긴다 — 이행 선언은 `Traceability.md` §4 라 파일 하나로는 못 본다
    out += check_chain(doc, root)
    out += check_header_rows(doc, root)
    out += check_forbidden_rows(doc)
    out += check_head_table_mark(doc)
    out += check_exclusion_row(doc, root)
    out += check_scenario_form(doc)
    out += check_req_form(doc)
    out += check_req_table_form(doc)
    out += check_alias_target(doc, root)
    out += check_readability(doc, th)
    out += check_skill_size(doc, th)        # D64 — 편집 순간과 일괄 검사가 같은 답 (DD-RM-75)
    out += check_skill_desc(doc, th)        # D73 — 같은 자리 · 같은 까닭 (DD-RM-104)
    out += check_doc_size(doc, th)          # D69 — 같은 자리 · 같은 까닭 (DD-RM-86)
    out += check_changelog_entry_date(doc)  # W17 — 같은 자리 · 같은 까닭 (DD-RM-96)
    out += check_feature_plan_phase_line(doc)  # W18 — 같은 자리 · 같은 까닭 (DD-RM-105)
    out += check_chain_id_scheme(doc, root)  # D70 — 편집 순간에 hook H2 가 되먹인다 (DD-RM-100)
    out += check_requirement_restatement(doc, root)  # D71 — 일괄 검사와 같은 답 (DD-RM-101)
    out += check_references(doc, root)
    out += check_section_refs(doc, root)
    # 🔴 `D22` 도 이 묶음에서 돈다 (2026-09-13 · [SDD_RM §19.7]<!--r247489389278--> · DD-RM-50) — hook 이 «새로 쓴 줄» 만 되먹인다.
    #    종전에는 저장소 전체 검사에서만 돌아 쓴 그 순간에 알 길이 없었다.
    out += check_body_section_keys(doc, root)
    out += check_trace_id_headings(doc, root)
    out += check_trace_id_body(doc, root)      # D72 — 일괄 검사와 같은 답 (DD-RM-102)
    out += check_circle_emphasis(doc)
    f = name_finding(root, target)          # W10 — 이름은 파일 하나로 판정된다
    if f:
        out.append(f)
    return out


def run(root: Path, docs: str, th: Thresholds | None = None,
        deploy_root: Path | None = None,
        axis_dirs: tuple[str, ...] = ()) -> list[Finding]:
    """실행 입구 — 한 실행의 캐시를 켠다([SDD_RM §2.3]<!--r132571989905--> «한 실행 안의 캐시»). 본체는 `_run`."""
    with run_scope():
        return _run(root, docs, th, deploy_root, axis_dirs)


def run_scattered(root: Path, docs: str, th: Thresholds | None = None,
                  deploy_root: Path | None = None,
                  axis_dirs: tuple[str, ...] = ()) -> list[Finding]:
    """명령줄 입구 전용 — 부모가 (A) 문서 고리를 도는 동안 자식 둘이 (B1) · (B2) 저장소 전체 검사의 두 조각을 돈다.

    🔴 결과는 `run` 과 같아야 한다 — 지적의 차례까지([SDD_RM §2.3]<!--r132571989905--> «한 실행을 프로세스 여럿으로 흩는다»).
       부모가 (A) → (B1) → (B2) 로 이어 붙이고, 기준선은 부르는 쪽이 합친 목록으로 «한 번» 잰다.
    🔴 모듈로 부르는 `run` · `run_one` 은 흩지 않는다 — 시험과 hook 이 수십 번 부른다.
    🔴 자식이 실패하면 부모가 «그 조각만» 돌린다 — 장치 문제를 검사 실패로 보이게 하지 않는다.
       조각의 검사 자체가 예외를 던지면 부모에서도 같은 예외가 나 그대로 드러난다.
    """
    _docs_dir_or_exit(root, docs)
    th = th or Thresholds()
    args = (str(root), docs, th, str(deploy_root) if deploy_root else None,
            tuple(axis_dirs), _RUN_ROOTS)
    pool = why = None
    futs: list = [None] * len(_REPO_PIECES)
    try:
        # 🔴 자식도 같은 표시 언어로 지적을 만든다 — 안 묶으면 자식이 «지금 폴더» 로 다시 골라 언어가 갈린다(DD-RM-88).
        pool = ProcessPoolExecutor(max_workers=len(_REPO_PIECES), initializer=bind_languages, initargs=(root,))
        futs = [pool.submit(_repo_piece, k, *args) for k in range(len(_REPO_PIECES))]
    except Exception as e:  # noqa: BLE001 — 띄우지 못한 까닭이 무엇이든 부모가 받는다
        why = e
    with run_scope():
        out = _run_docs(root, docs, th)
    try:
        for k, piece in enumerate(_REPO_PIECES):
            try:
                if futs[k] is None:
                    raise RuntimeError(why)
                out += futs[k].result()
            except Exception as e:  # noqa: BLE001
                print(DL.t("check_docs.scatter_failed", part=k + 1, kind=type(e).__name__, error=e),
                      file=sys.stderr)
                with run_scope():
                    out += piece(root, docs, th, deploy_root, axis_dirs)
    finally:
        if pool is not None:
            pool.shutdown()
    return out


def _repo_piece(k: int, root: str, docs: str, th: Thresholds, deploy_root: str | None,
                axis_dirs: tuple[str, ...], run_roots: tuple[str, ...]) -> list[Finding]:
    """자식 프로세스의 몫 — 조각 `k` 하나. 모듈 전역(이 실행의 루트 목록)을 물려받지 않으므로 받아서 세운다.

    🔴 파일을 쓰지 않는다 — 검사만 돌고 지적을 돌려준다.
    """
    if run_roots:
        set_run_roots(run_roots)
    with run_scope():
        return _REPO_PIECES[k](Path(root), docs, th,
                               Path(deploy_root) if deploy_root else None, axis_dirs)


def _docs_dir_or_exit(root: Path, docs: str) -> Path:
    docs_dir = root / docs
    if not docs_dir.is_dir():
        print(DL.t("check_docs.no_docs_dir", path=docs_dir), file=sys.stderr)
        sys.exit(2)
    return docs_dir


def _run(root: Path, docs: str, th: Thresholds | None = None,
         deploy_root: Path | None = None,
         axis_dirs: tuple[str, ...] = ()) -> list[Finding]:
    """한 덩이 = 문서 고리 «다음» 저장소 전체 검사 — 흩은 실행이 이 차례로 이어 붙인다([SDD_RM §2.3]<!--r132571989905-->)."""
    _docs_dir_or_exit(root, docs)
    th = th or Thresholds()
    return _run_docs(root, docs, th) + _run_repo(root, docs, th, deploy_root, axis_dirs)


def _run_docs(root: Path, docs: str, th: Thresholds) -> list[Finding]:
    """(A) 문서마다 도는 검사 고리 — 문서 하나씩 그 문서를 본다."""
    docs_dir = root / docs
    findings: list[Finding] = []
    anchors = _anchor_numbers(root)          # D17 — 마커의 번호가 닻에 있나
    map_targets = _code_map_targets(str(resolved(root)))   # D60 — 지도 절 닻(형제 루트까지)
    for path in iter_docs(docs_dir):
        if HANDOFF_DIR in path.parts and CLOSED_HANDOFF_DIR in path.parts:
            continue                        # 🔴 닫힌 재개 문서는 보지 않는다 — 아래 근거
        doc = load(path, root)
        findings += check_line_endings(path, doc.rel)
        findings += check_fence(doc)
        findings += check_tables(doc)
        findings += check_unclosed_links(doc)
        findings += check_links(doc, root)
        findings += check_ambiguous(doc)
        findings += check_frontmatter(doc)
        findings += check_placement(doc)
        findings += check_filename_type(doc)
        findings += check_section_rollover(doc)
        findings += check_completed_split(doc)
        findings += check_type_status(doc)
        findings += check_zones(doc, root)
        findings += check_upstream(doc, root)
        findings += check_source_progress(doc)
        findings += check_chain_existence(doc)
        findings += check_chain(doc, root, docs_dir.name)
        findings += check_header_rows(doc, root)
        findings += check_forbidden_rows(doc)
        findings += check_head_table_mark(doc)
        findings += check_exclusion_row(doc, root)
        findings += check_scenario_form(doc)
        findings += check_req_form(doc)
        findings += check_req_table_form(doc)
        findings += check_alias_target(doc, root)
        findings += check_readability(doc, th)
        findings += check_skill_size(doc, th)
        findings += check_skill_desc(doc, th)        # D73 (DD-RM-104)
        findings += check_doc_size(doc, th)          # D69 (DD-RM-86)
        findings += check_changelog_entry_date(doc)  # W17 (DD-RM-96)
        findings += check_feature_plan_phase_line(doc)  # W18 (DD-RM-105)
        findings += check_chain_id_scheme(doc, root)  # D70 (DD-RM-99)
        findings += check_requirement_restatement(doc, root)  # D71 (DD-RM-101)
        findings += check_references(doc, root)
        findings += check_section_refs(doc, root, docs)
        findings += check_record_row_keys(doc, root, docs)
        findings += check_body_section_keys(doc, root, docs)
        findings += check_trace_id_headings(doc, root, docs)
        findings += check_trace_id_body(doc, root)   # D72 (DD-RM-102)
        findings += check_asset_doc_paths(doc, root, docs)
        findings += check_circle_emphasis(doc)
        findings += check_markers(doc, anchors)
        findings += check_map_section_refs(doc, root, docs, map_targets)
    return findings


def _run_repo(root: Path, docs: str, th: Thresholds,
              deploy_root: Path | None = None,
              axis_dirs: tuple[str, ...] = ()) -> list[Finding]:
    """(B) 저장소 전체 검사 — 문서 여럿을 함께 봐야 판정된다. 앞 조각 «다음» 뒷 조각이다.

    🔴 조각은 «고정 목록» 둘이다([SDD_RM §2.3]<!--r132571989905--> «한 실행을 프로세스 여럿으로 흩는다») —
       흩은 실행이 조각마다 자식 하나를 띄우고 이 차례로 이어 붙인다. 경계는 잰 시간으로 사람이 옮긴다.
    """
    return (_run_repo_front(root, docs, th, deploy_root, axis_dirs)
            + _run_repo_back(root, docs, th, deploy_root, axis_dirs))


def _run_repo_front(root: Path, docs: str, th: Thresholds,
                    deploy_root: Path | None = None,
                    axis_dirs: tuple[str, ...] = ()) -> list[Finding]:
    """(B1) 저장소 전체 검사의 앞 조각 — Tag 검사(`check_tags`) 앞까지(2026-11-17 실측으로 가른 경계 · 계획서 `check_docs_q438_q346`)."""
    docs_dir = root / docs
    findings: list[Finding] = []
    map_targets = _code_map_targets(str(resolved(root)))   # D60 — (A) 와 같은 값(그쪽 실행 캐시는 따로다)
    findings += check_map_section_refs_src(root, docs, map_targets)
    findings += check_closed_issues(root, docs_dir)
    findings += check_chain_id_scheme_config(root)   # D70 모르는 값 — 저장소에 한 줄 (DD-RM-97)
    findings += check_entry_index(root, docs_dir)
    findings += check_empty_dirs(root, docs_dir)
    findings += check_ascii_names(root, docs_dir)
    findings += check_work_set(root, docs_dir)
    findings += check_project_task(root, docs_dir, th)
    findings += check_unregistered_units(root, docs_dir)
    findings += check_queue_issue(root, docs_dir)
    findings += check_design_ids(root, docs_dir)
    findings += check_design_ranges(root, docs_dir)
    findings += check_chain_consistency(root, docs_dir)
    findings += check_declaration_mismatch(root, docs_dir)
    findings += check_decl_section_numbers(root, docs)
    findings += check_decl_blank_products(root, docs)       # D67 — 이행 선언 «이행물» 빈칸([SDD_RM §10.12]<!--r888416594577-->)
    findings += check_heading_reqs(root, docs_dir)          # D68 — 설계 제목에만 있는 요구([SDD_RM §10.13]<!--r573520322140-->)
    findings += check_chain_gap(root, docs_dir)
    findings += check_ref_mark_gap(root, docs_dir)
    findings += check_dangling(root, docs_dir)
    findings += check_closed_queue_rows(root, docs_dir)
    findings += check_unit_design(root, docs_dir)
    findings += check_entrypoint_integrity(root, docs_dir)
    findings += check_entry_maps(root, docs_dir)          # D62 (DD-RM-73)
    findings += check_feature_tables(root, docs_dir)      # D63 (DD-RM-74)
    findings += check_version_entries(root, docs_dir)
    return findings


def _run_repo_back(root: Path, docs: str, th: Thresholds,
                   deploy_root: Path | None = None,
                   axis_dirs: tuple[str, ...] = ()) -> list[Finding]:
    """(B2) 저장소 전체 검사의 뒷 조각 — Tag 검사(`check_tags`)부터 끝까지."""
    docs_dir = root / docs
    findings: list[Finding] = []
    findings += check_tags(root, docs_dir, deploy_root, axis_dirs)
    findings += check_secret_policy(root, docs_dir)
    findings += check_multi_anchor(root, docs_dir)
    findings += check_source_refs(root, docs)
    findings += check_source_section_keys(root, docs)
    findings += check_lang_coverage(root, docs)
    findings += check_src_coverage(root, docs)
    findings += check_config_presence(root, docs)
    findings += check_root_instruction(root, docs)   # D65 (DD-RM-76)
    findings += check_device_config_split(root, docs)   # D66 (DD-RM-77)
    findings += check_edition_drift(root, docs)
    findings += check_doc_symbols(root, docs_dir, docs)
    findings += check_code_registry(root)
    findings += check_layer_codes(root)
    findings += check_step_registry(root)
    findings += check_hook_commands(root)
    findings += check_deploy_declarations(root)
    findings += check_head_slots(root, docs)
    findings += check_section_numbers(root, docs_dir)
    findings += check_spec_examples(root, docs)
    return findings


# 흩은 실행의 조각 — 차례가 곧 이어 붙이는 차례다([SDD_RM §2.3]<!--r132571989905-->). 조각을 함수마다 쪼개지 않는다.
_REPO_PIECES = (_run_repo_front, _run_repo_back)


# ── D49 «자기 예시» — 규격이 든 예시를 그 규격의 판정기에 먹인다 ────────────
#   🔴 **새 판정 로직을 두지 않는다.** 예시를 떼어 «이미 있는» 판정기에 넘긴다.
#      두 벌을 만들면 규칙이 바뀔 때 예시 쪽만 낡아, 막으려던 것을 그대로 낳는다.
#   🔴 계기는 실사고 셋이다 (2026-09-09~10 · `Analysis/doc_code_contract_drift.md`) —
#      규칙은 옳게 적혀 있는데 **그 규칙이 든 예시가 규칙을 어기고** 있었다.
#      본보기는 파급이 가장 크다 — 낡으면 사본 하나가 아니라 «앞으로 쓸 모든 문서» 가 틀린다.
#   🔴 변경 계약도 신선도도 이것을 못 잡았다 — 둘 다 «함께 고쳤나» 를 묻고
#      «무엇으로 고쳤나» 는 안 묻는다. **이 검사만 시간이 안 들어간다.**
SPEC_EXAMPLE_DOCS = ("documentation_system/templates.md",)
# 줄머리 낱말은 낱말표가 갖는다(DD-RM-91 · SR-231) — 어느 언어로 적었든 받는다
SPEC_VERIFY = re.compile(r"^\*\*" + SW.alt_any("line.requirement.verification") + r"\*\*:\s*(.+?)\s*$", re.M)
SPEC_REQUIRE = re.compile(r"^\*\*" + SW.alt_any("line.requirement.requirement") + r"\*\*:\s*(.+?)\s*$", re.M)


# 🔴 «예시 블록» 을 떼어 이미 있는 판정기에 먹인다 (체계 v8.207).
#    frontmatter 의 `type` 이 여는 계열만 잰다 — 발췌라 구역 검사는 먹이지 않는다
#    (예시에 변경이력이 없는 것이 결함인지는 «규격» 이 정하지 사각형이 정하지 않는다).
EXAMPLE_FENCE = re.compile(r"^(`{3,})\s*\w*\s*$")
EXAMPLE_JUDGES = {"syrs": ("check_req_form", "check_req_table_form")}


def _example_blocks_judged(text: str, rel: str) -> list[Finding]:
    """작성예시 블록을 그 계열의 판정기에 먹인다 — `검사 D49` 의 한 갈래."""
    lines = text.splitlines()
    out: list[Finding] = []
    i = 0
    while i < len(lines):
        m = EXAMPLE_FENCE.match(lines[i])
        if not m:
            i += 1
            continue
        fence, j = m.group(1), i + 1
        while j < len(lines) and lines[j].rstrip() != fence:
            j += 1
        body, start = lines[i + 1:j], i + 1
        i = j + 1
        fm = re.search(r"^type:\s*(\S+)", chr(10).join(body[:12]), re.M)
        if not fm or fm.group(1) not in EXAMPLE_JUDGES:
            continue
        doc = Doc(path=Path(rel), rel=rel, lines=body)
        doc.in_fence = fence_mask(body)
        doc.in_changelog = [False] * len(body)
        doc.frontmatter = {"type": fm.group(1)}
        for fname in EXAMPLE_JUDGES[fm.group(1)]:
            for g in globals()[fname](doc):
                out.append(finding("D49.example_hits_check", rel, start + g.line,
                                   DL.t("D49.example_hits_check_why", note=g.note),
                                   code=g.code,
                                   message=g.message))
    return out


def check_spec_examples(root: Path, docs: str = "documents") -> list[Finding]:
    """D49 규격이 든 «작성예시» 가 그 규격의 판정을 통과하나.

    🔴 판정기를 «빌려 온다» — `surface_candidates` 가 정본이다.
       없으면 조용히 건너뛴다 — 그 축이 없는 저장소가 있다(`SR-97` 과 같은 자).
    """
    try:
        sys.path.insert(0, str(Path(__file__).resolve().parent))
        from surface_candidates import MEANS_WORD, _y2_bad
    except ImportError:
        return []
    out: list[Finding] = []
    for rel in SPEC_EXAMPLE_DOCS:
        f = root / docs / rel
        if not f.is_file():
            continue
        text = f.read_text(encoding="utf-8")
        out += _example_blocks_judged(text, f"{docs}/{rel}")
        for pat, judge, why, fix in (
            (SPEC_VERIFY, _y2_bad, DL.t("D49.verify_unmeasurable"), DL.t("D49.verify_unmeasurable_fix")),
            (SPEC_REQUIRE, lambda v: bool(MEANS_WORD.search(v)),
             DL.t("D49.require_has_means"), DL.t("D49.require_has_means_fix")),
        ):
            for m in pat.finditer(text):
                if judge(m.group(1)):
                    n = text.count(chr(10), 0, m.start()) + 1
                    out.append(finding("D49.example_reason", f'{docs}/{rel}', n, fix,
                                       why=why,
                                       v1=m.group(1)[:40]))
    return out


CODE_ORDER = ["E1", "E2", "E3", "E4", "E5", "F1", "F2", "F3", "F4", "F5",
              "W1", "W2", "W3", "W4", "W5", "W6", "W7", "W8", "W9", "W10", "W11", "W12",
              "W13", "W14", "W15", "W16", "W17", "W18",
              "L1", "L2", "L3", "L4", "R1", "R2", "R3", "R4", "R5", "R6", "D1", "D2", "D3", "D4", "D5", "D6", "D8", "D9", "D10", "D11", "D12", "D13", "D14", "D15", "D16", "D17", "D18", "D19", "D20", "D21", "D22", "D23", "D24", "D25", "D26", "D27", "D28", "D29", "D31", "D32", "D33", "D34", "D35", "D36", "D37", "D38", "D39", "D40", "D41", "D42", "D43", "D44", "D46", "D47", "D48", "D49", "D50", "D51", "D52", "D53", "D54", "D55", "D56", "D57", "D58", "D59", "D60", "D61", "D62", "D63", "D64", "D65", "D66", "D67", "D68", "D69", "D70", "D71", "D72", "D73"]
CHECK_CODES = CODE_ORDER            # 시험·skill 이 쓰는 이름
class _CodeDesc(Mapping):
    """검사 코드 → 한 줄 설명 — 문장은 표시 언어 사전의 `<코드>.desc` 다([DD-RM-89]<!--r100471352443-->).

    🔴 목록(어느 코드에 설명이 있나)은 기준 언어 사전이 정한다 — 언어마다 갈리지 않는다.
    """

    def _names(self) -> list[str]:
        book = DL.catalog(DL.DEFAULT_LANGUAGE)
        return [c for c in CODE_ORDER if f"{c}.desc" in book]

    def __getitem__(self, code: str) -> str:
        if f"{code}.desc" not in DL.catalog(DL.DEFAULT_LANGUAGE):
            raise KeyError(code)
        return DL.t(f"{code}.desc")

    def __iter__(self):
        return iter(self._names())

    def __len__(self) -> int:
        return len(self._names())


CODE_DESC = _CodeDesc()


def report_metrics(root: Path, docs: str, th: Thresholds | None = None) -> None:
    """--metrics — 임계값 판정 없이 분포만 낸다. 임계값을 «분포 위에서» 정하기 위한 것이다."""
    th = th or Thresholds()
    rows = [metrics_of(load(p, root)) for p in iter_docs(root / docs)]
    live = [r for r in rows if not r["frozen"] and r["lines"] >= th.min_lines]
    print(DL.t("check_docs.metrics_head", root=root, docs=docs, count=len(rows),
               lines=th.min_lines, live=len(live)))
    print(DL.t("check_docs.metrics_thresholds", thresholds=th.describe()) + "\n")
    print(f"{DL.t('check_docs.metrics_col_file'):<46}{DL.t('check_docs.metrics_col_lines'):>6}"
          f"{DL.t('check_docs.metrics_col_bold'):>9}{DL.t('check_docs.metrics_col_overflow'):>9}"
          f"{DL.t('check_docs.metrics_col_cols'):>7}")
    print("-" * 78)
    for r in sorted(live, key=lambda x: -x["bold_per10"]):
        print(f"{r['file'][-45:]:<46}{r['lines']:>6}{r['bold_per10']:>9.1f}"
              f"{r['overflow_pct']:>9.1f}{r['max_cols']:>7}")
    if not live:
        return

    def pct(key: str, q: float) -> float:
        vals = sorted(r[key] for r in live)
        return vals[min(int(len(vals) * q), len(vals) - 1)]

    print("\n" + DL.t("check_docs.metrics_quantiles"))
    print(f"{DL.t('check_docs.metrics_col_metric'):<14}{DL.t('check_docs.metrics_col_median'):>9}"
          f"{'75%':>9}{'90%':>9}{DL.t('check_docs.metrics_col_max'):>9}")
    print("-" * 50)
    for key, label in (("bold_per10", DL.t("check_docs.metrics_row_bold")),
                       ("overflow_pct", DL.t("check_docs.metrics_row_overflow")),
                       ("max_cols", DL.t("check_docs.metrics_row_cols"))):
        print(f"{label:<14}{pct(key,0.5):>9.1f}{pct(key,0.75):>9.1f}"
              f"{pct(key,0.9):>9.1f}{pct(key,1.0):>9.1f}")


FIXTURE_PART = "fixtures"   # 시험 표본의 자리 — 그 아래 `documents` 는 루트가 아니다(`Q-396`)


def find_doc_roots(root: Path, docs: str) -> list[Path]:
    """`<docs>/` 를 가진 «부모» 경로를 유도한다. subtree 를 흡수하면 여럿이 된다([체계 §2.2]<!--r730113140384-->).

    🔴 **목록을 선언하지 않는다** — 흡수·제거할 때마다 갈라진다(작업 원칙 WP-21).
    🔴 **git 이 아는 파일만** 본다 — `node_modules`·`vendor`·`.venv` 안의 `documents` 를
       루트로 잡으면 오탐이 쏟아진다. git 밖이면 재귀 탐색으로 물러선다.
    🔴 **시험 표본은 루트가 아니다** — `fixtures` 마디 아래의 `documents` 는 거른다(두 갈래 다)
       ([다중루트]<!--r679125401804--> · `Q-396`). 잡히면 생성기가 표본에 번호를 심고 사전을 만든다(2026-11-11).
    """
    out: set[Path] = set()
    # 🔴 `-z` + quotepath=false — 한글·공백 경로를 git 이 "..." 로 인용해 내보내면
    #    그대로 파싱했을 때 «"backend» 같은 조각이 나온다(2026-08-01 실제로 났다).
    r = subprocess.run(["git", "-c", "core.quotepath=false", "ls-files", "-z"],
                       cwd=str(root), capture_output=True, text=True)
    if r.returncode == 0 and r.stdout.strip():
        for line in r.stdout.split("\0"):
            if not line:
                continue
            parts = line.split("/")
            if docs in parts:
                i = parts.index(docs)          # 중첩이면 «가장 얕은» 것을 루트로 본다
                if FIXTURE_PART in parts[:i]:
                    continue
                out.add(root.joinpath(*parts[:i]) if i else root)
    else:
        for d in root.rglob(docs):
            if d.is_dir() and ".git" not in d.parts \
                    and FIXTURE_PART not in d.relative_to(root).parts:
                out.add(d.parent)
    return sorted(out) or [root]


def subtree_prefixes(root: Path) -> dict[str, str]:
    """흡수한 하위 저장소의 prefix → remote URL. 「여기부터 남의 저장소다」를 알려 준다.

    🔴 `find_doc_roots` 와 묻는 것이 다르다 — 그쪽은 «범위», 이쪽은 «경계» 다.
       경계를 알아야 «검사는 하되 고치지는 않는다» 를 판단할 수 있다.
    """
    pref: dict[str, str] = {}
    r = subprocess.run(["git", "log", "--grep=git-subtree-dir", "--pretty=%B"],
                       cwd=str(root), capture_output=True, text=True)
    if r.returncode != 0:
        return pref
    for m in re.finditer(r"git-subtree-dir:\s*(\S+)", r.stdout):
        pref.setdefault(m.group(1).rstrip("/"), "")
    rr = subprocess.run(["git", "remote", "-v"], cwd=str(root), capture_output=True, text=True)
    if rr.returncode == 0:
        for line in rr.stdout.splitlines():
            name, _, rest = line.partition("\t")
            if name in pref and not pref[name] and rest:
                pref[name] = rest.split()[0]
    return pref


def report_roots(root: Path, docs: str, rows: list[tuple[Path, list[Finding]]],
                 subtrees: dict[str, str]) -> None:
    """루트별로 «나눠» 낸다. 🔴 합산하지 않는다 — 어느 저장소로 전달될지를 잃는다."""
    print(DL.t("check_docs.roots_head", root=root, count=len(rows)))
    for n, (base, fs) in enumerate(rows):
        rel = base.relative_to(root).as_posix() if base != root else ""
        label = (f"{rel}/" if rel else "") + f"{docs}/"
        ndocs = len(iter_docs(base / docs))
        errs = sum(1 for f in fs if f.is_error)
        head = rel.split("/")[0] if rel else ""
        mark = ""
        if head in subtrees:
            url = subtrees[head]
            name = url.rstrip("/").rsplit("/", 1)[-1].removesuffix(".git") if url else head
            mark = f"   (subtree → {name})"
        tee = "└" if n == len(rows) - 1 else "├"
        print(f"  {tee} {label:<26}" + DL.t("check_docs.roots_row", docs=f"{ndocs:>4}",
                                             errors=f"{errs:>3}", warnings=f"{len(fs) - errs:>4}") + mark)
    print()


# ── 경고 기준선 — 「늘었는가」를 잡는다 ([SDD_RM §5.2]<!--r571050023468-->) ───────────────────────────

BASELINE_NAME = ".doc_warnings.json"     # 🔴 «생성물» 이다. 사람이 쓰는 .doccheck.json 과 섞지 않는다
assert WARNING_BASELINE == f"documents/{BASELINE_NAME}"   # `검사 D35` 가 재는 자리와 같은 파일이다

# ── 기준선이 «계산하지 않는» 코드 — 저장소 «상태» 다 ([SDD_RM §5.2]<!--r557300615566--> · DD-RM-56) ──
#   🔴 가르는 자는 «「늘었나」를 물을 수 있는가» 다. `D46`(밀렸다)은 0 아니면 1 인 상태라
#      이행 중에는 켜져 있어야 정상이고 마치면 꺼져야 정상이다 — 「늘었나」로 재면 정상이 위반이 된다.
#   🔴 이행 절차가 시키는 것이 `--update-baseline` 이라 «그 1 이 반드시 굳는다».
#      그러면 [SR-99]<!--r716963547236--> 의 알림이 스스로 죽는다(2026-09-14 · 2026-09-17 실측 4/4).
STATE_CODES = frozenset({"D46"})

# ── 판 거름 — 아직 밟지 않은 판의 코드 ([SDD_RM §5.9]<!--r731524318750--> · DD-RM-65) ──
#   열쇠는 코드 · 있는 코드의 새 항목이면 «코드:경로». 값은 그 지적이 서는 판이다.
#   🔴 코드와 «같은 커밋» 에 적는다 — 코드가 바뀌는 순간 따르는 저장소에서 돈다.
#      판올림판정 첫 갈래(«검사가 새로 울 수 있다») 가 예이면 여기 적고 그 판을 올린다.
#   🔴 값은 변경로그에 있거나 바로 다음 판이다 — 오타가 거름을 끝없이 켜지 않게 시험이 잰다.
CODE_SINCE: dict[str, str] = {
    "D60": "v8.287",       # 박제 지도를 가리키는 살아 있는 참조 ([DD-RM-66]<!--r290967559566-->)
    "D61": "v8.290",       # 시험 항목 표의 요구가 머리글 verifies 에 없다 ([DD-RM-71]<!--r407229113227-->)
    "D62": "v8.294",       # 짝 폴더의 조각이 진입 파일의 지도에 없다 ([DD-RM-73]<!--r429803589467-->)
    "D63": "v8.294",       # 설계의 Feature 표에 그 Unit 의 Feature 가 빠졌다 ([DD-RM-74]<!--r607084416161-->)
    "D64": "v8.294",       # SKILL.md 가 한 번 읽기 상한을 넘었다 ([DD-RM-75]<!--r499009739818-->)
    "D65": "v8.296",       # 세션이 저절로 읽는 파일 ([DD-RM-76]<!--r718028165068-->)
    "D66": "v8.297",       # module 루트와 품은 저장소의 장치 설정이 다르다 ([DD-RM-77]<!--r170893669089-->)
    "D67": "v8.302",       # 이행 선언 «이행물» 빈칸 ([DD-RM-83]<!--r888416594577-->)
    "D68": "v8.302",       # 설계 제목에만 있는 요구 ([DD-RM-84]<!--r573520322140-->)
    "D69": "v8.305",       # 고쳐 나가는 문서가 나눌 만큼 커졌다 ([DD-RM-86]<!--r252669589737-->)
    "W4": "v8.353",        # 종료한 작업 폴더를 «자리» 로 거둔다 — 판정 대상이 바뀌어 새로 울 수 있다 ([DD-RM-106]<!--r830442507092-->)
    "W16": "v8.353",       # 이번 변경에서 연 작업이 진행 중에 없다 ([DD-RM-14]<!--r566646774720--> · SR-247) — v8.329 신설 · v8.353 진입점 없는 module 단위를 맨 위가 묻는다
    "W17": "v8.331",       # 변경이력 항목이 날짜로 시작하지 않는다 ([DD-RM-96]<!--r361789063150--> · SR-251)
    "W18": "v8.345",       # Feature 계획서 변경이력에 Phase 줄이 새로 쓰였다 ([DD-RM-105]<!--r930071486202--> · SR-266)
    "D70": "v8.333",       # 사슬 ID 분류 번호를 켠 project 의 번호 꼴 ([DD-RM-99]<!--r502980351306--> · SR-254)
    "D71": "v8.334",       # 설계 줄이 가리킨 요구의 문장을 거의 그대로 다시 적었다 ([DD-RM-101]<!--r237092263954--> · SR-258)
    "D35:documents/.doc_warnings.json": "v8.340",  # 경고 기준선이 빠졌다 ([DD-RM-26]<!--r806728040674--> · SR-264)
    "D72": "v8.338",       # 사슬 문서 본문의 추적 ID 에 참조 Tag 가 없다 ([DD-RM-102]<!--r498806328453--> · SR-259) — v8.336 신설 · v8.338 줄임꼴 뒤쪽 번호로 넓힘(값은 판 하나)
    "D73": "v8.342",       # skill 의 설명이 정한 길이를 넘었다 ([DD-RM-104]<!--r489399932377--> · SR-265)
}
HELD_MARK = "[판 거름]"                   # 옛 첫 줄의 머리 — 표지를 달기 전 출력을 읽는 쪽이 쓴다
# 🔴 거른 지적의 첫 줄은 `check_all.HELD_LINE` 이 다시 읽는다 — 문장이 아니라 언어와 무관한 표지로 찾는다
#    ([DD-RM-89]<!--r100471352443--> «다시 찾는 표지»). 값(건수 · 이 저장소 · 가장 이른 판)도 표지가 싣는다 —
#    언어마다 어순이 달라 문장에서 뽑으면 깨진다. 표지는 충분히 길게 둔다.
HELD_TAG = "[check_docs:held count={count} have={have} early={early}]"


def root_edition(root: Path) -> tuple[int, int] | None:
    """그 루트가 따라온 판 — 없거나 꼴이 어긋나면 None(«모름»). `검사 D46` 과 같은 읽기다."""
    return edition_num(_config_data(root).get(EDITION_KEY, ""))


def _is_spec_root(root: Path) -> bool:
    """규격 저장소인가 — `check_all.is_spec_repo` 와 같은 판정이다. 그쪽을 부르면 이 모듈이 그 모듈을 끌고 온다."""
    return (root / "documents" / "documentation_system").is_dir()


def split_held(root: Path, findings: list[Finding]) -> tuple[list[Finding], list[tuple[Finding, str]]]:
    """(세는 지적, 거른 지적과 그 판) — `root` 는 «그 지적이 든» 루트다.

    🔴 낮은 module 이 위 루트의 지적을 가릴 까닭이 없다 — 지적은 한 루트의 문서에서 난다.
    🔴 안 거르는 경우 — 규격 저장소(코드와 판 커밋 사이에 자기 열쇠가 한 판 낮다) ·
       판을 모르는 루트([SR-91]<!--r920698034488--> — 모르는 것을 접지 않는다).
    """
    if not CODE_SINCE or _is_spec_root(root):
        return findings, []
    have = root_edition(root)
    if have is None:
        return findings, []
    live: list[Finding] = []
    held: list[tuple[Finding, str]] = []
    for f in findings:
        since = CODE_SINCE.get(f"{f.code}:{f.path}") or CODE_SINCE.get(f.code)
        need = edition_num(since)
        if need and have < need:
            held.append((f, since))
        else:
            live.append(f)
    return live, held


def report_held(held: list[tuple[Finding, str]], root: Path) -> None:
    """거른 지적을 따로 낸다 — 코드마다 그 판을 함께 ([SR-189]<!--r928319159156-->).

    🔴 첫 줄의 표지(`HELD_TAG`)는 `check_all.HELD_LINE` 이 읽는다 — 바꾸면 함께 고친다.
    """
    if not held:
        return
    have = str(_config_data(root).get(EDITION_KEY, "")).strip()
    early = min((s for _, s in held), key=edition_num)
    print("\n  " + DL.t("check_docs.held_head", count=len(held), have=have, early=early)
          + "  " + HELD_TAG.format(count=len(held), have=have, early=early))
    groups: dict[tuple[str, str], list[Finding]] = {}
    for f, since in held:
        groups.setdefault((f.code, since), []).append(f)
    for (code, since), items in sorted(groups.items()):
        print(DL.t("check_docs.held_code", code=code, desc=CODE_DESC.get(code, code),
                   count=len(items), since=since))
        for f in items:
            loc = f"{f.path}:{f.line}" if f.line else f.path
            print(f"       {loc}")
            print(f"         {f.message}" + (f"   ← {f.note}" if f.note else ""))


def _json_rows(live: list[Finding], held: list[tuple[Finding, str]]) -> list[dict]:
    """기계용 — 돌린 결과 그대로다. 거른 지적에만 `held_since` 가 붙는다."""
    return ([f.__dict__ for f in live]
            + [{**f.__dict__, "held_since": since} for f, since in held])


def baseline_path(root: Path, docs: str) -> Path:
    return root / docs / BASELINE_NAME


def count_warnings(findings: list[Finding]) -> dict[str, int]:
    """경고 등급만 코드별로 계산한다 — 오류는 이미 exit 1 이라 기준선이 할 일이 없다.

    🔴 «상태» 코드도 뺀다 — 「늘었나」를 물을 수 있는 것만 계산한다(`STATE_CODES`).
    🔴 장치 설정의 «빠짐» 도 뺀다(`DEVICE_CONFIGS`) — 새 clone 이면 늘 빠져 있다. 알림은 그대로 낸다.
    🔴 장치 설정의 «두 벌» (`D66`)도 뺀다 — 같은 까닭이다([DD-RM-77]<!--r170893669089-->).
    🔴 경고 기준선의 «빠짐» 도 뺀다(`WARNING_BASELINE` · 2026-12-11) — 세면 기준선을 쓰는 순간
       그 지적이 한 건으로 굳고, 쓴 뒤에는 사라져 «줄었다» 를 찍는다. 알림은 그대로 낸다.
    """
    out: dict[str, int] = {}
    for f in findings:
        if f.code == "D35" and (f.path in DEVICE_CONFIGS or f.path == WARNING_BASELINE):
            continue
        if f.code == "D66":           # 장치 설정 두 벌 — 새 clone 이면 늘 다르게 생긴다(DD-RM-77)
            continue
        if not f.is_error and f.code not in STATE_CODES:
            out[f.code] = out.get(f.code, 0) + 1
    return out


def load_baseline(root: Path, docs: str) -> dict[str, int] | None:
    """없으면 None — «기준선이 없다» 와 «0건이다» 는 다르다.

    🔴 «읽을 때도» 상태 코드를 거른다 — 쓰는 쪽만 거르면 옛 기준선에 굳은 값이 남아
       지금이 0 인데 매 실행 「줄었다」를 찍는다. 그 값은 다음 갱신에 저절로 사라진다.
    """
    p = baseline_path(root, docs)
    if not p.is_file():
        return None
    try:
        data = json.loads(p.read_text(encoding="utf-8"))
        return {k: int(v) for k, v in (data.get("counts") or {}).items()
                if k not in STATE_CODES}
    except Exception:
        return None                                # 깨졌으면 없는 것으로 본다 — 막지 않는다


def _baseline_not_here(mode: str) -> None:
    """그 모드는 기준선을 재지 않는다 — 갱신 요청을 «말없이» 버리지 않는다.

    🔴 (2026-11-12 `W4` · 사람의 답 «3 (다)» · [SDD_RM §5.2]<!--r571050023468-->) — 종전에는 아무것도
       안 쓰고 아무 말도 안 해 굳혔다고 믿게 했다. 종료 코드는 그대로다.
       표준 오류로 낸다 — `--json` 의 출력이 JSON 으로 남아야 한다.
    """
    print(DL.t("check_docs.baseline_not_here", mode=mode), file=sys.stderr)


def report_delta(root: Path, docs: str, findings: list[Finding]) -> int:
    """기준선과 견준다. 늘었으면 1 ([SDD_RM §5.2]<!--r571050023468-->).

    🔴 여기서 기준선을 «쓰지 않는다» — 자동 갱신은 검증이 아니라 우회다([SDD_RM §4.2]<!--r317732756789--> 「거짓 신선」).
    """
    now, base = count_warnings(findings), load_baseline(root, docs)
    if base is None:
        # 🔴 깨진 것과 없는 것을 화면에서 가른다 (2026-11-12 `W4` · [SDD_RM §5.2]<!--r571050023468-->) —
        #    할 일이 다르다(다시 굳힌다 / 처음 굳힌다). 종료 코드는 같다 — 막지 않는다([SR-27]).
        if baseline_path(root, docs).is_file():
            print("\n" + DL.t("check_docs.baseline_broken", path=f"{docs}/{BASELINE_NAME}"))
        else:
            print("\n" + DL.t("check_docs.baseline_missing", path=f"{docs}/{BASELINE_NAME}"))
        return 0
    up = {c: (base.get(c, 0), n) for c, n in now.items() if n > base.get(c, 0)}
    down = {c: (b, now.get(c, 0)) for c, b in base.items() if now.get(c, 0) < b}
    if not up and not down:
        print("\n" + DL.t("check_docs.baseline_same"))
        return 0
    for code, (b, n) in sorted(up.items()):
        print(f"\n  🔴 [{code}] {CODE_DESC.get(code, code)} — {b} → {n} (+{n - b})")
        print(DL.t("check_docs.baseline_up"))
    for code, (b, n) in sorted(down.items()):
        print(f"\n  🟢 [{code}] {CODE_DESC.get(code, code)} — {b} → {n} (-{b - n})")
        print(DL.t("check_docs.baseline_down"))
    return 1 if up else 0


def write_baseline(root: Path, docs: str, findings: list[Finding], stamp: str) -> None:
    p = baseline_path(root, docs)
    payload = {
        "_comment": "경고 기준선 — 늘어난 것만 잡는다(SDD §5.2). 손으로 고치지 않는다.",
        "updated": stamp,
        "counts": dict(sorted(count_warnings(findings).items())),
    }
    p.write_bytes((json.dumps(payload, ensure_ascii=False, indent=2) + "\n").encode("utf-8"))
    print(DL.t("check_docs.baseline_written", count=sum(payload["counts"].values()),
               path=f"{p.parent.name}/{p.name}"))


def report(findings: list[Finding], root: Path, docs: str, held_n: int = 0) -> None:
    # 🔴 «검사한» 수를 적는다 — run() 이 거른 것을 세면 보고와 실제가 갈린다.
    total_docs = sum(
        1 for p in iter_docs(root / docs)
        if not (HANDOFF_DIR in p.parts and CLOSED_HANDOFF_DIR in p.parts)
    )
    by_code: dict[str, list[Finding]] = {}
    for f in findings:
        by_code.setdefault(f.code, []).append(f)

    print(DL.t("check_docs.report_head", root=root, docs=docs, count=total_docs))
    if not findings:
        # 🔴 거른 것이 있으면 «문제 없음» 만 내지 않는다 — 거짓 통과다([SR-189]<!--r928319159156-->).
        print(DL.t("check_docs.report_clean_but_held" if held_n else "check_docs.report_clean"))
        return
    for code in CODE_ORDER:
        items = by_code.get(code)
        if not items:
            continue
        kind = DL.t("check_docs.kind_error" if is_error_code(code) else "check_docs.kind_warning")
        print("\n" + DL.t("check_docs.report_code", code=code, desc=CODE_DESC[code],
                           count=len(items), kind=kind))
        for f in items:
            loc = f"{f.path}:{f.line}" if f.line else f.path
            print(f"     {loc}")
            print(f"       {f.message}" + (f"   ← {f.note}" if f.note else ""))


#   ── 구조 낱말은 표에서 고른다 (DD-RM-91 · documents/SDD/020_SDD_rule_monitoring/220_structural_words.md §22.5<!--r358318052856-->) ──
#   🔴 위의 상수는 «한국어 표» 로 지은 것이고, 루트의 문서 언어를 안 뒤 여기서 다시 짓는다.
#      자리마다 낱말을 박지 않는다 — 한 자리만 빠져도 경계를 잃는다(같은 설계의 «어기면»).
#   🔴 «틀린 이름» 을 짚는 느슨한 자리(`CHANGELOG_HEADING`)는 모든 언어의 낱말과 옛 틀린 이름을 받는다 —
#      바른 이름인가는 엄격한 자리(`STRICT_CHANGELOG`)가 그 루트의 문서 언어로 가른다(`검사 W14`).
_WRONG_CHANGELOG_NAMES = r"개정\s*이력|Change\s*log|Changelog"


def _build_struct_patterns() -> None:
    """그 루트의 문서 언어로 구조 낱말 정규식을 다시 짓는다 — `SW.bind_root` «뒤» 에 부른다."""
    global CHANGELOG_HEADING, GLOSSARY_HEADING, STRICT_CHANGELOG, COMPLETED_SECTION, COMPLETED_HEAD
    global TRACE_ROW, DOWN_ROW, RECORD_ROW, RECORD_HEAD, UPSTREAM_LABEL, FORM_ROW, QUEUE_CELL, ADR_ORIGIN_CELL
    global NARRATIVE_MAP_ROW
    CHANGELOG_HEADING = re.compile(   # 여는 쪽은 «##» 이하 — 위 상수의 주석(Q-549)
        rf"^ {{0,3}}(#{{2,6}})\s*({SW.alt_any('section.changelog')}|{_WRONG_CHANGELOG_NAMES})", re.I)
    GLOSSARY_HEADING = re.compile(rf"^ {{0,3}}#{{1,6}}\s*(?:📖\s*)?{SW.alt('section.glossary')}", re.I)
    STRICT_CHANGELOG = re.compile(rf"^ {{0,3}}#{{1,6}}\s*{SW.alt('section.changelog')}{GLOSS}\s*$", re.I)
    COMPLETED_SECTION = re.compile(rf"^#{{2,3}}\s*\d*\.?\s*{SW.alt('section.done')}", re.I)
    COMPLETED_HEAD = re.compile(rf"^##\s+(?:\d+\.\s*)?{SW.alt('section.done')}", re.I)
    TRACE_ROW = re.compile(rf"^\|\s*\**{SW.alt('label.background')}\**\s*\|(.*)\|", re.I)
    DOWN_ROW = re.compile(rf"^\|\s*\*\*{SW.alt('label.child')}\*\*\s*\|(.*)\|", re.I)
    RECORD_ROW = re.compile(
        rf"^\|\s*\*{{0,2}}({SW.alt('label.target', 'label.change_target', 'label.changed_places', 'label.applies_to')})"
        rf"\*{{0,2}}\s*\|", re.I)
    RECORD_HEAD = RECORD_ROW
    UPSTREAM_LABEL = re.compile(rf"^[|>].*\*\*({SW.alt('label.parent', 'label.change_target')}){GLOSS}\*\*", re.I)
    FORM_ROW = re.compile(rf"^\|\s*\**{SW.alt('label.form')}{GLOSS}\**\s*\|(.*)\|", re.I)
    NARRATIVE_MAP_ROW = re.compile(rf"^\|\s*\**\s*{SW.alt('label.narrative_map')}{GLOSS}\s*\**\s*\|", re.I)
    QUEUE_CELL = re.compile(rf"^\|\s*\*{{0,2}}{SW.alt('label.queue')}\*{{0,2}}\s*\|", re.I)
    ADR_ORIGIN_CELL = re.compile(rf"^\|\s*\*{{0,2}}{SW.alt('label.origin', 'label.background')}\*{{0,2}}\s*\|", re.I)


def bind_languages(root: Path) -> None:
    """표시 언어(알림)와 문서 언어(구조 낱말)를 그 루트로 묶는다 — 일꾼 프로세스의 시작에도 쓴다."""
    DL.bind(root)
    SW.bind_root(root)
    _build_struct_patterns()


_build_struct_patterns()


def main() -> int:
    DL.bind_from_argv()  # 도움말도 표시 언어로 — 만들기 «전» 에 묶는다(DD-RM-88)
    ap = argparse.ArgumentParser(description=DL.t("check_docs.help.description"))
    ap.add_argument("--root", default=".", help=DL.t("check_docs.help.root"))
    ap.add_argument("--docs", default="documents", help=DL.t("check_docs.help.docs"))
    # 🔴 «자기 축이 열린» 폴더 — 주 축이 그 자리를 판정하지 않는다 (Q-200 · ADR-0035).
    #    정본은 `check_all.CHECKS` 다 — 여기 기본값을 두면 두 벌이 갈라진다.
    ap.add_argument("--axis-dirs", nargs="*", default=[], dest="axis_dirs",
                    metavar="DIR", help=DL.t("check_docs.help.axis_dirs"))
    ap.add_argument("--json", action="store_true", help=DL.t("check_docs.help.json"))
    ap.add_argument("--strict", action="store_true", help=DL.t("check_docs.help.strict"))
    ap.add_argument("--metrics", action="store_true",
                    help=DL.t("check_docs.help.metrics"))
    ap.add_argument("--print-config", action="store_true", dest="print_config",
                    help=DL.t("check_docs.help.print_config"))
    ap.add_argument("--file", help=DL.t("check_docs.help.file"))
    ap.add_argument("--update-baseline", action="store_true",
                    help=DL.t("check_docs.help.update_baseline", baseline_name=BASELINE_NAME))
    ap.add_argument("--deploy-root",
                    help=DL.t("check_docs.help.deploy_root"))
    ap.add_argument("--all-roots", action="store_true",
                    help=DL.t("check_docs.help.all_roots"))
    ap.add_argument("--subroots-only", action="store_true",
                    help=DL.t("check_docs.help.subroots_only"))
    g = ap.add_argument_group(
        DL.t("check_docs.help.thresholds_title"),
        DL.t("check_docs.help.thresholds_description", config_name=CONFIG_NAME))
    g.add_argument("--max-bold", type=float, dest="bold_per10",
                   help=DL.t("check_docs.help.max_bold", max_bold_per_10=f"{MAX_BOLD_PER_10:g}"))
    g.add_argument("--max-overflow", type=float, dest="overflow_pct",
                   help=DL.t("check_docs.help.max_overflow", term_width=TERM_WIDTH, max_overflow_pct=f"{MAX_OVERFLOW_PCT:g}"))
    g.add_argument("--max-cols", type=int, dest="table_cols",
                   help=DL.t("check_docs.help.max_cols", max_table_cols=MAX_TABLE_COLS))
    g.add_argument("--min-lines", type=int, dest="min_lines",
                   help=DL.t("check_docs.help.min_lines", min_lines_for_metric=MIN_LINES_FOR_METRIC))
    args = ap.parse_args()

    root = Path(args.root).resolve()
    bind_languages(root)                            # 표시 언어(DD-RM-88)와 구조 낱말의 문서 언어(DD-RM-91)를 그 루트로 한 번 묶는다
    # 🔴 형제 루트 층의 범위 = 이 실행의 루트 목록 (v8.250 · [SR-131]<!--r504035265959-->) — `--all-roots` 든 아니든 같은 자다.
    set_run_roots(doc_roots_or_self(root, args.docs))
    cli = {k: getattr(args, k) for k in
           ("bold_per10", "overflow_pct", "table_cols", "min_lines")}
    if args.print_config:
        return print_config(root, cli)
    th = Thresholds.load(root, cli)
    held_root = root                                # 판 거름이 읽을 «그 지적이 든» 루트
    if args.metrics:
        report_metrics(root, args.docs, th)
        return 0
    if args.file:
        # 🔴 명령줄 `--file` 은 «사람» 이 부른다 — hook `H2` 는 이 모듈을 불러 `run_one()` 을 직접 쓴다.
        #    종전의 «대상이 아니면 조용히 통과(exit 0)» 는 지킬 호출자가 없었고, 루트 밖에서 친
        #    루트 기준 경로를 «검사 없이» 통과처럼 넘겼다(Q-283 · 2026-09-26).
        #    경로는 신선도 도구와 «같은 규칙» 으로 푼다 — 루트 기준 먼저, 현재 폴더 기준은 뒤.
        from check_doc_staleness import resolve_in_root   # noqa: PLC0415 — 이 갈래에서만 쓴다
        rel, why = resolve_in_root(root, args.file)
        if rel is None:
            print(f"[check_docs] --file {why}")
            return 2
        if not rel.lower().endswith(".md"):
            print(DL.t("check_docs.file_md_only", path=rel))
            return 2
        findings = run_one(root, root / rel, th)
        parts = Path(rel).parts
        if args.docs in parts:
            held_root = root.joinpath(*parts[:parts.index(args.docs)])
    elif args.all_roots:
        # 🔴 루트마다 «그 루트를 root 로» 돌린다 — 상대 링크와 <root>/.doccheck.json 이
        #    그 저장소 기준으로 판정되어야 하기 때문이다(subtree 는 남의 저장소다).
        roots = find_doc_roots(root, args.docs)
        if args.subroots_only:
            # 🔴 주 루트는 3단계가 «기준선 대조와 함께» 본다 — 여기서 또 돌면 결과는 같고 시간만 든다
            #    (2026-11-13 `triangle_game` 사본 실측: 8단계 27초 중 하위 루트 몫 3.7초 · [SDD_RM §2.3]<!--r132571989905-->).
            roots = [b for b in roots if b.resolve() != root]
        subtrees = subtree_prefixes(root)
        rows, pend = [], []
        for base in roots:
            live, p_ = split_pending(run_scattered(base, args.docs, Thresholds.load(base, {
                k: getattr(args, k) for k in ("bold_per10", "overflow_pct", "table_cols", "min_lines")})))
            rows.append((base, *split_held(base, live)))
            pend += p_
        findings = [f for _, fs, _ in rows for f in fs]
        if args.json:
            print(json.dumps({"roots": [
                {"base": str(b), "findings": _json_rows(fs, hs)} for b, fs, hs in rows]},
                ensure_ascii=False, indent=2))
            report_pending(pend, file=sys.stderr)
        else:
            report_roots(root, args.docs, [(b, fs) for b, fs, _ in rows], subtrees)
            for base, fs, hs in rows:
                report(fs, base, args.docs, len(hs))
                report_held(hs, base)
            report_pending(pend)
        if args.update_baseline:
            _baseline_not_here("--all-roots")
        errors = [f for f in findings if f.is_error]
        return 1 if (errors or (args.strict and findings)) else 0
    else:
        # 🔴 명령줄만 흩는다 — 결과는 `run` 과 같다([SDD_RM §2.3]<!--r132571989905--> «한 실행을 프로세스 여럿으로 흩는다»)
        findings = run_scattered(root, args.docs, th,
                                 Path(args.deploy_root).resolve() if args.deploy_root else None,
                                 tuple(args.axis_dirs))

    # 🔴 이 아래는 «세는 지적» 만 본다 — 거른 코드는 실패에도 기준선에도 안 든다([SDD_RM §5.9]<!--r731524318750-->).
    #    낮은 판에서 기준선에 굳으면 그 판을 밟을 때 «늘었다» 가 안 나 할 일이 사라진다.
    # 🔴 판정 보류(밖 캐시 없음)도 세지 않는다 — 한 줄로 알린다(Q-373 · [SDD_tag_tool §11.5]<!--r877519856652-->)
    findings, pending = split_pending(findings)
    findings, held = split_held(held_root, findings)
    if args.json:
        print(json.dumps(_json_rows(findings, held), ensure_ascii=False, indent=2))
        report_pending(pending, file=sys.stderr)     # 🔴 알림 · 보류 줄은 stderr 로 — json 꼴은 그대로([SDD_tag_tool §11.5]<!--r877519856652-->)
    else:
        report(findings, root, args.docs, len(held))
        report_held(held, held_root)
        report_pending(pending)
    # 🔴 `검사 R1` 을 건너뛴 사실을 남긴다(DD-RM-60) — 기계용 출력은 꼴을 바꾸지 않으려고 stderr 로.
    if SW.bound() != SW.BASE_LANGUAGE:
        print(DL.t("R1.skipped_doc_language", lang=SW.bound()), file=sys.stderr if args.json else sys.stdout)

    # 경고 기준선 — 기본 모드에서만 본다 ([SDD_RM §5.2]<!--r571050023468-->).
    #   🔴 --file 은 한 파일만 보므로 저장소 총계를 판정할 수 없고,
    #      --all-roots 는 루트마다 기준선이 갈린다. 좁게 시작한다.
    grew = 0
    if args.json and args.update_baseline:
        _baseline_not_here("--json")
    if not args.file and not args.all_roots and not args.json:
        if args.update_baseline:
            write_baseline(root, args.docs, findings,
                           datetime.date.today().isoformat())
        else:
            grew = report_delta(root, args.docs, findings)

    errors = [f for f in findings if f.is_error]
    if errors or (args.strict and findings):
        return 1
    return grew


if __name__ == "__main__":
    sys.exit(main())
