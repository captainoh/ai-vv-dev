---
type: work_plan
updated: 2026-12-04
status: closed
tag: t882608932318
---

# 문서 본문의 추적 ID 도 Tag 꼴로 쓰게 한다 — 규칙 · 검사 · 고치기 도구 · 이행(새 판) — 계획

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **대기열** | 없다 — 사람의 원문에서 바로 연 일이다(1 절) · 착수 때 지울 예정 행도 없다 |
| **이 걸음** | 닫았다(2026-12-04) — 완료 848차 · 판 `v8.336` · 멈춤 «들이기 앞» · 결과는 [walkthrough](walkthrough.md)<!--r548954100305--> |
| **상위** | 없다 — 착수 판정은 «변경 대상»(요구 · 설계를 고친다 · [doc-work §1.5]<!--r402430726297--> 차례 1) · 고칠 요구 · 설계는 4 절 |
| **변경 대상** | 계획 단계 — `documents/Works/body_trace_id_tag_edition/work_plan.md` · `documents/Works/body_trace_id_tag_edition/work_task.md` · `documents/Works/body_trace_id_tag_edition/walkthrough.md` · `documents/Project_Task.md`(«진행 중» 한 줄).<br>작업 단계(5 절 표 · 2026-12-04 승인 뒤 경로로 풀어 적음) — 요구 `documents/SyRS/000_SyRS_ai_agent_skills/014_anchor_scope.md` · `documents/SyRS/000_SyRS_ai_agent_skills/070_sources.md` · `documents/SyRS/CHANGELOG.md` · `documents/Traceability.md` / 설계 `documents/SDD/020_SDD_rule_monitoring/130_tag_integrity.md` · `documents/SDD/020_SDD_rule_monitoring.md` · `documents/SDD/040_SDD_documentation_system/030_traceability.md` · `documents/SDD/020_SDD_rule_monitoring/CHANGELOG.md` · `documents/SDD/040_SDD_documentation_system/CHANGELOG.md` / 구현 `scripts/check_docs.py` · `scripts/messages/ko.json` · `scripts/messages/en.json` · `scripts/gen_tags.py` · `tests/test_check_body_trace_id.py` · `tests/` 의 `gen_tags` 시험 · `documents/Implementation/rule_monitoring/doc_checker/feature_task/phase_318.md` · `documents/Implementation/tag_tool/gen_tags/feature_task/phase_58.md` · `documents/Implementation/documentation_system/doc_rules/feature_task/phase_215.md` · `documents/Implementation/rule_monitoring/doc_checker/feature_plan.md` · `documents/Implementation/tag_tool/gen_tags/feature_plan.md` · `documents/Implementation/documentation_system/doc_rules/feature_plan.md`(셋 — `implements` · 변경이력 한 줄 · 2026-12-04 조정자 승인) · `documents/Implementation/skills/doc_procedure/feature_task/phase_313.md` · `documents/Implementation/skills/doc_procedure/feature_plan.md`(변경이력 한 줄) · `skills/doc-ocd/SKILL.md` · `skills/doc-syrs/SKILL.md`(자기검사 표에 `D72` 한 줄 — 2026-12-04 조정자 승인) · 세 Feature 의 `feature_task.md`(Phase 색인 생성물) / 규격 · 판 `documents/documentation_system/052_reference.md` · `documents/documentation_system/041_chain.md` · `documents/documentation_system/051_checks.md` · `documents/documentation_system/980_glossary.md` · `documents/documentation_system/templates.md`(작성예시의 맨 추적 ID — 2026-12-04 조정자 답) · `documents/documentation_system/migration_table.md` · `documents/documentation_system/Changelog/change_log_2026-12-04_v8.336_body_trace_id_tag.md` · `.doccheck.json` / 안내 · skill `documents/Guide/system_internals.md` · `documents/Guide/invocation_map.md` · `skills/doc-verify/SKILL.md` · `skills/doc-work/references/tag_generators.md` · `skills/doc-sdd/SKILL.md` · `skills/doc-sdd/references/normative_cases.md` / 정리(6.7) `documents/OCD/` · `documents/SyRS/` · `documents/SDD/` · `documents/Integration_Test/Integration_Test.md` 아래 사슬 문서 |
| **들이기 단계에서 고칠 공유 파일** | `documents/Project_Task.md`(진행 행 · 닫기) · 완료 이력 새 항목과 색인 · `documents/documentation_system/CHANGELOG.md`(생성물) · `documents/Works/README.md`(생성물) · `documents/Traceability.md`(생성물) · `documents/metrics.md`(생성물 · «미정» 목록 — 설계 층 커밋에서 다시 지음) · Tag 사전 두 벌 · Phase 색인 · 신선도 기준선 · 경고 기준선(늘면) |
| **손대지 않는 것** | 박제 — 변경로그 · 변경이력 · 완료 이력 · `Decisions/` · `Analysis/` · 시험 결과 · 다른 저장소 · 원래 작업 폴더 · 사슬 문서가 아닌 문서의 본문(물음 2 가 «사슬 문서만» 이면) |
| **제공 · 필요** | 제공 — 새 검사 코드(6.3 — 권고 `D72`) · `gen_tags.py --suggest-refs` 의 추적 ID 후보 · 고른 행만 적용하는 인자(6.5 — 권고 `--apply-refs <파일>`) · 필요 — 검사기의 `TRACE_ID` · `_trace_in_band` · `_id_anchor_numbers`(이미 있다 · `검사 D54` 가 쓴다) |
| **필요한 번호** | 받음(2026-12-04 · 장부 · 물결 1) — 요구 `SR-259` · 설계 항목 `DD-RM-102` · Phase `rule_monitoring/doc_checker` 318 · `tag_tool/gen_tags` 58 · `documentation_system/doc_rules` 215 · `skills/doc_procedure` 313(2026-12-04 · 장부 · 조정자 발급 — skill 문장) · `DD-TT` · `DD-DS` 새 항목은 받지 않았다 — 필요해지면 멈추고 요청한다 / 판 번호 `v8.336` · 검사 코드 `D72`(장부 종류 아님) · 닫을 때 완료 항목 1 |
| **사슬 항목** | 고친다 — 요구 [SR-123]<!--r886363611705-->(«본문은 밖» 문장) · 설계 [DD-RM-54]<!--r104840435013-->(«본문의 인용은 요구가 뺐다» 줄) · [DD-DS-11]<!--r549198146629-->(«미정» 하나 풀림 · 6.5) / 새로 — 요구 1 · 설계 항목 1~2 · 시나리오 [OC-0006]<!--r604118372509--> 는 그대로(4 절) |
| **사슬 층 · 멈출 자리** | 멈춤 «계획 승인»(여기) → 멈춤 «요구» → 멈춤 «설계» → 구현(검사기 · 도구 · 시험) → 시험 계획 판정(고치지 않음 예측) → 규격 · 이행 → 이 저장소 정리(6.7 — 층마다 멈춤) → 멈춤 «들이기 앞» |
| **판 올림 예측** | 올린다 — `v8.336`(6 절 · 마감 때 `doc-edition` 으로 다시 판정) |
| **검사 무게** | 무겁다 — 새 검사 코드 하나(등재처 다섯) · 도구 인자 둘 · 사슬 두 층 · 회귀 시험(`check_all` 13단계가 돈다) |
| **계획 점검 물음 둘** | 바꾸는 진입점 · 명령을 설명하는 안내서가 있나 — 있다: `documents/Guide/system_internals.md`(코드 표) · `documents/Guide/invocation_map.md`(`gen_tags.py` 인자) · `skills/doc-work/references/tag_generators.md`(생성기 차례) — 5 절에 넣었다 / 바꾸는 함수를 바꿔 끼우는(mock) 시험이 있나 — `sync_refs` 를 부르는 시험을 작업 단계 첫 걸음에서 grep 으로 센다(지금 모른다) |
| **승인** | 계획 승인(2026-12-04) — 6.1 은 사람 «v8.336 에서 본문 Tag 꼴을 요구할 ID 계열은 다섯 으로 한다.»(조정자 전달) · 6.2 ~ 6.7 은 권고대로 — 사람의 위임 «aas 위임 다시 줌» · «사슬 승인 포함 (Recommended)» 안에서 조정자 AI 세션이 승인(조정 쪽 판단) · 사슬 층도 같은 위임으로 조정자 AI 세션이 승인한다 |
| **성격** | 조율형 `Works`([체계 §4.8.8]<!--r135776853986-->) — 규격 · 검사기 · Tag 도구는 끝난 뒤에도 고쳐 나가는 Feature 가 키운다 · 이 폴더는 한 번 끝나는 묶음과 조율표를 갖는다 |
| **자리 판정** | `doc-place` 의 차례대로 — 자리가 넷(`doc_rules` · `doc_checker` · `gen_tags` · 이 폴더)이라 조율형 · 규격 · 검사기 · 판을 고쳐 작은 지시([작은지시]<!--r330907604190-->)가 아니다 |
| **작업 폴더** | 떼어 낸 작업 폴더 `<data>\0.spec_worktrees\aas-worker-20261204-4` · 가지 `aas-worker-20261204-4` · 바탕 `f23a36fd`(`v8.335`) · 병렬 가지가 아니다(세션 시작 hook) |
| **진척** | [work_task.md](work_task.md)<!--r658668323460--> · 결과는 [walkthrough](walkthrough.md)<!--r548954100305--> |
| **작성** | 2026-12-04 · Claude Opus 5.5(작업자 AI 세션 · 떼어 낸 작업 폴더) |

