---
type: work_plan
updated: 2026-07-27
status: closed
tag: t966536980818
---

> 🔴 **경로 노후 (2026-07-30 · 범위 한정 2026-07-30)**
> 본문은 **그때의 사실이므로 고치지 않는다**([체계 §6.3]<!--r667619027834--> (b)). 아래 대조표로 읽는다.
>
> | 본문의 표기 | 지금 | |
> |---|---|:---:|
> | `memory/common.md` · `memory/*.partial.md` · `ai_agent_skills/memory/` · manifest `memory` 규칙 | **`directives/`** 로 개명 | 🟢 |
> | `memory/doc_conventions.md`(§4.2) | 애초에 **만들지 않았다** — 그 자리는 `profiles/README.md` | ⛔ |
> | **`profiles/memory_policy.md`**(§4.2 ⑥ · Phase 1) | **그대로다.** 실재하는 파일 이름이다 | ✅ |
> | **자동 메모리** `memory/` 디렉토리 · `MEMORY.md` 인덱스(§2.1 H행) | **그대로다.** Claude 하네스 경로이며 **우리 자산이 아니다** | ✅ |
>
> **개명된 것은 «자산» 하나뿐이다.** [ADR-0002](../../Decisions/0002_memory_asset_rename.md)<!--r783790280724--> 가 개명한 이유가 바로
> **한 이름이 두 가지를 가리켜서**였으므로, 여기서 다시 뭉치면 그 목적이 무너진다.
> 대응: [ADR-0002](../../Decisions/0002_memory_asset_rename.md)<!--r783790280724--> · 두 뜻의 구별: [claude_memory_system](../../Reference/claude_memory_system.md)<!--r827585985672-->

# 개발 계획서 — 작업방식 프로필(cross-harness agent profile) 이식 체계 구축

> [!NOTE]
> **작성일**: 2026-07-27
> **작성자**: Claude (Opus 5, 1M context)
> **문서 종류**: 개발 계획서 (implementation_plan) — WP-27[WP-27]<!--r755489042361--> 규칙의 **① 앞 문서화** 단계
> **상태**: 사용자 승인 대기 (WP-3.3[WP-3.3]<!--r842229349227-->)

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **목적** | 이 장치에서 AI 와 일하는 **방식**(규약·스킬·설정·도구연결)을 제3자 장치로 **한 번의 clone + 부트스트랩**으로 이식 가능하게 만든다 |
| **범위** | `ai_agent_skills` repo 안에 SSOT 밖 자산 5종(작업원칙 전문·문서규약·모델/출력스타일·MCP 구성·메모리 운영규칙)을 흡수 |
| **범위 밖** | 프로젝트 소스 코드(triangle_game·md_to_video·supabase2 등), 자격증명, 개인 대화이력·자동메모리 **내용** |
| **핵심 결정 1** | 이 자산의 정식 명칭을 **"작업방식 프로필(agent profile)"** 로 하고, `harness` 는 Claude Code·Codex·Antigravity 를 가리킬 때만 쓴다 |
| **핵심 결정 2** | 규약을 **3층**으로 분리 — 전역 merge-block(요약) / 작업공간 `CLAUDE.md`(전문) / 프로젝트 `CLAUDE.md`(각 repo 소유, 이식 대상 아님) |
| **핵심 결정 3** | 설정은 **파일 복사가 아니라 명령으로 재생성** — 장치 고유 값(`machineID`·`installLocation`) 오염 방지 |
| **신설 파일** | **7개** (`profiles/` 6 · `install/bootstrap_profile.ps1` 1) + `manifest.yaml` 규칙 추가 — *초안의 "memory 2 · profiles 3" 은 §4.2 정정 참조* |
| **단계** | Phase 1(흡수·신설) → Phase 2(루트 `CLAUDE.md` 를 산출물로 전환) → Phase 3(검증·문서화) |
| **되돌리기** | 전량 신설이므로 파일 삭제 + `manifest.yaml` 규칙 제거로 원복. 기존 배포 동작 무변경 |

---

## 1. 문제 제기 — 왜 지금 clone 만으로는 방식이 안 옮겨지는가

`ai_agent_skills` repo 는 스스로를 **SSOT(단일 원본)** 로 선언하고 있고,
스킬·에이전트·명령어·공통 메모리는 실제로 그 선언대로 관리되고 있다.

그런데 README 의 「범위 밖」 절이 **설정 파일 동기화**를 명시적으로 제외했고,
그 결과 "AI 와 일하는 방식"의 상당 부분이 repo 밖 — 즉 **이 장치에만** 남아 있다.

