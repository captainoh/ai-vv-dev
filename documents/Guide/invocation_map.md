---
type: guide
updated: 2026-12-16
status: reviewed
tag: t888072314972
source:
  - documents/OCD/000_OCD_ai_agent_skills.md
  - documents/Traceability.md
  - hooks/hooks.json
  - scripts/check_all.py
  - scripts/edition_step.py
  - scripts/seed_docs.py
  - skills/doc-work/SKILL.md
---

# 진입점 지도 — 무엇이 어디서 시작되나

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **목적** | 사람이 일을 시작할 때 **무엇이 불리는지**를 한 장에 놓는다 |
| **두 관점** | (1) 사람이 작업 종류를 말한다 (2) 운용 시나리오가 돈다 |
| **구성** | **`§1`~`§4` 요약** — 표로 본다 · **`§5`~`§11` 상세** — 왜 그런지 |
| **정본이 아닌 것** | 절차·명령 전문은 각 skill 과 [`Guide`](install.md)<!--r701349874799--> 가 갖는다 |

> **이 문서가 쓰는 기호**([체계 §1.2](../documentation_system/010_notation.md)<!--r786734686802-->):
> **가장 자주 틀리는 곳**은 🔴 · **없다**는 ⬜

---

# Part 1 — 요약

## 1. 네 경로 — 사람이 무엇을 하나 [invocation_map §1]<!--t579303303886-->

```text
사람이 작업 종류를 말한다
   |
   +- (1) AI 가 skill 을 고른다  ->  skill 이 도구를 부른다      <- 가장 흔하다
   +- (2) AI 가 «도구를 바로» 부른다 (해당 skill 이 없다)
   +- (3) 사람이 «직접» 친다 (AI 를 안 거친다)
   +- (4) 사람이 아무 말 안 해도 돈다 (hook — 진입점이 사람이 아니다)
```

**슬래시 명령은 이 저장소에 없다** — `commands/` 에 실물이 **0개**이고 `README.md` 뿐이다.
skill 은 **이름으로 부르거나** **AI 가 말에서 라우팅**한다.

### 경로-1 : 작업 종류 → skill → 도구
#### 2.1 작업의 앞뒤

| 사람이 말하는 것             | skill        | 부르는 도구                                       |
| --------------------- | ------------ | -------------------------------------------- |
| *「새 작업 시작할게」*·*「끝냈어」* | `doc-work`   | `gen_tags`·`gen_work_task_index`·`check_all` |
| *「검사 결과가 이상해」*        | `doc-verify` | `check_all`(도구 묶음)                           |

#### 2.2 문서를 쓴다 — 층이 정한다

| 사람이 말하는 것        | skill       | 도구                                 |
| ---------------- | ----------- | ---------------------------------- |
| *「이 문서 어디 두지」*   | `doc-place` | ⬜ 없다 — 판정만 한다                      |
| *「운용 시나리오를 쓴다」*  | `doc-ocd`   | `검사 D26`                           |
| *「요구를 적는다」*      | `doc-syrs`  | `검사 W3`·`D10`·`D13`·**`D48`**·**`D50`** |
| *「설계를 적는다」*      | `doc-sdd`   | `검사 D10`~`D13`·`W14`               |
| *「Feature 를 연다」* | `doc-impl`  | `gen_work_task_index`·`검사 D2`·`D8` |
| *「문서가 너무 커졌다」* | `doc-split` | `split_verify.py`(나눈 뒤 2차 확인) · `check_doc_staleness --who-uses` |
| *「여러 저장소에 나눠 맡긴다」* · *「한 저장소에서 묶음 여럿을 함께 연다」* | `doc-coordinate` | ⬜ 없다 — 판정은 조정자 AI 세션과 사람이 한다 · 읽기는 `git -C` |
| *「AI 세션 무리를 바꾼다」* | `doc-coordinate` — [doc-coordinate §8]<!--r336331615723--> | ⬜ 없다 — 점검표 [handover.md](../../skills/doc-coordinate/references/handover.md) · 세션 목록은 행동 직전에 다시 조회 |

#### 2.3 코드를 고쳤다

| 사람이 말하는 것         | skill             | 도구                         |
| ----------------- | ----------------- | -------------------------- |
| *「어느 문서를 봐야 하나」*  | `doc-trace`       | `grep` · 역인덱스 · 변경 계약      |
| *「함께 고칠 곳을 알려 줘」* | `change-contract` | `check_change_contract.py` |

#### 2.4 project 를 들인다 — 조건이 가른다

| 조건         | skill         | 도구                                            |
| ---------- | ------------- | --------------------------------------------- |
| **어느 갈래인지 모른다** | **`doc-adopt`** | `check_docs.py --print-config` · `install.ps1` |
| 문서가 **없다** | `doc-seed`    | `seed_docs.py` · `edition_step.py`            |
| 문서가 **있다** | `doc-migrate` | `normalize_frontmatter.py` · `relink_docs.py` |
| **이미 따른다** — 새 장치에서 연다 | [doc-adopt §3.2]<!--r532876151960--> | `check_all.py --quiet`(요약 끝 줄) |
| 심은 뒤 **한국어가 아닌 언어로** 쓴다 | **`doc-language`** | `check_docs.py`(옮기기 전후를 견준다) |

**`doc-adopt` 는 장치·작업공간 축을 «먼저» 묻는다** — 배포기가 돌았나 · 규격 저장소가 이 작업공간에 있나.
그 둘이 안 서면 아래 두 skill 의 명령은 **부를 길조차 없다**.

+ skill doc-seed 의 절차를 따라가다 보면 생긴다. (`edition_step.py --done` 이 `.doccheck.json`을 생성함. )
 + `seed_docs.py` 는 문서가 없는 project 에 «생성기가 돌 최소한» 을 심습니다. 
	 + 심는 것은 **문서 골격과 폴더, 그리고 규칙 파일 빈 껍데기(`change_contract.yaml`) 하나**입니다 — **그 밖의 설정 파일은 안 만듭니다**. 
	 + 유형(제품형·module형·도구형)은 **사람이 고르고**, 도구는 그 범위대로 심기만 합니다.

#### 2.5 저장소를 합친다

| 사람이 말하는 것                             | skill            | 도구                            |
| ------------------------------------- | ---------------- | ----------------------------- |
| *「subtree 로 흡수해」*·*「push-back 이 안 돼」* | `subtree-absorb` | `sync_subtree.ps1`·`gen_tags` |

#### 2.6 규격을 따라간다 [invocation_map §2.6]<!--t675270862593-->

| 사람이 말하는 것 | skill | 부르는 도구 |
|---|---|---|
| *「규격버전 올려」*·*「밀렸다는데 뭘 하지」* | `doc-edition` | `edition_step.py --next`·`--done` · `check_all` |

### 경로-2:  skill 이 없어 **도구로 직행**하는 것

| 사람이 말하는 것         | 부르는 도구                         | skill                  |
| ----------------- | ------------------------------ | ---------------------- |
| _「지금 뭘로 재고 있어」_   | `check_docs.py --print-config` | ⬜ 없다                   |
| _「이 저장소 분포 보여 줘」_ | `check_docs.py --metrics`      | ⬜ 없다                   |
| _「닻 번호 뽑아」_       | `gen_tags.py --mint`           | (`doc-work` §1.7<!--r155400701074--> 이 안내) |
| _「배포해」_           | `install/sync_all.ps1`         | 일상은 ⬜ — **때**는 [doc-work §1.7]<!--r155400701074--> 이 안내(생성기 뒤 · `check_all` 앞) · 채택 맥락은 [doc-adopt §1]<!--r272759132355--> |
| _「규격 저장소를 이어 줘」_ | `install.ps1 -LinkSpecRepoInto` | [doc-adopt §2]<!--r316137370207--> — «왜» 는 [작업공간clone](adopt_in_new_workspace.md)<!--r279462950301--> |
| _「새 장치에 세워 줘」_ | `bootstrap_profile.ps1 -WorkspaceRoot` | [doc-adopt §1]<!--r272759132355--> — 경계는 [환경 이동성](environment_portability.md)<!--r563313518715--> |

**아래 두 줄은 2026-09-17 에 메워졌습니다** — `doc-adopt` 가 장치·작업공간 축을 받습니다.
**배포 줄은 아직 «반» 만 찼습니다** — `OC-0008` 의 **일상 동기화**에는 여전히 skill 이 없고 `Guide/` 가 절차를 갖습니다.

