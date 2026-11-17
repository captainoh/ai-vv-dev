---
type: work_plan
updated: 2026-11-17
status: closed
tag: t883892634305
---

# Antigravity hook 시간 상한이 평면 이벤트에도 듣나 `Q-457` — 계획

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **대기열** | `Q-457` — 이 묶음이 항목 전체를 다룬다 · 들이기 단계에서 닫는다 |
| **변경 대상** | 계획 단계 — `documents/Works/antigravity_hook_timeout_q457/work_plan.md` · `work_task.md` · `walkthrough.md` 셋뿐이다. 작업 단계는 재기 결과로 갈린다(«결과별 다음 걸음» 절) — «듣는다» 면 `documents/Reference/antigravity_structure.md`(«(8) Hooks» 표 «시간 상한» 행) · `documents/SDD/020_SDD_rule_monitoring/180_harness_port.md`([SDD_RM §18.5.2]<!--r109758860175--> 의 «왜» 근거 한 구절 — 물음 3 이 (가)일 때) · 같은 폴더 `CHANGELOG.md` · 같은 `180` 의 §18.5.1 «Antigravity payload 에는 `cwd` 키가 없었다» 문장과 참고 문서 «(8) Hooks» «stdin» 행(곁 발견 — `agy 1.5.10` payload 에 `cwd` 가 있다 · 조정 쪽 결정 2026-11-17 · 그 문장에 기대는 코드는 고치지 않고 판정만 보고) · `documents/SDD/020_SDD_rule_monitoring/032_hook_answer.md`(루트를 정하는 차례 «미정» → 규범) · `hooks/harness.py` · `scripts/check_answer.py`(주석만 — 조정 쪽 결정 물음 A (가) · 2026-11-17) · `documents/metrics.md`(생성물). «안 듣는다» 면 그 위에 `adapters/claude_hooks_to_antigravity/handler.ps1` · `tests/test_antigravity_hooks_transform.py` · Feature `rule_monitoring/hooks` 의 새 Phase 하나 — 고칠 안을 고른 뒤 이 행을 다시 적는다 |
| **고칠 안만 — 이 묶음이 고치지 않는다** | 표면 검토 hook 의 예산(`DD-RM-17`) — «안 듣는다» 이고 고칠 안 (나)가 골라질 때만 범위에 든다(«결과별 다음 걸음» 절 «안 듣는다») |
| **들이기 단계에서 고칠 공유 파일** | `documents/Project_Task.md`(대기열 `Q-457` 닫기 · `Q-406` · `Q-344` 닫기 — 사람 «(1) Q-406, Q-344 를 닫아줘.» · 2026-11-17 조정자 지시) · 완료 이력 새 항목과 그 색인 · `documents/Works/README.md`(생성물) · Tag 사전 두 벌 · 신선도 기준선 · 경고 기준선(늘면) · «안 듣는다» 로 변환기를 고치면 Phase 색인(생성물)과 `install/sync_all.ps1` 배포(들이기 끝에 원래 작업 폴더에서만) |
| **제공 · 필요** | 제공 — 없음 · 필요 — 없음 |
| **필요한 번호** | 계획 단계 0. 작업 단계는 결과로 갈린다 — «듣는다» 면 0 · «안 듣는다» 면 Phase 1(Feature `rule_monitoring/hooks` — 장부 발급) · 설계 항목 0 ~ 1(고칠 안 (다)를 고르면 새 항목일 수 있다) · 요구 0 · 시나리오 0 · 대기열 0. 완료 차수 1 은 들이기 단계(장부 계열이 아니다) |
| **사슬 항목** | `DD-RM-44`(감시 설계 [DD-RM-44]<!--r836101048345--> — 선언 배포) — 요구 · 시나리오는 고치지 않는다(«사슬 판정» 절) |
| **사슬 층 · 멈출 자리** | 멈춤 «Q-457 계획»(이 커밋 뒤) → 재기(이 PC · Mac) → 멈춤 «Q-457 재기 판정» → 결과별 층(«결과별 다음 걸음» 절) → 들이기 전 보고 |
| **판 올림 예측** | 안 올림 — 검사기 · 규격 본문을 고치지 않는다(«판» 절) |
| **검사 무게** | 가벼움 — 재기는 저장소 밖 임시 폴더에서 한다 · «안 듣는다» 면 변환기 하나 · 시험 하나 · `check_all` 회귀 |
| **승인** | 사슬 층은 조정자 AI 세션이 내용 검토 뒤 승인한다 — 사람의 위임 «ai_agent_skills 과 md_to_video 의 결정권한을 위임 함.» · «위임 다시 줌». 사람 계정을 쓰는 걸음(물음 1)은 사람이 정한다 |
| **커밋** | «조정자가 승인한 것은 git 의 commit 및 push 작업을 너가 직접 수행하도록 한다.» — 계획 단계는 제 가지 커밋만 · push 안 함 |
| **성격** | 조율형 `Works` — 확인이 본체다. 자리 판정(`doc-place` · 2026-11-17): 이 작업으로 종료된다 · 살아 있는 회차는 한 번 재는 확인이라 `Integration_Test/` 가 아니다 · 병렬 묶음의 계획 단계라 `Works/<issue>/` 다 — 제자리. 고칠 일이 생길 때만 Feature `rule_monitoring/hooks` 에 Phase 를 연다(hook 방언 변환기의 몫 — 완료 736차 결과 보고 «계획대로 되지 않은 것» 1) |
| **진척** | [work_task.md](work_task.md)<!--r702680461775--> · 결과는 [walkthrough](walkthrough.md)<!--r709958103184--> |
| **작성** | 2026-11-17 · Claude Opus 5.5(작업자 AI 세션 `aas-worker-20261117-10` · 떼어 낸 작업 폴더 · 바탕 `24bda1f8`) |

