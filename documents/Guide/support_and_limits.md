---
type: guide
updated: 2026-12-01
status: reviewed
tag: t925536952542
source:
  - install/install.sh
  - install/bootstrap_profile.ps1
  - install/sync_all.ps1
  - scripts/export_public.py
---

# 지원 범위와 알려진 한계 — 공개본을 받았다면

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **이 문서가 답하는 것** | *"어디서 도나"* · *"알고 쓰면 되는 어긋남은 무엇인가"* · *"문서 속 커밋 번호를 어떻게 푸나"* |
| **답하지 않는 것** | 설치 절차([install](install.md)<!--r701349874799-->) · 무엇은 하지 않나(경계 — [SyRS §3 경계](../SyRS/000_SyRS_ai_agent_skills/030_boundary.md)<!--r704091834133-->) |
| **독자** | 공개 저장소 `ai-vv-dev` 를 처음 받은 사람 |
| **작성자** | Claude Opus 5.5 |

---

## 1. 지원 범위

| 무엇 | 범위 | 근거 |
|---|---|---|
| AI CLI | Claude Code · Antigravity · Codex — skill · agent · 명령을 셋 모두에 배포한다 | [실구동 결과 2026-06-14](../Integration_Test/results/2026-06-14.md)<!--r257430676829--> |
| CLI 마다 다른 것 | MCP 자동 등록은 Claude Code 만이다 · 갈래별 지원 수준은 아래 1.1 | [install §4.2]<!--r434246425512--> · 작업 원칙이 Codex · Antigravity 에도 실림 — [IT-33]<!--r197854145631--> · [IT-44]<!--r338620369128--> · [CLI지원수준]<!--r682419796165--> |
| 운영체제 | Windows — 주 개발 장치 · macOS — 공개 전 회차 통과(2026-10-28 · macOS 26 · Apple Silicon: 배포 · 적용 · 검사 · 전체 시험 · GitHub 원본 plugin) · 2026-11-30 회차(`v8.329-2` · macOS 26.6 · Apple Silicon): 설치 · hook(`python` · `python3` 둘 다) · Codex hook 선언 · GitHub 원본 plugin 통과, 1겹 검증은 관문 8 중 6 — 검사의 알려진 차이 하나와 macOS 경로 · Node 판에서 나는 시험 실패가 남았다 · Linux — 확인한 적 없다 | [install §1]<!--r614660224842--> |
| 실행 도구 | PowerShell 7 · Python 3.9 이상 · Git — 설치 명령은 설치 안내가 갖는다. hook 은 `python` 을 먼저, 없으면 `python3` 를 고른다 — macOS 기본의 `python3` 만 있어도 돈다(2026-11-30 Mac 회차) | [install §1]<!--r614660224842--> |
| 문서 언어 | 이 저장소의 문서는 한국어다 · 채택한 project 는 본문 언어를 따로 정할 수 있다 | [`doc-language`](../../skills/doc-language/SKILL.md) |

### 1.1 CLI 별 지원 수준 — 2026-11-30 기준 [CLI지원수준]<!--t682419796165-->

**기준일 2026-11-30 — 그날 문서로 확인한 것만 적었다**(«두 줄 채택» 행은 2026-12-01).
그 뒤에 새로 재면 이 표를 고치고 기준일을 올린다.
기호: 🟢 구현하고 실측했다 · 🟡 구현했으나 실측하지 않았다 · ⬜ 아직 하지 않았다 · — 하지 않기로 했거나 그 CLI 에 자리가 없다.

| 갈래 | Claude Code | Codex | Antigravity |
|---|:-:|:-:|:-:|
| skill | 🟢 | 🟢 | 🟢 |
| hook — 세션 시작 · 편집 뒤 · 턴 끝 환기 | 🟢 | 🟡 | 🟢 |
| 문서 검사 환기 | 🟢 | 🟡 | 🟢 |
| 배포 — skill · 작업 원칙 | 🟢 | 🟢 | 🟢 |
| 배포 — MCP 자동 등록 | 🟢 | — | — |
| 조정자 · 작업자 세션 운용 | 🟢 | — | — |
| 두 줄 채택(clone 없이 plugin 만) | 🟡 | — | — |

