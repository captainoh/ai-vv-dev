<!-- Codex 전용 추가 지침 조각. common.md 뒤에 이어 붙는다(→ ~/AGENTS.md). -->

## Codex 전용

- **저장소 길** — 세션을 열면 그 저장소 루트의 `CLAUDE.md` 를 먼저 연다. 그 저장소의 진입 문서 · 할 일별 안내 · 멈출 자리 · 자주 틀리는 지점이 거기 있다 — Claude 는 그 파일을 저절로 읽지만 이 CLI 는 읽지 않는다.

### 다중 CLI 공존 — junction 주의 (동시사용 충돌분석 §2)
- Codex의 스킬·프롬프트는 ai_agent_skills repo로의 **junction(라이브 링크)** 이다. `~/.codex/skills/...`·`~/.codex/prompts/...` 또는 그 경유 파일을 고치면 **repo 원본(SoT)이 직접 수정**된다.
- 스킬·커맨드 원본 편집은 **반드시 ai_agent_skills repo 안에서** 한다. junction 경로를 통한 우회 편집 금지(다른 CLI의 배포본과 즉시 어긋나고 미커밋 변경이 조용히 누적됨).
- 스킬/커맨드 관련 작업 후에는 `git status` 로 의도치 않은 SoT 변경이 없는지 확인한다(커밋·푸시는 공통 지침대로 AI 가 한다 — 작업 원칙 WP-3.11).
