---
type: work_plan
updated: 2026-09-10
status: closed
tag: t458273192670
source:
  - documents/change_contract.yaml
---

# 판 올림 환기가 «생성물» 에 울지 않게 한다 — 계획

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **상위** | [SR-110]<!--r775485948922--> — *「규격 조각이나 **검사 코드**를 고친 채」* 알린다. 생성물은 그것이 아니다 |
| **대기열** | `Q-241` |
| **진척** | [work_task.md](work_task.md)<!--r830373027746--> · 결과는 [walkthrough.md](walkthrough.md)<!--r334426063042-->(마감 때) |
| **작성자** | Claude (Opus 5, 1M context) |

> **이 문서가 쓰는 기호**: 🔴 **가장 자주 틀리는 곳** · 🟢 **끝남** · ⬜ **아직**

---

## 1. 실측 — 발동의 «절반» 이 소음이다

**2026-09-10 · 최근 60일**(스냅샷 — 이후 갱신하지 않는다).

| 무엇 | 값 |
|---|--:|
| 규격 조각(`documentation_system/*.md`)을 건드린 커밋 | 572 |
| 이행표를 함께 고침(= 판을 올림) → 조용 | 22 |
| 🔴 **판을 안 올렸는데 트리거가 «생성물뿐»** | **278 (49%)** |

**세는 규칙** — 커밋의 변경 파일에서 `documents/documentation_system/*.md` 를 뽑고,
`migration_table.md` 가 없으면 「판 안 올림」으로, 나머지가 `Tag.md`·`Tag_external.md`·`CHANGELOG.md`
뿐이면 「생성물뿐」으로 센다.

**표본은 전부 `Tag.md` 하나였다** — 대기열 등록·ADR 기각·분석 기록처럼
**규격을 안 고친 작업**이 사전을 갱신하며 걸렸다.

## 2. 🔴 대기열 항목의 규칙 이름이 틀렸다

`Q-241` 은 `code-changed-edition` 이 울었다고 적었으나,
그 규칙의 `when.files` 는 `scripts/*.py`·`hooks/*.py` 라 **`Tag.md` 에 닿지 않는다.**

**운 것은 `spec-changed-edition-judgment`** 다(`when.files = documents/documentation_system/*.md`).
두 규칙이 **같은 `answered_by`** 를 가져 헷갈린 것으로 보인다.

## 3. 고칠 것 둘 — 순서가 있다

| # | 무엇 | 왜 |
|:-:|---|---|
| **A** | `spec-changed-edition-judgment` 의 `when.exclude` 에 생성물 셋 | **거짓 발화**를 없앤다(49%) |
| **B** | 두 규칙의 `answered_by.files` 에 `documents/Decisions/**` | **참 발화를 닫을 자리**를 만든다 |

**둘 다 필요하다.** A 만 하면 ADR 로 닫는 기각에서 여전히 적을 곳이 없고,
B 만 하면 소음이 그대로다.

🔴 **`when.exclude` 는 이미 있는 문법이다** — 새로 만들지 않는다.
같은 파일이 `980_glossary.md` 를 그렇게 빼고 있다.

## 4. 판을 올릴지

**착수 뒤 `doc-edition` §2 로 정한다.** 지금 단정하지 않는다 —
`documents/change_contract.yaml` 은 **이 저장소 고유 계약**이고,
따르는 저장소에 그 규칙이 없다(실측: `md_to_video` 확인).

## 변경이력

- **2026-09-10** — 작성.

## 용어 요약표

| 용어 | 쉬운 설명 |
|---|---|
| 거짓 발화 | 고칠 것이 없는데 우는 것. 쌓이면 규칙 자체가 무시된다 |
| `answered_by` | *「그 일은 안 하기로 정했다」* 를 적으면 규칙이 침묵하는 장치 |
| 생성물 | 기계가 만드는 파일. 사람이 「고쳤다」고 보기 어렵다 |
