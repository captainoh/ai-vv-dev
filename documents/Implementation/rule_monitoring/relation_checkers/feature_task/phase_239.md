---
type: phase
updated: 2026-11-26
status: closed
---

## Phase 239 ✅ — 역조회 `--who-uses` 가 경로 조각 단위로 맞춘다 (2026-11-26)

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **상위** | [계획서](../feature_plan.md)<!--r391690730822--> · 앞 Phase [238](phase_238.md)<!--r318783254888--> · 설계 [DD-RM-06]<!--r317732756789--> 동작 — «경로는 조각 단위로 맞춘다» 한 줄(이 Phase 에서 보탬) |
| **요구** | 새 요구 없음 — [SR-34]<!--r548586679669--> 를 받는 설계 항목의 결함 고침 |
| **변경 대상** | `scripts/check_doc_staleness.py` · `tests/test_doc_staleness.py` · `documents/SDD/020_SDD_rule_monitoring/040_relation.md` · `documents/SDD/020_SDD_rule_monitoring/CHANGELOG.md` |
| **상태** | **닫았다**(2026-11-26) — 사람 «who-uses SDD 승인» · 손 확인 없음(시험으로 선다) · [완료 819차](../../../../Project_Task/completed_811_840/entry_2026-11-26_phase239_who_uses_path_segments.md) · 판 `v8.326` 그대로 |
| **작성자** | Claude (Opus 5.5) · 작업자 AI 세션 `aas-worker-20261126-6` |

---

### 조정 기록

- 2026-11-26 조정자 지시 «check_doc_staleness `--who-uses` 오검출 — 계획 단계» · 사람의 원문 «근거로 쓰는 곳 검사 오검출 진행».
- 2026-11-26 사람의 답(조정자 전달): «A 양방향 경로 조각(권고)» · «SDD 한 줄 보탬(권고)» · «판 그대로 · Phase(권고)».
- 2026-11-26 사람의 승인(조정자 전달): «who-uses SDD 승인» — 고침 커밋 `bc9d7303` · 이어 닫기 · 들이기.

### 무엇을 하나 — 코드를 쓰기 전에 적는다(2026-11-26)

- **결함**: `who_uses` 가 `n in s or s in n`(글자 포함)으로 맞췄다.
  `--who-uses documents/SyRS/000_SyRS_ai_agent_skills/011_compliance_watch.md` 가 `source: skills/` 문서 넷을 냈다 — 폴더 이름 안의 `skills/` 글자에 걸렸다.
- **덧붙은 결함**: 물은 경로를 `lstrip("./")` 로 벗겨 `.doccheck.json` 이 `doccheck.json` 이 됐다 — 글자 포함이 가려 왔다.
- **고칠 것**: 같은 경로이거나 한쪽이 다른 쪽 폴더 안일 때만 맞는다(양방향) · 앞의 `./` 만 벗긴다.
- **닿지 않는 것**: 검사 · 기준선 갱신 · `--file` · `--source` · `--all-users` 는 선언 경로를 그대로 해시하고 키로 대조한다 — 거짓 STALE 도 놓친 STALE 도 없다.
- **판을 올리지 않는다** — [판올림판정]<!--r822839541044--> 네 갈래가 «아니오» 다. 역조회는 보고만 하고 종료 코드가 늘 0 이라 따르는 저장소의 판정은 그대로다.

### 무엇을 바꿨나

- `_strip_dot_slash` — 앞의 `./` 만 되풀이해 벗긴다. `norm_source` 도 이것을 쓴다(같은 벗기기를 두 벌 두지 않는다).
- `_path_overlaps` — 경로 조각 맞춤. `who_uses` 가 이것으로 맞춘다.
- 설계 [DD-RM-06]<!--r317732756789--> 동작에 맞춤 단위 한 줄과 왜 · 어기면.

### 시험

- `tests/test_doc_staleness.py` 의 `WhoUsesMatchesPathSegments` 다섯 — 재현 꼴(폴더 이름 안의 근거 글자) · 근거 폴더 안 파일 · 폴더를 물으면 그 안 파일 근거 · 점 경로와 표기 · 꼬리만 같은 경로.
- 바꾸기 전 코드로 돌리면 «안 뜨는가» 둘(재현 꼴 · 꼬리)이 깨지고, «뜨는가» 셋은 양쪽에서 통과한다 — 맞춤을 넓히거나 좁히는 쪽 어느 것도 초록으로 지나가지 않는다.

## 용어 요약표

| 용어 | 쉬운 설명 |
|---|---|
| 역조회 | 이 경로를 `source:` 로 선언한 문서를 거꾸로 찾는 것(`--who-uses`) |
| 경로 조각 맞춤 | `/` 로 나뉜 단위로 견준다 — 같거나, 한쪽이 다른 쪽 폴더 안일 때만 맞는다 |
| 글자 포함 맞춤 | 한 문자열이 다른 문자열 안에 글자로 들어 있으면 맞는다고 보는 것 — 이번 결함 |
