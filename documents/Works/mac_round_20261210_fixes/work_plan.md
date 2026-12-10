---
type: work_plan
updated: 2026-12-10
status: closed
tag: t522437342963
---

# Mac 회차(2026-12-10) 지적 고침 · 다시 내보내기 · Mac 재측정 — 계획

> **계획 승인을 받았다**(2026-12-10 · 사람 «aas Mac 지적 계획 승인 — 물음 1~4 권고대로» · 조정자 전달) — 물음 넷 모두 권고 · 판정표는 4 절, 물음은 11 절이다.

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **대기열** | 닫는 항목 없음 — 사람의 직접 결정이다(1 절) · 이 일이 대기열에 셋을 «등록» 할 것을 권고한다(7 절) |
| **이 걸음** | 계획 승인 · 장부 번호를 채움 — 다음은 착수 들이기(사람의 «aas Mac 지적 착수 들이기 시작» 을 조정자가 전한 뒤) |
| **승인** | 2026-12-10 · 사람의 원문(조정자 전달) «aas Mac 지적 계획 승인 — 물음 1~4 권고대로» — 물음 1 범위 R1 · R2 · R4 · G1 ~ G3 · 물음 2 `IT-49` 에 hook 경로(시험 계획 층에서 멈춤) · 물음 3 이웃 묶음(`aas-worker-20261210-4`)이 먼저 들어가고 이 묶음을 그 위에 들인 뒤 한 번만 내보냄 · 물음 4 대기열 세 행 모두 |
| **변경 대상** | 계획 단계 — `documents/Works/mac_round_20261210_fixes/work_plan.md` · `documents/Works/mac_round_20261210_fixes/work_task.md` · `documents/Works/mac_round_20261210_fixes/walkthrough.md` · `documents/Project_Task.md`(«진행 중» 한 줄 — 착수 들이기 때).<br>작업 단계 — `hooks/doc_check_notice.py` · `hooks/session_close_notice.py` · `scripts/seed_docs.py` · `documents/documentation_system/templates.md`(`works_index` 견본) · `skills/doc-work/references/queue_closing.md` · `documents/Guide/public_export.md` · 새 시험 둘(`tests/test_hook_doc_language.py` · `tests/test_seed_works_index.py` — 이름은 작업 단계에서 정한다) · `documents/Integration_Test/Integration_Test.md`(`IT-49` 행) · Phase 둘(`documents/Implementation/rule_monitoring/hooks/feature_task/phase_177.md` · `documents/Implementation/documentation_system/seed_tool/feature_task/phase_19.md`)과 그 진입점 색인(`documents/Implementation/rule_monitoring/hooks/feature_task.md` · `documents/Implementation/documentation_system/seed_tool/feature_task.md`) · `documents/Project_Task.md`(«예정» 세 행) · `documents/.doc_provenance.json`(신선도 기준선 — 쌍마다 읽고 판정한 뒤 하나씩 찍는다 · 2026-12-10 조정 쪽 판단) · 신선도 판정에서 «고침» 으로 나온 문서(나오면 — 사슬 문서면 멈춘다 · 2026-12-10 판정: `documents/Guide/system_internals.md` · `documents/Guide/system_internals/041_hook_deep_dive.md`) · `documents/Implementation/rule_monitoring/hooks/feature_plan.md`(`implements` 에 `DD-RM-91` · 2026-12-10 조정 쪽 판단).<br>들이기 단계 — `documents/Project_Task.md`(«진행 중» 줄 지움) · `documents/Project_Task/completed_871_900/` 의 완료 항목 하나 · 생성물(`documents/Works/README.md` 색인 · Tag 사전 두 벌 · 완료 색인).<br>공개 — `documents/secret/level_2/public_export/pushes.tsv`(보낼 때 도구가 한 줄 더한다) |
| **사슬 층** | 시험 계획 한 층(`IT-49` 의 방법 · 판정에 hook 경로 · 멈춤 «aas Mac 지적 시험 계획 멈춤») · 요구 · 운용 · 설계는 고치지 않는다(3 절) |
| **사슬 항목** | 고치는 것 `IT-49` · 신설 없음 |
| **필요한 번호** | 장부에서 받았다(2026-12-10 · 조정자 전달 · 물결 2 · 들이기 순서 `-4` → `-5`) — Phase `rule_monitoring/hooks` 177(R1) · `documentation_system/seed_tool` 19(R2) · 대기열 `Q-582`(S1) · `Q-583`(en 머리글 표 머리) · `Q-584`(스크립트 쪽 문서 언어 묶음) · 완료 차수 1(들이기 때) · 요구 · 시나리오 · 설계 항목 · 시험 항목 신설 0 |
| **겹침** | 이웃 묶음 `aas-worker-20261210-4`(README 영상 목록)의 계획서 «변경 대상» 과 겹치는 파일 — `documents/Project_Task.md`(«진행 중» · «예정» 행) · `documents/Project_Task/completed_871_900/`(완료 항목 · 구간 파일) · 생성물(`documents/Tag.md` · `documents/documentation_system/Tag.md` · `documents/Works/README.md` · 완료 색인) · `documents/secret/level_2/public_export/pushes.tsv` — 코드 · 안내 · 시험 계획은 겹치지 않는다 · 이웃이 먼저 들어가므로 들이기 때 기준 가지를 합치고 생성물은 다시 짓는다 |
| **제공 · 필요** | 제공 없음(새 명령 · 함수 · 낱말 없음) · 필요 `check_docs.bind_languages`(이미 있다 — hook 이 그것을 부른다) |
| **판 올림 예측** | 안 올림 — `templates.md` 견본 한 곳의 꼴만 고친다 · 닫기에서 다시 판정한다(8 절 · 확신도: 추정) |
| **검사 무게** | 보통 — hook 둘과 seed 도구의 코드 · 시험 둘 · 사슬 문서 하나(시험 계획 한 행) · `check_all` 13단계(회귀 시험)가 돈다 |
| **다시 내보낼 등급** | A — `hooks/**` 를 고친다(9 절) |
| **작업 폴더** | 떼어 낸 작업 폴더 `<data>\0.spec_worktrees\aas-worker-20261210-5` · 가지 `aas-worker-20261210-5` · 바탕 `3c2c114a6`(원래 작업 폴더 `main` = `origin/main`) · 같은 저장소에 열린 묶음 하나(`aas-worker-20261210-4` · README 영상 목록 공개 준비 — 그 가지의 파일은 건드리지 않는다) |
| **자리 판정** | `doc-place` 1-b단계 «이 작업으로 종료된다»(지적을 고치고 다시 재면 끝난다) · 자리가 여럿이고(Feature 둘 · Guide · skill) 병렬 묶음의 계획 단계라 `Works/<issue>/` 에 둔다 — Phase 번호를 받으면 5 절 조율표로 잇는다 |
| **진척** | [work_task.md](work_task.md)<!--r934112868200--> · 결과는 [walkthrough](walkthrough.md)<!--r987148891220--> |
| **작성** | 2026-12-10 · Claude Opus 5.5(작업자 AI 세션 · 떼어 낸 작업 폴더 `aas-worker-20261210-5`) |

