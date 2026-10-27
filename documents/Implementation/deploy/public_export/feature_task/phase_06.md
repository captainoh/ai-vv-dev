---
type: phase
updated: 2026-10-27
status: draft
tag: t855373535219
---

## Phase 6 — 1겹 검증 `--verify` — 받은 그대로 이 장치에서 돈다

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **상위** | [계획서](../feature_plan.md)<!--r842516628623--> — [DD-TM-07]<!--r284570143940--> · [SDD_deploy §14.7]<!--r153899241775--> |
| **지킬 요구** | [SR-139]<!--r473781334833--> — 공개본은 받은 그대로 설치되고 검사와 시험이 돈다 |
| **경위** | [public_release 진척](../../../../Works/public_release/work_task.md)<!--r917204758454--> «차례 19» 의 3 · [ADR-0043](../../../../Decisions/0043_release_verification_tiers.md)<!--r860753275525--> — 1겹은 매 릴리스 |

### 앞서 한 것 — 왜 빈 가상환경인가 (2026-10-27)

새 clone 검사(«새 clone 어긋남» 정비)는 통과했는데, 그 검사도 **이 장치의 전역 Python** 으로 돌았다.
검사기 · 시험이 쓰는 `PyYAML` · `pytest` 가 설치 안내에 빠져 있었고, 전역에 깔려 있어 아무 검사도 몰랐다.
**격리 폴더가 홈을 걷듯, 빈 가상환경이 «이 장치에 쌓인 패키지» 를 걷는다.**

### 할 것

- [ ] 시험 먼저 — 작은 가짜 원격으로: 실제 홈(`USERPROFILE` · `HOME`)이 바뀌지 않는다 · 안내에 없는 패키지를 쓰면 실패로 잡힌다 · 관문과 같은 꼴로 결과를 낸다.
- [ ] `--verify` — 스테이징 원격을 새로 clone → 격리 폴더에서 `install.ps1` · `-Validate` · `bootstrap_profile.ps1`(임시 작업공간) → 빈 가상환경에 안내의 패키지만 깔고 `check_all` · 전체 시험.
- [ ] 실제 스테이징(`ai-vv-dev`)으로 한 번 — public_release 차례 19 의 3.
- [ ] 안내(`Guide/public_export.md`)에 `--verify` 를 적는다.
