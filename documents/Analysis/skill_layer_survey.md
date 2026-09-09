---
type: analysis
updated: 2026-08-28
status: [reviewed, corrected]
tag: t409616123056
source:
  - skills/
---

# 스킬 층 실측 — 2026-08-14 스냅샷

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **무엇** | `skills/` 전수를 재어 설계에 적을 **구조**를 뽑았다 |
| **왜** | [`SDD_skills`](../SDD/030_SDD_skills.md)<!--r455557823047--> 이 묶음 표에서 멈춰 있었다 |
| **수명주기** | **[박제]** — 그날의 사실이다. 나중에 갱신하지 않는다(작업 원칙 [WP-21]<!--r476959438020-->) |
| **경위** | [`Works/skill_layer_fill`](../Works/skill_layer_fill/work_plan.md)<!--r218628221406--> Phase A |

> **이 문서가 쓰는 기호**([체계 §1.2]<!--r786734686802-->): 🟢 **있다** · ❌ **없다**

> **정정 (2026-08-28)** — 본문 §1·§5 의 수치 **셋이 틀렸다.**
> 용어 요약표 «7 / 10» 은 `pandoc-slide-optimizer` 를 🟢 로 센 **오기**이고(그 파일은 2026-06-13 이후
> 안 바뀌었고 용어 요약표가 없다), `0.1.0` «8» 은 **7** 이다 — §1 은 스킬을 **10** 개 적는데
> §5 표의 합이 **11** 이라 **이 문서 안에서 검산된다.**
> SSOT 배너 «3 / 10» 은 **재현되지 않는다** — 어떤 문구를 배너로 셌는지(count) 적혀 있지 않다.
> 같은 커밋의 트리를 낱말 넷으로 다시 세면 **6** 이다.
> 근거: `documents/Works/skill_spec_retrofit/count_skill_spec.py --rev <이 문서를 만든 커밋>^`
>
> 🔴 **§2~§4·§6·§7 은 그대로다** — 틀린 것은 위 세 수치뿐이다.

> 🔴 **수치는 여기가 정본이다.** 설계·계획서는 링크만 건다 — 옮겨 적으면 갈라진다.

---

## 1. 전수 표 (2026-08-14 스냅샷)

| 스킬 | bytes | H2 | 용어표 |
|---|---:|---:|:-:|
| `doc-work` | 27,806 | 8 | 🟢 |
| `doc-verify` | 24,746 | 7 | 🟢 |
| `doc-place` | 14,570 | 7 | 🟢 |
| `subtree-absorb` | 11,431 | 9 | 🟢 |
| `wiki-compile` | 10,543 | 10 | ❌ |
| `change-contract` | 9,005 | 10 | 🟢 |
| `wiki-consult` | 8,666 | 7 | ❌ |
| `doc-trace` | 8,244 | 6 | 🟢 |
| `pandoc-slide-optimizer` | 2,425 | 6 | ~~🟢~~ → ❌ |
| `pilot-hello` | 471 | 1 | ❌ |

**분량이 59배 벌어진다** — 471B ~ 27.8KB.
용어 요약표는 ~~**7 / 10**~~ → **6 / 10**. SSOT 배너(*"규칙 전문은 여기 없다"*)는 ~~**3 / 10**~~ → **6 / 10** 이다(낱말 넷 기준).

---

## 2. 절 구조가 수렴하지 않았다

| 표제 계열 | 몇 건 |
|---|:-:|
| 용어 요약표 | 7 |
| `0. 언제 부르나` 류 | 3 |
| `자주 틀리는 곳` | 3 |
| `변경 이력` | 2 (`wiki-*` 만) |

**전 스킬 공통인 표제가 하나도 없다.**
`doc-*` 넷만 `0.` 로 시작하는 형태를 공유하고, `wiki-*` 둘은 자기들끼리 다른 형태다.
`pandoc-slide-optimizer` 는 **영어**이고 `Overview / Dependencies / Quick Start` 를 쓴다.

---

## 3. 부속 자원 — 다섯 스킬만 갖는다

| 스킬 | 폴더 | 무엇 |
|---|---|---|
| `pandoc-slide-optimizer` | `scripts/` | `optimize_slides.py` |
| `pilot-hello` | `scripts/` | `hello.py` |
| `change-contract` | `templates/` | `change_contract.yaml` |
| `wiki-compile` | `references/` | `pass-prompts.md` |
| `wiki-consult` | `references/` | `consult-recipes.md` |

