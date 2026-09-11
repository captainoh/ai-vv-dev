---
type: analysis
updated: 2026-06-19
status: reviewed
tag: t226905524817
---

> 🔴 **경로 노후 (2026-07-30 · 범위 한정 2026-07-30)**
>
> | 본문의 표기 | 지금 | |
> |---|---|:---:|
> | `repo/memory/common.md` · `memory/*.md` · `memory/*.partial.md` | **`directives/`** 로 개명 | 🟢 |
> | **`~/.claude/projects/<path>/memory/`** (자동메모리 행) | **그대로다.** Claude 하네스 경로이며 **우리 자산이 아니다** | ✅ |
> | Codex `~/.codex/skills\|prompts\|memory` | **그대로다.** Codex 쪽 경로 표기다 | ✅ |
>
> **이 문서는 그 두 «memory» 를 «가르는» 것이 주제다.**
> 배너가 둘을 뭉치면 문서의 요지가 무너진다 — 개명된 것은 **repo 안 자산**뿐이다.
> 본문·제목은 **그때의 사실이므로 고치지 않는다**([체계 §6.3]<!--r667619027834--> (b)).
> **파일명만** `shared_asset_isolation.md` 로 바꿨다 — 파일명은 사실이 아니라 **포인터**다(§5.3 예외).
> 대응: [ADR-0002](../Decisions/0002_memory_asset_rename.md)<!--r783790280724-->

> ⚠️ **파일명이 이 문서의 범위보다 좁다.**
> 이 분석은 **(가) `directives/` 자산**과 **(나) Claude 자동 메모리**(`~/.claude/projects/…/memory/`)를 **둘 다** 다룬다 —
> §2 4중 격리의 *"자동메모리 분리"* 행과 §3 휘발성 context 표가 (나)에 관한 것이다.
> 이름을 `directives_` 로 바꾸면서 **(나)를 다룬다는 사실이 파일명에서 지워졌다.**
> 두 개념의 구분은 [claude_memory_system.md §6](../Reference/claude_memory_system.md)<!--r827585985672--> §6 이 정본이다.

# 메모리 공유·격리 및 휘발성 Context 분석

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **진입점** | [문서 지도](../README.md)<!--r230848911510--> — 어느 문서가 어디 있나 |
| **성격** | **박제** — 2026-06-19 의 사실이다. 고치지 않는다(작업 원칙 [WP-21]<!--r476959438020-->) |

- **작성일**: 2026-06-19
- **작성자**: Claude Code (Opus 4.8)
- **대상**: `ai_agent_skills` repo (`memory/*.md`, `manifest.yaml`, `.gitignore`, install 배포)
- **질문**: 여러 팀원이 ai_agent_skills를 공유 사용할 때 ① CLI 메모리가 서로 공유되어 오염되는가, ② 세션의 휘발성 context가 메모리 등에 남아 팀원과 공유되는가.

---

## 0. 결론
- **개인 메모리 ↔ 개인 메모리 교차오염은 메커니즘상 차단**된다(merge-block 격리 + 단방향 배포 + 개인 자산 gitignore + 자동메모리 per-user).
- **공유 블록은 설계상 모두가 공유**(의도) — 오염은 거기에 "비보편(개인·장치·비밀·세션) 내용을 커밋"할 때만 발생. 메커니즘 결함이 아니라 **commit 위생** 문제.
- **휘발성 context는 공유 위치로 자동 누출되지 않는다**(이력·DB·자동메모리는 per-user/gitignore). 누출은 *의도적 commit* 3경로뿐이며 git diff로 포착 가능.

## 1. 메모리 모델 (실측)
```
repo/memory/common.md (+ {claude,gemini,codex}.partial.md)
   └─ install.ps1: merge-block 주입(단방향) ─▶ 각 CLI 전역 메모리
        ~/.claude/CLAUDE.md · ~/.gemini/GEMINI.md · ~/.codex/AGENTS.md
   마커: # >>> ai_agent_skills >>>  …공유 블록…  # <<< ai_agent_skills <<<
```
- `memory/*.md`는 git 추적(저장소로 팀 공유). 현재 내용은 "모든 CLI 공통 작업 원칙" 등 **보편 규칙**(개인정보 없음).
- 공유 경로 = `git pull → install`. 공유되는 것은 *마커 사이 블록*뿐.

