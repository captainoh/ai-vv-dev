---
type: guide
updated: 2026-08-17
status: reviewed
source:
  - hooks/hooks.json
  - hooks/doc_check_notice.py
  - hooks/session_close_notice.py
  - hooks/session_handoff_notice.py
  - scripts/check_all.py
  - scripts/check_docs.py
  - scripts/check_change_contract.py
  - scripts/check_doc_staleness.py
  - scripts/check_answer.py
---

# 개발자용 안내 — 문서 체계와 규칙 감시 층을 뜯어보는 법

| 항목 | 내용 |
|------|------|
| **누구를 위한 문서인가** | 이 저장소를 처음 보는 사람이 **코드와 skill 을 역으로 읽어 나갈 때** |
| **무엇을 담나** | 두 시스템의 구조 · **호출 순서와 발화 조건** · 파일 사이의 결합 |
| **무엇을 담지 않나** | 규칙 «전문» — 정본은 [문서 체계](../documentation_system/README.md) 가 갖는다 |
| **읽는 순서** | §1 지도 → §4 호출 순서 → §2·§3 부품 → §7 요구 대응 |
| **성격** | 갱신형. 코드가 바뀌면 이 문서도 바뀐다(frontmatter `source:` 가 그것을 감시한다) |

> **두 시스템은 짝이다.**
> **문서 체계**는 *"사람과 AI 가 무엇을 지켜야 하나"* 를 정하고,
> **규칙 감시 층**은 *"실제로 지켰나"* 를 기계가 본다.
> 앞엣것이 없으면 감시할 대상이 없고, 뒤엣것이 없으면 규칙이 조용히 새어 나간다.

---

## 1. 전체 지도 — 어디에 무엇이 있나

```text
ai_agent_skills/
├─ documents/
│   ├─ documentation_system/     [층 A] 규칙 정본 — 사람이 읽는다
│   │   ├─ README.md             진입점(문서맵) · 절→파일 대응
│   │   ├─ 00_notation.md        §0  표기·기호
│   │   ├─ 01_scope.md           §1  적용 범위
│   │   ├─ 02_map.md             §2  문서 지도
│   │   ├─ 03_documents.md       §3          문서별 상세 : 입구 표 — 네 문서가 답하는 질문
│   │   ├─ 03a_chain.md          §3.1~3.6.1  문서별 상세 : 사슬 문서 — MRS 부터 시험까지
│   │   ├─ 03b_non_chain.md      §3.7~3.14   문서별 상세 : 사슬 밖 — 작업 · 상시 · task 3층
│   │   ├─ 04_format.md          §4  서식 · frontmatter · 링크
│   │   ├─ 04a_checks.md         §4.6 서식 검사 — 검사 코드 전수 목록
│   │   ├─ 05_lifecycle.md       §5  수명주기(갱신·누적·박제)
│   │   ├─ 06_traceability.md    §6·§7 추적성
│   │   └─ 10_adoption.md        §10·§11 도입 절차
│   ├─ change_contract.common.yaml   [층 B] 규칙 데이터 — 문서 체계에서 유도된 것
│   └─ change_contract.yaml          [층 B] 규칙 데이터 — 이 저장소 고유
├─ scripts/                      [층 B] 검사기·생성기 — 사람이 부른다
├─ hooks/                        [층 B] harness 가 자동으로 부른다
├─ skills/                       [층 C] 절차 — AI 가 부른다
└─ tests/                        [층 B] 감시 층 자신의 회귀 시험
```

**세 층의 성격이 다르다.**

| 층 | 무엇 | 부르는 주체 | 강제력 |
|---|---|---|---|
| A 규칙 | 문서 체계 | 사람이 읽는다 | 없음 — 글이다 |
| B 기계 | `scripts/` · `hooks/` | harness·사람 | 알림 또는 되먹임 |
| C 절차 | `skills/` | AI | 없음 — 떠올라야 쓴다 |

---

## 2. 층 B (1) — `hooks/` · 자동으로 도는 것

**등록은 [`hooks/hooks.json`](../../hooks/hooks.json) 한 곳이다.** Claude Code plugin 이 읽는다.

| hook               | 이벤트 · matcher                                          | 실행 파일                                 |
| ------------------ | ------------------------------------------------------ | ------------------------------------- |
| `H1`               | `SessionStart` · `startup\|resume\|clear`              | `session_handoff_notice.py`           |
| `H2`·`H7` 짝        | `PostToolUse` · `Write\|Edit\|MultiEdit\|NotebookEdit` | `doc_check_notice.py`                 |
| `H3`·`H7`·**`H8`** | `Stop`                                                 | `session_close_notice.py --mode stop` |
| `H5`               | `Stop`                                                 | `check_answer.py --quiet`             |
| `H4`               | `SessionEnd`                                           | `session_close_notice.py --mode end`  |

### 2.1 발화 조건 — 무엇이 있어야 뜨나

| hook | 발화 조건 | 침묵 조건 |
|---|---|---|
| `H1` | 작업공간에 열린 `session_handoff/*.md` 가 있다<br>**14일이 넘은 것에 「N일 됐다」를 덧붙인다**(2026-08-14) | 없으면 아무 말 없다<br>날짜를 못 읽으면 나이는 **안 적는다** |
| `H2` | 결함이 잡혔다 · **신설** · **마감 흔적**(2026-08-13) | 셋 다 아니면 침묵 |
| `H3` | **이 턴**에 문서 아닌 파일을 **1건 이상** 고쳤다 | 문서만 고친 턴 · 편집 없는 턴 |
| `H7` | **세션 전체**에서 「폴더 첫 문서」 환기를 받은 **개수**가 `doc-place` 호출 **횟수**보다 많다 | 횟수가 개수 이상 |
| `H8` | `Project_Task` 를 고쳤고 그 검사 결과가 **기준선보다 늘었다** | 안 늘었다 · **기준선이 없다** |
| `H4` | 세션에 편집이 있었다 | 아무것도 안 고친 세션 |
| `H5` | 답변이 가독성 상한을 넘었다 | 넘지 않으면 침묵 |

**`H3` 의 문턱은 1이다.** 값의 근거가 코드 주석에 박혀 있다 — 43세션 1,698턴 실측에서
문턱 1이면 **20.6%**, 2면 10.4%, 3이면 6.7% 의 턴에서 뜬다. 소음이 크면 2가 중간값이다.

### 2.2 exit 코드의 뜻이 hook 마다 다르다

| 자리 | `exit 2` 의 뜻 |
|---|---|
| `PostToolUse`(`H2`) | 편집은 그대로 두고 **stderr 를 AI 에게 되먹인다** |
| `Stop`(`H3`·`H7`·`H8`) | 턴을 끝내지 못하게 하고 **이어서 판단하게 한다** — 되돌리지 않는다 |
| `SessionEnd`(`H4`) | 되먹여도 **이어서 할 턴이 없다** — 그래서 알림형이다 |

