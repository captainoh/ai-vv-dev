---
type: phase
updated: 2026-11-21
status: closed
tag: t876840701081
---

## Phase 6 — 도구 도움말을 표시 언어로 · 영어 사전 마무리 `Q-509` 구현 묶음 2-5 (2026-11-21)

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **상위** | [계획서](../feature_plan.md)<!--r307752692152--> · 조율 [묶음 2-5 계획서](../../../../Works/multilingual_english_help/work_plan.md)<!--r313889720028--> |
| **대기열** | `Q-509 의 일부` |
| **이행** | 설계 [DD-RM-88]<!--r640568254027--> · [DD-RM-89]<!--r100471352443--> · [DD-RM-90]<!--r368846094551--> — 요구 [SR-222]<!--r381887520336--> · [SR-223]<!--r691588210526--> · [SR-225]<!--r303428930019--> |
| **변경 대상** | 도구 30개의 `--help`(목록은 조율 계획서 «변경 대상») · `scripts/display_language.py` · `scripts/gen_tags.py`(화면 값) · `scripts/messages/ko.json` · `scripts/messages/en.json` · `tests/test_help_language.py` · skill 여섯 · Guide 셋 |
| **상태** | 닫았다(2026-11-21) — 완료 801차 · 판 그대로(`v8.319`) |
| **작성자** | Claude (Opus 5.5) · 작업자 AI 세션 `aas_worker_20261121`(떼어 낸 작업 폴더 `aas-worker-20261120-e`) |

### 조정 기록

조정 기록과 사람의 결정은 조율의 [계획서](../../../../Works/multilingual_english_help/work_plan.md)<!--r313889720028--> «결정» 표와 [진척](../../../../Works/multilingual_english_help/work_task.md)<!--r779118472074--> 이 갖는다.

### 1. 무엇을 하나

- **도움말을 사전으로** — 도구 30개의 `help=` · `description=` · 인자 묶음 제목과 설명 · 한국어 `metavar` 를 이름 `<도구>.help.*` 로 꺼낸다.
  `argparse` 가 도움말을 인자를 읽기 «전» 에 받으므로, `display_language.bind_from_argv` 가 인자에서 루트만 먼저 읽어 묶는다(없으면 지금 폴더).
- **모듈 머리 설명을 도움말로 쓰던 다섯은 첫 줄만** — `check_surface` · `gen_surface_prompt` · `gen_traceability` · `measure/count_c2_target` · `measure/count_c2_volume`.
  머리 설명의 나머지는 코드를 읽는 사람의 설계 메모라 사전으로 옮기지 않았다(`number_ledger` 가 이미 첫 줄만 썼다).
- **`gen_tags` 의 화면 값** — «이 루트 · 형제 루트 · 규격 저장소 · 캐시» 와 재료 문장을 화면에 낼 때만 이름으로 꺼낸다. 코드가 비교하는 값은 한국어 그대로다(사람 «다섯 다 가 (권고)» — 물음 5).
- **en 안의 맨 한글 셋** — 구조 낱말이 아닌 `<주제>` · «작업 원칙» 을 영어로(물음 5).
- **skill 여섯 · Guide 셋** — 알림 문장을 찾으라는 자리에 표지 · 검사 코드 · 알림 이름을 곁에 · `doc-language` 의 전제 문장 둘 · `display_language` 를 정하는 법.

### 2. 결과

- 도구 30개의 `--help` 를 사전으로(이름 169) — 한국어는 25 도구가 글자 그대로 · 머리 설명을 쓰던 다섯은 첫 줄만(사람에게 올림 · 반대 없음) · 영어 저장소에서 30 도구 모두 한글 0.
- `bind_from_argv` — 도움말을 만들기 «전» 에 `--root`(`--repo`)만 읽어 묶는다. `split_verify` 는 엔진을 먼저 찾고, 못 찾으면 이름으로 낸다.
- `gen_tags` 의 화면 값 일곱은 화면에서만 이름으로 · en 의 맨 한글 셋을 영어로 · 표본 멈춤에서 사람 «둘 다 고친다» 로 이름 15를 더 고쳤다(«system §» · 영어 자리 표시).
- 그 머리 설명이 소스 주석으로 읽혀 늘어난 `검사 D52` 여덟은 절 참조에 숨은번호를 붙여 되돌렸다.
- 시험 — 새 `test_help_language` · 회귀 3045 통과(배포본 대조 1건은 `sync_all` 뒤 통과).

### 변경이력

- **2026-11-21 (2차)** — 결과를 채우고 닫았다 · 완료 801차(Claude Opus 5.5).

- **2026-11-21** — 열었다 — 장부 발급 `Phase-rule_monitoring.display_language-6`(Claude Opus 5.5).