제3자가 지금 repo 를 clone 하고 `install.ps1` 을 돌리면
스킬과 공통 원칙 요약은 얻지만,
**작업 원칙 27개 전문·출력 스타일·모델 선택·MCP 연결·문서 관리 규약은 얻지 못한다.**

이것이 이번 작업이 해결하려는 문제다.

---

## 2. 현재 상태 (2026-07-27 스냅샷)

> WP-21[WP-21]<!--r476959438020--> 규칙에 따른 **스냅샷**이다 — 그날의 사실을 굳혀 둔 기록이므로 **이후 갱신하지 않는다.**
> 현재값이 궁금하면 repo 와 `~/.claude` 를 직접 확인해야 한다.

### 2.1 방식 자산의 소재

| # | 자산 | 실체 | 위치 | SSOT 안 |
|---|------|------|------|:---:|
| A | 공통 작업 원칙(요약) | `memory/common.md` + CLI별 partial 3개 | `ai_agent_skills/memory/` | ✅ |
| B | **작업 원칙 27개 전문** | [WP-3.1]<!--r430401378836-->~[WP-27]<!--r755489042361--> | `0.main_workspace\CLAUDE.md` (git 미추적) | ❌ |
| C | 재사용 스킬 5종 | change-contract, wiki-compile, wiki-consult, pandoc-slide-optimizer, pilot-hello | `ai_agent_skills/skills/` | ✅ |
| D | 서브에이전트·슬래시명령 | `agents/`, `commands/` | `ai_agent_skills/` | ✅ |
| E | 다중 CLI 배포기 | `manifest.yaml` + `install.ps1` + `sync_all.ps1` | `ai_agent_skills/install/` | ✅ |
| F | **모델·출력 스타일** | `opus[1m]`, `outputStyle: Explanatory` | `~\.claude\settings.json`, `.claude\settings.local.json` | ❌ |
| G | **MCP 구성 패턴** | obsidian / mcp-video / filesystem | `~\.claude.json` | ❌ |
| H | **자동 메모리 운영 규칙** | `memory/` 디렉토리 + `MEMORY.md` 인덱스, type 4종 | 하네스 기본 + 관행 | ❌ |
| I | **Dev_Wiki 방법론** | restore/scaffold/sync/staleness 스크립트, layout B | `Dev_Wiki` repo (별도) | △ |
| J | **문서 관리 규약** | `documents/` 하위 계층, 용어 요약표, 변경이력 배치 | B 안에 포함 | ❌ |

**B·F·G·H·J 5종이 이번 작업의 흡수 대상이다.**

### 2.2 이 장치 설정에 박힌 절대경로

| 파일 | 키 | 값 |
|------|----|----|
| `~\.claude\settings.json` | `extraKnownMarketplaces...path` | `<workspace>\ai_agent_skills` |
| `~\.claude\plugins\known_marketplaces.json` | `path`, `installLocation` | 동일 |
| `~\.claude\plugins\installed_plugins.json` | `installPath`, `projectPath` | 동일 |
| `~\.claude.json` | `mcpServers.obsidian.args[2]` | `...\Dev_Wiki\wiki` |
| `~\.claude.json` | `projects[...].mcpServers` | `filesystem`→`md_to_video`, `md_to_video`→conda `python.exe` |

이 5곳은 **복사하면 조용히 깨지는 지점**이며,
따라서 설계 원칙은 "복사 금지, 명령으로 재생성"이 된다.

---

## 3. 용어 정리 — profile 과 harness 를 구분한다

| 용어 | 이 문서에서의 정의 | 소유자 |
|------|-------------------|--------|
| **harness** | 모델 바깥에서 모델을 작동하는 작업자로 만드는 실행 껍데기 — agent loop, 도구 실행기, 컨텍스트 조립, 권한 엔진, 관측 | Claude Code · Codex · Antigravity |
| **profile (작업방식 프로필)** | harness 가 노출한 확장점에 얹는 규약·스킬·설정 묶음 | **사용자(이 repo)** |
| **deployment harness** | profile 을 입력받아 여러 CLI 로 배포·검증·정리하는 실행 골격 | `install.ps1` + `manifest.yaml` |

**전체는 profile, 그 안의 배포기 하나만 harness 다.**

profile 은 3개 harness 에 **동시에 배포**된다.
harness 라면 자기 자신에 배포될 수 없으므로, 이 이식성 자체가 명칭의 근거다.

앞으로 문서·커밋 메시지에서 이 구분을 지킨다. (WP-25[WP-25]<!--r216374281733--> 규칙에 따라 `glossary.md` 등재 대상)

