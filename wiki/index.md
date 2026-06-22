---
title: ai_agent_skills 위키
project: ai_agent_skills
type: moc
updated: 2026-06-22
status: draft
---

# ai_agent_skills

Claude Code·Antigravity·Codex **3개 AI CLI의 Skill/Agent/Command/Memory를 단일 Git repo에서 버전관리·동기화**하는 통합 플러그인. 타입형 `manifest.yaml` + `install.ps1` 멱등 배포가 핵심.

> `documents/`·`manifest.yaml`·`install/`을 근거로 컴파일된 Pass A 산출물. **권위 문서는 `typed_manifest_design.md`(rev.17)** — `unified_structure_report.md`(rev.1)는 폐기됨.

## Concepts
- [[concepts/unified-architecture]] — 단일 SoT, 다중 CLI 구조
- [[concepts/typed-manifest]] — `경로+mode+handler+필드정책` 선언
- [[concepts/deployment-modes]] — junction·copy·plugin·merge-block·transform
- [[concepts/multi-cli-mapping]] — CLI별 경로·frontmatter·에이전트 포맷 차이
- [[concepts/skill-portability]] — 절대경로 제거·entry point
- [[concepts/memory-sharing-isolation]] — 팀 공유 시 메모리·휘발성 context 격리·오염 분석

## Guides
- [[guides/install-and-sync]] — install.ps1(DryRun/Validate/Prune)·sync_all·CLI별 후속
- [[guides/register-skill]] — 새 스킬 추가·배포

## Decisions
- [[decisions/unified-git-repo]] — 방식2(단일 SoT) 채택
- [[decisions/multi-cli-concurrent-conflict]] — 동시 사용 버전 스큐 완화
- [[decisions/stale-cleanup-prune]] — `install.ps1 -Prune` 도입
- [[decisions/mcp-integration]] — MCP 서버 편입(조건부)

## Reference
- [[reference/skills-catalog]] — 보유 스킬 목록(wiki-compile·pandoc-slide-optimizer·pilot-hello)
- [[reference/cli-structure]] — Claude/Antigravity/Codex 경로·포맷
- [[reference/manifest-and-cli-commands]] — 배포·검증 명령