---

## 1. 배경 · 목적

사람의 원문(조정자 AI 세션 전달 · 2026-11-17):

- «권고 1 : Q-325 들인 뒤 Q-457 를 진행 한다.»
- «끝난 세션 보관하고 worktree 지우기. Q-457 진행해줘.»

대기열 행의 요지 — 변환기는 이제 표면 검토 hook(`Stop`)에 `timeout` 1200 을 옮긴다(완료 736차).
그런데 Antigravity 공식 hook 문서는 그 칸을 `matcher` 묶음 안의 핸들러에만 적는다.
평면 이벤트(`Stop` 처럼 `matcher` 묶음 없이 핸들러를 바로 나열하는 이벤트)에서 그 칸이 듣지 않으면,
표면 검토는 harness 기본값 30초에 끊겨 «검토 없이 지나갔다» 도 남기지 못한다(요구 `SR-45` 의 침묵 꼴).

목적 — 그 칸이 평면 핸들러에서 듣는지 «살아 있는 회차» 로 재고, 결과에 맞춰 닫거나 고친다.

## 2. 지금의 사실 — 읽어서 확인했다

| 무엇 | 지금 | 자리 |
|---|---|---|
| 이 PC 의 Antigravity | 있다 — `agy` **1.5.10**(`AppData\Local\agy\bin\agy.exe`) · 앱 폴더(`AppData\Local\Programs\antigravity`) · `~/.gemini` 에 로그인 자취(`oauth_creds.json`) | 2026-11-17 `agy --version` · 폴더 목록(읽기만) |
| 헤드리스 실행 | `agy -p "…"` · `--print-timeout`(0 이면 턴이 끝날 때까지) · `--log-file` | `agy --help` |
| 배포된 전역 선언(이 PC · 읽기만) | `~/.gemini/config/hooks.json` — `Stop` 은 평면 핸들러 셋 · 표면 검토 줄이 `timeout` 1200 · 나머지 60 · `PostToolUse` 만 `matcher` 묶음 | 전역 배포 자리 |
| 작업공간 선언 자리 | `.agents/hooks.json` — 2026-09-11 `agy 1.2.1` 에서 전역과 함께 걸린다고 실측했다 | [Antigravity 구조](../../Reference/antigravity_structure.md)<!--r314771297109--> «(8) Hooks» |
| 공식 문서의 칸 | `timeout` · 초(정수) · 없으면 30초 · `matcher` 묶음 안 핸들러에만 적는다 | 같은 표 «시간 상한» 행(2026-11-17 문서) |
| Mac mini | Antigravity(앱 + `agy`)가 있다 · 고른 해석기는 Homebrew `python3` | 감시 설계 [DD-RM-85]<!--r679743071955--> «왜» · 완료 749차 |

