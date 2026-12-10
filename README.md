# ai-vv-dev

**사람과 AI 가 V&V 프로세스로 협업한다 — 문서가 그 매개다.**

*Human–AI collaboration through a V&V process, with documents as the medium. The docs are written in Korean.*

## In English

Skills, hooks and a documentation system for developing with AI CLIs (Claude Code, Antigravity, Codex).
The AI answers in your language; this repository's documents and specification are written in Korean.

**The idea in seven lines**

1. **The problem** — in a long chat, an AI forgets the rules you gave it at the start.
2. **So documents carry the work** — talk is gone when the session ends, code keeps *what* but not *why*; documents keep both.
3. **Borrowed, not invented** — the V&V process already works through documents, so we use it ([ADR-0009](documents/Decisions/0009_vv_process_as_collaboration_model.md)).
4. **A chain of documents** — each document points to the one above it; a broken link shows what is not done yet. Each document has a lifecycle (kept current · appended · frozen), and each folder is a stage ([documentation system](documents/documentation_system/README.md)).
5. **One source, three AI tools** — rules live in this repository only; Claude reads it directly, Codex gets a link, Antigravity gets a copy ([deploy design](documents/SDD/010_SDD_deploy.md)).
6. **Hooks mostly point things out** — they remind at session start, after an edit and at the end of a turn; only one dangerous command is blocked ([system internals](documents/Guide/system_internals.md)).
7. **The person decides** — across several repositories, a coordinator AI session hands out the work, worker AI sessions write, and approvals come from the person in their own words ([operational concept](documents/OCD/000_OCD_ai_agent_skills.md)).

- **Video series** — seven episodes in Korean and English; episode 1 is the overview. See «영상 시리즈 · Video series» below.
- **Install** — the three lines under Quick Start below, then the English Quick Start in [Guide/install.md](documents/Guide/install.md).
- **Check** — the English Quick Start in [Guide/verify.md](documents/Guide/verify.md).
- **Your own documents in another language** — the [doc-language](skills/doc-language/SKILL.md) skill.

**Support by CLI — as of 2026-11-30**

| Area | Claude Code | Codex | Antigravity |
|---|:-:|:-:|:-:|
| skills · principles deployed | 🟢 | 🟢 | 🟢 |
| hooks · document-check reminders | 🟢 | 🟡 | 🟢 |
| MCP auto-registration · coordinator/worker sessions | 🟢 | — | — |

🟢 built and measured · 🟡 built, not yet measured · — decided against, or no place for it in that CLI.
Next: measure Codex hooks in a real session · measure Antigravity in an interactive session · fix Codex sub-agents not showing in the agent list · two-line install for Claude (GitHub marketplace).
Evidence and the full table: section 1.1 of [support and limits](documents/Guide/support_and_limits.md) (Korean).

AI CLI(Claude Code · Antigravity · Codex)와 함께 개발할 때 쓰는 skill · hook · 문서 체계를 모은 저장소입니다.
운용 → 요구 → 설계 → 구현 → 시험을 문서로 잇고, 그 문서가 규칙을 지키는지 검사기가 봅니다.

영상 시리즈 — 한국어 · 영어 일곱 편, 1편이 개요 소개입니다. 아래 «영상 시리즈 · Video series» 절에 있습니다.

## 한눈에 — 왜 문서이고, 어떻게 굴러가나

### 1. 문제 — 대화가 길어지면 AI 가 규칙을 잊는다

처음에 분명히 말해 준 규칙도 대화가 길어지면 앞에서 한 말이 묻혀 지켜지지 않습니다.
매번 다시 말해 주는 대신, 말이 아닌 다른 것을 매개로 삼았습니다.

### 2. 그래서 문서가 매개다

말은 남지 않습니다 — 세션이 끝나면 AI 는 다 잊습니다.
코드는 남지만 «무엇을» 했는지만 남고 «왜» 그렇게 했는지는 남지 않습니다.
문서는 둘 다 남깁니다.

### 3. 새로 만들지 않고 빌려 왔다 — V&V

협업 방식을 새로 만들면 그 방식이 맞는지부터 검증해야 합니다.
그래서 오래 검증된 개발 프로세스 V&V(검증과 확인)를 빌려 왔습니다 — 원래 문서로 일하는 방식이라 문서가 자연스럽게 매개가 됩니다.
왜 이것을 골랐는지는 [ADR-0009](documents/Decisions/0009_vv_process_as_collaboration_model.md) 가 갖습니다.

### 4. 사슬 문서 — 위가 아래의 입력이다

![문서 사슬 — 각 문서가 바로 위 문서를 가리키고, 끊긴 자리가 아직 안 된 곳이다](assets/chain.png)

