---
type: analysis
updated: 2026-06-22
status: reviewed
tag: t740233435815
---

> 🔴 **경로 노후 (2026-07-30 · 범위 한정 2026-07-30)** — 본문의 **`memory/common.md`·`memory/codex.partial.md`**
> 는 **`directives/common.md`·`directives/codex.partial.md`** 로 개명됐다(**repo 자산**).
> 자동 메모리(`~/.claude/.../memory/`)와 `profiles/memory_policy.md` 는 **개명 대상이 아니다** — 지금도 그 이름이다.
> 본문은 **그때의 사실이므로 고치지 않는다**([체계 §6.3]<!--r667619027834--> (b)).
> 대응: [ADR-0002](../Decisions/0002_memory_asset_rename.md)<!--r783790280724-->

# 분석: Antigravity · Claude Code · Codex 동시 사용 시 충돌 지점

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **진입점** | [문서 지도](../README.md)<!--r230848911510--> — 어느 문서가 어디 있나 |
| **성격** | **박제** — 2026-06-22 의 사실이다. 고치지 않는다(작업 원칙 [WP-21]<!--r476959438020-->) |

- **작성일**: 2026-06-18 / **갱신일**: 2026-06-22
- **작성자**: Claude Code (Opus 4.8)
- **[갱신 2026-06-22]** §1·§2의 Claude "plugin 캐시 스냅샷 → marketplace update+재설치" 기술을 **"directory 소스 라이브 로딩 → `/reload-plugins`(재설치 불필요)"**로 정정(근거: `typed_manifest_design.md` §10.4.3 rev.17). 버전 스큐 분석의 골자(편집 후 각 CLI가 갱신 전까지 옛 상태 실행)는 유지되나, Claude의 갱신 비용이 "재설치"→"reload"로 낮아짐.
- **대상**: `ai_agent_skills` repo (`manifest.yaml`, `install/install.ps1`, `documents/SDD/010_SDD_deploy.md`, `README.md`, `local.config.yaml`)
- **질문**: 세 AI CLI를 동시에 함께 운영할 때 충돌이 발생할 수 있는 부분이 있는가?
- **연계**: 본 분석의 완화책 구현은 §7과 `CHANGELOG.md [Unreleased]` 참조.

---

## 0. 요약

정적(static) 파일 충돌은 설계가 이미 대부분 차단해 두었다(글로벌 루트·스킬 경로·메모리 파일이 CLI별로 분리됨). 실제 위험은 **세 CLI를 동시에 쓸 때 생기는 런타임 불일치·경쟁(race)·SoT 역오염**에 집중된다.

---

## 1. 설계가 이미 막아둔 충돌 (안심 구간)

| 자원 | Claude | Antigravity | Codex | 충돌? |
|---|---|---|---|---|
| 글로벌 루트 | `~/.claude` | `~/.gemini/.../local-skills` | `~/.codex` | 분리됨 ✅ |
| 스킬 배포 | plugin (directory 소스 라이브) | 실폴더 copy | per-item junction | 경로 분리 ✅ |
| 메모리 파일 | `CLAUDE.md` | `GEMINI.md` | `AGENTS.md` | 파일 분리 ✅ |
| 외부 science 스킬 | — | `science/`(별도 폴더) | — | local-skills와 격리 ✅ |

- Claude는 plugin으로만 로드하고 `install.ps1`이 `claude + junction → skip`을 강제(중복 로드 차단, `install.ps1` rule 적용 루프).
- Codex는 **per-item junction**이라 `~/.codex/skills/.system`(시스템 스킬)을 덮지 않는다(cover).
- copy 모드는 dest가 링크면 **링크만 삭제 후 복사**해 SoT 역유입을 막는다(`Invoke-CopyItemDir`).

→ "세 CLI가 같은 파일을 동시에 덮어써서 깨지는" 류의 충돌은 구조적으로 거의 없다. 진짜 문제는 아래.

---

