---
type: phase
updated: 2026-09-09
status: closed
tag: t621034924149
---

## Phase 05 — 쓰기 자리를 `Write-TextExact` 로 모았다 🟢 (2026-09-09)

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **변경 대상** | `install/install.ps1` 세 자리 · `adapters/agent_md_to_codex_toml/handler.ps1` 한 자리 |
| **계기** | 조율형 [`eol_across_languages`](../../../../Works/eol_across_languages/work_plan.md)<!--r139505918740--> — **Phase B** |
| **상위** | [SR-18]<!--r838906753666--> 이행 |

> **이 문서가 쓰는 기호**([체계 §1.2]<!--r786734686802-->): 🔴 **가장 자주 틀리는 곳** · 🟢 **되고 있음·통과**

---

### 할 것

- [x] `Write-TextExact` — `bootstrap_profile.ps1` 과 **같은 이름**
- [x] merge-block · `Remove-FrontmatterKeys` · 사본 변환 · `handler.ps1`
- [x] 재배포로 확인 — CRLF **0**

### 이름을 «같게» 두었다

`bootstrap_profile.ps1` 에 이미 `Write-TextExact` 가 있었다.
새 이름을 만들지 않고 그 이름을 세 파일이 나눠 쓴다 —
**이름이 갈리면 형제 호출이 다시 생긴다.** 시험이 그 이름의 존재를 센다.

### 🔴 「주석으로만 있는 규칙」은 안 지켜진다

`bootstrap_profile.ps1` **56행**이 *「※ `Set-Content` 를 쓰면 안 된다」* 를 적어 두고
**바로 아래 60행**은 그것을 지켰는데, **같은 파일 164행**은 안 지켰다.

**규칙이 코드 안 주석으로만 있으면 그 파일 안에서도 샌다.**

### 재배포 결과

| 파일 | CRLF |
|---|--:|
| `~/.claude/CLAUDE.md` · `~/.gemini/GEMINI.md` · `~/.codex/AGENTS.md` | **0** |
| `~/.codex/agents/pilot-reviewer.toml` | **0** |

**넷 다 0 이다** — 고치기 전에는 각 1 이었다.

---

## 용어 요약표

| 용어 | 쉬운 설명 |
|------|-----------|
| 형제 호출 | 같은 결과를 내는 **다른 이름의** 호출 |
| 줄끝(EOL) | `LF` 와 `CRLF`. 도구가 파일을 되쓸 때 조용히 바뀐다 |
