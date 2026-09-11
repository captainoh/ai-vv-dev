---
type: phase
updated: 2026-08-09
status: closed
tag: t518981242911
---

## Phase 10 — 변경 계약을 공통화 ✅ (2026-07-31) · SR-30[SR-30]<!--r880583194675-->

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **진입점** | [`feature_task`](../feature_task.md)<!--r766860068899--> — Phase 색인은 그쪽이 갖는다 |
| **성격** | **박제** — 2026-08-09 의 사실이다 |

> **사용자 지적에서 출발했다** — *"`change-contract` 는 global 하게 쓰여야 한다.
> 모든 프로젝트의 문서가 공통 `documentation_system/README.md` 를 준수하기 때문이다."*

- [x] **엔진을 공유로 승격** — `skills/change-contract/scripts/` → `scripts/`(`git mv`, 이력 보존)
  - 같은 저장소가 두 검사기를 **다른 배포 모델**로 두고 있었다 —
    `check_docs.py` 는 사본 0개인데 `check_change_contract.py` 만 복사본이 돌았다
  - `md_to_video` 사본 삭제. 두 사본의 해시는 아직 같았으나 **복사 모델인 한 시간 문제**였다
- [x] **규칙을 2층으로** — 공통(`documents/change_contract.common.yaml`) + 고유(프로젝트)
  - 엔진 **0.1.0 → 0.2.0**. `load_rules()` 신설, 같은 `id` 는 **고유가 이긴다**(좁은 범위 우선)
  - 고유 파일이 **없어도 돈다** — `triangle_game`·`ai_agent_skills` 는 공통만 쓴다
  - 출력 첫 줄에 **적용된 규칙 파일**을 낸다. 안 걸린 것과 **안 읽힌 것**은 다르다
- [x] **공통 규칙 2건으로 시작** — 상상으로 늘리지 않았다(skill 이 못 박은 원칙)
  - `work-task-updated` — **오늘 실제로 난 사고**에서 나왔다
  - `doc-claims-bug` — `md_to_video` 에만 있던 것을 승격. 작업 원칙 [WP-21]<!--r476959438020--> 에서 나온 규칙인데
    한 저장소 고유 파일에 갇혀 **나머지 저장소에는 같은 감시가 없었다**
- [x] **첫 실행에서 오탐이 났다 — `exclude` 조건 신설**
  - 규칙 파일 자신이 걸렸다. `content` 에 적은 낱말이 그 파일에 그대로 있어서다
  - **자기참조 오탐**이며 `md_to_video` 에도 잠재해 있었다(규칙을 고칠 일이 드물어 안 드러났을 뿐)
  - 엔진에 `when.exclude` 를 더하고 공통 규칙에 `*change_contract*.yaml` 을 넣어 해소
- [x] **검출·완료 판정 양쪽 확인** — 아래 「관찰 기록」
- [x] 문서 반영 — `SKILL.md` 설치 절(복사 → 호출) · 조건 4종 · `md_to_video/CLAUDE.md` 3곳
