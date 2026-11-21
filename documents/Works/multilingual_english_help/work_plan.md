---
type: work_plan
updated: 2026-11-21
status: closed
tag: t313889720028
---

# 묶음 Q-509-2-5 — 도구 도움말(`--help`)과 영어 사전 마무리 · 계획

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **대기열** | `Q-509 의 일부` — 구현 묶음 2-5 만 · 묶음 3(문서 언어 · 변경 계약 문장 · 표면 검토 기록 파일의 값) · `Q-512` · `Q-519` 는 이 계획 밖 |
| **변경 대상** | `scripts/check_all.py` · `scripts/check_answer.py` · `scripts/check_change_contract.py` · `scripts/check_doc_staleness.py` · `scripts/check_docs.py` · `scripts/check_surface.py` · `scripts/export_public.py` · `scripts/normalize_frontmatter.py` · `scripts/number_ledger.py` · `scripts/relink_docs.py` · `scripts/replay_hook.py` · `scripts/repo_plugin.py` · `scripts/seed_docs.py` · `scripts/spec_worktree.py` · `scripts/sweep_candidates.py`(`--help` 의 도움말 · 설명) |
| **변경 대상** | `scripts/gen_changelog_index.py` · `scripts/gen_code_map_index.py` · `scripts/gen_completed_index.py` · `scripts/gen_migration_table.py` · `scripts/gen_module_task.py` · `scripts/gen_surface_prompt.py` · `scripts/gen_tags.py` · `scripts/gen_traceability.py` · `scripts/gen_undecided.py` · `scripts/gen_work_task_index.py` · `scripts/gen_works_index.py` · `scripts/measure/count_c2_target.py` · `scripts/measure/count_c2_volume.py` · `scripts/measure/count_record_tables.py` · `skills/doc-split/scripts/split_verify.py`(같은 몫 · `gen_tags.py` 는 화면에 끼우는 값 셋도 — 물음 5) |
| **변경 대상** | `scripts/display_language.py`(도움말을 만들기 전에 `--root` 를 미리 읽어 언어를 묶는 함수 하나 — 물음 2) · `scripts/messages/ko.json` · `scripts/messages/en.json`(이름 `<도구>.help.*` · en 안 한글 정리 — 물음 5) |
| **변경 대상** | `tests/test_help_language.py`(새 시험 — 도구마다 `--help` 를 ko · en 으로 돌려 이름이 같고 문장만 다른지) |
| **변경 대상** | `skills/doc-coordinate/SKILL.md` · `skills/doc-adopt/SKILL.md` · `skills/doc-seed/SKILL.md` · `skills/doc-edition/SKILL.md` · `skills/doc-migrate/SKILL.md`(알림 문장을 글자로 찾으라는 자리를 검사 코드 · 표지로 — 3 절) · `skills/doc-language/SKILL.md`(«하지 않는 것» 절의 전제 문장 · 표시 언어 한 줄) |
| **변경 대상** | `documents/Guide/system_internals.md`(`.doccheck.json` 키 표에 `display_language` · `doc_language` 행) · `documents/Guide/support_and_limits.md`(«설치 안내의 언어» 행을 표시 언어 전체로 넓힘 · PowerShell 주석 도움말 행 — 물음 3) · `documents/Guide/invocation_map.md`(`.doccheck.json` 열쇠 표에 `display_language` 한 행) |
| **변경 대상** | `documents/Implementation/rule_monitoring/display_language/feature_task/phase_06.md`(새 Phase — 장부 발급 `Phase-rule_monitoring.display_language-6`) · `documents/Implementation/rule_monitoring/display_language/feature_plan.md`(만드는 차례 3 의 진행) |
| **변경 대상** | `documents/Works/multilingual_english_help/work_plan.md` · `documents/Works/multilingual_english_help/work_task.md` · `documents/Works/multilingual_english_help/walkthrough.md` |
| **고치지 않는 것** | 요구 · 설계 · 시험 계획(물음 2 가) — 나) 이면 설계 `260` 한 행이 «변경 대상» 에 든다 · `doc-verify` · `doc-ocd` · `doc-sdd` · `doc-syrs` 의 검사 코드 표(코드가 앞에 있어 언어와 무관하다 — 3 절) · en 안의 문서 구조 낱말과 규격 참조(묶음 3) · 답변 측정의 형식 규칙(`Q-519`) · 표면 검토자에게 보내는 물음과 기록 파일의 값(묶음 3) · `obsidian/chain-review`(`Q-512`) · PowerShell 주석 도움말(물음 3 가) |
| **들이기 단계에서 고칠 공유 파일** | `documents/Project_Task.md`(`Q-509` 칸 남은 몫) · `documents/.doc_provenance.json` · `.ledger/root/` |
| **들이기 단계에서 생성기가 맞출 파일** | `documents/Implementation/rule_monitoring/display_language/feature_task.md`(Phase 색인) · `documents/Tag.md` · `documents/Traceability.md` · `documents/Works/README.md` · `documents/Analysis/code_map/README.md`(지도 색인 — 지도가 본 코드가 바뀐 수 · 작업 단계 `check_all` 17단계가 알려 더함) |
| **들이기 단계의 배포** | skill 을 고치므로 생성기 «뒤» · `check_all` «앞» 에 `install/sync_all.ps1`(저장소 `CLAUDE.md` §1 불변식 2) |
| **제공 · 필요** | 제공 — 도구 30개의 `--help` 가 표시 언어로 · 이름 `<도구>.help.*` · 도움말 전 언어 묶기 함수 · skill 이 알림을 언어와 무관하게 가리킨다 · 필요 — 묶음 2-1 의 `display_language.bind` · `t` · `tests/message_assert.py` · 2-4b 의 표지 `[check_surface:round …]` |
| **사슬 항목** | 없음(물음 2 가 · 추정) — 설계 `DD-RM-88` ~ `90` 을 Feature `rule_monitoring/display_language` 가 이미 받는다 · 나) 이면 `DD-RM-89` 한 행(사슬 멈춤 하나) |
| **새 Feature** | 없음 |
| **조율** | 자리 판정은 `doc-place`(2026-11-21) — 고치는 것은 계속 사는 코드 · skill 이라 «계속 산다» 쪽이고 Phase 는 `rule_monitoring/display_language` 가 받는다 · 병렬 묶음의 계획 단계라 Phase 번호를 작업 단계에서 받으므로 계획서는 `Works/`(짝 묶음 2-1 ~ 2-4b 와 같은 자리) |
| **판 올림 예측** | 안 올림(추정) — 규격 · 검사 판정 · 설정 열쇠 · 기계용 출력 칸이 그대로다 · 도움말은 사람이 읽는 문장이다 · skill 본문은 규격이 아니다 · **결과(2026-11-21 들이기)**: 안 올렸다 — 규격 · 검사 판정 · 설정 열쇠 · 기계용 출력 칸이 그대로다(도움말은 사람이 읽는 문장) |
| **검사 무게** | 무거움 — 도구 30개의 `--help` 를 두 언어로 · 회귀 전체 · `check_all` · skill 배포(`sync_all`) |

