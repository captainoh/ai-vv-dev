---
type: walkthrough
updated: 2026-12-15
status: closed
tag: t598384982914
---

# 결과 보고 — 흡수된 module(subtree)을 독립 루트로 보는 검사 · hook 맞추기 `Q-613`

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| 무엇을 했나 | 요구 [SR-272]<!--r170968611060--> 신설 · 감시 설계 [DD-RM-106]<!--r830442507092--> · 시험 계획 `IT-14` · `IT-15` 덩이 · 공용 `scripts/enclosing_root.py` 와 `검사 W16` · `hook H11` 고침 · 규격 [체계 §2.3]<!--r639647583761--> 한 문장 · 판 `v8.351`(이행 없음) |
| 결과 | 흡수 상태에서 module 작업을 품은 상위의 기록으로도 판정한다 — 자리로 맞대어 같은 이름 폴더가 섞이지 않는다 · 흡수가 없는 저장소는 그대로 · 기존 `W16` · `H11` 시험 그대로 통과 |
| 계획 | [work_plan.md](work_plan.md)<!--r542761361716--> · 진척 [work_task.md](work_task.md)<!--r581670325999--> |

## 1. 계획대로 되지 않은 것

| # | 무엇 | 왜 · 어떻게 풀었나 |
|:-:|---|---|
| 1 | `SDD` 층이 보류 넷 뒤에야 승인됐다 | 이름으로 맞추던 첫 안이 module 링크 안의 top 열쇠를 잡았고(1), 범위가 흡수 없는 저장소까지 넓었고(2), 진입점 없는 module 에서 거짓 침묵이 났고(3), 범위 문장이 세 자리에서 갈렸다(4) — 자리 맞대기 · 흡수 상태에서만 · 두 자리 침묵 조건으로 고쳤고 사람이 (가)를 골랐다 |
| 2 | 계획서 «변경 대상» 에 설계 진입점 하나와 Feature 계획서 둘이 빠졌다 | `check_all` 이 짚어 계획 밖이라 멈췄다 — 조정자 «묶음 나 변경 대상 셋 더함» |
| 3 | 공용 함수의 새 파일 둘(`scripts/enclosing_root.py` · `tests/test_enclosing_root.py`)이 계획에 없었다 | 시험 계획 보고에서 물었다 — 조정자 «묶음 나 변경 대상 새 파일 둘 더함» |
| 4 | `--plant-anchors` 가 Tag 사전을 · `--convert-links` 가 계획 밖 파일을 고쳤다 | 작업 단계에서는 되돌렸다 — 사전은 들이기에서 다시 지었다 |
| 5 | 편집 스크립트가 작업 트리에 CRLF 를 써 `test_tag_peek_plugin` 이 실패했다 | 그 시험은 작업 트리를 베낀다 — LF 로 되돌려 통과 · 커밋 내용은 처음부터 LF 였다 |
| 6 | 기존 `hook H11` 시험의 도움 함수 `_task` 를 한 줄 고쳤다 | 하위 폴더(`backend/documents/`)를 만들 수 있게 `parents=True` — 기대값은 그대로 |
| 7 | 판 거름(`CODE_SINCE` · `STEP_SINCE`)을 두지 않았다 | 조정 쪽 판단 — 바뀌는 것은 알림 · 경고 판정이고 흡수 module 을 둔 따르는 저장소는 하나다 |

## 2. 신선도 판정

| 문서 ← 근거 | 판정 |
|---|---|
| `SDD/020_SDD_rule_monitoring/` 조각 스물넷 ← `scripts/check_docs.py` · `hooks/session_close_notice.py` | 영향 없음 — 바뀐 것은 `W16` · `H11` 판정뿐이고 그 규범은 `033_hook_code.md` · `020_overview.md` 가 이미 갖는다(이 묶음 `SDD` 층) |
| `Guide/system_internals.md` · `041_hook_deep_dive.md` ← 같은 코드 둘 | `H11` 행은 이 묶음이 고쳤다 · 깊이 보기의 «루트는 편집 경로가 정한다» 는 그대로다(`DD-RM-55` 고른 루트는 바꾸지 않는다) |
| `Guide/adopt_in_new_workspace.md` · `application_scope.md` · `doc_migration.md` ← `scripts/check_docs.py` | 영향 없음 — `W16` 을 다루지 않는다 |
| `Guide/invocation_map.md` ← `Traceability.md` | 영향 없음 — 바뀐 것은 `DD-RM-106` 이 받는 아래가 생긴 집계 한 줄 |
| Feature 계획서 넷(`doc_checker` · `hooks` · `regression_tests` · `spec_layer`) ← 설계 · 코드 | `doc_checker` · `hooks` 는 `implements` 를 이 묶음이 고쳤다 · 나머지 둘은 영향 없음 |
| `Integration_Test.md` · `090_tests.md` ← `tests/` | 시험 계획은 이 묶음이 고쳤다 · `090_tests.md` 는 영향 없음 |
| `160_skill_tag_layer.md` ← `.doccheck.json` | 영향 없음 — 바뀐 것은 판 열쇠뿐 |
| `SDD/040_SDD_documentation_system.md` · `031_seed.md` ← `020_scope.md` | 영향 없음 — 더한 문장은 검사 · hook 의 읽기 자리다 |
| `metrics.md` | 생성물 — 다시 지은 뒤 찍었다 |

쌍마다 `--update` 를 따로 쳤다.

## 3. 판

`v8.351` — [판올림판정]<!--r822839541044--> 의 «따르는 쪽에서 달라지는 것» 이 «예» 다(흡수 module 루트의 `W16` · `H11` 판정).
이행표는 «이행 없음».

## 변경이력

- **2026-12-15** — 채웠다(닫기 · Claude Opus 5.5 · 작업자 AI 세션).

- **2026-12-15** — 형식 골격(착수).

## 용어 요약표

| 용어 | 쉬운 설명 |
|---|---|
| 흡수 상태 | 판정 루트에 품은 상위가 있거나, 단위가 그 루트가 품은 module 안인 때 |
| 자리 맞대기 | 링크를 실제 파일 자리로 풀어 견주는 것 |
| 신선도 | 문서의 근거 파일이 그 뒤에 바뀌었는지 재는 검사 |