---

## 1. 무엇을 바라나

**사람의 원문**(2026-12-04 · 조정자 AI 세션 창 · 조정자 전달):
«SR-xxxxx 를 문장에 사용할때 Tag 형식을 사용해서, 클릭 또는 mouse 를 갖다 될때 그 내용이 보일 수 있게 해야 한다. 지금 각작업자들이 수정한 냉용들에 대해서 다시 검토해줘.»

**고른 답**: «규격 — aas 새 판으로 (Recommended)» — 풀이 «aas 에 규칙 · 검사(본문의 맨 요구 ID 를 경고) · 이행을 새 판으로 냄 — 따르는 넷은 그 판에서 전체를 바꿈. v8.335 칸 «ID 로 바꾼다» 도 «Tag 꼴로» 로 밝힘».
**위임**: «aas 위임 다시 줌» · 범위 «사슬 승인 포함 (Recommended)».
**같은 때 다른 답**: «범위 — SDD 전체 지금» — 따르는 세 저장소(`md_to_video` · `cloudflare_proj` · `energy_tower`)는 이 일과 따로 지금 SDD 전체를 바꾸는 중이다.

**왜 지금 쌓였나** — 이 세션이 다시 읽어 맞다고 본 것:

- 꼴의 정본은 규격 [자리별형태]<!--r507442918356--> 2번 «본문 참조 `[별명]<!--r번호-->`» 이다.
  그러나 검사는 제목만 본다 — 요구 [SR-123]<!--r886363611705--> 가 «본문의 인용은 이 요구 밖이다» 로 뺐다.
  - 근거: 뺀 까닭은 «본문의 ID 는 가리킴인지 이야기인지 뜻을 읽어야 가려져 전수로 알리면 소음이 된다»([OC-0006]<!--r604118372509--> · [SR-98]<!--r544005793947-->).
  - 결과: 검사가 없는 자리에 맨 ID 가 쌓였다 — `energy_tower` SDD 진입 파일 백틱 ID 75곳(조정자 grep).
