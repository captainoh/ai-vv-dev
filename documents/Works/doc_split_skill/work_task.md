---
type: work_task
updated: 2026-10-29
status: closed
tag: t266676653948
---

# 진척 — 커진 문서를 여러 파일로 나누는 skill `doc-split`

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **현재 단계** | **끝**(2026-10-29) — 결과는 [walkthrough](walkthrough.md)<!--r528790070224--> |
| **다음 작업** | 없음 — 크기 환기 검사는 [Q-329](../../Project_Task/completed_751_780/entry_2026-11-17_q329_doc_size_alarm.md)<!--r673324881319--> |
| **차단 요소** | 없음 |
| **계획** | [계획서](work_plan.md)<!--r566475926770--> |

## 단계

- [x] **0. 앞 문서화** — 이 폴더 3종 · `Project_Task` «진행 중» 한 줄 (2026-10-29)
- [x] **1. `OCD`** — 새 시나리오 «커진 문서를 여러 파일로 나눈다» · 변경이력 (2026-10-29) — 승인 · 커밋 `5ad83a85`
  - 표면 검토: 물음 5 · 지적 0
  - 층 검토 1차 지적 반영 — 흐름 8 «도구가 AI 작업 뒤에 2차로 다시 검사한다» 와 그 «어긋날 때» 둘을 더했다(사용자 2026-10-29)
  - 남긴 신호 둘 — 다음 단계가 받는다. `검사 D25`(새 시나리오를 받는 요구가 없다)는 2단계, 호출 지도의 STALE(근거인 `OCD` 가 바뀌었다)은 6단계에서 진입점을 적을 때 판정해 찍는다
- [x] **2. `SyRS`** — [SR-36]<!--r819939602229--> 이 받는지 판정 · 모자라면 요구 신설 · `implements` 에 새 시나리오 (2026-10-29) — 승인
  - 판정: `SR-36` 은 «절차를 부를 수 있다» 만 받는다 — «나눈 결과가 같은가» 셋을 신설했다(`SR-161` 문장 · `SR-162` 검사의 답 · `SR-163` 근거 추적)
  - 진입 파일 `implements` 에 `OC-0040` · `Traceability.md` 이행 선언 한 줄 · `SyRS/CHANGELOG.md`
  - 표면 검토: `011_compliance_watch` · 진입 파일 모두 물음 7 · 지적 0
  - 남긴 신호 — `OC-0040` 의 `검사 D25` 는 풀렸다. 새로 선 `검사 D25`(새 요구 셋을 받는 설계가 없다)와 `SDD` 진입점의 STALE(근거인 `SyRS` 진입 파일이 바뀌었다)은 3단계, 호출 지도의 둘째 STALE(근거 `Traceability.md`)은 6단계가 받는다
- [x] **3. `SDD`** — `030_SDD_skills` 묶음 표 · 절차 절 하나 · `020_SDD_rule_monitoring` 신선도 추적 한 절 (2026-10-29) — 승인(결정 8 포함)
  - `SR-163` 을 받을 자리가 신선도 검사기임을 알아 계획서에 결정 8 · 조율표 E 를 더했다(2026-10-29)
  - `030_SDD_skills` §5.4 절차 · §5.4.1 확인 도구(`DD-SK-01` · 접두 `SK` 신설) · `040_relation` §4.4 옆 폴더(`DD-RM-64`) · `SDD_Top` §3 접점 5 · `Traceability.md` §4.2 세 줄
  - 남긴 신호 — `검사 D25`(`DD-SK-01` · `DD-RM-64` 를 받는 구현이 없다)는 5 · 5b 단계, `doc_procedure` 계획서의 STALE 은 5단계, `relation_checkers` 계획서의 STALE 은 5b 단계가 `implements` 를 더하며 판정한다. 호출 지도의 STALE 둘은 그대로 6단계
