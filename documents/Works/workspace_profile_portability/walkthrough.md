---
type: walkthrough
updated: 2026-07-27
status: closed
tag: t720299963524
---

> 🔴 **경로 노후 (2026-07-30 · 범위 한정 2026-07-30)**
> 본문은 **그때의 사실이므로 고치지 않는다**([체계 §6.3]<!--r667619027834--> (b)).
>
> | 본문의 표기 | 지금 | |
> |---|---|:---:|
> | `memory/common.md` (§규약 3층 1층) | **`directives/common.md`** 로 개명 | 🟢 |
> | **`memory_policy.md`** (§신설 파일 트리) | **그대로다.** 실재하는 파일 이름이다 | ✅ |
> | 위키 노트 `concepts/memory-sharing-isolation` | **그대로다.** 위키는 2026-07-27 **동결**됐다 | ✅ |
>
> **개명된 것은 «자산» 하나뿐이다** — [ADR-0002](../../Decisions/0002_memory_asset_rename.md)<!--r783790280724--> 가 개명한 이유가
> **한 이름이 두 가지를 가리켜서**였으므로 여기서 다시 뭉치지 않는다.
> 대응: [ADR-0002](../../Decisions/0002_memory_asset_rename.md)<!--r783790280724-->

# 결과 보고서 — 작업방식 프로필 이식 체계 구축

> [!NOTE]
> **작성일**: 2026-07-27
> **작성자**: Claude (Opus 5, 1M context)
> **계획서**: [work_plan.md](work_plan.md)<!--r966536980818--> · **진척서**: [task.md](work_task.md)<!--r792852511253-->

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **무엇을 만들었나** | 스킬이 아니라 **작업하는 방식**(작업원칙·출력스타일·모델·MCP)을 새 장치로 옮기는 층 |
| **결과** | `git clone` + `install.ps1` + `bootstrap_profile.ps1` 세 명령으로 규약까지 재현된다 |
| **핵심 구조** | `profiles/`(선언) + `bootstrap_profile.ps1`(적용) — 배포가 아니라 **적용**이다 |
| **부수 효과** | 6주 대기 중이던 ADR `decisions/mcp-integration` 이 채택·구현됨 |
| **부수 효과 2** | 한 달간 갈라져 있던 `CLAUDE.md` ↔ `GEMINI.md` 드리프트 해소 |
| **상태** | Phase 1~3 완료. 실제 제3자 장치 검증만 남음 |

---

## 1. 문제 — clone 만으로는 방식이 옮겨지지 않았다

`ai_agent_skills` 는 스스로를 SSOT 로 선언하고 스킬·에이전트·명령어를 그 선언대로 관리해 왔다.

그런데 README 의 「범위 밖」이 **설정 파일 동기화를 제외**했고,
그 결과 "AI 와 일하는 방식"의 상당 부분이 repo 밖에 남아 있었다.

가장 컸던 것은 **작업 원칙 27개 전문**이다 —
작업공간 루트 `CLAUDE.md` 에만 있었고 그 루트는 git repo 가 아니어서 **어느 저장소에도 들어 있지 않았다.**

제3자가 repo 를 clone 하고 `install.ps1` 을 돌리면 스킬은 얻지만
**작업 원칙·출력 스타일·모델·MCP 연결은 얻지 못하는** 상태였다.

---

## 2. 무엇을 만들었나

### 2.1 `profiles/` — 배포하지 않는 선언

```
profiles/
├─ README.md                          왜 배포가 아니라 부트스트랩인가 + 이식 제외 목록
├─ workspace/CLAUDE.template.md       작업 원칙 27개 (SSOT)
├─ claude/settings.patch.json         모델·테마·marketplace
├─ claude/settings.local.patch.json   출력 스타일
├─ mcp/servers.yaml                   MCP 선언 (${WORKSPACE_ROOT})
└─ memory_policy.md                   자동 메모리 운영 규칙
```

`manifest.yaml` 에 `map: {}` + `mode: none` 규칙을 두어 `install.ps1` 이 무시하게 했다.