**전역 선언도 같은 회차에 돈다** — 임시 폴더에는 문서 체계 표지(`.doccheck.json`)가 없어 우리 hook 들은 출력 없이 끝난다(감시 설계 `DD-RM-68`).
그래서 재기를 흐리지 않는다 — 확신도: 중(2026-11-11 규범 · 이 회차에서 다시 본다).

## 3. 재는 차례

### 3.1 변종 셋

| 변종 | 선언 꼴 | `timeout` | 언제 |
|:-:|---|---|---|
| A | 평면 `Stop` 핸들러 하나 | 120 | 늘 |
| B | 평면 `Stop` 핸들러 하나 | 10 | 늘 |
| C | `Stop` 을 `matcher` 묶음 꼴로(`matcher` 빈 문자열) | 10 | A · B 가 «안 듣는다» 일 때만 — 고칠 안 (가)가 설 수 있는지 미리 본다 |

**B 가 왜 있나** — A 만으로는 «70초 다 잤다» 가 «120 이 들었다» 인지 «아무도 안 끊었다»(harness 가 셸만 죽이고 python 은 남았다)인지 못 가른다.
B 는 10초에 끊겨야 하므로 그 둘을 가른다.

### 3.2 표지 — 잠든 동안 5초마다 남긴다

probe 스크립트(`probe.py` · 임시 폴더 안)는 이렇게 한다.

1. stdin(이벤트 payload)을 읽어 `payload_<변종>.json` 에 남긴다 — 어느 이벤트로 불렸는지의 증거.
2. `probe_<변종>.log` 에 `start` 한 줄.
3. 5초마다 `beat <경과초>` 한 줄(열고 · 쓰고 · 닫는다 — 끊겨도 앞 줄은 남는다) · 열네 번(70초).
4. 끝나면 `done 70` 한 줄 · stdout 에는 아무것도 쓰지 않는다(`Stop` 되먹임 `decision` 을 피한다).

**마지막 `beat` 가 끊긴 때다** — 표지 하나(«남았나 · 안 남았나»)보다 판정이 굵어진다.

곁 증거 둘 — `agy -p` 가 돌아온 데 걸린 시간 · `--log-file` 로 남긴 harness 로그의 hook 관련 줄.

### 3.3 판정

| A 의 마지막 줄 | B 의 마지막 줄 | 판정 |
|---|---|---|
| `done 70` | `beat` 10 근처(15 이하) | **듣는다** — 평면 핸들러도 `timeout` 을 따른다 |
| `beat` 30 근처(25 ~ 35) | `beat` 30 근처 | **안 듣는다** — 기본값 30초에 끊긴다 → C 를 돌린다 |
| `done 70` | `done 70` | **판정 불가** — 끊는 쪽이 python 을 못 죽였을 수 있다 · `agy -p` 걸린 시간과 로그로 다시 본다 |
| `start` 가 없다 | `start` 가 없다 | **판정 불가** — 작업공간 선언이 안 걸렸다 · 자리(`.agents/hooks.json`)부터 다시 본다 |
| 그 밖(예: 60 근처) | — | 있는 그대로 보고 · 조정 쪽 결정 |

C 의 판정 — `start` 가 있고 마지막 `beat` 가 10 근처면 «묶음 꼴은 `Stop` 에서도 걸리고 칸이 듣는다» · `start` 가 없으면 «그 꼴이 `Stop` 에서 안 걸린다».
확신도: 낮음 — `Stop` 에 `matcher` 묶음을 쓰는 꼴은 문서에도 실측에도 없다.

## 4. 어느 장치에서 · 누가

| 차례 | 장치 | 무엇 | 누가 |
|:-:|---|---|---|
| 1 | 이 PC | 임시 폴더 준비(«명령 꼴» 절 «이 PC») | AI |
| 2 | 이 PC | A · B 를 한 턴씩(C 는 조건부) | 물음 1 의 답 — (가) AI 가 `agy -p` 로 / (나) 사람이 연다 |
| 3 | 이 PC | 결과 읽기 · 판정 · 임시 폴더 지우기 | AI |
| 4 | Mac mini | «Mac 에서 할 차례» 명령 — 준비 · 돌리기 · 결과 붙여 보내기 · 지우기 | 조정자가 Mac 세션에 나른다 · 돌리기는 물음 1 과 같은 갈래 |
| 5 | — | 두 장치 결과를 합쳐 멈춤 «Q-457 재기 판정» 보고 | AI |

