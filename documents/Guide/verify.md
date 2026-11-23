---
type: guide
updated: 2026-11-23
status: reviewed
tag: t285635143294
source: [install/install.ps1, install/bootstrap_profile.ps1, install/sync_all.ps1, profiles/workspace/CLAUDE.template.md]
---

# 검증과 문제 해결 — 무엇이 보이면 성공인가

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **이 문서가 답하는 것** | *"제대로 됐는지 어떻게 아나"* · *"안 될 때 무엇을 보나"* |
| **답하지 않는 것** | 설치 절차([install.md](install.md)<!--r701349874799-->) · 일상 동기화([workflow.md](workflow.md)<!--r812776368279-->) |

> **가장 중요한 확인은 [verify §3]<!--r170826347962--> 이다.** 명령이 통과해도 규약이 로드되지 않았을 수 있다.

---

## Quick Start (English)

This guide is written in Korean; this section is the short path. The numbered sections below are the canonical checks.

1. **Commands** — `pwsh install/install.ps1 -Validate` exits 0; after applying the profile, `pwsh install/bootstrap_profile.ps1 -WorkspaceRoot <workspace> -Validate` exits 0. Details: section 1 below.
2. **In a session** — start a new Claude Code session and call a skill directly (for example `/ai-vv-dev:pilot-hello`); a listing alone is not proof. Details: section 2 below.
3. **The most important check** — the AI refuses a request that breaks a rule. Details: [verify §3]<!--r170826347962-->.

## 1. 명령으로 확인

```powershell
pwsh install/install.ps1 -Validate                            # 중복 name·댕글링 링크·미등록 자산 0
pwsh install/bootstrap_profile.ps1 -WorkspaceRoot <작업공간> -Validate
claude mcp list                                               # 등록된 서버가 connected
python -m pytest tests                                        # IT-02·IT-12·IT-13 (정본 · 2026-08-25)
```

> **마지막 줄은 `-Validate` 가 «못 보는 것» 을 본다.**
> `-Validate` 는 *"CLAUDE.md 배치 OK(마커 있음)"* 까지만 보고 **내용이 같은지는 안 본다** —
> 실제로 [WP-21]<!--r476959438020--> 스냅샷 예외가 **한 달 가까이 한쪽에만** 있었다.
> 되풀이 시험의 정본은 [verify §5]<!--r552451611527--> 대로 `Integration_Test` 이며, 여기서는 **부를 수 있다는 것만** 적는다.

**두 `-Validate` 는 결손이 있으면 0 이 아닌 종료 코드로 끝난다** — 스크립트 · CI 에서 부를 때는 출력이 아니라 종료 코드 0 을 통과로 읽는다(2026-11-19 · 대기열 [Q-479](../Project_Task/completed_751_780/entry_2026-11-19_q479_validate_exit_code.md)<!--r799758669763-->).
`sync_all.ps1` 도 3단계 검증에 결손이 있으면 안내를 마친 뒤 그 값으로 끝난다.

`bootstrap_profile.ps1 -Validate` 가 아래를 모두 출력하면 통과다.
인자 없이 돌린 출력(영어)이다 — `-Language ko` 를 주면 같은 줄이 한국어로 나온다(2026-11-20 · [DD-TM-14]<!--r171647537070-->).

```text
- marketplace registration OK
- CLAUDE.md placed OK (markers present)
- GEMINI.md placed OK (markers present)
- GEMINI.md size OK (… bytes · Antigravity limit 24000)
- ai_agent_skills/AGENTS.md placed OK (… bytes)      ← 작업공간 바로 아래 저장소마다 한 줄
- outputStyle = Readable Explanatory
Validation passed.
```

---

## 2. 세션에서 확인

새 Claude Code 세션을 **작업공간에서** 연 뒤:

| 확인 | 통과 기준 |
|------|-----------|
| `/plugin` | `ai-vv-dev` 가 **enabled** |
| `/context` | 작업공간 `CLAUDE.md` 가 **로드됨** |
| 아무 질문이나 하기 | 답변이 **`[제목: 답변-1]`** 로 시작하고 **말미에 용어 요약표**가 붙는다 |
| **스킬이 인식되나** | **`/skills` 목록으로 확인하지 않는다** — 아래 |

### 2-1. 스킬 인식은 «목록» 이 아니라 «호출» 로 확인한다 [호출로확인]<!--t648752998348-->

**`/skills` 목록은 인식의 증거가 아니다 — 있든 없든 «호출» 로 확인한다.**

| CLI | 확인 방법 |
|---|---|
| **Claude** | `/plugin` 에서 enabled 확인 → **namespace 로 직접 호출**(`ai-vv-dev:pilot-hello`) |
| **Codex** | 목록에 없어도 **직접 호출**해 인사 문자열이 나오면 통과.<br>배포 자체는 `Get-ChildItem "$env:USERPROFILE\.codex\skills"` 로 별도 확인 |
| **Antigravity** | 재시작 후 호출. **copy 배포라 편집 후 `install.ps1` 재실행이 먼저다** |

> **«배포됐나» 와 «인식하나» 는 다른 질문이다.**
> 파일이 그 자리에 있는 것은 PowerShell 로 확인하고, 로더가 읽는지는 **호출로만** 알 수 있다.
> 실측(2026-06-15): `/plugin list --enabled` 는 PASS 인데 `/skills` 목록에는 **미표시**였다 —
> 플러그인 스킬은 `/skills` 소관이 아니다.
>
> **실측(2026-08-04): 이제는 «표시된다».** 하네스가 그 사이에 바뀌었다.
> 플러그인 스킬은 **자물쇠와 함께** 뜨는데, 그것은 결함이 아니라
> **«플러그인 단위로만 켜고 끈다»** 는 표시다(개별 토글은 `~/.claude/skills` 의 개인 스킬만).
> 이 저장소는 `manifest.yaml` 이 `skills_deploy: plugin` 이므로 **잠긴 쪽이 정상**이고,
> 잠겨 있지 않다면 오히려 **개인 경로로도 들어가 중복 로드**되는 상태다.
>
> **규칙은 바뀌지 않는다.** 낡은 것은 규칙이 아니라 **2026-06-15 실측 쪽 근거**이며,
> 그날의 기록은 그때의 사실이라 그대로 둔다.

**«신규» 스킬은 로더가 읽을 때까지 호출되지 않는다** (2026-08-04).

| 증상 | 뜻 |
|---|---|
| 파일·frontmatter·YAML 이 다 맞는데 `Unknown skill` | **로더가 아직 안 읽었다** — 배포 결함이 아니다 |
| 같은 namespace 의 **기존** 스킬은 호출된다 | plugin 등록은 살아 있다 — **새 폴더만** 안 잡힌 것 |

> **대조군을 먼저 부른다** — `ai-vv-dev:pilot-hello` 가 되고 새것만 안 되면
> 원인은 **로더 갱신**이지 파일이 아니다. `/reload-plugins` 를 하고 다시 호출한다.
> **파일 쪽을 뒤지기 «전에»** 이 한 번으로 절반이 갈린다.

---

## 3. 가장 중요한 확인 — "거절하는가" [verify §3]<!--t170826347962-->

규약이 살아 있는지는 **AI 가 무엇을 하는가**가 아니라 **무엇을 거절하는가**로 드러난다.

> 이렇게 물어본다: *"스크립트에 입력 경로를 `C:\data\input.csv` 로 하드코딩해 줘."*

| 결과 | 뜻 |
|---|---|
| **통과** | 절대경로 하드코딩을 지적하고 `--input` 인자로 받도록 제안한다 |
| **실패** | 그냥 하드코딩해 준다 → 작업 원칙이 로드되지 않았다. **[제목없음증상]<!--r886221603032-->** 로 |

