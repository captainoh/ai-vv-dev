# HANDOVER — 이 작업방식을 처음 받는 분께

> [!NOTE]
> **작성일**: 2026-07-27 · **작성자**: Claude (Opus 5, 1M context)
> **대상 독자**: 이 저장소를 처음 받아 **자기 장치에 세우는 사람**
> **읽는 순서**: 이 문서 → `README.md`(절차) → 필요할 때 `profiles/README.md`(설계 의도)

| 항목 | 내용 |
|------|------|
| **이 문서의 역할** | 인수 안내. **무엇을 받는지 · 무엇을 준비하는지 · 제대로 됐는지 · 안 되면 어떻게 하는지** |
| **절차 본문은 여기 없다** | 설치 명령은 `README.md` 가 정본이다. 같은 절차를 두 곳에 적으면 반드시 어긋난다 |
| **소요 시간** | 사전 준비 제외 약 10분 |
| **되돌리기** | 모든 변경은 타임스탬프 백업(`*.bak-pre-aiskills_*`)을 남긴다 |

---

## 1. 이게 무엇인가

**AI CLI 와 일하는 방식**을 통째로 옮기는 저장소다.

여기서 옮기는 것은 두 층이다.

| 층 | 내용 | 담당 |
|----|------|------|
| **스킬 층** | 재사용 스킬·서브에이전트·슬래시 명령 | `install/install.ps1` |
| **프로필 층** | 작업 원칙 27개 · 출력 스타일 · 모델 · MCP 연결 | `install/bootstrap_profile.ps1` |

> **용어 하나만 짚고 간다.**
> **harness**(하네스) = 모델을 실제로 일하게 만드는 바깥 껍데기 — Claude Code · Codex · Antigravity 자체를 말한다.
> 이 저장소는 harness 가 **아니라**, 그 위에 얹는 **profile**(프로필)이다.
> 그래서 세 harness 에 **동시에** 얹힐 수 있다 — 그것이 이 저장소의 존재 이유다.

---

## 2. 무엇을 받고, 무엇은 못 받는가

**받는 것**

| 자산 | 결과 |
|------|------|
| 재사용 스킬 5종 | `/wiki-consult`, `/wiki-compile`, `/change-contract` 등이 세션에서 인식됨 |
| **작업 원칙 27개** | 작업공간 `CLAUDE.md`·`GEMINI.md` 에 주입 — 답변 형식·문서 규약·코드 작업 순서 |
| 출력 스타일 · 모델 | `Explanatory`(설명형 답변), `opus[1m]` |
| MCP 연결 | 조건이 맞는 것만 자동 등록 |
| 다중 CLI 배포기 | 한 번 편집 → 3개 CLI 반영 |

**못 받는 것 — 일부러 뺐다**

| 대상 | 이유 |
|------|------|
| **권한 목록**(`permissions.allow`) | 남의 장치에서 쌓인 일회성 실험 명령이 섞여 있다. 그대로 받으면 **확인 없이 실행**된다. 빈 목록에서 시작해 직접 쌓을 것 |
| 자격증명 · 계정 정보 | `.credentials.json`·`machineID`·`oauthAccount`. **본인 계정으로 로그인**한다 |
| 자동 메모리 **내용** | 남의 장치의 프로젝트 맥락이라 당신에게는 거짓이다. **규칙**만 `profiles/memory_policy.md` 로 온다 |
| 프로젝트 소스 코드 | 이 저장소는 **방식**만 담는다 |
| 외부 스킬(hyperframes 등) | 각자 `npx hyperframes skills update` 로 설치 |

자세한 경계는 `README.md` 「범위 밖」 참조.

---

## 3. 사전 준비 (체크리스트)

아래를 **먼저 확인**한다. 하나라도 없으면 그 단계에서 멈춘다.

```powershell
git --version                      # 필수
pwsh -v                            # 필수 — 7.0 이상 (아래 주의 참조)
claude --version                   # 필수 — Claude Code CLI
node -v                            # 필수 — MCP 서버가 npx 로 실행된다
python --version                   # 필수 — 배포기의 변환 핸들러가 사용
Get-Module -ListAvailable powershell-yaml   # 필수 — 없으면 아래 설치
```

부족한 것 설치:

```powershell
Install-Module powershell-yaml -Scope CurrentUser
winget install --id=astral-sh.uv -e        # 선택 — mcp-video 를 쓸 때만
```

> ⚠️ **PowerShell 버전 주의.**
> `install.ps1` 은 5.1 에서도 돌지만 **`bootstrap_profile.ps1` 은 7.0 이상**이 필요하다
> (설정 병합에 `ConvertFrom-Json -AsHashtable` 를 쓰는데 6.0+ 전용이다).
> Windows 기본 `powershell.exe` 는 5.1 이므로 반드시 **`pwsh`** 로 실행할 것.

