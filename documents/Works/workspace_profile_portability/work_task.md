---
type: work_task
updated: 2026-07-27
status: closed
tag: t792852511253
---

> 🔴 **경로 노후 (2026-07-30 · 범위 한정 2026-07-30)**
> 이 문서는 **누적형이라 기존 줄을 고치지 않는다**([체계 §6.2]<!--r311804512308-->).
>
> | 본문의 표기 | 지금 | |
> |---|---|:---:|
> | `memory/doc_conventions.md`(§미실행 항목) | **만들지 않았다** — 그 자리는 `profiles/README.md` | ⛔ |
> | «계획서 파일 수 오기(memory 2)» (§G) | 그 **오기 자체가 기록**이다 | — |
> | **`profiles/memory_policy.md`** (§7) | **그대로다.** 실재하는 파일 이름이다 | ✅ |
> | 위키 노트 `concepts/memory-sharing-isolation` | **그대로다.** 위키는 2026-07-27 **동결**됐다 | ✅ |
>
> **이 문서에는 «개명된 자산» 이 사실상 없다** — `memory` 표기 4건이 전부 다른 것을 가리킨다.
> 대응: [ADR-0002](../../Decisions/0002_memory_asset_rename.md)<!--r783790280724-->
>
> **`HANDOVER.md` 삭제 (2026-07-30)** — 본문이 **신설했다고 기록한** 그 파일은 없다.
> §3 체크리스트는 [`Guide/install.md`](../../Guide/install.md)<!--r701349874799--> §1 이 이어받았다.
> 경위: [guide_extraction](../guide_extraction/work_plan.md)<!--r533105971361-->

# 진척서 — 작업방식 프로필 이식 체계 구축

> [!NOTE]
> **최종 갱신**: 2026-07-27
> **작성자**: Claude (Opus 5, 1M context)
> **계획서**: [work_plan.md](work_plan.md)<!--r966536980818-->

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **현재 단계** | **Phase 1~3 완료** |
| **다음 작업** | 실제 제3자 장치에서 V8·V9 검증 (이 장치에서는 대리 검증 불가) |
| **차단 요소** | 없음 |
| **미결 사항** | 해소됨 — `GEMINI.md` 는 A안(같은 템플릿 주입)으로 처리 완료 |
## Phase 1 — 흡수·신설 ✅ 완료 (2026-07-27)

| # | 작업 | 상태 | 비고 |
|---|------|:---:|------|
| 1 | V1 기준선 캡처 | ✅ | 파일 추가 **전에** 잡아야 전후 비교가 성립 |
| 2 | `profiles/README.md` | ✅ | 계획의 `doc_conventions.md` 를 대체 |
| 3 | `profiles/workspace/CLAUDE.template.md` | ✅ | 27원칙 중립판 + 부록 A 자리 |
| 4 | `profiles/claude/settings.patch.json` | ✅ | model·theme·marketplace |
| 5 | `profiles/claude/settings.local.patch.json` | ✅ | outputStyle |
| 6 | `profiles/mcp/servers.yaml` | ✅ | 4개 서버 선언, 2개 기본 비활성 |
| 7 | `profiles/memory_policy.md` | ✅ | 규칙만, 내용은 이식 안 함 |
| 8 | `manifest.yaml` `profiles` 규칙 | ✅ | `map: {}` + `mode: none` |
| 9 | V1·V2 검증 | ✅ | 아래 결과 |

### 검증 결과

```
V2 YAML OK — clis: codex, claude, gemini / rules: 7개
profiles.map.Count = 0 / mode = none

V1 diff (before -> after):
  => [ai-skills] rule 'profiles' (mode=none)
```

**V1**: 차이가 예측한 한 줄뿐. 실제 배포 계획(junction·copy·merge-block)은 완전 동일 → 기존 동작 무영향 실증.

### 계획과 달라진 것 (WP-27[WP-27]<!--r755489042361--> ③)

