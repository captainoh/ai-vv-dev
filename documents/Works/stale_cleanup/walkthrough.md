---
type: walkthrough
updated: 2026-06-14
status: closed
tag: t568284025858
---

# Subagent Review: stale 배포물 정리 누락 이슈

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **진입점** | [work_plan.md](work_plan.md)<!--r856403233434--> — 판단과 범위는 그쪽이 갖는다 |
| **성격** | **박제** — 2026-06-14 의 사실이다. 고치지 않는다(작업 원칙 [WP-21]<!--r476959438020-->) |

- 작성일: 2026-06-14
- 작성자: Codex
- 목적: Claude가 후속 수정 작업을 진행할 수 있도록 `pilot-reviewer` subagent 리뷰 결과와 구현 방향을 정리한다.
- 대상 저장소: `ai_agent_skills`

> ✅ **[대응 완료 2026-06-14, Claude Code Opus 4.8]** A안+B안 모두 반영.
> - **A안(문서)**: `README.md`·`typed_manifest_design.md` §5.1/§5.2/§5.5 정정 — install 재실행=신규추가·내용변경, **삭제·개명은 `install.ps1 -Prune` 필요**로 분리 명시.
> - **B안(구현)**: `install.ps1`에 `-Prune` 추가(§5 수정방향·§6 안전장치 그대로): junction=링크만·copy=managed 실폴더·transform=`# Auto-generated from Source of Truth:` 헤더의 SoT 소멸분만 제거, **사용자 수기 파일 보존**, `-DryRun` 병용 시 후보만 출력.
> - **검증**: stale 3종(gemini copy 실폴더·codex junction·transform TOML) 주입 → `-Prune -DryRun` 후보 정확 식별 → `-Prune` 선택적 제거 → 사용자 `my-custom.toml` 보존·정상물 보존·`-Validate` 통과. (수용 기준 §8 확장 기준 충족)

---

## 1. 결론

`pilot-reviewer` 리뷰 결과, 현재 변경분에는 **문서가 `install.ps1`의 실제 동작보다 과하게 보장하는 correctness 이슈**가 있다.

핵심은 다음이다.

- `README.md`와 `typed_manifest_design.md`는 `install.ps1` 재실행으로 스킬/커맨드/에이전트의 **신규 추가·삭제·개명**까지 처리되는 것처럼 설명한다.
- 그러나 현재 `install/install.ps1`은 source에 존재하는 항목만 순회해서 junction 생성, copy, transform을 수행한다.
- 삭제되거나 개명되어 source에서 사라진 기존 배포물은 target에서 제거하지 않는다.
- 특히 `manifest.yaml`에서 Gemini/Antigravity 스킬 배포가 `copy`로 바뀌었기 때문에, 삭제·개명된 스킬 디렉터리가 `local-skills/skills`에 계속 남아 런타임에 로드될 수 있다.

따라서 현재 상태는 **stale 배포물 정리 기능이 없는데 문서는 정리되는 것처럼 안내하는 불일치**다.

---

## 2. 리뷰 결과 원문 요약

`pilot-reviewer` subagent가 지적한 이슈:

> `README.md:59`와 `typed_manifest_design.md:226`은 `install.ps1` 재실행이 skill/command/agent delete 또는 rename을 처리한다고 말하지만, `install/install.ps1:237`은 현재 source 디렉터리만 순회해 target을 생성/복사할 뿐 stale target을 prune하지 않는다. `manifest.yaml:52`의 Gemini `copy` 규칙 때문에 삭제/개명된 스킬이 계속 설치되어 로드될 수 있으므로 문서가 사용자를 오도한다.

---

## 3. 관련 파일과 근거

### 3.1 문서상 보장

- `README.md`
  - 일상 워크플로에서 `install.ps1` 재실행 필요 케이스로 “스킬/커맨드/에이전트 신규 추가·삭제·개명”을 언급한다.
  - 이 표현은 사용자가 삭제·개명까지 `install.ps1`이 자동 반영한다고 이해하기 쉽다.

- `documents/SDD/010_SDD_deploy.md`
  - 동기화 워크플로 설명에서 삭제·개명도 재배포로 처리되는 것처럼 설명한다.

