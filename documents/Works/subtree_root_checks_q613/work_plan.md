---
type: work_plan
updated: 2026-12-15
status: closed
tag: t542761361716
---

# 흡수된 module(subtree)을 독립 루트로 보는 검사 · hook 맞추기 `Q-613` — 계획

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **대기열** | `Q-613` — 착수 때 «예정» 행을 지우고 닻을 이 문서 1 절로 옮겼다 · 행 전문은 커밋 `92f26abe1` 의 `documents/Project_Task.md` 62행이 갖는다 |
| **이 걸음** | 닫았다(2026-12-15) — [900차](../../Project_Task/completed_871_900/entry_2026-12-15_q613_subtree_root_checks.md)<!--r665108432086--> · 판 `v8.351` · 결과는 [walkthrough](walkthrough.md)<!--r598384982914--> |
| **승인** | 사람의 원문 «aas 묶음 나 계획 승인.»(2026-12-15 · 조정자 창 · 조정자 AI 세션 전달 «작업 단계 시작») · 물음 다섯에는 따로 답이 없었다 — 조정자 AI 세션이 올린 권고 한 줄(«된다 · 방안 (1) · 세부 셋 그대로 · 덮지 않는 둘은 대기열 · 판 올림»)로 읽었다(조정 쪽 판단 · 사람의 원문 아님)<br>변경 대상 둘(`070_sources.md` · `Traceability.md`) 더함 — 조정자 AI 세션 결정 «묶음 나 변경 대상 둘 더함»(2026-12-15 · 위임 원문 «aas 관련해서 결정권한을 너에게 위임하니 다음단계를 진행할 것. 결정시 비판적인 관점에서 먼저 검토하고 결정할 것.») · 조건: `Traceability.md` 는 손으로 쓰는 행만 · `070_sources.md` 는 `SR-272` 한 행만<br>변경 대상 셋(`SDD` 진입 파일 · `feature_plan` 둘) 더함 — 조정자 AI 세션 결정 «묶음 나 변경 대상 셋 더함»(2026-12-15 · 같은 위임 · 사람 «사슬 승인 위임에 포함.») · 조건: `implements` 한 값과 `updated` 만 · 변경이력 Phase 줄은 쓰지 않는다 · `feature_plan` 둘은 구현 층에서<br>새 파일 둘(`scripts/enclosing_root.py` · `tests/test_enclosing_root.py`) 더함 — 조정자 AI 세션 «묶음 나 변경 대상 새 파일 둘 더함»(2026-12-15 · 같은 위임) |
| **판 올림 예측** | 올림 — 한 판 · `검사 W16` 의 판정이 바뀌고 규격 [체계 §2.3]<!--r639647583761--> 에 한 문장이 든다 · 판 자리 `v8.351`(묶음 가가 `v8.350` 을 올렸다 · 들이기 때 기준 가지의 판을 다시 본다) |
| **필요한 번호** | 장부 발급(2026-12-15 · 가지 `aas-worker-20261215-5`) — `SR-272` · `DD-RM-106`(새 설계 항목이 필요할 때만 — 안 쓰면 보고에 «안 씀») · `Phase-rule_monitoring.doc_checker-334` · `Phase-rule_monitoring.hooks-178` · `Q-616`(`검사 W4` 같은 이름 폴더) · `Q-617`(`Project_Task.md` 없는 subtree 의 `검사 W16` 사각) — 대기열 두 행은 들이기 단계에서 넣는다 |
| **사슬 항목** | `SR-272`(새) · `DD-RM-14` · `DD-RM-22` · `DD-RM-55` · `DD-RM-106`(새로 둘 때만) · `IT-15` · `IT-14` |
| **제공 · 필요** | 제공 없음 · 필요 없음 — 묶음 가(`Q-615`)와 주고받을 것이 없다 |
| **변경 대상** | 계획 단계 — `documents/Works/subtree_root_checks_q613/work_plan.md` · `documents/Works/subtree_root_checks_q613/work_task.md` · `documents/Works/subtree_root_checks_q613/walkthrough.md` · `documents/Project_Task.md`(착수 때 «진행 중» 한 줄 · «예정» 의 `Q-613` 행 지움 — 착수 커밋 `834212128`) |
| **변경 대상** | 작업 단계 `SyRS` 층 — `documents/SyRS/000_SyRS_ai_agent_skills/011_compliance_watch/010_watch_alarms.md` · `documents/SyRS/CHANGELOG.md` · `documents/SyRS/000_SyRS_ai_agent_skills/070_sources.md`(`SR-272` 한 행만) · `documents/Traceability.md`([Traceability §4.1]<!--r439845527745--> 손으로 쓰는 행만 · 단별 현황 · 끊긴 자리 두 절은 생성기로만) |
| **변경 대상** | 작업 단계 `SDD` 층 — `documents/SDD/020_SDD_rule_monitoring/020_overview.md` · `documents/SDD/020_SDD_rule_monitoring/033_hook_code.md` · `documents/SDD/020_SDD_rule_monitoring/CHANGELOG.md` · `documents/SDD/020_SDD_rule_monitoring.md`(`implements` 의 `SR-272` 한 값 · `updated` 만) · `documents/Traceability.md`([Traceability §4.2]<!--r770347958625--> 손으로 쓰는 행만 · 단별 현황 · 끊긴 자리 두 절은 생성기로만) |
| **변경 대상** | 작업 단계 시험 계획 층 — `documents/Integration_Test/Integration_Test.md` |
| **변경 대상** | 작업 단계 구현 층 — `scripts/check_docs.py` · `hooks/session_close_notice.py` · `tests/test_check_docs_w16.py` · `tests/test_hook_h11_closure.py` · `tests/test_hook_repo_root.py` · `documents/Implementation/rule_monitoring/doc_checker/feature_task/phase_334.md` · `documents/Implementation/rule_monitoring/doc_checker/feature_task.md` · `documents/Implementation/rule_monitoring/hooks/feature_task/phase_178.md` · `documents/Implementation/rule_monitoring/hooks/feature_task.md` · `documents/Implementation/rule_monitoring/doc_checker/feature_plan.md` · `documents/Implementation/rule_monitoring/hooks/feature_plan.md`(둘 다 `implements` 의 `DD-RM-106` 한 값 · `updated` 만 · 그 항목을 실제로 구현하는 쪽만) · `documents/Guide/system_internals.md` · `scripts/enclosing_root.py` · `tests/test_enclosing_root.py`(새 파일 둘) |
| **변경 대상** | 작업 단계 판 올림 — `documents/documentation_system/020_scope.md` · `documents/documentation_system/CHANGELOG.md` · `documents/documentation_system/Changelog/` 아래 새 판 파일 하나 · `documents/documentation_system/migration_table.md` · `.doccheck.json` |
| **진척** | [work_task.md](work_task.md)<!--r581670325999--> · 결과는 [walkthrough](walkthrough.md)<!--r598384982914--> |
| **작성** | 2026-12-15 · Claude Opus 5.5(작업자 AI 세션 · 떼어 낸 작업 폴더) |

