---
type: work_plan
updated: 2026-12-05
status: closed
tag: t557306179740
---

# 링크 전환의 범위 · `check_all` 이행표 경로 `Q-561` · `Q-564` — 계획

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **대기열** | [Q-564]<!--r137138137787--> · [Q-561](../../Project_Task/completed_841_870/entry_2026-12-05_q561_q564_convert_links_scope.md)<!--r775808010567--> — 착수 때 예정 행을 지우고 두 닻을 이 문서 3 절 · 4 절 제목으로 옮겼다(한 제목에 닻 둘을 두지 않으려고 항목마다 제 절로 · 선례 `Q-551` 은 1 절 제목) |
| **이 걸음** | **닫았다**(2026-12-05) — [완료 852차](../../Project_Task/completed_841_870/entry_2026-12-05_q561_q564_convert_links_scope.md)<!--r775808010567--> · 조정자 «Q-561 묶음 닫기 승인» · «Q-561 묶음 들이기 단계 시작» |
| **차례** | `Q-564`(작다) → `Q-561` — 고치는 파일이 겹치지 않는다(조정 쪽 판단 · 2 절에서 확인했다) |
| **변경 대상** | 계획 단계 — `documents/Works/convert_links_scope_q561_q564/work_plan.md` · `documents/Works/convert_links_scope_q561_q564/work_task.md` · `documents/Works/convert_links_scope_q561_q564/walkthrough.md` · `documents/Project_Task.md`(«진행 중» 한 줄 · 착수 때 예정 `Q-561` · `Q-564` 행 지움) · 닻이 옮겨 가 `--sync-refs` 가 경로만 고치는 `documents/Works/migration_table_size_q551/walkthrough.md` · `documents/Works/migration_table_size_q551/work_task.md` · `documents/Project_Task/completed_841_870/entry_2026-12-05_q551_migration_table_size.md`(`Q-564` 링크의 경로만 · 2026-12-05 실행 결과 셋) · Tag 사전(생성물).<br>`Q-564`(권고 안 가) — `scripts/check_all.py` · `scripts/gen_migration_table.py`(38행 주석만) · `tests/test_check_all.py` · `tests/test_check_d69_doc_size.py`(108행 주석만) · `documents/Implementation/rule_monitoring/doc_checker/feature_task/phase_322.md`(새 Phase) · `documents/Implementation/rule_monitoring/doc_checker/feature_plan.md`(변경이력 한 줄 · 선례 Phase 321) · Phase 색인(생성물).<br>`Q-561`(권고 안 다) — `documents/SyRS/000_SyRS_ai_agent_skills/012_tag_dictionary.md`(요구 신설 하나 · 4.4 절 물음 1) · `documents/SyRS/CHANGELOG.md` · `documents/SyRS/000_SyRS_ai_agent_skills/070_sources.md`(원천 한 행 · 조정자 «원천 · 이행 선언 추가 승인») · `documents/Traceability.md`(4.1 절 [OC-0006]<!--r604118372509--> 행에 요구 하나 · 변경이력 한 줄 · 같은 승인) · `documents/SDD/050_SDD_tag_tool/030_scope_modes.md`([DD-TT-04]<!--r525482671308--> 한 문단) · `documents/SDD/050_SDD_tag_tool/CHANGELOG.md` · `documents/SDD/050_SDD_tag_tool.md`(frontmatter `implements` 에 요구 하나 · 조정자 «Q-561 SDD 승인 · implements · 4.2 행 추가 승인») · `documents/Traceability.md` 4.2 절(요구 → 설계 한 행 · 변경이력 한 줄 · 같은 승인) · `scripts/gen_tags.py` · `scripts/messages/ko.json` · `scripts/messages/en.json` · `tests/test_gen_tags.py` · `skills/doc-split/SKILL.md`(차례 7 한 줄) · `skills/doc-work/references/tag_generators.md`(전환 줄 한 줄) · `documents/Guide/invocation_map.md`(`gen_tags` 갈래 표 한 행 · 변경이력 한 줄 · 조정자 «Q-561 사전 늦음 — (가) · 안내서 둘 추가 승인») · `documents/Guide/system_internals/043_generator_deep_dive.md`(`--convert-links` 칸 한 마디 · 같은 승인) · `documents/Guide/system_internals.md`(043 의 변경이력 자리 · 한 줄) · `documents/Implementation/tag_tool/gen_tags/feature_task/phase_61.md`(새 Phase) · `documents/Implementation/tag_tool/gen_tags/feature_plan.md`(변경이력 한 줄) |
| **판 올림 때 더할 파일** | 권고대로면 없다 — 판을 올리지 않는다(6 절) · 올리게 되면 `doc-edition` §A 여덟 걸음이 정하는 파일(변경로그 새 항목 · 색인 · 이행표 · 판 열쇠 자리) |
| **들이기 단계에서 고칠 공유 파일** | `documents/Project_Task.md`(진행 행 · 닫기) · 완료 이력 새 항목과 색인 · Phase 색인 둘(`doc_checker` · `gen_tags`) · `documents/Works/README.md`(생성물) · Tag 사전 두 벌 · 신선도 기준선 · 경고 기준선 · `documents/Traceability.md`(요구를 신설하면 · 생성물) |
| **손대지 않는 것** | 다른 저장소 · `SKIP_IF_MISSING` 의 다른 행(3.2 절) · `--convert-links` 의 기본 동작(`--file` 없이 부르면 지금과 같다) · `doc-edition` · `doc-migrate` · `doc-seed` 의 전환 줄(전체를 도는 것이 맞는 자리 · 4.3 절) · `--sync-refs` 의 범위(7 절 «남은 것» 후보) · 규격(`documentation_system/`) 본문 |
| **제공 · 필요** | 제공: `gen_tags.py --convert-links --file <경로>`(반복 가능 · 권고 이름 · 4.2 절) · `check_all.SKIP_IF_MISSING["15) 이행표 대조"]` 가 `migration_table_path.TABLE_REL` 을 가리킨다 · 필요: `migration_table_path.TABLE_REL`(완료 851차가 만든 것) · `gen_tags.convert_links` · `gen_tags.run_root` |
| **필요한 번호** | Phase 둘(`doc_checker` 322 · `gen_tags` 61 — `gen_work_task_index --next` 로 2026-12-05 에 읽었다 · 열 때 다시 묻는다) · 요구 하나(4.4 절 물음 1 이 «신설» 일 때 · SyRS 층에서 발급) · 시나리오 0 · 설계 항목 0([DD-TT-04]<!--r525482671308--> 에 한 문단) · 시험 항목 0 · 대기열 0 — 병렬 가지가 아니라 장부를 쓰지 않는다 |
| **사슬 항목** | 고치는 것: 설계 [DD-TT-04]<!--r525482671308--> · 신설: 요구 하나(권고 · [SR-58]<!--r415299667129--> · [SR-59]<!--r646308525683--> 곁) · `Q-564` 는 사슬 항목이 없다 |
| **사슬 층 · 멈출 자리** | 멈춤 «Q-561 묶음 계획»(여기) → 착수 커밋 · 착수 들이기 → `Q-564` 코드 · 시험 · Phase → 멈춤 «SyRS»(요구 신설) → 멈춤 «SDD»(`SDD_tag_tool`) → `Q-561` 코드 · 시험 · skill · Phase → 판 판정 → 멈춤 «묶음 닫기» → 들이기 |
| **판 올림 예측** | 둘 다 안 올림 — 따르는 저장소에서 달라지는 것이 없다(6 절 · 확신도: 중간 — 규격 본문을 안 고친다는 전제) |
| **검사 무게** | `Q-564` — 가벼움(스크립트 한 줄 · 시험 하나) · `Q-561` — 중간(생성기 한 모드 · 시험 · 사슬 문서 둘(SyRS · SDD)의 표면 검토 · skill 두 줄과 배포) |
| **계획 점검 물음 둘** | 바꾸는 진입점 · 명령을 설명하는 안내서가 있나 — `--convert-links` 를 설명하는 자리 열(2.2 절 표) 가운데 고칠 것은 `doc-split` · `tag_generators.md` 둘이다 · `Guide/` 에는 없다(2026-12-05 grep) / 바꾸는 함수를 바꿔 끼우는(mock) 시험이 있나 — `convert_links` 를 바꿔 끼우는 시험은 없다 · 직접 부르는 시험이 `test_gen_tags.py` 등 여섯 파일에 있다(2.2 절) · `check_all.SKIP_IF_MISSING` 을 읽는 시험은 `test_check_all.py` · `test_gen_works_index.py` 둘이다 |
| **승인** | 사슬 층은 조정자 AI 세션이 승인한다 — 사람의 위임 «Q-561+Q-564 묶음 · 위임 같음»(= 앞 묶음의 «aas 위임 — 사슬 승인 포함 (Recommended)») · 사람이 고른 두 항목 가운데 하나를 빼야 할 판단이 나오면 위임으로 정하지 않고 멈춰 보고한다 |
| **성격** | 조율형 `Works`([체계 §4.8.8]<!--r135776853986-->) — 계획 · 경위는 이 폴더 · 코드 몫은 Feature 둘의 Phase 하나씩(`rule_monitoring/doc_checker` · `tag_tool/gen_tags`) |
| **자리 판정** | `doc-place` 갈래를 선례(`Q-551`)와 같이 밟았다(2026-12-05) — 이 요청의 판정과 경위는 끝나고(`Works/<issue>/`) 검사기 · 생성기는 계속 산다(`Implementation` Phase) · 작업 문서 자리가 셋이라 조율형 |
| **작업 폴더** | 떼어 낸 작업 폴더 `<data>\0.spec_worktrees\aas-worker-20261205-2` · 가지 `aas-worker-20261205-2` · 바탕 `97f5fbf0`(원래 작업 폴더 `main` = `origin/main` 과 같은 커밋 · `v8.338`) · 병렬 가지가 아니다 |
| **진척** | [work_task.md](work_task.md)<!--r328778657138--> · 결과는 [walkthrough](walkthrough.md)<!--r564786860571--> |
| **작성** | 2026-12-05 · Claude Opus 5.5(작업자 AI 세션 · 떼어 낸 작업 폴더) |

