---
type: analysis
updated: 2026-06-22
status: reviewed
tag: t804989551788
---

# 분석 보고서: AI CLI 통합 Skill/Agent Git 저장소 구조 및 유지보수성 (정정·보강판)

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **진입점** | [문서 지도](../README.md)<!--r230848911510--> — 어느 문서가 어디 있나 |
| **성격** | **박제** — 2026-06-22 의 사실이다. 고치지 않는다(작업 원칙 [WP-21]<!--r476959438020-->) |

- **작성일**: 2026-06-13 / **갱신일**: 2026-06-22
- **작성자**: Claude Code (Opus 4.8)
- **비고**: 동일 디렉터리의 `unified_structure_report.md`(Antigravity 작성)의 사실관계 오류를 디스크 실측으로 정정·보강한 문서입니다. 최신본이 본 문서이며, 기존 보고서는 참조용으로 유지합니다.
- **[갱신 2026-06-22]** §3의 Claude 동기화 모델을 "스냅샷"→"directory 소스 라이브 로딩"으로 정정(재검증 근거: `typed_manifest_design.md` §10.4.3 rev.17).

---

## 1. 핵심 정정: 각 CLI의 실제 로드 메커니즘 (디스크 실측 기준)

기존 보고서는 Claude Code가 `.clauderules`를 사용한다고 기술했으나 **사실이 아닙니다.** 본 장치(`win32`)의 실제 디렉터리를 확인한 결과는 다음과 같습니다.

| 항목 | Claude Code (`~/.claude/`) | Antigravity CLI (`~/.gemini/`) | Codex (`~/.codex/`) |
|---|---|---|---|
| **Skill** | `~/.claude/skills/<name>/SKILL.md` | `~/.gemini/config/plugins/<plugin>/skills/<name>/SKILL.md` | **네이티브 skill 개념 없음** |
| Skill 포맷 | YAML frontmatter(`name`,`description`) + MD + `scripts/` | **동일 포맷** + `scripts/`·`references/`·`docs/` | custom prompt(`~/.codex/prompts/*.md`) 또는 MCP로 대체 |
| **Agent/서브에이전트** | `~/.claude/agents/<name>.md` | 플러그인 단위 | persona는 `AGENTS.md`에 기술 |
| 메모리/룰 | `CLAUDE.md` (project/global) | `GEMINI.md` | `AGENTS.md` (project/global) |
| 설정 | `~/.claude/settings.json` | gemini config | `~/.codex/config.toml` |

> **가장 중요한 발견**: Claude Code와 Antigravity는 **둘 다 Agent Skills 표준(`SKILL.md` + frontmatter + `scripts/`)을 채택**하여 사실상 동일 포맷이다. 즉 *하나의 `SKILL.md` 원본으로 두 CLI를 동시에 커버*할 수 있고 **차이는 "로드 경로"뿐**이다. Codex만 skill 1급 객체가 없어 별도 어댑터가 필요하다.

이 사실은 기존 보고서가 제안한 "CLI마다 별도 메타파일(`.clauderules`, `codex_prompt.txt`)을 둔다"는 설계를 크게 단순화시킨다. (Claude/Antigravity는 분기 불필요)

추가로 현재 `AI_Tools/skill_v8_backup/SKILL_v8.md:18`에는 `C:/Users/<user>/...`(스킬 경로)와 `<data>/...`(데이터 경로)가 **이중으로 하드코딩**되어 있어 이식성이 사실상 0이다. 이것이 동기화의 최대 걸림돌이다.

---

## 2. 제안 저장소 구조

```text
ai-agent-skills/                          # Git repo (동기화 폴더 밖, 예: C:\dev\)
├── skills/
│   └── pandoc_slide_optimizer/
│       ├── SKILL.md                      # ★ Claude Code + Antigravity 공용 원본
│       ├── scripts/optimize_slides.py    # ★ 단일 엔진 (경로 비종속)
│       ├── references/ · docs/
│       └── pyproject.toml                # (옵션) entry-point 등록용
├── agents/
│   └── slide-reviewer.md                 # Claude Code 서브에이전트 정의
├── adapters/
│   └── codex/pandoc_slide_optimizer.md   # Codex custom prompt = 스크립트 호출 래퍼
├── shared/persona.md                     # 공통 룰/페르소나 조각 (CLAUDE/GEMINI/AGENTS 주입)
├── install/{install.ps1, install.sh}     # 배포기 (경로 자동치환)
├── manifest.yaml                         # "무엇을 → 어디로" 선언적 매핑
├── .gitignore                            # 자격증명 제외 (.credentials.json, auth.json)
└── README.md / CHANGELOG.md
```

핵심은 `manifest.yaml`로 **"원본 → 각 CLI 대상 경로"를 선언적으로 기술**하고, 설치기가 이를 읽어 idempotent하게 링크/생성하는 것이다. 신규 CLI 추가 시 manifest 1줄 + (필요 시) adapter만 추가하면 된다.