**최종 업데이트:** 2026-11-21 · **작성자:** Claude (Opus 5.5) · 작업자 AI 세션 `aas_worker_20261121`(떼어 낸 작업 폴더 `aas-worker-20261120-e`)

---

## 1. 배경 · 목적

**왜 지금** — 대기열 `Q-509` 의 트리거 «사람이 구현 묶음 2-5 계획을 열 때» 가 왔다.
사람 «merge 완료 함. Q-509 2-5 계획 열기»(2026-11-21 · 조정자 AI 세션이 전함).

구현 묶음 2-1 ~ 2-4b 가 화면 알림을 사전으로 옮겼다.
그러나 도구의 `--help` 는 한국어뿐이고, skill 몇 곳은 알림 «문장» 을 글자로 찾으라고 적고 있다.
영어 저장소에서 그 자리는 조용히 어긋난다 — 영어 알림에 그 한국어 문장이 없기 때문이다.

**목적은 묶음 2(표시 언어)를 닫는 것이다.**
남은 출력(`--help`)을 사전으로 옮기고, en 문장을 사람이 표본으로 보고, 알림을 전제로 쓴 문장(skill · Guide)을 지금 동작에 맞춘다.

## 2. 남은 몫 — 다시 센 것(2026-11-21 셈)

**정본 둘이 말하는 범위가 다르다**(물음 1).

