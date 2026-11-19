---
type: work_plan
updated: 2026-11-19
status: closed
tag: t494501696313
---

# hook 진입점 예외 · 표면 검토 도구 다듬기(Q-480 · Q-483 ~ Q-486 · Q-492) — 계획

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **대기열** | [Q-480](../../Project_Task.md)<!--r589388193006--> · [Q-483](../../Project_Task.md)<!--r589388193006--> · [Q-484](../../Project_Task.md)<!--r589388193006--> · [Q-485](../../Project_Task.md)<!--r589388193006--> · [Q-486](../../Project_Task.md)<!--r589388193006--> · [Q-492](../../Project_Task.md)<!--r589388193006--> — 여섯 다 «전체» 를 다룬다 |
| **변경 대상** | `documents/SDD/020_SDD_rule_monitoring/020_overview.md`(§2 «예외 처리는 이 축과 별개다» 의 어긋남 줄 — Q-480 `B09`) |
| **변경 대상** | `documents/SDD/020_SDD_rule_monitoring/010_categories.md`(§1 [DD-RM-16] «얼마나» 행 끝 구절 — Q-480 `B60`) |
| **변경 대상** | `documents/SDD/020_SDD_rule_monitoring/031_hook_doc.md`(§3.11 «돌지 못한 회차를 남긴다» · «행이 어느 저장소인지 밝힌다» · 화면 요약 줄 · §3.11.2 표 1행 · «시간 초과» 안내 문단 · §3.15.2 [DD-RM-72]) |
| **변경 대상** | `documents/SDD/020_SDD_rule_monitoring/CHANGELOG.md`(맨 위 항목 하나 — 묶음 4 도 한 항목을 더할 수 있다 · 들이기 때 둘 다 남기는 `L1`) |
| **변경 대상** | `hooks/surface_check_notice.py`(Q-480 `B09` · `B60` · Q-484) |
| **변경 대상** | `scripts/check_answer.py`(Q-480 `B09` — `hook H5`) |
| **변경 대상** | `hooks/stdin_python_guard.py`(Q-480 `B09` — `hook H12`) |
| **변경 대상** | `scripts/check_surface.py`(Q-484 · Q-485 · Q-486 · Q-492) |
| **변경 대상** | `scripts/check_docs.py`(Q-483 `C53` — 주석만) |
| **변경 대상** | `scripts/doc_scope.py`(Q-483 `C72`) |
| **변경 대상** | `hooks/session_close_notice.py`(Q-483 «session» — 출력 한 줄) |
| **변경 대상** | `tests/test_hook_top_level_exception.py`(새 파일 — Q-480 `B09`) |
| **변경 대상** | `tests/test_surface_hook.py`(Q-480 `B60`) |
| **변경 대상** | `tests/test_doc_scope.py`(Q-483 `C72` — DEFAULT_GRADE 단언 한 줄) |
| **변경 대상** | `tests/test_hook_h3.py`(Q-483 «session» — `mode_end` 출력 단언 하나) |
| **변경 대상** | `tests/test_worktree_workspace.py`(Q-484) |
| **변경 대상** | `tests/test_surface_reviewer_guard.py`(Q-485) |
| **변경 대상** | `tests/test_check_surface.py`(Q-486 · Q-492) |
| **변경 대상** | `documents/Implementation/rule_monitoring/hooks/feature_task/`(Phase 하나 — 장부가 번호를 준다) |
| **변경 대상** | `documents/Implementation/rule_monitoring/hooks/feature_task/phase_171.md`(장부 `reserve` · 2026-11-19 — 장부 `check` 가 폴더 행을 계획 밖으로 알려 파일 행을 더했다) |
| **변경 대상** | `documents/Implementation/rule_monitoring/surface_checker/feature_task/`(Phase 하나 — 장부가 번호를 준다) |
| **변경 대상** | `documents/Implementation/rule_monitoring/surface_checker/feature_task/phase_240.md`(장부 `reserve` · 2026-11-19 — 같은 까닭) |
| **변경 대상** | `documents/Implementation/rule_monitoring/doc_checker/feature_task/`(Phase 하나 — 장부가 번호를 준다) |
| **변경 대상** | `documents/Implementation/rule_monitoring/doc_checker/feature_task/phase_298.md`(장부 `reserve` · 2026-11-19 — 같은 까닭) |
| **변경 대상** | `documents/Implementation/rule_monitoring/hooks/feature_plan.md`(변경이력 한 줄 · `updated` — 변경 계약 `phase-to-feature-plan`) |
| **변경 대상** | `documents/Implementation/rule_monitoring/surface_checker/feature_plan.md`(같음) |
| **변경 대상** | `documents/Implementation/rule_monitoring/doc_checker/feature_plan.md`(같음) |
| **변경 대상** | `documents/Implementation/rule_monitoring/answer_checker/feature_plan.md`(변경이력 한 줄 — `scripts/check_answer.py` 가 그 Feature 의 `source:` 라 변경 계약이 물을 때만 · 확신도: 추정) |
| **변경 대상** | `documents/Implementation/rule_monitoring/hooks/feature_task.md` · `documents/Implementation/rule_monitoring/surface_checker/feature_task.md` · `documents/Implementation/rule_monitoring/doc_checker/feature_task.md`(Phase 색인 — 색인 생성기의 생성물) |
| **변경 대상** | `documents/Works/hook_surface_tools_q480/work_plan.md` · `documents/Works/hook_surface_tools_q480/work_task.md` · `documents/Works/hook_surface_tools_q480/walkthrough.md` |
| **들이기 단계에서 고칠 공유 파일** | `documents/Project_Task.md` · 완료 색인 · Tag 사전 · Works 색인 · `documents/metrics.md` · `documents/.doc_provenance.json`(신선도 기준선) — 생성기 · 도구로만 다시 만든다 · 손으로 고치지 않는다 |
| **다른 묶음과 겹치는 파일** | 묶음 4(Q-489)가 `020` 설계의 행 밖 잔여를 고친다 — 이 묶음과 같은 파일은 `documents/SDD/020_SDD_rule_monitoring/020_overview.md`(«한 벌» 표 · 입구 줄)와 `documents/SDD/020_SDD_rule_monitoring/CHANGELOG.md` 이다(추정 — 4 의 계획서를 보지 않았다). `033_hook_code.md` · `034_hook_session.md` 는 이 묶음이 고치지 않는다 |
| **상위** | 없다 — 설계를 «고치는» 작업이다(아래 «사슬 항목») |
| **사슬 항목** | 고치는 설계 항목: [DD-RM-01](../../SDD/020_SDD_rule_monitoring/020_overview.md)<!--r341432359681-->(§2<!--r711883871262--> 머리 줄) · [DD-RM-16](../../SDD/020_SDD_rule_monitoring/010_categories.md)<!--r475985684991--> · [DD-RM-17](../../SDD/020_SDD_rule_monitoring/031_hook_doc.md)<!--r578108176232--> · [DD-RM-51](../../SDD/020_SDD_rule_monitoring/031_hook_doc.md)<!--r578108176232--> · [DD-RM-72](../../SDD/020_SDD_rule_monitoring/031_hook_doc.md)<!--r578108176232--> 의 본문 — 새 항목 · 요구 · 시나리오는 없다 |
| **제공 · 필요** | 제공: 표면 검토 기록 행의 새 키 하나(Q-484 · 이름은 9 절 물음 3) · 검사기 화면 줄 셋(건너뜀 줄 · 물음 내용 줄 · 시간 초과 안내) · 필요: `harness.original_folder` · `harness.silent` · hook `H10` 의 «건너뛴다» 거름(`judge`) · 규격 [SDD칸갈래] «머리 문장» 문단(체계 `v8.308`) |
| **판 올림 예측** | 안 올림(추정) — 규격 · 검사 규칙을 고치지 않는다 · 7 절 |
| **검사 무게** | `check_all` 13단계(회귀) 전체 — hook 셋 · 검사기 넷을 고친다 |
| **진척** | [work_task.md](work_task.md)<!--r812799759847--> · 결과는 [walkthrough](walkthrough.md)<!--r578987337330--> |
| **멈춤** | `묶음 1 계획`(조정자 AI 세션이 승인했다 · 2026-11-19) → «작업 단계 시작» 을 기다림 → `묶음 1 SDD 층` → 들이기 — 6 절 |
| **결정** | 위임 — 사람 «Q-480 부터 Q-492 까지의 예정항목들을 적절한 묶음으로 해서 병렬로 실행하고자 함.» · 고른 답 «위임 · Q-490 나눌지만 사람» · 조정자 AI 세션이 승인한 자리는 진척의 «최종 평가 목록» 에 오른다 |

