---
type: changelog_entry
updated: 2026-10-30
status: reviewed
tag: t443265453009
---

# 2026-10-30 · v8.274 — `검사 R4` 가 Dart 선언 꼴 · 세 언어의 읽는 자리를 알아보고 문서 이름을 뺀다

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **대상** | 검사기(`check_docs` 의 `SOURCE_LANGS` «dart» · «javascript» · «powershell» · «sql» 수집 규칙 · `R4` 의 문서 이름 빼기) · [검사목록]<!--r111260224460--> 의 `R4` 행 한 줄 |
| **색인** | [CHANGELOG](../CHANGELOG.md)<!--r562333878984--> |
| **성격** | **박제** — 그때의 사실이다 |
| **경위** | [doc_checker Phase 265](../../Implementation/rule_monitoring/doc_checker/feature_task/phase_265.md)<!--r424386928676--> · triangle_game 대기열 항목의 A단계(검사기) · 사용자 결정 «(1) Q-367 A 의 권고안으로 간다.» · «승인한다» |

## 왜 올리나

**검사 결과가 달라진다** — [판올림판정]<!--r822839541044--> 네 갈래 중 첫째다.
Dart 를 쓰는 저장소 · Dart · TypeScript · PowerShell 코드가 환경 변수를 읽는 저장소 · 번호 붙은 문서 이름을 백틱으로 적은 저장소는 `검사 R4` 의 «없는 코드 심볼» 이 줄 수 있다.

## 무엇이 바뀌었나

dart 수집 규칙이 `void` · `Future<…>` · `int` · `double` · `bool` · `String` 으로 시작하는 메서드만 읽었다.
`static` 선언 · 형을 앞에 둔 필드 · 다른 반환형의 메서드가 «없다» 로 울었다.
환경 변수의 «읽는 자리» 도 Python 만 읽었다.

이제 거두는 꼴:
- Dart 선언 — 앞머리(`static` · `final` · `const` · `late` · 애너테이션) · 아무 반환형 · getter · setter · `factory` · 그 파일이 선언한 클래스의 이름 붙은 생성자 · `enum` · `mixin` · `extension` · `typedef`
- Dart 읽는 자리 — `bool/int/String.fromEnvironment('X')` · `Platform.environment['X']` · 설정 키 문자열 상수(값이 전대문자 · 밑줄 꼴일 때만)
- TypeScript · JavaScript 읽는 자리 — `Deno.env.get('X')` · `process.env.X` · `process.env['X']` · `import.meta.env.X`
- PowerShell 읽는 자리 — `$env:X` · `[Environment]::GetEnvironmentVariable('X')`
- SQL — 스키마를 붙인 이름(`public.fn`)

**선언 문법과 읽는 자리만 더했다** — 호출 · 주석의 언급은 여전히 안 거둔다.

**문서 이름을 뺀다** — 문서 파일 이름과 거기서 번호 앞머리를 뗀 이름(`070_SDD_UI.md` → SDD_UI)은 코드 이름이 아니다.
번호를 떼면 전대문자 · 밑줄 꼴이 되어 세 꼴의 전제(«파일 이름이 결코 갖지 않는 꼴»)가 깨졌다.

**실측(2026-10-30)** — triangle_game 사본 주 루트 `R4` 409 → 65 · backend 17 → 8.
다른 저장소(ai_agent_skills · md_to_video · cloudflare_proj · supabase2 · firebase_proj)는 변화 없음.

## 따르는 쪽이 할 일

1. **고칠 파일은 없다** — `검사 R4` 가 줄기만 한다.
2. **Dart · 읽는 자리의 이름이 «없는 심볼» 로 울어 맞는 이름의 백틱을 벗겨 피했다면 되돌려도 된다** — 되돌리면 이름이 바뀌었을 때 다시 잡힌다.
3. **문서 이름은 `R4` 에서 빠진다** — 그 이름 때문에 백틱을 벗겼다면 되돌려도 된다.
