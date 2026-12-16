---
type: work_plan
updated: 2026-12-16
status: draft
tag: t130104759777
---

# «Tag 사전» 단계 뒷정리 — 감시 설계가 Tag 도구 설계를 가리키고, `check_all` 단계 설명이 남은 몫까지 말한다 `Q-619` · `Q-620` — 계획

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **대기열** | `Q-619` · `Q-620` — 착수 때 «예정» 두 행을 지우고 닻을 이 문서 1 절 · 2 절 제목으로 옮겼다 · 행 전문은 커밋 `dd67b7419` 의 `documents/Project_Task.md` 65 · 66행이 갖는다 |
| **이 걸음** | 계획 — 다음 멈춤 «나 계획 승인» |
| **승인** | (기다림) |
| **권고** | 안 (가) — 감시 설계 `DD-RM-11` 에 문단 하나(정본 [DD-TT-15]<!--r780546173969--> 를 가리킴) · `check_all.py` 머리 설명의 10단계에 둘째 줄 하나(4 절) |
| **변경 대상** | 계획 단계 — `documents/Works/tag_step_wording_q619_q620/work_plan.md` · `documents/Works/tag_step_wording_q619_q620/work_task.md` · `documents/Works/tag_step_wording_q619_q620/walkthrough.md` · `documents/Project_Task.md`(«진행 중» 한 줄 · «예정» 의 `Q-619` · `Q-620` 행 지움)<br>작업 단계 — `documents/SDD/020_SDD_rule_monitoring/130_tag_integrity.md` · `documents/SDD/020_SDD_rule_monitoring/CHANGELOG.md` · `scripts/check_all.py` · `documents/.doc_provenance.json`<br>닫기 — `documents/Project_Task.md` · `documents/Project_Task/completed_901_930.md` · `documents/Project_Task/completed_901_930/entry_2026-12-16_q619_q620_tag_step_wording.md`(신설) · `documents/Tag.md` · `documents/documentation_system/Tag.md` · `documents/Works/README.md` |
| **제공 · 필요** | 제공: 없음(설명 글만 바뀐다 — 명령 · 함수 · 낱말을 새로 만들지 않는다) · 필요: `check_all` 10단계(`gen_tags.py --check`) · `check_docs.check_tags`(면제 주석) |
| **사슬 항목** | 설계 `DD-RM-11`(문단 하나 더함) — 요구 · 시나리오 · 시험 항목은 고치지 않는다 · 새 번호 없음(6 절) |
| **판 올림 예측** | 안 올린다 — 규격 · 검사기의 동작이 그대로다(7 절) |
| **검사 무게** | 가벼움 — `check_all.py` 는 머리 설명(docstring)만 바뀐다 · 회귀 시험은 `check_all` 이 «시험이 읽는 자리에 미커밋 변경» 으로 돌린다 |
| **진척** | [work_task.md](work_task.md)<!--r937113528113--> · 결과는 [walkthrough](walkthrough.md)<!--r851652127116--> |
| **작성** | 2026-12-16 · Claude Opus 5.5(작업자 AI 세션 · 떼어 낸 작업 폴더 · 묶음 나) |

---

## 1. 대기열 `Q-619` — 무엇을 바라나 [Q-619]<!--t148361401181-->

`검사 D15` 설계(감시 설계 [DD-RM-11]<!--r484801294454-->)에 «박제 · 누적 문서의 기계 몫은 Tag 사전 단계가 잰다» 를 가리키는 한 줄을 둔다.
감시 설계가 Tag 도구 설계 [DD-TT-15]<!--r780546173969--> 를 모르고, 지금은 `check_docs.py` 의 주석만 그것을 말한다.
배경은 [901차](../../Project_Task/completed_901_930/entry_2026-12-16_q614_generator_leftovers.md)<!--r163678126130-->(`Q-614` · 2026-12-16)다.

## 2. 대기열 `Q-620` — 무엇을 바라나 [Q-620]<!--t899663762741-->

`check_all.py` 의 «Tag 사전» 단계 설명을 생성기의 남은 몫(파일 닻 · 링크 열쇠)까지 넓힌다.
단계 설명이 «사전이 실물과 맞나» 만 말한다.

## 변경이력

- **2026-12-16** — 신설(착수 · 계획 · Claude Opus 5.5 · 작업자 AI 세션).

## 용어 요약표

| 용어 | 쉬운 설명 |
|---|---|
| 남은 몫 | 심기 · 전환 생성기를 돌리면 고쳐질 파일 닻 · 링크 열쇠가 아직 남은 것 |
| «Tag 사전» 단계 | `check_all` 10단계 — 인자 없는 `gen_tags --check` |
| 박제 · 누적 면제 | `검사 D15` 가 박제 · 누적 문서에서 일부 판정을 건너뛰는 것 — 사람에게 고치라 하지 않을 자리라서 |
| 머리 설명(docstring) | 파이썬 파일 맨 위의 설명 글 — 동작에는 영향이 없다 |
| 신선도 짝 | 문서와 그 근거 파일의 쌍 — 근거가 바뀌면 문서를 다시 읽고 하나씩 찍는다 |