---

## 1. 배경 — 사람이 정한 것

**사람의 원문**(2026-12-10 · 조정자 AI 세션 창 · 조정자 전달): «이번에 고치고 Mac에서 다시 측정한후 공개하는 것으로 한다.»

조정 쪽 풀이(사람의 원문이 아님): ai-vv-dev 공개 전 Mac 회차(2026-12-10)에서 나온 지적을 이번 공개 전에 고친다 → 다시 내보내기 → Mac 재측정 → 공개.
어느 항목을 «이번에» 고칠지는 이 계획서의 판정과 사람의 계획 승인이 정한다.

**Mac 회차의 결과**(조정자 노트에서 옮김 · git 밖 원본은 Mac `~/mac_round_20261210/logs/`):

- 받은 사본: 공개 사본 `4b612568`(원본 `55e85cb45` · 가지 `aas-worker-20261210-4`) · bundle 로 USB 옮김.
- 네 단계 모두 통과 — (0) bundle · (1) M2/M3 여덟 관문(뺀 닻 목록을 준 재실행) · (2) M5 두 셸 · (3) Claude Code 회차 다섯 걸음 · 실제 홈 10곳 앞뒤 같음.
- 지적은 결함 둘(R1 · R2) · 후보 몇(R3 · R4 · G1 ~ G3 · S1) · 관찰 하나 — 판정은 4 절.

## 2. 범위

