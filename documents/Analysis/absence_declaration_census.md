---
type: analysis
updated: 2026-08-28
status: reviewed
tag: t611926000753
---

# 「안 만들었다」 선언 — 작업공간 전수 (2026-08-28 스냅샷)

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **성격** | **박제** — 2026-08-28 의 실측이다. 뒤에 고치지 않는다 |
| **왜 쟀나** | 대기열 `Q-116` 이 *「선언이 아직 참인지 대조한다」* 를 물었다 |
| **어떻게** | 저장소 다섯의 머리글 표(앞 30행)를 훑었다 — 아래 명령 |
| **결론** | **다섯 행 중 넷이 참**이고, 결함은 참·거짓이 아니라 **자리**에 있다 |

> **이 문서가 쓰는 기호**([체계 §1.2](../documentation_system/010_notation.md)<!--r786734686802-->):
> **가장 자주 틀리는 곳** 은 🔴 · **확인된 사실** 은 🟢

---

## 1. 세는(count) 규칙

```bash
# 머리글 표(앞 30행)에서 «사슬 산출물이 없다» 고 말하는 행
python - <<'PY'
import re
from pathlib import Path
WS = Path(r'<workspace>')
ART = re.compile(r"MRS|OCD|SyRS|SDD_Top|Integration_Test|Implementation|Traceability")
ABSENT = re.compile(r"없다|안 만들|만들지 않|두지 않|제외|미채택|아직")
for repo in ("ai_agent_skills","md_to_video","triangle_game","supabase2","firebase_proj"):
    base = WS / repo / "documents"
    if not base.is_dir(): continue
    for p in sorted(base.rglob("*.md")):
        for i, l in enumerate(p.read_text(encoding="utf-8", errors="replace").splitlines()[:30]):
            s = l.strip()
            if s.startswith("|") and not s.startswith("|--") and ART.search(s) and ABSENT.search(s):
                print(f"[{repo}] {p.relative_to(WS/repo)}:{i+1}")
PY
```

🔴 **`Path` 에 POSIX 경로를 주면 0건이 나온다** — Windows 에서 `/c/...` 는 안 잡힌다.
실제로 이 실측에서 한 번 그렇게 돌려 **「없다」로 오독할 뻔했다.**

**훑은 것은 «머리글 표» 뿐이다** — 본문·변경이력의 서술은 대상이 아니다.
날것 19건 중 **Works 계획서의 「상위 링크가 없는 이유」**(체계 §5.9 가 이미 규격을 갖는다)와
변경로그 서술을 걷어내면 아래 다섯이 남는다.

## 2. 살아 있는 선언 — 다섯 행

| 저장소 | 자리 | 무엇이 없다고 하나 |
|---|---|---|
| `ai_agent_skills` | `README.md` 제외 | `MRS/` |
| `ai_agent_skills` | `OCD/OCD.md` 상위 | `MRS` |
| `ai_agent_skills` | `SyRS/000_SyRS_ai_agent_skills.md` 상위 | `MRS` |
| `supabase2` | `README.md` 제외 | `MRS`·`OCD`·`SyRS`·`SDD_Top` |
| `md_to_video` | `SyRS/000_SyRS_ai_agent_skills.md` 상위 | `MRS`·`OCD` — **「아직」** |

**`Traceability.md` §4.0 도 같은 말을 한다** — 머리글 표가 아니라 본문이라 위 다섯에 안 들었다.
그래서 `ai_agent_skills` 의 「`MRS` 가 없다」는 **네 곳**에 있다.

**선언이 아예 없는 쪽도 있다** — `triangle_game` 은 제품형 전면이라 실물이 다 있고,
`firebase_proj` 은 「상위 문서 \| 이 저장소에는 없다」로 **또 다른 라벨**을 쓴다.

## 3. 성격이 셋으로 갈린다

