---
type: rule_file
updated: 2026-08-28
status: reviewed
tag: t420129203425
---

# 문서 지도

| 항목 | 내용 |
|------|------|
| **진입점** | [체계 문서맵](README.md)<!--r788597774391--> — 어느 절이 어디 있는지 |
| **이 파일** | [체계 §2]<!--r195714997360--> |
| **용어** | [용어 요약표](98_glossary.md)<!--r702221710856--> 가 정본이다 |
| **이 절의 변경 이력** | [`CHANGELOG.md`](CHANGELOG.md)<!--r562333878984--> 에서 `§2` 로 검색한다 |

---

## 2. 문서 지도 [문서지도]<!--t195714997360-->

```text
documents/
├─ README.md                    [갱신]  문서 Map(MoC) — 🔴 저장소 루트 README 와 다른 것 (§3.12.2)
├─ Project_Task.md              [갱신]  진행 중·예정·완료 «색인» (§3.13)
├─ Project_Task/                        «누적 구역» 은 «언제나» 여기로 (§3.13.2 · v8.58)
│   ├─ completed_<시작>_<끝>.md  [누적]  차수 구간 — 옛 구간은 항목 목록
│   ├─ completed_<시작>_<끝>/            새 구간은 «폴더» 다 (v8.63)
│   │   └─ entry_<날짜>_<slug>.md [박제] 항목 하나 = 파일 하나
│   └─ CHANGELOG.md            [누적]  이 문서를 어떻게 고쳤나 (§3.13.1)
├─ Traceability.md              [갱신]  사슬 집계 — 표는 생성기가, 판단은 사람이 (§4.2.0)
├─ metrics.md                   [갱신]  자주 바뀌는 수치 — 생성기가 작성
├─ glossary.md                  [누적]  용어 정본 — 사람이 추가 (§3.12.1) 🔴 생성기 금지
├─ change_contract.common.yaml  [갱신]  변경 계약 — 문서 체계에서 유도된 공통 규칙
├─ change_contract.yaml         [갱신]  변경 계약 — 그 저장소 고유 규칙
├─ documentation_system/        [갱신]  체계 규칙서 자신 — 🔴 두는 저장소에만 (§11)
│
│  ── V-model 6단계 ────────────────────────
├─ MRS/MRS.md                          (1) 시장 요구      [갱신]  제품형만
├─ OCD/OCD.md                          (2) 운용 개념      [갱신]  SyRS 를 두면 필수 (§1.1)
├─ SyRS/SyRS.md                        (3) 시스템 요구    [갱신]  도구형도 (§1.1)
├─ SDD/                      (4) 시스템 설계    [갱신]  Unit 이 «없을 때만» 단층 (§3.4)
│   ├─ SDD_Top.md                      전체 구조·Unit 배치·Unit 간 인터페이스
│   └─ sub/SDD_<Unit>.md               Unit 내부 설계 — 🔴 «유형과 무관하다» (v8.168)
├─ Implementation/                     (5) 구현      도구형도 조건부 (§1.1)
│   └─ <Unit_Name>/<Feature_Name>/
│       ├─ feature_plan.md             [갱신] 계획·결정 — Feature 생애 동안  🔴
│       ├─ feature_task.md             [누적] 진척 진입점 — Phase 색인은 «생성물» (§3.13.3)
│       └─ feature_task/phase_NN.md    [갱신→박제] Phase 하나 · 닫히면 굳는다 (§3.13.3)
├─ Integration_Test/                   (6) 통합 시험      도구형·module형도 (§3.7.1)
│   ├─ Integration_Test.md             [갱신] 계획
│   └─ results/YYYY-MM-DD.md           [박제] 회차 결과
│
│  ── 비기능 작업 (모든 프로젝트) ───────────
├─ Works/<issue_name>/
│   ├─ work_plan.md                    [갱신→박제] issue 종료 시 굳는다     🔴
│   ├─ work_task.md                    [누적]  항상 만든다 (§3.8.3)
│   └─ walkthrough.md                  [박제]  완료 보고
│
│  ── 세션 (모든 프로젝트) ─────────────────
├─ session_handoff/                    재개 문서 — «환경» 이지 제품이 아니다 (§1.4 · v8.169)
│   ├─ session_handoff.md              [갱신] 활성 하나 — 🔴 이름이 고정이다
│   └─ done/<날짜>_<slug>.md           [박제] 닫을 때 개명해 옮긴다 · 🔴 검사 «밖» 이다
│
│  ── 성격별 (모든 프로젝트) ───────────────
├─ Decisions/NNNN_<slug>.md     [박제] ADR
├─ Analysis/<topic>.md          [박제] 본문 · 배너만 갱신
├─ Reference/                   [갱신] 참조 자료 (변경 빈도 낮음)
└─ Guide/                       [갱신] 절차서 (변경 빈도 낮음)
```

> **이 나무는 «제품 저장소» 의 것이다.** 흡수한 module(`<module>/documents/`)은 채택 범위가
> 다르고, 거기에는 **[`module_task.md`](03b_non_chain.md)<!--r150836452926-->** 가 선다 —
> top `Project_Task` 의 «발췌본» 이라 이 나무에 나타나지 않는다([체계 §1.2]<!--r730113140384--> 표 · [체계 §3.14.2]<!--r183608548257-->).
>
> ```text
> <module>/documents/
> ├─ module_task.md                     [갱신]  진입점 — 구간 색인
> └─ module_task/                               🔴 «생성물» 이다 (체계 §3.14.2)
>     ├─ completed_<구간>.md            [누적]  항목 색인
>     └─ completed_<구간>/
>         └─ entry_<날짜>_<slug>.md     [박제]  발췌된 항목
> ```

---

## 변경이력

**이 절의 이력은 [`CHANGELOG.md`](CHANGELOG.md)<!--r562333878984--> 가 갖는다** — `§2` 로 검색한다.
변경 하나 = 파일 하나이며 실물은 [`Changelog/`](Changelog/) 안에 있다.
🔴 **여기 이력을 다시 적지 않는다** — 두 벌이 되면 반드시 어긋난다([체계 §4.3]<!--r578290112078-->).

> **이 문서가 쓰는 기호**([체계 §0.2](00_notation.md)<!--r786734686802-->):
> 🔴 **가장 자주 틀리는 곳**

## 용어 요약표

**정본은 [용어 요약표](98_glossary.md)<!--r702221710856--> 다**(작업 원칙 [WP-17]<!--r615032407641--> · [체계 §4.3]<!--r578290112078--> SSOT).
이 파일에만 나오는 말이 생기면 여기 표로 적고, 공통 낱말은 정본으로 보낸다.
