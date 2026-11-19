---
type: work_plan
updated: 2026-11-19
status: closed
tag: t248732924534
---

# 묶음 2 배포 · Codex — 배포기 걷기의 숨김 파일(`Q-497`) · 공백 경로의 hook 변환 생성물(`Q-502`) — 계획

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **대기열** | [Q-497](../../Project_Task/completed_781_810/entry_2026-11-19_q497_q502_hidden_files_space_path.md)<!--r681933940977--> · [Q-502](../../Project_Task/completed_781_810/entry_2026-11-19_q497_q502_hidden_files_space_path.md)<!--r681933940977--> — 둘 다 전체를 다뤘다 · 완료 781차 |
| **이 가지** | `aas-worker-20261119-h` · 바탕 `main` `c8e5de9a` · 판 `v8.309` |
| **변경 대상** | `install/install.ps1`(«4. 검증» 절의 미등록 자산 걷기) · `tests/test_validate_exit_code.py`(시험 둘) · `adapters/lib/hook_python.ps1`(공백 확인 함수 하나 — 물음 1 이 가)일 때) · `adapters/claude_hooks_to_codex/handler.ps1` · `adapters/claude_hooks_to_antigravity/handler.ps1`(물음 2 가 가)일 때) · `tests/test_codex_hooks_transform.py` · `tests/test_antigravity_hooks_transform.py`(물음 2 가 가)일 때) · `documents/SDD/010_SDD_deploy/030_deployer.md`(§5 미등록 자산 문단 한 줄) · `documents/SDD/010_SDD_deploy/CHANGELOG.md` · `documents/SDD/020_SDD_rule_monitoring/180_harness_port.md`(§18.5 공백 «미정» 을 규범으로) · `documents/SDD/020_SDD_rule_monitoring/CHANGELOG.md` · `documents/Guide/install.md`(2 절 «그 장치에 필요한 것» 표 한 행 · 변경이력) · `documents/Implementation/deploy/asset_sync/feature_task/`(새 Phase) · `documents/Implementation/deploy/asset_sync/feature_plan.md`(변경이력 한 줄 · `updated`) · `documents/Implementation/rule_monitoring/hooks/feature_task/`(새 Phase) · `documents/Implementation/rule_monitoring/hooks/feature_plan.md`(변경이력 한 줄 · `updated`) · `documents/Works/deploy_codex_q497_q502/work_plan.md` · `documents/Works/deploy_codex_q497_q502/work_task.md` · `documents/Works/deploy_codex_q497_q502/walkthrough.md` |
| **들이기 단계에서 고칠 공유 파일** | `documents/Project_Task.md`(`Q-497` · `Q-502` 닫기) · 완료 이력과 새 완료 항목 · 구간 색인 · `documents/Works/README.md` · 두 Feature 의 `feature_task.md`(Phase 색인 — 생성물) · `documents/Tag.md` · `documents/documentation_system/Tag.md` · 사슬 집계(생성물) · `documents/.doc_provenance.json` · 경고 기준선 · `documents/metrics.md` — 모두 생성기로만 |
| **제공 · 필요** | 제공 — 없다(새 낱말 · 새 열쇠 없음) · 필요 — 없다 |
| **사슬 항목** | 고침 — `DD-TM-01`(`030 §5` 미등록 자산 문단) · `DD-RM-44`(`180 §18.5` 공백 «미정» 하나) · 요구 · 시나리오 · 시험 계획 0(물음 4 · 5 가 가)일 때) |
| **사슬 층 차례와 멈출 자리** | 걸음 1 설계 둘(`030` · `180`) → **멈춤 1 `묶음 2 SDD 층`** → 걸음 2 시험 먼저 · 코드 · Guide · Phase 둘 · 리허설 2 → **멈춤 2 들이기 전 보고** → 들이기 |
| **판 올림 예측** | 안 올림 — 근거는 아래 8 절 |
| **검사 무게** | `install/` · `adapters/` · `tests/` 를 고친다 — `check_all` 13단계(회귀 시험 전체)가 돈다 · 표면 검토는 사슬 문서 둘(`030` · `180`) |
| **필요한 번호** | 계열과 수만 — 번호는 조정자 AI 세션이 장부로 준다. Phase 2(`deploy/asset_sync` 1 · `rule_monitoring/hooks` 1) · 시험 · 대기열 · 요구 · 시나리오 · 설계 항목 0 · 완료 차수 1(들이기) |
| **결정** | 위임 — 사람 «Q-493에서 Q-505까지의 예정항목들에 대해서 묶음으로 병렬로 진행하고자 함.» · 고른 답 «다섯 묶음 (권장)» · «위임 · 판정 넷만 사람 (권장)» · «묶음마다 하나씩 지금 (권장)»(2026-11-19 · 조정자 AI 세션이 전함). **`Q-502` 의 갈림(6 절 물음 1)은 사람이 고른다** — 조정자 AI 세션이 승인한 자리는 진척의 «최종 평가 목록» 에 오른다.<br>**계획 승인**(2026-11-19): 조정자 «묶음 2 계획 — 권고대로 · 물음 1(Q-502 갈림)은 사람에게 올림» — 6 절 물음 2 ~ 7 모두 가). 물음 2 는 대기열 칸 밖이라 결과 보고에 «범위를 넓힌 까닭» 을 적는다 · 물음 1 은 다른 묶음의 사람 판정과 모아 묻는다 · 그동안 `Q-497` 을 먼저 작업 단계로 가도 된다(«작업 단계 시작» 뒤) · 이 묶음은 `180 §18.5` 의 «미정» 자리만 고친다 — `180 §18.5.5` 의 «왜:» 줄은 묶음 4(`Q-503`)가 고칠 수 있다.<br>**`Q-502` 갈림**(2026-11-19 · 조정자가 전함): 사람 «가) 배포 전제 + 멈춤 (권장)» · 겹침 «겹침 허용 · 함께 (권장)» — 설계 층은 처음대로 `030` · `180` 을 한 멈춤 |
| **자리 판정**(`doc-place` · `doc-impl` · 2026-11-19) | 조율형 `Works`([체계 §4.8.8]<!--r135776853986-->) — 고칠 것이 계속 사는 Feature 둘(배포기 `deploy/asset_sync` · hook 변환기 `rule_monitoring/hooks`)에 갈려 Phase 를 하나씩 연다 · 이 폴더는 물음 · 리허설 · 조율표를 갖고 닫힌다 |
| **진척** | [work_task.md](work_task.md)<!--r863782292433--> · 결과는 [walkthrough](walkthrough.md)<!--r895995405505--> |
| **작성** | 2026-11-19 · Claude Opus 5.5(`ai_agent_skills` 작업자 AI 세션 · 묶음 2 배포 · Codex) |

