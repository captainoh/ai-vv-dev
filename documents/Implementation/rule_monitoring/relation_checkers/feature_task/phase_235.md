---
type: phase
updated: 2026-11-14
status: closed
tag: t344495083498
---

## Phase 235 — 신선도 «근거 하나로 모아 찍기» — `--source <근거> --all-users` (2026-11-14)

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **상위** | [계획서](../feature_plan.md)<!--r391690730822--> · 앞 Phase [234](phase_234.md)<!--r336724388657--> · [Q-365 계획서](../../../../Works/staleness_bulk_stamp_q365/work_plan.md)<!--r168187820341--> |
| **대기열** | `Q-365` — 사람이 첫 병렬 시범으로 열었다 · 이 Phase 번호는 조정자의 번호 장부가 발급했다(`Phase-rule_monitoring.relation_checkers-235`) |
| **이행** | 감시 설계 [DD-RM-06]<!--r317732756789--> 의 `--source` 표 — 모아 찍기 행과 규범 다섯 |
| **변경 대상** | `scripts/check_doc_staleness.py`(`stamp_all_users` · `_stale_pair` · `--all-users`) · `tests/test_doc_staleness.py`(`AllUsersStamp` 6건) · `skills/doc-work/references/staleness_update.md` · `skills/doc-trace/SKILL.md` · `documents/Guide/system_internals.md` |
| **상태** | 닫았다(2026-11-14) — 완료 714차 · 판 그대로 |
| **작성자** | Claude (Opus 5.5) · 작업자 AI 세션 `aas-worker-20261113-7` |

### 조정 기록

조정 기록은 [진척](../../../../Works/staleness_bulk_stamp_q365/work_task.md)<!--r774394499731--> 이 갖는다.

### 1. 무엇을 했나

- `--source <근거> --all-users` — `--file` 없이 그 근거를 `source:` 로 둔 문서 전부의 (문서 · 그 근거) 쌍.
  - `--update` 없이는 미리보기 — 쌍 수 · 문서마다 «다른 근거도 바뀜(찍지 않는다)».
  - `--update` 와 함께면 그 근거의 쌍만 기준선에 갈아 끼우고 고아 키를 걷는다 · 찍은 쌍을 다 나열한다(상한 없음).
  - 그 근거를 둔 문서가 없으면 거절(종료 코드 2) · 생성물은 찍지 않고 «다시 짓는다» 로 알린다.
  - `--file` · `--all-roots` · `--who-uses` 와 섞으면 거절 · `--source` 단독은 종전대로 거절하되 `--all-users` 를 가리킨다.
- 판을 올리지 않는다 — [판올림판정]<!--r822839541044--> 네 갈래가 «아니오» 다(새 검사 · 새 설정 열쇠 · 규격 밖이 된 표기 · 옮긴 자리 없음). 따르는 저장소는 같은 도구를 부르므로 표지 하나가 늘 뿐이다 — 들이기 때 다시 본다.
- 시험 6건 — 미리보기는 안 찍는다 · 다른 근거 표시 · 그 근거의 쌍만 찍고 다른 근거 · 남의 문서는 그대로 · 모르는 근거 거절 · 섞기 거절 · 단독 거절 문구.

## 변경이력

- **2026-11-14 (닫음)** — 닫았다 — 들이기(첫 병렬 시범의 첫째) · 판 그대로 · 완료 714차.
- **2026-11-14** — 열었다 — 작업 단계(첫 병렬 시범).
