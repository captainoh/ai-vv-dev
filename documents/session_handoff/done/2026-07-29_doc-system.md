---
type: runbook
updated: 2026-07-29
status: closed
tag: t825453428091
---

> [!NOTE]
> **2026-07-29 마감 — 판정 근거**(체계 §2.4)
>
> | §2 항목 | 판정 | 근거 |
> |---|---|---|
> | 1 미커밋 5건 | ✅ **완료** | `git status` 깨끗 (남은 1건은 마감 후 추가분) |
> | 2 W2 48건 | ⏳ 미완 | `Project_Task.md` 예정 **6번** |
> | 3 `check_docs.py` 타 프로젝트 | ✅ **완료** | `triangle_game` 에 적용, 오류 0 — 예정 7번은 그 뒤 정리 |
> | 4 `session-handoff` skill | ⏳ 미완 | `Project_Task.md` 예정 **8번**(사건 트리거로 등재됨) |
>
> **부분 완료지만 닫는다** — 남은 2·4 가 **`Project_Task.md` 에 링크와 함께** 있어
> 이 런북 없이 재개할 수 있다(§1.4 «닫을 수 있는 조건»).

# 세션 런북 — 2026-07-29 · `ai_agent_skills` 문서 체계

> [!IMPORTANT]
> **재개 도구다.** 세션 기록이 아니다 — 결정·측정·이력은 여기 없다(§3 이 가리킨다).
> **다음 세션이 시작할 때** 이 파일을 읽고 `Project_Task.md` 로 완료를 판정해 처리한다(체계 §2.4).
> 작업공간 루트는 **git 저장소가 아니다** — 영속 가치가 있는 것을 담지 않는다.

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **다음에 할 일** | 🔴 **미커밋 5건 커밋** — §4 에 메시지 권고안 |
| **그다음** | `supabase2` 흡수 (**`triangle_game` 쪽 일이다** — 이 런북 밖) |
| **차단 요소** | 없음 |
| **적용 체계 판** | **v7.11** |

---

## 1. 재개

```powershell
cd <workspace>
claude --resume        # 또는 --continue
```

> 세션은 **디렉토리별로 저장**되므로 다른 위치에서 열면 목록에 안 보인다.

**세션 시작 시 할 일** (체계 §2.4):
`session_handoff/` 에서 `session: ai_agent_skills` 인 이 파일을 찾고,
`ai_agent_skills/documents/Project_Task.md` 로 아래 §2 항목의 완료를 판정한다.

---

## 2. 🔴 미완료 — 판정 대상

| # | 항목 | 판정 근거가 될 곳 |
|---|---|---|
| 1 | **미커밋 5건 커밋** | `git status --short` 가 비면 완료 |
| 2 | W2 모호 폭 문자 **48건** | `Project_Task.md` 예정 6번 |
| 3 | `check_docs.py` **다른 프로젝트 적용** | 〃 예정 7번 |
| 4 | `session-handoff` skill 신설 | **보류 중** — 한두 세션 돌려 함정이 모인 뒤 |

> 2~4 는 **`Project_Task.md` 예정에 있다.** 이 런북 없이도 재개할 수 있다.
> **1번만 여기 있어야 할 것**이다 — 미커밋은 `Project_Task.md` 에 적지 않는다.

---

## 3. 이 세션의 결과는 **어디에 있나**

여기 옮겨 적지 않는다. 아래가 정본이다.

| 무엇 | 어디 |
|------|------|
| 문서 체계 규칙 (**v7.11 확정**) | `ai_agent_skills/documents/documentation_system.md` |
| 마이그레이션 경위·결과 | `ai_agent_skills/documents/Works/doc_system_migration/implementation_plan.md` §11 |
| skill 화 경위·교훈 | `ai_agent_skills/documents/Works/skillization/walkthrough.md` |
| 출력 형식 측정 | `ai_agent_skills/documents/Analysis/output_format_token_cost.md` |
| 체계 감사 보고 | `ai_agent_skills/documents/Analysis/documentation_system_analysis.md` |
| 완료 이력·예정 | `ai_agent_skills/documents/Project_Task.md` |
| 문서 지도 | `ai_agent_skills/documents/README.md` |

---

## 4. 미커밋 — 커밋 메시지 권고안 (`[3.11]`)

```bash
cd ai_agent_skills
git add documents/documentation_system.md profiles/workspace/CLAUDE.template.md
git commit -m "v7.11: rewrite session_handoff lifecycle; judge on session start, move to done/"
```

> 작업공간 루트 `CLAUDE.md`·`GEMINI.md`·`session_handoff/` 는 **git 밖**이라 커밋 대상이 아니다.

---

## 5. 이번에 만든 것 — 손에 익혀 둘 것

```bash
python ai_agent_skills/scripts/check_docs.py --root ai_agent_skills          # 문서 검사
python ai_agent_skills/scripts/check_docs.py --root . --docs session_handoff # 런북 검사
```

| skill | 언제 |
|---|---|
| `doc-work` | 작업 시작·종료 |
| `doc-place` | 문서를 어디에 둘까 |
| `subtree-absorb` | 저장소 흡수 — **`supabase2` 때 바로 쓰인다** |
| `doc-verify` | 검사 결과 읽기 |

---

## 6. ⚠️ 이번에 밟은 함정 — **승격 완료**

본문을 여기 두지 않는다. 옮긴 곳만 적는다(체계 §2.4 «승격»).

| 함정 | 옮긴 곳 |
|---|---|
| 오탐 22건 중 18건 — 그것을 믿고 **더 나쁘게 고쳤다** | `skills/doc-verify/SKILL.md` §2 · `Works/skillization/walkthrough.md` §2.3 |
| 규모 판정이 **산출물 수가 아니라 세션 수** | `Works/skillization/walkthrough.md` §2.1 |
| 규칙을 추상적으로 쓰면 **첫 적용에서 과잉이 드러난다** | 체계 변경이력 v7.10 |
| 빈 줄이 **표를 끊는다** | `skills/doc-verify/SKILL.md` §3 |
| Bash 에서 **백슬래시 경로가 escape 로 먹힌다** | 🔴 **아직 안 옮겼다** — 아래 |

> 🔴 **마지막 하나가 미승격이다.** `-DryRun` 이 없었으면 엉뚱한 곳에 파일이 생겼을 것이다.
> 갈 곳 후보: `Reference/` 또는 `subtree-absorb` 함정. **다음 세션에서 정한다.**

---

## 용어 요약표 (`[17]`)

| 용어 | 쉬운 설명 |
|------|-----------|
| 재개 도구 | 다음 세션이 작업을 이어가기 위한 문서. **세션 기록이 아니다** |
| 완료 판정 | 남긴 일이 끝났는지 **`Project_Task.md` 로 확인**하는 것 |
| `session:` | 시작 시 자기 것을 찾는 **매칭 키**. 프로젝트 이름 |
| 승격 | 본문에 쌓인 영속 가치를 **정본 문서로 옮기는** 일 |
| `done/` | 닫힌 런북을 옮겨 두는 곳. **지우지 않는다** |
