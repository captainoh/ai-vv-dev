---
type: work_plan
updated: 2026-12-12
status: closed
tag: t542519463357
---

# Feature 계획서 변경이력에 Phase 줄을 쓰지 않게 하기 `Q-597` — 계획

> **한 줄 요약** — 규격 체계 `v8.316` 이 «Phase 를 닫을 때 Feature 계획서 변경이력에 Phase 줄을 쓰지 않는다» 로 정한 뒤에도 그런 줄이 **117 항목** 쓰였다(2026-12-12 실측 · 2 절).
> 사람이 정한 대로 둘을 함께 한다 — (가) `doc-impl` 의 그 문장을 «Phase 를 닫을 때» 차례 목록 안으로 옮기고, (나) 새 Phase 줄을 알리는 검사 `W18` 을 둔다.
> 검사를 더하므로 요구 · 감시 설계 층이 열리고 판이 `v8.345` 로 오를 것이다. 물음은 9 절.

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **대기열** | `Q-597` — 착수 때 «예정» 행을 지우고 닻을 이 문서 1 절로 옮긴다 · 등록 때의 행 전문은 커밋 `435bdfbe0` 의 `documents/Project_Task.md` 가 갖는다 |
| **이 걸음** | 작업 — 착수 들이기 뒤 `SyRS`(멈춤 «Q-597 SyRS 승인») → `SDD`(멈춤 «Q-597 SDD 승인») → 코드 · 시험 · `doc-impl` → 멈춤 «Q-597 판 올림» |
| **사람의 결정** | «Q-597 (다) 둘 다»(2026-12-12 · 조정자 전달) — 대기열의 방안 후보 둘을 함께 |
| **승인** | 2026-12-12 · 사람의 원문 «Q-597 계획 승인»(조정자 전달 — 조정자가 «답의 예: Q-597 계획 승인 — 넷 다 권고대로 · 바꿀 물음이 있으면 (2) (가) 처럼» 으로 묻고 바꾼 물음이 없어 «넷 다 권고대로» 로 읽었다) — 물음 (1) (가) · (2) (다) · (3) (가) · (4) (가) |
| **변경 대상** | 계획 단계 — `documents/Works/feature_plan_phase_line_check_q597/work_plan.md` · `documents/Works/feature_plan_phase_line_check_q597/work_task.md` · `documents/Works/feature_plan_phase_line_check_q597/walkthrough.md` · `documents/Project_Task.md`(«진행 중» 한 줄 · «예정» 의 `Q-597` 행 지움).<br>사슬 층(5 절) — `documents/SyRS/000_SyRS_ai_agent_skills/011_compliance_watch/010_watch_alarms.md`(요구 하나 신설) · 감시 설계 `documents/SDD/020_SDD_rule_monitoring/` 아래 `검사 W17` 의 설계 항목 [DD-RM-96]<!--r361789063150--> 이 놓인 파일(설계 항목 하나 신설 — `documents/SDD/020_SDD_rule_monitoring/020_overview.md` · 2026-12-12 `--resolve` 로 확인).<br>사슬 층의 짝 파일(2026-12-12 조정 쪽 판단으로 더함 — 선례 `86ea224c2` 가 같은 짝을 함께 바꿨다) — `SyRS`: `documents/SyRS/000_SyRS_ai_agent_skills/070_sources.md`(원천 표 한 행) · `documents/SyRS/CHANGELOG.md` · 생성물 `documents/Traceability.md` / `SDD`: `documents/SDD/020_SDD_rule_monitoring.md`(진입 파일 지도) · `documents/SDD/020_SDD_rule_monitoring/CHANGELOG.md` · `documents/SDD/020_SDD_rule_monitoring/050_thresholds.md`(기준일 상수를 문턱 표에 둘 때만) / 신선도 기준선 `documents/.doc_provenance.json`(`SDD` 층 뒤 한 번 · 2026-12-12 조정 쪽 판단으로 더함).<br>작업 단계(나 · 검사) — `scripts/check_docs.py` · `scripts/messages/ko.json` · `scripts/messages/en.json` · 새 시험 `tests/test_check_feature_plan_phase_line.py` · `documents/documentation_system/050_format.md`(§5.1 의 `v8.316` 문단에 한 구절) · `documents/documentation_system/051_checks.md`(`W18` 행) · `documents/Guide/system_internals.md` · `skills/doc-verify/SKILL.md`(코드 표) · `documents/Implementation/rule_monitoring/doc_checker/feature_plan.md`(`implements` 에 새 설계 항목 — 계획서 자신의 고침) · 새 Phase 파일 `documents/Implementation/rule_monitoring/doc_checker/feature_task/phase_333.md` · `documents/Implementation/rule_monitoring/doc_checker/feature_task.md`(생성물 색인).<br>작업 단계(가 · skill) — `skills/doc-impl/SKILL.md`(«Phase 를 닫을 때» 차례 · «자기검사» 표의 `W18` 행) · 새 Phase 파일 `documents/Implementation/skills/doc_procedure/feature_task/phase_321.md` · `documents/Implementation/skills/doc_procedure/feature_task.md`(생성물 색인).<br>판 걸음 — `documents/documentation_system/CHANGELOG.md` · 새 변경로그 `documents/documentation_system/Changelog/change_log_<날짜>_v8.345_<이름>.md` · 판 번호를 갖는 파일(`doc_system_version` — 판 걸음 도구가 짚는 자리) · `documents/documentation_system/migration_table.md`(생성물이면 생성기로) · `.doccheck.json` · `documents/documentation_system/Changelog/change_log_2026-12-12_v8.345_feature_plan_phase_line.md` · `documents/documentation_system/980_glossary.md`(2026-12-12 조정 쪽 판단으로 더함 — 판 걸음 파일과 변경 계약 처리).<br>닫기 · 들이기 — 이 폴더 셋 · `documents/Project_Task.md` · 새 완료 항목 파일과 구간 색인 · 생성물 Tag 사전 둘(`documents/Tag.md` · `documents/documentation_system/Tag.md` — 작업 층에서도 바뀌면 그 커밋에 함께) · `documents/Traceability.md` · `documents/Works/README.md` · `documents/metrics.md` — 닫기 직전에 `Q-597` 닻(`338490278007`)을 가리키는 곳을 `gen_tags --context` 로 다시 조회한다(2026-12-12: `documents/Project_Task/completed_871_900/entry_2026-12-12_q595_q596_plan_lines_link_keys.md` 한 곳 — `--sync-refs` 가 경로를 붙일 자리) |
| **제공 · 필요** | 제공 — 검사 코드 `W18` · 판 거름 열쇠 `W18: v8.345` · 메시지 `W18.*` · 필요 — `Doc.in_changelog`(`검사 W17` 의 구역 판정 그대로) · `gen_work_task_index.py` |
| **사슬 항목** | 요구 하나 신설(`SR-266`) · 감시 설계 항목 하나 신설(`DD-RM-105`) · `OC` · `IT` 없음(5 절) |
| **판 올림 예측** | 올림 — `v8.345` · 검사가 새로 운다(6 절) |
| **검사 무게** | 무겁다 — `check_docs.py` 를 고쳐 `check_all` 13단계(회귀 시험) 전부 |
| **필요한 번호** | 조정자 장부 발급(2026-12-12 · 가지 `aas-worker-20261212-5` · 물결 1) — `SR-266` · `DD-RM-105` · `doc_checker` Phase 333 · `doc_procedure` Phase 321 · 완료 차수는 들이기 때(구간 색인 다음) · 대기열 번호는 새로 안 받는다 |
| **작업 폴더** | 떼어 낸 작업 폴더 `<data>\0.spec_worktrees\aas-worker-20261212-5` · 가지 `aas-worker-20261212-5` · 바탕 `435bdfbe0` · 함께 열린 묶음 없음 |
| **자리 판정** | `doc-place` 1-b단계 — 몫이 두 Feature(`rule_monitoring/doc_checker` · `skills/doc_procedure`)에 걸쳐 조율형 `Works/<issue>/`([체계 §4.8.8]<!--r135776853986-->) · 조율표는 7 절 |
| **진척** | [work_task.md](work_task.md)<!--r647616958378--> · 결과는 [walkthrough](walkthrough.md)<!--r442254950934--> |
| **작성** | 2026-12-12 · Claude Opus 5.5(작업자 AI 세션 · 떼어 낸 작업 폴더) |

