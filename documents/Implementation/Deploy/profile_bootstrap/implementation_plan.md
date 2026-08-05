---
type: plan
updated: 2026-08-05
status: draft
source:
  - documents/System_Design/typed_manifest_design.md
  - install/bootstrap_profile.ps1
  - profiles/
---

# 작업방식 프로필 부트스트랩 — 계획

| 항목 | 내용 |
|------|------|
| **상위** | [`System_Design/typed_manifest_design`](../../../System_Design/typed_manifest_design.md) — 그 위는 설계가 가리킨다(`SyRS` **SR-05**) |
| **대상** | `install/bootstrap_profile.ps1` · `profiles/` — **새 장치에서 규약·설정을 재현**하는 층 |
| **수명주기** | **[갱신]** — 프로필 층이 살아 있는 동안 |
| **만든 경위(박제)** | [`Works/workspace_profile_portability`](../../../Works/workspace_profile_portability/implementation_plan.md) · [`Works/profile_layer_upstream`](../../../Works/profile_layer_upstream/implementation_plan.md) |
| **작성자** | Claude (Opus 5, 1M context) |

> [!NOTE]
> **이 폴더는 «앞으로» 를 담는다.** 구축 당시의 경위와 결함 4건은 `Works/` 가 박제로 갖는다.

## 갱신 내용

- **2026-08-05** — **마커 인식이 CRLF 파일에서 실패하던 것을 고쳤다.**
  `(?m)` 정규식의 `$` 는 개행 앞에 붙는데, CRLF 에서는 그 앞에 CR 이 남아
  끝 문자군이 공백·탭만 허용하면 **매치가 실패**한다. 끝 문자군에 CR 을 넣었다.
  **결과가 조용하지 않았다** — 마커가 있는데도 *"없다"* 고 판정해 블록을 통째로 덧붙여
  **작업 원칙이 두 벌 주입**됐다(`CLAUDE.md` 371 → 597줄).
  **구조적 위험이다** — 이 저장소는 `core.autocrlf=true` 라 **checkout 만으로 CRLF 가 된다.**
  즉 파일을 어떻게 쓰느냐와 무관하게 재발할 수 있었다.
  검증: 정규식 단위(CRLF·LF 양쪽 매치) + `-DryRun` 「이미 최신」.
  경위(박제): [doc_system_relocate](../../../Works/doc_system_relocate/walkthrough.md) §1.1

---

## 1. 이 층이 이행하는 요구

| 요구 | 내용 |
|---|---|
| **SR-05** | 새 장치에서 **규약·설정·MCP 를 재현**할 수 있다 |
| **SR-03** | 남의 전역 설정을 파괴하지 않는다 — **마커 구간만** 갈아 끼운다 |
| **SR-04** | **멱등** — 여러 번 돌려도 결과가 같다 |
| **SR-14** | 선언에 **절대경로를 적지 않는다** — 장치마다 경로가 다르다 |
| **SR-29** | MCP 등록을 **Claude 밖으로 넓히지 않는다**(`boundary` · 2026-08-04) |

> **`SR-05` 의 「MCP 재현」은 «Claude 에 한한다»**(2026-08-04 결정).
> 이 층이 부르는 것은 `claude mcp add` **하나뿐**이고, Codex·Antigravity 용 분기는 **일부러 없다** —
> 그 분기가 곧 `SR-20` 이 막은 「설정 파일 동기화」로 되돌아간다.
> 어느 서버를 어느 CLI 에 넣는지는 [`Guide/install`](../../../Guide/install.md) §4.2 가 목록으로 갖는다.

---

## 2. 현재 구조 (2026-08-01)

```text
install/bootstrap_profile.ps1     5단계 — 규약·스킬·설정·출력스타일·검증
profiles/workspace/CLAUDE.template.md   작업 원칙 SSOT (마커 구간)
profiles/claude/output-styles/          출력 스타일 SoT
```

**절차 정본은 [`Guide/install`](../../../Guide/install.md) 이 갖는다.** 여기 옮겨 적지 않는다.

---

## 3. 이 층이 지키는 제약

| 제약 | 왜 |
|---|---|
| **마커 구간만 건드린다** | 남의 파일을 통째로 덮으면 그 사람 설정이 사라진다(SR-03) |
| **마커 «안» 도 로컬에서 고치지 않는다** | 다음 배포에 덮여 **유실된다** — SSOT 는 `profiles/` |
| **잔존 플레이스홀더 0건** | 치환이 덜 된 채 배포되면 조용히 깨진다(시험 **IT-13**) |

---

## 4. 다음에 손댈 때 함께 볼 것

- 템플릿을 고치면 **작업공간 루트 `CLAUDE.md`·`GEMINI.md` 둘 다** 재생성되는지 본다(시험 **IT-12**).
- 새 장치 검증은 `-Validate` 로 한다 — 그것이 SR-05 의 검증 기준이다.
- **절대경로가 들어가지 않았는지** 본다(SR-14 — 실제로 결함이 났던 지점).

---

## 변경이력

- **2026-08-01** — 최초 작성. 체계 **v7.22**(배치 판별을 산출물 기준으로)에 따라
  **배포기를 키우는 자리**로 신설했다. **`Works/` 2건을 옮기지 않았다** —
  둘 다 `closed` 박제이며, 박제를 갱신형 폴더에 넣으면 수명주기가 어긋난다.
  **`Deploy` Unit 의 첫 입주다.**

  > **2026-08-01 정정** — 최초 작성 때 *"다른 배포기는 다음에 고칠 때 자리를 갖는다
  > (**빈 폴더를 미리 만들지 않는다**)"* 라고 적었는데 **근거가 틀렸다.**
  > `install.ps1`(352줄)·`sync_all.ps1`(75줄)은 **실재하므로** 빈 폴더 금지(체계 §1.1 조건 3)의
  > 대상이 아니었다. 조건 셋을 다 만족하고 있었다.
  > **실제 이유는 «이번 작업의 범위를 이동 후보 3건으로 잡았기 때문»** 이다 — 판단이지 규격이 아니다.
  > **판단을 규칙으로 적으면 다음 사람이 「규격이 막는다」로 읽는다.**
  > 확신도 라벨 없이 규칙만 인용한 것이 원인이다(작업 원칙 `[28]`).
  > → 같은 날 [`asset_sync`](../asset_sync/implementation_plan.md) 를 신설해 해소했다.

---

## 📖 용어 요약표 (`[17]`)

| 용어 | 쉬운 설명 |
|------|-----------|
| 부트스트랩 | 새 장치에서 처음 한 번 돌려 환경을 갖추는 절차 |
| 마커 구간 | 남의 설정 파일에 우리 블록만 안전하게 끼워 넣는 구간 |
| 멱등(idempotent) | 여러 번 실행해도 결과가 같은 성질 |
| 플레이스홀더 | 나중에 실제 값으로 치환될 자리표시. 남아 있으면 조용히 깨진다 |
| 박제 | 종료 시 굳혀 더 고치지 않는 문서 |