| 갈래 | 근거 | 앞으로 진행할 부분 |
|---|---|---|
| skill | [실구동 결과 2026-06-14](../Integration_Test/results/2026-06-14.md)<!--r257430676829--> — 세 CLI 모두 인식 | — |
| hook | Claude: [결과 2026-11-12](../Integration_Test/results/2026-11-12.md)<!--r287429882609--> · Codex: [hook 이식 진척](../Works/codex_hook_port/work_task.md)<!--r312617203084--> — 시험용 hook 발화(2026-09-11) · 실제 hook 배포 · 사람이 한 번 신뢰 승인해야 돈다 · Antigravity: [hook 이식 진척](../Works/antigravity_hook_port/work_task.md)<!--r872630238862--> — 실물 발화(2026-09-11) · 세션 끝 이벤트가 없어 세션 끝 판정은 못 한다([SyRS 의 «이 harness 에서 못 하는 것»](../SyRS/000_SyRS_ai_agent_skills.md)<!--r689615740742-->) | Codex — 실제 세션에서 배포한 hook 의 발화를 잰다([Q-536]<!--r721654788172-->) |
| 문서 검사 환기 | Claude: [결과 2026-11-12 둘째](../Integration_Test/results/2026-11-12_2.md)<!--r516430776223--> — 턴 끝 표면 검토 · Antigravity: [결과 2026-11-13](../Integration_Test/results/2026-11-13.md)<!--r845176032053--> — 답변 측정 hook 발화 · Codex: 위 hook 과 같다 | Codex — 위와 같은 실측([Q-536]<!--r721654788172-->) |
| 배포 — skill · 작업 원칙 | [결과 2026-11-13](../Integration_Test/results/2026-11-13.md)<!--r845176032053--> — Codex · Antigravity 세션에 작업 원칙이 실림 · Antigravity 는 한 번 물음 모드만 쟀다 | Antigravity — 대화형 세션에서 잰다([Q-537]<!--r232596005714-->) · Codex — 하위 에이전트가 목록에 안 뜨는 원인([Q-12]<!--r176280844688-->) · Claude — 두 줄 채택의 세션 회차(아래 «두 줄 채택» 행) |
| 배포 — MCP 자동 등록 | [SR-29]<!--r499982228672--> · [install §4.2]<!--r434246425512--> — 다른 CLI 는 사람이 직접 설치한다 | — |
| 조정자 · 작업자 세션 운용 | Claude: [결과 2026-11-12 둘째](../Integration_Test/results/2026-11-12_2.md)<!--r516430776223--> · 다른 CLI: [SR-176]<!--r912511396551--> — 다른 종류 CLI 세션과 주고받는 통로를 만들지 않는다 · 사람이 지시서와 보고를 나른다 | — |
| 두 줄 채택(clone 없이 plugin 만) | Claude: [결과 2026-12-01](../Integration_Test/results/2026-12-01.md)<!--r297239000879--> — 공개본 사본에서 skill 이 깐 자리를 알고 사본의 검사기가 돈다 · 세션이 검사기를 부르는 몫 · 작업공간 쪽이 먼저 · 못 찾을 때 드러남은 미실시 | Claude — 다음 공개본 뒤 빈 설정 세션 회차(로그인 한 번) |

## 2. 알려진 한계 — 실패가 아니라 알고 쓰는 것