이 PC 를 먼저 한다 — Mac 에서 판정 불가 꼴이 나오면 이 PC 결과가 견줄 자리가 된다.
두 장치가 다르면(예: Windows 만 듣는다) 그 사실 자체가 결과다 — 변환기는 장치마다 배포된다.

**사람 계정이 쓰이는 자리는 2 · 4 의 돌리기뿐이다** — 한 장치에 두 턴(C 까지면 셋) · 짧은 지시(«ok 한 낱말로 답하라») 하나씩.
사람의 Antigravity 설정(`~/.gemini` 등)은 고치지 않는다 — 선언은 임시 폴더의 `.agents/hooks.json` 에만 둔다.

## 5. 명령 꼴

### 5.1 이 PC(Windows · Git Bash)

```bash
PY=$(cygpath -w "$(command -v python)")      # anaconda python — hook 이 부르는 이름과 같다
for V in A:120 B:10; do
  N=${V%%:*}; T=${V##*:}
  D="$LOCALAPPDATA/Temp/q457_probe_$N"; mkdir -p "$D/.agents"
  cp "<scratchpad>/probe.py" "$D/probe.py"     # 내용은 «Mac 에서 할 차례» M-1 의 heredoc 과 같다
  W=$(cygpath -w "$D")
  printf '{ "q457-probe": { "Stop": [ { "type": "command", "command": "%s %s\\\\probe.py %s", "timeout": %s } ] } }\n' \
    "${PY//\\/\\\\}" "${W//\\/\\\\}" "$N" "$T" > "$D/.agents/hooks.json"
done
# 돌리기 — 변종마다
cd "$LOCALAPPDATA/Temp/q457_probe_A" && time agy -p "Reply with the single word ok." --log-file agy.log
sleep 80; cat probe_A.log
```

- 경로는 따옴표로 감싸지 않는다 — 감싸면 조용히 실패한다(같은 참고 문서 «⚠ 함정»).
  임시 폴더 경로에 공백이 없음을 준비 때 확인한다.
- 실제 `probe.py` 와 선언 파일은 준비 때 만들어 그 내용을 진척에 붙인다 — 위는 꼴이다.

### 5.2 Mac 에서 할 차례 — 조정자가 Mac 세션에 나른다

저장소에는 쓰지 않는다 · `~/.gemini` 를 고치지 않는다 · 모두 `$TMPDIR` 아래다.

```sh
# M-1 준비
PY=$(command -v python3); echo "python3=$PY"; agy --version
for V in A:120 B:10; do
  N=${V%%:*}; T=${V##*:}; D="$TMPDIR/q457_probe_$N"; mkdir -p "$D/.agents"
  cat > "$D/probe.py" <<'EOF'
import os, sys, time
d = os.path.dirname(os.path.abspath(__file__)); n = sys.argv[1]
def put(line):
    with open(os.path.join(d, f"probe_{n}.log"), "a") as f: f.write(line + "\n")
try:
    data = sys.stdin.read()
    open(os.path.join(d, f"payload_{n}.json"), "w").write(data)
except Exception as e:
    put(f"stdin-error {e!r}")
t0 = time.time(); put("start")
for _ in range(14):
    time.sleep(5); put(f"beat {time.time() - t0:.0f}")
put("done 70")
EOF
  printf '{ "q457-probe": { "Stop": [ { "type": "command", "command": "%s %s/probe.py %s", "timeout": %s } ] } }\n' \
    "$PY" "$D" "$N" "$T" > "$D/.agents/hooks.json"
  cat "$D/.agents/hooks.json"
done
# M-2 돌리기 — A 다음 B (사람 계정 한 턴씩)
cd "$TMPDIR/q457_probe_A" && time agy -p "Reply with the single word ok." --log-file agy.log; sleep 80
cd "$TMPDIR/q457_probe_B" && time agy -p "Reply with the single word ok." --log-file agy.log; sleep 80
# M-3 결과 — 이 출력 전체를 조정자에게
for N in A B; do D="$TMPDIR/q457_probe_$N"; echo "== $N"; cat "$D/probe_$N.log"; \
  head -c 400 "$D/payload_$N.json"; echo; grep -i -E "hook|timeout|stop" "$D/agy.log" | tail -20; done
# M-4 지우기 — 결과를 보낸 뒤
rm -rf "$TMPDIR/q457_probe_A" "$TMPDIR/q457_probe_B"
```