- v8.335 이행 칸 (2) «요구 몫을 ID 로 바꾸고» 와 `041_chain.md` 의 «설계 줄은 위층 요구를 ID 로 가리킨다» 는 꼴을 밝히지 않았다.
  - 결과: 따르는 저장소 작업자들이 백틱 · 맨 글자로 적었다(2026-12-04).
- 마우스 올림 · 클릭으로 내용을 보이는 `tag-peek` 은 `<!--r번호-->` 가 있는 자리만 잡는다.
  - 근거: `obsidian/tag-peek/main.js` 의 참조 정규식(`RE_REF` · `RE_REF_NUM`)이 숨은 번호를 요구한다 · 같은 폴더 `tools/logic_check.js` 가 «백틱 안은 그대로 보이니 죽는다» 를 시험 문장으로 갖는다.
  - 확신도: 높다 — 코드를 읽었다 · 플러그인을 띄워 보지는 않았다.

**«요구를 뒤집는 것» 인 까닭** — [SR-123]<!--r886363611705--> 의 «본문은 밖» 은 판단이었다.
이번 일은 그 판단을 «사슬 문서의 본문은 안» 으로 좁혀 바꾼다 — 소음 걱정은 대상을 줄이고(6.2) 뺄 자리를 정해(6.4) 받는다.

## 2. 범위

| 포함 | 제외 |
|------|------|
| 규칙 — 본문에서 추적 ID 를 가리킬 때의 꼴(`052_reference.md`) | 따르는 저장소의 실제 따라가기 — 그 저장소 작업자 몫 |
| 검사 — 본문의 맨 추적 ID 를 경고(새 코드 · 6.3) | 사슬 문서가 아닌 문서의 본문(6.2 가 «사슬 문서만» 이면) |
| 고치기 도구 — 후보 내기 · 고른 행만 적용(6.5) | `tag-peek` 플러그인 — 이미 `<!--r번호-->` 를 잡는다 |
| 이행 — 새 판 `v8.336` 칸 · v8.335 칸 (2) 와 `041_chain.md` 문단에 «Tag 꼴» 을 밝힘(6.6) | 변경로그 v8.334 · v8.335(박제) |
| 이 저장소 사슬 문서 본문의 맨 추적 ID 정리(6.7) | 제목의 추적 ID — `검사 D54` 가 이미 받는다 |

## 3. 지금 있는 것 — 직접 읽음(2026-12-04 · 바탕 `f23a36fd`)

| 자리 | 무엇이 있나 | 이 일에 주는 것 |
|---|---|---|
| `scripts/check_docs.py` `check_trace_id_headings` | `검사 D53` · `D54` — 제목 줄만 · 계열 다섯 정규식 `TRACE_ID` · 번호 구간 거르기 `_trace_in_band` · 닻 번호 찾기 `_id_anchor_numbers` · 찾으면 붙일 표기를 알림에 보인다 | 그대로 다시 쓴다(작업 원칙 [WP-3.7]<!--r599264244146-->) — 새 검사는 «본문 줄» 을 같은 부품으로 훑는다 |
| `D54` 의 대상 | `UNIVERSAL_CODES` — 모든 문서 · 박제 · 누적 포함 | 본문을 같은 대상으로 넓히면 아래 셈처럼 수천 건 — 6.2 · 6.3 |
| `gen_tags.py --suggest-refs` | 후보를 TSV(파일 · 줄 · 지금 · 제안)로 낸다 — 표지 뒤 절 참조(`체계 §5.4`)만 · **추적 ID 는 안 잡는다** | 이 저장소에서 돌려 `SR-` 후보 0건을 봤다 — 6.5 |
| 고른 행만 적용하는 인자 | **없다** — [DD-DS-11]<!--r549198146629--> 가 «미정»(2026-08-20)으로 갖는다: «고른 것만 적용하는 인자는 없다 — `--auto-key` 는 전부 붙인다» | 이 일이 그 «미정» 을 푼다 — 6.5 |
| [OC-0006]<!--r604118372509--> | 기계가 후보 · AI 가 판별 · 고른 것만 적용 | 도구 흐름이 이 시나리오 그대로다 — 시나리오를 고치지 않는다(4 절) |