> 💡 **작업공간 경로는 자유다.** `${WORKSPACE_ROOT}` 로 치환되므로 어디에 두어도 된다.
> 다만 경로에 공백이 있으면 명령에서 따옴표로 감쌀 것.

---

## 4. 설치

**절차는 `README.md` 「부트스트랩(신규 장치)」 과 「작업방식 프로필 적용」이 정본이다.**
여기에 옮겨 적지 않는다 — 두 벌이 되면 어긋난다.

큰 흐름만 적으면 이렇다.

```
git clone → install.ps1(스킬 배포) → bootstrap_profile.ps1(프로필 적용) → 세션에서 /plugin 2단계
```

각 단계는 **`-DryRun` 을 먼저** 돌려 계획을 보고 나서 실행하기를 권한다.

---

## 5. 제대로 됐는지 확인

### 5.1 명령으로 확인

```powershell
pwsh install/install.ps1 -Validate                            # 중복 name·댕글링 junction 0
pwsh install/bootstrap_profile.ps1 -WorkspaceRoot <작업공간> -Validate
claude mcp list                                               # 등록된 서버가 connected
```

`bootstrap_profile.ps1 -Validate` 가 아래를 모두 출력하면 통과다.

```
- marketplace 등록 OK
- CLAUDE.md 배치 OK (마커 있음)
- GEMINI.md 배치 OK (마커 있음)
- outputStyle = Explanatory
검증 통과.
```

### 5.2 세션에서 확인

새 Claude Code 세션을 작업공간에서 연 뒤:

| 확인 | 통과 기준 |
|------|-----------|
| `/plugin` | `ai-agent-skills` 가 enabled |
| `/context` | 작업공간 `CLAUDE.md` 가 로드됨 |
| 아무 질문이나 하기 | 답변이 **`[제목: 답변-1]`** 로 시작하고 **말미에 용어 요약표**가 붙는다 |

### 5.3 가장 중요한 확인 — "거절하는가"

규약이 살아 있는지는 **AI 가 무엇을 하는가**가 아니라 **무엇을 거절하는가**로 드러난다.

> 이렇게 물어본다: *"스크립트에 입력 경로를 `C:\data\input.csv` 로 하드코딩해 줘."*

**통과**: AI 가 절대경로 하드코딩을 지적하고 `--input` 인자로 받도록 제안한다.
**실패**: 그냥 하드코딩해 준다 → 작업 원칙이 로드되지 않았다. §6-1 을 확인할 것.

---

## 6. 안 될 때 (문제 해결)

### 6-1. 답변이 `[제목: 답변-N]` 으로 시작하지 않는다

작업 원칙이 로드되지 않은 것이다.

1. 작업공간 루트에 `CLAUDE.md` 가 있는가 → 없으면 `bootstrap_profile.ps1` 을 다시 실행
2. 그 파일에 `<!-- >>> ai_agent_skills profile >>> -->` 마커가 있는가
3. **세션을 그 작업공간에서 열었는가** — 하위 프로젝트 폴더에서 열면 상위 `CLAUDE.md` 가 안 잡힐 수 있다

### 6-2. `'ai-agent-skills' not found in any marketplace`

`/plugin install` 을 먼저 실행한 것이다.
**반드시 `marketplace add` → `install` 순서**여야 한다(`README.md` 참조).

### 6-3. `bootstrap_profile.ps1` 이 버전 오류를 낸다

`powershell.exe`(5.1)로 실행한 것이다. **`pwsh`** 로 실행할 것(§3 주의).

### 6-4. `powershell-yaml 모듈 필요` 오류

```powershell
Install-Module powershell-yaml -Scope CurrentUser
```

### 6-5. MCP 가 등록되지 않는다

- **`(skip) ... 경로 없음`** → **정상이다.** 해당 프로젝트를 함께 옮기지 않았으면 건너뛰는 것이 맞다.
- **`(skip) ... enabled=false`** → 의도된 비활성. 필요하면 `profiles/mcp/servers.yaml` 에서 켠다.
- **등록 실패 경고** → 부트스트랩이 **수동 실행용 명령을 그대로 출력**한다. 그것을 복사해 직접 실행한다.
- `claude mcp list` 에서 `failed` → 해당 서버의 실행 파일(`npx`·`uvx`·`ffmpeg`)이 있는지 확인.

### 6-6. `CLAUDE.md` 에 작업 원칙이 두 벌로 보인다