C 가 필요하면(이 PC 에서 «안 듣는다») 조정자가 C 한 벌을 따로 나른다 — 위 M-1 의 `printf` 를
`{ "q457-probe": { "Stop": [ { "matcher": "", "hooks": [ { "type": "command", "command": "…", "timeout": 10 } ] } ] } }` 로 바꾼 것이다.

`$TMPDIR` 은 macOS 에서 `/var/folders/…/T/` — 공백이 없다.
Mac 의 `agy` 가 `PATH` 에 없으면 M-1 의 `agy --version` 에서 드러난다 — 그때 멈추고 알린다.

## 6. 결과별 다음 걸음

### 6.1 «듣는다»

- 참고 문서 «(8) Hooks» 표 «시간 상한» 행 — «확인하지 못했다» 를 «[실측] 평면 이벤트에도 듣는다(날짜 · `agy` 판 · 장치)» 로.
- 감시 설계 [SDD_RM §18.5.2]<!--r109758860175--> «왜» 의 근거 — 지금 «각 공식 hook 문서» 다. 물음 3 이 (가)면 «평면 `Stop` 에서도 실측» 한 구절을 더한다(사슬 층 멈춤 한 번).
- 대기열 `Q-457` 을 닫는다 · Phase 를 열지 않는다.

### 6.2 «안 듣는다»

고칠 안을 셋 견준다 — 고르는 것은 멈춤 «Q-457 재기 판정» 에서 조정 쪽 결정이다.

| 안 | 무엇 | 대가 |
|---|---|---|
| (가) | 변환기가 `Stop` 핸들러를 `matcher` 묶음 꼴로 옮긴다 | C 가 «걸리고 듣는다» 일 때만 설 수 있다 · 변환기 · 시험 · 설계 한 문장 |
| (나) | 표면 검토 hook 이 Antigravity 에서는 예산을 30초 안으로 고른다 | 감시 설계 `DD-RM-17` 과 hook 코드를 고친다 · 그 harness 에서 검토가 얕아진다 |
| (다) | 끊김을 남긴다 — hook 이 시작 때 «진행 중» 표지를 쓰고 다음 회차가 지우지 못한 표지를 «검토 없이 지나갔다» 로 올린다 | 요구 `SR-45` 를 직접 만족한다 · 새 설계 항목일 수 있다 · 끊김 자체는 막지 못한다 |

사슬 — 감시 설계(`SDD`) 한 층 멈춤 → 코드 · 시험 · Phase 멈춤 → 들이기.
`SyRS` · `OCD` 는 고치지 않는다 — 요구 `SR-45` 가 이미 이 목적을 덮는다.

### 6.3 «판정 불가»

어느 장치에서 왜 불가였는지와 다음 재는 꼴(예: 로그만으로 · 걸린 시간만으로)을 적어 멈춘다 — 조정 쪽 결정.

## 7. 사슬 판정

| 층 | 판정 |
|---|---|
| `OCD` | 고치지 않는다 — 누가 어떤 흐름으로 쓰나는 그대로다 |
| `SyRS` | 고치지 않는다 — 「검토가 돌지 못한 편집은 그 사실이 남는다」(요구 `SR-45`)가 목적을 덮는다 |
| `SDD` | 결과로 갈린다 — «듣는다» 면 물음 3 (가)일 때 근거 한 구절 · «안 듣는다» 면 [DD-RM-44]<!--r836101048345-->에 규범 한 문장(안 (가)) 또는 `DD-RM-17` · 새 항목(안 (나) · (다)) |
| 시험 계획(`Integration_Test`) | 고치지 않는다 — 살아 있는 회차는 한 번 재는 확인이라 되풀이 시험 계획에 들지 않는다 |

**계획 단계는 사슬 문서를 건드리지 않는다.**

## 8. 판