**이 저장소의 맨 추적 ID 수 — 추정**(스크래치 스크립트 · 코드 펜스 · frontmatter · 제목 · `«변경이력»` 구역 · 이미 Tag 꼴 · «ID 바로 뒤 같은 ID 의 Tag»(`SR-02[SR-02]<!--r…-->`) 를 뺐다).

| 대상 | 수 | 비고 |
|---|---:|---|
| `documents/` 의 모든 `.md`(+ `skills/` · `profiles/` · `directives/`) | 약 10,000 | 절반 남짓이 생성물 `Tag.md` 두 벌 · 나머지 대부분 작업 문서 · 완료 이력 · 변경로그 |
| 사슬 문서(`type` 이 `mrs` · `ocd` · `syrs` · `sdd` · `test`) | 약 150 | `SDD` 54 · `OCD` 50 · `SyRS` 35 · 시험 계획 11 · 계열별 `SR` 58 · `OC` 55 · `DD` 27 · `IT` 10 |

- 확신도: 낮다 — 손으로 쓴 정규식이라 검사기의 셈과 다를 수 있다 · 띄어 쓴 번호 구간(`` `SR-10` ~ `SR-12` ``)이 사슬 문서 셈에 몇 건 섞였다. 수는 작업 단계에서 검사기 출력으로 다시 잰다([WP-21]<!--r476959438020-->).
- 사슬 문서 안의 «맨 ID» 는 셋 중 둘이 백틱 안이었다 — 백틱 안은 `tag-peek` 이 못 잡으므로 대상이다(6.4).
- 오탐 갈래 셋을 봤다: 표기를 설명하는 본보기(`SDD/020_SDD_rule_monitoring/130_tag_integrity.md` 13.13.1 의 `` `MRS-n` `` · `` `SR-32` ``) · 사람 원문 인용(«SR-236 둘로 가름») · 띄어 쓴 번호 구간 — 6.4 가 받는다.

## 4. 사슬 판정

| 층 | 고치나 | 무엇을 · 왜 |
|---|---|---|
| `OCD` | 안 고친다(예측) | [OC-0006]<!--r604118372509--> «기계가 후보 · AI 판별 · 고른 것만 적용» 이 도구 흐름 그대로다 · 새 역할 · 새 흐름이 없다. 확신도: 중간 — 요구 층에서 «어긋날 때» 가 새로 나오면 위로 돌아간다 |
| `SyRS` | 고친다 | 새 요구 1 — «사슬 문서 본문에서 추적 ID 를 가리키면 그 자리가 참조 Tag `[ID]<!--r번호-->` 이고, 아니면 기계가 알린다» · [SR-123]<!--r886363611705--> 를 넓히지 않고 신설한다([doc-syrs §4.4]<!--r547809374974-->) · [SR-123]<!--r886363611705--> 의 «본문의 인용은 이 요구 밖이다» 문단을 «사슬 문서 본문은 새 요구가 받는다» 로 맞춘다 · 도구는 기존 [SR-59]<!--r646308525683-->(후보만)가 받는다 — 새 요구 없음 |
| `SDD` | 고친다 | 감시 설계 — `SDD/020_SDD_rule_monitoring/130_tag_integrity.md` 에 새 절 «본문의 추적 ID 인용»(새 설계 항목 `DD-RM-` 1) · 13.13.1 의 «본문의 인용은 요구가 뺐다» 줄을 새 절 가리킴으로 / Tag 도구 설계 — [DD-DS-11]<!--r549198146629--> 의 «미정» 을 풀고(고른 행만 적용) 추적 ID 후보를 적는다 · 새 설계 항목은 6.5 의 답이 «새 인자» 이고 그 규범이 [DD-DS-11]<!--r549198146629--> 의 범위를 넘으면 `DD-TT-` 1 |
| `Implementation` | 고친다 | `rule_monitoring/doc_checker` Phase 1 · `tag_tool/gen_tags` Phase 1 · `documentation_system/doc_rules` Phase 1 · (skill 문장을 고치면) `skills/doc_procedure` Phase 1 |
| `Integration_Test` | 안 고친다(예측) | 되풀이 접점 시험이 새로 생기지 않는다 — 단위 시험이 받는다. 구현 뒤 다시 판정 |

### 4.1 조율표

| Phase | 무엇 | 자리 |
|---|---|---|
| 318 | 본문 추적 ID 검사(6.3) | `Implementation/rule_monitoring/doc_checker/` |
| 58 | 후보 · 고른 행 적용(6.5) | `Implementation/tag_tool/gen_tags/` |
| 215 | 규격 · 이행 칸(5 절 14~19) | `Implementation/documentation_system/doc_rules/` |
| 313 | skill 문장(5 절 21~22 · `doc-ocd` · `doc-syrs` 자기검사 표) | `Implementation/skills/doc_procedure/` |