**최종 업데이트:** 2026-11-19 · **작성자:** Claude (Opus 5.5)

> **이 계획서는 «계획 단계» 의 산출물이다** — 사람이 6 절 물음 1 을, 조정자 AI 세션이 나머지 물음에 답하고 «작업 단계 시작» 을 줄 때까지 아무것도 고치지 않는다.

---

## 1. 배경 · 목적

두 항목 다 2026-11-19 앞 회차 결과 보고의 «남은 것» 에서 올린 후보다.

**`Q-497` — 배포기 걷기가 숨김 파일까지 센다.**
- 재료: [배포 · 공개 결과 보고](../deploy_export_q481_q488/walkthrough.md)<!--r765600356730--> 3 절.
- 지금: `install.ps1` «4. 검증» 절의 미등록 자산 걷기가 `Get-ChildItem -Recurse -File -Force` 다 — `-Force` 가 숨김 파일을 함께 돌려준다.
- 결과(추정): 다른 장치에서 탐색기 · Finder 가 남긴 숨김 파일(`.DS_Store` · `Thumbs.db` · `desktop.ini`)이 자산 폴더 안 · 규칙 밖에 있으면 «미등록 자산» 결손이 되고 `-Validate` 가 1 로 끝난다 — `sync_all.ps1` 3단계가 실패로 읽는다.
- 목적: 그런 파일을 자산으로 세지 않는다. 등록을 잊은 «보이는» 자산은 그대로 잡는다.