---

## 4. 설계

### 4.1 규약 3층 분리 (핵심 구조)

현재 규약은 두 곳에 서로 다른 밀도로 존재한다 —
전역 `~\.claude\CLAUDE.md` 에는 요약 10여 줄, 작업공간 루트 `CLAUDE.md` 에는 전문 27개.

이 구조 자체는 **옳다.** 전역 파일은 모든 세션에 무조건 로드되므로 커지면 매 세션 비용이 되고,
작업공간 파일은 그 작업공간에서 일할 때만 로드되기 때문이다.

문제는 전문(全文) 쪽이 어느 repo 에도 없다는 것뿐이다.
따라서 **구조는 유지하고, 전문의 원본만 repo 안으로 옮긴다.**

| 층 | 파일 | 배포 대상 | 로드 시점 | 분량 |
|----|------|-----------|-----------|------|
| 1 | `memory/common.md` (기존) | `~\.claude\CLAUDE.md` 등 3개 CLI | **모든 세션** | 요약 — 현행 유지 |
| 2 | `profiles/workspace/CLAUDE.template.md` (**신설**) | 작업공간 루트 `CLAUDE.md` | 그 작업공간 세션 | 전문 27개 |
| 3 | 각 repo 의 `CLAUDE.md` | 해당 repo | 그 repo 세션 | 프로젝트 고유 — **이식 대상 아님** |

### 4.2 신설 파일 목록

```
ai_agent_skills/
├─ profiles/                           ← 신설 디렉토리
│   ├─ README.md                       ← 신설 ①  왜 배포가 아니라 부트스트랩인가 + 이식 제외 목록
│   ├─ workspace/
│   │   └─ CLAUDE.template.md          ← 신설 ②  (B)(J) 작업원칙 27개 중립판
│   ├─ claude/
│   │   ├─ settings.patch.json         ← 신설 ③  (F) model·theme·marketplace
│   │   └─ settings.local.patch.json   ← 신설 ④  (F) outputStyle
│   ├─ mcp/
│   │   └─ servers.yaml                ← 신설 ⑤  (G) MCP 선언 (경로 변수화)
│   └─ memory_policy.md                ← 신설 ⑥  (H) 자동 메모리 운영 규칙
├─ install/
│   └─ bootstrap_profile.ps1           ← 신설 ⑦  (③~⑥ 적용기) — Phase 2
└─ manifest.yaml                       ← 수정   (profiles 규칙 추가)
```

> **[정정 2026-07-27]** 최초 계획의 `memory/doc_conventions.md` 는 **만들지 않았다.**
> 작성 과정에서 문서 배치 규약(WP-3.6[WP-3.6]<!--r465709526470-->·WP-12[WP-12]<!--r778184272634-->·WP-17[WP-17]<!--r615032407641-->·WP-18[WP-18]<!--r490051484420-->·WP-19[WP-19]<!--r687213954525-->)이 이미 `CLAUDE.template.md` 안에 전문으로 들어갔고,
> 따로 두면 같은 규약이 두 곳에 생겨 WP-21[WP-21]<!--r476959438020--> 이 경고하는 드리프트를 **스스로 만드는** 셈이 되기 때문이다.
> 그 자리를 `profiles/README.md`(설계 의도·이식 제외 목록)가 대신한다.
> WP-27[WP-27]<!--r755489042361--> ③ 의 "계획과 결과가 달라졌으면 결과 쪽으로 맞춘다"에 따른 정정이다.

### 4.3 ① `profiles/README.md` — 설계 의도의 정본

`profiles/` 는 **배포되지 않는 유일한 디렉토리**다.
그래서 나중에 읽는 사람이 "왜 여기만 install 대상이 아닌가"를 반드시 묻게 된다.

그 답을 디렉토리 안에 둔다 — 배포와 부트스트랩의 `boundary`, `${REPO_ROOT}`·`${WORKSPACE_ROOT}` 변수 계약,
그리고 **이식하지 않기로 한 것**(권한 목록·자격증명·메모리 내용)과 그 이유.

`common.md` 는 **키우지 않는다.**
전역 merge-block 은 모든 세션에 무조건 로드되므로, 늘리면 매 세션 비용이 된다.
문서 배치 규약은 `CLAUDE.template.md` 안에 이미 전문으로 들어가 있다.

### 4.4 ② `profiles/workspace/CLAUDE.template.md` — 27원칙 중립판

현재 27개 원칙 중 **3개가 프로젝트 고유**라 그대로 이식하면 상대 장치에서 무의미하거나 오작동을 유발한다.