| 넣는다(권고) | 빼고 대기열로(권고) |
|---|---|
| R1 — hook 두 파일이 문서 언어를 묶는다 | R3 — 이미 `Q-579` 로 올라 있다 |
| R2 — seed 가 `Works/README.md` 에 견본 행 · 표 머리 꼬리를 심지 않는다 | S1 — skill 설명 예산(크다 · 새 대기열) |
| R4 — 첫 완료 구간을 열 때 `entrypoint: directory` 안내 | 관찰 — en 머리글 표 머리 낱말(경미 · 새 대기열) |
| G1 · G2 · G3 — 내보내기 안내에 bundle 로 옮기기 · `--verify` 최소 열쇠 | R1 의 같은 꼴 후보 — 스크립트 쪽 importer(미확인 · 새 대기열) |

## 3. 사슬 판정

**판정 한 줄 — 이 작업이 끝나면 시스템이 «하는 일» 이 달라지나**([doc-work §1.3]<!--r194771593753-->).

- R1 · R2 는 **이미 있는 규범을 코드가 못 지킨 것**이다 — 규범 문장은 그대로다.
  - 근거: 설계 [DD-RM-91]<!--r358318052856--> «문서 언어를 읽는 차례 — 그 문서 루트의 `doc_language`» · 설계 [DD-DS-13](../../SDD/040_SDD_documentation_system/031_seed.md)<!--r612952399365--> «뽑아 심을 때 걷는 것» 표의 «운영 문서 — 본문의 예시를 걷는다».
  - 결과: 요구 · 운용 · 설계 층은 열지 않는다.
  - 확신도: 두 규범 문장을 직접 읽고 판정했다.
- **시험 계획은 한 행이 걸린다**(물음 2) — 되풀이 시험 [IT-49]<!--r640883089997--> 가 «영어로 정한 임시 project 에서 생성기와 검사를 돈다» 만 재고 hook 경로를 안 잰다.
  - 근거: R1 이 그 빈자리로 빠져 Mac 에서야 드러났다.
  - 대응(권고): `IT-49` 의 방법 · 판정에 «같은 문서를 hook(`hook H2` · `hook H8`)으로 고쳐도 지적이 전체 검사와 같다» 를 더한다 — 사슬 문서라 그 층에서 멈춰 사람의 검토를 받는다.
- R4 · G1 ~ G3 은 **적고 부르는 법**(skill · Guide)이다 — 사슬 밖.

## 4. 지적 판정표

**판정은 코드 · 문서를 직접 열어 내렸다**(2026-12-10 · 바탕 `3c2c114a6`).

### 4.1 한눈에

| # | 판정 | 사용자에게 닿나 | 권고 |
|:-:|---|---|---|
| R1 | **결함** — 같은 원인이 hook 하나 더(`session_close_notice.py`) | 닿는다 — `doc_language` 가 `ko` 가 아닌 저장소의 모든 편집 | **이번에** |
| R2 | **결함** | 닿는다 — seed 로 새로 들이는 모든 사용자 | **이번에** |
| R3 | 결함 아님(설계대로 · 알림 있음) — 개선 후보는 이미 `Q-579` | 분류 번호를 켠 사용자만 · seed 가 미리 알린다 | 대기열(`Q-579` 그대로) |
| R4 | 안내 빠짐 | 닿는다 — seed 한 project 의 첫 완료 마감 한 번 · 지적에 고칠 말이 함께 나온다 | **이번에**(한 줄) |
| G1 | 안내 빠짐 — 안내에 bundle 옮기기가 아예 없다 | 내보내는 사람만 | **이번에**(재측정이 그 길을 쓴다) |
| G2 | 안내 빠짐 | 내보내는 사람만 | **이번에** |
| G3 | 안내 빠짐(코드는 «사본 폴더 옆 목록» 을 이미 읽는다) | 내보내는 사람만 | **이번에** |
| S1 | 후보 — 우리 몫이 전체 예산의 일부 | 닿는다 — 설명이 잘려 skill 이 덜 불릴 수 있다(확신도: 추정) | 대기열(새) |
| 관찰 | 결함 아님(구조 낱말이 아니다) · 경미 후보 | en 사용자가 첫 표에서 본다 | 대기열(새 · 낮음) |

### 4.2 근거 — 결함과 안내 빠짐

**R1 — hook 이 «문서 언어» 를 묶지 않는다**