---

## 4. 🔴 엔진이 두 자리에 산다

**이것이 이 조사에서 가장 큰 발견이다.**

| 자리 | 무엇 | 누가 쓰나 |
|---|---|---|
| 저장소 `scripts/` | `check_docs` 등 **10개** | skill 여럿 · hook · `check_all` |
| skill 안 `scripts/` | 2개 | **그 skill 만** |

`doc-*` 넷은 **자기 엔진을 하나도 갖지 않는다** — 저장소 `scripts/` 를 부른다.
`change-contract` 의 엔진도 저장소 `scripts/check_change_contract.py` 이고,
그 skill 폴더에는 **템플릿만** 있다.

**가르는 축은 「공유하는가」다.** 둘 이상이 쓰면 저장소로 올라간다.

> **실제로 그 이동이 있었다** — 배포본에 `local-skills/skills/change-contract/scripts/
> check_change_contract.py` 가 남아 있는데 **원본에는 없다.** 엔진이 `scripts/` 로 옮겨 갔고
> 배포기의 prune 이 그 자리를 「해당 없음」으로 넘겼다(2026-08-14 확인).

`wiki-*` 의 엔진(`restore_wiki.py`·`sync_wiki.py`)은 **이 저장소에 없다** — `Dev_Wiki` 쪽이다.
**skill 이 남의 저장소 도구를 부르는 유일한 사례**다.

---

## 5. `version:` 이 갈렸다

| 값 | 몇 개 |
|---|:-:|
| `0.1.0` | ~~8~~ → **7** |
| `8.0.0` | 1 (`pandoc-slide-optimizer`) |
| `0.3.0` · `0.4.0` | 2 (`wiki-*`) |

~~**여덟이 `0.1.0` 에 멈춰 있다.**~~ → **일곱이다**(합이 10 이어야 한다). `doc-work` 은 그 사이 수십 번 바뀌었는데 그대로다.
올리는 규칙이 어디에도 없다.

---

## 6. 규격이 두 곳에 적혀 있다

`skills/README.md`(2026-06-13 · `type: reference`)가 **폴더 규격**을 이미 갖는다 —
`SKILL.md` frontmatter 4필드 · `scripts/` 절대경로 금지 · `references/` 옵션.

설계 문서에는 그것이 **한 줄도 없다.** 같은 사실이 두 곳에 있으면 반드시 갈라진다.

---

## 7. 감시 — 설계에 없는 것

| 무엇 | 실물 |
|---|---|
| `check_all` **6단계** | `check_docs.py --docs skills` |
| 기준선 | `skills/.doc_warnings.json` |
| `hook H2` | `WATCHED_TREES` 에 `skills` 가 든다 |

**셋 다 설계에 한 줄도 없다.** *"이 층이 어떻게 감시되나"* 에 답할 자리가 없었다.

---

## 변경이력

- **2026-08-28** — **정정.** 수치 셋을 고쳤다 — 용어표 7→**6**(`pandoc` 오기) ·
  `0.1.0` 8→**7**(§1 과 §5 가 서로 안 맞았다) · 배너 3→**6**(재현 불가, 낱말 넷 기준).
  **본문은 지우지 않고 취소선으로 병기**했다([체계 §6.3]<!--r667619027834--> (c)).
  경위: [`skill_spec_retrofit`](../Works/skill_spec_retrofit/walkthrough.md)<!--r537623677388-->

- **2026-08-14** — 최초 작성. 박제.

## 용어 요약표

| 용어 | 쉬운 설명 |
|------|-----------|
| 공유 엔진 / 전용 엔진 | 저장소 `scripts/` 의 것 / skill 폴더 안의 것 |
| SSOT 배너 | *"규칙 전문은 여기 없다"* 를 머리에 적어 정본을 가리키는 문단 |
| 부속 자원 | `SKILL.md` 곁의 `scripts/`·`templates/`·`references/` |
| prune | 배포기가 **원본에 없는 배포본 파일**을 지우는 단계 |
| 스냅샷 | 그날의 사실을 굳힌 기록. 날짜를 밝히고 갱신하지 않는다 |