---

## 1. 대기열 — 무엇을 바라나

흡수된 module(subtree)의 `documents/` 를 저마다 독립 루트로 읽는 검사(`검사 W16`)와 hook(`hook H11`)을,
«흡수 상태에서는 top 만 쓴다» · «둘이면 top 이 정본» 규칙([체계 §2.3]<!--r639647583761-->)과 맞춘다.
흡수된 채로 연 작업을 규칙대로 상위에 등록 · 등재해도 subtree 에서 거짓 지적이 나지 않게 한다.

## 2. 증상 — 무엇이 깨지나 (2026-12-15 다시 읽음 · `triangle_game` 은 `git -C` 로 읽기만)

`triangle_game` 커밋 `943e220b`(2026-12-14 · 완료 122차)는 `backend/documents/Works/surface_sweep_q601/` 와 `hosting/documents/Works/surface_sweep_q601/` 에 작업 문서 셋을 두었다.
같은 이름의 폴더가 루트 `documents/Works/` 에도 있다 — 그것은 하루 앞(`cf677e32` ~ `0794d267` · 2026-12-13)의 루트 몫 작업이다.

| 자리 | 지금 읽는 곳 | 실제 등록 · 등재가 있는 곳 | 결과 |
|---|---|---|---|
| `검사 W16`(`check_unregistered_units`) | 그 문서 루트의 `Project_Task.md` «진행 중»(`backend/documents/Project_Task.md`) | 루트 `documents/Project_Task.md` «진행 중»(작업 문서 단계 1 이 그렇게 적었다) | 열린 동안 거짓 warning |
| `hook H11`(`unregistered_closures` · `_registered`) | `repo_root_of` 가 고른 `backend/` 의 `Project_Task.md` · `backend/documents/Project_Task/` | 루트 `documents/Project_Task/completed_121_150/entry_…backend_hosting.md`(링크 `../../../backend/documents/Works/surface_sweep_q601/walkthrough.md`) | 닫은 턴에 거짓 지적 — `backend/documents/Project_Task/` 가 없어 `_registered` 가 곧장 False |

