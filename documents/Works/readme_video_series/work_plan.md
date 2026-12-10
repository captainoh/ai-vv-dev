---
type: work_plan
updated: 2026-12-10
status: closed
tag: t706663257998
---

# README 영상 시리즈 목록 · 대기열 후속 넷 등록 · 공개 — 계획

> **계획 승인을 받았다**(2026-12-10 · 사람 «aas README 영상 목록 계획 승인 — 물음 1~4 권고대로» · 조정자 전달) — 물음 넷 모두 권고 · 10 절.

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **대기열** | 닫는 항목 없음 — 사람의 직접 요청이다 · 이 일이 대기열에 넷을 «등록» 한다(6 절 · 넷째는 범위 추가) |
| **이 걸음** | 작업 단계 끝 · 묶음 닫기(2026-12-10) — 들이기 준비에서 멈춤 · 다음은 들이기 단계 · 공개 내보내기(조정자의 «… 시작» 을 받은 뒤) |
| **범위 추가** | 2026-12-10 · 사람의 원문(조정자 전달) «aas README 영상 목록 작업 단계 시작 · 후속 넷째 등록» — 대기열 넷째 후보 (라)(6 절) |
| **승인** | 2026-12-10 · 사람의 원문(조정자 전달) «m2v 묶음 다 들이기 단계 시작 · aas README 영상 목록 계획 승인 — 물음 1~4 권고대로 · aas README 영상 목록 착수 들이기 시작» — 물음 1 역슬래시 붙인 세로줄 · 물음 2 절 이름을 글로 · 물음 3 이 저장소 몫만 · 물음 4 Mac 회차까지 돈 뒤 보내기 직전 멈춤 |
| **변경 대상** | 계획 단계 — `documents/Works/readme_video_series/work_plan.md` · `documents/Works/readme_video_series/work_task.md` · `documents/Works/readme_video_series/walkthrough.md` · `documents/Project_Task.md`(«진행 중» 한 줄).<br>작업 단계 — `README.md`(새 절 하나 · 22행 · 42행) · `documents/Project_Task.md`(«예정» 네 행 — 넷째는 범위 추가).<br>들이기 단계 — `documents/Project_Task.md`(«진행 중» 줄 지움) · `documents/Project_Task/completed_871_900/` 의 완료 항목 하나 · 생성물(`documents/Works/README.md` 색인 · Tag 사전 두 벌 · 완료 색인).<br>공개 — `documents/secret/level_2/public_export/pushes.tsv`(보낼 때 도구가 한 줄 더한다 · 커밋한다) · `documents/secret/level_2/public_review/` 보고서(후보가 있으면) |
| **사슬 층** | 없다 — README 는 문서 검사망 밖의 첫 화면이고, 대기열 등록은 «예정» 칸이다(3 절) |
| **사슬 항목** | 고치는 것 없음 · 신설 없음 |
| **필요한 번호** | 대기열 4(`gen_tags.py --next-queue` — 작업 단계 재조회 `Q-578` → `Q-578` ~ `Q-581`) · 완료 차수 1(들이기 때) · 요구 · 시나리오 · 설계 항목 · 시험 항목 · Phase 0 |
| **판 올림 예측** | 안 올린다(8 절) |
| **검사 무게** | 가볍다 — 검사망 밖 파일 하나와 대기열 칸 · 사슬 문서 표면 검토 없음 · 시험 대상 아님(`check_all` 13단계는 건너뛸 것으로 본다) |
| **작업 폴더** | 떼어 낸 작업 폴더 `<data>\0.spec_worktrees\aas-worker-20261210-4` · 가지 `aas-worker-20261210-4` · 바탕 `1438a7a3f`(원래 작업 폴더 `main` = `origin/main`) · 이 저장소에 함께 열린 다른 묶음 없음 |
| **자리 판정** | `doc-place` 1단계 «한 작업의 산물» → 1-b단계 «이 작업으로 종료된다»(README 한 절과 대기열 네 행을 넣고 끝난다 · 다시 열 Feature 가 없다) → `Works/<issue>/` |
| **진척** | [work_task.md](work_task.md)<!--r485053881005--> · 결과는 [walkthrough](walkthrough.md)<!--r280025007313--> |
| **작성** | 2026-12-10 · Claude Opus 5.5(작업자 AI 세션 aas_worker_20261210_4 · 떼어 낸 작업 폴더) |

---

## 1. 배경 — 사람이 바란 것

**사람의 원문**(2026-12-10 · 조정자 AI 세션 창 · 조정자 전달):