- 각 Phase 머리글이 이 계획서를 되가리킨다(양방향 링크 · [체계 §4.8.8]<!--r135776853986-->).

## 5. 고칠 자리 — 파일마다

| # | 파일 | 무엇을 | 층 · 멈춤 |
|:-:|---|---|---|
| 1 | `documents/SyRS/000_SyRS_ai_agent_skills/014_anchor_scope.md` | 새 요구 1 · [SR-123]<!--r886363611705--> 문단 하나 | 요구 — 멈춤 |
| 2 | `documents/SyRS/000_SyRS_ai_agent_skills/070_sources.md` | 출처 행 — 사람의 원문 | 요구 — 멈춤 |
| 3 | `documents/SyRS/CHANGELOG.md` | 변경이력 한 항목 | 요구 — 멈춤 |
| 3a | `documents/Traceability.md` | [Traceability §4.1]<!--r439845527745--> 의 [OC-0006]<!--r604118372509--> 행에 새 요구 · [Traceability §4.2]<!--r770347958625--> 에 새 설계 항목 행(설계 층) · 변경이력 — 그 두 절은 사람이 쓰는 선언이다(2026-12-04 요구 층에서 더함) | 요구 · 설계 — 멈춤 |
| 4 | `documents/SDD/020_SDD_rule_monitoring/130_tag_integrity.md` | 새 절(설계 항목 1) · 13.13.1 한 줄 | 설계 — 멈춤 |
| 5 | `documents/SDD/020_SDD_rule_monitoring.md` | 설계 항목 범위 표기(`검사 D19` 가 요구하면) | 설계 — 멈춤 |
| 6 | `documents/SDD/040_SDD_documentation_system/030_traceability.md` | [DD-DS-11]<!--r549198146629--> «미정» 풀기 · 추적 ID 후보 | 설계 — 멈춤 |
| 7 | `documents/SDD/050_SDD_tag_tool/…`(새 설계 항목이면) | 6.5 | 설계 — 멈춤 |
| 8 | `documents/SDD/020_SDD_rule_monitoring/CHANGELOG.md` · `documents/SDD/040_SDD_documentation_system/CHANGELOG.md` | 변경이력 | 설계 — 멈춤 |
| 9 | `scripts/check_docs.py` | 새 검사(본문 줄) · 코드 등재(`_code_types` · 코드 목록) | 구현 |
| 10 | `scripts/messages/ko.json` · `scripts/messages/en.json` | 알림 문장 | 구현 |
| 11 | `scripts/gen_tags.py` | `--suggest-refs` 에 추적 ID 후보 · 고른 행만 적용하는 인자 | 구현 |
| 12 | `tests/test_check_body_trace_id.py`(새) · `tests/` 의 `gen_tags` 시험 하나(새 또는 기존) | 실패 시험 먼저 | 구현 |
| 13 | `documents/Implementation/rule_monitoring/doc_checker/feature_task/phase_NN.md` · `documents/Implementation/tag_tool/gen_tags/feature_task/phase_NN.md` · `documents/Implementation/documentation_system/doc_rules/feature_task/phase_NN.md` | Phase 셋(번호는 장부) | 구현 |
| 14 | `documents/documentation_system/052_reference.md` | «인용한 제목에는 참조 Tag 를 단다» 표의 «대상 밖» 칸에서 «본문» 을 걷고 «본문의 인용» 소절 하나(대상 · 대상 밖 · 검사 · 도구) | 규격 |
| 15 | `documents/documentation_system/041_chain.md` | «설계 줄은 위층 요구를 ID 로 가리킨다» 문단 — «ID 로» 를 «참조 Tag `[ID]<!--r번호-->` 로([자리별형태]<!--r507442918356--> 2번)» 로 | 규격 |
| 16 | `documents/documentation_system/051_checks.md` | 코드 표 한 행 | 규격 |
| 17 | `documents/documentation_system/980_glossary.md` | «맨 추적 ID» 한 행(쓰면) | 규격 |
| 18 | `documents/documentation_system/migration_table.md` | v8.335 칸 (2) «ID 로» → «참조 Tag 꼴로» · 새 칸 `v8.336`(마지막) | 판 |
| 19 | `documents/documentation_system/Changelog/change_log_2026-12-04_v8.336_<slug>.md`(새) · `.doccheck.json` | 판 여덟 걸음 | 판 |
| 20 | `documents/Guide/system_internals.md` · `documents/Guide/invocation_map.md` | 코드 표 · 인자 | 구현 뒤 |
| 21 | `skills/doc-verify/SKILL.md` | 코드 표 한 행 | 구현 뒤 |
| 22 | `skills/doc-work/references/tag_generators.md` · `skills/doc-sdd/SKILL.md`(387행 «ID 로 가리킨다») · `skills/doc-sdd/references/normative_cases.md`(171행) | «ID 로» 를 «참조 Tag 꼴로» · 고치는 차례 | 구현 뒤 |
| 23 | 이 저장소 사슬 문서 — `documents/OCD/` · `documents/SyRS/` · `documents/SDD/` · `documents/Integration_Test/Integration_Test.md` | 본문의 맨 추적 ID 를 참조 Tag 꼴로(6.7) | 각 층 — 멈춤 |