---

## 1. 무엇을 바라나

**사람의 원문**(2026-12-05 · 조정자 AI 세션 창 · 조정자 전달):
«Q-561+Q-564 묶음 · 위임 같음».
조정자 풀이 — «위임 같음» 은 앞 묶음에 준 «aas 위임 — 사슬 승인 포함 (Recommended)» 를 이 묶음에도 쓴다는 뜻이다.

**조정 쪽 판단**(사람의 원문이 아니다): 두 항목은 고치는 파일이 겹치지 않는다 · 차례는 `Q-564` → `Q-561`.

**대기열 행이 적은 바람** — 정본은 [`Project_Task.md`](../../Project_Task.md)<!--r589388193006--> 의 예정 행(착수 때 지웠다 — 행 글은 그 커밋 앞 판에 있다)이고, 여기는 요지만 둔다.

| 항목 | 바람 | 방안 후보(행 그대로) |
|---|---|---|
| `Q-564` | `check_all` 의 «있어야 할 파일» 표가 15단계 대상을 이행표 경로 문자열로 따로 적는다 — `TABLE_REL` 을 쓸지, 표 전체를 어떻게 다룰지 정한다 | (가) 그 한 줄만 `TABLE_REL` (나) 표 전체를 각 단계 도구의 상수에서 읽는다 (다) 그대로 두고 경로가 바뀔 때 함께 고친다 |
| `Q-561` | `--convert-links` 가 고칠 파일 범위를 받는다 — 계획 밖 파일 금지선이 있는 일에서 쓸 수 있게 | (가) `--only <경로…>` (나) `doc-split` «옮긴 뒤» 차례에 링크 맞추는 길 (다) 둘 다 · `--apply-refs` 와 꼴을 맞출지 |

