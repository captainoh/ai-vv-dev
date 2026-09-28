---
type: work_task
updated: 2026-09-28
status: closed
tag: t229328805857
---

# 진척 — 생성물을 다시 써도 파일 닻이 남는다

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **현재 단계** | 종료 (2026-09-28) — 결과는 [walkthrough](walkthrough.md)<!--r229905476959--> |
| **다음 작업** | 없다 — 582차로 닫았다. 남은 것은 walkthrough §4 |
| **차단 요소** | 없음 |
| **계획** | [work_plan.md](work_plan.md)<!--r757288747560--> |

> **층마다 멈춘다**([doc-work §1.3]<!--r194771593753-->) —
> 한 층을 고치면 거기서 사람의 검토를 받은 뒤 다음 층으로 내려간다.

## Phase A — `OCD` 「어긋날 때」

- [x] [OC-0035]<!--r135079368068--> 흐름 2 에 「어긋날 때」 한 갈래 — 새 시나리오를 만들지 않는다(흐름이 같다)
- [x] 「어떤 상황인가」에 2026-09-27 사고 두 줄 · `OCD` 변경이력 한 줄
- [x] 🛑 검토를 받았다 — 다음 단계 승인(2026-09-28)

## Phase B — `SyRS` 요구 신설

- [x] [SR-127]<!--r798796758984--> 을 넓히지 않고 [SR-130]<!--r676400006624--> 을 신설했다 — 이웃 [SR-56]<!--r890533981700--> 과도 가르는 문장을 붙였다
- [x] `§7` 원천 한 줄 · 변경이력 한 줄 · `Traceability.md` §4.1 의 `OC-0035` 행에 이었다
- [x] 신선도 ◆ 넷 판정 — 고칠 것 없음. 단 `Guide/invocation_map.md` 의 `OC-0035` 묶음 이름은 Phase D 뒤에 고친다(아래)
- [x] 🛑 검토를 받았다 — 다음 단계 승인(2026-09-28)

## Phase C — `SDD` 040 설계 항목 신설

- [x] `§3.26` · [DD-DS-29]<!--r149924754519--> — 두 갈래 · 이어받는 값 · 공용 함수 약속 · 공용 저장소 찾는 법 · 대상 밖 · 약점
- [x] [DD-DS-28]<!--r148718067014--> 을 넓히지 않았다 — 쓰는 «때» 와 남기는 «값» 을 갈랐다
- [x] `implements` 에 `SR-130` · `source:` 에 `scripts/gen_common.py` · 변경이력 · `Traceability.md` §4.2 한 줄
- [x] 신선도 ◆ 일곱 판정 — 고칠 것 없음(계획서 둘은 Phase D · E 가 `implements` 를 연다)
- [x] 🛑 검토를 받았다 — 다음 단계 승인(2026-09-28)

> `검사 D25` +1 은 Phase D 가 계획서 `implements` 에 `DD-DS-29` 를 열어 풀렸다.

## Phase D · E — 공용 코드 · 규격

- [x] `doc_rules` Phase 177 — `gen_common.inherited_frontmatter` · 시험 열 · 규격 두 곳 · 용어 한 행 · 판 `v8.240`
- [x] `edition_migration` Phase 5 — `gen_migration_table` 전환 · 날짜만 바뀌던 결함 · 틀 별명과 `--sync-refs` 의 왕복 · 시험 셋
- [x] `Guide/invocation_map.md` 묶음 이름과 묶음 11 한 행 · 틀린 «본보기» 문장 · `Guide/system_internals.md` 파일 지도 한 줄
- [x] `check_all` 전부 통과 — 늘어난 지적 없음(`검사 D12` · `D15` · `D37` 각 1 감소) · 회귀 시험 통과 · STALE 0

## Phase F — 따르는 저장소

- [x] `md_to_video` — `v8.238` · `v8.239`(할 일 없음) · `v8.240`(`update_metrics.py` 이어받기 · 공용 쓰기 · 측정일 행 걷기 · 시험 넷) — 판마다 커밋(AI · 위임 · push 안 함). 그쪽 metrics_generator Phase 4 · 89차
- [x] `triangle_game` — `update_metrics.py` · 용어 수확기. **차단**: 작업 트리에 `pubspec.lock` 미커밋(이 작업이 만든 것 아님) — `--next` 가 깨끗한 트리를 요구한다. 사용자 확인 대기
      → 사용자가 커밋한 뒤 이었다 — 주 루트 `v8.240`(`tools/spec_repo.py` · 생성기 둘 · `Works/generator_head_inherit`) · subtree 둘은 이행 없음. 루트마다 커밋(AI · 위임 · push 안 함)

> **이 작업 밖에서 본 것** — `md_to_video` 의 `검사 D15` +2(2026-09-27 커밋 두 줄의 열쇠 없는 링크) · `검사 R4` +11(환경변수 이름을 코드 심볼로 셈). 판 이행 전부터 있었고 이 작업이 늘리지 않았다.

## 변경이력

- **2026-09-28** — 종료. 완료 이력 582차 · `Q-288` 의 닻을 그 항목이 승계했다.

- **2026-09-28** — 착수.
