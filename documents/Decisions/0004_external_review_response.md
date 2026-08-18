---
type: decision
id: ADR-0004
updated: 2026-07-30
status: accepted
supersedes: []
relates: [SR-04, SR-10, SR-11]
---

# ADR-0004 · 외부 설계 검토 7건에 대한 처리 결정

| 항목 | 내용 |
|------|------|
| **결정 시점** | 2026-06-14 (설계 rev.4) |
| **기록 시점** | 2026-07-30 — `sdd_decomposition` 1단계로 SDD §11 에서 옮겼다 |
| **입력** | [manifest_design_review](../Analysis/manifest_design_review.md) — **제안 7건이 그쪽, 처리 결정이 이쪽**이다 |
| **수명주기** | **박제** |

> **이 문서와 `Analysis/manifest_design_review.md` 는 중복이 아니라 짝이다.**
> 그쪽은 *"무엇을 지적받았나"*(제안), 이쪽은 *"어떻게 처리했나"*(채택·기각).
> 2026-07-30 조사에서 이 관계를 확인하기 전까지 **중복으로 오판했다.**

---

## 맥락

[ADR-0003](0003_single_repo_typed_manifest.md) 으로 아키텍처를 정한 뒤,
설계에 대한 **외부 검토 7건**을 받았다([입력 문서](../Analysis/manifest_design_review.md) §2.1~2.7).

각 제안을 **채택할지 · 이미 해소됐는지** 판정해야 했다.

## 결정

**7건 중 5건 반영 · 2건 기해소.** 기각은 없다.

| # | 제안 | 처리 | 반영 내용 |
|---|---|:---:|---|
| 2.1 | Claude 패키징/junction 모순 | ✅ **기해소**(rev.3) | Claude 는 skills+agents+commands 모두 플러그인 로드 → **junction 전면 제외**. 제안의 *"내부 junction"* 은 불필요 — repo 루트 = 플러그인 루트가 표준 |
| 2.2 | gemini 메모리 경로 | ✅ **기해소**(rev.3) | `~/.gemini/GEMINI.md` 실측·검증 완료 |
| 2.3 | Junction 백업 데이터 유실 | ✅ **반영** | 고정 접미사 → **타임스탬프**(`_backup_yyyyMMdd_HHmmss`). 다회 실행 시 이전 백업 보존 |
| 2.4 | transform 자동커밋 폐기 | ✅ **반영** | manifest `commit_output` → **`generate_only: true`**. 산출물 **생성만**, 사용자 리뷰 후 커밋, CI 가 diff-check |
| 2.5 | 파생물 경고 헤더 | ✅ **반영** | manifest `warn_header: true` + 핸들러 계약에 **DO-NOT-EDIT 헤더** 강제 |
| 2.6 | 로컬 전용 설정 분리 | ✅ **반영** | gitignored **`local.config.yaml`**(예시: `local.config.example.yaml`)로 장치별 `enabled`/`root` 오버라이드. `install.ps1` 이 manifest 위에 병합 |
| 2.7 | Codex fallback 명문화 | ✅ **반영** | **`copy` 모드 + `skill_fm.strip`** 추가. junction/frontmatter 거부 시 codex skills 를 `mode: copy` 로 전환하면 복사 배포 + 비표준 키 제거 |

## 근거

### 왜 2.4(자동커밋 폐기)가 가장 중요했나

- **작업 원칙 `[3.11]` 과 충돌했다** — 커밋·푸시는 **사람이 한다**
- 자동 커밋은 **비결정적 산출물을 검토 없이 이력에 넣는다**
- 대신 **결정적 아티팩트로 고정**하는 흐름을 택했다 — 생성 → `git diff` 리뷰 → 사용자 커밋 → CI 가 재생성 결과와 대조

### 왜 2.3(백업 타임스탬프)이 필요했나

- 고정 접미사는 **다회 실행 시 이전 백업을 덮어쓴다**
- 멱등성(SR-04)을 지키려면 **재실행이 데이터를 잃지 않아야** 한다

### 왜 2.6(로컬 설정 분리)이 이식성의 핵심인가

- 장치마다 다른 값(`enabled`·`root`)이 manifest 에 있으면 **커밋할 수 없다**
- gitignored 오버라이드로 분리하면 manifest 는 **장치 중립**이 된다 → SR-10(절대경로 하드코딩 금지)과 같은 방향

## 버린 대안

| 대안 | 버린 이유 |
|---|---|
| 제안 2.1 의 **«내부 junction»** | repo 루트 = 플러그인 루트가 Claude 표준이므로 **불필요하다**. 넣으면 중복 로드가 된다 |
| transform **자동 커밋 유지** | 작업 원칙 `[3.11]` 위반 · 비결정적 산출물이 검토 없이 이력에 들어간다 |
| 백업 **고정 접미사 유지** | 재실행이 이전 백업을 덮어써 **데이터를 잃는다** |
| 장치별 값을 **manifest 에 직접** | 커밋할 수 없다. 또는 커밋하면 다른 장치를 오염시킨다 |

## 결과

- 배포 모드에 **`copy`** 가 추가된다 — junction 미지원/frontmatter 엄격 CLI용 fallback
- transform 정책: **`generate_only: true`** · DO-NOT-EDIT 헤더 강제
- **`local.config.yaml`** 이 장치별 오버라이드의 정본이 된다
- 후속: Codex 포맷 정정 → [ADR-0005](0005_codex_agent_toml.md)
- 설계 반영 위치는 [설계](../SDD/typed_manifest_design.md) §4 스키마 · §6 버전관리

---

## 변경이력

- **2026-07-30** — 최초 작성. SDD §11 을 옮겼다.
  §11.1(새 배포 모드 `copy`)·§11.2(버전관리 정책)는 **설계**이므로 SDD 에 남긴다 —
  이 문서는 *"왜 그렇게 처리했나"* 만 담는다(체계 §3.3[SDD설명]<!--r426141148480-->: SDD 에 결정 이유를 쓰지 않는다).

---

## 용어 요약표 (`[17]`)

| 용어 | 쉬운 설명 |
|------|-----------|
| 기해소 | 제안을 받기 **전에 이미** 다른 개정에서 해결된 것 |
| `generate_only` | 산출물을 **생성만** 하고 커밋하지 않는 정책 |
| DO-NOT-EDIT 헤더 | 파생 산출물 상단에 붙여 **직접 수정을 막는** 표시 |
| `skill_fm.strip` | 배포 시 `SKILL.md` frontmatter 에서 **비표준 키를 제거**하는 옵션 |
| 결정적 아티팩트 | 같은 입력에서 항상 같은 결과가 나오도록 **고정한** 산출물 |
| 멱등(idempotent) | 여러 번 실행해도 결과가 같은 성질 |
| 짝 문서 관계 | 한쪽이 **입력**(제안), 다른 쪽이 **출력**(처리 결정)인 두 문서 |
