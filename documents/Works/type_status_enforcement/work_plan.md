---
type: work_plan
updated: 2026-08-16
status: closed
tag: t261064129284
source:
  - scripts/check_docs.py
  - documents/documentation_system/050_format.md
---

# `type`·`status` 규격을 코드가 받게 한다 — 계획

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| 무엇 | `type` 12개 등재 · `status` 집합화 · 새 검사 `F5`·`W14` — **예정 50** |
| 왜 | 규격에만 있고 **검사기가 거부한다** — 값을 못 붙이니 예정 51 이 막혀 있다 |
| 상위 링크가 없는 이유 | 규격을 이행하는 것이 아니라 **그 장치를 만드는** 작업이다([체계 §5.9]<!--r333758366061-->) |
| 되는 항목 | `Project_Task.md` §1 진행 중 |

> **이 문서가 쓰는 기호**([체계 §1.2]<!--r786734686802-->): 🟢 **통과** · ⚠ **주의** — 상태 표시 전용

---

## 1. 전환 방식 — 병행 수용 (사용자 결정 2026-08-16)

| 안 | 대가 |
|---|---|
| **병행 수용**(채택) | 새 12개 + 옛 4개를 **둘 다 받는다** · 전환 동안 판정이 둘로 갈린다 |
| 동시 전환(기각) | 약 **690건**을 한 판에 — 되돌릴 지점이 없다 |

**규칙 한 줄은 «모르는 것은 판정하지 않는다» 다.**
`type: log` 은 다섯 종류를 덮으므로 새 검사 둘이 **건너뛴다** —
그 값은 예정 51 이 부착할수록 자란다.

**옛 값 넷의 회수는 셋째 단계다** — 개명 때 `subtree pull` 이 옛 파일을
되살린 실사고가 있어, 회수를 부착과 같은 판에 두지 않는다.

## 2. 범위 — 여섯 덩어리

| # | 무엇 | 크기 |
|:-:|---|---|
| A | `type` 12개를 **세 자리에** 등재 | 표 셋 |
| B | `status` 집합화 · `withdrawn` 제거 | **10곳 · 4파일** |
| C | **`검사 F5`** — `type` × `status` + 같은 축 중복 | 신설 |
| D | **`검사 W14`** — 최상위 구역 필수 · 래칫 | 신설 |
| E | 수명주기 유도 단순화 — `NAME_LIFECYCLE` 폐기 | 소 |
| F | 체계·skill 표 — `검사 D3` 이 일치를 센다(count) | 문서 |

## 3. `status` 집합화 — 어떻게

**파서는 고치지 않는다.** `load()` 는 원문을 담고 **프로퍼티가 해석**한다 —
파서를 고치면 `type`·`updated` 까지 값 모양이 바뀌어 무관한 자리가 흔들린다.

| 자리 | 목록일 때 |
|---|---|
| 비교 10곳 | `== "closed"` → **`"closed" in doc.status`** |
| `검사 F2` | **원소마다** 판정하고 어느 값이 규격 밖인지 이름을 낸다 |
| Phase 색인 | **우선순위로 하나** — `closed` > `draft` > `skeleton` |

**중복 파서 다섯은 합치지 않는다** — 사건 트리거로 남긴다(§6).

## 4. 착수 전 발견 — 규격이 「같은 축 중복」을 안 막는다

[체계 §5.2.1]<!--r497268568364--> 은 *"축이 넷"* 이라 하고 *"목록을 허용한다"* 고만 적는다.
그러면 `[draft, reviewed]` 가 **합법**이 된다 — 축 1 이 둘이다.

`[closed, accepted]` 는 `검사 F5` 가 저절로 잡지만(계열이 하나로 정해진다),
같은 축 중복은 **아무도 안 잡는다.** 규격에 한 줄을 더한다.

## 5. 조율표 — 이 작업의 자리

| Phase | 무엇 | 자리 |
|:---:|------|------|
| A~E | `check_docs.py` · 시험 · 생성기 | [`doc_checker` Phase 95](../../Implementation/rule_monitoring/doc_checker/feature_task/phase_95.md)<!--r831747313923--> |
| B-2 | `normalize_frontmatter.py` | [`helpers` Phase 03](../../Implementation/rule_monitoring/helpers/feature_task/phase_03.md)<!--r239263396918--> |
| B-3 | `check_doc_staleness.py` | [`relation_checkers` Phase 86](../../Implementation/rule_monitoring/relation_checkers/feature_task/phase_86.md)<!--r429832087895--> |
| F-1 | `SDD/rule_monitoring` 검사 목록 | [`spec_layer` Phase 84](../../Implementation/rule_monitoring/spec_layer/feature_task/phase_84.md)<!--r665879903730--> |
| F-2 | [체계 §5.2]<!--r703342184161-->.x · §4.6 | [`documentation_system` Phase 97](../../Implementation/documentation_system/doc_rules/feature_task/phase_97.md)<!--r635265189176--> |
| F-3 | `doc-work`·`doc-verify` 표 | [`doc_procedure` Phase 12](../../Implementation/skills/doc_procedure/feature_task/phase_12.md)<!--r138902583508--> |
| G | 판정·기록 | **여기**(이 폴더) |

## 6. 순서

```text
A 값 등재 → B status 집합 → E 유도 단순화 → C·D 새 검사 → F 표·문서 → G 판정
```

**B 가 C 앞이다** — `F5` 가 축을 세려면 `status` 가 이미 집합이어야 한다.
**회귀 시험은 빨간 채로 먼저 쓴다** — 지금 353건의 전제가 흔들린다.

## 7. 검증 계획

| # | 항목 | 통과 기준 |
|:-:|------|-----------|
| V1 | **병행 수용** | 옛 값 문서 약 690건에서 `검사 F4` **0** |
| V2 | 집합화 | `[closed, corrected]` 가 `F2` 통과 · **박제로 판정** |
| V3 | `F5` | 실측 1건을 잡고 옛 값은 건너뛴다 |
| V4 | `W14` | 기준선 흡수 후 **경고 증가 0** |
| V5 | `검사 D3`·`D4` | 세 목록에 `F5`·`W14` 가 함께 |
| V6 | 회귀 | 353 + 신규 · 세 저장소 `검사 E3` 0 |

**V1 이 판정선 · V2 가 마감선**이다.

## 8. 되돌리기

전부 코드·텍스트다 — 커밋 하나로 되돌린다.
**문서에 값을 부착하지 않으므로** 이 판은 실물을 건드리지 않는다(예정 51 의 몫).

## 변경이력

- **2026-08-16** — 최초 작성.

## 용어 요약표

| 용어 | 쉬운 설명 |
|------|-----------|
| 병행 수용 | 옛 값과 새 값을 **둘 다 받는** 전환 방식 |
| 집합화 | `status` 를 문자열이 아니라 **값들의 모임**으로 읽는 것 |
| 축(axis) | `status` 가 말하는 갈래 넷 — 진행도·종료·결정·정정 |
| 래칫 | 지금 상태를 굳히고 **더 나빠지는 것만** 막는 검사 |
| 겸직 | 한 `type` 값이 수명주기가 다른 **여러 문서**를 덮는 상태 |