---

## 3. 장치 간 동기화 전략 (정정·보강)

> ⚠️ **[정정 2026-06-14]** 아래 "Junction(Claude/Antigravity) 즉시 반영"은 실구동 검증으로 **CLI별로 갈라졌습니다.** 최신·권위 기술은 `typed_manifest_design.md` §5.2/§10.3 및 `pilot_verification_report.md` §0 참조.
> - **Codex** = per-item junction → **기존 스킬 *내용* 편집만 즉시 반영**(신규 스킬은 install 필요).
> - **Antigravity(gemini)** = **copy**(Go 스캐너가 symlink 디렉터리 미추적) → 항상 `install.ps1` 재배포 필요.
> - **Claude** = **플러그인 패키징(directory 소스 라이브 로딩 — [재정정 2026-06-22])** → 편집/신규는 `/reload-plugins`(또는 새 세션)로 반영, 재설치 불필요. ~~스냅샷~~은 오류였음. `~/.claude/skills` junction은 사용 안 함. 최초 1회만 `/plugin marketplace add`+install.

**Single Source of Truth = repo.** 글로벌 폴더는 절대 직접 편집하지 않는다(드리프트 방지). 배포 모드:

- **junction** (Codex `~/.codex/skills`·`prompts`) → 기존 내용 편집 즉시 반영. 디렉터리 Junction은 **관리자 권한 불필요**(SymbolicLink는 관리자 필요로 열위).
- **copy** (Antigravity `plugins/local-skills/skills`) → 실폴더 복사. 편집 반영은 재배포 필요.
- **플러그인** (Claude, `.claude-plugin`) → 마켓플레이스 설치(**directory 소스 = 라이브 로딩**; `/reload-plugins`로 편집/신규 반영, 재설치 불필요 — [정정 2026-06-22]).
- **merge-block / transform** (`CLAUDE.md`/`GEMINI.md`/`AGENTS.md` 병합, agent→Codex TOML) → 단일파일 공존·포맷 변환.

신규 장치 절차: `git clone` → `install.ps1` 실행 → `$env:USERPROFILE` 감지해 junction/copy/merge/transform 배포. **`SKILL.md` 내부를 수정할 필요 없음**(경로는 entry-point 또는 상대경로로 이미 격리).

⚠️ 주의: Junction은 OneDrive 등 클라우드 동기화 폴더와 충돌하므로 **repo는 동기화 폴더 밖**(예: `C:\dev\ai-agent-skills`)에 두고 Git remote로만 동기화한다.

---

## 4. 유지보수성 평가 (8개 축)

| 축 | 설계 대응 | 평가 |
|---|---|---|
| Single Source of Truth | 엔진 코드·SKILL.md 각 1벌 | ★★★ |
| 포맷 분기 최소화 | Claude/Antigravity 공용, Codex만 어댑터 | ★★★ |
| **경로 이식성** | 절대경로 제거 → pyproject entry-point or 상대경로 | ★★☆ (현재 미흡, 1순위 수정) |
| 선언적 배포 | manifest.yaml 기반 idempotent 설치기 | ★★★ |
| 버전관리 | semver 태그 + frontmatter `version` + CHANGELOG | ★★★ |
| 자동 검증(CI) | frontmatter 스키마 검사, py lint, 설치 dry-run | ★★☆ |
| 비밀정보 격리 | `.gitignore`로 credentials 제외 | ★★★ (필수) |
| 드리프트 방지 | 글로벌 직접편집 금지, 링크 기반 단일 실체 | ★★★ |

---

## 5. 위험 요소 / 한계

1. **Codex의 skill 부재** — custom prompt 래퍼보다 **MCP 서버로 노출**하는 편이 장기적으로 견고할 수 있음(대안 검토 권장).
2. **Antigravity 워크스페이스-로컬 skill 로드 지원 여부 불확실** → 글로벌 `plugins/` 경로 Junction이 가장 안전.
3. **데이터 경로(`<data>/...`)는 스킬이 아니라 런타임 인자** → `SKILL.md` 예시에서 제거하고 `--input`/`--output`을 호출 시점에 받도록 명시.

---

## 6. 권장 진행 순서

1. `SKILL_v8.md` 절대경로 제거(entry-point 또는 상대경로) — 이식성 1순위.
2. repo 스캐폴딩(`skills/`, `manifest.yaml`, `install.ps1`).
3. 1개 스킬로 Claude Code + Antigravity 동시 Junction 검증.
4. Codex 어댑터(또는 MCP) 추가.
5. CI(frontmatter 스키마 + lint + dry-run) 도입.

## 변경이력

- **2026-09-11** — 변경이력 구역을 뒤늦게 열었다(소급 · `v8.210`).
