---
type: reference
updated: 2026-10-27
status: reviewed
tag: t940307286501
source: [profiles/workspace/CLAUDE.template.md, directives/common.md, manifest.yaml]
---

# 레퍼런스: Claude Code 세션이 시작할 때 무엇을 읽는가 (조회용)

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **답하는 질문** | 세션 첫 턴에 **실제로 context 에 들어오는 것**은 무엇이고, 어디서 오나 |
| **왜 필요한가** | 지침을 고쳤는데 반영되지 않을 때, 어느 계층을 고쳐야 하는지 판정하려면 **로드 경로**를 알아야 한다 |
| **`boundary`** | `MEMORY.md` 자체의 동작은 [claude_memory_system.md](claude_memory_system.md)<!--r827585985672--> 가 정본이다. 파일이 어디 있는지는 [claude_structure.md](claude_structure.md)<!--r423836016114--> 가 정본이다. **이 문서는 "세션 1턴에 주입되는 목록"만** 담는다 |
| **실측 환경** | 작업공간 `<workspace>` · Claude Code · 모델 `opus[1m]` · 2026-07-30 |

> 이 문서는 **갱신형**이다([체계 §4.9]<!--r467818249513-->). 설정이 바뀌면 고친다.
> 다만 아래 **크기·건수는 2026-07-30 실측값**이므로, 구조를 확인할 때는 실제 파일을 다시 읽는다.

---

## 1. 다섯 계층 — 한눈에

| # | 계층 | 경로 | 실측 크기 | 주입 방식 |
|---|------|------|---:|---|
| 1 | 전역 지침 | `~/.claude/CLAUDE.md` | 3,608 B | 항상 **전문** |
| 2 | 작업공간 지침 | `<작업공간>/CLAUDE.md` | 28,044 B | 항상 **전문** |
| 3 | 프로젝트 지침 | `<repo>/CLAUDE.md` | 저장소별 | 그 저장소에서 작업할 때 |
| 4 | 자동 메모리 **색인** | `~/.claude/projects/<슬러그>/memory/MEMORY.md` | 1,220 B | **색인만** — 낱개 파일은 미로드 |
| 5 | 하네스 카탈로그 | plugin + 내장 skill · agent · deferred tool | — | **이름 + 설명만** — 본문은 호출 시 |

여기에 환경 정보(날짜·이메일·OS·작업 디렉토리·scratchpad·IDE 에서 열린 파일)가 더해진다.

## 2. 계층 4·5 는 **목록만** 들어온다

**이것이 가장 자주 오해되는 지점이다.**

| | 들어오는 것 | 들어오지 않는 것 |
|---|---|---|
| 계층 4 메모리 | `MEMORY.md` 의 **한 줄 요약**(2026-07-30 실측 6건) | 낱개 메모리 파일 본문(같은 시점 6개 · 합계 약 10.7 KB) |
| 계층 5 skill | skill 이름 + `description` 한 줄 | `SKILL.md` 절차 본문 |

- **결과**: 색인 한 줄이 잘 쓰였는지가 **그 메모리를 펼쳐 볼지**를 결정한다.
  2단 로딩의 원리와 나이 경고는 [claude_memory_system §1](claude_memory_system.md)<!--r866107789794-->·[claude_memory_system §3](claude_memory_system.md)<!--r737100514401--> 이 정본이다.
- **결과**: skill 은 **있는 줄 알아야 부른다.**
  작업공간 `CLAUDE.md` [WP-3.6]<!--r465709526470--> 이 *"`doc-work` skill 을 쓴다"* 를 한 줄 적어 둔 이유가 이것이다 —
  그 한 줄이 없으면 skill 을 만들어도 호출되지 않는다.

## 3. 계층 1·2 는 같은 원본에서 나온다