| 무엇 | 어떻게 보이나 | 어떻게 하나 |
|---|---|---|
| 완료 메시지 | `bootstrap_profile.ps1` · `sync_all.ps1` 이 끝에 «커밋·푸시는 사용자가 직접 수행» 을 찍는다 | 만든 사람의 운용 문구가 남은 것이다 — 동작에는 영향이 없다 |
| macOS · Linux 진입 | `install.sh` 는 배포하지 않는다 — `install.ps1` 을 부르는 법과 언어를 고르는 법만 영어로 알리고 0 이 아닌 종료 코드로 끝난다(2026-11-20 · bash 배포기를 걷었다) | macOS · Linux 에서도 배포기는 `install.ps1` 이다([install §1]<!--r614660224842-->) |
| 설치 안내의 언어 | 설치 · 동기화 · 적용 스크립트의 안내는 인자 없이 돌리면 영어다(2026-11-20) | `-Language ko` 처럼 언어 코드를 준다 — 고를 수 있는 것은 `scripts/messages/` 의 사전 파일이다 |
| 알림 · 도움말의 언어 | 저장소 안에서 도는 검사 · hook · 도구의 알림과 `--help` 는 그 저장소의 표시 언어로 나온다 — 정하지 않으면 문서 본문 언어(`doc_language`), 그것도 없으면 한국어다(2026-11-21) | 저장소 루트 `.doccheck.json` 에 `"display_language": "en"` 을 적는다 — 혼자만 바꾸려면 장치 설정 `.surface_check.json` 에 같은 열쇠를 적는다 |
| PowerShell 의 `Get-Help` | 설치 · 적용 · 어댑터 스크립트(`install/` · `adapters/` 아홉)의 주석 도움말은 한 블록에 영어 문단 먼저 · 한국어 문단 다음이다(2026-11-23 · 대기열 [Q-520](../Project_Task/completed_781_810/entry_2026-11-23_q520_powershell_help_language.md)<!--r719904716000-->) — 주석 도움말은 알림 사전 밖이라 표시 언어를 따르지 않고 두 언어를 다 보인다 | 실행 안내는 `-Language` 로 고른다 — 인자 설명은 [설치 안내](install.md)<!--r701349874799--> 의 옵션 표가 갖는다 |
| Windows PowerShell 5.1 의 한국어 | 스크립트 파일에 BOM 이 없어 5.1 은 한국어를 깨뜨린다 — 그래서 설치 · 적용 · 어댑터 스크립트는 5.1 을 지원하지 않고 첫 줄 `#requires -Version 7.0` 으로 실행 전에 거절한다(2026-11-23 · 대기열 `Q-523`) · `Get-Help` 로 도움말만 볼 때는 한국어 문단이 깨진다 | PowerShell 7 이상(`pwsh`)으로 돌린다([install §1.3]<!--r255062187652-->) — 도움말의 영어 문단은 5.1 에서도 읽힌다 |
| Claude 설정 폴더 바꾸기 | Claude Code 의 환경변수 CLAUDE_CONFIG_DIR 로 설정 폴더를 바꿔도 `install.ps1` 은 전역 지침을 기본 폴더(`~/.claude`)에 심는다 — `doc-adopt` 의 «배포기가 돌았나» 확인도 기본 폴더를 본다(2026-10-27 관찰) · 그때는 바꾼 폴더의 Claude 에 지침이 안 닿는다고 보았으나, 2026-11-30 Mac 회차(Claude Code 2.1.326)에서는 빈 설정 폴더로 연 세션에도 기본 폴더의 전역 지침이 실렸다 — Claude Code 판에 따라 다를 수 있다 | 기본 설정 폴더로 쓴다. plugin(`/plugin install`)은 바꾼 폴더 안에 깔리므로 skill · hook 은 돈다 |
| 저장소 이름 | 문서 · 지침 · 마커 문자열이 이 저장소를 `ai_agent_skills` 라 부른다 | 작업 저장소의 이름이다. 코드는 폴더 이름을 경로로 쓰지 않으므로 어느 이름으로 clone 해도 된다.<br>**skill 의 `<ai_agent_skills>/…` 는 자리표다 — «clone 한 이 저장소 폴더»(공개본이면 `ai-vv-dev`)로 읽는다.** 경로 뒤의 숨은 번호(`<!--r…-->`)로 제자리를 찾을 수도 있다 |
| 다른 저장소로 가는 링크 | 완료 기록 · 체계 문서 몇 곳이 `github.com/captainoh/` 의 다른 저장소(`triangle_game` · `md_to_video` · 작업 저장소)를 가리킨다 — 비공개라 열리지 않는다 | 만든 사람의 기록이다 — 그 경위는 링크 글자와 둘레 문장이 갖는다 |
| auto mode 의 실행 거부 | Claude Code 의 auto mode 가 저장소의 검사 스크립트(`scripts/check_all.py` 등) 실행을 «외부 코드» 로 거부할 수 있다(2026-10-27 관찰) | 그 명령을 허용하거나 모드를 바꾼다 |
| 문서 속 커밋 번호 | 계획서 · 변경이력이 적은 8자리 번호가 공개본 이력에 없다 | 아래 «문서 속 커밋 번호» 절의 대응표로 푼다 |
| 두 줄 채택(Claude · plugin 만) | clone 없이 `/plugin marketplace add` → `/plugin install` 로 깔면 skill 과 hook 은 돌지만, 작업 원칙(전역 지침) · 답변 형식(출력 스타일) · Codex · Antigravity 배포는 놓이지 않는다 · 검사에는 PyYAML 이 든다 | 전부 받으려면 clone 하고 설치기를 돌린다 — [install](install.md)<!--r701349874799--> 3.1 · 1 ~ 3 절 |
| 개발 기록 | `Works/` · `Analysis/` · `Decisions/` 에 버린 대안과 그때의 사실이 그대로 있다 | 「지금 어떻게 하나」는 `Guide/` 가 갖는다 — 기록을 절차로 읽지 않는다 |