## 2. (핵심) 런타임 버전 스큐 — 같은 스킬, CLI마다 다른 버전

세 CLI의 반영 모델이 근본적으로 다르다.

| CLI | 모델 | 편집 즉시 반영? |
|---|---|---|
| Codex | junction = **라이브 참조(SoT 직결)** | ✅ 즉시(세션 중) |
| Antigravity | 실폴더 **copy 스냅샷** | ❌ install 재실행 필요 |
| Claude | plugin **directory 소스 라이브** ([정정 06-22]) | △ `/reload-plugins`(또는 새 세션) 필요 — 재설치 불필요 |

**충돌 양상**: repo에서 스킬 하나를 수정하면 그 순간 **Codex는 새 버전, Claude·Antigravity는 (각자 reload/install 전까지) 옛 버전**을 동시에 실행한다. 세 CLI 병행 작업에서 "같은 스킬인데 결과가 다른" 비결정성이 발생한다. 설계 §5.2도 "재시작/reload 없는 즉시 반영은 Codex 한정"으로 인정하나, **동시 사용 관점에서 가장 빈번한 실질 충돌**이다. (단 Claude의 갱신 비용은 "재설치"가 아니라 `/reload-plugins` 한 번이다.)

- **완화**: 스킬 편집 후 Antigravity는 install 재배포, Claude는 `/reload-plugins`(재설치 불필요)로 한 사이클에 묶기. `SKILL.md`의 `version:`을 올려 어느 CLI가 구버전인지 가시화. → §7-(1) `sync_all.ps1`.

---

## 3. (주의) Codex 라이브 junction이 SoT를 역오염

junction은 읽기전용이 아니라 **읽기/쓰기 링크**다. Codex 세션에서 "이 스킬 개선해줘"라고 하면, Codex는 `~/.codex/skills/<name>`을 고치는 것처럼 보이지만 **실제로는 repo의 SoT 원본을 직접 수정**한다.

- 결과: ① 설계 원칙 "글로벌 폴더 직접 편집 금지·repo가 유일 실체"가 Codex에서는 우회됨, ② Codex가 SoT를 바꾸는 순간 Claude·Antigravity의 (reload/install 전) 옛 상태와 즉시 어긋남, ③ "커밋은 사용자가 직접" 원칙을 벗어나 미커밋 변경이 조용히 쌓임.
- **완화**: Codex 세션에서 "스킬 원본 수정은 repo에서, junction 경유 편집 금지" 규칙을 `codex.partial.md`에 명시. 작업 후 `git status`로 의도치 않은 SoT 변경 점검. → §7-(2).

---

## 4. (주의) 실행 중 install.ps1 재배포 → 경쟁 상태(race)

세 CLI가 떠 있는 상태에서 install.ps1을 돌리면:

- **Antigravity(copy)**: `Invoke-CopyItemDir`가 dest 폴더를 지우고 다시 복사. 그 사이 Antigravity 스캐너가 읽으면 부분 상태를 볼 수 있다.
- **Codex(junction)·`-Prune`**: Codex가 사용 중인 junction을 `-Prune`이 삭제(`Directory.Delete`)하면 파일 핸들 충돌 가능.
- **완화**: 재배포는 가급적 **세 CLI 종료 후** 수행. 최소한 대상 CLI만이라도 닫고 실행. `-Prune`은 항상 `-Prune -DryRun`으로 후보 확인 후. → §7-(1) 래퍼가 종료 권고 출력 + `-Prune` 시 미리보기 자동.

---

## 5. (전환기 위험) Stale·이중 로드

- 일반 `install.ps1`은 **삭제·개명을 자동 정리하지 않음**(생성만). 스킬을 지우거나 이름 바꾼 뒤 `-Prune`을 빼먹으면, 옛 junction/copy/TOML이 남아 **세 CLI가 서로 다른 잔존 버전을 계속 로드**한다.
- 특히 **Claude는 plugin + 과거에 수동 생성한 `~/.claude/skills` junction이 함께 있으면 같은 스킬이 이중 로드**될 수 있다(README 경고 지점).
- **완화**: 삭제·개명 후 반드시 `install.ps1 -Prune`. 주기적으로 `-Validate`(중복 name·댕글링 junction 점검). → §7-(1) 래퍼가 배포 후 `-Validate` 자동.