| 정본 | 2-5 로 적은 것 |
|---|---|
| `Q-509` 칸 | «영어 사전 · `--help`» |
| 상위 [계획서](../multilingual_display_lang/work_plan.md)<!--r650172987148--> 4 절 표 2-5 행 | en 카탈로그 채우기 · skill 의 알림 인용 9곳을 코드로(`doc-coordinate` 6 · `doc-work` 2 · `doc-adopt` 1) · `doc-language` 의 전제 문장 · Guide · 문장 약 830 |

`--help` 는 표에 없다 — 2-3 계획 물음 4 «가) 2-5 와 함께» 로 넘어왔다([2-3a 계획서](../multilingual_hook_notices/work_plan.md)<!--r942323487127--> 5 절).
앞 묶음이 넷 «남은 것» 으로 2-5 에 넘긴 것도 있다.
지난 셈(2026-11-20)을 옮기지 않고 코드에서 다시 셌다.

| 몫 | 지금(2026-11-21) | 어떻게 셌나 |
|---|---|---|
| en 사전 | **이름 1,534 모두 en 이 있다** · 빈칸 0 · ko 와 글자가 같은 것 9(자리표시 · 기호뿐이라 옮길 것 없음) | 두 사전의 이름 집합 대조 |
| en 안의 한글 | 92 이름 — 낱말 뒤에 영어 풀이를 붙인 것 39 · «» 로 인용한 것 22 · 백틱 안 24 · 맨 한글 7 | 한글이 든 en 문장을 꼴로 갈랐다 |
| en 표본 확인 | 사람이 본 것은 2-2 의 설치 안내뿐 — 2-3 ~ 2-4b 의 en 은 사람이 표본으로 보지 않았다(결과 보고 넷에 기록 없음) | 결과 보고 · 진척의 «표본» 검색 |
| `--help` | 도구 30개 · 한글 든 도움말 문자열 166(`help=` 146 · `description=` 20) · 그중 7개는 모듈 머리 설명(`__doc__`)을 설명으로 쓴다 | `argparse` 호출을 구문 트리로 훑었다 — 자리표시를 낀 문자열도 든다 |
| PowerShell 주석 도움말 | 9 파일 · 한글 든 줄 97(`install/` 6 · `adapters/` 3) — `Get-Help` 가 읽는다 · 사전을 쓸 수 없다 | `<# … #>` 안 `.SYNOPSIS` · `.DESCRIPTION` · `.PARAMETER` |
| skill 의 알림 인용 | 알림 문장 조각이 글자 그대로 든 줄 51 — 그중 **AI 가 그 문장을 출력에서 찾으라는 자리 7**(3 절) | ko 사전 문장을 자리표시로 잘라 한글 여덟 자 이상 조각을 skill `.md` 에서 찾았다 · 그 뒤 줄마다 읽었다 |
| 화면에 끼우는 한국어 값 | `gen_tags` 의 «미해소» · «형제 루트» · «이 루트» · «지금 훑음» — 2-3b 가 넘김 · `adapter.repo_path_space` 끝 «(SDD §18.5)» — 2-2 가 넘김 | 두 결과 보고의 «남은 것» |
| `doc-language` 전제 문장 | «하지 않는 것» 절의 «검사 · hook 알림 문장의 언어를 바꾸기 — AI 가 읽고 사용자 언어로 전한다» — 지금은 표시 언어가 바꾼다 | 읽음 |
| Guide | `display_language` 를 어떻게 정하는지 Guide 어디에도 없다 · `.doccheck.json` 키 표 둘(`system_internals` · `invocation_map`)에 행이 없다 · `support_and_limits` 는 설치 안내만 말한다 | 검색 |

