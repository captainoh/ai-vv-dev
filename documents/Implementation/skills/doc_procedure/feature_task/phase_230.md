---
type: phase
updated: 2026-10-29
status: draft
tag: t880987246500
---

## Phase 230 — `doc-coordinate` — 여러 저장소의 일을 나눠 맡기는 절차 (2026-10-29 ~)

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **상위** | [계획서](../feature_plan.md)<!--r682138365086--> · 앞 Phase [229](phase_229.md)<!--r868273319692--> · 설계 [조정절차]<!--r451867470462--> · 요구 [SR-36]<!--r819939602229--> |
| **경위** | 조율형 Phase B — [multi_session_coordination 계획서](../../../../Works/multi_session_coordination/work_plan.md)<!--r269553403061--> |
| **변경 대상** | 설계 [조정절차]<!--r451867470462-->(`DD-SK-02` ~ `DD-SK-09`) · `skills/doc-coordinate/SKILL.md`(새) · `skills/doc-work/SKILL.md` 의 작업자 쪽 소절 · `manifest.yaml` · 호출 지도의 `OC-0041` 행 |
| **상태** | **진행 중** — 설계는 층 검토 승인 뒤 커밋 · 다음은 skill |

---

### 무엇을 하나 (2026-10-29)

조정자가 여러 저장소의 작업자에게 일을 나눠 맡기고 보고를 확인하는 절차를 부를 수 있는 형태로 만든다.
운용 · 요구 · 규격은 조율형 `Works` 와 `doc_rules` 가 갖고, 이 Phase 는 설계 절과 skill 을 갖는다.

### 차례

- [x] 1 설계 — [조정절차]<!--r451867470462--> 와 `DD-SK-02` ~ `DD-SK-09` · 묶음 표 · 이행 선언 → 층 검토(보완 셋 · `DD-SK-09` 는 [SR-44]<!--r587004512699--> 를 받는다)
- [x] 2 skill — `doc-coordinate` 본문 · `doc-work` 의 작업자 쪽 소절 [doc-work §1.8]<!--r408603174538--> · 호출 지도의 세 표 · `manifest.yaml` 은 고칠 칸이 없다(`skills/` 를 통째로 항목별 배포한다 · `doc-split` 도 그랬다)
- [ ] 3 마감 — 검사 · 판은 조율형 Phase C 의 판에 함께 담는다

### 되돌리기

- 설계는 그 커밋을 되돌린다 · skill 은 폴더와 `manifest.yaml` 한 항목을 걷는다.

> **이 문서가 쓰는 기호**: 체크 칸 `[ ]` 는 **아직** · `[x]` 는 **끝남**