| 계획 | 실제 | 사유 |
|------|------|------|
| `memory/doc_conventions.md` 신설 | **만들지 않음** | 문서 배치 규약이 `CLAUDE.template.md` 에 전문으로 들어가, 따로 두면 같은 규약이 두 곳에 생겨 드리프트를 자초함(WP-21[WP-21]<!--r476959438020-->) |
| — | `profiles/README.md` 추가 | `profiles/` 만 배포 대상이 아닌 이유를 디렉토리 안에 남길 필요 |
| 중립화 대상 3건 | **6건** | 계획의 [WP-3.4]<!--r925927900801-->·[WP-16]<!--r120904261970-->·[WP-3.6]<!--r465709526470--> 외에 **도구명 종속 3건** 추가 발견 — [WP-3.8]<!--r748051812498-->·[WP-13]<!--r152247525682-->·[WP-14]<!--r523866899804--> 가 `replace`·`old_string`·`grep_search` 등 특정 CLI 도구명을 그대로 쓰고 있었다. 원칙은 유지하고 도구명을 "예시"로 강등 |

### 확정한 미결 사항

| # | 사항 | 확정 |
|---|------|------|
| 1 | Dev_Wiki 이식 범위 | 스크립트·골격만, 노트 내용 제외 |
| 2 | `opus[1m]` 모델 고정 | patch 에 넣되 실패 시 경고만 내고 계속 진행 |
| 3 | 템플릿 언어 | 한국어 유지. 영문판은 Phase 3 이후 과제 |

---

## Phase 2 — 부트스트랩 구현 및 루트 전환 ✅ 완료 (2026-07-27)

| # | 작업 | 상태 | 비고 |
|---|------|:---:|------|
| 1 | 사전 백업 (`bkup/pre_profile_bootstrap_2026-07-27/`) | ✅ | CLAUDE.md·GEMINI.md·전역/프로젝트 설정 4종 |
| 2 | `install/bootstrap_profile.ps1` 작성 | ✅ | 4단계 + `-DryRun`/`-SkipMcp`/`-Validate` |
| 3 | V3~V7 검증 | ✅ | 아래 |
| 4 | **설계 변경** — `.new` → merge-block | ✅ | 계획서 §4.7-1 |
| 5 | 루트 `CLAUDE.md` 를 템플릿 산출물로 전환 | ✅ | 부트스트랩이 "이미 최신" 판정 = 조립 정확 |

### 검증 결과

| 검증 | 결과 |
|------|------|
| V3 구문 | ✅ parse error 0 |
| V4 멱등 | ✅ 2회차 전부 `skip` (JSON·CLAUDE.md 모두) |
| V5 설정 병합 | ✅ 기존 `customKey`·`permissions` 보존 + `outputStyle` 추가 |
| V6 경로 치환 | ✅ `profiles/` 전체에 절대경로 **0건**, 치환 결과가 지정 경로로 정확히 반영 |
| V7 선택적 건너뜀 | ✅ 경로 없음 → skip, `enabled:false` → skip, 나머지만 등록 시도 |
| merge-block 시나리오 4종 | ✅ 최초배치 / 멱등 / **부록 A 채운 뒤 보존** / 마커 없는 기존 파일 보존 |

### 구현 중 발견해 고친 결함 4건

전부 **검증 단계에서 잡혔다** — DryRun 과 2회 실행 비교가 없었다면 새 장치에서 터졌을 것들이다.

| # | 증상 | 원인 | 조치 |
|---|------|------|------|
| 1 | YAML 파싱 실패 (`did not find expected hexadecimal number`) | 치환을 **파싱 전에** 해서 Windows 경로가 YAML 문법으로 해석됨 — 큰따옴표 스칼라 안의 `\U` 가 유니코드 이스케이프로 읽힘 | 파싱 **후** 자료구조를 순회하며 치환(`Expand-PlaceholderDeep`) |
| 2 | `${workspace}` 가 리터럴로 남아 잘못된 경로 생성 직전 | `servers.yaml` 에 `vars:` 간접층을 두었으나 **읽는 주체가 없었음** | 간접층 제거, `${WORKSPACE_ROOT}` 직접 사용 |
| 3 | `CLAUDE.md` 가 매 실행마다 "변경됨" (멱등 실패) | `Set-Content` 가 값 끝에 **개행을 자동 추가** | `[System.IO.File]::WriteAllText` 로 정확히 쓰기 |
| 4 | merge-block 이 매 실행마다 "갱신" (멱등 실패) | 마커 정규식의 `\s*` 가 **개행까지 삼켜** 결과에서 개행 하나가 사라짐 | `[ \t]*` 로 좁힘 — `install.ps1` 보다 개선된 부분 |