- 등재처 다섯(코드 목록 · `_code_types` · 메시지 두 벌 · 규격 코드 표 · `doc-verify` 표 · Guide 코드 표)을 한 걸음에 고친다 — 대기열 `Q-553` 교훈(한 자리를 빠뜨리면 `검사 D3` 가 운다).
- 확신도: 중간 — 등재처 목록은 `D71` 이 든 파일을 grep 으로 찾은 것이다 · 작업 단계 첫 걸음에서 다시 센다.

## 6. 정할 것 일곱 — 권고 · 다른 안 · 근거 · 확신도

### 6.1 대상 계열 — 권고: 다섯 계열(`MRS` · `OC` · `SR` · `IT` · `DD-<약칭>`)

- 근거: 사람은 «SR» 을 말했지만 바라는 것은 «마우스 올림 · 클릭으로 내용이 보인다» 이다 — 다섯 계열 모두 정의처 닻(`검사 D53`)이 있어 똑같이 보일 수 있다.
- 근거: `검사 D54` 가 이미 같은 정규식 `TRACE_ID` 로 다섯을 읽는다 — 한 계열만 떼면 정규식이 둘이 된다.
- 결과: 따르는 저장소는 `SR` 뒤에 `OC` · `IT` · `DD` 도 바꾼다 — 지금 SDD 전체 작업(`SR` 만)과 이어서 한 번 더 걷는다.
- 다른 안: `SR` 만 — 사람의 말 그대로 · 따르는 쪽 일이 작다. 다른 계열의 맨 ID 는 그대로 남아 본보기가 된다.
- 확신도: 중간 — 사람이 «SR» 만 뜻했을 수 있다.

### 6.2 대상 문서 — 권고: 사슬 문서 다섯 계열(`mrs` · `ocd` · `syrs` · `sdd` · `test`)

- 근거: 사슬 문서는 갱신형이고 다음 항목을 쓸 때 옆에서 읽힌다 — 본보기 자리다. 사람이 문제 삼은 자리(SDD)도 여기다.
- 근거: 모든 문서로 넓히면 이 저장소에서만 약 10,000 건 — [SR-123]<!--r886363611705--> 가 걱정한 «전수로 알리면 소음» 이 그대로 난다.
- 다른 안 ㉠: 모든 문서(`D54` 처럼) — 박제 · 누적도 본보기라는 2026-09-15 결정과 결은 맞지만 수가 감당되지 않는다.
- 다른 안 ㉡: 사슬 문서 + 규격 · Guide · skill — 규격의 예시가 본보기 자리라 오탐이 많다(3 절).
- 확신도: 중간 — 작업 문서(계획서 · 진척)도 사슬 ID 를 많이 쓴다 · 넓히는 것은 뒤 판에서 할 수 있다.

### 6.3 검사 코드 — 권고: 새 코드 `D72`(경고)

- 근거: 대상이 다르다 — `D54` 는 모든 문서(`UNIVERSAL_CODES`) · 새 검사는 사슬 문서만. 코드마다 계열 표(`_code_types`)를 하나 갖는다.
- 근거: 경고 기준선은 코드별 건수를 굳힌다 — `D54` 를 넓히면 따르는 저장소의 `D54` 기준선이 제목과 본문을 섞어 센다.
- 다른 안: `D54` 넓히기 — 처방이 같아 «처방이 같으면 코드 하나»([DD-RM-19]<!--r847302615594--> 끝)에 맞는다. 대상과 기준선이 갈려 기각 쪽.
- 확신도: 중간.

### 6.4 대상 밖 — 권고: 아래 아홉

| 뺀다 | 까닭 |
|---|---|
| 코드 펜스 · frontmatter | 숨을 수 없는 자리 — 형태 5 · 6 |
| 제목 줄 | `검사 D53` · `D54` 가 받는다 |
| 번호 구간(`SR-0001`~`0019` · `` `SR-10` ~ `SR-12` ``) | 대역은 항목이 아니다 — `_trace_in_band` 를 쓴다 |
| `tag:no_check` 줄 | 표기를 설명하는 본보기 — [OC-0006]<!--r604118372509--> «규칙을 가르치는 문서의 본보기는 가리킴이 아니다» |
| 변경이력 구역(`## 변경이력` · `## 📝`) | 그때의 사실 서술 — 따르는 쪽 지시서(`instruction_sdd_tag_form`)와 같은 선 |
| «» 안 — 사람 원문 인용 | 원문을 고치지 않는다 · 근거는 ID 로 따로 가리킨다 |
| ID 바로 뒤에 같은 ID 의 Tag(`SR-02[SR-02]<!--r…-->` · `**IT-01**[IT-01]<!--t…-->`) | 이미 보인다 — 「닻이 별명을 두 번 보이게 한다」와 같은 꼴 |
| 그 줄이 속한 절의 정의 ID(자기 가리킴) | 자기에게 마우스를 올릴 까닭이 없다 |
| 생성물(`GENERATED_INDEX_TYPES`) | 기계가 다시 쓴다 |