## 2. 확인 — 2026-12-05 스냅샷 (읽기만 · 이후 갱신하지 않는다)

**방안이 그 사이에 섰나**([doc-work §1.6]<!--r960668980829-->) — 둘 다 서지 않았다.
확신도: 높다 — 바탕 `97f5fbf0` 의 코드를 지금 파일에서 읽었다.

### 2.1 `Q-564` — 그 표는 `SKIP_IF_MISSING` 이다

- **자리**: `scripts/check_all.py` 253~266행 `SKIP_IF_MISSING` — 단계 이름 → «그 저장소에 이것이 없으면 조용히 건너뛴다» 경로.
  - 263행: `"15) 이행표 대조": "documents/documentation_system/migration_table.md"` — 문자열이다.
  - `check_all.py` 는 맨 위에서 `display_language` 하나만 들여온다 · 생성기는 subprocess 로 부른다(65~135행 `CHECKS`).
- **같은 경로의 정본**: `scripts/migration_table_path.py` 의 `TABLE_REL` — 표준 라이브러리만 쓴다.
  `check_docs.py`(82행) · `gen_migration_table.py`(38행)가 들여온다 · `edition_step.py` 는 `gen_migration_table.TABLE_REL` 을 쓴다.
- **표의 다른 행에는 «공유 상수 모듈» 이 없다** — 아래 표.

| 단계 | 값 | 그 경로를 아는 다른 자리 |
|---|---|---|
| 4) 생성물 대조 | `documents/documentation_system/CHANGELOG.md` | `gen_changelog_index` 는 모양으로 찾는다(`DOCS` · `INDEX` 조각) — 이 경로 상수가 없다 |
| 6) · 14) | `skills` · `profiles` | `check_all` 자신이 축으로 연다(`CHECKS` 의 `--docs`) |
| 11) Works 색인 | `documents/Works/README.md` | `gen_works_index` 의 `DOCS` · `INDEX` 조각 |
| 12) 사슬 집계 | `documents/Traceability.md` | `gen_traceability` 의 `SHEET` 조각 |
| 15) 이행표 대조 | 이행표 | **`migration_table_path.TABLE_REL`** — 온전한 경로 상수 · 표준 라이브러리만 |
| 16) 완료 색인 | `documents/Project_Task.md` | `gen_completed_index` 의 `DOCS` · `TASK_FILE` 조각 |

