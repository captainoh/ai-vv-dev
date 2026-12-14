---
type: work_plan
updated: 2026-12-14
status: closed
tag: t533666866692
---

# 주기 검토 값을 `.doccheck.json` 열쇠에 두고 hook 이 «주기 회차 차례» 를 알리게 한다 — 계획

> **한 줄 요약** — 매 턴 표면 검토를 멈춘 저장소의 주기 검토 값(주기 · 시작일 · 문턱 X · 최소 줄 수 N)은 지금 대기열 행 글에만 있어 기계가 못 읽는다.
> 그 값을 멈춤 열쇠 `surface_review_pause` 안의 자리로 옮기고, `hook H10` 이 매 턴 «주기 회차 차례» 와 «값을 정할 차례» 를 알리게 한다.
> 판을 하나 올리고, 이행표에 «따르는 저장소는 열쇠의 자리만 넣는다(값은 넣지 않는다)» 를 적는다.

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **대기열** | 없다 — 사람의 지시로 바로 연다(2026-12-14 · 아래 «승인») · 이 저장소의 주기 검토 · 재판정 대기열 행은 이 일이 걷지 않는다(값이 열쇠로 옮겨 간 «뒤» 에 걷는다 · 번호는 완료 898차가 적는다) |
| **승인** | 사람(2026-12-14 · 조정자 창) «Q-602·603 걷기 : 가 진행 · A1 거둠 · 나-1과 나-2 를 바로 진행하는 것으로 한다.» · 사슬 층마다 «나-1 <층> 승인» 을 사람이 한다 — `Q-601` 위임 밖이다 |
| **변경 대상** | `OCD` [OC-0050]<!--r417273418207--> · 감시 설계 [DD-RM-17]<!--r286005509756--> «저장소가 매 턴 검토를 멈추면» 절 · 시험 계획 [IT-14]<!--r758968735371--> · `SyRS` 는 새 요구를 «신설» 한다(4 절 — [SR-267]<!--r948615466271--> 는 고치지 않는다) · 파일 전수는 2 절 표 · 이 폴더 셋 · `documents/Project_Task.md` «진행 중» 한 줄 · 구현 층 몫으로 `documents/Guide/invocation_map.md`(Stop hook 두 행) · 구현 층 몫으로 `documents/Guide/system_internals.md`(«발화 조건» 표 `H10` 행 — 계획 밖에서 짚혀 물었고 사람이 더했다: «나-1 들이기 승인 · system_internals 더함») · 구현 층 몫으로 STALE 판정 — `documents/Implementation/rule_monitoring/{hooks,regression_tests,spec_layer,surface_checker}/feature_plan.md`(읽고 판정 · 대개 기준선만 · 사람의 답 «2 구현 층에서») |
| **상위** | 없다 — 요구 · 설계 문서를 «고치는» 일이라 «변경 대상» 이 받는다([doc-work §1.5]<!--r402430726297--> 차례 1) |
| **사슬 항목** | `OC-0050`(고침) · 새 요구 `SR-271`(후보) · `DD-RM-17`(고침) · `IT-14`(고침) |
| **판 올림 예측** | 올린다 — `v8.349` · 이행 있음(7 절) |
| **검사 무게** | 회귀 — `tests/test_surface_hook.py` · 메시지 사전 짝 시험 · 끝에 전체 `pytest` 를 뒤에서 |
| **작업 폴더** | 떼어 낸 작업 폴더 `<data>\0.spec_worktrees\aas-worker-20261214-4` · 가지 `aas-worker-20261214-4` · 바탕 `0d21d27bc`(앞 걸음 (가) 를 들인 `main`) · 판 `v8.348` · 병렬 가지가 아니다 |
| **자리 판정** | `doc-place` 1-b단계 — 끝나면 이 일은 닫힌다(열쇠와 환기가 서면 더 고칠 것이 없다) → `Works/<issue>/` · 같은 줄기 `Q-600` 도 `Works/` 였다 |
| **진척** | [work_task.md](work_task.md)<!--r571281058355--> · 결과는 [walkthrough](walkthrough.md)<!--r127762897624--> |
| **작성** | 2026-12-14 · Claude Opus 5.5(작업자 AI 세션 aas-worker-20261214-4) |