---

## 1. 대기열 — 무엇을 바라나

**대기열 행의 요지**(행 전문은 커밋 `435bdfbe0` 의 `documents/Project_Task.md`):

- 규격 체계 `v8.316`(2026-11-20 · `ADR-DS-0033`)이 «Phase 를 닫을 때 Feature 계획서 변경이력에 Phase 줄을 쓰지 않는다» 로 정했다.
- 그런데도 그 뒤 날짜의 Phase 줄이 계속 쓰였다 — 규칙이 Phase 를 닫는 순간에 안 떠오른다.
- 결과: 계획서가 다시 자라고, «빠진 줄» 로 읽힌 대기열(`Q-595`)이 생겼다.
- 트리거: «다음 Phase 닫기에서 같은 줄이 또 쓰일 때» — 섰다.
  등록 바로 다음 Phase 닫기(`Q-593` · 885차)가 `documents/Implementation/documentation_system/seed_tool/feature_plan.md` 70행(Phase 23)과 `documents/Implementation/rule_monitoring/doc_checker/feature_plan.md` 644행(Phase 332)에 또 썼다.

**방안을 먼저 보았다**([doc-work §1.6]<!--r960668980829-->) — 그 사이 방안이 선 것은 없다.
`doc-impl` 의 문장은 등록 때 그대로이고, Phase 줄을 재는 검사는 없다.

