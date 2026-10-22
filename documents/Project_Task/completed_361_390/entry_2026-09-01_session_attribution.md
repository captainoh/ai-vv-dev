---
type: completed_entry
updated: 2026-09-01
status: reviewed
tag: t639024013336
---

# 383차 — 표면 검사가 «남의 세션» 것을 내 것으로 짚었다 · 거르지 않고 표시한다 (2026-09-01)

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **구간** | [361~390차](../completed_361_390.md)<!--r871804201129--> |
| **경위** | [Phase 21](../../Implementation/rule_monitoring/surface_checker/feature_task/phase_21_session_attribution.md)<!--r978039825763--> · [`ADR-0027`](../../Decisions/0027_session_attribution_label.md)<!--r119354164857--> |
| **성격** | 그때의 사실이다. 날짜·수치·판정을 뒤에 고치지 않는다 |

---

> **이 문서가 쓰는 기호**([체계 §1.2](../../documentation_system/010_notation.md)<!--r786734686802-->):
> 🔴 **가장 자주 틀리는 곳** · 🟢 **되고 있음**

사용자 물음에서 시작했다 — *«세션이 여럿일 때 hook 을 세션별로 분리할 방안이 있나»*.

## 물음에 답하는 도중 그 결함이 재현됐다

조사만 하고 **아무 파일도 고치지 않은** 세션의 `Stop` 에서 `H10` 이 발화했다 —
다른 세션이 진행 중이던 [Phase 20](../../Implementation/rule_monitoring/surface_checker/feature_task/phase_20_engine_rules_root.md)<!--r388226469422--> 의 미커밋 사슬 문서를 짚은 것이다.

**같은 `Stop` 에서 `H3`·`H7` 은 침묵했다.** 그쪽은 `transcript_path` 를 보기 때문이다.
🔴 **갈린 것은 hook 이 아니라 «판정 근거» 다** — `H10` 만 `git status` 를 읽는다.

## 🔴 판정이 이미 나 있었다 — 2026-08-27

`SDD` §3.12 가 **「고치지 않기로 했다」** 로 서 있었고,
갈래 넷 중 **(2) 누구 것인지 표시**가 그때 이미 올라와 있었다.

그런데 적힌 기각 근거는 *«세션별로 가르면 남이 고친 것을 못 본다»* 하나였고,
그것은 **(1) 필터에만** 걸린다. **(2) 는 기각된 것이 아니라 덮인 것이었다.**

**전제가 깨진 것이 이번 계기다** — *«동시 작업을 안 하면 이 갈래가 사라진다»* 였는데
2026-09-01 에 실제로 동시 작업이 일어났고 흔적이 남지 않았다.

## 무엇을 했나

| # | 무엇 | 자리 |
|:-:|---|---|
| 1 | [SR-74](../../SyRS/000_SyRS_ai_agent_skills/015_chain_seed.md)<!--r671060399648--> 신설 · [`ADR-0027`](../../Decisions/0027_session_attribution_label.md)<!--r119354164857--> | 요구 · 판정 |
| 2 | §3.12 를 좁혔다 — `DD-RM-24` | `SDD/020_SDD_rule_monitoring/031_hook_doc.md` |
| 3 | `session_edits()` — 세 갈래 판정 | `hooks/surface_check_notice.py` |
| 4 | 작업 원칙 `WP-32` 정정 · 용어 한 행 | `profiles/workspace/CLAUDE.template.md` |

🔴 **거르지 않는다** — 검사 대상은 종전과 같이 미커밋 사슬 문서 전부다. 붙는 것은 한 줄뿐이다.

🔴 **셋째 갈래가 핵심이다** — 「모른다」(`None`)를 「남의 것」으로 단정하지 않는다.
기록이 없거나 잘렸으면 아무 표시도 안 붙인다. **거짓 귀속은 무표기보다 나쁘다.**

## 실증과 남은 것

시험 4건을 더해 `pytest tests` 가 **1029 passed · 1 xfailed** 다.

🟡 **작업공간 `CLAUDE.md`·`GEMINI.md` 는 부트스트랩을 다시 돌려야 바뀐다** —
SSOT 를 고치는 것으로 끝나지 않는다. 그 실행은 사용자가 한다.