| 원칙 | 현재 문구 | 중립화 문구 | 사유 |
|------|-----------|-------------|------|
| [WP-3.4]<!--r925927900801--> | "`build_runner` 가 필요한지 확인하고 실행 후 성공 여부 확인" | "**코드 생성 도구가 있는 프로젝트라면** 수정 후 재생성이 필요한지 확인하고, 실행했다면 성공 여부를 확인한다" | `build_runner` 는 Dart/Flutter 전용 |
| [WP-16]<!--r120904261970--> | "`dart analyze [변경된_파일]` 형식으로 검사" | "**해당 언어의 정적 분석기**를 **변경된 파일에만** 실행한다 (예: Dart `dart analyze <file>`, Python `ruff check <file>`, TS `tsc --noEmit`)" | 예시로 강등, 원칙은 유지 |
| [WP-3.6]<!--r465709526470--> | "Antigravity CLI 의 아티팩트 렌더링을 위해 `IsArtifact: true` 를 따르되…" | CLI 무관 표현으로 바꾸고, Antigravity 고유 절차는 **부록**으로 분리 | 특정 CLI 종속 |

나머지 24개는 언어·프로젝트 무관하므로 **원문 그대로 이식한다** —
[WP-12]<!--r778184272634--> 문서 갱신, [WP-17]<!--r615032407641--> 용어표, [WP-19]<!--r687213954525--> 머리글 표, [WP-20]<!--r971675815917--> 쉬운 언어, [WP-21]<!--r476959438020--> 수치 SSOT·스냅샷,
[WP-22]<!--r502378883474--> 의미단위 줄바꿈, [WP-23]<!--r901196516176-->~[WP-25]<!--r216374281733--> 참조·약칭·glossary, [WP-26]<!--r217174809785--> 영어 원어, [WP-27]<!--r755489042361--> 문서화→코드→문서화 등.

템플릿에는 프로젝트별로 채울 자리를 명시한다:

```markdown
<!-- PROJECT-SPECIFIC: 아래 부록은 이 작업공간 고유 항목이다. 이식 시 각자 다시 쓴다. -->
## 부록 A — 이 작업공간 고유 규약
- (예: Flutter 프로젝트는 `dart analyze` 사용)
- (예: Antigravity 아티팩트 저장 방식)
```

### 4.5 ③④ 설정 patch 파일 — 덮어쓰지(overwrite) 않고 **병합**한다

전체 `settings.json` 을 복사하면 상대의 기존 설정이 사라진다.
따라서 **바꿔야 할 키만 담은 patch** 를 두고, 부트스트랩이 병합한다.

```jsonc
// profiles/claude/settings.patch.json
{
  "model": "opus[1m]",
  "theme": "dark",
  "extraKnownMarketplaces": {
    "ai-agent-skills": {  // 현 ai-vv-dev
      "source": { "source": "directory", "path": "${REPO_ROOT}" }
    }
  }
}
```

```jsonc
// profiles/claude/settings.local.patch.json  → <workspace>/.claude/settings.local.json
{ "outputStyle": "Explanatory" }
```

`${REPO_ROOT}` 는 부트스트랩이 **실제 clone 경로로 치환**한다.

> **권한(`permissions.allow`) 목록은 이식하지 않는다.**
> 이 장치의 allow 목록에는 실험 과정에서 쌓인 일회성 명령이 다수 포함돼 있어
> 그대로 넘기면 상대 장치에서 **의도치 않은 명령이 무확인 실행**될 수 있다.
> 상대는 빈 목록에서 시작해 `/fewer-permission-prompts` 로 스스로 축적한다.

### 4.6 ⑤ `profiles/mcp/servers.yaml` — 경로를 변수로 선언

```yaml
version: 1
vars:
  workspace: "${WORKSPACE_ROOT}"
servers:
  obsidian:
    scope: user
    optional: true               # Dev_Wiki 미사용 장치에서는 건너뜀
    requires_path: "${workspace}/Dev_Wiki/wiki"
    command: npx
    args: ["-y", "obsidian-mcp", "${workspace}/Dev_Wiki/wiki"]
  mcp-video:
    scope: local
    optional: true
    command: uvx
    args: ["--from", "mcp-video", "mcp-video"]
    env: { PYTHONUTF8: "1", PYTHONIOENCODING: "utf-8" }
```

`requires_path` 가 실재하지 않으면 **건너뛰고 경고만 출력**한다 —
프로젝트 소스를 이식하지 않는 이번 목적상 `Dev_Wiki` 가 없는 장치가 정상 경로이기 때문이다.

