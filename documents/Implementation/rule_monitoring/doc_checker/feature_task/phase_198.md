---
type: phase
updated: 2026-11-27
status: closed
tag: t989537452956
---

# Phase 198 — 개명이 멈춘 자리를 찾아 고쳤다 (2026-09-06)

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **상위** | [계획서](../feature_plan.md)<!--r923254708673--> |
| **조율** | [`chain_entry_rename`](../../../../Works/chain_entry_rename/work_plan.md)<!--r796295916258--> Phase 1 |
| **변경 대상** | `change_contract.common.yaml` · 주석 다섯 · 시험 하나 |

> **닫음**(2026-11-27) — 옛 열린 단위 정리(`Works/old_open_units_cleanup`)에서 닫았다 · 이 파일을 쓴 커밋 `bc1faff2`(제목은 다른 일)에서 했고 계약의 옛 경로가 0건이다 · 조율 Works `chain_entry_rename` 닫힘.

---

## 무엇을 찾았나

**세 축으로 훑고 심어서 확인했다.**

| 축 | 결과 |
|---|---|
| 코드가 박아 둔 문서 경로 18 | 없는 것 1 — `MRS/MRS.md`(도구형이라 정상) |
| 이름 조각 | 없는 것 9 — 전부 옛 이름 목록·타 저장소(정상) |
| 분모 | 진입점 37 · 절 노드 2 · Unit 5 · 설계 항목 56 — **모두 산다** |
| 심어서 확인 | `D31`·`D32`·`D38` **셋 다 운다** |

**죽은 것은 하나였다** — `gen-tags-to-design` 의 `then` 경로가
`SDD/SDD_tag_tool.md` 를 가리켰다(실물은 `050_SDD_tag_tool.md`).

## 같은 사고가 두 번째다

그 규칙 바로 위 주석이 *「2026-09-04 에 «옛 경로» 를 고쳤다」* 라고 적는다.
**주석은 다음 사람에게 경고를 남기지만 경로가 낡는 것 자체를 막지 못한다.**

**계약은 트리거가 서야 `then` 을 본다** — 경로가 죽어도 조용하다.
`check_change_contract.py` 가 `then` 실재를 보긴 하나 **발동한 규칙에 한해서**다.

## 시험이 그것을 못 봤다

`test_change_contract.py` 는 **임시 고정값**으로 돈다 —
그 안의 경로도 낡아 있었지만(`SDD/rule_monitoring/`) 시험이 실패로 알렸고,
**실물 계약의 죽음은 어느 시험도 안 봤다.**

## 무엇을 고쳤나

| 무엇 | 몇 |
|---|---|
| 계약 `then` 경로 | 1 |
| 코드 주석의 옛 경로 | 5 — `surface_check_notice`·`check_surface`·`gen_surface_prompt`·`normalize_frontmatter`·`surface_candidates` |
| `check_docs.py` 주석 | 2 — **역사 서술 하나는 그대로 뒀다** |
| 시험 고정값 | `test_change_contract.py` |

## 되풀이할 수 있게 — 세는 명령

```bash
# 계약의 «죽은 자리» — 트리거가 아무것도 안 물거나 then 경로가 없다
python - <<'PY'
import re, glob
from pathlib import Path
for name in ("documents/change_contract.common.yaml", "documents/change_contract.yaml"):
    rid = None
    for line in Path(name).read_text(encoding="utf-8").split("\n"):
        m = re.match(r"\s*- id:\s*(\S+)", line)
        if m: rid = m.group(1)
        m2 = re.search(r"files:\s*\[(.*)\]", line)
        if m2 and rid:
            for g in re.findall(r'"([^"]+)"', m2.group(1)):
                if not glob.glob(g, recursive=True) and not g.startswith("."):
                    print(f"트리거가 안 문다 {rid}: {g}")
        m3 = re.match(r"\s*- path:\s*(\S+)", line)
        if m3 and rid and "*" not in m3.group(1) and not m3.group(1).startswith("("):
            if not Path(m3.group(1)).exists():
                print(f"then 경로가 없다 {rid}: {m3.group(1)}")
PY
```

**검사로 세우는 것은 예정 `Q-215` 가 갖는다** — 여기서는 명령만 남긴다.

> **2026-09-06 에 섰다** — [Phase 202](phase_202.md)<!--r842383365325--> 의 `contract_health()` 다. 🔴 **축이 «둘» 이었다** — 이 명령은 그중 하나만 잰다.

## 검증

| # | 항목 | 결과 |
|:-:|---|---|
| V5 | 계약 생존 | 죽은 자리 **0** |
| — | 회귀 시험 | **1,210 통과** |
| — | 오류·경고 증가 | **0** |

## 변경이력

- **2026-11-27** — 닫음(`status: closed`) — `Works/old_open_units_cleanup` · Claude Opus 5.5.

- **2026-09-06** — 작성. `G1` 검토 대기 상태로 연다.
