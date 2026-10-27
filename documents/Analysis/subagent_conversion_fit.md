---
type: analysis
updated: 2026-10-04
status: reviewed
tag: t504954306016
---

# skill·검사기·외부 검토기를 subagent 로 바꿀 것인가 — 조사 (2026-10-04 스냅샷)

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **물음** | 문서 규격 절차를 받치는 skill·검사기·외부 검토기 중 Claude custom subagent 로 바꾸는 것이 더 맞는 것이 있나 |
| **성격** | **박제** — 2026-10-04 의 사실이다. 이후 갱신하지 않는다(작업 원칙 [WP-21]<!--r476959438020-->) |
| **결론** | 통째로 «바꿀» 것은 없다. skill 을 그대로 두고 읽기 전용 agent 를 «덧붙일» 후보가 둘 있고, **둘 다 조건부**다 |
| **판정** | 조사까지만 — 장치를 만들지 않았다. 다시 열 조건은 §7 |
| **작성** | 2026-10-04 · Claude Code (Opus 5.5) |

---

## 1. 조사 질문

이 저장소는 문서 규격 절차를 세 가지로 받친다.

| 무엇 | 예 |
|---|---|
| skill — 절차 지식 | `doc-work`·`doc-trace`·`doc-verify`·`doc-syrs` 등 18종 |
| 검사기 — 결정론 장치 | `check_all.py` 와 그 단계들 · hook H1~H10 |
| 외부 검토기 | `check_surface.py` 가 agy(Gemini)를 부른다 |

Claude Code 의 custom subagent 는 따로 뜬 문맥에서 일하고 결과만 돌려준다.
**물음은 둘이다.**

1. 셋 중 subagent 로 «바꾸는» 것이 더 맞는 것이 있나.
2. 바꾸지 않는다면, subagent 를 «덧붙여» 값을 하는 자리가 있나.

**선례가 있다** — `doc-auditor` subagent 는 2026-07-31 에 취소됐다.
맡을 위반(뜻을 읽어야 아는 것)이 실측 0건이었다([ADR-0007](../Decisions/0007_rule_monitoring_kickoff.md)<!--r878035809022--> · [SR-28]<!--r760533883870-->).
이 조사는 그 판단을 뒤집으려는 것이 아니다.
**다른 축** — 문맥 절약과 도구 제한 — 에서 값이 있는지를 본다.

## 2. 방법

| 무엇 | 어떻게 |
|---|---|
| subagent 의 기능 | Claude Code 공식 문서 셋(sub-agents · skills · hooks-guide)을 조사 agent 를 거쳐 읽었다 |
| 저장소의 제약 | `manifest.yaml` · `adapters/agent_md_to_codex_toml/handler.ps1` · `hooks/hooks.json` · hook 스크립트 |
| 선행 판단 | [ADR-0007](../Decisions/0007_rule_monitoring_kickoff.md)<!--r878035809022--> · [ADR-0021](../Decisions/0021_surface_check_by_external_model.md)<!--r825763168345--> · [doc_trace_invocation](doc_trace_invocation.md)<!--r227428042261--> · [codex_subagent_visibility](../Works/codex_subagent_visibility/work_task.md)<!--r355465088519--> |
| skill 의 성질 | 18종 `SKILL.md` 의 description 과 절 구성 |
| 검사 출력 크기 | `python scripts/check_all.py --root .` 를 깨끗한 트리에서 한 번 돌렸다 |

## 3. 결과

### 3.1 subagent 가 주는 것 · 못 주는 것

| 주는 것 | 이 저장소에서의 뜻 |
|---|---|
| 문맥 격리 | 많이 읽고 짧게 돌려주는 일에서만 이득이다. 부모 대화와 출력 스타일은 넘어가지 않는다 |
| `tools` 제한 | 「읽기만」을 지시가 아니라 구조로 강제한다. plugin agent 에서도 유효하다 |
| `skills:` 미리 주입 | `SKILL.md` 본문 전체를 시작할 때 넣는다 — 규칙 사본을 만들지 않는다 |
| `omitClaudeMd` | CLAUDE.md 를 읽지 않게 한다 — 작업공간 규약이 검토자에게 번지는 길을 끊는다 |

| 못 주는 것 | 근거 |
|---|---|
| 결정론 | 주 모델이 불러야 돈다. command hook 은 subagent 를 부르지 못한다 |
| 사용자에게 묻기 | 공식 문서에 근거가 없다 — 못 묻는 것으로 본다(추정) |
| 다른 CLI | Antigravity 는 agent 개념이 없다. Codex 변환기는 `skills:` 를 버린다(§3.2) |
| 강제력 상승 | ADR-0007 §3.1 — subagent 는 3순위 «계약» 이지 가드가 아니다 |

