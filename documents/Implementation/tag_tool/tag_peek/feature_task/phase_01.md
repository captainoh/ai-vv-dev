---
type: phase
updated: 2026-11-24
status: closed
tag: t755549945338
---

## Phase 01 — tag-peek 을 형제 plugin `obsidian/tag-peek` 으로 들이고 배포 스크립트가 함께 놓는다 `Q-522` (2026-11-24)

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **상위** | [계획서](../feature_plan.md)<!--r386593867271--> · 조율 [Q-522 계획서](../../../../Works/tag_peek_sibling_plugin/work_plan.md)<!--r357139138716--> |
| **대기열** | `Q-522 의 일부` |
| **이행** | 설계 [DD-TT-14]<!--r678006650716--> · [DD-SK-13]<!--r437301324414--> 배포 항목 — 요구 [SR-234]<!--r238752481558--> |
| **변경 대상** | `obsidian/tag-peek/`(새 파일 여섯) · `install/deploy_obsidian_plugin.ps1` · `local.config.example.yaml` · `scripts/check_all.py` · `tests/test_tag_peek_plugin.py` · `documents/Guide/install.md` · `documents/Guide/invocation_map.md` · `documents/SDD/050_SDD_tag_tool.md` · `documents/SDD/050_SDD_tag_tool/160_tag_peek.md`(`source:`) |
| **상태** | 닫았다(2026-11-24) — 완료 810차 · 판 그대로(`v8.324`) |
| **작성자** | Claude (Opus 5.5) · 작업자 AI 세션 `aas-worker-20261124` |

### 조정 기록

조정 기록과 사람의 결정은 조율의 [계획서](../../../../Works/tag_peek_sibling_plugin/work_plan.md)<!--r357139138716--> «결정» 절과 [진척](../../../../Works/tag_peek_sibling_plugin/work_task.md)<!--r975421211330--> 이 갖는다.

### 1. 무엇을 하나

- docs_vault(`HEAD` `f7e9676`)의 git 추적 파일 여섯을 git 객체에서 그대로 꺼내 `obsidian/tag-peek/` 에 둔다 — 설정 · 캐시 · 백업 · 자가 진단 산출물은 들이지 않는다.
- 배포 스크립트가 plugin 표 둘을 갖는다 — 검토 화면만 짓고, Node 가 없으면 검토 화면만 건너뛰고 Tag Peek 은 놓는다.
- 시험 고리 · `check_all` 의 시험 고르기 · 안내서 둘 · 설계 `source:` 를 맞춘다.
- 실제 보관함에는 놓지 않는다 — 미리보기(`-WhatIf`)까지만 하고 놓기와 화면 확인은 사람이 한다.

### 2. 결과

- 6 파일이 docs_vault `f7e9676` 의 git 객체와 같다 — `git hash-object` 여섯 모두 원본 객체 그대로(2026-11-24).
- 배포 스크립트가 plugin 표 둘을 갖는다 — 구문 분해 오류 0 · 시험용 임시 보관함의 `-WhatIf` 가 두 자리(`aas-chain-review` · `tag-peek`)를 보이고 아무것도 쓰지 않는다 · Node 를 감추면 검토 화면만 건너뛰고 Tag Peek 만 놓을 자리로 남는다.
- 시험 `test_tag_peek_plugin` 이 manifest 꼴 · 캐시 경로 · 배포 표 · `main.js` 구문 · 해석기(`tests/` 를 뺀 저장소 문서 사본 — 설계 보완 승인)를 본다.
- 실제 보관함에는 놓지 않았다 — 놓기와 화면 확인(가리키기 · 누르기 · 닻 없음)은 사람이 한다.
- 원본 그대로 들인 `tools/logic_check.js` 의 시험 표본 문자열 9 곳이 옛 절 번호를 써 `검사 R3` 이 운다 — 같은 객체를 지키려고 고치지 않았다(받는 길은 들이기 때 조정자가 정한다).

### 변경이력

- **2026-11-24 (2차)** — 결과를 채우고 닫았다 · 완료 810차(Claude Opus 5.5).

- **2026-11-24** — 열었다(Claude Opus 5.5).