### 2.2 `install/bootstrap_profile.ps1` — 적용기

| 단계 | 하는 일 |
|------|---------|
| 1 | `~/.claude/settings.json` 에 patch **병합**(덮어쓰지(overwrite) 않음) |
| 2 | `<workspace>/.claude/settings.local.json` 에 출력 스타일 병합 |
| 3 | `CLAUDE.md`·`GEMINI.md` 에 작업 원칙 **merge-block 주입** |
| 4 | `claude mcp add` 로 MCP 등록(조건 미충족 시 건너뜀) |

`-WorkspaceRoot`(필수)·`-DryRun`·`-SkipMcp`·`-Validate`. 멱등이다.

### 2.3 왜 배포가 아니라 '적용'인가

스킬은 **파일을 그 자리에 두면 CLI 가 알아서 읽는다** — 그래서 junction·copy 로 배포한다.

프로필은 그렇지 않다.

| 자산 | 파일을 놓는 것만으로 안 되는 이유 |
|------|--------------------------------|
| 설정 patch | 기존 값과 **병합**해야 한다(덮어쓰면 사용자 설정 소실) |
| MCP 선언 | `claude mcp add` **명령을 실행**해야 한다 |
| 작업 원칙 | 작업공간 루트라는 **가변 경로**에 놓이고, 기존 파일의 사용자 영역을 보존해야 한다 |

이 `boundary`를 `concepts/deployment-modes` 노트에 "배포와 적용의 `boundary`"로 기록했다.

---

## 3. 설계 판단 3건

### 3.1 규약을 3층으로 나눈 이유

| 층 | 파일 | 로드 시점 | 분량 |
|----|------|-----------|------|
| 1 | `memory/common.md` → 각 CLI 전역 메모리 | **모든 세션** | 요약 |
| 2 | `profiles/workspace/CLAUDE.template.md` → 작업공간 `CLAUDE.md`·`GEMINI.md` | 그 작업공간 | 전문 27개 |
| 3 | 각 repo 의 `CLAUDE.md` | 그 repo | 프로젝트 고유 |

전역 파일은 **모든 세션에 무조건 로드**되므로 키우면 매 세션 비용이 된다.
그래서 전문은 2층에 두고 전역에는 요약만 남겼다 — 기존 구조를 유지하고 **원본의 위치만** 옮긴 것이다.

### 3.2 `.new` 대신 merge-block

계획 초안은 *"기존 파일이 있으면 `.new` 로 저장"* 이었다.
구현 중 이 방식이 **이식은 되지만 유지가 안 된다**는 것이 드러났다 —
사용자가 부록 A 를 채우는 순간 매 실행마다 수동 비교를 요구하고, 원칙 개선이 자동 반영되지 않는다.

repo 에 이미 검증된 merge-block 패턴이 있어 그것을 따랐다.

**실전 검증**: 템플릿의 H1 을 한 줄 고치고 부트스트랩을 돌리자
`CLAUDE.md`·`GEMINI.md` 두 파일이 자동 갱신되고, 부록 A 와 Gemini 고유 메모는 그대로 남았다.

### 3.3 이식하지 않기로 한 것

| 대상 | 이유 |
|------|------|
| **권한 목록**(`permissions.allow`) | 실험 과정의 일회성 명령 30여 건이 섞여 있어, 넘기면 새 장치에서 **확인 없이 실행**된다 |
| 자격증명·`machineID`·`oauthAccount` | 계정·장치 고유 값 |
| 자동 메모리 **내용** | 이 장치의 프로젝트 맥락이라 다른 장치에서 거짓이 된다. **규칙만** 옮긴다 |
| conda python 절대경로 등 | 장치마다 다르다 → 선언에 `enabled: false` 로 두고 사용자가 직접 등록 |

---

## 4. 검증

