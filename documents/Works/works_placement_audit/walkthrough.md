---
type: walkthrough
updated: 2026-08-14
status: closed
tag: t548337913971
---

# 결과 보고 — `Works/` 배치 전수 판정

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| 무엇을 했나 | `Works/` **56개**를 세 질문으로 전수 판정했다 |
| 결과 | 🟢 **삭제 후보 0건.** 별건 하나(`skill_staleness_analysis`)를 찾았다 |
| 자리 | 여기 — 후보가 0이라 `Implementation/` 쪽 Phase 를 열지 않았다 |

> **이 문서가 쓰는 기호**([체계 §1.2]<!--r786734686802-->): 🟢 **유지·통과** · ⚠ **주의** · 🔴 **가장 자주 틀리는 곳**

---

## 1. 문제

`Works/` 에 `doc_system_*` 이 **일곱**이고 `doc_consistency_audit` 도 있다.
이름만 보면 `Implementation/documentation_system` · `Implementation/rule_monitoring` 의 몫으로 보인다.

## 2. 판정 결과 — 여섯 범주

### 2.1 대응 Feature 신설 «이전» — 그때 갈 곳이 없었다 (21건)

| Feature | 신설일 | 그 이전 작업 |
|---|---|---|
| `documentation_system` | **2026-08-09** | `doc_system_migration`(07-29) · `doc_consistency_audit`(07-30) · `doc_system_refactor`(07-30) · `guide_extraction`(07-30) · `stale_banner_scope`(07-30) · `memory_rename`(07-30) · `changelog_placement`(08-01) · `placement_criterion`(08-01) · `document_set_fixation`(08-02) · `doc_system_relocate`(08-05) · `doc_system_split`(08-05) · `doc_system_rationale_extract`(08-05) · `foldered_doc_spec`(08-05) · `foldered_doc_spec_relocate`(08-06) · `index_doc_type`(08-06) · `project_task_changelog_split`(08-08) |
| `rule_monitoring/*` | **2026-08-06** | `staleness_dedup`(08-03) |
| `Skills/*` | **2026-08-01** | `skillization`(07-29) · `register_antigravity_skill`(07-29) |
| `Deploy/*` | **2026-08-01** | `workspace_profile_portability`(07-29) |

**사용자가 지목한 여덟 중 여섯이 여기 있다.**
🔴 **소급 판정을 하지 않는다** — 없던 자리를 두고 「잘못 놓았다」고 하면
`doc-place` 가 생기기 전 작업이 **전부 위반**이 된다.

### 2.2 Feature·층을 «만든» 작업 (4건)

`doc_system_design_layer` · `helper_layer` · `rule_monitoring_feature_split` · `rule_monitoring_plan_narrowing`

**그 Feature 를 여는 일 자체는 일회성이다.** 자기가 만든 자리로 들어갈 수 없다.

### 2.3 사슬 문서 작업 — Feature 의 몫이 아니다 (8건)

`doc_system_requirement`(`SyRS`) · `ocd_introduction`·`ocd_and_id_scheme`(`OCD`) ·
`profile_layer_upstream` · `sdd_decomposition` · `sdd_rule_monitoring_split` ·
`syrs_changelog_split` · `typed_manifest_changelog_split`

`SyRS`·`OCD`·`SDD` 는 **어느 Feature 에도 속하지 않는다.**

### 2.4 Phase 짝이 있는 조율형 — 현재 규격대로다 (12건)

`circled_numeral_cleanup` · `closing_enforcement` · `cross_cutting_work_spec` ·
`format_section_split` · `queue_reference_integrity` · `skills_axis_cleanup` ·
`walkthrough_status_unify` · `walkthrough_type_integrity` · `work_task_foldering` ·
`sdd_design_principles` · `guide_system_internals` · `changelog_generator_generalize` ·
`project_task_split`

**지금 방식이 이것이다**([체계 §4.8.8]<!--r135776853986-->) — `Works/` 와 `Implementation/` Phase 를 **둘 다** 만든다.
즉 `Works/` 에 남는 것이 정상이다.

### 2.5 Feature 는 있으나 내용이 `Implementation/` 에 «없다» (3건)

