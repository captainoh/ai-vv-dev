---
type: phase
updated: 2026-11-11
status: closed
tag: t204796682053
---

## Phase 164 — 문서 체계 밖에서는 hook 이 아무것도 하지 않는다 (2026-11-11)

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **상위** | [계획서](../feature_plan.md)<!--r281039382772--> · 설계 [DD-RM-68]<!--r529845604762--> · 앞 Phase [163](phase_163.md)<!--r244142134012--> |
| **조율** | [Q-370 진척](../../../../Works/repo_session_plugin_scope/work_task.md)<!--r201572661529--> «단계 5» |
| **변경 대상** | `hooks/harness.py`(`doc_system_root`) · `hooks/session_handoff_notice.py` · `hooks/doc_check_notice.py` · `hooks/session_close_notice.py` · `hooks/surface_check_notice.py` · `scripts/check_answer.py` · 시험 넷 고침 · 시험 `tests/test_hook_marker_gate.py` 신설 |
| **상태** | **닫았다**(2026-11-11) — 구현 승인(위임) · `2e12e8b2` · 판 `v8.289` |

---

### 무엇을 바꿨나

- [x] `harness.doc_system_root()` — 위로 올라가며 처음 만나는 표지(`.doccheck.json`)의 폴더 · 없으면 `None`. 흡수한 module 은 품은 저장소의 표지를 받는다
- [x] `H1` — 작업 폴더가 체계 밖이면 끊긴 링크 환기보다 먼저 침묵한다
- [x] `H2` — 고친 파일이 체계 밖이면 침묵한다(문서 · 소스 갈래 모두)
- [x] `H3` · `H4` · `H7` ~ `H9` · `H11` — 고친 파일을 체계 안 것만 남겨 판정한다 · 남은 것이 없고 작업 폴더도 밖이면 끝 · 전사를 못 읽은 알림도 작업 폴더가 밖이면 내지 않는다
- [x] `H5` — hook 으로 불렸을 때만 문턱을 묻고, 밖이면 재지도 기록하지도 않는다(손으로 부른 회차는 그대로)
- [x] `H10` — `documents/` 이름에 더해 표지를 묻는다
- [x] 시험 — 표지 없는 임시 저장소로 hook 을 끝까지 돌리던 시험 넷(22 경우)에 표지를 두었다 · `TempRepo(marked=True)` · 신설 `IT-36`(밖에서 hook 여섯이 종료 0 · 출력 0 · 새 파일 0 · 대조로 표지를 두면 `H2` · `H3` · `H10` 이 운다)

### 겪은 것

- 대조 시험이 처음엔 조용했다 — 안 올린 폴더는 `git status` 에 폴더 한 줄로만 나와 `H10` 이 사슬 문서를 못 봤고, `H3` 는 시스템 임시 폴더 아래 경로를 작업 산출물이 아니라고 센다. 시험 재료의 꼴을 고쳤다(코드는 그대로).

### 판

판 판정은 계획서 단계 6 이 한 번에 한다.

> **이 문서가 쓰는 기호**: 체크 칸 `[x]` 는 **끝남**