**규격버전 자리는 2026-09-08 에 메워졌습니다** — 위 [invocation_map §2.6]<!--r675270862593--> 의 `doc-edition` 이 그 자리입니다.

### 경로-3 : 사람이 **직접** 하는 것

| 무엇                     | 왜 AI 가 안 하나                                                   |
| ---------------------- | ------------------------------------------------------------- |
| 사슬 문서 변경의 **승인** · 되돌릴 수 없는 Git 명령 | 작업 원칙 [WP-3.11] — commit · push · pull 은 AI 가 하되, 검토 대상 사슬 문서(`MRS` · `OCD` · `SyRS` · `SDD` · 시험 계획)는 **사람이 검토한 뒤**이고 force push 같은 명령은 **그때마다 묻는다**(2026-10-23) |
| 유형 판정(제품형·module형·도구형) | _「이 project 가 무엇인가」_ 는 **코드에 답이 없다**                          |
| 표면 검토기 **명령의 값**      | 검토기와 그 경로가 장치마다 다르다 — 자리와 차례는 [doc-seed §5]<!--r574593728217--> 가 갖고 **값은 그 장치의 사람이** 정한다(2026-09-14).<br>**묻는 자리가 생겼다** — [doc-adopt §4]<!--r307686968480--> 가 값 넷을 한 자리에서 묻는다(2026-09-17) |
| 검토기 지적의 **채택 여부**      | _「충분히 고쳤나」_ 는 읽어야 안다([SR-28])                                 |
####   documentation_system 설정 파일들
확인은 `scripts/check_docs.py --print-config`

| 파일                               | 기본값이 있나            | 담당          |
| -------------------------------- | ------------------ | ----------- |
| `documents/change_contract.yaml` | 있다 — `rules: []`   | `seed_docs.py` · 옮기기는 `doc-migrate` 순서 |
| `.markdownlint.jsonc`            | 있다 — `MD060` 만 끈다  | Tool에 의해 생성 |
| `.doccheck.json`                 | 열쇠 하나만             | Tool에 의해 생성 |
| `.gitattributes`                 | 없다 — 범위가 저장소마다 다르다 | `doc-seed`·`doc-migrate` 순서 — 맨 먼저 · 단독 커밋 |
| `.surface_check.json`            | 없다 — 장치 절대경로다      | `doc-seed` 순서 — 값은 [doc-adopt §4]<!--r307686968480--> 가 묻는다 · git 제외 |
####   .doccheck.json 으로 바꾸는 것

| 열쇠             | 기본값                         | 안 두면                  |
| -------------- | --------------------------- | --------------------- |
| `src_dirs`     | `scripts`·`hooks`·`install` | `검사 R4` 가 오탐을 무더기로 낸다 |
| `test_dirs`    | `tests`·`test`              | 다른 이름의 시험 폴더 주석이 `검사 R3` 밖에 남는다 |
| `anchor_home`  | `documents`                 | 닻을 엉뚱한 자리에서 찾는다       |
| `anchor_extra` | `profiles`                  | 자기 축 없는 폴더가 안 잡힌다     |
| `display_language` | `doc_language` → `ko` | 알림 · `--help` 가 본문 언어로 나온다(그것도 없으면 한국어) |

### 경로-4 : 사람이 **지정하지 않아도** 도는 것

진입점이 사람이 아니라 **harness 사건 (hook)**입니다.

| 사건                  | 도는 것                        | 무엇을 알리나             |
| ------------------- | --------------------------- | ------------------- |
| `SessionStart`      | `session_handoff_notice.py` | 이어갈 작업이 있나 · **끊긴 링크가 있나**          |
| `PostToolUse`       | `doc_check_notice.py`       | 방금 고친 문서가 규격에 맞나    |
| `Stop`              | `surface_check_notice.py`   | 고친 **문장**을 검토기에 묻는다 · 멈춘 저장소는 묻지 않고 멈춤 줄과 주기 회차 차례만 |
| `Stop`              | `check_answer.py`           | **이 답변**이 형식 규약에 맞나 |
| `Stop`·`SessionEnd` | `session_close_notice.py`   | 남긴 것이 있나            |

 **사람이 이 층을 못 끕니다** — 그래서 _「나중에 하겠다」_ 가 성립하지 않습니다.

## 2. 시나리오 → 진입점

[`OCD`](../OCD/000_OCD_ai_agent_skills.md)<!--r268616193816--> 의 운용 시나리오를 묶음으로 본다.

| 묶음 | 시나리오 | 진입점 |
|---|---|---|
| 조회 | `OC-0001`~`0004` | `gen_traceability` · `hook H1`·`H4` · `검사 D13`·`L2` |
| 이름·참조 | `OC-0005`~`0007`·`0009`·`0031`·`0034` | `gen_tags`(사전·전환·심기·동기화·조회·문맥) |
| 배포 | `OC-0008` | `install.ps1` · `sync_all.ps1` · 채택 맥락은 `doc-adopt` |
| 문장 검토 | `OC-0010`·`0011` | `check_answer.py` · `check_surface` 계열 |
| 채택 | `OC-0012`~`0014` | **`doc-adopt`**(가른다) → `doc-seed` · `doc-migrate` |
| 다중·품은 | `OC-0015`~`0020` | `subtree-absorb` + `sync_subtree.ps1` |
| 절 이사 | `OC-0021`~`0023` | `gen_tags --sync-refs` |
| 규격버전 | `OC-0024`~`0026`·`0028`·`0032` | `doc-edition` + `edition_step.py` · `검사 D46` · 판 판정은 변경 계약이 묻는다 |
| 경로 무결성 | `OC-0027` | `검사 D41`~`D43` |
| 작업공간 위상 | `OC-0029` | `hook H1`(끊긴 링크) · `install.ps1 -LinkSpecRepoInto` |
| 생성물의 갱신일 · 머리 | `OC-0035` | 생성기 전부 — 공통 함수 `gen_common` 하나로 쓴다(갱신일 · 머리 이어받기) |
| skill 의 Tag 층 | `OC-0030` | `검사 D47` · `검사 D22`(라벨) · 배포기 닻→참조 변환 |
| 규격이 든 예시 | `OC-0033` | `검사 D49` |
| 다른 언어로 채택 | `OC-0038` | `doc-language` → `check_docs.py`(옮기기 전후) |
| 커진 문서를 나눈다 | `OC-0040` | `검사 D69`(커지면 알린다) → `doc-split` → `split_verify.py`(문장 · 검사의 답 · 근거 이음) · 신선도 검사기가 짝 폴더를 근거에 덧붙인다 |
| 다중 세션 조정 | `OC-0041` | `doc-coordinate`(조정자 AI 세션) · `doc-work` 의 [doc-work §1.8]<!--r408603174538-->(작업자 AI 세션) · 규격 저장소 작업자 AI 세션의 떼어 낸 작업 폴더는 `install/prepare_spec_worktree.ps1` → `spec_worktree.py` · 작업 단계를 함께 열 때의 번호 · 병렬 후보는 `number_ledger.py`(조정자 AI 세션 · 들이기 단계(landing) 작업자의 `land` · `check_all` 20단계) |
| 설계의 규범 · 미정 · 박제 지도 | `OC-0042`·`0043` | **`doc-sdd`** — [doc-sdd §11]<!--r150458838445-->(박제 지도 만들기) · [doc-sdd §12]<!--r921271937714-->(규범 확인 회차) → `gen_code_map_index`(지도 색인) · `gen_common.undecided_section` · `gen_undecided`(«미정» 목록) · `check_all` 17 · 18 |
| 저장소별 꾸러미 켜기 | `OC-0044` | `install/enable_repo_plugin.ps1` → `repo_plugin.py` · `check_all` 19 단계(켜짐 알림) · hook 의 표지 문턱 |
| 표준 입력 python 막기 | `OC-0045` | `hook H12`(`stdin_python_guard.py`) — 부르지 않는다 · 셸 명령마다 그 앞에 돈다 |
| 두 줄 채택(Claude · clone 없이) | `OC-0048` | Claude 의 `/plugin marketplace add` → `/plugin install` → **`doc-adopt`** 의 G0(깐 사본을 규격 저장소로 — [DD-SK-20]<!--r233496784526-->) → `doc-seed` · `doc-migrate` · 절차는 [install](install.md)<!--r701349874799--> 3.1 |
| 새 세션이 저장소를 처음 연다 | `OC-0046` | 저장소 루트 `CLAUDE.md`(Claude 는 저절로 읽는다 · 다른 CLI 는 전역 지침의 한 줄이 보낸다) · `검사 D65`(있나 · 그 안의 길) — 부르지 않는다 · 함정은 handoff 를 닫을 때 승격 표로 옮긴다 · handoff 가 없으면 `main` 보다 앞선 로컬 가지를 본다 |
| 분류 번호를 켠 project 에서 번호를 매긴다 | `OC-0049` | `doc-adopt` 의 물을 값 6(켤지) → `doc-seed`(열쇠 · 빈 분류표) · 매길 때 `doc-syrs` · `doc-ocd` · `검사 D70`(경고 · 편집 직후 `hook H2` 가 되먹인다) · 병렬로 연 가지 몫이면 조정자가 `number_ledger.py reserve SR --category <AB>`(그 분류 안 다음 번호 · `OC` · `IT` 도 같다) |

