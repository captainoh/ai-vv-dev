---
type: reference
updated: 2026-11-26
status: draft
---

# 저장소 약자 — 작업자 AI 세션 이름의 첫 칸

> [!NOTE]
> **작업자 AI 세션을 띄울 때 연다.** 이름의 꼴은 [doc-coordinate §4]<!--r464488048096--> 가 갖고, 여기는 **이 작업공간의 값**만 둔다.
> 규칙이 아니라 값이다 — 다른 작업공간은 제 값을 쓴다.
> skill 본문에 두면 이 저장소들이 규칙으로 읽히므로 떼었다(요구 [SR-51]<!--r596892647678--> 와 같은 까닭).

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **목적** | 세션 이름만 보고 어느 저장소의 작업자 AI 세션인지 알게 한다 |
| **누가 읽나** | 작업자 AI 세션을 띄우는 조정자 AI 세션 |
| **누가 정하나** | 사람 — 2026-11-05 *«명명법 — 제 안대로»* 가 처음 넷을 정했다 · 그 뒤의 약자는 변경이력에 사람의 말과 함께 적는다 |
| **새 약자** | 표에 없는 저장소면 사람에게 묻고, 이 저장소의 작업자 AI 세션이 표에 더한다 · 여섯 글자 안이어야 한다 — 짧은 이름 `<약자>-worker-<YYYYMMDD>-2` 가 24자까지다 |

| 저장소 | 약자 |
|---|---|
| `triangle_game` | `tg` |
| `cloudflare_proj` | `cf` |
| `md_to_video` | `m2v` |
| `ai_agent_skills` | `aas` |
| `docs_vault` | `vault` |
| `energy_tower` | `et` |

## 변경이력

- **2026-12-02** — 약자 하나 — `energy_tower` → `et`(사람 «새로 띄움 · 약자 et (Recommended)» · 조정자 전달)(Claude Opus 5.5). 경위: [계획서](../../../documents/Works/plugin_two_line_session_round/work_plan.md)<!--r993137474710--> 7 절.

- **2026-11-26** — 약자 하나 — `docs_vault` → `vault`(사람 «vault» · 대기열 `Q-525`)(Claude Opus 5.5). 경위: [계획서](../../../documents/Works/tag_peek_single_source/work_plan.md)<!--r246522311060-->.

- **2026-11-05** — 처음 썼다 — 약자 넷(Claude Opus 5.5). 경위: [doc_procedure Phase 240](../../../documents/Implementation/skills/doc_procedure/feature_task/phase_240.md)<!--r546308282908-->.

## 용어 요약표

| 용어 | 쉬운 설명 |
|---|---|
| 저장소 약자 | 작업자 AI 세션 이름의 첫 칸 — 저장소마다 사람이 정한 짧은 표기 |
| 짧은 이름 | 데스크톱 앱이 세션을 띄울 때 받는 `name` — `[a-z0-9-]` · 24자까지 |