| 검증 | 결과 |
|------|------|
| V1 기존 배포 무영향 | ✅ `install.ps1 -DryRun` 전후 차이가 `rule 'profiles' (mode=none)` 한 줄뿐 |
| V2 manifest 파싱 | ✅ |
| V3 구문 | ✅ |
| V4 멱등 | ✅ 2회차 전부 `skip` |
| V5 설정 병합 | ✅ 기존 키 보존 + patch 키만 추가 |
| V6 경로 하드코딩 | ✅ `profiles/` 전체 **0건** |
| V7 선택적 건너뜀 | ✅ 경로/명령 없음·`enabled:false` → skip |
| merge-block 4종 | ✅ 최초배치·멱등·**부록 보존**·마커 없는 기존 파일 보존 |
| V8 음성 검증 | ⬜ 새 장치에서 수행 |
| V9 규약 로드 | ⬜ 새 장치에서 수행 |

### 검증이 잡아낸 결함 4건

전부 **새 장치에 가기 전에** 잡혔다.

| # | 증상 | 원인 | 교훈 |
|---|------|------|------|
| 1 | YAML 파싱 실패 | 치환을 **파싱 전**에 해서 `C:\Users\...` 의 `\U` 가 YAML 유니코드 이스케이프로 읽힘 | 값을 텍스트 단계에서 끼워 넣으면 **문법으로 해석**된다 — 주입(injection)과 같은 종류 |
| 2 | `${workspace}` 가 리터럴로 남음 | `servers.yaml` 에 간접층을 두었으나 **읽는 주체가 없었음** | 오류 없이 조용히 통과했다. `requires_path` 검사가 우연히 막았을 뿐 |
| 3 | `CLAUDE.md` 가 매번 "변경됨" | `Set-Content` 가 값 끝에 **개행 자동 추가** | 텍스트는 `WriteAllText` 로 정확히 쓴다 |
| 4 | merge-block 이 매번 "갱신" | 마커 정규식의 `\s*` 가 **개행까지 삼킴** | `[ \t]*` 로 좁혔다 — `install.ps1` 보다 개선된 부분 |

**2번이 가장 위험했다.** 오류를 내지 않았고, Dev_Wiki 가 있는 장치였다면
`${workspace}/Dev_Wiki/wiki` 라는 리터럴 경로로 MCP 가 등록됐을 것이다.

---

## 5. 부수 효과 2건

### 5.1 대기 중이던 ADR 이 채택됨

위키 조회에서 `decisions/mcp-integration`(2026-06-19, `status: draft`, *"구현 착수 전"*)을 발견했다.
그 ADR 의 조건 3가지(선언만 SoT / 장치 종속 값 분리 / 비밀 비커밋)를 `servers.yaml` 이 그대로 충족한다.

즉 이번 작업은 신규 설계가 아니라 **6주 대기 중이던 결정의 실행**이었다.
구현 위치만 원안(manifest 핸들러)과 다르며, 그 근거를 ADR 에 기록했다.

> 위키를 먼저 보지 않았다면 이 연결을 모른 채 중복 설계를 했을 것이다.

### 5.2 한 달간의 드리프트 해소

루트에는 `CLAUDE.md` 와 `GEMINI.md` 가 같은 원칙을 각각 담고 있었는데,
**2026-07-24 에 `CLAUDE.md` 에 추가된 WP-21[WP-21]<!--r476959438020--> 스냅샷 예외가 `GEMINI.md` 에는 반영되지 않은 채** 갈라져 있었다.

수동 동기화가 실패한다는 증거가 파일 안에 있었던 셈이다.
두 파일을 한 템플릿에 묶어 원천 차단했다.

---

## 6. 새 장치 이식 절차 (최종)

```powershell
# 0) 사전
Install-Module powershell-yaml -Scope CurrentUser
winget install --id=astral-sh.uv -e     # MCP 도구용(선택)

# 1) SSOT 확보 — repo 하나뿐
git clone https://github.com/captainoh/ai_agent_skills.git
cd ai_agent_skills

# 2) 스킬·에이전트·명령어 배포
pwsh install/install.ps1 -DryRun
pwsh install/install.ps1
pwsh install/install.ps1 -Validate

# 3) 작업방식 프로필 적용
pwsh install/bootstrap_profile.ps1 -WorkspaceRoot <작업공간> -DryRun
pwsh install/bootstrap_profile.ps1 -WorkspaceRoot <작업공간>
pwsh install/bootstrap_profile.ps1 -WorkspaceRoot <작업공간> -Validate
```

