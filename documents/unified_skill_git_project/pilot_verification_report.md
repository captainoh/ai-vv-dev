# 파일럿 검증 보고서: ai_agent_skills 저장소 스캐폴딩 & 배포 파이프라인

- **작성일**: 2026-06-13 / **갱신일**: 2026-06-22
- **작성자**: Claude Code (Opus 4.8)
- **대상**: `typed_manifest_design.md` (rev.9) 기반 구현 및 실구동 검증
- **관련**: `manifest_design_improvements.md`(외부 검토), `corrected_structure_and_maintainability.md`
- **구성**: **§0 = 실구동 검증 최종 결과(2026-06-14, 최신)**. §1~4는 초기 파일럿(rev.3, 2026-06-13) 기록으로 보존.

---

## 0. 실구동 검증 최종 결과 (2026-06-14, rev.7~9)

> **결론: 3개 CLI(Claude·Antigravity·Codex) 실구동 검증 전부 PASS.** `~/.agents/skills` 단일 경로 통합 후보만 **기각**(Antigravity 미스캔). 파일시스템 계층(§10.3)에 더해 **런타임 로더 인식까지 확정**.
>
> **[정정 2026-06-22]** 아래 ③ 및 0.1 표의 "Claude=스냅샷, 즉시반영 ✗" 기술은 **오류**로 정정함. Claude 로컬 마켓플레이스는 **`directory` 소스 라이브 로딩**이라 신규/편집이 `/reload-plugins`(또는 새 세션)로 반영되며 재설치 불필요. 근거·상세는 `typed_manifest_design.md` §10.4.3(rev.17) 참조.

### 0.1 CLI별 최종 검증 결과
| CLI | skills 배포 방식 | 런타임 인식 | 즉시반영 | 판정 | 근거(설계) |
|---|---|---|---|---|---|
| **Codex** | per-item **junction** (`~/.codex/skills`) | ✅ 인식 + 인사메시지 + `version` 키 수용 | ✅ | **PASS** | §10.4.1 |
| **Antigravity** | per-item **copy** (`local-skills/skills`) | ✅ 스킬 2개 인식 | ✗(재배포 필요) | **PASS** | §10.4.2 |
| **Claude** | **플러그인**(.claude-plugin, **directory 소스**) | ✅ 설치+`pilot-hello` 실행 | ✅(reload 반영 — [정정 06-22]) | **PASS** | §10.4.3 |

### 0.2 항목별 상세

**① Codex live load (§10.4.1) — PASS**
- 재시작 후 `pilot-hello`·`pandoc-slide-optimizer` 인식, `scripts/hello.py` 인사메시지 출력.
- **`version` frontmatter 수용**(거부 없음) → `skill_fm: passthrough` 유지, `strip` fallback 불필요.
- 파일시스템 사전검증(§10.4.0): junction·`.system` 보존·transform TOML 결정성(재생성 IDENTICAL)·merge-block 멱등 전부 정상.

**② Antigravity 스킬 인식 (§10.4.2) — 원인분석 → 조치 → PASS**
- 1차 미인식. 정상 플러그인(science·android-cli)과 비교 → **원인=Antigravity(Go) 스캐너가 symlink 디렉터리 미추적**(Codex의 symlink 공식지원과 대비).
- 조치: manifest `skills` 규칙을 `skills-codex`(junction)/`skills-gemini`(**copy**)로 분리 → gemini만 실폴더 복사.
- 재시작 후 2개 스킬 인식 PASS → **원인 확정**(`installed_version.json` 불필요).
- trade-off: copy라 즉시반영 안 됨 → repo 편집 후 `install.ps1` 재실행 필요.

**③ Claude 플러그인 설치 (§10.4.3) — 원인분석 → 정정 → PASS**
- 1차 설치 실패: `marketplace.json` 플러그인 `source` 타입 **무효(`"git"`)**. 지원 타입은 상대경로/`github`/`url`/`git-subdir`/`npm`.
- 정정: repo 루트=플러그인 루트이므로 **`source: "./"`**(자기참조). 재설치 성공, `pilot-hello` 실행 확인.
- **로딩 모델 [정정 2026-06-22]**: 로컬 마켓플레이스 추가 = `~/.claude/settings.json`에 **`source: "directory"`** 로 등록 → Claude가 **라이브 repo 폴더 직접 스캔**(`cache/<ver>/`의 1회 복사본은 미사용). 편집·신규는 `/reload-plugins`(또는 새 세션)로 반영, 재설치 불필요. 근거: 6/20 추가 `wiki-consult`(v0.2.0)가 6/14 캐시(v0.1.0, 폴더 부재)에도 불구하고 6/22 세션 로딩(§10.4.3 rev.17). (옛 "스냅샷 확정"은 `github` 소스 동작의 오일반화.)

