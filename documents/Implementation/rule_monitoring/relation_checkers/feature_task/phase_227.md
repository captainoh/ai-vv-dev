---
type: phase
updated: 2026-09-26
status: closed
tag: t639982190143
---

# Phase 227 — 신선도 보고가 «이번 변경이 근거를 바꾼 쌍» 을 가려 보인다 ✅ (2026-09-26)

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **상위** | [계획서](../feature_plan.md)<!--r391690730822--> · 설계 [DD-RM-06]<!--r317732756789--> — SDD_RM §4.2 「«내 것» — 이번 변경이 근거를 바꾼 쌍」 |
| **변경 대상** | `scripts/check_doc_staleness.py` — `run()` · `_print_report()` · 새 함수 둘 · `scripts/check_all.py` 끝 안내문 · `tests/test_doc_staleness.py` |
| **조율** | [`stale_ownership`](../../../../Works/stale_ownership/work_plan.md)<!--r144463480978--> 단계 2 |

---

## 무엇이 문제인가

`--file` 의 *«읽은 것만 찍는다»* 가 «내 문서만» 으로 읽혀, 근거를 바꾼 세션이 그 근거에 매달린 **남의 문서**를 판정하지 않고 남겼다
(2회차 쓸이 · 근거 변경 커밋 12개 중 8개). 마감 때 목록을 봐도 **남의 것과 섞여 제 것이 안 보였다.**
`check_all` 끝 안내문은 오히려 **전량 `--update`** 를 권했다.

## 무엇을 하나

| 무엇 | 어디 |
|---|---|
| 이번 변경이 바꾼 파일을 **그 문서 루트 기준**으로 구한다 — 계약 엔진의 `changed_files()` 를 import 하고 루트 앞머리를 벗긴다 | 새 함수 `changed_sources()` |
| 그 근거가 바뀐 파일이거나(폴더면) 그 안에 바뀐 파일이 있나 | 새 함수 `_is_changed()` |
| STALE 줄에 «이번 변경» 표시 · 요약 한 줄 · JSON 목록 `stale_changed` | `run()` · `_print_report()` |
| git 을 못 쓰면 표시 없이 종전대로 | `changed_sources()` 가 `None` |
| 끝 안내문 — `--file <문서> --source <근거> --update` | `check_all.py` |

**판정과 종료 코드는 그대로다.** 표시는 사람이 제 것을 가려 보게 할 뿐이다.

## 시험

| # | 무엇 | 기대 |
|---|---|---|
| V1 | 근거를 고치고 커밋하지 않았다 | 그 쌍이 `stale_changed` 에 든다 |
| V2 | 근거를 고치고 **커밋했다**(이번 변경 밖) | STALE 이지만 `stale_changed` 에 **안 든다** |
| V3 | 폴더 근거 — 폴더 안 파일을 고쳤다 | 든다 |
| V4 | git 저장소가 아니다 | 키가 없다 — 종전 보고와 같다 |
| V5 | 하위 문서 루트(`--all-roots`) | 그 루트 기준 경로로 맞춰 든다 |

## 결과 (2026-09-26)

- 시험 V1~V5 와 보고 문구 시험이 섰다 — `tests/test_doc_staleness.py` **24 통과**(새 시험 6).
- **첫 실물 발화가 이 변경 자신이었다** — 검사기 · `check_all` 을 고치자 STALE **11쌍**이 떴고 **전부 ◆** 였다.
  새 규칙대로 이 변경에서 다 판정했다 — 고친 곳 넷(이 계획서 · `Guide/adopt_in_new_workspace` · `Guide/system_internals` · `Integration_Test` IT-22) · «몫 아님» 넷(진입점 지도 · `doc_checker` 계획서 · 경로 무결성 설계 · 시험 설계) · 설계 자신 하나.
- **`Guide/adopt_in_new_workspace` 도 전량 `--update` 를 권하고 있었다** — 첫 기준선이라 거기서는 맞다. «그 뒤로는 읽은 쌍만» 한 줄을 더했다.

> **이 문서가 쓰는 기호**: ✅ **끝남** · ◆ 는 보고의 «내 것» 표시
