---
type: work_task
updated: 2026-09-26
status: closed
tag: t794634256367
---

# 진척 — STALE 쓸이 2회차

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **계획서** | [`work_plan`](work_plan.md)<!--r898439999085--> |
| **성격** | **누적** — 줄을 더하기만 한다 |

---

| # | 단계 | 결과 |
|:-:|---|---|
| 0 | 근거 묶음과 기준선 판을 굳혔다(계획서 §2 표) | 🟢 39쌍 · 13종 |
| 1 | `install/install.ps1`(9) · `install/bootstrap_profile.ps1`(6) | 🟢 결손 — `ac85e60d` 에 Phase 없음 · Phase 07 · 12 를 뒤늦게 세움 |
| 2 | `scripts/gen_tags.py`(7) | 🟢 결손 — 계획서 변경이력에 Phase 44~46 줄 없음 |
| 3 | `SDD_DS`(5) · `SyRS`(2) · `050_format`(2) · `OCD`(1) · `Traceability`(1) · 체계 `README`(1) | 🟢 결손 둘 — `doc_rules` Phase 170 줄 · `invocation_map` 의 `OC-0035` |
| 4 | 폴더 근거 `tests/`(2) · `adapters/`(1) · `skills/`(1) · `skills/doc-edition`(1) | 🟢 결손 — Codex 명령 꼴 · Phase 161 을 뒤늦게 세움 |
| 5 | «산출물 ↔ 기록» 축 관찰(계획서 §4.1) | 🟢 또 나왔고 새 갈래 하나 → [walkthrough §4](walkthrough.md) |
| 6 | 결손 수정 · 읽은 쌍만 기준선 재기록 · `check_all` | 🟢 STALE 58 → **0** · 변경 계약은 판 물음 하나(안 올린다) |

**기준선 재기록 명령**(계획서 V2) — 문서마다 한 번, 판정한 근거만 `--source` 로 줬다.

```powershell
python scripts/check_doc_staleness.py --root . --file <문서> --source <근거> [--source <근거> …] --update
```

**58 = 착수 39 + 작업 중 내 수정이 만든 19** — 결과 판정은 [walkthrough §1 · §3](walkthrough.md).

> **이 문서가 쓰는 기호**: **끝남**은 🟢 · **아직**은 ⬜

---

## 변경이력

- **2026-09-26** — 1~6단계를 마치고 닫았다.

- **2026-09-26** — 신설. 착수 스냅샷 39쌍.