### 계획과 달라진 것 (WP-27[WP-27]<!--r755489042361--> ③)

| 계획 | 실제 | 사유 |
|------|------|------|
| `CLAUDE.md` 는 기존 파일이 있으면 `.new` 로 저장 | **merge-block 주입** | `.new` 는 이식은 되지만 **유지가 안 된다** — 부록 A 를 채우는 순간 매 실행마다 수동 비교를 요구하고 원칙 개선이 자동 반영되지 않는다. repo 에 이미 검증된 merge-block 패턴이 있어 그것을 따랐다 |
| V6 = "출력에 `<data>` 0회" | **"`profiles/` 파일에 절대경로 0건"** | 부트스트랩은 자기 위치를 `repo = ...` 로 출력하므로 원래 기준은 달성 불가능했다. 검증하려던 진짜 명제로 교체 |

---

## Phase 2-1 — `GEMINI.md` 처리 (A안) ✅ 완료 (2026-07-27)

| # | 작업 | 상태 | 비고 |
|---|------|:---:|------|
| 1 | 부트스트랩 배치 대상을 목록화 (`$WorkspaceDocs`) | ✅ | `CLAUDE.md`, `GEMINI.md` |
| 2 | `Validate` 도 두 파일 + 마커 존재까지 확인 | ✅ | |
| 3 | `GEMINI.md` 전환 | ✅ | Gemini 고유 `## Gemini Added Memories` / `### Project Specifics` **마커 밖에 보존** |
| 4 | 실전 검증 — 템플릿 H1 1건 수정 → 두 파일 자동 갱신 | ✅ | 부록 A·Gemini 메모 그대로 유지 |

**드리프트가 실재했음을 확인했다** — `GEMINI.md` 의 27원칙은 구버전이었고,
2026-07-24 에 `CLAUDE.md` 에 추가된 WP-21[WP-21]<!--r476959438020--> 스냅샷 예외가 빠져 있었다.
수동 동기화가 실패한다는 증거가 파일 안에 있었다.

---

## Phase 3 — 검증·문서화 ✅ 완료 (2026-07-27)

| # | 작업 | 상태 | 비고 |
|---|------|:---:|------|
| 1 | `README.md` 갱신 | ✅ | 디렉터리 구조 · 프로필 적용 절 신설 · 「범위 밖」 재작성(편입분/잔여분 `boundary`) |
| 2 | `CHANGELOG.md` 항목 추가 | ✅ | `[Unreleased]` Added/Changed |
| 3 | 위키 갱신 | ✅ | `restore_wiki` → 편집 → `rebaseline` → `sync_wiki` |
| 4 | `walkthrough.md` 작성 | ✅ | |
| 5 | `glossary.md` 등재 (WP-25[WP-25]<!--r216374281733-->) | ⏭ | **해당 없음** — `ai_agent_skills` 에는 `glossary.md` 가 없다(위키가 그 역할). 신설은 사용자 판단 |
| 6 | V8·V9 | ⬜ | **실제 제3자 장치 필요** — 이 장치에서 대리 검증 불가 |

### 갱신한 위키 노트 5건

| 노트 | 변경 |
|------|------|
| `decisions/mcp-integration` | `draft` → `reviewed`. 조건 3가지 충족 표 · 구현 위치가 원안과 다른 근거 · 함정 2건 |
| `concepts/deployment-modes` | `none` 모드 추가 · **"배포와 적용의 `boundary`"** 절 신설 |
| `concepts/typed-manifest` | §4 `mode: none` 원리와 StrictMode 주의 |
| `guides/install-and-sync` | §2-1 프로필 적용 절차 |
| `index` | 「작업방식 프로필」 절 · mcp-integration 상태 반영 |

