---
type: work_plan
updated: 2026-09-07
status: closed
tag: t487308648506
source:
  - documents/SDD/040_SDD_documentation_system.md
---

# 왕복 앞의 규격버전 견주기 — 계획 (조율형)

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **상위** | [DD-DS-22](../../SDD/040_SDD_documentation_system/032_edition.md)<!--r580151477129--> — [SR-95]<!--r200851714892--> 를 이행한다 |
| **진척** | [work_task.md](work_task.md)<!--r133287511035--> · 결과는 [walkthrough.md](walkthrough.md)<!--r507547059772-->(마감 때) |
| **왜 조율형인가** | 설계는 이 저장소에 있고 **실물은 `triangle_game`** 에 있다 |
| **작성자** | Claude (Opus 5, 1M context) |

> **이 문서가 쓰는 기호**([체계 §1.2]<!--r786734686802-->):
> 🔴 **가장 자주 틀리는 곳** · 🟢 **끝남·통과** · ⬜ **아직** — 상태 표시 전용

---

## 1. 배경 — 견줄 값이 어느 쪽에도 없다

`triangle_game` 은 module 둘(`backend`·`hosting`)을 품고, 그 원 저장소가
`supabase2`·`firebase_proj` 로 따로 산다. **다섯 자리가 다 체계를 채택했다.**

**실측(2026-09-07)** — 다섯 다 `documents/` 를 갖는데 `doc_system_version` 은 **하나도 없다.**

| 자리 | `documents/` | 규격버전 |
|---|:--:|:--:|
| `triangle_game` · `backend` · `hosting` | 🟢 | 🔴 없다 |
| `supabase2` · `firebase_proj` | 🟢 | 🔴 없다 |

**그래서 이 작업은 두 단이다** — 값을 심고, 그 다음에 견준다.
심지 않고 가드부터 넣으면 **「양쪽 다 모름」이라 늘 통과**하고,
그러면 그 가드가 도는지 아닌지를 확인할 길이 없다.

## 2. 무엇을 만드나

`sync_subtree.ps1` 의 `Test-TreeClean` 곁에 **`Test-EditionMatch`** 를 둔다.

- `Invoke-Push`·`Invoke-Pull` — 다르면 **멈춘다**
- `Show-Status` — 멈추지 않고 **보여만 준다**

**새 단계를 앞에 세우지 않는다**([DD-DS-22](../../SDD/040_SDD_documentation_system/032_edition.md)<!--r580151477129-->) —
앞에 세우면 도구를 우회할 길이 생긴다. **있는 전제 검사 자리를 넓힌다.**

## 3. 조율표 — 이 작업의 자리

| 단 | 무엇 | 자리 |
|---|---|---|
| A | 다섯 자리에 `doc_system_version` 을 심는다 | 각 저장소 (여기서 지휘) |
| B | `Test-EditionMatch` · 시험 | 🔴 **`triangle_game`** — 그 저장소의 진척이 갖는다 |
| C | Feature Phase 3 마감 | [`edition_migration`](../../Implementation/documentation_system/edition_migration/feature_task.md)<!--r324476485786--> |

## 4. A단 — 어떤 값을 심나

**`v8.188` 을 심는다.** 지금 규격버전(`v8.189`)이 아니다.

| 갈래 | 왜 안 골랐나 |
|---|---|
| `v8.189` | 🔴 **거짓이 된다** — 그 저장소가 실제로 따라오지 않았다 |
| 실제 판정 | 다섯 저장소를 다 훑어야 하고, 이행표가 소급되지 않아 **근거가 없다** |

**`v8.188` 이 안전한 근거**는 이행표의 「시작」 행이 `v8.189` 라는 것이다 —
그 앞은 조를 것이 없으므로 **거짓을 말하지 않으면서 구간이 성립한다.**

## 5. B단 — PowerShell 이 JSON 을 직접 읽는다

| 갈래 | 값 | 대가 |
|---|---|---|
| `edition_step.py` 를 부른다 | 로직이 한 벌 | 🔴 **옆 저장소 경로를 가정**한다 |
| **JSON 을 직접 읽는다** | 의존이 없다 | 견주기 ~10줄이 두 벌 |

**뒤엣것을 골랐다** — `sync_subtree.ps1` 은 git 도구다.
옆 저장소가 없으면 못 도는 가드를 넣으면 **그 저장소를 못 쓰게 만든다.**
중복되는 것은 *「문자열 비교 + `vN.N` 을 두 정수로 쪼개기」* 뿐이고,
판정 규칙의 정본은 [DD-DS-22](../../SDD/040_SDD_documentation_system/032_edition.md)<!--r580151477129--> 다.

## 6. 범위 밖

- **223판 소급** — 예정 [Q-217](../../Project_Task/completed_451_480/entry_2026-09-07_edition_table_backfill.md)<!--r781012871524-->
- `md_to_video` 의 규격버전 — module 이 없어 견주기 대상이 아니다
- `triangle_game` 을 실제로 최신 규격으로 **이행하는 것** — 가드를 세운 뒤의 일

---

## 변경이력

- **2026-09-07** — 착수. 조율형으로 열었다.

---

## 용어 요약표

| 용어 | 쉬운 설명 |
|---|---|
| 조율형 | 자리가 **둘 이상**인 작업을 잇는 `Works` 폴더. 양방향 링크가 핵심 |
| 견주기 | 양쪽 규격버전을 **맞대어 보는 것**. 다르면 멈춘다 |
| 전제 검사 | 도구가 **일을 시작하기 전에** 조건을 확인하는 자리 |
| 우회 | 도구를 안 쓰고 **직접 명령을 쳐서** 가드를 건너뛰는 것 |
| 모름 | 값이 없어 **판정할 수 없는** 상태. 「통과」로 접으면 침묵이 된다 |
