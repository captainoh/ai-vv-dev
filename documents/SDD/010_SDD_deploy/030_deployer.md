---
type: sdd
updated: 2026-11-19
status: reviewed
tag: t872807045730
source:
  - install/install.ps1
  - install/sync_all.ps1
  - manifest.yaml
  - adapters/
  - directives/
---

# §3 ~ §12 — 배포기 — 배포의 규칙 · manifest · Workflow · 버전 · 배포 매트릭스

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **진입점** | [배포 설계](../010_SDD_deploy.md)<!--r993724034032--> — 어느 절이 어느 파일인지 |
| **이 파일** | `SDD_deploy §3 ~ §12` |
| **용어** | [용어 요약표](../010_SDD_deploy.md)<!--r993724034032--> — 진입 파일 끝에 있다 |
| **변경이력** | [`CHANGELOG.md`](CHANGELOG.md)<!--r652601066923--> — 이 파일은 갖지 않는다 |

---

## 3. 배포의 규칙 — 무엇을 어떻게 놓나 [배포규칙]<!--t662925089628-->

**이 절은 사용자 결정 2026-11-06 «Q-358 deploy 표 — 권고대로» 로 규범이 됐다** — 행과 근거는 [묶음 1 표](../../Works/spec_repo_sdd_normative/tables_01_deploy.md)<!--r981844309126--> 가 갖는다.
버린 대안과 그때의 근거는 아래 ADR 이 갖는다.

- **하나의 원본** — 자산의 실체는 이 저장소 하나에 둔다 — 실체가 둘 이상이면 어긋나므로 — 어기면 CLI 마다 다른 판이 돈다([ADR-0003](../../Decisions/0003_single_repo_typed_manifest.md)<!--r298886917933--> 결정 1).
- **놓는 방식** — 같은 꼴의 자산은 링크로 놓는다 · 예외는 셋 — 단일 파일은 merge-block · 포맷이 다르면 transform · 링크를 못 따라가는 CLI 는 copy(ADR-0003 결정 2 · [ADR-0004](../../Decisions/0004_external_review_response.md)<!--r230222463273--> 2.7).
- **Claude 플러그인** — Claude 는 저장소 루트를 플러그인 루트로 삼는다 · 그 자산에 전역 링크를 함께 두지 않는다 — 어기면 두 번 실린다(ADR-0003 결정 4 · ADR-0004 2.1).
- **백업** — 링크 자리에 실폴더가 있으면 시각을 붙여 옮긴다 — 재실행이 앞선 백업을 덮지(overwrite) 않게 — 어기면 사용자 내용을 잃는다(ADR-0004 2.3).
- **장치 값** — 장치마다 다른 값은 `local.config.yaml`(git 밖)에 둔다 — `manifest.yaml` 은 장치 중립이어야 커밋할 수 있다(ADR-0004 2.6).

### 3.1 Claude 가 아닌 CLI 의 저장소 길 — 전역 지침 조각에 한 줄 ([SR-206]<!--r840698201847--> · DD-TM-13) [DD-TM-13]<!--t820958177023-->

**Claude 가 아닌 CLI 의 전역 지침 조각은 «세션을 열면 그 저장소 루트의 `CLAUDE.md` 를 먼저 연다» 한 줄을 가져야 한다** — 체계의 저장소 자동 로드 파일([자동로드파일]<!--r680992916665-->)은 Claude 만 저절로 읽고, 다른 CLI 의 세션은 지시를 받아야 그 파일로 간다.
어기면 그 CLI 의 세션은 저장소의 절차와 함정의 자리를 모르고 시작한다.

| 무엇 | 설계 |
|---|---|
| 자리 | `directives/gemini.partial.md` · `directives/codex.partial.md` — `directives` 의 merge-block 배포가 장치의 그 CLI 전역 지침에 놓는다 |
| 두지 않는 자리 | 작업 원칙 템플릿 — Antigravity 가 작업공간 `GEMINI.md` 를 앞 24,000 바이트까지만 싣는데 2026-11-06 에 23,990 바이트였다. 저장소 `AGENTS.md` — git 밖이라 clone 마다 다르고, 추적 중인 `AGENTS.md` 에는 적용기가 쓰지 않는다([DD-TM-06]<!--r216361529123-->) |
| 한 번 | 저장소마다가 아니라 장치에 한 번 — 저장소가 늘어도 손볼 곳이 늘지 않는다 |
| 한계 | 지시다 — 세션이 따르는지는 배포가 보장하지 않는다. 그 CLI 가 장치 설정(`local.config.yaml`)에서 꺼져 있으면 조각도 놓이지 않는다 |

---