## 2. 재현 — 규격 뒤에 쓰인 Phase 줄(2026-12-12 스냅샷)

**세는 규칙** — `documents/Implementation/` 아래 `feature_plan.md` 와 짝 `CHANGELOG.md` 의 변경이력에서, 날짜로 여는 맨 바깥 항목 가운데 항목 안(이어지는 줄 포함)에 `](feature_task/phase_` 를 가진 것을 센다(count).
세는 도구는 떼어 낸 폴더 밖 scratchpad 의 한 번 쓰는 스크립트다 — 저장소에 넣지 않는다.

| 저장소 | 11-21 이후 | 11-20 당일 | 걸린 계획서 |
|---|---|---|---|
| `ai_agent_skills`(이 작업 폴더) | 117 | 10 | 15 |
| `md_to_video` | 1 | 0 | 1 |
| `cloudflare_proj` · `energy_tower` · `firebase_proj` · `supabase2` · `triangle_game` | 0 | 0 | 0 |

- 이 저장소의 큰 몫: `skills/doc_procedure` 32 · `rule_monitoring/doc_checker` 30(짝 `CHANGELOG.md` 2 따로) · `documentation_system/doc_rules` 13 · `tag_tool/gen_tags` 12 · `documentation_system/seed_tool` 8 · `rule_monitoring/display_language` 6 · 그 밖 아홉 계획서 1~3 씩.
- **117 항목 전부가 «머리꼴» 이다** — 날짜 표시 바로 뒤 첫 글이 `[Phase N](feature_task/phase_…)` 링크다. 항목 안 다른 자리에만 Phase 링크를 가진 항목은 0.
- **35 항목은 계획서 자신의 고침을 함께 적었다** — `implements` 에 설계 항목을 더한 것 같은 것이 Phase 줄 꼬리에 붙었다.
  그 고침은 계획서 변경이력에 남아도 되는 것이라, 새 꼴에서는 Phase 링크를 머리에 두지 않은 줄로 쓰게 안내한다(3.1 절).
- `md_to_video` 의 하나는 2026-12-10 Phase 5 를 연 줄이다(따르는 저장소 · 판 `v8.344`).
- 11-20 당일 10 항목은 결정 «전» 의 줄이 섞여 있어 기계로 못 가른다.
- 2026-12-12 의 앞선 조사(`Q-595` 계획서 2.3 절)는 «줄» 을 세어 `doc_procedure` 35 였다 — 세는 범위(11-20 당일을 넣었나)가 달라 수가 다르다.
- 확신도: 수는 확인했다. 따르는 저장소는 원래 작업 폴더를 읽기만 했다(절대경로 · `cd` 안 함).

## 3. 방안

### 3.1 (가) `doc-impl` — 문장을 닫는 차례 안으로

**지금**: `skills/doc-impl/SKILL.md` «Phase 를 닫을 때 넷을 함께 한다» 의 번호 목록 «뒤» 에 따로 선 문단이 «계획서 변경이력(또는 짝 `CHANGELOG.md`)에 Phase 줄을 쓰지 않는다» 를 말한다.
닫는 사람은 번호 목록만 밟고 지나간다 — 그 문단은 차례 밖이다.