---

## 1. 왜

- 사람의 원문(2026-12-14 · 조정자 창) 1) «Q-602 과 Q-603 은 실행하지 않는다로 되어 있는데, 예정항목에 있는 것이 적절한지 의문이 됨. 검사기에 의해서 저장소별로 환기시키는 것이 더 적절해 보임. 이에 대해서 적절성을 분석해줘.»
- 이미 있는 환기: 끝 날(`until`)이 지나면 `hook H10` 이 «다시 판정할 차례» 를 낸다(`scripts/messages/ko.json` 의 `H10.paused.due`).
- 비어 있는 환기: **주기 회차 차례** — 주기 값이 기계가 읽는 자리에 없고 대기열 행 글에만 있다.
  [ADR-0049](../../Decisions/0049_surface_review_cycle_per_repo.md)<!--r145442941320--> 2.2 절은 X · N 이 비면 첫 주기 회차를 열지 않는다고 했지만, 비어 있다는 사실도 기계가 못 본다.

## 2. 고칠 층과 차례 — 층마다 멈춘다

| 차례 | 층 · 파일 | 무엇 | 멈춤 이름 |
|:-:|---|---|---|
| 1 | `OCD` — `documents/OCD/000_OCD_ai_agent_skills/010_chain_reading.md` 의 `OC-0050` · `documents/OCD/CHANGELOG.md` | Trigger 를 «정한 주기가 오면 그 저장소에서 일하는 동안 차례가 보이고 사람이 연다» 로 · «어긋날 때» 하나 — 주기 값이 정해지지 않은 채 기간이 흐른다 → «값을 정할 차례» 가 보인다 | «나-1 OCD 승인» |
| 2 | `SyRS` — `documents/SyRS/000_SyRS_ai_agent_skills/011_compliance_watch/010_watch_alarms.md` 에 새 요구 · `documents/SyRS/CHANGELOG.md` · 원천 표 `documents/SyRS/000_SyRS_ai_agent_skills/070_sources.md` 한 행 · `documents/Traceability.md` §4.1 의 `OC-0050` 행과 변경이력 · 집계 생성물 | 새 요구(4 절) — [SR-267]<!--r948615466271--> 을 넓히지 않는다 | «나-1 SyRS 승인» |
| 3 | `SDD` — `documents/SDD/020_SDD_rule_monitoring/031_hook_doc.md` 의 `DD-RM-17` «저장소가 매 턴 검토를 멈추면» 절 · `documents/SDD/020_SDD_rule_monitoring/CHANGELOG.md` · 새 결정 기록 `documents/Decisions/0050_surface_cycle_values_in_key.md`(5 절) · 진입 파일 `documents/SDD/020_SDD_rule_monitoring.md` 의 `implements` · `documents/Traceability.md` §4.2 한 행과 변경이력 | 열쇠 꼴 · 판정 표 · 문구 · 깨진 값 | «나-1 SDD 승인» |
| 4 | 시험 계획 — `documents/Integration_Test/Integration_Test.md` 의 `IT-14` | 검증 대상에 «주기 회차 차례 · 값을 정할 차례» | «나-1 시험 계획 승인» |
| 5 | 구현 — `hooks/surface_check_notice.py` · `scripts/messages/ko.json` · `scripts/messages/en.json` · `tests/test_surface_hook.py` · 이 저장소 `.doccheck.json`(자리만 · 값 없음) · `documents/Guide/invocation_map.md`(Stop hook 이 «멈춘 저장소는 멈춤 줄만» 으로 적힌 두 행 · 157 · 442 행 무렵) | 8 절 | «나-1 들이기 승인» |
| 6 | 판 — `documents/documentation_system/Changelog/change_log_2026-12-14_v8.349_surface_cycle_key.md` · `documents/documentation_system/CHANGELOG.md`(색인 · 생성물) · `documents/documentation_system/migration_table.md`(칸) · `.doccheck.json` 의 `doc_system_version` | 7 절 | 5 와 같은 멈춤 |

