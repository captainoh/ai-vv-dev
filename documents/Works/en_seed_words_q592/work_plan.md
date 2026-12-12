---
type: work_plan
updated: 2026-12-12
status: closed
tag: t661898296302
---

# 심는 도구가 en 루트에 한국어 표 머리 · 절 이름을 남긴다 `Q-592` — 계획

> **닫았다(2026-12-12)** — 사람의 원문 «Q-592 계획 승인 — 모두 권고대로» · «SDD 승인 · 낱말 권고대로» · «권고대로 승인» · «Q-592 SDD 재승인» · «Q-592 판 올림 (가)» — 판 `v8.343` · 완료 [882차](../../Project_Task/completed_871_900/entry_2026-12-12_q592_en_seed_words.md)<!--r917197921722--> · 결과는 [walkthrough](walkthrough.md)<!--r309010869472--> 가 갖는다.

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **대기열** | `Q-592` — 착수 때(2026-12-12) 예정 행을 지우고 닻을 이 문서 1 절 제목으로 옮겼다 · 등록 때의 행 전문은 커밋 `c9dc6a9c7` 의 `documents/Project_Task.md` 가 갖는다 |
| **이 걸음** | 작업 단계 — 설계 층 → 멈춤 «Q-592 SDD 멈춤»(커밋하지 않고 보고) |
| **승인** | 2026-12-12 · 사람의 원문 «Q-592 계획 승인 — 모두 권고대로»(조정자 전달) — 물음 1 설계만 · 2 (가) 진입 문서 표 머리 여섯 + 절 «판단» · 3 `gen_work_task_index` 넣음 · 4 `gen_code_map_index` 는 이 묶음 밖 · 새 대기열 한 행 · 5 영어 낱말은 «Q-592 SDD 멈춤» 에서(조정 쪽 읽기) |
| **변경 대상** | 계획 단계 — `documents/Works/en_seed_words_q592/work_plan.md` · `documents/Works/en_seed_words_q592/work_task.md` · `documents/Works/en_seed_words_q592/walkthrough.md` · `documents/Project_Task.md`(«진행 중» 한 줄 · 예정 행 지움).<br>작업 단계(2026-12-12 승인 — 물음 2 (가) · 3 넣음 · 4 밖) — `scripts/struct_vocab/ko.json` · `scripts/struct_vocab/en.json` · `scripts/struct_words.py` · `scripts/gen_work_task_index.py` · 시험 `tests/test_struct_words.py` · `tests/test_seed_language.py` · `tests/test_seed_output.py` · `tests/test_gen_work_task_next.py` · 설계 `documents/SDD/020_SDD_rule_monitoring/220_structural_words.md`(`DD-RM-91`) · `documents/SDD/020_SDD_rule_monitoring/CHANGELOG.md` · Phase 둘 `documents/Implementation/documentation_system/seed_tool/feature_task/phase_22.md` · `documents/Implementation/documentation_system/doc_rules/feature_task/phase_218.md` 과 그 진입점 색인 `documents/Implementation/documentation_system/seed_tool/feature_task.md` · `documents/Implementation/documentation_system/doc_rules/feature_task.md` · `documents/.doc_provenance.json`(쌍마다 판정 뒤 하나씩).<br>들이기 단계 — `documents/Project_Task.md`(«진행 중» 줄 지움 · 물음 4 의 새 대기열 행 `Q-593`) · 완료 항목 하나 · `documents/Project_Task/completed_871_900/entry_2026-12-11_q590_en_generator_words.md`(`Q-592` 닻을 가리키는 곳 — 닫기에서 그 닻이 완료 항목 파일 닻이 되면 `--sync-refs` 가 경로를 붙인다 · 2026-12-12 `--context` 조회 1 파일) · 생성물(`documents/Works/README.md` 색인 · Tag 사전 두 벌 · 완료 색인).<br>계획 밖 승인(2026-12-12 · 사람의 원문 «권고대로 승인» · 조정자 전달 — 회귀 시험이 심는 도구의 예정 표 머리 찾기를 잡음) — `scripts/seed_docs.py` · `documents/Guide/system_internals/043_generator_deep_dive.md` · `documents/Implementation/documentation_system/doc_rules/feature_plan.md` · `documents/Implementation/documentation_system/seed_tool/feature_plan.md` · `documents/Project_Task.md`(«진행 중» 줄의 상태 칸 · Phase 링크) · 새 파일 닻(`gen_tags --plant-anchors` — Works 셋 · Phase 둘 · Tag 사전 두 벌 재생성) · 신선도 쌍 판정만 `documents/SDD/040_SDD_documentation_system/031_seed.md`.<br>판 올림(2026-12-12 · 사람의 원문 «Q-592 판 올림 (가)» · 조정자 전달 — `v8.343` · `STEP_SINCE` 에 적지 않는다) — `documents/documentation_system/Changelog/change_log_2026-12-12_v8.343_seed_doc_language.md` · `.doccheck.json`(`doc_system_version`) · `documents/documentation_system/CHANGELOG.md`(색인) · `documents/documentation_system/migration_table.md`(줄 · 칸) · Tag 사전 두 벌 |
| **제공 · 필요** | 제공 — 구조 낱말표의 표 머리 갈래 이름(`table_head.queue_running.*` · `table_head.queue_planned.*` · `table_head.doc_map_find.*` · `table_head.doc_map_ssot.*` · `table_head.declaration_market.*` · `table_head.declaration_scenario.*` · 물음 3 이면 `table_head.phase_index.*`) · 절 이름 `section.judgement` · 필요 — `struct_words.localize` · `struct_words.TABLE_HEADS` · `struct_words.table_heads`(이미 있다 · 880차) |
| **사슬 층** | 설계(`SDD`) 한 층 — `DD-RM-91` 의 «심기만 하는 낱말» 행을 넓힌다(3 절) · 요구 · 운용 · 시험 계획은 고치지 않는다(권고 · 9 절 물음 1) |
| **사슬 항목** | 고치는 것 `DD-RM-91` · 신설 없음 |
| **판 올림 예측** | 올림 쪽(물음 3 «넣는다» 로 승인) — 아래 판정 그대로 · 물음 3 이 «넣는다» 면 올림 — 문서 언어가 en 인 project 에서 Phase 색인 대조(`check_all` 5단계)가 생성기를 다시 돌리기 전까지 운다 · «뺀다» 면 안 올림 — 심는 출력만 바뀐다 · 확신도: 추정이다(6 절) · 닫기 판정은 `v8.343`(사람의 원문 «Q-592 판 올림 (가)» · [결과 보고](walkthrough.md)<!--r309010869472--> 1.5) |
| **검사 무게** | 보통 — 구조 낱말 모듈 · 심는 시험 셋(+ Phase 색인 시험 하나) · 설계 문서 하나 · `check_all` 13단계(회귀 시험)가 돈다 |
| **필요한 번호** | 도구로 받음(2026-12-12 · 장부는 병렬 가지에만 준다 — 조정자 지시 고침) — `Phase-documentation_system.seed_tool-22`(`gen_work_task_index.py --next`) · `Phase-documentation_system.doc_rules-218`(같은 명령 · 생성기의 Feature 를 고른 근거는 4 절 아래) · 새 대기열 `Q-593`(`gen_tags.py --next-queue` · 발급 최대 `Q-592` — 등록은 들이기 때 · 닫은 뒤 다시 확인) · 완료 차수 1(들이기 때) · 요구 · 시나리오 · 설계 항목 · 시험 항목 신설 0 |
| **겹침** | 없다 — 이 묶음 혼자다(2026-12-12 조정자 지시 · 판 따라가기는 이 묶음 뒤) |
| **작업 폴더** | 떼어 낸 작업 폴더 `<data>\0.spec_worktrees\aas-worker-20261212` · 가지 `aas-worker-20261212` · 바탕 `c9dc6a9c7`(원래 작업 폴더 `main` = `origin/main` · 판 `v8.342`) · 병렬 가지가 아니다 |
| **자리 판정** | `doc-place` 1-b단계 «이 작업으로 종료되나» — 종료된다(심는 도구의 낱말 몇을 고치고 끝난다) → `Works/<issue>/` |
| **진척** | [work_task.md](work_task.md)<!--r956066003531--> · 결과는 [walkthrough](walkthrough.md)<!--r309010869472--> |
| **작성** | 2026-12-12 · Claude Opus 5.5(작업자 AI 세션 · 떼어 낸 작업 폴더 `aas-worker-20261212`) |