**세 hook 모두 스스로 죽을 때는 `exit 0` 이다.** 감시 장치가 작업을 막으면 안 된다는 규율이다.

### 2.3 `H2` 가 되먹이는 것은 «일부»다

```python
FEEDBACK_PREFIX = ("E", "F", "L", "W9")  # 오류·frontmatter·배치 + 색 원(2026-08-14)
NEW_DOC_EXTRA   = ("W2", "W9")           # 신설 문서면 W2 를 더 본다
```

- 평소에는 `W*` 를 통째로 삼킨다 — 밀도·폭 경고를 편집마다 내면 곧 무시된다
- **`W9`(색 원)만 전수로 올라왔다**(2026-08-14) — 두 축의 잔량이 0 이 된 뒤에 올렸다.
  고치는 데 3초이고 판단이 필요 없어, 되먹여도 소음이 되지 않는다
- `NEW_DOC_EXTRA` 의 `W9` 는 그래서 **지금은 중복**이다 — 되돌릴 때를 위해 남겼다
- 삼킨 것은 *"모아 보려면 `doc-verify`"* 로 안내한다

---

## 3. 층 B (2) — `scripts/` · 사람이 부르는 것

### 3.1 묶음 — `check_all.py`

`CHECKS` 튜플이 정본이고, **차례에 뜻이 있다.**

| # | 스크립트 | 무엇을 보나 |
|:-:|---|---|
| 1 | `check_change_contract.py` | 파일 «사이»의 약속 — 여기 고쳤으면 저기도 봐라 |
| 2 | `check_doc_staleness.py --all-roots` | 문서가 «근거로 삼은 것»이 바뀌었나 — 🆕 **루트 전수** |
| 3 | `check_docs.py` | 한 문서의 «상태» + 경고가 «늘었나» |
| 4 | `gen_changelog_index.py --check` | 생성물이 원본과 맞나 |
| 5 | `gen_work_task_index.py --check` | Phase 색인이 Phase 파일과 맞나 |
| 6 | `check_docs.py --docs skills` | `documents/` **밖**(2026-08-13 신설) |
| 7 | `check_docs.py --docs session_handoff` | **저장소 밖**(2026-08-14 신설) |
| 8 | `check_docs.py --all-roots` | **흡수된 하위 저장소**(2026-08-15 신설) |
| 9 | `gen_module_task.py --check` | **module 발췌가 최신인가**(2026-08-16 신설) |
| 10 | `gen_tags.py --check` | **Tag 사전이 실물과 맞나**(2026-08-18 신설) |

- **1·2 는 «더 고칠 것이 있나», 3 은 «고친 것이 규격에 맞나»** — 3을 먼저 돌리면 두 번 돌게 된다
- **10 은 번호가 «뒤에» 붙었다** — 4 옆이 논리적이나 끼워 넣으면 5~9 가 밀리고
  바깥이 「`check_all` 4단계」처럼 **번호로** 인용한다(`검사 D4` · 2026-08-18)
- `SKIP_IF_MISSING` 은 **단계 이름**을 열쇠로 쓴다. 6이 `check_docs.py` 를 두 번째로 쓰기 때문이다
- **7 만 root 가 다르다** — `WORKSPACE_STEPS` 가 그것을 정하고 `find_workspace()` 가 위로 올라가며 찾는다.
  못 찾으면 **건너뛴다.** `session_handoff/done/` 은 **검사에서 뺐다** —
  닫으면서 한 단계 내려가 **상대 링크가 반드시 깨지고** 박제라 고칠 수도 없다(실측 `검사 E3` 39건)
- **8 은 「기준선이 없는 단계」다** — `--all-roots` 는 루트마다 기준선이 갈려 `check_docs` 가
  대조를 끈다. 그래서 **3 을 이것으로 «바꾸지» 않았다** — 바꾸면 「경고가 늘었나」를 통째로 잃는다.
  흡수된 하위 저장소가 없으면 `SUBTREE_STEPS` 판정으로 **조용히 건너뛴다**(문서 루트가 하나다)
- **2 도 `--all-roots` 를 쓰지만 8 과 대가가 다르다**(2026-08-15) — 신선도의 기준선은
  `<root>/documents/.doc_provenance.json` 으로 **파일째 갈리므로** 대조를 잃지 않는다.
  그래서 **단계를 늘리지 않고 2 를 바꿨다.** 같은 옵션 이름이 같은 값을 뜻하지 않는다
- `--update` 계열은 **묶지 않았다** — 묶으면 「거짓 신선」이 자동이 된다

### 3.2 검사기 3종

| 스크립트 | 판정 방식 | 기준선 파일 |
|---|---|---|
| `check_docs.py` | 문서를 읽어 규격 위반을 코드로 낸다 | `<docs>/.doc_warnings.json` |
| `check_change_contract.py` | `git diff` 로 바뀐 파일 → YAML 규칙 대조 | 없음(그때의 변경만 본다) |
| `check_doc_staleness.py` | frontmatter `source:` 의 해시 대조 | `documents/.doc_provenance.json` — **루트마다** |

**세 검사기가 보는 축이 다르다** — 한 문서의 상태 · 파일 사이의 약속 · 근거의 변화.
하나를 빼면 그 축이 통째로 안 보인다.

### 3.3 `check_docs.py` 의 두 진입점

```text
run_one(root, target, ...)   ← hook H2 가 부른다.  «문서 단위» 검사만
run(root, docs, ...)         ← check_all 이 부른다. «문서 단위 + 저장소 단위»
```

**이 갈림이 이 저장소에서 가장 자주 오해되는 자리다.**
저장소 단위 검사(`W4`·`W8`·`W11`·`D1`~`D6`·`D8`·`D9`)는 **`H2` 경로에서 돌지 않는다.**
**대신 `H8` 이 Stop 에서 `Project_Task` 몫만 «늘었을 때» 되먹인다**(2026-08-14).
`Project_Task.md` 를 고쳐도 그 양식 검사(`W8`)는 편집 순간에 뜨지 않는다.

### 3.4 검사 코드 — 등급과 판정 단위

**전수 목록은 세 곳이 갖고 `검사 D3` 가 그 셋을 대조한다** —
체계 §4.6[검사목록]<!--r111260224460--> · [`doc-verify`](../../skills/doc-verify/SKILL.md) §3 · [`doc-work`](../../skills/doc-work/SKILL.md) §4.

