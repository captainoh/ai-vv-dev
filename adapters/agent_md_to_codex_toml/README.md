# adapter: agent_md_to_codex_toml

Claude 서브에이전트(`agents/<name>.md`) → Codex 커스텀 에이전트(`<name>.toml`) 변환 핸들러.

## 배경 (실측+공식, `documents/Reference/codex_structure.md`)
- Codex 커스텀 에이전트는 **`~/.codex/agents/<name>.toml`**(개인) / `.codex/agents/`(프로젝트), **1파일=1에이전트**.
- 필수 필드: `name`, `description`, **`developer_instructions`**. 선택: `model`, `model_reasoning_effort`, `sandbox_mode`, `mcp_servers`, `skills.config`, `nickname_candidates`.
- ⚠️ 이전 설계의 "agents → Codex skill(openai.yaml)" 매핑은 **오류**였고, 본 TOML 매핑이 정정본이다.

## 변환 규칙
| Claude agent (md) | → | Codex agent (toml) |
|---|---|---|
| frontmatter `name` | → | `name` |
| frontmatter `description` | → | `description` |
| 본문(시스템 지침) | → | `developer_instructions` (multiline) |
| frontmatter `tools` | → | 주석으로 보존(Codex는 도구 화이트리스트 모델이 달라 직접 매핑 안 함) |

## 핸들러 계약 (install.ps1 호출)
- `handler.ps1 -Src <agents_dir> -Dest <~/.codex/agents> -Format toml -RepoRoot <repo>`
- **단방향**(agents/ → 산출물), **생성만**(자동 git 커밋 금지, 개선 2.4), **DO-NOT-EDIT 헤더 강제**(개선 2.5).
- 결정적(같은 입력 → 같은 출력). TOML 문자열 이스케이프 처리 포함.

## 상태
- [x] `handler.ps1` 구현 (결정적, 헤더 삽입, 이스케이프).
- [ ] `handler.sh`(POSIX) 미구현 — install.sh는 부재 시 안전 스킵.
- [ ] Codex 실구동에서 생성된 TOML 인식 검증 — 🔴 **미결**: `/subagents` 목록에 표시되지 않는다.
      결정·검증 상태는 [ADR-0005](../../documents/Decisions/0005_codex_agent_toml.md) 「결과」,
      진행은 `documents/Project_Task.md` 예정 항목이 갖는다.
