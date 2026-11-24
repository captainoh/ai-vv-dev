---
type: work_plan
updated: 2026-11-24
status: closed
tag: t357139138716
---

# Q-522 — tag-peek 을 형제 plugin `obsidian/tag-peek` 으로 들이고 배포 스크립트가 두 plugin 을 함께 놓는다 · 계획

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **승인** | 사람 «Q-522 열기»(2026-11-24 · 조정자 AI 세션이 전함) · 위임 «위임 없음» — 계획 멈춤과 사슬 층(운용 · 요구 · 설계 · 시험 계획)마다 사람이 승인한다 |
| **대기열** | [Q-522](../../Project_Task/completed_781_810/entry_2026-11-24_q522_tag_peek_sibling.md)<!--r877745460275--> 전체 |
| **변경 대상** | `obsidian/tag-peek/main.js` · `obsidian/tag-peek/manifest.json` · `obsidian/tag-peek/styles.css` · `obsidian/tag-peek/versions.json` · `obsidian/tag-peek/DESIGN.md` · `obsidian/tag-peek/tools/logic_check.js`(새 파일 여섯 — docs_vault 원본과 같은 git 객체 · 4 절) |
| **변경 대상** | `install/deploy_obsidian_plugin.ps1`(plugin 둘을 표로 · tag-peek 은 짓지 않고 놓는다 · 도움말 · 6 절) · `local.config.example.yaml`(`obsidian.vaults` 주석 한 줄) · `scripts/check_all.py`(`TEST_DIRS` 의 `"obsidian/"` 줄에 `.js` · `.css` · 7 절) · `tests/test_tag_peek_plugin.py`(새 시험 · 7 절) |
| **변경 대상** | (2026-11-24 운용 층 — «결정» 절 «OCD 에 (예, Obsidian)») `documents/OCD/000_OCD_ai_agent_skills.md`(§2 새 소절 «운용 환경») · `documents/OCD/000_OCD_ai_agent_skills/020_tag_use.md`([OC-0034]<!--r221341513087--> 전제 한 줄) · `documents/OCD/CHANGELOG.md` |
| **변경 대상** | `documents/SyRS/000_SyRS_ai_agent_skills/014_anchor_scope.md`(새 요구 하나 — [SR-124]<!--r865187812113--> 뒤 · 5.2 절) · `documents/SyRS/000_SyRS_ai_agent_skills/070_sources.md`(원천 표 한 행) · `documents/SyRS/CHANGELOG.md` |
| **변경 대상** | `documents/SDD/050_SDD_tag_tool/`(새 조각 하나 — 새 설계 항목 · 5.3 절) · `documents/SDD/050_SDD_tag_tool.md`(조각 표 한 행) · `documents/SDD/050_SDD_tag_tool/CHANGELOG.md` · `documents/SDD/030_SDD_skills/0512_chain_review.md`([DD-SK-13]<!--r437301324414--> 의 «배포» 규범 한 항목 · `source:`) · `documents/SDD/030_SDD_skills/CHANGELOG.md` · `documents/Traceability.md`([Traceability §4.1]<!--r439845527745--> · [Traceability §4.2]<!--r770347958625--> 행) |
| **변경 대상** | `documents/Guide/invocation_map.md`(운용 `OC-0034` 행의 진입점에 tag-peek — 작업 단계 · 2026-11-24 요구 층 신선도 검사가 찾았다) · `documents/Guide/install.md`([install §5]<!--r397175342639--> — 놓는 plugin 둘) · `documents/Implementation/tag_tool/tag_peek/feature_plan.md` · `documents/Implementation/tag_tool/tag_peek/feature_task/`(새 Feature 와 첫 Phase — 번호는 장부 · 물음 5) |
| **변경 대상** | `documents/Works/tag_peek_sibling_plugin/work_plan.md` · `documents/Works/tag_peek_sibling_plugin/work_task.md` · `documents/Works/tag_peek_sibling_plugin/walkthrough.md` |
| **고칠 안만** | 물음 3 나) 면 `documents/OCD/000_OCD_ai_agent_skills/020_tag_use.md`([OC-0034]<!--r221341513087--> «어긋날 때» 한 줄) · `documents/OCD/CHANGELOG.md` · 물음 4 나) 면 `documents/SDD/030_SDD_skills/` 새 조각(설계 항목을 `DD-SK` 로) · `documents/SDD/030_SDD_skills.md` · 물음 2 나) 면 `obsidian/tag-peek/DESIGN.md` 를 들이지 않는다 |
| **고치지 않는 것** | docs_vault 저장소 전부(원본 · `README.md` · 미커밋 `dev_documents/implementation_plan.md`) · tag-peek 의 코드 동작(«JS 그대로») · `obsidian/chain-review/` · `install/sync_all.ps1` · 규격 문서(`documents/documentation_system/`) · 검사기 · `Integration_Test.md`(물음 3) · 화면 글자의 다국어(`Q-512`) |
| **작업 단계에서 함께 맞출 것** | 설계 `050_SDD_tag_tool.md` · `050_SDD_tag_tool/160_tag_peek.md` 의 `source:` 에 `obsidian/tag-peek/` — 코드가 들어온 뒤(설계 층에서는 없는 경로라 신선도가 «MISSING» 으로 운다 · 2026-11-24) |
| **들이기 단계에서 생성기가 맞출 파일** | `documents/metrics.md`(«미정» 목록 — 설계를 고쳐 신선도가 짚었다 · `gen_undecided.py`) · `documents/Tag.md` · `documents/documentation_system/Tag.md` · `documents/Works/README.md` · `documents/Implementation/tag_tool/tag_peek/feature_task.md`(Phase 색인) · `documents/Traceability.md` 의 생성 부분 |
| **들이기 단계에서 고칠 공유 파일** | `documents/Project_Task.md`(새 대기열 후보 하나 등록 — «결정» 절 «대기열 후보» · `Q-522` 칸 닫기 · 닫기 전에 그 칸 «합치지 않는 까닭» 첫째 «tag-peek 은 모바일에서 돌고» 를 «manifest 가 휴대폰을 막지 않음(`isDesktopOnly false`) · 쓰임은 확인하지 않음» 으로 — 조정자 지시 2026-11-24) · `documents/Project_Task/` 완료 기록 · `documents/.doc_provenance.json` · `.ledger/root/` |
| **제공 · 필요** | 제공 — Obsidian plugin `tag-peek`(id 는 물음 1) · `deploy_obsidian_plugin.ps1` 이 놓는 plugin 표 · 시험 `test_tag_peek_plugin` · 필요 — `node`(시험 · 22 이상 — 없으면 시험이 건너뛴다) · docs_vault 원본의 git 객체(읽기만) |
| **받은 번호** | 장부(2026-11-24 · 조정자 AI 세션 발급) — `SR-234` · `DD-TT-14` · `Phase-tag_tool.tag_peek-1`(Feature `tag_tool/tag_peek` 새로 선다) |
| **사슬 항목** | 새 요구 하나(`SR` — [SR-124]<!--r865187812113--> 는 넓히지 않는다) · 새 설계 항목 하나(물음 4 가) 면 `DD-TT`) · 고침 [DD-SK-13]<!--r437301324414-->(배포 규범) · 운용 [OC-0034]<!--r221341513087--> 는 고치지 않음(물음 3 가)) · 시험 항목 없음 |
| **판 올림 예측** | 안 올림(추정) — 규격과 검사기를 고치지 않는다 · `check_all` 의 시험 고르기 한 줄은 이 저장소의 회귀를 언제 돌릴지만 바꾼다 · 새 plugin 과 배포 스크립트 변경은 따르는 저장소의 검사 결과를 바꾸지 않는다(11 절) |
| **검사 무게** | 보통 — 회귀 전체(`tests/` 새 시험 · `scripts/check_all.py` 를 고친다) · `check_all` · PowerShell 구문 검사(`[Parser]::ParseFile()` — 배포 스크립트) · 배포 스크립트 `-WhatIf` · 표면 검토(사슬 문서 — `SyRS` 조각 · 설계 조각 둘 · `Traceability.md`) |
| **조율** | 자리가 둘이다 — 이 계획 단계는 `Works/` · 작업 단계에서 새 Feature `tag_tool/tag_peek` 에 Phase 하나(물음 5) — Phase 가 이 계획서를 가리킨다 |
| **자리 판정** | `doc-place` 를 밟았다(2026-11-24) — 한 작업의 산물 · 검증 문서 아님 · 성격 섞임 없음 · 사슬을 여는 신규 기능이라 «계속 산다» 쪽(Feature Phase)이고, 계획 단계는 `Works/<issue>/` 에 둔다 — 자리가 둘이라 조율형(형제 plugin 의 [`chain_review_app`](../chain_review_app/work_plan.md)<!--r574612527439--> 과 같은 꼴) |
| **재료** | [Q-522](../../Project_Task/completed_781_810/entry_2026-11-24_q522_tag_peek_sibling.md)<!--r877745460275--> 칸 · 등록 커밋 `ab5898c0` 메시지 · 형제 plugin 의 계획 [`chain_review_app`](../chain_review_app/work_plan.md)<!--r574612527439--> · 설계 [DD-SK-13]<!--r437301324414--> · 요구 [SR-217]<!--r437315466820--> · docs_vault `.obsidian/plugins/tag-peek/`(HEAD `f7e9676` · 읽기만) |
| **진척** | [work_task.md](work_task.md)<!--r975421211330--> · 결과는 [walkthrough](walkthrough.md)<!--r143019131306--> |

