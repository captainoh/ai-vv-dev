---
type: works_index
updated: 2026-12-19
status: reviewed
entrypoint: file
tag: t489237488650
---

# `Works/` issue 색인 — 이름순

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **진입점** | [문서 지도](../README.md)<!--r230848911510--> · 차수 순은 [완료 이력](../Project_Task/) |
| **성격** | **생성물이다** — 손으로 고치지 말고 아래 명령으로 다시 만든다 |
| **규격** | [Works색인](../documentation_system/042_non_chain.md)<!--r837563644203--> |

> **이 색인은 «이름순» 이다.** *"무엇에 관한 issue 가 있었나"* 에 답한다.
> *"언제 했나"* 는 완료 이력이 **차수 순**으로 답한다 — 축이 다르며 사본이 아니다.
>
> ```bash
> python <ai_agent_skills>/scripts/gen_works_index.py --root <루트>   # --check 로 대조
> ```
>
> **제목은 각 issue 의 `walkthrough.md` 첫 제목 줄이다** — 「보고」 껍질을 벗겨 싣는다.
> 제목이 어색하면 이 파일이 아니라 **그 walkthrough 의 제목 줄**을 고친다.

| issue                              | 무엇을 했나                                                                                                    | 마감         |
| ---------------------------------- | --------------------------------------------------------------------------------------------------------- | ---------- |
| `adr_closed_queue_row`             | [판정이 난 예정 항목을 §2 에서 지웠다](adr_closed_queue_row/walkthrough.md)<!--r804981219022-->                         | 2026-08-25 |
| `adr_section_marker`               | [`ADR` 표지 + `검사 R2` 를 skills 축으로](adr_section_marker/walkthrough.md)<!--r775299488357-->                  | 2026-08-18 |
| `alias_length_cap`                 | [별명 길이 상한](alias_length_cap/walkthrough.md)<!--r408270040566-->                                           | 2026-08-28 |
| `alias_section_number_loss`        | [별명에서 사라진 번호 복원 (303차)](alias_section_number_loss/walkthrough.md)<!--r907330261368-->                     | 2026-08-26 |
| `alias_target_mismatch`            | [별명과 목적지가 어긋난 링크](alias_target_mismatch/walkthrough.md)<!--r204320549825-->                               | 2026-08-26 |
| `alias_uniqueness_retraction`      | [「별명은 유일하다」를 철회한다](alias_uniqueness_retraction/walkthrough.md)<!--r319937351744-->                        | 2026-08-21 |
| `anchor_check`                     | [앵커 금지를 검사가 잰다](anchor_check/walkthrough.md)<!--r405146184889-->                                          | 2026-08-19 |
| `anchor_lookup_timing`             | [닻 번호를 «언제» 조회하나](anchor_lookup_timing/walkthrough.md)<!--r363056982653-->                                | 2026-08-26 |
| `answer_log_and_req_tests`         | [답변 로그와 요구 시험](answer_log_and_req_tests/walkthrough.md)<!--r636409573526-->                               | 2026-08-15 |
| `append_region_exemption`          | [누적형 면제를 «구역 단위» 로 좁힐까](append_region_exemption/walkthrough.md)<!--r197468450822-->                       | 2026-08-26 |
| `baseline_file_scope`              | [기준선에 «파일 단위» 가 없다](baseline_file_scope/walkthrough.md)<!--r444697190269-->                               | 2026-08-26 |
| `bulk_attach_damage`               | [일괄 부착 손상 복원 (298차)](bulk_attach_damage/walkthrough.md)<!--r387913667750-->                               | 2026-08-26 |
| `candidate_volume_ruler`           | [`C2` 후보의 자와 목록](candidate_volume_ruler/walkthrough.md)<!--r223464525668-->                               | 2026-08-28 |
| `chain_consistency_check`          | [사슬 대조](chain_consistency_check/walkthrough.md)<!--r374128058558-->                                       | 2026-08-17 |
| `chain_docs_no_queue_pointers`     | [사슬 문서가 대기열을 가리키지 않게 했다](chain_docs_no_queue_pointers/walkthrough.md)<!--r310884667675-->                 | 2026-08-22 |
| `chain_document_grammar`           | [사슬 문서 기술법](chain_document_grammar/walkthrough.md)<!--r747206122070-->                                    | 2026-08-25 |
| `chain_gap_check`                  | [요구가 사슬에서 «멎는» 자리를 잰다](chain_gap_check/walkthrough.md)<!--r497064714410-->                                | 2026-08-26 |
| `chain_header_checks`              | [사슬 문서의 머리글·존재 검사](chain_header_checks/walkthrough.md)<!--r235324246224-->                                | 2026-08-25 |
| `chain_one_step_up`                | [사슬을 «한 칸씩» 잇는다](chain_one_step_up/walkthrough.md)<!--r400362294122-->                                    | 2026-08-17 |
| `chain_ownership_rule`             | [사슬 규칙을 «방향» 에서 «소유» 로](chain_ownership_rule/walkthrough.md)<!--r122590050458-->                          | 2026-08-23 |
| `chain_skill_for_implementation`   | [사슬의 넷째 층에 skill 을 세웠다](chain_skill_for_implementation/walkthrough.md)<!--r794085478180-->                | 2026-08-25 |
| `chain_skills_alignment`           | [사슬 skill 셋 정합과 순서 장치](chain_skills_alignment/walkthrough.md)<!--r772884892354-->                         | 2026-08-23 |
| `chain_surface_check`              | [사슬 문서의 «문장 표면» 을 외부 검토자로 본다](chain_surface_check/walkthrough.md)<!--r696565473600-->                     | 2026-08-25 |
| `chain_timepoint_writing`          | [사슬 문서의 시점 서술](chain_timepoint_writing/walkthrough.md)<!--r449968637329-->                                | 2026-08-25 |
| `changelog_generator_generalize`   | [변경이력 색인 생성기 일반화](changelog_generator_generalize/walkthrough.md)<!--r697885119610-->                      | 2026-08-08 |
| `changelog_placement`              | [변경이력을 문서 «끝» 으로 옮긴다](changelog_placement/walkthrough.md)<!--r286384347641-->                             | 2026-08-02 |
| `check_code_layer_map`             | [검사 코드의 계열 지도](check_code_layer_map/walkthrough.md)<!--r289662971448-->                                   | 2026-08-26 |
| `check_code_registry_source`       | [`검사 D3` 의 정본을 소스로](check_code_registry_source/walkthrough.md)<!--r796292089324-->                        | 2026-08-27 |
| `check_desc_from_code`             | [검사 설명을 코드에서 다시 쓴다](check_desc_from_code/walkthrough.md)<!--r921902869894-->                              | 2026-08-21 |
| `circled_numeral_cleanup`          | [원문자 표기 정정](circled_numeral_cleanup/walkthrough.md)<!--r631229681187-->                                   | 2026-08-14 |
| `closed_queue_row_widened`         | [`검사 D23` 을 이행 완료 축까지 넓혔다](closed_queue_row_widened/walkthrough.md)<!--r249458649260-->                   | 2026-08-25 |
| `closing_enforcement`              | [마감 이행 감시](closing_enforcement/walkthrough.md)<!--r562391860545-->                                        | 2026-08-14 |
| `completed_entry_checks`           | [항목 파일의 검사](completed_entry_checks/walkthrough.md)<!--r784065687805-->                                    | 2026-08-28 |
| `completed_per_entry`              | [완료 항목을 «파일 하나»로](completed_per_entry/walkthrough.md)<!--r168336112724-->                                 | 2026-08-16 |
| `completed_section_rollover`       | [구간 마감을 기계가 알린다](completed_section_rollover/walkthrough.md)<!--r934405676416-->                           | 2026-08-16 |
| `completed_split_checks`           | [완료 구역 «분리 방식» 검사](completed_split_checks/walkthrough.md)<!--r418238854699-->                             | 2026-08-16 |
| `concurrent_session_policy`        | [한 저장공간에 두 세션을 열지 않는다](concurrent_session_policy/walkthrough.md)<!--r202392253499-->                      | 2026-08-27 |
| `crlf_write_fix`                   | [치환 도구의 `write_text()` 걷어내기](crlf_write_fix/walkthrough.md)<!--r439103977117-->                           | 2026-08-09 |
| `cross_cutting_work_spec`          | [「걸치는 작업」 규격](cross_cutting_work_spec/walkthrough.md)<!--r401879944824-->                                 | 2026-08-14 |
| `declaration_kind_split`           | [「받나」로 갈랐다](declaration_kind_split/walkthrough.md)<!--r950149107789-->                                    | 2026-08-28 |
| `declaration_still_true`           | [낡은 선언 넷을 실물에 맞춘다](declaration_still_true/walkthrough.md)<!--r569333214792-->                             | 2026-08-24 |
| `deploy_anchor_demotion`           | [배포본이 닻을 복제하는 것을 끊는다](deploy_anchor_demotion/walkthrough.md)<!--r510057130570-->                          | 2026-08-21 |
| `deploy_chain`                     | [배포 층 사슬 잇기](deploy_chain/walkthrough.md)<!--r526027968301-->                                             | 2026-08-17 |
| `design_entry_perishables`         | [감시 층 진입점에서 낡을 것을 걷어낸다](design_entry_perishables/walkthrough.md)<!--r679562722097-->                      | 2026-08-27 |
| `design_item_ids`                  | [설계 항목에 ID 를 준다](design_item_ids/walkthrough.md)<!--r510868410407-->                                      | 2026-08-17 |
| `design_item_visibility`           | [병기된 설계 항목이 사전에 안 보인다](design_item_visibility/walkthrough.md)<!--r966431350912-->                         | 2026-08-19 |
| `design_range_staleness`           | [설계 항목 «범위» 표기가 낡는 것을 잰다](design_range_staleness/walkthrough.md)<!--r333222761867-->                      | 2026-08-23 |
| `doc_code_consistency_sweep`       | [코드↔문서 정합성 보수](doc_code_consistency_sweep/walkthrough.md)<!--r357143241819-->                             | 2026-08-15 |
| `doc_consistency_audit`            | [문서 정합성 감사 — 2026-07-30 세션 전체 대조](doc_consistency_audit/walkthrough.md)<!--r813158083777-->               | 2026-08-02 |
| `doc_eol_check`                    | [문서의 줄끝을 검사가 보게 한다](doc_eol_check/walkthrough.md)<!--r808572276769-->                                     | 2026-08-28 |
| `doc_ref_hidden_key`               | [`documents/` 의 참조에도 열쇠를 붙인다](doc_ref_hidden_key/walkthrough.md)<!--r681099321047-->                      | 2026-08-19 |
| `doc_symbol_liveness`              | [문서가 가리키는 코드 심볼](doc_symbol_liveness/walkthrough.md)<!--r243475014676-->                                  | 2026-08-28 |
| `doc_system_design_layer`          | [문서 체계를 설계·구현 층에 올린다](doc_system_design_layer/walkthrough.md)<!--r118128910821-->                         | 2026-08-09 |
| `doc_system_migration`             | [`ai_agent_skills/documents` 문서 체계 마이그레이션 — 계획서](doc_system_migration/walkthrough.md)<!--r495649912224--> | 2026-08-02 |
| `doc_system_rationale_extract`     | [체계 §4·§4 근거 추출](doc_system_rationale_extract/walkthrough.md)<!--r120315222175-->                         | 2026-08-05 |
| `doc_system_refactor`              | [문서 체계 v7.12](doc_system_refactor/walkthrough.md)<!--r988797882420-->                                     | 2026-07-30 |
| `doc_system_relocate`              | [체계 폴더 완결](doc_system_relocate/walkthrough.md)<!--r245522556625-->                                        | 2026-08-05 |
| `doc_system_requirement`           | [문서 작성규칙을 요구 사슬에 올린다](doc_system_requirement/walkthrough.md)<!--r582142031823-->                          | 2026-08-09 |
| `doc_system_split`                 | [체계 문서 3분할](doc_system_split/walkthrough.md)<!--r873044251447-->                                          | 2026-08-05 |
| `document_set_fixation`            | [작업 문서 3종 고정 (체계 v7.23·v7.24)](document_set_fixation/walkthrough.md)<!--r122453160231-->                  | 2026-08-02 |
| `e3_outside_root_note`             | [`검사 E3` 의 「root 밖」 단서](e3_outside_root_note/walkthrough.md)<!--r692524747765-->                          | 2026-08-25 |
| `eol_requirement`                  | [줄끝을 요구로 올린다](eol_requirement/walkthrough.md)<!--r656291868269-->                                         | 2026-08-17 |
| `escape_damage_repair`             | [이스케이프 손상 복구](escape_damage_repair/walkthrough.md)<!--r281799777411-->                                    | 2026-08-28 |
| `family_table_copies`              | [사본을 없애는 것이 언제나 옳지는 않다](family_table_copies/walkthrough.md)<!--r400439845726-->                           | 2026-08-30 |
| `feature_plan_drift`               | [Phase → Feature 계획서 방향](feature_plan_drift/walkthrough.md)<!--r248890724964-->                           | 2026-08-15 |
| `fence_mask_unification`           | [펜스 판정을 함수 하나로 모았다](fence_mask_unification/walkthrough.md)<!--r673028082474-->                            | 2026-08-22 |
| `foldered_doc_spec`                | [폴더가 된 문서 규격화](foldered_doc_spec/walkthrough.md)<!--r934678701839-->                                      | 2026-08-06 |
| `foldered_doc_spec_relocate`       | [폴더가 된 문서 규격을 체계 §4 으로 옮긴다](foldered_doc_spec_relocate/walkthrough.md)<!--r903452242635-->                | 2026-08-06 |
| `format_section_split`             | [체계 §5 분할](format_section_split/walkthrough.md)<!--r815210540462-->                                       | 2026-08-14 |
| `frontmatter_file_anchor`          | [파일 닻을 frontmatter 로 옮긴다](frontmatter_file_anchor/walkthrough.md)<!--r207916803877-->                     | 2026-08-23 |
| `gen_tags_multi_root`              | [`gen_tags` 가 루트마다 돈다](gen_tags_multi_root/walkthrough.md)<!--r974648776067-->                            | 2026-08-26 |
| `generated_index_exemption`        | [생성 색인 면제를 «검사마다» 갈랐다](generated_index_exemption/walkthrough.md)<!--r691303279120-->                      | 2026-08-24 |
| `generators_multi_root`            | [생성기가 흡수한 하위 저장소도 보게 한다](generators_multi_root/walkthrough.md)<!--r275576580731-->                        | 2026-08-27 |
| `glossary_trigger_promotion`       | [용어 트리거를 상시 규칙으로 승격](glossary_trigger_promotion/walkthrough.md)<!--r419113190217-->                       | 2026-08-29 |
| `guide_extraction`                 | [`Guide/` 추출](guide_extraction/walkthrough.md)<!--r423062868562-->                                        | 2026-07-30 |
| `guide_system_internals`           | [역공학 안내서](guide_system_internals/walkthrough.md)<!--r255055930312-->                                      | 2026-08-13 |
| `handoff_rule_gaps`                | [세션 handoff 규칙 공백 메우기](handoff_rule_gaps/walkthrough.md)<!--r721207181676-->                              | 2026-08-14 |
| `header_row_check`                 | [머리글 필수 행을 재는 자리](header_row_check/walkthrough.md)<!--r271657090754-->                                    | 2026-08-17 |
| `header_row_impl_family`           | [계열 표는 두 벌이 아니라 «세 벌» 이었다](header_row_impl_family/walkthrough.md)<!--r582659611838-->                     | 2026-08-30 |
| `helper_layer`                     | [helper 층 세우기](helper_layer/walkthrough.md)<!--r447445888979-->                                           | 2026-08-09 |
| `id_width_to_project`              | [ID 자릿수를 프로젝트에 넘긴다](id_width_to_project/walkthrough.md)<!--r233464868342-->                               | 2026-08-09 |
| `index_doc_type`                   | [`type: index` 신설](index_doc_type/walkthrough.md)<!--r243457135410-->                                     | 2026-08-06 |
| `mapping_table_parse`              | [이행표를 기계가 읽는다](mapping_table_parse/walkthrough.md)<!--r610697760920-->                                    | 2026-08-17 |
| `markdownlint_table_style`         | [markdownlint 표 스타일 고정](markdownlint_table_style/walkthrough.md)<!--r325958388662-->                      | 2026-08-10 |
| `marker_notation`                  | [숨을 수 없는 자리의 표기를 정했다](marker_notation/walkthrough.md)<!--r791524608395-->                                 | 2026-08-22 |
| `marker_rollout`                   | [마커를 붙여 보니 대상이 뒤집혔다](marker_rollout/walkthrough.md)<!--r204075159414-->                                   | 2026-08-22 |
| `mcp_integration`                  | [설계 검토: MCP 서버 설치/관리를 ai_agent_skills에 편입할 것인가](mcp_integration/walkthrough.md)<!--r850280749239-->       | 2026-08-25 |
| `measured_requirement_declared`    | [재는 요구를 «부르게» 했다](measured_requirement_declared/walkthrough.md)<!--r855942440399-->                       | 2026-08-25 |
| `memory_rename`                    | [`memory` → `directives` 개명 이행 — 계획과 결과](memory_rename/walkthrough.md)<!--r150137953638-->                | 2026-08-02 |
| `mint_in_procedure`                | [새 «절 닻» 을 뽑는 길을 절차에 적는다](mint_in_procedure/walkthrough.md)<!--r443198703741-->                           | 2026-08-26 |
| `ocd_and_id_scheme`                | [ID 체계 정비와 `OCD` 보강](ocd_and_id_scheme/walkthrough.md)<!--r742006396062-->                                | 2026-08-09 |
| `ocd_answer_readability`           | [`OC-0010` 신설](ocd_answer_readability/walkthrough.md)<!--r688802114715-->                                 | 2026-08-23 |
| `ocd_chain_checks`                 | [`OCD` 축의 사슬 검사](ocd_chain_checks/walkthrough.md)<!--r777515044092-->                                     | 2026-08-26 |
| `ocd_introduction`                 | [`OCD` 를 열고 사슬 꼭대기를 올린다](ocd_introduction/walkthrough.md)<!--r323216576290-->                             | 2026-08-09 |
| `ocd_scenario_form`                | [`OCD` 시나리오에서 표를 걷었다](ocd_scenario_form/walkthrough.md)<!--r851715434699-->                               | 2026-08-28 |
| `ocd_scope_and_mapping`            | [`OCD` 범위 절 이동과 요구 20건 잇기](ocd_scope_and_mapping/walkthrough.md)<!--r296950231815-->                      | 2026-08-23 |
| `partial_freshness`                | [「부분 신선」에 이름을 세운다](partial_freshness/walkthrough.md)<!--r167491509705-->                                  | 2026-08-14 |
| `phase_status_backlog`             | [끝난 Phase 열여덟](phase_status_backlog/walkthrough.md)<!--r100617509726-->                                   | 2026-08-26 |
| `pilot_agent_verification`         | [pilot-agent 스킬 검증 결과 보고서](pilot_agent_verification/walkthrough.md)<!--r995146790173-->                   | 2026-06-14 |
| `placement_criterion`              | [배치 판별을 «유형» 에서 «산출물» 로 옮긴다](placement_criterion/walkthrough.md)<!--r420065699229-->                      | 2026-08-02 |
| `plain_section_key_widening`       | [평문 절 참조를 갱신형 본문까지 쟀다](plain_section_key_widening/walkthrough.md)<!--r576540220932-->                     | 2026-08-25 |
| `prefix_ref_retirement`            | [접두형 은퇴](prefix_ref_retirement/walkthrough.md)<!--r882629775530-->                                        | 2026-08-22 |
| `profile_layer_upstream`           | [프로필 적용 층을 상위 문서에 역반영](profile_layer_upstream/walkthrough.md)<!--r474697031886-->                         | 2026-08-02 |
| `project_task_changelog_split`     | [`Project_Task` 변경이력 분리](project_task_changelog_split/walkthrough.md)<!--r612103750557-->                 | 2026-08-08 |
| `project_task_queue_hygiene`       | [`Project_Task` §2 예정 표 정리](project_task_queue_hygiene/walkthrough.md)<!--r474081073646-->                | 2026-08-09 |
| `project_task_split`               | [`Project_Task.md` cap 초과 분할](project_task_split/walkthrough.md)<!--r775007572991-->                      | 2026-08-08 |
| `question_check_overlap`           | [사람 물음과 기계 검사가 겹치나](question_check_overlap/walkthrough.md)<!--r685740255341-->                            | 2026-08-26 |
| `queue_block_cell_form`            | [차단 요소 칸의 값을 셋으로 정했다](queue_block_cell_form/walkthrough.md)<!--r394964442348-->                           | 2026-08-25 |
| `queue_plain_ref`                  | [평문 「예정 N」 참조를 닫는다](queue_plain_ref/walkthrough.md)<!--r889325300038-->                                   | 2026-08-26 |
| `queue_purpose_column`             | [예정 표의 둘째 칸을 «목적» 으로](queue_purpose_column/walkthrough.md)<!--r197991601473-->                            | 2026-08-27 |
| `queue_purpose_review`             | [목적 칸이 제3자에게 서나](queue_purpose_review/walkthrough.md)<!--r546581847511-->                                 | 2026-08-27 |
| `queue_ref_volatility`             | [「예정 N」 지칭의 휘발성](queue_ref_volatility/walkthrough.md)<!--r287741090741-->                                 | 2026-08-26 |
| `queue_reference_integrity`        | [예정 항목 참조 정합성](queue_reference_integrity/walkthrough.md)<!--r452982030767-->                              | 2026-08-14 |
| `queue_tag_anchor`                 | [대기열 항목에 Tag 닻을 붙였다 (`Q-n`)](queue_tag_anchor/walkthrough.md)<!--r895949552665-->                         | 2026-08-26 |
| `record_row_key`                   | [기록 행 추적 열쇠](record_row_key/walkthrough.md)<!--r736974105020-->                                           | 2026-08-22 |
| `record_table_column`              | [열 방향 「기록 표」를 잴까](record_table_column/walkthrough.md)<!--r330144527608-->                                 | 2026-08-26 |
| `reform_scope_reversal`            | [규정이 바뀌면 «그때» 전면 개편한다](reform_scope_reversal/walkthrough.md)<!--r477808439177-->                          | 2026-08-19 |
| `register_antigravity_skill`       | [최종 결과 보고서: Antigravity 스킬 등록 완료](register_antigravity_skill/walkthrough.md)<!--r389186599788-->          | 2026-06-13 |
| `regression_test_requirement`      | [회귀 시험을 요구로 올린다](regression_test_requirement/walkthrough.md)<!--r229010749532-->                          | 2026-08-17 |
| `rename_by_document_kind`          | [문서 종류에 맞춘 개명](rename_by_document_kind/walkthrough.md)<!--r185468830616-->                                | 2026-08-16 |
| `requirement_origin_placement`     | [신설 경위는 그 문서의 변경이력](requirement_origin_placement/walkthrough.md)<!--r871194615260-->                      | 2026-08-27 |
| `rule_monitoring_feature_split`    | [감시 층 Feature 분할](rule_monitoring_feature_split/walkthrough.md)<!--r679945860448-->                       | 2026-08-06 |
| `rule_monitoring_introduction`     | [규칙 준수를 기계가 감시하게 한다](rule_monitoring_introduction/walkthrough.md)<!--r958695121968-->                     | 2026-08-18 |
| `rule_monitoring_plan_narrowing`   | [Unit 계획서 좁히기](rule_monitoring_plan_narrowing/walkthrough.md)<!--r261522482137-->                         | 2026-08-06 |
| `rule_monitoring_unit_dissolution` | [Unit 층을 해체한다](rule_monitoring_unit_dissolution/walkthrough.md)<!--r543739508493-->                       | 2026-08-18 |
| `rules_first_and_ref_sync`         | [규칙을 먼저 본다 + 프로필 층 절 참조 동기화](rules_first_and_ref_sync/walkthrough.md)<!--r460399746412-->                 | 2026-08-19 |
| `running_section_link_target`      | [`Project_Task` §1 행이 «무엇을» 링크하나](running_section_link_target/walkthrough.md)<!--r851344896750-->         | 2026-08-16 |
| `running_section_scope`            | [`Project_Task` §1 진행 중의 범위](running_section_scope/walkthrough.md)<!--r172848867245-->                    | 2026-08-16 |
| `scoring_positive_item`            | [아홉 중 여덟을 걸렀다](scoring_positive_item/walkthrough.md)<!--r667456877834-->                                  | 2026-08-28 |
| `scoring_sheet_rebase`             | [채점표를 «시험» 으로 옮겼다](scoring_sheet_rebase/walkthrough.md)<!--r267757369284-->                               | 2026-08-28 |
| `sdd_alternatives_placement`       | [SDD 본문의 「버린 대안」을 옮길까](sdd_alternatives_placement/walkthrough.md)<!--r250938428894-->                     | 2026-08-26 |
| `sdd_changelog_backfill`           | [절반은 «빠진 것» 이 아니라 다른 층에 적혀 있었다](sdd_changelog_backfill/walkthrough.md)<!--r440571186883-->                | 2026-08-30 |
| `sdd_decomposition`                | [SDD 분해](sdd_decomposition/walkthrough.md)<!--r554423333453-->                                            | 2026-07-30 |
| `sdd_design_principles`            | [설계 원칙 둘을 세운다 (Phase-1)](sdd_design_principles/walkthrough.md)<!--r637689442589-->                        | 2026-08-09 |
| `sdd_form_checks`                  | [SDD 양식 검사의 빈자리를 메운다](sdd_form_checks/walkthrough.md)<!--r209493717639-->                                 | 2026-08-26 |
| `sdd_rule_monitoring_split`        | [감시 층 SDD 정리·분할](sdd_rule_monitoring_split/walkthrough.md)<!--r996738934672-->                            | 2026-08-07 |
| `section3_followup`                | [§3 재번호의 파급 정리](section3_followup/walkthrough.md)<!--r367906119264-->                                     | 2026-08-19 |
| `section3_renumber`                | [체계 §4 절 번호를 V-model 순서로](section3_renumber/walkthrough.md)<!--r385479704874-->                           | 2026-08-19 |
| `section_count_check`              | [구간 색인의 「항목 수」를 기계가 대조한다](section_count_check/walkthrough.md)<!--r153801566663-->                         | 2026-08-26 |
| `skeleton_result_pointer`          | [골격 완료 보고의 «주소» 를 고쳤다](skeleton_result_pointer/walkthrough.md)<!--r494013555461-->                        | 2026-08-25 |
| `skeleton_walkthrough_check`       | [골격 완료 보고를 잴 것인가](skeleton_walkthrough_check/walkthrough.md)<!--r935111442651-->                          | 2026-08-23 |
| `skill_layer_fill`                 | [스킬 층 설계 채우기](skill_layer_fill/walkthrough.md)<!--r163712675239-->                                        | 2026-08-14 |
| `skill_md_anchor_exclusion`        | [`SKILL.md` 를 닻 대상에서 빼고 배포했다](skill_md_anchor_exclusion/walkthrough.md)<!--r102346105670-->               | 2026-08-23 |
| `skill_ref_hidden_key`             | [열쇠를 숨은 번호로 뒤집는다](skill_ref_hidden_key/walkthrough.md)<!--r657352265007-->                                | 2026-08-18 |
| `skill_section_sync`               | [`SKILL.md` 의 참조 절 이름을 사전과 맞춘다](skill_section_sync/walkthrough.md)<!--r599550665349-->                    | 2026-08-18 |
| `skill_spec_retrofit`              | [skill 본문 규격 소급](skill_spec_retrofit/walkthrough.md)<!--r537623677388-->                                  | 2026-08-28 |
| `skill_when_to_call`               | [「언제 부르나」 채우기](skill_when_to_call/walkthrough.md)<!--r755058214479-->                                     | 2026-08-29 |
| `skillization`                     | [문서 체계 절차의 skill 화](skillization/walkthrough.md)<!--r784388288558-->                                      | 2026-07-29 |
| `skills_axis_cleanup`              | [`skills/` 축 경고 정리](skills_axis_cleanup/walkthrough.md)<!--r417737377135-->                               | 2026-08-14 |
| `source_excludes_progress`         | [진행 상태를 근거에서 뺀다](source_excludes_progress/walkthrough.md)<!--r318702495743-->                             | 2026-08-25 |
| `source_ref_guard`                 | [소스에는 마커를 쓰지 않기로 했다](source_ref_guard/walkthrough.md)<!--r867568268881-->                                 | 2026-08-22 |
| `spec_lag_in_code`                 | [규격 뒤에 기계가 안 따라온 자리 둘](spec_lag_in_code/walkthrough.md)<!--r802693320816-->                               | 2026-08-26 |
| `stale_banner_scope`               | [노후 배너의 «범위» 를 한정한다](stale_banner_scope/walkthrough.md)<!--r643500208612-->                               | 2026-08-02 |
| `stale_cleanup`                    | [Subagent Review: stale 배포물 정리 누락 이슈](stale_cleanup/walkthrough.md)<!--r568284025858-->                   | 2026-06-14 |
| `staleness_dedup`                  | [신선도 검사기 공유 전환](staleness_dedup/walkthrough.md)<!--r628951341828-->                                       | 2026-08-03 |
| `status_impl_retire`               | [`status_impl` 회수](status_impl_retire/walkthrough.md)<!--r970917516123-->                                 | 2026-08-28 |
| `stop_repo_regressions`            | [저장소 단위 검사를 Stop 에서도 보게 했다](stop_repo_regressions/walkthrough.md)<!--r506748511373-->                     | 2026-08-22 |
| `summary_rows_stale`               | [요약 자리 넷을 실물에 맞춘다](summary_rows_stale/walkthrough.md)<!--r958340960889-->                                 | 2026-08-24 |
| `surface_c2_target`                | [표면 항목 `C2` 의 물음을 다시 세운다](surface_c2_target/walkthrough.md)<!--r227965190663-->                           | 2026-08-28 |
| `surface_evidence_gap`             | [표면 검사의 대조 두 층을 조였다](surface_evidence_gap/walkthrough.md)<!--r554187979791-->                             | 2026-08-26 |
| `surface_finding_log`              | [표면 검사의 지적을 요약층으로](surface_finding_log/walkthrough.md)<!--r823104847679-->                                | 2026-08-27 |
| `surface_fold_display`             | [결과를 절로 접어 보인다](surface_fold_display/walkthrough.md)<!--r685295749754-->                                  | 2026-08-28 |
| `surface_label_truth`              | [화면 라벨을 뜻에 맞췄다](surface_label_truth/walkthrough.md)<!--r161806919866-->                                   | 2026-08-28 |
| `surface_log_judged_doc`           | [로그가 «판정한 문서» 를 적게 했다](surface_log_judged_doc/walkthrough.md)<!--r422745128954-->                         | 2026-08-26 |
| `surface_material_gaps`            | [후보 재료 둘을 넓혔다](surface_material_gaps/walkthrough.md)<!--r931493436298-->                                  | 2026-08-26 |
| `surface_measure_material`         | [표면 후보 재료의 빈자리 둘](surface_measure_material/walkthrough.md)<!--r996240543481-->                            | 2026-08-26 |
| `surface_repeat_verdict`           | [되풀이 「후보 밖·Yes」를 어떻게 할까](surface_repeat_verdict/walkthrough.md)<!--r539641987866-->                       | 2026-08-26 |
| `surface_reproducibility`          | [표면 검사의 흔들림은 «외부 모델» 이다](surface_reproducibility/walkthrough.md)<!--r665588908215-->                      | 2026-08-28 |
| `surface_section_grain`            | [절 단위 «판정» 은 기각했다](surface_section_grain/walkthrough.md)<!--r508640090059-->                              | 2026-08-28 |
| `surface_settled_sections`         | [표면 검사의 되풀이와 후보 없는 항목](surface_settled_sections/walkthrough.md)<!--r442595072704-->                       | 2026-08-27 |
| `syrs_changelog_split`             | [`SyRS` 변경이력 분리](syrs_changelog_split/walkthrough.md)<!--r243325201963-->                                 | 2026-08-08 |
| `syrs_rationale_extract`           | [`SyRS` 본문의 «판단 경위» 를 걷었다](syrs_rationale_extract/walkthrough.md)<!--r332896180787-->                     | 2026-08-26 |
| `table_pipe_repeat`                | [`검사 W1` 이 원인을 말하게 한다 (301차)](table_pipe_repeat/walkthrough.md)<!--r409229800197-->                       | 2026-08-26 |
| `tag_alias_bulk`                   | [`SDD` 정합 + 체계 절 별명 51개](tag_alias_bulk/walkthrough.md)<!--r769471935945-->                               | 2026-08-18 |
| `tag_alias_model`                  | [Tag 별명 모델 개편](tag_alias_model/walkthrough.md)<!--r906416054643-->                                        | 2026-08-21 |
| `tag_check_axis`                   | [`검사 D15` 의 축을 촘촘히 한다](tag_check_axis/walkthrough.md)<!--r605033121064-->                                 | 2026-08-21 |
| `tag_design_code_sync`             | [Tag 설계를 코드에 맞추고 사슬을 잇는다](tag_design_code_sync/walkthrough.md)<!--r488171502475-->                        | 2026-08-23 |
| `tag_dictionary_scope`             | [Tag 사전이 여럿일 수 있다](tag_dictionary_scope/walkthrough.md)<!--r265828392349-->                               | 2026-08-18 |
| `tag_directive_layer`              | [기계 지시층 신설](tag_directive_layer/walkthrough.md)<!--r481132755478-->                                       | 2026-08-22 |
| `tag_id_index`                     | [추적 ID 를 사전에 담는다](tag_id_index/walkthrough.md)<!--r899041879730-->                                        | 2026-08-18 |
| `tag_identifiers`                  | [절을 «이름» 으로 가리킨다](tag_identifiers/walkthrough.md)<!--r682681900397-->                                     | 2026-08-18 |
| `tag_link_residue`                 | [링크 안 Tag 의 «남은 몫»](tag_link_residue/walkthrough.md)<!--r406501425319-->                                  | 2026-08-22 |
| `tag_nest_prevention`              | [중첩형을 «만드는» 쪽을 막았다](tag_nest_prevention/walkthrough.md)<!--r732999639198-->                               | 2026-08-23 |
| `tag_notation_by_position`         | [표기의 개수가 아니라 «자리» 를 규격으로 삼았다](tag_notation_by_position/walkthrough.md)<!--r209713855481-->                | 2026-08-22 |
| `tag_path_rule`                    | [Tag 경로 규칙 재편](tag_path_rule/walkthrough.md)<!--r712809825131-->                                          | 2026-08-22 |
| `tag_regex_path_blind`             | [Tag 정규식 경로형 대응](tag_regex_path_blind/walkthrough.md)<!--r819789941618-->                                 | 2026-08-22 |
| `tag_skip_marking`                 | [남은 28건에 제외 표시](tag_skip_marking/walkthrough.md)<!--r723841559817-->                                      | 2026-08-22 |
| `task_item_length_metric`          | [`검사 W8` 항목 길이 계측](task_item_length_metric/walkthrough.md)<!--r476011999261-->                            | 2026-08-15 |
| `terminology_notation`             | [뜻이 갈라지는 말은 영어 그대로 쓴다 — 작업 원칙 승격 계획](terminology_notation/walkthrough.md)<!--r411634284274-->             | 2026-08-25 |
| `test_feature_axis`                | [죽어 있던 검사를 찾았다](test_feature_axis/walkthrough.md)<!--r296968019780-->                                     | 2026-08-28 |
| `test_runner_of_record`            | [정본 실행기를 실물에 맞췄다](test_runner_of_record/walkthrough.md)<!--r593827407642-->                               | 2026-08-25 |
| `toolchain_portability`            | [다른 장치·새 작업공간에서 도구와 skill 을 그대로 쓴다](toolchain_portability/walkthrough.md)<!--r801604968102-->             | 2026-08-29 |
| `toolform_chain_top`               | [사슬 꼭대기를 «채택 범위» 가 정하게 했다](toolform_chain_top/walkthrough.md)<!--r751456658772-->                         | 2026-08-23 |
| `traceability_declaration`         | [이행표를 `Traceability.md` 로 옮겼다](traceability_declaration/walkthrough.md)<!--r858737721052-->               | 2026-08-28 |
| `traceability_judgement`           | [사슬 집계의 판단 구역](traceability_judgement/walkthrough.md)<!--r871636256653-->                                 | 2026-08-28 |
| `traceability_sheet`               | [층을 가로지르는 사슬 집계](traceability_sheet/walkthrough.md)<!--r734612373657-->                                   | 2026-08-28 |
| `tracking_id_anchors`              | [추적 ID 에 닻을 심고 작업 원칙을 `WP` 계열로](tracking_id_anchors/walkthrough.md)<!--r496938274283-->                   | 2026-08-19 |
| `type_attachment`                  | [새 `type` 부착](type_attachment/walkthrough.md)<!--r600334636394-->                                         | 2026-08-16 |
| `type_moc_template`                | [진입점·짝 문서의 `type`](type_moc_template/walkthrough.md)<!--r216413810685-->                                  | 2026-08-17 |
| `type_status_enforcement`          | [`type`·`status` 규격 이행](type_status_enforcement/walkthrough.md)<!--r926061867421-->                       | 2026-08-16 |
| `typed_manifest_changelog_split`   | [`typed_manifest_design` 변경이력 분리](typed_manifest_changelog_split/walkthrough.md)<!--r343729339556-->      | 2026-08-08 |
| `undecided_form_hierarchy`         | [「미정」을 적는 형태에 층을 준다](undecided_form_hierarchy/walkthrough.md)<!--r838723266148-->                         | 2026-08-23 |
| `unit_module_split`                | [`Unit`/`module` 축 분리](unit_module_split/walkthrough.md)<!--r336067693492-->                              | 2026-08-17 |
| `unit_scaffold_and_derive`         | [Unit 목록 거두기 · Feature 도구 · `Q-96` 마감](unit_scaffold_and_derive/walkthrough.md)<!--r566028601212-->       | 2026-08-29 |
| `unitless_numeral`                 | [`C2` 재료의 «단위 없는 수치»](unitless_numeral/walkthrough.md)<!--r871811471425-->                                | 2026-08-26 |
| `unverifiable_task_record`         | [«가릴 수 없다» 를 기록했다](unverifiable_task_record/walkthrough.md)<!--r974472341313-->                           | 2026-08-25 |
| `update_manual`                    | [구현 계획서: manual.md 문서 내 코드 불일치 수정](update_manual/walkthrough.md)<!--r360176528247-->                      | 2026-08-25 |
| `v865_consistency_sweep`           | [v8.65 파급 보수](v865_consistency_sweep/walkthrough.md)<!--r136670355312-->                                  | 2026-08-16 |
| `version_entry_check`              | [판 번호와 변경로그를 맞댄다](version_entry_check/walkthrough.md)<!--r752262232259-->                                 | 2026-08-17 |
| `walkthrough_status_unify`         | [walkthrough `status` 통일](walkthrough_status_unify/walkthrough.md)<!--r748247549116-->                    | 2026-08-14 |
| `walkthrough_type_integrity`       | [walkthrough 의 `type` 정합성](walkthrough_type_integrity/walkthrough.md)<!--r794248830586-->                 | 2026-08-14 |
| `work_task_foldering`              | [`Work_Task` 를 Phase 별 폴더로](work_task_foldering/walkthrough.md)<!--r246601834884-->                       | 2026-08-09 |
| `works_index`                      | [`Works/` 색인을 생성기가 쓴다](works_index/walkthrough.md)<!--r469759654017-->                                    | 2026-08-26 |
| `works_placement_audit`            | [`Works/` 배치 전수 판정](works_placement_audit/walkthrough.md)<!--r548337913971-->                             | 2026-08-14 |
| `workspace_profile_portability`    | [작업방식 프로필 이식 체계 구축](workspace_profile_portability/walkthrough.md)<!--r720299963524-->                     | 2026-07-27 |
| issue | 무엇을 했나 | 마감 |
|---|---|---|
| `aas_parallel_speedup_remeasure` | [aas 병렬 진행의 속도 효과 재측정](aas_parallel_speedup_remeasure/walkthrough.md)<!--r646648774486--> | 2026-12-09 |
| `aas_parallel_token_usage` | [aas 병렬 회차의 토큰 사용량 측정](aas_parallel_token_usage/walkthrough.md)<!--r165901854172--> | 2026-12-10 |
| `aas_series_guide_01_ai_limits` | [aas 세부 주제 1편 guide «AI(LLM)의 한계 및 대응방안»](aas_series_guide_01_ai_limits/walkthrough.md)<!--r772720583290--> | 2026-12-06 |
| `aas_series_guide_02_vv_doc_system` | [aas 세부 주제 2편 guide «V&V 의 문서체계 소개 및 변형»](aas_series_guide_02_vv_doc_system/walkthrough.md)<!--r692743010386--> | 2026-12-06 |
| `aas_series_guide_03_tag_changing_docs` | [aas 세부 주제 3편 guide «변화하는 문서의 대응방법(숨은 번호 · Tag)»](aas_series_guide_03_tag_changing_docs/walkthrough.md)<!--r787488177022--> | 2026-12-07 |
| `aas_series_guide_04_coordinate_scope` | [aas 세부 주제 4편 guide 보완 2 «doc-coordinate 가 필요한 때»](aas_series_guide_04_coordinate_scope/walkthrough.md)<!--r513604207292--> | 2026-12-08 |
| `aas_series_guide_04_usage_workflow` | [aas 세부 주제 4편 guide «사용방식 및 workflow» · Obsidian plugin 사용법](aas_series_guide_04_usage_workflow/walkthrough.md)<!--r124090425075--> | 2026-12-07 |
| `aas_series_guide_04_workflow_redefine` | [aas 세부 주제 4편 guide 보완 «workflow 다시 정의»](aas_series_guide_04_workflow_redefine/walkthrough.md)<!--r972690693164--> | 2026-12-08 |
| `aas_series_guide_05_doc_system_operation` | [aas 세부 주제 5편 guide «문서시스템 동작방식»](aas_series_guide_05_doc_system_operation/walkthrough.md)<!--r398736683919--> | 2026-12-09 |
| `aas_series_guide_06_parallel_jobs` | [aas 세부 주제 6편 guide «예정 항목(Job)을 병렬로 진행하는 mechanism»](aas_series_guide_06_parallel_jobs/walkthrough.md)<!--r662309168587--> | 2026-12-09 |
| `absence_declaration_spec` | [「안 만들었다」 선언 규격](absence_declaration_spec/walkthrough.md)<!--r952925789406--> | 2026-09-01 |
| `absorbed_w4_w16_q616` | [흡수한 module 의 같은 이름 작업 폴더를 `검사 W4` 가 가르고, 진입점 없는 module 을 `검사 W16` 이 묻기 `Q-616` · `Q-617`](absorbed_w4_w16_q616/walkthrough.md)<!--r500919907935--> | 2026-12-16 |
| `adapters_feature` | [어댑터 계열에 구현 문서 자리를 연다 — 결과](adapters_feature/walkthrough.md)<!--r486090819429--> | 2026-09-12 |
| `adr_closed_queue_row` | [판정이 난 예정 항목을 §2 에서 지웠다](adr_closed_queue_row/walkthrough.md)<!--r804981219022--> | 2026-08-25 |
| `adr_section_marker` | [`ADR` 표지 + `검사 R2` 를 skills 축으로](adr_section_marker/walkthrough.md)<!--r775299488357--> | 2026-08-18 |
| `ai_session_terms` | [조정 구성의 용어 변경](ai_session_terms/walkthrough.md)<!--r569414602713--> | 2026-10-31 |
| `alarm_volume_w9` | [«잦은 경보는 무시된다» 의 규격 자리 · `C2` 후보 부피의 자(묶음 `W9`)](alarm_volume_w9/walkthrough.md)<!--r539703719915--> | 2026-11-13 |
| `alias_length_cap` | [별명 길이 상한](alias_length_cap/walkthrough.md)<!--r408270040566--> | 2026-08-28 |
| `alias_section_number_loss` | [별명에서 사라진 번호 복원 (303차)](alias_section_number_loss/walkthrough.md)<!--r907330261368--> | 2026-08-26 |
| `alias_target_mismatch` | [별명과 목적지가 어긋난 링크](alias_target_mismatch/walkthrough.md)<!--r204320549825--> | 2026-08-26 |
| `alias_uniqueness_retraction` | [「별명은 유일하다」를 철회한다](alias_uniqueness_retraction/walkthrough.md)<!--r319937351744--> | 2026-08-21 |
| `anchor_check` | [앵커 금지를 검사가 잰다](anchor_check/walkthrough.md)<!--r405146184889--> | 2026-08-19 |
| `anchor_lookup_timing` | [닻 번호를 «언제» 조회하나](anchor_lookup_timing/walkthrough.md)<!--r363056982653--> | 2026-08-26 |
| `answer_log_and_req_tests` | [답변 로그와 요구 시험](answer_log_and_req_tests/walkthrough.md)<!--r636409573526--> | 2026-08-15 |
| `answer_log_eol` | [답변 로그 줄끝 · 원인 축을 «형태» 로](answer_log_eol/walkthrough.md)<!--r787973084758--> | 2026-09-01 |
| `answer_measure_by_language` | [Q-519 답변 측정의 형식 규칙을 언어마다](answer_measure_by_language/walkthrough.md)<!--r840978045991--> | 2026-11-23 |
| `antigravity_alignment` | [Antigravity 쪽 정합을 실물로 다시 잰다(묶음 `W7`)](antigravity_alignment/walkthrough.md)<!--r598075761715--> | 2026-11-13 |
| `antigravity_hook_port` | [감시 hook 을 Antigravity 로 넓혔다](antigravity_hook_port/walkthrough.md)<!--r880407384922--> | 2026-09-11 |
| `antigravity_hook_timeout_q457` | [Antigravity hook 시간 상한이 평면 이벤트에도 듣나 `Q-457`](antigravity_hook_timeout_q457/walkthrough.md)<!--r709958103184--> | 2026-11-17 |
| `append_region_exemption` | [누적형 면제를 «구역 단위» 로 좁힐까](append_region_exemption/walkthrough.md)<!--r197468450822--> | 2026-08-26 |
| `axis_vs_anchor_home` | [닻 자리와 판정 축을 가른다](axis_vs_anchor_home/walkthrough.md)<!--r793836848430--> | 2026-09-02 |
| `baseline_file_scope` | [기준선에 «파일 단위» 가 없다](baseline_file_scope/walkthrough.md)<!--r444697190269--> | 2026-08-26 |
| `body_evidence_r7` | [몸통 근거 측정 7회차 `Q-350`](body_evidence_r7/walkthrough.md)<!--r511423236959--> | 2026-11-18 |
| `body_trace_id_tag_edition` | [문서 본문의 추적 ID 도 Tag 꼴로 쓰게 한다(새 판)](body_trace_id_tag_edition/walkthrough.md)<!--r548954100305--> | 2026-12-04 |
| `bulk_attach_damage` | [일괄 부착 손상 복원 (298차)](bulk_attach_damage/walkthrough.md)<!--r387913667750--> | 2026-08-26 |
| `candidate_volume_ruler` | [`C2` 후보의 자와 목록](candidate_volume_ruler/walkthrough.md)<!--r223464525668--> | 2026-08-28 |
| `chain_consistency_check` | [사슬 대조](chain_consistency_check/walkthrough.md)<!--r374128058558--> | 2026-08-17 |
| `chain_declaration_mismatch` | [이행표 ↔ `implements` 대조](chain_declaration_mismatch/walkthrough.md)<!--r238506109861--> | 2026-09-01 |
| `chain_doc_scope` | [«사슬 문서» 의 정의를 한 곳에 세운다](chain_doc_scope/walkthrough.md)<!--r949890548543--> | 2026-10-28 |
| `chain_docs_no_queue_pointers` | [사슬 문서가 대기열을 가리키지 않게 했다](chain_docs_no_queue_pointers/walkthrough.md)<!--r310884667675--> | 2026-08-22 |
| `chain_document_grammar` | [사슬 문서 기술법](chain_document_grammar/walkthrough.md)<!--r747206122070--> | 2026-08-25 |
| `chain_entry_rename` | [사슬 진입점 개명과 `sub/` 제거](chain_entry_rename/walkthrough.md)<!--r456119973983--> | 2026-09-06 |
| `chain_gap_check` | [요구가 사슬에서 «멎는» 자리를 잰다](chain_gap_check/walkthrough.md)<!--r497064714410--> | 2026-08-26 |
| `chain_header_checks` | [사슬 문서의 머리글·존재 검사](chain_header_checks/walkthrough.md)<!--r235324246224--> | 2026-08-25 |
| `chain_id_category_q553` | [사슬 ID 번호를 «큰 분류 2자리 + 세부 2자리» 로 매기는 규칙 `Q-553`](chain_id_category_q553/walkthrough.md)<!--r423574293312--> | 2026-12-03 |
| `chain_move_residue` | [넘긴 쪽은 끝났고 받은 쪽이 알렸는지가 비어 있었다](chain_move_residue/walkthrough.md)<!--r382254092251--> | 2026-08-31 |
| `chain_one_step_up` | [사슬을 «한 칸씩» 잇는다](chain_one_step_up/walkthrough.md)<!--r400362294122--> | 2026-08-17 |
| `chain_ownership_rule` | [사슬 규칙을 «방향» 에서 «소유» 로](chain_ownership_rule/walkthrough.md)<!--r122590050458--> | 2026-08-23 |
| `chain_review_app` | [사슬 문서 검토 앱(aas 묶음 마) `Q-461`](chain_review_app/walkthrough.md)<!--r918581391357--> | 2026-11-17 |
| `chain_review_base_fix` | [검토 화면(Chain Review)의 기준 가지 · 느린 첫 읽기 고침 `Q-463`](chain_review_base_fix/walkthrough.md)<!--r929617313004--> | 2026-11-17 |
| `chain_review_edit_inline_q547` | [검토 화면 변경 탭에서 «고치기» 단추 없이 바로 고친다 `Q-547`](chain_review_edit_inline_q547/walkthrough.md)<!--r572472747365--> | 2026-12-03 |
| `chain_review_edit_render_whole_q552` | [검토 화면 꾸민 꼴에서 연 편집기가 바뀐 곳만 보이는 결함 `Q-552`](chain_review_edit_render_whole_q552/walkthrough.md)<!--r250083448469--> | 2026-12-03 |
| `chain_review_edit_uncommitted` | [검토 화면(Chain Review) 변경 탭에서 미커밋 문서를 고치고 저장](chain_review_edit_uncommitted/walkthrough.md)<!--r290986315096--> | 2026-12-02 |
| `chain_review_history_repo` | [검토 화면(Chain Review) 커밋 이력이 왼쪽 위에서 고른 저장소를 따르게](chain_review_history_repo/walkthrough.md)<!--r535819734127--> | 2026-12-02 |
| `chain_review_layout_i18n` | [Q-512 + 검토 화면 layout 개편](chain_review_layout_i18n/walkthrough.md)<!--r756853981374--> | 2026-11-25 |
| `chain_review_line_numbers` | [검토 화면(Chain Review) diff 에 줄 번호 · 문서 열기 고르기 `Q-464`](chain_review_line_numbers/walkthrough.md)<!--r496360397372--> | 2026-11-17 |
| `chain_review_newtab` | [검토 화면(Chain Review) 새 창에 빈 탭이 생기는 결함](chain_review_newtab/walkthrough.md)<!--r631999212961--> | 2026-11-17 |
| `chain_review_popout` | [검토 화면(Chain Review) 새 창 결함 고침](chain_review_popout/walkthrough.md)<!--r299295364668--> | 2026-11-17 |
| `chain_review_render_view` | [Q-527 검토 화면 꾸민 꼴 보기 · 목차 · Project_Task 탭](chain_review_render_view/walkthrough.md)<!--r600123351295--> | 2026-11-26 |
| `chain_review_ruler_left` | [검토 화면(Chain Review) 변경 표시 막대를 목차 왼쪽으로](chain_review_ruler_left/walkthrough.md)<!--r683984545909--> | 2026-11-27 |
| `chain_review_strikethrough_q555` | [검토 화면 꾸민 꼴이 취소선을 그리지 않는 결함 `Q-555`](chain_review_strikethrough_q555/walkthrough.md)<!--r756252471675--> | 2026-12-03 |
| `chain_review_units` | [검토 화면(Chain Review) 다듬기 — 수에 단위 · 덩어리 머리의 숨은번호 · 나무 폭 끌기](chain_review_units/walkthrough.md)<!--r607002880145--> | 2026-11-17 |
| `chain_silence_table_titles` | [침묵 표 제목 가르기 · 절 순서 교정](chain_silence_table_titles/walkthrough.md)<!--r678490220372--> | 2026-09-01 |
| `chain_skill_for_implementation` | [사슬의 넷째 층에 skill 을 세웠다](chain_skill_for_implementation/walkthrough.md)<!--r794085478180--> | 2026-08-25 |
| `chain_skills_alignment` | [사슬 skill 셋 정합과 순서 장치](chain_skills_alignment/walkthrough.md)<!--r772884892354--> | 2026-08-23 |
| `chain_surface_check` | [사슬 문서의 «문장 표면» 을 외부 검토자로 본다](chain_surface_check/walkthrough.md)<!--r696565473600--> | 2026-08-25 |
| `chain_surface_sweep` | [접기의 축이 둘이었다](chain_surface_sweep/walkthrough.md)<!--r417912621300--> | 2026-08-30 |
| `chain_timepoint_writing` | [사슬 문서의 시점 서술](chain_timepoint_writing/walkthrough.md)<!--r449968637329--> | 2026-08-25 |
| `changelog_entry_date` | [변경이력 항목은 날짜로 시작한다 `Q-548`](changelog_entry_date/walkthrough.md)<!--r824736982285--> | 2026-12-02 |
| `changelog_generator_generalize` | [변경이력 색인 생성기 일반화](changelog_generator_generalize/walkthrough.md)<!--r697885119610--> | 2026-08-08 |
| `changelog_placement` | [변경이력을 문서 «끝» 으로 옮긴다](changelog_placement/walkthrough.md)<!--r286384347641--> | 2026-08-02 |
| `changelog_section_h1_q549` | [변경이력 구역을 여는 제목을 바로잡는다 `Q-549`](changelog_section_h1_q549/walkthrough.md)<!--r877546060618--> | 2026-12-03 |
| `check_all_skill_scripts_q462` | [skill 안 `.py` 회귀 `Q-462`](check_all_skill_scripts_q462/walkthrough.md)<!--r795971326013--> | 2026-11-17 |
| `check_code_layer_map` | [검사 코드의 계열 지도](check_code_layer_map/walkthrough.md)<!--r289662971448--> | 2026-08-26 |
| `check_code_registry_source` | [`검사 D3` 의 정본을 소스로](check_code_registry_source/walkthrough.md)<!--r796292089324--> | 2026-08-27 |
| `check_desc_from_code` | [검사 설명을 코드에서 다시 쓴다](check_desc_from_code/walkthrough.md)<!--r921902869894--> | 2026-08-21 |
| `check_docs_q438_q346` | [문서 검사 다시 가르기와 꼬리 붙은 절 번호(`Q-438` · `Q-346`)](check_docs_q438_q346/walkthrough.md)<!--r169854124781--> | 2026-11-17 |
| `check_parallelism` | [검사 실행을 순차에서 병렬로](check_parallelism/walkthrough.md)<!--r936186881824--> | 2026-09-10 |
| `check_resolve_q417` | [문서 검사의 경로 풀기 · 문서 훑기(`Q-417`)](check_resolve_q417/walkthrough.md)<!--r733850722466--> | 2026-11-14 |
| `check_scatter_q434` | [문서 검사를 프로세스 둘로 흩는다(`Q-434`)](check_scatter_q434/walkthrough.md)<!--r217659323012--> | 2026-11-14 |
| `check_speed_w8` | [검사기 속도(묶음 `W8`)](check_speed_w8/walkthrough.md)<!--r986123312801--> | 2026-11-13 |
| `checker_alignment` | [감시 층 검사기를 규범에 맞춘다(묶음 `W4`)](checker_alignment/walkthrough.md)<!--r578093245561--> | 2026-11-12 |
| `checker_design_q498_q504` | [검사기 · 설계 잔여 한 묶음(`Q-498` · `Q-501` · `Q-503` · `Q-504`)](checker_design_q498_q504/walkthrough.md)<!--r921571712286--> | 2026-11-19 |
| `circled_numeral_cleanup` | [원문자 표기 정정](circled_numeral_cleanup/walkthrough.md)<!--r631229681187--> | 2026-08-14 |
| `closed_queue_row_widened` | [`검사 D23` 을 이행 완료 축까지 넓혔다](closed_queue_row_widened/walkthrough.md)<!--r249458649260--> | 2026-08-25 |
| `closing_anchor_plan_targets_q569` | [닫기의 닻 옮김이 건드릴 파일을 계획 «변경 대상» 에 미리 넣는다 `Q-569`](closing_anchor_plan_targets_q569/walkthrough.md)<!--r703494338244--> | 2026-12-05 |
| `closing_enforcement` | [마감 이행 감시](closing_enforcement/walkthrough.md)<!--r562391860545--> | 2026-08-14 |
| `closing_generator_gap_q614` | [닫기 커밋의 생성기 빈틈 `Q-614`](closing_generator_gap_q614/walkthrough.md)<!--r622026201413--> | 2026-12-16 |
| `code_map_checks` | [박제 지도의 새 검사 후보 셋](code_map_checks/walkthrough.md)<!--r129256786973--> | 2026-11-08 |
| `codex_hook_port` | [감시 hook 을 Codex 로 넓힌다](codex_hook_port/walkthrough.md)<!--r299567057134--> | 2026-09-11 |
| `codex_subagent_visibility` | [Codex 커스텀 에이전트 «목록 미표시»](codex_subagent_visibility/walkthrough.md)<!--r644703585724--> | 2026-09-16 |
| `comment_code_consistency` | [주석 정합성 감사](comment_code_consistency/walkthrough.md)<!--r366312914997--> | 2026-08-30 |
| `comment_sweep_2026-09` | [주석·문서의 정합성 스윕 2026-09 회차](comment_sweep_2026-09/walkthrough.md)<!--r355356423816--> | 2026-09-17 |
| `comment_sweep_2026-11_r5` | [주석·문서 정합성 스윕 5회차(`Q-351`)](comment_sweep_2026-11_r5/walkthrough.md)<!--r970508376494--> | 2026-11-14 |
| `comment_sweep_2026-11_r6` | [주석·문서 정합성 스윕 6회차(`Q-432`)](comment_sweep_2026-11_r6/walkthrough.md)<!--r300216389170--> | 2026-11-18 |
| `comment_sweep_2026-12_r7` | [주석·문서 정합성 스윕 7회차(`Q-468`)](comment_sweep_2026-12_r7/walkthrough.md)<!--r500190873804--> | 2026-12-02 |
| `completed_entry_checks` | [항목 파일의 검사](completed_entry_checks/walkthrough.md)<!--r784065687805--> | 2026-08-28 |
| `completed_per_entry` | [완료 항목을 «파일 하나»로](completed_per_entry/walkthrough.md)<!--r168336112724--> | 2026-08-16 |
| `completed_section_rollover` | [구간 마감을 기계가 알린다](completed_section_rollover/walkthrough.md)<!--r934405676416--> | 2026-08-16 |
| `completed_split_checks` | [완료 구역 «분리 방식» 검사](completed_split_checks/walkthrough.md)<!--r418238854699--> | 2026-08-16 |
| `concurrent_session_policy` | [한 저장공간에 두 세션을 열지 않는다](concurrent_session_policy/walkthrough.md)<!--r202392253499--> | 2026-08-27 |
| `config_key_enumeration` | [설정 열쇠를 «유도» 한다](config_key_enumeration/walkthrough.md)<!--r958038804792--> | 2026-09-07 |
| `config_spec_alignment` | [설정 규정과 판별 기능을 맞춘다](config_spec_alignment/walkthrough.md)<!--r176318718429--> | 2026-09-02 |
| `contract_dead_slot` | [계약의 죽은 자리](contract_dead_slot/walkthrough.md)<!--r575223482330--> | 2026-09-06 |
| `convert_links_scope_q561_q564` | [링크 전환의 범위 · `check_all` 이행표 경로 `Q-561` · `Q-564`](convert_links_scope_q561_q564/walkthrough.md)<!--r564786860571--> | 2026-12-05 |
| `coordinate_ledger_q496_q499_q505` | [조정 절차 · 장부(Q-496 · Q-499 · Q-505)](coordinate_ledger_q496_q499_q505/walkthrough.md)<!--r707599072114--> | 2026-11-19 |
| `coordinate_overlap_q475` | [스킬 설계와 `doc-coordinate` 의 겹침을 어느 쪽에 둘지 정한다](coordinate_overlap_q475/walkthrough.md)<!--r331920033167--> | 2026-11-19 |
| `coordinate_rules_q573_q574_q576` | [조정 규약 `Q-573` · `Q-574` · `Q-576`](coordinate_rules_q573_q574_q576/walkthrough.md)<!--r997011708424--> | 2026-12-10 |
| `coordination_env_cases` | [조정 규약을 Desktop 앱 하나에서 VSCode 까지 넓힌다](coordination_env_cases/walkthrough.md)<!--r244608036321--> | 2026-10-30 |
| `coordination_log_commit_message` | [작업 문서가 없는 조정 지시의 기록](coordination_log_commit_message/walkthrough.md)<!--r733965454448--> | 2026-10-29 |
| `coordination_log_tool_commit` | [도구가 지은 마지막 커밋의 조정 기록](coordination_log_tool_commit/walkthrough.md)<!--r257068304995--> | 2026-10-30 |
| `coordination_ops_w17` | [조정 운영 정비 · 일상 기본 가지 · 작업공간 지침 적재 여유(묶음 `W17`)](coordination_ops_w17/walkthrough.md)<!--r875204187065--> | 2026-11-14 |
| `coordinator_report_review_q608` | [조정자 AI 세션이 작업자 AI 세션의 보고를 더 비판적으로 검토하게 한다 `Q-608`](coordinator_report_review_q608/walkthrough.md)<!--r995795169532--> | 2026-12-13 |
| `coordinator_review_measure_q609` | [조정 회차의 «짚음 / 놓침 / 지적 없음» 측정 `Q-609`](coordinator_review_measure_q609/walkthrough.md)<!--r722205415955--> | 2026-12-17 |
| `crlf_write_fix` | [치환 도구의 `write_text()` 걷어내기](crlf_write_fix/walkthrough.md)<!--r439103977117--> | 2026-08-09 |
| `cross_cutting_work_spec` | [「걸치는 작업」 규격](cross_cutting_work_spec/walkthrough.md)<!--r401879944824--> | 2026-08-14 |
| `cross_repo_queue_ref` | [다른 저장소의 대기열 번호를 가리켜도 `검사 D6` 이 울지 않게 한다](cross_repo_queue_ref/walkthrough.md)<!--r719596096939--> | 2026-09-25 |
| `d23_handed_queue_q610` | [검사 D23 의 «넘겨준» 대기열 번호 오탐 `Q-610`](d23_handed_queue_q610/walkthrough.md)<!--r655942213358--> | 2026-12-17 |
| `d65_key_side_q627` | [검사 D65 의 열쇠 쪽 빈틈 셋 `Q-627`](d65_key_side_q627/walkthrough.md)<!--r419455724462--> | 2026-12-18 |
| `d71_cleanup_edition` | [판을 밟을 때 설계의 요구 되풀이(`검사 D71`)를 «그때» 정리하게 이행을 바꾼다](d71_cleanup_edition/walkthrough.md)<!--r951004998810--> | 2026-12-04 |
| `decl_heading_check_q443` | [설계의 이행 선언과 제목을 기계가 맞댄다(대기열 `Q-443`)](decl_heading_check_q443/walkthrough.md)<!--r792485071457--> | 2026-11-16 |
| `declaration_kind_split` | [「받나」로 갈랐다](declaration_kind_split/walkthrough.md)<!--r950149107789--> | 2026-08-28 |
| `declaration_still_true` | [낡은 선언 넷을 실물에 맞춘다](declaration_still_true/walkthrough.md)<!--r569333214792--> | 2026-08-24 |
| `delegated_approval_q444` | [위임 아래 사슬 층 승인과 최종 평가 목록의 차례(대기열 `Q-444`)](delegated_approval_q444/walkthrough.md)<!--r668634487414--> | 2026-11-16 |
| `deploy_anchor_demotion` | [배포본이 닻을 복제하는 것을 끊는다](deploy_anchor_demotion/walkthrough.md)<!--r510057130570--> | 2026-08-21 |
| `deploy_chain` | [배포 층 사슬 잇기](deploy_chain/walkthrough.md)<!--r526027968301--> | 2026-08-17 |
| `deploy_chain_review_q500` | [Chain Review 플러그인 보관함 배포(`Q-500`)](deploy_chain_review_q500/walkthrough.md)<!--r518370772411--> | 2026-11-20 |
| `deploy_codex_q497_q502` | [묶음 2 배포 · Codex(`Q-497` · `Q-502`)](deploy_codex_q497_q502/walkthrough.md)<!--r895995405505--> | 2026-11-19 |
| `deploy_dotname_q507` | [배포기 점 이름 자산(`Q-507`)](deploy_dotname_q507/walkthrough.md)<!--r145529913242--> | 2026-11-20 |
| `deploy_export_q481_q488` | [묶음 2 배포 · 공개(`Q-481` · `Q-488`)](deploy_export_q481_q488/walkthrough.md)<!--r765600356730--> | 2026-11-19 |
| `deployed_asset_reach` | [배포 자산의 «열쇠 없는» 문서 지목](deployed_asset_reach/walkthrough.md)<!--r957257166187--> | 2026-09-09 |
| `design_entry_perishables` | [감시 층 진입점에서 낡을 것을 걷어낸다](design_entry_perishables/walkthrough.md)<!--r679562722097--> | 2026-08-27 |
| `design_item_ids` | [설계 항목에 ID 를 준다](design_item_ids/walkthrough.md)<!--r510868410407--> | 2026-08-17 |
| `design_item_visibility` | [병기된 설계 항목이 사전에 안 보인다](design_item_visibility/walkthrough.md)<!--r966431350912--> | 2026-08-19 |
| `design_range_staleness` | [설계 항목 «범위» 표기가 낡는 것을 잰다](design_range_staleness/walkthrough.md)<!--r333222761867--> | 2026-08-23 |
| `doc_adopt_skill` | [`doc-adopt` skill 신설](doc_adopt_skill/walkthrough.md)<!--r507661295121--> | 2026-09-17 |
| `doc_code_consistency_fixes` | [감사가 찾은 문서·코드 어긋남을 닫는다](doc_code_consistency_fixes/walkthrough.md)<!--r334691502091--> | 2026-09-10 |
| `doc_code_consistency_sweep` | [코드↔문서 정합성 보수](doc_code_consistency_sweep/walkthrough.md)<!--r357143241819--> | 2026-08-15 |
| `doc_consistency_audit` | [문서 정합성 감사 — 2026-07-30 세션 전체 대조](doc_consistency_audit/walkthrough.md)<!--r813158083777--> | 2026-08-02 |
| `doc_consistency_sweep` | [문서 정합성 감사의 결손을 메웠다](doc_consistency_sweep/walkthrough.md)<!--r931047404365--> | 2026-09-11 |
| `doc_eol_check` | [문서의 줄끝을 검사가 보게 한다](doc_eol_check/walkthrough.md)<!--r808572276769--> | 2026-08-28 |
| `doc_ref_hidden_key` | [`documents/` 의 참조에도 열쇠를 붙인다](doc_ref_hidden_key/walkthrough.md)<!--r681099321047--> | 2026-08-19 |
| `doc_size_alarm_q329` | [문서가 «나눌 만큼» 커지면 기계가 알린다 `Q-329`](doc_size_alarm_q329/walkthrough.md)<!--r836061006375--> | 2026-11-17 |
| `doc_split_q495` | [묶음 (5) 문서 나누기(Q-495)](doc_split_q495/walkthrough.md)<!--r992408017227--> | 2026-11-19 |
| `doc_split_skill` | [커진 문서를 여러 파일로 나누는 skill `doc-split`](doc_split_skill/walkthrough.md)<!--r528790070224--> | 2026-10-29 |
| `doc_symbol_liveness` | [문서가 가리키는 코드 심볼](doc_symbol_liveness/walkthrough.md)<!--r243475014676--> | 2026-08-28 |
| `doc_system_design_layer` | [문서 체계를 설계·구현 층에 올린다](doc_system_design_layer/walkthrough.md)<!--r118128910821--> | 2026-08-09 |
| `doc_system_edition_upgrade` | [문서 체계 규격버전 이행](doc_system_edition_upgrade/walkthrough.md)<!--r974993383114--> | 2026-09-07 |
| `doc_system_migration` | [`ai_agent_skills/documents` 문서 체계 마이그레이션 — 계획서](doc_system_migration/walkthrough.md)<!--r495649912224--> | 2026-08-02 |
| `doc_system_rationale_extract` | [체계 §4·§4 근거 추출](doc_system_rationale_extract/walkthrough.md)<!--r120315222175--> | 2026-08-05 |
| `doc_system_refactor` | [문서 체계 v7.12](doc_system_refactor/walkthrough.md)<!--r988797882420--> | 2026-07-30 |
| `doc_system_relocate` | [체계 폴더 완결](doc_system_relocate/walkthrough.md)<!--r245522556625--> | 2026-08-05 |
| `doc_system_requirement` | [문서 작성규칙을 요구 사슬에 올린다](doc_system_requirement/walkthrough.md)<!--r582142031823--> | 2026-08-09 |
| `doc_system_split` | [체계 문서 3분할](doc_system_split/walkthrough.md)<!--r873044251447--> | 2026-08-05 |
| `doc_work_enforcement` | [`doc-work` 를 밟게 하는 장치 셋(A · B′ · C′)](doc_work_enforcement/walkthrough.md)<!--r292268971696--> | 2026-11-27 |
| `document_set_fixation` | [작업 문서 3종 고정 (체계 v7.23·v7.24)](document_set_fixation/walkthrough.md)<!--r122453160231--> | 2026-08-02 |
| `duplicate_anchor_guard` | [닻이 겹친 번호는 생성기가 손대지 않는다](duplicate_anchor_guard/walkthrough.md)<!--r169308424875--> | 2026-09-02 |
| `e3_outside_root_note` | [`검사 E3` 의 「root 밖」 단서](e3_outside_root_note/walkthrough.md)<!--r692524747765--> | 2026-08-25 |
| `edition_bump_reach` | [판 올림 환기가 «스스로» 오게 한다](edition_bump_reach/walkthrough.md)<!--r962479207778--> | 2026-09-10 |
| `edition_bump_rule` | [판을 올릴지 «판정하게» 한다](edition_bump_rule/walkthrough.md)<!--r485148884776--> | 2026-09-10 |
| `edition_bump_skill` | [판을 «내는 쪽» 절차를 부를 수 있게 했다](edition_bump_skill/walkthrough.md)<!--r995021007360--> | 2026-09-10 |
| `edition_commit_delegation` | [규격버전 이행에서는 AI 가 커밋한다](edition_commit_delegation/walkthrough.md)<!--r159725889171--> | 2026-09-10 |
| `edition_drift_alarm` | [규격버전이 밀리면 드러나게 한다](edition_drift_alarm/walkthrough.md)<!--r446240713488--> | 2026-09-08 |
| `edition_guard_crossrepo` | [왕복 앞의 규격버전 견주기](edition_guard_crossrepo/walkthrough.md)<!--r507547059772--> | 2026-09-07 |
| `edition_mark_exemption` | [절이 없는 문서는 판 번호를 어디 적나](edition_mark_exemption/walkthrough.md)<!--r471343177034--> | 2026-09-19 |
| `edition_pushback_notice` | [판을 올린 뒤 «단독 저장소로 보냈나» 를 묻게 한다 — 결과](edition_pushback_notice/walkthrough.md)<!--r278100849229--> | 2026-09-12 |
| `edition_table_backfill` | [이행표 소급 + 도구의 죽은 이름 걷기](edition_table_backfill/walkthrough.md)<!--r520766800233--> | 2026-09-07 |
| `edition_trigger_generated` | [판 올림 환기의 트리거 좁히기](edition_trigger_generated/walkthrough.md)<!--r334426063042--> | 2026-09-10 |
| `en_code_map_heads_q593` | [박제 지도 색인 생성기가 en 루트에도 표 머리를 문서 언어로 쓴다 `Q-593`](en_code_map_heads_q593/walkthrough.md)<!--r494035413982--> | 2026-12-12 |
| `en_generator_words_q590` | [생성기 넷이 en 루트에 한국어 구조 낱말을 쓴다 `Q-590`](en_generator_words_q590/walkthrough.md)<!--r694661762635--> | 2026-12-11 |
| `en_seed_residue_q579` | [en project seed 의 한국어 · 작성예시 잔재 (`Q-579` · `Q-583` · `Q-584` · `Q-588`)](en_seed_residue_q579/walkthrough.md)<!--r221903671212--> | 2026-12-10 |
| `en_seed_words_q592` | [심는 도구가 en 루트에 한국어 표 머리 · 절 이름을 남긴다 `Q-592`](en_seed_words_q592/walkthrough.md)<!--r309010869472--> | 2026-12-12 |
| `entry_prefix_unification` | [`000_` 을 진입점 전용으로](entry_prefix_unification/walkthrough.md)<!--r746502546626--> | 2026-09-06 |
| `entrypoint_declaration` | [진입점을 «이름» 이 아니라 «선언» 이 말하게 했다](entrypoint_declaration/walkthrough.md)<!--r155645890667--> | 2026-09-06 |
| `eol_across_languages` | [줄끝 규율이 «언어» 를 건너게 한다](eol_across_languages/walkthrough.md)<!--r414885187171--> | 2026-09-09 |
| `eol_requirement` | [줄끝을 요구로 올린다](eol_requirement/walkthrough.md)<!--r656291868269--> | 2026-08-17 |
| `escape_damage_repair` | [이스케이프 손상 복구](escape_damage_repair/walkthrough.md)<!--r281799777411--> | 2026-08-28 |
| `export_gate_stability` | [내보내기 관문 · 깨끗한 clone 묶음(Q-539 · Q-535 · Q-373)](export_gate_stability/walkthrough.md)<!--r597083828771--> | 2026-12-01 |
| `external_alias_sync` | [밖 참조 별명 갱신 — 경위](external_alias_sync/walkthrough.md)<!--r613345222229--> | 2026-09-05 |
| `family_table_copies` | [사본을 없애는 것이 언제나 옳지는 않다](family_table_copies/walkthrough.md)<!--r400439845726--> | 2026-08-30 |
| `feature_plan_changelog_q510` | [Feature 계획서 변경이력의 자리(Q-510)](feature_plan_changelog_q510/walkthrough.md)<!--r198389385008--> | 2026-11-20 |
| `feature_plan_changelog_regrowth_q598` | [`doc_checker` 계획서 변경이력 구역에 다시 쓰인 항목을 짝 `CHANGELOG.md` 로 옮기기 `Q-598`](feature_plan_changelog_regrowth_q598/walkthrough.md)<!--r637385207984--> | 2026-12-12 |
| `feature_plan_drift` | [Phase → Feature 계획서 방향](feature_plan_drift/walkthrough.md)<!--r248890724964--> | 2026-08-15 |
| `feature_plan_phase_line_check_q597` | [Feature 계획서 변경이력에 Phase 줄을 쓰지 않게 하기 `Q-597`](feature_plan_phase_line_check_q597/walkthrough.md)<!--r442254950934--> | 2026-12-12 |
| `feature_plan_phase_lines_q513` | [Feature 계획서 변경이력의 Phase 줄(Q-513)](feature_plan_phase_lines_q513/walkthrough.md)<!--r123849311354--> | 2026-11-20 |
| `fence_mask_unification` | [펜스 판정을 함수 하나로 모았다](fence_mask_unification/walkthrough.md)<!--r673028082474--> | 2026-08-22 |
| `flaky_surface_fanout_q594` | [흔들리는 시험 하나의 원인을 가른다 `Q-594`](flaky_surface_fanout_q594/walkthrough.md)<!--r875684965444--> | 2026-12-12 |
| `foldered_doc_spec` | [폴더가 된 문서 규격화](foldered_doc_spec/walkthrough.md)<!--r934678701839--> | 2026-08-06 |
| `foldered_doc_spec_relocate` | [폴더가 된 문서 규격을 체계 §4 으로 옮긴다](foldered_doc_spec_relocate/walkthrough.md)<!--r903452242635--> | 2026-08-06 |
| `follower_feedback_w14` | [따르는 저장소 되먹임 넷의 대기열 등록안(묶음 `W14`)](follower_feedback_w14/walkthrough.md)<!--r490084668483--> | 2026-11-13 |
| `format_section_split` | [체계 §5 분할](format_section_split/walkthrough.md)<!--r815210540462--> | 2026-08-14 |
| `frontmatter_file_anchor` | [파일 닻을 frontmatter 로 옮긴다](frontmatter_file_anchor/walkthrough.md)<!--r207916803877--> | 2026-08-23 |
| `frontmatter_updated_drift` | [frontmatter 한 줄이 파생 문서 여섯을 흔들었다](frontmatter_updated_drift/walkthrough.md)<!--r375492110798--> | 2026-08-31 |
| `gen_tags_multi_root` | [`gen_tags` 가 루트마다 돈다](gen_tags_multi_root/walkthrough.md)<!--r974648776067--> | 2026-08-26 |
| `generated_doc_updated_field` | [생성물의 갱신일을 생성기가 쓴다](generated_doc_updated_field/walkthrough.md)<!--r245680864436--> | 2026-09-19 |
| `generated_frontmatter_inherit` | [생성물을 다시 써도 파일 닻이 남는다](generated_frontmatter_inherit/walkthrough.md)<!--r229905476959--> | 2026-09-28 |
| `generated_index_exemption` | [생성 색인 면제를 «검사마다» 갈랐다](generated_index_exemption/walkthrough.md)<!--r691303279120--> | 2026-08-24 |
| `generated_index_head_region` | [생성 색인 머리글 구역](generated_index_head_region/walkthrough.md)<!--r118331990371--> | 2026-09-01 |
| `generated_metrics_exemption` | [`metrics` 를 열쇠 부착 면제에 넣는다 — 결과](generated_metrics_exemption/walkthrough.md)<!--r201329745978--> | 2026-09-12 |
| `generators_multi_root` | [생성기가 흡수한 하위 저장소도 보게 한다](generators_multi_root/walkthrough.md)<!--r275576580731--> | 2026-08-27 |
| `git_ai_default` | [Git 작업을 AI 가 맡는 것을 기본값으로 바꾼다](git_ai_default/walkthrough.md)<!--r864644082637--> | 2026-10-23 |
| `glossary_trigger_promotion` | [용어 트리거를 상시 규칙으로 승격](glossary_trigger_promotion/walkthrough.md)<!--r419113190217--> | 2026-08-29 |
| `guide_extraction` | [`Guide/` 추출](guide_extraction/walkthrough.md)<!--r423062868562--> | 2026-07-30 |
| `guide_system_internals` | [역공학 안내서](guide_system_internals/walkthrough.md)<!--r255055930312--> | 2026-08-13 |
| `h7_loader_ratchet_bundle` | [대기열 셋 묶음(Q-530 · Q-531 · Q-532)](h7_loader_ratchet_bundle/walkthrough.md)<!--r662999312108--> | 2026-11-27 |
| `handoff_baseline_transfer` | [module 재개 문서 기준선 항목 이관](handoff_baseline_transfer/walkthrough.md)<!--r819895533648--> | 2026-09-03 |
| `handoff_relocation` | [재개 문서를 각 저장소 안으로](handoff_relocation/walkthrough.md)<!--r563530290716--> | 2026-09-03 |
| `handoff_rule_gaps` | [세션 handoff 규칙 공백 메우기](handoff_rule_gaps/walkthrough.md)<!--r721207181676--> | 2026-08-14 |
| `handoff_stale_knob` | [재개 문서의 낡음 문턱에 손잡이를 단다](handoff_stale_knob/walkthrough.md)<!--r613952877213--> | 2026-09-09 |
| `head_table_declaration` | [머리글 표 «선언» 을 규격으로 올린다](head_table_declaration/walkthrough.md)<!--r169145793922--> | 2026-09-09 |
| `head_table_marker` | [머리글 표를 «선언» 으로도 갖는다](head_table_marker/walkthrough.md)<!--r369643201363--> | 2026-09-09 |
| `head_table_region` | [머리글 표를 «구역» 으로 찾는다](head_table_region/walkthrough.md)<!--r543828842393--> | 2026-09-08 |
| `header_row_check` | [머리글 필수 행을 재는 자리](header_row_check/walkthrough.md)<!--r271657090754--> | 2026-08-17 |
| `header_row_impl_family` | [계열 표는 두 벌이 아니라 «세 벌» 이었다](header_row_impl_family/walkthrough.md)<!--r582659611838--> | 2026-08-30 |
| `helper_layer` | [helper 층 세우기](helper_layer/walkthrough.md)<!--r447445888979--> | 2026-08-09 |
| `hook_h12_answer_log_q493` | [hook H12 의 실패 열림 · 답변 기록의 작업 폴더 칸(Q-493 · Q-494)](hook_h12_answer_log_q493/walkthrough.md)<!--r794887411452--> | 2026-11-19 |
| `hook_interpreter_q325` | [hook 이 `python3` 만 있는 장치에서도 돌게 한다(`Q-325`)](hook_interpreter_q325/walkthrough.md)<!--r263194487073--> | 2026-11-17 |
| `hook_log_home` | [hook 기록의 자리와 내용 손질(묶음 W2)](hook_log_home/walkthrough.md)<!--r738410821912--> | 2026-11-12 |
| `hook_surface_tools_q480` | [hook 진입점 예외 · 표면 검토 도구 다듬기(Q-480 · Q-483 ~ Q-486 · Q-492)](hook_surface_tools_q480/walkthrough.md)<!--r578987337330--> | 2026-11-19 |
| `hook_timeout_port_q454` | [hook 변환기의 시간 상한 `Q-454`](hook_timeout_port_q454/walkthrough.md)<!--r856797361062--> | 2026-11-17 |
| `id_width_to_project` | [ID 자릿수를 프로젝트에 넘긴다](id_width_to_project/walkthrough.md)<!--r233464868342--> | 2026-08-09 |
| `indented_definition_anchor` | [들여쓴 정의처를 예외로 받는다](indented_definition_anchor/walkthrough.md)<!--r737382640130--> | 2026-09-02 |
| `indented_zone_anchors` | [들여쓴 제목·표를 읽는 앵커를 «짝으로» 넓힌다](indented_zone_anchors/walkthrough.md)<!--r648065102527--> | 2026-09-02 |
| `index_doc_type` | [`type: index` 신설](index_doc_type/walkthrough.md)<!--r243457135410--> | 2026-08-06 |
| `integration_test_split_q618` | [묶음 다 시험 계획 나누기(Q-618)](integration_test_split_q618/walkthrough.md)<!--r779255465655--> | 2026-12-16 |
| `invocation_map_resync` | [계획대로 되지 않은 것 — 진입점 지도 전수 재대조](invocation_map_resync/walkthrough.md)<!--r268815122327--> | 2026-09-26 |
| `landing_words_q514_q516` | [들이기 낱말 정리 셋(`Q-514` · `Q-515` · `Q-516`)](landing_words_q514_q516/walkthrough.md)<!--r778935818186--> | 2026-11-20 |
| `ledger_category_number_q554` | [번호 장부가 분류 안 다음 번호를 낸다 `Q-554`](ledger_category_number_q554/walkthrough.md)<!--r208790474929--> | 2026-12-10 |
| `ledger_chain_test_items_q506` | [장부 스케줄의 «사슬 항목» 이 시험 항목을 안다(Q-506)](ledger_chain_test_items_q506/walkthrough.md)<!--r979268805813--> | 2026-11-20 |
| `ledger_check_false_positive_q580_q581` | [장부 `check` 가 이미 있던 번호를 발급으로 읽지 않는다 `Q-580` · `Q-581`](ledger_check_false_positive_q580_q581/walkthrough.md)<!--r128912157362--> | 2026-12-10 |
| `ledger_check_kickoff_anchor_q591` | [장부 check 가 착수 때 닻을 옮기지 않은 예정 행을 새 발급으로 읽는다 `Q-591`](ledger_check_kickoff_anchor_q591/walkthrough.md)<!--r253457002135--> | 2026-12-11 |
| `ledger_edition_row_push_log_q567_q568` | [장부의 «판 올림 예측» 행 고르기 · 내보내기 알림의 남는 값 `Q-567` · `Q-568`](ledger_edition_row_push_log_q567_q568/walkthrough.md)<!--r399236633967--> | 2026-12-05 |
| `ledger_false_warnings_q606_q607` | [장부 `check` 의 «계획 밖» 거짓 지적과 `검사 D55` 의 이어받은 번호 거짓 warning `Q-606` · `Q-607`](ledger_false_warnings_q606_q607/walkthrough.md)<!--r104564573448--> | 2026-12-13 |
| `ledger_form_q476` | [장부 설계의 명령 표 · 장부 나무가 «승인된 꼴» 인지 정한다](ledger_form_q476/walkthrough.md)<!--r811041459573--> | 2026-11-19 |
| `ledger_new_feature_q518` | [번호 장부가 새 Feature 의 첫 Phase 를 발급한다](ledger_new_feature_q518/walkthrough.md)<!--r120211597685--> | 2026-11-20 |
| `ledger_phase_folder_q491` | [묶음 계획서 «변경 대상» 에 번호 받을 Phase 를 폴더로 적는다](ledger_phase_folder_q491/walkthrough.md)<!--r308615578366--> | 2026-11-19 |
| `ledger_plan_gaps` | [장부 «계획 밖» 판정 틈 넷 보완](ledger_plan_gaps/walkthrough.md)<!--r361012274772--> | 2026-11-18 |
| `ledger_schedule_d55_q447_q449` | [장부 스케줄의 열린 가지 · 검사 D55 의 장부 번호(대기열 `Q-447` · `Q-449`)](ledger_schedule_d55_q447_q449/walkthrough.md)<!--r210978716927--> | 2026-11-16 |
| `ledger_worktree_ops_q458_q460` | [장부 · 떼어 낸 작업 폴더 운용(aas `Q-458` · `Q-459` · `Q-460`)](ledger_worktree_ops_q458_q460/walkthrough.md)<!--r336030423297--> | 2026-11-17 |
| `link_text_trace_id_q562` | [링크 표시 글자 안의 추적 ID(Q-562)](link_text_trace_id_q562/walkthrough.md)<!--r221383422326--> | 2026-12-04 |
| `mac_round_20261210_fixes` | [Mac 회차(2026-12-10) 지적 고침 · 다시 내보내기 · Mac 재측정](mac_round_20261210_fixes/walkthrough.md)<!--r987148891220--> | 2026-12-10 |
| `mac_round_20261219_fixes` | [Mac 회차(2026-12-19) 지적 넷 고침](mac_round_20261219_fixes/walkthrough.md)<!--r641206027724--> | 2026-12-19 |
| `mapping_table_parse` | [이행표를 기계가 읽는다](mapping_table_parse/walkthrough.md)<!--r610697760920--> | 2026-08-17 |
| `markdownlint_table_style` | [markdownlint 표 스타일 고정](markdownlint_table_style/walkthrough.md)<!--r325958388662--> | 2026-08-10 |
| `marker_notation` | [숨을 수 없는 자리의 표기를 정했다](marker_notation/walkthrough.md)<!--r791524608395--> | 2026-08-22 |
| `marker_rollout` | [마커를 붙여 보니 대상이 뒤집혔다](marker_rollout/walkthrough.md)<!--r204075159414--> | 2026-08-22 |
| `mcp_integration` | [설계 검토: MCP 서버 설치/관리를 ai_agent_skills에 편입할 것인가](mcp_integration/walkthrough.md)<!--r850280749239--> | 2026-08-25 |
| `measured_requirement_declared` | [재는 요구를 «부르게» 했다](measured_requirement_declared/walkthrough.md)<!--r855942440399--> | 2026-08-25 |
| `memory_rename` | [`memory` → `directives` 개명 이행 — 계획과 결과](memory_rename/walkthrough.md)<!--r150137953638--> | 2026-08-02 |
| `merge_block_preservation` | [merge-block 이 마커 밖을 바이트 그대로 두게 하고 그것을 시험이 지키게 한다 — 결과](merge_block_preservation/walkthrough.md)<!--r358531957687--> | 2026-09-15 |
| `merge_order_q446` | [묶음 여럿의 들이기 차례(대기열 `Q-446`)](merge_order_q446/walkthrough.md)<!--r442710504023--> | 2026-11-16 |
| `migration_table_size_q551` | [이행표를 나눌지 판정한다 `Q-551`](migration_table_size_q551/walkthrough.md)<!--r846997157918--> | 2026-12-05 |
| `mint_in_procedure` | [새 «절 닻» 을 뽑는 길을 절차에 적는다](mint_in_procedure/walkthrough.md)<!--r443198703741--> | 2026-08-26 |
| `module_chain_gaps` | [품은 module 사슬의 두 결손 — 경위](module_chain_gaps/walkthrough.md)<!--r447517062898--> | 2026-09-05 |
| `module_entry_gap_q621` | [`modules:` 없는 상위 완료 항목의 갈래 `Q-621`](module_entry_gap_q621/walkthrough.md)<!--r897447023479--> | 2026-12-17 |
| `module_external_link_q624` | [push-back 뒤 module 밖 링크의 검사 E3 판정 `Q-624`](module_external_link_q624/walkthrough.md)<!--r360157414742--> | 2026-12-17 |
| `module_field_spec` | [`modules:` frontmatter 규격 등재](module_field_spec/walkthrough.md)<!--r621662618731--> | 2026-09-02 |
| `module_parent_dict_q622_q623` | [module 만 루트로 돌릴 때의 맨 위 루트 번호와 사전 `Q-622` · `Q-623`](module_parent_dict_q622_q623/walkthrough.md)<!--r429603065833--> | 2026-12-17 |
| `module_task_dual_ownership` | [module 이 «자기» `Project_Task` 를 가질 때의 운영 규칙](module_task_dual_ownership/walkthrough.md)<!--r169439783479--> | 2026-09-02 |
| `module_task_head_table` | [생성물 머리글 표 선언](module_task_head_table/walkthrough.md)<!--r955087399316--> | 2026-09-10 |
| `monitoring_category_d` | [감시 층 설계의 범주 표에 범주 `D` 를 올린다](monitoring_category_d/walkthrough.md)<!--r933884974013--> | 2026-10-15 |
| `monitoring_design_cleanup_q442_q440` | [감시 설계 뒷정리(대기열 `Q-442` · `Q-440`)](monitoring_design_cleanup_q442_q440/walkthrough.md)<!--r305868868152--> | 2026-11-15 |
| `monitoring_small_three_w12` | [감시 설계 작은 셋(묶음 `W12`)](monitoring_small_three_w12/walkthrough.md)<!--r358881823189--> | 2026-11-13 |
| `multi_anchor_rule` | [다중 닻과 접기](multi_anchor_rule/walkthrough.md)<!--r308167603464--> | 2026-09-04 |
| `multi_session_coordination` | [사람 · 조정자(조정자 AI 세션) · 작업자(작업자 AI 세션) 다중 세션 작업 방식](multi_session_coordination/walkthrough.md)<!--r128612118910--> | 2026-10-29 |
| `multilingual_catalog_base` | [표시 언어의 바탕(Q-509 구현 묶음 2-1)](multilingual_catalog_base/walkthrough.md)<!--r690325845710--> | 2026-11-20 |
| `multilingual_checker_notices` | [검사 지적 · 도구 사이 결합 표지(Q-509 구현 묶음 2-4a)](multilingual_checker_notices/walkthrough.md)<!--r776116874121--> | 2026-11-20 |
| `multilingual_display_lang` | [다국어 지원의 표시 언어(Q-509 묶음 2 · 사슬 층)](multilingual_display_lang/walkthrough.md)<!--r689564371198--> | 2026-11-20 |
| `multilingual_doc_language` | [다국어 지원의 문서 언어(Q-509 묶음 3 · 사슬 층)](multilingual_doc_language/walkthrough.md)<!--r211026637198--> | 2026-11-23 |
| `multilingual_english_help` | [도구 도움말과 영어 사전 마무리(Q-509 구현 묶음 2-5)](multilingual_english_help/walkthrough.md)<!--r677775857905--> | 2026-11-21 |
| `multilingual_hook_notices` | [hook 의 알림 · 다시 찾는 표지(Q-509 구현 묶음 2-3a)](multilingual_hook_notices/walkthrough.md)<!--r655397110772--> | 2026-11-20 |
| `multilingual_installer_language` | [설치 안내의 언어(Q-509 구현 묶음 2-2)](multilingual_installer_language/walkthrough.md)<!--r372618558837--> | 2026-11-20 |
| `multilingual_notices_records` | [알림과 기록의 문서 언어(Q-509 구현 묶음 3-3)](multilingual_notices_records/walkthrough.md)<!--r306734893215--> | 2026-11-23 |
| `multilingual_pre_public` | [다국어 지원의 공개 전 몫(Q-509 묶음 1)](multilingual_pre_public/walkthrough.md)<!--r505030756244--> | 2026-11-20 |
| `multilingual_seed_language` | [심는 도구와 skill 의 문서 언어(Q-509 구현 묶음 3-2)](multilingual_seed_language/walkthrough.md)<!--r257388897872--> | 2026-11-23 |
| `multilingual_structural_words` | [문서 언어의 바탕(Q-509 구현 묶음 3-1)](multilingual_structural_words/walkthrough.md)<!--r814088765990--> | 2026-11-23 |
| `multilingual_surface_notices` | [표면 검사기 · 답변 측정의 알림(Q-509 구현 묶음 2-4b)](multilingual_surface_notices/walkthrough.md)<!--r588542967270--> | 2026-11-21 |
| `multilingual_tool_notices` | [장부 · 생성기 · 도구의 화면 알림(Q-509 구현 묶음 2-3b)](multilingual_tool_notices/walkthrough.md)<!--r276915383342--> | 2026-11-20 |
| `naming_rule_and_rename` | [이름 규칙 확정과 개명](naming_rule_and_rename/walkthrough.md)<!--r389253167992--> | 2026-09-03 |
| `narrow_start_spec` | [규격이 없어 42자리가 같은 곳을 잘못 가리켰다](narrow_start_spec/walkthrough.md)<!--r907149699243--> | 2026-08-30 |
| `new_alarm_checks_w10` | [새로 알리는 검사 둘(묶음 `W10`)](new_alarm_checks_w10/walkthrough.md)<!--r918697266726--> | 2026-11-13 |
| `new_feature_phase_layout` | [신규 기능의 «사슬을 세우는 Phase» 를 짜는 법](new_feature_phase_layout/walkthrough.md)<!--r849286827581--> | 2026-09-25 |
| `new_repo_settings` | [새 장치·새 project 의 설정과 Tag](new_repo_settings/walkthrough.md)<!--r923299276981--> | 2026-09-14 |
| `non_chain_042_split` | [체계 `042_non_chain.md` 나누기](non_chain_042_split/walkthrough.md)<!--r611782522691--> | 2026-11-26 |
| `number_ledger_w20` | [사슬 안 번호의 발급 장부(묶음 `W20`)](number_ledger_w20/walkthrough.md)<!--r460047190069--> | 2026-11-14 |
| `oc0016_requirements` | [[OC-0016] 이 받을 요구를 세운다](oc0016_requirements/walkthrough.md)<!--r737412044563--> | 2026-09-02 |
| `ocd_and_id_scheme` | [ID 체계 정비와 `OCD` 보강](ocd_and_id_scheme/walkthrough.md)<!--r742006396062--> | 2026-08-09 |
| `ocd_answer_readability` | [OC-0010 신설](ocd_answer_readability/walkthrough.md)<!--r688802114715--> | 2026-08-23 |
| `ocd_chain_checks` | [`OCD` 축의 사슬 검사](ocd_chain_checks/walkthrough.md)<!--r777515044092--> | 2026-08-26 |
| `ocd_introduction` | [`OCD` 를 열고 사슬 꼭대기를 올린다](ocd_introduction/walkthrough.md)<!--r323216576290--> | 2026-08-09 |
| `ocd_scenario_form` | [`OCD` 시나리오에서 표를 걷었다](ocd_scenario_form/walkthrough.md)<!--r851715434699--> | 2026-08-28 |
| `ocd_scenario_item_rollout` | [시나리오 «항목» 규격 잇기 — 경위](ocd_scenario_item_rollout/walkthrough.md)<!--r729263319416--> | 2026-09-05 |
| `ocd_scope_and_mapping` | [`OCD` 범위 절 이동과 요구 20건 잇기](ocd_scope_and_mapping/walkthrough.md)<!--r296950231815--> | 2026-08-23 |
| `ocd_split` | [운용 개념 `OCD` 를 짝 폴더의 조각으로 나눈다](ocd_split/walkthrough.md)<!--r850828539669--> | 2026-11-17 |
| `old_open_units_cleanup` | [옛 열린 단위 정리](old_open_units_cleanup/walkthrough.md)<!--r480113301095--> | 2026-11-27 |
| `out_of_definition_words` | [Q-521 구조 낱말 정의 밖 낱말을 문서 언어로](out_of_definition_words/walkthrough.md)<!--r116553522273--> | 2026-11-23 |
| `output_style_tool_recall` | [계획대로 되지 않은 것 — 도구 환기를 매 턴 자리로](output_style_tool_recall/walkthrough.md)<!--r432331322910--> | 2026-09-18 |
| `parallel_bundle_progress_row` | [Q-528 병렬 묶음의 «진행 중» 표시](parallel_bundle_progress_row/walkthrough.md)<!--r291816521478--> | 2026-11-25 |
| `parallel_bundles_w19` | [예정 항목의 병렬 실행(묶음 `W19`)](parallel_bundles_w19/walkthrough.md)<!--r156112405095--> | 2026-11-14 |
| `parallel_scheduling_w21` | [여러 묶음을 의존으로 짜서 함께 돌리고, 부딪힘은 등급으로 푼다(묶음 `W21`)](parallel_scheduling_w21/walkthrough.md)<!--r108288449855--> | 2026-11-14 |
| `partial_freshness` | [「부분 신선」에 이름을 세운다](partial_freshness/walkthrough.md)<!--r167491509705--> | 2026-08-14 |
| `phase_number_issue` | [새 Phase 번호를 도구가 답하게 한다](phase_number_issue/walkthrough.md)<!--r378669120914--> | 2026-09-25 |
| `phase_plan_link` | [계획대로 되지 않은 것 — Phase 를 그 Feature 계획서가 가리키게 한다](phase_plan_link/walkthrough.md)<!--r461447569420--> | 2026-09-26 |
| `phase_status_backlog` | [끝난 Phase 열여덟](phase_status_backlog/walkthrough.md)<!--r100617509726--> | 2026-08-26 |
| `phase_upstream_link` | [닫으려던 근거가 거짓이었다](phase_upstream_link/walkthrough.md)<!--r105457846145--> | 2026-08-30 |
| `pilot_agent_verification` | [pilot-agent 스킬 검증 결과 보고서](pilot_agent_verification/walkthrough.md)<!--r995146790173--> | 2026-06-14 |
| `placement_criterion` | [배치 판별을 «유형» 에서 «산출물» 로 옮긴다](placement_criterion/walkthrough.md)<!--r420065699229--> | 2026-08-02 |
| `placement_judgment_gaps` | [「자리 판정」 규칙이 신규 기능을 다루게 한다](placement_judgment_gaps/walkthrough.md)<!--r917113965683--> | 2026-09-22 |
| `plain_ref_check` | [밖 참조의 «평문형» 을 기계가 짚게 한다 — 결과](plain_ref_check/walkthrough.md)<!--r865220421415--> | 2026-09-12 |
| `plain_section_key_widening` | [평문 절 참조를 갱신형 본문까지 쟀다](plain_section_key_widening/walkthrough.md)<!--r576540220932--> | 2026-08-25 |
| `plan_lines_link_keys_q595_q596` | [Feature 계획서의 빠진 Phase 줄과 문서 여섯의 열쇠 없는 링크 `Q-595` · `Q-596`](plan_lines_link_keys_q595_q596/walkthrough.md)<!--r188312992092--> | 2026-12-12 |
| `plugin_two_line_adoption` | [쉬운 설치 · plugin 두 줄로 채택까지 (묶음 가)](plugin_two_line_adoption/walkthrough.md)<!--r952635811330--> | 2026-12-01 |
| `plugin_two_line_session_round` | [두 줄 채택의 세션 회차](plugin_two_line_session_round/walkthrough.md)<!--r172701555669--> | 2026-12-02 |
| `powershell51_parse_failure` | [Q-523 Windows PowerShell 5.1 에서 설치 스크립트 구문 분해 실패](powershell51_parse_failure/walkthrough.md)<!--r180594896487--> | 2026-11-23 |
| `powershell_help_language` | [Q-520 PowerShell 주석 도움말을 표시 언어로](powershell_help_language/walkthrough.md)<!--r897140872828--> | 2026-11-23 |
| `prefix_ref_retirement` | [접두형 은퇴](prefix_ref_retirement/walkthrough.md)<!--r882629775530--> | 2026-08-22 |
| `principles_template_compression` | [작업 원칙 템플릿 압축](principles_template_compression/walkthrough.md)<!--r970511110931--> | 2026-11-27 |
| `print_config_facts` | [실효 설정 출력에 «저장소 사실» 셋을 잇는다](print_config_facts/walkthrough.md)<!--r924743680334--> | 2026-09-02 |
| `profile_layer_upstream` | [프로필 적용 층을 상위 문서에 역반영](profile_layer_upstream/walkthrough.md)<!--r474697031886--> | 2026-08-02 |
| `profile_shape_exemption` | [CLI 규격 면제를 모양으로](profile_shape_exemption/walkthrough.md)<!--r551316516259--> | 2026-09-02 |
| `project_task_changelog_split` | [`Project_Task` 변경이력 분리](project_task_changelog_split/walkthrough.md)<!--r612103750557--> | 2026-08-08 |
| `project_task_queue_hygiene` | [`Project_Task` §2 예정 표 정리](project_task_queue_hygiene/walkthrough.md)<!--r474081073646--> | 2026-08-09 |
| `project_task_split` | [`Project_Task.md` cap 초과 분할](project_task_split/walkthrough.md)<!--r775007572991--> | 2026-08-08 |
| `public_export_guide_q585_q587` | [공개 내보내기 안내 보완(Q-585 · Q-586 · Q-587)](public_export_guide_q585_q587/walkthrough.md)<!--r129400742242--> | 2026-12-10 |
| `public_release` | [새 public 저장소로 공개한다](public_release/walkthrough.md)<!--r380748053393--> | 2026-12-01 |
| `public_release_v8357` | [공개본 갱신 `v8.357`](public_release_v8357/walkthrough.md)<!--r938130260143--> | 2026-12-19 |
| `quality_req_upstream` | [품질 절에 갇힌 요구 셋에 상위를 잇는다](quality_req_upstream/walkthrough.md)<!--r454983437130--> | 2026-09-02 |
| `question_check_overlap` | [사람 물음과 기계 검사가 겹치나](question_check_overlap/walkthrough.md)<!--r685740255341--> | 2026-08-26 |
| `queue_block_cell_form` | [차단 요소 칸의 값을 셋으로 정했다](queue_block_cell_form/walkthrough.md)<!--r394964442348--> | 2026-08-25 |
| `queue_plain_ref` | [평문 「예정 N」 참조를 닫는다](queue_plain_ref/walkthrough.md)<!--r889325300038--> | 2026-08-26 |
| `queue_purpose_column` | [예정 표의 둘째 칸을 «목적» 으로](queue_purpose_column/walkthrough.md)<!--r197991601473--> | 2026-08-27 |
| `queue_purpose_review` | [목적 칸이 제3자에게 서나](queue_purpose_review/walkthrough.md)<!--r546581847511--> | 2026-08-27 |
| `queue_ref_volatility` | [「예정 N」 지칭의 휘발성](queue_ref_volatility/walkthrough.md)<!--r287741090741--> | 2026-08-26 |
| `queue_reference_integrity` | [예정 항목 참조 정합성](queue_reference_integrity/walkthrough.md)<!--r452982030767--> | 2026-08-14 |
| `queue_tag_anchor` | [대기열 항목에 Tag 닻을 붙였다 (`Q-n`)](queue_tag_anchor/walkthrough.md)<!--r895949552665--> | 2026-08-26 |
| `readme_video_series` | [README 영상 시리즈 목록 · 대기열 후속 넷 등록 · 공개](readme_video_series/walkthrough.md)<!--r280025007313--> | 2026-12-10 |
| `recall_gaps` | [«안 만든 것» 을 만났을 때 먼저 보게 한다 — 경위](recall_gaps/walkthrough.md)<!--r215832105293--> | 2026-09-05 |
| `record_row_key` | [기록 행 추적 열쇠](record_row_key/walkthrough.md)<!--r736974105020--> | 2026-08-22 |
| `record_table_column` | [열 방향 「기록 표」를 잴까](record_table_column/walkthrough.md)<!--r330144527608--> | 2026-08-26 |
| `recurring_queue_renewal` | [되풀이 예정 항목을 회차마다 닫고 새 번호로 잇는다](recurring_queue_renewal/walkthrough.md)<!--r914115083572--> | 2026-09-27 |
| `ref_mark_directive` | [지칭어 검사의 제외 지시](ref_mark_directive/walkthrough.md)<!--r293350604383--> | 2026-09-16 |
| `ref_marks_gap_and_stock` | [어휘 축의 짝을 세우고 남은 재고를 걷었다](ref_marks_gap_and_stock/walkthrough.md)<!--r212800368675--> | 2026-09-11 |
| `ref_marks_per_repo` | [표지 사전을 저장소가 넓히게 한다](ref_marks_per_repo/walkthrough.md)<!--r717878239041--> | 2026-09-02 |
| `ref_reader_misreads` | [절 참조 판독기와 태그 도구가 옳은 표기를 틀리게 읽는 여섯 자리를 고친다 — 결과](ref_reader_misreads/walkthrough.md)<!--r252732197084--> | 2026-09-14 |
| `reform_scope_reversal` | [규정이 바뀌면 «그때» 전면 개편한다](reform_scope_reversal/walkthrough.md)<!--r477808439177--> | 2026-08-19 |
| `register_antigravity_skill` | [최종 결과 보고서: Antigravity 스킬 등록 완료](register_antigravity_skill/walkthrough.md)<!--r389186599788--> | 2026-06-13 |
| `regression_test_requirement` | [회귀 시험을 요구로 올린다](regression_test_requirement/walkthrough.md)<!--r229010749532--> | 2026-08-17 |
| `release_round_20261219_fixes` | [공개 앞 고침 둘째 묶음](release_round_20261219_fixes/walkthrough.md)<!--r780996101422--> | 2026-12-19 |
| `removed_trace_id_citation` | [설계에서 걷힌 추적 ID 를 인용한 제목이 번호를 받게 한다 — 결과](removed_trace_id_citation/walkthrough.md)<!--r833107935191--> | 2026-09-15 |
| `rename_by_document_kind` | [문서 종류에 맞춘 개명](rename_by_document_kind/walkthrough.md)<!--r185468830616--> | 2026-08-16 |
| `rename_mode_absorb` | [`gen_tags --rename` 을 `--sync-refs` 로 흡수해 사람 칸과 기록 행을 지키게 한다 — 결과](rename_mode_absorb/walkthrough.md)<!--r617690113714--> | 2026-09-14 |
| `repo_env_config_w15` | [검사 도구가 저장소마다 다른 실행 환경을 읽는 법(묶음 `W15`)](repo_env_config_w15/walkthrough.md)<!--r405576242251--> | 2026-11-14 |
| `repo_session_entry_q378` | [새 AI 세션이 저장소의 절차와 함정을 만나는 자리(`Q-378`)](repo_session_entry_q378/walkthrough.md)<!--r748284230420--> | 2026-11-13 |
| `repo_session_entry_w16` | [새 세션이 저장소에 들어오는 자리 · 남은 넷(묶음 `W16`)](repo_session_entry_w16/walkthrough.md)<!--r580180511327--> | 2026-11-14 |
| `repo_session_plugin_scope` | [저장소마다 plugin 을 켜는 운영](repo_session_plugin_scope/walkthrough.md)<!--r918747455517--> | 2026-11-11 |
| `requirement_origin_placement` | [신설 경위는 그 문서의 변경이력](requirement_origin_placement/walkthrough.md)<!--r871194615260--> | 2026-08-27 |
| `review_screen_operating_env` | [Q-524 검토 화면 운용 · 요구가 운용 환경 소절을 받는다](review_screen_operating_env/walkthrough.md)<!--r161868640953--> | 2026-11-25 |
| `rm_chain_cleanup` | [감시 층 개편의 사슬 뒷정리(묶음 W3)](rm_chain_cleanup/walkthrough.md)<!--r550003689170--> | 2026-11-12 |
| `roundtrip_contained_divergence` | [왕복이 «이미 담긴 갈림» 을 가르고 기준점을 옮긴다](roundtrip_contained_divergence/walkthrough.md)<!--r973528283961--> | 2026-09-14 |
| `roundtrip_guard_ahead` | [왕복 견줌이 «갈린 것» 과 «앞선 것» 을 가른다](roundtrip_guard_ahead/walkthrough.md)<!--r667580038982--> | 2026-09-11 |
| `rule_monitoring_feature_split` | [감시 층 Feature 분할](rule_monitoring_feature_split/walkthrough.md)<!--r679945860448--> | 2026-08-06 |
| `rule_monitoring_introduction` | [규칙 준수를 기계가 감시하게 한다](rule_monitoring_introduction/walkthrough.md)<!--r958695121968--> | 2026-08-18 |
| `rule_monitoring_plan_narrowing` | [Unit 계획서 좁히기](rule_monitoring_plan_narrowing/walkthrough.md)<!--r261522482137--> | 2026-08-06 |
| `rule_monitoring_unit_dissolution` | [Unit 층을 해체한다](rule_monitoring_unit_dissolution/walkthrough.md)<!--r543739508493--> | 2026-08-18 |
| `rule_round_q441` | [규정 회차 `Q-441`](rule_round_q441/walkthrough.md)<!--r685983754719--> | 2026-11-15 |
| `rule_touchup_q450_q451` | [규칙 손질 `Q-450` + `Q-451`](rule_touchup_q450_q451/walkthrough.md)<!--r902216622927--> | 2026-11-16 |
| `rules_first_and_ref_sync` | [규칙을 먼저 본다 + 프로필 층 절 참조 동기화](rules_first_and_ref_sync/walkthrough.md)<!--r460399746412--> | 2026-08-19 |
| `running_section_link_target` | [`Project_Task` §1 행이 «무엇을» 링크하나](running_section_link_target/walkthrough.md)<!--r851344896750--> | 2026-08-16 |
| `running_section_scope` | [`Project_Task` §1 진행 중의 범위](running_section_scope/walkthrough.md)<!--r172848867245--> | 2026-08-16 |
| `s1_candidate_verdict` | [`S1` 첫 후보 판정](s1_candidate_verdict/walkthrough.md)<!--r446967784745--> | 2026-09-02 |
| `s1_removal` | [`S1` 폐기](s1_removal/walkthrough.md)<!--r957446619946--> | 2026-09-02 |
| `scenario_context_required` | [「어떤 상황인가」 승격](scenario_context_required/walkthrough.md)<!--r210981486459--> | 2026-09-07 |
| `scenario_flow_and_sibling_alias` | [「흐름」 라벨과 형제 루트 별명 — 경위](scenario_flow_and_sibling_alias/walkthrough.md)<!--r663322146803--> | 2026-09-05 |
| `scoring_positive_item` | [아홉 중 여덟을 걸렀다](scoring_positive_item/walkthrough.md)<!--r667456877834--> | 2026-08-28 |
| `scoring_sheet_rebase` | [채점표를 «시험» 으로 옮겼다](scoring_sheet_rebase/walkthrough.md)<!--r267757369284--> | 2026-08-28 |
| `sdd040_down_row_q448` | [설계 `040` 머리글 «하위» 행 `Q-448`](sdd040_down_row_q448/walkthrough.md)<!--r865316672425--> | 2026-11-16 |
| `sdd_alternatives_placement` | [SDD 본문의 「버린 대안」을 옮길까](sdd_alternatives_placement/walkthrough.md)<!--r250938428894--> | 2026-08-26 |
| `sdd_changelog_backfill` | [절반은 «빠진 것» 이 아니라 다른 층에 적혀 있었다](sdd_changelog_backfill/walkthrough.md)<!--r440571186883--> | 2026-08-30 |
| `sdd_code_derived_cells` | [SDD 의 «코드에서 뽑은 칸» 은 코드에 대조해 쓰고, 대조할 수 있는 계약은 시험으로 옮긴다](sdd_code_derived_cells/walkthrough.md)<!--r702547732644--> | 2026-10-14 |
| `sdd_conformance_q439_020` | [감시 층 설계(unit 020) SDD 규정 부합(대기열 `Q-439`)](sdd_conformance_q439_020/walkthrough.md)<!--r166875593661--> | 2026-11-14 |
| `sdd_conformance_q439_030_000` | [스킬 층 설계(unit 030)와 설계 진입 파일(000)을 SDD 규정에 맞게 고쳤다 — `Q-439` 를 닫은 마지막 묶음](sdd_conformance_q439_030_000/walkthrough.md)<!--r110066486756--> | 2026-11-14 |
| `sdd_conformance_q439_040` | [문서 체계 설계(unit 040)의 SDD 규정 부합(`Q-439` 셋째 시범)](sdd_conformance_q439_040/walkthrough.md)<!--r816817590133--> | 2026-11-14 |
| `sdd_conformance_q439_050_010` | [Tag 도구 · 배포 설계(unit 050 · 010)의 SDD 규정 부합(`Q-439` 셋째 시범)](sdd_conformance_q439_050_010/walkthrough.md)<!--r980311864617--> | 2026-11-14 |
| `sdd_decomposition` | [SDD 분해](sdd_decomposition/walkthrough.md)<!--r554423333453--> | 2026-07-30 |
| `sdd_deploy_split` | [배포 설계 `010_SDD_deploy` 를 짝 폴더의 조각으로 나눈다](sdd_deploy_split/walkthrough.md)<!--r148344382419--> | 2026-10-29 |
| `sdd_design_principles` | [설계 원칙 둘을 세운다 (Phase-1)](sdd_design_principles/walkthrough.md)<!--r637689442589--> | 2026-08-09 |
| `sdd_ds_tt_split` | [설계 둘(SDD_DS · SDD_tag_tool)을 «폴더가 된 문서» 로 나눈다](sdd_ds_tt_split/walkthrough.md)<!--r671011575267--> | 2026-10-21 |
| `sdd_form_checks` | [SDD 양식 검사의 빈자리를 메운다](sdd_form_checks/walkthrough.md)<!--r209493717639--> | 2026-08-26 |
| `sdd_head_sentence_q478` | [규범형 머리 문장에 코드 이름 · 수를 박지 않는다](sdd_head_sentence_q478/walkthrough.md)<!--r278034344276--> | 2026-11-19 |
| `sdd_normative_restructure` | [SDD 를 규범만 담게 재구성한다](sdd_normative_restructure/walkthrough.md)<!--r370411939454--> | 2026-11-04 |
| `sdd_pilot_feedback` | [`triangle_game` 시범의 되먹임을 규격에 들인다](sdd_pilot_feedback/walkthrough.md)<!--r303804235085--> | 2026-11-04 |
| `sdd_pilot_feedback_round2` | [시범 되먹임 2차를 규격에 들인다](sdd_pilot_feedback_round2/walkthrough.md)<!--r218180954608--> | 2026-11-04 |
| `sdd_pilot_feedback_round3` | [시범 되먹임 3차를 규격에 들인다](sdd_pilot_feedback_round3/walkthrough.md)<!--r123435224887--> | 2026-11-05 |
| `sdd_pilot_feedback_round4` | [시범 되먹임 4차를 규격에 들인다](sdd_pilot_feedback_round4/walkthrough.md)<!--r636715843072--> | 2026-11-07 |
| `sdd_readability_cells` | [SDD 규격에 «해당할 때만 쓰는 칸» 셋을 더한다](sdd_readability_cells/walkthrough.md)<!--r503404852705--> | 2026-10-14 |
| `sdd_redundancy_020_back` | [감시 설계 `020` 뒤쪽의 어긋남 · F 표지 · 규칙 줄 이름 · 되풀이 표 열](sdd_redundancy_020_back/walkthrough.md)<!--r792664801536--> | 2026-11-19 |
| `sdd_redundancy_030` | [스킬 설계(unit `030`)의 어긋남 · 꼴 · 규칙 줄 이름 · 코드 되풀이 표를 고친다](sdd_redundancy_030/walkthrough.md)<!--r152130818791--> | 2026-11-19 |
| `sdd_redundancy_040_050` | [문서 체계 · Tag 도구 설계의 코드 되풀이 · 어긋남 · 꼴을 맞춘다(unit `040` · `050`)](sdd_redundancy_040_050/walkthrough.md)<!--r819178896403--> | 2026-11-19 |
| `sdd_redundancy_unit_000_010` | [설계 코드 되풀이 손질 · unit `000` · `010`](sdd_redundancy_unit_000_010/walkthrough.md)<!--r591161136647--> | 2026-11-19 |
| `sdd_remainder_q489` | [SDD 잔여 한 묶음(`Q-489`)](sdd_remainder_q489/walkthrough.md)<!--r622060593657--> | 2026-11-19 |
| `sdd_requirement_restatement_q556` | [`SDD` 가 요구 문장을 다시 적지 않고 요구 ID 로 가리킨다 `Q-556`](sdd_requirement_restatement_q556/walkthrough.md)<!--r772771375344--> | 2026-12-04 |
| `sdd_rule_monitoring_split` | [감시 층 SDD 정리·분할](sdd_rule_monitoring_split/walkthrough.md)<!--r996738934672--> | 2026-08-07 |
| `sdd_spec_questions_w11` | [설계 규격 물음 넷(묶음 `W11`)](sdd_spec_questions_w11/walkthrough.md)<!--r277770916302--> | 2026-11-13 |
| `sdd_trim_020_front` | [감시 설계 앞쪽(진입 · 갈래 · 개요 · hook)의 어긋남 · 꼴 · 코드 되풀이 걷기](sdd_trim_020_front/walkthrough.md)<!--r116754204487--> | 2026-11-19 |
| `sdd_unit_placement` | [`SDD` 층 기준을 «`Unit`» 으로 옮겼다](sdd_unit_placement/walkthrough.md)<!--r889375625898--> | 2026-09-02 |
| `section3_followup` | [§3 재번호의 파급 정리](section3_followup/walkthrough.md)<!--r367906119264--> | 2026-08-19 |
| `section3_renumber` | [체계 §4 절 번호를 V-model 순서로](section3_renumber/walkthrough.md)<!--r385479704874--> | 2026-08-19 |
| `section_count_check` | [구간 색인의 「항목 수」를 기계가 대조한다](section_count_check/walkthrough.md)<!--r153801566663--> | 2026-08-26 |
| `section_number_uniqueness` | [아무도 안 가리킨 절이 겹친다](section_number_uniqueness/walkthrough.md)<!--r744670587007--> | 2026-08-30 |
| `section_ref_alerts` | [문서의 평문 절 참조를 알리고, 쓰는 순간 되먹이게 만든다 — 결과](section_ref_alerts/walkthrough.md)<!--r460391064645--> | 2026-09-13 |
| `section_ref_correction` | [숨은번호 없는 절 참조와 규격 조각의 뜻 어긋남을 맥락을 읽고 바로잡는다 — 결과](section_ref_correction/walkthrough.md)<!--r619071600243--> | 2026-09-13 |
| `section_ref_recurrence` | [절이 이사해도 참조가 조용히 틀리지 않게 한다 — 결과](section_ref_recurrence/walkthrough.md)<!--r206632758990--> | 2026-09-13 |
| `seed_category_table_q560` | [seed 도구가 분류표 절을 심는다 `Q-560`](seed_category_table_q560/walkthrough.md)<!--r789180406092--> | 2026-12-10 |
| `seed_output_check` | [seed 산출물 규격 검사](seed_output_check/walkthrough.md)<!--r122654047377--> | 2026-09-06 |
| `seed_warning_baseline_q589` | [skill 길로 들인 project 에 경고 기준선이 서지 않아 `hook H8` 이 늘 조용하다 `Q-589`](seed_warning_baseline_q589/walkthrough.md)<!--r409990269112--> | 2026-12-11 |
| `self_defined_in_list` | [목록 항목의 「그 자리 정의」를 예외로 받는다](self_defined_in_list/walkthrough.md)<!--r475604036336--> | 2026-09-02 |
| `semantic_drift_residue` | [뜻 어긋남 분석에서 «읽어서 판정할» 넷을 닫는다 — 결과](semantic_drift_residue/walkthrough.md)<!--r377822185255--> | 2026-09-14 |
| `session_group_handover` | [AI 세션 무리 교대를 `doc-coordinate` 에 담는다](session_group_handover/walkthrough.md)<!--r657037715959--> | 2026-10-31 |
| `short_form_trace_id_q563` | [줄임꼴 추적 ID 의 뒤쪽 번호(Q-563)](short_form_trace_id_q563/walkthrough.md)<!--r495419968975--> | 2026-12-04 |
| `skeleton_result_pointer` | [골격 완료 보고의 «주소» 를 고쳤다](skeleton_result_pointer/walkthrough.md)<!--r494013555461--> | 2026-08-25 |
| `skeleton_walkthrough_check` | [골격 완료 보고를 잴 것인가](skeleton_walkthrough_check/walkthrough.md)<!--r935111442651--> | 2026-08-23 |
| `skill_desc_budget_q582` | [skill 설명이 Claude Code 의 skill 목록 예산에 잘리지 않게 줄인다 `Q-582`](skill_desc_budget_q582/walkthrough.md)<!--r593554450447--> | 2026-12-11 |
| `skill_layer_fill` | [스킬 층 설계 채우기](skill_layer_fill/walkthrough.md)<!--r163712675239--> | 2026-08-14 |
| `skill_md_anchor_exclusion` | [`SKILL.md` 를 닻 대상에서 빼고 배포했다](skill_md_anchor_exclusion/walkthrough.md)<!--r102346105670--> | 2026-08-23 |
| `skill_ref_hidden_key` | [열쇠를 숨은 번호로 뒤집는다](skill_ref_hidden_key/walkthrough.md)<!--r657352265007--> | 2026-08-18 |
| `skill_section_sync` | [`SKILL.md` 의 참조 절 이름을 사전과 맞춘다](skill_section_sync/walkthrough.md)<!--r599550665349--> | 2026-08-18 |
| `skill_spec_retrofit` | [skill 본문 규격 소급](skill_spec_retrofit/walkthrough.md)<!--r537623677388--> | 2026-08-28 |
| `skill_tag_layer` | [skill 을 Tag 층 안으로 들인다](skill_tag_layer/walkthrough.md)<!--r915979491079--> | 2026-09-09 |
| `skill_when_to_call` | [「언제 부르나」 채우기](skill_when_to_call/walkthrough.md)<!--r755058214479--> | 2026-08-29 |
| `skillization` | [문서 체계 절차의 skill 화](skillization/walkthrough.md)<!--r784388288558--> | 2026-07-29 |
| `skills_axis_cleanup` | [`skills/` 축 경고 정리](skills_axis_cleanup/walkthrough.md)<!--r417737377135--> | 2026-08-14 |
| `skills_bundle_q482_q487_q490` | [묶음 (3) skills 설계 · Chain Review(Q-482 · Q-487 · Q-490)](skills_bundle_q482_q487_q490/walkthrough.md)<!--r613244616409--> | 2026-11-19 |
| `small_instruction_boundary` | [«작은 지시» 경계 바로잡기](small_instruction_boundary/walkthrough.md)<!--r972261058090--> | 2026-11-26 |
| `small_instruction_value_slots_q615` | [비워 둔 값 칸 채우기와 작은 지시의 경계 `Q-615`](small_instruction_value_slots_q615/walkthrough.md)<!--r276272369915--> | 2026-12-15 |
| `source_excludes_progress` | [진행 상태를 근거에서 뺀다](source_excludes_progress/walkthrough.md)<!--r318702495743--> | 2026-08-25 |
| `source_key_resolution` | [소스 숨은번호 해소 알림 · 파일 단위 닻 자리](source_key_resolution/walkthrough.md)<!--r954932310576--> | 2026-09-15 |
| `source_ref_false_positives` | [소스 주석의 «숨은번호 없음» 알림에 남은 사례를 갈라 없앤다 — 결과](source_ref_false_positives/walkthrough.md)<!--r423446414874--> | 2026-09-14 |
| `source_ref_guard` | [소스에는 마커를 쓰지 않기로 했다](source_ref_guard/walkthrough.md)<!--r867568268881--> | 2026-08-22 |
| `source_ref_keys` | [소스 주석의 절 참조를 숨은번호로 지키게 한다 — 결과](source_ref_keys/walkthrough.md)<!--r852298860367--> | 2026-09-14 |
| `source_ref_keys_migration` | [소스 주석에 쌓인 절 참조에 숨은번호를 붙인다 — 결과](source_ref_keys_migration/walkthrough.md)<!--r450333885865--> | 2026-09-14 |
| `spec_check_table_stale_rows` | [규격 검사 표의 낡은 행](spec_check_table_stale_rows/walkthrough.md)<!--r136024624962--> | 2026-11-11 |
| `spec_committed_read` | [따르는 저장소가 규격 저장소의 «커밋된 판» 을 읽게 한다](spec_committed_read/walkthrough.md)<!--r893056375369--> | 2026-11-12 |
| `spec_lag_in_code` | [규격 뒤에 기계가 안 따라온 자리 둘](spec_lag_in_code/walkthrough.md)<!--r802693320816--> | 2026-08-26 |
| `spec_ref_drift_repair` | [규격 문서 안에서 흘러간 가리킴을 되돌린다](spec_ref_drift_repair/walkthrough.md)<!--r844627562513--> | 2026-09-19 |
| `spec_repo_link` | [규격 저장소를 «링크로» 잇는다](spec_repo_link/walkthrough.md)<!--r623790629797--> | 2026-09-08 |
| `spec_repo_sdd_normative` | [이 저장소의 설계를 «규범» 만 담게 고친다](spec_repo_sdd_normative/walkthrough.md)<!--r325695450048--> | 2026-11-06 |
| `spec_repo_sdd_normative_rm_top` | [감시 층 · 최상위 설계를 «규범» 만 담게](spec_repo_sdd_normative_rm_top/walkthrough.md)<!--r140527429760--> | 2026-11-11 |
| `spec_text_cleanup_w5` | [흩어진 낡은 문장 · 박제 폴더 스크립트의 정본 자리 · 누적 수명주기 규칙(묶음 `W5`)](spec_text_cleanup_w5/walkthrough.md)<!--r862432306597--> | 2026-11-13 |
| `split_verify_sibling_q508` | [묶음 Q-508 나눈 뒤 확인 도구의 형제 파일 꼴](split_verify_sibling_q508/walkthrough.md)<!--r111536109929--> | 2026-11-20 |
| `src_dirs_per_repo` | [검사 범위를 저장소가 정하게 한다](src_dirs_per_repo/walkthrough.md)<!--r542894215594--> | 2026-09-02 |
| `stage_drift_verdict` | [`Q-195` 판정](stage_drift_verdict/walkthrough.md)<!--r789877787728--> | 2026-09-02 |
| `stale_banner_scope` | [노후 배너의 «범위» 를 한정한다](stale_banner_scope/walkthrough.md)<!--r643500208612--> | 2026-08-02 |
| `stale_cleanup` | [Subagent Review: stale 배포물 정리 누락 이슈](stale_cleanup/walkthrough.md)<!--r568284025858--> | 2026-06-14 |
| `stale_ownership` | [계획대로 되지 않은 것 — STALE 은 근거를 바꾼 변경의 몫이다](stale_ownership/walkthrough.md)<!--r746709061249--> | 2026-09-26 |
| `stale_sweep_2026-09` | [계획대로 되지 않은 것 — STALE 쓸이 첫 회차](stale_sweep_2026-09/walkthrough.md)<!--r324084440560--> | 2026-09-18 |
| `stale_sweep_2026-09_r2` | [계획대로 되지 않은 것 — STALE 쓸이 2회차](stale_sweep_2026-09_r2/walkthrough.md)<!--r926333776728--> | 2026-09-26 |
| `staleness_backlog_sweep` | [신선도 적체 걷기](staleness_backlog_sweep/walkthrough.md)<!--r179418789907--> | 2026-09-16 |
| `staleness_bulk_stamp_q365` | [신선도 «근거 하나로 모아 찍기»(대기열 `Q-365`)](staleness_bulk_stamp_q365/walkthrough.md)<!--r519453327932--> | 2026-11-14 |
| `staleness_dedup` | [신선도 검사기 공유 전환](staleness_dedup/walkthrough.md)<!--r628951341828--> | 2026-08-03 |
| `status_impl_retire` | [`status_impl` 회수](status_impl_retire/walkthrough.md)<!--r970917516123--> | 2026-08-28 |
| `stop_repo_regressions` | [저장소 단위 검사를 Stop 에서도 보게 했다](stop_repo_regressions/walkthrough.md)<!--r506748511373--> | 2026-08-22 |
| `stop_report_after_surface_q455` | [멈춤 보고는 표면 검토 «뒤» `Q-455`](stop_report_after_surface_q455/walkthrough.md)<!--r129779941883--> | 2026-11-17 |
| `subtree_anchor_conflict` | [합류에서 갈린 «절 닻» — 경위](subtree_anchor_conflict/walkthrough.md)<!--r999895436484--> | 2026-09-05 |
| `subtree_root_checks_q613` | [흡수된 module(subtree)을 독립 루트로 보는 검사 · hook 맞추기 `Q-613`](subtree_root_checks_q613/walkthrough.md)<!--r598384982914--> | 2026-12-15 |
| `subtree_split_fallback` | [계획대로 되지 않은 것 — `subtree split` 대체 경로](subtree_split_fallback/walkthrough.md)<!--r611514891188--> | 2026-09-17 |
| `subtree_split_skip` | [subtree 를 둘 이상 품은 저장소에서 split 을 부르지 않는다](subtree_split_skip/walkthrough.md)<!--r757766502670--> | 2026-10-30 |
| `summary_rows_stale` | [요약 자리 넷을 실물에 맞춘다](summary_rows_stale/walkthrough.md)<!--r958340960889--> | 2026-08-24 |
| `surface_answer_keep_w13` | [위반만 찾은 회차의 원문 · «언제 없는 현재» 한 줄(묶음 `W13`)](surface_answer_keep_w13/walkthrough.md)<!--r583292119395--> | 2026-11-13 |
| `surface_budget_q445` | [표면 검토 시간 예산 `Q-445`](surface_budget_q445/walkthrough.md)<!--r538644127304--> | 2026-11-16 |
| `surface_c2_old_lines_q578` | [표면 검토 `C2` 가 묶음이 손대지 않은 사슬 문서의 옛 줄을 거듭 짚는다 `Q-578`](surface_c2_old_lines_q578/walkthrough.md)<!--r392443836474--> | 2026-12-11 |
| `surface_c2_target` | [표면 항목 `C2` 의 물음을 다시 세운다](surface_c2_target/walkthrough.md)<!--r227965190663--> | 2026-08-28 |
| `surface_check_retire_q600` | [표면 검토 끄기 또는 줄이기 `Q-600`](surface_check_retire_q600/walkthrough.md)<!--r359375859445--> | 2026-12-12 |
| `surface_common_rows_close_q602` | [실행하지 않는 공통 규칙 행 `Q-602` · `Q-603` 을 대기열에서 걷는다](surface_common_rows_close_q602/walkthrough.md)<!--r768141918812--> | 2026-12-14 |
| `surface_cycle_key_reminder` | [주기 검토 값을 `.doccheck.json` 열쇠에 두고 hook 이 «주기 회차 차례» 를 알리게 한다](surface_cycle_key_reminder/walkthrough.md)<!--r127762897624--> | 2026-12-14 |
| `surface_direct_cmd` | [턴 안에서 부른 표면 검토가 검토자 없이 건너뛴다(묶음 `W4-0`)](surface_direct_cmd/walkthrough.md)<!--r345365413333--> | 2026-11-12 |
| `surface_evidence_gap` | [표면 검사의 대조 두 층을 조였다](surface_evidence_gap/walkthrough.md)<!--r554187979791--> | 2026-08-26 |
| `surface_finding_log` | [표면 검사의 지적을 요약층으로](surface_finding_log/walkthrough.md)<!--r823104847679--> | 2026-08-27 |
| `surface_fold_display` | [결과를 절로 접어 보인다](surface_fold_display/walkthrough.md)<!--r685295749754--> | 2026-08-28 |
| `surface_label_truth` | [화면 라벨을 뜻에 맞췄다](surface_label_truth/walkthrough.md)<!--r161806919866--> | 2026-08-28 |
| `surface_log_append` | [표면 로그 append 전환](surface_log_append/walkthrough.md)<!--r748367722694--> | 2026-09-01 |
| `surface_log_judged_doc` | [로그가 «판정한 문서» 를 적게 했다](surface_log_judged_doc/walkthrough.md)<!--r422745128954--> | 2026-08-26 |
| `surface_material_gaps` | [후보 재료 둘을 넓혔다](surface_material_gaps/walkthrough.md)<!--r931493436298--> | 2026-08-26 |
| `surface_measure_material` | [표면 후보 재료의 빈자리 둘](surface_measure_material/walkthrough.md)<!--r996240543481--> | 2026-08-26 |
| `surface_parallel_w18` | [표면 검토를 흩어 빠르게 · 기본 제한(묶음 `W18`)](surface_parallel_w18/walkthrough.md)<!--r467366051385--> | 2026-11-14 |
| `surface_quota_429_q604` | [표면 검토자의 429 가르기 · 사람 알림 · 병렬 줄이기 `Q-604`](surface_quota_429_q604/walkthrough.md)<!--r391411783691--> | 2026-12-12 |
| `surface_repeat_verdict` | [되풀이 「후보 밖·Yes」를 어떻게 할까](surface_repeat_verdict/walkthrough.md)<!--r539641987866--> | 2026-08-26 |
| `surface_reproducibility` | [표면 검사의 흔들림은 «외부 모델» 이다](surface_reproducibility/walkthrough.md)<!--r665588908215--> | 2026-08-28 |
| `surface_review_per_repo_q602` | [주기 검토(`Q-602`)와 재판정(`Q-603`)을 저장소별 예정 행으로 나눈다](surface_review_per_repo_q602/walkthrough.md)<!--r832376842414--> | 2026-12-14 |
| `surface_review_refit` | [표면 검토를 재정비한다](surface_review_refit/walkthrough.md)<!--r368499344729--> | 2026-11-11 |
| `surface_review_timeout` | [사슬 문서의 표면 검토가 시간 초과로 건너뛰지 않게 한다 — 결과](surface_review_timeout/walkthrough.md)<!--r915952297444--> | 2026-09-13 |
| `surface_reviewing_marker_pileup` | [표면 검토 «검토 중» 표지 쌓임](surface_reviewing_marker_pileup/walkthrough.md)<!--r329132423464--> | 2026-11-27 |
| `surface_s1_precision` | [`S1` 정밀도 재측정](surface_s1_precision/walkthrough.md)<!--r264292699450--> | 2026-09-01 |
| `surface_section_grain` | [절 단위 «판정» 은 기각했다](surface_section_grain/walkthrough.md)<!--r508640090059--> | 2026-08-28 |
| `surface_settled_sections` | [표면 검사의 되풀이와 후보 없는 항목](surface_settled_sections/walkthrough.md)<!--r442595072704--> | 2026-08-27 |
| `surface_state_lock_q456` | [표면 검토 상태 잠금의 Windows 경합 `Q-456`](surface_state_lock_q456/walkthrough.md)<!--r879065789388--> | 2026-11-17 |
| `surface_sweep_after_body` | [본문 전달 뒤 첫 전수의 지적 가르기](surface_sweep_after_body/walkthrough.md)<!--r870701817974--> | 2026-09-01 |
| `surface_sweep_q601` | [결과 — 표면 검토 처음 정리(`Q-601` 의 `ai_agent_skills` 몫)](surface_sweep_q601/walkthrough.md)<!--r477174146191--> | 2026-12-13 |
| `surface_sweep_q601_close` | [표면 검토 처음 정리(`Q-601`)를 닫고 subtree 루트 어긋남을 대기열에 올린다](surface_sweep_q601_close/walkthrough.md)<!--r932206810570--> | 2026-12-14 |
| `surface_value_remeasure_q599` | [표면 검토 효용 재측정 `Q-599`](surface_value_remeasure_q599/walkthrough.md)<!--r116693382294--> | 2026-12-12 |
| `sweep_leftover_words_q545` | [스윕 밖에 남은 옛 말 둘을 고친다 `Q-545`](sweep_leftover_words_q545/walkthrough.md)<!--r460796899757--> | 2026-12-03 |
| `sync_refs_edit_order` | [참조 맞추기가 한 줄의 고침 여럿을 «위치 순서» 로 적용하게 한다](sync_refs_edit_order/walkthrough.md)<!--r638380600730--> | 2026-10-23 |
| `sync_refs_scope_q565` | [참조 맞추기의 범위 `Q-565`](sync_refs_scope_q565/walkthrough.md)<!--r997705376123--> | 2026-12-05 |
| `syrs_011_split` | [SyRS `011_compliance_watch` 나누기](syrs_011_split/walkthrough.md)<!--r523664163663--> | 2026-11-26 |
| `syrs_changelog_split` | [`SyRS` 변경이력 분리](syrs_changelog_split/walkthrough.md)<!--r243325201963--> | 2026-08-08 |
| `syrs_design_words_q605` | [`SyRS` 요구 · 검증 칸의 «설계 낱말» 가르기 `Q-605`](syrs_design_words_q605/walkthrough.md)<!--r292172000046--> | 2026-12-13 |
| `syrs_flat_form_and_template_sync` | [`SyRS` 평면 형식 고정과 작성예시 정비](syrs_flat_form_and_template_sync/walkthrough.md)<!--r666715996646--> | 2026-09-11 |
| `syrs_item_sections` | [`SyRS` 요구를 «소제목 절» 로 옮긴다](syrs_item_sections/walkthrough.md)<!--r580353892280--> | 2026-09-09 |
| `syrs_layer_leak` | [요구 §1.1 의 하위층 참조를 걷는다](syrs_layer_leak/walkthrough.md)<!--r545047633186--> | 2026-09-03 |
| `syrs_means_and_verification` | [요구에서 «수단» 을 걷고 검증을 시험에 잇는다](syrs_means_and_verification/walkthrough.md)<!--r625579830458--> | 2026-09-10 |
| `syrs_observation_move` | [`SyRS` 요구 행의 «그때의 사실» — 경위](syrs_observation_move/walkthrough.md)<!--r322060879838--> | 2026-09-05 |
| `syrs_rationale_extract` | [`SyRS` 본문의 «판단 경위» 를 걷었다](syrs_rationale_extract/walkthrough.md)<!--r332896180787--> | 2026-08-26 |
| `syrs_split` | [SyRS 를 «폴더가 된 문서» 로 나눈다](syrs_split/walkthrough.md)<!--r564146302396--> | 2026-10-22 |
| `syrs_trigger_ssot` | [여섯 번 울린 종을 아무도 못 들었다](syrs_trigger_ssot/walkthrough.md)<!--r221122372840--> | 2026-08-30 |
| `system_internals_split_q517` | [개발자용 안내서 나누기(Q-517)](system_internals_split_q517/walkthrough.md)<!--r660217885295--> | 2026-11-20 |
| `table_pipe_repeat` | [`검사 W1` 이 원인을 말하게 한다 (301차)](table_pipe_repeat/walkthrough.md)<!--r409229800197--> | 2026-08-26 |
| `tag_alias_bulk` | [`SDD` 정합 + 체계 절 별명 51개](tag_alias_bulk/walkthrough.md)<!--r769471935945--> | 2026-08-18 |
| `tag_alias_derivation` | [별명을 «사전에서만» 파생시킨다](tag_alias_derivation/walkthrough.md)<!--r184424068495--> | 2026-09-09 |
| `tag_alias_model` | [Tag 별명 모델 개편](tag_alias_model/walkthrough.md)<!--r906416054643--> | 2026-08-21 |
| `tag_check_axis` | [`검사 D15` 의 축을 촘촘히 한다](tag_check_axis/walkthrough.md)<!--r605033121064--> | 2026-08-21 |
| `tag_context_lookup` | [번호 하나로 절을 여는 조회 모드](tag_context_lookup/walkthrough.md)<!--r656608979498--> | 2026-09-30 |
| `tag_cross_repo_reference` | [저장소 밖 Tag 참조를 2층으로 푼다 — 경위](tag_cross_repo_reference/walkthrough.md)<!--r999322966761--> | 2026-09-04 |
| `tag_design_code_sync` | [Tag 설계를 코드에 맞추고 사슬을 잇는다](tag_design_code_sync/walkthrough.md)<!--r488171502475--> | 2026-08-23 |
| `tag_dictionary_scope` | [Tag 사전이 여럿일 수 있다](tag_dictionary_scope/walkthrough.md)<!--r265828392349--> | 2026-08-18 |
| `tag_directive_layer` | [기계 지시층 신설](tag_directive_layer/walkthrough.md)<!--r481132755478--> | 2026-08-22 |
| `tag_directive_scope_impl` | [기계 지시 적용 범위 시행](tag_directive_scope_impl/walkthrough.md)<!--r366429586384--> | 2026-09-03 |
| `tag_directive_scope_rule` | [기계 지시의 적용 범위 규칙안](tag_directive_scope_rule/walkthrough.md)<!--r599834143700--> | 2026-09-03 |
| `tag_id_index` | [추적 ID 를 사전에 담는다](tag_id_index/walkthrough.md)<!--r899041879730--> | 2026-08-18 |
| `tag_identifiers` | [절을 «이름» 으로 가리킨다](tag_identifiers/walkthrough.md)<!--r682681900397--> | 2026-08-18 |
| `tag_link_residue` | [링크 안 Tag 의 «남은 몫»](tag_link_residue/walkthrough.md)<!--r406501425319--> | 2026-08-22 |
| `tag_nest_prevention` | [중첩형을 «만드는» 쪽을 막았다](tag_nest_prevention/walkthrough.md)<!--r732999639198--> | 2026-08-23 |
| `tag_notation_by_position` | [표기의 개수가 아니라 «자리» 를 규격으로 삼았다](tag_notation_by_position/walkthrough.md)<!--r209713855481--> | 2026-08-22 |
| `tag_path_rule` | [Tag 경로 규칙 재편](tag_path_rule/walkthrough.md)<!--r712809825131--> | 2026-08-22 |
| `tag_peek_sibling_plugin` | [Q-522 tag-peek 형제 plugin](tag_peek_sibling_plugin/walkthrough.md)<!--r143019131306--> | 2026-11-24 |
| `tag_peek_single_source` | [Q-525 Tag Peek 원본을 이 저장소 하나로](tag_peek_single_source/walkthrough.md)<!--r349166190150--> | 2026-11-26 |
| `tag_regex_path_blind` | [Tag 정규식 경로형 대응](tag_regex_path_blind/walkthrough.md)<!--r819789941618--> | 2026-08-22 |
| `tag_skip_marking` | [남은 28건에 제외 표시](tag_skip_marking/walkthrough.md)<!--r723841559817--> | 2026-08-22 |
| `tag_skip_retraction` | [기계 지시의 옛 이름 `tag:skip` 회수](tag_skip_retraction/walkthrough.md)<!--r435711442356--> | 2026-09-03 |
| `tag_step_wording_q619_q620` | [«Tag 사전» 단계 뒷정리 `Q-619` · `Q-620`](tag_step_wording_q619_q620/walkthrough.md)<!--r851652127116--> | 2026-12-16 |
| `task_item_length_metric` | [`검사 W8` 항목 길이 계측](task_item_length_metric/walkthrough.md)<!--r476011999261--> | 2026-08-15 |
| `task_staleness_check` | [진행 중 항목의 경과 일수](task_staleness_check/walkthrough.md)<!--r905003033854--> | 2026-08-30 |
| `term_ff_landing_q511` | [fast-forward 와 들이기 표기(`Q-511`)](term_ff_landing_q511/walkthrough.md)<!--r814351541712--> | 2026-11-20 |
| `terminology_notation` | [뜻이 갈라지는 말은 영어 그대로 쓴다 — 작업 원칙 승격 계획](terminology_notation/walkthrough.md)<!--r411634284274--> | 2026-08-25 |
| `test_comment_section_refs` | [시험 파일 주석의 절 참조 알림](test_comment_section_refs/walkthrough.md)<!--r187751552885--> | 2026-09-15 |
| `test_feature_axis` | [죽어 있던 검사를 찾았다](test_feature_axis/walkthrough.md)<!--r296968019780--> | 2026-08-28 |
| `test_runner_of_record` | [정본 실행기를 실물에 맞췄다](test_runner_of_record/walkthrough.md)<!--r593827407642--> | 2026-08-25 |
| `tg_chain_entry_rename` | [`triangle_game` 사슬 진입점 개명](tg_chain_entry_rename/walkthrough.md)<!--r498327510185--> | 2026-09-07 |
| `third_party_readability` | [「제3자가 읽고 파악하게」를 문서 일반 규칙으로 — 경위](third_party_readability/walkthrough.md)<!--r279014996370--> | 2026-09-05 |
| `time_free_quota_test_q626` | [시각에 기대는 시험을 시각과 무관하게 `Q-626`](time_free_quota_test_q626/walkthrough.md)<!--r623313333542--> | 2026-12-17 |
| `time_wording_scope` | [시점 낱말을 어디까지 고치나](time_wording_scope/walkthrough.md)<!--r302558217588--> | 2026-09-02 |
| `tool_parser_fixes_q452_q453` | [도구 결함 묶음(대기열 `Q-452` · `Q-453`)](tool_parser_fixes_q452_q453/walkthrough.md)<!--r583493771503--> | 2026-11-16 |
| `toolchain_portability` | [다른 장치·새 작업공간에서 도구와 skill 을 그대로 쓴다](toolchain_portability/walkthrough.md)<!--r801604968102--> | 2026-08-29 |
| `toolform_chain_top` | [사슬 꼭대기를 «채택 범위» 가 정하게 했다](toolform_chain_top/walkthrough.md)<!--r751456658772--> | 2026-08-23 |
| `trace_id_anchor_alias` | [추적 ID 별명과 항목 닻 규격화](trace_id_anchor_alias/walkthrough.md)<!--r395519899682--> | 2026-09-11 |
| `trace_id_anchor_check` | [추적 ID 정의처 닻 누락 감시](trace_id_anchor_check/walkthrough.md)<!--r515346688102--> | 2026-09-15 |
| `traceability_declaration` | [이행표를 `Traceability.md` 로 옮겼다](traceability_declaration/walkthrough.md)<!--r858737721052--> | 2026-08-28 |
| `traceability_judgement` | [사슬 집계의 판단 구역](traceability_judgement/walkthrough.md)<!--r871636256653--> | 2026-08-28 |
| `traceability_sheet` | [층을 가로지르는 사슬 집계](traceability_sheet/walkthrough.md)<!--r734612373657--> | 2026-08-28 |
| `tracking_id_anchors` | [추적 ID 에 닻을 심고 작업 원칙을 `WP` 계열로](tracking_id_anchors/walkthrough.md)<!--r496938274283--> | 2026-08-19 |
| `type_attachment` | [새 `type` 부착](type_attachment/walkthrough.md)<!--r600334636394--> | 2026-08-16 |
| `type_moc_template` | [진입점·짝 문서의 `type`](type_moc_template/walkthrough.md)<!--r216413810685--> | 2026-08-17 |
| `type_status_enforcement` | [`type`·`status` 규격 이행](type_status_enforcement/walkthrough.md)<!--r926061867421--> | 2026-08-16 |
| `typed_manifest_changelog_split` | [`typed_manifest_design` 변경이력 분리](typed_manifest_changelog_split/walkthrough.md)<!--r343729339556--> | 2026-08-08 |
| `undecided_form_hierarchy` | [「미정」을 적는 형태에 층을 준다](undecided_form_hierarchy/walkthrough.md)<!--r838723266148--> | 2026-08-23 |
| `unit_module_split` | [`Unit`/`module` 축 분리](unit_module_split/walkthrough.md)<!--r336067693492--> | 2026-08-17 |
| `unit_scaffold_and_derive` | [Unit 목록 거두기 · Feature 도구 · `Q-96` 마감](unit_scaffold_and_derive/walkthrough.md)<!--r566028601212--> | 2026-08-29 |
| `unitless_numeral` | [`C2` 재료의 «단위 없는 수치»](unitless_numeral/walkthrough.md)<!--r871811471425--> | 2026-08-26 |
| `unverifiable_task_record` | [«가릴 수 없다» 를 기록했다](unverifiable_task_record/walkthrough.md)<!--r974472341313--> | 2026-08-25 |
| `update_manual` | [구현 계획서: manual.md 문서 내 코드 불일치 수정](update_manual/walkthrough.md)<!--r360176528247--> | 2026-08-25 |
| `v865_consistency_sweep` | [v8.65 파급 보수](v865_consistency_sweep/walkthrough.md)<!--r136670355312--> | 2026-08-16 |
| `validate_exit_code_q479` | [`-Validate` 가 실패를 종료 코드로 낸다](validate_exit_code_q479/walkthrough.md)<!--r875830795591--> | 2026-11-19 |
| `verification_cell_mapping` | [이사하고 두고 온 것](verification_cell_mapping/walkthrough.md)<!--r161496848594--> | 2026-08-30 |
| `version_entry_check` | [판 번호와 변경로그를 맞댄다](version_entry_check/walkthrough.md)<!--r752262232259--> | 2026-08-17 |
| `w4_scope_message_args_q566_q559` | [열린 묶음의 `검사 W4` 오탐 · 알림 호출 인자 대조 시험 `Q-566` · `Q-559`](w4_scope_message_args_q566_q559/walkthrough.md)<!--r787809195429--> | 2026-12-05 |
| `walkthrough_status_unify` | [walkthrough `status` 통일](walkthrough_status_unify/walkthrough.md)<!--r748247549116--> | 2026-08-14 |
| `walkthrough_type_integrity` | [walkthrough 의 `type` 정합성](walkthrough_type_integrity/walkthrough.md)<!--r794248830586--> | 2026-08-14 |
| `warning_stock_cleanup` | [남은 경고 재고 81건을 갈라 걷었다](warning_stock_cleanup/walkthrough.md)<!--r330808783074--> | 2026-09-12 |
| `wording_bundle_q557` | [낱말 · 문장 바로잡기 묶음 `Q-557` · v8.334 이행표 · `Q-543` · `Q-550` · `Q-558`](wording_bundle_q557/walkthrough.md)<!--r956430138871--> | 2026-12-04 |
| `work_closure_checks` | [작업 마감 시점 검사](work_closure_checks/walkthrough.md)<!--r975642759539--> | 2026-08-30 |
| `work_task_foldering` | [`Work_Task` 를 Phase 별 폴더로](work_task_foldering/walkthrough.md)<!--r246601834884--> | 2026-08-09 |
| `worker_session_per_bundle_q577` | [묶음마다 새 작업자 AI 세션을 띄운다 `Q-577`](worker_session_per_bundle_q577/walkthrough.md)<!--r613234174266--> | 2026-12-10 |
| `works_index` | [`Works/` 색인을 생성기가 쓴다](works_index/walkthrough.md)<!--r469759654017--> | 2026-08-26 |
| `works_placement_audit` | [`Works/` 배치 전수 판정](works_placement_audit/walkthrough.md)<!--r548337913971--> | 2026-08-14 |
| `workspace_principles_load_margin` | [작업공간 지침의 Antigravity 적재 상한 여유](workspace_principles_load_margin/walkthrough.md)<!--r811784544527--> | 2026-11-17 |
| `workspace_profile_portability` | [작업방식 프로필 이식 체계 구축](workspace_profile_portability/walkthrough.md)<!--r720299963524--> | 2026-07-27 |
| `worktree_first_snags` | [worktree 운용의 첫 걸림과 검사기 손질(묶음 W1)](worktree_first_snags/walkthrough.md)<!--r809236803823--> | 2026-11-12 |
| `worktree_principles_followup` | [떼어 낸 작업 폴더의 작업 원칙 실측을 닫는다(`Q-413` · `Q-414`)](worktree_principles_followup/walkthrough.md)<!--r939975754516--> | 2026-11-13 |
| `worktree_principles_loading` | [떼어 낸 작업 폴더에서도 작업 원칙 전문이 실리게 한다(`Q-412`)](worktree_principles_loading/walkthrough.md)<!--r187820994118--> | 2026-11-13 |
