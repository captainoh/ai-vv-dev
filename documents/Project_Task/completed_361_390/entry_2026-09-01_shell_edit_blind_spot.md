---
type: completed_entry
updated: 2026-09-01
status: reviewed
tag: t389670396958
---

# 384차 — 세션 귀속 표시가 «거짓으로» 붙었다 · 쉘 편집을 「모른다」로 받는다 (2026-09-01)

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **구간** | [361~390차](../completed_361_390.md)<!--r871804201129--> |
| **경위** | [Phase 22](../../Implementation/rule_monitoring/surface_checker/feature_task/phase_22_shell_edit_blind_spot.md)<!--r895032302405--> |
| **성격** | 그때의 사실이다. 날짜·수치·판정을 뒤에 고치지 않는다 |

---

> **이 문서가 쓰는 기호**([체계 §1.2](../../documentation_system/010_notation.md)<!--r786734686802-->):
> 🔴 **가장 자주 틀리는 곳** · 🟢 **되고 있음**

[383차](entry_2026-09-01_session_attribution.md)<!--r639024013336--> 를 마감한 **그 `Stop` 에서** 결함이 드러났다.

## 자기 편집 셋에 «남의 것» 이라는 표가 갔다

`OCD.md` · `000_SyRS_ai_agent_skills.md` · `rule_monitoring_design.md` — 전부 그 세션이 고친 것이다.
[`ADR-0027`](../../Decisions/0027_session_attribution_label.md)<!--r119354164857--> §7 의 「뒤집는 조건」이 **첫 회차에** 발동했다.

## 🔴 사각지대가 코드 주석에 이미 적혀 있었다

`edited_paths` 는 편집 **도구**(`Write`·`Edit`·`MultiEdit`·`NotebookEdit`)만 센다.
그 함수 위 주석이 실측을 적고 있었다 — **문서 94개가 바뀐 날 본 것은 8개**(2026-08-04).

**8.5% 만 보는 집합으로 「없다」를 판정했다.** 양성은 믿을 수 있으나 **음성은 근거가 못 된다.**

🔴 **함수를 가져다 쓰면 그 함수의 제약도 함께 온다** — 선언부만 읽고 주석을 안 읽었다.

## 무엇을 했나

| # | 무엇 | 자리 |
|:-:|---|---|
| 1 | `SHELL_WRITE` · `_shell_may_write()` — 쓰기 낌새면 판정 포기 | `hooks/surface_check_notice.py` |
| 2 | §3.12 「모른다」 조건에 한 행 | `SDD/020_SDD_rule_monitoring/031_hook_doc.md` |
| 3 | 시험 4건 — 쓰기 5종 · 읽기 5종 · 포기 · 유지 | `tests/test_surface_hook.py` |

🔴 **어느 파일을 고쳤는지는 알아내지 않는다** — 해석하면 판정이 되어 [SR-28](../../SyRS/000_SyRS_ai_agent_skills/030_boundary.md)<!--r760533883870--> 을 넘는다.

🔴 **전부 포기하지도 않는다** — `cat`·`grep`·`git status` 만 쓴 회차에서는 표시가 산다.

## 실증

`pytest tests` 가 **1033 passed · 1 xfailed** 다.
heredoc 이 정규식을 두 번 망가뜨렸으나(`\b` → 백스페이스 · 따옴표 escape)
**패턴을 직접 대 보는 시험을 먼저 둔 덕에 둘 다 그 자리에서 잡혔다.**