```text
ai_agent_skills/profiles/workspace/CLAUDE.template.md   ← SSOT
   │  install/bootstrap_profile.ps1
   ├──▶ <작업공간>/CLAUDE.md   마커 구간         (계층 2 · 전문)
   ├──▶ <작업공간>/GEMINI.md   마커 구간
   └──▶ <저장소>/AGENTS.md     마커 구간 · git 밖  (Codex — 작업공간 바로 아래 저장소마다 · 2026-09-26)

ai_agent_skills/directives/common.md + <cli>.partial.md  ← SSOT
   │  install/sync_all.ps1  (merge-block 주입)
   ├──▶ ~/.claude/CLAUDE.md    마커 구간         (계층 1 · 요약)
   ├──▶ ~/.gemini/GEMINI.md
   └──▶ ~/.codex/AGENTS.md
```

- **마커 구간(`# >>> ai_agent_skills >>>` ~ `# <<< ai_agent_skills <<<`) 을 직접 고치면 다음 배포에 덮인다(overwrite).**
- 계층 1 은 계층 2 의 **요약**이다. 같은 작업공간에서는 사실상 같은 규칙을 두 번 읽지만,
  계층 1 은 **다른 작업공간 세션에서도** 필요하므로 중복이 정당하다([체계 §5.3]<!--r578290112078--> *"정당한 중복"*).
- 계층 2 안에서 **부록 A(마커 밖)가 마커 안보다 우선**한다 — 더 좁은 범위가 이긴다.

## 4. 계층 5 는 어떤 설정에서 오나 (2026-07-30 실측)

```jsonc
// ~/.claude/settings.json — marketplace 등록
{ "model": "opus[1m]",
  "extraKnownMarketplaces": {
    "ai-vv-dev": { "source": { "source": "directory",
                                     "path": "<workspace>\\ai_agent_skills" } } } }

// <작업공간>/.claude/settings.json — plugin 활성화
{ "enabledPlugins": { "ai-vv-dev@ai-vv-dev": true } }
```

| 사실 | 결과 |
|---|---|
| `source: directory` 로 등록됐다 | **파일 복사가 없다** — repo 를 고치면 세션에서 `/reload-plugins` 만 하면 반영된다 |
| Codex 는 junction · Antigravity 는 copy | Antigravity 만 `install/sync_all.ps1` **재배포가 필요**하다 |

프로젝트 `CLAUDE.md` §1 불변식 2 와 같은 내용이며, 배포 대상별 차이는 그쪽이 정본이다.

## 5. 지시만 받고 **읽지는 않은 것**

*"참조했다"* 에는 두 종류가 있다. 아래는 **도구로 열지 않으면 참조되지 않는다.**

| 대상 | 지시한 규칙 | 언제 읽어야 하나 |
|---|---|---|
| `documents/session_handoff/`(`done/` 제외) | [WP-3.6]<!--r465709526470--> | **세션 시작 시** — 활성 파일이 있으면 완료를 판정해 닫는다 |
| 각 repo `CLAUDE.md` | 3층 구조 | 그 저장소에서 작업을 시작할 때 |
| 프로젝트 `documents/` | 프로젝트 `CLAUDE.md` §0 | 구현·변경·디버깅·질문 답변을 시작하기 전에 |

> **자동으로 들어오는 것과 지시받은 것을 구분하지 않으면,
> 열어 보지 않은 것을 "확인했다"고 말하게 된다.**

## 6. 재확인 방법

```powershell
# 계층 1·2 — 크기와 최종 수정 시각
Get-Item ~/.claude/CLAUDE.md, ./CLAUDE.md | Select-Object FullName, Length, LastWriteTime

# 계층 4 — 색인과 낱개 파일이 어긋났는지
Get-ChildItem ~/.claude/projects/<슬러그>/memory/ -File | Select-Object Name, Length, LastWriteTime

# 계층 5 — 어떤 marketplace·plugin 이 걸려 있나
Get-Content ~/.claude/settings.json, ./.claude/settings.json

# 세션 시작 판정 — 활성 handoff 가 있나
Get-ChildItem ./documents/session_handoff -File   # done/ 을 제외하려면 -Recurse 를 쓰지 않는다
```