**`Q-502` — 공백 든 저장소 경로에서 hook 변환 생성물이 깨진다.**
- 재료: [SDD 잔여 결과 보고](../sdd_remainder_q489/walkthrough.md)<!--r622060593657--> 3 절 · 감시 설계 `180 §18.5` 의 두 번째 «미정».
- 지금: 변환 handler 는 `${CLAUDE_PLUGIN_ROOT}` 에 절대경로를 박은 뒤 인용 부호를 모두 지운다 — Codex 가 인용이 든 명령을 직접 spawn 하다 실패한 실측(2026-09-11) 때문이다. 그다음 `Set-HookPythonName` 이 `^\s*sh\s+\S*hooks[\\/]run_python\.sh\s+` 로 실행기를 벗긴다.
- 결과: 경로에 공백이 있으면 인자가 갈리고, 실행기 치환이 아예 맞지 않아 생성물 꼴이 `python sh C:\My Data\…/run_python.sh C:\My Data\…/x.py` 가 된다(2.1 절 재현).
- 목적: 사람이 고른 갈림대로 «깨진 생성물이 조용히 놓이는 일» 을 없앤다.

## 2. 재현 · 리허설 1 — 고치기 «전»(2026-11-19 · 기준 `c8e5de9a`)

### 2.1 `Q-502` 생성물 재현 — 저장소 밖에 쓰지 않는다

- 방법: 두 handler 를 `-RepoRoot 'C:\My Data\ai_agent_skills'`(있지 않아도 되는 문자열) · `-Dest <이 작업 폴더>\.q502_probe` 로 돌려 생성물을 읽고 그 폴더를 지웠다 — `~/.codex` · `~/.gemini` 에 쓰지 않았다 · 지운 뒤 `git status` 깨끗.
- Codex(`SessionStart` 첫 줄):
  - `command` — `python sh C:\My Data\ai_agent_skills/hooks/run_python.sh C:\My Data\ai_agent_skills/hooks/session_handoff_notice.py`
  - `commandWindows` — `cmd.exe /c python sh C:\My Data\…`(같은 꼴에 `cmd.exe /c`)
- Antigravity: `command` 가 같은 꼴 `python sh C:\\My Data\\…` — **같은 결함이 Antigravity handler 에도 있다**(대기열 칸은 Codex 만 적는다 → 물음 2).
- 확신도: 생성물의 «꼴» 은 확인했다. 생성된 명령을 실제 harness 에서 돌리지는 않았다 — 그래도 `python sh …` 는 `sh` 를 스크립트로 여는 꼴이라 어느 harness 에서도 돌지 않는다고 본다(추정).

### 2.2 `Q-497` 숨김 파일 실태

- 이 가지와 원래 작업 폴더의 자산 폴더 일곱(`skills` · `commands` · `agents` · `hooks` · `directives` · `packaging` · `profiles`)에서 `Get-ChildItem -Recurse -File -Hidden` — **둘 다 0건.**
- 결과: 이 장치에서는 고치기 전에도 결손이 나지 않는다 — 결함은 시험에서 숨김 파일을 일부러 두어 드러낸다(3.3 절).
- 추적 중인 점 이름 파일이 둘 있다 — `skills/.doc_warnings.json` · `profiles/.doc_warnings.json`. 둘 다 폴더째 맡는 규칙 아래라 고친 뒤에도 답이 같다.

## 3. `Q-497` — 고칠 꼴 · 시험 · 리허설

### 3.1 무엇을 «숨김» 으로 보나 (물음 3)

| 안 | 꼴 | 장치마다 같은 답인가 |
|---|---|---|
| **가) 권고** | `-Force` 를 두고, 저장소 기준 경로의 어느 마디가 점(`.`)으로 시작하거나 파일 · 폴더에 숨김 속성이 있으면 건너뛴다 | 같다 — `.DS_Store` 를 Windows 로 옮겨 숨김 속성이 없어도 건너뛴다 |
| 나) | `-Force` 만 뺀다 — 플랫폼의 «숨김» 정의를 따른다(Windows 숨김 속성 · macOS · Linux 점 이름) | 다르다 — Windows 에서는 점 이름 파일을 여전히 센다 |
| 다) | 이름 목록(`.DS_Store` · `Thumbs.db` · `desktop.ini`)만 건너뛴다 | 같다 — 그러나 목록이 두 번째 «등록» 이 되어 낡는다 |