**최종 업데이트:** 2026-11-19 · **작성자:** Claude (Opus 5.5)

---

## 1. 배경 · 목적

**재료** — 2026-11-19 SDD 코드 되풀이 작업의 결과 보고 «남은 것» 절에서 사람이 고른 후보 여섯이다.

| 항목 | 재료 | 한 줄 |
|---|---|---|
| Q-480 | [unit `020` 앞쪽 결과 보고](../sdd_trim_020_front/walkthrough.md)<!--r116754204487--> 3 절 (1) · (2) | `hook H5` · `H10` · `H12` 의 최상위 예외 받기(`B09`) · 검토자 명령이 없는 hook 회차의 실패 행(`B60`) |
| Q-483 | [unit `020` 뒤쪽 결과 보고](../sdd_redundancy_020_back/walkthrough.md)<!--r792664801536--> 3 절 · 앞쪽 3 절 (3) | 주석 · 안 쓰는 상수 · 회수된 낱말 |
| Q-484 | [unit `000` · `010` 결과 보고](../sdd_redundancy_unit_000_010/walkthrough.md)<!--r591161136647--> 3 절 | 표면 검토 기록에서 떼어 낸 작업 폴더의 회차를 가른다 |
| Q-485 | 같은 절 | 건너뛴 직접 회차를 화면에 찍는다 |
| Q-486 | [unit `040` · `050` 결과 보고](../sdd_redundancy_040_050/walkthrough.md)<!--r819178896403--> 3 절 | 시간 초과로 끊긴 회차가 «지적 0» 으로 읽히지 않게 한다 |
| Q-492 | 앞 조정자 AI 세션(2026-11-18)의 인계 — 조정자 지시가 옮겼다 | 검사기 화면에 «무엇을 물었나» 를 찍는다 |

