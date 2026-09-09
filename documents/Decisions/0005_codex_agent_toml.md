---
type: decision
id: ADR-0005
updated: 2026-07-30
status: accepted
tag: t855065486632
supersedes: []
relates: [SR-02]
---

# ADR-0005 · Codex 에이전트 포맷 정정 — YAML → TOML
<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **결정 시점** | 2026-06-14 (설계 rev.5) |
| **기록 시점** | 2026-07-30 — `sdd_decomposition` 1단계로 SDD §12.1 에서 옮겼다 |
| **성격** | **정정 결정** — 앞선 설계가 **틀렸음을 확인하고 바꿨다** |
| **수명주기** | **박제** |

---

## 맥락

[ADR-0003](0003_single_repo_typed_manifest.md)<!--r298886917933--> 의 타입형 manifest 에는
Codex 에이전트를 위한 `transform` rule 이 있었다 — `agents-as-codex-yaml`(산출: `skill/openai.yaml`).

2026-06-14 에 3개 CLI 구조를 **디스크 실측 + 공식 문서**로 재조사했다.

## 결정

**`agents-as-codex-yaml` → `agents-as-codex-toml` 로 교체한다.**

| 항목 | 값 |
|---|---|
| 산출 경로 | `~/.codex/agents/<name>.toml`(개인) · `.codex/agents/`(프로젝트) |
| 필수 필드 | `name` · `description` · `developer_instructions` |
| manifest | `map { codex: agents }` · `output: toml` |
| 신규 핸들러 | `adapters/agent_md_to_codex_toml/handler.ps1` — **결정적 · 생성만 · DO-NOT-EDIT 헤더** |
| 구 어댑터 | **삭제** |

## 근거

- **공식 문서 확인**: Codex 커스텀 서브에이전트는 **TOML** 이며 위 3필드가 필수다
- 즉 앞선 `openai.yaml` 산출은 **로더가 읽지 않는 파일**이었다 — 배포는 됐으나 인식되지 않는다
- **관련 재확인**: 같은 조사에서 Codex 가 **symlink 된 skill 폴더를 공식 지원**하고
  frontmatter 는 **`name`/`description` 만**(version 없음) 받는다는 것도 확인됐다 →
  ADR-0003[ADR-0003](0003_single_repo_typed_manifest.md)<!--r298886917933--> 의 per-item junction + [ADR-0004](0004_external_review_response.md)<!--r230222463273--> 의 `skill_fm.strip` fallback 이 **정당함을 재확인**

## 버린 대안

| 대안 | 버린 이유 |
|---|---|
| **`agents-as-codex-yaml` 유지**(`skill/openai.yaml`) | **로더가 읽지 않는다.** 공식 규격이 TOML 이다 — 배포 성공이 인식 성공을 뜻하지 않았다 |
| YAML·TOML **둘 다 산출** | 읽히지 않는 파일을 남길 이유가 없다. 파생물이 늘면 DO-NOT-EDIT 관리 대상만 늘어난다 |

## 결과

- 변환 파이프라인(md → TOML)은 **엔드투엔드 정상**으로 검증됐다
  - TOML 파싱 성공 · 필수 3필드 완비 · 추가 키 없음 · 멀티라인 보존 · **재생성 IDENTICAL**(결정성)
- **런타임 등록은 미확정으로 남았다** — Codex `/subagents` 목록에 표시되지 않는다
  - 파일시스템에서는 확인된다: `Get-ChildItem "$env:USERPROFILE\.codex\agents" -Filter "*.toml"`
  - **원인 미진단** → `Project_Task.md` 예정에 사건 트리거로 등록
  - **책임 범위**: TOML 자체는 스키마 유효하므로 **변환 파이프라인의 문제가 아니다.**
    `/subagents` UI 노출은 **Codex 런타임 동작에 의존**한다

> **«배포 성공 ≠ 인식 성공»** 이 이 결정의 교훈이다.
> 처음에는 YAML 을 배포하고 성공으로 봤고, 지금은 TOML 이 배포됐으나 `/subagents` 에 안 보인다.
> **파일시스템 확인과 런타임 확인을 따로 해야 한다** → [Guide/verify.md](../Guide/verify.md)<!--r285635143294-->

---

## 변경이력

- **2026-07-30** — 최초 작성. SDD §12.1 을 옮겼고, §10.4.4 목적 A 의 **미확정 상태**를 「결과」에 함께 적었다.
  두 절이 같은 사안의 **결정과 검증 결과**였으므로 한 문서로 합쳤다.

---

## 용어 요약표 ([WP-17]<!--r615032407641-->)

| 용어 | 쉬운 설명 |
|------|-----------|
| transform | 원본을 다른 포맷으로 바꿔 산출하는 배포 방식. **단방향** |
| 결정성(determinism) | 같은 입력에서 항상 같은 산출물이 나오는 성질. 재생성 후 `Compare-Object` 로 확인 |
| DO-NOT-EDIT 헤더 | 파생 산출물 상단에 붙여 직접 수정을 막는 표시 |
| 배포 성공 ≠ 인식 성공 | 파일이 놓였다고 CLI 가 읽는다는 뜻이 아니다 |
| 사건 트리거 | 할 시점을 날짜가 아니라 **어떤 일이 생길 때**로 붙이는 방식 |