**최종 업데이트:** 2026-11-24 · **작성자:** Claude (Opus 5.5) · 작업자 AI 세션 `aas-worker-20261124`(떼어 낸 작업 폴더 · 바탕 `ef1a2fa8` · 판 `v8.324`)

---

## 1. 배경 · 목적

**대기열 칸 요지**(2026-11-23 등록 · 전문은 [Q-522](../../Project_Task/completed_781_810/entry_2026-11-24_q522_tag_peek_sibling.md)<!--r877745460275--> 칸):
docs_vault 의 tag-peek plugin(Tag 참조 팝업 · Tag 그래프 · manifest 판 `0.5.1`)을 이 저장소의 형제 plugin `obsidian/tag-peek` 으로 들이고, 배포 스크립트가 두 plugin 을 함께 놓게 한다.
사슬부터 세운다 · 검토 화면 plugin «Chain Review» 와 한 plugin 으로 합치지 않는다.

**지금 깨지는 것**(칸 원문): tag-peek 원본이 문서 체계 밖 개인 보관함 저장소에 있어 공개본 사용자는 받지 못하고, 배포가 chain-review 와 따로다.

**왜 지금 — 트리거 «사람이 열 때»**: 사람이 «Q-522 열기» 로 열었다(2026-11-24 · 조정자 물음 «다음에 무엇을 열까요?» 의 답).

**목적은 두 가지다.**

- tag-peek 이 이 저장소의 원본과 배포 길을 갖는다 — 공개본에 실린다.
  - 근거: 공개본 내보내기(`scripts/export_public.py`)는 비밀 문서만 빼고 `obsidian/` 을 뺄 목록에 두지 않는다(2026-11-24 읽음).
  - 확신도: 코드를 읽어 판정했다 — 내보내기를 돌려 보지는 않았다.
- 사람은 배포 스크립트 하나로 두 plugin 을 보관함에 놓는다.

## 2. 정한 것 — 사람의 원문(2026-11-24 · 조정자 AI 세션이 파일 작업 전에 물었다)

| 무엇 | 사람의 원문 | 이 계획에서 |
|---|---|---|
| 위임 | «위임 없음» — 물음 «저는 «위임 없음»(사슬 문서 운용 · 요구 · 설계 · 시험 계획마다 멈춰 사람이 승인)으로 읽었습니다. 맞습니까?» 의 답 | 계획 멈춤 · 사슬 층 멈춤마다 사람의 승인을 받는다(9 절) |
| docs_vault 원본 | «그대로 두고 나중에» | Q-522 는 이 저장소에만 쓴다 · 이 저장소 판으로 배포해 쓰기 시작한 뒤 원본 정리는 사람이 따로 정한다 |
| Q-512 와 함께 | «따로 둔다» | Q-522 는 옮기기와 배포만 · 화면 글자 다국어는 Q-512 를 열 때 두 plugin 을 함께 본다 |
| TS 여부 | «JS 그대로» | TS 로 옮기지 않고 지금의 JS 를 그대로 들인다 · TS 이전은 필요하면 새 대기열 — 지시서가 곁에 붙인 «모바일에서 도는 지금 동작을» 은 조정 쪽 풀이이지 사람의 말이 아니다(«결정» 절 2026-11-24 휴대폰) |

**앞서 정한 정책(원문)**: «조정자가 승인한 것은 git 의 commit 및 push 작업을 너가 직접 수행하도록 한다.»

## 3. 범위

| 포함 | 제외 — 경계만 적는다 |
|------|------|
| tag-peek 의 git 추적 파일 여섯을 `obsidian/tag-peek/` 으로(같은 git 객체) | docs_vault 원본 정리 — 사람이 따로(물음 1 의 결과로 생기는 겹침은 6.3 절) |
| 배포 스크립트가 두 plugin 을 함께 놓는다 | 화면 글자 · 배포 스크립트 안내문의 다국어 — `Q-512`(이 일이 더하는 안내문도 그쪽 몫 · 3.1 절) |
| 새 요구 · 새 설계 항목 · 배포 규범 고침 | TS 이전 · 빌드 도입 — 새 대기열 후보로만 |
| 시험 고리와 `check_all` 의 시험 고르기 | tag-peek 의 기능 변경 · 버그 고침(«JS 그대로») |
| 안내서 [install §5]<!--r397175342639--> | 사람의 보관함에 실제로 놓기(사람이 한다 · 작업 단계는 시험용 보관함에 `-WhatIf` 와 놓기만) |

### 3.1 Q-512 와 겹치는 자리

배포 스크립트의 안내문(`Write-Step` 문구 · `throw` 글)은 지금 한국어 한 벌이고, 완료 기록 `Q-509` 가 그 안내를 `Q-512` 칸의 «함께 할 것» 으로 넘겼다.
이 일은 안내문을 **지금의 꼴(한국어 한 벌)대로** 더하고 고친다 — 사전으로 옮기는 일은 `Q-512` 가 갖는다.
tag-peek 의 화면 글자(한국어)도 그대로 들인다.

