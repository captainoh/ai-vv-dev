---
type: sdd
updated: 2026-08-15
status: draft
implements: [SR-01, SR-02, SR-36]
source:
  - skills/
  - manifest.yaml
  - documents/Guide/workflow.md
  - documents/Analysis/skill_layer_survey.md
---

# 스킬 층 — 설계

| 항목 | 내용 |
|------|------|
| **상위** | [`SyRS`](../SyRS/SyRS.md) — 요구 ID 는 frontmatter `implements` 가 갖는다(체계 §4.2.5[implements]<!--r619387331328-->) |
| **하위** | [`Implementation/Skills/`](../Implementation/) — 각 스킬 묶음의 계획서 |
| **수명주기** | **[갱신]** — 구조가 바뀌면 여기를 고친다 |
| **성격** | 「스킬 층이 지금 어떤 구조인가」. **사용법은 각 `SKILL.md` 가 갖는다**(SSOT) |
| **작성자** | Claude (Opus 5, 1M context) |

> **이 문서가 없어서 스킬을 키울 자리가 없었다.** 2026-08-01 실측 —
> 스킬 9개를 만든 작업이 전부 `Works/`(박제)에 있었고,
> 그래서 `doc-verify` 를 고친 기록이 **감시 층 폴더에 얹혔다.**
> 체계 **v7.22** 가 그 진단으로 나왔다(체계 §1.1[적용범위]<!--r675127520621--> 조건 2 — `Implementation/` 은 `SDD` 짝을 요구한다).

---

## 0. 어느 절이 어느 요구를 이행하나

| 요구 | 이행하는 절 |
|---|---|
| `SR-36` 절차를 skill 로 | **§1** 층의 `boundary`·구성 · **§2** 묶음 |
| `SR-01`·`SR-02` 원본 하나 · CLI 별 배포 | **§3** — 상세는 [typed_manifest_design](typed_manifest_design.md) 이 갖는다 |
| `SR-32` 규격 이탈 검출 | **§4** — `skills/` 축은 `documents/` 밖이다 |
| `SR-10` 절대경로 금지 | **§1.2** — 엔진이 어디 살든 인자로 받는다 |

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

### 1.1 한 스킬은 무엇으로 이루어지나

```text
skills/<name>/
├─ SKILL.md          frontmatter + 본문 — «필수이자 유일한 필수»
├─ scripts/          그 스킬만 쓰는 엔진 (옵션)
├─ templates/        복사해 쓰는 원본 (옵션)
└─ references/       본문이 길어질 때 떼어 낸 참고 (옵션)
```

| frontmatter | 무엇 |
|---|---|
| `name` | 폴더 이름과 같다 — 호출 이름이다 |
| `description` | 🔴 **모델이 이것을 보고 부를지 정한다** — *"언제 쓰나"* 를 담는다 |
| `version` | 배포 스큐를 눈으로 보게 한다(§1.3) |
| `allowed-tools` | Claude 전용. 다른 CLI 는 `skill_fm` 규칙이 처리한다(§3) |

**부속 셋은 다섯 스킬만 갖는다** — 실측은 [`Analysis`](../Analysis/skill_layer_survey.md) §3.
없는 것이 정상이다. `SKILL.md` 하나로 끝나는 것이 다수다.

**본문이 갖출 것은 셋이다.** 절 이름까지 맞추지는 않는다.

| 무엇 | 왜 |
|---|---|
| **SSOT 배너** | 규칙 정본이 밖에 있으면 **머리에** 적는다 — §1 의 제약이 지켜지는 자리다 |
| **언제 부르나** | 이 층이 푸는 문제가 *"그 순간에 떠오르지 않는다"* 이다(`SR-36`) |
| **용어 요약표** | 작업 원칙 `[17]` — 문서 일반 규칙이다 |

> **소급하지 않는다.** 실측에서 배너는 **3 / 10**, 용어 요약표는 **7 / 10** 이다
> ([`Analysis`](../Analysis/skill_layer_survey.md) §1·§2).
> 「손댈 때 함께」 채운다 — 체계 §5.4[개편범위]<!--r612884306329--> 의 원문자 처리와 같은 방식이다.
>
> **절 이름을 고정하지 않은 근거**는 실측이다 — 전 스킬 공통 표제가 **하나도 없고**,
> `pandoc-slide-optimizer` 는 영어다. 고정하면 그 자리에서 대다수가 위반이 된다.

**`pilot-hello` 는 이 셋에서 «영구 면제» 다** — 「손댈 때 함께」가 아니다.
**제품이 아니라 대조군**이고(§2) 담을 용어가 0 개라, 손대는 날이 와도 판단이 같다.
**그러므로 분모는 열이 아니라 아홉이다.**
근거와 버린 대안: [ADR-0010](../Decisions/0010_pilot_hello_spec_exemption.md)

### 1.2 🔴 엔진은 어디 사나 — 「공유하는가」가 가른다

**이 층에서 가장 자주 틀리는 자리다.**

| 자리 | 조건 | 예 |
|---|---|---|
| **저장소 `scripts/`** | **둘 이상**이 쓴다(skill·hook·`check_all`) | `check_docs.py` |
| **skill 안 `scripts/`** | 그 스킬**만** 쓴다 | `optimize_slides.py` |

`doc-*` 넷은 **자기 엔진을 하나도 갖지 않는다.** `change-contract` 도 엔진은 저장소에 있고
폴더에는 **템플릿만** 둔다 — hook 과 `check_all` 이 같은 엔진을 부르기 때문이다.

