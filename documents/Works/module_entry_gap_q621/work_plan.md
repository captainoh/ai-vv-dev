---
type: work_plan
updated: 2026-12-17
status: draft
tag: t997329446289
---

# `modules:` 없는 상위 완료 항목이 module 작업 폴더를 가리킬 때의 갈래 `Q-621` — 계획

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **대기열** | `Q-621` — 착수 때 «예정» 행을 지우고 닻을 이 문서 1 절 제목으로 옮겼다 · 행 전문은 커밋 `d1a762b06` 의 `documents/Project_Task.md` 62행이 갖는다 |
| **이 걸음** | 작업 단계 — `SDD` 층 · 다음 멈춤 «Q-621 SDD 멈춤» |
| **승인** | 위임 — 사람의 원문(2026-12-17 · 조정자 창) «Q-621~Q-623 결정권한 위임(사슬 승인 포함).» · 멈춤 «Q-621 계획 승인» 과 사슬 층마다의 멈춤은 조정자 AI 세션이 승인하고 방안 (가) · (나)도 조정자 AI 세션이 고른다(3 절) · 맡긴 범위 밖(다른 저장소 · 되돌릴 수 없는 명령 · 가지 삭제 · 공개)은 사람 몫 · 계획 — 조정자 AI 세션 «Q-621 계획 승인 — (가)»(2026-12-17 · 위임 안 · 결론 없는 확인 일치) |
| **권고** | 안 (가) — 의도로 닫는다. 감시 설계 `DD-RM-14` 의 «미정» 을 «쓰는 쪽 몫 — 규격 [체계 §4.14.2]<!--r183608548257--> 규칙 1» 규범 한 단락으로 바꾸고, 시험 계획 `IT-15` 의 «미정이라 기대값으로 박지 않는다» 한 구절을 맞춘다(4 절) |
| **변경 대상** | 계획 단계 — `documents/Works/module_entry_gap_q621/work_plan.md` · `documents/Works/module_entry_gap_q621/work_task.md` · `documents/Works/module_entry_gap_q621/walkthrough.md` · `documents/Project_Task.md`(«진행 중» 한 줄 · «예정» 의 `Q-621` 행 지움)<br>작업 단계(안 (가)) — `documents/SDD/020_SDD_rule_monitoring/020_overview.md` · `documents/SDD/020_SDD_rule_monitoring/CHANGELOG.md` · `documents/Integration_Test/Integration_Test.md` · `documents/Integration_Test/CHANGELOG.md`<br>닫기 — `documents/Project_Task.md` · `documents/Project_Task/completed_901_930.md` · `documents/Project_Task/completed_901_930/entry_2026-12-17_q621_module_entry_gap.md`(신설 · 이름은 닫을 때 정한다) · `documents/Tag.md` · `documents/documentation_system/Tag.md` · `documents/Works/README.md` · `documents/metrics.md`(«미정» 목록 생성물) · `documents/.doc_provenance.json`(신선도 짝 넷 — `Implementation/rule_monitoring/` 의 `doc_checker` · `regression_tests` · `spec_layer` 계획서와 `metrics.md` · 2026-12-17 `SDD` 층에서 읽어 판정 «본문 고칠 것 없음» · 기준선은 닫기에서 한 짝씩) · 닻 `Q-621` 을 가리키는 곳 — `documents/Project_Task/completed_901_930/entry_2026-12-16_q616_q617_w4_by_place.md` · `documents/Works/absorbed_w4_w16_q616/walkthrough.md`(위 설계 두 파일과 함께 넷 · 2026-12-17 `gen_tags.py --context r105551071714`)<br>안 (나)를 고르면 이 행을 다시 쓴다 — 3 절 표의 «고칠 파일» 이 더해진다 |
| **제공 · 필요** | 안 (가) — 제공: 없음(명령 · 함수 · 낱말을 새로 만들지 않는다) · 필요: 규격 [체계 §4.14.2]<!--r183608548257--> 규칙 1 · `gen_module_task.py` 의 `modules_of`(읽기만) |
| **사슬 항목** | 안 (가) — 설계 `DD-RM-14`(«미정» 한 줄 → 규범 단락) · 시험 `IT-15`(한 구절) — 요구 · 시나리오는 고치지 않는다 · 새 번호 없음(6 절) |
| **판 올림 예측** | 안 올림 — 고른 안 (가) · 고르지 않은 안 (나)였다면 한 판(7 절) |
| **검사 무게** | 안 (가) 가벼움 — 문서만 바뀐다 · 회귀 시험은 돌지 않는다(시험이 읽는 자리에 변경 없음) |
| **진척** | [work_task.md](work_task.md)<!--r887925092176--> · 결과는 [walkthrough](walkthrough.md)<!--r897447023479--> |
| **작성** | 2026-12-17 · Claude Opus 5.5(작업자 AI 세션 · 떼어 낸 작업 폴더 · 묶음 나) |

