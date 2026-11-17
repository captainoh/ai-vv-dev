---
type: phase
updated: 2026-11-17
status: closed
tag: t930285660257
---

## Phase 295 — 고쳐 나가는 문서가 나눌 만큼 커지면 알린다 · `검사 D69` (2026-11-17)

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **상위** | [계획서](../feature_plan.md)<!--r923254708673--> · 앞 Phase [294](phase_294.md)<!--r732513074288--> · 경위: 조율형 — [`Q-329` 계획서](../../../../Works/doc_size_alarm_q329/work_plan.md)<!--r869047036740--> |
| **대기열** | `Q-329` |
| **이행** | 감시 설계 [DD-RM-86]<!--r252669589737-->(`검사 D69` — 고쳐 나가는 문서의 바이트가 문턱을 넘으면 운다 · 빼는 것 넷 · 래칫) · 설정 열쇠 [설정파일]<!--r284756006030--> 의 `doc_read_bytes` |
| **변경 대상** | `scripts/check_docs.py`(`check_doc_size` · `_in_closed_bundle` · `MAX_DOC_READ_BYTES` · `Thresholds.doc_read_bytes` · 코드 등재 넷 — 보편 목록 · `CODE_ORDER` · `CODE_DESC` · 코드가 선 판) · 새 시험 `tests/test_check_d69_doc_size.py` · skill `doc-verify` 의 [doc-verify §3]<!--r210846598718--> 코드 표 · skill `doc-split` 의 «언제 부르나» · `Guide/system_internals.md` 코드 표 · `Guide/invocation_map.md` «커진 문서를 나눈다» 행 · 경고 기준선 |
| **상태** | 닫았다(2026-11-17) — 완료 754차 · 판 v8.305 |
| **작성자** | Claude (Opus 5.5) · 작업자 AI 세션 `aas-worker-20261117-10` |

### 조정 기록

조정 기록은 [진척](../../../../Works/doc_size_alarm_q329/work_task.md)<!--r101606641870--> 이 갖는다.

### 1. 무엇을 했나

- **`check_doc_size`**(문서 단위 · 경고) — 문서 루트(`documents/`) 안이고 수명주기가 «갱신» 인 문서의 바이트가 `doc_read_bytes` 를 넘으면 `D69` 를 낸다. 알림에 바이트 · 어림 토큰(`D64` 와 같은 비율) · 문턱 · «나눌지는 `doc-split` 으로».
- **빼는 것 넷** — 생성물(생성물 색인 계열 `type` · `generated_by`) · 박제 · 누적(`Doc.lifecycle`) · 닫힌 작업 묶음 안(`_in_closed_bundle` — `Works/<묶음>/work_plan.md` 의 `status` 가 `closed`) · 문서 루트 밖(`SKILL.md` 는 `D64`).
  묶음 계획서는 문턱을 넘은 문서에서만 읽는다 — 작은 문서에는 파일을 더 열지 않는다.
- **문턱** — `MAX_DOC_READ_BYTES = 103000`(래칫 1차 · 목표 51,500) · `.doccheck.json` 의 `doc_read_bytes` 로 바꾼다(열쇠 전수에 저절로 든다 — `Thresholds` 필드).
- **두 진입점** — `run_one`(편집 순간)과 `run`(일괄) 둘 다 부른다 — `D64` 와 같은 자리.
- **등재** — 보편 목록(수명주기로 거른다) · `CODE_ORDER` · `CODE_DESC` · 코드가 선 판(`v8.305` — 판 걸음에서 맞댄다) · [doc-verify §3]<!--r210846598718--> · `doc-split` «언제 부르나» · Guide 두 표.

### 2. 시험

`tests/test_check_d69_doc_size.py` — 요구 [SR-220]<!--r829492292534--> 의 검증 칸을 짝으로 둔다. 고치기 전 15 건 모두 실패했다.

| 시험 | 무엇 |
|---|---|
| 문턱 위 · 아래 | 1,001 바이트에서 뜨고(바이트 · 문턱을 보인다) · 1,000 에서 침묵 |
| 빼는 것 | 생성물 색인 · `generated_by` · 박제(`decision`) · 누적(`changelog`) · 닫힌 묶음 안 — 모두 침묵 |
| 짝 | 열린 묶음 안 · 계획서가 없는 작업 폴더 안 — 뜬다 · 문서 루트 밖 — 침묵 |
| 문턱 | 기본 103,000 · 설정 파일 값으로 판정 · 열쇠 전수에 든다 |
| 두 진입점 | `run_one` 과 `run` 이 같은 답 |
| 등재 | `CODE_DESC` · 보편 목록 |

### 3. 네 저장소에서 우는 수(2026-11-17 · 읽기만)

| 저장소 | `D69` | 문서 |
|---|---:|---|
| `ai_agent_skills` | 5 | `OCD` · 스킬 설계 · 이 Feature 계획서 · 체계 `042` · `050` |
| `triangle_game` | 0 | — |
| `md_to_video` | 1 | `Reference/conti_request_format.md` |
| `cloudflare_proj` | 0 | — |

## 변경이력

- **2026-11-17 (2차)** — 닫았다(완료 754차 · 판 `v8.305` · 경고 기준선 `D69` 5).

- **2026-11-17** — 열었다(코드 층). Claude (Opus 5.5).

## 용어 요약표

| 용어 | 쉬운 설명 |
|---|---|
| 래칫(ratchet) | 문턱을 처음엔 느슨하게 두고 문서가 나아지면 조여 가는 방식 |
| 닫힌 작업 묶음 | `Works/` 아래 계획서가 `closed` 인 폴더 — 다시 고치지 않는다 |