- 생성물(`documents/Tag.md` · `documents/documentation_system/Tag.md` · `documents/Works/README.md` · `documents/metrics.md` · 사슬 집계)은 생성기가 고친다.
- 검사기(`scripts/check_docs.py`)는 고치지 않는 것이 권고다 — 물음 6.
- **정함(2026-12-14)** — 구현(차례 5)에 `documents/Guide/invocation_map.md`(Stop hook 두 행)를 더한다. `OCD` 층 멈춤에서 올렸고, 사람의 원문(조정자 전달): «고칠 대상에 Guide/invocation_map.md 를 더한다.»

## 3. 사람이 정할 것 — 한 번에 모아 올린다

**답(2026-12-14 · 조정자 창 · 조정자 AI 세션 전달)**: «나-1 계획 — 1·2·4~8 권고대로 · 3 은 커밋 머리안»

- 1 · 2 · 4 · 5 · 6 · 7 · 8 은 아래 표의 «권고» 그대로다.
- 3 은 «다른 안» — 회차를 마친 표시를 열쇠에 적지 않고, hook 이 git 기록에서 회차 커밋의 머리(이름은 설계 층이 정한다)를 찾는다.
  조정자 AI 세션이 사람에게 올린 까닭: `last_cycle` 을 회차 커밋이 적으면 `.doccheck.json` 을 PR 로만 바꾸는 `cloudflare_proj` 에서는 회차마다 PR 이 생기고 합치기가 사람 몫이 된다 · 처음 정리가 이미 `Surface sweep:` 머리로 같은 일을 한다.
- 그래서 1 의 칸은 넷이다 — `cycle_days` · `cycle_start` · `threshold_x` · `min_lines_n`. `last_cycle` 은 빠진다.
  문구 5 의 «마지막 회차» 는 커밋 머리에서 읽은 날로 채운다.
  git 기록을 읽는 비용(저장소 크기 · 매 턴)과 «정리 커밋 줄은 셈에서 뺀다» 와의 관계는 `SDD` 층에서 재고 적는다.
- 아래 표와 «문구 후보» 는 올린 그때의 모습이라 고치지 않는다 — `last_cycle` 이 나오는 자리는 위 답이 이긴다.

| # | 물음 | 권고 | 다른 안 |
|:-:|---|---|---|
| 1 | 열쇠 자리 | **멈춤 열쇠 안에 둔다** — `surface_review_pause` 안 `cycle_days` · `cycle_start` · `threshold_x` · `min_lines_n` · `last_cycle` · 처음 값은 모두 `null` | 새 최상위 열쇠 `surface_review_cycle` — 멈춤과 수명이 같아 갈라 둘 까닭이 약하다(재판정으로 멈춤을 걷으면 함께 걷힌다) |
| 2 | 주기 · 요일 | **주기는 날 수(`cycle_days` · 정수) · 요일은 시작일(`cycle_start`)이 정한다** — 차례 날 = 시작일 + 주기 × k | 요일을 따로 둔다 — 시작일과 어긋날 수 있다 |
| 3 | 회차를 마친 것을 hook 이 어떻게 아나 | **`last_cycle`(마친 날)을 그 회차의 커밋이 적는다** — 다음 차례 = `last_cycle` 뒤의 첫 차례 날 | git 기록에서 회차 커밋 머리(`Surface cycle:` 같은)를 찾는다 — 커밋 꼴에 묶이고 떼어 낸 폴더 · 얕은 clone 에서 흔들린다 |
| 4 | 값을 정한 «날» | **git 기록이 갖는다**(그 열쇠를 바꾼 커밋 날) — 열쇠에 날 칸을 두지 않는다 | `values_set` 날 칸을 둔다 — `ADR-0049` 5 절의 «정한 날» 견줌을 열쇠만으로 할 수 있다 |
| 5 | 언제 무엇을 내나 | 아래 «문구 후보» 표 · 멈춤 줄과 같은 자리 · 같은 때(매 턴 · 사슬 문서가 바뀐 턴에만 되먹임 · 재진입에서는 말하지 않음) | — |
| 6 | 검사기(`check_docs`)도 고치나 | **고치지 않는다** — 환기는 매 턴 hook 이 내고, 깨진 값도 hook 이 «읽지 못했다» 로 알린다 · 따르는 저장소가 자리를 넣었는지는 판(`검사 D46`)이 받는다 | 새 검사 코드로 «자리가 없다 · 값 꼴이 틀렸다» 를 warning 으로 — 같은 사실을 두 곳에서 알린다 |
| 7 | 자리가 «없는» 저장소(아직 판을 안 밟음) | **«비어 있음» 과 같게 다룬다** — «값을 정할 차례» 를 낸다 | 자리가 없으면 아무 말도 하지 않는다 — 판을 안 밟은 동안 환기가 빈다 |
| 8 | 결정 기록 | **새 결정 기록 `ADR-0050` 을 쓴다** — `ADR-0049` 2.2 절 «정한 값과 날을 그 저장소의 재판정 행에 적는다» 를 «열쇠에 적는다» 로 바꾸므로 · `ADR-0049` 본문은 박제라 고치지 않는다 | `ADR-0049` 변경이력에만 적는다 — 결정이 바뀌는데 그 까닭과 버린 안이 남을 자리가 없다 |

