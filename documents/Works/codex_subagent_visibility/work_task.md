---
type: work_task
updated: 2026-09-23
status: draft
tag: t355465088519
---

# 진척 — Codex 커스텀 에이전트 «목록 미표시»

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **현재 단계** | Phase 1 완료 → Phase 2 대기 — **대기열로 되돌렸다**(2026-09-23) |
| **다음 작업** | 현재 판에서 spawn 되는지 한 번 확인 — **사용자 몫**(Phase 2) |
| **차단 요소** | AI 가 Codex 세션을 띄울 수 없다. 모델을 부르는 명령이라 사용자가 실행한다 |
| **계획서** | [work_plan.md](work_plan.md)<!--r200301425422--> |

---

## Phase 0 — 문서 자리 개설 · 대기열 이어받기 (완료 2026-09-16)

- 3종을 만들고 `Project_Task` 예정 줄을 지운 뒤 진행 중 표에 첫 칸 `(Q-12)` 로 올렸다.
- 닻 `t176280844688` 은 마감 때 완료 항목 파일이 승계한다 — 새로 뽑지 않는다.
- 지우기 전에 **그 번호를 가리키는 곳**을 확인했다 — 따라야 할 지시형 참조는 없었다.

  ```bash
  grep -rnE --include=*.md "예정 12|Q-12" documents skills
  ```

  걸린 것은 서식 예시와 낱말 경계 설명뿐이고, 나머지는 `Q-12` 로 시작하는 **다른 번호**였다.

## Phase 1 — 기계로 재기 (완료 2026-09-16)

측정은 전부 읽기 전용이었고, 명령을 함께 남긴다.

| 무엇 | 명령 | 결과 |
|---|---|---|
| 판 | `codex --version` | `0.154.0`. 관찰 시점은 `0.139.0` 이라 **트리거는 발동했다** |
| 진단기 | `codex doctor --json` | 검사 **24건** 중 에이전트·스킬 «발견» 을 재는 항목은 **0건** — 이 물음에 직접 답하지 못한다 |
| 그 부수 | 같은 결과의 `state.rollout_db_parity` | `rollout DB sources` 가 `cli=17, exec=12, subagent:thread_spawn=1` — **spawn 흔적이 집계된다** |
| 기능 스위치 | `codex features list` | `multi_agent` 는 stable·on · `multi_agent_v2` 는 stable·**off** · `use_agent_identity` 는 개발 중 |
| 공식 문서 | `developers.openai.com/codex/subagents` (2026-09-16 조회 · `learn.chatgpt.com` 으로 영구 이전) | 자리·필수 3필드는 그대로이고, **목록 명령을 적지 않는다.** 부르는 법은 *「이름으로 위임」* 이다 |

### 결정적 증거 — 그날 이미 떴었다

`rollout DB sources` 의 `subagent:thread_spawn=1` 을 따라가 그 세션을 찾았다.

```bash
grep -rl "thread_spawn" ~/.codex/sessions/
#  sessions/2026/06/14/rollout-2026-06-14T19-17-02-019ec5a2-….jsonl
```

| 무엇 | 그 세션이 담은 값 |
|---|---|
| 판 | `cli_version` `0.139.0` — **관찰과 같은 날**(2026-06-14 19:17) |
| 어떻게 떴나 | `thread_source` `subagent` · `depth` 1 · `parent_thread_id` 있음 |
| 무엇으로 떴나 | `agent_role` `pilot-reviewer` · `agent_nickname` `Cicero` |
| 정의가 닿았나 | developer 메시지에 우리 TOML 의 `developer_instructions` 가 **전문 그대로** 들어 있다(`## Review lens` 포함) |

**검증 V1 통과다** — 로더가 그 파일을 읽어 그 지침으로 에이전트를 띄웠다.

### 후보 판정

| 후보 | 판정 | 근거 |
|---|---|---|
| (2) 주석 헤더를 거른다 | **기각** | 헤더 4줄이 붙은 그 파일이 실제로 읽혔다 |
| (3) 판·등록 캐시 | **기각** | 더 낮은 판(`0.139.0`)에서 이미 읽혔다 |
| (1) 목록이 개인 스코프를 안 보여 준다 | **남는다** | 정의는 닿았고 목록에만 없었다. 공식 문서도 목록 명령을 적지 않는다 |

**판정표의 둘째 갈래**(목록 안 됨 · 호출 됨)에 해당한다 — 다만 근거가 `0.139.0` 의 사실이다.

## Phase 2 — 현재 판에서 한 번 확인 (대기 · 사용자)

**기준선을 먼저 잡아 두었다**(2026-09-16 · `0.154.0`) — 집계가 `subagent:thread_spawn=1` 이다.
그래서 이 확인은 **1 이 2 로 늘어나는가**를 보는 것으로 끝난다.

```powershell
# 1) 위임해 띄운다 — 모델을 부르므로 사용자가 실행한다
codex exec "pilot-reviewer 서브에이전트에게 위임해, 이 저장소의 미커밋 변경을 한 문단으로 평해 달라고 해라"

# 2) 집계가 늘었나 (V2)
(codex doctor --json | ConvertFrom-Json).checks.'state.rollout_db_parity'.details.'rollout DB sources'
```

- [ ] 집계가 늘어난다(V2).
- [ ] 목록 표시 여부는 `codex` TUI 에서 `/subagents` 로 함께 본다 — **판정표의 어느 갈래인지**가 그것으로 정해진다.

## Phase 3 — 최소 TOML 실험 (조건부 · 지금은 불필요)

Phase 2 가 「호출도 안 된다」로 나올 때만 돈다. 현재 판정으로는 후보 (2) 가 기각돼 있다.

## Phase 4 — 문서 반영·마감 (대기)

## 변경이력

- **2026-09-23** — `Project_Task` 의 «진행 중» 에서 **«예정»(`Q-12`)으로 되돌렸다**(사용자 결정).
  Phase 2 는 사람이 Codex 세션을 띄워야 하는데 그 시점을 잡지 못해 일주일이 지났다.
  «진행 중» 은 현재 현황이라, 사람을 기다리는 동안은 **트리거를 가진 예정**이 맞다.
  폴더와 3종은 그대로 둔다 — 다시 착수하면 이 진척서를 이어 쓴다.

- **2026-09-16** — 최초 작성. Phase 0·1 을 기록했다.