**하지 않는 것**
- 답변 기록(`hook H5` 의 기록)의 저장소 이름 칸은 고치지 않는다 — Q-484 는 표면 검토 기록만이다(9 절 물음 3).
- `033_hook_code.md` · `034_hook_session.md` 의 행 밖 잔여는 묶음 4 의 몫이다.
- `skills/doc-coordinate/SKILL.md` · `skills/doc-seed/SKILL.md` 는 고치지 않는다 — 아래 2 절 «안내서 점검».

## 2. 계획 점검 — 다시 맞댄 것 (2026-11-19)

### 2.1 코드 자리

| 항목 | 다시 맞댐 | 확신도 |
|---|---|---|
| `B09` `H5` | `scripts/check_answer.py` 의 `main()` 이 `_run()` 을 받지 않고 부른다 · codex · antigravity 갈래만 `try` 다 | 확인 |
| `B09` `H10` | `hooks/surface_check_notice.py` 의 `main()` — stdin 읽기 · 설정 읽기(`ValueError`)만 받는다 · `__main__` 에 `try` 없음 | 확인 |
| `B09` `H12` | `hooks/stdin_python_guard.py` 의 `main()` — 판정은 `try` 안 · 뒤의 `import harness` · `harness.feedback` 은 밖 | 확인 |
| `B09` 본보기 | `hooks/doc_check_notice.py` 끝 — `__main__` 에서 `except Exception` → stderr 한 줄 · `exit 0` | 확인 |
| `B60` | `hooks/surface_check_notice.py` 의 `if not cfg.get("cmd")` 갈래 — 되먹임만 내고 검사기를 부르지 않는다 · 기록 행 없음 · 같은 파일의 `_keep_reentry_failure` 가 한 행 쓰기를 이미 갖는다 | 확인 |
| Q-483 `C53` | `scripts/check_docs.py` 의 `TRACE_ID` — 앞 lookbehind 는 `[A-Za-z0-9_\-\[]`, 뒤 lookahead 는 `[A-Za-z0-9_\-]` · 주석은 «영문자·숫자·하이픈·`[`» 로 밑줄이 빠지고 앞뒤가 같다고 읽힌다 | 확인 |
| Q-483 `C72` | `scripts/doc_scope.py` 의 DEFAULT_GRADE — 코드에서 쓰는 곳 0 · `tests/test_doc_scope.py` 단언 한 줄만 · 설계 · 안내서 언급 0 | 확인 |
| Q-483 «session» | `hooks/session_close_notice.py` 의 handoff 안내 «[체계 §2.4]<!--r531007037728--> 규격(session·status·done/)» — 체계 `020_scope.md` 가 «`session:` 을 회수했다(`v8.169`)» 라 적는다 | 확인 — 대기열 칸의 «추정» 을 걷는다 |
| Q-484 | `scripts/check_surface.py` 의 `repo_name` 은 떼어 낸 작업 폴더에서도 원래 작업 폴더 이름을 돌려준다 — [DD-RM-72] 가 정한 대로다(`Q-408`). 그래서 `repo` 를 바꾸지 않고 **다른 키**를 더해야 한다 · 행을 쓰는 곳은 셋(`keep_answer` · `keep_failure` · hook 의 `_keep_reentry_failure`) | 확인 |
| Q-485 | `run_one` 의 `reviewing_now` 갈래 — `keep_failure(…, key=SKIPPED_KEY)` 만 하고 화면에 아무것도 안 찍는다 · hook `H10` 의 `judge` 는 «건너뛴다» 가 든 줄을 사람에게 말하지 않는다 | 확인 |
| Q-486 | 시간 초과면 검사기가 `[표면] 시간 초과 — N초에 끊었다 — … «검토 없이» 지나갔다` 를 찍고 `timeout_hint` 가 설정 열쇠를 안내한다 · 재진입 회차면 hook 이 말하지 않는다 | 확인 |
| Q-492 | 요약 줄은 `물음 {len(asked)} · 지적 …` 뿐 · 물음의 머리 구절은 프롬프트의 `C1  (줄 범위)  <머리> — <풀이>` 줄에 있다 | 확인 |