## 4. 옮길 것 · 옮기지 않을 것

**원본 자리**: docs_vault `.obsidian/plugins/tag-peek/` (docs_vault `HEAD` `f7e9676` · 2026-11-24 읽음 · 그 폴더에 미커밋 변경 없음).

| 파일 | docs_vault git 객체(blob) | 옮기나 |
|---|---|---|
| `main.js`(3,338 줄) | `84066569b780a1247cd9d417a6672670c300baca` | 옮긴다 |
| `manifest.json` | `d5f4fc0b89fd1bbb54c49f5fde84dd241cdb7df9` | 옮긴다 |
| `styles.css` | `8f95aa942478207e70b35d9f193a7c93c679f51d` | 옮긴다 |
| `versions.json` | `fb5489388dfd713560d7d0069402593f85dec91a` | 옮긴다 |
| `DESIGN.md`(593 줄) | `1e8239ff47e3b89da805912b60b91f301fef79a0` | 옮긴다(물음 2) |
| `tools/logic_check.js` | `fcdae3f4fa01ee1535c94754f84db5c8511e3248` | 옮긴다 |

| 옮기지 않는 것 | 까닭 |
|---|---|
| `data.json` | 사람의 설정 — 보관함마다 다르다 · docs_vault 도 git 에서 뺀다 |
| `index-cache.json` | 색인 캐시 — 생성물 · 지워도 다시 만든다 |
| `main.js.bak` · `main.js.blackscreen-20260824.bak` | 작업 중 백업 |
| `selfcheck.md` | 자가 진단 산출물 — 생성물 · docs_vault 도 git 에서 뺀다 |
| docs_vault `README.md` 의 tag-peek 설치 절 | docs_vault 저장소의 글이다 — 이 저장소의 설치 안내는 [install §5]<!--r397175342639--> 가 갖는다 |

### 4.1 같음을 어떻게 확인하나 — 바이트가 아니라 git 객체로 견준다

**작업 트리의 바이트는 같지 않다** — 두 저장소의 줄 끝 설정이 다르다.

- 근거: docs_vault 는 `core.autocrlf=true` 라 작업 트리 파일이 CRLF 다(여섯 파일의 모든 줄 · 2026-11-24 셈) · git 객체는 LF 다(`main.js` 객체에 CR 0).
- 근거: 이 저장소는 `.gitattributes` 가 `* text=auto eol=lf` 다.
- 결과: 작업 트리끼리 바이트를 견주면 다르게 나온다 — 견줄 것은 git 객체다.

**걸음**:

1. 원본을 작업 트리가 아니라 git 객체에서 꺼낸다 — `git -C <docs_vault> show f7e9676:.obsidian/plugins/tag-peek/<파일>` 을 `obsidian/tag-peek/<파일>` 로.
   - 조건: 줄 끝을 바꾸지 않는 길로 쓴다(셸의 텍스트 변환이 끼지 않게 — 작업 단계에서 Python 이나 `git cat-file --filters` 없는 날 객체로).
2. 커밋 «전» 에 `git hash-object obsidian/tag-peek/<파일>` 이 위 표의 객체와 같은지 본다.
3. 커밋 «뒤» 에 `git ls-tree HEAD obsidian/tag-peek/` 의 객체가 위 표와 같은지 본다 — 진척에 그 출력을 남긴다.
4. 시험이 같은 것을 되풀이해 재지는 않는다 — 들인 뒤에는 이 저장소가 원본이다(물음 없음 · 7 절).

### 4.2 따로 짚은 것 — `DESIGN.md` 441 행

`DESIGN.md` 의 보관함 설치 예시 한 줄에 이 장치의 절대경로(junction 을 만드는 명령의 `<data>\…`)가 있다.
공개본에 그대로 실린다 — 사람의 이름 · 메일 같은 개인 정보는 아니다(2026-11-24 `grep`: 여섯 파일에 메일 · 계정 이름 없음).
`DESIGN.md` 는 그때의 실측과 결정을 담은 박제라 같은 객체로 들이면 그 줄도 그대로다 — 물음 2 가 이 자리를 정한다.

## 5. 사슬 판정 — 층마다 무엇이 새로 서나

**판정 한 줄([doc-work §1.3]<!--r194771593753-->)**: 이 일이 끝나면 시스템이 «하는 일» 이 달라진다 — 사람이 보관함 화면에서 참조 번호를 따라가는 수단과 그 배포가 이 저장소의 것이 된다.
그래서 사슬을 연다 · 층 차례대로 쓰고 층마다 멈춘다.

**본보기와 다른 점** — 형제 plugin 의 사슬([SR-217]<!--r437315466820--> · [DD-SK-13]<!--r437301324414-->)은 운용 [OC-0041]<!--r300445387112--> 흐름 7 을 고쳐 세웠다.
tag-peek 의 운용은 이미 있다 — 그래서 운용 층에서 갈린다(5.1 절).

### 5.1 운용(`OCD`) — 고치지 않는다(권고 · 물음 3)

[OC-0034]<!--r221341513087--> «인용을 따라가 원문을 확인한다» 가 tag-peek 의 흐름을 이미 담는다.

| `OC-0034` 의 걸음 | tag-peek 에서 |
|---|---|
| 1 읽는 쪽이 참조 번호를 만난다 | 사람이 보관함 읽기 화면에서 Tag 표기를 만난다 |
| 2 그 번호로 조회한다 | 표기 위에 mouse pointer 를 올린다 |
| 3 그 번호가 어디 것인지 밝히고 그 절의 내용을 보인다 | 팝업에 그 절이 뜬다 |
| 4 그 절을 가리키는 자리도 보인다 | Tag 그래프 |
| 5 원문 전체가 필요하면 그 자리에서 연다 | 팝업을 누르면 그 자리로 간다 |

- 행위자 «문서를 읽는 사람» 이 이미 있다 · 전제 «조회는 아무것도 고치지 않는다» 도 같다.
- 확신도: 걸음 대응은 `DESIGN.md` 와 `OC-0034` 본문을 맞대 판정했다 — 화면을 띄워 보지는 않았다.
- 대안(물음 3 나)): «어긋날 때» 에 한 줄 — *터치 화면에는 mouse pointer 가 없어 걸음 2 가 서지 않는다*(docs_vault `README.md` 가 «터치에서는 사실상 뜨지 않는다» 고 적었다). 시나리오는 수단을 박지 않으므로 «hover» 는 적지 않는다.

### 5.2 요구(`SyRS`) — 새 요구 하나 · [SR-124]<!--r865187812113--> 를 넓히지 않는다

`SR-124` 는 «참조 번호를 주면 … **한 번의 실행으로** 돌려준다» — 도구를 부르는 쪽(AI · 셸)의 약속이다.
tag-peek 은 사람이 **읽는 화면 안에서** 그 절을 보는 약속이라 수단과 자리가 다르다 — [doc-syrs §4.4]<!--r547809374974--> 대로 넓히지 않고 신설한다.

**요구 초안**(문장은 요구 층 멈춤에서 정한다 · 수단 «Obsidian» 은 박지 않는다 — `SR-217` 의 결):