- 근거: 대기열 칸의 걱정이 «다른 장치» 다 — 장치마다 답이 갈리면 같은 저장소가 한 장치에서 통과하고 다른 장치에서 실패한다.
- 한계(가): 점으로 시작하는 «진짜» 자산을 규칙 없이 두면 잡지 못한다. 지금 그런 자산은 0개다(2.2 절) — 결과 보고에 적는다.
- 배포 쪽은 손대지 않는다 — junction 은 폴더째 잇고 copy 는 `-Force` 로 숨김까지 옮긴다. 이 항목은 «세는 일» 만 고친다.

### 3.2 시험 — 고치기 «전» 에 깨지는 것부터

`tests/test_validate_exit_code.py` 에 둘을 더한다 — 임시 저장소 꼴(`_repo` · `USERPROFILE` 을 돌린 `pwsh`)은 그 파일의 것을 쓴다.

| # | 시험 | 고치기 전 | 고친 뒤 |
|:-:|---|---|---|
| T1 | `directives/` 아래 규칙 밖 파일에 숨김 속성(Windows 에서만 · 아니면 건너뜀) → `-Validate` | 1 — **실패한다** | 0 |
| T2 | `directives/.DS_Store`(속성 없음 · 점 이름) → `-Validate` | 1 — **실패한다** | 0(물음 3 이 가)일 때) |

- 기존 «규칙에 없는 자산 파일은 결손이다» 시험이 «보이는 파일은 그대로 잡는다» 를 지킨다.
- 숨김 속성은 `ctypes.windll.kernel32.SetFileAttributesW` 로 둔다 — 셸 명령(`attrib`)에 기대지 않는다.

### 3.3 리허설 2 — 고친 «뒤»

- 고친 `install.ps1 -Validate` 를 이 가지에서 실제 홈 그대로 돌린다 — `-Validate` 는 읽기만 한다. **결손 0 · 종료 코드 0** 을 본다.
- 숨김 파일이 0건인 장치라 답이 고치기 전과 같아야 한다 — 다르면 멈추고 보고한다.
- `sync_all.ps1` 은 돌리지 않는다 — 들이기 뒤 원래 작업 폴더에서만 돈다(지시서).

### 3.4 설계 · 문서

- `030 §5` 미등록 자산 문단 둘째 줄 끝에 한 문장 — *«숨김 파일(이름이 점으로 시작하는 마디 · 숨김 속성)은 자산으로 세지 않는다 — 탐색기 · Finder 가 남기는 파일이 장치마다 결손이 되지 않게.»* 머리 문장(규범)은 그대로 둔다 — 코드 안쪽 이름 · 수를 넣지 않는다.
- `Guide/` 는 고치지 않는다 — `install.md` 의 `-Validate` 행은 «미등록 자산» 만 말하고 세는 법을 적지 않는다(2026-11-19 `grep -n 미등록 documents/Guide/*.md`).

## 4. `Q-502` — 사람이 고를 갈림과 고칠 꼴

### 4.1 갈림 둘 (물음 1 — 사람)

| | 가) 배포 전제로 적는다 + handler 가 공백을 만나면 멈춘다(**권고**) | 나) handler 가 공백 경로를 지킨다 |
|---|---|---|
| 규범 | «저장소는 공백 없는 경로에 둔다» 를 배포 전제로 적는다 · 변환 handler 는 공백이 든 저장소 경로를 만나면 생성물을 쓰지 않고 멈춘다 | 변환 handler 는 공백 든 저장소 경로에서도 돌아가는 호출 꼴을 만든다 |
| 꼴 | `hook_python.ps1` 에 공백 확인 하나 · handler 둘이 생성 전에 부른다 · `throw` 로 «경로를 옮기라» 한 줄 | 감싼 실행 파일을 공백 없는 자리에 생성하거나(Windows `.cmd` · POSIX `.sh`), Windows 8.3 짧은 경로를 쓰거나, 인용을 되살린다 |
| 실측 필요 | 없다 — 생성물만 잰다 | 있다 — Codex 가 감싼 파일 · 인용을 어떻게 spawn 하는지를 Windows · macOS 실제 Codex 로 재야 한다(2026-09-11 실측은 «인용 제거 + `cmd.exe /c`» 를 함께 바꿔 둘을 가르지 못했다) |
| 생성물 · 재승인 | 공백 없는 장치는 생성물이 같다 — **Codex 재승인 없음** | 꼴이 바뀌면 모든 장치에서 `hooks.json` 내용이 바뀐다 — **재승인 한 번**([DD-RM-44]<!--r836101048345-->) |
| 남는 틈 | 공백 든 경로에 둔 사람은 배포가 멈춘다 — 고칠 길은 폴더 옮기기 | 홈 경로에도 공백이 있으면(Windows 사용자 이름) 감싼 파일의 자리도 공백이다 · 8.3 은 볼륨 설정에 따라 꺼져 있다 · POSIX 짝이 없다 |
| 범위 | 이 묶음 안 — 코드 몇 줄 · 시험 · 설계 · Guide 한 행 | 실측이 실제 홈의 CLI 설정을 건드린다 — **지시서의 금지선 밖** · 다른 묶음으로 나눠야 한다 |

