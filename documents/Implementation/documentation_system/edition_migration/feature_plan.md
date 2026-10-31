---
type: feature_plan
updated: 2026-10-30
status: draft
tag: t549921881512
implements: [DD-DS-18, DD-DS-19, DD-DS-20, DD-DS-21, DD-DS-22, DD-DS-24, DD-DS-25, DD-DS-26, DD-DS-27, DD-DS-28, DD-DS-29]
source:
  - documents/SDD/040_SDD_documentation_system/032_edition.md
  - documents/SDD/040_SDD_documentation_system/033_absorb.md
  - documents/SDD/040_SDD_documentation_system/034_generated.md
  - scripts/gen_migration_table.py
---

# 규격버전 이행 — 구현 계획

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **무엇인가** | 규격이 오를 때 **채택 저장소가 따라오게** 하는 도구 묶음 |
| **상위** | [DD-DS-18](../../../SDD/040_SDD_documentation_system/032_edition.md)<!--r816493811618-->~[DD-DS-22](../../../SDD/040_SDD_documentation_system/032_edition.md)<!--r580151477129--> |
| **진척** | [feature_task](feature_task.md)<!--r324476485786--> |
| **산출물** | `gen_migration_table.py` · `edition_step.py` · `check_docs.py` 의 `검사 D35` · `migration_table.md` |
| **작성자** | Claude (Opus 5, 1M context) |

> **설계 판단은 여기 두지 않는다** — 정본은
> [`SDD` 문서 체계 설계](../../../SDD/040_SDD_documentation_system.md)<!--r808011663892--> 다.
> 이 문서가 답하는 것은 *"어떤 순서로 만들었고 다음에 무엇을 하나"* 뿐이다.

---

## 1. 왜 별도 Feature 인가

`doc_rules` 는 **규칙 문서 자체**를 만들고 유지하는 Feature 이고,
`seed_tool` 은 **문서가 없는 저장소에 심는** 도구다.
이것은 **이미 심은 저장소를 최신 규격으로 올리는** 도구라 셋이 겹치지 않는다.

`seed_tool` 이 선례다 — 새 도구가 오면 새 Feature 를 연다.

## 2. Phase 로 나눈 까닭

**세 층이 서로 다른 자리에 산다.** 한 Phase 로 묶으면 되돌릴 단위가 커진다.

| Phase | 무엇 | 어디 |
|:-:|---|---|
| 1 | 이행표를 세우고 **빈 칸·끊김**을 잰다 | `scripts/` · `check_docs.py` |
| 2 | **구간을 밟는** 이행 도구 — `edition_step.py` | `scripts/` |
| [3](feature_task/phase_03.md)<!--r496988226043--> | 왕복 앞의 **규격버전 견주기** | `tools/sync_subtree.ps1` |

**Phase 1 이 나머지의 재료다** — 이행표가 없으면 구간을 뽑을 수 없고,
구간이 없으면 견주기가 「어디까지 올려야 하나」에 답하지 못한다.

### Phase 2 의 범위 — 도구는 «밟지» 않는다

**진행 관리자다.** [OC-0025]<!--r171016481964--> 6단계가 *「AI 가 그 실행 절차를 밟는다」* 이므로
실행자는 도구가 아니다.

| 도구가 하는 것 | 도구가 «안» 하는 것 |
|---|---|
| 작업 트리가 깨끗한지 본다 | 절차를 실제로 밟기 — **AI** |
| 대상 저장소의 규격버전을 읽는다 | 문서 검사 돌리기 — **AI**(`check_all`) |
| 이행표에서 구간을 뽑는다 | 커밋 — **AI**(작업공간 기본값 · 작업 원칙 [WP-3.11]<!--r251911173712-->) |
| 한 버전을 마쳤을 때 값을 올려 적는다 | |

**양쪽 끝만 잡는다** — 시작 전에 *「여기서 시작해도 되나」*, 한 판을 마친 뒤 *「여기까지 왔다」*.
가운데를 기계에 맡기지 않는 근거는 이행 절차가 **판단이 섞인 일**이라는 것이다 —
`v8.188` 의 절 이동에서 정규식 하나가 저장소를 절반 망가뜨린 적이 있다.

**끝을 기계가 잡으면 짝이 갈릴 수 없다** — 그것이 [SR-94]<!--r243804936609--> 의 원자성을 지키는 최소 장치다.

### 세 모드

| 모드 | 무엇 | 트리 청결 |
|---|---|:--:|
| (기본) | 지금 상태 — 버전 · 구간 길이 | 보고만 |
| `--next` | 다음 밟을 버전 **하나**와 그 절차 | ✅ 요구한다 |
| `--done vN.N` | 그 버전을 마쳤다고 **기록한다** | ❌ 더러운 것이 정상이다 |

**`--next` 가 하나만 내는 것이 요점이다** — 여럿을 내면 사람이 몰아서 밟고
그러면 [SR-94]<!--r243804936609--> 의 「한 버전이 한 커밋」이 깨진다.

## 3. 범위 밖

- **다른 저장소를 실제로 이행하는 것** — 도구가 선 뒤의 일이다
- **223판 소급** — 이행표는 래칫으로 시작한다. 소급은 별도 작업으로 「시작」 행을 내리며 한다
- `doc-migrate` 를 넓히는 것 — 축이 다르다(체계 밖→안 대 옛 버전→새 버전)