### 2.2 Q-486 의 전제 — «큰 문서» 가 아니었다

**실물 `050_SDD_tag_tool/060_file_refs.md` 는 10,535 바이트다** — 큰 설계 문서가 아니다.
- 근거: 공용 표면 기록(작업공간 `.surface_answers.jsonl`)의 그 회차 행 — `via: hook` · 재진입 아님 · `prompt_bytes` 8,657 · `fresh` 12 · «시간 초과 — 360초에 끊었다»(2026-11-19 12:55).
- 근거: 같은 기록의 2026-11-1x 시간 초과 행 11 개의 프롬프트 크기가 8,590 ~ 126,756 이다 — 작은 문서도 끊겼다.
- 결과: 크기로 상한을 늘리는 고침은 이 사건을 막지 못한다. 그날은 작업자 넷이 함께 돌았다.
- 확신도: 추정 — 느려진 까닭(동시 부하 · 검토자 쪽 재시도)은 기록으로 가를 수 없다. 표본 11 행이다.
- 결과: 그 회차는 재진입이 아니어서 hook 이 시간 초과 줄을 되먹임으로 냈다(위 행) — «화면에 없었다» 가 아니라 **«검토 없음» 이 «지적 0» 과 가깝게 읽혔다** 가 문제다.

### 2.3 안내서 · mock 점검 (규격이 묻는 두 물음)

