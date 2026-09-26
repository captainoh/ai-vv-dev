---
type: analysis
updated: 2026-09-15
status: reviewed
tag: t292700184837
---

# 작업 원칙 전문은 CLI 마다 어디까지 닿나 — Claude Code · Codex · Antigravity (2026-09-15 스냅샷)

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **진입점** | [문서 지도](../README.md)<!--r230848911510--> |
| **물음** | Antigravity 에서 본 지침 파일 잘림·비적재가 그 CLI 에만 있는 일인가([Q-263](../Project_Task/completed_571_600/entry_2026-09-26_codex_repo_agents.md)<!--r603105964762-->) |
| **답** | **아니다.** 작업 원칙 전문(54KB)이 온전히 실리는 CLI 는 Claude Code 하나다. Codex 는 전역 요약(4.8KB)만 받고, Antigravity 는 대화형에서 앞 24,000 바이트로 자르며 헤드리스에서는 싣지 않는다 |
| **앞 조사** | [Antigravity 헤드리스](antigravity_context_files.md)<!--r183792140129--> · [Antigravity 대화형](antigravity_interactive_rules.md)<!--r172305371175--> |
| **성격** | **박제** — 2026-09-15 의 측정이다. 이후 갱신하지 않는다(`작업 원칙 WP-21`[WP-21]<!--r476959438020-->) |

---

## 1. 조사 질문

Antigravity 대화형이 작업공간 `GEMINI.md` 를 24,000 바이트에서 자른다는 것을 쟀다.
그 전에 방안을 고르려면 이것이 Antigravity 만의 사정인지부터 알아야 한다.

1. Claude Code 는 같은 크기의 작업공간 `CLAUDE.md` 를 온전히 싣나.
2. Codex 는 작업 원칙을 어느 파일에서 얼마나 받나.

## 2. 방법

### 2.1 파일 크기 (2026-09-15)

| 파일 | 바이트 | 글자 |
|---|--:|--:|
| 작업공간 `CLAUDE.md` | 54,339 | 30,313 |
| 작업공간 `GEMINI.md` | 54,267 | 30,246 |
| 전역 `~/.claude/CLAUDE.md` | 4,240 | — |
| 전역 `~/.codex/AGENTS.md` | 4,806 | 2,601 |
| 전역 `~/.gemini/GEMINI.md` | 5,333 | — |
| 작업공간 `AGENTS.md` | 없음 | — |

세는 규칙 — 바이트는 파일 크기, 글자는 UTF-8 로 읽은 문자열의 길이다.

### 2.2 CLI 별 근거

| CLI · 판 | 무엇을 봤나 |
|---|---|
| Claude Code · VS Code 확장 `2.1.270` | (1) 이 세션의 컨텍스트에 실린 작업공간 `CLAUDE.md` 가 마지막 절(부록 A-3)까지 있는지 (2) `claude.exe` 문자열의 지침 파일 적재 코드와 그 곁의 상수 |
| Codex `0.154.0` | (1) `codex.exe` 에 든 기본 설정 문자열 (2) `~/.codex/sessions/` 의 2026-09-11 세션 기록 5개에서 «AGENTS.md instructions» 블록 (3) `codex exec` 탐지 2판 |
| Antigravity `1.2.3` | 앞 조사 두 문서 |

- Codex 탐지 2판은 답을 얻지 못했다. 첫 시도는 `codex.cmd` 래퍼가 여러 줄 프롬프트를 잃었고, 실행 파일을 직접 부른 두 번째 시도는 사용량 한도(«2026-09-24 10:21 까지»)에 걸렸다.
  그래서 Codex 판정은 기본값 문자열과 과거 세션 기록으로 한다.
- Claude Code 상수는 난독화된 코드의 이름으로 찾았다 — 판이 바뀌면 이름이 달라진다.

## 3. 결과 (2026-09-15 측정)

### 3.1 CLI 별

| CLI | 실리는 것 | 상한 · 탐색 규칙 | 근거 |
|---|---|---|---|
| Claude Code | 작업공간 `CLAUDE.md` **전부** | 4,194,304 바이트(4 MiB)를 넘으면 그 파일을 **건너뛴다**. 40,000 자(또는 컨텍스트의 5%)를 넘으면 경고만 한다 | 컨텍스트에 파일 끝까지 있었다 · 적재 코드의 «skipping … exceeds … byte limit» 곁 상수 |
| Codex | 전역 `~/.codex/AGENTS.md` **만** | 프로젝트 문서 상한 `project_doc_max_bytes = 32768` · 대체 파일 이름 `project_doc_fallback_filenames = []` · 루트 표지 `project_root_markers = [".git"]` · 우선순위 `AGENTS.override.md` → `AGENTS.md` | 세션 5개(작업 폴더: 스크래치 1 · `ai_agent_skills` 3 · 작업공간 루트 1) 모두 지침 블록이 하나(4,868 바이트)이고 전역 파일의 표지만 들었다 |
| Antigravity 대화형 | 작업공간 `GEMINI.md` 앞 24,000 바이트 | 넘는 부분은 `<truncated N bytes>` 로 잘린다 | 앞 조사 |
| Antigravity 헤드리스 | 전역 `~/.gemini/GEMINI.md` 만 | 폴더 규칙을 싣지 않는다 | 앞 조사 |