**문구 후보**(`hook H10` · 멈춤 줄 뒤에 한 줄 더 · `ko.json` 이름은 후보)

| 상태 | 줄 | 이름 후보 |
|---|---|---|
| 처음 정리 전(`until` 이 `null`) | 더하지 않는다 — 처음 정리가 먼저다 | — |
| 기간 중 · 다섯 자리 가운데 `cycle_days` · `cycle_start` · `threshold_x` · `min_lines_n` 하나라도 비었다(자리 없음 포함) | «[표면] 주기 검토 값을 정할 차례 — `surface_review_pause` 의 {비어 있는 자리} 이 비어 있다 · 비어 있으면 첫 주기 회차를 열지 않는다» | `H10.cycle.unset` |
| 기간 중 · 값이 다 있다 · 오늘이 다음 차례 날 이후 | «[표면] 주기 검토 차례 — {차례 날} 부터(주기 {N}일 · 마지막 회차 {last_cycle 또는 «없음»})» | `H10.cycle.due` |
| 기간 중 · 값이 다 있다 · 차례 전 | 멈춤 줄 끝에 «· 다음 주기 회차 {날}» 만 붙인다 — 줄을 늘리지 않는다 | `H10.cycle.next` |
| 끝 날 뒤(«다시 판정할 차례») | 더하지 않는다 — 재판정이 먼저다 | — |
| 다섯 자리 가운데 값의 꼴이 틀렸다(주기가 양의 정수가 아니다 · 날짜 꼴이 아니다 · X · N 이 수가 아니다) | «[표면] 주기 설정을 읽지 못했다 — {자리} = {값}» · 멈춤은 그대로 선다(멈춤은 `until` 이 정한다) | `H10.cycle.broken` |

- `last_cycle` 은 비어 있어도 «값을 정할 차례» 가 아니다 — 아직 회차가 없다는 뜻이고, 그때 차례 날은 `cycle_start` 다.
- 차례가 지나도 회차를 연 것으로 치지 않는다 — `last_cycle` 이 차례 날 이상이 되어야 다음 차례로 넘어간다.

## 4. 요구 — 넓히지 않고 신설한다

- 후보 번호 `SR-271`(지금 최대 `SR-270` · 병렬 가지가 아니라 장부가 발급하지 않는다).
- 요구 문장 후보: «매 턴 검토를 한시로 멈춘 저장소에서는, 그 저장소의 주기 검토 차례가 오면 그 사실과 차례 날이 매 턴 드러나고, 주기 검토의 값이 정해지지 않았으면 «값을 정할 차례» 가 매 턴 드러난다.»
- [SR-267]<!--r948615466271--> 와 다르다 — 저쪽은 «멈춰 있음 · 끝 날 · 재판정 차례», 이쪽은 기간 «안» 의 주기 회차 차례와 값의 빈칸이다.

## 5. 결정 기록 — `ADR-0050`(물음 8 이 권고대로면)

- 결정: 주기 검토 값(주기 · 시작일 · X · N)과 마친 회차 날을 그 저장소 `.doccheck.json` 의 멈춤 열쇠 안에 둔다 · hook 이 차례와 빈칸을 알린다 · 저장소별 대기열 행은 값이 열쇠로 옮겨 간 뒤 걷는다.
- `ADR-0049` 와의 관계: 2.2 절의 «값을 적는 자리» 만 바꾼다 · «첫 주기 회차 전에 정한다 · 다른 저장소 결과를 본 뒤 정하지 않는다 · 정한 뒤 바꾸지 않는다» 는 그대로 선다.