- 근거: `hooks/doc_check_notice.py:474`~`478` 은 표시 언어 `DL.bind` 만 부르고, 검사기 진입은 `scripts/check_docs.py:10306`~`10310` `bind_languages`(표시 언어 + `SW.bind_root` + `_build_struct_patterns`)를 부른다.
  - 구조 낱말 정규식(`CHANGELOG_HEADING` · `GLOSSARY_HEADING` · `COMPLETED_SECTION` · 머리글 표 열쇠 등 열세 개)은 import 때 한국어로 한 번 지어지고, 다시 지어야 그 루트의 언어를 받는다(`check_docs.py:10283`~`10304`).
  - 결과: en 저장소의 편집마다 `hook H2` 가 `W14` · `L2` · `D12` 거짓 지적을 낸다 — 같은 문서를 전체 `check_docs` 는 안 낸다(Mac 재현 · 조정자 코드 확인).
- **같은 원인의 hook 하나 더**: `hooks/session_close_notice.py:766` · `:810` 이 `check_docs` 를 import 해 `hook H8`(`check_project_task`)과 `hook H9`(`check_source_refs`)를 돌리는데, 그 파일의 묶음도 `:988` 의 `DL.bind` 뿐이다.
  - 결과: en 저장소의 `Project_Task.md` «완료» 절 이름(`section.done`)을 못 알아봐, 마감 때 `hook H8` 이 «늘었다» 를 잘못 낼 수 있다(확신도: 코드로 본 추정 · 재현은 작업 단계).
  - `hook H9` 의 `check_source_refs` 는 구조 낱말에 덜 기대나 같은 줄로 묶는다.
- 같은 꼴이 아닌 hook: `session_handoff_notice.py:87` 은 `Thresholds` 만 읽는다 · 나머지 hook(`agy_notice_drain` · `stdin_python_guard` · `surface_check_notice`)은 `check_docs` 를 import 하지 않는다.
- 고칠 길: 두 hook 이 그 문서 루트를 구한 뒤 `check_docs.bind_languages(root)` 를 부른다(작업 원칙 [WP-3.7]<!--r599264244146--> — 새 함수를 만들지 않는다).
  - `doc_check_notice` 는 `find_root(target)` 다음 · `session_close_notice` 는 `H8` · `H9` 판정 앞.
  - 바뀌는 파일: hook 두 파일 · 새 시험 하나 · Phase 하나(`rule_monitoring/hooks`).
- 시험: en 으로 정한 임시 project 에 seed → `OCD` · `glossary.md` 를 hook 입력으로 넘겨 `W14` · `L2` · `D12` 가 없음 · 같은 문서의 전체 `check_docs` 지적과 같음 · `Project_Task.md` 로 `hook H8` 이 조용함 · ko project 의 지적은 그대로.
- 스크립트 쪽의 같은 꼴 후보(미확인): `check_docs` 를 import 하는 스크립트 가운데 묶지 않는 것이 있다 — `gen_traceability.py` 가 `_boundary_reqs` · `_scenarios` · `_live_reqs` 를 쓴다(그 함수들이 import 때 지은 한국어 머리를 읽는지는 작업 단계에서도 열지 않는다) → 새 대기열 권고(7 절).

**R2 — seed 가 `works_index` 견본을 그대로 심는다**

- 근거: 견본(`documents/documentation_system/templates.md:1286`~`1288`)의 표가 첫 `##` 절 «앞» 에 있다 — 표 머리 끝에 «← 여기부터 생성기가 쓴다» 꼬리가 붙고 견본 행 `alias_target_mismatch` 가 있다.
  - seed 의 예시 걷기(`scripts/seed_docs.py:229` `strip_examples`)는 «첫 `##` 앞의 표 = 머리글 표» 로 보고 남긴다 → 견본 행과 꼬리가 그대로 심긴다.
  - 생성기(`scripts/gen_works_index.py:39` `TABLE_HEAD` · `:162`)는 꼬리 없는 표 머리를 글자 그대로 찾다가 못 찾아 문서 전체를 머리로 두고 새 표를 덧붙인다 → 표 둘.
- 규범: 설계 [DD-DS-13](../../SDD/040_SDD_documentation_system/031_seed.md)<!--r612952399365--> 이 운영 문서의 본문 예시를 «걷는다» 로 정했다 — 코드가 이 문서에서만 못 지켰다.
- 고칠 길 둘을 함께:
  - `strip_examples` 가 머리글 표를 «`<!--tag:head_table-->` 바로 아래 표» 로 알아본다 — 다른 표는 첫 `##` 앞이어도 머리 · 구분 행만 남긴다.
  - 견본의 «여기부터 생성기가 쓴다» 를 표 머리 꼬리에서 떼어, 같은 파일의 다른 생성물 견본(`templates.md:1068` · `:1074`)처럼 표 위 HTML 주석 줄로 옮긴다.
  - 바뀌는 파일: `scripts/seed_docs.py` · `templates.md` 한 견본 · 새 시험 하나 · Phase 하나(`documentation_system/seed_tool`).
