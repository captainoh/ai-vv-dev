---
type: completed_entry
updated: 2026-11-17
status: reviewed
tag: t536796846123
---

# 736차 · 2026-11-17 — hook 변환기가 원본의 시간 상한(`timeout`)을 Codex · Antigravity 선언으로 옮겨, 표면 검토 hook 의 1200초가 두 harness 에 닿는다(`Q-454`) · 판 그대로

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **구간** | [721~750차](../completed_721_750.md)<!--r543676638923--> — 색인은 그 문서가 갖는다 |
| **닫은 칸** | `Q-454` — 이 파일이 그 닻을 이었다 |
| **새 칸** | `Q-457`(Antigravity 평면 이벤트의 `timeout`) · `Q-458`(장부의 기준 가지 `main` 고정) · `Q-459`(`land` 뒤 추적 안 된 장부 파일) · `Q-460`(작업 폴더 여럿에서 규격 저장소 찾기가 멈춤) — 조정 쪽 결정 · 장부 발급 |
| **경위** | [계획서](../../Works/hook_timeout_port_q454/work_plan.md)<!--r346025970491--> · [진척](../../Works/hook_timeout_port_q454/work_task.md)<!--r989838333018--> · [결과 보고](../../Works/hook_timeout_port_q454/walkthrough.md)<!--r856797361062--> · Phase [hooks 169](../../Implementation/rule_monitoring/hooks/feature_task/phase_169.md)<!--r385540793385--> |
| **성격** | **누적** — 그때의 사실이다. 고치지 않는다(작업 원칙 [WP-21]<!--r476959438020-->) |

---

**물음**: 표면 검토 hook 은 `hooks/hooks.json` 의 그 줄 `timeout` 1200초로 예산을 셈하는데(감시 설계 [DD-RM-17]<!--r286005509756-->), 배포 변환기가 그 칸을 Codex 에서는 버리고 Antigravity 에서는 60 으로 박았다(완료 [732차](entry_2026-11-16_q445_surface_budget.md)<!--r272052081231--> 결과 보고 «계획 밖» 5번). 두 harness 가 그 칸을 받는가, 받으면 어떻게 옮기나.

**답**: 두 harness 모두 `timeout` 을 초 단위로 받고, 공식 hook 문서에 상한이 없다(Codex 기본 600초 · Antigravity 기본 30초).
변환기는 이제 원본 hook 줄의 `timeout` 을 그 값 그대로 옮긴다.
원본에 없는 줄은 Codex 에서 칸을 만들지 않고, Antigravity 에서 그동안 박아 온 60초를 둔다 — 이 묶음이 바꾼 것은 «있는 값을 옮기기» 하나다.
감시 설계 [DD-RM-44]<!--r836101048345--> 의 §18.5.2 에 이 규범을 적었다.

| 무엇 | 값 |
|---|---|
| 결정 | 조정 쪽 결정 · 사람 위임(«ai_agent_skills 과 md_to_video 의 결정권한을 위임 함.» · «포함 · Q-441은 사람» — «위임 다시 줌») — 물음 1 (가) 없는 줄은 Antigravity 60 유지 · 물음 2 (가) 살아 있는 회차 안 함 · 물음 3 생기지 않음 · Phase 자리 (가) `rule_monitoring/hooks` · 묶음을 연 말 «둘 다 열어줘» · 작업 단계를 연 말 «스케줄대로 열기» |
| 걸음 | 계획(`5f69a526`) · 설계(`685255d6`) · 코드 · 시험 · Phase(`1a325019`) · 들이기 |
| 확인 | 고치기 전 산출물 — Codex `timeout` 0줄 · Antigravity 여섯 줄 모두 60 / 고친 뒤 — 표면 검토 줄만 1200 · Antigravity 나머지 다섯 줄 60 · 변환 시험 17 통과 |
| 사슬 | `SDD` 한 층 — 감시 설계 `180` §18.5.2 · 요구는 [SR-45]<!--r779814695026--> 가 이미 덮는다 |
| 확인하지 못한 것 | Antigravity 의 `timeout` 이 평면 이벤트(`Stop` — 표면 검토 hook 자리)의 핸들러에도 듣는가 — 공식 문서가 `matcher` 묶음 안 핸들러만 적는다 → `Q-457` |
| 판 | 그대로 — 검사기 · 규격 본문을 고치지 않았다 |
| 병렬 | 물결 1 · 그날 넷째 들이기(묶음 나 · 가 · 다 다음) · Phase 자리를 계획 때 `deploy/adapters` 로 잘못 적어 장부 번호를 바꿨다(`Phase-deploy.adapters-2` 반납 → `Phase-rule_monitoring.hooks-169`) |
| 배포 | `sync_all` 뒤 Codex 는 `hooks.json` 내용이 바뀌어 사람이 TUI 에서 한 번 승인해야 돈다(감시 설계 [DD-RM-44]<!--r836101048345-->) |

**최종 평가 목록**(설계 [DD-SK-07]<!--r810316584678--> — 위임 아래 쓴 사슬 문장)

| # | 자리 | 무엇을 정하나 | 근거 |
|---|---|---|---|
| 1 | 감시 설계 `180_harness_port.md` §18.5.2 `DD-RM-44` · `685255d6` | 변환기는 원본 hook 의 `timeout` 을 그 harness 같은 칸으로 그대로 옮긴다 · 없는 줄은 Codex 기본값 · Antigravity 60 | 조정 쪽 결정 물음 1 (가) · 두 harness 공식 문서(2026-11-17) · 위임 «ai_agent_skills 과 md_to_video 의 결정권한을 위임 함.» |

## 용어 요약표

| 용어 | 쉬운 설명 |
|---|---|
| 시간 상한(`timeout`) | 도구가 명령 hook 을 끊는 초 — `hooks.json` 의 그 줄 칸 |
| hook 변환기 | Claude 의 `hooks.json` 을 Codex · Antigravity 의 hook 선언으로 바꾸는 배포 도구 |
| 평면 이벤트 | Antigravity 에서 `matcher` 묶음 없이 hook 을 바로 나열하는 이벤트 — `Stop` 이 그렇다 |
| 최종 평가 목록 | 위임 아래 쓴 사슬 문장의 자리를 모아 사람이 나중에 보고 답하는 목록 |