세션 안에서 (최초 1회):

```
/plugin marketplace add <repo-경로>
/plugin install ai-agent-skills  # 현 ai-vv-dev
```

---

## 7. 남은 것

| # | 항목 | 비고 |
|---|------|------|
| 1 | **실제 제3자 장치 검증** | V8(음성 검증)·V9(규약 로드)는 이 장치에서 대리 검증할 수 없다 |
| 2 | Codex·Antigravity 의 MCP 자동 등록 | 현재 선언은 `claude mcp add` 기준 |
| 3 | `CLAUDE.template.md` 영문판 | 상대가 한국어 사용자가 아닐 때 |
| 4 | `ai_agent_skills` 용 `glossary.md` | 이 프로젝트는 위키가 그 역할을 해 신설하지 않았다 — 필요 시 판단 |

### ⚠️ 기록으로 남기는 실수 — 거짓 신선 유발

위키 갱신 시 `recompile_stale.py rebaseline` 을 돌렸는데, 이 명령은 **프로젝트 단위로만 동작**해
**15개 노트 전부**의 기준선이 갱신됐다. 실제로 검토·갱신한 것은 아래 5개뿐이다.

**검토·갱신함**: `decisions/mcp-integration` · `concepts/deployment-modes` · `concepts/typed-manifest` · `guides/install-and-sync` · `index`

**미검토(기준선만 갱신됨 = 거짓 신선)**:
`concepts/memory-sharing-isolation` · `concepts/multi-cli-mapping` · `concepts/skill-portability` · `concepts/unified-architecture` ·
`decisions/multi-cli-concurrent-conflict` · `decisions/stale-cleanup-prune` · `decisions/unified-git-repo` ·
`guides/register-skill` · `reference/cli-structure` · `reference/manifest-and-cli-commands` · `reference/skills-catalog`

이 중 **`reference/manifest-and-cli-commands`** 는 배포·검증 명령 레퍼런스이므로
`bootstrap_profile.ps1` 이 빠져 실제로 낡았을 가능성이 높다 — 다음 작업 시 우선 확인할 것.

---


## 변경이력

- **2026-09-11** — 변경이력 구역을 뒤늦게 열었다(소급 · `v8.210`).

## 📖 용어 요약표 (WP-17[WP-17]<!--r615032407641-->)

| 용어 | 쉬운 설명 |
|------|-----------|
| profile (작업방식 프로필) | 여러 harness 에 얹을 수 있는 규약·스킬·설정 묶음 |
| harness | 모델을 실제로 일하게 만드는 바깥 껍데기(도구 실행·반복 루프·권한). Claude Code 자체가 이것 |
| SSOT | Single Source Of Truth — 한 사실의 유일한 원본 |
| merge-block | 마커로 감싼 구간만 자동 교체하고 바깥은 사용자 소유로 남기는 방식 |
| 멱등(idempotent) | 여러 번 실행해도 결과가 같은 성질 |
| 플레이스홀더 | 나중에 실제 값으로 바뀔 자리표시(`${WORKSPACE_ROOT}`) |
| 간접층 | 값을 직접 쓰지 않고 별칭을 한 번 거치게 만든 층. 읽는 주체가 없으면 조용히 깨진다 |
| 드리프트(drift) | 원본과 사본이 갈라져 서로 어긋난 상태 |
| 거짓 신선(false fresh) | 검토하지 않았는데 기준선만 갱신돼 "최신"으로 보이는 상태 |
| 음성 검증(negative test) | 금지한 것을 제대로 거절하는지 보는 시험 |
| ADR | 아키텍처 결정 기록 — "왜 그렇게 정했나"를 그 시점 그대로 박제한 문서 |
| 중립화 | 특정 언어·프로젝트·도구에만 통하는 문구를 일반 표현으로 바꿔 이식 가능하게 만드는 일 |