| 물음 | 찾은 것 | 처리 |
|---|---|---|
| 바꾸는 진입점 · 명령을 설명하는 안내서가 있나 | `Guide/system_internals.md`(`H10` 발화 조건 · 설정 표) · `Guide/adopt_in_new_workspace.md` 와 `skills/doc-seed/SKILL.md`(«시간 초과» 때 열쇠 안내) · `skills/doc-coordinate/SKILL.md`(«`[표면] … 물음 N · 지적 M` 줄이 없으면 돌지 않은 것» · 함정 3 «수만 받았다») | 고치지 않는다 — 발화 조건 · 열쇠 안내 · 요약 줄 꼴이 그대로다. Q-492 는 함정 3 의 대응을 도구가 돕는 쪽이라 문장이 틀리지 않는다(`doc-coordinate` 는 묶음 3 Q-487 이 연다) |
| 바꾸는 함수를 바꿔 끼우는(mock) 시험이 있나 | `tests/test_surface_reviewer_guard.py` 가 `_keep_reentry_failure` 를 바꿔 끼운다 · `run_external` · `reviewing_now` · `keep_failure` 를 여러 시험이 바꿔 끼운다 | 그 함수들의 이름 · 인자를 바꾸지 않는다 — `B60` 은 새 함수를 두거나 `_keep_reentry_failure` 에 기본값 인자를 더한다 · 시험이 깨지면 계획 밖이라 먼저 멈춘다 |

## 3. 항목마다 — 고칠 꼴 · 시험

**시험은 고치기 «전» 에 깨지는 것부터 쓴다** — 깨지는 것을 진척에 적고 고친다.

| 항목 | 고칠 꼴(권고 — 9 절) | 먼저 깨지는 시험 |
|---|---|---|
| Q-480 `B09` | 세 진입점에 최상위 예외 받기 — 받으면 stderr 한 줄 · harness 가 JSON 을 요구하면 `harness.silent` 를 한 번 해 보고 · `exit 0`(`H2` 꼴) | 새 `tests/test_hook_top_level_exception.py` — hook 마다 안쪽 함수 하나가 예외를 내게 하고 «종료 코드 0 · traceback 없음 · stderr 한 줄» |
| Q-480 `B60` | 검토자 명령이 없는 hook 회차도 문서마다 실패 행 한 줄(«검토자가 설정되지 않았다») — 되먹임은 그대로 | `tests/test_surface_hook.py` — 설정에 `cmd` 가 없을 때 기록 행이 문서 수만큼 |
| Q-483 `C53` | 주석을 코드에 맞춘다 — «앞은 영문자·숫자·밑줄·하이픈·`[` · 뒤는 `[` 를 막지 않는다» | 없음 — 주석만이다 |
| Q-483 `C72` | DEFAULT_GRADE 를 지운다 · 시험의 그 단언 한 줄을 지운다 | 없음 — 지운 뒤 회귀 |
| Q-483 «session» | 출력을 «[체계 §2.4]<!--r531007037728--> 규격(status·done/)» 으로 | `tests/test_hook_h3.py` — `mode_end` 출력에 «session» 이 없다 |
| Q-484 | 기록 행에 떼어 낸 작업 폴더 이름 키 — 원래 작업 폴더에서 돈 회차면 키를 두지 않는다 · 옛 행은 채우지 않는다 · 행을 쓰는 세 곳이 한 함수로 값을 구한다 | `tests/test_worktree_workspace.py` — 떼어 낸 폴더에서 쓴 행에 그 키 · 원래 폴더 행에는 없음 |
| Q-485 | `reviewing_now` 갈래에서 `[표면] 다른 검토가 도는 중 — 건너뛴다 (<rel>)` 한 줄 — hook 은 기존 «건너뛴다» 거름으로 말하지 않는다(검토자 안 hook 을 «조용히» 끝내는 까닭이 그대로 선다) | `tests/test_surface_reviewer_guard.py` — 직접 회차에서 그 줄이 찍힌다 · hook `judge` 를 거치면 말하지 않는다 |
| Q-486 | 시간 초과 줄 뒤에 «검토 없음 — 지적 0 이 아니다 · 직접 회차로 다시: `check_surface.py --root … --file <rel> --timeout <더 긴 값>`» 한 줄 · 기록 행의 까닭은 그대로(까닭별로 센다) | `tests/test_check_surface.py` — `run_external` 이 시간 초과를 낼 때 그 안내 줄 |
| Q-492 | 요약 줄 바로 아래 한 줄 `  물음: C1 <머리 구절> · C2 <머리 구절>` — 머리 구절은 프롬프트의 물음 줄에서 «—» 앞까지 · 재진입에서는 지적이 아니라 말하지 않는다 | `tests/test_check_surface.py` — 회차 출력에 물음 줄과 머리 구절 |