## 3. 문서 속 커밋 번호 — 대응표로 푼다

공개본은 작업 저장소의 이력을 정리해 다시 쓴 것이라 커밋 번호(SHA)가 모두 바뀌었다.
문서는 옛 번호로 적혀 있다.
옛 번호와 새 번호의 대응표가 `history-map` 가지의 `commit_map.tsv` 에 있다.

```powershell
git fetch origin history-map
git show FETCH_HEAD:commit_map.tsv | Select-String '^8d6f339f'
```

```bash
git fetch origin history-map
git show FETCH_HEAD:commit_map.tsv | grep '^8d6f339f'
```

- 한 줄이 «옛 SHA · 탭 · 새 SHA» 다. 문서의 8자리 번호는 옛 SHA 의 앞부분이다.
- 나온 새 SHA 로 `git show <새 SHA>` 하면 그 커밋이 나온다.
- 정리할 때 커밋을 지우지 않았다 — 옛 커밋마다 새 커밋이 하나 있다.
- 작업 저장소에서는 필요 없다 — 문서의 번호가 그대로 있다.

**같은 가지의 `excluded_anchors.txt` 는 공개본에서 뺀 문서의 닻 번호다**(2026-10-30 · 그 뒤 릴리스부터).
문서의 숨은 번호(`<!--r…-->`)가 가리키는 대상이 공개본에 없을 때, 그 번호가 이 목록에 있으면 일부러 뺀 것이다 — 끊긴 참조가 아니다.
번호만 실려 있다 — 뺀 문서의 경로 · 제목은 싣지 않는다.

## 변경이력

- **2026-12-01 (2차)** — 알려진 한계에 «두 줄 채택(Claude · plugin 만)» 행을 더했다 — 그 길이 놓지 않는 것과 PyYAML · 전부 받는 길(대기열 `Q-538` · [OC-0048]<!--r279413549044--> · Claude Opus 5.5). 같은 날 시험 회차(부분) 뒤 1.1 에 «두 줄 채택» 행(Claude 🟡) · 근거 표에 그 행 · 기준일 문장에 그 행의 날짜 · «배포 — skill · 작업 원칙» 행의 Claude 구절을 그 행으로(조정자 AI 세션 결정 — 사람 위임).

- **2026-12-01** — 1 절 «실행 도구» 행의 hook 문장을 «`python` 을 먼저, 없으면 `python3`» 로 고치고 알려진 한계 «hook 의 `python` 명령» 행을 걷었다 — 2026-11-30 Mac 회차가 `python3` 만으로 hook 이 도는 것을 쟀다. «Claude 설정 폴더 바꾸기» 행에 그 회차의 관찰(빈 설정 폴더로 연 세션에도 기본 폴더의 전역 지침이 실렸다)을 날짜와 함께 더했다. 경위: [public_release 진척](../Works/public_release/work_task.md)<!--r917204758454--> «Mac 회차» 12 · 13 · 대기열 `Q-375` (Claude Opus 5.5)

- **2026-11-30 (2차)** — 1 절 «운영체제» 행의 macOS 에 2026-11-30 Mac 회차(`v8.329-2`)의 결과를 더했다. 경위: [public_release 진척](../Works/public_release/work_task.md)<!--r917204758454--> «Mac 회차» · 대기열 `Q-375` (Claude Opus 5.5)

- **2026-11-30** — 1.1 «CLI 별 지원 수준 — 2026-11-30 기준» 을 더했다 — 갈래 여섯 × CLI 셋의 상태 · 근거 · 앞으로 진행할 부분. 1 절 «CLI 마다 다른 것» 의 «프로필 적용 · MCP 자동 등록은 Claude Code 만» 을 «MCP 자동 등록만» 으로 고쳤다 — 작업 원칙이 Codex · Antigravity 세션에도 실리는 것을 2026-11-13 에 쟀다. 사람 «지금 넣기. 넣을 때 시점을 기술해서 문장이 낡는 것을 예방하고, 앞으로 진행할 부분으로 기술하고자 함.»(조정자 전달) · 대기열 `Q-375` (Claude Opus 5.5)

- **2026-11-23 (2차)** — «Windows PowerShell 5.1 의 한국어» 행을 «5.1 은 지원하지 않음 · `#requires 7.0` 이 거절» 로 고쳤다(Claude Opus 5.5 · `Q-523`).