---

## 변경이력

- **2026-10-27 (2차)** — plugin 이름을 `ai-vv-dev` 로 바꿨다(public_release 결정 11 — 공개 저장소 이름에 맞춘다). 날짜 붙은 옛 기록 줄은 «(현 …)» 로 덧붙였다.

- **2026-10-27** — 본문의 개인 경로를 자리표(`<user>` · `<workspace>`)로 바꿨다 — 공개본 정리와 같은 꼴이라 공개본에서 내용이 그대로다(사용자 결정 «살아 있는 문서만»). 경위: [public_export Phase 3](../Implementation/deploy/public_export/feature_task/phase_03.md)<!--r779866275977-->

- **2026-09-26** — §3 그림에 저장소 `AGENTS.md`(Codex · git 밖)를 더했다 — 같은 템플릿이 저장소마다 들어간다.
  경위: [profile_bootstrap Phase 15](../Implementation/deploy/profile_bootstrap/feature_task/phase_15.md)<!--r336902614866-->

- **2026-09-16** — §5 표에서 **「부록 A-3」 지목을 걷었다.**
  작업 원칙 템플릿을 압축하면서 배포본의 부록 A 를 비웠고(경위: [work_plan](../Works/principles_template_compression/work_plan.md)<!--r288641073133-->),
  *"작업 전 `documents/` 를 먼저 본다"* 는 규칙은 **각 저장소 `CLAUDE.md` §0** 이 온전히 갖고 있어
  그 칸에 이미 병기되어 있었다. **지목만 죽고 규칙은 그대로다.**

- **2026-07-30** — 최초 작성.
  세션 시작 시 무엇이 로드되는지 물어 실측한 결과를 옮겼다.
  기존 두 Reference 문서와 겹치는 부분(`MEMORY.md` 동작 · 디렉터리 맵)은 **링크로 돌렸다** —
  같은 사실을 세 문서에 적으면 반드시 갈라진다(§4.3).
  이 문서의 고유 범위는 **"세션 1턴에 주입되는 것의 전수 목록"** 이며,
  그것은 기존 두 문서가 답하지 않는 질문이다.

---

## 용어 요약표 ([WP-17]<!--r615032407641-->)

| 용어 | 쉬운 설명 |
|------|-----------|
| context(문맥 창) | 한 대화에서 모델이 한 번에 볼 수 있는 텍스트 전체. 여기 없는 파일은 도구로 읽어야 안다 |
| 계층(layer) | 지침이 쌓이는 층. 좁은 범위가 넓은 범위를 이긴다 |
| merge-block | 남의 설정 파일에 우리 블록만 안전하게 끼워 넣는 마커 구간 |
| 마커 구간 | `# >>> ai_agent_skills >>>` 와 `# <<< ai_agent_skills <<<` 사이. 배포기가 덮어쓰는 영역 |
| SSOT | 한 사실의 유일한 원본. 나머지는 링크만 건다 |
| plugin (Claude Code) | skill·agent 묶음을 폴더째 연결하는 방식. `source: directory` 면 복사 없이 원본을 읽는다 |
| junction | 윈도우의 디렉터리 링크. 원본을 고치면 즉시 반영된다 |
| deferred tool(지연 도구) | 이름만 미리 알려 주고 사용법은 필요할 때 불러오는 도구 |
| 2단 로딩 | 색인을 먼저 읽고, 필요할 때만 본문을 여는 방식 |
| session_handoff | 세션이 끝날 때 다음 세션에 넘기는 인수인계 메모. `done/` 은 이미 마감된 것 |
| 정당한 중복 | 서로 다른 상황에서 쓰이므로 허용되는 중복([체계 §5.3]<!--r578290112078-->) |