---

## 1. 대기열 `Q-592` — 무엇을 바라나

**대기열 행의 요지**(행 전문은 커밋 `c9dc6a9c7` 의 `documents/Project_Task.md`):

- 심는 도구가 en 루트에 남기는 한국어 표 머리 — `Project_Task.md` 의 «작업 · 상태 · 링크» · «번호 · 목적 · 차단 요소» 등 — 와 `Traceability.md` 절 이름 «판단» 을 문서 언어로 심는다.
- 생성기가 쓰는 표 머리는 880차(`Q-590`)가 문서 언어로 바꿨다 — 이번은 «심는 도구의 잔재» 다.
- 트리거: en project 를 실제로 심어 쓰는 장치가 생길 때 · 또는 `seed_docs` 를 다른 일로 고칠 때(사건 트리거).
- 근거: [880차 계획서](../en_generator_words_q590/work_plan.md)<!--r601331370697--> 9 절 물음 4 — «항목» 처럼 여러 표가 나눠 갖는 낱말은 880차의 `table_head.*` 갈래 꼴이 필요하다.

**사람의 원문**(2026-12-12 · 조정자 전달): «Q-592 먼저» · «Q-592 셋 모두 권고대로».
조정 쪽 읽기(사람의 원문이 아니다): «Q-592 worktree 승인 · Q-592 위임 없음 · 따라가기 Q-592 뒤».

