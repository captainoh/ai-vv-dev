---
type: plan
updated: 2026-08-14
status: draft
source:
  - documents/System_Design/skill_layer_design.md
  - skills/doc-work/SKILL.md
  - skills/doc-verify/SKILL.md
  - skills/doc-place/SKILL.md
  - skills/doc-trace/SKILL.md
---

# 문서 절차 스킬 묶음 — 계획

| 항목 | 내용 |
|------|------|
| **상위** | [`System_Design/skill_layer_design`](../../../System_Design/skill_layer_design.md) §2 — 그 위는 설계가 가리킨다(체계 §4.9 상향 단일) |
| **대상** | `doc-work` · `doc-verify` · `doc-place` · `doc-trace` — **함께 바뀌는 네 스킬** |
| **수명주기** | **[갱신]** — 이들이 살아 있는 동안 계속 고친다 |
| **만든 경위(박제)** | [`Works/skillization`](../../../Works/skillization/implementation_plan.md) (2026-07-29 완료) |
| **작성자** | Claude (Opus 5, 1M context) |

> [!NOTE]
> **이 폴더는 «앞으로» 를 담는다.** 2026-07-29 에 무엇을 왜 만들었는지는
> `Works/skillization` 이 **박제로** 갖는다 — 옮기지 않았다(체계 §0.1 · v7.22 소급 금지).
> 여기는 *"이 셋이 **지금** 어떻게 분업하고 있나"* 와 앞으로의 변경을 적는다.

---

## 1. 왜 한 묶음으로 두나

넷 다 **같은 정본**(문서 관리 체계)을 가리키고 **같이 바뀐다.**

| 스킬 | 답하는 질문 | 언제 부르나 |
|---|---|---|
| `doc-work` | *"무엇을 남겨야 하나"* | 작업 **시작·종료** |
| `doc-place` | *"이 문서를 어디에 두나"* | 새 문서를 만들 때 |
| `doc-verify` | *"결함이 있나, 무엇이 오탐인가"* | 커밋 전·마이그레이션 후 |
| `doc-trace` | *"고친 코드에서 «어느 문서» 를 봐야 하나"* | hook `H3` 발화 · 이름을 바꿨을 때 |

**갈라 두면 한쪽만 고치게 된다.** 체계 v7.17 에서 실제로 났다 —
`doc-verify` 는 검사 13종, `doc-work` 은 10종이었고 **빠뜨린 3종이 서로 달랐다.**
정본이 불완전해 파생본이 각자 다르게 채운 결과였다.

---

## 2. 이 묶음이 지키는 제약

| 제약 | 내용 |
|---|---|
| **규칙 전문을 베끼지 않는다** | 절 번호로 가리킨다. 베끼면 네 번째 파생본이 된다 |
| **검사 코드 목록은 전수여야 한다** | 체계 §4.6 이 정본 — 어느 skill 도 부분집합을 갖지 않는다 |
| **판정을 만들지 않는다** | `doc-trace` 가 후보만 내고 고르지 않는 근거 — `SyRS` `SR-28` |
| **오탐을 믿고 고치지 않는다** | `doc-verify` 가 못 박은 원칙. 그래서 `--fix` 를 만들지 않았다.<br>2026-08-06 에 **경고 기준선**이 그 원칙의 짝을 얻었다 — 늘었을 때 **정탐이면 고치고 오탐이면 기준선을 올린다**([SDD](../../../System_Design/rule_monitoring_design.md) §5.2) |

---

## 3. 현재 구조

```text
skills/
├─ doc-work/SKILL.md      시작·종료 절차 · 3종을 다 만든다(v7.23)
├─ doc-place/SKILL.md     내용으로 배치를 판정 (폴더 이름이 아니라)
├─ doc-verify/SKILL.md    check_docs.py 실행 + 결과 읽기
└─ doc-trace/SKILL.md     고친 코드 → 볼 문서 찾기 (역인덱스·변경 계약·grep)
```

**넷의 방향이 다르다** — `doc-work` 은 **시간**(앞뒤), `doc-place` 는 **자리**,
`doc-verify` 는 **상태**, `doc-trace` 는 **관계**(코드 → 문서)를 본다.

**사용법은 각 `SKILL.md` 가 정본이다.** 여기 옮겨 적지 않는다.

---

## 4. 변경 이력 — 이 묶음에 무엇이 있었나

| 시점 | 무엇 | 어디에 |
|---|---|---|
| 2026-07-29 | 세 스킬 신설 | [`Works/skillization`](../../../Works/skillization/implementation_plan.md) |
| 2026-08-01 | `doc-verify` 에 `--all-roots` + 「고치지는 않는다」 경고 | [`rule_monitoring`](../../rule_monitoring/Work_Task.md) Phase 13 |
| 2026-08-04 | **`doc-trace` 신설** — `SR-36` 이 비워 둔 「찾는 절차」 | [`rule_monitoring`](../../rule_monitoring/Work_Task.md) Phase 4 |
| 2026-08-09 | 판정 축을 체계에 맞췄다(`doc-place`·`doc-work`) | [Phase 1](Work_Task/phase_01.md) |
| 2026-08-13 | **`doc-work` 에 「너무 많다」 쪽** — §1.5 금지문 · §2.3 예정 줄 삭제 · §5 한 행 | [Phase 2](Work_Task/phase_02.md) |
| 2026-08-14 | 표기 정리(`W9`·`W2`) · 기호 정의 한 줄 — **내용은 안 바뀌었다** | [`Works/skills_axis_cleanup`](../../../Works/skills_axis_cleanup/walkthrough.md) |
| 2026-08-14 | **걸치는 작업 지목** — `doc-place` 1-b · `doc-work` §1.2(체계 v8.43) | [Phase 3](Work_Task/phase_03.md) |
| 2026-08-14 | **예정 항목을 닫을 때 볼 것 둘** — 역방향 확인 · 트리거 발동 반영 | [Phase 4](Work_Task/phase_04.md) |
| 2026-08-14 | **`doc-work` §2.7 을 「근거 diff 를 먼저」로** — 「부분 신선」 | [Phase 5](Work_Task/phase_05.md) |
| 2026-08-14 | 두 skill 절에 **`check_all` 7단계**(작업공간 축) 등재 | [Phase 6](Work_Task/phase_06.md) |

