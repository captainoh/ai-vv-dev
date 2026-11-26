---
type: completed_entry
updated: 2026-09-01
status: reviewed
tag: t675087864415
---

# 386차 — 표면 검토자가 절반만 돌고 있었다 · 본문을 실어 보낸다 (2026-09-01)

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **구간** | [361~390차](../completed_361_390.md)<!--r871804201129--> |
| **경위** | [Phase 23](../../Implementation/rule_monitoring/surface_checker/feature_task/phase_23_carry_body.md)<!--r318141080194--> |
| **대기열** | 예정 `Q-176` 을 이 항목으로 닫았다 — 닻을 승계했다 |
| **성격** | 그때의 사실이다. 날짜·수치·판정을 뒤에 고치지 않는다 |

---

> **이 문서가 쓰는 기호**([체계 §1.2](../../documentation_system/010_notation.md)<!--r786734686802-->):
> 🔴 **가장 자주 틀리는 곳** · 🟢 **되고 있음**

사용자 물음에서 시작했다 — *«ai_agent_skills 에서는 왜 안 나고 md_to_video 에서는 나나»*.

## 답은 «둘 다 난다» 였다

`md_to_video` 사슬 문서 **8건을 전수로 돌려** 쟀다.

| 결과 | 파일 | 줄 수 |
|---|---|---:|
| 실패 | `OCD/OCD.md` | **56** |
| 실패 | `SDD/SDD_Core.md` | 254 |
| 성공 | `SDD/SDD_installer.md` | 149 |
| 성공 | `SDD/030_SDD_skills.md` | 149 |

**세는 규칙**: 「새로 볼 줄이 없다」 4건은 검토자를 부르지 않았으므로 뺀다 — **실호출 4 중 실패 2 = 50%**.

🔴 **크기 가설이 반증됐다** — 56줄짜리가 죽고 149줄짜리가 통과했다. **같은 실행 안에서** 갈렸다.

## 원인 — 읽기 도구 권한

검토자에게 본문을 주지 않고 *「처음부터 끝까지 읽어라」* 라고만 했다.
헤드리스에서는 그 권한을 **물을 수 없어 자동 거부**된다.

```text
a tool required the "read_file" permission that headless mode
cannot prompt for, so it was auto-denied
```

## 🔴 실패율 50% 가 어디에도 안 남았다

스윕 전후로 로그가 **134줄 그대로**였다.
`keep_answer` 가 「지적 1 이상」일 때만 남기는데 **실패 회차는 지적이 없어서** 영영 안 걸린다.

[SR-45](../../SyRS/000_SyRS_ai_agent_skills/011_compliance_watch/010_watch_alarms.md)<!--r779814695026--> 는 *「그 사실이 «남는다»」* 인데 구현은 **알리기만** 했다.

## 무엇을 했나

| # | 무엇 | 자리 |
|:-:|---|---|
| 1 | `keep_failure()` — 실패 갈래 셋에서 남긴다 | `scripts/check_surface.py` |
| 2 | 본문을 줄 번호와 함께 싣는다 · 「읽어라」를 뺀다 | `scripts/gen_surface_prompt.py` |
| 3 | 전달을 **stdin** 으로 — 인자 한계 32,767자를 넘는다 | `scripts/check_surface.py` |
| 4 | §3.11 에 두 소절 | `SDD/020_SDD_rule_monitoring/031_hook_doc.md` |
| 5 | 시험 9건 | `tests/test_gen_surface_prompt.py` · `test_check_surface.py` |

## 실증 — 50% → 0%

같은 전수를 다시 돌리자 **앞서 죽은 둘이 모두 통과**했다.

| 파일 | 앞 회차 | 이번 |
|---|---|---|
| `OCD/OCD.md` | 권한 거부 | 🟢 물음 5 · 지적 0 |
| `SDD/SDD_Core.md` | 권한 거부 | 🟢 물음 3 · **지적 2** |

🔴 **「통과」가 아니라 「판정했다」가 증거다** — `C2`(후보 밖 세 줄)·`S1` 좌표가 실제로 나왔다.
본문을 읽지 못했으면 줄 번호를 낼 수 없다.

`pytest tests` 는 **1043 passed · 1 xfailed** 이고, 로그는 **134 → 137** 로 늘었다.