| 등급 | 코드 | 뜻 |
|---|---|---|
| **E** 오류 | `E1`~`E3` | 렌더가 깨진다 — 표·코드펜스·링크 |
| **F** frontmatter | `F1`~`F5` | 누락 · `status` · 필드 · `type` · **`type` × `status`** |
| **W** 경고 | `W1`~`W14` | 서식 · 폭 · 밀도 · 이름 · `Project_Task` 양식 · **완료 구역** · **최상위 구역** |
| **L** 배치 | `L1`~`L4` | `type` ↔ 폴더 · 상위 링크 · 정정 배너 · **파일명 ↔ `type`** |
| **R** 참조 | `R1`·`R2` | 지칭어 표지 · 없는 절 가리키기 |
| **D** 대조 | `D1`~`D6`·`D8`~`D15` | 빈 폴더 · 작업 문서 3종 · 검사 코드 전수 · `check_all` 단계 · 완료 등재의 경위 · 닫힌 예정 번호 · **Implementation 의 완료 보고**<br>🔴 **`D7`(Unit 발췌)은 `v8.63` 에서 폐기했다** — 생성기가 그 자리를 맡는다 |

> **`D14`(판 번호 ↔ 변경로그)도 저장소 단위다** — `Changelog/` 폴더와 본문을 맞댄다.
>
> **`D13`(사슬 대조)은 저장소 단위다** — 요구·설계·구현·시험 넷을 맞대야 판정된다.
>
> **`D12`(계열별 필수 행)는 문서 단위다** — 머리글 표만 보므로 `--file` 에서도 돈다.
>
> **`D11`(설계 항목 ID)은 저장소 단위다** — `implements` 가 가리킨 ID 가
> **상대 설계 문서의 절 제목**에 있는지 보므로 파일 하나로는 판정되지 않는다.
>
> **`D10`(사슬 선언)만 «문서 단위» 다** — frontmatter 와 머리글 한 행만 보므로
> `--file` 경로에서도 돈다. 위 두 목록(`D1`~`D6`·`D8`·`D9`)에 넣지 않은 이유가 그것이다.

**`D3`·`D4` 가 이 층의 성격을 보여 준다** — 둘 다 «목록이 낡는 것»을 잡는다.
변경 계약은 «미커밋 변경»만 보므로 **이미 커밋된 낡음에는 영영 발화하지 않는다.**
그 자리를 대조형 검사가 메운다.

### 3.5 생성기

**개수를 제목에 적지 않는다** — 「2종」이라 적어 두었다가 셋째가 붙자 낡았다
(2026-08-16 · `작업 원칙 [21]`).

| 스크립트 | 만드는 것 | `--check` |
|---|---|---|
| `gen_changelog_index.py` | 체계 변경이력 색인 | 어긋나면 exit 1 |
| `gen_work_task_index.py` | Feature 진척 Phase 색인 | 어긋나면 exit 1 |
| `gen_module_task.py` | **흡수한 module 의 완료 발췌** | 어긋나면 exit 1 |

**생성물은 손으로 고치지 않는다** — 다음 실행에 덮인다.

---

## 4. 호출 순서 — 다섯 장면

### 4.1 세션이 시작될 때

```text
SessionStart ──▶ session_handoff_notice.py            (H1 · SR-37)
                 │
                 ├─ 작업공간 루트를 찾는다
                 ├─ session_handoff/*.md 의 frontmatter 를 읽는다 (done/ 제외)
                 └─ status 가 열린 것만 목록으로 출력  ── 없으면 침묵
                       ↓
                 AI 가 체계 §1.4 판정을 시작한다 — 완료 여부는 «기계가 정하지 않는다»
```

### 4.2 문서를 고칠 때

```text
Write/Edit ──▶ doc_check_notice.py                    (H2·SR-40 · H7 의 씨앗)
               │
               ├─ tool_name 이 감시 대상인가          아니면 exit 0
               ├─ 대상이 .md 이고 실재하는가          아니면 exit 0
               ├─ git ls-files 로 «신설인가» 판정      (5초 timeout)
               ├─ check_docs.run_one() 호출           ← 문서 단위 검사만
               ├─ 신설이면: 배치·양식 환기 + doc-place 지목
               │     └─ 폴더의 첫 문서면 문구가 강해진다 → 이 문자열을 H7 이 뒤에 읽는다
               └─ E·F·L (신설이면 +W2·W9) 이 있으면 exit 2 로 stderr 되먹임
```

**문자열 결합이 여기 있다.** `H7` 은 이 hook 이 낸 *"이 폴더의 첫 문서다"* 를
대화 기록에서 찾는다. 문구를 바꾸면 `H7` 이 조용히 깨진다.

**판정은 「줄 머리」로 한다**(2026-08-13) — 실물 환기는 그 문구가 줄 첫머리에 오고,
**문서 본문의 인용은 문장 중간**에 온다. 경로도 그 문구가 있는 **덩어리 안에서만** 뽑는다.
**이 문단 자체가 그 오탐의 원인이었다** — 여기 인용한 문구가 `검사 W9` 에 걸려
hook 출력에 실렸고, 같은 항목의 **다른 문서** 알림과 짝지어졌다(경위: `SDD` §3.8).

### 4.3 턴이 끝날 때 (코드를 고쳤다면)

```text
Stop ──▶ session_close_notice.py --mode stop
         │
         ├─ 대화 기록(.jsonl)을 읽는다                (60MB 넘으면 건너뛴다)
         ├─ edited_paths(since_last_user=True)        ← «이 턴» 범위
         ├─ classify() 로 문서/문서 아닌 것 분류
         ├─ H3: 문서 아닌 편집 ≥ 1 → exit 2 로 «관련 문서를 검토하라»
         │      · 어느 문서인지 «지목하지 않는다» (SR-28) — 찾는 절차는 doc-trace 가 갖는다
         │      · 앞 문서화(plan·syrs·sdd)가 없었으면 SR-33 문구를 함께 낸다
         ├─ H7: 세션 전체에서 「폴더 첫 문서」 환기 «개수» ↔ doc-place 호출 «횟수»
         │      남은 것이 있으면 되짚는다          ← 문서만 고친 턴에도 돈다
         └─ H8: Project_Task 를 고쳤나 → 그 저장소 단위 검사를 지금 돌려
                기준선보다 «늘어난» 코드만 되먹인다  ← 마감 순간이 가장 싸다

Stop ──▶ check_answer.py --quiet                      (H5 · SR-39)
         └─ 답변 한 턴의 강조 밀도·줄 폭·표 열 수·지칭어 표지를 «잰다»
            🔴 결과를 AI 에게 알리지 않는다 — 알리면 검사를 피하는 쪽이 싸진다
```

### 4.4 세션을 닫을 때

```text
SessionEnd ──▶ session_close_notice.py --mode end     (H4 · SR-38)
               └─ 세션 «전체» 편집을 보고 handoff 필요 «판정 조건»을 제시
                  · 판정하지 않는다 — 필요 여부는 문맥을 읽어야 안다
                  · 해당 없으면 만들지 않는 것이 정답이다
```

### 4.5 작업을 마감할 때 (사람이 부른다)