> **옮기면 배포본에 껍데기가 남는다 (2026-08-14 실측).**
> 배포본의 `local-skills/skills/change-contract/scripts/check_change_contract.py` 는
> **원본에 없다.** 엔진이 저장소로 올라간 뒤 prune 이 그 자리를 「해당 없음」으로 넘겼다.

**남의 저장소 도구를 부르는 예외가 하나 있다** — `wiki-*` 의 엔진은
`Dev_Wiki` 쪽에 있다. 그래서 그 둘은 **이 저장소만으로 검증할 수 없다.**

### 1.3 `version:` — 최소 규칙

**내용이 바뀌면 올린다.** 표기·서식만 손본 것은 올리지 않는다.

- 근거: 배포 모델이 CLI 마다 달라(§3) **어느 CLI 가 구버전인지**를 눈으로 볼 방법이 이것뿐이다.
- **소급하지 않는다** — 지금 여덟이 `0.1.0` 에 멈춰 있다(`Analysis` §5).
  「손댈 때 함께」 올린다(체계 §5.4[개편범위]<!--r612884306329--> 과 같은 방식).

### 1.4 분량 상한은 **두지 않는다**

- 근거: 471B ~ 27.8KB 로 **59배** 벌어져 있으나 그것이 문제를 낸 **사례가 0건**이다.
- 조건: 사례가 생기면 그때 정한다(체계 §4.5.5[생성기규율]<!--r569348331303-->).
- **`검사 W5`·`W6` 가 이미 가독성 축을 잰다** — 분량은 그 축이 아니다.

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

**실재하는 Feature** — 없는 묶음은 **만들지 않는다**(빈 폴더 금지 · 체계 §1.1[적용범위]<!--r675127520621-->).

| 묶음 | Feature |
|---|---|
| 문서 절차 | [`doc_procedure`](../Implementation/Skills/doc_procedure/feature_plan.md) |
| **저장소 운용** | [`repo_ops`](../Implementation/Skills/repo_ops/feature_plan.md) **(2026-08-09 신설)** |
| 변환 | [`pandoc_slide`](../Implementation/Skills/pandoc_slide/feature_plan.md) |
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

## 4. 이 층은 어떻게 감시되나

**`skills/` 는 `documents/` 밖이다.** 그래서 문서 검사가 **기본 경로로는 닿지 않는다.**

| 장치 | 무엇을 하나 |
|---|---|
| `check_all` **6단계** | `check_docs.py --docs skills` — 축을 따로 돈다 |
| 기준선 | `skills/.doc_warnings.json` — **늘었을 때만** 알린다 |
| `hook H2` | `WATCHED_TREES` 에 `skills` 가 들어 **편집 순간에** 되먹인다 |

> **둘은 짝이다** — 검사하는 축과 **편집 순간에 말해 주는 축**이 같아야 한다.
> 2026-08-13 에 6단계를 넣고 `hook H2` 트리를 안 넓혔더니
> **`skills/` 를 고치는 동안 되먹임이 한 번도 없었고** 경고가 81 → 92 로 늘었다.
> 시험이 그 짝을 지킨다 — `tests/test_hook_watched_trees.py`.

**규격 이탈 검출은 요구 `SR-32` 의 몫이다** — 문서 루트만이 아니라 이 축도 대상이다.

---

## 5. 규격의 정본은 여기다

`skills/README.md` 는 **폴더 안내**이지 규격 정본이 아니다.
구조는 **설계가 갖고**, 그 파일은 링크만 둔다.

- 근거: 같은 규격이 두 곳에 있으면 반드시 갈라진다(SSOT).
- 근거 2: `doc-place` 가 같은 판정을 이미 내렸다 —
  *"저장소 루트 `README.md` 는 절차 정본이 될 수 없다"*(체계 §3.11.2[루트README]<!--r242670707620-->).
- **`SKILL.md` 안의 사용법은 예외다** — 그것은 각 스킬이 정본이다(§6).

---

## 6. 여기 없는 것

| 무엇 | 어디에 |
|---|---|
| 각 스킬의 사용법 | 그 스킬의 `SKILL.md` |
| 왜 그렇게 정했나 | [`Decisions/`](../Decisions/0001_change_contract_design.md) · 각 계획서 |
| 만든 경위(박제) | [`Works/skillization`](../Works/skillization/work_plan.md) · [`Works/register_antigravity_skill`](../Works/register_antigravity_skill/work_plan.md) |
| 설치·검증 절차 | [`Guide/`](../Guide/install.md) |

---

## 변경이력

- **2026-08-14** — **실물 기준으로 채웠다** — §1.1(구성·본문 셋) · §1.2(엔진 위치) ·
  §1.3(`version:`) · §1.4(분량 상한 없음) · **§4 감시** · **§5 정본 자리** 신설.
  종전 §4 「여기 없는 것」은 **§6** 으로 밀렸다(인바운드 참조는 §1·§2 뿐이라 무해하다).
  **가장 큰 발견은 §1.2 다** — 엔진이 두 자리에 살고 가르는 축이 **「공유하는가」**인데
  설계에 한 줄도 없었다. 수치는 [`Analysis`](../Analysis/skill_layer_survey.md) 가 갖는다(작업 원칙 `[21]`).
  **규정 넷은 소급하지 않는다** — 절 규격·`version:` 은 「손댈 때 함께」다.
  경위: [`Works/skill_layer_fill`](../Works/skill_layer_fill/work_plan.md).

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
| 짝 조건 | `Implementation/` 을 만들려면 `SDD` 자리도 함께 만들어야 한다(§1.1) |