공식 문서에는 `type: "agent"` hook 도 있다 — 실험 단계이고 기본 제한 60초이며,
Stop 에서 쓰면 `reason` 을 주 모델에게 되먹인다.

### 3.2 이 저장소에 걸린 제약

- **Codex 변환기는 넷만 옮긴다** — `name`·`description`·`tools`(주석)·본문(`handler.ps1` L30~32).
  - 결과: `skills:` 로 규칙을 받는 agent 는 Codex 에서 규칙 없이 뜬다.
  - Codex 쪽 로딩 자체는 확인됐다 — 2026-06-14 에 `pilot-reviewer` 가 그 지침으로 실제로 떴다.
- **Antigravity 에는 agent 가 없다**(`manifest.yaml` 주석).
  - 결과: skill 을 agent 로 «옮기면» 그 CLI 에서 절차가 사라진다.
- **plugin agent 는 셋을 무시한다** — `hooks`·`mcpServers`·`permissionMode`(공식 문서). `tools`·`skills`·`model` 은 받는다.
- **subagent 는 CLAUDE.md 를 물려받는다** — 작업공간 규약(작업 원칙 [WP-3.3]<!--r842229349227-->·[WP-3.6]<!--r465709526470-->)이 함께 온다.
  - ADR-0021 §2.4 가 외부 검토자에서 본 «계획서부터 쓰려 한다» 가 같은 길로 날 수 있다(추정).
  - `omitClaudeMd: true` 가 그 길을 끊는다.
- **hook H7 은 skill 호출을 문자열로 센다** — `Skill` 도구의 `ai-agent-skills:doc-place`(현 `ai-vv-dev:doc-place`)(`session_close_notice.py` L58).
  - 결과: `doc-place` 를 agent 로 옮기면 H7 이 «안 불렀다» 로 오판한다.

### 3.3 실측 둘

| 잰 것 | 값 |
|---|---|
| `check_all` 전체 — 깨끗한 트리 | 40초 · 출력 210줄 · 15KB |
| hook H3 발화 대비 `doc-trace` 호출 — 2026-08-12~09-11 | 126 대 2 (1.6%) |

뒤 값은 이 조사가 잰 것이 아니다 — [doc_trace_invocation](doc_trace_invocation.md)<!--r227428042261--> 이 쟀다.
그쪽 진단은 **«무시가 아니라 문턱이 넓다»** 였다.
H3 은 코드 변경 전반에 울고, `doc-trace` 의 고유 갈래(grep)는 개명·삭제에 값을 한다 — 그런 커밋은 5.7% 다.

## 4. 대상별 판정

### 4.1 검사기·생성기·hook — 전부 유지

| 대상 | 판정 | 근거 |
|---|---|---|
| `check_docs`·`check_change_contract`·`check_doc_staleness`·`gen_*`·`check_all` | 유지 | 결정론 가드(2순위)를 확률적 계약(3순위)으로 내리는 일이다 |
| hook H1~H10 | 유지 | 시점을 harness 가 보장한다. subagent 는 시점을 못 정한다(ADR-0007 §3 판단 1) |
| `check_answer.py` — hook H5 | 유지 | 일부러 «모델에 닿지 않게» 했다(SDD §3.2 · rule_monitoring). subagent 는 정반대다 |

### 4.2 외부 검토기(`check_surface` + agy) — 유지

- **교차 모델이 목적이다.** ADR-0021 §2.3 은 애매함을 «두 모델의 불일치» 로 잡는다.
  - 확신도: 같은 Claude 끼리는 그 신호가 약해진다는 것은 추정이다.
- **hook H10 이 command 로 «반드시» 부른다.** subagent 로 바꾸면 주 모델의 선택에 달린다.
- **몫(quota)이 다른 계정이다** — 주 세션의 몫을 쓰지 않는다.
- `type: "agent"` hook 은 대체 후보로 값이 낮다.
  - 근거: Claude 전용이고 같은 모델이다. ADR-0021 §2.2 실측에서 Sonnet 은 한 판에 90초였다 — 기본 제한 60초를 넘는다.

### 4.3 skill — 바꾸지 않는다. 둘에 agent 를 덧붙일 수 있다