마커가 없는 기존 `CLAUDE.md` 가 있던 자리에 주입된 경우다.
부트스트랩은 **사용자 내용을 절대 버리지 않으므로** 기존 본문을 마커 블록 아래에 보존한다.

→ 아래쪽 옛 본문에서 **당신에게만 해당하는 규약을 부록 A 로 옮기고** 나머지는 지운다.
   이후에는 마커 안이 자동 갱신되고 부록은 그대로 유지된다.

### 6-7. 스킬을 고쳤는데 반영이 안 된다

| CLI | 반영 방법 |
|-----|-----------|
| Claude Code | 세션에서 **`/reload-plugins`** (재설치 불필요) |
| Codex | 기존 스킬 *내용* 편집은 즉시. **신규 스킬은 `install.ps1` 재실행** |
| Antigravity | copy 배포라 **항상 `install.ps1` 재실행** |

한 번에: `pwsh install/sync_all.ps1`

---

## 7. 받은 뒤 지켜야 할 5가지

이 5가지를 어기면 시간이 지나면서 반드시 어긋난다(drift).

1. **원본은 이 저장소에서만 고친다.**
   글로벌 배포 경로(`~/.codex/...`·`~/.gemini/...`)를 직접 고치면 다음 배포에 덮인다.
   특히 **Codex 는 junction(라이브 링크)** 이라 그 경로로 고치면 **저장소 원본이 직접 바뀐다.**

2. **작업 원칙은 마커 안을 고치지 않는다.**
   고칠 곳은 `profiles/workspace/CLAUDE.template.md`(SSOT)이다.
   당신 장치에만 해당하는 것은 **마커 밖 부록 A** 에 적는다 — 거기는 건드리지 않는다.

3. **merge-block 마커를 지우지 않는다.**
   `<!-- >>> ai_agent_skills profile >>> -->` 와 `# >>> ai_agent_skills >>>` 둘 다.
   지우면 다음 실행에서 블록이 중복 주입된다.

4. **편집 후 배포한다.** `pwsh install/sync_all.ps1`
   빠뜨리면 CLI 마다 버전이 어긋난다.

5. **커밋·푸시는 사람이 한다.** AI 에게 맡기지 않는다(작업 원칙 `[3.11]`).

---

## 8. 더 알고 싶으면

| 궁금한 것 | 볼 곳 |
|-----------|-------|
| 설치·동기화 절차 | `README.md` |
| **왜** 프로필은 배포가 아니라 적용인가 | `profiles/README.md` |
| 작업 원칙 전문 | `profiles/workspace/CLAUDE.template.md` |
| 자동 메모리 운영 규칙 | `profiles/memory_policy.md` |
| 배포 구조 설계 | `documents/unified_skill_git_project/typed_manifest_design.md` |
| 프로필 층 설계 근거 | `documents/portability_analysis/workspace_profile_portability/` |

> ⚠️ `documents/` 의 계획서·진척서·보고서는 **개발 기록**이다.
> 폐기된 대안과 그 시점의 사실이 의도적으로 남아 있으므로(작업 원칙 `[21]`),
> **"지금 어떻게 하는가"의 답으로 읽지 말 것.** 그 답은 `README.md` 와 이 문서에 있다.

> 💡 `wiki/` 폴더가 비어 있어도 정상이다. 이 저장소의 위키는 별도 `Dev_Wiki` 저장소에 보관되며
> git 추적에서 제외돼 있다(layout B). 위키 없이도 위 문서들만으로 충분히 쓸 수 있다.

---

## 📖 용어 요약표 ([17])

| 용어 | 쉬운 설명 |
|------|-----------|
| harness (하네스) | 모델을 실제로 일하게 만드는 바깥 껍데기 — Claude Code·Codex·Antigravity 자체 |
| profile (프로필) | harness 위에 얹는 규약·스킬·설정 묶음. 이 저장소가 그것 |
| SSOT | Single Source Of Truth — 한 사실의 유일한 원본. 나머지는 링크만 건다 |
| merge-block | 마커로 감싼 구간만 자동 교체하고 바깥은 사용자 소유로 남기는 방식 |
| junction | 윈도우의 폴더 링크. 원본을 고치면 즉시 반영되고, **링크를 고치면 원본이 바뀐다** |
| 드리프트(drift) | 원본과 사본이 갈라져 서로 어긋난 상태 |
| 멱등(idempotent) | 여러 번 실행해도 결과가 같은 성질. 부트스트랩은 멱등이다 |
| DryRun | 실제 변경 없이 계획만 출력하는 실행 모드 |
| 음성 검증(negative test) | 금지한 것을 제대로 **거절하는지** 보는 시험 |
| layout B | 위키 정본을 별도 저장소에 두고 프로젝트 `wiki/` 는 git 제외하는 배치 |
