---
name: doc-impl
description: "Implementation(구현 층) 문서를 쓰거나 고칠 때 «어디에 무엇을 만들고 무엇은 만들지 않는지» 를 판정한다. 디렉토리 구조(Implementation/<Unit>/<Feature>/) · 2종만 만든다(walkthrough 없음) · feature_task 는 «폴더» 다 · Phase 가 닫힌다(Feature 는 종료되지 않는다) · implements 는 «설계 항목»(DD-) · 색인은 생성기가 만든다 · 조율형을 다룬다. 기계가 잡는 자리(D2·D8·L2·W11·변경 계약)와 사람만 잡는 자리를 갈라 준다. 사용 시점 — 새 Feature 를 열 때, Phase 를 닫을 때, 'Works 인가 Implementation 인가' 싶을 때, 색인이 실물과 어긋날 때."
---

# doc-impl — 구현 층 문서를 쓰는 법

**구현 층에서 가장 자주 틀리는 것은 «내용» 이 아니라 «끝나는 단위» 다.**

> [!IMPORTANT]
> **규칙의 정본은 `documents/documentation_system/` 이다.** 이 skill 은 그것을 옮겨 적지 않고
> **판정 순서로 다시 세운 것**이다 — 값이 어긋나면 **정본이 이긴다**([체계 §4.3]<!--r578290112078--> SSOT).
>
> | 무엇 | 정본 |
> |---|---|
> | 계획서·진척 규격 | [체계](../../documents/documentation_system/03a_chain.md)<!--r374333725022--> §3.5 · §3.6 |
> | 배치와 경로 · 단 수 | [체계](../../documents/documentation_system/01_scope.md)<!--r885277681207--> §1.1 |
> | 작업 문서 3종 · **끝나는 때** | [체계](../../documents/documentation_system/03b_non_chain.md)<!--r150836452926--> §3.8.3 · §3.8.7 · §3.8.8 |
> | `feature_task` 는 폴더 · 색인 | [체계](../../documents/documentation_system/03b_non_chain.md)<!--r150836452926--> §3.13.3 |
> | frontmatter · `implements` | [체계](../../documents/documentation_system/04_format.md)<!--r667921356548--> §4.2 · §4.2.5 |
> | 검사 코드 | [체계](../../documents/documentation_system/04a_checks.md)<!--r480613817871--> §4.6 |

> **짝 skill**: 위층은 [`doc-sdd`](../doc-sdd/SKILL.md) · 작업의 앞뒤는 [`doc-work`](../doc-work/SKILL.md).

---

## 0. 언제 부르나

| 시점 | 왜 |
|---|---|
| **새 Feature 를 열 때** | 자리와 단 수가 그때 굳는다 — 나중에 옮기면 링크가 통째로 끊긴다 |
| **Phase 를 닫을 때** | 🔴 **닫히는 것은 Feature 가 아니라 Phase 다** |
| *"`Works` 인가 `Implementation` 인가"* | 판정 한 줄이 있다(§1) |
| 색인이 실물과 어긋날 때 | 손으로 고치는 자리가 아니다(§4) |

**부르지 않아도 되는 때**: 오타·링크 보수.

---

## 1. 여기인가 아닌가 — 판정 한 줄

> ***"이 작업으로 그것이 «종료» 되는가."***

| 답 | 자리 |
|---|---|
| 종료된다 | **`Works/<issue>/`** — 3종을 만든다 |
| **계속 산다** | **`Implementation/<Unit>/<Feature>/`** — 2종을 만든다 |
| 아무것도 안 고쳤다 | `Analysis/<topic>.md` 하나 |

**「기능/비기능」으로 가르지 않는다** — 규칙서·skill 처럼 **문서이면서 계속 사는** 산출물이 있다.

**자리가 둘 이상이면 조율형이다**([체계 §3.8.8]<!--r135776853986-->) — 조율형 `Works` 를 만들고
**조율표**와 **양방향 링크**를 둔다. 되돌아 링크를 빠뜨리면 **Feature Phase 가 고아가 된다**(실사고 1건).

---

## 2. 디렉토리 구조 — `Implementation/<Unit>/<Feature>/`

```text
documents/Implementation/
  └─ <Unit>/                     ← 산출물 «계열»   예: Deploy · Skills · rule_monitoring
       └─ <Feature>/             ← 그 안의 기능 단위 예: asset_sync · doc_procedure
            ├─ feature_plan.md   ← 계획서 (갱신형)
            └─ feature_task/     ← 🔴 진척은 «폴더» 다
                 ├─ phase_01.md
                 ├─ phase_02.md
                 └─ …
```

| 무엇 | 값 |
|---|---|
| 규격 | `Implementation/<Feature>/` 가 기본이고 **`<Unit>/` 한 단은 선택**이다([체계 §1.1]<!--r675127520621-->) |
| **이 저장소** | **전수 2단** — `deploy` · `skills` · `documentation_system` · `rule_monitoring` · `tag_tool` |
| 언제 `<Unit>` 을 두나 | **산출물 계열이 여럿일 때.** 하나뿐이면 지어내지 않는다 |
| 이름 | **영문**([체계 §4.7.1]<!--r674405830696--> · `검사 W10` 이 폴더명도 본다) |

