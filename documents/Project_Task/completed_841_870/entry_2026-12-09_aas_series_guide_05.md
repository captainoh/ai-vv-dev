---
type: completed_entry
updated: 2026-12-09
status: reviewed
tag: t638081691073
---

# 864차 · 2026-12-09 — aas 세부 주제 5편 guide «문서시스템 동작방식» 을 썼다 — 여러 project · 작업공간에서 문서가 놓이고 기록이 쌓이고 원 저장소로 돌아가는 길 · 판 그대로

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **구간** | [841~870차](../completed_841_870.md)<!--r287439416775--> — 색인은 그 문서가 갖는다 |
| **닫은 칸** | 없다 — 대기열 칸이 아니라 조정자 AI 세션의 지시로 연 일이다 |
| **경위** | [계획서](../../Works/aas_series_guide_05_doc_system_operation/work_plan.md)<!--r481545113420--> · [진척](../../Works/aas_series_guide_05_doc_system_operation/work_task.md)<!--r625439087813-->(조정 기록) · [결과 보고](../../Works/aas_series_guide_05_doc_system_operation/walkthrough.md)<!--r398736683919--> |
| **성격** | **누적** — 그때의 사실이다. 고치지 않는다(작업 원칙 [WP-21]<!--r476959438020-->) |

---

**물음**: 한 규격을 여러 project · 작업공간이 함께 쓸 때 문서는 어디에 놓이고, 작업 이력은 어떻게 쌓이고, 흡수한 module 의 원 저장소로는 무엇이 돌아가나 — 사람의 PPT 5편을 aas 원본으로 풀 수 있나.

**답**: [`05_doc_system_operation.md`](../../Analysis/aas_series/05_doc_system_operation.md)<!--r260701334303--> 를 썼다(날짜 스냅샷 · 10 절 · 글 그림 일곱).

- PPT 16쪽을 쪽마다 규격 절 · skill 에 짝지었고, 다른 자리 열셋은 권고대로 썼다.
- 가장 무게 있는 차이는 `Tag_external.md` 다 — 원 저장소로 가는 파일이 아니라 각 기계의 미추적 캐시이고, 따라가는 것은 module 아래 `Tag.md` 와 생성기가 발췌한 `module_task` 다.
- **사람의 원문**(조정자 전달): «주제 5 시작» · «차이 판정 5 권고대로» · «가이드 5 승인».
- **사슬** — 고치지 않았다. 설명 문서 하나와 작업 문서뿐이다.

| 무엇 | 값 |
|---|---|
| 커밋 | `27c823c3`(guide) · 닫기 커밋 |
| 판 | 그대로 — 규격 본문 · 검사기 · hook · skill · plugin 코드를 고치지 않았다 |
| 남은 것 | 대기열 후보 없음 · 6편(병렬 진행)은 다음 편 · 영상은 `md_to_video` 쪽 몫 |
| 병렬 | 아니다 — 떼어 낸 작업 폴더의 가지 `aas-worker-20261206` · 작업자 하나 |