- 시험: 빈 저장소에 seed → `gen_works_index.py` → 표가 하나 · 견본 행 없음 · `--check` 통과 · 다른 운영 문서(`Project_Task` · `Traceability`)의 머리글 표는 그대로 남음.

**R4 — 첫 완료 구간을 열면 `검사 D40`**

- 근거: seed 의 `Project_Task.md` 견본(`templates.md:1552`~`1556`)에는 `entrypoint` 가 없다 — 짝 폴더 `Project_Task/` 가 아직 없으니 맞다.
  - 첫 구간을 여는 안내(`skills/doc-work/references/queue_closing.md:80` «번호 구간이 없으면 `completed_001_030` 을 열고 …»)는 그때 `entrypoint: directory` 를 적으라고 하지 않는다 → 폴더가 생기는 순간 `D40`(`scripts/check_docs.py:6847`~`6861`).
  - 지적은 고칠 말(«`entrypoint: directory` 를 적는다»)과 함께 나온다 — 막히지는 않는다.
- 고칠 길: `queue_closing.md:80` 의 그 문장에 «그때 `Project_Task.md` 머리에 `entrypoint: directory` 를 적는다(`검사 D40`)» 를 더한다.
  - seed 견본에 미리 넣는 길은 버린다 — 짝 폴더가 없는데 선언하면 다른 진입점 검사(`D38` · `D39` 계열)와 어긋난다(확신도: 추정 — 작업 단계에서 그 검사 문장을 대 본다).

**G1 · G2 · G3 — 내보내기 안내에 «bundle 로 옮기기» 가 없다**

- 근거: `documents/Guide/public_export.md` 에 `bundle` 이 한 번도 안 나온다 — Mac 회차는 그 길을 안내 밖에서 밟았다.
  - G1: `git bundle verify` 는 저장소 안에서만 돈다(git 2.54 · «need a repository»).
  - G2: `--verify` 도 `load_rules`(`scripts/export_public.py:95`~`104`)가 `noreply` 를 요구한다 · 출력 자리를 안 주면 `out_root` 도 요구한다(`:632`~`645`) — 안내 «1. 준비» 절의 표(`public_export.md:25`)는 열쇠를 모아 적을 뿐 «`--verify` 만 하는 장치의 최소» 를 가르지 않는다.
  - G3: 출처가 폴더이면 그 «옆» 의 `excluded_anchors.txt` 를 읽고, 아니면 받은 clone 의 원격 `history-map` 을 찾는다(`scripts/export_public.py:1045`~`1063`) — bundle 파일을 출처로 주면 둘 다 없다 → 시험 07(tag-peek)이 실패.
- 고칠 길(코드 없음 — 안내만):
  - «5. 1겹 검증» 절에 «다른 장치로 bundle 로 옮길 때» 소절 — 보내는 쪽 `git bundle create` 와 함께 회차의 `excluded_anchors.txt` 를 옮긴다 · 받는 쪽은 빈 폴더에 `git clone <bundle> copy` 로 풀고 그 옆에 목록을 둔다(clone 이 bundle 을 검증한다 — 따로 `verify` 하려면 `git init` 한 빈 저장소 안에서) · `--verify --source <그 폴더>\copy`.
  - «1. 준비» 절에 «`--verify` 만 하는 장치의 최소 열쇠 — `noreply` · `out_root`(값은 그 장치의 것)» 한 줄.
  - 코드로 받는 길(bundle 파일 옆의 목록도 읽기 · `--verify` 에서 `noreply` 를 안 요구)은 버린다 — 안내 두 줄로 되고 내보내는 사람만 닿는다.

### 4.3 근거 — 결함 아님 · 후보

**R3 — 분류 번호를 켜고 seed 하면 예시 `OC-0001` 에 `D70`**