- **«9곳» 과 «7» 이 다르다** — 지난 셈의 방법이 저장소에 남지 않아 맞대지 못했다.
  확신도: 추정 — 기계 대조는 여덟 자 미만 조각과 바꿔 쓴 인용을 놓친다 · 작업 단계 첫 걸음에서 다시 훑는다.
- **«문장 약 830» 은 이미 앞 묶음이 썼다** — 묶음마다 자기 이름의 en 을 함께 썼기 때문이다(2-2 의 사람 «가) 표본 확인» 부터 · 2-4b «en 도 이 묶음»).

## 3. skill 의 알림 인용 — 고칠 자리와 두는 자리

| 갈래 | 자리 | 조치 |
|---|---|---|
| **출력에서 그 문장을 찾으라 한다** | `doc-coordinate` 155 · 189 줄(`[표면] … 물음 N · 지적 M` 줄) | 표지 `[check_surface:round …]` 와 알림 이름 `check_surface.round` 로 |
| 〃 | `doc-adopt` 210 · `doc-seed` 195 · 212 줄(«갖춰야 할 것이 없다») | `검사 D35` 를 앞에 · 문장은 «한국어 사전의 예» 로 |
| 〃 | `doc-edition` 335 줄(«그 루트를 밟은 뒤 여기서 다시 돌린다») | 알림 이름 `check_all.low_roots` 를 곁에 |
| 〃 | `doc-migrate` 116 줄(«사람 판단» 줄) | 알림 이름 `gen_tags.convert_ask` 를 곁에 |
| 검사 코드가 앞에 선 표 | `doc-verify` 36 · `doc-ocd` 2 · `doc-sdd` 1 · `doc-syrs` 2 | 두는 것 — 영어 출력에도 코드가 나온다 |
| 우연히 같은 낱말 · 지난 사건 | `doc-coordinate/references/handover.md` 56 · `doc-seed` 3 · 87 · 170 · `doc-split` 115 · `doc-work/references/staleness_update.md` 93 · `doc-coordinate` 244(지난 실패 사례) | 두는 것 |

- **왜 문장을 지우지 않고 이름을 곁에 두나** — 이 작업공간의 사람은 한국어 출력을 본다. 문장을 지우면 한국어 사용자가 무엇을 찾을지 잃는다.
  확신도: 추정 — 꼴은 작업 단계에서 첫 자리를 고쳐 보고 맞춘다.

## 4. 설계 판단(설계를 따른다)

| 판단 | 근거 |
|---|---|
| 도움말 문장도 사전의 이름으로 꺼낸다 — 이름 `<도구>.help.<갈래>`(갈래는 인자 이름 · `description`) | [DD-RM-89]<!--r100471352443--> 이름의 꼴 «`<출처>.<갈래>`» · 2-3b · 2-4b 의 도구 이름 출처 |
| 언어는 도움말을 «만들기 전에» 고른다 — 인자에서 `--root` 만 먼저 읽어 묶는다 · 없으면 지금 폴더 | [DD-RM-88]<!--r640568254027--> «고르는 함수는 하나» — 고르는 함수는 그대로 · 그 앞의 루트 찾기만 더한다 |
| 한국어 도움말은 글자 그대로 | 설정이 없는 저장소의 출력이 바뀌지 않는다(2-1 ~ 2-4b 와 같다) |
| **예외(작업 단계에서 더함)** — 모듈 머리 설명(`__doc__`)을 통째로 도움말 설명으로 쓰던 다섯은 그 «첫 줄» 만 사전으로 옮긴다 | 머리 설명의 나머지는 코드를 읽는 사람의 설계 메모(🔴 · 파일 경로 · 근거)다 · 통째로 옮기면 머리 설명과 사전이 두 벌이 되어 갈린다 · `number_ledger` 가 이미 첫 줄만 썼다 · 한국어 `--help` 의 설명 줄이 짧아진다(표본 멈춤에서 보고) |
| 도움말의 `%` 는 `argparse` 가 다시 쓴다 — `%(default)s` 같은 자리는 사전에 그대로 둔다 · 사전의 자리표시(`{이름}`)와 섞지 않는다 | `argparse` 는 도움말을 `%` 로 한 번 더 채운다 |
| en 표본은 사람이 본다 · AI 가 쓴다 | 상위 계획서 3 절 «en 문장은 AI 가 쓰고 사람이 표본 확인» |