---

## 1. 대기열 `Q-621` — 무엇을 바라나 [Q-621]<!--t105551071714-->

상위 완료 항목이 `modules:` 없이 진입점 있는 module 의 작업 폴더를 가리키면 아무도 짚지 않는 갈래를 정한다.
`검사 W4` 의 맨 위 루트는 그 module 에 진입점이 있어 거두지 않고, module 루트는 제 task 파일에 없어 거두지 않는다.
`check_all` 9단계(module 발췌)는 `modules:` 없는 항목을 맨 위 전용으로 본다.
감시 설계 [DD-RM-14]<!--r566646774720--> 의 «미정»(2026-12-16)이 이 자리다.
고치기 전 검사기도 같은 침묵이었다 — 새 틈이 아니다.

방안은 대기열 행이 둘을 적었다 — (가) 의도로 닫는다 · (나) 맨 위 루트가 발췌에 없는 자리만 판정하게 고친다.

## 2. 사실 — 2026-12-17 에 읽어 확인한 것

| # | 사실 | 근거 |
|:-:|---|---|
| 1 | 맨 위 루트의 `검사 W4` 는 풀린 자리가 진입점 있는 module 안이면 거두지 않는다 | `scripts/check_docs.py` 1549~1554행(`_works_folder` — `project_task_files(base)` 가 있으면 `None`) |
| 2 | module 루트의 `검사 W4` 는 제 task 파일(`Project_Task.md` · `module_task.md` · 그 아카이브)의 완료 구역만 거둔다 | 같은 파일 1488~1514행(`check_closed_issues`) · 1594행 `project_task_files` |
| 3 | 발췌 생성기는 `modules:` 가 없는 항목을 맨 위 전용으로 보고 옮기지 않는다 | `scripts/gen_module_task.py` 12~13행 머리 설명 · 79~81행 `modules_of` |
| 4 | 규격은 이미 «항목 파일이 `modules:` 로 자기 몫을 밝힌다» 를 규칙으로 갖는다 — 쓰는 쪽 몫이다 | 규격 [체계 §4.14.2]<!--r183608548257--> «걸치는 작업» 표 규칙 1 · 규칙 3(«없으면 top 전용») |
| 5 | 그 규칙 1 을 기계가 따로 재는 검사는 없다 — 빠지면 9단계도 «맨 위 전용» 으로 읽고 침묵한다 | 사실 3 · 감시 설계 [DD-RM-14]<!--r566646774720--> 의 «미정» 줄 |
| 6 | 대기열 행이 «추정» 으로 든 근거 — `triangle_game` 의 `entry_2026-06-19_wiki_compile.md` 는 `modules: [backend]` 를 적는다 — 가 **맞다** | `triangle_game/documents/Project_Task/completed_000_early/entry_2026-06-19_wiki_compile.md` 6행(읽기만 · 그 저장소에 쓰지 않음) |
| 7 | 따르는 저장소 전수에서 이 갈래의 실례는 **0건**이다 — 흡수 module 이 있는 곳은 `triangle_game` 하나이고, 맨 위 완료 구역이 module `Works/` 를 가리키는 링크 12건이 모두 그 module 을 `modules:` 에 적었다 | 스크래치 스크립트 `scan_q621.py`(작업공간의 `triangle_game` · `supabase2` · `energy_tower` · `md_to_video` · `ai_agent_skills` · `cloudflare_proj` · `firebase_proj` · 읽기만) |
| 8 | 시험 계획 `IT-15` 가 이 갈래를 «미정이라 기대값으로 박지 않는다» 로 적고 있다 — 어느 안을 골라도 그 구절이 낡는다 | `documents/Integration_Test/Integration_Test.md` 96행 «종료한 작업 폴더를 «자리» 로 거두기» 괄호 끝 |