- 넷(4 · 11 · 12 · 16)의 생성기는 모두 `gen_common` 을 들여온다(2026-12-05 grep).
- `SKIP_IF_MISSING` 을 읽는 시험: `tests/test_check_all.py`(열쇠가 단계 이름인가) · `tests/test_gen_works_index.py`(11단계 행이 있나).
- 주석 둘이 `check_all` 을 `TABLE_REL` 의 쓰는 쪽으로 적는다 — `gen_migration_table.py` 38행 · `tests/test_check_d69_doc_size.py` 108행.
  지금 `check_all` 은 그 이름을 들여오지 않으므로 반쯤 맞는 말이다(15단계가 그 생성기를 «부른다» 는 뜻으로만 맞다).

### 2.2 `Q-561` — `--convert-links` 의 범위와 그것을 설명하는 자리

- **자리**: `scripts/gen_tags.py` 1604행 `convert_links(base, root, by_anchor, dry)` — 축 넷(`documents/` · `skills/` · `profiles/` · `directives/`)의 `.md` 를 통째로 돈다 · 파일을 고르는 인자가 없다.
  - 부르는 자리: `run_root` 2142~2160행 — 심기 «뒤» · 접기 «앞» · 쓰고 나면 다시 훑고, 끝에서 Tag 사전을 쓴다(`--check` 가 아니면).
  - `--check` 와 함께면 쓰지 않고 수만 알린다 — 어느 파일 · 줄인지는 안 찍는다(`done` 목록을 세기만 한다).
- **`--apply-refs` 의 꼴**(1873행 · `v8.336`): 파일 하나(TSV)를 받아 «고른 행만 · 글자가 그대로일 때만» 쓴다.
  `main` 1987행에서 **다른 일을 하지 않고 바로 돌아간다** — 주석 «쓰는 모드는 이것 하나만 한다 — 사전 · 참조 동기화를 함께 돌리지 않는다».
- **파일을 받는 인자의 선례**: `check_surface.py --file`(반복 가능 · `action="append"`) · `check_docs.py --file` · `check_doc_staleness.py --file`. `--only` 는 이 저장소에 없다.
- **`--convert-links` 를 설명하는 자리** — 2026-12-05 grep(`Changelog/` · 완료 이력 제외).

| 자리 | 무엇을 말하나 | 이 묶음에서 |
|---|---|---|
| `SDD/050_SDD_tag_tool/030_scope_modes.md` | 제외 구간 · 생성 색인 구역 · 모드 «조회» · 비밀 참조 | [DD-TT-04]<!--r525482671308--> 에 한 문단 더함 |
| `SDD/050_SDD_tag_tool/060_file_refs.md` | 생성물 등재를 빠뜨리면 전환과 생성기가 서로 덮는다 | 그대로 |
| `documentation_system/052_reference.md` · `053_frontmatter.md` | 생성 색인의 열쇠 · 비밀 참조 · 머리글 구역의 경위 | 그대로 |
| `skills/doc-work/references/tag_generators.md` 67행 | 닫을 때의 생성기 차례 — 전환은 저장소 전체 | 한 줄 더함 |
| `skills/doc-split/SKILL.md` 차례 7 | «생성기 — [doc-work §1.7]<!--r155400701074--> 차례대로» — **그 차례에 전체 전환이 든다** | 한 줄 더함 |
| `skills/doc-edition` 130행 · `doc-migrate` 116행 · `doc-seed` 186행 | 판 올림 · 옮기기 · 심기 — 저장소 전체를 도는 것이 맞는 자리 | 그대로 |
| `scripts/messages/ko.json` 217 · 1302행 · `en.json` | `D47` 고침 안내 · 도움말 | 도움말 한 줄 · 새 알림 |

- **대기열 행의 한 마디를 고쳐 읽는다** — 행은 «`doc-split` 은 이 옵션을 부르지 않는다» 로 적었으나,
  그 skill 의 차례 7 이 [doc-work §1.7]<!--r155400701074--> 의 생성기 차례를 부르고 거기에 전체 전환이 든다.
  즉 **`doc-split` 은 전체 전환을 «간접으로» 부른다** — 2026-12-04 `energy_tower` 에서 계획 밖 파일이 바뀐 길이 이것으로 보인다(확신도: 추정 — 그 세션 기록은 읽지 않았다).
