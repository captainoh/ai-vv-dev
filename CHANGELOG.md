# Changelog

본 저장소의 주요 변경 이력. 최신이 위(규칙 [12]). 버전은 [SemVer](https://semver.org/lang/ko/)를 따른다.

## [Unreleased]
### Added (change-contract 스킬 — 2026-07-19)
- **`skills/change-contract`**: "여기를 고치면 저기도 고쳐야 한다"를 **바꾼 파일에 맞춰** 알려주는 장치.
  `git diff` 로 걸린 규칙만 띄우고 **이미 함께 고친 곳은 접는다**(전부 나열하면 노이즈가 되어 아무도 안 본다).
  - 구성: `SKILL.md`(설치·운영·규칙 작성법) · `scripts/check_change_contract.py`(엔진) · `templates/change_contract.yaml`(빈 템플릿).
  - **엔진에 프로젝트 지식이 없다** — 규칙 파일만 프로젝트에 두면 그대로 이식된다(`--root`·`--contract`). 의존성은 PyYAML + 표준 라이브러리 + git.
  - 심볼 판정은 `git diff -U0` 의 **hunk 헤더**를 함께 읽는다. 함수 *안*의 한 줄만 고쳐도 잡힌다(설정 키 추가가 정확히 그 형태).
  - gitignore 대상 경로(예: layout B 의 `wiki/`)는 git 으로 알 수 없어 **수정 시각으로 추정**하고, 추정임을 출력에 표시한다.
  - 각 항목의 `guard:` 필드 = **가드 승격 대기열**. 비어 있는 항목이 다음에 자동화할 후보(`--all` 로 목록).
  - 배경: md_to_video 에서 "설정 기본값을 엉뚱한 모듈에 두어 GUI 카탈로그가 존재를 모름"이 **두 번** 발생.
    `CLAUDE.md` 에 체크리스트가 있었으나 **읽고도 적용 범위를 오판**했다 → 글이 아니라 도구로 옮김.
  - 최초 도입처: `md_to_video`(엔진 사본 + `documents/change_contract.yaml` + `tests/test_change_contract.py`).
    사본은 원본과 **바이트 동일**이어야 하며 그 저장소의 테스트가 이를 강제한다.
  - 설계 문서: `documents/change_contract/design_and_usage.md` — 도입 배경이 된 실제 사고 3건,
    강제력 3단계(파생 > 가드 > 계약), 내부 동작(hunk 헤더 심볼 판정 · 완료 판정 4상태 · 출력 접기), 한계와 오탐.

### Fixed (Claude 플러그인 로딩 모델 정정 — 2026-06-22, 설계 §10.4.3 rev.17)
- **"스냅샷"→"directory 소스 라이브 로딩" 정정**: `/plugin marketplace add <로컬경로>`는 `~/.claude/settings.json`에 `source: "directory"`로 등록되어 Claude가 **라이브 repo 폴더를 직접 스캔**한다(재검증 근거: 6/20 추가된 `wiki-consult`가 6/14 설치 캐시에 부재함에도 6/22 세션에 로딩). 편집·신규 스킬 반영은 **`/reload-plugins`(또는 새 세션)만으로 충분**하며 `marketplace update`+재설치는 불필요. 새 머신 최초 1회만 `marketplace add`+install 필요(settings.json은 repo 밖이라 git 미동기화).
- **[정정] Claude는 install.ps1 비대상**: skills·agents·commands 모두 플러그인 번들로 로드(junction 미사용). install.ps1은 Claude에 `CLAUDE.md` merge-block만 수행. (README "agents/commands는 install.ps1이 junction 배포" 기술 오류 정정.)
- 정정 반영 파일: `README.md`, `install/sync_all.ps1`, `memory/{common,codex.partial}.md`, 설계 문서 6종(typed_manifest_design rev.17·pilot_verification_report·corrected_structure·claude_structure·multi_cli_concurrent_conflict).

### Added (3개 CLI 동시 사용 충돌 완화책)
- **원클릭 동기화 래퍼 `install/sync_all.ps1`**: install.ps1 배포 → `-Validate` → Claude 후속안내를 한 사이클로 묶음(§1 런타임 버전 스큐 완화). `-Prune` 시 실삭제 전 `-DryRun` 미리보기 자동(§4), 시작 시 CLI 종료 권고 출력(§3 race 완화). `-DryRun`/`-SkipValidate` 지원.
- **메모리 지침 보강**: `memory/codex.partial.md`에 junction(라이브 링크)의 SoT 역오염 경고 + 원본 편집은 repo에서만 + 작업 후 `git status` 확인 규칙 추가(§2). `memory/common.md`에 "다중 CLI 동시 사용" 절 추가 — repo에서만 편집·`sync_all.ps1` 재배포·merge-block 마커 보호·동일 파일 단일 CLI 편집(§5·§6).
- 문서: `README.md` 일상 워크플로에 `sync_all.ps1` 원클릭 동기화 권장 안내 추가.

### Changed (CLI 구조 재조사 반영 — 설계 §12, rev.5)
- **[정정] Codex 에이전트 = TOML**: `agents-as-codex-yaml`(skill/openai.yaml) → **`agents-as-codex-toml`**(`~/.codex/agents/<name>.toml`). 신규 핸들러 `adapters/agent_md_to_codex_toml/handler.ps1`. 구 yaml 어댑터 삭제.
- 문서: `documents/cli_structure_reference/{claude,antigravity,codex}_structure.md` 작성(디스크 실측 + 인터넷 출처).
- 발견: `.agents/skills`가 Antigravity·Codex 공통 경로(통합 후보, §12.3). Codex 스킬 심링크 공식 지원 확인.

### Changed (외부 검토 반영 — 설계 §11, rev.4)
- 2.3 Junction 백업을 타임스탬프(`_backup_yyyyMMdd_HHmmss`)로 변경(다회 실행 시 백업 보존).
- 2.4 transform 자동커밋 폐기 → `generate_only`(생성만, CI diff-check). 규칙 [3.11] 정합.
- 2.5 transform 파생물 DO-NOT-EDIT 경고 헤더 강제(핸들러 계약).
- 2.7 install.ps1 `copy` 모드 + `skill_fm.strip` 추가(Codex fallback).
### Added
- 2.6 `local.config.yaml`(gitignored) 장치별 오버라이드 + `local.config.example.yaml` 템플릿.
- **스킬 이관**: `pandoc-slide-optimizer`(Version 8) — Antigravity `science/skills/pandoc_slide_optimizer`에서 repo로 이관. 스크립트 무변경(이식성 OK), SKILL.md의 **하드코딩 절대경로 제거**(스킬경로→상대, 데이터경로→`<input>`/`<output>` 플레이스홀더), `version: 8.0.0` 추가, 의존성 정정(pandoc/python-pptx optional).
- gemini `local-skills` 플러그인 등록용 `packaging/gemini/plugin.json` + install.ps1 `copy-file` 모드.
- transform 핸들러 `adapters/agent_md_to_codex_yaml/handler.ps1`(agent.md → Codex 스킬, DO-NOT-EDIT 헤더).
- 파일럿 에이전트 `agents/pilot-reviewer.md`.

### Deployed
- 실제 배포 1회 수행: gemini `local-skills/plugin.json` + `skills/pilot-hello` junction + `GEMINI.md`/`CLAUDE.md` merge-block. (codex는 enabled:false로 제외)

## [0.1.0] - 2026-06-13
### Added
- 초기 저장소 스캐폴딩 (설계 문서 `typed_manifest_design.md` rev.2 기반).
- 디렉터리 골격: `skills/`, `agents/`, `commands/`, `memory/`, `adapters/`, `overrides/`, `install/`.
- 타입형 `manifest.yaml` (clis 정의 + junction/merge-block/transform 규칙).
- Claude 플러그인 패키징: `.claude-plugin/plugin.json`, `.claude-plugin/marketplace.json`.
- 배포기 골격: `install/install.ps1`(Windows, Junction), `install/install.sh`(POSIX, symlink).
- `memory/` 공통 코어 + CLI별 partial 조각.
- `.gitignore`(자격증명 제외), `README.md`(부트스트랩 안내).

### Verified (파일럿 검증 — 설계 §10.3)
- Junction 무권한 생성 OK. Codex는 폴더 존재로 스킬 인식(설치기 불필요).
- per-item junction 채택(Codex `.system` 보존). claude는 junction 전면 제외(플러그인이 skills/agents/commands 번들).
- 메모리 경로 정정: `~/.claude/CLAUDE.md`, `~/.gemini/GEMINI.md`, `~/.codex/AGENTS.md`.
- install.ps1 `-Validate` StrictMode 크래시 수정, pilot 스크립트 ASCII 정정.

### Added (pilot)
- `skills/pilot-hello/` (검증용 최소 스킬, frontmatter name/description/version).

### Pending (사용자 환경 CLI 실구동 — 설계 §10.4)
- Antigravity `local-skills` 플러그인 등록(plugin.json) 필요 여부.
- Codex `enabled:true` 배포 후 재시작 → live load + `version` 거부 여부.
- Claude `/plugin marketplace add` 로컬 설치가 clone(스냅샷) vs 라이브 참조인지. → **[해소 2026-06-22] 라이브 참조(`source: directory`) 확정**(§10.4.3 rev.17).
