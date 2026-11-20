---
type: work_plan
updated: 2026-11-20
status: closed
tag: t920518014889
---

# 묶음 Q-509-2-3b — 장부 · 생성기 · 도구의 화면 알림을 표시 언어로 · 계획

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **대기열** | `Q-509 의 일부` — 구현 묶음 2-3b 만 · 2-3a(hook)는 [짝 계획서](../multilingual_hook_notices/work_plan.md)<!--r942323487127--> · 2-4 · 2-5 와 묶음 3 은 이 계획 밖 |
| **변경 대상** | `scripts/number_ledger.py`(`Q-515` · `Q-518` 이 고친 뒤의 코드 위에서) · `scripts/gen_tags.py` · `scripts/gen_work_task_index.py` · `scripts/gen_completed_index.py` · `scripts/gen_works_index.py` · `scripts/gen_traceability.py` · `scripts/gen_changelog_index.py` · `scripts/gen_migration_table.py` · `scripts/gen_undecided.py` · `scripts/gen_module_task.py` · `scripts/gen_code_map_index.py`(화면 알림만) |
| **변경 대상** | `scripts/check_doc_staleness.py` · `scripts/check_change_contract.py`(엔진 머리 문장만) · `scripts/check_all.py` · `scripts/edition_step.py` · `scripts/export_public.py` · `scripts/spec_worktree.py` · `scripts/seed_docs.py`(화면 알림만) · `scripts/repo_plugin.py` · `scripts/replay_hook.py` · `scripts/relink_docs.py` · `scripts/sweep_candidates.py` · `scripts/normalize_frontmatter.py` · `scripts/measure/*.py` · `skills/doc-split/scripts/split_verify.py` |
| **변경 대상** | `scripts/messages/ko.json` · `scripts/messages/en.json`(이름 `ledger.*` · `gen_tags.*` · `staleness.*` 같은 도구 이름 — en 문장도 이 묶음) |
| **변경 대상** | 위 도구의 시험 — 자기 출력을 단언하던 줄을 이름 단언으로(`tests/message_assert.py`) |
| **변경 대상** | `documents/Implementation/rule_monitoring/display_language/feature_task/`(새 Phase 한 편 — 번호는 장부) · `documents/Implementation/rule_monitoring/display_language/feature_plan.md`(만드는 차례 2 의 진행) |
| **변경 대상** | `documents/Works/multilingual_tool_notices/work_plan.md` · `documents/Works/multilingual_tool_notices/work_task.md` · `documents/Works/multilingual_tool_notices/walkthrough.md` |
| **고치지 않는 것** | hook(2-3a) · `scripts/check_docs.py` · `scripts/check_answer.py` · `scripts/check_surface.py`(2-4) · 생성기가 문서에 쓰는 표 머리 · 절 이름 · 문서 낱말을 찾는 정규식(문서 언어 — 묶음 3) · 변경 계약 문장 `documents/change_contract*.yaml`(project 데이터 — 묶음 3) · `argparse` 도움말(2-5) · 상태 낱말 `OK` · `STALE` · `MISSING` 같은 기계용 표지 · **`documents/Guide/system_internals.md`**(이 묶음의 도구를 상태 낱말 · 함수 이름으로만 설명한다 — 2026-11-20 `grep` · 알림 문장 인용 0) · 설계 문서(사슬 없음) |
| **들이기 단계에서 생성기가 맞출 파일** | `documents/Implementation/rule_monitoring/display_language/feature_task.md`(Phase 색인) · `documents/Tag.md` · `documents/Traceability.md` |
| **들이기 단계에서 고칠 공유 파일** | `documents/Project_Task.md`(`Q-509` 칸 남은 몫) · `documents/.doc_provenance.json` · `.ledger/root/` |
| **제공 · 필요** | 제공 — 장부 · 생성기 · 도구의 화면 알림이 표시 언어로 · 필요 — 묶음 2-1 의 `display_language.resolve` · `say` · 사전 · `tests/message_assert.py` |
| **사슬 항목** | 없음 — 설계 `DD-RM-88` ~ `90` 을 Feature `rule_monitoring/display_language` 가 이미 받는다 · 설계 · 시험 계획을 고치지 않는다 |
| **새 Feature** | 없음 |
| **판 올림 예측** | 안 올림(추정) — 규격 · 검사기 · 설정 열쇠를 고치지 않는다 |
| **검사 무게** | 무거움 — 약 30 파일 · 화면 알림 줄 약 500(2026-11-20 셈 · 하한) · 회귀 전체 · `check_all` |
| **차례** | `system_internals.md` 를 고치지 않으므로 `Q-517` 을 기다리지 않고 연다 · 들이기는 «준비된 차례»(조정자 판단 — «2-3a 먼저» 는 조정자 의견이었다) |

