---
name: wiki-consult
description: >-
  Consult the Dev_Wiki archive as a SECONDARY reference. IMPORTANT — project notes (Pass A, Dev_Wiki/wiki/projects/*) were FROZEN on 2026-07-27 and are no longer updated; treat them as a dated snapshot, never as current fact. For current fact, read the project's own documents/ and code FIRST. This skill is still useful for two things: (a) getting a rough map of where things live when you have no idea where to start, and (b) cross-project comparison via Dev_Wiki/wiki/_moc/* (tech stack, deploy, auth), which IS still maintained. Anything you take from a frozen note must be re-verified against code before you act on it. Read-only; the producer counterpart is wiki-compile.
user-invocable: true
---

# wiki-consult

> [!WARNING]
> ## 2026-07-27 — 프로젝트 노트(Pass A) 동결
>
> `Dev_Wiki/wiki/projects/*` 는 **더 이상 갱신되지 않는다.** 이 스킬의 역할이 바뀌었다.
>
> | | 이전 | **지금** |
> |---|---|---|
> | 순서 | 위키를 **먼저** | **`documents/` 를 먼저**, 위키는 보조 |
> | 신뢰도 | 최신 요약 | **동결 시점 스냅샷** — 쓰기 전 코드로 재확인 필수 |
> | `_moc/*` | 횡단 색인 | **유지** — 여전히 유효 |
>
> **여전히 쓸모 있는 두 경우**
> (1) 어디서 시작할지 감이 없을 때 대략의 지도를 얻는 용도
> (2) `_moc/*` 로 여러 프로젝트를 비교할 때
>
> **경위 문서는 사라졌다**(2026-09-09 확인) — `documentation_system_v5.md` 는 쪼개졌고 그 `§9` 를 그대로 받은 자리가 없다. **위 세 가지가 근거의 전부다.**

개발 작업(구현·수정·디버깅·질의응답) 시 **동결된 위키 아카이브를 보조로 조회**하는 소비 스킬. (생산 측은 `wiki-compile`.)
**왕복(round-trip)을 최소화하는 fan-out 형태**로 읽는다.

> **속도 원칙(중요)**: 지연은 위키·MCP 데이터가 아니라 **직렬 다왕복**에서 온다. 한 단계씩 순차로 십수 번 호출하지 말고, **(1) 1회 검색 → (2) 후보 노트를 한 턴에 병렬 읽기 → (3) 손댈 노트의 source만 병렬 검증 → (4) 1회 종합**으로 압축한다. 독립적인 읽기는 **반드시 한 메시지에서 병렬 호출**.

## 언제 쓰나
- 위키가 있는 프로젝트 코드를 **구현/수정/리팩토링/디버깅**하기 전.
- "이 기능이 어떻게/왜 동작하나"를 답하기 전. 교차 흐름(인증·매치메이킹·배포) 전.

## 0. 어디를 읽나 — **항상 `Dev_Wiki/wiki/`** (레이아웃 B) [wiki-consult §0]<!--t974762045676-->

이 워크스페이스는 **레이아웃 B**를 쓴다.

| | 위치 | git | 조회 대상? |
|---|---|---|---|
| **금고(원본·커밋됨)** | `Dev_Wiki/wiki/` | ✅ | ✅ **여기만 읽는다** |
| 프로젝트 작업 사본 | `<project>/wiki/` | ❌ gitignore | ❌ **비어 있을 수 있다** |

> ⚠️ **`<project>/wiki/` 가 비어 있어도 "이 프로젝트는 위키가 없다"고 결론짓지 마라.**
> 클론 직후엔 원래 비어 있다(`restore_wiki.py` 로 복원하기 전까지).
> 조회는 언제나 커밋된 금고 `Dev_Wiki/wiki/projects/<name>/` 에서 한다.

### 접근 우선순위 (기본 = 벌크 파일 읽기)
1. **기본: 파일 직접 읽기** — `Dev_Wiki/wiki/` 를 `Grep`/`Read` 로 일괄. 금고가 ~130노트로 작아 파일 읽기가 가장 빠르고 왕복이 적다. MCP 콜드 스타트·단건 제약 회피.
2. **옵션: Obsidian MCP** — 대화형 탐색이 필요하거나 파일 접근이 어려울 때. 도구(읽기 전용): `search-vault`·`read-note`·`list-available-vaults`. 단 **단건 `read-note` 를 직렬로 남발하지 말 것**(느림). 볼트는 `Dev_Wiki/wiki` 로 정조준.

### 수록 프로젝트 (2026-07-12 기준)
`triangle_game` · `supabase2` · `python` · `ai_agent_skills` · `firebase_proj` · `md_to_video`
→ 각 프로젝트의 관문은 `Dev_Wiki/wiki/projects/<name>/index.md`, 전체 관문은 `Dev_Wiki/wiki/index.md`.

## 1. 빠른 절차 (fan-out)
1. **후보 찾기 — 1회**: `Grep`으로 `Dev_Wiki/wiki`에서 키워드(프로젝트명+기능/증상) 검색하거나, 해당 `projects/<name>/index.md`를 읽어 관련 노트 링크를 추린다. (MCP면 `search-vault` 1회.)
2. **병렬 읽기 — 한 턴**: 1에서 고른 **후보 노트 K개를 한 메시지에서 병렬 `Read`**(MCP면 병렬 `read-note`). index/_moc/카테고리 노트를 따로따로 직렬로 읽지 않는다.
3. **lazy source 검증 — 손댈 것만**: 실제로 수정/판단에 쓸 노트의 `source:` 코드 파일만, **한 턴에 병렬 `Read`**. 모든 노트의 source를 다 열지 않는다.
4. **신선도 확인**: 읽은 노트의 frontmatter `status` 를 본다(이미 본문에 있으므로 추가 왕복 없음).
   - `reviewed` / `draft` → 근거로 쓰되, **손댈 부분은 `source:` 코드로 재확인**(3단계).
   - **`stale` → 그 노트를 근거로 삼지 마라.** 근거 코드가 바뀐 뒤 노트가 안 고쳐진 상태다. `source:` 의 코드를 직접 읽어 판단하고, 사용자에게 `wiki-compile` 로 재컴파일할 것을 알린다.
   - 노트가 아예 없거나 프로젝트가 미수록이면 **위키 없이 코드로 진행**한다(추정으로 채우지 말 것).
5. **종합 — 1회**: 수집한 노트+source로 계획/구현을 구성하고 출처를 `[[projects/<name>/...]]`·파일경로로 인용.

> 전형적 왕복: **검색 1 + 병렬 노트읽기 1 + 병렬 source 1 + 종합** ≈ 3~4턴. (순차 단건 방식의 십수 턴 대비 1/N.)

## 2. 규칙
- **읽기 전용**: 쓰기 도구(`create/edit/delete-note`) 금지. **금고(`Dev_Wiki/wiki/`)를 절대 고치지 마라** — 다음 동기화가 "사본 오염"으로 차단한다. 위키 수정은 `wiki-compile` 이 담당한다(복원 → 프로젝트에서 편집 → 동기화).
- **읽는 곳은 금고 한 곳** ([wiki-consult §0]<!--r974762045676-->). 프로젝트의 `wiki/` 는 gitignore 된 작업 사본이라 비어 있거나 낡았을 수 있다.
- **위키는 지도, 코드는 영토**: 함수 시그니처·상수·설정값·스키마는 반드시 `source:` 코드로 확인한다. 위키는 최종 근거가 아니다.
- **원천 문서보다 코드가 이긴다**: 노트와 코드가 다르면 코드가 맞다(노트가 낡았거나 원천 문서 자체가 낡았을 수 있다).
- **concept(현재) vs decision(과거 스냅샷)** 구분. ADR은 그때의 판단을 박제한 것이라 현재 코드와 다를 수 있다. 전체 덤프 금지(index/MOC 관문으로 필요한 것만).
- **규모 맞춤**: 작은 작업이면 노트 1~2개만. lazy하게.

## 3. 대표 예 (fan-out)
| 작업 | 방식 |
|------|------|
| triangle_game 옵션 추가 | Grep "option\|bloc\|locator" → 후보(bloc-pattern·dependency-injection·coding-guide·project index)를 **한 턴 병렬 Read** → 손댈 노트의 source(lib/presentation/bloc_option, lib/locator.dart)만 **병렬 Read** → 종합 |
| 온라인 대전 버그 | `_moc/matchmaking` 읽어 관련 노트 링크 확보 → triangle_game `matchmaking-flow` + supabase2 `matchmaking-server`·`atomic-matchmaking` **병렬 Read** → 필요한 SQL source만 확인 |
| "왜 BLoC인가" | `decisions/why-bloc` 1개 Read → 인용 |
| md_to_video 자막이 안 먹음 | Grep "subtitle\|자막" → `concepts/subtitle-two-consumers`(자동 자막 ↔ 씬 자막 비상속) + `reference/config-keys` **병렬 Read** → `source:` 의 `agent1(resolve_caption_style)` 확인 |
| md_to_video 에 기능 추가 | `concepts/deterministic-core-boundary`(AI 경계·코어 무변경) + `concepts/incremental-cache`(새 렌더 인자는 스텝 인자에 넣어야 캐시 무효화) **병렬 Read** → 해당 코드 확인 |

## 참고
- **레이아웃·운영: `Dev_Wiki/README.md`** (원본은 금고, 프로젝트 wiki는 작업 사본).
- 소비 가이드: `Dev_Wiki/documents/architecture_design/12_AI_Wiki_활용.md`(§7 MCP 메커니즘).
- 생산 스킬: `wiki-compile` — 변경 후 위키 갱신으로 루프를 닫는다.
- 질의·병렬 레시피: [references/consult-recipes.md](references/consult-recipes.md)

## 변경 이력
- **0.3.0 (2026-07-12)** — **레이아웃 B 반영.** 조회 대상을 **커밋된 금고 `Dev_Wiki/wiki/` 한 곳으로 고정**했다.
  프로젝트의 `wiki/` 는 gitignore 되어 클론 직후 비어 있는데, 그걸 보고 "위키 없음"으로 오판하던 문제를 막는다.
  `stale` 노트 대처를 실행 가능한 지시로 구체화(근거로 쓰지 말고 source 코드를 읽어라),
  "원천 문서보다 코드가 이긴다" 규칙 추가, 수록 프로젝트 목록(md_to_video 포함)과 대표 예시 보강.
- **0.2.0** — fan-out 병렬 읽기 절차 도입(직렬 다왕복 제거), MCP를 옵션으로 강등.