```text
doc-work §2 종료 모드
   │
   ├─ 2.1 walkthrough 작성        ← 가장 중요한 단계
   ├─ 2.2 진척서 마감
   ├─ 2.3 Project_Task — §1·§2 → §3 이동 (§2 는 «줄을 지운다»)
   ├─ 2.4 계획서 status → closed
   ├─ 2.7 check_all.py — 단계 수는 여기 적지 않는다 (CHECKS 가 정본)
   │        └─ 결과를 읽는 법은 doc-work §4 · 오탐 판정은 doc-verify
   └─ 2.8 git diff -w 로 공백만의 변경을 걸러낸다
          🔴 편집기 플러그인이 표를 재정렬하면 «구분선»은 -w 로 안 걸린다
```

---

### 4.6 깊이 보기 — `session_close_notice.py` 한 파일

**한 스크립트에 네 판정(`H3`·`H7`·`H8`·`H4`)이 살고, 넷의 «보는 범위» 가 다르다.**

#### 호출 순서

```text
main()
  ├─ --mode 를 읽는다                       stop | end (필수)
  ├─ stdin 의 JSON payload                  없으면 exit 0
  ├─ transcript_path 가 없으면              exit 0
  ├─ edited_paths(기록, since_last_user=?)  ← 범위가 여기서 갈린다
  │     stop → 마지막 «진짜» 사용자 발언 이후만
  │     end  → 세션 전체
  ├─ classify(경로들)                       docs / handoff / other 세 통
  └─ mode_stop(...)  또는  mode_end(...)
```

**`classify()` 의 규칙 셋**

- `scratchpad`·`__pycache__`·기준선 파일 등 **`IGNORE_PARTS` 는 센 적이 없다**
- `/session_handoff/` 는 **따로** 센다 — `H4` 가 「**새로** 썼나」를 판정한다
  - **「썼나」가 아니다**(2026-08-14) — `handoff_is_new()` 가 **파일명 날짜**로 갈랐다.
    종전에는 어제 파일을 고쳐도 「이미 썼다」로 끝나 **닫히지 않는 파일을 못 알렸다**
- **`.md` 면 `documents/` 밖이어도 문서**다 — 그래서 skill 편집은 `H3` 를 안 깨운다

#### `mode_stop()` — `H3` 와 `H7` 이 한 함수에 산다

```text
mode_stop(g, payload, all_paths, transcript)
  ├─ payload.stop_hook_active 면 exit 0        ← 이미 한 번 말했다
  │
  ├─ [H3]  len(g["other"]) >= 1 ?              ← «이 턴» 범위
  │        ├─ 발화: "문서가 아닌 파일 N건 …"
  │        ├─ 지목: doc-trace  (어느 문서인지는 «말하지 않는다» · SR-28)
  │        └─ missing_upfront_doc(all_paths) 면 한 줄 더  ← «세션 전체» 범위
  │
  ├─ [H7]  unfollowed_placement(transcript)     ← «세션 전체» 범위
  │        ├─ 「이 폴더의 첫 문서다」가 «줄 머리» 인 덩어리를 찾고
  │        ├─ 그 덩어리 «안»의 경로를 pending 에
  │        ├─ doc-place 호출은 «횟수» 만 센다   (비우지 않는다 · 2026-08-14)
  │        ├─ 우리 자신의 H7 출력을 만나면 pending 을 비운다(재발화 방지)
  │        └─ 남은 pending 에서 호출 횟수만큼 덜어 낸다
  │
  ├─ [H8]  all_paths 에 documents/Project_Task* 가 있나
  │        ├─ check_docs.check_project_task(...) 를 «지금» 돌린다
  │        ├─ load_baseline(...) 과 코드별로 대조         기준선이 None 이면 침묵
  │        └─ 늘어난 코드만 "D5 26 → 27 (+1)" 꼴로 낸다
  │
  └─ return 2 if 하나라도 말했으면 else 0
```

**같은 함수인데 문턱이 독립이다** — `H7` 은 문서만 고친 턴에도 돌아야 한다.
폴더 신설은 문서 작업이라 `H3` 의 문턱을 **영영 안 넘기 때문**이다.

**세 범위가 한 화면에 있다**

| 판정 | 보는 범위 | 왜 |
|---|---|---|
| `H3` 발화 | **이 턴** | 방금 무엇을 고쳤나 |
| 앞 문서화 한 줄 | **세션 전체** | 계획이 어딘가엔 있었나 |
| `H7` | **세션 전체** | 환기는 앞 턴에 왔을 수 있다 |
| `H8` | **이 턴의 편집 + 저장소 현재 상태** | 트리거는 편집이고, 판정은 «지금 파일» 을 다시 읽는다 |

#### `mode_end()` — `H4`

```text
mode_end(g, today=None)
  ├─ 셋 다 0 이면 침묵                     아무것도 안 고친 세션
  ├─ 편집 요약 한 줄 출력
  ├─ handoff 를 «새로» 썼으면 → 규격 확인만 하고 끝      handoff_is_new() · 파일명 날짜
  ├─ «기존» 것을 갱신했으면  → 갈래 둘 + 승격 상기       (2026-08-14 · 체계 §1.4 v8.47)
  └─ «두 열» 을 나란히 제시
        [쓴다]    미완료 · 막힌 지점 · 미커밋 · 맥락 없이는 못 이어감
        [안 쓴다] 다음 할 일이 Project_Task 에 · 완결 · 상태 깨끗
```

**두 열을 함께 내는 것이 규격이다.** 왼쪽만 옮겨 적었더니
*"미완료가 남았으니 무조건 써야 한다"* 로 읽혔고, 미완료는 거의 늘 남는다.

**`H4` 는 `exit 2` 를 쓰지 않는다** — `SessionEnd` 에서는 **이어서 할 턴이 없다.**

---

### 4.7 깊이 보기 — `doc_check_notice.py` 와 `check_docs.run_one()`

**편집마다 도는 유일한 장치다.** 그래서 «빠르게 · 조용하게 · 틀려도 안전하게» 가 설계 축이다.

#### 호출 순서

```text
main()                                            PostToolUse 마다
  ├─ tool_name 이 WATCHED_TOOLS 인가              Write·Edit·MultiEdit·NotebookEdit
  │     아니면 exit 0
  ├─ tool_input.file_path 를 꺼낸다               없으면 exit 0
  ├─ 확장자가 .md 이고 실재하는가                  아니면 exit 0
  ├─ find_root(target)                           문서 루트를 거슬러 찾는다
  │     감시 트리(documents · skills) 밖이면 None → exit 0
  ├─ is_new 판정 = is_tracked(...) is False
  │                and not already_touched(...)   ← 두 조건의 «곱»이다
  ├─ check_docs.run_one(root, target, th, is_new) ← 문서 단위 검사만
  ├─ closing 판정 = not touched and is_closing(target)   ← 마감 환기(2026-08-13)
  ├─ is_new 면 new_doc_notice(...) 를 먼저 낸다
  ├─ closing 이면 closing_notice(...) 를 낸다
  └─ 셋 중 하나라도 있으면 exit 2 (stderr)        전부 없으면 exit 0
```

