---
type: tag_index
updated: 2026-08-21
status: reviewed
---

# Tag — 절 이름 사전

| 항목 | 내용 |
|------|------|
| **진입점** | [문서 지도](README.md) |
| **성격** | **생성물** — `gen_tags.py` 가 만든다. 손으로 고치지 않는다(체계 §4.5) |

> **규격은 [체계 §4.3.1](documentation_system/04_format.md) 가 갖는다.**
> 여기는 «어디에 무엇이 있나» 만 비춘다.
>
> **읽을 때는 검색이면 된다** — 접두 `t` + 번호로 원문 하나, `r` + 번호로 참조 전부.
> 이 사전은 참조를 **쓸 때** 번호를 찾는 창구다.
>
> **「절」 칸이 무엇을 가리키는지 말한다** — 파일만으로는 그 안 어디인지 모른다.
> **「참조」 는 그 번호를 가리키는 곳의 수**다. `0` 이면 아직 아무도 안 쓴다.
>
> **「문서명」·「auto」 두 열은 «사람» 이 쓴다**(체계 §4.3.1 · `v8.105`).
> 나머지는 기계가 다시 뽑지만 **이 둘은 읽어서 보존한다** — 여기에 적으면 남는다.
> **「문서명」** 은 참조에 보일 표지다(`04_format.md` → **체계**).
> **「auto」** 는 별명을 자동으로 만들까다 — 절은 `자동`, 추적 ID 는 `수동`.
>
> **사람 입력의 정본은 «최상위» 사전 하나다.** 사전이 여럿이면 위쪽이 이긴다(`SR-53`).

---