- 사람은 문서를 읽는 화면에서 참조 번호가 가리키는 절의 내용을 그 자리에서 보고, 한 걸음으로 그 절로 옮겨 간다.
- 그 수단은 이 저장소에서 받는다 — 공개본 사용자도 같다.
- 보는 동안 문서를 고치지 않는다.
- (이 초안에 있던 휴대폰 문장은 요구 층 승인 전에 뺐다 — «결정» 절 2026-11-24 휴대폰.)

**함께 고치는 것**: `070_sources.md` 원천 표 한 행(사람의 말 2026-11-23 «형제 plugin · 새 대기열» · 2026-11-24 «Q-522 열기») · `SyRS` 변경이력 · [Traceability §4.1]<!--r439845527745--> 에 `OC-0034` → 새 요구 한 행.
**자리**: `014_anchor_scope.md` 의 `SR-124` 뒤 — 같은 운용 `OC-0034` 를 받는 요구 곁이다.
**검증 열 초안**: 시험용 보관함에서 참조가 있는 문서를 열고 표기를 가리키면 그 절이 뜨고 누르면 그 절로 간다(사람의 한 번) · 시험 고리가 해석기를 이 저장소 문서 fixture 에 돌려 통과한다(7 절).

### 5.3 설계(`SDD`) — 새 설계 항목 하나 · 배포 규범 고침

**새 설계 항목의 자리는 Tag 도구 설계 `050_SDD_tag_tool` 이다(권고 · 물음 4)**.

| 안 | 자리 | 견줌 |
|---|---|---|
| **가) 권고** | `050_SDD_tag_tool/` 새 조각 · `DD-TT` | tag-peek 은 Tag 표기를 읽어 푸는 도구다 — 같은 운용을 받는 `--context` 조회가 `050_SDD_tag_tool/140_context.md` 에 있다 · 해석 규칙(표기 형태 · 닻)도 그 설계가 갖는다 |
| 나) | `030_SDD_skills/` 새 조각 · `DD-SK` | 형제 plugin 이 거기 있어 찾기 쉽다 — 그러나 `§5.5` 는 «여러 저장소의 일을 나눠 맡기는 절차» 라 Tag 읽기와 결이 다르다 |

**새 설계 항목이 담을 규범(초안 · 설계 층 멈춤에서 정한다)**:

- 자리 `obsidian/tag-peek/` · 빌드 없는 단일 `main.js` · `isDesktopOnly: false` · id(물음 1).
- 읽기만 한다 — 문서 원문을 고치지 않는다 · 네트워크를 쓰지 않는다 · AI 를 부르지 않는다.
- 해석 규칙의 정본은 규격(체계의 Tag 절)이고 plugin 은 그것을 따른다 — 규격이 바뀌면 시험 고리가 깬다(7 절).
- `DESIGN.md` 는 그때의 실측 · 결정을 담은 박제다 — 지금 규범은 설계 항목이 갖는다(물음 2 가) 일 때).
- 하지 않는 것: TS · 빌드 · 화면 글자 다국어(`Q-512`).

**[DD-SK-13]<!--r437301324414--> 의 배포 항목을 고친다** — 지금 문장 «… 스크립트 하나가 한다 — … 빌드해 보관함의 플러그인 폴더에 놓되 …» 는 plugin 하나 · 빌드 전제다.
고칠 방향: 스크립트 하나가 형제 plugin 둘을 놓는다 · 짓는 것은 빌드가 있는 plugin 만 · 나머지 규범(설정 파일을 안 건드림 · 미리보기 · 켜기는 사람)은 그대로.
조각 머리의 `source:` 는 이미 `install/deploy_obsidian_plugin.ps1` 을 갖는다 — 새 조각의 `source:` 에도 `obsidian/tag-peek/` 와 그 스크립트를 둔다.
함께: 설계 변경이력 둘 · [Traceability §4.2]<!--r770347958625--> 에 새 요구 → 새 설계 항목 한 행.

### 5.4 시험 계획(`Integration_Test`) — 열지 않는다(권고 · 물음 3)

새 요구의 검증은 시험 고리(`tests/test_tag_peek_plugin.py`)가 맡고 `check_all` 13단계로 되풀이된다.
형제 plugin 의 요구 [SR-217]<!--r437315466820--> 도 `Integration_Test.md` 의 `verifies` 에 없다 — 같은 결이다([`chain_review_app` 계획 6 절](../chain_review_app/work_plan.md)<!--r574612527439-->).
`Integration_Test.md` 는 배포 파이프라인 접점(CLI 배포)을 재는 계획이고, 보관함 배포는 `sync_all` 밖이다.

### 5.5 구현(`Implementation`) — 새 Feature `tag_tool/tag_peek` 에 Phase 하나(권고 · 물음 5)

`tag_tool/` 아래에는 지금 Feature `gen_tags` 하나다 · plugin 은 수명이 따로라 Feature 를 연다.
형제 plugin 은 `skills/doc_procedure` 의 Phase 로 들어갔다 — 그 Feature 는 skill 절차라 tag-peek 의 자리가 아니다.
배포 스크립트 변경도 같은 Phase 에 든다 — 한 변경으로 들어와야 두 plugin 이 함께 놓인다.

## 6. 배포 스크립트 — 바뀔 자리

`install/deploy_obsidian_plugin.ps1`(지금 `#requires -Version 7.0` · plugin 하나 · 2026-11-24 읽음).

| 지금 | 바꾼 뒤 |
|---|---|
| `$PluginSrc` · `$PluginId` · `$Payload` 가 plugin 하나 | plugin 표 둘 — 원본 폴더 · id · 놓을 파일 · 짓나 |
| 짓기 걸음이 늘 돈다(`-SkipBuild` 로만 끈다) | 짓는 plugin(chain-review)만 짓는다 · tag-peek 은 짓지 않는다 |
| Node 가 없으면 멈춘다 | 짓는 plugin(검토 화면)만 건너뛰고 까닭을 알리며 Tag Peek 은 놓는다(사람 «Node 갈래 → Tag Peek 만 놓기» 2026-11-24 · [DD-SK-13]<!--r437301324414--> 배포 항목) · [install §5]<!--r397175342639--> 의 «Node 가 없는 장치에서는 이 절을 건너뛴다» 를 작업 단계에서 맞춘다 |
| 놓을 파일 셋 · `data.json` 을 안 건드린다 | tag-peek 도 `main.js` · `manifest.json` · `styles.css` 셋 — `data.json` · `index-cache.json` · `selfcheck.md` 를 안 건드린다 · `versions.json` · `DESIGN.md` · `tools/` 는 놓지 않는다(docs_vault `README.md` «필수는 셋뿐이다») |
| 안내문 머리 `[chain-review]` | plugin 이름을 붙인다 — 글은 한국어 한 벌 그대로(3.1 절) |
| 도움말(`.SYNOPSIS` 영 · 한) — Chain Review 하나 | 둘을 놓는다고 고친다 · 영어 · 한국어 두 벌 꼴 유지(시험 `test_powershell_help` 가 이 파일을 읽는다) |
| 끝 안내 «Chain Review 켜기» | 둘 다 켜는 것은 사람이 한다 |

**고르는 손잡이(`-Plugin`)를 더할지**는 설계 층에서 정한다 — 대기열 칸은 «함께 놓게» 만 정했다.

### 6.1 모바일 — 배포 길이 데스크톱과 다른가

