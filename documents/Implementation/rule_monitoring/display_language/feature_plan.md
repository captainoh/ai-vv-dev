---
type: feature_plan
updated: 2026-11-23
status: draft
tag: t307752692152
implements: [DD-RM-88, DD-RM-89, DD-RM-90, DD-RM-92]
source:
  - documents/SDD/020_SDD_rule_monitoring/260_display_language.md
  - scripts/display_language.py
  - scripts/messages/
  - scripts/device_config.py
---

# 표시 언어와 알림 사전 — 계획

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **상위** | [감시 설계 §26](../../../SDD/020_SDD_rule_monitoring/260_display_language.md)<!--r909297148740--> — 그 위는 설계가 가리킨다(요구 [SR-222]<!--r381887520336-->~[SR-225]<!--r303428930019-->) |
| **진척** | [feature_task.md](feature_task.md)<!--r635243600069--> |
| **대상** | `scripts/display_language.py` · `scripts/messages/` · 장치 설정의 열쇠 하나(`scripts/device_config.py`) — 알림을 내는 모든 자리가 쓰는 바탕 |
| **만든 경위(박제)** | [묶음 2-1 계획서](../../../Works/multilingual_catalog_base/work_plan.md)<!--r782950509173--> |
| **작성자** | Claude (Opus 5.5) |

> **세부 설계는 여기 두지 않는다** — 정본은 [감시 설계 §26](../../../SDD/020_SDD_rule_monitoring/260_display_language.md)<!--r909297148740--> 다.
> 여기는 «어떤 순서로 만드나» 만 적는다.

---

## 1. 만드는 차례

1. **바탕**(Phase 1 · 끝 2026-11-20) — 언어를 고르는 함수 · 알림을 꺼내는 함수 · ko · en 사전 틀 · 사전 대조 시험 · 이름 단언 도우미.
2. **출력 자리 옮기기**(뒤 묶음 · 장부 · 생성기 · 도구는 Phase 2 · hook 은 Phase 3 · 검사 지적은 Phase 4 · 표면 검사기 · 답변 측정은 Phase 5 끝 2026-11-21) — 설치 · 어댑터 · hook · 생성기 · 장부 · 검사 · 답변 측정의 문장을 사전으로 옮기고, 그 시험을 이름 단언으로 바꾼다 — 묶음마다 자기 Feature 에 Phase 를 연다.
3. **영어 문장 채우기**(뒤 묶음 · 도구 도움말과 함께 Phase 6 끝 2026-11-21) — 사전의 en 을 채우고 사람이 표본을 본다 · 도구의 `--help` 도 같은 사전으로.

## 2. 지킬 것

- 고르는 함수는 하나다 — 출력하는 자리가 따로 고르지 않는다(설계 [DD-RM-88]<!--r640568254027-->).
- 표준 라이브러리만 쓴다 — hook 이 가져다 쓴다.
- 설정이 없는 저장소에서는 출력이 바뀌지 않는다 — 끝 차례가 한국어다.

## 변경이력

- **2026-12-05 (`Q-559` 닫기)** — [Phase 10](feature_task/phase_10.md)<!--r397461026070--> 을 닫았다 — 완료 854차 · 대기열 `Q-559` 닫음(Claude Opus 5.5).

- **2026-12-05 (`Q-559`)** — [Phase 10](feature_task/phase_10.md)<!--r397461026070--> 을 열었다 — 값을 넘기는 알림 호출(조건식 이름 · 감싸개 포함)도 사전 자리표시와 맞대는 시험 `ValuedCalls` · 대기열 [Q-559]<!--r950421259902-->(Claude Opus 5.5).

- **2026-11-23 (`Q-520`)** — [Phase 8](feature_task/phase_08.md)<!--r977347636274--> 을 열고 닫았다(판 그대로 · 완료 807차) — PowerShell 주석 도움말을 영어 먼저 · 한국어 다음 한 블록으로 · `#requires` 바로 뒤라 `Get-Help` 가 못 읽던 블록 일곱을 고침 · 시험 `test_powershell_help` · 주석 도움말은 알림 사전 밖이라 `implements` 는 그대로(Claude Opus 5.5 · 작업자 AI 세션 `aas-worker-20261123-2`).

- **2026-11-23 (`Q-509` 구현 묶음 3-3)** — [Phase 7](feature_task/phase_07.md)<!--r254641647471--> 을 열고 닫았다(완료 805차) — 사전 문장의 구조 낱말 자리표시 `{@<중립 이름>}` · 곁 대응 · `implements` 에 `DD-RM-92`. 조율은 [3-3 계획서](../../../Works/multilingual_notices_records/work_plan.md)<!--r617364178245-->.

- **2026-11-23** — 용어 요약표의 «표시 언어» 풀이에서 «문서 본문 언어» 를 «문서 언어» 로 맞췄다(Claude Opus 5.5 · `Q-509` 구현 묶음 3-1).

- **2026-11-21 (Phase 6)** — [Phase 6](feature_task/phase_06.md)<!--r876840701081--> — 도구 도움말이 표시 언어로 · 영어 사전 표본 확인(`Q-509` 구현 묶음 2-5 · 완료 801차 · 판 그대로).

- **2026-11-21 (Phase 5)** — [Phase 5](feature_task/phase_05.md)<!--r599926595203--> — 표면 검사기 · 답변 측정의 알림이 표시 언어로 · 결합 셋이 표지로(`Q-509` 구현 묶음 2-4b · 완료 800차 · 판 그대로).

- **2026-11-20 (Phase 4)** — [Phase 4](feature_task/phase_04.md)<!--r754608584254--> — 검사 지적이 알림 이름을 갖고 판 거름 줄이 언어와 무관한 표지를 싣는다(`Q-509` 구현 묶음 2-4a · 완료 799차 · 판 `v8.319`).

- **2026-11-20** — 신설(Claude Opus 5.5 · `Q-509` 구현 묶음 2-1).

## 용어 요약표

| 용어 | 쉬운 설명 |
|---|---|
| 표시 언어 | 알림 문장이 나오는 언어 — 문서 언어와 따로 정한다 |
| 알림 사전 | 언어마다 한 벌 두는 «알림 이름 → 문장» 파일 |
| 바탕 | 뒤 묶음이 모두 쓰는 공용 부분 |