**목적이 살아 있나** — 살아 있다 · 약하다.

- 트리거 둘은 아직 서지 않았다 — en project 를 실제로 심어 쓰는 장치가 없고, `seed_docs` 를 고치는 다른 일도 없다.
  사람이 그것을 알고 «Q-592 먼저» 로 연 것으로 읽는다(조정 쪽 전달 · 사람의 원문은 위).
- 지금 깨지는 것은 겉모습뿐이다 — 2 절의 낱말은 검사도 생성기도 읽지 않는다(2.2).
  en 으로 심은 project 의 진입 문서가 영어 머리글 표 바로 아래에서 한국어 표 머리로 이어진다.
- 그 사이 방안은 섰다 — 880차가 «행 전체가 맞을 때만» 바꾸는 표 머리 갈래(`struct_words.TABLE_HEADS` · `_localize_table_head`)를 만들었다.
  심는 도구는 모든 문서를 `struct_words.localize` 에 통과시키므로, 새 갈래 이름만 더하면 심는 쪽은 코드 한 줄 없이 바뀐다(2.3 · 확신도: 코드로 읽었다 · 작업 단계 시험이 확인한다).

## 2. 재현 — 지금 무엇이 남았나

스크래치 폴더에 `.doccheck.json`(`doc_language` 를 `en` · 대조로 `ko`)을 두고 `seed_docs.py --type <유형> --project-name demo` 로 세 유형을 심었다.
제품형에는 `--add-feature sync` 로 Feature 하나를 더 열고 `gen_work_task_index.py` 를 돌렸다(2026-12-12 · 바탕 `c9dc6a9c7`).

**세는 규칙** — `.md` 파일에서 frontmatter · 코드 펜스를 빼고, 한글이 든 줄 가운데 «`#` 로 시작하는 줄»(제목)과 «다음 줄이 구분 행인 `|` 줄»(표 머리)만 센다.
스크립트는 스크래치(`per_file.py`)에 두었고 결과는 아래 스냅샷이다 — 다시 재면 같은 명령으로 뽑는다.

### 2.1 스냅샷(2026-12-12) — en 씨앗에 남은 한국어 제목 · 표 머리