**바꿀 것**(문장 초안 — 작업 단계에서 다듬는다):

- 차례 4 «색인을 다시 만든다» 에 그 금지를 넣는다 — 같은 걸음이기 때문이다(그 Phase 를 가리키는 링크는 색인 행이 갖는다).
  예: «4. **색인을 다시 만든다** — 그 Phase 를 가리키는 링크는 색인 행이 갖는다. **계획서 변경이력(짝 `CHANGELOG.md`)에는 Phase 줄을 쓰지 않는다.**»
- 목록 뒤 문단은 «왜» 와 «옛 줄은 지우지 않는다» 만 남긴다.
- 계획서 자신을 고쳤으면(`implements` · «지금 상태») 그 고침만 한 줄로 쓰고 Phase 링크를 머리에 두지 않는다 — 한 줄 보기를 둔다.
- «자기검사» 표에 `W18` 행 — Implementation 층에만 걸리는 코드라 `검사 D28` 이 요구한다.

### 3.2 (나) 검사 `W18` — 판정 규칙 초안

| 축 | 초안 |
|---|---|
| 대상 문서 | `documents/Implementation/` 아래(흡수한 하위 루트 포함) `type: feature_plan` 문서의 변경이력 구역 · 같은 폴더 짝 `CHANGELOG.md`(`type: changelog`)의 본문 |
| 세는 항목 | 날짜로 여는 맨 바깥 항목 — 구역 판정과 날짜 읽기는 `검사 W17` 의 것(`Doc.in_changelog` · 날짜 정규식)을 그대로 쓴다 |
| «Phase 줄» | 날짜 표시 바로 뒤 첫 글이 `[…](feature_task/phase_…)` 링크인 항목(머리꼴 · 물음 (4)) |
| 날짜 문턱 | 기준일 «뒤» 날짜만 — 기준일은 물음 (2) |
| 지적 단위 | **항목마다 하나** — 문서마다 하나로 모으면 옛 줄이 있는 계획서에 새 줄이 더해져도 수가 안 늘어 기준선이 못 잡는다 |
| 등급 | 경고 — 기준선이 흡수(래칫) · 물음 (3) |
| 침묵 | 박제 · 생성물 · 코드 펜스 · 기준일 이전 날짜 · 날짜 없는 항목(`W17` 의 몫) |
| 부르는 자리 | `run` 과 `run_one` 둘 다 — 편집 직후 hook 이 그 턴에 알린다(Phase 를 닫는 «그 순간») |
| 알림 문구 | «Feature 계획서 변경이력에 Phase 줄이 있다 — 그 링크는 Phase 색인이 갖는다 · 계획서 자신을 고쳤으면 그 고침만 Phase 링크 없이 적는다 ([체계 §5.1]<!--r682374265893--> · `ADR-DS-0033`)» |
| 판 거름 | `"W18": "v8.345"` — 따르는 저장소는 그 판을 밟은 뒤에 운다 |

**오탐 범위**(2 절 실측):

- 기준일을 `2026-11-21` 로 두면 이 저장소 117 · `md_to_video` 1 이 운다 — 전부 규칙 위반의 실물이라 오탐은 0 이다.
  다만 «옛 줄은 지우지 않는다» 가 규격이라 고칠 수 없는 지적이 117 개 남는다 — 실행마다 목록이 그만큼 길어진다.
- 기준일을 검사가 들어오는 판의 날짜로 두면 지금 우는 것은 0 이다.
- 머리꼴과 «항목 어디든» 은 지금 같은 수(117)다 — 갈림은 앞으로 쓸 계획서 자신의 고침 줄에서 생긴다.
- 확신도: 날짜 정규식과 구역 판정이 `W17` 과 같다는 것은 추정이다 — 작업 단계에서 시험으로 잰다.

## 4. 연관 자리 점검 — 함께 고칠 곳(작업 원칙 [WP-3.1]<!--r430401378836-->)

`검사 W17`(대기열 `Q-548` · 커밋 `d17d593c1`)이 같은 꼴의 선례다.
그 커밋이 고친 자리를 그대로 짚었다 — 변경 대상 행에 모두 넣었다.