## 4. 타입형 manifest 스키마 (DD-TM-03) [DD-TM-03]<!--t471504244070-->

**정본은 `manifest.yaml` 이다.**
각 규칙은 경로와 `mode` · handler · 조건 · 필드 정책을 선언한다 · 새 CLI 를 붙여도 스키마를 고치지 않는다 · 배포하지 않는 자산은 `mode: none` 으로 밝힌다([ADR-0003](../../Decisions/0003_single_repo_typed_manifest.md)<!--r298886917933--> 결정 3).

### 배포 모드 정의
| mode | 동작 | 사용 자산 | 권한 |
|---|---|---|---|
| `junction` | repo→글로벌 디렉터리 링크(즉시 반영) | codex skills/commands | 불필요 |
| `copy` | per-item 실폴더 복사(+옵션 `skill_fm.strip`) | gemini skills(symlink 미추적 회피) | 불필요 |
| `copy-file` | 단일 파일 복사 | gemini plugin.json | 불필요 |
| `merge-block` | 마커 사이 블록만 갱신(복사·공존) | directives/룰 파일 | 불필요 |
| `transform` | handler 호출로 포맷 변환 후 산출(단방향·생성만) | agent→codex TOML | 불필요 |
| **`none`** | **아무것도 하지 않는다** — 배포기가 선언을 읽고 **지나친다** | `profiles/`(적용기가 따로 처리 — **[DD-TM-02]<!--r924630875732-->**) | 불필요 |

> **`none` 은 «선언하지 않은 것» 과 다르다.**
> 선언에서 빼면 *"등록을 잊었나"* 와 구별되지 않는다.
> `mode: none` 은 **«배포하지 않기로 결정했다»** 를 기계가 읽을 수 있게 남긴 것이다 —
> 미등록 자산을 찾는 검사가 생기면 이 항목을 **누락으로 오탐하지 않는** 근거가 된다 —
> 배포기 `-Validate` 에는 그 검사가 아직 없다(2026-11-19 코드 대조).

---

## 5. Workflow — 절차는 `Guide/` 가 정본이다 (DD-TM-01) [DD-TM-01]<!--t504749541962-->

**체계 v7.13 이후 절차의 정본은 [`documents/Guide/`](../../Guide/install.md)<!--r701349874799--> 다.**
이 절에는 **설계 관점에서만 의미가 있는 것**을 남긴다 — 절차를 여기 다시 적으면 두 벌이 된다([체계 §5.3]<!--r578290112078-->).

| 하고 싶은 것 | 정본 |
|---|---|
| 사전 준비 · 새 장치 부트스트랩 · 프로필 적용 · Claude 플러그인 등록 | [`documents/Guide/`](../../Guide/install.md)<!--r701349874799--> |
| 일상 편집 → 동기화 · **재배포 트리거** · 신규 스킬/CLI · transform 빌드 | [Guide/workflow.md](../../Guide/workflow.md)<!--r812776368279--> |
| 설치 후 확인 · 문제 해결 | [Guide/verify.md](../../Guide/verify.md)<!--r285635143294--> |

**배포기 `-Validate` 는 결손이 하나라도 있으면 0 이 아닌 종료 코드로 끝나야 한다** — 부르는 쪽(공개본 내보내기 1겹의 «설치 확인» · 동기화 3단계)이 종료 코드로 가르므로 — 어기면 끊긴 링크 · 중복 이름이 «통과» 로 읽힌다.
결손은 다 보인 뒤 끝에서 한 번 낸다 — 첫 결손에서 멈추면 나머지를 못 본다.
**동기화(`sync_all.ps1`)는 그 값을 넘겨받는다** — 끝의 안내는 마저 찍고, 3단계가 0 이 아니면 그 값으로 끝난다 — 어기면 부른 쪽 스크립트에서 실패가 다시 사라진다(2026-11-19 실측: 안에서 부른 스크립트의 `exit 1` 은 부른 쪽이 `$LASTEXITCODE` 를 보지 않으면 0 으로 끝난다).
확인할 자리: `install.ps1` 의 «4. 검증» 절 끝 · `sync_all.ps1` 의 3단계와 끝.

### 5.3 transform 은 단방향·온디맨드다 — 설계 원칙 [SDD_deploy §5.3]<!--t989512209874-->

**변환은 단방향이고 필요할 때만 돈다 · 산출물을 직접 고치지 않는다** — 산출물 머리에 DO-NOT-EDIT 를 박는다 — 어기면 다음 생성에 사라진다.

절차는 [workflow §5.2](../../Guide/workflow.md)<!--r632889912168--> 가 갖는다.