#### 마감 환기 — 종료 절차를 그 자리에서 상기시킨다

| 항목 | 값 |
|---|---|
| 트리거 | `walkthrough.md` 작성 · frontmatter `status: closed` |
| **제외** | **완료 등재** — `검사 D5` 가 사후 대조하고, 등재는 마감의 **마지막** 조각이다 |
| 억제 | `already_touched()` **재사용** — 파일당 1회 |
| 말하는 것 | [기계가 못 보는 규칙 **넷**](../Analysis/doc_work_uncheckable_rules.md) — 이름만, 전문은 안 베낀다 |

**판정은 편집 «후» 파일을 읽는다** — `tool_input` 은 `Write`·`Edit`·`MultiEdit` 마다 필드가 달라
파싱하지 않는다. `PostToolUse` 시점에는 파일이 이미 디스크에 있다.

**「상기는 앞에서」가 완료 등재를 뺀 근거다.** 실측: 넣으면 발화 **31회**, 빼고 억제하면 약 **10회**.

#### `is_new` 는 두 조건의 곱이다

| 조건 | 무엇을 보나 | 없으면 |
|---|---|---|
| `is_tracked(...) is False` | `git ls-files --error-unmatch` (5초 timeout) | 판정 불가 → 조용히 넘어간다 |
| `not already_touched(...)` | **이 세션에서 두 번째 편집인가** | 커밋 전 파일을 고칠 때마다 되풀이된다 |

**`already_touched()` 가 없으면 환기가 무한히 반복된다.**
`git` 은 *"추적되지 않는다"* 만 알 뿐 *"방금 만들었다"* 를 모르기 때문이다.
그것은 `session_close_notice.edited_paths()` 를 **빌려 쓴다** — 세는 방식을 공유한다.

#### 되먹이는 것은 «일부» 다

```python
FEEDBACK_PREFIX = ("E", "F", "L", "W9")  # 오류·frontmatter·배치 + 색 원(2026-08-14)
NEW_DOC_EXTRA   = ("W2", "W9")           # 신설 문서면 W2 를 더 본다
```

- 평소에는 `W*` 를 통째로 삼킨다 — 밀도·폭 경고를 편집마다 내면 곧 무시된다
- **신설 문서에는 `W2` 를 더 낸다** — 방금 쓴 줄이라 그 자리에서 3초면 고친다
- 삼킨 것은 *"모아 보려면 `doc-verify`"* 로 안내한다

#### `run_one()` 이 도는 검사 — 열셋

```text
check_fence      코드펜스가 닫혔나            E2
check_tables     표 칸 수 · 고아 행           E1 · W1
check_links      상대 링크가 살아 있나         E3
check_ambiguous  모호 폭 문자                 W2
check_frontmatter                            F1~F4 · W3 · L3
check_type_status  type × status            F5   ← 옛 값 집합이 비어 지금은 전부 판정한다
check_zones      최상위 구역(머리글·이력·용어)  W14  ← 래칫
check_placement  type ↔ 폴더                  L1
check_filename_type 파일명 ↔ type           L4   ← walkthrough 는 Works/ 안만
check_upstream   상위 링크 표기               L2
check_readability 볼드 밀도 · 폭 · 표 열 수    W5·W6·W7
check_references 지칭어 표지                  R1
check_section_refs 가리키는 절이 있나          R2
check_circle_emphasis 색 원이 줄 머리에        W9
name_finding     파일명이 영문인가             W10
```

**여기 없는 것이 이 층을 이해하는 핵심이다.**
`W4`·`W8`·`W11`·`D1`~`D6`·`D8`·`D9` 는 **저장소 단위**라 이 경로에서 **돌지 않는다.**
`Project_Task.md` 를 고쳐도 그 양식 검사(`W8`)는 **편집 순간에 뜨지 않는다.**

**`L4` 만 폴더 조건을 갖는다** — 계획서·진척 계열 이름은 어디서든 보지만
`walkthrough.md` 는 **`Works/` 안에서만** 본다. `Implementation/` 아래는 `L1` 이
그 폴더의 값만 허용해 **두 검사가 서로 반대를 요구하기 때문**이다(§9).

**`W10` 만 예외처럼 보인다** — 저장소를 훑지만 판정은 파일 하나로 끝나므로 여기 있다.
**«저장소를 훑는 것»과 «저장소 단위인 것»은 다르다** — 가르는 기준은 «대조가 필요한가» 다.

#### 신설 환기와 `H7` 의 결합

```text
new_doc_notice(rel, target)
  ├─ 공통 3줄            "새 문서다 · 배치와 양식을 확인하라" + doc-place 지목
  ├─ is_new_dir(target) ?
  │     참  → "🔴 이 폴더의 첫 문서다 …"      ← 이 문자열을 H7 이 뒤에 읽는다
  │     거짓 → "(제자리면 그대로 두면 된다)"
  └─ 아래에 run_one 결과를 이어 붙인다
```

**`doc-verify` 지목은 뺐다**(2026-08-08) — 45세션 실측에서 **40발화 / 0호출**이었다.
양식은 이 hook 자신이 이미 검사해 되먹이므로 **중복이었고**, 소음이 옆의 `doc-place` 까지 묻었다.

#### 이 장치가 못 보는 것

| 사각지대 | 왜 |
|---|---|
| **Bash 로 고친 파일** | 도구가 «명령 문자열» 만 준다 — 해석하면 판정이 되어 요구 SR-28 을 넘는다 |
| 저장소 단위 결함 | 일부러 뺐다 — 편집마다 남의 문서 결함이 뜨면 곧 무시된다 |
| `.md` 가 아닌 파일 | 코드·설정은 `H3` 가 «턴 끝»에서 본다 |

---

### 4.8 깊이 보기 — `check_change_contract.py`

**이 스크립트에는 프로젝트 지식이 없다.** 규칙은 전부 **YAML 두 층**에 있다.

```text
공통  <ai_agent_skills>/documents/change_contract.common.yaml   문서 체계에서 유도된 것
고유  <프로젝트>/documents/change_contract.yaml                 그 프로젝트 코드에서 유도된 것
```

#### 호출 순서

```text
main()
  ├─ 규칙 파일을 모은다            --contract 를 주면 «그것만» (공통 자동 로드 안 함)
  ├─ load_rules(...)              같은 id 는 뒤엣것이 이긴다(고유가 공통을 덮는다)
  ├─ changed_files(root, base)    --base 없으면 «미커밋» 변경만
  ├─ evaluate(...)                조건에 걸린 규칙만 남긴다
  └─ report(...)                  남은 것이 있으면 exit 1
```