- 해석: 두 자리 모두 «`documents/Project_Task.md` 를 가진 가장 가까운 문서 루트» 를 정본으로 본다 — subtree 가 단독 세션용 `Project_Task.md` 를 가지면 거기서 멈춘다.
  근거: `hooks/session_close_notice.py` 의 `repo_root_of`(첫 조상) · `_registered`(`root/documents/Project_Task` 만) · `scripts/check_docs.py` 의 `check_unregistered_units`(`docs_dir / TASK_FILE` 만).
- 따르는 저장소 가운데 subtree 안에 `Project_Task.md` 를 가진 곳은 `triangle_game` 하나다(`backend/` · `hosting/`).
  근거: 작업공간의 git 저장소마다 `git ls-files` 로 `*/documents/Project_Task.md` 를 셌다(2026-12-15).

## 3. 먼저 가를 것 — 흡수된 채로 연 작업의 작업 폴더가 subtree 안에 있어도 되나

**권고: 된다.** 그러면 이 일은 «검사 · hook 이 상위 루트의 등록 · 등재를 읽는 일» 이다.

- 근거: [체계 §2.3]<!--r639647583761--> module 채택 표가 `Works/<issue>/` 를 ✅ «범위가 Unit 안에 닫히는 작업» 으로 둔다.
- 근거: `doc-place §1` 4단계 표가 `Works` 를 «닫히면 sub, 걸치면 top» 으로 둔다.
- 근거: 같은 절 «두 `Task`» 가 «흡수된 채로 작업한 것은 top 에 적고 발췌가 따라온다» 고 한다 — 자리(작업 폴더)와 기록(등록 · 등재)을 따로 정한다.
- 결과: 작업 폴더는 subtree 에 · 등록 · 등재는 top 에 — `943e220b` 는 규칙대로였고, 깨진 것은 검사 · hook 쪽이다.
- 확신도: 규격 문장은 직접 읽어 확인했다. 다만 규격이 «작업 폴더는 sub · 등록은 top» 의 조합을 한 문장으로 적지는 않는다 — 두 표를 겹쳐 읽은 해석이다.

**다른 답(안 된다)을 고르면** — 작업 폴더를 top 에만 두게 하고 subtree 의 것을 알리는 일이 된다(«방안» 절의 방안 3).
그때는 위 두 표를 고쳐야 하고(규격 변경), push-back 한 단독 저장소에 그 module 몫의 작업 기록이 남지 않는다.

## 4. 방안 — 권고와 다른 안

| 방안 | 무엇 | 덮는 것 | 걸리는 것 |
|---|---|---|---|
| **(1) 권고** | subtree 를 품은 상위 문서 루트가 있으면 그 루트의 «진행 중» · 완료 아카이브를 함께 본다 | `W16` · `H11` 둘 다 | 상위 루트를 찾는 규칙 하나를 둘이 함께 써야 한다 |
| (2) | subtree 의 `module_task/` 발췌를 등재로 친다 | `H11` 만 | `W16` 이 그대로 운다 · 발췌는 생성물이라 생성기를 돌리기 전 턴에는 없다 |
| (3) | 작업 폴더를 상위에만 두게 하고 subtree 의 것을 알린다 | 자리 규칙 | «먼저 가를 것» 에서 «안 된다» 를 고를 때만 · 규격 두 표를 고친다 · 단독 저장소에 기록이 안 남는다 |