### 5.4 신규 CLI 추가 — 설계상 고려사항 [SDD_deploy §5.4]<!--t674045653667-->

절차는 [workflow §5.3](../../Guide/workflow.md)<!--r540927048433--> 이 갖는다.
여기서는 **설계가 무엇을 허용하는가**만 적는다.

| 새 CLI 가 | 설계상 필요한 것 |
|---|---|
| `SKILL.md` 표준을 따른다 | 그 CLI 의 `clis` 정의와 기존 rule 의 `map` 항목을 **더하는 것으로 끝난다** — `clis` 정의가 없으면 배포기가 그 CLI 를 비활성으로 건너뛴다 |
| 포맷이 다르다 | `adapters/<handler>` + `transform` rule 1개 — **스키마는 바뀌지 않는다** |

> **이것이 타입형 manifest 의 검증 기준이다.** 새 CLI 를 붙일 때
> **manifest 스키마를 고치지 않아도 되는가** — [ADR-0003](../../Decisions/0003_single_repo_typed_manifest.md)<!--r298886917933--> 이 기각한 평면 경로표는 매번 고쳐야 했다.

### 5.5 원문과 배포본 — 누가 고치나

**배포된 자리는 «읽는 자리» 다 — 고치지 않는다.** 고쳐도 다음 배포가 덮는다(overwrite).

| 자리 | 무엇을 담나 | 누가 고치나 |
|---|---|---|
| 원문(템플릿) | 규약 본문 · **이름의 원본** | 사람 |
| 배포본 | 규약 본문의 **사본** | **아무도** — 배포기가 덮는다 |

**읽는 사람은 두 자리를 구분하지 못한다** — 화면에 보이는 글은 같기 때문이다.
구분은 **검색 결과가 하나인가**로만 드러난다.

**그래서 절 참조가 여러 자리를 주면 안 된다** — 어느 것이 원본인지 고를 수 없어
사본을 고치고 그 수정이 다음 배포에 사라진다.
운용은 [`OCD`](../../OCD/000_OCD_ai_agent_skills.md)<!--r268616193816--> `OC-0008` 이 갖는다.

## 6. 버전 관리 전략 [버전관리전략]<!--t442098046017-->

**미정**(2026-06-13) — 지금 동작(2026-11-06): 저장소 판 — 태그는 `pre-…` 둘뿐 · semver 태그 0 · `plugin.json` 은 `0.1.0` · 루트 `CHANGELOG.md` 는 맨 위가 `[Unreleased]` · 판 항목은 `0.1.0`(2026-06-13) 하나 · 공개본 tag 는 규격 판 번호다(`public_release` 계획 결정 23).
옛 문장은 «semver Git 태그 + `CHANGELOG.md`» · «repo 태그 push 시 `plugin.json.version` 도 함께 올린다(단일 버전 정책)» 이고 사람의 말을 못 찾았다.
갈림: 의도라면 태그 규칙과 절차를 세운다 / 아니면 문장을 걷고 판 이름은 규격 판 번호로 둔다.

**이식성** — 스크립트에 절대경로를 적지 않는다 — 데이터 경로는 `--input` · `--output` 인자로만 받는다 — 어기면 다른 장치에서 같은 스크립트가 없는 경로를 찾는다(추정).
그 결손의 실측은 [이식성 분석](../../Analysis/skill_path_portability.md)<!--r582158215024--> 이 갖는다.

---

## 8. 전역 폴더 분리

**Antigravity 자산은 CLI 가 관리하는 폴더와 분리된 `plugins/local-skills` 에 놓는다** — 업데이터가 덮지 않게(추정) — 어기면 CLI 를 갱신할 때 놓은 skill 이 사라진다(추정).

## 9. 범위 밖 (Non-Goals) — `SyRS` 가 정본이다 [범위밖]<!--t957727272078-->

`boundary` 진술은 **요구 문서**가 갖는다 → [`SyRS §3`](../../SyRS/000_SyRS_ai_agent_skills.md)<!--r689615740742--> **SR-20[SR-20]<!--r974458169538--> ~ SR-26[SR-26]<!--r363013313210--> · SR-29**[SR-29]<!--r499982228672-->.

여기 다시 적지 않는다 — 2026-07-30 대조에서 이 절의 3항목이 **SR-20[SR-20]<!--r974458169538-->·22·25 와 전부 중복**임이 확인됐다.

MCP 서버 등록의 범위도 요구 [SR-29]<!--r499982228672--> 가 갖는다 — `boundary` 라 이행 절이 생기지 않는다.
어느 서버를 어느 CLI 에 넣는지는 [install §4.2](../../Guide/install.md)<!--r434246425512--> 가 목록으로 갖는다.