## 5. 영향 범위 (연관 코드)

| 대상 | 영향 | 조치 |
|---|---|---|
| 도구 30개의 `main` | 도움말을 만들 때 언어가 묶여 있어야 한다 — 지금은 인자를 읽은 «뒤» 에 묶는다 | 도움말 전 묶기 함수를 `ArgumentParser` 앞에서 부른다 |
| 하위 명령(`number_ledger` · `spec_worktree` · `repo_plugin`) | 하위 명령마다 도움말이 따로 있다 | 같은 이름 꼴 — `ledger.help.<명령>.<인자>` 처럼 |
| `gen_tags` 의 비교 값 | «미해소» 같은 값은 코드가 비교에 쓴다 — 사전으로 옮기면 비교가 깨진다 | 값은 그대로 두고 화면에 낼 때만 이름으로 옮긴다(물음 5 가) |
| 바꾸는 함수를 바꿔 끼우는 시험 | `--help` 를 단언하는 시험은 없다(2026-11-21 `grep`) · `display_language` 를 바꿔 끼우는 시험은 작업 단계 첫 걸음에서 찾는다 | 새 시험 하나 |
| 명령을 설명하는 안내서 | Guide 가 `--help` 출력을 옮겨 적은 곳 — 작업 단계 첫 걸음에서 찾는다(계획 점검 물음) | 있으면 멈추고 보고 |
| skill 배포 | `doc-*` 를 고친다 — Antigravity 는 copy | 들이기 단계에서 `sync_all` |

## 6. en 표본을 어떻게 고르나(안 — 물음 4)

- **층을 나눠 뽑는다** — 이름의 출처(`D6` · `H1` · `ledger` · `install` 처럼)마다 적어도 하나, 큰 출처는 크기에 비례해 더 뽑아 **60 이름**.
  씨앗 수를 고정해 다시 뽑아도 같게 한다 — 뽑는 법과 씨앗을 진척에 적는다.
- **반드시 넣는 것** — 사람이 맨 먼저 보는 자리: 세션 시작 알림(`H1`) · `check_all` 요약 줄 · 설치 첫 줄 · 이번에 새로 쓰는 `--help` 에서 다섯.
- **따로 넣는 것** — en 안에 한글이 남은 92 이름 전부를 «남길 것 · 옮길 것» 표로(물음 5).
- **보여 주는 꼴** — 표 한 장(이름 · ko · en)을 작업 단계 멈춤 «Q-509 2-5 표본 멈춤» 에 올린다. 사람이 고치라 한 줄만 고친다.

## 7. 물음 — 정함

**다섯 다 «가)» 로 정했다** — 사람 «다섯 다 가 (권고)»(2026-11-21 · 조정자 AI 세션이 전함).
물음 2 의 읽기 — 도움말도 그 도구가 사람에게 내는 알림 문장으로 읽어 요구 [SR-223]<!--r691588210526--> · 설계 [DD-RM-89]<!--r100471352443--> 안에서 들인다 · 사슬 문서는 고치지 않는다.
아래 표는 계획 단계에 낸 물음 그대로다.