- 요청: «aas Q-557가 완료되면, ＠ai_agent_skills/README.md 에 다음 링크와 내용을 추가하고, git 저장소 ai-vv-dev 에 공개하고자 함.»
- 결정: «README 영상 목록 — Q-577 뒤 · 물음 2·3·4 권고대로»
- 결정: «Q-577 보관 뒤 지워 · 후속 셋 등록»

조정 쪽 풀이(사람의 원문이 아님): `Q-557` 은 이미 닫힌 번호라 `Q-577` 로 읽었다 · `Q-577` 은 `1438a7a3f` 로 들어갔다 · «후속 셋» 은 오늘 묶음들의 결과 보고에서 «등록 안 함» 으로 남은 후보 셋이다(6 절).

**링크 원문** — 사람이 준 그대로다. 제목 글자를 바꾸지 않는다.

```text
AI 와 어떻게 협업을 할까 — 문서로 AI 와 일하는 법 | 아빠와 딸의 개발 이야기 : https://youtu.be/KVBvKK4SwQQ
How to work with AI — working with AI through documents | From Father To Daughter : https://youtu.be/JuE8urNnubg
AI의 한계 세 가지와 대응법 — 기억 · 읽기 · 실행 : https://youtu.be/bkQUkmFb4Wc
AI's three limits and how to work around them — memory, reading, doing : https://youtu.be/7_XskLIIqvY
AI와 쓰는 문서 체계 — V&V에서 빌리고 바꾼 것 (설계 문서 · 결정 기록) : https://youtu.be/Lw8NTUdOpZw
A doc system built with AI — what we borrowed from V&V, and what we changed : https://youtu.be/lhvPQeVnc6U
바뀌어도 안 깨지는 문서 — 제목도 경로도 아닌, 숨은 번호 (AI와 쓰는 문서 체계) : https://youtu.be/dj9cuR4h2E8
Docs that don't break when they change — not titles, not paths, but a hidden number : https://youtu.be/DHr5UYQvEcc
AI와 일하는 workflow — 사람은 monitoring과 구조를 정한다 (AI와 쓰는 문서 체계) : https://youtu.be/7wKmMjS_oog
Working with AI: the workflow — people monitor and decide the structure : https://youtu.be/H9xlsPP6fpc
문서 시스템이 동작하는 법 — 문서는 코드를 따라, 기록은 한 곳에 (AI와 쓰는 문서 체계) : https://youtu.be/a_awZ4clEz8
How the document system works — docs follow the code, records in one place : https://youtu.be/pGG2zSJffzE
여러 일을 병렬로 하는 법 — 계획 · 작업은 함께, 들이기는 하나씩 (AI와 쓰는 문서 체계) : https://youtu.be/kLJZ1W5BCjs
How to run many jobs in parallel — plan and work together, land one at a time : https://youtu.be/zxAgeCiOPIs
```

## 2. 범위

| 포함 | 제외 |
|---|---|
| `README.md` — Quick Start 앞 새 절 «영상 시리즈 · Video series»(표 하나 · 일곱 편) | 영상 자체 · 영상 설명란 · 다른 저장소(`md_to_video` 등) |
| `README.md` — 영어 절 22행 «Overview video» · 한국어 머리 42행 «개요 소개 영상(한국어)» 를 새 절을 가리키게 줄인다 | README 의 다른 절 · 끝 주석 |
| `Project_Task.md` «예정» — 후속 후보 셋 등록 | 그 셋의 «이행» — 등록만 한다 |
| 공개 내보내기(`scripts/export_public.py`) — 마지막 걸음 · 직전에 멈춘다 | 공개용 원격의 가시성 바꾸기(사람의 몫) |

## 3. 사슬 판정

**여는 층이 없다** — [doc-work §1.3]<!--r194771593753--> 의 판정 한 줄 «시스템이 하는 일이 달라지나» 에 «아니다».

- README: 저장소 첫 화면의 링크가 늘 뿐이다 — 규격 [체계 §4.12.2]<!--r242670707620--> 가 «Overview · 각 문서 링크» 를 담는 것으로 정한 자리다.
- 대기열 등록: «예정» 칸은 갱신형 작업 문서다 — 사슬 문서가 아니다.
- 상위 링크([doc-work §1.5]<!--r402430726297-->): 세 물음 모두 «아니다» — 요구 · 설계를 고치지 않고, 새로 보장하는 것이 없고, 만족시키는 설계 항목이 없다. 머리글 «사슬 층» 행이 까닭을 적는다.
  확신도: `doc-syrs §0` 을 열어 «상위 요구가 없다» 를 따로 재지는 않았다 — README 내용 추가는 공개 저장소의 소개이지 시스템이 보장하는 동작이 아니라고 본다(추정).