**권고 근거.**
- 근거: 이 장치 · 다른 장치의 저장소 자리(`<workspace>\…`)에 공백이 없다 — 나)가 지킬 장치가 지금 없다.
- 근거: 나)는 실측 없이 쓸 수 없고 그 실측은 실제 홈의 `~/.codex` 를 고쳐야 한다 — 위임 범위 밖이다.
- 근거: 지금의 진짜 해는 «공백» 이 아니라 «깨진 생성물이 조용히 놓인다» 이다 — hook 이 소리 없이 죽는 [조용한실패셋]<!--r560182962547--> 꼴이다. 가)의 멈춤이 그것을 소리 나는 실패로 바꾼다.
- 확신도: 공백 경로를 쓸 사람이 앞으로도 없다는 것은 추정이다 — 공개본을 받는 사람의 홈 · 폴더는 알 수 없다. 그 경우 가)는 «멈추고 이유를 말한다» 까지만 한다.

### 4.2 가)일 때 고칠 꼴

- `adapters/lib/hook_python.ps1` 에 `Assert-HookRepoRootNoSpace([string]$root)` — 공백(`\s`)이 있으면 `throw "[hook 변환] 저장소 경로에 공백이 있다: <경로> — 공백 없는 경로로 옮긴 뒤 다시 배포한다(SDD §18.5)"`.
- 두 handler 가 `$RepoRoot` 를 정한 직후, 생성물을 쓰기 «전» 에 부른다 — 기존 생성물은 그대로 남는다(깨진 것으로 덮지 않는다).
- 결과: `install.ps1` 은 `$ErrorActionPreference = 'Stop'` 이라 그 자리에서 배포 전체가 멈춘다 — 물음 6.
- 실행기 치환(`\S*`)은 고치지 않는다 — 공백이 생성 전에 걸러지므로 그 정규식이 공백을 만날 일이 없다.

### 4.3 시험 — 고치기 «전» 에 깨지는 것부터

| # | 시험 | 고치기 전 | 고친 뒤 |
|:-:|---|---|---|
| T3 | Codex handler 를 `-RepoRoot '<tmp>\a b'` 로 → 종료 코드 · `hooks.json` | 0 · 깨진 생성물이 쓰인다 — **실패한다** | 0 이 아니다 · 파일이 생기지 않는다 · 출력에 «공백» |
| T4 | Antigravity handler 같은 꼴(물음 2 가 가)일 때) | 같음 — **실패한다** | 같음 |

- 기존 시험(공백 없는 `ROOT`)은 생성물이 한 글자도 바뀌지 않아야 한다 — 재승인이 들지 않는다는 근거다.

### 4.4 설계 · 문서

- `180 §18.5` 의 두 번째 «미정» 줄을 규범 문단으로 바꾼다 — *«변환 handler 는 공백이 든 저장소 경로를 만나면 생성물을 쓰지 않고 멈춰야 한다 — 그 harness 가 인용 없는 명령을 쪼개 실행하므로 공백 경로는 인자가 갈린 채 놓이고 — 어기면 hook 이 소리 없이 죽는다.»* 머리 문장에 함수 이름 · 수를 넣지 않는다.
  - 둘째 줄 «한계» — 공백 든 경로를 지키는 꼴은 두지 않는다 · 지키려면 실제 harness 실측이 든다(2026-09-11 실측이 인용과 spawn 을 가르지 못했다).
