---
type: changelog_entry
updated: 2026-10-28
status: reviewed
tag: t622596861532
---

# 2026-10-28 · v8.266 — `검사 R4` 가 TypeScript 선언 꼴을 알아본다

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **대상** | 검사기(`check_docs` 의 `SOURCE_LANGS` «javascript» 수집 규칙) — 규격 문장은 그대로다 |
| **색인** | [CHANGELOG](../CHANGELOG.md)<!--r562333878984--> |
| **성격** | **박제** — 그때의 사실이다 |
| **경위** | [doc_checker Phase 264](../../Implementation/rule_monitoring/doc_checker/feature_task/phase_264.md)<!--r115293066951--> · [Q-320](../../Project_Task/completed_601_630/entry_2026-10-28_r4_typescript.md)<!--r122471199828--> |

## 왜 올리나

**검사 결과가 달라진다** — [판올림판정]<!--r822839541044--> 네 갈래 중 첫째다.
TypeScript 를 쓰는 저장소는 `검사 R4` 의 «없는 코드 심볼» 이 줄 수 있다.

## 무엇이 바뀌었나

javascript 수집 규칙이 `const 이름 =` 꼴만 읽어, 형을 붙인 선언과 `declare` 를 «선언» 으로 거두지 못했다.
코드에 있는 이름이 «없다» 로 울었고, 따르는 저장소는 맞는 이름의 백틱을 벗겨 경고를 피했다.

이제 거두는 꼴:
- 형을 붙인 `const` · `let` · `var` — `export const X: Type =`
- `declare const X: Type;` — `.d.ts` 의 빌드 상수
- `interface X` · `type X =` · `enum X`(`const enum` 포함)
- 함수 · 클래스 앞의 `default` · `declare` · `abstract`

**선언 문법만 더했다** — 이름을 언급만 한 줄은 여전히 안 거둔다.

**실측(2026-10-28)** — `cloudflare_proj` R4 7 → 5(`declare const EMAIL_LOGIN` 의 두 건). 다른 저장소는 변화 없음.

## 따르는 쪽이 할 일

1. **형을 붙인 TypeScript 선언의 백틱을 벗겨 `검사 R4` 를 피했다면 되돌려도 된다** — 이제 그 이름을 «있다» 로 본다. 되돌리면 이름이 바뀌었을 때 다시 잡힌다.
2. TypeScript 를 안 쓰는 저장소는 할 일이 없다.