| 자리 | 왜 |
|---|---|
| `check_docs.py` 의 코드 목록 · 코드 차례 · 판 거름 | 선례가 셋을 함께 등록했다 |
| 메시지 둘(`ko` · `en`) | 알림 문구 |
| `051_checks.md` 행 · `Guide/system_internals.md` · `doc-verify` 코드 표 | 전수 등재처 — 빠지면 `검사 D3` |
| `doc-impl` «자기검사» 표 | 층 전용 코드 — 빠지면 `검사 D28` |
| `050_format.md` §5.1<!--r682374265893--> | 규범 문단이 검사를 가리킨다 |
| 이행표 행 | 따르는 쪽 할 일 |

- 바꾸는 함수를 바꿔 끼우는(mock) 시험 — `check_changelog_entry_date` 를 감싸지 않고 새 함수를 둔다 · 기존 시험은 건드리지 않는다(확신도: 추정 — 작업 단계에서 `grep` 로 확인).
- 바꾸는 진입점 · 명령을 설명하는 안내서 — 새 명령은 없다.

## 5. 사슬 판정

[doc-work §1.3]<!--r194771593753--> 의 판정 한 줄 — *시스템이 «하는 일» 이 달라지나.*

- **(나)는 달라진다** — 지금은 Phase 줄을 아무것도 알리지 않는데, 끝나면 기계가 알린다. 전에 없던 보장이다.
  - `SyRS` — 요구 하나를 **신설**한다(넓히지 않는다 · [doc-syrs §4.4]<!--r547809374974-->). 자리는 `검사 W17` 의 요구 [SR-251]<!--r467803936984--> 곁 `011_compliance_watch/010_watch_alarms.md`.
    요구 초안: «이 문서 체계를 채택한 저장소에서 Feature 계획서의 변경이력에 Phase 를 닫은 줄이 새로 쓰이면 기계가 알린다 — 그 링크는 Phase 색인이 갖는다.»
  - `SDD` — 감시 설계 항목 하나를 **신설**한다(판정 규칙 · 지적 단위 · 기준일 · 침묵). 자리는 [DD-RM-96]<!--r361789063150--> 곁.
  - `OCD` — 열지 않는다. 새 역할 · 흐름이 없다 — Phase 를 닫는 흐름은 그대로이고 알림만 는다.
  - 시험 계획(`Integration_Test/`) — 열지 않는다. 되풀이되는 접점 시험이 새로 생기지 않는다 — `W17` 선례도 열지 않았다. 회귀 시험 한 파일이 받는다.
- **(가)는 달라지지 않는다** — 적고 부르는 법(skill)만 바뀐다. 사슬 밖.
- **상위 링크**([doc-work §1.5]<!--r402430726297-->): 차례 2 «전에 없던 것을 보장하게 되나» 가 참 — 요구를 신설한다. 위 머리글 «사슬 항목» 행이 그 자리다.
- **층별 멈춤**: `SyRS` 를 쓰고 멈춤 · `SDD` 를 쓰고 멈춤 — 각 층은 사람의 이름 있는 승인 뒤 커밋한다(작업 원칙 [WP-3.11]<!--r251911173712-->).

## 6. 판 판정 예측

- **올린다 — `v8.345`**. 근거: 판올림판정 첫 갈래 «검사가 새로 울 수 있다» 가 예다(선례: `W17` → `v8.331`).
- 규격 본문: `050_format.md` §5.1<!--r682374265893--> 의 `v8.316` 문단에 «`검사 W18` 이 알린다» 한 구절.
- **따르는 쪽 할 일**(이행표 행 초안): «`검사 W18` 이 새로 운다 — 울면 그 Phase 줄을 지우지 말고 다음 Phase 부터 쓰지 않는다. 기준일 앞 줄은 울지 않는다.» 실측: `md_to_video` 1(기준일 `2026-11-21` 일 때) · 나머지 0.
  물음 (2) 를 권고대로 하면 따르는 저장소에서 지금 우는 것은 0 이다.
- 확신도: 판 번호는 착수 때 `v8.344` 기준 — 그 사이 다른 묶음이 판을 올리면 다음 번호를 쓴다.
- **판단(2026-12-12 · 판 걸음)** — 예측대로 `v8.345` 로 올렸다. 변경로그 날짜 2026-12-12 = 코드 상수 `PHASE_LINE_SINCE` · 판 거름 `W18: v8.345` 확인. 사람의 원문 «Q-597 판 올림»(2026-12-12 · 조정자 전달).

## 7. 차례 · 조율표

