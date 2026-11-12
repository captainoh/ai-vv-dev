---
type: feature_plan
updated: 2026-11-12
status: draft
tag: t768323328709
implements: [DD-RM-03]
source:
  - documents/SDD/020_SDD_rule_monitoring/032_hook_answer.md
---

# 답변 검사기 — `check_answer.py` — 계획

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **무엇인가** | **AI 자신의 답변**을 잰다 — 강조 밀도·줄 폭·표 열 수·지칭어 표지. |
| **상위** | [DD-RM-03](../../../SDD/020_SDD_rule_monitoring/032_hook_answer.md)<!--r198367223677--> |
| **진척** | [feature_task.md](feature_task.md)<!--r717772834647--> |

> **세부 설계는 여기 두지 않는다** — 정본은 [`SDD` §3.2](../../../SDD/020_SDD_rule_monitoring.md)<!--r141733652089--> 다.
> 여기 옮겨 적으면 두 벌이 되어 갈라진다([체계 §5.3]<!--r578290112078-->).

---

## 1. 지금 상태

- `H5` 가 `Stop` 에서 부른다
- **출력이 모델에 일부러 안 닿는다** — 닿으면 백틱·표 우회가 비용 0으로 성립한다
- `--strict` 를 걸지 않았다(사다리 1단)
- **`--log` 를 기본으로 켰다**(2026-08-15) — 자리는 **작업공간**(git 밖)이고
  경로는 `hooks.json` 이 계산해 넘긴다. 회전은 검사기가 한다(`LOG_MAX_LINES`)
  - 2026-11-12: 자리를 **검사기가 정한다** — `hooks.json` 은 `--log` 를 넘기지 않고, 손으로 준 `--log` 는 그대로 이긴다
    ([hooks Phase 166](../hooks/feature_task/phase_166.md)<!--r439638226189--> · `Q-400`)
  - 2026-11-12(`Q-402` · `Q-408`): 그 자리는 **그 저장소 원래 작업 폴더의 부모**다 — 표면 검토 기록과 같은 공용 함수(`harness.log_home`)가 정한다([DD-RM-72]<!--r405974970011--> · [Phase 83](feature_task/phase_83.md)<!--r791215390264-->)
- **등급이 2층이다** — `--strict` 는 `feedback`(지칭어)만 막고 `notice`(밀도·폭·표)는 안 막는다.
  볼드 하나로 답변을 되돌리면 곧 우회 대상이 되기 때문이다(`SDD` §3.2)

## 2. 이 Feature 를 볼 때 알아야 할 것

**재는 대상이 자기 자신이라 설계가 뒤집힌다** — 알리지 않는 것이 기능이다.

---

## 변경이력

- **2026-11-12 (W2)** — [Phase 83](feature_task/phase_83.md)<!--r791215390264--> — §1 기록 자리를 공용 함수(원래 작업 폴더의 부모)로 고쳤다([DD-RM-72]<!--r405974970011--> · `Q-402` · `Q-408`) (Claude Opus 5.5 · 작업자 AI 세션)

- **2026-11-12** — §1 «`--log`» 줄 아래에 기록 자리 한 줄 — 검사기가 «표지 루트의 부모» 로 정한다(설계 `§3.2` · 묶음 A) (Claude Opus 5.5 · 작업자 AI 세션)

- **2026-09-26 (소급)** — **계획서가 가리키지 않던 Phase 2건을 보충한다**(`Q-280`) — 그 Phase 들이 변경 때 이 목록에 오지 않았다.
  **Phase 는 세우지 않았다** — 기록 보충이다. 날짜는 각 Phase 제목의 것이고, 제목에 없으면 그 파일이 처음 커밋된 날이다. 경위: [`phase_plan_link`](../../../Works/phase_plan_link/work_plan.md)<!--r751056622628-->
  - [Phase 5](feature_task/phase_05.md)<!--r858577422640--> — 커스텀 output style 배치 (2026-07-31)
  - [Phase 7](feature_task/phase_07.md)<!--r935445893034--> — 답변 측정기와 원칙 축소 (2026-07-31)

- **2026-09-14** — [Phase 82](feature_task/phase_82.md)<!--r543488766449--> — 열쇠 붙은 별명을 문서 검사와 **같은 함수**로 읽는다 — 숨은번호가 표지 거리를 먹지 않는다(`Q-251`).

- **2026-09-03** — Phase 8 의 「`hook H2` 사각지대 — `session_handoff/`」가 **해소됐다.** Phase 를 새로 열지 않았다 — 재개 문서가 저장소 안으로 오면서 그 항목이 그대로 닫혔다. 경위는 [`handoff_relocation`](../../../Works/handoff_relocation/walkthrough.md)<!--r563530290716--> 가 갖는다.

- **2026-08-22** — **[Phase 81](feature_task/phase_81.md)<!--r131938746520-->** — 펜스 판정을 `check_docs` 에서 가져온다.
  이 파일은 *"지표 정의를 다시 쓰지 않는다"* 고 적어 두고 **펜스 판정만 사본**이었다.
  경위: [`fence_mask_unification`](../../../Works/fence_mask_unification/walkthrough.md)<!--r673028082474-->.

- **2026-08-15** — §1 을 고쳤다 — **`--log` 기본 켜기**와 **등급 2층**([Phase 80](feature_task/phase_80.md)<!--r363301758530-->).
  🔴 **그 한 줄이 낡아 있었다** — *"`--log` 는 기본 꺼짐"* 이 `요구 SR-39`[SR-39]<!--r152053730242--> 를 🟡 에 묶어 두던 사유였다.
  경위: [`answer_log_and_req_tests`](../../../Works/answer_log_and_req_tests/walkthrough.md)<!--r636409573526-->.

- **2026-08-06** — 신설. `Implementation/rule_monitoring/` 을 **Unit / Feature 두 단**으로
  가르면서 만들었다(경위: [분할 작업](../../../Works/rule_monitoring_feature_split/walkthrough.md)<!--r679945860448-->).
  **골격이 아니라 최소 실물로 썼다**([체계 §5.6.1]<!--r337233200915-->) — 내용은 `SDD` 와 진척에서 모았다.

---

## 용어 요약표 ([WP-17]<!--r615032407641-->)

| 용어 | 쉬운 설명 |
|------|-----------|
| Feature | 끝난 뒤에도 **계속 고쳐 나갈 산출물** 하나. 계획서와 진척서를 짝으로 갖는다 |
| 최소 실물 | 골격(빈 틀)이 아니라 **아는 만큼 채운 것**. 원천이 있으면 골격을 쓰지 않는다 |
