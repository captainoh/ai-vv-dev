# 파일럿 검증 보고서: ai_agent_skills 저장소 스캐폴딩 & 배포 파이프라인

- **작성일**: 2026-06-13
- **작성자**: Claude Code (Opus 4.8)
- **대상**: `typed_manifest_design.md` (rev.3) 기반 구현 및 파일럿 검증
- **관련**: `manifest_design_improvements.md`(외부 검토), `corrected_structure_and_maintainability.md`

---

## 1. 수행 내용

### 1.1 저장소 스캐폴딩 (설계 §3 구현)
생성된 골격:
```
ai_agent_skills/
├── .claude-plugin/{plugin.json, marketplace.json}   # Claude 네이티브 패키징
├── skills/pilot-hello/{SKILL.md, scripts/hello.py}  # 파일럿 스킬
├── agents/ commands/ overrides/                      # (README 플레이스홀더)
├── memory/{common, claude.partial, gemini.partial, codex.partial}.md
├── adapters/agent_md_to_codex_yaml/README.md         # transform 핸들러 계약
├── install/{install.ps1, install.sh}                 # 배포기
├── manifest.yaml                                     # 타입형 선언
├── .gitignore  CHANGELOG.md  README.md
```

### 1.2 파일럿 검증 방법
1. **샌드박스 Junction 테스트** (`%TEMP%`): 무권한 junction 생성, `.system` 보존, per-skill vs whole-dir 비교.
2. **`install.ps1 -DryRun`**: 라이브 CLI 경로 대상(변경 없이 계획만), 3개 CLI 활성 시나리오 포함.
3. **`install.ps1 -Validate`**: frontmatter/중복 name/댕글링 점검.
4. **pilot 스크립트 실행**: 경로 비종속·이식성 확인.

---

## 2. 테스트 결과

### 2.1 검증 항목별 결과
| # | 항목 | 결과 | 조치 |
|---|---|---|---|
| 1 | Junction 무권한 생성 | ✅ IsAdmin=False 생성·해석 성공 | 설계 §2.3 확정 |
| 2 | Codex 스킬 인식 모델 | ✅ `~/.codex/skills/<name>/` 폴더 존재로 인식(skill-installer는 다운로더) | `mode: install-codex` 불필요 |
| 3 | Codex `.system` 보존 | ✅ 전체 junction은 `.system` 가림 → **per-item junction** 채택 | manifest `granularity: per-item` |
| 4 | Codex frontmatter 스키마 | ⚠️ skill-creator 규격: `name`/`description`만, "다른 필드 금지" | `version` 거부 여부는 실구동 검증 필요(§4) |
| 5 | Claude 플러그인 번들 범위 | ✅ skills+agents+commands 모두 플러그인 제공 | Claude junction **전면 제외** |
| 6 | 글로벌 메모리 경로 | 🐛→✅ `~/CLAUDE.md`·`~/AGENTS.md` 오매핑 발견 | `~/.claude/CLAUDE.md`·`~/.codex/AGENTS.md`로 정정. gemini=`~/.gemini/GEMINI.md`(실존 4323B) 정확 |
| 7 | 스크립트 이식성 | 🐛→✅ em-dash가 cp949 콘솔서 크래시 | ASCII 정정 |
| 8 | `install.ps1` 안정성 | 🐛→✅ `-Validate` `.Count` & `granularity` 멤버접근 크래시 | `@()` 래핑, 인덱싱 접근으로 수정 |

### 2.2 확정된 배포 매트릭스
| 자산 | Claude | Antigravity(gemini) | Codex |
|---|---|---|---|
| skills | 플러그인(.claude-plugin) | per-item junction | per-item junction(.system 보존) |
| agents | 플러그인 | — (개별 에이전트 없음) | transform → YAML(핸들러 미구현=안전 스킵) |
| commands | 플러그인 | — | junction → `prompts/` |
| memory | merge-block `~/.claude/CLAUDE.md` | merge-block `~/.gemini/GEMINI.md` | merge-block `~/.codex/AGENTS.md` |

### 2.3 최종 DryRun 출력 (3개 CLI 활성, 크래시 없음)
```
rule 'skills'  : .gemini/.../local-skills/skills/pilot-hello -> repo/skills/pilot-hello
                 .codex/skills/pilot-hello -> repo/skills/pilot-hello
rule 'commands': .codex/prompts -> repo/commands
rule 'agents-as-codex-yaml' (transform): 핸들러 미구현 → 안전 스킵
rule 'memory'  : .claude/CLAUDE.md / .codex/AGENTS.md / .gemini/GEMINI.md (merge-block)
```

---

## 3. 앞으로 해야 할 일

### 3.1 CLI 실구동 검증 (사용자 환경 필요 — 설계 §10.4)
- [ ] **Antigravity**: `plugins/local-skills/`가 `plugin.json` 없이 로드되는지. 안 되면 install이 `local-skills/plugin.json` 생성하도록 보강.
- [ ] **Codex**: `enabled:true` 배포 → 재시작 → `pilot-hello` 인식 및 `version` frontmatter 거부 여부.
- [ ] **Claude**: `/plugin marketplace add <로컬경로>` 설치가 clone(스냅샷) vs 라이브 참조인지.

### 3.2 구현 잔여 (옵션)
- [x] gemini `local-skills/plugin.json` 패키징(`packaging/gemini/plugin.json` + copy-file 모드). **배포 검증 완료.**
- [x] `adapters/agent_md_to_codex_yaml/handler.ps1` 구현(agent.md → Codex 스킬, DO-NOT-EDIT 헤더). **변환 검증 완료.**
- [x] **실제 배포 1회 수행**: gemini plugin.json + skill junction + GEMINI/CLAUDE merge-block(파일시스템 검증 완료).
- [ ] CI(GitHub Actions): frontmatter 스키마 + lint + `install.ps1 -DryRun`.

### 3.3 외부 검토(`manifest_design_improvements.md`) 반영 후보
- [ ] **2.3** Junction 백업을 고정 접미사 → **타임스탬프**(`_backup_yyyyMMdd_HHmmss`)로(다회 실행 시 백업 덮어쓰기 방지).
- [ ] **2.4** transform `commit_output` **자동 커밋 폐기**(working dir 오염·임의 커밋 방지, 규칙 [3.11] 정합) → 산출물 생성만, CI에서 diff-check.
- [ ] **2.5** transform 파생물 상단에 **DO-NOT-EDIT 경고 헤더** 강제 삽입.
- [ ] **2.6** gitignored **로컬 오버라이드 설정**(`local.config.yaml`)로 장치별 `enabled`/root 분리(공유 manifest 오염 방지).
- [ ] **2.7** Codex **fallback 시나리오**(junction 실패 시 `copy`+`skill_fm.strip`) manifest에 명문화.
- [x] **2.1**(Claude 패키징/junction 모순), **2.2**(gemini 경로)는 rev.3 파일럿에서 **이미 해소**.

---

## 4. 알려진 리스크
- Codex `version` frontmatter 거부 가능성(미검증) → 거부 시 §3.3-2.7 fallback 적용.
- Antigravity local-skills 로드는 plugin.json 의존 가능성(미검증).
- Claude 플러그인 설치 방식(스냅샷 vs 라이브)에 따라 편집 즉시성 차이.