### ⚠️ 이번 작업에서 유발한 거짓 신선 (기록 필수)

`recompile_stale.py rebaseline` 은 **프로젝트 단위로만** 동작해 **15개 노트 전부**의 기준선이 갱신됐다.
실제 검토·갱신은 위 5건뿐이다.

**미검토 11건** — 기준선만 갱신되어 "신선"으로 보이지만 실제로는 검토되지 않았다:
`concepts/memory-sharing-isolation` · `concepts/multi-cli-mapping` · `concepts/skill-portability` · `concepts/unified-architecture` ·
`decisions/multi-cli-concurrent-conflict` · `decisions/stale-cleanup-prune` · `decisions/unified-git-repo` ·
`guides/register-skill` · `reference/cli-structure` · `reference/manifest-and-cli-commands` · `reference/skills-catalog`

→ 이 중 **`reference/manifest-and-cli-commands`** 는 배포·검증 명령 레퍼런스라
`bootstrap_profile.ps1` 이 빠져 실제로 낡았을 가능성이 높다. **다음 작업 시 우선 확인.**

---

## Phase 4 — 정합성 점검 및 인수 문서 ✅ 완료 (2026-07-27)

Phase 3 종료 후 **코드와 문서를 다시 대조**해 불일치 7건을 찾아 고쳤다.

| # | 종류 | 문제 | 조치 |
|---|------|------|------|
| A | 코드 | 마커 없는 파일 처리 메시지에 `CLAUDE.md` **하드코딩** — `GEMINI.md` 처리 시 잘못된 파일명 출력 | `$docName` 으로 교체 |
| B | 코드 | 단계 제목이 한 파일만 지칭 | `(CLAUDE.md · GEMINI.md)` |
| C | **선언-코드** | `optional: true` 3곳을 코드가 **읽지 않음** | 제거 + **"코드가 읽는 필드 8개"** 를 파일 상단에 명시 |
| D | 선언-코드 | `note:` 도 읽지 않음 | YAML 주석으로 강등 |
| E | 문서 | `profiles/README.md` 에 `GEMINI.md` 누락, "배치"→실제는 merge-block | 갱신 + `boundary` 그림 + 이름 유래 설명 |
| F | 문서 | `CLAUDE.template.md` 헤더가 한 파일만 언급 | 두 파일 명시 |
| G | 문서 | 계획서 머리글 파일 수 오기(6개 · memory 2) | 7개로 정정 |

**A·B 는 A안 적용 시 놓친 것이다.** 배치 대상을 목록화하면서 메시지 문자열을 함께 고치지 않았다.

**C·D 는 `vars:` 간접층과 같은 계열이다** — 선언에 코드가 읽지 않는 키를 두면 읽는 사람이 동작한다고 믿는다.
재발 방지로 `servers.yaml` 상단에 코드가 실제로 읽는 필드 8개를 못박았다.

### 인수 문서 신설

제3자 관점으로 문서를 훑어 **결정적 제약**을 발견했다 —
**layout B 때문에 clone 직후 `wiki/` 가 비어 있어 인수자는 위키를 볼 수 없다.**
위키에 아무리 잘 써 두어도 인수자에게는 존재하지 않는 문서다.
따라서 **repo 에 커밋된 문서만이 진입점**이다.

| 단계 | 이전 상태 | 조치 |
|------|-----------|------|
| 사전 준비 | ❌ 분산·누락(Node·uv·claude CLI·pwsh 버전) | `HANDOVER.md` §3 체크리스트 |
| 검증 | ❌ "무엇이 보이면 성공인지" 없음 | §5 (음성 검증 포함) |
| 문제 해결 | ❌ 없음 | §6 (증상 7건) |
| 운영 규칙 | ❌ 흩어짐 | §7 (5가지) |
| 절차 | ✅ README | **링크만** — 복사 금지 |

- **신설**: `HANDOVER.md`(repo 루트)
- **보완**: `README.md` 첫 문단에 HANDOVER 안내 · `wiki/guides/install-and-sync` §2-1 을 정본 링크로 축소 · `wiki/index` 에 인수자 진입점 표기