판을 올리지 않는다.
네 갈래로 보면 — 새 검사가 울 일이 없다 · 따르는 저장소가 새로 쓸 수 있는 것이 생기지 않는다 · 규격 밖이 되는 표기가 없다 · 따르는 저장소가 읽는 자리가 그대로다.
«안 듣는다» 로 변환기를 고쳐도 바뀌는 것은 이 저장소의 배포 산출물이다.

## 9. 물음 — 재기 «전» 에 한 번에

| # | 물음 | 권고 | 다른 안 | 누가 |
|:-:|---|---|---|---|
| 1 | 두 장치의 돌리기(`agy` 한 턴씩)를 누가 하나 | (가) 사람이 «돌려도 된다» 고 답하면 AI 가 `agy -p` 로 돌린다 — 로그인된 사람 계정을 쓴다 · 걸린 시간과 로그를 같은 손에서 잰다 · 2026-09-11 에도 AI 가 `agy -p` 로 probe 네 턴을 돌렸다(`Works/antigravity_hook_port`) | (나) 사람이 각 임시 폴더에서 Antigravity(앱 또는 `agy`)를 열고 턴 하나를 끝낸다 — AI 는 준비 · 읽기만 | 사람 — 사람 계정을 쓰는 걸음이다 |
| 2 | C(묶음 꼴)를 언제 돌리나 | (가) A · B 가 «안 듣는다» 일 때만 같은 자리에서 이어 돈다 — «듣는다» 면 쓸모가 없다 | (나) 처음부터 셋 다 — 턴 하나가 늘고 재기는 한 번에 끝난다 | 조정자(위임) |
| 3 | «듣는다» 일 때 감시 설계 근거 구절을 고치나 | (가) 고친다 — 지금 근거가 «공식 문서» 뿐이라 설계가 실측을 모른다 · 사슬 층 멈춤 한 번 | (나) 참고 문서만 고친다 — 규범이 그대로라 설계는 둔다 | 조정자(위임) |
| 4 | 두 장치 결과가 다르면 | (가) 다른 쪽을 «안 듣는다» 로 다룬다 — 변환기는 장치마다 배포되므로 약한 쪽에 맞춘다 | (나) 장치별로 변환기 꼴을 가른다 | 조정자(위임) — 그 일이 생길 때만 |

## 10. 차례와 멈춤

| 차례 | 무엇 | 멈춤 |
|:-:|---|---|
| 1 | 이 계획서 · 진척 · 결과 보고 골격 | 멈춤 «Q-457 계획» — 커밋하고 보고 |
| 2 | 이 PC 재기(«명령 꼴» 절 «이 PC») | — |
| 3 | Mac 재기(«Mac 에서 할 차례» · 조정자가 나름) | — |
| 4 | 판정 · 결과별 걸음 고르기 | 멈춤 «Q-457 재기 판정» |
| 5 | «듣는다» — 참고 문서(+ 설계 근거) / «안 듣는다» — 설계 → 코드 | 사슬 층마다 멈춤 |
| 6 | 들이기 — 공유 파일 · 생성기 · 앞으로 감기 · push(· 배포) | 들이기 전 보고 |

## 변경이력

- **2026-11-17 (2차)** — 닫았다 — 결과는 [walkthrough](walkthrough.md)<!--r709958103184--> · 완료 751차. Claude (Opus 5.5).

- **2026-11-17** — 최초 작성(계획 단계). Claude (Opus 5.5).

## 용어 요약표

| 용어 | 쉬운 설명 |
|---|---|
| 시간 상한(`timeout`) | harness 가 명령 hook 을 끊는 초 |
| 평면 이벤트 | `matcher` 묶음 없이 핸들러를 바로 나열하는 Antigravity 이벤트(`Stop` 등) |
| `matcher` 묶음 | 어떤 도구에 걸릴지를 고르는 칸과 그 아래 핸들러 목록을 한데 묶은 꼴 |
| 살아 있는 회차 | 시험이 아니라 그 CLI 를 실제로 돌려 동작을 보는 확인 |
| probe | 재기만을 위해 잠깐 거는 작은 hook 스크립트 |
| 박동(`beat`) | 잠든 동안 5초마다 남기는 줄 — 마지막 줄이 끊긴 때를 알려 준다 |
| 헤드리스(`agy -p`) | 대화 화면 없이 지시 하나만 주고 답을 받는 실행 |