#### `evaluate()` — 조건 세 겹

| 겹 | 무엇 | 왜 |
|---|---|---|
| `when.files` | glob 으로 바뀐 파일과 맞춘다 | 1차 선별 |
| `when.exclude` | **항상 오탐인 경로를 뺀다** | 규칙 파일 자신이 대표 사례다 |
| `when.content`·`symbols` | **바뀐 부분(diff)** 에 그 낱말이 있나 | 무관한 수정에 매번 뜨지 않게 |
| `when.content_re` | 같되 **정규식**이다(2026-08-14) | 낱말로는 행 «형태» 를 못 가른다 |

**`exclude` 가 없으면 규칙이 자기를 신고한다.** 규칙에 적은 낱말(`미구현`·`TODO`)이
`content` 조건에 그대로 걸려, **규칙을 고칠 때마다 발화한다**(2026-07-31 실측).

**이 문단을 쓰면서 그것을 다시 겪었다**(2026-08-13) — 위 두 낱말을 **인용**했더니
`doc-claims-bug` 규칙이 이 안내서를 짚었다. `exclude` 는 **규칙 파일 자신**만 덮으므로
그것을 **설명하는 문서**는 여전히 걸린다. 판정은 사람이 한다 — 여기서는 오탐이다.

#### 완료 판정은 «네 갈래» 다

```text
then 의 각 항목에 대해
  ├─ 이번 변경에 그 파일이 있다             → done        (git 이 확인해 줬다)
  ├─ 경로가 특정되지 않는다((…)·*)          → manual      (사람이 판단)
  ├─ 파일이 없거나 추적 중인데 안 바뀜        → todo
  └─ gitignore 대상이다                     → done_guess  (트리거보다 최근인가 · mtime)
```

**`done_guess` 가 있는 이유**는 `git` 이 못 보는 경로가 실재하기 때문이다
(예: layout B 의 `wiki/`). 그때는 **수정 시각**으로 근사한다.

#### 이 장치의 원리적 한계

- **파일 단위다** — `then` 의 그 파일을 **건드리기만 해도** `done` 이 된다.
  *"그 한 줄이 지금 사실인가"* 는 읽어야 안다(요구 SR-28) → 그 자리는 `W11`·`D5` 가 메운다
- **미커밋만 본다** — 커밋 뒤에는 **되돌아가 잡을 수 없다.** 이미 커밋된 낡음은 **대조형**의 몫이다
- **자기 참조 규칙은 만들 수 없다** — `then` 이 `when` 에 걸리면 스스로 `done` 이 되어 죽는다

---

### 4.9 깊이 보기 — `check_doc_staleness.py`

**관계는 AI 가 문서에 선언하고, 판정은 기계가 한다**(요구 SR-34).
선언은 frontmatter 의 `source:` 이며, 기계는 **해시만** 비교한다.

#### 호출 순서

```text
run(root, scan_dirs, baseline_path, update, as_json)
  ├─ collect_source_docs(...)      scan 대상의 .md 에서 source: 를 모은다
  ├─ --update 면
  │     └─ 지금 해시를 통째로 기록하고 exit 0     write_bytes 로 쓴다
  └─ 아니면 기준선과 대조해 넷으로 가른다
        OK        해시가 같다
        STALE     해시가 다르다 — 근거가 그 뒤에 바뀌었다
        MISSING   근거 파일이 사라졌다
        UNTRACKED 새로 선언됐는데 기준선에 없다
  └─ STALE 이나 MISSING 이 있으면 exit 1   (UNTRACKED 는 exit 0)
```

#### 두 가지 세부

- **`source:` 는 디렉토리도 받는다** — 그때는 그 폴더 전체의 해시를 낸다(`_sha256_of_dir`)
- **`write_bytes` 로 기록한다** — `write_text` 는 Windows 에서 `LF` 를 `CRLF` 로 바꾸고,
  그렇게 쓴 기준선은 checkout 뒤 해시가 어긋나 **「거짓 STALE」** 을 만든다(실사고 있음)

#### `--who-uses` — 역인덱스

```bash
python scripts/check_doc_staleness.py --root . --who-uses <경로> [경로…]
```

*"이 파일을 근거로 «선언한» 문서가 어디인가"* 를 거꾸로 찾는다.
**`doc-trace` 의 1단**이 이것이고, `hook H3` 가 *"관련 문서를 검토하라"* 고 할 때 첫 도구다.

#### 이 층에만 있는 위험 — 「거짓 신선」

`--update` 는 **읽고 판정한 뒤에만** 돌린다. 읽지 않고 갱신하면
문서는 낡은 채로 «최신» 표시만 받는다 — **가장 싼 우회이고 흔적도 남지 않는다.**

**판정 «전에» 근거의 diff 를 본다.** 해시는 *"바뀌었다"* 만 말한다 —
문서만 읽으면 고칠 것을 기억에 의존하게 되고, 그러면 **일부만 고친다**(「부분 신선」 · `SDD` §4.2).

**STALE 을 만나면 판정이 셋으로 갈린다.**

| 판정 | 무엇 | 대응 |
|---|---|---|
| 결선이 틀렸다 | 그 근거를 실제로 안 쓴다 | `source:` 에서 뺀다 |
| 결선은 맞고 이번 변경이 안 닿았다 | 다른 절이 바뀌었다 | 읽고 `--update` |
| 정말로 낡았다 | 본문이 근거와 어긋난다 | **문서를 고친다** |

---

### 4.10 깊이 보기 — `check_answer.py` (`H5`)

**재는 대상이 문서가 아니라 «답변 한 턴» 이다**(요구 SR-39).
그래서 이 검사기만 규율이 하나 더 있다 — **결과를 AI 에게 알리지 않는다.**

#### 호출 순서

```text
main()                                     Stop hook 이 stdin 으로 부른다
  ├─ --transcript 또는 stdin JSON 의 transcript_path
  ├─ payload.stop_hook_active 면 exit 0     되풀이 방지
  ├─ last_turn_text(기록)                   마지막 «assistant» 답변 본문
  ├─ measure(text)                          아래 넷을 센다
  ├─ judge(m, th)                           feedback / notice 두 통으로 가른다
  ├─ write_log(...) + rotate_log(...)       JSONL 누적 · 줄 수 상한을 넘으면 앞을 버린다
  └─ --strict 면 exit 2, 아니면 exit 0
```

#### 무엇을 재나 — 넷

| 코드 | 무엇 | 임계 |
|---|---|---|
| `W5` | 볼드 밀도(10줄당) | `Thresholds.bold_per10` |
| `W6` | 터미널 **100칸** 초과 줄 비율 | `overflow_pct` |
| `W7` | 표의 최대 열 수 | `table_cols` |
| `R1` | **표지 없는 지칭어** | 개수(임계 없음) |

