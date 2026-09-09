---
type: phase
updated: 2026-08-16
status: closed
tag: t831747313923
---

## Phase 95 — `type` 12개 등재 · `status` 집합화 · `F5`·`W14` 신설 🟢 (2026-08-16)

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **변경 대상** | `check_docs.py` · `gen_work_task_index.py` |
| **계기** | 조율형 [`type_status_enforcement`](../../../../Works/type_status_enforcement/work_plan.md)<!--r261064129284--> — **A~E** |
| **성격** | 🔴 **병행 수용이다** — 옛 값 넷을 걷지 않는다. 걷으면 약 690건이 즉시 막힌다 |

> **이 문서가 쓰는 기호**([체계 §1.2]<!--r786734686802-->): 🟡 **진행 중** · 🟢 **끝남** — 상태 표시 전용

---

### A `type` 12개를 세 자리에

- [x] `VALID_TYPE` — 새 12개를 더한다 · **옛 4개는 남긴다**
- [x] `TYPE_LIFECYCLE` — 12개의 수명주기([체계 §5.2.0]<!--r227778700382--> 셋째 열)
- [x] `FILENAME_TYPES`·`FOLDER_TYPES` — 새 값을 **함께** 받는다

🔴 **세 자리 규칙이다**(ADR-DS-0010[ADR-DS-0010](../../../../documentation_system/Decisions/ADR-DS-0010_frontmatter_value_needs_three_places.md)<!--r915929018096-->) — 수명주기를 빠뜨리면 `.get(t, UPDATE)` 가
누적을 갱신으로 뒤집는다.

### B `status` 집합화

- [x] `Doc.status` 프로퍼티 — 스칼라도 원소 하나짜리 집합
- [x] 비교 6곳을 «포함» 으로
- [x] `검사 F2` 는 **원소마다** 판정한다
- [x] `withdrawn` 제거 · Phase 색인은 **우선순위**로 하나 고른다

**파서는 안 고친다** — 고치면 `type`·`updated` 까지 값 모양이 바뀐다.

### C `검사 F5` — `type` × `status`

- [x] 축 2·3 을 `type` 계열로 판정한다([체계 §5.2.3]<!--r565838243793-->)
- [x] **같은 축 중복**도 본다 — `[draft, reviewed]`
- [x] 🔴 **옛 값은 건너뛴다** — `log` 은 다섯 종류를 덮어 축을 모른다

### D `검사 W14` — 최상위 구역

- [x] [체계 §5.2.4]<!--r105895485722--> 표대로 머리글 표·변경이력·용어 요약표를 본다
- [x] **새 임계값을 만들지 않는다** — 기존 경고 기준선이 곧 래칫이다
- [x] 실측 255건이 기준선에 흡수된다

### E 수명주기 유도 단순화

- [x] `NAME_LIFECYCLE`(`glossary.md`) 폐기 — `glossary` 값이 생겼다
- [x] 전이는 셋만 — `work_plan`·`phase`·`runbook`