### 묶음 1 · 조회 — 사람이 묻는다

|OC|무엇을 묻나|진입점|
|---|---|---|
|`OC-0001`|요구에서 산출물까지|`gen_traceability` · 층별 skill 넷 · `검사 D71`(설계 줄의 요구 되풀이) · `검사 D73`(skill 설명의 길이)|
|`OC-0002`|지금 어디까지 왔나|`hook H1`(시작) · `hook H4`(종료)|
|`OC-0003`|그때 왜 그렇게 했나|`check_doc_staleness`|
|`OC-0004`|내 요구가 어디까지 갔나|`gen_traceability` · `검사 D13` · `검사 L2`|

### 묶음 2 · 이름과 참조 — `gen_tags` 하나가 다 받는다

|OC|무엇|진입점|
|---|---|---|
|`OC-0005`|다중 `Tag.md`|`gen_tags`(사전)|
|`OC-0006`|참조를 새로 붙인다|`gen_tags --convert-links` · `--suggest-refs` · `--apply-refs` · `--check`(남은 열쇠) · `검사 D54` · `D72`|
|`OC-0007`|닻을 심고 별명을 정한다|`gen_tags --plant-anchors`(`--file` · `--check`) · `--sync-refs` · `--check`(남은 닻) · `검사 D53`|
|`OC-0009`|별명 없는 표기를 만난다|`gen_tags --resolve` · `검사 D15`|
|`OC-0031`|별명에 절 이름이 아닌 말(꼬리)을 붙인다|`Tag.md` 의 `Tail_Nickname` 칸 → `gen_tags --sync-refs`|
|`OC-0034`|인용을 따라가 원문을 확인한다|`gen_tags --context`(AI · 셸) · 편집기 plugin «Tag Peek»(사람 · 읽는 화면 — `install/deploy_obsidian_plugin.ps1` 이 놓는다)|

### 묶음 3 · 배포

|OC|진입점|
|---|---|
|`OC-0008`|`install.ps1` · `sync_all.ps1` · `bootstrap_profile.ps1` — 채택 맥락의 차례는 [doc-adopt §1]<!--r272759132355-->|

### 묶음 4 · 문장을 그 자리에서 검토한다

|OC|진입점|
|---|---|
|`OC-0010` AI 답변|`check_answer.py`(`hook H5`)|
|`OC-0011` 문서 문장|`surface_check_notice.py` → `check_surface` · `surface_candidates` · `gen_surface_prompt`|

### 묶음 5 · 채택 — **skill 이 주역인 유일한 구간**

|OC|진입점 skill|도구|
|---|---|---|
|`OC-0012` 새 장치|**`doc-adopt`**(2026-09-17)|`install.ps1`(배포기) · **`bootstrap_profile.ps1`(적용기)** · `check_all`|
|`OC-0013` seed| **`doc-seed`**|`seed_docs.py` · `edition_step.py`|
|`OC-0014` 옮기기|**`doc-migrate`**|`normalize_frontmatter` · `relink_docs`|
|셋을 **가른다**|**`doc-adopt`**|`check_docs.py --print-config`|
|`OC-0038` 다른 언어|**`doc-language`**(2026-10-26)|`check_docs.py` — 옮기기 전후의 지적을 견준다 · 검사는 병기를 떼고, 구조 낱말은 문서 언어 낱말과 한국어 낱말을 함께 받는다(2026-11-23 · 구조 낱말표) · `seed_docs.py` 가 구조 낱말을 문서 언어 표의 낱말로 심는다(2026-11-23 · 3-2)|

> **무엇이 따라오고 무엇이 «안 오나» 는 [환경 이동성](environment_portability.md)<!--r563313518715--> 이 갖는다** — 경계는 그 문서 [environment_portability §4]<!--r684467553309--> 가 갖는다.
> **이 저장소는 「재현」만 한다** — 지금 장치의 상태를 떠서 보내지 «않는다».

### 묶음 6 · 다중·품은 project

|OC|진입점 skill|도구|
|---|---|---|
|`OC-0015` 나란한 저장소|—|`check_docs --all-roots` · `검사 D35`|
|`OC-0016` 품은 module| **`subtree-absorb`**|`gen_module_task` · `check_all` 9단계 · `sync_subtree.ps1`|
| 〃         | `doc-edition`                             | `OC-0025`·`0028`        |
|`OC-0017` 닻 충돌|`subtree-absorb`|`gen_tags` · `sync_subtree.ps1`|
|`OC-0018` 규격 저장소 절|—|`gen_tags --external` · `검사 D37`|
|`OC-0019` push-back|`subtree-absorb`|`gen_tags` · `sync_subtree.ps1`|
|`OC-0020` 자기 참조|—|`sync_subtree.ps1`|

### 묶음 7 · 절이 이사한다 — 셋 다 같은 도구

|OC|어디서|진입점|
|---|---|---|
|`OC-0021`|자기 루트|`gen_tags --sync-refs`|
|`OC-0022`|형제 루트|〃|
|`OC-0023`|규격 저장소|〃 + `--external`|

### 묶음 8 · 규격버전 이행

|OC|진입점|
|---|---|
|`OC-0032` 판을 올릴지 정한다|**변경 계약** → 체계 §13.2 — 판정은 사람·AI|
|`OC-0024` 판이 오른다|`gen_changelog_index` · `gen_migration_table`|
|`OC-0025` 단독 저장소를 올린다|**`doc-edition`** + `edition_step.py`|
|`OC-0026` 양방향|`edition_step` · `sync_subtree.ps1`|
|`OC-0028` 밀린 것을 알린다|`검사 D46` → **`doc-edition`**|

### 묶음 9 · 경로 무결성

|OC|진입점|상태|
|---|---|---|
|`OC-0027` script 가 이름을 따라간다|`검사 D41`~`D43`|**돈다**(2026-09-07)|

> **`D44`·`D45` 를 경로 판정으로는 «만들지 않았다»**(2026-09-07) — `D44` 의 대상 셋이 다 사라졌고, `D45` 는
> `check_change_contract.contract_health()` 가 이미 하고 있었다.
> `D44` 번호는 2026-09-09 부터 머리글 표 선언 검사가 쓴다 · 그때의 경위는 [감시 층 지도](../Analysis/code_map/020_rule_monitoring/checks_2026-11-08.md)<!--r676488795941--> 가 갖는다.

### 묶음 10 · 작업공간 위상

|OC|진입점|상태|
|---|---|---|
|`OC-0029` 규격 저장소를 링크로 잇는다|`install.ps1 -LinkSpecRepoInto`|**만드는 수단**|
|`OC-0029` 그 링크가 죽었을 때|`hook H1`|**끊긴 링크를 알린다**|

> **묶음 9 와 축이 다르다** — 저쪽은 «이름» 이 낡고, 여기는 «작업공간의 위상» 이 무너진다.
> 어긋날 때의 모양만 같다 — 둘 다 조용히 넘어간다.

### 묶음 11 · 생성물이 «언제 것인지» 안다

|OC|진입점|상태|
|---|---|---|
|`OC-0035` 다시 쓰며 갱신일을 함께 쓴다|`gen_changelog_index` · `gen_traceability` · `gen_work_task_index` · `gen_works_index` · `gen_module_task` · `gen_completed_index` · `gen_tags`(사전) · `gen_migration_table`|**돈다**(2026-09-19 · 이행표는 2026-09-28)|
|`OC-0035` 다시 써도 머리(닻 · 상태)가 남는다|틀로 다시 짓는 생성기 — `gen_migration_table` · project 의 `update_metrics.py` · 용어 수확기 → `gen_common.inherited_frontmatter`|**돈다**(2026-09-28 · 규격 저장소) — project 쪽은 판 `v8.240` 이행으로|