## 4. 차례

| # | 걸음 | 무엇 | 멈춤 · 받을 말 |
|:-:|---|---|---|
| 1 | 계획(지금) | 작업 문서 셋 · 이 계획서 | 멈춤 «aas README 영상 목록 계획 멈춤» — 커밋하지 않음 |
| 2 | 착수 들이기 | 제 가지 첫 커밋 — 작업 문서 셋 · `Project_Task.md` «진행 중» 한 줄 → 원래 작업 폴더로 fast-forward · push | 조정자 «… 착수 들이기 시작» |
| 3 | 작업 — README | 5 절 그대로 · 커밋 하나 | 조정자 «… 작업 단계 시작» |
| 4 | 작업 — 대기열 | 6 절 네 행 · `--next-queue` 재조회 · `--mint 4` 로 닻 · 커밋 하나 | 〃 |
| 5 | 닫기 | 판 판정 기록(안 올림) · walkthrough · 계획서 · 진척 `closed` | 〃 |
| 6 | 들이기 | «진행 중» 줄 지움 · 완료 항목 · 생성기 · `check_all` · 원래 작업 폴더로 fast-forward · push · `sync_all`(README 는 배포 대상이 아니라 바뀌는 것이 없을 것으로 본다 — 차례는 지킨다) | 조정자 «… 들이기 단계 시작» |
| 7 | 공개 | 7 절 — 관문 · 검토 · 1겹 검증 · Mac 회차 · Claude Code 회차까지 하고 **`--push` 직전에 멈춘다** | 사람 «ai-vv-dev 공개 내보내기 승인» |

**커밋은 성격마다 나눈다**(작업 원칙 [WP-3.11]<!--r251911173712-->) — README 하나 · 대기열 하나 · 닫기 하나. 되돌릴 때 README 만 뺄 수 있게 한다.

## 5. README 고칠 안

### 5.1 새 절 — Quick Start 앞

**자리**: «CLI 별 지원 수준» 소절 끝(근거 줄) 다음 · `## Quick Start` 바로 앞.

**꼴**(작업 단계에서 이 글자 그대로 넣는다 · 제목은 1 절 원문):

```markdown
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
```

- **1편 제목의 `|` 는 `\|` 로 적는다** — 표 칸 안에서 맨 `|` 는 칸을 가른다. GitHub 화면에는 `|` 로 보이므로 읽는 글자는 원문 그대로다(물음 1).
- 편 번호는 원문의 차례(한국어 · 영어 짝 일곱)를 따랐다 — 원문에 번호가 없으므로 조정 쪽 풀이다.

### 5.2 22행 · 42행 — 새 절을 가리키게 줄인다

| 행 | 지금 | 바꿀 안 |
|---|---|---|
| 22(영어 절) | `- **Overview video** — [https://youtu.be/JuE8urNnubg](…) (Korean: […KVBvKK4SwQQ…]).` | `- **Video series** — seven episodes in Korean and English; episode 1 is the overview. See «영상 시리즈 · Video series» below.` |
| 42(한국어 머리) | `개요 소개 영상(한국어): [https://youtu.be/KVBvKK4SwQQ](…)` | `영상 시리즈 — 한국어 · 영어 일곱 편, 1편이 개요 소개입니다. 아래 «영상 시리즈 · Video series» 절에 있습니다.` |

- **절 안 닻 링크(`#…`)를 걸지 않는 안이 권고다**(물음 2) — README 는 검사망 밖이라([체계 §4.12.2]<!--r242670707620-->) 닻이 끊겨도 아무 검사도 알리지 않는다. 한글 · 가운뎃점이 섞인 제목의 GitHub 닻 꼴(`#영상-시리즈--video-series` 로 본다)은 이 장치에서 확인할 길이 없다(확신도: 추정).
- 끝 주석 «그림은 개요 소개 영상의 도식입니다» 는 그대로 둔다 — 1편이 개요 소개이므로 여전히 맞다.

### 5.3 끝 주석 규칙과 맞대기

