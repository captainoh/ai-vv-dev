---
title: ai_agent_skills 위키
project: ai_agent_skills
type: moc
updated: 2026-07-27
status: draft
---

# ai_agent_skills

Claude Code·Antigravity·Codex **3개 AI CLI의 Skill/Agent/Command/Memory를 단일 Git repo에서 버전관리·동기화**하는 통합 플러그인. 타입형 `manifest.yaml` + `install.ps1` 멱등 배포가 핵심.

> `documents/`·`manifest.yaml`·`install/`을 근거로 컴파일된 Pass A 산출물. **권위 문서는 `typed_manifest_design.md`(rev.17)** — `unified_structure_report.md`(rev.1)는 폐기됨.

## Concepts
- [[concepts/unified-architecture]] — 단일 SoT, 다중 CLI 구조
- [[concepts/typed-manifest]] — `경로+mode+handler+필드정책` 선언
- [[concepts/deployment-modes]] — junction·copy·plugin·merge-block·transform·none, **배포와 적용의 경계**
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
- [[decisions/mcp-integration]] — MCP 서버 편입(조건부 → **2026-07-27 채택·구현**)

## 작업방식 프로필 (2026-07-27 신설)

스킬이 아니라 **작업하는 방식** 자체(작업 원칙 27개·출력 스타일·모델·MCP 구성)를 새 장치로 옮기는 층.
`profiles/` + `install/bootstrap_profile.ps1` 이 담당하며, 배포가 아니라 **적용**(병합·명령 실행)이다.

- 진입: [[guides/install-and-sync]] §2-1 · [[concepts/deployment-modes]] "배포와 적용의 경계"
- **새 장치 인수자용**: repo 루트 `HANDOVER.md` — 사전 준비·검증·문제 해결
  (위키는 layout B 라 clone 직후 비어 있다 → **인수자는 위키를 볼 수 없다**. 그래서 repo 안 문서가 따로 있다)
- 설계: `documents/portability_analysis/workspace_profile_portability/`

## Reference
- [[reference/skills-catalog]] — 보유 스킬 목록(wiki-compile·pandoc-slide-optimizer·pilot-hello)
- [[reference/cli-structure]] — Claude/Antigravity/Codex 경로·포맷
- [[reference/manifest-and-cli-commands]] — 배포·검증 명령