> **사람이 따로 부르는 진입점이 없다** — 생성기를 돌리면 그 실행 안에서 함께 일어난다.
> 모두 **공통 함수 `gen_common` 하나**로 쓴다.
> `gen_migration_table` 은 2026-09-28 에 옮겼다 — 그 전에는 실행일을 쓰되 **내용이 같아도 매 실행 다시 썼다.**

### 묶음 12 · skill 이 Tag 층에 든다

|OC|진입점|무엇을 알리나|
|---|---|---|
|`OC-0030` skill 의 «파일» 지목|`검사 D47`|열쇠가 없거나 죽었다 — 배포되면 저장소를 떠나 도구가 못 고친다|
|`OC-0030` skill 의 «절» 지목|`검사 D22`(라벨)|절 참조에 열쇠가 없다|
|`OC-0030` 사본을 뜨는 배포|`install.ps1` 의 닻 → 참조 변환|사본에 닻이 두 벌 생기지 않게 한다 — 사본을 뜨는 지형에서만 돈다|

### 묶음 13 · 규격이 든 예시가 그 규격을 따른다

|OC|진입점|무엇을 알리나|
|---|---|---|
|`OC-0033` 작성예시|`검사 D49`|규격 문서의 예시를 떼어 **이미 있는 판정기**에 먹인다 — 못 통과하면 예시가 낡은 것이다|

> **변경 계약도 신선도도 이것을 못 잡는다** — 둘 다 *«함께 고쳤나»* 만 묻는다.
> 예시가 낡으면 앞으로 쓸 문서가 그것을 베낀다(작업 원칙 [WP-31]<!--r820985017936-->).

## 3. 역방향 — 무엇이 어디서 불리나

### 4.1 skill — 두 부류

| 부류        | skill                                     | 진입점                     |
| --------- | ----------------------------------------- | ----------------------- |
| **시나리오형** | **`doc-adopt`**                           | `OC-0012`~`0014` — 셋을 가른다 |
| 〃         | `doc-seed`                                | `OC-0013`               |
| 〃         | `doc-migrate`                             | `OC-0014`               |
| 〃         | `subtree-absorb`                          | `OC-0016`·`0017`·`0019` |
| 〃         | `doc-split`                               | `OC-0040`               |
| 〃         | `doc-coordinate`                          | `OC-0041`               |
| **상시형**   | `doc-work` · `doc-verify`                 | 모든 작업의 **앞뒤**           |
| 〃         | `doc-place` · `doc-trace`                 | 문서를 둘 때 · 코드를 고친 뒤      |
| 〃         | `doc-ocd`·`doc-syrs`·`doc-sdd`·`doc-impl` | **층마다**                 |
| 〃         | `change-contract`                         | 장치를 들일 때                |
| **미매핑**   | `wiki-compile`·`wiki-consult`             | ⬜ `OCD`·`SyRS` **0건**   |
| 〃         | `pandoc-slide-optimizer`·`pilot-hello`    | ⬜ 〃                     |

**`doc-edition` 은 시나리오형 자리에 있으나 «새 기능» 을 안 가져왔다** — 새 기능은 `검사 D46` 쪽이고 skill 은 절차만 안내한다. 그래서 요구도 [SR-36]<!--r819939602229--> 이 그대로 받는다.

**상시형이 `OCD` 에 안 나오는 이유가 문서에 적혀 있습니다** — `SyRS` 가 _「skill 이름을 딴 요구를 쓰지 않는다 … 안내형 skill 은 새 기능이 없다」_ 로 정하고, [SR-36] <!--r819939602229-->하나가 그것들을 통째로 받습니다.
### 4.2 도구 — 넓이 순

| 도구 | 걸리는 시나리오 |
|---|---|
| **`gen_tags.py`** | `OC-0005`~`0007`·`0009`·`0017`~`0019`·`0021`~`0023`·`0031`·`0034`·`0035` |
| `check_docs.py` | `OC-0012`·`0015`·`0018` + 사실상 전부 |
| `sync_subtree.ps1` | `OC-0016`·`0017`·`0019`·`0020`·`0026` |
| 생성기 — `gen_traceability` · `gen_module_task` · `gen_completed_index` · `gen_changelog_index` · `gen_migration_table` · `gen_work_task_index` · `gen_works_index` | `OC-0001`·`0004`(`gen_traceability`) · `0016`(`gen_module_task`) · `0024`(`gen_changelog_index` · `gen_migration_table`) · `0035`(갱신일을 쓰는 것 전부) |
| `check_all.py` | `OC-0012`·`0015`·`0016` |
| `edition_step.py` | `OC-0013`·`0025`·`0026` |
| `seed_docs.py` · `check_answer.py` · `check_surface.py` | `OC-0013` · `OC-0010` · `OC-0011` |

**넓이는 목록 길이로 읽는다 — 수를 따로 적지 않는다**(2026-09-26). 수를 적으면 목록과 두 벌이 되어
목록만 고칠 때 조용히 낡는다 — 이 표의 `gen_tags` 가 «10» 인 채로 목록이 늘었던 적이 있다.
### 4.3 hook — **사람이 안 부르는 진입점**

`hooks.json` 이 부르는 실물이 아래 표입니다 — 정본은 `hooks/hooks.json` 입니다.

| script                      | 언제          | 시나리오         |
| --------------------------- | ----------- | ------------ |
| `doc_check_notice.py`       | 파일을 고친 그 자리 | `OC-0002` 계열 |
| `session_handoff_notice.py` | 세션 시작       | `OC-0002`·**`OC-0029`**    |
| `session_close_notice.py`   | 세션 종료       | `OC-0002`    |
| `surface_check_notice.py`   | 문서를 고친 뒤    | `OC-0011`    |
| `check_answer.py`           | 매 턴         | `OC-0010`    |

### 4.4 `check_all.py` — **도구를 부르는 도구**

혼자 아래 도구들을 순서대로 부릅니다 — 시험(`pytest`)은 코드가 바뀐 때만 함께 돕니다.

```
check_change_contract · check_doc_staleness · check_docs
gen_changelog_index · gen_migration_table · gen_completed_index · gen_work_task_index
gen_module_task · gen_tags · gen_works_index · gen_traceability
```

그래서 `check_all` 을 부르는 자리는 [doc-work §2.7]<!--r633340905776-->(**종료 모드**) 하나로 모입니다.

---

# Part 2 — 상세

## 5. 왜 `OCD` 에 skill 이 거의 안 나오나 [invocation_map §5]<!--t841568185341-->

전수 조사가 이렇게 나온다(2026-09-07 스냅샷 · 재현은 [invocation_map §11]<!--r267838760493-->).

| 무엇 | 시나리오 27개 중 |
|---|---|
| 도구 이름을 적은 것 | **11개** |
| skill 이름을 적은 것 | **1개**(`doc-work`) |

**결함이 아니라 층 규율이다.** `doc-ocd` skill 이
*「하위층(설계·구현) 내용을 담지 않는다」* 로 정하고, 도구 이름은 구현 사실이다.

**더 깊은 근거가 [`SyRS`](../SyRS/000_SyRS_ai_agent_skills.md)<!--r689615740742--> 에 적혀 있다.**

> *「**skill 이름을 딴 요구를 쓰지 않는다** — 상위가 하위 내용을 담게 되어
> 규칙 (1)을 깬다. … **안내형 skill 은 새 기능이 없다**」*

그래서 비대칭이 생긴다.

- 시나리오형 셋은 **새 기능을 가져왔기** 때문에 요구와 시나리오를 얻었다
- 상시형 열셋은 [SR-36]<!--r819939602229--> **한 줄**이 통째로 받는다
- 결과: 상시형에 대해서는 *「무엇을 약속했나」* 를 **개별로 물을 수 없다**

## 6. skill 목록 — 「사용 시점」이 곧 라우팅 표

**AI 는 `description` 을 보고 고른다** — 2026-12-11 부터 영어 첫 문장(무엇을)과 `Use when …` 이 앞에 서고 이 한 줄이 뒤를 잇는다. 그래서 이것이 진입점 선언이다.