- 해석: 이 갈래는 «검사기의 틈» 이라기보다 «규격 규칙 1 을 어긴 기록을 아무도 재지 않는다» 이다.
  - 근거: 사실 4 · 5 — 규칙은 있고 그것을 재는 검사가 없다.
- 해석: 지금은 실해가 없다.
  - 근거: 사실 7(실례 0건) · 대기열 행 «고치기 전 검사기도 같은 침묵이다».

## 3. 방안 비교

| 견줄 것 | 안 (가) 의도로 닫는다 | 안 (나) 맨 위가 발췌에 없는 자리를 판정 |
|---|---|---|
| 무엇을 하나 | `DD-RM-14` «미정» 을 규범 단락으로 — «module 일을 맨 위에 등재할 때 `modules:` 를 적는 것은 쓰는 쪽 몫이다([체계 §4.14.2]<!--r183608548257--> 규칙 1) · 빠지면 `W4` 는 침묵한다» · `IT-15` 한 구절 | 맨 위 루트가 진입점 있는 module 의 자리도 거두되, 그 자리가 module 루트의 task 파일(발췌 포함)에 없을 때만 판정 — 같은 계획서가 두 루트에서 울지 않게 |
| 고칠 파일 | 설계 2 · 시험 계획 2(4 절) | (가)의 넷 + `scripts/check_docs.py`(`_works_folder` · `check_closed_issues`) · `tests/test_check_docs.py` · 규격 코드 표(판 · `CODE_SINCE`) · 이행표 · 체계 변경이력 · 신선도 짝 |
| 사슬 층 | `SDD` → 시험 계획 | `SDD` → 시험 계획(새 시험 사례) → 구현 |
| 판 | 안 올린다 | 한 판 — 검사가 새로 울 수 있다 |
| 잡는 것 | 없음 — 쓰는 쪽 규율에 맡긴다 | `modules:` 를 빠뜨린 항목이 가리키는 열린 `work_plan` |
| 못 잡는 것 | 규칙 1 위반 전부 | 규칙 1 위반 자체(발췌 누락)는 여전히 못 잡는다 — `work_plan` 이 이미 `closed` 면 침묵 |
| 비용 · 위험 | 작다 | 중간 — module 루트의 거둔 집합을 맨 위가 다시 계산해야 한다(두 루트의 판정이 같은 함수를 공유) · 9단계와 판정이 겹친다 |
| 실례 | 0건(사실 7) | 0건 — 따르는 저장소에서 새로 울 곳이 지금은 없다 |

- 해석: (나)는 비용에 비해 받는 것이 좁다 — 증상(`closed` 누락) 하나만 잡고 원인(`modules:` 누락)은 못 잡는다.
  - 근거: 위 표 «못 잡는 것» 행 · 사실 3.
- 해석: 원인을 잡으려면 (나)가 아니라 «module `Works/` 를 가리키는 맨 위 완료 항목에 그 module 이 `modules:` 에 없으면 알린다» 는 다른 검사가 맞다 — 이 계획의 범위 밖이고, 실례 0건이라 대기열 문턱도 넘지 않는다고 본다.
  - 근거: 사실 7 · 확신도: 문턱 판정은 추정이다 — 사람이 올리라 하면 따로 대기열 행으로 적는다.

## 4. 권고 — 안 (가)

| 자리 | 무엇 |
|---|---|
| `documents/SDD/020_SDD_rule_monitoring/020_overview.md` `DD-RM-14` «module 루트의 이 검사는 제 task 파일의 완료 구역만 거둔다» 단락 | 끝의 «미정» 줄을 지우고 규범 한 줄 — «module 일을 맨 위에 등재할 때 `modules:` 로 그 module 을 적는 것은 쓰는 쪽 몫이다(규격 규칙 1) — 빠뜨리면 `W4` 는 어느 루트에서도 그 자리를 거두지 않고 9단계도 맨 위 전용으로 읽는다(의도한 침묵)» · 왜 / 어기면 꼴을 따른다 |
| 같은 폴더 `CHANGELOG.md` | 한 항목(사람의 원문 · `Q-621`) |
| `documents/Integration_Test/Integration_Test.md` `IT-15` | «… «미정» 이라 기대값으로 박지 않는다» → «… 쓰는 쪽 몫(규격 규칙 1)으로 정한 침묵이라 시험하지 않는다» — 새 시험 사례는 더하지 않는다 |
| `documents/Integration_Test/CHANGELOG.md` | 한 항목 |