> [SR-27]<!--r239583953602-->·[SR-28]<!--r760533883870--> 이 여기 없는 것도 같은 이유다 — 그 둘은 **감시 층**의 `boundary` 라
> [Traceability §4.2](../../Traceability.md)<!--r770347958625--> 의 감시 층 행이 갖는다(2026-08-28 에 감시 층 `SDD` 의 `§0` 표에서 옮겨 갔다).

---

## 11. 외부 검토 반영 — 설계에 남은 것

**처리 결정은 [ADR-0004](../../Decisions/0004_external_review_response.md)<!--r230222463273--> 가 정본이다.**

### 11.1 배포 모드 `copy`

**`copy` 는 외부 검토가 더한 fallback 이다** — junction 을 못 따라가거나 frontmatter 가 엄격한 CLI 용이다. 동작은 [DD-TM-03]<!--r471504244070--> 의 배포 모드 표가 갖는다.

### 11.2 transform 산출물의 버전관리 정책

**배포기는 산출물을 생성만 하고 커밋하지 않는다** — 비결정적 산출물을 검토 없이 이력에 넣지 않으므로 — 어기면 작업 트리의 다른 변경이 섞인다(추정).

- 근거는 **결정성 고정**이다 → [ADR-0004](../../Decisions/0004_external_review_response.md)<!--r230222463273--> 2.4
- 누가 커밋하는지는 작업 원칙 [WP-3.11]<!--r251911173712--> 이 정한다 — 배포기는 정하지 않는다

---

## 12. 배포 매트릭스 — 현재 설계 [배포매트릭스]<!--t759838578601-->

> **조사 기록·기각된 대안은 여기 없다** (2026-07-30 정리).
>
> | 무엇 | 정본 |
> |---|---|
> | Codex 에이전트 포맷 정정(YAML → TOML) | [ADR-0005](../../Decisions/0005_codex_agent_toml.md)<!--r855065486632--> |
> | `~/.agents/skills` 단일 경로 통합 **기각**과 그 검증 | [ADR-0006](../../Decisions/0006_reject_shared_agents_path.md)<!--r473770034705--> |
> | 각 CLI 의 스캔 경로·frontmatter 규격 | [`codex_structure.md`](../../Reference/codex_structure.md)<!--r543143367129--> |

| 자산 | Claude | Antigravity | Codex |
|---|---|---|---|
| skills | 플러그인 | **per-item copy**(`plugins/local-skills` — Go 스캐너 symlink 미추적) | **per-item junction**(`~/.codex/skills` — 심링크 공식 지원) |
| agents | 플러그인 | — **(동적)** | **transform → `~/.codex/agents/<name>.toml`** |
| commands / prompts | 플러그인 | — | junction → `~/.codex/prompts` |
| **directives** | merge-block `~/.claude/CLAUDE.md` | merge-block `~/.gemini/GEMINI.md` | merge-block `~/.codex/AGENTS.md` |

- **표의 `junction` 은 `manifest.yaml` 의 방식 이름이다**(2026-09-18 기준) — 실제로 놓이는 링크는
  Windows 에서 junction, macOS·Linux 에서 symbolic link 다.
  확인할 자리: `install.ps1` 의 «0. 플랫폼 상수» 절.
- **Antigravity 에는 `agents/` 를 놓지 않는다** — 정적 에이전트 파일을 쓰지 않으므로(2026-06-14 기준 · `Reference/antigravity_structure.md` 에서 읽은 것이고 그 뒤 다시 재지 않았다).
- **`agents/` 는 Codex 로더가 읽는 TOML 로 낸다** — 공식 규격이 그렇다 — 어기면 배포는 돼도 인식되지 않는다([ADR-0005](../../Decisions/0005_codex_agent_toml.md)<!--r855065486632-->).
- **`~/.agents/skills` 하나로 합치지 않는다** — 개별 경로를 유지한다([ADR-0006](../../Decisions/0006_reject_shared_agents_path.md)<!--r473770034705--> · 2026-06-14 실구동 검증 뒤 기각 · 그 뒤 다시 재지 않았다).
- hook 변환은 [DD-RM-44]<!--r836101048345--> 가 갖는다.
- **자산명 `directives`**: 옛 이름은 `memory` 였다 → [ADR-0002](../../Decisions/0002_memory_asset_rename.md)<!--r783790280724-->

---

## 변경이력

**이 조각의 이력은 [`CHANGELOG.md`](CHANGELOG.md)<!--r652601066923--> 가 갖는다** — 절 번호로 검색한다.
여기 다시 적으면 두 벌이 되어 갈라진다(작업 원칙 [WP-21]<!--r476959438020-->).