- **요구 쪽**: [SR-58]<!--r415299667129-->(원문을 고치는 동작은 별도 모드 · 모드는 대상을 먼저 보이고 확인을 받는다) · [SR-59]<!--r646308525683-->(새로 붙일 때는 후보만)는 «모드를 가른다» 와 «고른 것만» 을 말하나, **모드가 고칠 «파일» 을 사람이 고를 수 있다** 는 약속은 어디에도 없다(`012_tag_dictionary.md` 를 읽었다 · 다른 SyRS 파일은 grep 만).

## 3. `Q-564` — 방안 비교와 권고

### 3.1 세 안

| 안 | 무엇 | 얻는 것 | 잃는 것 |
|---|---|---|---|
| (가) 한 줄만 | 263행을 `migration_table_path.TABLE_REL` 로 · 표 위 주석에 «공유 상수가 있는 경로만 상수를 쓴다» 한 줄 | 경로의 정본이 하나가 된다([DD-RM-86]<!--r252669589737--> «어기면» 의 «한쪽만 바뀐다» 를 막는다) · 표준 라이브러리 모듈이라 들여오는 값이 없다 | 표에 문자열과 상수가 섞인다 — 그 까닭을 주석이 진다 |
| (나) 표 전체를 도구 상수에서 | 행마다 그 단계 도구의 상수를 읽는다 | 표의 꼴이 하나다 | 도구 넷에 «온전한 경로» 상수가 없어 새로 만들어야 한다(파일 넷 더) · 그 넷을 들여오면 `check_all` 이 시작할 때 `gen_common` 까지 싣는다 — 지금은 생성기를 subprocess 로만 부른다 · 6 · 14 는 도구 상수가 아니라 `check_all` 자신의 축이다 |
| (다) 그대로 | 경로가 바뀔 때 함께 고친다 | 고칠 것이 없다 | [DD-RM-86]<!--r252669589737--> 의 «경로를 자리마다 따로 적지 않는다» 와 어긋난 채 남는다 · 이행표 경로가 바뀌면 15단계가 «없다» 로 조용히 건너뛴다(침묵 쪽으로 깨진다) |

### 3.2 표의 꼴 판정 — 섞여도 된다

- **판정**: (가) 를 권고한다 — 표의 꼴은 «값의 정본이 어디인가» 로 가른다.
  - 근거: 15단계 경로만 **온전한 경로 상수가 표준 라이브러리 모듈에 있다** — 나머지 다섯 행은 정본이 `check_all` 자신이거나 생성기 안의 조각이다(2.1 절 표).
  - 근거: (가) 의 섞임은 «한 줄만 바꿔 꼴이 갈린다» 가 아니라 «정본이 다른 값은 다르게 적는다» 로 설명된다 — 그 문장을 표 위 주석에 둔다.
  - 조건: 다른 경로가 나중에 공유 상수 모듈을 얻으면 그 행도 같은 규칙으로 바꾼다 — 주석이 그 규칙을 말하므로 따로 기억하지 않아도 된다.
  - 확신도: 높다 — 들여오는 모듈이 표준 라이브러리만 쓴다는 것은 시험(`test_check_d69_doc_size.py` 140행)이 이미 지킨다.
- **시험**: `test_check_all.py` 에 «15단계 행이 `migration_table_path.TABLE_REL` 과 같은 객체다» 한 개.
- **주석 둘 맞춤**: `gen_migration_table.py` 38행 · `test_check_d69_doc_size.py` 108행에서 `check_all` 을 «그 이름을 쓰는 쪽» 목록에서 뺀다 — `check_all` 은 모듈 쪽을 들여오게 된다.
- **사슬**: 없다 — 동작이 그대로이고([DD-RM-86]<!--r252669589737--> 의 «하나의 경로» 를 코드가 따라가는 일이다) 설계 문장을 바꾸지 않는다.
  - [DD-RM-86]<!--r252669589737--> «확인할 자리» 에 `check_all` 을 더할지는 4.4 절 물음 3 으로 묻는다 — 권고는 «더하지 않는다»(그 항목은 `검사 D69` 의 설계이고, `check_all` 은 들여오는 쪽일 뿐이다).

## 4. `Q-561` — 방안 비교와 권고

### 4.1 세 안

| 안 | 무엇 | 얻는 것 | 잃는 것 |
|---|---|---|---|
| (가) 인자만 | `--convert-links` 가 고칠 파일을 받는다 | 금지선이 있는 일에서 도구를 쓸 수 있다 | 부르는 차례(`doc-split` 차례 7)가 그대로면 다음 사람이 또 전체를 돈다 — 인자가 있는 줄 모른다 |
| (나) 차례만 | `doc-split` «옮긴 뒤» 에 링크를 맞추는 길을 적는다 | 코드를 안 고친다 | 도구가 범위를 못 받으니 «손으로 맞춘다» 나 «돌리고 되돌린다» 밖에 적을 것이 없다 — 대기열 행이 짚은 위험(빠뜨림 · 남의 미커밋을 지움)이 그대로다 |
| (다) 둘 다 | (가) + `doc-split` 차례 7 · `tag_generators.md` 의 전환 줄에 «계획 범위로 묶인 일이면 `--file`» 한 줄 | 도구와 부르는 자리가 함께 선다 | 고칠 파일이 (가) 보다 둘 많다 · skill 은 배포가 붙는다 |