| 차례 | 무엇 | 자리 | 멈춤 |
|---|---|---|---|
| 1 | 계획(이 문서) | `Works/feature_plan_phase_line_check_q597/` | «Q-597 계획 승인» |
| 2 | 착수 들이기 — «진행 중» 한 줄 · «예정» 행 지움 · 작업 문서 셋 | 원래 작업 폴더로 fast-forward | «착수 들이기 시작» 뒤 |
| 3 | 요구 신설 | `SyRS` | «Q-597 SyRS 승인» |
| 4 | 감시 설계 항목 신설 | `SDD` | «Q-597 SDD 승인» |
| 5 | 검사 `W18` · 메시지 · 시험 · 등재처 | `doc_checker` Phase | 작업 커밋 |
| 6 | `doc-impl` 문장 옮기기 · 자기검사 행 | `doc_procedure` Phase | 작업 커밋 |
| 7 | 판 걸음 `v8.345` | 규격 | «Q-597 판 올림 승인» |
| 8 | 닫기 · 들이기 | 원래 작업 폴더 | «Q-597 들이기 승인» |

- 5 와 6 은 서로의 결과를 읽지 않는다 — 6 의 «자기검사» 행만 5 의 코드 이름을 쓴다.
- 새 Phase 파일 둘을 닫을 때 **이 계획이 고치는 바로 그 규칙대로** 두 Feature 계획서 변경이력에 Phase 줄을 쓰지 않는다 — `doc_checker` 계획서에는 `implements` 고침 한 줄만 쓴다.

## 8. 되돌리기

- 사슬 층 · 작업 · 판 걸음이 각각 커밋 하나라 그 커밋을 되돌린다(`git revert`).
- 검사만 끄려면 판 거름 열쇠를 지우는 것이 아니라 커밋을 되돌린다 — 열쇠만 지우면 따르는 저장소에서 판과 상관없이 운다.

## 9. 사람에게 물을 것 — 파일 작업 «전» 에 한 번에

**(1) 오늘 Q-597 등록 뒤에 쓰인 두 줄**(`seed_tool` Phase 23 · `doc_checker` Phase 332)

- (가) **지우지 않는다 — 권고.**
  - 근거: 규격이 «이미 있는 Phase 줄은 지우지 않는다» 이고, 117 항목과 가를 기준이 «Q-597 등록 뒤» 라는 날짜뿐이다.
  - 근거: 그 줄이 가진 링크와 날짜는 Phase 파일과 색인이 이미 갖는다 — 지워서 얻는 것은 두 줄 분량이다.
- (나) 지운다 — 등록 뒤의 줄은 «그때의 사실» 이 아니라 아는 규칙을 어긴 흔적으로 본다.
  - 결과: 두 계획서를 고친다(변경 대상에 이미 넣었다 · `doc_checker` 계획서는 어차피 고친다).

**(2) 2026-11-20 ~ 오늘 사이의 결정 뒤 줄**(이 저장소 117 · `md_to_video` 1)

- (다) **기준일을 검사가 들어오는 판(`v8.345`)의 날짜로 둔다 — 권고.** 그 앞 줄은 세지 않는다.
  - 근거: 옛 줄은 지우지 않는 것이 규격이라, 세어도 고칠 길이 없는 지적이 117 개 남는다 — 실행마다 목록만 길어지고 새 줄이 그 속에 묻힌다.
  - 결과: 기준선이 0 으로 시작한다 · 따르는 저장소도 지금 우는 것이 0 이다.
- (가) 기준일 `2026-11-21` · 117 을 기준선으로 받는다 — 지난 위반이 목록에 보인다 · 기준선 `W18` 117 이 굳는다.
- (나) 기준일 `2026-11-21` · 117 을 지운다 — 열다섯 계획서를 고친다 · 35 항목은 계획서 자신의 고침(`implements`)도 함께 적어 지우면 그 기록을 잃는다 · 규격 «지우지 않는다» 와 어긋난다. 권하지 않는다.

**(3) 검사 위치**

- (가) **`check_docs.py` 의 새 경고 `검사 W18` — 권고.**
  - 근거: 변경이력 구역 판정을 `W17` 과 함께 쓴다 · 편집 직후 hook(`run_one`)이 그 턴에 알린다 · 경고 기준선이 받는다.