### 3.2 실제 구현

- `install/install.ps1`
  - `copy` 모드는 현재 source 디렉터리를 순회해 target에 복사한다.
  - `junction` 모드는 현재 source 디렉터리를 순회해 per-item junction을 만든다.
  - `transform` 모드는 source agent를 TOML로 생성한다.
  - 어느 모드도 target에 남아 있는 “source에는 더 이상 없는 항목”을 삭제하지 않는다.

- `manifest.yaml`
  - `skills-gemini` 규칙이 `mode: copy`, `granularity: per-item`로 변경되었다.
  - 이 구조에서는 source에서 스킬을 삭제해도 기존 copied target 디렉터리가 남는다.

---

## 4. 실제 영향

### 4.1 Gemini/Antigravity stale copied skill

예시:

1. `skills/foo/SKILL.md`를 만들고 `install.ps1` 실행
2. `~/.gemini/config/plugins/local-skills/skills/foo`에 실폴더 copy 생성
3. repo에서 `skills/foo` 삭제 또는 `skills/bar`로 개명
4. `install.ps1` 재실행
5. 현재 구현은 `foo` target을 제거하지 않음
6. Antigravity가 `foo`를 계속 스캔/로드할 수 있음

### 4.2 Codex stale per-item junction

예시:

1. `skills/foo`가 `~/.codex/skills/foo` junction으로 배포됨
2. repo에서 `skills/foo` 삭제 또는 개명
3. `install.ps1` 재실행
4. 기존 junction이 남을 수 있음
5. target이 사라지면 dangling junction이 되고, target이 아직 남아 있으면 예전 스킬이 계속 노출될 수 있음

현재 `-Validate`는 일부 댕글링 junction 점검이 있으나, per-item 하위 junction을 충분히 prune하는 배포 동작은 아니다.

### 4.3 Codex stale transformed agent

예시:

1. `agents/foo.md`가 `~/.codex/agents/foo.toml`로 transform됨
2. repo에서 `agents/foo.md` 삭제 또는 `agents/bar.md`로 개명
3. `install.ps1` 재실행
4. 기존 `foo.toml`은 제거되지 않음
5. Codex subagent 목록 또는 registry에 오래된 agent가 남을 수 있음

### 4.4 Commands/prompts stale junction

`commands/`가 `~/.codex/prompts`로 junction되는 현재 구조에서는 전체 디렉터리 junction이면 source 삭제가 즉시 반영된다. 다만 향후 per-item prompt 배포로 바뀌면 동일한 prune 문제가 생긴다.

---

## 5. 수정 방향 후보

Claude가 선택할 수 있는 해결책은 두 가지다.

### A안: 문서 보장 낮추기

가장 작은 수정이다.

- `README.md`와 `typed_manifest_design.md`에서 “삭제·개명은 `install.ps1` 재실행으로 자동 정리”처럼 읽히는 표현을 수정한다.
- 삭제·개명은 현재 수동 정리 필요하다고 명시한다.
- 예: “신규 추가는 install 재실행 필요. 삭제·개명은 기존 배포물 수동 제거 또는 cleanup/prune 기능 도입 전까지 별도 정리 필요.”

장점:

- 구현 변경 없이 문서와 실제 동작을 즉시 일치시킨다.
- 위험이 작다.

단점:

- stale 배포물 문제 자체는 남는다.
- 사용자가 삭제·개명 때마다 수동 정리해야 한다.

### B안: `install.ps1`에 prune/cleanup 구현

사용자 경험과 설계 의도에 더 맞는 수정이다.

필요 기능:

- `copy` + `granularity: per-item`
  - target parent 아래 항목 중 source에 없는 항목을 삭제 후보로 식별한다.
  - 단, 해당 target parent가 이 rule이 관리하는 전용 디렉터리인지 확인해야 한다.
  - Gemini `local-skills/skills`는 이 repo가 관리하는 전용 경로이므로 prune 가능성이 높다.