| skill | 사용 시점(요약) |
|---|---|
| `doc-work` | 새 작업을 시작할 때 · 끝냈을 때 · 계획서를 어디 만들지 모를 때 |
| `doc-verify` | 작업을 끝냈을 때 · 커밋 전에 · 링크가 깨졌나 싶을 때 |
| `doc-place` | 새 문서를 만들 때 · 재분류할 때 · 「이걸 어디 두지」 |
| `doc-trace` | `hook H3` 이 알렸을 때 · 이름을 바꿨을 때 · 파일을 옮겼을 때 |
| `doc-ocd` | 운용 시나리오를 추가·수정할 때 · 시스템 경계를 적을 때 |
| `doc-syrs` | 요구를 새로 적을 때 · 넓히려 할 때 · 철회할 때 |
| `doc-sdd` | 새 설계를 만들 때 · 설계를 고쳤을 때 |
| `doc-impl` | 새 Feature 를 열 때 · Phase 를 닫을 때 |
| **`doc-adopt`** | 새 장치에서 시작할 때 · 새 project 를 clone 한 직후 · 「seed 인가 migrate 인가」 싶을 때 |
| `doc-seed` | 새 project 를 clone 한 직후 · 빈 저장소에 체계를 들일 때 |
| `doc-migrate` | 다른 project 에 체계를 들일 때 · 흡수 뒤 재배치할 때 |
| `subtree-absorb` | 흡수할 때 · 되돌려 보낼 때 · 「push-back 이 안 된다」 |
| `change-contract` | 장치를 처음 들일 때 · 규칙을 추가할 때 |
| `doc-edition` | 마감에 판 올림을 판정할 때 · `검사 D46` 이 「밀렸다」고 알렸을 때 · 이행 도중 멈췄을 때 |

**`doc-adopt` 는 그 셋의 «앞» 에 선다**(2026-09-17) — 갈래를 가른 뒤 넘긴다.
**어느 갈래인지 이미 알면 건너뛴다** — 그 skill 을 바로 부르면 된다.

**`doc-seed` 와 `doc-migrate` 는 서로를 가리킨다** —
각자의 한 줄 끝에 *「대상이 아니다 — 그쪽은 …가 맡는다」* 가 붙어 있다.
**한 줄 안에서 라우팅을 마무리하려는 장치**다.

**나머지 넷은 이 표에 없다** — `wiki-compile`·`wiki-consult` 는 위키가 2026-07-27 에
동결됐고, `pandoc-slide-optimizer`·`pilot-hello` 는 문서 체계와 축이 다르다.

## 7. hook — 사람이 못 끄는 층

진입점이 사람이 아니라 **harness 사건**이다. 정본은 `hooks/hooks.json` 이다.

| 사건 | 도는 것 | 무엇을 알리나 |
|---|---|---|
| `SessionStart` | `session_handoff_notice.py` | 이어갈 작업이 있나 · **끊긴 링크가 있나** |
| `PostToolUse` | `doc_check_notice.py` | 방금 고친 문서가 규격에 맞나 |
| `Stop` | `surface_check_notice.py` | 고친 **문장**을 검토기에 묻는다 — 그 저장소 `.doccheck.json` 에 `surface_review_pause` 가 있으면 묻지 않고 매 턴 멈춤 줄만 낸다(2026-12-12 · [ADR-0048](../Decisions/0048_surface_review_pause_experiment.md)<!--r861764277764-->) · 멈춘 기간 안에서는 그 열쇠의 주기 칸이 비면 «값을 정할 차례», 차례가 왔는데 `Surface cycle:` 회차 커밋이 없으면 «주기 회차 차례» 를 함께 낸다(2026-12-14 · [ADR-0050](../Decisions/0050_surface_cycle_values_in_key.md)<!--r321261802603-->) |
| `Stop` | `check_answer.py` | **이 답변**이 형식 규약에 맞나 |
| `Stop`·`SessionEnd` | `session_close_notice.py` | 남긴 것이 있나 |

**이 층의 값어치는 «잊어도 돈다»는 것**이다. 사람이 *「나중에 하겠다」* 라고 해도
사건이 나면 그 자리에서 뜬다.

**대신 세션 단위라 저장소를 공유하면 남의 변경을 짚는다** —
작업 원칙 [WP-32]<!--r681156734430--> 가 그것을 다룬다.

## 8. `check_all.py` — 도구를 부르는 도구

혼자 아래를 **정해진 차례로** 부른다.

```text
1) check_change_contract   2) check_doc_staleness   3) check_docs
4) gen_changelog_index    15) gen_migration_table   16) gen_completed_index
5) gen_work_task_index
6) check_docs --docs skills                         8) check_docs --all-roots --subroots-only
9) gen_module_task        10) gen_tags             11) gen_works_index
12) gen_traceability      14) check_docs --docs profiles
17) gen_code_map_index    18) gen_undecided    19) repo_plugin status
20) number_ledger check (병렬 가지만)
13) pytest (조건부)
```

**차례에 뜻이 있다** — 1·2 는 *「더 고칠 것이 있나」* 를 묻고,
3 은 *「고친 것이 규격에 맞나」* 를 묻는다. 3 을 먼저 돌리면 두 번 돌게 된다.

그래서 이 도구를 부르는 자리는 **`doc-work` 종료 모드 하나**로 모인다.

## 9. `gen_tags.py` — 가장 넓은 도구

시나리오를 **가장 많이** 받는다(목록은 역방향의 도구 표가 갖는다). 이름·참조·이사·합류·조회가 전부 **한 자료(닻)** 위에서
일어나기 때문이다.

| 갈래 | 인자 | 언제 |
|---|---|---|
| 뽑기 | `--mint <개수>` | 새 닻 번호가 필요할 때 |
| 심기 | `--plant-anchors` | 닻이 없는 문서에 |
| 전환 | `--convert-links` | 열쇠 없는 링크에 |
| 좁힌 전환 | `--convert-links --file <경로>` | 고른 파일만 고치고 사전은 쓰지 않는다 — 그 뒤 인자 없이 `gen_tags` 한 번으로 사전을 맞춘다 · 없거나 대상 밖 경로는 아무것도 쓰지 않고 실패 |
| 접기 | `--fuse-anchors` | 한 줄에 표시가 같은 닻이 여럿일 때 |
| 물음 | `--check` | 어긋남을 재기만 한다 · `--sync-refs --check` 는 참조마다 «파일:줄 — 지금 → 맞출» 을 찍는다 |
| 맞추기 | `--sync-refs`(옛 이름 `--sync-skills`) | 별명·경로를 고친다 · 사전의 사람 칸(꼬리)을 참조에 민다 |
| 참조만 맞추기 | `--sync-refs --refs-only` | 병렬 묶음의 작업 단계 — 사전(공유 파일)은 쓰지 않는다 |
| 좁힌 맞추기 | `--sync-refs --file <경로>` | 고른 파일의 참조만 맞추고 사전은 쓰지 않는다 · 맞출 것이 남은 다른 파일은 «파일:줄» 로 찍고 실패 · 없거나 대상 밖 경로는 아무것도 쓰지 않고 실패 |
| 조회 | `--context r<번호>` | 그 절에 무엇이 적혔나 — 본문과 이웃까지 한 번에(`--lines` · `--neighbors` 로 상한) |
| 조회(자리만) | `--resolve r<번호>` | 이 번호가 어느 파일·절인가 |
| 조회(대기열) | `--next-queue` | 새 대기열 항목의 번호 — 발급 최대를 «닻» 으로 센다 |
| 캐시 | `--external` | 밖 저장소 참조가 안 풀릴 때 |
| 선언 심기 | `--plant-head-table` | 머리글 표 위에 `<!--tag:head_table-->` 를 심는다(멱등 · 대조용) |
| 추론 | `--auto-key` · `--suggest-refs` | 열쇠 없는 절 참조에 열쇠를 붙이거나 후보만 낸다 — 기본에서는 안 한다 |
| 고른 행 적용 | `--apply-refs <TSV>` | `--suggest-refs` 가 낸 후보 중 남긴 행만 바꾼다 — 줄에 «지금 글자» 가 그대로일 때만 · 아니면 건너뛰고 알린다 |
| 날짜 | `--date <날짜>` | 사전 머리의 `updated` 를 그 날짜로 — 날짜를 박은 재현에 쓴다 |
| 사전 | (인자 없음) | 사전(`Tag.md`)을 다시 만든다 — 차례의 마지막 |

