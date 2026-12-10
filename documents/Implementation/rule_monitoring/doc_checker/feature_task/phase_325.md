---
type: phase
updated: 2026-12-10
status: closed
tag: t719475408598
---

## Phase 325 — 번호 장부가 분류 번호를 켠 project 에서 분류 안 다음 번호를 낸다 ✅ (2026-12-10)

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **상위** | [계획서](../feature_plan.md)<!--r923254708673--> · 앞 Phase [324](phase_324.md)<!--r391928589333--> · 경위: [`Q-554` 계획서](../../../../Works/ledger_category_number_q554/work_plan.md)<!--r128764875311--> |
| **대기열** | [Q-554](../../../../Project_Task/completed_841_870/entry_2026-12-10_q554_ledger_category_number.md)<!--r473521292594--> |
| **이행** | 감시 설계 [DD-RM-103]<!--r194256215620--> — 요구 [SR-262]<!--r594860086099--> |
| **변경 대상** | `scripts/number_ledger.py`(`reserve --category` · `category_on` · `category_tables` · `category_max` · `reserve_in_category`) · `tests/test_number_ledger.py`(`CategoryReserve` · `CategoryOff`) |
| **상태** | **닫았다**(2026-12-10) — 완료 870차 · 판 그대로 · 알림 문장 일곱은 `Q-560` 이 들어간 뒤 `scripts/messages/ko.json` · `en.json` 에 넣었다 |
| **작성자** | Claude (Opus 5.5) · 작업자 AI 세션 |

### 조정 기록

조정 기록은 [진척](../../../../Works/ledger_category_number_q554/work_task.md)<!--r465521924992--> 이 갖는다.

### 1. 무엇을 했나

- **`reserve` 가 `--category AB` 를 받는다** — 분류 번호를 켠 project 의 `SR` · `OC` · `IT` 는 그 큰 분류 안의 다음 번호를 네 자리로 낸다.
  - 동작 표(경우 · 동작 · 종료)는 설계 [DD-RM-103]<!--r194256215620--> 가 갖는다 — 여기 옮겨 적지 않는다.
  - 인자를 고치면 되는 거절은 `2`, 분류표 · 순번 상태로 거절은 `3`(`EXIT_REFUSE`)이다.
- **«켰나» 와 분류표는 `검사 D70` 의 것을 부른다** — `check_docs.chain_id_scheme` · `_chain_entry_file` · `_category_table`.
  - 진입 파일은 그 계열 `type`(`syrs` · `ocd` · `test`)의 문서마다 `_chain_entry_file` 로 찾고, 표들을 합친다 — 어느 한 표에라도 있으면 받는다.
  - 문서 `type` 은 frontmatter 머리만 읽는다(`_doc_type`) — 문서를 통째로 불러오지 않는다.
- **분류 안 최대는 닻 방식이다** — `gen_tags.alias_issued` 에 무늬 `^<계열>-<AB>(\d{2})$` 를 주고, 장부(커밋 전 · 커밋본)의 같은 무늬와 견준다.
  - 종전 `issued_max` 는 그대로 둔다 — 시험이 그 함수를 바꿔 끼운다.
- **문턱 알림은 `check_docs.CATEGORY_SERIAL_THRESHOLD` 를 그대로 쓴다** · 순번이 `99` 를 넘으면 내지 않는다(배타 생성의 다음 번호 되풀이 안에서도 본다).
- **발급 파일에 `category` 를 남긴다** — 어느 분류로 받았는지 장부에서 보인다.
- **바뀌지 않는 것** — 끈 project 에서 `--category` 를 주지 않은 `reserve` · `Q` · `DD` · `Phase`.

### 2. 시험

`tests/test_number_ledger.py` 의 `CategoryReserve` · `CategoryOff` — 요구 [SR-262]<!--r594860086099--> 의 검증 문장을 그대로 단언한다.

| 단언 | 무엇 |
|---|---|
| 분류 안 다음 | 분류표 `01` · `02` · 요구 `01` 의 순번 `03` · `02` 의 순번 `01` 에서 `01` → 순번 `04` · `02` → 순번 `02` · `01` 다시 → 순번 `05` |
| 인자 거절 `2` | 분류 없음 · 한 자리 · `00` · 대기열에 분류 |
| 상태 거절 `3` | 분류표에 없는 분류 · 분류표 없는 계열 |
| 문턱 · 바닥 | 순번 `99` 를 내며 알림 · 다음은 거절 |
| 진입 파일 둘 | 다른 진입 파일의 표에만 있는 분류도 받는다 |
| 끈 project | `--category` 는 거절 · 없으면 종전대로 · 모르는 설정값은 끈 것 |

알림은 이름으로 단언한다(`message_head`) — 사전에 문장이 들어가기 전에는 이름이, 들어간 뒤에는 문장 머리가 나온다.

## 변경이력

- **2026-12-10 (닫기)** — 들이기와 함께 닫았다 — 완료 870차(Claude Opus 5.5).

- **2026-12-10** — 열었다(코드 층) — 대기열 `Q-554`(조정자 «Q-554 SDD 승인» · 사람 «둘 다 권고대로»). Claude (Opus 5.5).
