---
type: completed_entry
updated: 2026-09-15
status: reviewed
tag: t808236116966
---

# 537차 · 2026-09-15 — merge-block 이 마커 밖을 바이트 그대로 두게 하고, 병합 구현 세 벌을 한 사례표로 시험하게 했다

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **구간** | [511~540차](../completed_511_540.md)<!--r612568973250--> — 색인은 그 문서가 갖는다 |
| **경위** | [`merge_block_preservation`](../../Works/merge_block_preservation/walkthrough.md)<!--r358531957687--> |
| **조율한 Phase** | [`asset_sync` Phase 06](../../Implementation/deploy/asset_sync/feature_task/phase_06.md)<!--r367494709266--> · [`profile_bootstrap` Phase 11](../../Implementation/deploy/profile_bootstrap/feature_task/phase_11.md)<!--r179646509834--> · [`regression_tests` Phase 70](../../Implementation/rule_monitoring/regression_tests/feature_task/phase_70.md)<!--r243089433970--> |
| **성격** | **박제** — 2026-09-15 의 사실이다 |
| **대기열** | `Q-4` — **완료**. 이 파일이 그 닻을 승계했다 |
| **판** | 올리지 않았다 — 규격 · 검사기를 고치지 않았다 |

---

## 무엇이 틀렸었나

시험 [IT-06]<!--r976132010678--> 은 «배포를 실제로 돌려야 한다» 는 이유로 사람 손에 남아 있었다.
그 사이 병합은 세 벌로 구현돼 있었고, 적용기만 2026-08-05 사고 뒤 고쳐졌다.
배포기의 PowerShell 판은 마커 앞뒤 빈 줄과 끝 줄바꿈을 지우고 멱등도 어겼으며, bash 판은 끝 마커가 없을 때 사용자 내용을 지웠다.

## 무엇을 했나

| 갈래 | 무엇 |
|---|---|
| 설계 | `SDD_deploy` 13.4.1 [DD-TM-05]<!--r739298124456--> — 마커 인식 규칙 · 이행 선언 [SR-03]<!--r252337437180--> · [SR-04]<!--r203713749482--> |
| 구현 | 공용 함수 `install/lib/merge_block.ps1` · 배포기 · 적용기 · bash 판 |
| 시험 | 구현 셋 × 사례표 28건 — [IT-06]<!--r976132010678--> 자동화 · 실제 배포에서 전역 파일 바이트 불변 확인 |

## 드러난 것

- **한 번만 흔적을 남기는 결함은 전후 비교로 못 잡는다** — 처음 보는 파일을 합성해야 잡힌다
- **같은 규칙을 여러 벌 구현하면 사고 난 쪽만 고쳐진다** — 규칙은 설계에, 묶는 것은 시험에 둔다
- **시험은 늘 두 번 돌린다** — 대조군으로 둔 기본 사례가 2회차에서만 실패했다

## 남은 것

`install.sh` 의 macOS · Linux 실사용 확인 · `settings.json` JSON 병합의 보존 시험 · 배포기 나머지 실행의 합성 시험.

---

## 용어 요약표

| 용어 | 쉬운 설명 |
|---|---|
| 닻 승계 | 예정 항목의 숨은 번호를 완료 항목이 그대로 물려받는 것 |
| 합성 사례 | 실물 대신 시험을 위해 만든 파일 |