**스크립트 쪽 길은 같다 — 다른 것은 «휴대폰에 닿는 길» 이고 그것은 스크립트 밖이다.**

> **사람은 휴대폰 쓰임을 말한 적이 없다**(2026-11-24 확인 — «결정» 절). 이 절은 manifest 의 성질(`isDesktopOnly: false` — 휴대폰을 막지 않음)만 다룬다 · 휴대폰에서의 쓰임은 확인하지 않았다.

- 스크립트는 이 장치의 보관함 폴더(`obsidian.vaults` 또는 `-Vault`)에만 쓴다 — 휴대폰에 직접 놓는 길은 없다.
- 휴대폰의 Obsidian 은 보관함 동기화(사람이 고른 수단)로 같은 `.obsidian/plugins/<id>/` 가 닿으면 그 plugin 을 싣는다 — `isDesktopOnly: false` 인 tag-peek 은 싣고, `true` 인 chain-review 는 싣지 않는다.
  - 확신도: `isDesktopOnly` 의 뜻은 Obsidian manifest 필드의 일반 지식이다 · 이 사람의 휴대폰이 어느 수단으로 보관함을 받는지는 확인하지 않았다.
- docs_vault `README.md` 는 다른 장치 설치로 «clone 뒤 폴더 복사» 와 BRAT(`captainoh/obsidian_flugin` — docs_vault 의 원격)를 적는다.
  - 결과: BRAT 로 받는 장치는 Q-522 뒤에도 docs_vault 판을 받는다 — 원본 정리(«그대로 두고 나중에»)의 몫으로 넘긴다.

### 6.2 이 장치 설정

이 장치의 원래 작업 폴더 `local.config.yaml` 에 `obsidian` 열쇠가 없다(2026-11-24 읽음 · 값은 옮기지 않는다).
docs_vault 에는 `aas-chain-review` 폴더가 있다 — `-Vault` 로 놓은 것으로 본다(확신도: 추정).
작업 단계는 시험용 보관함(세션 임시 폴더)에만 놓는다.

### 6.3 docs_vault 와 겹치는 자리 — 물음 1 의 결과

- id 를 `tag-peek` 그대로 두면(물음 1 가)) docs_vault 에 놓을 때 그 저장소가 git 으로 추적하는 파일을 덮어쓴다(overwrite).
  - 지금은 같은 객체라 docs_vault `git status` 가 바뀌지 않는다(LF 파일 · `autocrlf=true` — 확신도: 추정 · 작업 단계에서 시험용 사본으로 잰다).
  - 이 저장소 판이 바뀌기 시작하면 docs_vault 에 미커밋이 생긴다 — 그때가 원본 정리의 트리거다.
- id 를 바꾸면(물음 1 나)) 한 보관함에 같은 일을 하는 plugin 둘이 켜질 수 있다 · `main.js` 가 캐시 경로를 `.obsidian/plugins/tag-peek/…` 로 박아 둬(97 · 100 · 101 행) 코드를 고쳐야 한다 — «JS 그대로» 와 부딪힌다.

## 7. 시험

### 7.1 `check_all` 의 시험 고르기 — `.js` · `.css` 를 더한다

`scripts/check_all.py` 245 행 `"obsidian/": (".ts", ".json", ".mjs")` — tag-peek 의 `main.js` · `styles.css` 만 고친 변경에 13단계가 안 돈다.
`(".ts", ".json", ".mjs", ".js", ".css")` 로 한 줄 고친다 — 새 폴더를 들이며 생기는 빈틈이라 이 일이 막는다(형제 plugin 때와 같은 결).
chain-review 의 `main.js` 는 빌드 결과라 git 밖이다(`.gitignore`) — 늘어난 확장자가 그쪽에서 시험을 더 부르지 않는다.

### 7.2 시험 고리 — `tests/test_tag_peek_plugin.py`(새)

| 갈래 | 무엇을 재나 |
|---|---|
| 꼴 | `manifest.json` 의 `id`(물음 1) · `isDesktopOnly: false` · `versions.json` 이 `manifest` 의 판을 갖는다 |
| 적재 | `node --check main.js` 가 통과한다 |
| 해석기 | `node tools/logic_check.js --plugin <main.js> --root <fixture>` 가 0 으로 끝난다 |
| Node | 없거나 낮으면 까닭을 적고 건너뛴다 — 회귀를 깨지 않는다 |

**해석기 갈래의 `--root` 는 fixture 다 — 이 저장소를 통째로 주면 지금 깬다**(2026-11-24 · docs_vault 원본의 `logic_check.js` 를 이 작업 폴더에 읽기만으로 돌림 · node 22.23.4).

| `--root` | 결과 | 까닭 |
|---|---|---|
| 저장소 루트 | 실패 1 · 통과 67 | 번호 충돌 3 — `tests/fixtures/surface_it31/` 이 `OCD` 의 닻을 일부러 베꼈다 |
| `documents/` | 실패 2 · 통과 66 | 닻 없는 참조 2,660 — 작업 원칙 닻이 `profiles/workspace/CLAUDE.template.md`(`documents/` 밖)에 있다 |

- 결과: `logic_check.js` 는 docs_vault 의 `0.Project_Documents`(여러 저장소를 모은 자리)에 맞춰져 있다 — 고치지 않고 fixture 를 준다.
- fixture 의 꼴(작은 보관함 하나 · 이 저장소 문서에서 뽑을지)은 설계 층에서 정한다.
- 확신도: 작은 fixture 에서 `logic_check.js` 의 절대 기준(예: «한 회가 60ms 미만» · «닻 없는 참조가 거의 없다»)이 다 서는지는 아직 재지 않았다.

### 7.3 손으로 한 번 — 작업 단계 끝에

시험용 보관함(세션 임시 폴더에 새로 만든 빈 보관함)에 `-WhatIf` 를 본 뒤 놓는다.
사람이 그 보관함을 Obsidian 으로 열어 참조 팝업 · 이동 · Tag 그래프를 본다 — 작업자 AI 세션은 사람의 보관함 `.obsidian/` 에 쓰지 않는다.
확신도: 화면은 기계가 재지 않는다 — 사람의 한 번이 이 갈래의 검증이다.

## 8. 계획 점검 물음 둘([doc-work §1.5]<!--r402430726297-->)

- **바꾸는 진입점 · 명령을 설명하는 안내서가 있나** — 있다: [install §5]<!--r397175342639--> · `local.config.example.yaml` 의 `obsidian` 주석 · 스크립트 도움말 · [DD-SK-13]<!--r437301324414--> 배포 항목. 넷 다 «변경 대상» 에 들었다.
  - 놓친 것 하나(2026-11-24 요구 층): `Guide/invocation_map.md` 의 운용 `OC-0034` 행 — 진입점 표라 새 수단이 들면 고친다. 신선도 검사가 `Traceability.md` 를 근거로 짚어 찾았다 · «변경 대상» 에 더했다.
  - 근거: `deploy_obsidian_plugin` · `aas-chain-review` 를 저장소 전체에서 `grep` 했다(2026-11-24) — 나머지는 박제(`Works` · 완료 기록 · Phase · `Analysis`)라 고치지 않는다.