- **2026-11-23** — «PowerShell 의 `Get-Help`» 행을 두 언어 한 블록으로 고치고 «주석 도움말은 알림 사전 밖» 을 밝혔다 · «Windows PowerShell 5.1 의 한국어» 행을 더했다(Claude Opus 5.5 · `Q-520`).

- **2026-11-21 (2차)** — «PowerShell 의 `Get-Help`» 행에 대기열 `Q-520` 링크를 더했다(Claude Opus 5.5).

- **2026-11-21** — «알림 · 도움말의 언어» 행과 «PowerShell 의 `Get-Help`» 행을 더했다(Claude Opus 5.5 · `Q-509` 구현 묶음 2-5).

- **2026-11-20** — «bash 배포기» 행을 «macOS · Linux 진입» 으로 고치고 «설치 안내의 언어» 행을 더했다(Claude Opus 5.5 · `Q-509` 묶음 2-2).

- **2026-10-30** — §3 에 `history-map` 의 «뺀 닻 목록»(`excluded_anchors.txt`)을 더하고 용어 요약표의 `history-map` 을 «대응표 한 파일만» 에서 고쳤다. 경위: [public_export Phase 14](../Implementation/deploy/public_export/feature_task/phase_14.md)<!--r105468085524-->

- **2026-10-28** — 지원 범위의 macOS 줄을 공개 전 Mac 회차 결과로 고쳤다(배포 · 적용 · 검사 · 전체 시험 · GitHub 원본 plugin 통과) · Python 을 «3.9 이상» 으로. 경위: [public_release 진척](../Works/public_release/work_task.md)<!--r917204758454--> «차례 19» 의 6

- **2026-10-27 (5차)** — 알려진 한계에 «Claude 설정 폴더 바꾸기» 를 더했다 — 설치기는 환경변수 CLAUDE_CONFIG_DIR 를 따르지 않는다. 공개본을 받은 빈 설정 세션의 재검증에서 `doc-adopt` 의 확인 명령이 다른 설치의 표지를 읽었다. 경위: [doc_procedure Phase 225](../Implementation/skills/doc_procedure/feature_task/phase_225.md)<!--r470605254602-->

- **2026-10-27 (4차)** — 알려진 한계에 «다른 저장소로 가는 링크(비공개라 열리지 않는다)» · «auto mode 의 실행 거부» 를 더했다 — 공개본을 받은 세션의 관찰(사용자 결정 C).

- **2026-10-27 (3차)** — «저장소 이름» 행에 skill 의 자리표 `<ai_agent_skills>` 의 뜻을 적었다. skill 이 정본 경로를 `ai_agent_skills/…`(실제 폴더처럼 보이는 꼴)로 적은 14곳을 자리표 꼴로 맞췄다 — 공개본을 받은 세션의 지적(2026-10-27). 경위: [public_release 진척](../Works/public_release/work_task.md)<!--r917204758454--> «차례 19»

- **2026-10-27 (2차)** — 알려진 한계에 «hook 의 `python` 명령» 을 더했다 — `python3` 만 있는 장치에서는 hook 이 돌지 않는다. Mac 회차 전에 미리 밝혀 둔다.

- **2026-10-27** — 신설(public_export Phase 5). 루트 `README` 가 사실을 담지 않도록 지원 범위 · 한계 · 대응표 찾는 법을 여기 모았다. 경위: [Phase 5](../Implementation/deploy/public_export/feature_task/phase_05.md)<!--r301014510450-->

## 용어 요약표

| 용어 | 쉬운 설명 |
|---|---|
| 공개본 | 작업 저장소에서 개인 정보와 «안 냄» 등급을 뺀 사본 — 저장소 `ai-vv-dev` |
| 작업 저장소 | 만든 사람이 실제로 고치는 저장소 — 공개본은 여기서 내보낸다 |
| 대응표(commit-map) | 이력을 다시 쓸 때 나온 «옛 SHA → 새 SHA» 표 |
| `history-map` | 대응표와 뺀 닻 목록을 담은 가지 — `main` 과 이력이 따로다 |
| 뺀 닻 목록 | 공개본에서 뺀 문서에 있던 닻 번호 — «대상 없음» 참조가 일부러 뺀 것인지 가른다 |
| 배포기 | skill · agent · 명령을 CLI 의 경로에 놓는 스크립트(`install.ps1`) |
| 프로필 적용 | 작업 원칙 · 출력 스타일 · 설정 · MCP 를 새 장치에 되살리는 일(`bootstrap_profile.ps1`) |
