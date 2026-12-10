---
type: phase
updated: 2026-12-10
status: closed
tag: t669893976529
---

## Phase 177 — hook 이 검사를 부를 때 그 루트의 문서 언어로 묶는다 (2026-12-10)

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **상위** | [계획서](../feature_plan.md)<!--r281039382772--> · 앞 Phase [176](phase_176.md)<!--r758047247780--> · 조율: [mac_round_20261210_fixes 계획서](../../../../Works/mac_round_20261210_fixes/work_plan.md)<!--r522437342963--> 4.2 · 5 절 · 설계 [DD-RM-91]<!--r358318052856--> «문서 언어를 읽는 차례» |
| **지킬 요구** | 요구는 그대로다 — 설계 [DD-RM-91]<!--r358318052856--> 의 규범을 hook 이 못 지킨 것을 고친다 · 시험 계획 [IT-49]<!--r640883089997--> 에 hook 경로를 더했다(`92f352866`) |
| **변경 대상** | `hooks/doc_check_notice.py` · `hooks/session_close_notice.py` · `tests/test_hook_doc_language.py` · 이 파일 · 진입점 색인 |
| **상태** | **닫았다**(2026-12-10) — 완료 873차 · 판 그대로 |
| **작성자** | Claude (Opus 5.5) · 작업자 AI 세션 `aas-worker-20261210-5` |

---

### 조정 기록

조정 기록은 [진척](../../../../Works/mac_round_20261210_fixes/work_task.md)<!--r934112868200--> 이 갖는다.

### 무엇을 하나 — 코드를 쓰기 전에 적는다(2026-12-10)

- Mac 회차(2026-12-10) 지적 `R1` — 문서 언어를 `en` 으로 정한 저장소에서 편집마다 `hook H2` 가 `W14` · `L2` · `D12` 거짓 지적을 냈다. 같은 문서의 전체 검사는 안 낸다.
- 원인: 구조 낱말 정규식은 `check_docs` 를 import 할 때 한국어로 지어지고, 검사기 진입 `bind_languages` 가 그 루트의 언어로 다시 짓는다 — hook 은 표시 언어 `DL.bind` 만 불렀다.
- 같은 원인이 `hook H8` · `hook H9`(`session_close_notice.py`)에도 있다 — 그 둘도 `check_docs` 를 import 해 저장소 단위 검사를 돈다.
- 고칠 길: 두 hook 이 검사 «전» 에 그 루트로 `bind_languages` 를 부른다 — 새 함수를 만들지 않는다.

### 무엇을 바꿨나

- `hooks/doc_check_notice.py` — `bind_languages` 를 import 해 `bind_root_languages(root)` 로 감싼다(실패해도 hook 을 막지 않는다) · 문서 갈래는 `find_root` 뒤, 소스 갈래는 `find_source_root` 뒤에 부른다.
- `hooks/session_close_notice.py` — `queue_regressions`(`hook H8`) · `repo_regressions`(`hook H9`)가 검사 앞에 `C.bind_languages(root)` 를 부른다.

### 시험

- `tests/test_hook_doc_language.py` — 영어 · 한국어로 정한 임시 project 에 seed 하고 기준선을 찍은 뒤, 모듈 상태를 import 직후(한국어)로 되돌려 hook 을 부른다.
  - `hook H2`: 심긴 `OCD` · `glossary.md` 의 지적에 `W14` · `L2` · `D12` 가 없다(영어 · 한국어).
  - `hook H8` · `hook H9`: 기준선보다 «늘었다» 를 내지 않는다.
- 재현: hook 고침을 뺀 채 돌리면 둘이 실패한다 — `hook H2` 가 `000_OCD_proj.md` 에 `L2` · `hook H8` 이 `W8 0 → 1 (+1)` · 고친 뒤 넷 통과(2026-12-10).
  계획서가 «추정» 으로 둔 `hook H8` 쪽 결함이 이것으로 확인됐다.
- 시험이 묶은 언어를 끝나고 되돌린다 — 안 되돌리면 뒤 시험 `test_hook_edition_notice` 가 영어 문장을 받아 실패했다(첫 회귀에서 드러남).

## 변경이력

- **2026-12-10 (2차)** — 닫았다 — 신선도 판정에서 Guide 둘의 호출 순서 그림을 고쳤다 · 계획서 `implements` 에 `DD-RM-91` · 완료 873차(Claude Opus 5.5).

- **2026-12-10** — 열었다 · 코드 · 시험 — 번호는 장부(`Phase-rule_monitoring.hooks-177` · 조정자 전달)(Claude Opus 5.5).