- 조건: 설계는 «머리 문장» 에 함수 · 상수 이름을 박지 않는다(규격 [SDD칸갈래] · 체계 `v8.308`) — 이름은 «확인할 자리» 줄로 간다.
- 조건: Q-480 · Q-485 의 «어긋남» 줄은 코드를 고친 커밋에서 지운다 — 문서가 «지금 버그» 라 적은 것은 고친 뒤 지운다.
- 확신도: Q-492 의 머리 구절 자르기는 지금 물음 줄 꼴(`C1  (줄 범위)  …`)에 기댄다 — 판정 규칙 skill 의 물음 줄 꼴이 바뀌면 시험이 잡는다(추정).

## 4. 설계를 어디서 고치나

| 항목 | 자리 | 무엇 |
|---|---|---|
| Q-480 `B09` | `020_overview.md` §2<!--r711883871262--> | 어긋남 줄을 지우고 «확인할 자리» 한 줄(세 진입점) |
| Q-480 `B60` | `031_hook_doc.md` §3.11<!--r286005509756--> «돌지 못한 회차를 남긴다» · `010_categories.md` [DD-RM-16] «얼마나» 행 | 어긋남 줄 · 끝 구절을 지운다 — 규칙 문장(«설정 없음» 이 실패 갈래)은 이미 맞다 |
| Q-484 | `031_hook_doc.md` §3.15.2<!--r405974970011--> [DD-RM-72] · `031_hook_doc.md` §3.11<!--r286005509756--> «행이 어느 저장소인지 밝힌다» | 불릿 하나 — «떼어 낸 작업 폴더에서 돈 회차는 그 폴더 이름을 저장소 이름과 다른 칸에 함께 밝힌다» · 왜 · 어기면 |
| Q-485 | `031_hook_doc.md` §3.11.2<!--r518019415053--> [DD-RM-51] 표 1행 | «조용히 로그만» → «hook 은 말하지 않고 로그만 · 직접 회차는 화면에 건너뜀 줄» |
| Q-486 | `031_hook_doc.md` §3.11.2<!--r518019415053--> «시간 초과면 설정 열쇠를 한 줄 안내한다» 문단 | 안내에 «검토 없음» 과 직접 회차 명령을 더한다 |
| Q-492 | `031_hook_doc.md` §3.11<!--r286005509756--> 화면 요약 줄 자리 | «요약 줄 아래에 그 회차가 물은 것을 한 줄로» |
| 묶음 | `CHANGELOG.md` | 맨 위 항목 하나 |

## 5. 장부 · 번호

| 종류 | 수 | 어디 |
|---|:-:|---|
| Phase | 3 | `hooks`(Q-480 `B09` 세 hook · Q-483 «session») · `surface_checker`(Q-480 `B60` · Q-484 · Q-485 · Q-486 · Q-492) · `doc_checker`(Q-483 `C53` · `C72`) |
| 대기열 · 요구 · 시나리오 · 설계 항목 | 0 | 새것이 없다 |

- 조건: 번호는 조정자 AI 세션이 장부로 준다 — 손으로 고르지 않는다.
- 확신도: `B09` 의 `H5`(`scripts/check_answer.py`)를 `hooks` Phase 에 넣는 것은 «hook 진입점» 이라는 축으로 묶은 것이다 — `answer_checker` Feature 에 따로 Phase 를 두는 길도 있다(9 절 물음 7).

## 6. 차례 · 커밋 단위 · 멈춤

| # | 걸음 | 무엇 | 멈춤 |
|:-:|---|---|---|
| 1 | 설계 | 4 절 전부 — 미커밋 | — |
| 2 | 시험 먼저 → 코드 | 3 절 항목마다 깨지는 시험 → 고침 · Phase 셋 · Feature 계획서 변경이력 — 미커밋 | — |
| 3 | 층 멈춤 | 설계 diff 와 코드 diff 를 함께 올린다 · 직접 표면 회차를 끝낸 뒤 보고 | `묶음 1 SDD 층` |
| 4 | 층 승인 뒤 커밋 | 커밋 `Q-480` · `Q-483` · `Q-484` · `Q-485` · `Q-486` · `Q-492` 여섯 — 항목마다 설계 · 코드 · 시험 · Phase 를 한 커밋에 | — |
| 5 | 들이기 | «들이기 단계 시작» 뒤 — `main` 합침(rebase 아님) → 회귀 → 마감(결과 보고 · 생성기 · `land` · «Ledger: …» 커밋) → 원래 폴더 앞으로 감기 → push | 들이기 |