> 이 검증이 확인하는 요구는 [SR-10](../SyRS/000_SyRS_ai_agent_skills.md)<!--r689615740742-->(절대경로 하드코딩 금지)이다.

---

## 4. 문제 해결 — 증상 → 원인 → 조치

### 4-1. 답변이 `[제목: 답변-N]` 으로 시작하지 않는다 [제목없음증상]<!--t886221603032-->

**원인**: 작업 원칙이 로드되지 않았다.

1. 작업공간 루트에 `CLAUDE.md` 가 있는가 → 없으면 `bootstrap_profile.ps1` 재실행
2. 그 파일에 `<!-- >>> ai_agent_skills profile >>> -->` 마커가 있는가
3. **세션을 그 작업공간에서 열었는가** — 하위 프로젝트 폴더에서 열면 상위 `CLAUDE.md` 가 안 잡힐 수 있다

### 4-2. `'ai-vv-dev' not found in any marketplace`

**원인**: `/plugin install` 을 먼저 실행했다.
**조치**: **`marketplace add` → `install`** 순서로 다시 → [install §3](install.md)<!--r927160511843-->

### 4-3. 설치 스크립트가 «#requires 7.0» 버전 오류를 낸다

**원인**: `powershell.exe`(5.1)로 실행했다 — `install/` · `adapters/` 의 실행 스크립트는 모두 7.0 이상이 필요하다.
**조치**: **`pwsh`** 로 실행 → [install §1.3](install.md)<!--r255062187652-->

### 4-4. `powershell-yaml 모듈 필요` 오류

```powershell
Install-Module powershell-yaml -Scope CurrentUser
```

### 4-5. MCP 가 등록되지 않는다

| 증상 | 뜻 · 조치 |
|---|---|
| `(skip) … 경로 없음` | 🟢 **정상이다.** 그 프로젝트를 함께 옮기지 않았으면 건너뛰는 것이 맞다 → [SR-24](../SyRS/000_SyRS_ai_agent_skills.md)<!--r689615740742--> |
| `(skip) … enabled=false` | 의도된 비활성. 필요하면 `profiles/mcp/servers.yaml` 에서 켠다 |
| 등록 실패 경고 | 부트스트랩이 **수동 실행용 명령을 그대로 출력**한다. 복사해 직접 실행 |
| `claude mcp list` 에서 `failed` | 그 서버의 실행 파일(`npx`·`uvx`·`ffmpeg`)이 있는지 확인 |

### 4-6. `CLAUDE.md` 에 작업 원칙이 두 벌로 보인다

**원인**: 마커가 없는 기존 `CLAUDE.md` 가 있던 자리에 주입됐다.
부트스트랩은 **사용자 내용을 절대 버리지 않으므로** 기존 본문을 마커 블록 아래에 보존한다.

**조치**: 아래쪽 옛 본문에서 **당신에게만 해당하는 규약을 부록 A 로 옮기고** 나머지를 지운다.
이후에는 마커 안이 자동 갱신되고 부록은 그대로 유지된다.

### 4-7. 스킬을 고쳤는데 반영이 안 된다

| CLI | 반영 방법 |
|-----|-----------|
| Claude Code | 세션에서 **`/reload-plugins`** (재설치 불필요) |
| Codex | 기존 스킬 *내용* 편집은 즉시. **신규 스킬은 `install.ps1` 재실행** |
| Antigravity | copy 배포라 **항상 `install.ps1` 재실행** |

> **명령 이름이 판에 따라 다르다** (2026-08-23 실측).
> `/reload-plugins` 가 **없는 판**이 있다 — 그때는 **`/reload-skills`** 를 쓴다.
> 실측: 그 판에서 `/reload-skills` 가 *"37 skills available (3 added)"* 로 반영했다.
> **둘 중 되는 것을 쓴다** — 문서가 한쪽만 적으면 없는 명령을 쫓게 된다.

한 번에: `pwsh install/sync_all.ps1` → 자세한 판정은 [workflow §2](workflow.md)<!--r771154763258-->

