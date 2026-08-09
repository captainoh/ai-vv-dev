---
type: log
updated: 2026-08-09
status: draft
---

# 진척 — 문서 체계

| 항목 | 내용 |
|------|------|
| **진입점** | [계획서](implementation_plan.md) · 설계는 [`SDD`](../../System_Design/documentation_system_design.md) |
| **수명주기** | **[누적]** — 새 줄만 더한다(`작업 원칙 [21]`) |
| **현재 상태** | 판 **v8.35** · 규칙 문서 **100개** · 계획된 다음 작업 **없음**(사건 구동) |

> **판 이력은 여기 없다** — v1~v8.34 의 경위는
> [`documentation_system/Changelog/`](../../documentation_system/Changelog/) 와
> 그 색인 [`CHANGELOG.md`](../../documentation_system/CHANGELOG.md) 가 갖는다.
> **소급해 옮겨 적지 않는다**(두 벌 방지 · 체계 §4.3).

> **이 문서가 쓰는 기호**(체계 §0.2): 🟢 **끝남** · 🟡 **진행 중** · ⬜ **아직**

---

## Phase 1 — 설계·구현 층을 열었다 ✅ (2026-08-09)

- [x] 🟢 **`SDD` 신설** — [문서 체계 설계](../../System_Design/documentation_system_design.md)
- [x] 🟢 **이 Unit 신설** — 산출물은 `documents/documentation_system/` **제자리**
- [x] **왜 열었나** — `SR-50`·`SR-52` 가 **짝 없는 요구**였다.
      다른 요구는 전부 설계가 있는데 이 둘만 없었다(예정 30)
- [x] 🔴 **갈림점은 `README` 와의 선이었다** — 그 문서가 이미 *"어느 규칙이 어디"* 를
      답한다. `SDD` 는 *"왜 이 구조인가"* 만 갖도록 **머리글에 선을 먼저 못 박았다**
- [x] **설계 원칙은 새로 쓰지 않았다** — 흩어진 **원천 6곳**에서 모았다

경위: [`Works/doc_system_design_layer/`](../../Works/doc_system_design_layer/walkthrough.md)

## Phase 2 — 핵심 원칙에 둘을 더했다 ✅ (2026-08-09 · 체계 v8.35)

- [x] 🟢 **`README` 핵심 원칙 넷 → 여섯** — (5) 문서는 근거를 선언한다(체계 §4.2·§4.4) ·
      (6) 모든 작업이 기록으로 남는다(체계 §3.7.3)
- [x] **둘 다 규정은 이미 있었다** — 목록에만 없었다.
      §4.2 가 *"`source:` 가 가장 중요하다"* 로 이미 강조하고 있었다
- [x] 🔴 **원칙 6 은 원칙 3 과 다른 축이다** — 3 은 **보존**(안 고친다),
      6 은 **생성**(애초에 남긴다). 박제 규칙만으로는 기록이 생기지 않는다
- [x] 🟢 **정본을 `README` 로 확정**(사용자 결정) — 규칙서를 받는 프로젝트는
      이 저장소의 `SDD` 를 열지 않는다. 그 자리에서 읽어야 한다
- [x] 🟢 **`SDD` §1 의 임시 경고를 제거**했다 — Phase-1 이 만든 갈라짐이 닫혔다.
      「정본」 열은 **「근거 절」** 로 바뀌었다
- [x] **원칙 (2) SSOT 만 근거 절이 비었다** — 정의 절이 없어 **별건**으로 뒀다

**왜 `Works/` 가 아니라 여기인가** — 규칙서는 **이 Unit 의 산출물**이고
체계 §3.7 의 판별 축은 **「그 작업으로 종료되는가」** 다. 규칙서는 종료되지 않는다.
`rule_monitoring` 이 검사기 코드 수정을 Phase 로 담는 것과 같은 형태다.

경위: [`Works/sdd_design_principles/`](../../Works/sdd_design_principles/walkthrough.md)(Phase-1) ·
[체계 v8.35 로그](../../documentation_system/Changelog/change_log_2026-08-09_v8.35_two_more_principles.md)

## 앞으로 — 사건 구동

**규칙을 고칠 일이 생길 때 판 번호와 함께 한 줄 더한다.**
판 자체의 상세는 `documentation_system/Changelog/` 가 갖고,
여기는 *"어느 판에서 무엇을 왜 바꿨나"* 한 줄만 남긴다.
