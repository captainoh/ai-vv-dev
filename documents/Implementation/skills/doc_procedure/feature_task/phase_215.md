---
type: phase
updated: 2026-09-26
status: closed
tag: t752008863871
---

# Phase 215 — `doc-work` §2.7 이 «내 것» 을 «이번 변경이 근거를 바꾼 쌍» 으로 정한다 ✅ (2026-09-26)

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **상위** | [계획서](../feature_plan.md)<!--r682138365086--> |
| **변경 대상** | `skills/doc-work/SKILL.md` §2.7 「신선도의 `--update` 는 «읽은 뒤에» 돌린다」 — 첫 코드 블록 · «내 것만» 문단 · `skills/doc-verify/SKILL.md` «왜 묶여 있나» 한 줄 |
| **조율** | [`stale_ownership`](../../../../Works/stale_ownership/work_plan.md)<!--r144463480978--> 단계 3 |
| **짝 Phase** | [`relation_checkers` Phase 227](../../../rule_monitoring/relation_checkers/feature_task/phase_227.md)<!--r639982190143--> — 보고가 «내 것» 을 ◆ 로 가른다 |

---

## 무엇이 문제인가

*«남의 STALE 이 섞여 있으면 `--file` 로 «내 것만» 찍는다»* 가 **«내 문서만»** 으로 읽혔다.
근거를 바꾼 세션이 그 근거에 매달린 남의 문서를 판정하지 않고 남겼다 — 2회차 쓸이의 근거 변경 커밋 12개 중 8개.
**같은 절의 첫 코드 블록은 «그 뒤에» 에 전량 `--all-roots --update` 를 보여 주고 있었다.**

## 무엇을 했나

- 첫 코드 블록 — «그 뒤에» 를 `--file <문서> --source <근거> --update`(읽은 쌍만)로.
- «내 것만» 문단 → **«내 것» 은 이번 변경이 근거를 바꾼 쌍** · 표 한 장(누가 판정하나) · **«몫 아님» 도 판정이다** · 종전 문장이 어떻게 읽혔나.
- `doc-verify` — 결과를 읽는 skill 이라 **◆ 의 뜻**을 한 줄 더했다. 변경 계약 `checker-to-skill` 이 이 skill 을 짚어 드러났다.

**배포 순서에 한 번 물렸다** — `sync_all.ps1` 을 돌린 **뒤에** 생성기(`--convert-links`)가 `doc-work` 의 새 링크에 열쇠를 붙여 skill 이 한 번 더 바뀌었고 `IT-32` 가 깼다. **배포는 생성기 «뒤» 다.**

## 배포

skill 이라 `install/sync_all.ps1` 로 Antigravity 사본을 맞춘다 — 안 맞추면 `IT-32` 가 깨진다(Phase 214 에서 한 번 물렸다).

> **이 문서가 쓰는 기호**: ✅ **끝남** · ◆ 는 보고의 «내 것» 표시