---

## 6. (일반) 동일 워크스페이스 동시 편집

세 CLI를 **같은 프로젝트 폴더에서 동시에 코딩 에이전트로** 돌리면, 같은 소스 파일·git 인덱스를 서로 모르고 덮어쓰는(overwrite) 일반적 멀티에이전트 경쟁이 발생한다(ai_agent_skills 고유 문제는 아니나 "동시 사용"의 실질 위험). 한 파일을 한 번에 한 CLI만 만지도록 작업 분할 권장. → §7-(2) `common.md`.

### 6.1 (낮음) 메모리 merge-block 중복 주입

`merge-block`은 마커(`# >>> ai_agent_skills >>>`)로 멱등 갱신이라 정상 경로에선 안전하다. 다만 사용자가 마커를 수기로 변형하면 매칭이 실패해 **블록이 append되어 중복**될 수 있다(`Invoke-MergeBlock`). 마커 라인은 손대지 않는다. → §7-(2) `common.md`.

---

## 7. 적용된 완화책 (2026-06-18 구현)

| § | 충돌 | 조치 | 산출물 |
|---|---|---|---|
| 2·4·5 | 버전 스큐 / race / stale | 원클릭 동기화 래퍼: 배포 → `-Validate` → Claude 후속안내 1사이클. `-Prune` 시 실삭제 전 `-DryRun` 미리보기 자동, 시작 시 CLI 종료 권고 | `install/sync_all.ps1` |
| 3 | Codex junction의 SoT 역오염 | junction=라이브 링크 경고 + 원본은 repo에서만 편집 + 작업 후 `git status` | `memory/codex.partial.md` |
| 6·6.1 | 동시 편집 / 마커 중복 | "다중 CLI 동시 사용" 절: repo에서만 편집·`sync_all.ps1` 재배포·마커 보호·동일 파일 단일 CLI | `memory/common.md` |
| — | 운영 안내 | 일상 워크플로에 `sync_all.ps1` 원클릭 권장 | `README.md` |

### 7.1 권장 운영 루틴

```powershell
# 편집 후 (3-CLI 일괄 재배포 + 검증 + Claude 안내)
pwsh install/sync_all.ps1

# 스킬 삭제·개명 후 (stale 정리, 실삭제 전 미리보기 자동)
pwsh install/sync_all.ps1 -Prune

# 변경 없이 전체 계획만 미리보기
pwsh install/sync_all.ps1 -DryRun

# Claude 세션 내 변경 반영(directory 소스 라이브 — 재설치 불필요, [정정 06-22])
# /reload-plugins   (편집·신규 모두 반영. 최초 1회만 /plugin marketplace add + /plugin install)
```

---

## 8. 종합 우선순위

| 순위 | 충돌 | 성격 | 권장 조치 |
|---|---|---|---|
| 1 | 런타임 버전 스큐 (§2) | 상시·빈번 | 편집→`sync_all.ps1` 1사이클 |
| 2 | Codex junction의 SoT 역오염 (§3) | 조용함·근본 | codex.partial 규칙 + `git status` |
| 3 | 실행 중 재배포 race (§4) | 간헐 | CLI 종료 후 install, `-Prune -DryRun` 선행 |
| 4 | stale·이중 로드 (§5) | 전환기 | 삭제·개명 시 `-Prune`, 주기 `-Validate` |
| 5 | 동일 워크스페이스 편집 (§6) | 일반 | 파일 단위 작업 분리 |

## 변경이력

- **2026-09-11** — 변경이력 구역을 뒤늦게 열었다(소급 · `v8.210`).