- **바꾸는 함수를 바꿔 끼우는(mock) 시험이 있나** — `tests/test_powershell_help.py` 가 배포 스크립트의 도움말을 읽는다(26 행 목록) · 배포 스크립트를 실행하거나 바꿔 끼우는 시험은 없다 · `TEST_DIRS` 를 이름으로 부르는 시험은 작업 단계에서 다시 본다.

## 9. 차례와 멈춤

| 멈춤 | 고치는 것 | 승인 |
|---|---|---|
| **«Q-522 계획 멈춤»**(지금) | 이 계획서 · 진척 · 결과 보고 골격 | 사람 |
| «Q-522 운용 승인» | (2026-11-24 운용 층을 엶 — «결정» 절) `OCD` §2 «운용 환경» 소절 · `OC-0034` 전제 한 줄 · `OCD` 변경이력 · 그것을 받게 맞춘 `SR-234` | 사람 |
| «Q-522 SyRS 승인» | `SyRS` 조각 · 원천 표 · 변경이력 · [Traceability §4.1]<!--r439845527745--> | 사람 |
| «Q-522 SDD 승인» | 새 설계 조각 · 조각 표 · [DD-SK-13]<!--r437301324414--> 배포 항목 · 변경이력 둘 · [Traceability §4.2]<!--r770347958625--> | 사람 |
| «Q-522 시험 계획 승인» | 물음 3 이 나) 이고 `Integration_Test` 를 열 때만 | 사람 |
| «Q-522 작업 멈춤» | plugin 파일 여섯 · 배포 스크립트 · 설정 예시 · 시험 · `check_all` 한 줄 · 안내서 · Feature 와 Phase | 사람 |
| 들이기 | 완료 기록 · `Q-522` 칸 닫기 · `sync_all` · `land` | 조정자의 «들이기 단계 시작» |

- 사슬 층은 «작업 단계 시작»(조정자가 장부의 `schedule` · `open-branch` 를 연 뒤) 다음에 쓴다.
- 멈춤마다 턴 안에서 표면 검토를 직접 돌린 «뒤» 보고한다(`python scripts/check_surface.py --root . --file <고친 문서>` · 설계 [DD-SK-11]<!--r341076145645-->).
- 층의 승인 커밋은 그 층 사람의 승인 뒤에 한다 — 사슬 문서만 떼어 커밋하지 않는다(작업 원칙 [WP-3.11]<!--r251911173712-->).

## 10. 장부에서 받을 번호 — 종류와 수(예측 · 아직 받지 않는다)

| 종류 | 수 | 비고 |
|---|---:|---|
| 대기열 | 0 | `Q-522` 가 있다 |
| 시나리오 `OC` | 0 | `OC-0034` 를 받는다(물음 3 나) 여도 고칠 뿐이다) |
| 요구 `SR` | 1 | |
| 설계 항목 | 1 | 물음 4 가) 면 `DD-TT` · 나) 면 `DD-SK` |
| 시험 항목 `IT` | 0 | 물음 3 |
| Phase | 1 | 새 Feature `tag_tool/tag_peek`(물음 5) |
| 완료 차수 | 1 | 들이기 단계 |

## 11. 판

**안 올림(추정).**
규격(`documents/documentation_system/`)과 검사기(`check_docs` · hook)를 고치지 않는다.
`check_all` 의 시험 고르기 한 줄은 이 저장소의 회귀를 언제 돌릴지만 바꾼다 — 따르는 저장소의 검사 결과가 달라지지 않는다.
새 plugin · 배포 스크립트 변경 · 새 시험은 따르는 저장소에서 새로 우는 검사나 규격 밖이 되는 표기를 만들지 않는다.
확신도: 형제 plugin(`chain_review_app` 7 절 «안 올림»)과 같은 결로 판정했다 — 작업 단계 끝에 다시 본다.

## 12. 물음 — 사람이 정한다(권고 먼저)

**답의 예**: «Q-522 계획 멈춤 — id 그대로 · DESIGN.md 들임 · 운용 안 고침 · 설계 050 · 새 Feature»(다섯 물음 모두 권고안) — 표지(«가)» · «나)»)만으로 답을 청하지 않는다: 2026-11-24 사람이 «"가)"는 무엇을 의미 하는가?» 로 되물었다.

**물음 1. plugin id**

- **가) 권고 — `tag-peek` 그대로.**
  - 근거: `main.js` 가 캐시 · 자가 진단 경로를 `.obsidian/plugins/tag-peek/…` 로 박아 둔다(97 · 100 · 101 행) — id 를 바꾸면 코드를 고쳐야 해 «JS 그대로» 와 부딪힌다.
  - 근거: 보관함의 지금 설정(`data.json`)이 그대로 이어진다. (처음 적은 «휴대폰에 닿은 폴더» 는 확인하지 않은 쓰임이라 뺐다 — «결정» 절 2026-11-24 휴대폰.)
  - 결과: docs_vault 에 놓으면 그 저장소의 추적 파일을 덮어쓴다 — 지금은 같은 객체라 차이가 없다(6.3 절).
- 나) `aas-tag-peek`(형제의 `aas-` 앞머리) — 코드 세 줄을 고친다 · 한 보관함에 둘이 켜질 수 있다.

**물음 2. `DESIGN.md` 를 들이나**

- **가) 권고 — 같은 객체로 들인다(박제로).**
  - 근거: 설계의 실측(참조 형태별 건수 · 해석 비율)과 함정 기록이 거기만 있다 — 설계 항목은 규범만 담는다([doc-sdd §0]<!--r164541692029-->).
  - 결과: 441 행의 장치 경로 한 줄이 공개본에 실린다(4.2 절) — 개인 정보는 아니다.
- 나) 들이지 않는다 — docs_vault 에 남기고 설계 항목만 세운다 · 실측 근거는 docs_vault 를 가리킨다.

**물음 3. 운용 · 시험 계획 층을 고치나**

- **가) 권고 — 둘 다 고치지 않는다** — `OC-0034` 가 흐름을 이미 담는다(5.1 절) · 검증은 시험 고리가 되풀이한다(5.4 절).
- 나) `OC-0034` 의 «어긋날 때» 에 터치 화면 한 줄을 더한다(멈춤 «Q-522 운용 승인» 이 선다) · 시험 계획은 그대로.

**물음 4. 새 설계 항목의 자리**

- **가) 권고 — Tag 도구 설계 `050_SDD_tag_tool`(`DD-TT`)** — Tag 를 읽어 푸는 도구의 자리다(5.3 절).
- 나) 스킬 층 설계 `030_SDD_skills`(`DD-SK`) — 형제 plugin 곁.

**물음 5. 구현 자리**

- **가) 권고 — 새 Feature `tag_tool/tag_peek` 에 Phase 하나**(5.5 절).
- 나) Feature `skills/doc_procedure` 의 Phase 하나 — 형제 plugin 과 같은 자리.

## 13. 위험 · 되돌리기

| 위험 | 대응 |
|---|---|
| 들인 파일이 원본과 다르다(줄 끝 변환) | 4.1 절 — git 객체로 견주고 그 출력을 진척에 남긴다 |
| 배포가 사람의 설정 · 캐시를 덮어쓴다 | 놓는 파일을 셋으로 묶고 `data.json` · `index-cache.json` 을 이름으로 피한다 · `-WhatIf` 로 먼저 본다 |
| docs_vault 에 놓아 그 저장소에 미커밋이 생긴다 | 6.3 절 — 원본 정리의 트리거로 사람에게 알린다 · 작업자 AI 세션은 docs_vault 에 놓지 않는다 |
| 작은 fixture 에서 `logic_check.js` 기준이 안 선다 | 설계 층에서 fixture 꼴을 정할 때 재 본다 — 안 서면 그 갈래를 고르는 일을 사람에게 올린다 |

