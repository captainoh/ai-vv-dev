---
type: work_plan
updated: 2026-08-18
status: draft
source:
  - documents/Analysis/unit_layer_necessity.md
  - documents/Works/rule_monitoring_introduction/work_task.md
  - documents/Works/rule_monitoring_introduction/work_plan.md
  - documents/documentation_system/templates.md
  - documents/SDD/SDD_Top.md
---

# Unit 층을 해체한다 — 계획

| 항목 | 내용 |
|------|------|
| **변경 대상** | [체계 §3.12.3](../../documentation_system/03b_non_chain.md) · [`SDD_Top`](../../SDD/SDD_Top.md) §1 · [`SDD` 감시 층](../../SDD/rule_monitoring_design.md) §0·§12 |
| **진척** | [work_task.md](work_task.md) · 결과는 [walkthrough](walkthrough.md) |
| **작성자** | Claude (Opus 5, 1M context) |

> **이 문서가 쓰는 기호**(체계 §0.2): 🟢 **끝남·통과** · ⬜ **아직** — 상태 표시 전용

---

## 1. 배경 — 실측 (2026-08-18)

[조사](../../Analysis/unit_layer_necessity.md)가 2026-08-17 에 **Unit 층을 두지 않기로** 판정했다.
그때 남긴 실물 두 개와 폴더 하나가 아직 `Implementation/rule_monitoring/` 에 있다.

**남겨 두면 안 되는 이유는 부피가 아니라 «본보기» 다.**
그 두 파일은 짝 문서가 정한 양식에서 벗어나 있는데, 아래 Feature 들이 그것을 보고 따라 했다.

| 어긋난 것 | 실측 |
|---|---|
| 짝 문서에 없는 「Unit」 행 | Feature 문서 **13곳**이 달고 있다 |
| 폐지된 개념 「규모」 행 | 체계 v7.23 이 *"규모를 재지 않는다"* 로 없앴다 |
| 진척서에 담긴 교훈 | 관찰 **33블록** — 체계 §3.7.2 는 `walkthrough` 의 몫으로 정한다 |
| `status_impl` | 짝 문서 §3.5 예시에 있으나 실물 **14건 모두** 없다 |

**구조적 원인이 있다** — 체계 §3.7.3 이 `Implementation/` 에 `walkthrough.md` 를 두지 않는다.
교훈이 갈 자리가 없어 가장 가까운 누적 문서인 진척서로 흘렀고,
그 진척서가 Unit 층에 있었던 탓에 아래 Feature 들이 그것을 상위로 삼았다.

## 2. 판단 — 왜 옮기고 지우는가

| 갈래 | 어디로 | 근거 |
|---|---|---|
| 지도 — 어떤 Feature 가 있나 | `SDD` 감시 층 **§12**(신설) | 지도는 설계의 몫이다(조사 §2.1) |
| 관리 Phase — 설계·요구를 고친 것 | `spec_layer` | 그 Feature 의 정의가 *"자체를 고치는 작업"* 이다 |
| 도입 계획과 교훈 | 새 issue `rule_monitoring_introduction` | 종료된 작업이다 — Phase 20 이 판정했다 |

**관찰 기록을 옮기기로 한 것은 조사 §3 의 판정을 뒤집은 것이다.**
그때는 *"옮길 곳이 없다"* 였는데, 근거가 둘 바뀌었다 —
**누적이 이미 멈췄고**(마지막 관찰 2026-08-16 = 도입 종료 판정일),
버렸던 대안은 **「각 issue 로 흩기」** 여서 **「한 곳으로 통째」** 와 다르다.

**issue 를 나누지 않는다.** 닫히는 시점이 하나이고, 부피가 관례 상한 아래이며,
계열별로 나누면 대상 issue 들이 이미 `closed` 박제라 항목을 더할 수 없다.

## 3. 범위

| 포함 | 제외 |
|---|---|
| Unit 두 파일과 `feature_task/` 폴더 | 하위 Feature 7개의 내용 |
| Phase 번호 공간 규격 신설 | 기존 번호의 소급 재매김 |
| `SDD_Top` §1 둘째 열 **네 줄 전부** | 박제 문서의 **본문** — 링크만 고친다 |
| Feature 13곳의 「Unit」 행 삭제 | 그 문서들의 나머지 |

**`Deploy`·`Skills` 에는 아무것도 만들지 않는다** — 만들면 빈 골격이 된다(체계 §1.1).

## 4. 조율표 — 이 작업의 자리

