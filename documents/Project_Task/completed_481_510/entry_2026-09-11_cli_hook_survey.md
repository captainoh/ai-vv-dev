---
type: completed_entry
updated: 2026-09-11
status: reviewed
tag: t106785526508
---

# 504차 · 2026-09-11 — 세 harness 의 hook 기전을 공식 문서로 조사했다

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **구간** | [481~510차](../completed_481_510.md)<!--r763117701959--> — 색인은 그 문서가 갖는다 |
| **무엇** | Codex·Antigravity 가 hook 을 **갖는다**. 우리 기록 둘이 틀렸다 |
| **경위** | [실측 문서](../../Analysis/cli_hook_mechanisms.md)<!--r468533849519--> |
| **성격** | **박제** — 2026-09-11 의 사실이다 |

> **이 문서가 쓰는 기호**([체계 §1.2]<!--r786734686802-->): **가장 자주 틀리는 곳**은 볼드로 적는다

---

## 무엇을 뒤집었나

| 종전 기록 | 실제 |
|---|---|
| `Reference/codex_structure.md` 에 hook 항목이 **없다** | **있다** — 이벤트·stdin·`exit 2` 가 Claude 와 사실상 같다 |
| `Reference/antigravity_structure.md` — *「경로 불명확」* | **경로 확정**. 대신 **세션 경계 이벤트가 없다** |

## 그래서 무엇이 달라지나

**Codex 를 먼저 붙인다** — plugin 번들 hook 자리까지 같고 `PLUGIN_ROOT` 환경변수가 있다.
**Antigravity 는 어댑터가 필요하다** — `SessionStart`·`SessionEnd` 가 없어 [SR-37]<!--r955597073367-->·[SR-38]<!--r901241810152--> 이 걸 자리가 없다.

## 남은 것

**문서 조사뿐이고 실측이 없다.** 무엇을 재야 하는지는 [실측 문서](../../Analysis/cli_hook_mechanisms.md)<!--r468533849519--> §5 가 넷으로 갖는다.
가장 깊은 미지수는 **전사 파일의 레코드 모양**이다 — 세 공식 문서 어디에도 명세가 없다.
