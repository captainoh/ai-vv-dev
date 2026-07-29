---
type: test
updated: 2026-07-29
status: draft
verifies: [SR-01, SR-02, SR-03, SR-04, SR-06, SR-07, SR-13]
---

# Integration Test 계획 — 배포 파이프라인 접점

| 항목 | 내용 |
|------|------|
| **상위** | [SyRS](../SyRS/SyRS.md) |
| **무엇을 시험하나** | 여러 부분이 **맞물리는 자리**(접점). 컴파일러가 잡지 못하는 곳이다 |
| **수명주기** | 계획 **[갱신]** · 결과 `results/<날짜>.md` **[박제]** |
| **왜 `Works/` 가 아닌가** | **되풀이되기 때문**이다 — 배포할 때마다, 새 CLI 를 붙일 때마다 돈다(체계 §3.6.1) |
| **성격** | 🔴 **없는 것을 새로 만들지 않았다.** **이미 돌고 있는 검사**를 적었다(체계 §4.6.1) |

---

## 1. 접점 지도 — 무엇이 무엇과 맞물리나

```text
manifest.yaml  ──(스키마 계약)──▶ install.ps1 ──(handler 규약)──▶ adapters/*/handler.ps1
sync_all.ps1   ──(인자 전달)────▶ install.ps1
bootstrap.ps1  ──(치환·병합)────▶ profiles/*.json · CLAUDE.template.md
배포 결과      ──(로드 규약)────▶ Claude · Codex · Gemini      ← 외부 접점
```

**전부 문자열·경로로 맞물린다.** 이름을 바꿔도 컴파일 오류가 나지 않으므로 시험이 유일한 방어다.

---

## 2. 시험 항목

| ID | 검증 대상 | 요구 | 방법 | 합격 기준 |
|----|-----------|------|------|-----------|
| **IT-01** | manifest → 배포기 스키마 계약 | SR-02 | `install.ps1 -DryRun` | 파싱 오류 없이 전 규칙이 계획에 나타난다 |
| **IT-02** | 배포 매트릭스 (대상 × 모드) | SR-01·SR-02 | 각 CLI 경로 실물 확인 | junction·copy·merge-block·transform 이 **선언대로** 배치된다 |
| **IT-03** | 스킬 frontmatter 스키마 | SR-13 | `install.ps1 -Validate` | 위반 0건 |
| **IT-04** | **중복 name** | SR-13 | `install.ps1 -Validate` | 중복 0건 |
| **IT-05** | **댕글링 junction** | SR-13 | `install.ps1 -Validate` | 끊어진 링크 0건 |
| **IT-06** | merge-block 이 **마커 밖을 보존**하는가 | SR-03 | 배포 전후 마커 밖 비교 | 바이트 동일 |
| **IT-07** | **멱등** | SR-04 | 연속 2회 실행 후 해시 비교 | 2회차 변경 **0건** |
| **IT-08** | stale 정리 | SR-06 | `-Prune`(미리보기 → 삭제) | 삭제 후보를 먼저 보여주고, 실제로 사라진 것만 지운다 |
| **IT-09** | DryRun 과 실행 결과 일치 | SR-07 | 계획 출력 ↔ 실제 변경 대조 | 계획에 없는 변경이 없다 |
| **IT-10** | 프로필 적용 | SR-05 | `bootstrap_profile.ps1 -Validate` | 설정 키·`CLAUDE.md`/`GEMINI.md` 배치·marketplace 등록 OK |
| **IT-11** | 스킬이 각 CLI 에서 **실제로 호출**되는가 | SR-01 | 파일럿 스킬 호출 | 인사 문자열이 출력된다 |

> **IT-11 의 출처** — `Works/pilot_agent_verification/walkthrough.md` 는 *"그때 확인했다"* 는 일회성 보고로 남기고,
> **되풀이되는 항목만** 여기로 옮겼다(체계 §3.6.1).

### 한 번에 도는 방법

```powershell
pwsh install/sync_all.ps1 -DryRun     # IT-01 · IT-09
pwsh install/sync_all.ps1             # 배포 + IT-03~05 (-Validate 포함)
pwsh install/sync_all.ps1             # 다시 — IT-07 (해시 비교)
pwsh install/bootstrap_profile.ps1 -WorkspaceRoot <루트> -Validate   # IT-10
```

---

## 3. 최근 결과

| 회차 | 판정 | 링크 |
|------|:---:|------|
| 2026-06-14 | ✅ pass | [결과](results/2026-06-14.md) — 3개 CLI 실구동 검증 |

> 결과 본문은 여기 옮겨 적지 않는다 — **두 벌이 되면 반드시 어긋난다.**

---

## 4. 아직 자동화되지 않은 것

| 항목 | 현재 | 필요한 것 |
|---|---|---|
| IT-02 배포 매트릭스 | **사람이 눈으로** 확인 | 대상 × 모드를 훑어 보고하는 스크립트 |
| IT-06 마커 밖 보존 | 사람이 비교 | 배포 전후 해시 비교 |
| IT-11 호출 확인 | **각 CLI 세션에서 수동** | 자동화 불가 — CLI 세션 안이라야 한다 |

> **자동화 순서는 체계 §4.5.4 를 따른다** — 손으로 돌려 오탐률을 본 뒤 훅, 그다음 CI.

---

## 변경이력

- **2026-07-29** — 최초 작성. 체계 **v7.8** 이 도구형에 `Integration_Test/` 를 연 데 따라 신설했다.
  🔴 **새로 만든 시험이 아니다** — `install.ps1 -Validate` · `bootstrap_profile.ps1 -Validate` ·
  `sync_all.ps1` 사이클로 **이미 돌고 있던 검사**에 ID 를 붙였다.
  2026-06-14 파일럿 검증 보고서를 `results/` 의 첫 회차로 편입했다.

---

## 용어 요약표 (`[17]`)

| 용어 | 쉬운 설명 |
|------|-----------|
| 통합 시험 | 부분들을 **합쳤을 때 접점이 맞는지** 보는 시험 |
| 접점(interface) | 두 부분이 맞물리는 자리. **문자열·경로로 맞물리면 컴파일러가 못 잡는다** |
| 배포 매트릭스 | 배포 대상 × 배포 모드 조합표. 곧 시험 항목의 목록이 된다 |
| 멱등(idempotent) | 여러 번 실행해도 결과가 같은 성질 |
| 댕글링 junction | 원본이 사라져 **끊어진 링크**만 남은 상태 |
| stale 배포물 | 원본에서 사라졌는데 배포처에 남아 있는 것 |
| 회차 결과 | 시험을 돌린 **그날의 결과**. `results/<날짜>.md` 에 박제한다 |
| DryRun | 실제로 바꾸지 않고 **무엇을 바꿀지만** 보여주는 실행 모드 |