- 근거: 설계와 코드를 한 층 멈춤에 함께 올리는 까닭 — 고치는 설계 문장 대부분이 «코드가 이렇게 한다» 를 적는 자리라, 코드를 보지 않고 설계만 승인하면 같은 것을 두 번 본다.
- 근거: 항목마다 한 커밋인 까닭 — 여섯이 서로 기대지 않아 하나씩 되돌릴 수 있어야 한다. 한 설계 파일(`031_hook_doc.md`)을 여러 커밋이 나눠 가지므로 커밋마다 그 항목의 hunk 만 담는다.
- 조건: 설계를 바꾸지 않는 Q-483 도 층 승인 뒤 커밋한다 — 한 번에 올려 한 번에 받는다.
- 조건: 계획 밖 파일을 고치게 되면 먼저 멈춘다(9 절의 시험 파일 하나 · mock 시험이 깨질 때).
- 조건: 이 묶음은 표면 검토 도구 자체를 고친다 — 층 멈춤의 직접 회차를 고친 검사기로 돌렸으면 그 사실과 화면을 보고에 적는다.

## 7. 판 올림 예측

**안 올림**(추정) — 고치는 것은 이 저장소의 설계 · hook · 검사기다. 규격(`documents/documentation_system/`)과 문서 검사 규칙을 바꾸지 않는다.
- 조건: 검사기 화면 줄 셋과 기록 행 키 하나가 바뀐다 — 앞 선례(`Q-479` · 완료 769차의 `B72`)처럼 판을 올리지 않는 쪽으로 보이나 마감 때 `doc-edition` 으로 다시 판정하고 결과 보고에 남긴다.

## 8. 검증 계획

| # | 항목 | 통과 기준 |
|---|------|-----------|
| V1 | 고치기 전 시험 | 3 절의 «먼저 깨지는 시험» 이 고치기 전에 깨진다 — 진척에 적는다 |
| V2 | 고친 뒤 | 그 시험 통과 · 바뀐 파일의 구문 검사 |
| V3 | 층 멈춤의 직접 표면 회차 | `[표면] … 물음 N · 지적 M` 줄을 보고에 옮긴다 · 고친 도구로 돌렸으면 그 사실 |
| V4 | `check_all` | 새 실패 0 · 남은 지적은 판정을 적는다 |
| V5 | 들이기 전 | `main` 합친 뒤 전체 회귀 통과 · `land` 뒤 `check_all` 20단계 |

## 9. 조정자 AI 세션이 정할 물음

답의 보기 — *«묶음 1 계획 — 권고대로»* · *«묶음 1 계획 — 물음 5 는 나) · 나머지 권고대로»*.