## 6. 사슬을 여나 — 연다

**판정 한 줄**([doc-work §1.3]<!--r194771593753-->) — 시스템이 «하는 일» 이 달라진다(매 턴 새 환기).
운용 흐름의 Trigger 가 «사람이 기억해 연다» 에서 «차례가 보이고 사람이 연다» 로 바뀌므로 `OCD` 부터 연다.

## 7. 판 올림 — 올린다 · `v8.349`

- [판올림판정]<!--r822839541044--> — 따르는 저장소에서 달라지는 것: hook 이 새 줄을 낸다 · 열쇠에 자리가 생긴다.
- 이행표 칸 후보(2026-12-14 `SDD` 층에서 `last_cycle` 을 걷고 커밋 머리를 더했다): «이행 있음 — `surface_review_pause` 를 둔 저장소 전부(2026-12-14). 그 열쇠 안에 `"cycle_days": null, "cycle_start": null, "threshold_x": null, "min_lines_n": null` 의 «자리만» 넣는다 — 값은 넣지 않는다(값은 사람이 그 저장소의 첫 주기 회차 «전» 에 정한다 · `ADR-0049` 2.2 절 · `ADR-0050`). 주기 회차는 머리가 `Surface cycle:` 인 커밋으로 마친다 — 고칠 줄이 없어도 마친 문서 루트 안의 파일을 하나 이상 바꾸는 커밋 하나(빈 커밋 아님). 아래에 다른 문서 루트를 품은 루트(`triangle_game` 의 맨 위)의 회차는 머리에 `.` 를 든다(`Surface cycle: . …`). 그 저장소의 주기 검토 · 재판정 대기열 행은 이 판을 밟는 커밋에서 걷지 않는다 — 값이 열쇠로 옮겨 간 «뒤» 에 걷는다. 흡수 module 루트(`backend/` · `hosting/`)도 각자 밟는다.»
- 검사가 새로 울지 않는다 — `STEP_SINCE` · `CODE_SINCE` 에 적을 것이 없다(함정 6) · hook 줄은 검사가 아니다.

## 8. 구현 범위와 회귀

- `hooks/surface_check_notice.py` — `pause_state` 옆에 주기 상태를 읽는 함수 하나(갈래 `unset` · `due` · `next` · `broken`) · `_paused` 가 멈춤 줄 뒤에 붙인다 · 날짜 계산은 `today` 를 받아 시험이 고정한다.
- `scripts/messages/ko.json` · `en.json` — 이름 넷.
- `tests/test_surface_hook.py` — 갈래마다 한 경우 이상 · 끝 날 뒤 · 처음 정리 전에 줄이 없음 · 자리 없음 = 비어 있음 · `last_cycle` 이 차례 날 앞 · 뒤 · 깨진 값마다.
- 이 저장소 `.doccheck.json` — 자리만 넣는다(값 없음) · 판 `v8.349`.
- 회귀: 고친 시험 파일 먼저 · 끝에 전체 `pytest` 를 뒤에서 돌려 파일로 받고 종료 코드를 따로 남긴다.

## 변경이력

- **2026-12-14** — 착수 · 계획(Claude Opus 5.5 · 작업자 AI 세션).

## 용어 요약표

| 용어 | 쉬운 설명 |
|---|---|
| 멈춤 열쇠 | `.doccheck.json` 의 `surface_review_pause` — 그 저장소의 매 턴 표면 검토를 한시로 멈추고 끝 날(`until`)을 적는 자리 |
| 주기 회차 | 정한 날 수마다 맥락 없는 새 세션이 «지난 검토 뒤 바뀐 줄» 만 검토하고 고치는 회차 |
| 차례 날 | 시작일에서 주기 날 수씩 더한 날 — 그날부터 회차를 열 차례다 |
| 문턱 X · 최소 줄 수 N | 재판정에 쓰는 값 — 새 줄 100줄당 진짜 위반의 견줄 값 · 기간의 바뀐 줄 하한 |
| 판 올림 | 규격 판 번호를 올려 따르는 저장소가 밟을 일을 이행표에 적는 것 |
