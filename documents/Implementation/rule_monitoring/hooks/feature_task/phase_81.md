---
type: phase
updated: 2026-08-15
status: closed
---

## Phase 81 — `H5` 가 로그를 남긴다 ✅ (2026-08-15)

| 항목 | 내용 |
|------|------|
| **상위** | 요구 `SR-39[SR-39]<!--r152053730242-->`(답변 가독성) |
| **경위** | 조율형 [`answer_log_and_req_tests`](../../../../Works/answer_log_and_req_tests/work_plan.md) Phase B |

- [x] 🟢 `hooks.json` 의 `Stop` 에 `--log` 를 더했다 — **기본으로 켜진다**
- [x] 🟢 자리는 **작업공간**(git 밖) — `${CLAUDE_PROJECT_DIR}/../.answer_metrics.jsonl`
- [x] 🟢 `_note` 에 근거 다섯 줄 — 자리·경로 계산·가정·회전
- [x] 🟢 `--strict` 는 **여전히 안 준다** — 도입 사다리 1단 그대로다

### 경로를 «검사기» 가 아니라 `hooks.json` 이 계산한다

`find_workspace()` 는 이미 두 곳에 **중복 구현**돼 있다
(`check_all.py` · `hooks/session_handoff_notice.py`). 검사기가 스스로 찾게 하면 **셋째 사본**이 된다.

`hooks.json` 이 `${CLAUDE_PROJECT_DIR}/..` 를 넘기면 검사기는 작업공간을 **몰라도 된다**
(`작업 원칙 WP-3.7[WP-3.7]<!--r599264244146-->` 재사용 · 절대경로 금지도 함께 지킨다).

**대가는 가정 하나다** — *"프로젝트의 부모가 작업공간"*.
틀려도 그 자리에 파일이 생길 뿐이고 검사는 그대로 돈다. **무해한 가정**이라 택했다.

### 저장소 «안» 에 두지 않은 것이 이 Phase 의 판단이다

`SDD` §3.2 는 `H5` 출력이 **일부러 모델에 닿지 않는다**고 정한다.
로그를 저장소 안에 두면 AI 가 언제든 읽을 수 있어 그 boundary 가 헐거워진다 —
커밋 소음도 함께 생긴다.

**기계가 강제하지는 못한다**(`요구 SR-28[SR-28]<!--r760533883870-->`) — *"AI 는 읽지 않는다"* 는 규칙으로만 선다.
그 한계를 `SDD` §3.2 에 **함께 적었다**. 안 적으면 다음 사람이 안전하다고 착각한다.

**조율 있음** — 회전과 시험은 `answer_checker` [Phase 80](../../answer_checker/feature_task/phase_80.md) 이 맡았다.
