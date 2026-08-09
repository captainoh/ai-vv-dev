---
type: sdd
updated: 2026-08-01
status: draft
source:
  - skills/
  - manifest.yaml
  - documents/Guide/workflow.md
---

# 스킬 층 — 설계

| 항목 | 내용 |
|------|------|
| **상위** | [`SyRS`](../SyRS/SyRS.md) **SR-36**(되풀이되는 절차를 skill 로) · **SR-01·02**(하나의 원본에서 CLI 별 배포) |
| **하위** | [`Implementation/Skills/`](../Implementation/) — 각 스킬 묶음의 계획서 |
| **수명주기** | **[갱신]** — 구조가 바뀌면 여기를 고친다 |
| **성격** | 「스킬 층이 지금 어떤 구조인가」. **사용법은 각 `SKILL.md` 가 갖는다**(SSOT) |
| **작성자** | Claude (Opus 5, 1M context) |

> **이 문서가 없어서 스킬을 키울 자리가 없었다.** 2026-08-01 실측 —
> 스킬 9개를 만든 작업이 전부 `Works/`(박제)에 있었고,
> 그래서 `doc-verify` 를 고친 기록이 **감시 층 폴더에 얹혔다.**
> 체계 **v7.22** 가 그 진단으로 나왔다(체계 §1.1 조건 2 — `Implementation/` 은 `System_Design` 짝을 요구한다).

---

## 0. 어느 절이 어느 요구를 이행하나

| 요구 | 이행하는 절 |
|---|---|
| `SR-36` 절차를 skill 로 | **§1** 층의 `boundary` · **§2** 묶음 |
| `SR-01`·`SR-02` 원본 하나 · CLI 별 배포 | **§3** — 상세는 [typed_manifest_design](typed_manifest_design.md) 이 갖는다 |

---

## 1. 스킬이 담는 것과 담지 않는 것

| 담는다 | 담지 않는다 |
|---|---|
| **실행 순서** — 무엇을 어떤 차례로 | **규칙 전문** — 절 번호로 가리킨다 |
| **판정 질문** — 갈림길에서 무엇을 묻나 | 배경·근거 — `Decisions/`·`Analysis/` |
| 명령어 사용법 | 설치·검증 절차 — [`Guide/`](../Guide/install.md) |

**규칙을 베끼지 않는 이유가 이 층의 핵심 제약이다.**
베끼는 순간 **네 번째 파생본**이 되고, 정본이 바뀌면 조용히 갈라진다.
같은 실패를 체계 v7.17 이 이미 겪었다 — `doc-verify` 13종 · `doc-work` 10종으로 갈라졌고
**빠뜨린 3종이 서로 달랐다.**

---

## 2. 묶음 — 함께 움직이는 것끼리

| 묶음 | 스킬 | 왜 한 묶음인가 |
|---|---|---|
| **문서 절차** | `doc-work` · `doc-verify` · `doc-place` · **`doc-trace`** | 같은 체계를 가리키고 **같이 바뀐다** |
| **문서 도구** | `change-contract` | 다른 저장소에도 설치된다 — `boundary`가 다르다 |
| **저장소 운용** | `subtree-absorb` · `wiki-compile` · `wiki-consult` | git·위키 운용 |
| **변환** | `pandoc-slide-optimizer` | 문서 체계와 무관한 독립 도구 |
| **파일럿** | `pilot-hello` | 배포 검증용 — 제품이 아니다 |

**묶음이 `Implementation/Skills/<묶음>/` 의 단위다.** 스킬 하나마다 폴더를 만들지 않는다 —
함께 바뀌는 것을 갈라 두면 **한쪽만 고치는 일이 생긴다.**

**실재하는 Feature** — 없는 묶음은 **만들지 않는다**(빈 폴더 금지 · 체계 §1.1).

| 묶음 | Feature |
|---|---|
| 문서 절차 | [`doc_procedure`](../Implementation/Skills/doc_procedure/implementation_plan.md) |
| **저장소 운용** | [`repo_ops`](../Implementation/Skills/repo_ops/implementation_plan.md) **(2026-08-09 신설)** |
| 변환 | [`pandoc_slide`](../Implementation/Skills/pandoc_slide/implementation_plan.md) |
| 문서 도구 · 파일럿 | **없다** — `change-contract` 는 `boundary` 가 다르고 `pilot-hello` 는 제품이 아니다 |

