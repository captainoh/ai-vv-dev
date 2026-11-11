---
type: phase
updated: 2026-11-11
status: closed
tag: t771679230538
---

## Phase 16 — 저장소마다 꾸러미를 켜는 세 번째 실행 경로 (2026-11-11)

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **상위** | [계획서](../feature_plan.md)<!--r580529733832--> · 설계 [DD-TM-11]<!--r106299657131--> · 앞 Phase [15](phase_15.md)<!--r336902614866--> |
| **조율** | [Q-370 진척](../../../../Works/repo_session_plugin_scope/work_task.md)<!--r201572661529--> «단계 5» |
| **변경 대상** | `install/enable_repo_plugin.ps1`(신설 · 진입점) · `scripts/repo_plugin.py`(신설 · 로직) · 시험 `tests/test_repo_plugin.py` · 안내 [install §3]<!--r927160511843--> · `Guide/application_scope.md` §1 |
| **상태** | **닫았다**(2026-11-11) — 구현 승인(위임) · `2e12e8b2` · 판 `v8.289` |

---

### 무엇을 바꿨나

- [x] `repo_plugin.py enable · disable` — 대상 저장소 `.claude/settings.local.json` 의 `enabledPlugins` 열쇠 하나만 넣고 지운다 · 표지 없는 폴더 · git 루트 아님 · marketplace 미등록은 쓰지 않고 까닭을 낸다(종료 2) · `--dry-run` 은 쓰지 않는다 · 같은 상태면 바꿀 것 0 · 끄기는 넣은 열쇠를 지우고 남는 것이 없으면 파일을 지운다
- [x] 다른 열쇠의 바이트 — 파일이 Claude Code 가 쓰는 꼴(들여쓰기 2 · 비ASCII 그대로)이 아니면 다시 쓰지 않고 멈춘다. 이 장치의 설정 파일 셋이 그 꼴임을 읽어 확인했다(2026-11-11)
- [x] 도구 명령을 부르지 않는다 — 설계의 «미정» 을 공식 문서로 갈랐다(로컬 경로 marketplace 의 상대 경로 꾸러미는 설치 명령 없이 실린다). 설계 문장을 함께 고쳤다
- [x] `enable_repo_plugin.ps1` — `-Repo` · `-Scope local` · `-DryRun` · `-Disable` 를 받아 위를 부른다
- [x] 시험 `IT-35` 아홉 — 미리보기 · 열쇠 하나 · 다시 돌려도 0 · 끄면 켜기 전 바이트 · 새 파일은 지운다 · `git status` 그대로 · 표지 없음 거절 · marketplace 없음 거절 · 손으로 꾸민 꼴은 안 쓴다
- [x] 안내 — [install §3]<!--r927160511843--> 에 «켤 범위를 고른다»(SR-193) · 적용 범위 문서의 층 표 project 칸

### 재지 않은 것

- 설치 명령 없이 세션에 실리는지 — 공식 문서에 기댄 추정이다. 첫 실제 켜기(`IT-39` · 계획서 단계 7)가 확인한다.

### 판

판 판정은 계획서 단계 6 이 한 번에 한다 — 같은 회차의 검사 묶음 19 단계가 판 거름에 `v8.289` 로 들어갔다.

> **이 문서가 쓰는 기호**: 체크 칸 `[x]` 는 **끝남**
