---
type: work_task
updated: 2026-08-17
status: closed
tag: t601730437030
---

# 진척 — 진입점·짝 문서의 `type`

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **현재 단계** | **마감** — Phase A~C 전부 완료 |
| **다음 작업** | 없다. 결과는 [walkthrough](walkthrough.md)<!--r216413810685--> 가 갖는다 |
| **차단 요소** | 없음 |

> **이 문서가 쓰는 기호**([체계 §1.2]<!--r786734686802-->): 🟢 **끝남** · ⬜ **아직** — 상태 표시 전용

## Phase A — 규격 🟢 (2026-08-17 · 체계 v8.69)

- [x] [체계 §5.2.0]<!--r227778700382--> — `template` 신설 · `moc` 을 「폴더의 지도」로 확장
- [x] [체계 §5.2.4]<!--r105895485722--> · §5.2 (3) · §3.14 반영
- [x] 짝 문서 — 진입점 예시 `guide` → `moc` · 회수된 `report` 서술 정정
- [x] 판정 근거는 [Phase 99](../../Implementation/documentation_system/doc_rules/feature_task/phase_99.md)<!--r850641425634--> 가 갖는다

## Phase B — 검사기·시험 🟢 (2026-08-17)

- [x] `VALID_TYPE` · `TYPE_LIFECYCLE` · `NEEDS_CHANGELOG`
- [x] `L1` 예외(`rule_file` 옆) · `L4` `FILENAME_TYPES`
- [x] `tests/test_check_docs.py` — 값 목록 · 자리 · 이름 시험 (**377 통과**)
- [x] 판정 근거는 [`doc_checker` Phase 97](../../Implementation/rule_monitoring/doc_checker/feature_task/phase_97.md)<!--r288422277173--> 가 갖는다
- [x] **`doc-trace` 세 갈래 — 고칠 문서 0건**(`hook H3`). 후보 8건은 전부
      박제(Phase·실사고 서술)이거나 **의미를 적고 값을 세지 않아** 이번 변경으로 틀려지지 않았다.
      별건 2건을 찾았다 — 아래 「남긴 관찰」

## Phase C — 실물 🟢 (2026-08-17)

- [x] 진입점 둘 `moc` · 짝 문서 `template` — `검사 L4` 1건이 그 자리에서 닫혔다
- [x] `Decisions/README.md` — `status: reviewed` · 머리글 「성격」 행
- [x] 볼드 15개 제거로 `W5` 해소 · **`W6` 는 표 구조라 래칫이 흡수**(`체계 v8.68` 선례)
- [x] **별건 2건**을 함께 고쳤다(사용자 지시) — `Guide/system_internals` · `SDD` §2.3
- [x] 결과 보고는 [walkthrough](walkthrough.md)<!--r216413810685--> 가 갖는다

## 남긴 관찰 — 이 issue 밖이다

**`doc-trace` 가 찾았으나 이번 변경이 만든 것이 아니다.** 둘 다 `체계 v8.68` 의 잔여다.

| 어디 | 무엇 |
|---|---|
| `Guide/system_internals.md` | 회수된 값 이름(`plan`·`log`·`report`)으로 `L1`↔`L4` 충돌을 설명한다 |
| `SDD/020_SDD_rule_monitoring/020_overview.md` | *"병행 수용"* 이 진행 중인 것처럼 읽힌다 — 이미 끝났다 |

**소급하지 않는다** — 그 문서를 손댈 때 함께 고친다([체계 §1.1]<!--r157026667174-->).

---

## 변경이력

- **2026-08-17** — 신설 · Phase A 완료.

---

## 용어 요약표

**정본은 [용어 요약표](../../documentation_system/980_glossary.md)<!--r702221710856--> 다**(작업 원칙 [WP-17]<!--r615032407641-->).
