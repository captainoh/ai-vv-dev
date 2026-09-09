---
type: phase
updated: 2026-09-09
status: closed
tag: t836885667853
---

# Phase 214 — 재개 문서 문턱을 설정 열쇠로 연다 (2026-09-09)

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **상위** | [계획서](../feature_plan.md)<!--r923254708673--> |
| **설계** | [SDD §5.1](../../../../SDD/020_SDD_rule_monitoring/050_thresholds.md)<!--r214130400267--> — 설정 스키마 |
| **요구** | [SR-72]<!--r126777639369--> — 설정값의 출처를 밝힌다 |
| **변경 대상** | `scripts/check_docs.py` · `SDD` 050_thresholds.md<!--r214130400267--> §5.1 |
| **조율** | [`handoff_stale_knob`](../../../../Works/handoff_stale_knob/work_plan.md)<!--r455944366838--> — 짝은 [Phase 154](../../hooks/feature_task/phase_154.md)<!--r534035443235--> |
| **대기열** | `Q-227` — 이 Phase 와 짝이 함께 닫는다 |

> **이 문서가 쓰는 기호**: 🔴 **가장 자주 틀리는 곳** · 🟢 **끝남**

---

## 무엇을 했나

`Thresholds` 에 **`handoff_stale_days`**(기본 14)를 더했다.

**`config_keys()` 가 `value_fields()` 를 그대로 쓰므로** 필드 하나로 셋이 따라온다 —
`.doccheck.json` 조회 · 우선순위 · `--print-config` 표시.

```text
  handoff_stale_days  14   코드 기본값
```

## 🔴 «손잡이가 있어도 아무도 모르는» 것을 막는다

hook 이 `.doccheck.json` 을 **직접 읽는** 갈래를 버렸다.

| 갈래 | 왜 아닌가 |
|---|---|
| hook 이 직접 읽는다 | 파서가 둘이 되고 **`--print-config` 에 안 뜬다** |
| **`Thresholds` 필드** | 🟢 등재가 곧 노출이다 |

**시험이 그것을 못 박는다** — `config_keys()` 에 이름이 있는지 잰다.

## `task_stale_days` 와 축이 다르다

| 열쇠 | 무엇을 재나 | 쓰는 쪽 |
|---|---|---|
| `task_stale_days` | 진행 중 **항목**(진척서) | `검사 W15` |
| `handoff_stale_days` | **재개 문서** | `hook H1` |

**재는 대상이 달라 값이 갈려도 된다** — 어긋나 있던 것은 값이 아니라 **손잡이의 유무**였다.

🔴 **`check_docs` 는 이 값을 «읽지 않는다»** — 스키마만 갖고 쓰는 것은 hook 이다.
그 사실을 `SDD` §5.1 표의 셋째 칸에 적었다.

## 검증

| 무엇 | 결과 |
|---|---|
| `--print-config` | 🟢 `handoff_stale_days 14 코드 기본값` |
| 설정 덮기 | 🟢 `{"handoff_stale_days": 3}` → 3 |
| 깨진 설정 | 🟢 기본값으로 떨어진다 |
| 회귀 시험 | 🟢 1,337 통과 |

## 남은 것

**없다.** 짝 Phase 와 함께 예정 `Q-227` 을 닫는다.
