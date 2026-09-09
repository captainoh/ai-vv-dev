---
type: work_plan
updated: 2026-09-02
status: closed
tag: t852400450545
---

# CLI 규격 면제를 «모양» 으로 바꾸고 `profiles/` 축을 재판정한다

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **무엇** | [Q-81](../../Project_Task/completed_391_420/entry_2026-09-02_profile_shape_exemption.md)<!--r831618032713--> — 배포 조각 폴더에도 문서 검사를 걸 수 있게 한다 |
| **변경 대상** | `020_overview.md` §2.3<!--r132571989905--> 축 표 · `130_tag_integrity.md` 의 「자기 축이 없는 자리」 |
| **진척** | [work_task.md](work_task.md)<!--r855168992643--> · 결과는 [walkthrough](walkthrough.md)<!--r551316516259--> |
| **대기열** | `Project_Task` §2 의 [Q-81](../../Project_Task/completed_391_420/entry_2026-09-02_profile_shape_exemption.md)<!--r831618032713--> — 🟢 **418차로 닫았다**(닻 승계) |

> **이 문서가 쓰는 기호**([체계 §1.2](../../documentation_system/010_notation.md)<!--r786734686802-->):
> 🔴 **가장 자주 틀리는 곳** · 🟢 **끝남·연다** · ⬜ **아직·건너뛴다**

---

## 1. [Q-81](../../Project_Task/completed_391_420/entry_2026-09-02_profile_shape_exemption.md)<!--r831618032713--> 이 요구한 것

> **순서**: (1) 면제를 모양으로 → (2) 서식 축 개방을 **새 ADR** 로 재판정.
> [ADR-0015](../../Decisions/0015_reject_profiles_doc_axis.md)<!--r711563051686--> 는 그때까지 그대로 선다.

**항목이 순서까지 적어 두었다.** 이 계획은 그 둘에 **축 개방과 마감**을 더한다.

## 2. 실측 — 2026-09-02

`python scripts/check_docs.py --docs profiles --root .` (문서 4개).

| 코드 | 건수 | 어디 |
|---|--:|---|
| `W9` 색 원이 줄 머리에 | **16** | `CLAUDE.template.md` 13 · `readable-explanatory.md` 3 |
| `F1` frontmatter 누락 | 6 | `readable-explanatory.md` 3 · 나머지 파일 셋 각 1 |
| `F3` 규격 밖 필드 | 2 | `readable-explanatory.md`(`name`·`description`) |
| `W5`·`W6` | 2 | `CLAUDE.template.md` |
| **합** | **26** | 기준선 없음 |

**2026-08-21 의 21건에서 늘었다** — `W9` 가 11 → 16 이다.
**검사 밖이라 서식이 흘렀다**([Q-81](../../Project_Task/completed_391_420/entry_2026-09-02_profile_shape_exemption.md)<!--r831618032713--> 이 예상한 그대로다).

## 3. Phase 0~6

| Phase | 무엇 | 조건 |
|:-:|---|---|
| 0 | 착수 3종 · `Project_Task` §1 | — |
| 1 | **모양 면제** — 코드 · 시험 | — |
| 2 | 재측정 | — |
| 3 | 서식 정리 · 부트스트랩 재실행 | — |
| 4 | **축 개방 재판정** — 새 ADR | — |
| 5 | 축을 연다 — `check_all` · 두 skill | 🔴 **Phase 4 가 「연다」일 때만** |
| 6 | [Q-81](../../Project_Task/completed_391_420/entry_2026-09-02_profile_shape_exemption.md)<!--r831618032713--> 닫기 — 닻 승계 | — |

## 4. Phase 1 — 면제를 «모양» 으로

```python
# scripts/check_docs.py — check_frontmatter()
- if doc.path.name == SKILL_FILE:
+ if _is_cli_spec(doc):
      return []
```

**판정**: `name`·`description` 이 있고 `type` 이 **없다**.

### 4.1 🔴 적용 범위를 함께 정한다

`--docs` 는 폴더 이름 인자일 뿐이라 면제에 폴더 구분이 없다.
그대로 두면 `documents/` 의 문서가 `type` 을 빼도 조용히 통과한다.

| 갈래 | 판정 |
|---|---|
| 모양만 | 🔴 `documents/` 가 조용해진다 |
| **모양 + `documents/` 밖에서만** | 🟢 **채택** |
| 모양 + 이름 둘 중 하나 | 지금 동작을 안 바꾼다 — 값이 없다 |

### 4.2 🔴 `mutate.py` 도 함께 고친다

`tests/mutate.py` (18) 이 종전 상수 SKILL_FILE 을 갈아 끼워 면제를 무력화한다.
**모양 면제로 바꾸면 그 뮤테이션이 죽는다** — `SKILL.md` 가 모양으로도 걸리기 때문이다.
대상을 `_is_cli_spec` 으로 옮긴다.

## 5. Phase 5 — 번호는 «뒤에» 붙인다

`check_all.py` 가 그 관행을 **두 번** 적어 두었다.

```python
# 🔴 10 은 «번호를 뒤에» 붙였다 — 4 옆이 논리적이나 끼워 넣으면 5~9 가 밀리고,
#    바깥이 「check_all 4단계」처럼 «번호로» 인용한다(검사 D4 · doc-work §2.7).
```

**등재는 두 곳이다** — `STEP_REGISTRIES` 가 `doc-verify` §1 과 `doc-work` §2.7 을 대조한다.

## 6. 하지 않을 것

| 안 하는 것 | 왜 |
|---|---|
| 면제를 **폴더**로 넓히기 | 2026-08-14 에 그러려다 시험에 걸려 되돌렸다 |
| `R1` 정의처 인식 | [ADR-0015](../../Decisions/0015_reject_profiles_doc_axis.md)<!--r711563051686--> §6 의 조건 둘 중 하나다 — **이 작업이 안 찬다** |
| 기존 ADR 본문 수정 | 박제다. 뒤집으면 **새 ADR** 에 `supersedes` 를 적는다 |
| 작업공간 `CLAUDE.md` 손보기 | 배포 산출물이다 — 템플릿을 고치고 부트스트랩을 돌린다 |

---

## 변경이력

- **2026-09-02** — 종료. 축을 **열었다**(`ADR-0034`). 결과는 [walkthrough](walkthrough.md)<!--r551316516259--> 가 갖는다.

- **2026-09-02** — 착수. 실측 26건(§2) · Phase 0~6(§3) · 적용 범위 판정(§4.1).

---

## 📖 용어 요약표 (작업 원칙 [WP-17]<!--r615032407641-->)

| 용어 | 쉬운 설명 |
|---|---|
| 배포 조각 | 다른 파일의 마커 구간에 그대로 끼워지는 본문. frontmatter 를 가질 수 없다 |
| CLI 규격 | AI CLI 로더가 읽는 frontmatter — `name`·`description`. 문서 체계와 **규격이 둘**이다 |
| 검사 축 | 검사기가 훑는 폴더 하나. `--docs <이름>` 으로 연다 |
| 뮤테이션 시험 | 코드를 **일부러 망가뜨려** 시험이 잡는지 보는 것. 안 잡히면 그 자리에 시험이 없다 |
| 기준선(baseline) | 지금 경고를 굳혀 «늘어난 것만» 보고하게 하는 장치 |