- Codex 작업공간 루트 세션에서 `WP-32` 문구가 한 번 보였는데, 지침 블록이 아니라 도구로 파일을 읽은 결과(`function_call_output`)였다.
- Codex 세션 기록의 블록 크기는 JSON 이스케이프를 포함한 값이다.

### 3.2 Claude Code 의 기억 파일 상한

| 대상 | 상한 | 이 작업공간 |
|---|---|---|
| `MEMORY.md` 색인 | 200 줄 · 25,000 바이트 | 2,528 바이트 |
| 붙는 기억 파일 하나 | 200 줄 · 4,096 바이트 — 넘으면 «This memory file was truncated» | 가장 큰 것 3,747 바이트 |

### 3.3 skill 예산

| CLI | 관측 |
|---|---|
| Codex | 탐지 판에서 «Skill descriptions were shortened to fit the skills context budget» 경고 |
| Antigravity | 헤드리스 한 판이 «context budget 으로 skill 목록 제외» 라고 답했다 |

## 4. 해석

- **작업 원칙 전문이 온전히 닿는 곳은 Claude Code 하나다.**
  - 근거: Claude Code 의 상한은 4 MiB 라 54KB 파일이 여유 있게 들고, 실제로 끝까지 실렸다.
  - 결과: 작업공간 루트에 전문 한 파일을 두는 배치는 Claude Code 의 규칙에만 맞는다.
- **Codex 는 전문을 받을 경로부터 없다.**
  - 근거: 부트스트랩의 주입 대상이 `CLAUDE.md`·`GEMINI.md` 둘이고, Codex 는 대체 파일 이름이 비어 그 둘을 읽지 않는다.
  - 결과: [SR-09]<!--r950549017240--> 의 검증이 그 두 파일만 견주므로 Codex 가 빠진 것이 드러나지 않았다.
- **Codex 에 `AGENTS.md` 를 두어도 벽이 둘 남는다.**
  - 54KB 는 상한 32,768 바이트를 넘는다.
  - 루트 표지가 `.git` 이라, 저장소 폴더에서 연 세션은 그 위인 작업공간 루트 `AGENTS.md` 를 탐색하지 않을 수 있다.
  - 확신도: 둘 다 추정이다. 기본값 문자열에서 읽었고 실제 동작은 재지 못했다.
- **마커 구간만 37,330 바이트다** — Claude Code 밖의 두 상한(24,000 · 32,768)을 모두 넘는다. 한 CLI 에 맞춘 방안으로는 다른 CLI 가 풀리지 않는다.
- **skill 목록·설명을 예산에 맞춰 줄이는 동작은 두 CLI 에 공통이다** — 지침 잘림과는 다른 축이라 판정하지 않는다.

## 5. 한계

- **Codex 는 직접 탐지하지 못했다** — 사용량 한도 때문이다. 상한을 넘을 때 자르는지 건너뛰는지, 전역 파일에도 상한이 걸리는지는 모른다.
- **Codex 세션 기록은 2026-09-11 의 5개다** — 그 뒤 `~/.codex/AGENTS.md` 는 다시 배포됐다(2026-09-15).
- **Claude Code 의 상위 폴더 탐색은 따로 재지 않았다** — 이 세션은 작업공간을 프로젝트로 열었다.
- **Gemini CLI 는 뺐다** — 이 작업공간은 그 후속인 Antigravity 를 쓴다.

> 이 문서의 **수치는 2026-09-15 의 사실**이다. 이후 갱신하지 않는다(`작업 원칙 WP-21`[WP-21]<!--r476959438020-->).

## 변경이력

- **2026-09-15** — 신설. Claude Code · Codex · Antigravity 의 지침 파일 적재 상한과 실제로 실리는 범위를 견줬다.

## 용어 요약표

| 용어 | 쉬운 설명 |
|------|-----------|
| 작업 원칙 전문 | 부트스트랩이 작업공간 루트 `CLAUDE.md`·`GEMINI.md` 에 넣는 원칙 전체. 전역 파일에는 요약판만 간다 |
| 상한 | CLI 가 지침 파일에서 한 번에 싣는 최대 크기 |
| 건너뛰기 · 잘림 | 상한을 넘을 때 파일 전체를 버리는 것 · 앞부분만 싣는 것 |
| 대체 파일 이름(fallback) | Codex 가 `AGENTS.md` 가 없을 때 대신 찾는 이름 목록. 기본값은 비어 있다 |
| 루트 표지(root marker) | 프로젝트의 꼭대기를 정하는 표시. Codex 기본값은 `.git` |
| 세션 기록(rollout) | Codex 가 세션마다 남기는 기록. 주입된 지침 블록도 들어 있다 |
| skill 예산 | skill 목록·설명에 쓸 수 있는 컨텍스트 분량의 한도 |
| 마커 구간 | 부트스트랩이 `# >>> ai_agent_skills >>>` 사이에 쓰는 작업 원칙 부분 |