| 규격 [체계 §4.12.2]<!--r242670707620--> | 이 안 |
|---|---|
| 담는 것 — Overview · onboarding 첫 걸음 · Quick Start 3줄 · 각 문서 링크 | 외부 영상 링크와 한 줄 소개 — Overview 를 넓힌 것 |
| 담지 않는 것 — 절차 전문 · 요구 · 설계 근거 · 아키텍처 · 불변식 | 하나도 담지 않는다 |
| 잘 바뀌는 사실은 담지 않는다(끝 주석) | 영상이 늘면 이 표를 손으로 고친다 — 편 수는 표 행이 말하고, 22행 · 42행 · 소개 줄의 «일곱» 이 같은 수를 세 번 적는다(물음 2 의 다른 안이 이것을 줄인다) |

## 6. 대기열 네 행 — 등록 초안

**문턱**([대기열문턱]<!--r404547156753-->): 넷 다 «지금 깨지는 것» 이 있다 — 칸 첫머리는 [차단칸]<!--r296354713109--> 대로.
번호는 작업 단계에서 `gen_tags.py --root . --next-queue` 로 다시 조회한다(2026-12-10 재조회 `Q-578` → (가)~(라) 가 `Q-578` ~ `Q-581`). 닻은 `--mint 4`.

| 차례 | 목적(초안) | 차단 요소 칸(초안) |
|:-:|---|---|
| (가) | **사슬 문서의 옛 줄에 시점 표지를 단다 — 또는 표면 검토 `C2` 가 이번에 쓴 줄만 짚게 한다** — 표면 검토 `C2`(현재를 말하는 문장에 «언제» 가 없다)가 묶음이 손대지 않은 옛 줄을 거듭 짚어, 멈춤 보고마다 «이 묶음에서 고치지 않음» 판정이 붙는다 | **차단 없음** — 지금 깨지는 것: 멈춤 보고의 지적 수가 이번 변경과 무관한 줄로 부풀어 조정자 · 사람이 매번 가려 읽는다(2026-12-10 하루 `Q-560` · `Q-554` · `Q-577` · `md_to_video` 묶음 가 · 다).<br>**방안 후보**(판정은 열 때): (1) 짚힌 옛 줄에 시점을 다는 한 회차 정리 (2) `C2` 후보를 이번 변경 줄로 좁힌다 — 검토기가 바뀌므로 판 판정이 따른다.<br>**범위**: 이 저장소 몫만 — `md_to_video` 의 옛 줄은 그 저장소 대기열이다(물음 3).<br>**출처**: [Q-577 walkthrough](../worker_session_per_bundle_q577/walkthrough.md)<!--r613234174266--> 1.4 절 · `seed_category_table_q560` 진척 조정 기록 · 조정자 전달(`md_to_video` 묶음 가 · 다).<br>**등록 경위**: 사람 «Q-577 보관 뒤 지워 · 후속 셋 등록»(2026-12-10 · 조정자 전달) |
| (나) | **seed 가 심는 작성예시 시나리오 번호 `OC-0001` 을 `검사 D70` 이 짚지 않게 한다** — 사슬 ID 분류 번호를 켠 project 에서 `D70` 이 그 번호를 네 자리 분류 꼴 아님으로 짚는다 | **트리거: 분류 번호(`chain_id_scheme`)를 켠 project 를 seed 로 새로 심을 때 · 또는 `seed_docs` · `D70` 을 다음에 손댈 때** — 지금 깨지는 것: 심은 직후 경고 한 줄(seed 가 «작성예시 번호» 알림을 이미 낸다).<br>**출처**: [Q-554 walkthrough](../ledger_category_number_q554/walkthrough.md)<!--r208790474929--> 5 절(완료 870차).<br>**등록 경위**: 위와 같다 |
| (다) | **Tag 사전이 없는 기준 가지에서 장부 `check` 가 seed 의 작성예시 별명을 오류로 내지 않게 한다** — 기준 가지에 사전을 짓지 않은 채 가지를 내면 «이 가지 몫이 아니다» 오류가 난다 | **트리거: seed 로 심은 project 가 Tag 사전을 짓기 전에 병렬 가지를 열 때 · 또는 `number_ledger.py check` 를 다음에 손댈 때** — 지금 깨지는 것: 그 경우 `check_all` 20단계가 오류를 낸다 · 기준 가지에서 사전을 지으면 풀린다.<br>**출처**: 위와 같다(완료 870차).<br>**등록 경위**: 위와 같다 |
| (라) | **장부 `check` 가 «닫은» 대기열 번호를 «발급» 으로 읽지 않게 한다** — 가지가 번호를 내지 않고 이미 있던 대기열 항목을 닫기만 해도, 닫으며 Tag 사전에 새로 생긴 행을 `check` 가 발급으로 읽어 «이 가지 몫으로 없다 · reserve 를 청한다» 오류를 낸다. `reserve Q` 는 새 번호를 내는 명령이라 그 오류를 풀 길도 없다 | **트리거: `number_ledger.py check` 를 다음에 손댈 때 · 또는 같은 오탐이 다시 날 때** — 지금 깨지는 것: 항목을 닫는 묶음의 들이기에서 `check_all` 20단계가 오류를 내고 조정자가 매번 오탐 판정을 해야 한다(2026-12-10 `md_to_video` 묶음 다 — `Q-228`(장부 «커밋본») · `Q-238`(장부에 없음) 두 오류 · reserve 없이 들였다).<br>**출처**: `md_to_video` 완료 126차 묶음의 walkthrough 1.6 절(`Works/agent1_input_interpretation` — 다른 저장소라 링크하지 않는다) · 조정자 전달.<br>**등록 경위**: 사람 «aas README 영상 목록 작업 단계 시작 · 후속 넷째 등록»(2026-12-10 · 조정자 전달) |