`filesystem` 과 `md_to_video` 서버는 프로젝트 소스에 종속되므로 **기본 비활성**으로 둔다.

### 4.7 ⑦ `install/bootstrap_profile.ps1` — 적용기

`install.ps1` 의 설계 철학(멱등·DryRun·Validate·백업)을 그대로 따른다.

| 파라미터 | 동작 |
|----------|------|
| `-WorkspaceRoot <path>` | 필수. 작업공간 루트. `${WORKSPACE_ROOT}` 치환값 |
| `-DryRun` | 변경 없이 계획만 출력 |
| `-SkipMcp` | MCP 등록 건너뜀 |
| `-Validate` | 적용 결과 점검(설정 키 존재·MCP 연결) |

동작 순서:

1. `settings.json` 백업 → `*.bak-pre-aiskills` (`.gitignore` 에 이미 패턴 존재)
2. `settings.patch.json` 을 읽어 **기존 JSON 과 병합**(patch 키만 덮어씀, 나머지 보존)
3. `CLAUDE.template.md` 를 `<WorkspaceRoot>\CLAUDE.md` 에 **merge-block 으로 주입** (아래 4.7-1)
4. `servers.yaml` 순회 → `requires_path` 검사 → `claude mcp add` 호출
5. 실패한 MCP 는 **수동 실행용 명령 문자열을 그대로 출력**(CLI 버전 차이 대비)
6. 마지막에 세션 수동 단계 안내:
   ```
   /plugin marketplace add <REPO_ROOT>
   /plugin install ai-agent-skills  # 현 ai-vv-dev
   ```

> **`~\.claude.json` 을 직접 편집하지 않는다.**
> 그 파일에는 `machineID`·`userID`·`oauthAccount` 등 장치·계정 고유 값이 섞여 있어
> 직접 쓰면 오염 위험이 있다. 반드시 `claude mcp add` 를 경유한다.

### 4.7-1 `CLAUDE.md` 배치 방식 — `.new` 가 아니라 merge-block **[변경 2026-07-27]**

최초 계획은 *"기존 파일이 있으면 덮어쓰지 않고 `.new` 로 저장"* 이었다.
Phase 2 구현 중 이 방식이 **한 번 쓰고 나면 영구히 불편해진다**는 것이 드러났다.

사용자가 부록 A 를 채우는 순간 루트 `CLAUDE.md` 는 템플릿과 영구히 달라진다.
그러면 부트스트랩을 돌릴 때마다 매번 `.new` 가 생겨 수동 비교를 요구하고,
원칙이 개선돼도 자동으로 반영되지 않는다 — **이식은 되지만 유지가 안 되는** 구조다.

이 repo 에는 정확히 이 문제를 푸는 **검증된 패턴이 이미 있다** — `install.ps1` 의 merge-block 이다.
전역 `~/.claude/CLAUDE.md` 가 이미 그렇게 관리되고 있다.

```markdown
<!-- >>> ai_agent_skills profile >>> -->
(작업 원칙 27개 — 템플릿 산출물. 부트스트랩이 매번 이 구간만 통째로 교체한다)
<!-- <<< ai_agent_skills profile <<< -->

## 변경이력          ← 마커 밖: 사용자 소유. 손대지 않는다
## 부록 A            ← 마커 밖: 사용자 소유. 손대지 않는다
```

| | `.new` 방식 (폐기) | merge-block (채택) |
|---|---|---|
| 원칙 개선 반영 | 수동 비교·병합 | **자동** |
| 부록 A 보존 | 수동 | **자동**(마커 밖) |
| 재실행 | 매번 `.new` 생성 | 변경 없으면 skip |

**마커 형식**: 전역 메모리의 `# >>> ai_agent_skills >>>` 와 **일부러 다르게** HTML 주석을 쓴다.
두 파일이 서로 다른 것을 관리하므로 마커가 같으면 혼동되고, HTML 주석은 마크다운 화면에 보이지 않는다.

**최초 배치 시**에는 마커 블록 뒤에 변경이력·부록 A **스켈레톤**을 함께 만든다.
이후 실행은 마커 구간만 건드린다.

> 템플릿(`CLAUDE.template.md`)에서 변경이력·부록 A 절을 **제거**해야 한다 —
> 그 두 절은 마커 **밖**에 있어야 사용자 소유가 되기 때문이다.

### 4.8 `manifest.yaml` 수정