| Phase | 무엇 | 자리 |
|---|---|---|
| A | Phase 번호 공간 규격 신설 — 체계 §3.12.3 | [`documentation_system`](../../Implementation/documentation_system/feature_task.md) |
| B | Phase 5건을 옮기고 번호를 다시 매긴다 | [`spec_layer`](../../Implementation/rule_monitoring/spec_layer/feature_task.md) |
| C | 도입 작업 문서 3종 신설 | 여기(이 폴더) |
| D | 지도를 `SDD` 로 · 「Unit」 행 13곳 삭제 | 여기(이 폴더) |
| E | 참조 정리 — 살아 있는 것과 박제를 가른다 | 여기(이 폴더) |
| F | 삭제 · 색인 재생성 · 검사 | 여기(이 폴더) |

**Phase A·B 는 각 Feature 의 `feature_task/phase_NN.md` 로 서고 「계기」에 이 폴더를 되건다.**
**되돌아 링크를 빠뜨리면 그 Phase 가 고아가 된다** — 체계 §3.7.8 이 실측 4건 중 2건을 적어 두었다.

## 5. 순서 — A 가 맨 앞인 이유

| # | 무엇 | 왜 그 자리인가 |
|:-:|---|---|
| A | 번호 공간 규격 | B 가 번호를 새로 매긴다. 규격이 없으면 그 번호가 또 본보기가 된다 |
| B | Phase 이동·재번호 | C 가 남은 Phase 다섯만 상대하게 된다 |
| C | 도입 문서 3종 | **이관표**가 여기서 나온다 — E 가 그것 없이는 번호 인용을 못 고친다 |
| D | 지도 · 「Unit」 행 | 지울 파일을 가리키는 살아 있는 링크를 먼저 끊는다 |
| E | 참조 정리 | 박제는 `relink_docs.py`, 번호 인용은 사람이 판정 |
| F | 삭제 · 검사 | **맨 뒤** — 링크가 다 옮겨진 뒤에 지운다 |

**Phase 번호 배정** — 규격을 Feature 별 유일로 정했으므로 각 Feature 의 다음 자리를 쓴다.

| 옮길 것 | 새 자리 · 번호 |
|---|---|
| A 의 새 Phase | `documentation_system` **108** |
| `phase_19` · `phase_21` ~ `phase_24` | `spec_layer` **85** ~ **89** |

## 6. 검증

| # | 항목 | 통과 기준 |
|:-:|---|---|
| V1 | 링크 실재 | `검사 E3` 0건 — 지운 뒤에도 |
| V2 | 가리키는 절 실재 | `검사 R2` 0건 — `SDD` §12 신설분 포함 |
| V3 | 상위 사슬 | `검사 L2` 0건 — Feature 7개의 「상위」는 `SDD` 직결이라 안 끊긴다 |
| V4 | Phase 색인 | `gen_work_task_index.py --check` 통과 |
| V5 | 유실 | 관찰 33블록의 **낱말 빈도** 대조 — 줄 수로는 못 본다 |
| V6 | 경고 총량 | `check_docs.py` — 기준선 대비 늘지 않았다 |

**V5 를 줄 수로 대신하지 않는다** — 체계 §3.12.2 가 *"줄 수 대조는 글자 단위를 못 본다"* 로 정한다.

## 7. 되돌리기

전 단계가 **문서 이동과 링크 수정**이라 `git` 이 정본이다.
Phase F 의 삭제 전까지는 원본이 자리에 남아 있으므로, 그 시점까지는 되돌릴 것이 없다.
삭제 후에는 그 커밋을 되돌린다.

---

## 변경이력

- **2026-08-18** — 착수. 판정 근거는 [조사](../../Analysis/unit_layer_necessity.md),
  번호 공간과 `SDD_Top` 양식은 같은 날 사용자 결정이다.

---

## 용어 요약표

| 용어 | 쉬운 설명 |
|------|-----------|
| 본보기 오염 | 잘못된 문서를 다음 문서가 따라 해 같은 이탈이 번지는 것 |
| 조율표 | 「Phase · 무엇 · 자리」 3열 표. **자기 폴더도 한 칸**을 차지한다(체계 §3.7.8) |
| 고아 Phase | 왜 생겼는지 되짚을 링크가 없는 Phase 문서 |
| 이관표 | 옛 번호가 어디로 갔는지 잇는 표. 번호 인용을 고치는 유일한 근거 |
| 낱말 빈도 대조 | 옮기기 전후의 낱말 출현 수를 맞대어 **유실**을 확인하는 방법 |
