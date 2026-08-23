---
type: changelog_index
updated: 2026-08-16
status: reviewed
tag: t562333878984
---

# 체계 변경이력 — 색인

| 항목 | 내용 |
|------|------|
| **진입점** | [체계 문서맵](README.md) |
| **본문** | 각 변경은 [`Changelog/`](Changelog/) 안에 **한 파일**이다 |
| **성격** | 색인은 **`type: changelog_index`**(갱신 · 생성물 · v8.18 · v8.58 개명), 각 로그는 **`changelog_entry`**(박제) |
| **이행 전** | 🔴 이 파일의 frontmatter 는 아직 **`type: index`** 다 — 부착은 `Project_Task` **예정 51**(체계 §4.2.0) |
| **절별 이력** | `grep '체계 §4' Changelog/` — 히트 하나가 변경 하나다 |

> **절별 이력 파일은 만들지 않는다.** 항목의 **84%가 2개 이상 절에 걸쳐** 복제가 생긴다.
> 이 색인은 **생성물이다** — 손으로 고치지 말고 로그 파일을 고친 뒤 다시 만든다:
> `python <ai_agent_skills>/scripts/gen_changelog_index.py --root <루트>` (`--check` 로 어긋남만 확인)
>
> **로그의 머리글 표에서 「대상」 행을 빠뜨리지 않는다** — 생성기가 그 행에서 절 태그를 뽑는다.
> 빠져도 **아무 경보가 나지 않는다.** 규격은 [체계 §3.15](03b_non_chain.md)<!--r684398677296-->.

---