누가 어떤 흐름으로 쓰나(운용) → 무엇을 약속하나(요구) → 어떻게 만드나(설계) → 구현 → 시험이 사슬처럼 이어집니다.
각 문서는 바로 위 문서를 가리키고, 사슬이 끊긴 자리가 아직 안 된 곳입니다 — 기계가 그 자리를 찾아 줍니다.
사슬 문서에는 지금 정해진 것만 적고, 앞으로 할 일은 따로 할 일 목록이 맡습니다.
정본: [문서 체계](documents/documentation_system/README.md)

### 5. 수명주기와 폴더 — 고치는 방식이 다르고, 폴더가 곧 단계다

문서마다 고치는 방식이 다릅니다 — 지금 상태를 계속 고치는 문서, 아래에 덧붙이기만 하는 문서, 절대 고치지 않는 문서(그때의 사실).
폴더 하나하나가 단계이고, 문서가 «어떤 질문에 답하나» 가 자리를 정합니다 — 이것도 AI 가 혼자 정하지 않게 절차로 적어 두었습니다.
정본: [문서 체계](documents/documentation_system/README.md) · 자리 정하기 [doc-place](skills/doc-place/SKILL.md)

### 6. 원본 하나, AI 도구 셋

![원본 저장소 하나 — Claude 는 바로 읽고, Codex 는 링크로, Antigravity 는 복사본으로 받는다](assets/one_source_three_cli.png)

규칙과 skill 의 원본은 이 저장소 한 곳에만 두고 거기서만 고칩니다.
Claude 는 plugin 으로 원본을 바로 읽고, Codex 는 원본을 가리키는 링크로, Antigravity 는 복사본으로 받습니다 — 복사본은 배포 명령 하나로 다시 맞춥니다.
정본: [배포 설계](documents/SDD/010_SDD_deploy.md) · 설치 [Guide/install.md](documents/Guide/install.md)

### 7. hook — 대부분 알려 주고, 막는 것은 위험한 명령 하나

일을 시작할 때 · 문서를 고친 직후 · 답을 마칠 때 hook 이 «이거 봤니?» 하고 알려 줍니다.
막는 것은 위험한 명령 하나뿐입니다 — 막으면 일이 멈추고 곧 돌아가는 길을 찾게 되므로, 알려 주고 스스로 고치게 하는 편이 오래갑니다.
마지막에는 검사 명령 하나로 «여기를 고쳤으면 저기도 봤나» 까지 확인합니다.
정본: [system_internals](documents/Guide/system_internals.md)

### 8. 판정은 사람의 몫 — 조정자 AI 세션과 작업자 AI 세션

![사람 · 조정자 AI · 작업자 AI — 지시서와 보고가 오가고, 결정은 사람에게 올린다](assets/roles.png)

저장소가 여럿이거나 한 저장소에서 여러 일을 함께 열면 AI 세션도 여럿 띄웁니다 — 일 하나를 맡아 쓰는 작업자 AI 세션과, 일을 나눠 맡기는 조정자 AI 세션입니다.
조정자는 직접 쓰지 않고 지시하고 결과를 열어 보며, 정할 것은 사람에게 올립니다.
사람의 결정은 사람이 한 말 그대로 전하고, 중요한 승인은 사람이 직접 합니다 — 다른 AI 의 말만으로는 안 됩니다.
정본: [운용 개념](documents/OCD/000_OCD_ai_agent_skills.md) · 절차 [doc-coordinate](skills/doc-coordinate/SKILL.md)

## 무엇이 들어 있나

| 무엇 | 하는 일 | 자세히 |
|---|---|---|
| 문서 체계 | 문서의 자리 · 형식 · 수명주기를 규칙으로 정하고 검사기가 지킨다 | [documentation_system](documents/documentation_system/README.md) |
| skill · hook | 작업 앞뒤의 문서 절차를 부르고, 규칙을 그 자리에서 환기한다 | [system_internals](documents/Guide/system_internals.md) |
| 배포기 | 원본 하나를 세 CLI 가 쓰게 한다 — Claude 는 plugin 으로 원본을 바로 읽고, Codex · Antigravity 로는 내보낸다 | [SDD_deploy](documents/SDD/010_SDD_deploy.md) |
| 적용기 | 작업 원칙 · 출력 스타일 · 설정을 새 장치에 되살린다 | [profiles](profiles/README.md) |

### CLI 별 지원 수준 — 2026-11-30 기준

| 갈래 | Claude Code | Codex | Antigravity |
|---|:-:|:-:|:-:|
| skill · 작업 원칙 배포 | 🟢 | 🟢 | 🟢 |
| hook · 문서 검사 환기 | 🟢 | 🟡 | 🟢 |
| MCP 자동 등록 · 조정자/작업자 운용 | 🟢 | — | — |
| clone 없이 plugin 두 줄로 채택(2026-12-01) | 🟡 | — | — |