**`W5`·`W6` 는 짧은 답변에서 건너뛴다** — `lines >= min_lines` 일 때만 본다.
밀도는 표본이 작으면 요동친다.

#### 두 통으로 가르는 이유

```python
feedback = []   # 되먹인다 — 원본을 찾지 못하게 만드는 것
notice   = []   # 삼킨다  — 불편하지만 뜻은 전달된다
```

- `R1`(지칭어)만 `feedback` 이다 — **무엇을 가리키는지 모르면 되짚을 길이 없다**
- 밀도·폭·열 수는 `notice` — **읽기 불편할 뿐 뜻은 닿는다**

#### 이 검사기만의 규율

**결과가 모델 맥락에 닿지 않는다.** 재는 대상이 AI 자신의 답변이라,
그 자리에서 알리면 **규칙을 지키는 쪽이 아니라 검사를 피하는 쪽이 싸진다.**

- `--strict` 를 켜면 `Stop` 에서 `exit 2` 가 되어 **답변을 되돌린다** — 켤지는 사용자가 정한다
- `--log` 는 **2026-08-15 부터 기본으로 켜져 있다**(사용자 결정) — 안 켜면 발화율을 **못 잰다**
  - 자리는 **작업공간**(git 밖)이다. 저장소 안에 두면 AI 가 읽을 수 있어
    *"모델에 닿지 않는다"* 가 헐거워진다
  - 경로는 **`hooks.json` 이 계산해 넘긴다** — 검사기는 작업공간을 몰라도 된다
  - **그 파일을 자동으로 읽는 장치를 붙이지 않는다** — 붙이는 순간 그 경로로 모델에 닿는다

---

### 4.11 깊이 보기 — 생성기

**셋 다 «읽어서 다시 만드는» 도구다.** 손으로 고치면 다음 실행에 덮인다.

#### `gen_changelog_index.py` — 체계 변경이력 색인

```text
find_targets(root)              Changelog/ 를 가진 폴더를 «자동 발견»
  └─ parse(각 로그 파일)
        ├─ 파일명에서 날짜·판 번호
        ├─ 본문 첫 제목에서 제목
        └─ 머리글 표의 「대상」 행           ← TARGET 정규식
  └─ build(...)  →  | 날짜 | 판 | 제목 | 대상 | 표를 만든다
```

**머리글 표의 「대상」 행을 빠뜨리면 절 태그가 비어 나온다** — 그런데도 **경보는 없다.**
생성기는 «없는 것»을 정상으로 보기 때문이다.

#### `gen_module_task.py` — 흡수한 module 의 완료 발췌

```text
Project_Task/completed_<구간>/entry_*.md 를 읽는다
  └─ frontmatter `modules:` 로 가른다      ← 없으면 top 전용이라 안 옮긴다
  └─ <module>/documents/module_task/… 로 쓴다
        ├─ 링크를 그 저장소 기준으로 다시 쓰고
        ├─ 밖을 가리키면 «평문으로» 낮춘다     ← 깨진 링크보다 낫다
        └─ 배너 한 줄 — "생성물이다"
  └─ 상위에서 사라진 항목은 «지운다»
```

**이것이 검사 `D7` 을 대체한다**(2026-08-16 · 체계 §3.13.2[module진척]<!--r183608548257-->).
「사람이 옮겼나」를 묻던 것이 **「생성물이 최신인가」**로 바뀌었다 —
copy 로는 셋을 못 한다: 링크가 깨지고, 사라진 항목이 남고, **어긋남을 못 잡는다.**

#### `gen_work_task_index.py` — Feature 진척의 Phase 색인

```text
Implementation/**/feature_task/ 를 찾는다
  └─ phase_NN[_slug].md 를 번호순으로
        ├─ 파일명 정규식 FNAME 으로 번호
        ├─ 본문 첫 «## Phase N — …» 에서 제목
        └─ frontmatter 의 status 로 상태 기호
              skeleton ⬜ · draft 🟡 · closed 🟢 · 그 밖 ⬜
  └─ 진입점 feature_task.md 의 | # | Phase | 상태 | 표를 갈아 끼운다
```

#### 공통 규율

| 항목 | 값 |
|---|---|
| `--check` | 갱신이 필요하면 **exit 1** — `check_all` 4·5·10단계가 이렇게 부른다 |
| 대상이 없으면 | **조용히 통과**한다(다른 저장소에는 없을 수 있다) |
| 쓰기 | **`write_bytes`** — 줄끝을 바꾸지 않는다 |
| 진입점 이름 | `feature_task.md` — 옛 `Work_Task.md` 는 `LEGACY_NAMES` 가 지적한다 |

---

## 5. 층 C — skill 과 코드의 연동

| skill | 언제 | 코드와의 접점 |
|---|---|---|
| `doc-work` | 작업 시작·종료 | §2.7 이 `check_all.py` 를 부른다 |
| `doc-verify` | 검사 결과를 읽을 때 | `check_docs.py` 손잡이 전부를 안내 |
| `doc-place` | 문서를 어디 둘지 | `H2`·`H7` 이 이름을 지목한다 |
| `doc-trace` | 코드를 고친 뒤 | `check_doc_staleness.py --who-uses` |
| `change-contract` | 규칙을 설치·추가할 때 | `check_change_contract.py` + YAML 2층 |

**규칙 전문은 skill 이 갖지 않는다**(요구 SR-36) — 체계의 절 번호로 가리킨다.
실측(2026-08-13): `doc-work` 43회 · `doc-verify` 22회 · `doc-place` 13회 지칭.

**지칭이 있다고 읽히는 것은 아니다.** 같은 저장소의 다른 실측에서
*"검사 출력이 절 번호를 줘도 그 세션에서 절을 찾아 읽은 적이 0회"* 였다.
그래서 skill 에는 지칭과 함께 **방향을 주는 한 문장**이 들어간다.

### 5.1 실패하는 층이 셋이다

| 층 | 무엇이 실패하나 | 막는 것 |
|---|---|---|
| 호출 | skill 을 **안 부른다** | `hook H7` |
| 읽기 | 지칭을 **안 따라간다** | skill 안의 「방향 한 문장」 |
| **정합** | **skill 이 정본보다 낡았다** | `검사 D3` · 변경 계약 |

**셋을 섞으면 엉뚱한 장치를 만든다.** 「이행률이 낮다」를 보고 호출을 다그쳐도,
원인이 정합 층이면 **밟은 사람도 틀린 답을 받는다.**

