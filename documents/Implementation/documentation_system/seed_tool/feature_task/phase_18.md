---
type: phase
updated: 2026-12-10
status: closed
tag: t940578175865
---

## Phase 18 — 분류 번호를 켰으면 seed 가 사슬 진입 파일에 빈 분류표 절을 심는다 (2026-12-10)

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **상위** | [계획서](../feature_plan.md)<!--r265737517530--> · 앞 Phase [17](phase_17.md)<!--r134795173208--> · 설계 [DD-DS-13]<!--r612952399365--> «분류 번호를 켰으면 분류표 절을 심는다» |
| **조율** | [seed_category_table_q560 계획서](../../../../Works/seed_category_table_q560/work_plan.md)<!--r657258270944--> — 대기열 `Q-560` · 병렬 묶음(들이기 순서 첫째) |
| **변경 대상** | `scripts/seed_docs.py` · `scripts/messages/ko.json` · `scripts/messages/en.json` · `scripts/struct_vocab/ko.json` · `scripts/struct_vocab/en.json` · `tests/test_seed_category_table.py` · `skills/doc-seed/SKILL.md` |
| **상태** | **닫았다**(2026-12-10) — 완료 869차 · 판 그대로 |
| **작성자** | Claude (Opus 5.5) · 작업자 AI 세션 `aas_worker_20261210` |

### 조정 기록

조정 기록은 조율의 [진척](../../../../Works/seed_category_table_q560/work_task.md)<!--r711082332508--> 이 갖는다.

### 무엇이 문제인가 — 고치기 전에 적는다

`seed_docs.py` 는 `.doccheck.json` 의 `chain_id_scheme` 도 `<!--tag:category_table-->` 도 몰랐다.
그래서 켠 project 를 심으면 분류표 절을 AI 가 손으로 두어야 했고, 빠뜨리면 `검사 D70` 이 «분류표 없음» 을 냈다.
2026-12-10 실측(심은 사본 · 제품형 · 켬): `검사 D70` 11건 — «분류표 없음» 3(`MRS` · `OCD` · `SyRS`) · 작성예시 번호의 «네 자리» 8.

- 범위 밖: 작성예시 번호의 «네 자리» 경고 — 사람 결정(계획 물음 3 · «권고대로»)으로 번호는 옛 꼴 그대로 두고 seed 출력이 까닭을 알린다.

### 할 것

1. 시험 먼저 — 켬 · 끔 · 모르는 값 · 이미 있는 진입 파일 · 도구형 · 영어 낱말 · `--dry-run` · 멱등과 펜스 · 켠 채 심으면 «분류표 없음» 0.
2. `seed_docs.py` — 열쇠 읽기 · 심을 골격에 절 넣기 · 알림 넷.
3. 메시지(`seed.category_*` 넷)와 구조 낱말 이름 셋(`section.category_table` · `column.category_table.category` · `column.category_table.meaning`).
4. skill `doc-seed` 4.1 절 · 5 절 명령 줄 — 켤 때 열쇠를 심기 «전» 에 적는다.

### 한 것 — 2026-12-10 (할 것 1 ~ 4)

| 할 것 | 무엇을 했나 | 무엇이 지키나 |
|---|---|---|
| 1 | 시험 열 — `tests/test_seed_category_table.py` | 열 다 통과 · 계획서 V13 |
| 2 | `chain_id_scheme_setting` · `has_category_table` · `plant_category_table` · `category_tables` — 열쇠 · 값 · 표지 · 표지 판정은 검사기의 것을 불러 쓴다(다시 적지 않는다) | 시험 열 |
| 3 | 메시지 넷(한국어 · 영어) · 구조 낱말 셋(한국어 «분류표 · 분류 · 뜻» · 영어 `Category table` · `Category` · `Meaning`) | 메시지 · 낱말표 짝 시험 |
| 4 | 4.1 절 — 심기 전에 적는다 · 이미 있는 진입 파일은 손으로 · 예시 번호 경고는 결함이 아니다 · 5 절 2) 앞에 켰을 때만의 한 줄 | 사람이 읽는다 |

- 심어 본 사본(scratchpad)에서 `검사 D70` 이 11 → 8 — «분류표 없음» 3 이 사라졌고 남은 8 은 작성예시 번호다 · 그 밖의 검사 결과는 넣기 전 사본과 같다.
- 다시 돌리면 «심을 것이 없다» — 멱등이다.

### 변경이력

- **2026-12-10 (2차)** — 들이기와 함께 닫았다(Claude Opus 5.5).

- **2026-12-10** — 열고 할 것 1 ~ 4 를 했다(Claude Opus 5.5).

### 용어 요약표

| 용어 | 쉬운 설명 |
|---|---|
| 분류표 | 분류 번호를 켠 project 의 사슬 진입 파일에 두는, 큰 분류 번호와 그 뜻의 표 |
| 작성예시 항목 | seed 가 골격에 본보기로 심는 항목(`SR-0001` 등) — 채울 때 지운다 |
