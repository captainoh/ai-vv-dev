---
type: phase
updated: 2026-11-14
status: draft
---

## Phase 255 — skill 이 스케줄 · 계획 밖 멈춤 · 부딪힘 등급을 잇는다 (2026-11-14)

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **상위** | [계획서](../feature_plan.md)<!--r682138365086--> · 앞 Phase [254](phase_254.md)<!--r617859748803--> · 경위: 조율형 — [`W21` 계획서](../../../../Works/parallel_scheduling_w21/work_plan.md)<!--r763404352244--> 7 절 층 C |
| **대기열** | 없다 — 사람의 지시로 연 묶음 `W21` |
| **이행** | skill 설계 [DD-SK-05]<!--r682768128807--> · [DD-SK-03]<!--r486446433449--> 의 새 규범 — 요구 [SR-212]<!--r254033739609--> · [SR-214]<!--r217327201802--> |
| **변경 대상** | `skills/doc-coordinate/SKILL.md` · `skills/doc-coordinate/references/handover.md` · `skills/doc-work/SKILL.md` · `skills/doc-work/references/worker_side.md` · `documents/Guide/system_internals.md` |
| **상태** | 작업 단계 — 들이기를 기다린다 |
| **작성자** | Claude (Opus 5.5) · 작업자 AI 세션 `aas-worker-20261113-6` |

### 조정 기록

조정 기록은 [진척](../../../../Works/parallel_scheduling_w21/work_task.md)<!--r291025709976--> 이 갖는다.

### 1. 무엇을 했나

- **`doc-coordinate`** — 장부 단락에 명령 넷(`schedule` · `limit` · `close-branch` · `check`)과 차례를 더했다.
  차례는 `claim` → `schedule`(사람에게 보인다) → 상한이 없으면 `limit` 추천을 사람에게 묻고 `limit --set` → `open-branch --plan` → `reserve` 다.
  작업 중 `check` 로 계획 밖 파일을 보고, 한 묶음이 들어가면 남은 묶음에 «`main` 합치기 → 회귀» 를 알리고, 들인 가지는 `close-branch` 로 내린다.
  부딪힘 등급은 설계가 갖는다고 가리키고, `L2` 는 조정자 검토 · `L3` 은 사람 승인이라는 몫만 적었다.
  «규범 여섯» 은 수 없이 «규범들» 로 고쳤다 — 규범이 늘 때마다 낡는다.
- **`doc-coordinate` 교대 점검(`handover.md`)** — 장부 확인에 물결 · 상한, 점검표에 «들어간 가지는 `close-branch` · 상한이 없으면 묻는다».
- **`doc-work`** — 계획서 머리글 안내에 «작업 단계를 함께 열 묶음의 계획서» 를 더했다.
  «변경 대상» 은 경로로 빠짐없이 · 공유 파일은 따로 한 행 · 머리글 행 넷(«제공 · 필요» · «사슬 항목» · «판 올림 예측» · «검사 무게») · 계획 점검 물음 둘(안내서 · 바꿔 끼우는 시험).
  20단계 설명에 «계획 밖 warning».
- **`doc-work` 작업자 쪽(`worker_side.md`)** — «병렬 가지에서 일한다» 행에 작업 중과 들이기 때의 걸음을 더했다.
  작업 중: 계획 밖이면 먼저 멈춤 · 앞 묶음이 들어가면 `main` 합치기와 회귀.
  들이기 때: `land` 는 커밋 직전 한 번 · 부딪힘은 등급대로 · `L3` 은 승인 전에 멈춤 · `L4` 는 작업 단계로 · «부딪힘 풀이» 표.
- **안내서 `system_internals`** — 검사 묶음 표 20 단계에 «계획 밖 파일 warning».
- **`doc-verify` 는 고치지 않았다** — 단계 스크립트 목록에 `number_ledger.py` 가 이미 있고, 20 단계의 뜻은 안내서가 갖는다.

**정본은 한 곳** — 부딪힘 등급표는 설계 `DD-SK-05`, 장부 명령의 규범은 감시 설계 `DD-RM-79` ~ `82` 가 갖는다. skill 은 걸음과 가리키기만 한다.

## 변경이력

- **2026-11-14** — 열었다 · skill 넷과 안내서 하나(`W21` 층 C · 번호는 장부 발급).
