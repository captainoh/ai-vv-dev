---
type: phase
updated: 2026-11-25
status: closed
tag: t891862800959
---

## Phase 279 ✅ — 검토 화면의 화면 글을 사전 이름으로 (2026-11-25)

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **상위** | [계획서](../feature_plan.md)<!--r682138365086--> · 설계 [DD-SK-15](../../../../SDD/030_SDD_skills/0512_chain_review.md)<!--r396503242110--> · [DD-SK-13](../../../../SDD/030_SDD_skills/0512_chain_review.md)<!--r437301324414--> |
| **조율** | [계획서](../../../../Works/chain_review_layout_i18n/work_plan.md)<!--r515171758089--> — `Q-512` · `Q-526` 의 Phase 넷 중 첫째 |
| **요구** | [SR-236]<!--r256496416803--> · [SR-238]<!--r448547996114--> |
| **변경 대상** | `obsidian/chain-review/src/engine/i18n.ts`(새) · `obsidian/chain-review/src/messages.d.ts`(새) · `tests/test_chain_review_plugin.py` · `obsidian/chain-review/src/main.ts` · `obsidian/chain-review/src/view.ts` · `obsidian/chain-review/src/engine/collect.ts` · `obsidian/chain-review/esbuild.config.mjs` · `obsidian/chain-review/test/engine.test.ts` · `scripts/messages/ko.json` · `scripts/messages/en.json` |
| **상태** | **닫았다**(2026-11-25) — 설계 보완 승인(사람 «보완 승인 권고대로») 뒤 |

---

### 무엇을 하나

**동작은 그대로 두고, 화면 글을 사전 이름으로 옮긴다** — 다음 Phase 의 새 화면 글이 처음부터 사전으로 들어가게 하려는 것이다.

- **고르는 길**: 플러그인 설정 «표시 언어» → 편집기의 화면 언어 → 한국어. 고른 언어의 사전이 없으면 다음 차례.
  고르는 함수는 엔진 쪽(편집기 없이 시험이 돈다)에 둔다.
- **꺼내는 길**: 이름으로 꺼내고 `{자리}` 를 채운다. 사전에 없는 이름은 이름 자체를 낸다.
- **옮김**: 화면 · 설정 · 알림 · 엔진의 기준 안내(`원격 없음` 따위)를 `chain_review.<갈래>` 이름으로.
  엔진은 문장 대신 이름과 자리 값을 돌려준다.
- **싣기**: 빌드가 `scripts/messages/` 의 언어 파일을 모두 읽어 플러그인에 싣는다 — 언어마다 코드 줄을 두지 않는다.
- **시험**: 이름을 단언한다. 문장 단언은 «한국어 사전의 문장이 옮기기 전 화면 글과 같은가» 한 자리에만 둔다.

### 한 것(2026-11-25)

- `src/engine/i18n.ts`(새) — 언어 고르기 · 이름으로 꺼내기 · `{자리}` 채우기 · 이 창 이름만 고르기. 편집기 없이 시험이 돈다.
- `esbuild.config.mjs` — `scripts/messages/` 의 언어 파일을 모두 읽어 모듈 `chain-review-messages` 로 싣는다(언어마다 줄이 없다) · `src/messages.d.ts`(새)가 그 모듈의 꼴을 적는다.
- `main.ts` · `view.ts` — 화면 글 64 이름으로 옮김 · 설정에 «표시 언어»(비우면 Obsidian 을 따름) · 바꾸면 열린 화면을 다시 그린다(명령 이름은 다시 켤 때).
- `collect.ts` — 기준 안내(`원격 없음` 따위)를 문장 대신 이름과 자리 값으로 돌려준다.
- `scripts/messages/ko.json` · `en.json` — `chain_review.*` 64 이름을 `check_all.*` 앞에 더함(나머지 줄 순서 그대로).
- 시험: 엔진 시험에 언어 여섯(차례 · 빈 이름 · 소스가 묻는 이름이 모든 사전에 · 이 창 이름만 · 사전 한 벌로 언어 더하기 · 옮기기 전 문장과 같음 한 자리) · `tests/test_chain_review_plugin.py` 의 문장 단언 하나를 이름 단언으로.
  - 결과: `node --test` 27 통과 · Python 시험 셋 26 통과 · `npm run build` 성공.

### 잰 것 — 설계 «미정» «실어 가는 범위»(2026-11-25)

| 무엇 | 값 |
|---|---|
| 한국어 사전 전체(JSON 직렬화) | 178,636 바이트 |
| 그중 `chain_review.*` | 4,386 바이트(2.5%) |
| `chain_review.*` 만 실은 `main.js`(두 언어) | 58.9 KB |

**권고: `chain_review.*` 만 싣는다**(지금 코드가 그렇게 한다) — 사전 전체면 언어마다 약 175 KB 가 더해져 플러그인이 일곱 배 가까이 커진다.
설계 문장은 보완 승인(사람 «보완 승인 권고대로» · 2026-11-25)을 받아 고쳤다.
이 Phase 가 요구 [SR-236]<!--r256496416803--> · [SR-238]<!--r448547996114--> 을 충족시킨다(설계 [DD-SK-15]<!--r396503242110-->).

## 용어 요약표

| 용어 | 쉬운 설명 |
|---|---|
| 사전 | 언어마다 «이름 → 문장» 을 적은 파일(`scripts/messages/<언어>.json`) |
| 싣기 | 빌드가 사전 내용을 플러그인 파일 안에 넣는 일 — 플러그인은 보관함에서 돌아 저장소 파일을 읽지 않는다 |