| # | 물음 | 권고 | 다른 답 |
|:-:|---|---|---|
| 1 | **2-5 의 범위** — 정본 둘이 다르고 «en 채우기» 는 이미 끝났다 | **가)** 2 절의 다시 센 몫으로 정한다 — `--help` · en 표본 확인 · en 안 한글 정리 · skill 인용 7자리 · `doc-language` 전제 문장 · Guide 셋 | 나) 상위 계획서 표대로 — `--help` 를 빼고 묶음 3 이나 새 묶음으로 |
| 2 | **`--help` 를 사슬을 고치지 않고 들이나** — 요구 [SR-223]<!--r691588210526--> 는 «설치 · hook · 검사 · 생성기 · 장부가 내는 알림 문장» 이라 적었고 도움말을 따로 말하지 않는다 | **가)** 고치지 않는다 — 도움말도 그 도구가 사람에게 내는 문장으로 읽는다 · 계획서에 이 읽기를 남긴다 · 확신도: 추정 | 나) 설계 `260` 의 [DD-RM-89]<!--r100471352443--> 표에 «도움말» 한 행 — 사슬 멈춤 하나가 는다 |
| 3 | **PowerShell 주석 도움말**(9 파일 · 한글 줄 97 · `Get-Help` 가 읽는다 · 사전을 쓸 수 없다) | **가)** 이 묶음 밖 — `Guide/support_and_limits.md` 에 «`Get-Help` 는 한국어다 · 실행 안내는 `-Language`» 한 행 · 대기열 후보로 보고만 한다 | 나) 영어로 바꾼다(한국어 사용자의 `Get-Help` 가 영어가 된다) · 다) 두 언어를 함께 적는다(주석이 두 배) |
| 4 | **en 표본** | **가)** 6 절 — 출처별 60 이름 + 첫 화면 자리 + 한글 남은 92 를 작업 단계 멈춤 «Q-509 2-5 표본 멈춤» 에서 본다 | 나) 첫 화면 자리만 · 다) 1,534 전부 |
| 5 | **en 안에 남은 한글**(92) · **화면에 끼우는 한국어 값** | **가)** 문서 구조 낱말 · 규격 참조(영어 풀이 · «» · 백틱 안 85)는 그대로 — 문서가 그 낱말을 쓰는 동안 영어 사용자도 그 낱말로 찾는다(묶음 3 몫) · 맨 한글 7 중 구조 낱말이 아닌 것만 영어로 · `gen_tags` 의 값 넷은 화면에 낼 때만 이름으로 옮긴다 · «(SDD §18.5)» 는 두 언어 다 그대로 | 나) 92 전부 영어로(문서와 낱말이 갈린다) · 다) 모두 묶음 3 으로 |

## 8. 검증 계획

| # | 항목 | 통과 기준 |
|---|------|-----------|
| V1 | 설정 없음 | 이 저장소(→ 한국어)에서 도구 30개의 `--help` 가 옮기기 전과 글자까지 같다(위 예외 다섯의 설명 줄은 첫 줄만) · 회귀 전체 통과 |
| V2 | 영어로 | 임시 저장소에 `display_language: en` — `--help` 가 영어 · `--root <그 저장소>` 를 줘도 · 하위 명령도 |
| V3 | 사전 대조 · 이름 단언 | 2-1 의 대조 시험 통과 · 새 시험이 이름으로 단언(`IT-47`) |
| V4 | skill | 고친 일곱 자리가 영어 출력에서도 찾을 것(코드 · 표지 · 이름)을 준다 · 배포본이 원본과 같다(`check_all` 13단계) |
| V5 | 표본 | 사람이 표본 표를 보고 고치라 한 줄을 고쳤다 — 멈춤 «Q-509 2-5 표본 멈춤» |
| V6 | 문서 검사 | `check_all` 새 지적 0 |

## 9. 되돌리기

커밋을 되돌린다 — 설정이 없는 저장소는 한국어 그대로다.
skill 을 되돌렸으면 `sync_all` 을 다시 돌린다.

## 결과

- **완료 801차** · 판 그대로(`v8.319`) — [판올림판정]<!--r822839541044--> 대로 규격 · 검사 판정 · 설정 열쇠 · 기계용 출력 칸을 보았다.
- 계획대로 되지 않은 것(셋 · 사람에게 올림)은 [결과 보고](walkthrough.md)<!--r677775857905--> 가 갖는다.

## 조율표

