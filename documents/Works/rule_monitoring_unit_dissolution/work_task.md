---
type: work_task
updated: 2026-08-18
status: draft
---

# 진척 — Unit 층을 해체한다

| 항목 | 내용 |
|------|------|
| **현재 단계** | C단 🟢 끝남 → D단 대기 |
| **다음 작업** | 지도를 `SDD` §12 로 · 「Unit」 행 13곳 삭제 |
| **차단 요소** | 없음 — 결정 둘이 났다(번호 공간 · `SDD_Top` 둘째 열) |

> **이 문서가 쓰는 기호**(체계 §0.2): 🟢 **끝남** · ⬜ **아직** — 상태 표시 전용

**세부는 [계획서](work_plan.md)가 갖는다.** 여기는 무엇을 언제 했는지만 누적한다.

## A단 — Phase 번호 공간 규격 🟢 (2026-08-18)

- [x] 체계 §3.12.3 「자리」 표에 **번호 공간** 행 — `NN` 은 그 Feature 안에서 유일하다
- [x] 인용 표지 한 줄 — `spec_layer Phase 88` 꼴(작업 원칙 `[29]`)
- [x] 근거 노트 · 변경로그 `v8.81` · [`documentation_system` Phase 108](../../Implementation/documentation_system/feature_task/phase_108.md)
- [x] **곁들여 나온 것 1건** — 짝 문서 §3.14 의 `changelog_entry` 예시가 `status: closed` 였다
  → 원인과 교훈은 [walkthrough §4](walkthrough.md)

## B단 — Phase 5건 이동·재번호 🟢 (2026-08-18)

- [x] `phase_19` · `phase_21` ~ `phase_24` → `spec_layer` **85** ~ **89** (`git mv` — 이력 보존)
- [x] 상대경로를 한 단계 깊게 — `../../../Works/` → `../../../../Works/` **3건**
- [x] 각 파일 머리글에 **「옛 번호」 행** — 옛 번호로 찾아온 사람이 도달한다
- [x] 바깥 참조 **11건**을 새 경로로 — 박제 포함 **링크만** 고쳤다
- [x] `gen_work_task_index.py` 로 양쪽 색인 재생성 · 잔여 참조 **0건**
- [x] `spec_layer` 계획서 변경이력에 한 줄

**표시 텍스트의 옛 번호는 고치지 않았다** — 박제이기 때문이다(체계 §5).
도달하면 「옛 번호」 행이 잇는다.

## C단 — 도입 작업 문서 3종 🟢 (2026-08-18)

- [x] `Works/rule_monitoring_introduction/` 신설 — 짝 문서 §3.7 양식 3종
- [x] `work_plan` ← Unit 계획서 396줄을 §1~§6 으로 재배치 · 폐지된 「규모」 행 삭제
- [x] `work_task` ← Phase 00·03·09·18·20 을 **1단~5단**으로 병합(`Works/` 는 Phase 폴더를 안 쓴다)
- [x] `walkthrough` ← 관찰 **31블록** + C 범주 판정 · 도입 완료 판정
- [x] 중복 토막 2건 정리 — 13차는 완전 중복, 4차는 「Phase 39」 정보를 살려 합쳤다
- [x] **낱말 빈도 대조 통과** — 줄어든 33종이 전부 설명된다(뗀 안내문 · 중복 토막 · 링크 경로)

🔴 **이관표는 여기가 아니라 D단 산출물이다** — 계획서 §5 가 C단으로 적었으나,
그 표는 **「어떤 Feature 가 있나」 지도와 한 몸**이라 `SDD` §12 에 함께 선다.
E단은 그 표에 의존하므로 순서(D → E)는 그대로 성립한다.

## D단 — 지도를 `SDD` 로 ⬜

- [ ] `rule_monitoring_design.md` 에 **§12 Feature 구성** 신설 · §0 이행표에 행 추가
- [ ] `SDD_Top.md` §1 — 헤더에서 `Implementation/` 삭제 · 둘째 열 네 줄을 절 앵커로
- [ ] Feature 문서 **13곳**의 「Unit」 행 삭제

## E단 — 참조 정리 ⬜

- [ ] 살아 있는 문서 7건 — 옛 Phase 번호는 이관표로 판정
- [ ] 박제 55건 — `relink_docs.py` 로 **링크만**

**손으로 세지 말고 그때 다시 잰다**(작업 원칙 `[21]`).

```bash
grep -rn "rule_monitoring/feature_plan\.md\|rule_monitoring/feature_task" documents skills \
  | grep -v "rule_monitoring/[a-z_]*/feature"
```

## F단 — 삭제와 검사 ⬜

- [ ] Unit 두 파일과 `feature_task/` 폴더 삭제
- [ ] 낱말 빈도 대조로 유실 확인
- [ ] `check_all.py` 통과 · 기준선은 **고친 뒤에** 갱신

---

## 변경이력

- **2026-08-18** — 착수. 단계 여섯을 계획서 §4 조율표에서 옮겨 왔다.

---

## 용어 요약표

| 용어 | 쉬운 설명 |
|------|-----------|
| 이관표 | 옛 번호가 어디로 갔는지 잇는 표 |
| 낱말 빈도 대조 | 옮기기 전후의 낱말 출현 수를 맞대어 유실을 확인하는 방법 |