---

## 3. 배포 — 여기서 정하지 않는다

CLI 별 배포 방식(junction · copy · merge-block · transform)은
[typed_manifest_design](typed_manifest_design.md) 이 갖는다. 여기서는 **`boundary`만** 적는다.

| `boundary` | 내용 |
|---|---|
| 원본 | `skills/` 뿐이다. 배포본을 고치면 다음 동기화에 덮인다 |
| 등록 | `manifest.yaml` — 절차는 [`Guide/workflow`](../Guide/workflow.md) §5.1 이 정본 |
| 인식 확인 | `/skills` 목록이 아니라 **직접 호출**로 한다([`Guide/verify`](../Guide/verify.md) §2-1) |

---

## 4. 여기 없는 것

| 무엇 | 어디에 |
|---|---|
| 각 스킬의 사용법 | 그 스킬의 `SKILL.md` |
| 왜 그렇게 정했나 | [`Decisions/`](../Decisions/0001_change_contract_design.md) · 각 계획서 |
| 만든 경위(박제) | [`Works/skillization`](../Works/skillization/implementation_plan.md) · [`Works/register_antigravity_skill`](../Works/register_antigravity_skill/implementation_plan.md) |
| 설치·검증 절차 | [`Guide/`](../Guide/install.md) |

---

## 변경이력

- **2026-08-04** — **`doc-trace` 를 문서 절차 묶음에 더했다**(§2). 사용자 승인.
  `SyRS` `SR-36` 이 비워 둔 자리 하나를 채운다 — hook `H3` 가 *"검토할 때다"* 까지만 말하고
  **어느 문서인지는 고르지 않는데**(`SR-28`), **찾는 절차가 어디에도 없었다.**
  **새 판정을 만들지 않았다** — 역인덱스 · 변경 계약 · grep 은 **셋 다 이미 있었고**,
  없던 것은 **부르는 차례**뿐이다. 이 문서 §1 이 정한 *"담는 것은 실행 순서"* 에 그대로 맞는다.
  **문서 절차 묶음에 넣은 근거는 «같이 바뀐다» 는 것**이다 — 같은 체계를 가리킨다.
  곁들여 `check_doc_staleness.py` 에 **`--who-uses`**(역인덱스 조회)를 더했다.
  **새 스크립트를 만들지 않은 이유는 자료가 같기 때문**이다 — `source:` 를 읽는 도구가 둘이 되면 갈라진다.

- **2026-08-01** — 최초 작성. 체계 **v7.22** 가 `Implementation/Skills/` 를 열면서
  **짝 조건**으로 요구한 문서다. **새로 지어낸 설계는 없다** —
  `skills/` 실물과 `Guide/`·`SKILL.md` 에 흩어져 있던 구조를 모아 옮겼고, 판단은 링크로 남겼다.
  **묶음(§2)만은 이번에 새로 정했다** — 스킬 하나마다 폴더를 만들면
  **함께 바뀌는 것이 갈라진다**는 판단이며, 실측 근거는 `doc-work`·`doc-verify` 가
  v7.17 에서 서로 다른 부분집합을 가졌던 사고다.

---

## 📖 용어 요약표 (`[17]`)

| 용어 | 쉬운 설명 |
|------|-----------|
| 스킬(skill) | AI CLI 가 **부를 수 있는** 절차 묶음. 문서와 달리 「그 순간에」 뜬다 |
| 묶음 | 함께 바뀌는 스킬끼리 묶은 단위. `Implementation/Skills/<묶음>/` 의 단위다 |
| 파생본 | 정본을 베껴 만든 사본. 정본이 바뀌면 조용히 갈라진다 |
| SSOT | 한 사실의 유일한 원본. 나머지는 링크만 건다 |
| 짝 조건 | `Implementation/` 을 만들려면 `System_Design` 자리도 함께 만들어야 한다(§1.1) |