**실사고(2026-08-09)**: 「조사만이면 폴더를 만들지 않는다」가 체계에 **08-05** 에 들어왔는데
`doc-place` 에는 **08-09 18:46** 에 반영됐다. 그 사이 **18:23** 에 한 작업이
그 skill 의 1단계 표를 근거로 폴더를 만들었다 — **불렀어도 같은 답이었다.**
경위: [`Analysis/skill_staleness_feasibility`](../Analysis/skill_staleness_feasibility.md) §10.

---

## 6. 데이터 파일 — 상태는 어디에 있나

| 파일 | 무엇 | 누가 쓰나 |
|---|---|---|
| `documents/.doc_provenance.json` | 근거 파일의 해시 기준선 | `check_doc_staleness --update` |
| `<docs>/.doc_warnings.json` | 경고 개수 기준선(래칫) | `check_docs --update-baseline` |
| `<root>/.doccheck.json` | 저장소별 임계값(선택) | 사람이 쓴다 |
| `change_contract*.yaml` | 규칙 2층(공통 · 고유) | 사람이 쓴다 |

**기준선을 읽지 않고 갱신하면 「거짓 신선」이다** — 가장 싼 우회이고 흔적도 남지 않는다.

---

## 7. 요구 대응 — 어느 부품이 무엇을 이행하나

| 요구 | 무엇을 요구하나 | 이행물 |
|---|---|---|
| `SR-30` | 문서 사이 연쇄 갱신 누락을 알린다 | `check_change_contract.py` + YAML |
| `SR-31` | 코드가 바뀌면 관련 문서 검토를 알린다 | `H3` |
| `SR-32` | 문서 규격 이탈을 검출한다 | `check_docs.py` |
| `SR-34` | 근거가 바뀌면 그 문서를 짚는다 | `check_doc_staleness.py` |
| `SR-36` | 되풀이 절차를 skill 로 제공한다 | `skills/` |
| `SR-37`·`SR-38` | 세션 시작·종료 절차 | `H1` · `H4` |
| `SR-39` | 답변 가독성을 «잰다» | `check_answer.py`(`H5`) |
| `SR-40`·`SR-41` | 신설 환기 · 그 «이행» 되짚기 | `H2` · `H7` |
| `SR-32`(다른 시점) | 규격 이탈을 **마감 순간에** 되먹인다 | `H8` — 검사기는 그대로, **시점만 다르다** |

전문과 검증 방법은 [`SyRS`](../SyRS/SyRS.md) 가 갖는다. 설계 근거는
[`SDD`](../SDD/rule_monitoring_design.md) 다.

---

## 8. 역으로 읽어 나가는 순서 — 권고

1. [`hooks/hooks.json`](../../hooks/hooks.json) — **무엇이 언제 도는지**가 여기 다 있다
2. [`scripts/check_all.py`](../../scripts/check_all.py) — 117줄. 묶음의 전모와 순서의 근거
3. `check_docs.py` 의 `run_one()` ↔ `run()` — **두 진입점의 차이**가 이 층의 핵심이다
4. `session_close_notice.py` 머리 주석 — `H3`·`H4`·`H7`·`H8` 의 판정 범위와 문턱 근거
5. `change_contract.common.yaml` — 규칙이 코드가 아니라 데이터임을 확인
6. `tests/` — **감시하는 기계가 감시받는** 자리. 시험 이름이 곧 사고 목록이다

**코드 주석이 이 저장소에서 가장 밀도 높은 문서다.** 값의 근거·기각한 대안·실사고 날짜가
주석에 박혀 있고, 그것이 문서보다 먼저 바뀐다.

---

## 9. 알려진 사각지대 — 미리 알고 읽어야 할 것

| 사각지대 | 무엇이 안 잡히나 |
|---|---|
| **Bash 로 고친 파일** | `H2`·`H3` 이 못 본다 — 도구가 «명령 문자열»만 준다 |
| **저장소 단위 검사** | `H2` 경로에서 안 돈다 — `check_all` 을 사람이 돌려야 한다.<br>**`Project_Task` 몫만 `H8` 이 Stop 에서 메운다**(2026-08-14) — `W4`·`D1`~`D4` 는 그대로 사각이다 |
| **형태 근사의 한계** | `W8` 은 §1 의 «날짜 목록»을 보는데 «표 칸 안의 날짜»는 같은 형태다 |
| **`D4` 의 손잡이** | 같은 스크립트를 손잡이만 바꿔 다시 쓰면 이름이 이미 있어 침묵한다 |
| **읽었는가** | 기계가 못 본다(요구 SR-28) — 그 자리는 skill 과 경로가 맡는다 |
| **감시 문구를 문서에 적기** | 그 문서가 감시 대상 안으로 들어온다 — 인용이 실물로 오인될 수 있다 |
| 🔴 **두 검사가 서로 반대를 요구** | 「못 본다」가 아니라 **「보는데 답이 충돌한다」**다.<br>`Implementation/` 아래 `walkthrough.md` — `L1` 은 그 폴더의 값(`feature_plan`·`feature_task`·`phase` 등)만 받고 `L4` 는 `walkthrough` 를 요구한다.<br>**어느 값을 넣어도 하나가 걸린다**(실측 `triangle_game` 9건). 그래서 `L4` 를 `Works/` 로 좁혔고, **그 자리 자체는 `D8` 이 금지한다**(체계 §3.7.3[구성]<!--r478213905566-->) |

**사각지대를 아는 것이 이 층을 읽는 값의 절반이다.** 경보의 부재는 결함의 부재가 아니다.

---

## 10. 용어 요약표 (`[17]`)

> **이 문서가 쓰는 기호**: 🔴 **가장 자주 틀리는 곳** · 🟢 되고 있음 · ⚠ 주의

| 용어 | 쉬운 설명 |
|------|-----------|
| hook | harness 가 정해진 시점에 자동으로 부르는 외부 프로그램 |
| 되먹임(feedback) | 검사 결과를 **AI 의 맥락에 되돌려 넣는 것**. `exit 2` 로 한다 |
| 알림형 / 대조형 | *"보라"* 고만 말하는 장치 / 두 목록을 맞춰 보는 장치 |
| 문턱(threshold) | 그 값을 넘어야 발화하는 기준. `H3` 은 「문서 아닌 편집 1건」 |
| 기준선(baseline) | 「지금 이랬다」를 적어 두고 다음에 늘었는지 재는 기록 |
| 래칫(ratchet) | 더 나빠지는 것만 막고 지금 상태는 그대로 두는 방식 |
| 거짓 신선 | 읽지 않고 기준선만 갱신해 «최신»으로 보이게 한 상태 |
| 판정 단위 | 파일 하나로 판정되는가, 다른 파일과 대조해야 하는가 |
| 문자열 결합 | 한 파일이 낸 **문구**를 다른 파일이 찾아 판정하는 구조. 문구가 바뀌면 깨진다 |
| 사각지대 | 도구가 원리적으로 못 보는 자리. 경보의 부재가 결함의 부재가 아니다 |