**권고: (다)** — 대기열 행이 짚은 사고 길(2.2 절 «간접으로 부른다»)이 차례에서 열리므로 차례를 함께 고쳐야 닫힌다.
근거: (가) 만으로는 [doc-work §1.7]<!--r155400701074--> 차례를 그대로 따르는 사람이 같은 일을 겪는다 · (나) 만으로는 적을 길이 없다.
확신도: 높다.

### 4.2 꼴 — `--apply-refs` 와 어디까지 맞추나

| 물음 | 권고 | 까닭 |
|---|---|---|
| 인자 이름 | **`--file <경로>`**(반복 가능) — 대기열 행의 `--only` 대신 | 이 저장소의 선례 셋이 `--file` 이다(2.2 절) · 새 낱말을 만들지 않는다 |
| 경로 기준 | `--root` 에서 본 상대 경로 · 슬래시 | `convert_links` 가 이미 `rel` 을 그 꼴로 만든다 — 맞대기만 하면 된다 |
| 없는 경로 · 대상 밖 경로 | 알리고 실패(exit 1) — 아무것도 쓰지 않는다 | 오타로 «0곳 고침» 이 통과로 보이면 손으로 맞출 것을 놓친다 · `--apply-refs` 가 건너뛴 행을 알리고 1 을 내는 것과 같은 결 |
| 사전 · 다른 모드와 함께 도나 | **`--file` 이 있으면 전환만 하고 돌아간다** — 사전을 쓰지 않는다 | `--apply-refs` 의 «쓰는 모드는 이것 하나만» 과 같은 꼴 · 사전은 공유 파일이라 금지선이 있는 일의 작업 단계에서 쓰면 안 된다(`--refs-only` 의 까닭과 같다 · [DD-TT-04]<!--r525482671308--> 140행) |
| `--check` 와 함께면 | 고칠 자리를 «파일:줄» 로 찍는다(쓰지 않는다) | [SR-58]<!--r415299667129--> «모드 실행이 대상을 먼저 보이고 확인을 받는다» — 지금은 수만 찍는다 |
| `--file` 없이 부르면 | **지금과 같다** — 저장소 전체 · 사전까지 | 판 올림 · 옮기기 · 심기는 전체를 도는 것이 맞다(2.2 절 표) · 손으로 부르던 명령이 그대로 돈다 |
| 고른 «행» 까지 받나(TSV) | 받지 않는다 | 전환은 «조회» 라 틀릴 수 없다([DD-DS-10]<!--r638945300112-->) — 사람이 고를 것은 «어느 파일이 범위 안인가» 뿐이다 · 행 단위는 «추론» 인 `--apply-refs` 의 몫이다 |

- 대안(기각): «미커밋 파일만 자동으로» — 범위를 암묵으로 정해 놀랍고, 2026-12-04 사례의 «이미 커밋된 원천 조각» 같은 계획 안 파일을 거꾸로 빠뜨릴 수 있다.
- 다중 루트: `--file` 은 저장소 루트 기준이고 루트마다 자기 안의 경로만 맞댄다 — 어느 루트에도 안 든 경로는 «대상 밖» 으로 알린다.

### 4.3 고치는 skill 문장 — 두 자리만

- `skills/doc-split/SKILL.md` 차례 7 — «링크 전환은 나눈 파일과 1 의 조사에서 다시 이은 파일만 `--file` 로 준다» 한 줄(문장은 SDD 층 뒤에 정한다).
- `skills/doc-work/references/tag_generators.md` 67행 곁 — «계획 범위로 묶인 일이면 `--file <고친 파일>`» 한 줄.
- `doc-edition` · `doc-migrate` · `doc-seed` 는 그대로 — 전체를 도는 것이 그 일이다.
- 배포: skill 을 고치므로 들이기 때 원래 작업 폴더에서 생성기 «뒤» · `check_all` «앞» 에 `install/sync_all.ps1`.

### 4.4 물음 — 조정자 AI 세션이 정할 것

