---
type: phase
updated: 2026-10-27
status: closed
tag: t238002749196
---

## Phase 162 — 공개본을 처음 받은 세션이 짚은 hook 셋 (2026-10-27)

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **상위** | [계획서](../feature_plan.md)<!--r281039382772--> · 설계 [H2확장]<!--r624051512088-->(신설 환기) · [SDD_RM §3.7.1]<!--r928192092251-->(마감 환기) |
| **조율** | [public_release 진척](../../../../Works/public_release/work_task.md)<!--r917204758454--> «차례 19» 의 7 — 빈 설정 세션의 V11 · V12 지적 |
| **변경 대상** | `hooks/doc_check_notice.py` · `hooks/session_close_notice.py` · `hooks/harness.py` · 시험 `test_hook_h2_new_doc` · `tests/helpers.py` |
| **상태** | **닫았다**(2026-10-27) — 설계 `SDD_RM §3.7.1` 은 검토 · 승인. 공개본에서 다시 재는 일은 «조율» 의 진척이 갖는다 |

---

### 무엇이 틀렸나 (2026-10-27 · 빈 설정 세션의 실측)

| # | 증상 | 원인 |
|:-:|---|---|
| 6 | 마감 환기가 `documents/Analysis/doc_work_uncheckable_rules.md` 를 가리킨다 | 그 파일은 규격 저장소에만 있다 — 따르는 저장소에서는 그 저장소 안 경로로 읽힌다 |
| 7 | 같은 파일을 두 번째 Write 해도 «새 문서다» 가 다시 뜬다 | `already_touched()` 가 «지금 이 호출이 전사에 1건으로 들어 있다» 고 보고 두 건부터 세었다 |
| 8 | 착수 때 만든 골격 `walkthrough` 에 «[마감]» 이 뜬다 | `is_closing()` 이 파일 이름만 보았다 |

- 7 은 재현했다 — 그 세션의 전사를 «두 번째 Write 직후» 까지 잘라 함수에 넣으면 «이미 건드림» 이다.
  그 턴은 편집 셋을 한 번에(병렬로) 보냈고, hook 이 돌 때 그 Write 줄이 아직 전사에 없었다.
  단일 호출은 실행 중에 이미 기록돼 있었다(이 세션 실측).

### 무엇을 바꿨나

- [x] 6 — 경로 앞에 자리표 `<ai_agent_skills>/` 를 붙였다.
- [x] 7 — `harness.tool_use_id()` 를 더하고, `session_close_notice.edited_calls()` 가 `(호출 번호, 경로)` 를 낸다(`edited_paths()` 는 그 경로만).
  `already_touched()` 는 지금 호출의 번호를 빼고 센다 — 한 건이라도 있으면 «이미 건드림». 번호가 없는 harness 는 종전 규칙이다.
- [x] 8 — `is_closing()` 이 `walkthrough` 의 `status: skeleton` 을 뺀다. 같은 함수를 쓰는 `hook H8` 도 함께 조용해진다(설계 `033` · `040` 에 같은 제외를 적었다).
- [x] 시험 넷 — 병렬 호출 · 지금 호출만 기록됨 · 골격 walkthrough · 경로 자리표. hook 시험 묶음 103건 통과 · 전체 시험 통과(`check_all` 13단계).
- [x] 이 세션에서 실물로 봤다 — 이 저장소가 plugin 원본이라 고친 hook 이 바로 돈다. 새 Phase 파일을 한 번에 여섯 번 고쳤는데 신설 환기가 다시 뜨지 않았다.

### 판

판을 올리지 않는다 — hook 의 소음이 줄 뿐 따르는 저장소에서 검사가 새로 울거나 쓸 꼴이 바뀌지 않는다.

> **이 문서가 쓰는 기호**: 체크 칸 `[x]` 는 **끝남**