**되돌리기**: 새 파일 여섯과 새 시험을 지우고 배포 스크립트 · `check_all.py` 한 줄을 되돌리면 이 일 전과 같다 — docs_vault 원본은 손대지 않으므로 그쪽 사용은 그대로 남는다.

## 결정

**«Q-522 계획 멈춤» — 사람이 이 작업자 AI 세션 창에서 직접 답했다(2026-11-24).**

- 원문: «너가 실수를 했으면 실수를 했다고 정직하게 얘기 할 것. 가)안으로 진행할 것.»
- 그 앞의 물음(원문): «너가 «Q-522 계획 멈춤 — 물음 1 ~ 5 모두 가) 를 추천 했는데,  "가)"는 무엇을 의미 하는가?» — 작업자 AI 세션이 다섯 «가)» 의 내용을 표로 풀어 답한 뒤에 받은 답이다.
- 읽은 것(작업 원칙 [WP-34]<!--r605497362601-->): 물음 1 ~ 5 모두 가) — id `tag-peek` 그대로 · `DESIGN.md` 를 같은 객체로 들임 · 운용 · 시험 계획 층 안 고침 · 설계 `050_SDD_tag_tool`(`DD-TT`) · 새 Feature `tag_tool/tag_peek`.
- 결과: «고칠 안만» 행의 물음 2 나) · 3 나) · 4 나) 갈래는 쓰지 않는다 · 멈춤 «Q-522 운용 승인» · «Q-522 시험 계획 승인» 은 서지 않는다.
**2026-11-24 «Q-522 SDD 보완 승인» — 사람(조정자 창 · 조정자 전달).**

- 계기: 작업 단계에서 `logic_check.js` 의 고정 기준(edge 1,000 초과 · 형태 4 참조 100 초과 등)이 «작은 보관함 fixture» 로는 서지 않음을 찾고 멈췄다 · `tests/` 만 뺀 저장소 문서 사본에서 68 항목 통과 · 종료 코드 0 · 약 6초(`DESIGN.md` 를 넣어도 같다).
- 사람의 원문: «보완 승인» — 조정자 물음 «시험 문장을 위 꼴로 고치는 «Q-522 SDD 보완 승인 — 시험 루트를 ‹tests/ 를 뺀 저장소 문서 사본› 으로» 를 승인하실지 …» 의 답.
- 결과: `DD-TT-14` 의 시험 문장을 승인된 꼴로 고쳤다(«왜» 를 같은 결로) · 문장 꼴까지 정한 승인이라 다시 멈추지 않고 구현을 잇는다.

**2026-11-24 «Q-522 SDD 승인» — 사람(조정자 창 · 조정자 전달).**

- 사람의 원문: «SDD 승인» — 조정자 물음 «설계 층을 «Q-522 SDD 승인 — DD-TT-14 · DD-SK-13 배포 항목(Node 없으면 Tag Peek 만 놓기) 지금 문장 그대로» 로 승인하실지 …» 의 답.
- 결과: 미커밋 설계 층 전체를 그대로 커밋한다(push 는 들이기 단계) · 작업 단계로 넘어간다 · 실제 배포와 화면 확인은 사람 몫(작업자는 `-WhatIf` 까지).

**2026-11-24 설계 층 물음 1 — Node 가 없는 장치(조정자 전달) · 두 번 정했다.**

- 첫 원문: «Node 없으면 멈추기» — 작업자 AI 세션의 물음(권고 «짓는 plugin 만 건너뛰고 Tag Peek 은 놓기» · 다른 길 «지금처럼 아무것도 놓지 않고 멈추기»)에 대한 답.
  결과: [DD-SK-13]<!--r437301324414--> 배포 항목을 «Node 가 없으면 어느 플러그인도 놓지 않고 그 까닭을 알리며 멈춘다» 로 고쳤다(미커밋) · 조정 쪽 읽기 — 설계 층 승인이 아니다.
- 번복 원문: «결정 번복하고자 함.» → 조정자 물음 «어느 결정을 번복하시나요?» 의 답 «Node 갈래 → Tag Peek 만 놓기».
  결과: 첫 원문의 반영을 되돌려 배포 항목을 «Node 가 없어 지을 수 없으면 짓는 플러그인만 건너뛰고 그 까닭을 알리며, 짓지 않는 플러그인은 그대로 놓는다» 로 두었다 — 이 갈래의 출처는 이제 사람의 결정이다 · `DD-TT-14` 는 그대로 · 6 절 표의 Node 행을 맞췄다 · «Q-522 SDD 승인» 에서 다시 멈춘다.

**2026-11-24 «Q-522 운용 승인» · «Q-522 SyRS 승인» — 사람(조정자 창 · 조정자 전달).**

- 사람의 원문: «둘 승인 · SR-217 따로» → 조정자가 멈춤 이름으로 되물은 확인 ««둘 승인 · SR-217 따로» 를 이렇게 읽었습니다: «Q-522 운용 승인 — OCD §2 운용 환경 소절과 OC-0034 전제 한 줄 그대로» + «Q-522 SyRS 승인 — SR-234 지금 문장 그대로(편집기의 보관함 · 휴대폰 없음 · 공개본 포함)» + SR-217 은 이번에 고치지 않고 대기열 후보로. … 맞습니까?» 에 «맞음 — 운용·SyRS 승인».
- 결과: 운용 · 요구 층을 커밋한다(push 는 들이기 단계) · 운용 [OC-0041]<!--r300445387112-->(조정자 AI 세션이 여러 저장소의 일을 나눠 맡긴다 — 흐름 7 에 요구 [SR-217]<!--r437315466820--> 가 이어져 있다)과 `SR-217` 은 고치지 않고 아래 «대기열 후보» 로 둔다.

**대기열 후보 — 등록은 들이기 단계(`Project_Task.md`)**

- 무엇: 운용 `OC-0041` 흐름 7 과 요구 `SR-217` 이 `OCD` 의 운용 환경 소절([운용환경](../../OCD/000_OCD_ai_agent_skills.md)<!--r125139101341-->)을 가리키게 한다.
- 지금 무엇이 깨지나: 검토 화면도 같은 편집기 환경에 기대는데 `OC-0041` · `SR-217` 이 그 환경을 가리키지 않아, 운용 · 요구 층에서는 «어느 편집기 안에서 보나» 가 비고 그 이름이 설계 [DD-SK-13]<!--r437301324414-->(«Obsidian 데스크톱 플러그인»)에서 처음 나온다 — 낱말이 근거 없이 새어 들지는 않았다(`SR-217` 검증은 «보관함» 을 쓰지 않는다 · 2026-11-24 읽음).
- 트리거: 사람이 열 때 · 또는 `OC-0041` · `SR-217` 을 다음에 고칠 때.
- 정한 것: 사람 «SR-217 따로»(2026-11-24).

**2026-11-24 운용 층을 연다 — «OCD 에 (예, Obsidian)»(조정자 전달).**