---

## 변경이력

- **2026-10-30** — **`DD-DS-27` 이 바뀌었다** — subtree 를 둘 이상 품은 저장소에서는 `git subtree split` 을 부르지 않고, 보내기 · 잇기 · 상태 조회 · 담김 견줌이 모두 손수 지은 결과를 쓴다([SR-180]<!--r885529886844--> 도 받는다).
  실물은 2026-09-17 과 같이 `triangle_game` 의 `tools/sync_subtree.ps1` 이고 그 저장소의 작업자(작업자 AI 세션)가 고친다. **Phase 는 세우지 않았다** — 이 Feature 는 설계가 바뀐 사실만 갖는다.
  경위: [subtree_split_skip 계획서](../../../Works/subtree_split_skip/work_plan.md)<!--r972323426475-->

- **2026-10-23 (2차)** — `edition_step.py` 첫머리 주석의 «커밋은 사람이다» 를 «밟는 것도 커밋하는 것도 도구가 아니다» 로 고쳤다 — 같은 까닭이다. 맡은 자리: [doc_procedure Phase 222](../../skills/doc_procedure/feature_task/phase_222.md)<!--r820810691354-->

- **2026-10-23** — «Phase 2 의 범위» 표의 커밋 칸을 **사람 → AI** 로 고쳤다 — 작업공간 기본값이 «Git 작업은 AI 가 한다» 로 바뀌었다([DD-DS-21]<!--r534190083239--> 와 같은 날).
  그 칸은 2026-09-10(이행 구간 위임) 뒤로 이미 낡아 있었다. Phase 는 세우지 않았다 — 문장 정리다.
  경위: [git_ai_default 계획서](../../../Works/git_ai_default/work_plan.md)<!--r443226902065-->

- **2026-09-28** — [Phase 5](feature_task/phase_05.md)<!--r273114465749--> — 이행표 생성기가 머리를 공용 함수로 이어받고, 내용이 같으면 쓰지 않는다. 머리글 틀의 설계 링크 별명을 사전 쪽으로 맞춰 `--sync-refs` 와의 왕복을 없앴다. `implements` 에 `DD-DS-28` · `DD-DS-29` (대기열 `Q-288`)

- **2026-09-26 (소급)** — **계획서가 가리키지 않던 Phase 1건을 보충한다**(`Q-280`) — 그 Phase 들이 변경 때 이 목록에 오지 않았다.
  **Phase 는 세우지 않았다** — 기록 보충이다. 날짜는 각 Phase 제목의 것이고, 제목에 없으면 그 파일이 처음 커밋된 날이다. 경위: [`phase_plan_link`](../../../Works/phase_plan_link/work_plan.md)<!--r751056622628-->
  - [Phase 4](feature_task/phase_04.md)<!--r254301836881--> — 판 도구가 «다중 루트» 를 알린다 (2026-09-10)

- **2026-09-17** — **`DD-DS-27` 을 받는다** — `git subtree split` 이 죽으면 같은 결과를 지어 보낸다([SR-126]<!--r884240184051-->).
  **실물은 `DD-DS-24`·`DD-DS-26` 과 같이 `triangle_game` 의 `tools/sync_subtree.ps1` 에 있다** — 그 저장소의 대기열 항목이 그 이행을 맡는다. 이 Feature 는 **설계를 받았다는 사실만** 갖는다.
  왜 여기인가 — 왜복 규격은 이 저장소가 내고 도구는 품은 쪽에 산다. 사슬이 저장소를 넘는다.
  경위: `subtree-absorb` 함정 11 · [553차](../../../Project_Task/completed_541_570/entry_2026-09-17_subtree_split_fallback.md)<!--r442352980877-->

- **2026-09-14** — **`DD-DS-25`·`DD-DS-26` 을 받는다** — 왕복 도구가 «이미 담긴 갈림» 을 가르고 보낸 뒤 `--rejoin` 으로 기준점을 옮긴다.
  실물은 `DD-DS-24` 와 같이 `triangle_game` 의 `tools/sync_subtree.ps1` · `tools/edition_lib.ps1` 에 있고, 그 저장소 대기열 28번이 닫았다.
  시험은 그 저장소 `tools/test_edition_lib.ps1`(판정) · `tools/test_sync_subtree.ps1`(시나리오 · 대조군)이 갖는다.
  앞 문서화는 조율형 [`roundtrip_contained_divergence`](../../../Works/roundtrip_contained_divergence/work_plan.md)<!--r350054920577--> 가 갖는다.

- **2026-09-07 (2차)** — Phase 2 를 마쳤다. 도구는 **밟지 않고 양쪽 끝만 잡는다**.

- **2026-09-07** — 신설. Phase 1 을 마쳤다.

---

## 용어 요약표

| 용어 | 쉬운 설명 |
|---|---|
| 이행표 | 규격버전마다 한 줄이 서서 **전이 절차**를 담는 표 |
| 전이 | 이전 버전에서 다음 버전으로 **가는 것**. 이행표 한 줄의 단위 |
| 래칫 | 기존 것을 기준선이 흡수하고 **새것만** 조르는 방식 |
| 구간 | 규격버전 m 다음부터 최신까지의 전이 목록 |
