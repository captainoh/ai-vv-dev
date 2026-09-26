---
type: changelog_entry
updated: 2026-09-26
status: reviewed
tag: t200030524070
---

# 2026-09-26 · v8.238 — 변경 계약이 «그 Feature 계획서가 그 Phase 를 가리키나» 를 본다

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **대상** | 변경 계약 엔진 `scripts/check_change_contract.py`(`0.4.0`) · 공통 계약 `documents/change_contract.common.yaml` 의 `phase-to-feature-plan` · `skills/doc-impl` §4 |
| **색인** | [`CHANGELOG.md`](../CHANGELOG.md)<!--r562333878984--> |
| **성격** | **박제** — 그때의 변경이다 |
| **경위** | [`phase_plan_link`](../../Works/phase_plan_link/work_plan.md)<!--r751056622628--> · 대기열 `Q-280` · `relation_checkers` Phase 226 · `doc_procedure` Phase 214 |

---

## 왜 올리나

**네 갈래 중 둘이 «예» 다**([판올림판정]<!--r822839541044-->).

| 갈래 | 답 |
|---|---|
| 검사가 **새로 울 수 있다** | **예** — 새 Phase 를 더하고 그 Feature 계획서에 **그 Phase 링크 없이** 고치면, 종전에는 ✔ 로 접혔고 이제 ⚠ 로 남는다 |
| **쓸 수 있는 것**이 늘었다 | **예** — 고유 계약(`documents/change_contract.yaml`)에서 `then.from_trigger` · `then.has` 를 쓸 수 있다 |
| 기존 표기가 **규격 밖**이 되었다 | 아니오 — 규격 조각은 안 바뀌었다. «Phase N» 낱말만 적는 꼴이 규격 위반이 되는 것은 아니다 — 계약이 **안 접힐** 뿐이다 |
| **읽는 자리**가 옮겨졌다 | 아니오 |

## 무엇이 바뀌었나

- **엔진 `0.4.0`** — `then` 항목에 키 둘이 생겼다.
  `from_trigger` 는 대상 경로를 **트리거 파일마다** 짓고(`{dir}` · `{name}`), `has` 는 그 대상의 **지금 내용**에 그 글자가 있으면 접는다.
  모르는 자리표시 · 글로브 · `from_trigger` 없는 `has` · `path` 와 함께 적은 것은 규칙 모양 검사가 알린다.
- **공통 규칙 `phase-to-feature-plan`** — 대상이 «아무» 계획서 글로브였던 것을 **그 Feature 계획서**로 좁히고 항목을 둘로 갈랐다 —
  **링크 한 줄**(`feature_task/<그 Phase 파일>` 이 있나) · **frontmatter 두 칸**(그 계획서를 고쳤나).
- **`doc-impl` §4** — Phase 를 닫을 때 넷 → **다섯**. 새 셋째가 *«계획서 변경이력에 그 Phase 링크 한 줄»* 이다.
- **본문 판 표기는 없다** — 규격 조각을 고치지 않았다.

**계기** — 이 저장소에서 Phase 4건이 계획서에 안 실린 채 지나갔다.
계획서의 frontmatter 만 고쳐도, 남의 계획서를 고쳐도 계약이 접혔기 때문이다.

## 따르는 쪽이 할 일

**이행 없음 — 계약이 «덜 접힐» 뿐이다.** 엔진과 공통 규칙은 규격 저장소에 있어 따르는 쪽은 부르기만 한다.

- **새 Phase 를 더하면** 그 Feature 계획서 변경이력에 `[Phase NN](feature_task/phase_NN.md) — 무엇을 했나` 한 줄을 적는다.
  **«Phase N» 낱말만으로는 접히지 않는다** — 계약이 파일 이름으로 잰다.
- **옛 Phase 는 소급하지 않아도 된다** — 계약은 미커밋 변경만 본다. 이미 링크된 Phase 를 고칠 때는 링크 항목이 조용하다.
  (이 저장소는 164건을 소급했다 — 저장소마다 정할 일이다)
- 고유 계약에서 새 키를 쓸 수 있다(선택) — 스키마는 [`Reference/change_contract_internals`](../../Reference/change_contract_internals.md)<!--r259437139087--> 의 「규칙 파일 스키마」 절이 갖는다.