- `Guide/install.md` 2 절 «그 장치에 필요한 것» 표에 한 행 — **저장소 경로에 공백이 없다** · Codex · Antigravity hook 변환이 공백 경로에서 멈춘다.
- 확신도: `Guide/install.md` 116 줄 «경로에 공백이 있으면 명령에서 따옴표로 감싼다» 는 사람이 치는 명령 이야기라 그대로 둔다(작업 단계에서 다시 읽는다).

## 5. 차례 · 커밋 단위 · 멈춤

| 걸음 | 무엇 | 커밋 |
|:-:|---|---|
| 1 | `030 §5` 한 문장 · `180 §18.5` 규범 문단 · 설계 변경이력 둘 | **멈춤 1 `묶음 2 SDD 층`** — 직접 표면 검토 회차를 끝낸 뒤 보고 · 승인 «뒤» 가지 안 커밋 하나 |
| 2 | 시험 T1 ~ T4 먼저(T1 · T2 · T3 · T4 실패 확인) → `install.ps1` · `hook_python.ps1` · handler 둘 → 이 파일들의 시험 통과 → `Guide/install.md` → Phase 둘 · Feature 계획서 두 줄 → `[Parser]::ParseFile()` → 리허설 2 → `check_all` | 가지 안 커밋 하나 · **멈춤 2 들이기 전 보고** |
| 3 | «들이기 단계 시작» 뒤: `main` 을 이 가지에 합침(rebase 아님) → 회귀 → 장부 `land` → «Ledger» 커밋 → 생성기 · 공유 파일 · 마감(완료 항목 · walkthrough · 두 칸 닫기) → `check_all` → 다음 호출에서 커밋 → 원래 작업 폴더 앞으로 감기 → push | 마감 커밋 · push |

- `sync_all.ps1` 은 원래 작업 폴더에서 들인 뒤 돈다 — `install.ps1` · handler 를 고치므로 배포 대상이다. 공백 없는 장치라 Codex `hooks.json` 내용은 같아야 한다 — 다르면 재승인이 든다고 보고한다.
- 물음 1 이 나)면 이 계획을 다시 쓰고 멈춘다 — `Q-502` 를 이 묶음에서 떼어 실측 묶음으로 낼지 조정자에게 묻는다.

## 6. 물음

### 6.1 사람이 고를 물음

답의 보기 — *«Q-502 갈림 — 가) 배포 전제 + 멈춤»* · *«Q-502 갈림 — 나) handler 가 지킨다»*.

| # | 물음 | 권고 | 다른 길 |
|:-:|---|---|---|
| 1 | **`Q-502` 공백 경로 «미정» 의 갈림** | 가) «공백 없는 경로에 둔다» 를 배포 전제로 적고, 변환 handler 는 공백을 만나면 생성물을 쓰지 않고 멈춘다 — 실측이 들지 않고 재승인도 없다(4.1 절) | 나) handler 가 공백 경로를 지키는 꼴(감싼 실행 파일 등) — 실제 Codex 실측이 들어 이 묶음의 금지선 밖 · 모든 장치에서 재승인 |

### 6.2 조정자 AI 세션이 정할 물음

답의 보기 — *«묶음 2 계획 — 권고대로»* · *«묶음 2 계획 — 물음 6 은 나) · 나머지 권고대로»*.

| # | 물음 | 권고 | 다른 길 |
|:-:|---|---|---|
| 2 | **Antigravity handler 도 함께 고치나** | 가) 함께 — 같은 결함이 재현됐고(2.1 절) 공백 확인을 공통 `hook_python.ps1` 에 두면 한 줄 부름이다 | 나) Codex 만 — 대기열 칸 글자대로 · Antigravity 는 새 후보로 |
| 3 | **`Q-497` 에서 «숨김» 의 뜻** | 가) 점 이름 마디 또는 숨김 속성 — 장치마다 같은 답(3.1 절) | 나) `-Force` 만 뺀다 · 다) 이름 목록 |
| 4 | **시험 계획에 행을 더하나**(`Q-497`) | 가) 더하지 않는다 — `IT-45`(미등록 자산 0건)가 이미 같은 명령 · 같은 통과 조건을 잰다 · T1 · T2 가 숨김 쪽을 잰다 | 나) 숨김 파일 한 행 — `IT` 번호 하나 · 시험 계획 층 멈춤 |
| 5 | **시험 계획에 행을 더하나**(`Q-502`) | 가) 더하지 않는다 — 생성물 꼴은 단위 시험 T3 · T4 가 잰다 | 나) 한 행 — `IT` 번호 하나 |
| 6 | **공백을 만난 handler 가 배포 전체를 멈추나** | 가) 멈춘다(`throw`) — 그 장치의 hook 은 어차피 죽어 있다 · 소리 나는 실패가 낫다 | 나) 그 생성물만 건너뛰고 warning · 나머지 배포는 계속 — 끝 종료 코드는 0 이라 다시 조용해진다 |
| 7 | **설계 층 멈춤을 하나로 묶나** | 가) `030` · `180` 을 한 멈춤 — 둘 다 몇 줄 | 나) 항목마다 따로 |