- `junction` + `granularity: per-item`
  - target parent 아래 junction 중 source에 없는 항목을 제거한다.
  - junction은 링크만 제거해야 하며, target source는 삭제하면 안 된다.
  - 실폴더가 있으면 사용자 데이터일 수 있으므로 자동 삭제하지 말고 경고 또는 백업이 안전하다.

- `transform`
  - `agents/*.md`에서 생성될 expected TOML 파일명 목록을 만들고, target agents 디렉터리에서 이 repo가 생성한 TOML 중 expected에 없는 파일을 제거한다.
  - 안전장치로 DO-NOT-EDIT 헤더 또는 `# Auto-generated from Source of Truth:` 헤더가 있는 파일만 제거한다.
  - 사용자가 직접 만든 `~/.codex/agents/*.toml`을 삭제하면 안 된다.

권장 인터페이스:

- 기본 `install.ps1`에서 prune까지 수행할지, 별도 옵션으로 둘지 결정 필요.
- 안전한 기본값 후보:
  - `-Prune` 옵션을 추가하고 문서에 삭제·개명 반영 시 `pwsh install/install.ps1 -Prune`을 쓰라고 안내
  - 또는 repo 관리 전용 target에 한해 기본 prune 수행, 사용자 소유 가능성이 있는 항목은 경고만 출력

---

## 6. 권장안

단기적으로는 **A안으로 문서 불일치를 먼저 해소**하는 것이 안전하다.

그 다음 B안을 별도 작업으로 구현하는 것을 권장한다. 특히 자동 삭제 로직은 잘못 구현하면 사용자 커스텀 스킬/에이전트까지 지울 수 있으므로, 다음 안전장치가 필요하다.

- prune 대상은 이 repo가 관리하는 rule target으로 제한
- junction은 링크만 삭제
- transform 산출물은 DO-NOT-EDIT 헤더가 있는 파일만 삭제
- copy target의 실폴더 삭제는 전용 관리 경로에서만 수행
- `-DryRun`에서 삭제 예정 항목을 먼저 출력
- 가능하면 `-Prune` 명시 옵션으로 시작

---

## 7. Claude에게 요청할 작업

1. `README.md`의 일상 워크플로 문구를 현재 구현과 일치하도록 수정한다.
   - 삭제·개명은 현 상태에서 자동 cleanup되지 않는다고 명시한다.
   - 신규 추가와 내용 변경 반영은 기존 설명을 유지하되, 삭제·개명은 별도 정리 필요로 분리한다.

2. `documents/SDD/010_SDD_deploy.md`의 동기화 워크플로 설명을 같은 방향으로 정정한다.
   - “install 재실행 필요”와 “stale target 자동 제거”를 구분한다.

3. 선택 작업으로 `install.ps1` prune 기능 설계를 반영할지 결정한다.
   - 바로 구현한다면 `-Prune` 옵션 기반이 안전하다.
   - 구현하지 않는다면 `pilot_verification_report.md` 또는 `typed_manifest_design.md`의 잔여 과제에 “stale 배포물 prune 기능”을 추가한다.

4. 수정 후 검증한다.
   - `pwsh install/install.ps1 -DryRun`
   - `pwsh install/install.ps1 -Validate`
   - prune 구현 시 삭제 후보가 `-DryRun`에 출력되는지 확인

---

## 8. 수용 기준

최소 수용 기준:

- 문서가 더 이상 `install.ps1`이 삭제·개명을 자동 정리한다고 오해시키지 않는다.
- 삭제·개명 시 stale 배포물이 남을 수 있음을 명시한다.
- 사용자가 취해야 할 조치가 문서에 있다.

확장 수용 기준:

- `install.ps1 -Prune -DryRun`이 source에 없는 managed target 항목을 삭제 후보로 보여준다.
- `install.ps1 -Prune`이 Gemini copied skill stale 디렉터리를 제거한다.
- Codex per-item junction은 링크만 제거한다.
- Codex transformed agent TOML은 DO-NOT-EDIT 헤더가 있는 stale 파일만 제거한다.
- 사용자 직접 작성 파일은 삭제하지 않는다.

## 변경이력

- **2026-09-11** — 변경이력 구역을 뒤늦게 열었다(소급 · `v8.210`).
