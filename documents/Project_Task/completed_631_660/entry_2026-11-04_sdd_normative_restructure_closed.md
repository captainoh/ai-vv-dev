---
type: completed_entry
updated: 2026-11-04
status: reviewed
tag: t266921165951
---

# 660차 · 2026-11-04 — `SDD` 가 «규범» 만 담게 규격 · 사슬 · 도구 · skill 을 바꾸고 판 `v8.279` 로 올렸다

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **구간** | [631~660차](../completed_631_660.md)<!--r877124757733--> — 색인은 그 문서가 갖는다 |
| **경위** | [결과 보고](../../Works/sdd_normative_restructure/walkthrough.md)<!--r370411939454--> · [계획](../../Works/sdd_normative_restructure/work_plan.md)<!--r599674560721--> · 결정 기록 [ADR-DS-0031](../../documentation_system/Decisions/ADR-DS-0031_sdd_normative_only.md)<!--r119036294950--> |
| **앞 작업** | [659차](entry_2026-11-04_sdd_normative_criteria.md)<!--r837232444189--> — 그 기준안을 규격에 들였다 |
| **성격** | **누적** — 그때의 사실이다. 고치지 않는다(작업 원칙 [WP-21]<!--r476959438020-->) |

---

## 무엇을 했나

**이 저장소 몫(계획서 5절의 0 ~ F)을 닫았다** — 시범(`triangle_game`)과 나머지 저장소 개편은 남았다.

| 층 | 무엇 |
|---|---|
| 규격 | 판정선 · 칸(«코드 자리» 없앰 · «미정» 신설) · 규범과 서술을 가르는 기준 · 박제 지도 · 새 필드 `basis_commit` · `covers` · «미정» 목록 · 새 type `code_map_index` — 판 `v8.279` |
| 사슬 | 운용 `OC-0042` · `OC-0043` → 요구 `SR-185` · `SR-186` · `SR-187`(경계) → 설계 `DD-DS-33` · `DD-DS-34` |
| 도구 | `gen_code_map_index.py` · `gen_undecided.py` · `gen_common.undecided_section` · `check_all` 17 · 18 |
| skill | `doc-sdd` §11 박제 지도 만들기 · §12 규범 확인 회차 · 판정 사례집 · 표면 물음 `S2` · `S3` 거둠 |

| 넘긴 것 | 어디로 |
|---|---|
| `triangle_game` 시범 | 그 저장소의 작업자 AI 세션 — 그쪽 Phase 01 |
| 시범의 되먹임을 규격에 들이는 일 | 대기열 `Q-359` |
| 이 저장소의 `SDD` 개편 | 대기열 `Q-358` |
| 다른 저장소의 개편 | 조정자 AI 세션이 저장소별로 넘긴다 |