- **«완료 870차» 는 `Q-554` 완료 항목**이다 — 작업 단계에서 그 항목 파일 경로를 링크로 단다.
- **(다) 와 (라) 는 따로 둔다**(조정자 권고와 같은 판정) — 같은 도구(`number_ledger.py check`)지만 원인이 다르다. (다) 는 기준 가지에 사전이 «없어서» 작성예시 별명을 모르는 것이고, (라) 는 사전에 «새로 생긴 행» 을 발급과 가르지 못하는 것이다. 한 항목이면 하나를 고치고 닫을 때 다른 하나가 묻힌다.

## 7. 공개 내보내기 — 차례만(이 묶음의 마지막 걸음)

정본은 [공개 내보내기 안내](../../Guide/public_export.md)<!--r172115493465--> 다. 여기 옮겨 적지 않고 차례만 둔다.

| # | 걸음 | 안내의 절 |
|:-:|---|---|
| 1 | 들이기가 끝나 원래 작업 폴더 `main` = `origin/main` 인지 본다 — 커밋된 `main` 만 나간다 | «한 번 내보내기» |
| 2 | 원래 작업 폴더에서 `python scripts/export_public.py` — 관문까지 · 보내지 않는다 | «한 번 내보내기» |
| 3 | 공개 전 검토 보고서가 있으면 «판독 · 권고» 를 채우고 사람의 «판정» 을 받는다 | «공개 전 검토» |
| 4 | 등급 판정 — 아래 | «등급 판정» |
| 5 | 1겹 검증 `--verify --source <회차>\copy` | «1겹 검증» |
| 6 | Mac 회차(A 등급) · Claude Code 회차(사람이 돈다) | «등급 판정» · «Claude Code 회차» |
| 7 | **멈춤 — 사람 «ai-vv-dev 공개 내보내기 승인»** | — |
| 8 | `--push` → `pushes.tsv` 커밋 · push → 공개 사본 clone fast-forward · tag | «보내기» · «보낸 뒤» |

**등급 판정을 미리 쟀다**(2026-12-10 · 읽기만): 마지막 보낸 기록(`pushes.tsv` 2026-12-01 · 원본 `eca7f0fe2`) 뒤 280 커밋에서 A 등급 경로가 바뀌었다 — `hooks/` 1 파일 · `profiles/` 3 파일. **그래서 A 다 — Mac 회차가 든다**(물음 4).
확신도: 원본 커밋은 공개 원격의 대응표가 아니라 보낸 기록 표에서 읽었다 — 들이기 뒤 공개 단계에서 안내 «등급 판정» 절의 명령으로 다시 잰다.

**tag 이름**: 그때의 규격 판(지금 `.doccheck.json` 의 `v8.338`) — 같은 판에 tag 가 있으면 «판-일련». 공개 단계에서 `tag -l` 로 정한다.

**원래 작업 폴더에서 도는 걸음이다** — 공개 단계는 원래 작업 폴더에서 내보내고 `pushes.tsv` 를 커밋한다. 이 걸음에서만 원래 작업 폴더에 직접 커밋이 생긴다 — 조정자의 지시로 그 자리를 확인받는다.

## 8. 판 판정 예측

**안 올린다** — 규격 본문(`documents/documentation_system/`) · 검사기 · hook 을 고치지 않는다.

## 9. 검증