| 성격 | 무엇 | 조건 트리거 |
|---|---|---|
| **정의상** | 도구형의 `MRS` — 시장 요구가 **없다** | 🔴 **없다** |
| **범위상** | module형의 넷 — **제품 저장소에 있다** | 없다 |
| **조건부** | *「아직 필요가 없어」* | 🟢 **있어야 한다** |

🔴 **이 구분이 규격에 없다.** 그래서 정의상 제외와 조건부 미채택이 같은 칸에 섞여 적힌다.

## 4. 「만들 수 있는 상태」 판정

| 선언 | 판정 | 근거 |
|---|---|---|
| `ai_agent_skills` `MRS` | 🔴 **만들 수 없다** | 체계 §2.1 판별 순서 (1) — 적을 것이 없다 |
| `supabase2` 넷 | 만들면 안 된다 | 제품 단위라 상위 저장소가 갖는다 |
| `md_to_video` `MRS`·`OCD` | 🟢 **만들어야 한다** | **제품형 전면**이고 2단계가 그 자리다 |

**앞 둘은 조건이 아니라 성격이다** — 프로젝트 분류가 바뀌어야 뒤집힌다.

**`md_to_video` 는 선언도 참이고 조건도 찼다** — 막고 있는 것은 판단이 아니라 **순서**다.
그 2단계는 대기열 `Q-7` 의 몫이며 *「사용자가 시점을 지시한다」* 로 두고 있다.
🔴 그 저장소의 진척서가 적은 2단계 목록에 **`SyRS/` 가 아직 남아 있다** — 실물은 이미 있다.

## 5. 결함은 참·거짓이 아니라 «자리» 다

같은 사실이 **네 곳**에 있다.

```text
documents/README.md:14        제외 | `MRS/`(시장이 없다)
documents/OCD/OCD.md:12       상위 | … `MRS` 는 두지 않는다
documents/SyRS/000_SyRS_ai_agent_skills.md:15     상위 | … `MRS` 는 두지 않는다
documents/Traceability.md     §4.0  이 프로젝트에는 `MRS` 가 없다
```

체계 §5.3 이 *「같은 사실이 두 곳에 있으면 갈라진다」* 고 정한다.
**실제로 갈라졌다** — 2026-08-24 에 `README.md` 가 `OCD/` 를 **채택 범위와 제외 양쪽에** 적고 있었다.

🔴 **정본을 정하기 «전에» 검사를 만들면 네 곳을 다 잰다** — 하나를 고치면 나머지 셋이 운다.

## 6. 순서

| # | 무엇 | 왜 |
|:-:|---|---|
| 1 | 체계 §5.1.1 에 **그 행의 규격** | 라벨·성격·트리거를 정한다 |
| 2 | **정본을 하나로** | 나머지는 링크만 건다 |
| 3 | 기계 대조 | 제외 경로가 **실재하면** 운다 |

**3은 지금 돌려도 다섯 행이 다 통과한다** — 값은 앞으로에 있다.
취소선(`~~OCD/~~`)은 **이미 뒤집힌 기록**이라 대상에서 뺀다.

## 변경이력

- **2026-08-28** — 신설. 대기열 `Q-116` 의 선행 실측이다.
  **박제다** — 자리와 판정은 그때의 사실이라 뒤에 고치지 않는다.

## 용어 요약표

| 용어 | 쉬운 설명 |
|---|---|
| 제외 선언 | 머리글 표에서 **어떤 폴더를 안 만들었다**고 밝히는 행 |
| 정의상 제외 | 프로젝트 성격 때문에 **영영 없는** 것(도구형의 `MRS`) |
| 범위상 제외 | 다른 저장소에 **있어서** 여기 없는 것(module형) |
| 조건부 미채택 | *「아직 필요가 없어」* — 조건이 차면 만들어야 한다 |
| 사건 트리거 | 다시 볼 시점을 날짜가 아니라 **조건에** 붙이는 것 |
| SSOT | 한 사실의 **유일한 원본**. 여럿이면 갈라진다 |