| # | 물음 | 권고 | 위임 안인가 |
|:-:|---|---|---|
| 1 | `Q-561` 에 요구를 신설하나 | **신설한다** — «링크 전환은 사람이 고른 파일만 고칠 수 있다» 꼴 하나([SR-58]<!--r415299667129--> 곁) · [doc-syrs §0]<!--r457232371623--> «「상위 요구가 없다」고 판정하기 전에» 를 밟아 2.2 절 «요구 쪽» 이 «없다» 였다 · 넓히지 않고 신설([doc-syrs §4.4]<!--r547809374974-->) | 위임 안 — 사슬 승인 |
| 2 | 4.2 절의 꼴 일곱(이름 `--file` · 실패 · 사전 안 씀 · `--check` 가 자리를 찍음 등) | 표대로 | 위임 안 |
| 3 | [DD-RM-86]<!--r252669589737--> «확인할 자리» 에 `check_all` 을 더하나 | 더하지 않는다(3.2 절) — 더하면 `Q-564` 에 SDD 층이 하나 생긴다 | 위임 안 |
| 4 | 항목을 빼야 하나 | **빼지 않는다** — 둘 다 이 묶음에서 끝낼 수 있고 파일이 겹치지 않는다 | 해당 없음 — 뺄 판단이 나오면 사람에게 올린다 |

## 5. 사슬 층 — 차례와 멈출 자리

[doc-work §1.3]<!--r194771593753--> 판정 한 줄 — «시스템이 하는 일이 달라지나».

| 항목 | 달라지나 | 여는 층 |
|---|---|---|
| `Q-564` | 아니다 — 같은 경로를 다른 이름으로 읽을 뿐이다 | 없다(코드 · 시험 · Phase) |
| `Q-561` | 그렇다 — 전환이 고른 파일만 고칠 수 있게 된다 | `SyRS`(요구 신설 · 물음 1) → `SDD`([DD-TT-04]<!--r525482671308-->) → `Implementation`(Phase 61) |

- `OCD` 는 열지 않는다 — 새 역할 · 새 흐름이 아니다(계획 범위로 묶인 일은 이미 있는 흐름이다). 확신도: 중간 — 요구를 신설하면 커밋 직전 계약 `requirement-to-scenario` 가 «그 요구를 낳은 운용이 `OCD` 에 있나» 를 묻는다. 거기서 걸리면 멈춰 보고한다.
- `Integration_Test` 는 열지 않는다 — 되풀이되는 접점 시험이 생기지 않는다(회귀 시험 한 묶음이 받는다).
- 층마다 멈춘다 — 멈춤 «SyRS» · «SDD» 는 표면 검토의 직접 회차를 끝낸 뒤 보고하고, 승인 뒤 그 층을 작업자가 커밋한다.

## 6. 판 판정 예측

[판올림판정]<!--r822839541044--> — «따르는 저장소에서 무엇이 달라지나» 네 갈래.

| 갈래 | `Q-564` | `Q-561` |
|---|---|---|
| 검사가 새로 울 수 있다 | 아니다 — 15단계 건너뛰기 판정이 같은 경로를 본다 | 아니다 — 검사기를 안 고친다 |
| 쓸 수 있는 것(규격의 꼴)이 늘거나 줄었다 | 아니다 | 아니다 — 늘어난 것은 도구의 인자다 · 규격의 꼴은 그대로 |
| 기존 표기가 규격 밖이 되었다 | 아니다 | 아니다 |
| 읽는 자리가 옮겨졌다 | 아니다 | 아니다 — 규격(`documentation_system/`) 본문을 고치지 않는다 |

- **예측**: 둘 다 **안 올린다** — 「안 올린다」는 `walkthrough` 에 한 줄로 남긴다([판올림기각]<!--r270071254259-->).
  - 확신도: 중간 — 전제는 «규격 본문을 안 고친다» 이다. SDD 층에서 `052_reference.md` 에 `--file` 을 적어야 한다는 판단이 나오면 «이행 없음 — 알릴 것만» 으로 올리는 선례(`v8.337`)가 있다 — 그때 다시 판정해 보고한다.
- **`Q-561` 이 판을 올리게 되면** — `Q-564` 의 코드 커밋이 그 판의 구간(`v8.338` 뒤 · 새 판 앞)에 든다.
  - 결과: 판 변경로그 «무엇이 바뀌었나» 에 `check_all` 한 줄을 적을지는 그 판에서 정한다 — 따르는 쪽의 이행 칸은 `Q-564` 몫으로는 «없다»(동작이 같다).
  - 결과: 판을 밟는 저장소는 `edition_step` 으로 그 구간을 지나며 `Q-564` 를 함께 받지만 할 일은 없다.
  - 차례: 판은 한 커밋이다(`doc-edition` §A) — `Q-564` 를 먼저 커밋해 두면 판 커밋에 섞이지 않는다.

## 7. 따르는 저장소 영향