기존 `memory` 규칙(merge-block)은 **건드리지 않는다.**
전역 파일 비대화를 피하기 위해 `doc_conventions.md` 는 merge-block 에 넣지 않고,
`profiles/` 는 배포가 아니라 **부트스트랩 입력**이므로 별도 규칙으로 선언한다.

```yaml
  # [부트스트랩 입력] 배포하지 않고 bootstrap_profile.ps1 이 읽어 각 장치에 적용한다.
  - id: profiles
    src: profiles/
    map: {}                    # ← 빈 map 이 no-op 을 만든다(생략 금지, 아래 근거)
    mode: none
    note: "install.ps1 비대상. bootstrap_profile.ps1 의 입력."
```

**검증 완료 (2026-07-27)** — `install.ps1` 은 이 규칙을 안전하게 무시한다.

근거는 `install.ps1:254` 의 `foreach ($cliName in $rule.map.Keys)` 다.
`map` 이 비어 있으면 이 루프가 **0회** 돌고,
그 안에 있는 `switch ($mode)`(`install.ps1:265`)에 **애초에 도달하지 않는다**.
따라서 `mode` 값이 `none` 이든 무엇이든 파서가 그 값을 알 필요가 없다 — `switch` 에 `default` 절이 없어도 무방하다.

다만 두 가지 제약이 있다.

- **`map: {}` 를 생략하면 안 된다.** 스크립트 상단에 `Set-StrictMode -Version Latest` 가 걸려 있어 없는 속성 접근은 즉시 크래시한다. 실제로 이 스크립트는 같은 위험을 알고 `$rule['granularity']` 처럼 인덱서 접근으로 우회하고 있다(`install.ps1:267` 주석).
- **`mode` 키도 명시해야 한다.** `$mode = [string]$rule.mode`(`install.ps1:252`)가 map 검사보다 앞서 실행되기 때문이다.

---

## 5. 영향받는 연관 코드 (WP-3.1[WP-3.1]<!--r430401378836--> 점검)

| 대상 | 영향 | 조치 |
|------|------|------|
| `install.ps1` | `manifest.yaml` 에 새 `mode` 가 들어가면 파서가 거부할 수 있음 | Phase 1 에서 `mode: none` 지원 여부 선확인 |
| `sync_all.ps1` | 부트스트랩은 사이클에 포함되지 않음 | Phase 3 에서 안내 문구 1줄 추가 검토 |
| `memory/common.md` | 변경 없음 | — |
| `README.md` | 「범위 밖」에 "설정 파일 동기화" 가 남아 사실과 어긋나게 됨 | Phase 3 에서 갱신 **필수** |
| `0.main_workspace\CLAUDE.md` | Phase 2 에서 템플릿 산출물로 전환 | 원문 보존 후 부록 분리 |
| `.gitignore` | `profiles/` 는 추적 대상, `*.bak-pre-aiskills` 는 이미 제외됨 | 변경 불필요 |
| `documents/Analysis/skill_path_portability.md` | 주제 계열은 같으나 범위가 다름(스킬 내부 경로) | **수정하지 않음** — 과거 기록 보존(WP-21[WP-21]<!--r476959438020-->) |
| **`Dev_Wiki` — `decisions/mcp-integration`** | **이번 작업이 이 ADR 의 구현이다** (§5-1) | Phase 2 완료 후 상태 갱신 |
| `Dev_Wiki` — `concepts/typed-manifest` | `mode` 목록에 `none` 이 추가됨 | Phase 3 에서 노트 갱신 |
| `Dev_Wiki` — `concepts/skill-portability` | 이식성 개념이 스킬 → 작업방식 전체로 확장 | Phase 3 에서 관련 노트 연결 |

### 5-1. 기존 ADR 과의 관계 — `decisions/mcp-integration`

위키 조회에서 **이미 존재하는 ADR** 을 발견했다(`status: draft`, 2026-06-19).

> **결정**: "MCP 서버 *선언(declaration)* 은 편입 권장, 경로·비밀 등 장치 종속 값은 분리.
> …**조건부 채택** — 비밀 비커밋·플레이스홀더 치환을 전제."
> **결과**: "구현 착수 전(의사결정 대기). 채택 시 manifest 에 MCP 선언 규칙 + 플레이스홀더 치환 핸들러 추가 필요."

이번 `profiles/mcp/servers.yaml` 은 **그 조건을 그대로 충족하는 구현**이다 —
선언만 SoT, 장치 종속 값은 `${WORKSPACE_ROOT}` 플레이스홀더, 비밀 비커밋.

**다만 한 가지가 ADR 의 상정과 다르다.**