**(1) 의 세부 — 계획 승인 때 함께 정할 것**

- 상위 루트를 어떻게 찾나 — **권고: 같은 git 작업 트리 안에서 위로 올라가 `documents/Project_Task.md` 를 가진 «가장 바깥» 조상.**
  - 근거: 흡수 상태에서는 module 과 top 이 한 git 작업 트리에 있고, push-back 한 단독 저장소에서는 module 루트가 곧 git 맨 위라 바깥 조상이 없다 — 단독 세션의 판정은 지금과 같다.
  - 다른 안: `check_docs.subtree_prefixes`(커밋 메시지의 `git-subtree-dir`)로 흡수 경계를 읽는다 — 더 정확하나 `git log` 를 매 Stop 마다 부르게 된다(`hook H11` 은 턴마다 돈다 · [DD-RM-55]<!--r988452663054--> «무게»).
  - 확신도: «git 작업 트리 맨 위 = 흡수 경계» 는 지금 따르는 저장소 하나(`triangle_game`)에서만 맞춰 본 추정이다.
- 등재 열쇠 — **권고: subtree 단위는 «top 루트 기준 경로»(`backend/documents/Works/<issue>/`)로 맞춘다.**
  - 근거: `_registered` 는 지금 `documents/` 뒤만 떼어 `Works/<issue>/` 로 찾는다. top 에 같은 이름의 폴더가 있으면(`triangle_game` 의 `surface_sweep_q601` 이 그렇다) 남의 등재를 제 것으로 읽는다.
- 상위 루트와 subtree 루트를 «함께» 보나, 상위만 보나 — **권고: 함께.**
  - 근거: subtree 의 `Project_Task.md` 는 단독 세션의 정본이다. 흡수된 작업 트리에서 단독 세션의 줄을 «없는 것» 으로 치면 그 줄이 거짓 지적을 받는다.
  - 확신도: 흡수된 작업 트리에서 subtree 의 `Project_Task.md` 에 줄을 넣는 일은 규칙상 없어야 한다 — 함께 보는 쪽은 침묵 쪽으로 기우는 안전한 쪽이라는 판단이다(추정).

**(1) 이 덮지 않는 것 — 이 묶음 밖으로 둘 것(권고)**

- `검사 W4`(`check_closed_issues` · `_open_issues`)도 이름(`Works/<issue>/`)으로 완료 링크를 읽는다 — subtree 링크가 top 의 같은 이름 폴더를 «닫힘» 으로 읽게 할 수 있다.
  확신도: 코드를 읽어 본 추정이다 — 실물 증상은 아직 없다. 대응: 계획 승인 때 «이 묶음에 더한다 / 대기열 한 줄» 을 사람이 고른다.
- subtree 에 `Project_Task.md` 가 없는 흡수 module 은 `검사 W16` 이 그 module 의 작업 단위를 어느 루트에서도 보지 않는다(top 은 제 `documents/` 밖이라 건너뛴다).
  확신도: 코드를 읽어 본 추정이다 — 그런 따르는 저장소는 지금 없다. 대응: 위와 같다.

## 5. 고칠 파일 — 계획 밖 파일 판정의 근거 (권고 안 (1) 기준)