---

## 1. 배경 · 목적

묶음 2-1 이 고르는 함수와 사전 틀을, 묶음 2-2 가 설치 안내를 옮겼다(완료 793차 · 795차).
이 묶음은 **project 안에서 도는 도구**의 화면 알림을 옮긴다 — 번호 장부 · 생성기 · 신선도 · 변경 계약 엔진 · `check_all` · 그 밖 도구.
설계 [DD-RM-88]<!--r640568254027--> 의 차례(개인 덮어쓰기 → project `display_language` → `doc_language` → 한국어)를 `display_language.resolve(root)` 로 따른다 — 2-2 의 어댑터처럼 인자를 받지 않는다.
설정이 없는 저장소에서는 끝 차례가 한국어라 지금 출력이 그대로다.

## 2. 범위

| 포함 | 제외 |
|------|------|
| 화면 · 표준 오류로 내는 알림(`print` · `write` 인자 약 500 줄 · 2026-11-20 셈 · 하한) | 문서에 쓰는 내용 — 묶음 3 |
| 그 이름의 ko · en 문장 | `argparse` 도움말 — 2-5 |
| 자기 출력 시험을 이름 단언으로 | 변경 계약 문장 — 묶음 3 |
| 변경 계약 엔진이 내는 머리 문장 | 상태 낱말(`OK` · `STALE`) — 기계용 표지 |

**셈의 근거**: AST 로 한글 든 문자열 상수를 갈래지었다 — 이 묶음 파일의 `print` · `write` 인자 줄(hook · `check_docs` · `check_answer` · `check_surface` 를 뺀 수)이 약 480 · `split_verify.py` 14.

## 3. 설계 판단(설계를 따른다 — 새로 정하지 않는다)

| 판단 | 근거 |
|------|------|
| 언어는 `display_language.resolve(root)` 하나로 | [DD-RM-88]<!--r640568254027--> |
| 이름은 도구 이름(소문자) + 갈래(`ledger.reserved`) | [DD-RM-89]<!--r100471352443--> 이름 꼴 |
| 문장 안의 경로 · 수는 자리표시로 | 같은 절 «바뀌는 값» |
| 받는 Feature 는 `rule_monitoring/display_language` | 그 계획서 «만드는 차례» 2 |

## 4. 영향 범위 (연관 코드)

| 대상 | 영향 | 조치 |
|------|------|------|
| 다른 도구가 이 도구의 출력 문장을 읽는 자리 | `check_all` 이 단계 출력을 모으고 요약한다 · 시험이 출력 문장을 단언한다 | 작업 단계 첫 걸음에서 `grep` 으로 찾아 표에 더한다 — 판정은 종료 코드 · 상태 낱말로 |
| 공개본 | 도구가 공개본에 들어간다 | 들이기 보고에 등급을 적는다 |
| 2-3a | 같은 사전 파일을 고친다 | 이름 출처가 갈라(`H*` / 소문자 도구) 겹치지 않는다 · 들이기 차례는 2-3a 먼저 |

## 5. 물음 — 정함(2026-11-20)

2-3 계획의 물음 여섯은 [짝 계획서](../multilingual_hook_notices/work_plan.md)<!--r942323487127--> 의 «물음 — 정함» 절이 갖는다 — 이 묶음에 걸리는 것은 3 · 4 · 5 · 6 이다(나눔 · `--help` 는 2-5 · 계약 문장은 묶음 3 · `check_surface` 는 2-4).