- 해석: `IT-15` 에 «침묵을 단언하는 시험» 을 더하지 않는 것이 맞다 — 그 시험은 틈을 기대값으로 굳혀, 뒤에 원인 검사를 더할 때 거꾸로 깨진다.
  - 근거: 없음(추정) — 판단이다. 사람이 단언 시험을 원하면 그 사례 하나를 더한다.

## 5. 층과 멈춤 (안 (가))

| 차례 | 층 | 멈춤 |
|:-:|---|---|
| 1 | 계획 | «Q-621 계획 승인» — 방안을 고른다 |
| 2 | `SDD` — `DD-RM-14` 단락 · 변경이력 | «Q-621 SDD 멈춤» |
| 3 | 시험 계획 — `IT-15` 한 구절 · 변경이력 | «Q-621 시험 계획 멈춤» |
| 4 | 닫기 · 들이기 | 조정자 AI 세션의 들이기 차례(나 → 가) |

`OCD` · `SyRS` 는 열지 않는다 — 운용 흐름도 시스템이 보장하는 것도 바뀌지 않는다.
상위 요구는 [SR-32]<!--r561898453301-->(문서 규격 이탈을 기계가 검출한다)가 그대로 받는다.
구현 층이 없다 — 코드를 고치지 않는다.

## 6. 필요한 번호

안 (가) — 사슬 안 번호 0 · Phase 0 · 대기열 0.
안 (나) — 사슬 안 번호 0(`DD-RM-14` · `IT-15` 를 넓힌다) · Phase 0 · 대기열 0.

## 7. 판 판정

규격 [판올림판정]<!--r822839541044--> 의 «따르는 저장소에서 무엇이 달라지나» 네 갈래로 잰다.

| 안 | 판정 | 근거 |
|---|---|---|
| (가) | **안 올린다** | 검사 · 규격 낱말 · 배치 · 읽는 자리가 그대로다 — 설계와 시험 계획 글만 바뀐다 · 규칙 1 은 이미 규격에 있다 |
| (나) | **한 판 올린다**(이행 없음) | 첫 갈래 «검사가 새로 울 수 있다» 가 예 — 지금 실례는 0건이어도 그렇다 · `W4` 의 코드 표에 그 판을 적는다 |

## 8. 계획 밖 후보 · 묶음 가와 겹침

- 계획 점검 물음 둘(안 (가)) — 바꾸는 진입점 · 명령이 없다 · 바꾸는 함수가 없다.
  (나)를 고르면 `documents/Guide/system_internals.md` 의 `W4` 줄과 `tests/test_check_docs.py` 의 `W4` 시험이 후보다.
- 묶음 가(`Q-622` · `Q-623`)는 `scripts/gen_tags.py` · `documents/SDD/050_SDD_tag_tool/` 를 고친다 — 안 (가)의 파일과 겹치지 않는다.
  닫기의 공유 파일(`Project_Task.md` · 완료 구간 · Tag 사전 · Works 색인 · `metrics.md`)은 들이기 차례(나 → 가)로 푼다.

## 변경이력

- **2026-12-17 (2차)** — 계획을 채웠다 — 사실 8 · 방안 비교 · 권고 (가) · 층과 멈춤 · 번호 · 판 판정 · 계획 밖 후보(Claude Opus 5.5 · 작업자 AI 세션).

- **2026-12-17** — 신설(착수 · Claude Opus 5.5 · 작업자 AI 세션).

## 용어 요약표

| 용어 | 쉬운 설명 |
|---|---|
| `modules:` | 완료 항목 파일 머리에 적는 칸 — 그 일이 어느 흡수 module 의 것인지 밝힌다 |
| module 발췌 | `check_all` 9단계 — `modules:` 가 적힌 완료 항목을 그 module 의 `module_task/` 로 옮겨 적었나 대조한다 |
| 진입점 있는 module | 자기 `Project_Task.md` 나 `module_task.md` 를 가진 흡수 module |
| 쓰는 쪽 몫 | 기계가 재지 않고 문서를 쓰는 사람 · AI 가 지켜야 하는 규칙 |
| 의도한 침묵 | 검사가 짚지 않는 것을 결함이 아니라 설계로 정해 둔 자리 |
| 착수 들이기 | 함께 연 묶음이 «진행 중» 한 줄과 작업 문서 첫 꼴만 먼저 원래 작업 폴더에 넣는 걸음 |