**이 표는 `gen_tags.py --help` 전수다**(2026-09-26) — 회수된 `--rename` 만 뺐다(`--sync-refs` 로 흡수).

**차례가 있다** — 심기 → 색인 → 전환 → 접기 → 물음 → 맞추기 → 사전.
전문은 [doc-work §1.7](../../skills/doc-work/SKILL.md)<!--r155400701074--> 이 갖는다.

**이 도구가 멈추면 그 시나리오들이 동시에 멈춘다.**
반대로 **세션이 둘일 때 이 도구를 돌리면 남의 작업까지 훑는다** —
저장소 전체를 대상으로 하기 때문이다.

## 10. 빈자리 — 배포 자리는 «반» 만 찼다

| 빈자리 | 지금 어떻게 메우나 |
|---|---|
| 배포 skill | **채택 맥락은 `doc-adopt` 가 받는다**(2026-09-17) · **일상 동기화는 ⬜** — `sync_all.ps1` 직접. 그 **때**는 [doc-work §1.7]<!--r155400701074--> 이 적는다(2026-09-26) |
| `pandoc-slide-optimizer` | 🔴 반대 — **skill 은 있는데 요구·시나리오가 없다** |

**규격버전 이행 자리는 2026-09-08 에 메워졌다** — `doc-edition` 이 섰다.
**채택 갈래 자리는 2026-09-17 에 메워졌다** — `doc-adopt` 가 섰다.

**남은 배포 자리가 하필 자주 하는 일이다.** 자주 하는 일일수록
*「알고 있으니 skill 이 필요 없다」* 로 미뤄지는데, 이 저장소의 규칙 문서들이
반복해 경고하는 것이 정확히 그 반대다 —
**아는 것과 그 순간에 떠오르는 것은 다르다.**

## 11. 재현 방법 — 수치를 손으로 세지 않는다 [invocation_map §11]<!--t267838760493-->

**이 문서는 개수를 적지 않는다 — 목록이 곧 정보다**(작업 원칙 [WP-21]<!--r476959438020-->).
목록이 실물과 맞는지는 아래로 잰다.

```powershell
Select-String -Path documents\OCD\000_OCD_ai_agent_skills.md -Pattern "### OC-"
Select-String -Path skills\*\SKILL.md -Pattern "사용 시점"
Get-Content hooks\hooks.json
Select-String -Path scripts\check_all.py -Pattern "check_|gen_"
```

**시나리오 전수 대조 — 묶음에 행이 없는 시나리오를 낸다. 비어야 한다**(2026-09-26).

```powershell
$oc  = Select-String -Path documents\OCD\000_OCD_ai_agent_skills.md -Pattern '^### (OC-\d{4})' | ForEach-Object { $_.Matches[0].Groups[1].Value }
$map = Get-Content documents\Guide\invocation_map.md -Raw
$oc | Where-Object { $map -notmatch ('\|`' + $_ + '`') }
```

**언제 돌리나** — 이 문서는 `OCD` 를 근거로 건다. 시나리오가 서면 신선도(STALE)가 이 문서를 부르고,
**그때 확인하는 사람이 이 명령부터 돌린다.** 2026-09-17 에 이 문서를 «확인됨» 으로 찍고도
시나리오 둘을 빠뜨린 채 둔 적이 있다 — 읽는 눈은 빈칸을 못 본다.
**요약 표 행마다 묶음 하나**를 두므로, 묶음이 다 있으면 요약 표도 빠진 행이 없다.

---

## 변경이력

- **2026-12-16** — 묶음 2 표의 `OC-0006` · `OC-0007` 행에 물음(`--check`)의 남은 열쇠 · 닻과 심기의 `--file` · `--check` — 요구 `SR-273` · `SR-274` 가 두 운용을 받는다(대기열 `Q-614` · Claude Opus 5.5).

- **2026-12-14** — `Stop` 의 `surface_check_notice.py` 두 행 — 멈춘 기간 안의 «값을 정할 차례» · «주기 회차 차례» 를 더했다(나-1 · 사람의 원문 «고칠 대상에 Guide/invocation_map.md 를 더한다.» · Claude Opus 5.5 · 작업자 AI 세션).

- **2026-12-12** — `Stop` 의 `surface_check_notice.py` 두 행 — 매 턴 검토를 멈춘 저장소는 검토기에 묻지 않고 멈춤 줄만 낸다(대기열 `Q-600` · Claude Opus 5.5 · 작업자 AI 세션).

- **2026-12-11 (2차)** — 6 절 머리 문장을 설명의 새 꼴(영어 첫 문장 · `Use when …` 뒤에 이 한 줄)에 맞추고, 표의 `doc-work` · `doc-edition` 행을 다시 쓴 «사용 시점» 줄에 맞췄다. 경위: 대기열 `Q-582` · Phase 320(Claude Opus 5.5).

- **2026-12-11** — 시나리오 → 진입점 표의 `OC-0001` 행에 `검사 D73`(skill 의 설명이 정한 길이를 넘었다). 경위: 대기열 `Q-582` · Phase 331(Claude Opus 5.5).

- **2026-12-10 (2차)** — «분류 번호를 켠 project 에서 번호를 매긴다» 행에 장부의 `reserve --category` 를 더했다. 경위: 대기열 `Q-554` · Phase 325(Claude Opus 5.5).

- **2026-12-10** — `doc-coordinate` 행에 «한 저장소에서 묶음 여럿을 함께 연다» 를 더했다. 경위: 대기열 `Q-573` · Phase 317(Claude Opus 5.5).

- **2026-12-05 (2차)** — `gen_tags` 갈래 표에 «좁힌 맞추기»(`--sync-refs --file`) 한 행. 경위: 대기열 `Q-565` · Phase 62(Claude Opus 5.5).

- **2026-12-05** — `gen_tags` 갈래 표에 «좁힌 전환»(`--convert-links --file`) 한 행. 경위: 대기열 `Q-561` · Phase 61(Claude Opus 5.5).

- **2026-12-04 (2차)** — `OC-0006` 행에 `--suggest-refs` · `--apply-refs` · `검사 D72` 를 더하고 `gen_tags` 모드 표에 «고른 행 적용» 한 줄 — 사슬 문서 본문의 추적 ID 를 참조 Tag 로(Phase 313 · Claude Opus 5.5).

- **2026-12-04** — 시나리오 → 진입점 표의 `OC-0001` 행에 `검사 D71`(설계 줄이 가리킨 요구의 문장을 거의 그대로 다시 적었다)(대기열 `Q-556` · Claude Opus 5.5).

- **2026-12-03** — 시나리오 → 진입점 표에 `OC-0049` 행 — 분류 번호를 켠 project 의 진입점(`doc-adopt` 물을 값 6 · `doc-seed` · `검사 D70` · `hook H2` 되먹임)(대기열 `Q-553` · Claude Opus 5.5).

- **2026-12-01** — 시나리오 → 진입점 표에 `OC-0048` 행 — 두 줄 채택의 진입점(Claude 의 plugin 두 줄 → `doc-adopt` G0)(대기열 `Q-538` · Claude Opus 5.5).

- **2026-11-24** — 시나리오 → 진입점 표의 `OC-0034` 행에 사람이 읽는 화면의 진입점 «Tag Peek»(편집기 plugin · 설계 [DD-TT-14]<!--r678006650716-->)을 더했다(Claude Opus 5.5 · `Q-522`).

- **2026-11-23 (2차)** — 시나리오 → 진입점 표의 `OC-0038` 행에 «`seed_docs.py` 가 구조 낱말을 문서 언어 표의 낱말로 심는다» 를 더했다(Claude Opus 5.5 · `Q-509` 구현 묶음 3-2).

- **2026-11-23** — 시나리오 → 진입점 표의 `OC-0038` 행에 «구조 낱말은 문서 언어 낱말과 한국어 낱말을 함께 받는다» 를 더했다(Claude Opus 5.5 · `Q-509` 구현 묶음 3-1 · 설계 DD-RM-91).

- **2026-11-21** — `.doccheck.json` 열쇠 표에 `display_language` 행을 더했다(Claude Opus 5.5 · `Q-509` 구현 묶음 2-5).

- **2026-11-20** — `OC-0041` 칸의 «들이는 작업자» → «들이기 단계(landing) 작업자»(대기열 `Q-511` · Claude Opus 5.5).

