---
type: phase
updated: 2026-12-01
status: draft
tag: t902078697625
---

## Phase 305 — skill 자리표의 둘째 풀이 · `doc-adopt` 의 두 줄 채택 게이트 (2026-12-01 ~)

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **상위** | [계획서](../feature_plan.md)<!--r682138365086--> · 조율 [묶음 가 계획서](../../../../Works/plugin_two_line_adoption/work_plan.md)<!--r678997257551--> — 대기열 `Q-538` |
| **대기열** | `Q-538 의 일부` |
| **이행** | 설계 [DD-SK-20]<!--r233496784526--> · 요구 [SR-249]<!--r749307026202--> · 결정 [ADR-0047](../../../../Decisions/0047_plugin_install_spec_root.md)<!--r585021706765--> |
| **변경 대상** | `skills/README.md`(자리표 줄) · `skills/doc-adopt/SKILL.md`([doc-adopt §0]<!--r322428296055--> G0 · [doc-adopt §2]<!--r316137370207--> 표 한 행) · `documents/Implementation/skills/doc_procedure/feature_plan.md`(`implements`) |
| **상태** | 열림 — skill 을 고쳤다 · 시험 회차에서 marketplace 사본의 «Base directory» 줄을 확인하고 닫는다 |
| **작성자** | Claude (Opus 5.5) · 작업자 AI 세션 `aas-worker-20261201` |

### 조정 기록

조정 기록과 사람의 결정은 조율의 [진척](../../../../Works/plugin_two_line_adoption/work_task.md)<!--r269497028730--> 이 갖는다.

### 무엇이 문제인가 — 고치기 전에 적는다

- skill 열일곱과 부속 여섯이 스크립트를 `python <ai_agent_skills>/scripts/…` 로 부르고, 자리표는 «작업공간의 규격 저장소» 로만 풀렸다 — 두 줄로만 깐 Claude 세션에는 그 저장소가 없다.
- `doc-adopt` 의 G1 은 설치기가 심는 표지를, G2 는 작업공간의 규격 저장소를 봐서 두 줄 길을 늘 설치기 · 링크로 보냈다.

### 할 것

1. 설계 — [DD-SK-20]<!--r233496784526--> → 멈춤 «SDD 승인»(사람) — 끝(`8f9a6b7b`).
2. skill — 자리표 줄(`skills/README.md`) · `doc-adopt` 에 G0 «두 줄 채택»(가르는 법 · 자리 · 빠진 것 알림 · 사본은 고치지 않음) · G2 표 한 행 · 계획서 `implements`.
3. 들이기 전 `install/sync_all.ps1`(원래 작업 폴더 · Antigravity copy 사본).
4. 시험 회차 — marketplace 사본의 skill 본문 앞 «Base directory» 줄이 서는지. 서지 않으면 hook 보조(계획 물음 1 (가))를 조정자 AI 세션에게 올린다.

### 한 것 — 2026-12-01

| 할 것 | 무엇을 했나 |
|---|---|
| 2 | `skills/README.md` 에 자리표 풀이 세 줄([DD-SK-20]<!--r233496784526--> 가리킴) · `doc-adopt` [doc-adopt §0]<!--r322428296055--> 게이트 그림에 G0 · «두 줄 채택» 단락 · 절 제목 «게이트 셋» → «게이트» · [doc-adopt §2]<!--r316137370207--> 표 한 행 · 계획서 `implements` 에 `DD-SK-20` |

## 변경이력

- **2026-12-01** — 열었다 — 번호는 장부(조정자 AI 세션)(Claude Opus 5.5).