**2026-08-01 항목이 이 폴더가 생긴 이유다.** 스킬을 고쳤는데 적을 자리가 없어
**감시 층 폴더에 얹었다.** 앞으로 같은 변경은 여기 적는다.

---

## 5. 다음에 손댈 때 함께 볼 것

**개수를 적지 않는다** — 「셋」이라 적어 둔 뒤 `doc-trace` 가 붙자 낡았다(2026-08-14 정정).
`doc-work` §4 의 `D4` 행이 같은 이유로 그렇게 정한다.

- **이 묶음의 스킬 하나를 고치면 나머지의 같은 항목**을 본다(§1 표가 대상 목록이다).
- **검사 코드**를 늘리면 **전수 목록**이 일치해야 한다 — 체계 §4.6 · `doc-verify` §3 ·
  `doc-work` §4. **`검사 D3`** 가 이 셋을 대조한다.
- **`check_all` 단계**를 늘리면 **두 skill 절**에 등재한다 —
  [`doc-verify`](../../../../skills/doc-verify/SKILL.md) §1 ·
  [`doc-work`](../../../../skills/doc-work/SKILL.md) §2.7.
  **`검사 D4`** 가 대조하나 **스크립트 이름으로 세므로** 같은 스크립트를 쓰는 단계는
  강제하지 못한다(6·7단계가 그랬다). 시험이 대신 지킨다.
- 규칙 문장을 넣고 싶어지면 **절 번호로 대체**한다.

### 5.1 변경 계약이 거는 자리

| 규칙 | 언제 | 무엇을 보라 하나 |
|---|---|---|
| `doc-system-axis-to-skill` | 체계의 **배치 판정 축**을 고쳤을 때 | `doc-place` · `doc-work` |
| `checker-to-skill` | **검사 묶음**이 바뀌었을 때 | `doc-verify` · `doc-work` |

정본은 [`change_contract.yaml`](../../../change_contract.yaml) 이다. 여기 옮겨 적지 않는다.

---

## 변경이력

- **2026-08-15 (2차)** — 두 skill 의 신선도 명령줄에 **`--all-roots`** 를 반영했다.
  `doc-verify` §1 에는 **8단계와 대가가 다른 이유**를 한 문단으로 적었다 —
  같은 옵션 이름이라 *"왜 하나는 단계를 더하고 하나는 바꾸나"* 가 곧 되물어질 자리다.
- **2026-08-15** — 두 skill 의 **검사 코드 표에 `D7`**(Unit 발췌 누락)을 등재했다.
  이쪽은 **`검사 D3` 가 강제한다** — 코드는 세 목록을 대조하므로 빠뜨리면 그 자리에서 뜬다.
  아래 7단계 건과 반대 방향이다: **단계**는 이름으로 세어 침묵하고 **코드**는 잡힌다.

- **2026-08-14** — 두 skill 의 검사 절에 **`check_all` 7단계**(작업공간 축)를 등재했다.
  🔴 **`검사 D4` 가 강제하지 못하는 자리다** — `D4` 는 **스크립트 이름**으로 세는데
  `check_docs` 는 이미 두 절에 있어 침묵한다. 6단계 때 `doc-verify` §1 이 적어 둔 그대로다.
  **손으로 등재하고 시험이 대신 지킨다**(`tests/test_check_all.py`).

- **2026-08-01** — 최초 작성. 체계 **v7.22**(배치 판별을 산출물 기준으로)에 따라
  **스킬을 키우는 자리**로 신설했다. **`Works/skillization` 을 옮기지 않았다** —
  그것은 `closed` 박제이고, 박제를 갱신형 폴더에 넣으면 수명주기가 어긋난다.
  과거는 링크로 잇고 **앞으로의 변경만** 여기 쌓는다.

---

## 📖 용어 요약표 (`[17]`)

| 용어 | 쉬운 설명 |
|------|-----------|
| 묶음 | 함께 바뀌는 스킬끼리 묶은 단위 |
| 파생본 | 정본을 베껴 만든 사본. 정본이 바뀌면 조용히 갈라진다 |
| 전수(全數) 목록 | *"여기 없는 것은 없다"* 로 못 박은 목록 |
| 오탐 | 정상인 것을 결함으로 잡는 것. 믿고 고치면 더 나빠진다 |
| 박제 | 종료 시 굳혀 더 고치지 않는 문서 |