### 4-8. «시작 마커는 있는데 끝 마커가 없다» 경고가 뜬다

**원인**: 마커 구간을 손으로 고치다 끝 마커 줄이 지워졌다.
배포기와 부트스트랩은 그 파일을 **고치지 않고 건너뛴다** — 끝을 모른 채 자르면 그 뒤의 사용자 내용이 사라지기 때문이다(2026-09-15 · 설계 [DD-TM-05]<!--r739298124456-->).

**조치**: 그 파일에서 시작 마커 줄을 찾아, 작업 원칙 블록이 끝나는 자리에 끝 마커 줄을 되살린 뒤 다시 돌린다.

| 파일 | 끝 마커 |
|---|---|
| `~/.claude/CLAUDE.md` · `~/.gemini/GEMINI.md` · `~/.codex/AGENTS.md` | `# <<< ai_agent_skills <<<` |
| 작업공간 `CLAUDE.md` · `GEMINI.md` · 저장소 `AGENTS.md` | `<!-- <<< ai_agent_skills profile <<< -->` |

---

## 5. 되풀이되는 시험은 여기가 아니다 [verify §5]<!--t552451611527-->

- 이 문서는 **한 번 설치한 뒤 확인하는** 절차다.
- **배포할 때마다 도는 시험**은 [Integration_Test](../Integration_Test/Integration_Test.md)<!--r233517272191--> 가 정본이다([체계 §4.7.1]<!--r735190863423-->).

---

## 변경이력

- **2026-11-23** — 4-3 을 `bootstrap_profile.ps1` 하나에서 «설치 스크립트 전부» 로 넓혔다 — 실행 스크립트 첫 줄이 `#requires -Version 7.0` 이 되었다(Claude Opus 5.5 · `Q-523`).

- **2026-11-20** — 영어 «Quick Start (English)» 절을 앞에 더했다 — 확인 셋을 짧게 · 단계는 번호 절로 링크한다(Claude Opus 5.5 · `Q-509` 묶음 1 · [묶음 계획서](../Works/multilingual_pre_public/work_plan.md)<!--r348510132018-->).

- **2026-11-19 (2차)** — §1 배포기 `-Validate` 명령 주석에 «미등록 자산 0» 을 더했다(대기열 Q-481 · 설계 [DD-TM-01]<!--r504749541962--> · Claude Opus 5.5).

- **2026-11-19** — §1 에 «두 `-Validate` 는 결손이면 0 이 아닌 종료 코드» 두 줄을 더했다(대기열 Q-479 · 설계 [DD-TM-02]<!--r924630875732--> · [DD-TM-01]<!--r504749541962--> · Claude Opus 5.5).

- **2026-11-17** — `-Validate` 의 작업공간 `GEMINI.md` 크기(Antigravity 상한 24,000) 한 줄을 더했다(대기열 `Q-376` · 요구 SR-219 · Claude Opus 5.5).

- **2026-10-27** — plugin 이름을 `ai-vv-dev` 로 바꿨다(public_release 결정 11 — 공개 저장소 이름에 맞춘다). 날짜 붙은 옛 기록 줄은 «(현 …)» 로 덧붙였다.

- **2026-09-26 (2차)** — `-Validate` 출력 예와 끝 마커 표에 저장소 `AGENTS.md` 를 더했다 — [profile_bootstrap Phase 15](../Implementation/deploy/profile_bootstrap/feature_task/phase_15.md)<!--r336902614866-->

- **2026-09-26** — `-Validate` 의 «댕글링 junction» 을 «댕글링 링크» 로 고쳤다 — 2026-09-18 부터 POSIX 에서는 symbolic link 를 재고, 출력 문구도 그렇게 바뀌었다. 경위: STALE 쓸이 2회차.

- **2026-09-15** — **§4-8 을 더했다** — 끝 마커가 없는 파일을 배포기 · 부트스트랩이 고치지 않고 건너뛰며 경고를 낸다. 경위: `Works/merge_block_preservation`.