| skill | 판정 | 핵심 근거 |
|---|---|---|
| `doc-trace` | 덧붙일 후보 · 조건부 | 많이 읽고 짧게 답한다 · 본성이 읽기 전용이다 |
| `doc-verify` | 덧붙일 후보 · 조건부 | 판독과 수정을 가르는 것은 맞다 · 평소 출력이 작다 |
| `doc-edition` — 따르는 쪽 | 보류 | 되풀이 루프는 맞으나 AI 커밋 위임이 넓어진다 |
| `wiki-consult` | 낮음 | 동결된 2차 참조다 · 내장 Explore agent 로 충분하다 |
| `doc-ocd`·`doc-syrs`·`doc-sdd`·`doc-impl` | 유지 | 규칙이 «쓰는 쪽» 문맥에 있어야 작동한다 |
| `doc-work`·`doc-place` | 유지 | 판정 결과로 주 세션이 곧바로 파일을 만든다 |
| `doc-seed`·`doc-migrate`·`doc-adopt` | 유지 | 유형을 사람에게 묻는다 |
| `change-contract`·`subtree-absorb` | 유지 | 설치·git 조작에 사람의 결정이 낀다 |

**`doc-trace` — 덧붙일 후보 · 조건부**

- 근거: 세 갈래로 후보를 모은 뒤 후보마다 열어 세 가지를 묻는다 — 박제인가 · 근거인가 언급인가 · 틀리게 하나.
  읽는 양은 크고 돌려줄 것은 «고칠 문서 표» 하나다.
- 근거: 이 skill 의 선이 「무엇을 고칠지는 사람이 판정」이다 — 읽기 전용 agent 와 맞는다.
- 반대 근거: 안 불리는 까닭이 «문턱이 넓다» 로 진단됐다(§3.3).
  agent 는 한 번 부르는 비용을 줄일 뿐 문턱을 좁히지 못한다.
  그리고 [doc_trace_invocation](doc_trace_invocation.md)<!--r227428042261--> 은 실현된 손해가 0 이라 「그대로 둔다」로 판정했다.
- 조건: 주 세션이 «내가 고친 파일 목록» 을 넘겨야 한다.
  agent 가 보는 `git diff` 에는 다른 세션의 변경이 섞인다(작업 원칙 [WP-32]<!--r681156734430-->).

**`doc-verify` — 덧붙일 후보 · 조건부**

- 근거: 이 skill 은 「오탐을 믿고 잘못 고치는 것이 가장 큰 위험」이라 적는다.
  판독과 수정을 다른 주체로 가르는 것을 `tools` 가 강제한다 — ADR-0007 §3 판단 5(subagent 에 Write·Edit 를 주지 않는다)와 같은 선이다.
- 반대 근거: 깨끗한 트리의 `check_all` 출력은 210줄이다(§3.3).
  기준선 대조가 이미 출력을 줄여 놓아 격리 이득이 작다.
- 조건: 경고가 쏟아지는 때에만 값을 한다 — 마이그레이션 직후 · 저장소 흡수 직후.

**`doc-edition` — 보류**

- 근거: 따르는 쪽은 「한 판 → 검사 → 커밋」 되풀이라 주 문맥을 많이 쓴다.
- 반대 근거: AI 커밋 위임은 작업 원칙 [WP-3.11]<!--r251911173712--> 의 예외이고 «넓히지 않는다» 고 적혀 있다.
  막혔을 때 사용자에게 묻지도 못한다.

**쓰는 쪽 skill(`doc-ocd`·`doc-syrs`·`doc-sdd`·`doc-impl`) — 유지**

- 근거: 사슬 문서는 사용자 검토 뒤 커밋한다 — 쓰는 주체가 대화 안에 있어야 한다.
- 그 skill 들의 「자기검사」를 독립 검토자에게 돌리는 안은 곧 `doc-auditor` 의 부활이다.
  되살리려면 새 실측이 먼저다([SR-28]<!--r760533883870-->). 문장 표면 갈래는 이미 외부 검토기가 맡는다.

## 5. 해석 — 왜 «바꾸기» 가 아니라 «덧붙이기» 인가

**강제력 3단(파생 · 가드 · 계약)에서 skill 과 subagent 는 둘 다 «계약» 이다**(ADR-0007 §3.1).
그래서 바꿔도 지켜질 확률은 오르지 않는다.
남는 이득은 문맥 절약과 도구 제한 둘이고, 그 둘이 값을 하는 곳은 «많이 읽고 짧게 답하고 고치지 않는» 일뿐이다.

**skill 은 세 CLI 가 함께 쓰는 정본이다.**
agent 는 Claude 와 변환된 Codex 에만 있으므로 skill 을 지우면 Antigravity 에서 절차가 사라진다.
그래서 agent 는 `skills:` 로 그 정본을 주입받는 «껍데기» 여야 한다 — 그래야 사본이 생기지 않는다.