**④ `~/.agents/skills` 통합 후보 (§12.3.1) — 검증 → 기각**
- `pilot-agent`를 `~/.agents/skills`에만 격리 배치(실폴더 copy) 후 실구동:
  | CLI | `.agents`에서 인식 | 판정 |
  |---|---|---|
  | Codex | ✅ | PASS — `~/.agents/skills` 스캔 |
  | Antigravity | ❌ (local-skills 복사 후에야 인식) | FAIL — `.agents` 미스캔 |
- **결론**: 두 CLI 공유 전제 불성립 → **단일 경로 통합 기각**, 개별 경로(codex junction + gemini copy) 확정 유지.
- 정리: pilot-agent를 4개 위치(repo SoT/`.agents`/codex junction/local-skills) **전부 제거**(codex junction은 링크만 제거해 SoT 보존), 잔존 스킬 무손상·검증 통과.

### 0.3 검증 과정에서 수정한 실코드
| 파일 | 수정 | 사유 |
|---|---|---|
| `manifest.yaml` | `skills` → `skills-codex`(junction)/`skills-gemini`(copy) 분리 | Antigravity symlink 미추적(②) |
| `install.ps1` | copy 시 기존 reparse point(junction) **링크만 제거 후 복사** | SoT 역유입 방지(copy 첫 실행서 발견) |
| `install.ps1` | copy 모드 `$stripKeys.Count` **`$null` 가드**(`@()` 래핑+`-and`) | 빈 배열 함수반환 시 StrictMode 크래시 |
| `.claude-plugin/marketplace.json` | plugin `source` `"git"`(무효) → **`"./"`** | Claude 미지원 타입(③) |
| `install.ps1` | **`-Prune` 옵션 추가**(stale 배포물 정리) | 삭제·개명 미정리 이슈(`subagent_review_stale_cleanup_issue.md`) 대응 |

### 0.4 최종 배포 매트릭스 (실구동 확정)
| 자산 | Claude | Antigravity(gemini) | Codex |
|---|---|---|---|
| skills | 플러그인(.claude-plugin) | **per-item copy**(symlink 미추적) | per-item junction(`~/.codex/skills`, `.system` 보존) |
| agents | 플러그인 | — (subagent 동적) | **transform → TOML** `~/.codex/agents/<name>.toml` |
| commands | 플러그인 | — | junction → `~/.codex/prompts` |
| memory | merge-block `~/.claude/CLAUDE.md` | merge-block `~/.gemini/GEMINI.md` | merge-block `~/.codex/AGENTS.md` |

### 0.5 잔여 과제
- [~] **Codex `agents/*.toml` 실로드**(§10.4.4-목적 A) — **부분 2026-06-14**: 변환·배포는 완료(TOML 파싱·필수3필드·멀티라인 보존·재생성 IDENTICAL, `~/.codex/agents/pilot-reviewer.toml` 디스크 배치 확인). **단 Codex `/subagents` 명령엔 미표시** → 현재는 `Get-ChildItem "$env:USERPROFILE\.codex\agents" -Filter "*.toml"`로만 확인. `/subagents` 노출 원인은 미진단(트랙2 보류, 설계 §10.4.5).
- [ ] **Antigravity 워크스페이스 `AGENTS.md`** 적용 검증(§12.5 비고).
- [ ] **CI(GitHub Actions)**: frontmatter 스키마 + 스크립트 lint + `install.ps1 -DryRun` + transform diff-check.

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

### 3.1 CLI 실구동 검증 (사용자 환경 필요 — 설계 §10.4) → **전부 완료, §0 참조**
- [x] **Antigravity**: 미인식 원인=symlink 미추적 → copy 전환 후 **PASS**(§0.2-②).
- [x] **Codex**: 재시작 → `pilot-hello` 인식 + `version` 키 **수용**(거부 없음) **PASS**(§0.2-①).
- [x] **Claude**: `source` 정정 후 설치·실행 **PASS**. ~~로컬 추가=스냅샷~~ → **directory 소스 라이브 로딩**으로 정정(2026-06-22, §0.2-③).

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

## 4. 알려진 리스크 → **대부분 해소(§0)**
- ~~Codex `version` frontmatter 거부 가능성~~ → **해소**: 실구동서 수용 확인(§0.2-①).
- ~~Antigravity local-skills 로드 plugin.json 의존~~ → **재정의**: plugin.json은 배치하되, 핵심 이슈는 **symlink 미추적**이었고 copy로 해결(§0.2-②).
- ~~Claude 플러그인 설치 = 스냅샷, 편집 즉시성 없음~~ → **[정정 2026-06-22] directory 소스 라이브 로딩**: 편집/신규는 `/reload-plugins`(또는 새 세션)로 반영, 재설치 불필요(§0.2-③). 새 머신 최초 1회 `marketplace add`+install만 필요.
- (잔여) Codex `agents/*.toml` 실로드·Antigravity 워크스페이스 `AGENTS.md`는 미검증(§0.5).
