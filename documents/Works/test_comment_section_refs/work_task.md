---
type: work_task
updated: 2026-09-15
status: closed
tag: t974063334843
---

# 진척 — 시험 파일 주석의 절 참조 알림

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **현재 단계** | **끝남** — 결과는 [walkthrough.md](walkthrough.md)<!--r187751552885--> |
| **다음 작업** | 없음 |
| **차단 요소** | 없음 |

## 단계

- [x] A — 착수 3종 · 대기열 «진행 중» · 다른 세션 작업 확인(작업 트리 깨끗 · 마지막 커밋 `Q-167` 마감)
- [x] B — `SyRS` [SR-60]<!--r482523573845--> 본문 한 줄 · 검증 한 줄 고침 · [SR-118]<!--r253011835071--> 본문 한 줄 — 검토 통과
- [x] C — `SDD` [SDD_RM §20.4.1]<!--r408728618760--> 시험 폴더 주석에 `R3` 만 · 시험 폴더 목록 `test_dirs` 한 곳(R3·R4·R6) · `hook H2` 표 · 설정 표 · 새 설계 ID 없음 — 검토 통과
- [x] D — 재현 시험 12 실패 · 대조군 15 통과(새 `test_check_r3_test_dirs.py` · `test_hook_h2_source.py`) — 옛 시험 셋(`tests/` 는 조용 · hook 이 시험 폴더를 안 받는다)을 요구대로 뒤집었다. hook 이 새로 쓴 줄을 `§` 로만 골라 숨은번호만 든 줄을 놓치던 것(앞 작업의 빈틈)도 재현에 넣었다
- [x] E — 검사기 [`doc_checker` Phase 233](../../Implementation/rule_monitoring/doc_checker/feature_task/phase_233.md)<!--r732019242715--> — 구현 중 `triangle_game` `R4` 0 → 330 이 드러나 설계에 «소스 폴더에 소스가 없으면 시험 폴더만으로 `R4` 를 열지 않는다» 를 더한 뒤 코드를 맞췄다 · 시험 주석 5곳을 지금 절로 고치고 숨은번호를 붙였다 · 다섯 문서 루트 코드별 수 전후 같음
- [x] E2 — hook [`hooks` Phase 160](../../Implementation/rule_monitoring/hooks/feature_task/phase_160.md)<!--r510250168722--> — 시험 파일은 `R3` 만 · 주석만 · 숨은번호만 든 새 줄도 읽는다
- [x] F — 규격 [`doc_rules` Phase 169](../../Implementation/documentation_system/doc_rules/feature_task/phase_169.md)<!--r224852650287-->(`R3` 행 · 안내서 둘) · skill [`doc_procedure` Phase 206](../../Implementation/skills/doc_procedure/feature_task/phase_206.md)<!--r824638403000-->(`doc-verify`) — 본문 판 표기는 G 가 정한다
- [x] G — 판 `v8.223` — 판정: «검사가 새로 울 수 있다» · «쓸 수 있는 것이 늘었다» 가 예(사용자 결정) · 변경로그 · 설정 열쇠 · 본문 판 표기 · 용어집 낱말 하나 · 이행표 줄
- [x] H — walkthrough · 계획서 결과 · feature_plan 변경이력 넷 · 새 STALE 다섯 쌍의 서술을 맞추고 그 쌍만 찍었다 · 완료 534차(닻 승계)

## 변경이력

- **2026-09-15 (2차)** — 마감.

- **2026-09-15** — 신설.