| | ADR 이 상정한 것 | 실제 구현 | 근거 |
|---|---|---|---|
| 구현 위치 | `manifest.yaml` 규칙 + install 핸들러 | 별도 `bootstrap_profile.ps1` | `install.ps1` 은 **파일시스템 배포기**인데, MCP 등록은 **CLI 명령 실행**이다. 게다가 등록 명령이 CLI 마다 다르다(`claude mcp add` / `codex mcp add` / Antigravity 는 JSON 수기) — 배포기에 넣으면 책임이 뒤섞인다 |

또한 ADR 이 지적한 *"현재 명시된 「범위 밖(설정 파일 동기화 제외)」과 충돌"* 은 여전히 유효하다.
→ Phase 3 에서 `README.md` 의 「범위 밖」 절을 갱신해 이 충돌을 해소한다.

---

## 6. 작업 순서

### Phase 1 — 흡수·신설 (설정 변경 없음, 안전)

**Phase 1 완료 (2026-07-27).**

- [x] V1 기준선 확보 (`install.ps1 -DryRun` 사전 캡처) — *파일 추가 전에 잡아야 전후 비교가 성립한다*
- [x] `profiles/README.md` 작성 (계획의 `doc_conventions.md` 대체)
- [x] `profiles/workspace/CLAUDE.template.md` 작성 (27원칙 중립판 + 부록 A 자리)
- [x] `profiles/claude/settings.patch.json`, `settings.local.patch.json` 작성
- [x] `profiles/mcp/servers.yaml` 작성
- [x] `profiles/memory_policy.md` 작성
- [x] `manifest.yaml` 에 `profiles` 규칙 추가 (`map: {}` + `mode: none`)
- [x] V1·V2 검증 통과 (§7)

> 이 단계는 **파일 추가만** 하므로 기존 배포 동작이 바뀌지 않는다 — V1 으로 실증했다.

### Phase 2 — 부트스트랩 구현 및 루트 전환

7. `install/bootstrap_profile.ps1` 작성
8. `-DryRun` 으로 이 장치에서 계획 출력 검토
9. `0.main_workspace\CLAUDE.md` 를 **템플릿 + 부록 구조로 재편**
    → 이때부터 27원칙의 SSOT 는 `CLAUDE.template.md` 가 되고, 루트 파일은 산출물이 된다
    → **이 단계가 드리프트를 막는 핵심**이다. 미루면 두 벌이 갈라진다

### Phase 3 — 검증·문서화 (WP-27[WP-27]<!--r755489042361--> ③ 뒤 문서화)

10. 검증(§7) 수행
11. `README.md` 「범위 밖」·「부트스트랩」 절 갱신
12. `CHANGELOG.md` 항목 추가
13. 같은 디렉토리에 `task.md`(진척) · `walkthrough.md`(결과) 작성
14. `glossary.md` 에 profile/harness 구분 등재 (WP-25[WP-25]<!--r216374281733-->)

---

## 7. 검증 계획

| # | 검증 항목 | 방법 | 통과 기준 |
|---|-----------|------|-----------|
| V1 ✅ | 기존 배포 무영향 | `pwsh install/install.ps1 -DryRun` 을 Phase 1 전후로 실행해 diff | **차이가 `rule 'profiles' (mode=none)` 한 줄뿐**이고, 실제 배포 계획(`junction:`·`copy:`·`merge-block:` 줄)은 완전히 동일 |
| V2 ✅ | manifest 파싱 | `ConvertFrom-Yaml` 로드 | 오류 없음 |
| V3 | 부트스트랩 구문 | `[Parser]::ParseFile` | parse error 0 |
| V4 | 멱등성 | `bootstrap_profile.ps1` **2회 연속** 실행 | 2회차에 변경 0건 |
| V5 | 설정 병합 | 임의 키를 넣은 `settings.json` 에 적용 | **기존 키 보존** + patch 키 반영 |
| V6 | 경로 치환 | `-WorkspaceRoot D:\Temp\pilot -DryRun` | 출력에 `<data>` 문자열 **0회** |
| V7 | MCP 선택적 건너뜀 | `Dev_Wiki` 없는 경로로 실행 | obsidian 건너뜀 + 경고 출력, 실패 아님 |
| V8 | **음성 검증** | 새 세션에서 절대경로 하드코딩을 요청 | AI 가 거부하고 `--input` 인자 제안 |
| V9 | 규약 로드 | 새 세션 첫 응답 | `[제목: 답변-N]` 으로 시작, 말미 용어표 존재 |

