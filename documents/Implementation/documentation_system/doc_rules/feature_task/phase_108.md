---
type: phase
updated: 2026-08-18
status: closed
tag: t342484763575
---

## Phase 108 — Phase 번호 공간을 규격에 넣었다 ✅ (2026-08-18)

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **변경 대상** | `체계 §4.12.3` — 「자리」 표 · 근거 노트 · 짝 문서 §3.14 (`v8.81`) |
| **계기** | 조율형 [`rule_monitoring_unit_dissolution`](../../../../Works/rule_monitoring_unit_dissolution/work_plan.md)<!--r199106827126--> — **Phase A** |

- [x] 「자리」 표에 **번호 공간** 행 — `NN` 은 그 Feature 안에서 유일하다
- [x] 인용은 Feature 를 밝힌다 — `spec_layer Phase 88` 꼴(작업 원칙 [WP-29]<!--r890902799592-->)
- [x] **왜 Feature 별인가** 근거 노트 — 실측·전역 방식을 버린 이유·소급 안 함
- [x] 곁들여 짝 문서 §3.14 의 `changelog_entry` 예시 `status` 를 `reviewed` 로

**전역 방식을 버린 근거는 되살리는 비용이다.** 이미 28·63·64·83~86 이 건너뛰어 있어
전수 재매김이 필요한데, 그러면 **밖에서 그 번호로 인용한 글이 전부 어긋난다.**
Feature 별은 지금 실물의 다수가 이미 쓰는 방식이라 소급이 없다.

**기계 검사는 두지 않았다.** 유일성은 폴더별로 셀 수(count) 있으나
「인용에 Feature 를 밝혔는가」는 정규식으로 가르지 못한다 — `검사 R1` 이 표지에서 만난 벽과 같다.