- (나) 변경 계약(`check_change_contract.py`)의 새 규칙 — 미커밋 변경만 보아 커밋 뒤에는 못 잡는다 · 날짜 판정을 계약 엔진에 새로 넣어야 한다.
- (다) 오류 등급 — 따르는 저장소의 `check_all` 을 막는다 · 옛 줄 하나 고치려다 막힐 수 있다. 권하지 않는다.

**(4) «Phase 줄» 의 꼴**

- (가) **머리꼴 — 날짜 바로 뒤 첫 글이 Phase 링크인 항목 — 권고.**
  - 근거: 지금 117 이 전부 이 꼴이라 놓치는 것이 없다 · 계획서 자신의 고침 줄이 «경위» 로 Phase 를 가리킬 길을 남긴다.
- (나) 항목 어디든 Phase 링크가 있으면 — 더 넓지만 계획서 자신의 고침 줄도 운다.

**필요한 번호**(조정자 장부): 요구 하나 · 감시 설계 항목 하나 · Phase 둘(`doc_checker` · `doc_procedure`) · 완료 차수 하나(들이기 때).

## 변경이력

- **2026-12-12 (7차)** — «변경 대상» 판 걸음 칸에 `.doccheck.json` · `v8.345` 변경로그 · `980_glossary.md` 를 경로로 더했다 — 조정 쪽 판단(사람의 원문이 아님) · 곁가지 `Q-598` 은 장부에 이 가지 몫으로 reserve 됨(Claude Opus 5.5).

- **2026-12-12 (6차)** — 닫았다 — 1 절 제목의 `Q-597` 닻을 [886차 완료 항목](../../Project_Task/completed_871_900/entry_2026-12-12_q597_feature_plan_phase_line.md)<!--r338490278007--> 이 이었다(Claude Opus 5.5).

- **2026-12-12 (5차)** — 6 절에 판 판단 — 판 걸음 `v8.345`(Claude Opus 5.5).

- **2026-12-12 (4차)** — «변경 대상» 에 신선도 기준선 `.doc_provenance.json` 을 더했다 — 조정 쪽 판단(사람의 원문이 아님)(Claude Opus 5.5).

- **2026-12-12 (3차)** — «변경 대상» 에 사슬 층의 짝 파일(`SyRS` 셋 · `SDD` 셋)과 생성물 `Traceability.md` 를 더하고 감시 설계 파일을 확정했다 — 조정 쪽 판단(사람의 원문이 아님 · 조정자 «Q-597 변경 대상 더함 승인»)(Claude Opus 5.5).

- **2026-12-12 (2차)** — 계획 승인을 적었다 — 머리글 «승인» 행 · «이 걸음» · 번호(`SR-266` · `DD-RM-105` · Phase 333 · 321) · «판 올림 예측» 첫 마디 «올림»(장부 지적) · 변경 대상에서 물음 (1) (나)의 두 줄 지움을 뺌 · 사람의 원문 «Q-597 계획 승인»(조정자 전달 · Claude Opus 5.5).

- **2026-12-12** — 최초 작성 — 계획 단계(Claude Opus 5.5 · 작업자 AI 세션). 사람의 원문 «Q-597 (다) 둘 다»(조정자 전달).

## 용어 요약표

| 용어 | 쉬운 설명 |
|---|---|
| Phase 줄 | Feature 계획서 변경이력에 «Phase N 을 열었다 · 닫았다» 를 적은 항목 — 규격 `v8.316` 뒤로 쓰지 않는다 |
| Phase 색인 | `feature_task.md` 의 생성물 표 — Phase 파일마다 한 행이 있다 |
| 머리꼴 | 날짜 바로 뒤 첫 글이 Phase 링크인 항목의 꼴 |
| 기준일 | 검사가 세기 시작하는 날짜 — 그 앞 항목은 세지 않는다 |
| 기준선(baseline) | 지금 있는 경고 수를 굳혀 두고 «늘었나» 만 묻는 장치 |
| 래칫(ratchet) | 수가 줄 수는 있어도 늘지는 못하게 막는 방식 |
| 판 거름 | 따르는 저장소가 아직 밟지 않은 판의 새 검사를 울리지 않는 장치 |
| 조율형 | 한 작업의 몫이 여러 Feature 에 걸칠 때 `Works/` 에 두는 계획 |
| 착수 들이기 | 계획 단계의 첫 커밋(«진행 중» 한 줄 등)을 원래 작업 폴더에 넣는 걸음 |