| 날짜 | 판 | 제목 | 대상 |
|---|---|---|---|
| 2026-08-23 | `v8.127` | [`SKILL.md` 에는 닻을 심지 않는다](Changelog/change_log_2026-08-23_v8.127_skill_md_no_anchor.md) | 04b_reference.md §4.3.1<!--r813540782699--> |
| 2026-08-23 | `v8.126` | [모든 항목이 상위를 갖는 것은 아니다](Changelog/change_log_2026-08-23_v8.126_not_every_item_has_a_parent.md) | 04_format.md §4.2.5<!--r619387331328--> |
| 2026-08-23 | `v8.125` | [설계가 설계를 이행할 수 있다](Changelog/change_log_2026-08-23_v8.125_design_implements_design.md) | 04_format.md §4.2.5<!--r619387331328--> |
| 2026-08-23 | `v8.124` | [사슬 규칙을 «방향» 에서 «소유» 로](Changelog/change_log_2026-08-23_v8.124_chain_ownership_rule.md) | 04_format.md §4.9<!--r333758366061--> · 01_scope.md §1.1<!--r675127520621--> · 02_map.md · 03a_chain.md · 10_adoption.md · templates.md |
| 2026-08-23 | `v8.123` | [「미정」을 적는 형태에 층을 준다](Changelog/change_log_2026-08-23_v8.123_undecided_form_hierarchy.md) | 03_documents.md §3.0.1<!--r680459066554--> · OCD.md |
| 2026-08-23 | `v8.122` | [파일 닻이 frontmatter 로 간다](Changelog/change_log_2026-08-23_v8.122_file_anchor_in_frontmatter.md) | 04b_reference.md §4.3.1<!--r813540782699--> · 04_format.md §4.2<!--r703342184161--> · 04a_checks.md §4.6<!--r111260224460--> · templates.md |
| 2026-08-23 | `v8.121` | [사슬 꼭대기는 «채택 범위» 가 정한다](Changelog/change_log_2026-08-23_v8.121_chain_top_by_adoption.md) | 01_scope.md §1.1 · 02_map.md · 03a_chain.md §3.3 · 04_format.md §4.2.5 · 10_adoption.md · templates.md |
| 2026-08-22 | `v8.120` | [숨을 수 없는 자리에는 마커를 쓴다](Changelog/change_log_2026-08-22_v8.120_marker_for_places_that_cannot_hide.md) | 04b_reference.md §4.3.1<!--r813540782699--> — 「마커」 소절 신설 · 자리 표에 5행 |
| 2026-08-22 | `v8.119` | [사슬 문서는 대기열을 가리키지 않는다](Changelog/change_log_2026-08-22_v8.119_chain_docs_do_not_point_at_the_queue.md) | 03_documents.md §3.0.1 신설 — §3.0 바로 뒤 |
| 2026-08-22 | `v8.118` | [자리가 형태를 정한다](Changelog/change_log_2026-08-22_v8.118_position_defines_the_form.md) | 04b_reference.md §4.3.1<!--r813540782699--> — 소절 신설 · 머리표 교체 |
| 2026-08-22 | `v8.117` | [예정 항목의 숫자는 세는 규칙을 데리고 다닌다](Changelog/change_log_2026-08-22_v8.117_queue_numbers_carry_their_rule.md) | 03b_non_chain.md §3.14<!--r358220900784--> — 「진행 중」 소절 앞에 신설 |
| 2026-08-22 | `v8.116` | [기록 행은 평문을 두고 열쇠만 덧붙인다](Changelog/change_log_2026-08-22_v8.116_record_row_keeps_the_key.md) | 05_lifecycle.md §5.2.1<!--r827212297369--> — `v8.115` 소절을 대신한다 |
| 2026-08-22 | `v8.115` | [「대상」 기록 행은 접두형을 지킨다](Changelog/change_log_2026-08-22_v8.115_record_row_keeps_the_prefix.md) | §5.2.1 — 「기계 지시 표시도 링크 보수다」 아래에 소절 신설 |
| 2026-08-22 | `v8.114` | [기계 지시층을 열었다](Changelog/change_log_2026-08-22_v8.114_tag_directive_layer.md) | §4.3.1 — 「제외 표시」 아래에 **지시층 소절** 신설 |
| 2026-08-22 | `v8.113` | [「유지」는 조항이 아니었다](Changelog/change_log_2026-08-22_v8.113_keep_is_not_a_clause.md) | §4.3.1 — 「경로는 «파생값» 이다」 소절의 표에서 **「유지」 행을 지웠다** |
| 2026-08-22 | `v8.112` | [기계 지시 표시도 링크 보수다](Changelog/change_log_2026-08-22_v8.112_machine_directive_is_link_repair.md) | §5.2.1 — 「Tag 부착·갱신도 링크 보수다」 아래에 소절 신설 |
| 2026-08-22 | `v8.111` | [가리킴 규격을 새 파일로 떼고, §4.3.1 을 §4.3.2 로 흡수했다](Changelog/change_log_2026-08-22_v8.111_reference_split_and_path_rule.md) | [체계 §4.3]<!--r578290112078--> 묶음 전체 — `04_format.md` → `04b_reference.md` |
| 2026-08-21 | `v8.110` | [검사 표는 «약속» 만 적는다 · 검사 범위를 다섯 축으로 고쳤다](Changelog/change_log_2026-08-21_v8.110_check_promise_not_procedure.md) | §4.6 — 검사 아홉의 행 · 「검사 범위」 인용 블록 · 「수명주기 판정」 인용 블록 |
| 2026-08-21 | `v8.109` | [「별명은 유일하다」를 철회했다](Changelog/change_log_2026-08-21_v8.109_alias_is_not_unique.md) | §4.3.2 — 표기 표 「별명」 행 · 「별명은 «유일하다»」 소절 · 사전 절 |
| 2026-08-21 | `v8.108` | [낱말을 셋으로 가르고, 배포본 규정을 넣었다](Changelog/change_log_2026-08-21_v8.108_tag_word_and_deploy.md) | §4.3.2 — 낱말 구분 표 신설 · 「배포본은 닻을 갖지 않는다」 신설 |
| 2026-08-20 | `v8.107` | [코드 span 표기는 군더더기가 됐다](Changelog/change_log_2026-08-20_v8.107_span_is_redundant.md) | §4.3.2 「코드 span 표기는 «군더더기» 가 됐다」 신설 |
| 2026-08-20 | `v8.106` | [별명은 유일하고 `[` 를 담지 않는다](Changelog/change_log_2026-08-20_v8.106_alias_is_unique.md) | §4.3.2 표기 표 「별명」 행 · 「별명은 «유일하다»」 신설 |
| 2026-08-20 | `v8.105` | [별명이 문서명을 담고 접두를 뗀다](Changelog/change_log_2026-08-20_v8.105_alias_carries_prefix.md) | §4.3.2 「별명이 문서명 + 절을 담는다」·「사전은 사람이 정하는 값을 담는다」 신설 · 표기 표 참조 행 |
| 2026-08-20 | `v8.104` | [자리도 본보기가 된다](Changelog/change_log_2026-08-20_v8.104_place_as_example.md) | §5.4 「자리도 본보기가 된다」 신설 |
| 2026-08-20 | `v8.103` | [파일 참조도 Tag 로 가리킨다](Changelog/change_log_2026-08-20_v8.103_tag_file_reference.md) | §4.3.2 「파일을 가리킬 때」 신설 · §4.10 「갈래가 둘이다」 신설 및 제목 개정 |
| 2026-08-19 | `v8.102` | [짝 문서가 절 번호 대신 «이름» 을 쓴다](Changelog/change_log_2026-08-19_v8.102_twin_names_not_numbers.md) | 체계 §3 머리 · `templates.md` 제목 15 · 규칙 참조 19 |
| 2026-08-19 | `v8.101` | [부록 A 를 A-1·A-5 로 줄였다](Changelog/change_log_2026-08-19_v8.101_appendix_a_trim.md) | 체계 부록 A · `Project_Task` 예정 7 |
| 2026-08-19 | `v8.100` | [3·4순위 결정 근거를 ADR 로 뗐다](Changelog/change_log_2026-08-19_v8.100_adr_extraction_2.md) | 체계 §3.14.2 · §3.3.1 · `Decisions/README.md` |
| 2026-08-19 | `v8.99` | [결정 근거 둘을 ADR 로 뗐다 · 지도 결손을 메웠다](Changelog/change_log_2026-08-19_v8.99_adr_extraction.md) | 체계 §4.2.0<!--r227778700382--> · §5.4 · `Decisions/README.md` |
| 2026-08-19 | `v8.98` | [앵커 금지를 검사가 잰다](Changelog/change_log_2026-08-19_v8.98_anchor_check.md) | 체계 §4.6[검사목록]<!--r111260224460--> `E3` 행 · §4.3.1 앵커 행 |
| 2026-08-19 | `v8.97` | [`§3` 재번호가 닿지 않은 자리를 정리했다](Changelog/change_log_2026-08-19_v8.97_renumber_fallout.md) | `짝 문서` 절 번호·앵커 · `체계 §3.1`~`§3.15` 잔여 참조 · `체계 §4.6` 제목 |
| 2026-08-19 | `v8.96` | [`§3` 계열을 V-model 순서로 다시 매겼다](Changelog/change_log_2026-08-19_v8.96_section3_renumber.md) | `체계 §3.1`~`§3.14` **38개 절** — 한 칸씩 밀었다 |
| 2026-08-19 | `v8.95` | [열쇠는 코드 span «밖» 에 둔다](Changelog/change_log_2026-08-19_v8.95_key_outside_code_span.md) | `체계 §4.3.2` 제외 규칙 — 인라인 코드 span |
| 2026-08-19 | `v8.94` | [설계 항목 ID 를 요구 ID 와 병기해도 된다](Changelog/change_log_2026-08-19_v8.94_design_id_co_notation.md) | `체계 §4.2.5` — 「병기」 행 신설 |
| 2026-08-19 | `v8.93` | [제외 표시의 «자리» 를 표 안에서 정했다](Changelog/change_log_2026-08-19_v8.93_skip_mark_in_table.md) | `체계 §4.3.2` 제외 표시 — 「자리」 행 신설 |
| 2026-08-19 | `v8.92` | [추적 ID 에 닻을 심고 `WP` 계열을 열었다](Changelog/change_log_2026-08-19_v8.92_id_anchors_and_wp.md) | `체계 §4.3.2` 추적 ID 덩이(하위 절 둘 신설) · `체계 §5.2.1` 한 문단 |
| 2026-08-19 | `v8.91` | [동기화 범위와 제외 표시를 규격에 적었다](Changelog/change_log_2026-08-19_v8.91_sync_scope_and_skip.md) | `체계 §4.3.2` — 하위 절 둘 신설(동기화 범위 · 제외 표시) |
| 2026-08-19 | `v8.90` | [「사용자가 시점을 지시한다」의 출처를 바로잡았다](Changelog/change_log_2026-08-19_v8.90_scope_boundary_fix.md) | `체계 §5.4` — 「규모가 한 세션을 넘는다」 예외의 대응 칸 |
| 2026-08-19 | `v8.89` | [이행 정책 인용을 체계 §5.4 로 돌렸다](Changelog/change_log_2026-08-19_v8.89_policy_citations_repointed.md) | `체계 §3.1` · `체계 §3.7` · `체계 §4.2` — 「소급」 절의 인용처 |
| 2026-08-19 | `v8.88` | [표기 규칙에서 이행 정책을 뺐다](Changelog/change_log_2026-08-19_v8.88_notation_policy_moved.md) | `체계 §0.1` · `체계 §0.2` · `체계 §0.2.1` — 옛 문서 처리를 `체계 §5.4` 로 넘겼다 |
| 2026-08-19 | `v8.87` | [규정이 바뀌면 «그때» 전면 개편한다](Changelog/change_log_2026-08-19_v8.87_reform_scope.md) | `체계 §5.4`(신설) — 개편 범위의 판정 |
| 2026-08-18 | `v8.86` | [참조의 열쇠를 숨은 번호로, 박제에도 붙인다](Changelog/change_log_2026-08-18_v8.86_ref_hidden_key.md) | `체계 §4.3.2` 참조 표기 · `체계 §5.2.1` 링크 보수의 범위 |
| 2026-08-18 | `v8.85` | [「Unit Implementation」이라는 옛 이름을 뺐다](Changelog/change_log_2026-08-18_v8.85_unit_naming.md) | `체계 §3.4` · `체계 §3.5` — 제목과 경로 |
| 2026-08-18 | `v8.84` | [사전이 추적 ID 도 담는다](Changelog/change_log_2026-08-18_v8.84_tag_id_index.md) | `체계 §4.3.2` — 사전이 담는 것 |
| 2026-08-18 | `v8.83` | [이름 사전은 여럿일 수 있다](Changelog/change_log_2026-08-18_v8.83_multi_tag_dictionary.md) | `체계 §4.3.2` — 사전의 배치 규격 |
| 2026-08-18 | `v8.82` | [절을 «이름» 으로 가리킨다 (Tag)](Changelog/change_log_2026-08-18_v8.82_section_tags.md) | `체계 §4.3.2`(신설) · `§4.2.0` 에 `tag_index` 한 행 |
| 2026-08-18 | `v8.81` | [Phase 번호는 Feature 안에서 유일하다](Changelog/change_log_2026-08-18_v8.81_phase_number_space.md) | `체계 §3.12.3` — 「자리」 표에 **번호 공간** 행 · 근거 노트 · **짝 문서 §3.14** |
| 2026-08-17 | `v8.80` | [`§helper` 도구 ID 는 «가리켜질 때» 다](Changelog/change_log_2026-08-17_v8.80_conditional_helper_ids.md) | 체계 §4.2.5<!--r619387331328--> 한 구절 |
| 2026-08-17 | `v8.79` | [이행표를 규격으로 승격했다 (기계도 읽는다)](Changelog/change_log_2026-08-17_v8.79_mapping_table_spec.md) | 체계 **§3.3.2 신설** |
| 2026-08-17 | `v8.78` | [frontmatter 목록은 여러 줄에 걸쳐도 된다](Changelog/change_log_2026-08-17_v8.78_multiline_fm_list.md) | 체계 §4.2<!--r703342184161--> · 짝 문서 |
| 2026-08-17 | `v8.77` | [조건부 필수 행 · 라벨은 «낱말 포함»](Changelog/change_log_2026-08-17_v8.77_conditional_header_rows.md) | 체계 §4.1.1<!--r561244327749--> — 두 곳 |
| 2026-08-17 | `v8.76` | [특수 용도 ID 를 만들지 않는다](Changelog/change_log_2026-08-17_v8.76_no_special_ids.md) | 체계 §4.2.5<!--r619387331328--> — 두 줄 |
| 2026-08-17 | `v8.75` | [요구를 넓히지 않고 신설한다 · 구체적으로 적는다](Changelog/change_log_2026-08-17_v8.75_requirement_granularity.md) | 체계 **§3.2.2 신설** · §4.2.5(머리글 표로 옮기지 않는다) |
| 2026-08-17 | `v8.74` | [설계 항목 ID `DD-<약칭>-NN`](Changelog/change_log_2026-08-17_v8.74_design_item_ids.md) | 체계 §4.2.5<!--r619387331328--> · §4.1.1 · 짝 문서 · `check_docs.py` · `ADR-DS-0014` |
| 2026-08-17 | `v8.73` | [`sdd_top` 신설 · 형태를 «머리글 행» 으로](Changelog/change_log_2026-08-17_v8.73_sdd_top_form.md) | 체계 §3.3.1<!--r153137256415--> · §3.13.1 · §4.2.0 · §4.2.4 · §4.2.5 · §5.2 · 짝 문서 · `check_docs.py` |
| 2026-08-17 | `v8.72` | [`implements` 는 «바로 위» 를 가리킨다](Changelog/change_log_2026-08-17_v8.72_implements_one_step_up.md) | 체계 §4.2<!--r703342184161--> · **§4.2.5 신설** · `templates.md` |
| 2026-08-17 | `v8.71` | [항목 파일에 「경위」 행을 두고 검사를 그 자리로 옮겼다](Changelog/change_log_2026-08-17_v8.71_completed_entry_trace.md) | 체계 §3.12.2<!--r242670707620--> · §4.6(`D9` 신설 · `W13` 확장) · `templates.md` |
| 2026-08-17 | `v8.70` | [`Unit` 과 `module` 을 축으로 갈랐다](Changelog/change_log_2026-08-17_v8.70_unit_module_split.md) | 체계 §0 · §1.1 · §1.2 · §1.3 · §2 · §3.0 · §3.3.1 · §3.4 · §3.6.1 · §3.7.1 · §4.5.5 · §4.9 · §4.10 · 부록 A · 용어 · `templates.md` |
| 2026-08-17 | `v8.69` | [진입점은 `moc`, 짝 문서는 `template`](Changelog/change_log_2026-08-17_v8.69_type_moc_template.md) | 체계 §4.2.0<!--r227778700382--> · §4.2.2 · §4.2.4 · §5.2 · §3.14 · `templates.md` |
| 2026-08-16 | `v8.68` | [새 `type` 을 실물에 붙이고 옛 값을 회수했다](Changelog/change_log_2026-08-16_v8.68_type_attachment.md) | 5루트 문서 **732건** · 체계 §4.2.0<!--r227778700382-->·§4.2.2 · `check_docs.py` · `doc-work` |
| 2026-08-16 | `v8.67` | [`type`·`status` 규격을 코드가 받게 했다](Changelog/change_log_2026-08-16_v8.67_type_status_enforcement.md) | 체계 §4.2.0<!--r227778700382--> · §4.2.1 · §4.6 · `check_docs.py` 외 3개 · skill 둘 · `SDD §2.3` |
| 2026-08-16 | `v8.66` | [완료 «분리 방식» 을 검사가 보게 했다](Changelog/change_log_2026-08-16_v8.66_split_checks.md) | 체계 §3.12.2<!--r242670707620--> · §4.6 · `check_docs.py` · `gen_module_task.py` · skill 둘 |
| 2026-08-16 | `v8.65` | [`v8.63`·`v8.64` 의 파급을 보수했다](Changelog/change_log_2026-08-16_v8.65_propagation_sweep.md) | 체계 §3.12 · §5.2 · §4.2.0 · §4.6 · §2 · §1.3 · README · `98_glossary` · `templates.md` · skill 둘 |
| 2026-08-16 | `v8.64` | [구간 마감을 기계가 알린다](Changelog/change_log_2026-08-16_v8.64_section_rollover.md) | 체계 §4.6 표(`W12` 신설) · §3.13.2 |
| 2026-08-16 | `v8.63` | [완료 항목이 «파일 하나»가 된다](Changelog/change_log_2026-08-16_v8.63_completed_per_entry.md) | 체계 §3.12.2<!--r242670707620--> · §3.13.2 · §4.2.0 · §4.2.4 · `templates.md` |
| 2026-08-16 | `v8.62` | [`glossary` 도 변경이력을 갖는다](Changelog/change_log_2026-08-16_v8.62_glossary_keeps_changelog.md) | 체계 §4.2.4<!--r105895485722--> — `type` × 최상위 구역 표 |
| 2026-08-16 | `v8.61` | [전수 정독이 찾은 13건을 보수했다](Changelog/change_log_2026-08-16_v8.61_full_read_repair.md) | 규칙 파일 **13개** 말미 · 체계 §5.2<!--r311804512308--> · §4.2.4 · §3.0 · §2 · `98_glossary` · `CHANGELOG` |
| 2026-08-16 | `v8.60` | [`v8.58`·`v8.59` 의 파급을 보수했다](Changelog/change_log_2026-08-16_v8.60_propagation_repair.md) | 체계 §4.1.1<!--r561244327749--> · §4.2.0 · §4.2.1 · §4.2.2 · §4.2.3 · §4.2.4 · §5.2 · §3.14 · §4.6 예시 · §2 · §3.0 · §11 · `templates.md` |
| 2026-08-16 | `v8.59` | [「특수 구역」을 정의하고 구역을 두 층으로 나눴다](Changelog/change_log_2026-08-16_v8.59_zone_two_layers.md) | 체계 §5.2<!--r311804512308--> · §4.2.4 이름 · `98_glossary.md` |
| 2026-08-16 | `v8.58` | [`type` 을 문서 종류로, `status` 를 축으로 갈랐다](Changelog/change_log_2026-08-16_v8.58_type_by_document_kind.md) | 체계 §4.2<!--r703342184161--> · **§4.2.0 신설** · §4.2.1 · §4.2.2 · **§4.2.3·§4.2.4 신설** · §4.1.1 · §5.2 · `templates.md` |
| 2026-08-16 | `v8.57` | [`§1 진행 중` 의 축을 「닫히는가」로 바로잡았다](Changelog/change_log_2026-08-16_v8.57_running_section_link_target.md) | 체계 §3.12.1<!--r989667223799--> — `Project_Task` 「진행 중」 행의 링크 대상 |
| 2026-08-16 | `v8.56` | [`§1 진행 중` 에는 「끝나는 작업」만 둔다](Changelog/change_log_2026-08-16_v8.56_running_section_finite_only.md) | 체계 §3.12.1<!--r989667223799--> — `Project_Task` 양식 표의 §1 행 |
| 2026-08-15 | `v8.55` | [이번 판들의 파급을 보수했다](Changelog/change_log_2026-08-15_v8.55_consistency_sweep.md) | 체계 §5.2<!--r311804512308--> 표 · `98_glossary` · §3.7.3 표기 · §2 지도 · 진입점 대응표 · `updated` 3건 |
| 2026-08-15 | `v8.54` | [`§3.7.3` 의 근거를 실측으로 바꾸고 검사 `D8` 을 붙였다](Changelog/change_log_2026-08-15_v8.54_implementation_no_walkthrough_check.md) | 체계 §3.7.3 근거 문단 · §4.6 표에 `D8` |
| 2026-08-15 | `v8.53` | [`§5` 를 판정하고 경위 링크를 걸었다](Changelog/change_log_2026-08-15_v8.53_lifecycle_rationale_link.md) | 체계 §5.3<!--r667619027834--> (b) — 경위 링크 1건 |
| 2026-08-15 | `v8.52` | [`Unit_Task` 를 검사가 «본다» · 검사 `D7` 신설](Changelog/change_log_2026-08-15_v8.52_unit_task_checks.md) | 체계 §4.6 표 한 행(`D7`) · **§3.13.2 「기계는 어디까지 보나」 신설** · 두 skill 절 |
| 2026-08-15 | `v8.51` | [흡수된 Unit 의 `Unit_Task.md` 규격](Changelog/change_log_2026-08-15_v8.51_unit_task_spec.md) | 체계 §1.3<!--r639647583761--> 표 한 행 · **§3.13.2 신설** · `templates` 작성예시 |
| 2026-08-15 | `v8.50` | [규칙과 검사를 「전수로」 잇지 않는다](Changelog/change_log_2026-08-15_v8.50_no_exhaustive_rule_check_link.md) | 체계 §4.6 머리에 **한 문단** |
| 2026-08-15 | `v8.49` | [문서 지도에 규칙 데이터와 체계 폴더를 넣었다](Changelog/change_log_2026-08-15_v8.49_map_adds_rule_data.md) | 체계 §2 문서 지도에 **세 줄** |
| 2026-08-15 | `v8.48` | [항목 길이는 «본문» 으로 센다](Changelog/change_log_2026-08-15_v8.48_task_item_length_metric.md) | 체계 §3.12.1<!--r989667223799--> (4) 계측 명시 · §3.12.2 (4) **정정** |
| 2026-08-14 | `v8.47` | [세션 handoff 가 닫히지 않던 규칙 공백을 메웠다](Changelog/change_log_2026-08-14_v8.47_handoff_rule_gaps.md) | 체계 §1.4<!--r531007037728--> 세 곳 · `ADR-DS-0011` §1.1 · `templates.md` §1.4 |
| 2026-08-14 | `v8.46` | [체계 §3 을 셋으로 갈랐다 (입구 · 사슬 · 사슬 밖)](Changelog/change_log_2026-08-14_v8.46_split_section_3.md) | 체계 §3 → `03_documents.md`(입구) · `03a_chain.md` · `03b_non_chain.md` |
| 2026-08-14 | `v8.45` | [§4.6 을 떼어 `04_format.md` 를 cap 안으로 넣었다](Changelog/change_log_2026-08-14_v8.45_split_section_4_6.md) | 체계 §4.6 → `04a_checks.md` · 진입점 대응표 한 행 |
| 2026-08-14 | `v8.44` | [닫힌 예정 번호를 가리키는 것을 검사가 본다](Changelog/change_log_2026-08-14_v8.44_check_d6_queue_reference.md) | 체계 §4.6 검사 표에 **`D6`** 한 행 |
| 2026-08-14 | `v8.43` | [산출물이 둘 이상의 자리에 걸칠 때를 정했다](Changelog/change_log_2026-08-14_v8.43_cross_cutting_work.md) | 체계 §3.7.8 신설 |
| 2026-08-14 | `v8.42` | [「손댈 때 함께」가 닿지 않는 자리를 규칙이 스스로 말하게 했다](Changelog/change_log_2026-08-14_v8.42_fix_when_touched_blind_spot.md) | 체계 §0.1<!--r157026667174--> — 「일괄 치환하지 않는다」 문단에 사각지대 한 덩어리 |
| 2026-08-13 | `v8.41` | [작업의 «마감 시점» 을 정의했다](Changelog/change_log_2026-08-13_v8.41_work_closing_moment.md) | 체계 §3.7.7 신설 · §5.2 표 한 칸(링크) |
| 2026-08-13 | `v8.40` | [`task` 두 문서에 **읽을 경로**를 냈다](Changelog/change_log_2026-08-13_v8.40_task_docs_read_path.md) | 진입점 §1(어디를 볼 것인가 — 행 1개 · 주석 1블록) |
| 2026-08-13 | `v8.39` | [검사 `D4` 신설 · `check_all` 단계를 skill 절과 대조한다](Changelog/change_log_2026-08-13_v8.39_check_d4_step_registry.md) | 체계 §4.6(`D4` 행) |
| 2026-08-09 | `v8.38` | [`Work_Task` 를 **Phase 별 폴더**로](Changelog/change_log_2026-08-09_v8.38_work_task_per_phase.md) | 체계 §3.12.3 신설 · §4.6 의 **`W3`·`D2`** 설명 |
| 2026-08-09 | `v8.37` | [배치 판정에서 **조건을 예시 앞으로** 옮겼다](Changelog/change_log_2026-08-09_v8.37_axis_before_examples.md) | 체계 §3.7 판별 기준 표 |
| 2026-08-09 | `v8.36` | [`SDD_Top` 을 **진입점**으로도 세울 수 있게 했다](Changelog/change_log_2026-08-09_v8.36_sdd_top_entry.md) | 체계 §3.3 · §3.3.1 — SDD 경로와 분리 기준 |
| 2026-08-09 | `v8.35` | [핵심 원칙에 **둘**을 더했다 (넷 → 여섯)](Changelog/change_log_2026-08-09_v8.35_two_more_principles.md) | 체계 문서맵 머리글 「핵심 원칙」 |
| 2026-08-09 | `v8.34` | [ID **자릿수**를 체계가 정하지 않는다](Changelog/change_log_2026-08-09_v8.34_id_width_to_project.md) | 체계 §3.2 · §3.2.1 · 짝 문서 |
| 2026-08-09 | `v8.33` | [ID 자릿수를 정하고 `OC-NNNN` 계열을 열었다](Changelog/change_log_2026-08-09_v8.33_id_scheme.md) | 체계 §3.2 · §3.2.1 · 짝 문서 |
| 2026-08-08 | `v8.32` | [`SKILL.md` 는 frontmatter 규격 밖이다](Changelog/change_log_2026-08-08_v8.32_skill_md_frontmatter_exempt.md) | 체계 §4.2<!--r703342184161--> — 규격 표 아래 면제 한 덩어리 |
| 2026-08-08 | `v8.31` | [`Project_Task` 서술의 「완료 구역」을 「누적 구역」으로 넓혔다](Changelog/change_log_2026-08-08_v8.31_project_task_no_changelog.md) | 체계 §2 지도 · §3.12 · §5.2 · 짝 문서 |
| 2026-08-08 | `v8.30` | [변경이력의 **이름**을 규격으로 못 박았다](Changelog/change_log_2026-08-08_v8.30_changelog_heading_word.md) | 체계 §4.1<!--r682374265893--> — 위치 규정 바로 뒤에 「이름」 한 덩어리 |
| 2026-08-08 | `v8.29` | [혼재가 없으면 「분리만」 한다 · 변경이력은 `L1` 예외](Changelog/change_log_2026-08-08_v8.29_split_without_index.md) | 체계 §4.1<!--r682374265893--> 예외(형태 둘) · §4.6(`L1`) |
| 2026-08-08 | `v8.28` | [누적 구역이 커지면 폴더로 뺀다 (`Project_Task` §3)](Changelog/change_log_2026-08-08_v8.28_accumulated_zone_split.md) | 체계 §3.12 · **§3.12.2 신설** · §3.12.1 · §3.14 · §4.1 · §4.6(`W8`·`W4`) · §5.2 · 체계 §2 · 짝 문서 |
| 2026-08-07 | `v8.27` | [머리글 표의 수명주기를 **규격으로 세웠다**(승격은 기각)](Changelog/change_log_2026-08-07_v8.27_header_table_lifecycle.md) | `체계 §5.2`(문단 신설 · 표 2행) · `체계 §4.1.1`(정정) · 짝 문서(공통 골격) |
| 2026-08-07 | `v8.26` | [진입점 §1 의 **두 「고친다」를 갈랐다**](Changelog/change_log_2026-08-07_v8.26_split_two_fix_rows.md) | 진입점 §1(어디를 볼 것인가 표 · 겹침 규칙) |
| 2026-08-07 | `v8.25` | [짝 문서에 **공통 골격(머리글 표)** 을 넣고, 체계 §5.2 연결을 보충했다](Changelog/change_log_2026-08-07_v8.25_header_table_template.md) | `체계 §4.1.1` · 짝 문서(머리글 표 · `source:` · 공통 골격 절) |
| 2026-08-07 | `v8.24` | [머리글 표를 **규격으로 세웠다**(체계 §4.1.1 신설)](Changelog/change_log_2026-08-07_v8.24_header_table_spec.md) | `체계 §4.1` · `체계 §4.1.1`(신설) · 결정 지도 · `ADR-DS-0013`(신설) |
| 2026-08-07 | `6차` | [검사 W11 신설 — 진행 중인데 그 작업이 끝나 있다](Changelog/change_log_2026-08-07_6th_check_w11_closed_while_running.md) | `체계 §4.6` |
| 2026-08-07 | `5차` | [검사 W10 신설 — 파일명·폴더명이 영문인가](Changelog/change_log_2026-08-07_5th_check_w10_ascii_names.md) | `체계 §4.6` |
| 2026-08-06 | `v8.23` | [전수 정합성 점검에서 나온 결함 9건을 고쳤다](Changelog/change_log_2026-08-06_v8.23_consistency_audit_fixes.md) | `체계 §0` · `체계 §3` · `체계 §4` · `체계 §5` · 용어 요약표 · 부록 A · 짝 문서 |
| 2026-08-06 | `v8.22` | [「갱신 내용」 구역을 없애고, 계획서 §1~§3 을 갈라 옮겼다](Changelog/change_log_2026-08-06_v8.22_drop_update_section.md) | `체계 §4.1` · 짝 문서 §3.1·§3.4 · `SDD` §6 · `SyRS` §0 · 계획서 2건 |
| 2026-08-06 | `v8.21` | [계획서 본문에 과거를 남기지 않는다 · v8.20 을 **좁혔다**](Changelog/change_log_2026-08-06_v8.21_no_past_in_plan_body.md) | `체계 §3.4`(신설) · `체계 §5.2`(v8.20 을 좁힘) · `rule_monitoring` 계획서 §4 |
| 2026-08-06 | `v8.20` | [계획서의 **「착수 시점」 구역**을 박제로 등재했다](Changelog/change_log_2026-08-06_v8.20_plan_frozen_region.md) | `체계 §5.2`(수명주기 표 · 계획서 행) |
| 2026-08-06 | `v8.19` | [`SDD` ↔ 계획서 경계를 **시간축**으로 다시 그었다](Changelog/change_log_2026-08-06_v8.19_sdd_plan_boundary.md) | `체계 §3.0` · `체계 §3.3` · `체계 §3.3.1` · `체계 §3.13` |
| 2026-08-06 | `v8.18` | [`type: index` 신설 · 색인을 `log` 에서 떼어냈다](Changelog/change_log_2026-08-06_v8.18_index_doc_type.md) | `체계 §4.2` · `체계 §4.2.2` · `체계 §5.2` · `체계 §3.14` · `scripts/check_docs.py` |
| 2026-08-06 | `v8.17` | [`STALE` 이 「`source:` 도 보라」고 함께 말한다](Changelog/change_log_2026-08-06_v8.17_stale_asks_about_source.md) | `체계 §4.4` · `SDD` §4.2 · `scripts/check_doc_staleness.py` |
| 2026-08-06 | `v8.16` | [짝 문서의 낡은 포인터 둘을 고치고 변경이력을 색인으로 넘겼다](Changelog/change_log_2026-08-06_v8.16_pair_doc_pointers_and_changelog.md) | 짝 문서(머리글 표 · `source:` · 변경이력 구역) |
| 2026-08-06 | `v8.15` | [진입점의 결정 근거를 `Decisions/` 로 뽑았다](Changelog/change_log_2026-08-06_v8.15_entry_point_rationale.md) | 진입점(머리글 · §1 주석 · §3 · 용어 요약표) · 결정 지도 |
| 2026-08-06 | `v8.14` | [나머지 규칙 파일의 결정 근거를 `Decisions/` 로 뽑았다](Changelog/change_log_2026-08-06_v8.14_extract_rationale_remaining.md) | `체계 §0.2.1` · `체계 §1.4` · `체계 §4.2` · `체계 §4.2.1` · `체계 §4.2.2` · 결정 지도 |
| 2026-08-06 | `v8.13` | [읽기 범위의 **기본값**을 「전부」로 뒤집었다](Changelog/change_log_2026-08-06_v8.13_read_scope_default.md) | 진입점 §1(표 · 주석) |
| 2026-08-06 | `v8.12` | [진입점에 「판정할 때」를 열고, 낡은 요약 셋을 걷었다](Changelog/change_log_2026-08-06_v8.12_entry_point_read_scope.md) | 진입점(머리글 표 · §1 · §2 · §3) · `체계 §5.2`(잘못된 인용 정정) |
| 2026-08-06 | `v8.11` | [검사 `R2` 신설: 가리키는 절이 실재하는지 본다](Changelog/change_log_2026-08-06_v8.11_check_r2_section_refs.md) | `체계 §4.6`(검사 표) · `체계 §4.3.1`(예시 정정) · `체계 §0.2.1` · `체계 §1.2` |
| 2026-08-06 | `v8.10` | [「폴더가 된 문서」 규격을 체계 §4 에서 체계 §3 으로 옮겼다](Changelog/change_log_2026-08-06_v8.10_foldered_doc_spec_to_section3.md) | `체계 §3.14`(신설) · `체계 §4.1` · `체계 §4.1.1`(제거) · `체계 §4.3.1` · 짝 문서 §3.9·§3.14 |
| 2026-08-05 | `v8.9` | [「폴더가 된 문서」의 구조를 규격으로 세웠다](Changelog/change_log_2026-08-05_v8.9_foldered_doc_spec.md) | `체계 §4.1.1`(신설) · `체계 §3.9` · `체계 §5` · `체계 §1`(링크 2건) |
| 2026-08-05 | `v8.8` | [체계 §3·§4 의 결정 근거를 `Decisions/` 로 뽑았다](Changelog/change_log_2026-08-05_v8.8_extract_rationale_sections_3_4.md) | `체계 §3.7` · `체계 §3.7.3` · `체계 §3.11.2` · `체계 §4.1` · `체계 §4.6` |
| 2026-08-05 | `v8.7` | [정합성 감사에서 나온 4건을 고쳤다](Changelog/change_log_2026-08-05_v8.7_consistency_audit_fixes.md) | `체계 §4.1` · 진입점 · `documents/README.md` |
| 2026-08-05 | `v8.6` | [Project_Task 의 「완료」와 「예정」이 자리를 바꿨다](Changelog/change_log_2026-08-05_v8.6_project_task_section_order.md) | `체계 §3.12.1` · `체계 §4.6`(W8) · `체계 §5.2` · 짝 문서 §3.12 |
| 2026-08-05 | `v8.5` | [stub 2개를 지우고 「링크 보수」를 규격으로 세웠다](Changelog/change_log_2026-08-05_v8.5_drop_stubs_link_repair.md) | `체계 §5.2.1`(신설) · `체계 §4.10` · 루트 배치 |
| 2026-08-05 | `v8.4` | [사슬 ID 를 SR 로 바로잡고, 색인 대조를 검사에 넣었다](Changelog/change_log_2026-08-05_v8.4_chain_id_and_link_checks.md) | `체계 §3.7.1` · `체계 §4.2` · 짝 문서 §3.2.1~§3.6 |
| 2026-08-05 | `v8.3` | [SyRS 절을 신설하고 변경이력 색인 생성기를 붙였다](Changelog/change_log_2026-08-05_v8.3_syrs_section_and_index_generator.md) | `체계 §3.2.1` · `체계 §4.6`(D3) · 진입점 |
| 2026-08-05 | `v8.2` | [진입점·짝 문서를 폴더 안으로, 변경이력을 «변경 하나 = 파일 하나» 로](Changelog/change_log_2026-08-05_v8.2_relocate_and_changelog_files.md) | 체계 배치 · `체계 §4.10` |
| 2026-08-05 | `v8.1` | [규칙 파일 13개의 이름을 한글에서 영문으로 바꾸고 체계 §4.7 을 고쳤다](Changelog/change_log_2026-08-05_v8.1_rename_ascii_filenames.md) | `체계 §4.7` |
| 2026-08-05 | `v8.0` | [한 파일을 진입점 + 규칙 파일 9개 + Decisions + CHANGELOG 로 갈랐다](Changelog/change_log_2026-08-05_v8.0_split_into_folder.md) | 체계 전체 구조 |
| 2026-08-04 | `v7.33` | [체계 §0.2.1 에 «적용 범위» 를 더했다 — .md 로 한정되지 않는다](Changelog/change_log_2026-08-04_v7.33_notation_symbol_scope.md) | `체계 §0.2.1` |
| 2026-08-04 | `v7.32` | [체계 §0.2.1 신설 — 색 원 계열(🟡🟢⬜)은 «상태» 전용이다](Changelog/change_log_2026-08-04_v7.32_notation_color_state_only.md) | `체계 §0` · `체계 §0.2` · `체계 §0.2.1` · `체계 §5` |
| 2026-08-04 | `5차` | [검사 D3 신설 — 검사 코드 전수 목록을 기계가 대조한다](Changelog/change_log_2026-08-04_5th_check_d3_registry.md) | — |
| 2026-08-04 | `3차` | [검사 W9 신설 · 출력 스타일에 색 원 규칙 배치](Changelog/change_log_2026-08-04_3rd_check_w9_color_circle.md) | `체계 §0.2.1` · `체계 §2.1` |
| 2026-08-04 | `2차` | [documents/ 전량에 체계 §0.2.1 과 작업 원칙 WP-30WP-30 을 이행했다](Changelog/change_log_2026-08-04_2nd_apply_color_rule_all_docs.md) | `체계 §0.2.1` |
| 2026-08-03 | `v7.31` | [체계 링크규칙 신설 — 다른 문서의 절을 가리킬 때 «절마다 한 번은 링크»한다](Changelog/change_log_2026-08-03_v7.31_link_cross_doc_section.md) | `체계 §0.1` · `체계 §4.3.1` · `체계 §4.9` · `체계 §6` |
| 2026-08-03 | `v7.30` | [체계 §4.4 의 source: 규격을 실측으로 다시 세웠다](Changelog/change_log_2026-08-03_v7.30_source_field_spec.md) | `체계 §4.2.2` · `체계 §4.4` |
| 2026-08-03 | `v7.29` | [체계 §4.4 를 실물에 맞췄다](Changelog/change_log_2026-08-03_v7.29_source_field_align.md) | `체계 §4.2` · `체계 §4.3` · `체계 §4.4` |
| 2026-08-03 | `v7.28` | [boundary 뜻의 「경계」를 영어로 바꿨다](Changelog/change_log_2026-08-03_v7.28_boundary_term_english.md) | `체계 §0.1` · `체계 §1.1` · `체계 §3.2` · `체계 §3.11.2` · `체계 §4.4` |
| 2026-08-03 | `v7.27` | [체계 §3.0 을 신설해 네 문서를 나란히 세웠다](Changelog/change_log_2026-08-03_v7.27_four_docs_side_by_side.md) | `체계 §3.0` · `체계 §3.3` · `체계 §3.7.1` · `체계 §3.7.2` · `체계 §3.13` · `체계 §4.3` |
| 2026-08-03 | `v7.26` | [체계 §1.4 에 「닫으면 링크가 깨진다」를 넣었다](Changelog/change_log_2026-08-03_v7.26_handoff_close_link.md) | `체계 §1.4` · `체계 §5.2` |
| 2026-08-02 | `v7.25` | [체계 §0.2 신설 — 기호를 쓰면 그 문서 안에서 정의한다](Changelog/change_log_2026-08-02_v7.25_symbol_define_in_doc.md) | `체계 §0` · `체계 §0.1` · `체계 §0.2` · `체계 §3.7.3` |
| 2026-08-02 | `v7.24` | [전수 읽기로 절 사이 충돌 12건을 찾아 일괄 정정했다](Changelog/change_log_2026-08-02_v7.24_full_read_conflict_audit.md) | `체계 §1.1` · `체계 §1.2` · `체계 §2` · `체계 §3.7` · `체계 §3.7.3` · `체계 §4` · `체계 §4.2.1` · `체계 §4.5.4` · `체계 §4.6` · `체계 §4.6.1` · `체계 §5.2` · `체계 §10.3` · `체계 §10.4` · `체계 §11` |
| 2026-08-02 | `v7.23` | [작업 규모 3단계를 폐지하고 문서 3종을 고정했다](Changelog/change_log_2026-08-02_v7.23_work_docs_three_fixed.md) | `체계 §2` · `체계 §3.7.3` · `체계 §3.12.1` · `체계 §4.6` · `체계 §4.6.1` · `체계 §4.9` |
| 2026-08-01 | `v7.22` | [배치 판별을 «유형» 에서 «산출물» 로 옮겼다](Changelog/change_log_2026-08-01_v7.22_placement_by_artifact.md) | `체계 §0.1` · `체계 §1.1` · `체계 §3.3.0` · `체계 §3.7` |
| 2026-08-01 | `v7.21` | [체계 §1.2 에 「검사·수정 범위」 정책을 신설](Changelog/change_log_2026-08-01_v7.21_subrepo_check_scope.md) | `체계 §1.2` · `체계 §2.2` · `체계 §6.2` |
| 2026-08-01 | `v7.20` | [변경이력의 자리를 «Part 2(앞)» 에서 «말미» 로 옮겼다](Changelog/change_log_2026-08-01_v7.20_changelog_to_tail.md) | `체계 §3.4` · `체계 §3.7` · `체계 §4.1` |
| 2026-07-31 | `v7.19` | [도구형에 Implementation/ 을 조건부로 열었다](Changelog/change_log_2026-07-31_v7.19_toolform_implementation.md) | `체계 §1.1` · `체계 §3.7` · `체계 §4.9` |
| 2026-07-30 | `v7.18` | [체계 §5.3 의 (b) 노후 표시에 «형식 규격» 이 없었다](Changelog/change_log_2026-07-30_v7.18_stale_banner_spec.md) | `체계 §3.10` · `체계 §5.2` · `체계 §5.3` |
| 2026-07-30 | `v7.17` | [규격이 자기 자신과 어긋나 있었다](Changelog/change_log_2026-07-30_v7.17_spec_self_inconsistency.md) | `체계 §1.4` · `체계 §4.2` · `체계 §4.2.1` · `체계 §4.2.2` · `체계 §4.6` |
| 2026-07-30 | `v7.16` | [체계 §4.9 상위 링크 판정에 «설계 변경» 제3의 경우를 넣었다](Changelog/change_log_2026-07-30_v7.16_uplink_design_change.md) | `체계 §4.9` · `체계 §5` · `체계 §5.2` |
| 2026-07-30 | `v7.15` | [frontmatter 필드 규격에 relates 를 등재하고, 규격 밖 «키»를 잡](Changelog/change_log_2026-07-30_v7.15_frontmatter_relates.md) | `체계 §3.9` · `체계 §4.2` · `체계 §4.2.2` |
| 2026-07-30 | `v7.14` | [체계 §1.1 조건 2 «단층으로 둔다» 를 «기본은 단층» 으로 완화하고, 나누는](Changelog/change_log_2026-07-30_v7.14_single_layer_default.md) | `체계 §1.1` · `체계 §1.2` · `체계 §1.3` · `체계 §3.3` · `체계 §3.3.1` · `체계 §4.7` |
| 2026-07-30 | `v7.13` | [README.md 라는 이름이 두 문서를 가리키던 것을 갈랐다](Changelog/change_log_2026-07-30_v7.13_readme_name_split.md) | `체계 §1.3` · `체계 §2` · `체계 §3.8` · `체계 §3.11` · `체계 §3.11.2` · `체계 §4.3` · `체계 §4.6` · `체계 §4.6.1` |
| 2026-07-30 | `v7.12` | [수명주기를 «구역 단위»로 실제 규격화하고, 박제 정정 절차를 신설했으며, 작성예시](Changelog/change_log_2026-07-30_v7.12_lifecycle_by_region.md) | `체계 §1` · `체계 §1.4` · `체계 §2` · `체계 §3` · `체계 §3.6.1` · `체계 §3.7.1` · `체계 §3.9` · `체계 §3.10` · `체계 §3.13` · `체계 §4.2.1` · `체계 §4.2.2` · `체계 §4.6` · `체계 §5` · `체계 §5.2` · `체계 §5.3` |
| 2026-07-30 | — | [「작업공간」과 「워크스페이스」를 섞어 쓰고 있었다](Changelog/change_log_2026-07-30_workspace_term_unify.md) | — |
| 2026-07-29 | `v7.11` | [session_handoff 의 수명주기를 다시 썼다](Changelog/change_log_2026-07-29_v7.11_session_handoff_lifecycle.md) | `체계 §1.4` |
| 2026-07-29 | `v7.10` | [v7.9 가 만든 과잉 규칙 하나를 좁혔다](Changelog/change_log_2026-07-29_v7.10_narrow_v79_rule.md) | `체계 §4.9` |
| 2026-07-29 | `v7.9` | [전체 감사 후 일괄 정정](Changelog/change_log_2026-07-29_v7.9_full_audit_correction.md) | `체계 §0.1` · `체계 §1.2` · `체계 §1.3` · `체계 §1.4` · `체계 §3.3` · `체계 §3.7` · `체계 §4.2.1` · `체계 §4.6.1` · `체계 §4.9` · `체계 §6` · `체계 §7.2` · `체계 §8` · `체계 §10.4` · `체계 §11` |
| 2026-07-29 | `v7.8` | [Integration_Test/ 를 도구형·Unit형에 조건부로 열었다](Changelog/change_log_2026-07-29_v7.8_integration_test_scope.md) | `체계 §1.1` · `체계 §1.3` · `체계 §2` · `체계 §3.6.1` |
| 2026-07-29 | `v7.7` | [SyRS(시스템 요구) 층을 전 유형에 도입](Changelog/change_log_2026-07-29_v7.7_syrs_all_types.md) | `체계 §1.1` · `체계 §2` · `체계 §4.6.1` · `체계 §4.9` |
| 2026-07-29 | `v7.6` | [도구형에 System_Design/ 을 조건부로 열었다](Changelog/change_log_2026-07-29_v7.6_toolform_system_design.md) | `체계 §1.1` · `체계 §7` |
| 2026-07-29 | `v7.5` | [단계 번호에서 원문자(①)를 뺐다](Changelog/change_log_2026-07-29_v7.5_drop_circled_numerals.md) | `체계 §0.1` · `체계 §4.6` · `체계 §5` |
| 2026-07-28 | `v7.4` | [이름으로 층을 가르도록](Changelog/change_log_2026-07-28_v7.4_layer_by_name.md) | `체계 §1.4` · `체계 §3.13` |
| 2026-07-28 | `v7.3` | [task 3층을 찾는 법](Changelog/change_log_2026-07-28_v7.3_task_three_layers.md) | `체계 §3.11` · `체계 §3.13.1` |
| 2026-07-28 | `v7.2` | [metrics.md 생성기 만드는 법](Changelog/change_log_2026-07-28_v7.2_metrics_generator.md) | `체계 §4.5` · `체계 §4.5.3` · `체계 §4.5.5` |
| 2026-07-28 | `v7.1` | [glossary.md 생성 방식](Changelog/change_log_2026-07-28_v7.1_glossary_generation.md) | `체계 §3.11.1` · `체계 §4.5` |
| 2026-07-28 | `v7` | [rev.6 을 일반 가이드로 일반화](Changelog/change_log_2026-07-28_v7_generalize_from_rev6.md) | `체계 §1.1` · `체계 §1.3` · `체계 §8` · `체계 §9` · `체계 §10` · `체계 §11` |