- 근거: 설계 [DD-DS-13](../../SDD/040_SDD_documentation_system/031_seed.md)<!--r612952399365--> 의 «작성예시 항목의 번호» 행이 «옛 꼴 그대로 둔다 · 켰을 때 `D70` 이 운다고 알린다» 로 정했다 · seed 가 그 알림을 찍는다(`scripts/seed_docs.py:842`~`843` · 메시지 `seed.category_example_ids`).
- 개선 후보(예시 번호를 짚지 않게)는 이미 대기열 [Q-579](../../Project_Task/completed_871_900/entry_2026-12-10_q579_en_seed_residue.md)<!--r330793819567--> 다 — 사람이 오늘 «후속 셋 등록» 으로 올렸다.
- 권고: 이번에 넣지 않는다 — 켠 사용자만 닿고 미리 알린다.

**S1 — skill 설명 예산 초과**

- 근거: Mac 의 Claude Code 가 «49 skills, 34473 chars > 30000 budget» 을 냈다 · 이 저장소 skill 21개의 `name` + `description` 은 13,336자다(2026-12-10 스냅샷 · 바탕 `3c2c114a6`).
  - 나머지는 그 장치의 다른 plugin · 기본 skill 이다 — 우리 몫만 줄여도 장치마다 결과가 다르다.
  - 긴 것: `doc-coordinate` 1,014 · `doc-edition` 989 · `doc-adopt` 815 · `doc-sdd` 812(자).
- 고칠 길: 설명마다 «언제 부르나» 를 남기고 줄인다 — 21개 문장 · 사용 시점 낱말을 다시 쓰는 일이라 크다 · 줄인 뒤 직접 호출로 인식 확인(직접 호출 · [`Guide/verify.md`](../../Guide/verify.md)<!--r285635143294--> 의 인식 확인 절)도 든다.
- 권고: 새 대기열 — 트리거는 «다음 skill 설명을 고칠 때 · 또는 잘림이 skill 인식을 떨어뜨린 사례가 나올 때».

**관찰 — en 저장소에서도 머리글 표 머리 `| 항목 | 내용 |` 이 한국어**

- 근거: 구조 낱말표(`scripts/struct_vocab/en.json`)에 머리글 표 «열 이름» 이 없다 — 검사는 첫 열 «열쇠» 만 읽고 머리 줄은 안 읽는다(검사 통과와 맞다).
  - 본문을 옮기는 일은 `doc-language` 가 seed 뒤에 맡는다 — 그 skill 의 옮김에서 이 줄이 빠졌는지는 Mac 기록을 보지 않아 모른다(확신도: 미확인).
- 권고: 새 대기열(낮음) — «머리글 표 머리 줄을 구조 낱말표에 두어 seed 가 문서 언어로 심는다» 를 후보로.

**조정 쪽이 «결함 아님» 으로 둔 다섯** — `hook H12` 가 `python3 -` 를 막음(설계) · G1 이 실제 `~/.claude/CLAUDE.md` 로 판정(`doc-adopt` 의 장치 판정 한계) · `hooks.json` `$comment` warning(지난 회차 남은 후보 7) · `R1:skip(en)` · 사본을 `ws/` 아래로 옮김(출력 자리 규칙). 이 계획은 그 판정을 그대로 받는다 — 다시 열지 않았다.

## 5. 차례

**작업 단계는 조정자의 «작업 단계 시작» 뒤에만 든다.** Phase 번호를 받으면 아래 표의 «자리» 칸을 채운다.

| 차례 | 무엇 | 자리 |
|:-:|---|---|
| 1 | (물음 2 권고면) 시험 계획 `IT-49` 행 — 고치고 **멈춤 «aas Mac 지적 시험 계획 멈춤»** · 사람 검토 | `Integration_Test.md` |
| 2 | R1 — hook 두 파일 · 새 시험 · 회귀 | `rule_monitoring/hooks` Phase 177 |
| 3 | R2 — `seed_docs.py` · 견본 · 새 시험 · 회귀 | `documentation_system/seed_tool` Phase 19 |
| 4 | R4 — `queue_closing.md` 한 문장 | 이 진척 |
| 5 | G1 ~ G3 — 내보내기 안내의 «1. 준비» · «5. 1겹 검증» 절 | 이 진척 |
| 6 | 대기열 세 행(권고대로면) · 판 판정(`doc-edition` 의 내는 쪽) · `check_all` · walkthrough · 닫기 | 이 폴더 |
| 7 | 들이기 단계(조정자의 «들이기 단계 시작» 뒤) — 기준 가지 합치기 · 장부 `land` · 완료 항목 · 생성기 · `check_all` · fast-forward · `sync_all` · 배포 행렬 시험 · push | 원래 작업 폴더 |
| 8 | 다시 내보내기 — 등급 A · 관문 · 공개 전 검토 · 1겹 → bundle 을 Mac 으로(5 의 새 안내대로) | 출력 폴더 |
| 9 | Mac 재측정(사람이 Mac 에서 돈다) — 10 절 M 항목 | Mac mini |
| 10 | 멈춤 «ai-vv-dev 공개 내보내기 승인» → 보내기 · tag(사람) | 공개 원격 |