- **2026-11-17** — «커진 문서를 나눈다» 행에 `검사 D69`(고쳐 나가는 문서가 나눌 만큼 커지면 알린다)를 앞에 더했다(Claude Opus 5.5).

- **2026-11-16** — `gen_tags` 갈래 표에 «참조만 맞추기»(`--sync-refs --refs-only`) 행 · «물음» 행에 `--sync-refs --check` 의 줄 출력. 경위: [`Q-452` · `Q-453` 계획서](../Works/tool_parser_fixes_q452_q453/work_plan.md)<!--r347225696975-->(Claude Opus 5.5).

- **2026-11-14** — 검사 묶음 차례에 20) `number_ledger check`(병렬 가지만) · `OC-0041` 칸에 `number_ledger.py`. 경위: [W20 계획서](../Works/number_ledger_w20/work_plan.md)<!--r273612796532-->

- **2026-11-13** — `check_all` 8단계가 `--subroots-only` 로 주 루트를 빼고 본다([Phase 280](../Implementation/rule_monitoring/doc_checker/feature_task/phase_280.md)<!--r546307982661--> · `Q-240` · 묶음 `W8`).

- **2026-11-12 (2차)** — `OC-0041` 칸에 규격 저장소 작업자의 떼어 낸 작업 폴더 준비(`prepare_spec_worktree.ps1` → `spec_worktree.py`)를 더했다(Q-404).

- **2026-11-14** — `OC-0046` 행 — 다른 CLI 는 전역 지침의 한 줄이 그 파일로 보낸다 · handoff 가 없으면 앞선 로컬 가지를 본다(판 v8.298 · 묶음 `W16`).

- **2026-11-13** — 시나리오 표에 `OC-0046` 행(새 세션이 저장소를 처음 연다 — 루트 `CLAUDE.md` · `검사 D65`). 경위: [Q-378 계획서](../Works/repo_session_entry_q378/work_plan.md)<!--r525235130077-->(Claude Opus 5.5).

- **2026-11-12** — 시나리오 표에 `OC-0045` 행(표준 입력 python 막기 — `hook H12` · 부르지 않고 셸 명령마다 돈다). 경위: [hooks Phase 165](../Implementation/rule_monitoring/hooks/feature_task/phase_165.md)<!--r809191628945--> (Claude Opus 5.5)

- **2026-11-11** — §1 요약 표에 `OC-0044` 행(저장소별 꾸러미 켜기 — 스크립트 · `check_all` 19 단계 · hook 의 표지 문턱). 경위: [Q-370](../Works/repo_session_plugin_scope/work_plan.md)<!--r956446864673--> (Claude Opus 5.5 · 작업자 AI 세션)

- **2026-11-08** — 묶음 9 의 «`D44`·`D45`» 상자를 고쳤다 — `D44` 번호는 2026-09-09 부터 머리글 표 선언 검사가 쓰고, 그때의 경위는 설계에서 감시 층 지도로 옮겼다(`Q-381` 묶음 5). 경위: [묶음 5 표](../Works/spec_repo_sdd_normative_rm_top/tables_05_rm_checks.md)<!--r294869198135-->

- **2026-10-31 (2차)** — «문서를 쓴다» 표에 *「AI 세션 무리를 바꾼다」* 행 — `doc-coordinate` §8 과 점검표 `references/handover.md` 로 간다. 경위: [doc_procedure Phase 235](../Implementation/skills/doc_procedure/feature_task/phase_235.md)<!--r779131523918-->.

- **2026-10-31** — **용어를 바꿨다** — 조정자(조정자 AI 세션) · 작업자(작업자 AI 세션) · 세션 무리(AI 세션 무리 = 조정자 AI 세션 + 작업자 AI 세션). 본문만 바꾸고 옛 기록은 그대로 둔다(대기열 `Q-356` · 사용자 «권고안 수용. …» · 조정자 AI 세션 전달).
  경위: [ai_session_terms 계획서](../Works/ai_session_terms/work_plan.md)<!--r719701584173-->

- **2026-10-29 (3차)** — `doc-coordinate` 를 세 표(2.2 문서를 쓴다 · 시나리오 → 진입점 · 4.1 시나리오형)에 더했다 — [OC-0041]<!--r300445387112--> 의 진입점이다. 2차의 «예정» 칸을 이 이름으로 바꿨다. 경위: [doc_procedure Phase 230](../Implementation/skills/doc_procedure/feature_task/phase_230.md)<!--r880987246500-->

- **2026-10-29 (2차)** — «시나리오 → 진입점» 표에 [OC-0041]<!--r300445387112--> 행을 더했다 — 진입점(조정 skill)이 아직 없어 계획서 링크(예정)로 두고, skill 을 만들 때 그 이름으로 바꾼다. 경위: [multi_session_coordination 계획서](../Works/multi_session_coordination/work_plan.md)<!--r269553403061-->

- **2026-10-29** — `doc-split` 을 세 표(2.2 문서를 쓴다 · 시나리오 → 진입점 · 4.1 시나리오형)에 더했다 — [OC-0040]<!--r463676947236--> 의 진입점이다. 경위: [doc_split_skill 계획서](../Works/doc_split_skill/work_plan.md)<!--r566475926770-->

- **2026-10-28** — 경로-3 의 WP-3.11 행에 사람 검토 범위를 «검토 대상 사슬 문서(`MRS` · `OCD` · `SyRS` · `SDD` · 시험 계획)» 로 밝혔다 — 작업 원칙과 같은 말. 경위: [chain_doc_scope 계획서](../Works/chain_doc_scope/work_plan.md)<!--r500859983802-->

- **2026-10-26** — `doc-language` 를 세 표(2.4 들이기 · 시나리오 → 진입점 · 묶음 5 채택)에 더했다 — [OC-0038]<!--r602379296595--> 의 진입점이다. [OC-0037]<!--r247832808336--> 의 도구(내보내기)는 아직 없어 행을 더하지 않았다.

- **2026-10-23** — 경로-3 의 `git commit`·`push` 행을 «사슬 문서 변경의 승인 · 되돌릴 수 없는 Git 명령» 으로 바꿨다 — 작업공간 기본값이 «Git 작업은 AI 가 한다» 로 바뀌었다(작업 원칙 [WP-3.11]<!--r251911173712-->). 경위: [git_ai_default 계획서](../Works/git_ai_default/work_plan.md)<!--r443226902065-->

- **2026-10-21** — «문서가 없다» 갈래의 `seed_docs.py` 설명을 바로잡았다 — «설정 파일은 하나도 안 만든다» 였는데, 2026-09-14 부터 규칙 파일 빈 껍데기(`change_contract.yaml`) 하나를 심는다(같은 문서의 설정 표가 이미 그렇게 적는다). `Q-308` 마감 중 신선도 대조에서 찾았다

- **2026-09-28** — **[OC-0035]<!--r135079368068--> 의 둘째 갈래(다시 써도 머리가 남는다)를 올렸다** — 묶음 표 행 이름 · 묶음 11 에 한 행.
  묶음 11 의 «`gen_migration_table` 은 본보기다» 를 고쳤다 — 그 생성기는 내용이 같아도 매 실행 다시 썼다(2026-09-28 확인). 경위 `Q-288`.

- **2026-09-26 (3차)** — 「배포해」 행과 §10 빈자리 표에 배포의 **때**(생성기 뒤 · `check_all` 앞)를 안내하는 자리로 [doc-work §1.7]<!--r155400701074--> 을 걸었다 — 일상 동기화 skill 은 여전히 없다. 경위: [doc_procedure Phase 216](../Implementation/skills/doc_procedure/feature_task/phase_216.md)<!--r223535231875-->

- **2026-09-26 (2차)** — **시나리오 전수와 다시 맞췄다**(`Q-279`). 요약 표에 `OC-0031` · `0032` · `0033` · `0034` · 묶음 12(`OC-0030`) · 묶음 13(`OC-0033` — `검사 D49`) · 묶음 2 에 `OC-0031` 한 행.
  **손으로 센 수를 걷었다** — 도구 넓이 칸 · `gen_tags` 절의 «열 개» · «열 갈래» · hook 과 `check_all` 의 «다섯» · «열 개» · 경로 표의 «도구 열 개» · 묶음 5 의 «경계 일곱». 목록이 곧 정보라 수는 두 벌이다.
  `gen_tags` 모드 표를 `--help` 전수로 채웠다(`--next-queue` · `--plant-head-table` · `--auto-key` · `--suggest-refs` · `--date` · 사전).
  재현 방법에 **시나리오 전수 대조** 명령을 두었다 — 고치기 전 판에 돌리면 빠진 셋을 낸다.
  경위: [`invocation_map_resync`](../Works/invocation_map_resync/work_plan.md)<!--r993206860960-->