- **할 일 없음**(예측) — 두 항목 모두 규격 저장소의 도구 · 문서만 바꾼다. 따르는 저장소는 규격 저장소의 `check_all` · `gen_tags` 를 그대로 부르므로 새 인자를 «쓸 수 있게» 될 뿐이다.
- `doc-split` 이 바뀐 차례는 배포(`sync_all`) 뒤 모든 CLI 에서 보인다 — 따르는 저장소에서 나누기를 할 때 `--file` 을 쓰게 된다.
- **«남은 것» 후보**(이 묶음 밖 · 닫을 때 [대기열문턱]<!--r404547156753--> 로 가른다): `--sync-refs` 도 저장소 전체를 돈다 — 계획 밖 파일 금지선에서 같은 일이 날 수 있는지는 재지 않았다(확신도: 미검증).

## 8. 결과

- `Q-564` — 안 (가) 그대로 · [Phase 322](../../Implementation/rule_monitoring/doc_checker/feature_task/phase_322.md)<!--r167235312485-->.
- `Q-561` — 안 (다) 그대로 · 꼴 일곱도 4.2 절 표대로 · 요구 [SR-260]<!--r774861610766--> 신설 · 설계 [DD-TT-04]<!--r525482671308--> 한 문단 · [Phase 61](../../Implementation/tag_tool/gen_tags/feature_task/phase_61.md)<!--r739521122985-->.
- 계획과 다른 것(«변경 대상» 이 세 번 늘었다 · 사전 늦음 · 착수 오탐)은 [결과 보고](walkthrough.md)<!--r564786860571--> 1 절이 갖는다 · 판은 예측대로 안 올렸다.

## 변경이력

- **2026-12-05 (6차)** — 닫았다 — `status: closed` · 8 절 결과 · 3 절 · 4 절 제목의 닻을 완료 852차로 넘겼다(조정자 «Q-561 묶음 닫기 승인» · «Q-561 묶음 들이기 단계 시작» · Claude Opus 5.5).

- **2026-12-05 (5차)** — «변경 대상» 의 `Q-561` 몫에 안내서 둘(갈래 표 · 생성기 깊이 보기)과 그 변경이력 자리를 더했다 — 계획 점검 물음 «바꾸는 명령을 설명하는 안내서가 있나» 를 계획 단계에서 놓쳤다 · 조정자 «Q-561 사전 늦음 — (가) · 안내서 둘 추가 승인»(Claude Opus 5.5).

- **2026-12-05 (4차)** — «변경 대상» 의 `Q-561` 몫에 설계 진입 파일의 `implements` 와 이행 선언 4.2 절 행을 더했다 — 요구를 «받는» 선언이 그 두 자리에 있어 `D25` 가 설계 문단만으로는 꺼지지 않았다 · 조정자 «Q-561 SDD 승인 · implements · 4.2 행 추가 승인»(Claude Opus 5.5).

- **2026-12-05 (3차)** — «변경 대상» 의 `Q-561` 몫에 원천 표와 이행 선언을 더하고 SyRS 변경이력의 경로를 실제 자리(`documents/SyRS/CHANGELOG.md`)로 고쳤다 — 조정자 «Q-561 SyRS 승인 · 원천 · 이행 선언 추가 승인»(Claude Opus 5.5).

- **2026-12-05 (2차)** — 착수 — 조정자 «Q-561 묶음 계획 승인»(물음 넷 권고대로) · 예정 두 행을 지우고 닻을 3 절 · 4 절 제목으로 옮겼다 · 머리글 «대기열» · «이 걸음» · «변경 대상» 을 맞췄다(Claude Opus 5.5).

- **2026-12-05** — 작성 — 계획 단계 멈춤 «Q-561 묶음 계획»(Claude Opus 5.5 · 작업자 AI 세션).

## 용어 요약표

| 용어 | 쉬운 설명 |
|---|---|
| 링크 전환(`--convert-links`) | 열쇠 없는 `.md` 링크 뒤에 목적지 파일의 숨은 번호를 붙이는 `gen_tags` 모드 |
| `SKIP_IF_MISSING` | `check_all` 이 «그 파일 · 폴더가 없으면 이 단계를 조용히 건너뛴다» 를 적은 표 |
| `TABLE_REL` | 규격버전 이행표의 경로 상수 — `scripts/migration_table_path.py` 하나에 있다 |
| 계획 밖 파일 금지선 | 계획서 «변경 대상» 에 없는 파일을 고치면 먼저 멈추는 규율 |
| 조율형 `Works` | 계획 · 경위는 `Works/` 에, 코드 몫은 `Implementation` Phase 에 두는 묶음 |
| 착수 들이기 | «진행 중» 한 줄과 작업 문서 첫 꼴을 원래 작업 폴더로 넣는 걸음 |
| fast-forward | 앞선 가지의 커밋을 그대로 이어 붙여 합침 커밋을 만들지 않는 합침 |