**`<Unit>` 은 설계의 Unit 과 «같은 이름» 을 쓴다** — 이름이 갈리면
*"어느 설계가 어느 구현으로 갔나"* 가 사람 눈에만 보이고 검색으로는 안 걸린다.

> **없는 Unit 을 지어내지 않는다** — 그 경계가 실재하지 않으면 한 단으로 둔다([체계 §3.8]<!--r255637057060-->).
> 지어낸 계열은 **비어 있는 폴더**로 남고, `검사 D1` 이 그것을 금한다.

---

## 3. 무엇을 만드나 — **2종**이다

| 파일 | `Works/` | **`Implementation/`** |
|---|:---:|:---:|
| 계획서 | `work_plan.md` | **`feature_plan.md`** |
| 진척 | `work_task.md`(파일) | 🔴 **`feature_task/`(폴더)** |
| `walkthrough.md` | ✅ | 🔴 **만들지 않는다** |

**`walkthrough.md` 를 만들지 않는 근거는 「끝나지 않는다」이다**([체계 §3.8.3]<!--r478213905566-->).
Feature 는 종료되지 않으므로 그 자리가 **«끝나지 않는 완료 보고»** 가 된다 —
실측에서 39~350행짜리 보고에 **「그 뒤의 변경」이 덧붙고** 있었다.

**`검사 D8` 이 뒤늦게 잡지만, 여기서 안 만드는 것이 먼저다.**

**Phase 수와 무관하게 전수로 폴더 형태를 쓴다.** 아직 아무것도 안 했으면
`feature_task/phase_01_skeleton.md` 하나를 두고 배너를 넣는다 — 채워지면 그것이 Phase 1 이다.

---

## 4. 끝나는 것은 **Phase** 다

| 무엇 | 종료되나 | `status: closed` |
|---|:---:|:---:|
| `feature_plan` · `feature_task` | ❌ | ❌ **쓰지 않는다**([체계 §4.2.3]<!--r565838243793-->) |
| **`phase_NN.md`** | ✅ | ✅ |

**계획서는 갱신형을 «유지» 한다** — `Works/` 와 정반대다([체계 §3.5]<!--r942332757555-->).

**Phase 를 닫을 때 셋을 함께 한다.**

1. `phase_NN.md` 를 만들고 제목에 **✅ 와 날짜**를 적는다.
2. 그 Phase 가 충족시킨 **요구 ID** 를 적는다.
3. **색인을 다시 만든다** — 손으로 고치지 않는다.

```bash
python scripts/gen_work_task_index.py --root <루트>          # 진입점의 Phase 표를 다시 만든다
python scripts/gen_work_task_index.py --root <루트> --check   # 어긋남만 본다
```

> **1·2 를 빠뜨리면 변경 계약 `requirement-phase-closed` 가 조용해진다.**
> 그 규칙은 **완료 표시(✅)와 요구 ID 를 함께** 요구한다 — 둘 다 있어야
> *"그 요구의 충족 서술이 지금 사실과 맞나"* 를 묻는다. **관행에 기대는 대리 지표다.**

> **진입점의 Phase 표를 손으로 고치지 않는다** — 생성물이라 다음 실행에 덮인다(overwrite).

---

## 5. frontmatter — 위를 가리키는 자리

```yaml
---
type: feature_plan       # 진척은 feature_task · Phase 파일은 phase
updated: 2026-08-25
status: draft            # 🔴 closed 를 쓰지 않는다 — Feature 는 종료되지 않는다
tag: t123456789012       # 파일 닻 — 기계가 심는다
implements: [DD-RM-04, DD-RM-11]   # 🔴 «설계 항목» 이다 — 요구가 아니다
source: [scripts/check_docs.py]
---
```

**`implements` 는 «바로 위» 를 가리킨다** — 구현의 바로 위는 **설계 항목**(`DD-`)이다([체계 §4.2.5]<!--r619387331328-->).

| 흔한 잘못 | 왜 틀렸나 |
|---|---|
| `implements: [SR-32]` | **요구를 직접 가리킨다** — 사슬이 방사형이 된다. `검사 D10` 이 잡는다 |
| 옆 Feature 에서 **베낀 값** | 규격을 지키고도 **엉뚱한 절**을 가리킨다(실측 1건) |

**옆 문서를 복사했으면 `implements` 를 «반드시» 다시 판정한다.**

**머리글 표에는 `상위` 를 둔다** — `검사 L2` 가 잰다(도구형 단층 `Implementation/<기능>/` 한정).
실측에서 「진척」 행은 **9/14** 뿐이었다 — 링크가 없으면 한 줄에서 세부로 내려갈 길이 없다.

---

## 6. `Project_Task` 와의 관계

