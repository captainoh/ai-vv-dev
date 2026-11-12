---
type: analysis
updated: 2026-11-13
status: reviewed
tag: t508622456950
---

# Antigravity 에서 hook 이 침묵하는 자리 — 코드 읽기로 가른 것 (2026-11-13 스냅샷)

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **진입점** | [문서 지도](../README.md)<!--r230848911510--> |
| **물음** | 문서 체계를 Antigravity 로 운영할 때 hook 이 침묵하거나 오탐을 내는 자리는 어디인가 — `Q-403`(답변 측정이 늘 침묵하나) · `Q-376`(적재 상한 여유) 포함 |
| **답** | **답변 측정(`hook H5`)은 그 harness 에서 세 자리에서 침묵한다**(코드 읽기 · 실세션 미측정). 셸 명령 막기(`hook H12`)는 배포에서 빠진다. 나머지 hook 은 공용 모듈이 그 harness 꼴을 받는다. 지침 적재 쪽은 파일이 없다는 것까지만 확인했다 |
| **작업** | [W7 계획서](../Works/antigravity_alignment/work_plan.md)<!--r577451697782--> — 고침은 그 묶음이 한다 |
| **성격** | **박제** — 2026-11-13 의 코드(`main` `282282cf`)와 배포 파일을 읽은 결과다. 이후 갱신하지 않는다(`작업 원칙 WP-21`[WP-21]<!--r476959438020-->) |

---

## 1. 출발 — 지워진 문서의 «물음» 만 쓴다

2026-11-12 Antigravity 세션이 같은 물음의 분석 문서를 썼으나, 근거로 든 파일(`hooks/rule_watchdog/` 등)이 저장소와 git 이력에 없어 사람 지시로 지웠다.
여기서는 그 문서의 **주장을 사실로 쓰지 않는다** — 그 문서가 «결함» 으로 든 꼴 일곱을 지금 실물로 하나씩 다시 잰다.

## 2. 무엇을 읽었나

| 대상 | 판 · 시점 |
|---|---|
| `hooks/hooks.json` · `hooks/harness.py` · `hooks/*.py` · `scripts/check_answer.py` | `main` `282282cf`(2026-11-13) |
| `adapters/claude_hooks_to_antigravity/handler.ps1` | 같은 판 |
| 생성된 `~/.gemini/config/hooks.json` | 2026-11-12 22:11 생성 — 읽기만 |
| 작업공간 `.answer_metrics.jsonl` | 2026-11-13 — 줄 수와 `harness` 값만 셌다 |
| [Antigravity 구조](../Reference/antigravity_structure.md)<!--r314771297109--> · 감시 설계 [SDD_RM §18.1]<!--r401307888084--> | 같은 날 |

**재지 않은 것** — 실제 Antigravity 세션. 사람이 할 차례는 [W7 계획서](../Works/antigravity_alignment/work_plan.md)<!--r577451697782--> 3.3 절이고, 이 문서를 쓴 때 **사람 실측 대기** 였다.

## 3. 답변 측정(`hook H5`) — 세 자리에서 침묵한다

| # | 자리(코드) | 하는 것 | 그 harness 에서 |
|:-:|---|---|---|
| 1 | `check_answer.py` 320 · 340 행 | 루트를 `args.root or payload.get("cwd") or "."` 로 잡아 문서 체계 표지 문을 묻는다 | 어댑터가 `--root "${CLAUDE_PROJECT_DIR}"` 를 뺀다(`handler.ps1` 53 ~ 54 행) · payload 실측 키에 `cwd` 가 없다(Reference «stdin» 행) → `"."` = hook 이 도는 폴더 = 설정 파일이 있는 폴더 → 문 밖 → 침묵 |
| 2 | 같은 파일 323 행 | 대화 기록 경로를 `payload.get("transcript_path")` 로만 읽는다 | 그 harness 는 `transcriptPath` 로 준다 → 경로 없음 → 침묵(stderr 한 줄 · 모델에 안 닿는다). 공용 `harness.transcript_path()`(66 ~ 69 행)는 두 꼴을 다 읽는다 — 이 검사기만 안 쓴다 |
| 3 | 같은 파일 71 ~ 91 행 `last_turn_text` | Claude 전사 꼴(`type` 이 사용자 · 어시스턴트 · 본문 블록)만 모은다 | 그 harness 의 전사는 사용자 입력 행 · 도구 호출 행 꼴(snake_case — 공용 모듈의 Antigravity 전사 읽기가 아는 꼴) → 빈 글 → 침묵 |

**셋 다 오류 없이 지나간다** — [조용한실패셋]<!--r560182962547--> 과 같은 꼴이다.
대기열의 방안(«루트를 `harness.project_root` 로 잡는다»)은 1 만 고친다.
그 함수도 `cwd` 를 **먼저** 본다(`harness.py` 146 ~ 148 행) — payload 에 `cwd` 가 있다면 docstring 이 «쓸 수 없다» 한 값을 그대로 돌려준다. 있는지는 모른다.