| # | 항목 | 통과 기준 |
|---|---|---|
| V1 | 제목 글자 | 넣은 README 의 링크 글자(역슬래시 붙은 세로줄을 세로줄로 읽어)가 1 절 원문 열네 줄과 글자 하나 다르지 않다 — 스크립트로 맞댄다 |
| V2 | 링크 | URL 열넷이 원문과 같다 · 짝(한국어 · 영어)이 원문 차례대로다 |
| V3 | 표 꼴 | 표가 일곱 행 · 세 칸으로 읽힌다 — 마크다운 렌더러 하나로 확인(VS Code 미리보기나 `python -m markdown`) |
| V4 | 대기열 | `check_all` 오류 0 · `검사 W8`(차단 칸 첫머리) 조용 · 새 닻 셋이 Tag 사전에 실린다 |
| V5 | 공개 | 안내 «한 번 내보내기» 의 관문 전부 통과 · «1겹 검증» 통과 · Mac · Claude Code 회차 통과 |

## 10. 물음 — 권고와 다른 안

| # | 물음 | 권고 | 다른 안 |
|:-:|---|---|---|
| 1 | 1편 제목의 세로줄(파이프)을 표 안에서 어떻게 두나 | **역슬래시를 앞에 붙여 적는다**(5.1 절의 꼴) — 화면 글자는 원문 그대로 · 표 하나를 지킨다 | 표 대신 편마다 두 줄 목록 — 원문 글자를 고치지 않지만 지시의 «표 하나» 와 다르다 |
| 2 | 22행 · 42행이 새 절을 어떻게 가리키나 | **절 이름을 글로 적는다(닻 링크 없음)** — 검사망 밖에서 끊길 수 있는 닻을 만들지 않는다 | `#영상-시리즈--video-series` 닻 링크 — 누르면 간다. 공개 뒤 GitHub 에서 한 번 눌러 확인해야 한다. 함께 «일곱» 을 두 줄에서 빼 편 수를 표 한 곳에만 둘 수도 있다 |
| 3 | 후속 (가) 의 범위 | **이 저장소 몫만 등록** · `md_to_video` 몫은 조정자가 그 저장소에 맡긴다 | 한 항목에 두 저장소를 함께 적는다 — 다른 저장소의 일을 이 대기열이 들게 된다 |
| 4 | 공개 등급 A — Mac 회차 | **안내대로 Mac 회차를 돈다** — 사람이 Mac 을 쓸 수 있을 때까지 7 절 6 걸음에서 기다린다 | Windows 1겹만으로 보낸다 — 안내 «등급 판정» 절을 어긴다. 사람이 그렇게 정하면 그 원문을 진척에 남긴다 |

## 11. 되돌리기

- README · 대기열 · 닫기가 커밋 단위로 갈려 있다 — 해당 커밋을 `git revert` 한다(공개 전).
- 공개 뒤에는 되돌리지 않고 다음 공개본에서 고친다 — 공개본 `main` 은 fast-forward 로만 움직인다.

## 변경이력

- **2026-12-10 (3차)** — 닫았다(`status: closed` · 결과는 walkthrough · Claude Opus 5.5).

- **2026-12-10 (2차)** — 범위 추가: 대기열 넷째 후보 (라) — 사람 «aas README 영상 목록 작업 단계 시작 · 후속 넷째 등록»(조정자 전달) · 머리글 · 4 절 · 6 절(Claude Opus 5.5).

- **2026-12-10** — 최초 작성(계획 단계 · Claude Opus 5.5).

## 용어 요약표

| 용어 | 쉬운 설명 |
|---|---|
| 착수 들이기 | 계획서를 쓰기 시작했음을 원래 작업 폴더에 먼저 넣는 첫 커밋 |
| 들이기 단계(landing) | 끝난 묶음을 원래 작업 폴더 `main` 에 fast-forward 로 넣는 단계 |
| fast-forward | 앞선 가지의 커밋을 그대로 이어 붙여 합침 커밋 없이 합치는 것 |
| 표면 검토 `C2` | 사슬 문서의 «지금 이렇다» 문장에 날짜가 없으면 짚는 검토 물음 |
| 등급 A · B | 공개 전 검증의 무게 — A 는 Mac 회차까지, B 는 Windows 1겹만 |
| 1겹 검증 | 내보낸 사본을 가짜 홈 · 빈 가상환경에서 그대로 돌려 보는 확인 |
| 닻 | 문서 절에 붙인 숨은 12자리 번호 — 제목 · 경로가 바뀌어도 참조가 이어진다 |