## 2. 정적 격리 (4중)
| 장치 | 효과 |
|------|------|
| merge-block(마커) | 마커 **밖** 팀원 개인 전역 메모리는 보존·비공유. 마커 안만 공유 |
| 단방향 배포 | install은 repo→global만. **global→repo 역류 없음** → 내 전역 메모리가 저절로 repo·타인에게 새지 않음 |
| 개인 자산 gitignore | `local.config.yaml`(장치별)·`*.sqlite`·`history.jsonl`(이력/DB)·`auth.json`·`*.key`·`.env*`(비밀) 제외 |
| 자동메모리 분리 | Claude 자동메모리(`~/.claude/projects/<path>/memory/`)는 per-user·repo 밖 |

## 3. 휘발성 Context 잔존·공유
세션의 대화·중간 작업물이 어디 남고 공유되나:

| 저장처 | 휘발성 잔존? | 팀원 공유? | 근거 |
|--------|:---:|:---:|------|
| 대화 이력/세션 DB(`history.jsonl`·`*.sqlite`) | 남음(전체 대화) | **안 됨** | `.gitignore` 제외(per-user) |
| Claude 자동메모리(`~/.claude/projects/<path>/memory/`) | 남음(세션 학습 사실) | **안 됨** | 프로필·repo 밖(동일 머신/계정 공유 시만 섞임) |
| CLI 전역 메모리(CLAUDE/GEMINI/AGENTS.md) | 자동 기록 **안 됨** | 블록만(의도) | 세션이 자동 append 안 함, 파일 자체 미커밋 |
| local.config·secrets | — | **안 됨** | gitignore |

→ 휘발성 context는 기본적으로 **공유 위치에 자동 누출 없음**.

## 4. 실제 누출 경로 (전부 "의도적 commit" 필요)
1. **공유 블록에 커밋**: 세션/개인/장치 내용을 `memory/*.md`에 써서 커밋 → pull+install로 전원 전파.
2. **⚠️ Codex junction = 라이브 SoT**: Codex의 `~/.codex/skills|prompts|memory` 경유 파일을 "로컬인 줄 알고" 고치면 **repo 원본 직접 수정**. 커밋되면 세션 산물이 SoT로 새어 공유(가장 미묘 — 체감상 로컬 편집=SoT 편집).
3. **생성 산출물 커밋**: 위키 노트·`_provenance.json`·documents 등. 의도된 공유물이나 세션 특이 가정이 박히면 함께 전파.

## 5. 위험·풋건 요약
| # | 시나리오 | 결과 | 성격 |
|---|----------|------|------|
| 1 | `common.md`/partial에 개인·장치·비밀·세션 내용 커밋 | 전원 전파 | 규율(최대 위험) |
| 2 | 마커 **안**을 로컬 직접 편집 | 다음 install이 repo값으로 덮어써 유실(타인 오염 아님) | 풋건 |
| 3 | 둘이 동시에 `memory/*.md` 편집 | git 머지 충돌(은폐 아님) | 코디네이션 |
| 4 | `.gitignore` 우회·`git add -f`로 local.config/비밀 유입 | 장치·토큰 전파 | 사고 |
| 5 | Codex junction 파일 무심코 편집 후 커밋 | SoT 오염·전파 | 멀티-CLI 특유 |

## 6. 권장 가드 (대부분 이미 충족)
- **개인화는 마커 밖**(개인 전역 메모리, per-user) — install이 보존.
- **원본은 repo에서만 편집 후 sync**(글로벌 작업원칙과 일치). 마커·내부·junction 경유 파일 직접편집 금지.
- **`common.md`엔 보편 규칙만**, 장치별 값은 `local.config.yaml`(gitignored).
- **커밋 전 `git diff memory/`(및 junction 경유 변경) 리뷰** — 개인/장치/비밀/세션 혼입 차단.
- (선택) pre-commit 훅으로 `memory/`에 비밀패턴·`local.config` 유입 거부(현 `.gitignore`가 1차 방어).
- 멀티마스터 방지: 같은 파일 동시 편집 자제.

## 7. 요약
개인 메모리·휘발성 context의 **교차오염은 차단**(격리 4중 + 휘발성 비공유). 공유 블록은 의도된 공유이며, 오염은 "비보편 내용을 거기/Codex junction/산출물로 커밋"하는 의도적 3경로뿐 — 방지책은 **commit 위생(diff 리뷰)** 이다.

## 변경이력

- **2026-09-11** — 변경이력 구역을 뒤늦게 열었다(소급 · `v8.210`).