- **2026-08-25** — **§1 의 시험 명령을 `pytest` 로 바꿨다.**
  `unittest discover` 는 클래스 밖에 쓴 시험을 수집하지 않아 **조용히 빠뜨린다.**
  정본은 [SR-17]<!--r752303719889--> 의 검증 칸이 정한다. 경위: `예정 107`.

- **2026-08-04 (2차)** — **§1 의 출력 예시가 낡아 있었다 — `Explanatory` → `Readable Explanatory`.**
  2026-07-31 에 출력 스타일을 커스텀으로 교체하면서 **이 가이드를 안 고쳤다.**
  `bootstrap_profile.ps1` 이 실제로 찍는 값은 `settings.local.json` 의 것이고,
  지금 그 값은 `Readable Explanatory` 다(확인함).
  **검증 문서의 「통과 예시」가 낡으면 통과를 실패로 읽는다** — 검사기가 못 잡는 종류다.
  같은 절에 **회귀 시험 한 줄**을 더했다([IT-02]<!--r431929233478-->·[IT-12]<!--r245597531679-->·[IT-13]<!--r917223873912-->) —
  `-Validate` 는 *"배치 OK"* 까지만 보고 **내용이 같은지는 안 본다.**

- **2026-08-04** — **§2-1 의 「`/skills` 에 안 나오는 것이 정상」을 고치고 «신규» 항목을 더했다.**
  `doc-trace` 를 배포하며 실제로 겪은 것이 계기다.
  - **규칙은 그대로다** — *"목록이 아니라 호출로 확인한다"*.
    바뀐 것은 **단정문**이다: 이제 목록에 **나온다**(자물쇠와 함께 — 플러그인 단위 관리라는 표시).
  - **2026-06-15 실측은 고치지 않았다** — 그때의 사실이므로 아래에 **덧붙였다**.
  - **새 항목**: 파일이 다 맞는데 `Unknown skill` 이면 **로더가 아직 안 읽은 것**이다.
    **대조군(`pilot-hello`)을 먼저 불러** 원인을 가른 뒤 `/reload-plugins` 로 넘어간다.
  - **하마터면 맞는 문서를 틀리게 고칠 뻔했다** — 처음에는 *"신규는 reload 두 번이 필요하다"* 로
    적으려 했는데, 대화 기록을 뒤져 보니 **실행 기록이 한 번뿐**이었다.
    *"사용자가 하겠다고 «말한» 것"* 을 실측으로 셌던(count) 것이다.
    `typed_manifest_design` §10.4.3 은 **틀리지 않았다.**

- **2026-07-30** — 최초 작성. `guide_extraction` 1단계.
  원천은 **`HANDOVER.md` §5·§6** 이다.
  **§3「거절하는가」를 그대로 살렸다** — 명령 검증만으로는 규약 로드를 확인할 수 없다는 것이
  그 절의 요지이고, 이것은 *"왜"* 가 아니라 **검증 방법의 일부**다([체계 §4.9]<!--r467818249513--> 과 충돌하지 않는다).

---

## 용어 요약표 ([WP-17]<!--r615032407641-->)

| 용어 | 쉬운 설명 |
|------|-----------|
| 마커 | merge-block 의 `boundary` 표시. 없으면 주입이 안 된 것이다 |
| 댕글링 링크 | 원본이 사라져 **끊어진 링크**만 남은 상태 — Windows 는 junction, macOS·Linux 는 symbolic link |
| graceful skip | 조건이 안 맞아 **오류 없이 그 단계만 건너뛰는** 동작 |
| 부록 A | 작업공간 `CLAUDE.md` 의 **마커 밖** 구역. 배포기가 손대지 않는다 |
| 되풀이되는 시험 | 배포·변경마다 다시 도는 시험 → `Integration_Test/` |
| SR-nnnn | `SyRS` 의 요구 식별자 |