- [x] **4. 체계** — [체계 §4.15]<!--r684398677296--> 꼴 판정 한 줄(`doc_rules` Phase) (2026-10-29)
  - [Phase 184](../../Implementation/documentation_system/doc_rules/feature_task/phase_184.md)<!--r281220112315--> — «경로» 행에 꼴 둘 · 새 소절 «어느 꼴로 나누나»(짝 폴더가 기본 — 용어 요약표에 이미 있던 낱말). Phase 는 열어 두고 판과 함께 8단계에서 닫는다
  - 판정한 STALE 둘 — `templates.md` 와 `033_absorb` 는 바뀐 `§4.15` 를 쓰지 않아 고칠 것이 없다(찍었다)
- [x] **5. skill · 검증 도구 · 시험**(`doc_procedure` Phase) (2026-10-29)
  - [Phase 227](../../Implementation/skills/doc_procedure/feature_task/phase_227.md)<!--r128065003955--> — `skills/doc-split/`(`SKILL.md` · `scripts/split_verify.py`) · 시험 열다섯(실제 엔진으로 끝까지 다섯)
  - 첫 실행이 거짓 차이 둘을 냈다(나누기 전 트리의 CRLF · 링크 깊이) — 고치고 시험이 잡게 했다
  - **시험 계획 층** — `Integration_Test.md` 에 [IT-34]<!--r278135735977--> 신설 · `IT-22` 에 «짝 폴더». 검토 대상이라 여기서 멈췄다 — 승인(2026-10-29) · 코드와 함께 커밋
- [x] **5b. 신선도 검사기** — 진입 파일의 옆 폴더를 근거에 붙인다 · 시험 · 붙은 쌍 등록(`relation_checkers` Phase) (2026-10-29)
  - **5 보다 먼저 했다** — 확인 도구의 «근거 이음» 이 이 덧붙이기를 읽기 때문이다
  - [Phase 231](../../Implementation/rule_monitoring/relation_checkers/feature_task/phase_231.md)<!--r130165322648--> — 시험 여덟(덧붙이기를 끄면 «뜨는가» 넷이 실패) · 새로 붙은 쌍 12 등록(`UNTRACKED` 로 떴다 — 설계 예측대로)
  - 시험 계획 `IT-22` 행은 고치지 않았다 — 검토 대상이라 5단계 시험과 함께 그 층에서 멈춘다
- [x] **6. 잇기** — `doc-work` · `doc-place` · 호출 지도 · `doc_procedure` 계획서의 대상 · `source:` (2026-10-29)
  - [Phase 228](../../Implementation/skills/doc_procedure/feature_task/phase_228.md)<!--r842570476213--> — `doc-work` 위치 판정 · `doc-place` 분해에 한 줄씩
  - 호출 지도 세 표(2.2 · 시나리오 → 진입점 · 4.1)에 `doc-split` — 미뤄 둔 STALE 둘(근거 `OCD` · `Traceability.md`)을 이 변경과 함께 판정해 찍었다
  - `doc_procedure` 계획서의 `source:` · `implements` 는 5단계에서 이미 더했다
- [x] **7. 실연** — `OCD` 사본을 임시 폴더에서 나누고 검증 도구로 확인(커밋 안 함) — 결과 보고 (2026-10-29)
  - 문장 빠진 줄 0 · 바뀐 줄 0 — 1차는 «깨끗» 했으나 2차가 사슬 셈 `OCD` 40 사라짐 · 시험 6 실패를 짚었다 → [walkthrough §2](walkthrough.md)<!--r528790070224-->
- [x] **8. 마감** — 크기 환기 검사를 대기열에 등록(결정 4) · 판 판정 · 생성기 · 배포 · `check_all` · walkthrough · 커밋 · push (2026-10-29)
  - 판 `v8.268` · [Q-329](../../Project_Task/completed_751_780/entry_2026-11-17_q329_doc_size_alarm.md)<!--r673324881319--> 등록 · 629차 완료 등재 · `doc_rules` Phase 184 를 판과 함께 닫았다

## 변경이력

- **2026-10-29 (마감)** — 7 · 8 단계를 닫았다. 판 `v8.268`.

- **2026-10-29** — 최초 작성.