| 층 | 파일 | 무엇 |
|---|---|---|
| `SyRS` | `documents/SyRS/000_SyRS_ai_agent_skills/011_compliance_watch/010_watch_alarms.md` | 새 요구 하나 — «흡수된 module 안의 작업 단위는 그것을 품은 상위 저장소의 진행 중 · 완료로 판정한다» · `SR-47` · `SR-247` 은 넓히지 않는다(`doc-syrs` «넓히지 않고 더한다») |
| `SDD` | `documents/SDD/020_SDD_rule_monitoring/020_overview.md` | `DD-RM-14` 의 `W16` 판정 절차 — 상위 루트의 «진행 중» 도 읽는다 |
| `SDD` | `documents/SDD/020_SDD_rule_monitoring/033_hook_code.md` | `DD-RM-22`(`H11` 등재 열쇠) · `DD-RM-55`(루트 판정)에 상위 루트 규칙 — 새 설계 항목 하나로 둘지 기존 둘을 고칠지는 `SDD` 층에서 정한다 |
| 시험 계획 | `documents/Integration_Test/Integration_Test.md` | `IT-15`(문서 검사기) · `IT-14`(hook) 재현 절차 — 흡수 작업 트리 · 단독 저장소 · 같은 이름 폴더 |
| 구현 | `scripts/check_docs.py` · `hooks/session_close_notice.py` | `check_unregistered_units` · `_registered` · `unregistered_closures` — 상위 루트 찾기는 한 곳에 둔다(자리는 구현 층에서) |
| 시험 | `tests/test_check_docs_w16.py` · `tests/test_hook_h11_closure.py` · `tests/test_hook_repo_root.py` | 위 재현 절차의 시험 |
| 구현 기록 | `documents/Implementation/rule_monitoring/doc_checker/feature_task/phase_<N>.md` · `documents/Implementation/rule_monitoring/hooks/feature_task/phase_<N>.md` | Phase 둘 — 번호는 장부 |
| 규격 · 판 | `documents/documentation_system/020_scope.md`([체계 §2.3]<!--r639647583761-->) · `documents/documentation_system/Changelog/change_log_<날짜>_v8.<N>_<이름>.md` · 이행표 칸 · `.doccheck.json` | 그 절의 «두 `Task`» 에 «검사 · hook 은 흡수된 module 의 등록 · 등재를 top 에서 읽는다» 한 문장 · 판 올림 |
| 안내 | `documents/Guide/system_internals.md` | `H11` · `W16` 행의 침묵 조건 |
| 공유(들이기 때만) | `documents/Project_Task.md` · `documents/Tag.md` · 완료 이력 · 생성물 · 기준선 | 들이기 단계에서 기준 가지를 합친 뒤 |

**`OCD` 층은 열지 않는다(권고)** — 사람의 운용 흐름이 바뀌지 않는다. 확신도: 판정이다 — 사람이 달리 정할 수 있다.

## 6. 필요한 번호 — 계열과 개수만 (받지 않았다)

| 계열 | 개수 | 쓰는 곳 |
|---|:-:|---|
| `SR` | 1 | 새 요구 |
| `DD-RM` | 0 ~ 1 | 새 설계 항목으로 둘 때만 — 기존 `DD-RM-14` · `DD-RM-22` · `DD-RM-55` 를 고치면 0 |
| `Phase-rule_monitoring.doc_checker` | 1 | `W16` 구현 |
| `Phase-rule_monitoring.hooks` | 1 | `H11` 구현 |
| `Q` | 0 ~ 2 | «방안» 절의 «덮지 않는 것» 둘을 대기열로 돌릴 때만 |

## 7. 판 올림 — 올린다(한 판 · 권고)

- 근거: `검사 W16` 의 판정이 바뀌고 따르는 저장소(`triangle_game`)의 결과가 달라진다 · 규격 [체계 §2.3]<!--r639647583761--> 에 한 문장이 든다.
- 번호: 지금 `v8.349` — 다음 판 자리는 들이기 때 기준 가지의 실제 판을 보고 정한다(묶음 가가 먼저 판을 올리면 그 다음).
- 확신도: 판정이다 — `doc-edition` 판정 절차는 작업 단계에서 다시 밟는다.

## 8. 따르는 저장소에 미칠 것

- `triangle_game` — 판을 따라가면 `backend/` · `hosting/` 루트의 `W16` · `H11` 거짓 지적이 사라진다. 그 저장소의 문서는 고칠 것이 없다(규칙대로였다).
  쓰는 일은 그 저장소의 작업자 AI 세션이 판 이행으로 한다 — 이 묶음은 읽기만 한다.