**회귀**: R1 · R2 는 코드라 `check_all` 13단계(전체 시험)가 돈다 · 특히 `test_hook_h2_*` · `test_hook_h8_closing` · `test_notice_struct_words` · `test_seed_*` · `test_gen_works_index` 를 먼저 돈다.
긴 회귀는 뒤에서 돌려 파일로 받고 종료 코드를 따로 남긴다.

## 6. 바꾸지 않는 것

- 요구 · 운용 · 설계 문서 — 3 절.
- `export_public.py` 의 코드 — G1 ~ G3 은 안내로 받는다(4.2).
- 이웃 묶음 `aas-worker-20261210-4` 의 파일(README · 공개 준비 커밋 셋) — 그 묶음이 먼저 들어가면 기준 가지를 합치고 회귀를 돈다.

## 7. 대기열 세 행 — 등록 초안(권고대로면 작업 단계에서)

번호는 장부에서 받았다 — (가) `Q-582` · (나) `Q-583` · (다) `Q-584`(2026-12-10 · 조정자 전달).

| 초안 | 목적 | 트리거 |
|---|---|---|
| (가) skill 설명 예산 | skill 설명이 Claude Code 의 목록 예산(30,000자)에 잘리지 않게 줄인다 — 우리 몫 13,336자(2026-12-10) | 다음 skill 설명을 고칠 때 · 잘림이 skill 인식을 떨어뜨린 사례가 나올 때 |
| (나) en 머리글 표 머리 | 머리글 표 머리 줄 «항목 · 내용» 을 구조 낱말표에 두어 seed 가 문서 언어로 심는다 | 다음 `doc-language` · 구조 낱말표를 고칠 때 |
| (다) 스크립트의 문서 언어 묶음 | `check_docs` 를 import 하는 스크립트(`gen_traceability.py` 등)가 구조 낱말을 쓰면 `bind_languages` 로 묶는지 잰다 | en project 에서 그 생성기 · 검사가 거짓을 낼 때 · 또는 다음 `check_docs` import 쪽을 고칠 때 |

## 8. 판 판정 예측

- `templates.md` 는 규격 문서다 — 견본 한 곳의 꼴을 고친다([판올림판정]<!--r822839541044--> 대상).
- 예측: 안 올린다 — 따르는 저장소가 밟을 것이 없다(이미 심긴 `Works/README.md` 는 생성기가 다시 쓴다 · 규범 문장은 그대로).
- 확신도: 추정이다 — 작업 단계 닫기에서 `doc-edition` 의 내는 쪽 절차로 판정하고 판정 한 줄을 walkthrough 에 남긴다.

## 9. 다시 내보낼 때의 등급

- **A 다** — `hooks/**` 를 고친다([공개 안내](../../Guide/public_export.md)<!--r172115493465--> 의 «4. 등급 판정» 표 · [ADR-0043](../../Decisions/0043_release_verification_tiers.md)<!--r860753275525-->).
- 이웃 묶음의 공개 준비 커밋 셋도 같은 내보내기에 실린다 — 순서는 조정자가 정한다(물음 3).

## 10. Mac 재측정 — 잴 것

**지난 회차와 같은 네 단계를 다 돈다** — (0) bundle · (1) M2/M3 여덟 관문 · (2) M5 두 셸 · (3) Claude Code 회차 · 실제 홈 앞뒤 대조.
그 위에 이번에 고친 자리를 따로 잰다.