- 사람의 물음(조정자 창): «이 plugin은 obsidian 용임. 이 내용이 운영개념부터 SyRS까지 어는부분에서 기술되어 있나?» — 조정자 확인: `OCD` · `SyRS` 본문 어디에도 Obsidian 이 없었다 · `SR-234` 검증의 «보관함» 은 근거 없이 새어 든 낱말이었다.
- 사람의 원문: «OCD 에 (예, Obsidian)» — 조정자 권고 «OCD 에 ‹사람은 문서를 편집기(예, Obsidian)의 보관함으로 읽는다› 는 운용 환경을 한 곳에만 적는다. 요구는 지금처럼 수단 없이 두고 이 줄을 받는다.» 를 고른 답.
- 결과: 물음 3 가)(운용 · 시험 계획 층 안 고침)를 운용 층에 한해 바꾼다 — 시험 계획 층은 그대로 안 고친다 · 멈춤 «Q-522 운용 승인» 이 선다 · «Q-522 SyRS 승인» 은 그 뒤로.
- 자리 판정(작업자 AI 세션 · `doc-ocd` skill 의 «세 갈래 판정» 과 «절 구성» 표의 «전제 · 제약»): 흐름이 아니라 시나리오들이 기대는 전제라 새 `OC` 번호를 두지 않고 `OCD` §2 «운용 범위와 제약» 에 소절 «운용 환경» 을 둔다 · `OC-0034` 는 전제 한 줄로 그 소절을 가리킨다 · 형제 plugin 의 운용 [OC-0041]<!--r300445387112--> · 요구 [SR-217]<!--r437315466820--> 는 이번에 고치지 않는다(사람에게 물음).

**2026-11-24 휴대폰 — «Q-522 SyRS 승인» 전에 사람이 정했다(조정자 전달).**

- 사람의 물음(이 창): «"휴대폰에서도 간다" 는 요구는 어디서 나온 것인가?»
- 사람의 원문(조정자 창): «휴대폰 빼기로 결정 함. 단 휴대폰 이라는 말이 어디서 유래한 것인지 원인을 분석하고자 함. 분석전에 어떤한 동작도 하지 말것.» → 분석 뒤 «휴대폰 빼기 전달».
- 유래(조정 쪽 분석 · 작업자 AI 세션 확인): 2026-11-23 옛 조정자 AI 세션이 manifest 의 `isDesktopOnly: false` 를 «모바일에서 돈다» 로 읽어 대기열 칸의 «합치지 않는 까닭» 첫째로 올렸다 → 2026-11-24 지시서가 그 풀이를 «JS 그대로» 곁에 표지 없이 붙였다 → 작업자 AI 세션이 그것을 사람의 결정의 근거로 읽고 요구 문장과 이 계획 5.2 · 12 절에 올렸다. 사람은 휴대폰 쓰임을 말한 적이 없다.
- 결과: `SR-234` 에서 휴대폰 문장 · 휴대폰 검증 줄 · «왜» 의 휴대폰 줄 · 제목 끝을 뺐다 · «JS 그대로» 는 TS 로 옮기지 않는다는 결정으로만 읽는다 · 휴대폰에서 실릴 수 있다는 것은 요구에 적지 않는다(필요하면 설계 층에 코드의 성질로만) · `Project_Task.md` 칸의 문구는 들이기 단계에서 고친다.

**2026-11-24 계획 멈춤**

- 인정한 실수: 12 절 답의 예를 표지만으로 적었다([출력 스타일 §5]<!--r319000880698--> · 작업 원칙 [WP-29]<!--r890902799592-->) — 같은 날 답의 예를 내용으로 고쳤다.

## 결과

- 완료 810차 — 운용 «운용 환경» 소절 · 요구 `SR-234` · 설계 `DD-TT-14` · `DD-SK-13` 배포 항목 · 구현(6 파일 객체 같음 6/6 · 배포 스크립트 · 시험) — 계획대로 되지 않은 것은 [결과 보고](walkthrough.md)<!--r143019131306--> 1 절.
- 판: **안 올림** — 11 절 예측대로(규격 · 검사기 판정을 고치지 않았다 · `check_all` 의 시험 고르기 한 줄은 이 저장소 회귀의 때만 바꾼다 · 들이기 때 `doc-edition` 기준으로 다시 판정).
- 받은 경고(조정 쪽 판단): `D19` +1 · `R3` +9 — 기준선 파일은 고치지 않았다(`--update-baseline` 이 무관한 `W5` · `W6` 까지 굳혀서) · 사유는 완료 항목과 진척.

## 변경이력

- **2026-11-24 (5차)** — 닫았다 — «결과» · `status: closed`(Claude Opus 5.5).

- **2026-11-24 (4차)** — 운용 층을 엶(«결정» 절) — «변경 대상» 에 `OCD` 세 파일 · 9 절 «Q-522 운용 승인» 행.

- **2026-11-24 (3차)** — 요구 층: 받은 번호 · 멈춤 이름(«Q-522 SyRS 승인» · «Q-522 SDD 승인») · `Guide/invocation_map.md` 를 «변경 대상» 에 · 휴대폰 결정(«결정» 절)에 따라 2 절 «JS 그대로» 풀이 · 5.2 초안 · 6.1 · 12 절 물음 1 근거를 고치고 `Project_Task.md` 칸 문구 고침을 들이기 몫에 더함.

- **2026-11-24 (2차)** — «Q-522 계획 멈춤» 사람 승인 «가)안으로 진행할 것» 을 «결정» 에 적음 · 12 절 답의 예를 표지 대신 내용으로 고침.

- **2026-11-24** — 착수 · 계획 단계(Claude Opus 5.5 · 작업자 AI 세션 `aas-worker-20261124`). 멈춤 «Q-522 계획 멈춤».

## 용어 요약표

| 용어 | 쉬운 설명 |
|---|---|
| 형제 plugin | 같은 저장소 `obsidian/` 아래 나란히 있는 다른 plugin — 합치지 않고 따로 켠다 |
| tag-peek | 읽기 화면에서 Tag 표기(숨은 번호)를 가리키면 그 절을 팝업으로 보이고 누르면 그리로 가는 Obsidian plugin |
| 보관함(vault) | Obsidian 이 여는 폴더 — plugin 은 그 안 `.obsidian/plugins/<id>/` 에 놓인다 |
| `isDesktopOnly` | plugin manifest 의 칸 — `true` 면 휴대폰 Obsidian 이 싣지 않는다 |
| git 객체(blob) | git 이 저장한 파일 내용 그대로 — 줄 끝 변환 «전» 의 내용이라 저장소끼리 견줄 수 있다 |
| 줄 끝(CRLF · LF) | 줄을 끝내는 글자 — Windows 는 CR+LF, git 저장소는 대개 LF 로 둔다 |
| fixture | 시험이 쓰려고 만들어 둔 작은 입력 자료 |
| 시험 고르기(`TEST_DIRS`) | `check_all` 이 어느 파일이 바뀌면 회귀 시험을 돌릴지 정한 표 |
| 박제 | 한 번 쓰면 고치지 않는 문서 — 그때의 사실이다 |
| 덮어쓰다(overwrite) | 있던 파일을 새 내용으로 바꿔 쓰는 것 |