## 7. 되돌리기

`install.ps1` 걷기 한 줄 · `hook_python.ps1` 함수 하나 · handler 둘의 부름 한 줄 · 시험 · 문서 줄이라 커밋을 되돌리면 원복된다.
공백 없는 장치에서는 생성물이 바뀌지 않으므로 되돌려도 Codex 재승인이 들지 않는다.

## 8. 판 올림 예측

**안 올림 — 따르는 저장소가 밟을 것이 생기지 않는다**(추정).
- 근거: 고치는 것은 배포기 · 변환 handler · 그 시험 · 배포 · 감시 설계 · 안내서다. 규격(`documentation_system/`) · 검사기 · hook 스크립트 · skill 을 고치지 않는다.
- 조건: 들이기 때 `doc-edition` 으로 다시 판정하고 «안 올린다» 를 walkthrough 에 남긴다.

## 9. 결과

완료 781차로 두 칸을 닫았다(2026-11-19) — 커밋은 진척의 최종 평가 2 행 · 계획대로 되지 않은 것은 [결과 보고](walkthrough.md)<!--r895995405505--> 1 절.
- 판 올림: **안 올림** — 마감 때 다시 판정했다 · 규격(`documents/documentation_system/`)과 문서 검사 규칙을 고치지 않았다(`doc-edition`).
- 범위를 넓힌 것: Antigravity handler 를 함께 고쳤다(물음 2 가)) — 까닭은 결과 보고 1 절.

## 변경이력

- **2026-11-19 (4차)** — 9 절 결과 · 닫음(Claude Opus 5.5).

- **2026-11-19 (3차)** — 머리글 «결정» 에 `Q-502` 사람 갈림 한 줄(Claude Opus 5.5).

- **2026-11-19 (2차)** — 머리글 «결정» 에 계획 승인 한 줄(Claude Opus 5.5).

- **2026-11-19** — 최초 작성 — 멈춤 «묶음 2 계획»(Claude Opus 5.5).

## 용어 요약표

| 용어 | 쉬운 설명 |
|---|---|
| 배포기 | `install/install.ps1` — skill · 명령 · 지침 · hook 선언을 각 CLI 자리에 놓는 스크립트 |
| 미등록 자산 | 배포 선언(`manifest.yaml`)의 어느 규칙에도 들지 않은, 자산 폴더 안의 파일 |
| 숨김 파일 | 이름이 점으로 시작하거나(macOS · Linux) 숨김 속성이 붙은(Windows) 파일 — 탐색기 · Finder 가 스스로 만든다 |
| 변환 handler | `adapters/<이름>/handler.ps1` — Claude 의 hook 선언을 다른 harness 의 꼴로 바꿔 쓰는 스크립트 |
| 실행기 | `hooks/run_python.sh` — Claude 쪽 hook 이 python 을 고르는 셸 스크립트 · 다른 harness 생성물에서는 벗긴다 |
| spawn | 셸을 거치지 않고 프로그램을 바로 띄우는 것 — 인용 부호를 셸이 풀어 주지 않는다 |
| 재승인 | Codex 가 `hooks.json` 내용이 바뀔 때마다 사람에게 받는 승인 — 받기 전에는 hook 이 꺼져 있다 |
| 8.3 짧은 경로 | Windows 가 옛 호환으로 주는 공백 없는 경로 이름(`MYDATA~1`) — 볼륨에 따라 꺼져 있다 |
| 리허설 | 고치기 전 · 뒤에 같은 꼴로 실제로 돌려 보는 것 |