| 별명 | 번호 | 문서명 | auto | 파일 | 절 | 참조 |
|---|---|---|---|---|---|--:|
| ADR-0001 | `664921806324` |  | 수동 | [0001_change_contract_design.md](Decisions/0001_change_contract_design.md) | ADR-0001 · 변경 계약(change-contract)… | 0 |
| ADR-0002 | `783790280724` |  | 수동 | [0002_memory_asset_rename.md](Decisions/0002_memory_asset_rename.md) | ADR-0002 · `memory/` 자산을 `directi… | 27 |
| ADR-0003 | `298886917933` |  | 수동 | [0003_single_repo_typed_manifest.md](Decisions/0003_single_repo_typed_manifest.md) | ADR-0003 · 단일 저장소 + 타입형 manifest … | 5 |
| ADR-0004 | `230222463273` |  | 수동 | [0004_external_review_response.md](Decisions/0004_external_review_response.md) | ADR-0004 · 외부 설계 검토 7건에 대한 처리 결정 | 1 |
| ADR-0005 | `855065486632` |  | 수동 | [0005_codex_agent_toml.md](Decisions/0005_codex_agent_toml.md) | ADR-0005 · Codex 에이전트 포맷 정정 — YAM… | 5 |
| ADR-0006 | `473770034705` |  | 수동 | [0006_reject_shared_agents_path.md](Decisions/0006_reject_shared_agents_path.md) | ADR-0006 · `~/.agents/skills` 단일 … | 1 |
| ADR-0007 | `878035809022` |  | 수동 | [0007_rule_monitoring_kickoff.md](Decisions/0007_rule_monitoring_kickoff.md) | ADR-0007 · 감시 층 — **착수 시점의 진단과 설계… | 9 |
| ADR-0008 | `905988907648` |  | 수동 | [0008_false_positive_layers.md](Decisions/0008_false_positive_layers.md) | ADR-0008 · 감시 규칙이 오탐을 낼 때 — **세 층… | 14 |
| ADR-0009 | `379897924270` |  | 수동 | [0009_vv_process_as_collaboration_model.md](Decisions/0009_vv_process_as_collaboration_model.md) | ADR-0009 · 사람–AI 협업 모델로 **V&V 프로세… | 7 |
| ADR-0010 | `340398109046` |  | 수동 | [0010_pilot_hello_spec_exemption.md](Decisions/0010_pilot_hello_spec_exemption.md) | ADR-0010 · `pilot-hello` 를 `SKILL… | 0 |
| ADR-0011 | `762869056553` |  | 수동 | [0011_drop_applied_system_version.md](Decisions/0011_drop_applied_system_version.md) | ADR-0011 · `documents/README.md` … | 0 |
| ADR-0012 | `829770068011` |  | 수동 | [0012_reject_h7_generalization.md](Decisions/0012_reject_h7_generalization.md) | ADR-0012 · 예정 20(c) `H7` 일반화를 **기… | 1 |
| ADR-0013 | `150347627862` |  | 수동 | [0013_reject_rule_check_two_way_link.md](Decisions/0013_reject_rule_check_two_way_link.md) | ADR-0013 · 「규칙과 검사 코드를 양방향으로 잇는다」… | 2 |
| ADR-0014 | `920417559977` |  | 수동 | [0014_sr38_not_implemented.md](Decisions/0014_sr38_not_implemented.md) | ADR-0014 ·(세션 종료 환기)을 **더 구현하지 않는… | 3 |
| ADR-0015 | `711563051686` |  | 수동 | [0015_reject_profiles_doc_axis.md](Decisions/0015_reject_profiles_doc_axis.md) | ADR-0015 · 「`profiles/` 에 문서 서식 검… | 4 |
| ADR-0016 | `417839265520` |  | 수동 | [0016_reject_working_principles_thinning.md](Decisions/0016_reject_working_principles_thinning.md) | ADR-0016 · 「작업 원칙을 체계·출력 스타일로 넘겨 … | 0 |
| ADR-0017 | `975898890304` |  | 수동 | [0017_gen_tags_is_not_a_helper.md](Decisions/0017_gen_tags_is_not_a_helper.md) | ADR-0017 · `gen_tags` 는 helper 가 … | 0 |
| ADR-0018 | `547908311624` |  | 수동 | [0018_reject_bundling_for_deploy.md](Decisions/0018_reject_bundling_for_deploy.md) | ADR-0018 · 배포본의 참조를 살리려는 «동봉» 안을 … | 5 |
| ADR-0019 | `604719238551` |  | 수동 | [0019_widen_d15_not_the_axis.md](Decisions/0019_widen_d15_not_the_axis.md) | ADR-0019 · 축을 열지 않고 **`검사 D15` 의 … | 11 |
| ADR-DS-0001 | `378432267566` |  | 수동 | [ADR-DS-0001_reject_summary_layer.md](documentation_system/Decisions/ADR-DS-0001_reject_summary_layer.md) | ADR-DS-0001 · 파생 요약층(wiki)을 두지 않는… | 30 |
| ADR-DS-0002 | `161853013236` |  | 수동 | [ADR-DS-0002_toolform_implementation.md](documentation_system/Decisions/ADR-DS-0002_toolform_implementation.md) | ADR-DS-0002 · 도구형에도 `Implementati… | 0 |
| ADR-DS-0003 | `653901354896` |  | 수동 | [ADR-DS-0003_toolform_syrs.md](documentation_system/Decisions/ADR-DS-0003_toolform_syrs.md) | ADR-DS-0003 · 도구형에도 `SyRS/`·`Syst… | 6 |
| ADR-DS-0004 | `919292620716` |  | 수동 | [ADR-DS-0004_placement_by_artifact.md](documentation_system/Decisions/ADR-DS-0004_placement_by_artifact.md) | ADR-DS-0004 · 배치 판별을 «유형» 이 아니라 «… | 8 |
| ADR-DS-0005 | `592322009487` |  | 수동 | [ADR-DS-0005_work_docs_no_sizing.md](documentation_system/Decisions/ADR-DS-0005_work_docs_no_sizing.md) | ADR-DS-0005 · 작업 문서는 규모를 판정하지 않고 … | 3 |
| ADR-DS-0006 | `289270161582` |  | 수동 | [ADR-DS-0006_root_readme_links_only.md](documentation_system/Decisions/ADR-DS-0006_root_readme_links_only.md) | ADR-DS-0006 · 저장소 루트 `README.md` … | 2 |
| ADR-DS-0007 | `219697160942` |  | 수동 | [ADR-DS-0007_changelog_placement.md](documentation_system/Decisions/ADR-DS-0007_changelog_placement.md) | ADR-DS-0007 · 변경이력은 **끝**에 두고, **… | 4 |
| ADR-DS-0008 | `896916301860` |  | 수동 | [ADR-DS-0008_check_spec_from_false_positives.md](documentation_system/Decisions/ADR-DS-0008_check_spec_from_false_positives.md) | ADR-DS-0008 · 검사 규격은 **오탐 실측**이 정… | 2 |
| ADR-DS-0009 | `480212525167` |  | 수동 | [ADR-DS-0009_color_circle_state_only.md](documentation_system/Decisions/ADR-DS-0009_color_circle_state_only.md) | ADR-DS-0009 · 색 원은 **상태 전용**이고, 기… | 4 |
| ADR-DS-0010 | `915929018096` |  | 수동 | [ADR-DS-0010_frontmatter_value_needs_three_places.md](documentation_system/Decisions/ADR-DS-0010_frontmatter_value_needs_three_places.md) | ADR-DS-0010 · frontmatter 에 값·키를 … | 12 |
| ADR-DS-0011 | `775665494132` |  | 수동 | [ADR-DS-0011_handoff_closed_at_session_start.md](documentation_system/Decisions/ADR-DS-0011_handoff_closed_at_session_start.md) | ADR-DS-0011 · 세션 handoff 는 **프로젝트… | 11 |
| ADR-DS-0012 | `729549787659` |  | 수동 | [ADR-DS-0012_three_strands_and_read_scope.md](documentation_system/Decisions/ADR-DS-0012_three_strands_and_read_scope.md) | ADR-DS-0012 · 체계를 **세 갈래**로 갈랐고, … | 9 |
| ADR-DS-0013 | `222376063645` |  | 수동 | [ADR-DS-0013_header_table_not_frontmatter.md](documentation_system/Decisions/ADR-DS-0013_header_table_not_frontmatter.md) | ADR-DS-0013 · 머리글 표를 **frontmatte… | 7 |
| ADR-DS-0014 | `712152315717` |  | 수동 | [ADR-DS-0014_design_item_ids.md](documentation_system/Decisions/ADR-DS-0014_design_item_ids.md) | ADR-DS-0014 · 설계 항목에 **ID** 를 준다 … | 39 |
| ADR-DS-0015 | `938984474022` |  | 수동 | [ADR-DS-0015_section_tags.md](documentation_system/Decisions/ADR-DS-0015_section_tags.md) | ADR-DS-0015 · 절에 **Tag** 를 준다 — 무… | 6 |
| ADR-DS-0016 | `604812337951` |  | 수동 | [ADR-DS-0016_type_is_document_kind.md](documentation_system/Decisions/ADR-DS-0016_type_is_document_kind.md) | ADR-DS-0016 · `type` 은 «범주» 가 아니라… | 1 |
| ADR-DS-0017 | `771205468823` |  | 수동 | [ADR-DS-0017_reform_scope_reversal.md](documentation_system/Decisions/ADR-DS-0017_reform_scope_reversal.md) | ADR-DS-0017 · 규정이 바뀌면 «그때» 전면 개편한… | 0 |
| ADR-DS-0018 | `385920471663` |  | 수동 | [ADR-DS-0018_extract_whole_entry_and_retire_d7.md](documentation_system/Decisions/ADR-DS-0018_extract_whole_entry_and_retire_d7.md) | ADR-DS-0018 · 발췌 단위를 「항목 전체」로 뒤집고… | 0 |
| ADR-DS-0019 | `519473062814` |  | 수동 | [ADR-DS-0019_new_requirement_not_widened.md](documentation_system/Decisions/ADR-DS-0019_new_requirement_not_widened.md) | ADR-DS-0019 · 요구를 «넓히지» 않고 신설한다 —… | 0 |
| ADR-DS-0020 | `786641911932` |  | 수동 | [ADR-DS-0020_no_id_as_lookup_key.md](documentation_system/Decisions/ADR-DS-0020_no_id_as_lookup_key.md) | ADR-DS-0020 · 추적 ID 를 «조회 열쇠» 로 쓰… | 6 |
| ADR-DS-0021 | `754892744491` |  |  | [ADR-DS-0021_file_anchor_in_frontmatter.md](documentation_system/Decisions/ADR-DS-0021_file_anchor_in_frontmatter.md) | ADR-DS-0021 · 파일 닻을 `H1` 이 아니라 **… | 10 |
| DD-DS-01 | `378441645391` |  | 수동 | [documentation_system_design.md](SDD/documentation_system_design.md) | 1. 설계 원칙 — 여섯 (DD-DS-01) | 4 |
| DD-DS-02 | `478395455035` |  | 수동 | [documentation_system_design.md](SDD/documentation_system_design.md) | 2. 층 구조 — 무엇으로 이루어졌나 (DD-DS-02) | 0 |
| DD-DS-03 | `615028356440` |  | 수동 | [documentation_system_design.md](SDD/documentation_system_design.md) | 3. 추적성 — 를 어떻게 이행하나 (DD-DS-03) | 0 |
| DD-DS-04 | `422655843319` |  | 수동 | [documentation_system_design.md](SDD/documentation_system_design.md) | 3.1 이름 사전은 «발견되는 모든 자리» 에 놓인다 — (… | 18 |
| DD-DS-05 | `421715615669` |  | 수동 | [documentation_system_design.md](SDD/documentation_system_design.md) | 3.2 ~~추적 ID 의 «정의처» 는 사전이 푼다~~ — … | 26 |
| DD-DS-06 | `455034603227` |  | 수동 | [documentation_system_design.md](SDD/documentation_system_design.md) | 3.3 참조 동기화의 범위는 «배포되는가» 로 정한다 — (… | 18 |
| DD-DS-07 | `882914496327` |  | 수동 | [documentation_system_design.md](SDD/documentation_system_design.md) | 3.4 표기의 정본은 «규칙서» 가 갖는다 — (DD-DS-… | 6 |
| DD-DS-08 | `178746036291` |  | 수동 | [documentation_system_design.md](SDD/documentation_system_design.md) | 3.5 사전은 «사람이 정하는 값» 을 담고 잃지 않는다 —… | 3 |
| DD-DS-09 | `240012270076` |  | 수동 | [documentation_system_design.md](SDD/documentation_system_design.md) | 3.6 별명이 «문서명 + 절» 을 담아 갱신 지점을 하나로… | 1 |
| DD-DS-10 | `638945300112` |  | 수동 | [documentation_system_design.md](SDD/documentation_system_design.md) | 3.7 «추론» 과 «조회» 를 가르고 추론은 모드로 뺀다 … | 2 |
| DD-DS-11 | `549198146629` |  | 수동 | [documentation_system_design.md](SDD/documentation_system_design.md) | 3.8 기계는 «후보» 만 내고 판별을 넘긴다 — (DD-D… | 2 |
| DD-DS-12 | `790384449790` |  | 수동 | [documentation_system_design.md](SDD/documentation_system_design.md) | 3.9 배포본은 «읽는 사본» 이라 닻을 갖지 않는다 — (… | 11 |
| DD-RM-01 | `711883871262` |  | 수동 | [02_overview.md](SDD/rule_monitoring/02_overview.md) | 2. Overview : 세 층 구조 (DD-RM-01) | 8 |
| DD-RM-02 | `725022693428` |  | 수동 | [03a_hook_doc.md](SDD/rule_monitoring/03a_hook_doc.md) | 3. hook — 정해진 시점에 자동으로 돈다 (DD-RM-… | 1 |
| DD-RM-03 | `198367223677` |  | 수동 | [03b_hook_answer.md](SDD/rule_monitoring/03b_hook_answer.md) | 3.2 hook `H5` — 답변 검사기를 `Stop` 에 … | 12 |
| DD-RM-04 | `782887839036` |  | 수동 | [03c_hook_code.md](SDD/rule_monitoring/03c_hook_code.md) | 3.9 hook `H8` — 마감 시점에 «결과가 남았나» … | 21 |
| DD-RM-05 | `442485736559` |  | 수동 | [04_relation.md](SDD/rule_monitoring/04_relation.md) | 4.1 규칙이 어떻게 도나 — 그리고 왜 «두 파일 사이» … | 3 |
| DD-RM-06 | `317732756789` |  | 수동 | [04_relation.md](SDD/rule_monitoring/04_relation.md) | 4.2 신선도 추적 — 이행 (DD-RM-06) | 1 |
| DD-RM-07 | `297807378910` |  | 수동 | [05_thresholds.md](SDD/rule_monitoring/05_thresholds.md) | 5. 임계값은 여기 적지 않는다 (DD-RM-07) | 0 |
| DD-RM-08 | `640768083103` |  | 수동 | [07_tests.md](SDD/rule_monitoring/07_tests.md) | 9. 회귀 시험 — 이행 (DD-RM-08) | 16 |
| DD-RM-09 | `199281884634` |  | 수동 | [08_chain.md](SDD/rule_monitoring/08_chain.md) | 10. 사슬 대조 — 이행 (DD-RM-09) | 9 |
| DD-RM-10 | `962239496057` |  | 수동 | [09_eol.md](SDD/rule_monitoring/09_eol.md) | 11. 줄끝을 바꾸지 않는다 — 이행 (DD-RM-10) | 17 |
| DD-RM-11 | `484801294454` |  | 수동 | [10_tag_integrity.md](SDD/rule_monitoring/10_tag_integrity.md) | 13. Tag 무결성을 어떻게 재나 — 이행 (DD-RM-1… | 23 |
| DD-RM-12 | `897430516228` |  | 수동 | [10_tag_integrity.md](SDD/rule_monitoring/10_tag_integrity.md) | 13.3 판정 범위 — «닻이 사는 모든 자리» 다 — 이행… | 5 |
| DD-RM-13 | `352846170933` |  | 수동 | [10_tag_integrity.md](SDD/rule_monitoring/10_tag_integrity.md) | 13.4 닻을 거둘 수 없을 때 — 이행 (DD-RM-13) | 4 |
| DD-RM-14 | `566646774720` |  |  | [02_overview.md](SDD/rule_monitoring/02_overview.md) | 2.4 상태 검사기 — 코드별 «판정 절차» (DD-RM-1… | 7 |
| DD-RM-15 | `376157824924` |  |  | [03c_hook_code.md](SDD/rule_monitoring/03c_hook_code.md) | 3.10 hook `H9` — Stop 에서 «저장소 단위»… | 0 |
| DD-TM-01 | `504749541962` |  | 수동 | [typed_manifest_design.md](SDD/typed_manifest_design.md) | 5. Workflow — 절차는 `Guide/` 가 정본이다… | 10 |
| DD-TM-02 | `924630875732` |  | 수동 | [typed_manifest_design.md](SDD/typed_manifest_design.md) | 13. 프로필 «적용기» 아키텍처 — 두 번째 실행 경로 (… | 8 |
| DD-TM-03 | `471504244070` |  | 수동 | [typed_manifest_design.md](SDD/typed_manifest_design.md) | 4. 타입형 manifest 스키마 (DD-TM-03) | 4 |
| DD-TM-04 | `633091377038` |  | 수동 | [typed_manifest_design.md](SDD/typed_manifest_design.md) | 13.7 배포본의 닻을 낮춘다 — (DD-TM-04) | 10 |
| DD-TT-01 | `725539448784` |  | 수동 | [tag_tool_design.md](SDD/tag_tool_design.md) | 1. 자료구조 — 사전 하나와 색인 하나 (DD-TT-01) | 0 |
| DD-TT-02 | `153229120598` |  | 수동 | [tag_tool_design.md](SDD/tag_tool_design.md) | 2. 처리 파이프라인 — 읽고 · 맞추고 · 쓴다 (DD-T… | 0 |
| DD-TT-03 | `660463774686` |  | 수동 | [tag_tool_design.md](SDD/tag_tool_design.md) | 3. 대상과 제외 — 어디를 훑고 어디를 건너뛰나 (DD-T… | 0 |
| DD-TT-04 | `525482671308` |  | 수동 | [tag_tool_design.md](SDD/tag_tool_design.md) | 4. 모드 — 추론과 조회를 가른다 (DD-TT-04) | 0 |
| DD-TT-05 | `285117405848` |  | 수동 | [tag_tool_design.md](SDD/tag_tool_design.md) | 5. 실패는 등급으로 가른다 (DD-TT-05) | 0 |
| DD-TT-06 | `559592855795` |  | 수동 | [tag_tool_design.md](SDD/tag_tool_design.md) | 6. 파일 참조 — 경로를 열쇠로 «만든다» (DD-TT-0… | 1 |
| DD-TT-07 | `991805385003` |  |  | [tag_tool_design.md](SDD/tag_tool_design.md) | 7. 규격 밖 표기를 «만들지 않는다» (DD-TT-07) | 2 |
| IT-01 | `509261811469` |  | 수동 | [Integration_Test.md](Integration_Test/Integration_Test.md) | 2. 시험 항목 | 2 |
| IT-02 | `431929233478` |  | 수동 | [Integration_Test.md](Integration_Test/Integration_Test.md) | 2. 시험 항목 | 14 |
| IT-03 | `126551296575` |  | 수동 | [Integration_Test.md](Integration_Test/Integration_Test.md) | 2. 시험 항목 | 0 |
| IT-04 | `196819807327` |  | 수동 | [Integration_Test.md](Integration_Test/Integration_Test.md) | 2. 시험 항목 | 0 |
| IT-05 | `492606230102` |  | 수동 | [Integration_Test.md](Integration_Test/Integration_Test.md) | 2. 시험 항목 | 0 |
| IT-06 | `976132010678` |  | 수동 | [Integration_Test.md](Integration_Test/Integration_Test.md) | 2. 시험 항목 | 11 |
| IT-07 | `682556802510` |  | 수동 | [Integration_Test.md](Integration_Test/Integration_Test.md) | 2. 시험 항목 | 1 |
| IT-08 | `275491372290` |  | 수동 | [Integration_Test.md](Integration_Test/Integration_Test.md) | 2. 시험 항목 | 0 |
| IT-09 | `307612186347` |  | 수동 | [Integration_Test.md](Integration_Test/Integration_Test.md) | 2. 시험 항목 | 0 |
| IT-10 | `101791949105` |  | 수동 | [Integration_Test.md](Integration_Test/Integration_Test.md) | 2. 시험 항목 | 5 |
| IT-11 | `648783144678` |  | 수동 | [Integration_Test.md](Integration_Test/Integration_Test.md) | 2. 시험 항목 | 2 |
| IT-12 | `245597531679` |  | 수동 | [Integration_Test.md](Integration_Test/Integration_Test.md) | 2. 시험 항목 | 15 |
| IT-13 | `917223873912` |  | 수동 | [Integration_Test.md](Integration_Test/Integration_Test.md) | 2. 시험 항목 | 15 |
| IT-14 | `758968735371` |  | 수동 | [Integration_Test.md](Integration_Test/Integration_Test.md) | 2. 시험 항목 | 12 |
| IT-15 | `508353257109` |  | 수동 | [Integration_Test.md](Integration_Test/Integration_Test.md) | 2. 시험 항목 | 11 |
| IT-16 | `489946152627` |  | 수동 | [Integration_Test.md](Integration_Test/Integration_Test.md) | 2. 시험 항목 | 23 |
| IT-17 | `191896411397` |  | 수동 | [Integration_Test.md](Integration_Test/Integration_Test.md) | 2. 시험 항목 | 4 |
| IT-18 | `206838184275` |  | 수동 | [Integration_Test.md](Integration_Test/Integration_Test.md) | 2. 시험 항목 | 14 |
| IT-19 | `974738402295` |  | 수동 | [Integration_Test.md](Integration_Test/Integration_Test.md) | 2. 시험 항목 | 33 |
| IT-20 | `555366273361` |  | 수동 | [Integration_Test.md](Integration_Test/Integration_Test.md) | 2. 시험 항목 | 3 |
| IT-21 | `948858664638` |  | 수동 | [Integration_Test.md](Integration_Test/Integration_Test.md) | 2. 시험 항목 | 4 |
| IT-22 | `908321246406` |  | 수동 | [Integration_Test.md](Integration_Test/Integration_Test.md) | 2. 시험 항목 | 5 |
| IT-23 | `105524713696` |  | 수동 | [Integration_Test.md](Integration_Test/Integration_Test.md) | 2. 시험 항목 | 6 |
| IT-24 | `713092845128` |  | 수동 | [Integration_Test.md](Integration_Test/Integration_Test.md) | 2. 시험 항목 | 2 |
| IT-25 | `640117352903` |  | 수동 | [Integration_Test.md](Integration_Test/Integration_Test.md) | 2. 시험 항목 | 2 |
| IT-26 | `471029358614` |  |  | [Integration_Test.md](Integration_Test/Integration_Test.md) | 2. 시험 항목 | 7 |
| IT-27 | `788351408966` |  |  | [Integration_Test.md](Integration_Test/Integration_Test.md) | 2. 시험 항목 | 1 |
| OC-0001 | `530278252764` |  | 수동 | [OCD.md](OCD/OCD.md) | OC-0001 · 요구에서 산출물까지 | 2 |
| OC-0002 | `797636100554` |  | 수동 | [OCD.md](OCD/OCD.md) | OC-0002 · 지금 어디까지 왔나 | 0 |
| OC-0003 | `502446059195` |  | 수동 | [OCD.md](OCD/OCD.md) | OC-0003 · 그때 왜 그렇게 했나 | 0 |
| OC-0004 | `301032638977` |  | 수동 | [OCD.md](OCD/OCD.md) | OC-0004 · 내 요구가 어디까지 갔나 | 9 |
| OC-0005 | `916435838900` |  | 수동 | [OCD.md](OCD/OCD.md) | OC-0005 · 다중 Tag.md 파일 처리 | 25 |
| OC-0006 | `604118372509` |  | 수동 | [OCD.md](OCD/OCD.md) | OC-0006 · 참조를 새로 붙인다 — 기계가 후보를 내고… | 8 |
| OC-0007 | `149941077295` |  | 수동 | [OCD.md](OCD/OCD.md) | OC-0007 · 이름을 붙인다 — 닻을 심고 별명을 정한다 | 4 |
| OC-0008 | `318574220963` |  | 수동 | [OCD.md](OCD/OCD.md) | OC-0008 · 작업 규약을 여러 CLI 로 배포하고, 배… | 3 |
| OC-0009 | `331327709630` |  |  | [OCD.md](OCD/OCD.md) | OC-0009 · 별명이 없는 표기를 만난다 — 평문과 열쇠… | 5 |
| SDD §3.3 작업순서 | `164206202099` |  |  | [03c_hook_code.md](SDD/rule_monitoring/03c_hook_code.md) | 3.3 작업 순서 () — `H3` 가 함께 본다 | 1 |
| SR-01 | `510676956053` |  | 수동 | [SyRS.md](SyRS/SyRS.md) | 1. 기능 요구 — 무엇을 해야 하나 | 27 |
| SR-02 | `606710443839` |  | 수동 | [SyRS.md](SyRS/SyRS.md) | 1. 기능 요구 — 무엇을 해야 하나 | 19 |
| SR-03 | `252337437180` |  | 수동 | [SyRS.md](SyRS/SyRS.md) | 1. 기능 요구 — 무엇을 해야 하나 | 11 |
| SR-04 | `203713749482` |  | 수동 | [SyRS.md](SyRS/SyRS.md) | 1. 기능 요구 — 무엇을 해야 하나 | 7 |
| SR-05 | `936106556288` |  | 수동 | [SyRS.md](SyRS/SyRS.md) | 1. 기능 요구 — 무엇을 해야 하나 | 18 |
| SR-06 | `522389881670` |  | 수동 | [SyRS.md](SyRS/SyRS.md) | 1. 기능 요구 — 무엇을 해야 하나 | 4 |
| SR-07 | `435962722164` |  | 수동 | [SyRS.md](SyRS/SyRS.md) | 1. 기능 요구 — 무엇을 해야 하나 | 4 |
| SR-08 | `780487409877` |  | 수동 | [SyRS.md](SyRS/SyRS.md) | 1. 기능 요구 — 무엇을 해야 하나 | 17 |
| SR-09 | `950549017240` |  | 수동 | [SyRS.md](SyRS/SyRS.md) | 1. 기능 요구 — 무엇을 해야 하나 | 9 |
| SR-10 | `837442057675` |  | 수동 | [SyRS.md](SyRS/SyRS.md) | 2. 품질 요구 — 어떻게 해야 하나 | 16 |
| SR-11 | `314712644277` |  | 수동 | [SyRS.md](SyRS/SyRS.md) | 2. 품질 요구 — 어떻게 해야 하나 | 1 |
| SR-12 | `581489737230` |  | 수동 | [SyRS.md](SyRS/SyRS.md) | 2. 품질 요구 — 어떻게 해야 하나 | 3 |
| SR-13 | `848351712714` |  | 수동 | [SyRS.md](SyRS/SyRS.md) | 2. 품질 요구 — 어떻게 해야 하나 | 12 |
| SR-14 | `561515173240` |  | 수동 | [SyRS.md](SyRS/SyRS.md) | 2. 품질 요구 — 어떻게 해야 하나 | 23 |
| SR-15 | `932381583886` |  | 수동 | [SyRS.md](SyRS/SyRS.md) | 2. 품질 요구 — 어떻게 해야 하나 | 8 |
| SR-16 | `450574559537` |  | 수동 | [SyRS.md](SyRS/SyRS.md) | 2. 품질 요구 — 어떻게 해야 하나 | 10 |
| SR-17 | `752303719889` |  | 수동 | [SyRS.md](SyRS/SyRS.md) | 2. 품질 요구 — 어떻게 해야 하나 | 35 |
| SR-18 | `838906753666` |  | 수동 | [SyRS.md](SyRS/SyRS.md) | 2. 품질 요구 — 어떻게 해야 하나 | 31 |
| SR-20 | `974458169538` |  | 수동 | [SyRS.md](SyRS/SyRS.md) | 3. `boundary` — 하지 않는 것 | 35 |
| SR-21 | `726447997241` |  | 수동 | [SyRS.md](SyRS/SyRS.md) | 3. `boundary` — 하지 않는 것 | 6 |
| SR-22 | `173552441202` |  | 수동 | [SyRS.md](SyRS/SyRS.md) | 3. `boundary` — 하지 않는 것 | 5 |
| SR-23 | `696691495862` |  | 수동 | [SyRS.md](SyRS/SyRS.md) | 3. `boundary` — 하지 않는 것 | 3 |
| SR-24 | `817421952459` |  | 수동 | [SyRS.md](SyRS/SyRS.md) | 3. `boundary` — 하지 않는 것 | 4 |
| SR-25 | `850340688487` |  | 수동 | [SyRS.md](SyRS/SyRS.md) | 3. `boundary` — 하지 않는 것 | 8 |
| SR-26 | `363013313210` |  | 수동 | [SyRS.md](SyRS/SyRS.md) | 3. `boundary` — 하지 않는 것 | 18 |
| SR-27 | `239583953602` |  | 수동 | [SyRS.md](SyRS/SyRS.md) | 3. `boundary` — 하지 않는 것 | 40 |
| SR-28 | `760533883870` |  | 수동 | [SyRS.md](SyRS/SyRS.md) | 3. `boundary` — 하지 않는 것 | 122 |
| SR-29 | `499982228672` |  | 수동 | [SyRS.md](SyRS/SyRS.md) | 3. `boundary` — 하지 않는 것 | 13 |
| SR-30 | `880583194675` |  | 수동 | [SyRS.md](SyRS/SyRS.md) | 1.1 규칙 준수 감시 (2026-07-31 신설) | 75 |
| SR-31 | `987475076542` |  | 수동 | [SyRS.md](SyRS/SyRS.md) | 1.1 규칙 준수 감시 (2026-07-31 신설) | 87 |
| SR-32 | `561898453301` |  | 수동 | [SyRS.md](SyRS/SyRS.md) | 1.1 규칙 준수 감시 (2026-07-31 신설) | 102 |
| SR-33 | `875951831942` |  | 수동 | [SyRS.md](SyRS/SyRS.md) | 1.1 규칙 준수 감시 (2026-07-31 신설) | 85 |
| SR-34 | `548586679669` |  | 수동 | [SyRS.md](SyRS/SyRS.md) | 1.1 규칙 준수 감시 (2026-07-31 신설) | 108 |
| SR-36 | `819939602229` |  | 수동 | [SyRS.md](SyRS/SyRS.md) | 1.1 규칙 준수 감시 (2026-07-31 신설) | 53 |
| SR-37 | `955597073367` |  | 수동 | [SyRS.md](SyRS/SyRS.md) | 1.1 규칙 준수 감시 (2026-07-31 신설) | 42 |
| SR-38 | `901241810152` |  | 수동 | [SyRS.md](SyRS/SyRS.md) | 1.1 규칙 준수 감시 (2026-07-31 신설) | 37 |
| SR-39 | `152053730242` |  | 수동 | [SyRS.md](SyRS/SyRS.md) | 1.1 규칙 준수 감시 (2026-07-31 신설) | 57 |
| SR-40 | `260158705239` |  | 수동 | [SyRS.md](SyRS/SyRS.md) | 1.1 규칙 준수 감시 (2026-07-31 신설) | 52 |
| SR-41 | `659844952337` |  | 수동 | [SyRS.md](SyRS/SyRS.md) | 1.1 규칙 준수 감시 (2026-07-31 신설) | 46 |
| SR-42 | `398065835275` |  | 수동 | [SyRS.md](SyRS/SyRS.md) | 1.1 규칙 준수 감시 (2026-07-31 신설) | 35 |
| SR-50 | `685513327852` |  | 수동 | [SyRS.md](SyRS/SyRS.md) | 1.2 문서 작성규칙 (2026-08-09 신설) | 31 |
| SR-51 | `596892647678` |  | 수동 | [SyRS.md](SyRS/SyRS.md) | 3. `boundary` — 하지 않는 것 | 7 |
| SR-52 | `565875248294` |  | 수동 | [SyRS.md](SyRS/SyRS.md) | 1.2 문서 작성규칙 (2026-08-09 신설) | 35 |
| SR-53 | `500305489772` |  | 수동 | [SyRS.md](SyRS/SyRS.md) | 1.2 문서 작성규칙 (2026-08-09 신설) | 52 |
| SR-54 | `709669863690` |  | 수동 | [SyRS.md](SyRS/SyRS.md) | 1.2 문서 작성규칙 (2026-08-09 신설) | 31 |
| SR-55 | `788271081410` |  | 수동 | [SyRS.md](SyRS/SyRS.md) | 1.2 문서 작성규칙 (2026-08-09 신설) | 72 |
| SR-56 | `890533981700` |  | 수동 | [SyRS.md](SyRS/SyRS.md) | 1.2 문서 작성규칙 (2026-08-09 신설) | 18 |
| SR-57 | `863405538484` |  | 수동 | [SyRS.md](SyRS/SyRS.md) | 1.2 문서 작성규칙 (2026-08-09 신설) | 4 |
| SR-58 | `415299667129` |  | 수동 | [SyRS.md](SyRS/SyRS.md) | 1.2 문서 작성규칙 (2026-08-09 신설) | 6 |
| SR-59 | `646308525683` |  | 수동 | [SyRS.md](SyRS/SyRS.md) | 1.2 문서 작성규칙 (2026-08-09 신설) | 10 |
| SR-60 | `482523573845` |  | 수동 | [SyRS.md](SyRS/SyRS.md) | 1.2 문서 작성규칙 (2026-08-09 신설) | 40 |
| SR-61 | `805214130710` |  | 수동 | [SyRS.md](SyRS/SyRS.md) | 1.2 문서 작성규칙 (2026-08-09 신설) | 24 |
| SR-62 | `382116142892` |  | 수동 | [SyRS.md](SyRS/SyRS.md) | 1.2 문서 작성규칙 (2026-08-09 신설) | 20 |
| SR-63 | `268744601819` |  | 수동 | [SyRS.md](SyRS/SyRS.md) | 3. `boundary` — 하지 않는 것 | 16 |
| SR-64 | `640388215771` |  | 수동 | [SyRS.md](SyRS/SyRS.md) | 1.2 문서 작성규칙 (2026-08-09 신설) | 16 |
| SR-65 | `285730419664` |  | 수동 | [SyRS.md](SyRS/SyRS.md) | 1.2 문서 작성규칙 (2026-08-09 신설) | 17 |
| SyRS §1.1 규칙감시 | `867804687927` |  |  | [SyRS.md](SyRS/SyRS.md) | 1.1 규칙 준수 감시 (2026-07-31 신설) | 2 |
| SyRS §3 경계 | `704091834133` |  |  | [SyRS.md](SyRS/SyRS.md) | 3. `boundary` — 하지 않는 것 | 1 |
| SyRS §4 미작성 | `467753448781` |  |  | [SyRS.md](SyRS/SyRS.md) | 4. 미작성 — 다음에 채울 것 | 1 |
| WP-12 | `778184272634` |  | 수동 | [CLAUDE.template.md](../profiles/workspace/CLAUDE.template.md) | 문서 작성 | 31 |
| WP-13 | `152247525682` |  | 수동 | [CLAUDE.template.md](../profiles/workspace/CLAUDE.template.md) | 작업 효율 | 1 |
| WP-14 | `523866899804` |  | 수동 | [CLAUDE.template.md](../profiles/workspace/CLAUDE.template.md) | 작업 효율 | 10 |
| WP-15 | `137299127944` |  | 수동 | [CLAUDE.template.md](../profiles/workspace/CLAUDE.template.md) | 작업 효율 | 0 |
| WP-16 | `120904261970` |  | 수동 | [CLAUDE.template.md](../profiles/workspace/CLAUDE.template.md) | 작업 효율 | 7 |
| WP-17 | `615032407641` |  | 수동 | [CLAUDE.template.md](../profiles/workspace/CLAUDE.template.md) | 문서 작성 | 167 |
| WP-18 | `490051484420` |  | 수동 | [CLAUDE.template.md](../profiles/workspace/CLAUDE.template.md) | 문서 작성 | 28 |
| WP-19 | `687213954525` |  | 수동 | [CLAUDE.template.md](../profiles/workspace/CLAUDE.template.md) | 문서 작성 | 12 |
| WP-20 | `971675815917` |  | 수동 | [CLAUDE.template.md](../profiles/workspace/CLAUDE.template.md) | 문서 작성 | 9 |
| WP-21 | `476959438020` |  | 수동 | [CLAUDE.template.md](../profiles/workspace/CLAUDE.template.md) | 문서 작성 | 366 |
| WP-22 | `502378883474` |  | 수동 | [CLAUDE.template.md](../profiles/workspace/CLAUDE.template.md) | 문서 작성 | 6 |
| WP-23 | `901196516176` |  | 수동 | [CLAUDE.template.md](../profiles/workspace/CLAUDE.template.md) | 답변 형식 | 1 |
| WP-24 | `138294029931` |  | 수동 | [CLAUDE.template.md](../profiles/workspace/CLAUDE.template.md) | 답변 형식 | 5 |
| WP-25 | `216374281733` |  | 수동 | [CLAUDE.template.md](../profiles/workspace/CLAUDE.template.md) | 답변 형식 | 6 |
| WP-26 | `217174809785` |  | 수동 | [CLAUDE.template.md](../profiles/workspace/CLAUDE.template.md) | 답변 형식 | 25 |
| WP-27 | `755489042361` |  | 수동 | [CLAUDE.template.md](../profiles/workspace/CLAUDE.template.md) | 작업 순서 | 48 |
| WP-28 | `774547223735` |  | 수동 | [CLAUDE.template.md](../profiles/workspace/CLAUDE.template.md) | 답변 형식 | 40 |
| WP-29 | `890902799592` |  | 수동 | [CLAUDE.template.md](../profiles/workspace/CLAUDE.template.md) | 답변 형식 | 69 |
| WP-3.1 | `430401378836` |  | 수동 | [CLAUDE.template.md](../profiles/workspace/CLAUDE.template.md) | 코드 작업 | 14 |
| WP-3.10 | `775322864441` |  | 수동 | [CLAUDE.template.md](../profiles/workspace/CLAUDE.template.md) | 코드 작업 | 0 |
| WP-3.11 | `251911173712` |  | 수동 | [CLAUDE.template.md](../profiles/workspace/CLAUDE.template.md) | 코드 작업 | 16 |
| WP-3.2 | `497227328934` |  | 수동 | [CLAUDE.template.md](../profiles/workspace/CLAUDE.template.md) | 코드 작업 | 0 |
| WP-3.3 | `842229349227` |  | 수동 | [CLAUDE.template.md](../profiles/workspace/CLAUDE.template.md) | 코드 작업 | 2 |
| WP-3.4 | `925927900801` |  | 수동 | [CLAUDE.template.md](../profiles/workspace/CLAUDE.template.md) | 코드 작업 | 2 |
| WP-3.5 | `287516671264` |  | 수동 | [CLAUDE.template.md](../profiles/workspace/CLAUDE.template.md) | 코드 작업 | 0 |
| WP-3.6 | `465709526470` |  | 수동 | [CLAUDE.template.md](../profiles/workspace/CLAUDE.template.md) | 코드 작업 | 11 |
| WP-3.7 | `599264244146` |  | 수동 | [CLAUDE.template.md](../profiles/workspace/CLAUDE.template.md) | 코드 작업 | 8 |
| WP-3.8 | `748051812498` |  | 수동 | [CLAUDE.template.md](../profiles/workspace/CLAUDE.template.md) | 코드 작업 | 3 |
| WP-3.9 | `571252923330` |  | 수동 | [CLAUDE.template.md](../profiles/workspace/CLAUDE.template.md) | 코드 작업 | 0 |
| WP-30 | `893727172931` |  | 수동 | [CLAUDE.template.md](../profiles/workspace/CLAUDE.template.md) | 답변 형식 | 37 |
| WP-31 | `820985017936` |  | 수동 | [CLAUDE.template.md](../profiles/workspace/CLAUDE.template.md) | 문서 작성 | 38 |
| doc_rules계획 | `836007015662` |  | 수동 | [feature_plan.md](Implementation/documentation_system/doc_rules/feature_plan.md) | 문서 체계 — 구현 계획 | 1 |
| 계획서 §4 W10 | `963362722544` |  |  | [feature_plan.md](Implementation/rule_monitoring/doc_checker/feature_plan.md) | 4. 검사 `W10` — 파일명은 영문으로 () | 1 |
| 계획서 §6 D4 | `501442279491` |  |  | [feature_plan.md](Implementation/rule_monitoring/doc_checker/feature_plan.md) | 6. 검사 `D4` — `check_all` 단계가 skil… | 1 |
| 계획서 §6.3 hook등재 | `218229159571` |  |  | [feature_plan.md](Implementation/rule_monitoring/hooks/feature_plan.md) | 6.3 트랙 B 10단계 — hook `H5` 등재 (202… | 1 |
| 계획서 §6.4 신선도이식 | `889017740716` |  |  | [feature_plan.md](Implementation/rule_monitoring/relation_checkers/feature_plan.md) | 6.4 신선도 추적 이식 (2026-08-03 · 착수 전) | 1 |
| 계획서 §6.5 source규격 | `551502908484` |  |  | [feature_plan.md](Implementation/rule_monitoring/relation_checkers/feature_plan.md) | 6.5 `source:` 규격 확정과 `MISSING` 12… | 1 |
| 계획서 §6.7 사각지대 | `727614549535` |  |  | [feature_plan.md](Implementation/rule_monitoring/relation_checkers/feature_plan.md) | 6.7 변경 계약 사각지대 — 분할이 「신설」의 표지를 바꿨… | 2 |
| 계획서 §7 skills축 | `697543928016` |  |  | [feature_plan.md](Implementation/rule_monitoring/doc_checker/feature_plan.md) | 7. `skills/` 축을 관측 가능하게 만든다 | 1 |
| 계획서 §8 D5 | `587517201938` |  |  | [feature_plan.md](Implementation/rule_monitoring/doc_checker/feature_plan.md) | 8. 검사 `D5` — 완료 등재가 «경위»를 가리키지 않는다 | 1 |
| 대기열금지 | `680459066554` |  |  | [03_documents.md](documentation_system/03_documents.md) | 3.0.1 사슬 문서는 «대기열» 을 가리키지 않는다 (이 … | 0 |
| 마커 | `270221909425` |  |  | [04b_reference.md](documentation_system/04b_reference.md) | 마커 — 숨을 수 없는 자리 (이 문서 v8.120) | 0 |
| 자리별형태 | `507442918356` |  |  | [04b_reference.md](documentation_system/04b_reference.md) | 자리가 형태를 정한다 | 0 |
| 체계 §0 | `591111603429` | 체계 | 자동 | [00_notation.md](documentation_system/00_notation.md) | 0. 표기 규칙 | 9 |
| 체계 §0.1 | `157026667174` | 체계 | 자동 | [00_notation.md](documentation_system/00_notation.md) | 0.1 단계 번호에 원문자(`①`)를 쓰지 않는다 | 113 |
| 체계 §0.2 | `786734686802` | 체계 | 자동 | [00_notation.md](documentation_system/00_notation.md) | 0.2 기호를 쓰면 그 문서 안에서 정의한다 | 455 |
| 체계 §0.2.1 | `136815639996` | 체계 | 자동 | [00_notation.md](documentation_system/00_notation.md) | 0.2.1 색 원 계열은 «상태» 전용이다 (v7.32) | 36 |
| 체계 §1 | `215021908251` | 체계 | 자동 | [01_scope.md](documentation_system/01_scope.md) | 1. 왜 생애주기 축인가 | 11 |
| 체계 §1.1 | `675127520621` | 체계 | 자동 | [01_scope.md](documentation_system/01_scope.md) | 1.1 🟢 적용 범위 | 109 |
| 체계 §1.2 | `730113140384` | 체계 | 자동 | [01_scope.md](documentation_system/01_scope.md) | 1.2 module 의 문서를 어디에 두나 | 40 |
| 체계 §1.3 | `639647583761` | 체계 | 자동 | [01_scope.md](documentation_system/01_scope.md) | 1.3 `module형` 프로파일 — 무엇을 채택하고 무엇을… | 16 |
| 체계 §1.4 | `531007037728` | 체계 | 자동 | [01_scope.md](documentation_system/01_scope.md) | 1.4 작업공간 단위 문서 — 프로젝트 `documents/… | 85 |
| 체계 §10 | `219492372410` | 체계 | 자동 | [10_adoption.md](documentation_system/10_adoption.md) | 10. 도입과 마이그레이션 | 4 |
| 체계 §10.1 | `118440139866` | 체계 | 자동 | [10_adoption.md](documentation_system/10_adoption.md) | 10.1 순서 — 선행 조건을 먼저 치운다 | 4 |
| 체계 §10.2 | `978976547801` | 체계 | 자동 | [10_adoption.md](documentation_system/10_adoption.md) | 10.2 절차 (프로젝트별 일괄) | 17 |
| 체계 §10.3 | `162479871438` | 체계 | 자동 | [10_adoption.md](documentation_system/10_adoption.md) | 10.3 재분류 — 단순 이동이 아니다 | 6 |
| 체계 §10.4 | `963246034778` | 체계 | 자동 | [10_adoption.md](documentation_system/10_adoption.md) | 10.4 검증 | 3 |
| 체계 §10.5 | `935367514687` | 체계 | 자동 | [10_adoption.md](documentation_system/10_adoption.md) | 10.5 프로젝트별 계획서를 따로 쓴다 | 1 |
| 체계 §11 | `837793185004` | 체계 | 자동 | [10_adoption.md](documentation_system/10_adoption.md) | 11. 자동 로드 파일용 발췌 | 16 |
| 체계 §2 | `195714997360` | 체계 | 자동 | [02_map.md](documentation_system/02_map.md) | 2. 문서 지도 | 32 |
| 체계 §3 | `854400251458` | 체계 | 자동 | [03_documents.md](documentation_system/03_documents.md) | 3. 각 문서 상세 — 어디에 두고 무엇을 담나 | 89 |
| 체계 §3.0 | `562054827430` | 체계 | 자동 | [03_documents.md](documentation_system/03_documents.md) | 3.0 다섯 문서가 답하는 질문 — 한눈에 (v7.27 · … | 20 |
| 체계 §3.1 | `940905576882` | 체계 | 자동 | [03a_chain.md](documentation_system/03a_chain.md) | 3.1 MRS — Market Requirement Spec… | 5 |
| 체계 §3.10 | `128997024082` | 체계 | 자동 | [03b_non_chain.md](documentation_system/03b_non_chain.md) | 3.10 Decisions (ADR) | 27 |
| 체계 §3.11 | `170247067565` | 체계 | 자동 | [03b_non_chain.md](documentation_system/03b_non_chain.md) | 3.11 Analysis | 3 |
| 체계 §3.12 | `782348426187` | 체계 | 자동 | [03b_non_chain.md](documentation_system/03b_non_chain.md) | 3.12 상시 문서 | 7 |
| 체계 §3.12.1 | `989667223799` | 체계 | 자동 | [03b_non_chain.md](documentation_system/03b_non_chain.md) | 3.12.1 `glossary.md` — **수확은 자동, … | 5 |
| 체계 §3.12.2 | `242670707620` | 체계 | 자동 | [03b_non_chain.md](documentation_system/03b_non_chain.md) | 3.12.2 저장소 루트 `README.md` — **담지 … | 20 |
| 체계 §3.13 | `212867740441` | 체계 | 자동 | [03b_non_chain.md](documentation_system/03b_non_chain.md) | 3.13 `Project_Task.md` — 프로젝트 전체 | 10 |
| 체계 §3.13.1 | `498091526149` | 체계 | 자동 | [03b_non_chain.md](documentation_system/03b_non_chain.md) | 3.13.1 양식 — 절마다 형태가 정해져 있다 (v7.23) | 51 |
| 체계 §3.13.2 | `263143846134` | 체계 | 자동 | [03b_non_chain.md](documentation_system/03b_non_chain.md) | 3.13.2 완료 구역은 «언제나» 폴더로 뺀다 (v8.28… | 44 |
| 체계 §3.13.3 | `781179298565` | 체계 | 자동 | [03b_non_chain.md](documentation_system/03b_non_chain.md) | 3.13.3 `feature_task` 를 Phase 별로 … | 18 |
| 체계 §3.14 | `358220900784` | 체계 | 자동 | [03b_non_chain.md](documentation_system/03b_non_chain.md) | 3.14 `task` 문서의 3층 구조 | 47 |
| 체계 §3.14.1 | `402119987912` | 체계 | 자동 | [03b_non_chain.md](documentation_system/03b_non_chain.md) | 3.14.1 세 층을 오갈 때 | 11 |
| 체계 §3.14.2 | `183608548257` | 체계 | 자동 | [03b_non_chain.md](documentation_system/03b_non_chain.md) | 3.14.2 흡수된 module 이 있을 때 — `modul… | 33 |
| 체계 §3.15 | `684398677296` | 체계 | 자동 | [03b_non_chain.md](documentation_system/03b_non_chain.md) | 3.15 폴더가 된 문서 — 한 문서가 여러 파일이 될 때 … | 89 |
| 체계 §3.2 | `567375572245` | 체계 | 자동 | [03a_chain.md](documentation_system/03a_chain.md) | 3.2 OCD — Operation Concept Descr… | 7 |
| 체계 §3.3 | `792946692768` | 체계 | 자동 | [03a_chain.md](documentation_system/03a_chain.md) | 3.3 SyRS — System Requirement Spe… | 21 |
| 체계 §3.3.1 | `153137256415` | 체계 | 자동 | [03a_chain.md](documentation_system/03a_chain.md) | 3.3.1 요구를 «넓히지» 않고 신설한다 (v8.75 · … | 15 |
| 체계 §3.4 | `426141148480` | 체계 | 자동 | [03a_chain.md](documentation_system/03a_chain.md) | 3.4 SDD — System Design Descripti… | 34 |
| 체계 §3.4.0 | `606469517216` | 체계 | 자동 | [03a_chain.md](documentation_system/03a_chain.md) | 3.4.0 helper — 요구가 없는 기능의 자리 (v7.… | 16 |
| 체계 §3.4.1 | `750361799249` | 체계 | 자동 | [03a_chain.md](documentation_system/03a_chain.md) | 3.4.1 `SDD_Top` / `SDD_sub` 분리 | 25 |
| 체계 §3.4.2 | `399211200371` | 체계 | 자동 | [03a_chain.md](documentation_system/03a_chain.md) | 3.4.2 이행표 — 기계도 읽는다 (이 문서 v8.79) | 13 |
| 체계 §3.5 | `942332757555` | 체계 | 자동 | [03a_chain.md](documentation_system/03a_chain.md) | 3.5 Implementation — 계획 (박제 해제) | 22 |
| 체계 §3.6 | `707445536403` | 체계 | 자동 | [03a_chain.md](documentation_system/03a_chain.md) | 3.6 Implementation — 진척 (`feature… | 3 |
| 체계 §3.7 | `864656717154` | 체계 | 자동 | [03a_chain.md](documentation_system/03a_chain.md) | 3.7 Integration Test — 계획과 결과 분리 | 2 |
| 체계 §3.7.1 | `735190863423` | 체계 | 자동 | [03a_chain.md](documentation_system/03a_chain.md) | 3.7.1 어디에 두나 — `Works/` 와 `Integr… | 20 |
| 체계 §3.8 | `255637057060` | 체계 | 자동 | [03b_non_chain.md](documentation_system/03b_non_chain.md) | 3.8 Works — 비기능 작업 | 38 |
| 체계 §3.8.1 | `437816781805` | 체계 | 자동 | [03b_non_chain.md](documentation_system/03b_non_chain.md) | 3.8.1 두 계획서의 차이 (네 번째 항목 추가) | 16 |
| 체계 §3.8.2 | `386806687344` | 체계 | 자동 | [03b_non_chain.md](documentation_system/03b_non_chain.md) | 3.8.2 `work_task.md` 와 `walkthrou… | 14 |
| 체계 §3.8.3 | `478213905566` | 체계 | 자동 | [03b_non_chain.md](documentation_system/03b_non_chain.md) | 3.8.3 작업 문서 3종 — 판정하지 않는다 (v7.23) | 78 |
| 체계 §3.8.4 | `790833472978` | 체계 | 자동 | [03b_non_chain.md](documentation_system/03b_non_chain.md) | 3.8.4 `Works/work_plan.md` 예시 | 1 |
| 체계 §3.8.7 | `336404081098` | 체계 | 자동 | [03b_non_chain.md](documentation_system/03b_non_chain.md) | 3.8.7 작업의 «마감 시점» (이 문서 v8.41) | 20 |
| 체계 §3.8.8 | `135776853986` | 체계 | 자동 | [03b_non_chain.md](documentation_system/03b_non_chain.md) | 3.8.8 산출물이 **둘 이상의 자리**에 걸칠 때 (이 … | 108 |
| 체계 §3.9 | `467818249513` | 체계 | 자동 | [03b_non_chain.md](documentation_system/03b_non_chain.md) | 3.9 Reference / Guide | 7 |
| 체계 §4 | `492945728626` | 체계 | 자동 | [04_format.md](documentation_system/04_format.md) | 4. 공통 형식 | 30 |
| 체계 §4.1 | `682374265893` | 체계 | 자동 | [04_format.md](documentation_system/04_format.md) | 4.1 문서 구조 | 67 |
| 체계 §4.1.1 | `561244327749` | 체계 | 자동 | [04_format.md](documentation_system/04_format.md) | 4.1.1 머리글 표 — 무엇을 담나 (v8.24) | 55 |
| 체계 §4.10 | `591963742349` | 체계 | 자동 | [04_format.md](documentation_system/04_format.md) | 4.10 문서 이동 — 갈래가 둘이다 | 25 |
| 체계 §4.2 | `703342184161` | 체계 | 자동 | [04_format.md](documentation_system/04_format.md) | 4.2 frontmatter 규격 | 34 |
| 체계 §4.2.0 | `227778700382` | 체계 | 자동 | [04_format.md](documentation_system/04_format.md) | 4.2.0 `type` 값의 전체 목록 — **문서 종류 하… | 39 |
| 체계 §4.2.1 | `497268568364` | 체계 | 자동 | [04_format.md](documentation_system/04_format.md) | 4.2.1 `status` 값의 전체 목록 (v7.9 · *… | 35 |
| 체계 §4.2.2 | `724679467044` | 체계 | 자동 | [04_format.md](documentation_system/04_format.md) | 4.2.2 수명주기는 `type` 에서 **유도**한다 (v… | 31 |
| 체계 §4.2.3 | `565838243793` | 체계 | 자동 | [04_format.md](documentation_system/04_format.md) | 4.2.3 `type` × `status` — 허용 조합 (… | 3 |
| 체계 §4.2.4 | `105895485722` | 체계 | 자동 | [04_format.md](documentation_system/04_format.md) | 4.2.4 `type` × **최상위 구역** — 무엇이 필… | 16 |
| 체계 §4.2.5 | `619387331328` | 체계 | 자동 | [04_format.md](documentation_system/04_format.md) | 4.2.5 `implements` 는 «바로 위» 를 가리킨… | 47 |
| 체계 §4.3 | `578290112078` | 체계 | 자동 | [04b_reference.md](documentation_system/04b_reference.md) | 4.3 SSOT — 한 사실은 한 곳 | 92 |
| 체계 §4.3.1 | `813540782699` | 체계 | 자동 | [04b_reference.md](documentation_system/04b_reference.md) | 4.3.1 절과 파일에 «Tag» 를 붙인다 (이 문서 v8… | 121 |
| 체계 §4.4 | `877926471159` | 체계 | 자동 | [04_format.md](documentation_system/04_format.md) | 4.4 신선도(staleness) 추적 | 29 |
| 체계 §4.5 | `486376480671` | 체계 | 자동 | [04_format.md](documentation_system/04_format.md) | 4.5 수치는 손으로 적지 않는다 | 17 |
| 체계 §4.5.3 | `378925760456` | 체계 | 자동 | [04_format.md](documentation_system/04_format.md) | 4.5.3 갱신 트리거 — 정본도 낡는다 | 1 |
| 체계 §4.5.4 | `179541641369` | 체계 | 자동 | [04_format.md](documentation_system/04_format.md) | 4.5.4 전 프로젝트 확대 — 규약은 공통, 생성기는 개별 | 9 |
| 체계 §4.5.5 | `569348331303` | 체계 | 자동 | [04_format.md](documentation_system/04_format.md) | 4.5.5 생성기를 만들 때 — 지켜야 할 것 | 47 |
| 체계 §4.6 | `111260224460` | 체계 | 자동 | [04a_checks.md](documentation_system/04a_checks.md) | 4.6 서식 검사 | 129 |
| 체계 §4.6.1 | `337233200915` | 체계 | 자동 | [04a_checks.md](documentation_system/04a_checks.md) | 4.6.1 골격 문서(skeleton) — 사슬을 잇되 속이… | 41 |
| 체계 §4.7 | `329403770371` | 체계 | 자동 | [04_format.md](documentation_system/04_format.md) | 4.7 네이밍 | 6 |
| 체계 §4.7.1 | `674405830696` | 체계 | 자동 | [04_format.md](documentation_system/04_format.md) | 4.7.1 파일명은 영문으로 쓴다 (v8.1) | 25 |
| 체계 §4.7.2 | `443776816272` | 체계 | 자동 | [04_format.md](documentation_system/04_format.md) | 4.7.2 번호 접두는 두 경우만 (v8.1) | 6 |
| 체계 §4.8 | `441713911741` | 체계 | 자동 | [04_format.md](documentation_system/04_format.md) | 4.8 가독성 | 1 |
| 체계 §4.9 | `333758366061` | 체계 | 자동 | [04_format.md](documentation_system/04_format.md) | 4.9 추적성 링크 — 생애주기 사슬을 링크로 잇는다 | 101 |
| 체계 §5 | `694602488538` | 체계 | 자동 | [05_lifecycle.md](documentation_system/05_lifecycle.md) | 5. 수명주기 — 3분류로 단순화 | 54 |
| 체계 §5.1 | `550035032975` | 체계 | 자동 | [05_lifecycle.md](documentation_system/05_lifecycle.md) | 5.1 왜 3분류인가 — 더 잘게 나누면 왜 나쁜가 | 2 |
| 체계 §5.2 | `311804512308` | 체계 | 자동 | [05_lifecycle.md](documentation_system/05_lifecycle.md) | 5.2 문서가 아니라 **구역** 단위로 본다 (전수 규격 … | 89 |
| 체계 §5.2.1 | `827212297369` | 체계 | 자동 | [05_lifecycle.md](documentation_system/05_lifecycle.md) | 5.2.1 박제 문서의 **링크 보수** — 정정이 아니다 … | 37 |
| 체계 §5.3 | `667619027834` | 체계 | 자동 | [05_lifecycle.md](documentation_system/05_lifecycle.md) | 5.3 박제 문서의 **정정** — 덮어쓰지 않고 덧붙인다 … | 73 |
| 체계 §5.4 | `612884306329` | 체계 | 자동 | [05_lifecycle.md](documentation_system/05_lifecycle.md) | 5.4 규정이 바뀌면 «그때» 전면 개편한다 (이 문서 v8… | 111 |
| 체계 §6 | `276227597986` | 체계 | 자동 | [06_traceability.md](documentation_system/06_traceability.md) | 6. 추적성 | 67 |
| 체계 §7 | `498434978342` | 체계 | 자동 | [06_traceability.md](documentation_system/06_traceability.md) | 7. 이미 있던 규칙과 어떻게 공존하나 | 1 |
| 체계 §7.1 | `510853750960` | 체계 | 자동 | [06_traceability.md](documentation_system/06_traceability.md) | 7.1 축이 다르면 병존, 축이 같으면 하나만 남긴다 | 3 |
| 체계 §7.2 | `738893163210` | 체계 | 자동 | [06_traceability.md](documentation_system/06_traceability.md) | 7.2 기존 가이드 문서를 어떻게 정리하나 | 15 |
| 체계 링크규칙 | `686728186292` | 체계 | 수동 | [04b_reference.md](documentation_system/04b_reference.md) | 링크는 Tag 의 «경로» 로만 건다 (이 문서 v8.111) | 25 |