| M 항목 | 무엇을 | 통과 |
|---|---|---|
| M-R1a | `doc_language: en` 으로 정한 빈 저장소에 seed → Claude Code 에서 `OCD` · `glossary.md` 를 고친다 | `hook H2` 알림에 `W14` · `L2` · `D12` 거짓이 없다 · 같은 문서의 `check_docs` 와 같다 |
| M-R1b | 같은 저장소에서 `Project_Task.md` 를 고치고 턴을 끝낸다 | `hook H8` 이 «늘었다» 를 내지 않는다 |
| M-R2 | 빈 저장소에 seed → `gen_works_index.py` → `--check` | 표가 하나 · 견본 행 없음 · `--check` 통과 |
| M-R4 | 같은 저장소에서 안내대로 첫 완료 구간을 연다 | `D40` 이 없다 |
| M-G | 새 안내(«5. 1겹 검증» 절의 bundle 소절) 대로 bundle · 목록을 옮겨 `--verify` 를 최소 열쇠로 돈다 | 뺀 닻 목록을 손으로 주지 않고 시험 07 통과 · `bundle verify` 오류 없음 |
| M-S1 | Claude Code 회차에서 «Skill listing over budget» 줄을 옮겨 적는다 | 판정 없음 — 수치만(대기열 (가)의 자료) |

## 11. 물음 — 권고와 다른 안

답의 예에 멈춤 이름을 넣는다 — 예: «aas Mac 지적 계획 승인 — 물음 1~4 권고대로».

| # | 물음 | 권고 | 다른 안 |
|:-:|---|---|---|
| 1 | «이번에» 범위 | R1 · R2 · R4 · G1 ~ G3(2 절 왼쪽) | R1 · R2 만 — 안내 넷은 대기열(재측정 M-R4 · M-G 를 뺀다) |
| 2 | 시험 계획 `IT-49` 에 hook 경로를 더하나 | 더한다 — R1 이 빠진 자리가 그것이다 · 사슬 한 층 멈춤이 는다 | 회귀 시험만 더하고 시험 계획은 그대로 |
| 3 | 이웃 묶음(README 영상 목록)과의 차례 | 이웃 묶음이 먼저 들어가고, 이 묶음이 그 위에 들어간 뒤 한 번만 내보낸다 | 이웃 묶음을 먼저 내보내고 이 묶음을 다음 공개로 |
| 4 | 대기열 세 행 (가) · (나) · (다) | 셋 다 등록 | 일부만 · 등록 안 함 |

## 12. 되돌리기

- 코드 고침은 Phase 마다 커밋 하나다 — 그 커밋을 되돌리면 된다(hook 두 파일 · seed 한 파일 · 견본 한 곳).
- 안내 고침은 문서 두 곳이다 — 되돌려도 코드에 영향이 없다.

## 변경이력

- **2026-12-10 (5차)** — 닫았다 — 결과는 [walkthrough](walkthrough.md)<!--r987148891220--> 가 갖는다 · 완료 873차(Claude Opus 5.5).

- **2026-12-10 (4차)** — «변경 대상» 에 `rule_monitoring/hooks` 계획서를 더했다(조정 쪽 판단)(Claude Opus 5.5).

- **2026-12-10 (3차)** — «변경 대상» 에 신선도 기준선 파일 · 판정에서 «고침» 으로 나온 Guide 둘의 경로를 적었다(Claude Opus 5.5).

- **2026-12-10 (2차)** — 계획 승인 · 장부 번호(Phase 둘 · 대기열 셋) · «판 올림 예측» 첫 마디 · «겹침» 행. 사람의 원문(조정자 전달) «aas Mac 지적 계획 승인 — 물음 1~4 권고대로»(Claude Opus 5.5).

- **2026-12-10** — 최초 작성(계획 단계 · 판정표 · 물음 넷 · Claude Opus 5.5).

## 용어 요약표

| 용어 | 쉬운 설명 |
|---|---|
| 문서 언어(`doc_language`) | 그 저장소의 문서 본문 언어 — 검사가 구역 제목 같은 구조 낱말을 그 언어로 찾는다 |
| 표시 언어 | 검사 · hook 이 알림 문장을 찍는 언어 — 문서 언어와 따로 묶는다 |
| 구조 낱말 | 검사 · 생성기가 글자 그대로 찾는 말(구역 제목 · 머리글 표 열쇠) |
| 견본(templates) | seed 가 뽑아 심는 문서 본보기 |
| bundle | git 저장소를 파일 하나로 싸서 네트워크 없이 옮기는 꼴 |
| 뺀 닻 목록 | 공개본에서 뺀 문서에 있던 숨은 번호 목록 — 시험이 «의도된 부재» 를 가른다 |
| 등급 A | 운영체제 갈림길 코드가 바뀐 릴리스 — Mac 회차를 거친 뒤 보낸다 |
| 들이기 단계(landing) | 떼어 낸 가지의 커밋을 원래 작업 폴더로 넣는 단계 |