| 자리 | 한국어로 남은 것 | 성격 |
|---|---|---|
| `Project_Task.md`(제품형 · 도구형) | 표 머리 «작업 · 상태 · 링크»(진행 중) · «번호 · 목적 · `Blocker`»(예정 — «차단 요소» 만 이미 영어 · `label.blocker`) | **대기열 행이 이름 댄 것** |
| `Traceability.md`(세 유형) | 절 «3. 판단» · 이행 선언 표 머리 «시장 요구 · 이 운용들이 이행한다»(4.0) · «시나리오 · 이 요구들이 이행한다»(4.1) — 4.2 표는 이미 영어(`column.declaration.*`) | 절 «판단» 은 행이 이름 댔다 · 표 머리 둘은 «등» |
| `README.md`(세 유형) | 표 머리 «알고 싶은 것 · 볼 곳» · «정보 · 정본» | «등» — 같은 꼴 |
| 부제가 붙은 절 제목 | `README.md` «무엇을 찾으시나요» · «정본(SSOT) 표» · `Traceability.md` «4. 이행 선언 — 어느 상위를 어느 아래가 받나» · «4.0 시장 요구 → 운용» ~ «4.3 그 아래는 표를 두지 않는다» | 제목 «전체» 가 낱말 하나가 아니다 — `localize` 는 줄 전체가 표의 낱말일 때만 바꾼다 · «이행 선언» 은 구조 낱말(`section.declaration`)인데 부제 때문에 한국어로 남는다 |
| Feature 심기(`--add-feature`) | `feature_plan.md` 표 머리 셋(«# · 작업 · 산출물» · «결정 · 사유 · 범위» · «# · 항목 · 통과 기준») · 절 셋(«세부기능 구현 계획» · «구현 중 결정사항» · «검증 방법») · `feature_task.md` Phase 목록 표 머리 «# · Phase · 상태» | 앞 둘은 «등» 의 바깥 테두리 · **Phase 목록 표 머리는 생성기(`gen_work_task_index`)가 쓰고 다시 찾는다** — 2.4 |
| 사슬 골격 본보기(`MRS` · `OCD` · `SyRS` · `SDD` demo) | 표 머리 13(제품형) · 제목 32 | 본문 작성예시 — `doc-language` 가 심은 «뒤» 옮긴다 · 대상 밖(권고) |
| 문서 제목(`# …`) · `change_contract.yaml` 주석 | 각 진입 문서의 제목 · 주석 24줄 | 본문 — 대상 밖(880차 «본문 글» 과 같은 판정) |

**파일별 수**(같은 규칙 · 제목/표 머리): 제품형 — `Project_Task.md` 1/2 · `README.md` 3/2 · `Traceability.md` 7/2 · `Works/README.md` 1/0 · Feature 셋 6/5 · 사슬 골격 32/13.
도구형 — `Project_Task.md` 1/2 · `README.md` 3/2 · `Traceability.md` 7/2 · `OCD` 5/3.
module형 — `README.md` 3/2 · `Traceability.md` 7/2.
ko 씨앗은 대조로 셌다 — 이 수가 «언어를 바꿔도 남는 것» 이 아니라 «원래 한국어» 임을 확인하는 용도다.

### 2.2 누가 이 낱말을 읽나 — 아무도 읽지 않는다

- `grep` 으로 `scripts/*.py` 를 셌다(2026-12-12): «작업 | 상태» · «번호 | 목적» · «알고 싶은 것» · «무엇을 찾으시나요» · «정본(SSOT)» · «이 운용들이» · «이 요구들이» · 절 «판단» 을 찾는 코드가 없다.
  대기열 행은 표 머리가 아니라 첫 칸 꼴(`| [Q-n]<!--t…-->`)로 읽힌다(`number_ledger.queue_items`) · `Traceability.md` 의 생성 구간은 880차의 표 머리 두 꼴로 잘린다(`gen_traceability._span`).
- 그래서 2.1 의 앞 셋은 `DD-RM-91` 의 **«심기만 하는 낱말»** 이다 — 머리글 표의 머리 줄(«항목 · 내용»)과 같은 결이다(876차 `Q-583`).
- **예외 하나** — `feature_task.md` 의 «# · Phase · 상태» 는 생성기가 쓰고 다시 찾는다(2.4).

### 2.3 고치는 길 — 880차 갈래를 그대로 쓴다

- `struct_words.localize` 는 표 머리 행 «전체» 가 `TABLE_HEADS` 의 어떤 표의 한국어 머리와 같을 때만 그 행을 바꾼다(880차).
  그 검사는 열 이름 갈래(`column.*`)보다 «먼저» 돈다 — «번호 · 목적 · 차단 요소» 를 행 전체로 맞추면 `label.blocker` 치환과 부딪히지 않는다.
- 심는 도구는 모든 본보기를 `localize` 에 통과시킨다(`seed_docs.py` 407행 `SW.localize(_walk(…))`) — `seed_docs.py` 는 고치지 않는다(확신도: 코드로 읽었다).
- 절 이름 «판단» — `localize` 는 제목 줄의 번호(`3.`) 뒤 «전체» 가 `section.*` 의 낱말이면 바꾼다 · `section.judgement` 를 더하면 바뀐다.
  `section.*` 전체를 도는 코드는 `localize` 하나뿐이다(`grep` · 2026-12-12) — 검사기가 이 이름을 새로 찾지 않는다.
- **«항목» 의 함정은 880차와 같다** — «# · 항목 · 통과 기준»(Feature 계획) · «항목 · 내용»(머리글 표 · `MRS` 항목 표)처럼 같은 낱말이 여러 표에 온다 · 열 이름 갈래에 두지 않는다.

### 2.4 함께 본 것 — 대기열 행 밖

| 관찰 | 판정 |
|---|---|
| `gen_work_task_index.py` 가 Phase 목록 표 머리 «# · Phase · 상태» 를 글자로 박아(`TABLE_HEAD`) 쓰고, 다시 쓸 때 그 글자로 표를 찾는다 — 880차가 고친 생성기 다섯 밖의 여섯째다 | 물음 3 — **함정이 붙어 있다**: 심는 쪽만 이 머리를 영어로 바꾸면 생성기가 옛 표를 못 찾아 «머리 끝» 에 새 표를 넣는다(두 벌) · 넣으려면 생성기도 880차 꼴(쓰기는 문서 언어 · 찾기는 두 꼴)로 함께 고친다 |
| `gen_code_map_index.py`(«Unit · 주제 · 최신 판 …») 도 표 머리를 글자로 박아 쓰고 찾는다 — 박제 지도(`Analysis/code_map/`)를 둔 project 에서 돈다 · 심는 도구가 심지 않는다 | 물음 4 — 새 대기열 한 행(권고) |
| `gen_changelog_index.py`(«날짜 · 판 · 제목 · 대상») | 규격 저장소의 체계 변경로그 색인이라 해당 없음(876차 · 880차 판정과 같은 결) |

## 3. 사슬 판정

**판정 한 줄 — 이 작업이 끝나면 시스템이 «하는 일» 이 달라지나**([doc-work §1.3]<!--r194771593753-->).
달라진다 — 심는 도구가 en 루트에 심는 낱말이 바뀐다. 다만 «적고 부르는 법» 의 결이다.

| 고침 | 요구 | 설계 |
|---|---|---|
| 진입 문서의 표 머리 · 절 «판단»(아무도 읽지 않는 낱말) | 검사 · 생성기가 읽지 않으니 [SR-231]<!--r558831521414--> · [SR-232]<!--r196314130291--> 의 정의 밖이다 — 876차가 머리글 표 머리 줄을 같은 까닭으로 설계 층에만 두었다(권고 · 물음 1) | `DD-RM-91` «심기만 하는 낱말» 행을 넓힌다 — 지금은 «머리글 표의 머리 줄 하나뿐» 이라 적혀 있다 · 바꾸는 자리에 «`table_head.*` 갈래의 표 머리 행 전체가 맞을 때» 와 «절 이름» 을 더한다 |
| (물음 3) Phase 목록 표 머리 | `SR-231` · `SR-232` 가 받는다 — 생성기가 글자 그대로 찾는 표 열 이름이고 심는 도구가 심는다 · 880차 판정과 같다 | `DD-RM-91` «생성기가 쓰고 다시 찾는 표 머리» 행의 표 목록에 Phase 목록을 더한다 |

**`doc-syrs §0` 을 열고 판정했다** — «상위 요구가 없다» 가 아니라 «`SR-232` · `SR-231` 의 정의 밖이고, 같은 결(심기만 하는 낱말)을 876차가 설계로 받았다» 다.
다른 안은 요구 신설 «심는 도구는 아무 도구도 읽지 않는 구조 꼴(표 머리 · 절 이름)도 문서 언어로 심는다» — 9 절 물음 1. `SR-232` 를 넓히는 안은 두지 않는다(`doc-syrs` «넓히지 않고 신설»).

**멈출 자리** — 설계 층 한 번: «Q-592 SDD 멈춤». 영어 낱말(표 머리 갈래 · `section.judgement`)은 그 멈춤에서 사람이 본다.

## 4. 무엇을 바꾸나

| # | 고침 | 자리 |
|:-:|---|---|
| 1 | 구조 낱말표 두 벌에 이름을 더한다 — `table_head.queue_running.*`(작업 · 상태 · 링크) · `table_head.queue_planned.*`(번호 · 목적 · 차단 요소) · `table_head.doc_map_find.*`(알고 싶은 것 · 볼 곳) · `table_head.doc_map_ssot.*`(정보 · 정본) · `table_head.declaration_market.*`(시장 요구 · 이 운용들이 이행한다) · `table_head.declaration_scenario.*`(시나리오 · 이 요구들이 이행한다) · `section.judgement`(판단) — 영어 낱말은 설계 멈춤에서 | `struct_vocab/*.json` |
| 2 | `TABLE_HEADS` 에 표 여섯의 열 차례를 더한다 — 코드 줄은 그 표뿐이다 | `struct_words.py` |
| 3 | (물음 2 가 «넓힌다» 일 때) 부제 붙은 절 제목 · Feature 계획 골격의 표 머리 · 절 — `localize` 에 «구조 낱말 + ` — ` + 부제» 꼴을 받는 갈래를 더하고 이름을 더한다 | `struct_words.py` · `struct_vocab/*.json` |
| 4 | (물음 3 이 «넣는다» 일 때) `table_head.phase_index.*`(# · Phase · 상태) · `gen_work_task_index` 가 문서 언어로 쓰고 두 꼴을 받는다 — `TABLE_HEAD` 상수는 한국어 꼴로 남긴다(880차 `HEAD_STAGE` 와 같은 꼴) | `struct_vocab/*.json` · `struct_words.py` · `gen_work_task_index.py` |
| 5 | 설계 — `DD-RM-91` «심기만 하는 낱말» 행(물음 3 이면 «생성기가 쓰고 다시 찾는 표 머리» 행도) | `220_structural_words.md` · `CHANGELOG.md` |

**`gen_work_task_index` 의 Phase 를 `doc_rules` 에 두는 근거**(2026-12-12 · 정본을 읽고 골랐다):

- 이 생성기는 규격 `v8.38`(커밋 `9c7036c38`)이 Phase 색인을 «생성물» 로 정하면서 함께 났다 — 규칙(`체계 §4.13.3`)의 도구다.
- 생성기 «자신의 동작» 을 바꾼 Phase 는 `doc_rules` 에 있다 — Phase 136(제목의 열쇠를 뗀다) · Phase 175(`--next`) · Phase 170(갱신일 공통 함수).
- `doc_checker` 의 Phase(59 · 63 · 90 · 95 · 259 · 285)는 이 파일을 여러 파일 가운데 하나로 건드렸다(개명 과도기 · 비밀 폴더 · 장부) — 그 Feature 는 «결과물의 상태를 본다» 가 정의다.
- 다른 안은 880차처럼 `doc_checker` — 880차는 «그 Phase 이력이 있는 Feature» 로 골랐고, 이 생성기는 두 Feature 에 다 이력이 있어 정의로 갈랐다.

**바꾸지 않는 것** — `seed_docs.py` · 규격 본보기 `templates.md`(한국어 정본 그대로) · 사슬 골격 본보기의 본문.

## 5. 시험

- **en · ko 양쪽 seed** — 2 절 차례로 세 유형을 다시 심는다.
  - en: 2.1 표의 앞 세 행이 다 영어 · 같은 낱말(«항목» · «상태»)을 가진 다른 표는 그대로(머리글 표 · `MRS` 항목 표 · Feature 계획 «# · 항목 · 통과 기준»).
  - ko: 심은 문서가 지금과 바이트로 같다(`tests/test_seed_output.py`).
  - en 씨앗에 생성기(`gen_traceability` · `gen_works_index` · `gen_completed_index` · `gen_work_task_index`)를 두 번 돌려 표가 하나씩 · `--check` 조용.
- `tests/test_seed_language.py` — en 씨앗의 표 머리 여섯 · 절 «판단» 이 영어 낱말이다.
- `tests/test_struct_words.py` — 두 언어의 이름 집합이 같다(기존 대조) · 새 표 머리 갈래는 행 전체가 맞을 때만 바꾼다(한 칸만 같은 행은 그대로).
- (물음 3) `tests/test_gen_work_task_next.py` 또는 새 시험 — en 루트에서 영어 머리로 쓰고, 한국어 머리의 옛 표를 찾아 한 벌로 갈아 끼운다.
- `check_all` 전 단계 — 회귀 시험(13단계).
- 계획 점검(2026-12-12) — 바꾸는 진입점 · 명령을 설명하는 안내서: `doc-language` 의 «구조 낱말 · 정의 밖» 표는 «검사나 생성기가 읽는가» 로 가르고 이 낱말들을 적지 않는다 — 고칠 문장이 없다(작업 단계에서 한 번 더 본다) · 바꾸는 함수를 바꿔 끼우는(mock) 시험: `TABLE_HEADS` · `localize` 를 바꿔 끼우는 시험은 없다(`grep` 으로 셈 — `tests/test_struct_words.py` 만 직접 부른다).

## 6. 판 판정 예측

- 물음 3 이 **«뺀다»** 면 **안 올림** — 규격 문장(`documents/documentation_system/`)과 검사기가 바뀌지 않고, 심는 출력만 바뀐다 · 이미 심은 project 는 영향이 없다(876차 머리 줄 갈래는 검사기 변경이 함께여서 올렸다).
- **«넣는다»** 면 **올림** 쪽 — `체계 §13.2` 의 «검사가 새로 울 수 있다» 가 «예» 다: 문서 언어가 en 인 project 에서 Phase 색인 대조가 생성기를 다시 돌리기 전까지 운다(880차 `v8.341` 과 같은 결).
- 확신도: 추정이다 — 닫기에서 `doc-edition` 으로 다시 판정한다.

## 7. 차례

1. 계획 승인 «Q-592 계획 승인» → 장부 번호(Phase · 대기열 행).
2. 설계 층 → 멈춤 «Q-592 SDD 멈춤»(영어 낱말을 함께 본다).
3. 낱말표 · 코드 · 시험 → 닫기(walkthrough · 완료 항목 · 판 판정).
4. 들이기(조정자 «들이기 단계 시작»).

## 8. 되돌리기

- 커밋 단위 · 더한 이름은 받는 낱말에 한국어가 남아 이미 심은 한국어 표를 그대로 읽는다.

## 9. 사람에게 물을 것

| # | 물음 | 권고 | 다른 안 |
|:-:|---|---|---|
| 1 | 사슬 층 — 설계(`SDD`)만인가 | 설계만 — 아무 도구도 읽지 않는 낱말이라 `SR-231` · `SR-232` 의 정의 밖이고, 같은 결(머리글 표 머리 줄)을 876차가 `DD-RM-91` «심기만 하는 낱말» 로 받았다 | 요구 신설 «심는 도구는 아무 도구도 읽지 않는 구조 꼴도 문서 언어로 심는다» — `SyRS` 멈춤이 하나 는다 |
| 2 | 범위 — 어디까지 심는 언어로 바꾸나 | (가) 진입 문서의 표 머리 여섯(`Project_Task.md` 둘 · `README.md` 둘 · `Traceability.md` 이행 선언 둘)과 절 «판단» — 대기열 행이 이름 댄 것과 같은 파일 · 같은 꼴 | (나) (가) + 부제 붙은 절 제목(«이행 선언 — …» 등 여섯)과 Feature 계획 골격(표 머리 셋 · 절 셋) — `localize` 에 새 갈래가 들고 제목의 부제는 한국어로 남아 반쪽이 된다 · (다) 사슬 골격 본보기까지 — 본문 작성예시라 `doc-language` 가 옮기는 몫이다(기각 권고) |
| 3 | `gen_work_task_index` 의 Phase 목록 표 머리(대기열 행 밖)를 넣나 | 넣는다 — Feature 를 심을 때마다 en 문서에 한국어 «상태» 가 남고, 심는 쪽만 바꾸면 표가 두 벌이 되는 함정이 붙어 있어 따로 고치기 어렵다 · 880차 물음 3(`gen_completed_index`)과 같은 결 · 판이 오를 쪽이다(6 절) | 빼고 새 대기열 한 행 — 이 묶음은 판이 그대로일 쪽이다 |
| 4 | `gen_code_map_index` 의 표 머리(대기열 행 밖 · 심지 않는다) | 이 묶음에서 고치지 않고 새 대기열 한 행(번호는 장부에서) — 심는 도구의 일이 아니고 박제 지도를 둔 project 에서만 돈다 | 이 묶음에 넣는다 — 생성기 하나 · 시험 하나가 늘고 판이 오른다 · 또는 등록하지 않는다 |
| 5 | 영어 낱말 | 설계 멈춤 «Q-592 SDD 멈춤» 에서 이름마다 보인다(880차와 같은 차례) | 계획 승인 때 함께 정한다 |

**사람의 답**(2026-12-12 · 조정자 전달): «Q-592 계획 승인 — 모두 권고대로» — 물음 1 설계만 · 2 (가) · 3 넣음 · 4 이 묶음 밖 · 새 대기열 `Q-593`(들이기 때 «예정» 에 등록) · 5 설계 멈춤에서.

## 변경이력

- **2026-12-12 (닫기)** — 닫았다 · 계획 밖 승인 · 판 올림 결정을 «변경 대상» 에 더했다(Claude Opus 5.5).

- **2026-12-12** — 계획 승인(물음 다섯 권고대로) · 도구로 받은 번호 · Phase 경로와 `doc_rules` 를 고른 근거를 적었다(Claude Opus 5.5).

- **2026-12-12** — 최초 작성 — 재현(세 유형 en · ko 씨앗) · 사슬 판정(설계만) · 고칠 자리 · 시험 · 판 예측 · 물음 다섯 · 멈춤 «Q-592 계획 승인»(Claude Opus 5.5).

## 용어 요약표

| 용어 | 쉬운 설명 |
|---|---|
| 심는 도구 | 문서가 없는 project 에 문서 묶음을 처음 만들어 넣는 `scripts/seed_docs.py` |
| 문서 언어 | project 의 `.doccheck.json` 에 적힌 `doc_language` — 본문과 구조 낱말을 무슨 언어로 쓰나 |
| 심기만 하는 낱말 | 검사 · 생성기가 읽지 않는데 심는 도구가 문서 언어로 심어야 하는 낱말(`DD-RM-91`) |
| 표 머리 갈래 | 구조 낱말표의 `table_head.<표>.*` 이름 묶음 — 표 머리 행 «전체» 가 그 표의 한국어 머리와 같을 때만 바꾼다(880차) |
| 씨앗 | 심는 도구가 막 만든 문서 묶음 |
| 스냅샷 | 그날 잰 값 — 이후 고치지 않는다(작업 원칙 WP-21) |