**`doc-trace` 의 낮은 호출률은 agent 화의 근거가 되지 못했다.**
조사를 시작할 때는 «주 문맥 비용 때문에 안 부른다» 를 가설로 두었다.
그러나 이미 잰 진단이 «문턱이 넓다» 였고, 그쪽이 개명 커밋 비율로 뒷받침된다.

## 6. 한계

- 공식 문서는 조사 agent 를 거쳐 읽었다.
  subagent 가 사용자에게 묻지 못한다는 것은 문서에 명시가 없어 추정이다.
- `skills:` 에 plugin skill 이름을 어떻게 적는지(접두어 `ai-agent-skills:`(현 `ai-vv-dev:`) 가 필요한가)는 띄워 보지 않았다.
- ADR-0021 §3 은 «skill 을 부르게 하면 그 기준으로 판정하지 않는다»(3점 중 1점)를 Gemini 에서 쟀다.
  `skills:` 미리 주입은 부르기가 아니라 시스템 프롬프트 주입이라 결과가 다를 수 있으나 재지 않았다.
- `check_all` 출력은 깨끗한 트리 한 번이다. 경고가 쏟아진 상태의 크기는 재지 않았다.

## 7. 다시 열 조건 (사건 트리거)

| 후보 | 이때 연다 |
|---|---|
| `doc-trace` agent | [doc_trace_invocation](doc_trace_invocation.md)<!--r227428042261--> 의 「다시 열 조건」이 설 때 — 개명 뒤 낡은 서술이 실제로 발견되거나, 개명·삭제 커밋 비율이 크게 오를 때 |
| `doc-verify` 판독 agent | 경고가 한 번에 쏟아질 작업(마이그레이션 · 저장소 흡수)을 앞두었을 때 |
| 외부 검토기의 Claude 쪽 상대 | [ADR-0021 §4]<!--r749934767056--> 의 「모델」 조건이 설 때 — `omitClaudeMd` 와 읽기 전용 `tools` 가 프롬프트 가드를 대신하는지 함께 본다 |

**열면 먼저 잰다** — 같은 입력에 «skill 인라인» 과 «agent» 를 맞대는 통제 비교다.
표면 검토는 [IT-31]<!--r977556431403--> 채점표가 그 틀을 이미 갖는다.

### 덧붙인다면 — 모양 (안)

```yaml
# agents/doc-trace-scout.md (안)
name: doc-trace-scout
description: 고친 코드에서 볼 문서 후보를 모아 근거·언급·박제로 가른다. 고치지 않는다.
tools: Read, Grep, Glob, Bash
skills: [doc-trace]      # 정본은 SKILL.md — 본문 전체가 주입된다
model: sonnet
omitClaudeMd: true
```

- **Bash 는 쓰기를 구조로 막지 못한다** — 후보 수집에 스크립트 실행이 필요해 뺄 수 없다. 프롬프트 지시를 함께 둔다.
- **Codex 배포는 둘 중 하나다.**
  - 변환기가 skill 본문을 `developer_instructions` 에 펼치게 고친다 — `gen_surface_prompt.py` 와 같은 방식이다.
  - 그 agent 를 Codex 배포에서 뺀다.
- **`memory:` 는 쓰지 않는다** — 판독 요령이 저장소 밖 숨은 자리에 쌓여 `SKILL.md` 정본과 갈라진다.

## 변경이력

- **2026-10-04** — 최초 작성(조사만 · 585차). 작성: Claude Code (Opus 5.5).

## 용어 요약표

| 용어 | 쉬운 설명 |
|------|-----------|
| subagent | 주 세션이 따로 띄워 일을 맡기고 결과만 돌려받는 보조 에이전트 |
| `skills:` 미리 주입 | agent 가 뜰 때 적어 둔 skill 의 본문 전체를 넣어 주는 정의 필드. Skill 도구로 «부르는» 것과 다르다 |
| `omitClaudeMd` | agent 가 CLAUDE.md 지침을 읽지 않게 하는 정의 필드 |
| 문맥 격리 | agent 가 읽은 내용이 주 세션의 문맥(토큰)을 차지하지 않는 것 |
| 교차 모델 | 다른 계열의 모델로 같은 판정을 다시 해 맹점을 줄이는 것 |
| 강제력 3단 | 파생(어긋날 수 없다) · 가드(안 하면 실패한다) · 계약(읽고 판단한다) |
| `doc-auditor` | 뜻을 읽어야 아는 위반을 감사하려던 subagent 안. 2026-07-31 에 취소됐다 |
| 문턱 | 환기가 울기 시작하는 조건 |
