---
type: runbook
updated: 2026-08-09
status: closed
tag: t265535671881
---

# 세션 재개 — `ai_agent_skills` 문서 체계 v8.35~v8.38

> **닫는다 (2026-08-13 · 세션 시작 판정 → 종료 시 확정).**
> §1 미커밋 1건 커밋됨 · §4 예정 **36 완료**(검사 `D4`) · 예정 35 는 사건 트리거로 존속.
> **남은 둘은 새 재개 문서가 인수했다** — 배포(`sync_all`) · `Works/` 삭제 여부.
> 🔴 **§2 「검사가 다섯」은 낡았다** — 2026-08-13 에 **여섯**이 됐다(`skills/` 축).

> **여기는 «환경과 함정» 만 담는다.** 작업공간 루트는 git 이 아니다 — 잃어도 아깝지 않은 것만 둔다(체계 §2.4).
> **무엇을 했나·다음에 무엇을 하나**는 프로젝트가 갖는다 →
> [`Project_Task.md`](../ai_agent_skills/documents/Project_Task.md) §2 예정 · §3 완료(**91~104차**)

<!--tag:head_table-->
| 항목 | 값 |
|---|---|
| 프로젝트 | `ai_agent_skills` |
| 브랜치 | `main` |
| 미커밋 · 미푸시 | 🟡 **1 · 1** — 아래 §1 |
| 막힌 지점 | 🟢 **없음** |
| 검사 | 🟢 **5종 전부 통과** · `pytest` **200 passed, 1 xfailed** |

---

## 1. 재개 명령

```powershell
cd <workspace>\ai_agent_skills
git status --short                 # 미커밋 1건(Analysis 문서) — 아래 권고로 커밋
git log --oneline @{u}..HEAD       # 미푸시 1건

python scripts\check_all.py --root .      # 🔴 이제 «다섯» 이다 (v8.38)
python -m pytest tests\ -q                # 200 passed
```

**미커밋 1건** — `documents/Analysis/relation_check_directions.md`

```powershell
git add -A
git commit -m "Analysis: record the three directions of relation checks and the notify-vs-verify gap"
git push
```

---

## 2. 🔴 이 세션에서 바뀐 «환경»

| 무엇 | 다음 세션이 알아야 할 것 |
|---|---|
| **검사가 넷 → 다섯** | `gen_work_task_index.py --check` 가 5단계로 붙었다 |
| **`Work_Task` 가 폴더다** | `Implementation/` 진척서는 **진입점 + `Work_Task/phase_NN.md`** |
| **색인은 생성물** | 진입점의 Phase 표를 **손으로 고치지 않는다** — 다음 실행에 덮인다 |
| **skill 3개 수정** | `doc-place` · `doc-work` · `doc-verify` |

### 배포가 필요하다

```powershell
cd <workspace>\ai_agent_skills
.\install\sync_all.ps1        # 🔴 Antigravity 는 copy 라 재배포해야 반영된다
```

- **Claude** — plugin(라이브). `/reload-plugins` 만으로 반영
- **Codex** — junction. 즉시 반영
- **Antigravity** — 🟡 **copy 다. 위 명령을 돌려야 반영된다**

---

## 3. 🔴 함정 — 이 세션에서 실제로 걸린 것

| 함정 | 무엇 |
|---|---|
| **heredoc 이스케이프** | `bash <<'PY'` 안 python 문자열의 `\n` 이 **실제 개행으로 나간다**. 시험 파일이 세 번 깨졌다 → **`Edit` 도구로 직접** 넣을 것 |
| **skill 은 세션 시작에 로드** | `SKILL.md` 를 고쳐도 **같은 세션에서 검증되지 않는다**. 새 세션이나 `/reload-plugins` 필요 |
| **`check_docs` 는 `skills/` 를 안 본다** | 링크·절 번호가 깨져도 조용하다 → [Analysis](../ai_agent_skills/documents/Analysis/relation_check_directions.md) |

---

## 4. 다음에 할 것 — 프로젝트가 갖는다

**예정은 [`Project_Task.md`](../ai_agent_skills/documents/Project_Task.md) §2 가 정본이다.** 여기 옮겨 적지 않는다.

**이 세션에서 새로 등록한 것만** 짚는다.

| 번호 | 한 줄 |
|---|---|
| **35** | 「걸치는 작업」 규격 — **사건 트리거**(다음에 걸치는 작업이 생기면) |
| **36** | 검사기 코드 ↔ skill **기계 대조** 방안 — 착수 가능 |

---

## 5. 사용자 확인이 남은 것

| 무엇 | 왜 |
|---|---|
| `Works/` 기존 폴더 **삭제 여부** | 논의만 하고 **실행 안 했다**. 링크 **278건**이 걸린다 |

**분석은 끝나 있다** — 잘못된 본보기는 **1~2개**이고 전면 삭제는 비용이 크다.
대안(배너)과 함께 답변에 정리했으나 **결정은 나지 않았다.**

---

## 용어 요약표

| 용어 | 쉬운 설명 |
|------|-----------|
| 진입점 | 폴더를 열 때 먼저 보는 파일. `Work_Task.md` 가 그것이 됐다 |
| 생성물 | 손으로 고치지 않고 **도구가 다시 만드는** 문서 |
| 사건 트리거 | 할 시점을 날짜가 아니라 **조건에** 붙이는 것 |
| heredoc | 셸에서 여러 줄 문자열을 넘기는 방법. **이스케이프가 새기 쉽다** |