🟢 구현하고 실측 · 🟡 구현했으나 실측 전 · — 하지 않기로 했거나 그 CLI 에 자리가 없음.
앞으로 진행할 부분: Codex hook 의 실제 세션 실측 · Antigravity 대화형 세션 실측 · Codex 하위 에이전트가 목록에 안 뜨는 문제 · Claude 두 줄 채택의 세션 실측(다음 공개본 뒤).
근거와 갈래별 자세한 표 — [지원 범위와 한계](documents/Guide/support_and_limits.md) 1.1 절.

## 영상 시리즈 · Video series

문서로 AI 와 일하는 법을 한국어 · 영어 영상 일곱 편으로 풀었습니다 — 1편이 개요 소개입니다.
*Seven episodes, each in Korean and English; episode 1 is the overview.*

| 편 | 한국어 | English |
|:-:|---|---|
| 1 | [AI 와 어떻게 협업을 할까 — 문서로 AI 와 일하는 법 \| 아빠와 딸의 개발 이야기](https://youtu.be/KVBvKK4SwQQ) | [How to work with AI — working with AI through documents \| From Father To Daughter](https://youtu.be/JuE8urNnubg) |
| 2 | [AI의 한계 세 가지와 대응법 — 기억 · 읽기 · 실행](https://youtu.be/bkQUkmFb4Wc) | [AI's three limits and how to work around them — memory, reading, doing](https://youtu.be/7_XskLIIqvY) |
| 3 | [AI와 쓰는 문서 체계 — V&V에서 빌리고 바꾼 것 (설계 문서 · 결정 기록)](https://youtu.be/Lw8NTUdOpZw) | [A doc system built with AI — what we borrowed from V&V, and what we changed](https://youtu.be/lhvPQeVnc6U) |
| 4 | [바뀌어도 안 깨지는 문서 — 제목도 경로도 아닌, 숨은 번호 (AI와 쓰는 문서 체계)](https://youtu.be/dj9cuR4h2E8) | [Docs that don't break when they change — not titles, not paths, but a hidden number](https://youtu.be/DHr5UYQvEcc) |
| 5 | [AI와 일하는 workflow — 사람은 monitoring과 구조를 정한다 (AI와 쓰는 문서 체계)](https://youtu.be/7wKmMjS_oog) | [Working with AI: the workflow — people monitor and decide the structure](https://youtu.be/H9xlsPP6fpc) |
| 6 | [문서 시스템이 동작하는 법 — 문서는 코드를 따라, 기록은 한 곳에 (AI와 쓰는 문서 체계)](https://youtu.be/a_awZ4clEz8) | [How the document system works — docs follow the code, records in one place](https://youtu.be/pGG2zSJffzE) |
| 7 | [여러 일을 병렬로 하는 법 — 계획 · 작업은 함께, 들이기는 하나씩 (AI와 쓰는 문서 체계)](https://youtu.be/kLJZ1W5BCjs) | [How to run many jobs in parallel — plan and work together, land one at a time](https://youtu.be/zxAgeCiOPIs) |

## Quick Start

```powershell
git clone https://github.com/captainoh/ai-vv-dev.git
cd ai-vv-dev
pwsh install/install.ps1 -DryRun     # 계획만 본다 — 실제 배포는 -DryRun 을 뺀다
```

사전 준비 · 프로필 적용 · Claude Code plugin 등록까지의 전체 절차는 [Guide/install.md](documents/Guide/install.md) 가 갖습니다.
Claude Code 만 쓴다면 clone 없이 plugin 두 줄로도 시작할 수 있습니다 — 그 길이 놓지 않는 것과 함께 같은 문서 3.1 절이 갖습니다.

## 어디부터 읽나

| 순서 | 알고 싶은 것 | 문서 |
|:---:|---|---|
| 1 | 설치 — 사전 준비부터 | [Guide/install.md](documents/Guide/install.md) |
| 2 | 무엇이 보이면 성공인가 | [Guide/verify.md](documents/Guide/verify.md) |
| 3 | 어디서 도나 · 알려진 한계 · 문서 속 커밋 번호 찾기 | [Guide/support_and_limits.md](documents/Guide/support_and_limits.md) |
| 4 | 내 project 에 문서 체계를 들이려면 | [Guide/adopt_in_new_workspace.md](documents/Guide/adopt_in_new_workspace.md) |
| 5 | 그 밖의 모든 문서 | [문서 지도](documents/README.md) |

## 라이선스

[MIT](LICENSE)

---

> 이 파일은 문서 검사망 밖이라 절차와 잘 바뀌는 사실은 담지 않고 정본으로 링크합니다 —
> 근거: 문서 체계 [§4.12.2](documents/documentation_system/042_non_chain.md).
> 위 «한눈에» 는 그 절의 Overview 를 넓힌 것이고, 그림은 개요 소개 영상의 도식입니다.