- **백틱 안은 대상이다** — 백틱 안의 Tag 는 `tag-peek` 이 못 잡는다. 바꿀 때 백틱을 걷는다(`` `SR-0079` `` → `[SR-0079]<!--r번호-->`).
- 결과: 이 저장소 사슬 문서의 맨 ID 셋 중 둘이 백틱 안이다(3 절) — 다 바뀐다.
- 확신도: 중간 — «» 빼기는 사람 원문 밖의 «» (용어 강조)도 뺀다. 오탐을 줄이는 대신 빠짐이 생긴다.

### 6.5 고치기 도구 — 권고: 후보에 추적 ID 를 더하고, 고른 행만 적용하는 인자를 새로

- 지금: `--suggest-refs` 는 추적 ID 를 안 잡고(3 절) · 고른 것만 적용하는 인자가 없다([DD-DS-11]<!--r549198146629--> «미정»).
- 안: (가) `--suggest-refs` 가 6.2 · 6.4 범위의 맨 추적 ID 를 후보 행으로 낸다 — 제안은 `[ID]<!--r번호-->` · 번호를 못 찾거나 둘이면 후보로 내지 않고 그 까닭을 알린다. (나) `--apply-refs <TSV 파일>` — 그 파일에 남은 행만, 줄의 «지금» 글자가 그대로일 때만 바꾼다.
- 근거: [OC-0006]<!--r604118372509--> 흐름 «기계 후보 → AI 판별 → 고른 것만 적용» 을 그대로 잇는다 · [SR-59]<!--r646308525683--> 는 «후보만» 을 «판별 없이 붙이지 않는다» 로 읽는다(적용은 AI 가 고른 행).
- 근거: `energy_tower` SDD 진입 파일만 75곳 — 손으로 고치면 빠뜨림 · 번호 틀림이 생긴다.
- 다른 안 ㉠: 후보만 더하고 적용은 AI 가 손으로 — 작다 · 수가 큰 저장소에서 느리다.
- 다른 안 ㉡: 도구 없음 — 검사 알림이 붙일 표기를 보이므로(`D54` 처럼) 그것을 보고 고친다.
- 확신도: 중간 — 적용 인자는 `sync_refs` 의 쓰기 길을 다시 쓸 수 있는지에 따라 크기가 갈린다(작업 단계에서 잰다).

### 6.6 v8.335 칸 (2) · `041_chain.md` 문단 — 권고: 지금 «참조 Tag 꼴로» 를 밝히고, 본문 전체는 새 판 칸이 받는다

- v8.335 칸 (2) «요구 몫을 ID 로 바꾸고» → «요구 몫을 참조 Tag `[ID]<!--r번호-->` 로 바꾸고».
  - 근거: 이행표 칸은 박제가 아니다 — 같은 날 `체계 v8.334` 칸을 고쳤다(`d71_cleanup_edition` 계획서 3.2).
  - 근거: 아직 v8.335 를 밟는 저장소(`cloudflare_proj` · `energy_tower`)가 같은 실수를 되풀이하지 않는다.
- `041_chain.md` 문단의 «ID 로 가리킨다» 세 자리 → «참조 Tag 로 가리킨다([자리별형태]<!--r507442918356--> 2번)».
- 새 칸 `v8.336` — 6.7 의 따르는 쪽 판: (1) `check_docs.py --root <루트>` 로 `D72` 목록 · 0건이면 할 일 없음 (2) `gen_tags.py --root <루트> --suggest-refs` 로 후보를 파일에 받고 판별해 남긴 행만 `--apply-refs` (3) 번호를 못 찾은 ID 는 정의 제목에 닻부터(`D53` 처방) (4) 사슬 문서라 층마다 사람 검토 · 이 판의 커밋에 함께 (5) 한 세션을 넘으면 [체계 §6.4]<!--r612884306329--> «미뤄도 되는 경우» 대로 별도 작업 · 그동안은 기준선 (6) 고친 «뒤» 목록을 다시 읽고 `--update-baseline`(기준선이 없으면 건너뜀).
- 다른 안: v8.335 칸을 그대로 두고 새 칸만 — 지금 v8.335 를 밟는 저장소가 두 칸을 다르게 읽는다.
- 확신도: 높다 — 사람의 고른 답 풀이가 «v8.335 칸 «ID 로 바꾼다» 도 «Tag 꼴로» 로 밝힘» 을 적었다.

### 6.7 이 저장소 자신의 정리 — 권고: 이 일 안에서, 도구로, 층마다 멈춤

- 수: 사슬 문서 약 150곳(3 절 · 추정) — `OCD` · `SyRS` · `SDD` · 시험 계획 네 층.
- 근거: [체계 §6.4]<!--r612884306329--> 기본값은 «본보기가 될 수 있으면 그때 전면 개편» — 이 저장소의 사슬 문서는 따르는 저장소 작업자가 본보기로 읽는다.
- 근거: 도구(6.5)가 서면 한 세션 안이다(추정) — «미뤄도 되는 경우» 에 들지 않는다.
- 차례: 도구를 들인 뒤 `--suggest-refs` → 판별 → `--apply-refs` → 층마다 멈춤(조정자 승인) · 규칙 커밋과 정리 커밋을 가른다.
- 다른 안: 기준선이 받고 별도 작업 — 이 일이 가볍다 · 그 사이 이 저장소가 옛 꼴의 본보기로 남는다.
- 확신도: 중간 — 150 은 추정이고 판별에서 빠질 행(본보기)이 몇인지 모른다.