### 위키 sync 차단 — 안전장치가 동작함

`bootstrap_profile.ps1` 을 고친 직후 sync 가 **drift 감지로 차단**됐다(`[SKIP] 동기화 차단(stale 전파 방지)`).
그 파일을 `source:` 로 거는 두 노트가 자동으로 stale 판정된 것이다.
두 노트를 실제로 검토·갱신한 뒤 rebaseline → sync 로 해소했다.

> 다만 `rebaseline` 은 여전히 프로젝트 전체(15개)를 갱신하므로,
> **미검토 노트의 거짓 신선 상태는 아래 Phase 3 기록 그대로 유효하다.**

---

## 미결 — `GEMINI.md` 처리 (2026-07-27 신규)

루트에는 `CLAUDE.md` 와 **내용이 같은 `GEMINI.md`** 가 함께 있다(Antigravity 가 읽는다).

Phase 2 에서 `CLAUDE.md` 만 템플릿 산출물로 전환했으므로,
**지금 이 순간 두 파일이 갈라져 있다** — `GEMINI.md` 에는 중립화 전 원칙(dart analyze 등)이 그대로 남아 있다.

이것이 정확히 WP-21[WP-21]<!--r476959438020--> 이 경고하는 드리프트이며, 방치하면 Antigravity 세션에서 옛 규약이 적용된다.

| 안 | 내용 | 평가 |
|----|------|------|
| **A (권장)** | 부트스트랩이 `CLAUDE.md`·`GEMINI.md` **둘 다** 같은 템플릿으로 주입 | 드리프트 원천 차단. 마커가 HTML 주석이라 양쪽 모두 무해 |
| B | `GEMINI.md` 를 삭제하고 `CLAUDE.md` 로 일원화 | Antigravity 가 `GEMINI.md` 만 읽는다면 규약이 통째로 빠진다 — 확인 필요 |
| C | 그대로 두고 수동 동기화 | 반드시 어긋난다. 채택하지 않는다 |

→ **A 를 권장한다.** 부트스트랩의 배치 대상을 목록으로 바꾸면 되므로 변경량이 작다.

---

## 별건 — 이번 작업과 무관하나 관찰된 사항

- **`change-contract` 스킬이 Codex·Antigravity 에 미배포 상태다.**
  V1 기준선 출력에서 다른 4개는 `(skip) 이미 존재`인데 이것만 `junction 생성:` 으로 나왔다.
  즉 이 장치의 파일시스템 배포가 repo 보다 뒤처져 있다.
  이번 작업 범위 밖이므로 건드리지 않았다 — 해소하려면 `pwsh install/sync_all.ps1` 을 돌리면 된다.

---

## 변경이력

- **2026-07-27** — Phase 1 완료. `profiles/` 신설 6개 파일 + `manifest.yaml` 규칙 추가. V1·V2 검증 통과.
  작업 중 기존 ADR `decisions/mcp-integration`(draft, 2026-06-19)을 발견 — 이번 작업이 그 ADR 의 구현임을 확인했다.

- **2026-07-27** — 계획서 작성 및 승인. 미결 3건 확정(권장안 채택).

---

## 📖 용어 요약표 (WP-17[WP-17]<!--r615032407641-->)

| 용어 | 쉬운 설명 |
|------|-----------|
| 기준선(baseline) | 변경 전 상태를 미리 찍어 둔 기록. 전후 비교의 기준 |
| no-op | 아무 동작도 하지 않고 지나가는 것 |
| 중립화 | 특정 언어·프로젝트·도구에만 통하는 문구를 일반 표현으로 바꿔 이식 가능하게 만드는 일 |
| 드리프트(drift) | 원본과 사본이 갈라져 서로 어긋난 상태 |
| ADR | 아키텍처 결정 기록 — "왜 그렇게 정했나"를 그 시점 그대로 박제한 문서 |
| 음성 검증(negative test) | 금지한 것을 제대로 거절하는지 보는 시험 |
| 멱등(idempotent) | 여러 번 실행해도 결과가 같은 성질 |