**간접 증거** — 답변 측정 기록 190 행이 전부 `"harness": "claude"` 이고 `antigravity` 는 0 행이다.
기록의 첫 행은 2026-11-11 이고, 그 사이 Antigravity 대화 기록이 2026-11-12 22:08 ~ 23:06 에 셋 남았다(생성된 설정은 22:11).
그 세션들이 문서 체계 저장소를 열었는지 · hook 이 돌았는지는 안 봤다 — 실증이 아니다.

**같은 꼴을 다른 hook 에서 찾았다** — 명령과 결과:

```text
grep -rn "project_root(\|payload.get(\"cwd\")" hooks scripts --include=*.py
  hooks/doc_check_notice.py:266   base = Path(payload.get("cwd") or os.getcwd())        ← 상대 경로를 풀 때만 쓴다
  hooks/doc_check_notice.py:454   harness.project_root(payload) or os.getcwd()
  hooks/session_close_notice.py:864 · hooks/session_handoff_notice.py:183 · hooks/surface_check_notice.py:314   harness.project_root(...)
  scripts/check_answer.py:320 · 340   payload.get("cwd")                                   ← 공용 함수를 안 쓴다
grep -rn "\"transcript_path\"" hooks scripts --include=*.py   (harness.py 밖)
  scripts/check_answer.py:323 만
```

`doc_check_notice.py` 266 행은 전사 안의 **상대** 경로를 풀 때만 쓰인다 — 그 harness 의 편집 경로가 절대인지는 안 쟀다.

## 4. 그 문서가 든 꼴 일곱

| # | 꼴 | 판정 | 근거 |
|:-:|---|---|---|
| E1 | 도구 이름 | **아니다**(편집 감시) | 어댑터의 매처 대응표(`handler.ps1` 44 ~ 48 행)가 편집 도구 이름 다섯으로 바꾸고, 생성된 파일에 그렇게 실렸다. 셸 명령 막기는 E4 로 빠진다 |
| E2 | 응답 키(되먹임 꼴) | **아니다** | 공용 되먹임이 이벤트마다 꼴을 가른다 — [DD-RM-47]<!--r798789102530--> |
| E3 | 전사 경로 | **일부 맞다** | 3 절의 2 — `check_answer.py` 하나 |
| E4 | 차단 응답 꼴 | **맞다(빠짐)** · 꼴은 **모른다** | 어댑터의 이벤트 대응표(`handler.ps1` 30 ~ 35 행)에 `PreToolUse` 가 없어 `hook H12` 가 «모르는 이벤트» 로 버려진다 — 생성된 파일에 `PreToolUse` 가 없다. 감시 설계 `§3.16` «다른 harness» 칸이 이미 «미정» 으로 적었다 |
| E5 | 하위 에이전트 종료 이벤트 | **모른다** | 원본 `hooks.json` 에 그 이벤트가 없어 옮길 것이 없다 |
| E6 | 떼어 낸 작업 폴더에 `GEMINI.md` 가 없다 | **맞다(파일)** · 적재는 **모른다** | 떼어 낸 폴더는 작업공간 밖이다. Claude 도 같다 — 그 폴더에서 연 Claude Code 세션에 작업공간 `CLAUDE.md` 가 안 실렸다(대기열 `Q-412`) |
| E7 | 저장소별 지침이 안 실린다 | **맞다(파일)** · 적재는 **모른다** | 저장소에 `GEMINI.md` · `AGENTS.md` 가 없다 |
| — | 그 문서의 근거 넷 | **아니다** | `hooks/rule_watchdog/` 없음 · 생성된 이벤트는 `PreInvocation` · `PostToolUse` · `Stop` · `PostInvocation` |

## 5. 적재 상한(`Q-376`)

작업공간 `GEMINI.md` 23,990 바이트(2026-11-13 · `wc -c` · 11-06 과 같다) · `CLAUDE.md` 23,400.
상한 24,000 은 [2026-09-15 대화형 실측](antigravity_interactive_rules.md)<!--r172305371175--> 값이고 다시 재지 않았다.

## 6. 한계

- 실세션 미측정 — 판정의 «맞다» 는 코드가 그렇게 짜였다는 뜻이다. payload 에 `cwd` 가 있는지(H1) · 기록이 안 남는지(H2) · 상한(H3) · 떼어 낸 폴더의 지침(H4)은 사람 몫이다.
- 생성된 설정은 2026-11-12 판이다 — 그 뒤 원본이 바뀌었으면 다시 생성해야 같다.

## 변경이력

- **2026-11-13** — 작성(Claude Opus 5.5 · `W7` 작업자 AI 세션).

## 용어 요약표

| 용어 | 쉬운 설명 |
|---|---|
| 침묵 | hook 이 오류 없이 아무것도 안 하고 지나가는 것 |
| 표지 문 | `.doccheck.json` 이 있는 저장소 안에서만 hook 이 돌게 하는 문턱 |
| 떼어 낸 작업 폴더 | 원래 폴더와 다른 자리의 git worktree |
| 적재 상한 | Antigravity 가 지침 파일을 앞에서부터 싣는 최대 바이트 |