| 시점 | 무엇 |
|---|---|
| 열 때 | §1 「진행 중」에 **한 줄 + 닫히는 단위 링크** — `feature_task/phase_NN.md` |
| Phase 를 닫을 때 | 그 줄을 **갱신**한다 — 끝난 Phase 를 덧붙여 쌓지 않는다 |
| Feature 가 끝날 때 | 🔴 **그런 시점이 없다** — §3 으로 옮기는 것은 **Phase 단위**다 |

> **실사고(2026-08-13)**: 끝난 Phase 를 §1 에 덧붙이다 **858자**가 됐고
> *"완료라는데 왜 진행 중인가"* 로 읽혔다. `검사 W11` 이 그 자리를 본다.

---

## 7. 쓰지 않는 것 — 여섯

| # | 쓰지 않는 것 | 어디로 | 왜 |
|:--:|---|---|---|
| 1 | **`walkthrough.md`** | — | Feature 는 끝나지 않는다(§3) |
| 2 | `status: closed`(계획서·진척) | — | 닫히는 것은 Phase 다 |
| 3 | **요구 ID 를 `implements` 에** | 설계 항목으로 | 사슬이 방사형이 된다 |
| 4 | 진입점 Phase 표를 **손으로** | 생성기 | 다음 실행에 덮인다 |
| 5 | **설계 내용**(구조·인터페이스) | `SDD` | 여기는 **순서**를 적는 자리다 |
| 6 | 없는 `<Unit>` 을 지어내기 | 한 단으로 | 빈 폴더는 `검사 D1` 이 금한다 |

---

## 8. 끝내기 전 — 자기검사

```bash
python <ai_agent_skills>/scripts/check_all.py --root <프로젝트 루트>
```

| 검사 | 무엇 |
|:--:|---|
| `D2` | 작업 문서 누락 — 🔴 여기는 **2종**이다 |
| `D8` | `Implementation/` 에 **완료 보고가 있다** |
| `D10`·`D11` | `implements` 계열 대조 · 가리킨 `DD-` ID 가 절 제목에 있나 |
| `L2` | 머리글의 `상위` 표기 |
| `D12` | 계열별 **필수 행** — `feature_plan` 은 「진척」, `feature_task` 는 「진입점」(체계 v8.158) |
| `D20` | 계획서가 **자기 진행 상태**를 `source:` 로 걸었다 — `feature_task` 를 걸면 매번 `STALE` |
| `D27` | `implements` 가 **실재하지 않는 `DD-`** 를 가리킨다 |
| `W11` | **진행 중인데 끝나 있다** — 링크한 Phase 가 `closed` 인데 §1 에 남았다 |
| 5단계 | Phase 색인이 실물과 맞나 |

**사람만 잡는 자리** — 아래는 통과해도 틀릴 수 있다.

- [ ] `<Unit>` 이름이 **설계의 Unit 과 같은가**
- [ ] `implements` 를 **옆 Feature 에서 베끼지 않았나** — 가리킨 절을 **열어 보았나**
- [ ] Phase 제목에 **✅ 와 날짜**가 있나 · **요구 ID** 를 적었나
- [ ] 조율형이면 **되돌아 링크**를 두었나
- [ ] 설계 내용이 계획서로 흘러들지 않았나

---

## 9. 흔한 실패 — 전부 실측이다

| 실패 | 무엇이 났나 |
|---|---|
| `Implementation/` 에 완료 보고를 만들었다 | **끝나지 않는 보고**에 「그 뒤의 변경」이 덧붙었다(39~350행) |
| `implements` 를 옆에서 베꼈다 | `regression_tests` 가 **엉뚱한 절**을 가리켰다 |
| 끝난 Phase 를 §1 에 쌓았다 | 한 줄이 **858자** — 「완료인데 진행 중」으로 읽혔다 |
| 진척서를 **파일**로 두었다 | 자라기만 해 어느 Phase 가 열려 있는지 안 보였다(체계 v8.38 이 폴더로 바꿨다) |
| 조율형에서 되돌아 링크를 빠뜨렸다 | **Feature Phase 가 고아**가 됐다 |

**공통점 하나** — **전부 「끝나는 단위를 잘못 잡은」 자리다.**

---

## 📖 용어 요약표

> 체계 전체의 용어 정본은 [`98_glossary.md`](../../documents/documentation_system/98_glossary.md)<!--r702221710856--> 다.

| 용어 | 쉬운 설명 |
|---|---|
| Unit | 산출물 **계열**. `Implementation/<Unit>/` 의 첫 단 |
| Feature | 그 계열 안의 **기능 단위**. 종료되지 않는다 |
| Phase | Feature 안에서 **끝나는** 단위. `feature_task/phase_NN.md` |
| 조율형 | 자리가 둘 이상인 작업을 잇는 `Works` 폴더. **양방향 링크**가 핵심이다 |
| 대리 지표 | 재고 싶은 것 대신 **재기 쉬운 것**을 재는 것 |