| Phase | 무엇 | 자리 |
|---|---|---|
| (2-5) | `--help` · en 표본 · en 안 한글 · skill 인용 · `doc-language` · Guide | `rule_monitoring/display_language` Phase 6(장부 발급) — feature 계획 «만드는 차례 3» |

## 조정 기록

| 날짜 | 받은 것 | 한 것 |
|---|---|---|
| 2026-11-21 | 사람의 원문(조정자 AI 세션이 전함) «merge 완료 함. Q-509 2-5 계획 열기» · 조정자 지시 «Q-509 2-5 계획 멈춤 까지» | 남은 몫을 코드에서 다시 셌다 · 이 계획서를 썼다(커밋하지 않음) · 조정자 AI 세션에게 보고 |
| 2026-11-21 | 사람의 원문(조정자 AI 세션이 전함) «다섯 다 가 (권고)» · 조정자 «작업 단계 시작» · 장부 발급 `Phase-rule_monitoring.display_language-6` · 병렬 가지 `aas-worker-20261120-e` 물결 1 | 결정을 적고 계획을 커밋했다 · 작업 단계를 열었다 |
| 2026-11-21 | 조정자 «Q-509 2-5 표본 멈춤» 전달 · 사람의 원문 «둘 다 고친다» | en 이름 15 를 고쳤다(«system §» · 영어 자리 표시) · 진척 · 결과 보고에 적었다 |
| 2026-11-21 | 조정자 «들이기 단계 시작» | 신선도 쌍 135 판정 · Phase 6 닫음 · 완료 801차 · `Q-509` 칸 · 판 그대로 · 생성기 · `sync_all` · `check_all` · 장부 land |

## 결정

| 날짜 | 사람의 원문 | 무엇을 정했나 |
|---|---|---|
| 2026-11-20 | «(1) 정할 물음 : 권고안으로 채택.» | en 문장은 AI 가 쓰고 사람이 표본 확인(상위 계획서 결정 표) |
| 2026-11-20 | «가) 2-5 와 함께»(2-3 계획 물음 4) | `argparse` 도움말은 2-5 |
| 2026-11-21 | «merge 완료 함. Q-509 2-5 계획 열기» | 2-5 계획을 연다 — 위임은 없다 |
| 2026-11-21 | «다섯 다 가 (권고)» | 계획 멈춤 승인 · 물음 1 ~ 5 모두 «가)» — 조정자 물음 «Q-509 2-5 계획 멈춤의 물음 다섯을 어떻게 정할까요?»(선택지 «다섯 다 가 (권고)» · «물음별로 답하겠음») 에 대한 답 · 위임은 없다 |
| 2026-11-21 | «둘 다 고친다» | 표본 멈춤의 보완 둘 — en 의 «framework §» → «system §» · 한글 자리 표시 → 영어(이름 15 · ko 그대로) |

## 변경이력

- **2026-11-21 (3차)** — 들이기 — 표본 보완 · 판 결과를 적고 닫았다(Claude Opus 5.5).

- **2026-11-21 (2차)** — 물음 다섯 정함 · 작업 단계를 연다(Claude Opus 5.5).

- **2026-11-21** — 최초 작성(계획 단계 · 커밋하지 않음 · Claude Opus 5.5).

## 용어 요약표

| 용어 | 쉬운 설명 |
|---|---|
| 도움말(`--help`) | 도구를 `--help` 로 부르면 나오는 인자 설명 |
| 주석 도움말 | PowerShell 스크립트 머리의 `<# … #>` 설명 — `Get-Help` 가 읽는다 |
| 알림 이름 | 언어와 상관없이 한 알림을 가리키는 이름(`check_all.low_roots` 처럼) |
| 다시 찾는 표지 | 다른 도구 · AI 가 출력을 찾을 때 쓰는, 언어와 무관한 꼬리표 |
| 표본 확인 | AI 가 쓴 영어 문장 중 일부를 사람이 골라 보는 것 |
| 층을 나눈 뽑기 | 갈래마다 몇 개씩 뽑아 한 갈래로 쏠리지 않게 하는 것 |