- **2026-09-26** — **§2 에 [OC-0035]<!--r135079368068--> 를 올렸다** — 묶음 표 한 행 · 묶음 11(생성물의 갱신일). 시나리오는 2026-09-19 에 섰는데 이 지도에 안 왔다.
  **이 지도의 다른 빈칸은 이번에 안 고쳤다** — `OC-0031`·`OC-0033` 행이 없고 §4.2 · §9 의 손으로 센 넓이가 낡았다. `Q-279` 로 넘겼다.
  경위: [`stale_sweep_2026-09_r2`](../Works/stale_sweep_2026-09_r2/work_plan.md)<!--r898439999085-->

- **2026-09-17** — **`doc-adopt` 를 진입점 지도에 올렸다.** 경로-1 §2.4 · 경로-2 세 줄 ·
  묶음 3·5 · §4.1 · §6 · §10 이다. **경로-2 의 «skill 이 없다» 두 줄이 찼다** —
  규격 저장소 잇기와 새 장치 세우기다. **배포 자리는 «반» 만 찼다** — 일상 동기화에는 여전히 skill 이 없다.
  경위: [`doc_adopt_skill`](../Works/doc_adopt_skill/work_plan.md)<!--r511936290015-->

- **2026-09-15** — 묶음 2 의 `OC-0006`·`OC-0007` 진입점에 `검사 D54`·`D53` 을 더했다 — 제목의 추적 ID 인용과 정의처 닻을 기계가 알린다. 경위: `Works/trace_id_anchor_check`.

- **2026-09-14** — **`OC-0016` 의 도구 칸과 `sync_subtree.ps1` 행에 `OC-0016` 을 더했다** — 그 시나리오 흐름에 «당겨 오기» 단계가 생겨 왕복 도구가 거기서도 불린다(넓이 4 → 5).
  경위: [`roundtrip_contained_divergence`](../Works/roundtrip_contained_divergence/walkthrough.md)<!--r973528283961-->

- **2026-09-09 (3차)** — [OC-0030]<!--r660744296669--> 의 **진입점 칸이 찼다** —
  `검사 D47`(파일 지목) · `검사 D22`(절 지목, 라벨 확장) · 배포기의 닻→참조 변환.
  **빈자리가 하나 줄었다** — `OC-0008`(배포)만 남는다.

- **2026-09-09 (2차)** — **묶음 표에 [OC-0030]<!--r660744296669--> 행을 세웠다** — 「skill 의 Tag 층」.
  **진입점 칸이 비어 있는 것이 지금의 사실이다** — 검사가 아직 없다.
  `OC-0008`(배포) 옆에 **빈자리가 하나 더 생겼다** — 시나리오는 섰는데 부를 것이 없는 자리다.


- **2026-09-09** — **[환경 이동성](environment_portability.md)<!--r563313518715--> 을 세 자리에 반영했다.**
  경로-2 에 *「새 장치에 세워 줘」* · 묶음 5 의 `OC-0012` 행에 **적용기** · §10 빈자리에 그 문서.
  **「배포기 vs 적용기」가 이 지도에 처음 들어왔다** — 종전에는 `install.ps1` 만 적혀
  `bootstrap_profile.ps1` 이 **무슨 축인지** 보이지 않았다.
  **이 저장소가 「재현」만 한다는 사실도 지도에 없었다** — 그 경계는 `SyRS §3` 에만 있었다.

- **2026-09-08 (4차)** — **`hook H1` 의 몫이 둘임을 세 표에 반영했다** — 경로-4 · §4.3 · §7.
  종전에는 세 곳이 다 「이어갈 작업이 있나」 하나만 적어, **끊긴 링크 알림이 지도에 없었다.**
  경로-2 에 *「규격 저장소를 이어 줘」* 한 줄을 열었다 — 안내는 skill 이 아니라 `Guide` 가 한다.
  🔴 **묶음 9 가 «없는 검사» 를 가리키고 있었다** — `검사 D44`·`D45` 는 만들지 않았는데
  요약 표와 상세부가 `D41`~`D45` 로 적고 상태도 「지금 만들어지는 중」에 멎어 있었다.
  판정 근거를 [`SDD §14.4`](../SDD/020_SDD_rule_monitoring/140_path_integrity.md)<!--r236557190545--> 로 걸었다.
  경위: [`spec_repo_link`](../Works/spec_repo_link/walkthrough.md)<!--r623790629797-->

- **2026-09-08 (3차)** — **묶음 10 의 진입점이 «⬜» 에서 둘로 찼다.**
  `hook H1` 이 끊긴 링크를 알리고, `install.ps1 -LinkSpecRepoInto` 가 링크를 만든다.
  🔴 **한 시나리오에 진입점이 둘인 첫 자리다** — 만드는 쪽과 재는 쪽이 갈린다.
  경위: [`spec_repo_link`](../Works/spec_repo_link/work_plan.md)<!--r148577260456-->

- **2026-09-08 (2차)** — **[OC-0029]<!--r905430954621--> 를 반영했다.**
  요약 표에 「작업공간 위상」 한 줄 · 상세부에 **묶음 10** 을 열었다.
  🔴 **묶음 9 에 합치지 않았다** — 저쪽은 «이름» 이 낡고 이쪽은 «작업공간의 위상» 이 무너진다.
  `OCD` 가 그 둘을 갈라 적었으므로 여기서 합치면 지도가 원본보다 거칠어진다.
  **진입점은 아직 ⬜ 다** — 링크 상태 점검을 만드는 중이다.
  경위: [`spec_repo_link`](../Works/spec_repo_link/work_plan.md)<!--r148577260456-->

- **2026-09-08** — **`검사 D46` 과 `doc-edition` 을 반영했다.** 「규격버전 올려」가
  경로-2(도구 직행)에서 **경로-1(§2.6)** 으로 옮겨졌고, 빈자리가 셋에서 둘로 줄었다.
  함께 고친 것 — 묶음 8 에 `OC-0028` · §4.1 에 `doc-edition` · §6 표에 한 줄.
  **§6 제목에서 개수를 뺐다** — §11 이 *「개수를 본문에 박지 않는다」* 로 이미 정하고 있었다.
  🔴 **`doc-edition` 은 시나리오형 자리에 있으나 새 기능이 없다** — 새 기능은 검사 쪽이다.
  경위: [`edition_drift_alarm`](../Works/edition_drift_alarm/walkthrough.md)<!--r446240713488-->

- **2026-09-07** — 최초 작성. 두 관점(사람 → AI → skill·도구 · 시나리오 → 진입점)을
  한 문서로 묶었다. **요약부와 상세부를 나눈 것**은 읽는 목적이 갈리기 때문이다 —
  일하다 확인하는 사람은 표만 보고, 구조를 알려는 사람은 상세부를 읽는다.
  🔴 **`OCD` 에 skill 이 안 나오는 것이 층 규율임을 밝혔다** — 처음에는 누락으로 보였다.

---

## 📖 용어 요약표

| 용어 | 쉬운 설명 |
|---|---|
| 진입점 | 그 일이 **시작되는 자리**. 사람이 부르는 명령이거나 hook 이다 |
| 라우팅 | 사람의 말을 보고 **어느 skill 로 갈지** 정하는 것 |
| 사용 시점 | skill `description` 안의 한 줄. **AI 가 보는 라우팅 표**다 |
| 시나리오형 skill | 운용 시나리오 하나에 대응하는 skill. **새 기능**을 가져온 것 |
| 상시형 skill | 시나리오와 무관하게 **모든 작업에 걸리는** 안내형 skill |
| hook | 사람이 안 불러도 **정해진 사건에** 자동으로 도는 장치 |
| harness 사건 | `SessionStart`·`Stop` 처럼 **CLI 가 내는** 신호 |
| 도구 직행 | 안내할 skill 이 없어 **AI 가 스크립트를 바로** 부르는 것 |
| 빈자리 | 시나리오는 있는데 **안내할 skill 이 없는** 자리 |
| 층 규율 | 상위 문서가 **하위층 내용을 담지 않는** 규칙 |