- 다른 따르는 저장소 — subtree 안에 `Project_Task.md` 가 없어 판정이 바뀌지 않는다(2026-12-15 셈).
- 단독 저장소(push-back 받은 `supabase2` · `firebase_proj`) — 바깥 조상이 없어 판정이 지금과 같다.

## 9. 묶음 가(`Q-615`)와의 겹침 · 제공/필요 · `Q-614`

| 무엇 | 판정 |
|---|---|
| 겹칠 수 있는 파일 | 공유 파일(`Project_Task.md` · `Tag.md` · 완료 이력 · 생성물 · 기준선)과, 둘 다 판을 올리면 `.doccheck.json` · 체계 변경이력 색인 · 이행표 — 들이기 차례(가 → 나)로 가른다 |
| 본문 파일 | 묶음 가는 `042_non_chain.md`(작은 지시 경계) · 이 묶음은 `020_scope.md`([체계 §2.3]<!--r639647583761-->) — 겹치지 않는다(묶음 가의 착수 커밋 `d29ec00b3` 만 읽고 본 판정 · 계획서는 아직 안 읽었다) |
| 제공/필요 | 서로 주고받을 것 없음 |
| `Q-614` | 이 묶음이 들어간 뒤 열기로 권고되었다. 이 묶음은 `gen_tags` 생성기 · `doc-work` 마감 차례를 고치지 않는다 — 겹치는 파일 없음 · 이 묶음의 닫기 커밋은 지금 규칙대로 생성기를 돌린다 |

## 10. 차례 — 승인 뒤

1. `SyRS` 층 → 미커밋으로 멈춤 «aas 묶음 나 SyRS 승인»
2. `SDD` 층 → 멈춤 «aas 묶음 나 SDD 승인»
3. 시험 계획 층 → 멈춤 «aas 묶음 나 시험 계획 승인»
4. 구현 · 판 올림 · 시험 → 멈춤 «aas 묶음 나 들이기 승인»
5. 들이기 — 묶음 가 다음 · 기준 가지를 먼저 합친다 · 목표는 12-24 aas 주기 회차 전(못 마치면 회차를 미루고 미룬 날을 적는다 — ADR-0049 §2.1)

## 11. 사람에게 물을 것 (멈춤 «aas 묶음 나 계획 승인»)

1. «먼저 가를 것» — 된다(권고) / 안 된다
2. «방안» — (1)(권고) / (2) / (3)
3. «방안» (1) 의 세부 셋 — 상위 루트 찾기(git 작업 트리 · 권고) · 등재 열쇠(top 기준 경로 · 권고) · 함께 보기(권고)
4. «방안» 의 «덮지 않는 것» 둘 — 대기열 한 줄씩(권고) / 이 묶음에 더한다
5. «판 올림» — 한 판(권고)

## 변경이력

- **2026-12-15 (닫기)** — 닫았다 — 900차 · 판 `v8.351` · 1 절 제목의 `Q-613` 닻을 완료 항목으로 넘김(Claude Opus 5.5 · 작업자 AI 세션).

- **2026-12-15** — 계획 내용(Claude Opus 5.5 · 작업자 AI 세션).

- **2026-12-15** — 신설(착수 · Claude Opus 5.5 · 작업자 AI 세션).

## 용어 요약표

| 용어 | 쉬운 설명 |
|---|---|
| subtree | 다른 저장소를 통째로 한 폴더로 흡수한 것 — 그 폴더에도 `documents/` 가 있다 |
| 독립 루트 | 검사 · hook 이 «이 `documents/` 가 한 저장소다» 로 보고 그 안의 `Project_Task` 만 읽는 자리 |
| top · 상위 루트 | subtree 를 품은 저장소의 맨 위 문서 루트 — 흡수 상태의 정본 |
| push-back | 흡수한 폴더를 원래 저장소로 되돌려 보내는 것 — 그 뒤 module 은 단독 저장소로 산다 |
| 등록 · 등재 | 등록 = «진행 중» 표에 한 줄 · 등재 = 닫은 뒤 완료 이력에 항목 |
| 등재 열쇠 | 완료 이력에서 그 단위를 찾을 때 쓰는 경로 조각 |
