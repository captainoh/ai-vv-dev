---
type: phase
updated: 2026-09-13
status: closed
tag: t505865785949
---

## Phase 157 — 평문 절 참조를 «새로 쓴 줄» 만 되먹인다 (2026-09-13)

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **변경 대상** | `hooks/doc_check_notice.py` — `committed_lines()` · `new_line_refs()` · `REF_CODES` · `scripts/check_docs.py` `run_one()` · `tests/test_hook_h2_plain_refs.py` |
| **상위** | [DD-RM-50]<!--r247489389278--> |
| **조율** | [`section_ref_alerts`](../../../../Works/section_ref_alerts/work_plan.md)<!--r549355537802--> 단계 F |
| **대기열** | `Q-248` |

---

## 무엇을 만들었나

| 자리 | 무엇 |
|---|---|
| `run_one()` | `검사 D22` 를 넣었다 — 종전에는 저장소 전체 검사에서만 돌았다 |
| `hook H2` | `R2`·`D22` 가운데 **새로 쓴 줄**에 걸린 것만 되먹인다 |
| «새로 쓴 줄» | 커밋된 판(`git show HEAD:./경로`)에 같은 글자의 줄이 없는 줄 · 추적되지 않는 파일은 전부 |
| git 이 모른다 | **되먹이지 않는다** — 줄 전부를 새것으로 치면 누적이 쏟아진다 |

**전제를 먼저 밟았다** — 오탐률을 단계 E 에서 쟀다(표본 114 · 약 14%, 그 절반 가까이가 표지를 빠뜨린 진짜 결함).

## 잰 것 (2026-09-13)

| 무엇 | 값 |
|---|---|
| 편집 한 번당 hook 전체 | 약 1.05~1.08초(`052_reference` · `SyRS`) |
| 그 가운데 `D22` | 0.01초 이하 |
| 그 가운데 `git show` | 약 0.05초 |
| 커밋된 문서를 건드렸을 때 | **아무것도 안 뜬다** — 옛 평문은 커밋된 판에 있다 |

## 시험

`tests/test_hook_h2_plain_refs.py` 여덟 — 새 줄만 · 옮긴 줄은 아니다 · git 이 모르면 없음 · 다른 코드는 안 건드림 ·
저장소 밖은 None · 추적 안 됨은 빈 집합 · HEAD 에서 온다 · `run_one` 이 `D22` 를 낸다.