**V6 과 V8 이 이번 작업의 실질 판정 기준이다.**
V6 은 이식성을, V8 은 규약이 실제로 AI 행동을 바꾸는지를 본다.

> **완전 검증의 한계**: 실제 제3자 장치가 없으므로 V6·V7 은 이 장치의 임시 경로로 대리 검증한다.
> 진짜 새 장치 검증은 상대가 실행한 뒤 결과를 회수해야 완결된다 — 이 사실을 `walkthrough.md` 에 명시한다.

---

## 8. 되돌릴 근거 (rollback)

| 상황 | 원복 방법 |
|------|-----------|
| Phase 1 중단 | 신설 파일 삭제 + `manifest.yaml` 규칙 제거. 기존 동작 무변경이므로 부작용 없음 |
| Phase 2 부트스트랩 오류 | `settings.json.bak-pre-aiskills` 복원, `claude mcp remove <name>` |
| Phase 2 루트 전환 후회 | 루트 `CLAUDE.md` 는 git 미추적이므로 **전환 전 사본을 `bkup/` 에 보관**한 뒤 진행 |

---

## 9. 미결 사항 (사용자 확인 필요)

> ~~1. `install.ps1` 의 `mode: none` 지원 여부~~ → **2026-07-27 해소.** 빈 `map: {}` 으로 안전한 no-op 이 성립함을 코드로 확인했다(§4.8). Phase 1-1 단계는 불필요해졌다.

1. **Dev_Wiki 방법론(자산 I)의 이식 범위** — 스크립트·골격만 넘길지, 아예 제외할지. 노트 내용은 어느 쪽이든 제외한다.
3. **모델 고정 여부** — `opus[1m]` 을 patch 에 넣으면 상대의 구독 등급에서 사용 불가일 수 있다. 넣되 실패 시 경고만 낼지, 아예 빼고 상대가 `/config` 로 고르게 할지.
4. **`CLAUDE.template.md` 의 언어** — 현행 한국어 유지 여부(상대가 한국어 사용자가 아니면 규약 자체가 안 읽힌다).

---

## 10. 범위 밖 (이번 작업에서 하지 않는 것)

- 프로젝트 소스 repo 이식 (triangle_game·md_to_video·supabase2·firebase_proj·python)
- 자격증명(`.credentials.json`) 및 계정·장치 고유 값
- 개인 대화 이력(`history.jsonl`)·자동 메모리 **내용**(운영 **규칙**만 이식)
- `~\.claude\skills\` 의 hyperframes 계열 — 외부 업스트림 자산이므로 `npx hyperframes skills update` 로 각자 재설치
- Codex·Antigravity 의 설정 파일(`config.toml` 등) 동기화 — 기존 「범위 밖」 유지

---


## 변경이력

- **2026-09-12** — 변경이력 구역을 뒤늦게 열었다(소급 · `v8.211`).
## 용어 요약표 (WP-17[WP-17]<!--r615032407641-->)

| 용어 | 쉬운 설명 |
|------|-----------|
| profile (작업방식 프로필) | harness 에 얹는 규약·스킬·설정 묶음. 이 repo 자산의 정식 명칭 |
| harness | 모델을 실제로 일하게 만드는 바깥 껍데기(도구 실행·반복 루프·권한). Claude Code 자체가 이것 |
| SSOT | Single Source Of Truth — 한 사실의 유일한 원본. 나머지는 링크만 건다 |
| merge-block | `# >>> ... >>>` 마커로 감싼 자동 주입 구역. 마커를 지우면 중복 주입됨 |
| 중립화 | 특정 언어·프로젝트에만 통하는 문구를 일반 표현으로 바꿔 이식 가능하게 만드는 일 |
| patch (설정 패치) | 전체를 덮어쓰지 않고 **바꿀 키만** 담아 병합하는 설정 조각 |
| 멱등(idempotent) | 여러 번 실행해도 결과가 같은 성질. 배포 스크립트의 기본 요건 |
| DryRun | 실제 변경 없이 계획만 출력하는 실행 모드 |
| 음성 검증(negative test) | "되는지"가 아니라 **"금지한 것을 제대로 거절하는지"** 를 보는 시험 |
| 드리프트(drift) | 원본과 사본이 갈라져 서로 어긋난 상태 |
| 스냅샷(snapshot) | 그날의 사실을 굳혀 둔 기록. 날짜를 밝히고 이후 갱신하지 않는다(WP-21[WP-21]<!--r476959438020-->) |
| layout B (Dev_Wiki) | `Dev_Wiki/wiki` 가 정본이고 각 프로젝트 `wiki/` 는 git 제외인 배치 |