## 7. 필요한 번호 — 종류와 개수

| 종류 | 개수 | 언제 받나 |
|---|---:|---|
| 요구 `SR` | 1 | 요구 층 걸음 앞 |
| 설계 항목 `DD-RM` | 1 | 설계 층 걸음 앞 |
| 설계 항목 `DD-TT` 또는 `DD-DS` | 0 ~ 1 | 6.5 의 답에 따라 — 설계 층 걸음 앞 |
| Phase | 3 ~ 4 | `rule_monitoring/doc_checker` · `tag_tool/gen_tags` · `documentation_system/doc_rules` · (skill 을 고치면) `skills/doc_procedure` |
| 시험 항목 `IT` · 시나리오 `OC` · 대기열 | 0 | — |
| 판 번호 | `v8.336` | 장부 종류 아님 · 직전 판 + 1([판번호]<!--r453924440080-->) |
| 검사 코드 | `D72` | 장부 종류 아님 · 6.3 |
| 완료 항목 | 1 | 닫을 때 |

## 8. 차례와 멈춤

| # | 걸음 | 멈춤 |
|:-:|---|---|
| 1 | 계획 — 이 문서 | **계획 승인** |
| 2 | 요구 — 5 절 1~3 | **요구 승인** |
| 3 | 설계 — 5 절 4~8 | **설계 승인** |
| 4 | 구현 — 실패 시험 먼저 → 검사기 · 도구 → 회귀 · Phase 셋 | — |
| 5 | 시험 계획 판정 · 규격 · Guide · skill — 5 절 14~17 · 20~22 | — |
| 6 | 이 저장소 정리 — 5 절 23 · 층마다 | **층마다 승인**(`OCD` · `SyRS` · `SDD` · 시험 계획) |
| 7 | 판 여덟 걸음 — 이행 칸 `v8.336` 이 마지막 · v8.335 칸 (2) | — |
| 8 | `check_all` · 신선도 쌍마다 읽고 갱신 · 종료 절차 | **들이기 앞** |

- 커밋: 층마다 한 커밋 · 정리 커밋은 규칙 커밋과 따로 · 판은 한 커밋.

## 9. 되돌리기

- 검사 코드를 빼면 경고가 사라질 뿐 문서는 그대로다 — 코드 등재처 다섯을 함께 되돌린다.
- 정리 커밋은 따로라 그 커밋만 되돌릴 수 있다 — 표기만 바꿔 뜻은 그대로다.

## 변경이력

- **2026-12-04 (5차)** — 닫았다 — 완료 848차 · 판 `v8.336`(Claude Opus 5.5 · 작업자 AI 세션).

- **2026-12-04 (4차)** — «변경 대상» 에 `documents/documentation_system/templates.md` 를 더함 — 조정자 답(2026-12-04): 작성예시의 맨 추적 ID 를 이번 판에서 고치고 Phase `doc_rules` 215 가 받는다(Claude Opus 5.5).

- **2026-12-04 (3차)** — «변경 대상» 에 `skills/doc-ocd/SKILL.md` · `skills/doc-syrs/SKILL.md`(`검사 D28` 이 요구하는 `D72` 짝 줄)와 Phase `skills/doc_procedure` 313 의 파일 둘을 더함 · «필요한 번호» 행과 4.1 조율표에 313 — 조정자 승인 · 발급(2026-12-04)(Claude Opus 5.5).

- **2026-12-04 (2차)** — «변경 대상» 에 계획 밖 파일 셋(세 Feature 의 `feature_plan.md`)을 더함 — 조정자 승인(2026-12-04) · Phase 를 여는 일의 짝 갱신(`implements` · 변경이력 한 줄)(Claude Opus 5.5).

- **2026-12-04** — 최초 작성(Claude Opus 5.5 · 작업자 AI 세션).

## 용어 요약표

| 용어 | 쉬운 설명 |
|---|---|
| 추적 ID | 사슬 항목의 번호 — `SR-12` · `OC-0006` · `DD-RM-54` 같은 것 |
| 맨 추적 ID | Tag 없이 글자로만 적은 추적 ID — 마우스를 올려도 아무것도 안 보인다 |
| 참조 Tag | `[별명]<!--r번호-->` — 숨은 번호로 정의 자리를 가리키는 표기 |
| 정의처 닻 | 그 ID 를 정의하는 제목 끝의 `[ID]<!--t번호-->` |
| `tag-peek` | 참조 Tag 에 마우스를 올리면 가리킨 내용을 보여 주는 Obsidian 플러그인 |
| 기준선(baseline) | 지금 있는 경고 수를 굳혀 «늘었을 때만» 알리게 하는 장치 |
| 조율형 | 자리가 여럿인 일을 한 `Works` 폴더가 조율표로 묶는 꼴 |