`id_width_to_project` · `ocd_and_id_scheme` · `project_task_queue_hygiene` · `crlf_write_fix`

**질문 2에서 걸러졌다.** `Implementation/documentation_system` 의 Phase 1~13 을 전수로 대조했고
ID 자릿수 · 예정 표 정리 · CRLF 는 **어느 Phase 에도 없다.** `Works/` 가 **유일본**이다.

### 2.6 어느 Feature 에도 안 닿는다 (5건)

`markdownlint_table_style`(편집 환경) · `mcp_integration`(미결) · `pilot_agent_verification`(검증) ·
`stale_cleanup` · `terminology_notation`(작업 원칙) · `update_manual`

## 3. 계획대로 되지 않은 것

### 3.1 이름이 만든 가설이 전부 빗나갔다

| 가설 | 실제 |
|---|---|
| `doc_system_*` 은 `documentation_system` 몫 | **여섯이 그 Feature 신설 이전**이다 |
| `doc_consistency_audit` 은 `rule_monitoring` 몫 | 그 Feature 신설 **하루 전**(07-30 vs 07-31) |

**이름이 같은 계열이라는 것은 그 시기에 그 주제를 집중적으로 다뤘다는 뜻**이지
한곳으로 모였어야 한다는 뜻이 아니다.

### 3.2 전례를 찾았다 — 처리 방식이 이미 확립되어 있었다

`Implementation/rule_monitoring/implementation_plan.md:236` 이 적고 있다 —
*"처음에 `Works/multi_doc_root/` 로 만들었다가 여기로 옮겼다. **사용자 지적이 계기**다."*

**그때는 `git mv` 로 옮겨 원본이 남지 않았다.** `Works/doc_rule_monitoring` 도 같다
(2026-07-31 · `66ef0e7`). 🔴 **이 저장소에는 「복사하고 남긴」 전례가 없다.**

### 3.3 ⚠ 별건 하나 — `skill_staleness_analysis`

| 무엇 | 근거 |
|---|---|
| 계획서 자신이 | *"**조사가 본체**라 결과는 `Analysis/` 박제가 갖는다"* |
| `doc-place` 1-b | *"아무것도 안 고쳤다 → `Analysis/` 하나 · **폴더 없음**"* |
| 실물 | 폴더 + 3종. 계획서·`Work_Task` 가 아직 `draft` |

**`Implementation/` 잔재가 아니라 `Analysis/` 쪽 문제다.** 이번 범위 밖이라 손대지 않았다.

## 4. 검증

| # | 항목 | 결과 |
|---|------|------|
| V1 | 전수성 | 🟢 **56개 전부** 여섯 범주 중 하나에 배정 |
| V2 | 시점 근거 | 🟢 `git log --diff-filter=A` 최초 커밋일 — 기억이 아니다 |
| V3 | 내용 대조 | 🟢 Phase 1~13 제목 전수 대조 |
| V4·V5 | 링크·완료 등재 | 🟢 **삭제가 없어 위험이 성립하지 않았다** |

## 5. 남긴 것

| 무엇 | 상태 |
|------|------|
| `skill_staleness_analysis` | **별건** — `Analysis/` 판정. 예정 등재를 권고한다 |
| 「복사하고 남기기」 재발 방지 | **만들지 않았다** — 사례가 **0건**이다([체계 §5.5.5]<!--r569348331303-->) |

---

## 변경이력

- **2026-08-14** — 작성. 작업 종료. Phase B~D 는 후보 0건으로 취소.

## 용어 요약표

| 용어 | 쉬운 설명 |
|------|-----------|
| 소급 판정 | **그때 없던 규칙**으로 과거를 위반이라 하는 것 |
| 유일본 | 그 내용을 가진 **유일한 문서**. 지우면 사라진다 |
| 조율형 | 산출물이 두 곳 이상에 걸칠 때 조율표를 갖는 작업 폴더([체계 §4.8.8]<!--r135776853986-->) |
| 사슬 문서 | `MRS`·`OCD`·`SyRS`·`SDD` — 요구에서 설계로 내려가는 추적 사슬 |
| 전수 판정 | 표본이 아니라 **전부**를 하나씩 판정하는 것 |
