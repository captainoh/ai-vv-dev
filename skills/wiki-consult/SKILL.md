---
name: wiki-consult
description: >-
  Before doing development work (implement/change/debug/answer) on a project covered by the Dev_Wiki LLM wiki, consult the wiki first with a fast fan-out RAG: one search to find candidate notes, then read the few relevant notes (and only the sources you will act on) IN PARALLEL, verify against current code, and ground the work in that evidence. Prefers bulk file reads (Read/Grep over the vault); Obsidian MCP optional. Read-only consumption; the producer counterpart is wiki-compile.
version: 0.2.0
user-invocable: true
---

# wiki-consult

개발 작업(구현·수정·디버깅·질의응답) **전에** 컴파일된 위키를 **먼저 조회**해 근거 위에서 작업하게 만드는 소비 스킬. (생산 측은 `wiki-compile`.) 12_AI_Wiki_활용 §2(C)·§6·§7의 결정적 RAG를 구현하되, **왕복(round-trip)을 최소화하는 fan-out 형태**다.

> **속도 원칙(중요)**: 지연은 위키·MCP 데이터가 아니라 **직렬 다왕복**에서 온다. 한 단계씩 순차로 십수 번 호출하지 말고, **① 1회 검색 → ② 후보 노트를 한 턴에 병렬 읽기 → ③ 손댈 노트의 source만 병렬 검증 → ④ 1회 종합**으로 압축한다. 독립적인 읽기는 **반드시 한 메시지에서 병렬 호출**.

## 언제 쓰나
- 위키가 있는 프로젝트 코드를 **구현/수정/리팩토링/디버깅**하기 전.
- "이 기능이 어떻게/왜 동작하나"를 답하기 전. 교차 흐름(인증·매치메이킹·배포) 전.

## 0. 접근 우선순위 (기본 = 벌크 파일 읽기)
1. **기본: 파일 직접 읽기** — 통합 위키 `Dev_Wiki/wiki/`(또는 단일 프로젝트 `<project>/wiki/`)를 `Grep`/`Read`로 일괄. 통합 위키는 ~100노트로 작아 파일 읽기가 가장 빠르고 왕복이 적다. MCP 콜드 스타트·단건 제약 회피.
2. **옵션: Obsidian MCP** — 대화형으로 탐색하거나 파일 접근이 어려울 때. 도구(읽기 전용): `search-vault`·`read-note`·`list-available-vaults`. 단 **단건 read-note를 직렬로 남발하지 말 것**(느림). 볼트는 `Dev_Wiki/wiki`로 정조준.

## 1. 빠른 절차 (fan-out)
1. **후보 찾기 — 1회**: `Grep`으로 `Dev_Wiki/wiki`에서 키워드(프로젝트명+기능/증상) 검색하거나, 해당 `projects/<name>/index.md`를 읽어 관련 노트 링크를 추린다. (MCP면 `search-vault` 1회.)
2. **병렬 읽기 — 한 턴**: 1에서 고른 **후보 노트 K개를 한 메시지에서 병렬 `Read`**(MCP면 병렬 `read-note`). index/_moc/카테고리 노트를 따로따로 직렬로 읽지 않는다.
3. **lazy source 검증 — 손댈 것만**: 실제로 수정/판단에 쓸 노트의 `source:` 코드 파일만, **한 턴에 병렬 `Read`**. 모든 노트의 source를 다 열지 않는다.
4. **신선도 확인**: 읽은 노트의 `status`(reviewed 우선; `stale`이면 신뢰 보류→`wiki-compile` 권유). 이미 본문에 있으므로 추가 왕복 없음.
5. **종합 — 1회**: 수집한 노트+source로 계획/구현을 구성하고 출처를 `[[projects/<name>/...]]`·파일경로로 인용.

> 전형적 왕복: **검색 1 + 병렬 노트읽기 1 + 병렬 source 1 + 종합** ≈ 3~4턴. (순차 단건 방식의 십수 턴 대비 1/N.)

## 2. 규칙
- **읽기 전용**: 쓰기 도구(`create/edit/delete-note`) 금지. 위키 수정은 `wiki-compile`(단방향·사본 편집 금지).
- **위키는 지도, 코드는 영토**: 시그니처·상수·스키마는 `source` 코드로 확인. 위키는 SoR 아님.
- **concept(현재) vs decision(과거 스냅샷)** 구분. 전체 덤프 금지(index/MOC 관문으로 필요한 것만).
- **규모 맞춤**: 작은 작업이면 노트 1~2개만. lazy하게.

## 3. 대표 예 (fan-out)
| 작업 | 방식 |
|------|------|
| triangle_game 옵션 추가 | Grep "option\|bloc\|locator" → 후보(bloc-pattern·dependency-injection·coding-guide·project index)를 **한 턴 병렬 Read** → 손댈 노트의 source(lib/presentation/bloc_option, lib/locator.dart)만 **병렬 Read** → 종합 |
| 온라인 대전 버그 | `_moc/matchmaking` 읽어 관련 노트 링크 확보 → triangle_game `matchmaking-flow` + supabase2 `matchmaking-server`·`atomic-matchmaking` **병렬 Read** → 필요한 SQL source만 확인 |
| "왜 BLoC인가" | `decisions/why-bloc` 1개 Read → 인용 |

## 참고
- 소비 가이드: `Dev_Wiki/documents/architecture_design/12_AI_Wiki_활용.md`(§7 MCP 메커니즘).
- 생산 스킬: `wiki-compile`(11 §10) — 변경 후 위키 갱신으로 루프를 닫는다.
- 질의·병렬 레시피: [references/consult-recipes.md](references/consult-recipes.md)