| # | 물음 | 권고 | 다른 길 |
|:-:|---|---|---|
| 1 | **`B09` 최상위 예외에서 무엇을 내고 빠지나** | 가) stderr 한 줄 · harness 가 JSON 을 요구하면 `harness.silent` 를 한 번 해 보고 · `exit 0` — `H5` 의 codex · antigravity 갈래가 이미 그렇게 한다 | 나) `H2` 꼴 그대로(stderr 한 줄 · `exit 0` · JSON 없음) — 그 harness 에서 출력 꼴이 깨질 수 있다 |
| 2 | **Q-483 `C72` DEFAULT_GRADE** | 가) 지운다 · 시험 단언 한 줄도 — 모르는 등급을 막는 것은 호출부다 | 나) 호출부가 그 값을 기본값으로 쓰게 한다(동작이 바뀐다) · 다) 둔다 |
| 3 | **Q-484 새 키** | 가) 키 `worktree` · 값은 떼어 낸 작업 폴더 이름 · 원래 폴더면 키 없음 · 표면 검토 기록만 | 나) 값을 절대 경로로 — 같은 이름의 폴더가 갈리지만 기록에 장치 경로가 남는다 · 다) 답변 기록(`H5`)도 함께 — 범위가 넓어진다 |
| 4 | **Q-485 건너뜀 줄을 누가 거르나** | 가) 검사기는 늘 찍고 hook 은 기존 «건너뛴다» 거름으로 말하지 않는다 | 나) 검사기가 `--via direct` 일 때만 찍는다 — 거름을 둘로 둔다 |
| 5 | **Q-486 어떻게 다루나** — 2.2 절: 큰 문서 때문이 아니었다(추정) | 가) 시간 초과 줄에 «검토 없음 — 지적 0 이 아니다» 와 직접 회차 명령을 붙인다 · 상한은 그대로 | 나) 문서 하나인 hook 회차는 검토자 상한을 hook 예산까지 늘린다 — 턴이 최대 20분 막힌다 · 다) 시간 초과면 한 번 다시 부른다 — 몫을 더 쓴다 |
| 6 | **Q-492 물음 내용을 어디에** | 가) 요약 줄 아래 한 줄로 늘 — 회차마다 한 줄 는다 | 나) 지적 줄에만 물음 머리를 붙인다 — 지적 0 회차에는 여전히 안 보인다 |
| 7 | **Phase · 멈춤 · 커밋** | 가) 6 절 — Phase 셋 · 층 멈춤 하나 · 항목마다 커밋 | 나) `answer_checker` 에 Phase 를 더해 넷 · 다) 층 멈춤을 항목마다 |

### 9.1 조정자 AI 세션의 답 (2026-11-19)

**«묶음 1 계획 — 권고대로»** — 물음 일곱 모두 가).
- 결과: Phase 폴더 행은 `…/feature_task/` 폴더 꼴로 둔다 — 묶음 5(Q-491)가 장부가 폴더를 받게 고친다 · 번호를 받은 뒤 장부 `check` 가 «계획 밖» 을 알리면 그때 파일 행을 더한다.
- 결과: 장부 겹침(조정자 `candidates`) — 묶음 4 와 `020_overview.md` · 묶음 5 와 `doc_checker/feature_plan.md` · `doc_checker/feature_task` · 물결은 조정자가 사람의 답을 받아 알린다.
- 조건: «작업 단계 시작» 전에는 사슬 문서 · 코드를 고치지 않는다 · 고친 표면 도구로 자기 문서를 검토하면 그 사실을 보고에 적는다.

## 10. 결과

완료 776차로 여섯 칸을 닫았다(2026-11-19) — 커밋은 진척의 최종 평가 2 행 · 계획대로 되지 않은 것은 [결과 보고](walkthrough.md)<!--r578987337330--> 1 절.
- 판 올림: **안 올림** — 마감 때 다시 판정했다 · 규격(`documents/documentation_system/`)과 문서 검사 규칙을 고치지 않았다(`doc-edition`).
- Q-492 는 조정자 결정 «물음 가)» 로 기록 행까지 넓혔다 · Phase 폴더 행에 더한 파일 행 셋은 남긴다(폴더 행이 품는다).

## 변경이력

- **2026-11-19 (3차)** — 10 절 결과 · 닫음(Claude Opus 5.5).

- **2026-11-19 (2차)** — 9.1 절 — 조정자 AI 세션의 계획 승인(Claude Opus 5.5).

- **2026-11-19** — 최초 작성 — 계획 단계(Claude Opus 5.5).

## 용어 요약표

| 용어 | 쉬운 설명 |
|---|---|
| 최상위 예외 받기 | 프로그램 맨 바깥에서 예상 못 한 오류를 받아, 오류 화면 없이 조용히 끝내는 장치 |
| 표면 검토 | 사슬 문서의 문장을 다른 AI 검토자에게 물어 규칙 위반을 찾는 검사 |
| 직접 회차 | 사람이나 AI 가 검사기를 손으로 부른 회차 — hook 이 부른 회차와 갈린다 |
| 재진입 | 같은 턴 끝 흐름에 hook 이 다시 불린 회차 — 지적만 말한다 |
| 떼어 낸 작업 폴더 | git worktree — 같은 저장소의 다른 가지를 따로 꺼낸 폴더 |
| 층 멈춤 | 사슬 문서를 고친 층에서 멈추고 검토를 받는 자리 |
