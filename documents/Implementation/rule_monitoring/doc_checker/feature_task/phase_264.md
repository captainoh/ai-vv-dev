---
type: phase
updated: 2026-10-28
status: closed
tag: t115293066951
---

## Phase 264 — `검사 R4` 가 TypeScript 선언 꼴을 알아본다 (2026-10-28)

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **상위** | [계획서](../feature_plan.md)<!--r923254708673--> · 앞 Phase [263](phase_263.md)<!--r762841348702--> |
| **대기열** | [Q-320](../../../../Project_Task/completed_601_630/entry_2026-10-28_r4_typescript.md)<!--r122471199828--> — `cloudflare_proj` 세션 인계(2026-10-24) |
| **변경 대상** | `scripts/check_docs.py` 의 `SOURCE_LANGS` «javascript» 수집 규칙 · `tests/test_lang_harvest.py` |
| **상태** | **닫았다**(2026-10-28) · 판 `v8.266` |

---

### 무엇이 틀렸나

`검사 R4` 는 문서가 백틱으로 가리킨 코드 이름이 소스에 «선언» 돼 있는지 대조한다.
javascript 수집 규칙이 `const 이름 =` 꼴만 읽어, 형을 붙인 선언(`export const X: 형 =`)과 `declare const X: 형;` 을 거두지 못했다.
그래서 코드에 있는 TypeScript 이름이 «없는 심볼» 로 울었고, 따르는 저장소는 맞는 이름의 백틱을 벗겨 경고를 피했다 — 검사가 지키려던 대조가 그 자리에서 꺼진다.

**실측(2026-10-28)** — 넓힌 규칙을 표에 바꿔 끼워 R4 를 돌렸다(파일은 안 고침).

| 저장소 | 지금 | 넓힌 뒤 |
|---|---|---|
| `cloudflare_proj` | 7 | **5** — `EMAIL_LOGIN` 2건만 사라짐(`build-constants.d.ts` 의 `declare const`) |
| `md_to_video` | 52 | 52 |
| `triangle_game` · `supabase2` · `firebase_proj` · 이 저장소 | 0 | 0 |

남은 다섯(첨부 셋 · `APP_AUTH` · `ALERT_TOKEN`)은 코드에 아직 없는 이름이다 — `Q-320` 의 «확인» 칸과 같다.

### 판단

- **선언 문법만 더한다** — 형을 붙인 `const`·`let`·`var` · `declare` · `interface` · `type X =` · `enum`(`const enum`) · 함수·클래스 앞의 `default`·`declare`·`abstract`.
  이름을 «언급» 한 줄은 여전히 안 거둔다 — 설계의 «정규식은 좁게 둔다»(넓히면 죽은 이름이 통과한다)를 지킨다.
- **설계는 고치지 않는다** — 언어 표가 javascript 를 «정규식으로 — 선언 문법이 같은 틀이다» 로만 적고 패턴을 적지 않는다. 그 문장은 그대로 참이다(사용자 결정 2026-10-28 · 권고안).
- **확장자는 더하지 않는다** — `.d.ts` 는 `.ts` 로 이미 읽힌다. HTML `<script>` 블록은 이 규칙을 빌려 쓰므로 함께 좋아진다.
- 수집을 넓히면 «있다» 가 늘 뿐이라 새 지적은 생길 수 없다 — 실측도 0.

### 단계

- [x] 0. 이 Phase · Project_Task «진행 중» 한 줄
- [x] 1. 코드 — javascript 규칙에 TypeScript 선언 꼴(여섯 정규식)
  - `const enum` 이 `const` 규칙에 «이름 `enum`» 으로 잡히지 않는지 함께 봤다 — `=`·`;` 가 없어 안 잡힌다(시험이 지킨다)
- [x] 2. 시험 — `test_typescript_declarations`(여덟 꼴) · `test_typescript_does_not_harvest_mentions`(비교식 · 주석 · 호출)
- [x] 3. 판 `v8.266` — 변경로그 · `.doccheck.json` · 이행표
- [x] 4. 마감 — 생성기 · `sync_all` · `check_all` · 이 Phase 닫기 · `Q-320` 을 완료로(닻 승계) · 커밋 · push

### 판

**올린다 — `v8.266`**(체계 §13.2 네 갈래 중 «검사 결과가 달라진다»). 이행표: 형을 붙인 선언의 백틱을 벗겨 피했다면 되돌려도 된다.

### 검증

| # | 통과 기준 |
|---|---|
| V1 | `cloudflare_proj` 의 R4 가 7 → 5 — `EMAIL_LOGIN` 두 건만 사라짐 |
| V2 | 다른 저장소의 R4 변화 0 |
| V3 | 새 시험 · 기존 언어 시험 · `check_all` 전체 통과 |
