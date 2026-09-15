---
type: work_task
updated: 2026-09-15
status: draft
tag: t210176891966
---

# 진척 — 소스 숨은번호 해소 알림 · 파일 단위 닻 자리

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **현재 단계** | G — 판 올림 판정 대기 |
| **다음 작업** | G — 판정에 따라 `v8.222` 를 내거나 «안 올린다» 를 적는다 |
| **차단 요소** | 판 올림 판정 |

## 단계

- [x] A — 착수 3종 · 대기열 «진행 중» · 다른 세션 작업 확인(작업 트리 깨끗 · 마지막 커밋 `Q-261` 등록)
- [x] B — `SyRS` [SR-60]<!--r482523573845--> 본문 한 줄 · 검증 한 줄 · [SR-64]<!--r640388215771--> 검증 한 줄 — 검토 통과
- [x] C — `SDD` [SDD_RM §20.3.1]<!--r244029596230--> 안 풀리는 숨은번호 · [SDD_RM §13.3.1]<!--r196456795896--> 파일 닻 자리 · 새 설계 ID 없음 — 검토 통과
- [x] D — 재현 시험 9 실패 · 대조군 25 통과(`test_check_r3.py` · 새 `test_anchor_file_entry.py`) — 옛 시험 «이 루트에서 못 푼 숨은번호는 조용» 을 요구대로 뒤집었다. 실패 까닭은 전부 기능 부재(빈 결과 · `D37` · 코드에 적힌 폴더)
- [x] E — 검사기 [`doc_checker` Phase 232](../../Implementation/rule_monitoring/doc_checker/feature_task/phase_232.md)<!--r656814452828--> — 시험 34 통과 · 회귀 1779 통과 · 전후 대조 `md_to_video` `R3` 0 → 1 말고 다섯 루트 코드별 수 같음 · `SDD` 의 빈틈 서술 둘을 «고쳤다» 로 바꿨다
- [x] E2 — 태그 도구 [`gen_tags` Phase 43](../../Implementation/tag_tool/gen_tags/feature_task/phase_43.md)<!--r445389358413--> — `scan()` 이 같은 함수로 칸을 읽는다
- [x] F — 규격 [`doc_rules` Phase 168](../../Implementation/documentation_system/doc_rules/feature_task/phase_168.md)<!--r847299619941-->(`R3` 행 · 닻 자리 인용 블록 · 안내서 설정 표) · skill [`doc_procedure` Phase 205](../../Implementation/skills/doc_procedure/feature_task/phase_205.md)<!--r712947423806-->(`doc-verify` · `doc-work`) — 본문 판 표기는 G 가 정한다
- [ ] G — 판 올림 `v8.222`
- [ ] H — 마감

## 변경이력

- **2026-09-15** — 신설.