## 6. 검증 계획

| # | 항목 | 통과 기준 |
|---|------|-----------|
| V1 | 설정 없음 | 이 저장소(→ 한국어)에서 회귀 전체 통과 — 알림 문장이 바뀌지 않는다 |
| V2 | 영어로 | 임시 저장소에 `display_language: en` — 장부 · 생성기 · 신선도 · `check_all` 알림이 영어(시험 `IT-46` 의 몫) |
| V3 | 사전 대조 · 이름 단언 | 2-1 의 대조 시험 통과 · 바꾼 시험이 이름으로 단언(`IT-47`) |

## 7. 되돌리기

커밋을 되돌린다 — 설정이 없는 저장소는 한국어 그대로다.

## 조율표

| Phase | 무엇 | 자리 |
|---|---|---|
| (2-3b) | 장부 · 생성기 · 도구 | `rule_monitoring/display_language` 의 Phase 2(장부 발급 `Phase-rule_monitoring.display_language-2`) |

## 조정 기록

| 날짜 | 받은 것 | 한 것 |
|---|---|---|
| 2026-11-20 | 사람의 원문(조정자 창 · 조정자가 전함) «권고대로 모두 가» | 2-3 계획에서 나눠 이 계획서를 썼다(커밋하지 않음) · `system_internals.md` 를 고치지 않아 먼저 열 수 있음을 보고 |
| 2026-11-20 | 조정자 «2-3b 작업 단계 시작»(장부 가지 새 회차 · 들이기 차례는 «준비된 차례») | 두 계획서를 커밋했다 · 작업 단계를 열었다 |
| 2026-11-20 | 사람 «현재 token 5시간 한도에 가까워져 있음. check_all 결과가 나오면 거기서 멈추고, 5시20분이후에 작업 재개하는 것으로 한다.» · «작업 재개 해줘.»(조정자 전달) | 작업 커밋 뒤 멈췄다가 재개 |
| 2026-11-20 | 조정자 «들이기 단계 시작» | origin/main `4dff49b7` 합침 · Phase 2 닫기 · 완료 797차 · 장부 `land` · fast-forward · push · 원래 폴더 `sync_all` |

## 결정

| 날짜 | 사람의 원문 | 무엇을 정했나 |
|---|---|---|
| 2026-11-20 | «Q-509 구현묶음 2-3 계획을 진행해줘.» | `Q-509` 칸 트리거가 찼다 |
| 2026-11-20 | «권고대로 모두 가»(조정자 창 · 물음 여섯과 조정자 의견 «답변-47» 에 대한 답) | 2-3 계획 물음 1 ~ 6 모두 가) — [짝 계획서](../multilingual_hook_notices/work_plan.md)<!--r942323487127--> 의 «물음 — 정함» 절 |
| 2026-11-20 | «split_verify — 나) find_engine»(이 창 · 조정자 분석에 대한 답) | `split_verify.py` 를 이번 묶음에서 옮긴다 — `find_engine` 이 찾은 엔진 폴더의 `display_language` 를 쓴다 · 엔진을 못 찾은 실패 줄만 영어 한 줄(좁은 예외) |

## 변경이력

- **2026-11-20 (3차)** — 닫았다 · 완료 797차(Claude Opus 5.5).

- **2026-11-20 (2차)** — 판을 올리지 않는다 — 화면 알림 문장만 사전으로 옮겼고, 설정이 없는 따르는 저장소의 출력은 한국어 그대로라 달라지는 것이 없다(규격 · 검사 판정 · 설정 열쇠를 고치지 않았다 · Claude Opus 5.5).

- **2026-11-20** — 최초 작성 — 2-3 계획에서 나눴다(계획 단계 · 커밋하지 않음 · Claude Opus 5.5).

## 용어 요약표

| 용어 | 쉬운 설명 |
|---|---|
| 화면 알림 | 도구가 화면이나 표준 오류로 내는 문장 — 문서에 쓰는 내용과 다르다 |
| 상태 낱말 | `OK` · `STALE` 처럼 기계가 판정에 쓰는 고정 낱말 — 옮기지 않는다 |
