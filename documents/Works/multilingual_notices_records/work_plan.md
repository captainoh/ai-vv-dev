---
type: work_plan
updated: 2026-11-23
status: closed
tag: t617364178245
---

# 묶음 Q-509-3-3 — 알림과 기록이 문서 언어의 구조 낱말을 따른다 · 계획

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **승인** | 사람 «Q-509 묶음 3 — 위임(사슬 승인 포함)»(2026-11-23) — 위임은 구현 3-1 ~ 3-3 을 포함한다 · 계획 물음과 멈춤 승인은 조정자 AI 세션 |
| **대기열** | `Q-509 의 일부` — 구현 묶음 3-3(묶음 3 의 마지막) · 정의 밖 낱말은 `Q-521` · 답변 측정은 `Q-519`(따로 둔다) |
| **변경 대상** | `scripts/display_language.py`(사전 문장의 구조 낱말 자리표시 `{@<중립 이름>}` 를 그 루트의 문서 언어 낱말로 채운다 — 물음 1) · `scripts/messages/ko.json` · `scripts/messages/en.json`(구조 낱말 37 이름을 자리표시로 · 옮길 것 9 이름 · 변경 계약 규칙 이름 · 표면 검토 까닭 이름) |
| **변경 대상** | `scripts/edition_step.py`(이행표 칸을 보일 때 문서 언어가 `ko` 가 아니면 곁에 «한국어 낱말 → 문서 언어 낱말» 대응) · `scripts/check_docs.py`(`D23_ZONE` 의 구역 이름을 표의 이름으로 끼운다) |
| **변경 대상** | `scripts/check_change_contract.py` · `documents/change_contract.common.yaml`(공통 규칙의 알림 문장을 사전 이름으로 · 머리글 맞춤 낱말을 표로 · 본문 구절 맞춤 — 물음 4 · 5 · 6) |
| **변경 대상** | `scripts/check_surface.py` · `hooks/surface_check_notice.py`(실패 · 건너뜀 행에 까닭 이름 열쇠 · 건너뜀 판정을 이름으로 · 옛 행은 글로도 — 물음 7) |
| **변경 대상** | `tests/test_message_catalog.py`(자리표시 집합 대조에 구조 낱말 자리표시) · `tests/test_display_language.py` · 새 `tests/test_notice_struct_words.py`(`IT-50`) · `tests/test_change_contract.py` · `tests/test_surface_log_recheck.py` · `tests/test_surface_fanout.py` · `tests/test_surface_hook.py` |
| **변경 대상** | `documents/SDD/020_SDD_rule_monitoring/040_relation.md`(§4.1 «공통 규칙의 언어» 의 «미정» 닫기 — 물음 6 · 사슬 문서 멈춤) |
| **변경 대상** | `documents/Implementation/rule_monitoring/display_language/feature_plan.md`(`implements` 에 `DD-RM-92` · 변경이력) · `documents/Implementation/rule_monitoring/surface_checker/feature_plan.md`(`implements` 에 `DD-RM-93` · 변경이력) · `documents/Implementation/rule_monitoring/relation_checkers/feature_plan.md`(변경이력) · `documents/Implementation/rule_monitoring/doc_checker/CHANGELOG.md`(변경이력 — 이 Feature 는 계획서 옆 파일이 갖는다) · `documents/Implementation/rule_monitoring/display_language/feature_task/` · `documents/Implementation/rule_monitoring/surface_checker/feature_task/` · `documents/Implementation/rule_monitoring/relation_checkers/feature_task/` · `documents/Implementation/rule_monitoring/doc_checker/feature_task/`(새 Phase — 번호는 장부) |
| **변경 대상** | (들이기 단계 — 판 올림 걸음) `.doccheck.json` · `documents/documentation_system/Changelog/`(새 변경로그 한 건) · `documents/documentation_system/migration_table.md` · `documents/documentation_system/CHANGELOG.md`(생성 색인) |
| **변경 대상** | `documents/Works/multilingual_notices_records/work_plan.md` · `documents/Works/multilingual_notices_records/work_task.md` · `documents/Works/multilingual_notices_records/walkthrough.md` |
| **고칠 안만** | 물음 3 가) 면 `documents/Project_Task.md` 의 `Q-521` 칸(알림 쪽 정의 밖 낱말 31 이름을 함께 받는다는 한 줄 — 들이기 단계 공유 파일) · 물음 6 이 다) 면 설계 문단은 고치지 않는다(«미정» 그대로 · 대기열 하나) |
| **고치지 않는 것** | 변경 계약 고유 규칙(`documents/change_contract.yaml` — 그 project 의 것 · 사슬 층 물음 8 가)) · 표면 검토 내부 등급 값 셋(설계 [DD-RM-93]<!--r998388627912--> «바꾸지 않는다») · 옛 로그 행(고치지 않는다) · 규격 문서 문장(한국어 하나) · 답변 측정(`Q-519`) · 정의 밖 낱말을 표로 옮기기(`Q-521`) |
| **변경 대상** | (들이기 단계 — 신선도 판정 · 조정자 위임 결정 6 가)) `documents/Reference/change_contract_internals.md`(83행 규칙 열쇠 표에 `content` 의 새 두 꼴) · `documents/Traceability.md`(사슬 집계 — 생성물) · `documents/Works/multilingual_doc_language/work_plan.md` · `documents/Works/multilingual_pre_public/work_plan.md`(`Q-509` 닻이 완료 기록으로 옮겨 참조 경로를 생성기가 맞춤) |
| **들이기 단계에서 생성기가 맞출 파일** | 각 Feature 의 `feature_task.md`(Phase 색인) · `documents/Tag.md` · `documents/documentation_system/Tag.md` · `documents/Traceability.md` · `documents/Works/README.md` · `documents/metrics.md` · `documents/documentation_system/CHANGELOG.md` · `documents/documentation_system/migration_table.md` |
| **들이기 단계에서 고칠 공유 파일** | `documents/Project_Task.md`(`Q-509` 칸 닫기 — 물음 8 · `Q-521` 칸 한 줄 — 물음 3) · `documents/Project_Task/` 완료 기록 · `documents/.doc_provenance.json` · `.ledger/root/` |
| **제공 · 필요** | 제공 — 사전 문장의 구조 낱말 자리표시 `{@<중립 이름>}` · 변경 계약 규칙 알림 이름(`contract.rule.<id>.*`) · 표면 검토 까닭 이름 열쇠 · 필요 — `struct_words.py`(`written` · `bind_root`) · `scripts/struct_vocab/` · skill `doc-edition` |
| **사슬 항목** | 없음(새 번호) — 설계 [DD-RM-92]<!--r997882335865--> · [DD-RM-93]<!--r998388627912--> 를 «받는다»(`implements`) · 설계 [DD-RM-05]<!--r442485736559--> 의 «공통 규칙의 언어» 문단 «미정» 닫기(사슬 문서 멈춤) · 요구 [SR-229]<!--r785721819214--> · 시험 [IT-50]<!--r591547388885--> · [IT-47]<!--r731190652700--> 을 따른다 |
| **판 올림 예측** | 올림(추정) — 따르는 저장소에서 문서 언어가 `ko` 가 아닌 루트의 알림 낱말 · 변경 계약의 머리글 맞춤과 본문 구절 맞춤 · 표면 검토 기록의 열쇠가 바뀐다 · 이행은 «없음»(한국어 루트의 알림은 글자 그대로 · 옛 로그 행은 그대로 읽힌다) |
| **검사 무게** | 무거움 — 회귀 전체(`scripts/` · `hooks/` · `tests/` 를 고친다) · 사전 대조 · `check_all` · `sync_all`(hook 을 고친다) |
| **조율** | 자리가 넷이라 조율형이다([체계 §4.8.8]<!--r135776853986-->) — `rule_monitoring/display_language` · `rule_monitoring/surface_checker` · `rule_monitoring/relation_checkers` · `rule_monitoring/doc_checker` · 아래 «조율표» |
| **재료** | [사슬 층 계획서](../multilingual_doc_language/work_plan.md)<!--r199304331430-->(3 절 셈 · 6 절 3-3 행 · 9 절 다시 찾는 표지) · [3-2 결과 보고](../multilingual_seed_language/walkthrough.md)<!--r257388897872-->(«남은 것») · 설계 [DD-RM-92]<!--r997882335865--> · [DD-RM-93]<!--r998388627912--> · [DD-RM-90]<!--r368846094551--> · [DD-RM-05]<!--r442485736559--> · 시험 [IT-50]<!--r591547388885--> · [IT-47]<!--r731190652700--> |
| **진척** | [work_task.md](work_task.md)<!--r162253475435--> · 결과는 [walkthrough](walkthrough.md)<!--r306734893215--> |

**최종 업데이트:** 2026-11-23 · **작성자:** Claude (Opus 5.5) · 작업자 AI 세션 `aas-worker-20261123`

---

## 1. 배경 · 목적

3-1(완료 803차)이 구조 낱말표와 «읽는 쪽» 을, 3-2(완료 804차)가 «심는 쪽 · 쓰는 쪽» 을 세웠다.
지금(2026-11-23 · HEAD `665f9850`) 알림과 기록은 그대로다.
- 영어 알림이 한국어 구조 낱말을 박아 둔 채 나온다 — 영어 문서 project 에는 그 낱말이 없다.
- 변경 계약 공통 규칙은 한국어 문장과 한국어 머리글 글자로만 맞춘다.
- 표면 검토 기록은 실패 까닭을 한국어 글로만 남기고, 건너뜀 행을 그 글로 찾는다.

**목적은 알림 문장은 표시 언어로, 그 안의 구조 낱말은 문서 언어로 나오게 하고, 기록과 규칙이 언어와 무관한 이름으로 찾게 하는 것이다** — 요구 [SR-229]<!--r785721819214--> · [SR-223]<!--r691588210526--> · 설계 [DD-RM-92]<!--r997882335865--> · [DD-RM-93]<!--r998388627912--> · [DD-RM-05]<!--r442485736559--> 의 «공통 규칙의 언어».
이 묶음으로 `Q-509` 묶음 3 이 끝난다.

## 2. 범위

| 포함 | 제외 |
|------|------|
| en 사전의 구조 낱말 37 이름을 자리표시로 · 구조 낱말 아닌 44 이름의 처리 | 정의 밖 낱말을 표로 옮기기 — `Q-521` |
| 규격 문서 문장을 보이는 자리의 «곁 대응»(`edition_step`) | 규격 문서 번역 — 한국어 하나 |
| 사전 대조에 구조 낱말 자리표시 | 답변 측정 — `Q-519` |
| 변경 계약 공통 규칙 — 알림 이름 · 머리글 맞춤 · 본문 구절 맞춤 | 고유 규칙 — 그 project 의 것 |
| 표면 검토 기록의 까닭 이름 · 건너뜀 판정 | 내부 등급 값 · 옛 행 고치기 |
| `D23_ZONE` 알림 끼우기 · `implements` 둘 | — |

## 3. 다시 센 것(2026-11-23 · HEAD `665f9850`)

**셈은 저장소 밖 스크래치의 스크립트로 했다** — en 사전을 펼쳐 한글이 든 이름을 뽑고, 구조 낱말표 ko 낱말이 든 이름을 가른 뒤 이름마다 문장을 읽었다.

| 무엇 | 셈 · 사실 | 확신도 |
|---|---|---|
| en 사전 이름 | **1,717** — 한글이 든 이름 **81** | 사실 — 사슬 층 셈(81 / 1,715)과 같다 · 3-2 가 이름 둘을 더했다 |
| 구조 낱말이 든 이름 | **37** — 문장을 읽어 37 모두 문서의 행 · 절을 가리키는 구조 낱말임을 확인했다 | 사실 — 사슬 층 셈의 «약 52» 는 자동 분류였다 |
| 구조 낱말 아닌 이름 | **44** — 아래 4 절 갈래 | 사실(갈래는 판단) |
| `D23_ZONE` | 구역 이름 «진행 중» · «예정» 을 코드에 박아 알림 값으로 넘긴다(`check_docs.py` 6796 행) | 사실 |
| 그 밖에 코드가 구조 낱말을 알림 값으로 넘기는 자리 | 0 — `DL.t(…=«구조 낱말»)` 꼴을 `grep` | 하한(추정) — 작업 단계에서 다시 훑는다 |
| 변경 계약 공통 규칙 | 규칙 **11** · 화면에 나오는 글 **23**(`title` 11 · `then.what` 12) · `note` 는 화면에 안 나온다 · 머리글 맞춤 한 규칙(`design-header-to-syrs` — `상위` · `진입점`) · 본문 구절 맞춤 한 규칙(`doc-claims-bug`) | 사실 — 규칙 파일을 펼쳐 셌다 |
| 표면 검토 실패 까닭 | 검사기 쪽 **7** 갈래(시간 예산 · 몫 소진 둘 · 판정 규칙 없음 · 검토자 없음 · 다른 검토 중(건너뜀) · 외부 검토 실패 · 상태 못 씀) · hook 쪽 **3**(검토자 없음 · 검사기 실패 · 검사기 못 부름) | 사실 — `keep_failure` · `_keep_hook_failure` 부르는 자리 |
| 로그를 글로 다시 읽는 자리 | **1** — `skipped_row` 가 `failure` 글 안에서 `REVIEWING_WHY` 를 찾는다 | 사실 |
| `D13` +1 · `D25` +1 | 설계 둘을 `implements` 에 더하면 **둘 다 0** | 사실 — 떼어 낸 폴더에서 두 줄만 고쳐 `check_docs` 를 돌리고 되돌렸다 |

## 4. en 사전 81 이름 — 이름마다의 표

**구조 낱말 자리표시** 칸이 «—» 면 그 이름은 자리표시를 두지 않는다.
**남길 것** 은 en 문장 안에 한국어로 남기는 낱말, **옮길 것** 은 영어로 바꾸는 낱말이다.

### 4.1 구조 낱말이 든 37 이름 — 자리표시로

| 이름 | 구조 낱말 자리표시 | 남길 것 | 옮길 것 |
|---|---|---|---|
| `D15.use_alias_form` | `label.target`(«대상» 기록 행) | — | `[별명]` 표기 틀 → `[alias]` — 4.2 (나) 와 같은 갈래 |
| `D20.use_queue_row` | `label.queue` | — | — |
| `D21.lower_row_many_docs` | `label.child` | — | — |
| `D23.adr_closed_item_fix` | `label.origin` · `label.background` · `label.queue` | «일부»(대기열 칸의 값 — 정의 밖) | — |
| `D34.desc` · `D34.conditional_no_trigger` · `D34.excluded_exists` · `D34.excluded_exists_fix` · `D34.no_kind` | `label.excluded` | — | — |
| `D5.completion_links_output_only` · `D5.history_row_links_output_only` · `D5.missing_history_row` | `label.background` | — | — |
| `H1.ledger_while_working` | `label.change_target` | — | — |
| `L2.three_forms` | `label.parent` · `label.change_target` | — | — |
| `W14.desc` · `W14.exact_changelog_name` · `W14.missing_changelog` · `W14.missing_glossary` | `section.changelog` · `section.glossary` | — | — |
| `W8.in_progress_date_list` · `W8.queue_date_list` · `W8.queue_order_reversed` | `section.in_progress` · `section.planned` | — | — |
| `gen_completed.heading_hint` · `gen_completed.no_heading` · `gen_completed.stale` · `gen_completed.written` | `section.done` | — | — |
| `gen_module_task.bad_done_head` · `gen_module_task.done_table` · `gen_module_task.no_done_section` · `gen_module_task.no_done_table` | `section.done` | — | — |
| `gen_module_task.table_hint` | `section.done` · `label.range` | 열 이름 «기간 · 항목 · 파일»(완료 표의 열 — 정의 밖) | — |
| `ledger.check_outside_plan` · `ledger.feature_missing` · `ledger.new_feature_from_plan` · `ledger.no_target_row` | `label.change_target` | — | — |
| `ledger.schedule_bump_unknown` | `label.edition_forecast` | «올림» · «안 올림»(칸의 값 — 장부가 한국어로 읽는다) | — |
| `ledger.schedule_cycle` | `label.provides` · `label.needs` | — | — |
| `normalize.changelog_moved` | `section.changelog` | — | — |

- **ko 사전도 같은 이름을 자리표시로 바꾼다** — 설계 [DD-RM-90]<!--r368846094551--> 의 자리표시 집합 대조가 두 사전에 같은 집합을 요구한다.
  한국어 루트에서 채운 문장은 지금 글자 그대로다 — 표의 ko «쓰는 낱말» 이 지금 문장의 낱말과 같다(작업 단계에서 이름마다 대조 시험).
- **영어 풀이 괄호**(`«변경 대상» (change targets)`)는 물음 2 가 정한다.

### 4.2 구조 낱말 아닌 44 이름

| 갈래 | 이름 | 남길 것 | 옮길 것 |
|---|---|---|---|
| (가) 검사가 글자 그대로 읽는 값 · 칸 이름 · 줄머리 라벨(구조 낱말 정의 밖) — 31 | `D26.missing_fields_fix` · `D26.unlabeled_table_fence_fix` · `D34.no_kind_fix` · `D48.missing_fields_fix` · `D49.require_has_means` · `D49.verify_unmeasurable` · `D61.req_not_in_verifies_fix` · `W8.blocker_forms` · `W8.blocker_head_invalid` · `D5.write_none_with_reason` · `D57.uncommitted_grade_exported` · `D58.uncommitted_grade_tracked` · `D59.uncommitted_grade_not_ignored` · `D56.desc` · `D56.stale_section_number` · `D67.desc` · `D67.empty_deliverable_cell` · `D67.empty_deliverable_cell_fix` · `D53.trace_id_anchor_alias_mismatch_fix` · `D53.trace_id_heading_no_anchor_fix` · `D55.closed_fix` · `D10.no_declaration_unknown_design` · `D10.no_declaration_zero_rows` · `D10.use_file_name` · `D21.owner_only` · `D28.no_self_check_section` · `D69.doc_large_enough_to_split_fix` · `L3.place_banner` · `gen_undecided.skipped_owner` · `gen_undecided.stale` · `H1.ledger_landing` | 낱말 전부 — 문서에 그 글자로 써야 검사 · 생성기 · 장부가 읽는다 | — (영어 풀이 괄호는 지금처럼) |
| (나) 표기 틀 안의 자리 이름 — 4 | `D15.key_outside_link` · `D15.move_emphasis_outside` · `D15.write_with_key` · `D18.marker_no_definition` | — | `[별명](경로)` → `[alias](path)` — 글자 그대로 쓰는 낱말이 아니라 틀의 자리 이름이다 |
| (다) 규격 용어 인용 — 3 | `D36.unfused_anchors_fix`(«다중 닻») · `D31.unit_not_in_design_map_fix`(«짝 Unit») · `D52.source_ref_frozen_doc_fix`(«소스열쇠») | 낱말 — 사람이 한국어 규격에서 그 낱말로 찾는다 | — |
| (라) 강조 인용 잔재 — 5 | `D15.no_anchor_root`(«거둘») · `D9.add_range_index`(«옆») · `D10.state_received_requirement`(«받은») · `D3.add_to_all_registries`(«등재처 전부») · `D4.register_in_both_skills`(«두 skill 절 모두») | — | 한국어 인용을 걷고 영어 풀이만 — 찾을 낱말이 아니다 |
| (마) 조정 원문 낱말 — 1 | `H1.ledger_wave`(«들이기 단계 시작») | 낱말 — 조정자 메시지의 원문이다 | — |

- **(가) 31 은 `Q-521` 과 같은 갈래다** — 문서 쪽 낱말을 표로 옮기면 알림 쪽도 함께 자리표시가 된다(물음 3).

## 5. 설계 판단

| 판단 | 대안 | 택한 이유 |
|------|------|-----------|
| 구조 낱말 자리표시는 사전 문장 안에 `{@<중립 이름>}` 로 두고 `display_language` 가 채운다 | 부르는 자리마다 값으로 넘긴다 | 설계 [DD-RM-92]<!--r997882335865--> «꺼내는 함수가 자리표시를 채운다» · 부르는 자리를 고치지 않는다 — 물음 1 |
| 끼우는 낱말은 그 루트의 문서 언어 표의 «쓰는 낱말» — `display_language` 를 루트로 묶을 때 문서 언어도 함께 묶는다 | 표시 언어로 고른다 | 설계 [DD-RM-92]<!--r997882335865--> «둘을 한 값으로 묶지 않는다» |
| 곁 대응은 `edition_step` 이 이행표 칸을 보일 때만 — 칸 안에 표의 한국어 낱말이 있으면 «한국어 → 문서 언어» 를 한 줄 | 칸 문장을 바꾼다 | 설계 [DD-RM-92]<!--r997882335865--> «규격 문서 문장» 행 · 다른 자리는 작업 단계에서 다시 훑는다(추정) |
| 표면 검토 까닭 이름은 `failure` · `skipped` 글 옆 새 열쇠 하나 — 이름 꼴은 알림 사전 이름 | 글 열쇠의 값을 이름으로 바꾼다 | 설계 [DD-RM-93]<!--r998388627912--> «한 열쇠» · 사람이 읽는 글은 남는다 — 물음 7 |

## 6. 받을 번호(예측 · 아직 받지 않는다)

| 종류 | 수 | 어디 |
|---|---|---|
| Phase | **4** — `rule_monitoring/display_language` 하나(자리표시 · 사전 · 곁 대응 · `implements` `DD-RM-92`) · `rule_monitoring/surface_checker` 하나(까닭 이름 · `implements` `DD-RM-93`) · `rule_monitoring/relation_checkers` 하나(변경 계약) · `rule_monitoring/doc_checker` 하나(`D23_ZONE`) | 작업 단계 시작 때 장부 |
| 요구 · 설계 · 시험 항목 · 대기열 | 0 — «미정» 닫기는 있는 설계 문단을 고친다 | — |
| 판 | 하나(`v8.322` 추정) | 들이기 단계 |

- **규격 조각(`documentation_system/`) 문장은 고치지 않는다(추정)** — 그래서 `doc_rules` Phase 는 두지 않는다 · 판 올림은 `display_language` Phase 가 적는다.

## 7. 물음 — 작업 단계 전에 정한다

**결정과 멈춤 승인은 위임에 따라 조정자 AI 세션이 한다.**

| # | 물음 | 권고 | 다른 안 |
|:-:|---|---|---|
| 1 | 구조 낱말 자리표시의 꼴 | **가)** 사전 문장에 `{@<중립 이름>}` — `display_language` 가 꼴 채우기 «앞» 에 그 루트의 문서 언어 낱말로 바꾼다 · 부르는 자리는 그대로 | 나) 부르는 자리마다 `w=SW.written(…)` 값으로 넘긴다 — 사전 꼴은 지금 자리표시 그대로지만 부르는 자리 수십 곳을 고치고, 새 알림마다 잊을 수 있다 |
| 2 | en 문장의 영어 풀이 괄호(`«변경 대상» (change targets)`) | **가)** 남긴다 — 한국어 문서 project 를 영어 화면으로 보는 사람이 뜻을 안다 · 영어 문서면 겹치지만 해가 없다 | 나) 뗀다 — 영어 문서 project 에서 군더더기가 없다 · 한국어 문서 + 영어 화면에서 뜻을 잃는다 |
| 3 | 구조 낱말 아닌 44 의 처리(4.2 절) | **가)** 표대로 — (나) 4 · (라) 5 만 영어로 옮기고 나머지 35 는 남긴다 · (가) 31 은 `Q-521` 칸에 «알림 쪽 31 이름도 함께» 한 줄(들이기 단계) | 나) 44 모두 그대로 둔다 · 다) (가) 31 도 이번에 자리표시로 — 표에 이름이 없어 `Q-521` 의 사슬 판정을 앞질러 버린다 |
| 4 | 변경 계약 공통 규칙의 알림 이름 | **가)** 규칙 `id` 에서 이름을 지어 사전에 둔다(`contract.rule.<id>.title` · `contract.rule.<id>.then<n>` — 23 이름) · 규칙 파일의 글은 한국어 그대로 두고, 사전에 이름이 없으면 그 글을 낸다(고유 규칙이 그 꼴) | 나) 규칙 파일에 `title_name` · `what_name` 열쇠를 더해 이름을 적는다 — 이름이 파일에 보이지만 규칙 파일 꼴이 바뀌어 따르는 저장소의 고유 규칙과 갈린다 |
| 5 | 공통 규칙의 머리글 맞춤(`design-header-to-syrs` 의 `\| **상위** \|` · `\| **진입점** \|`) | **가)** 규칙 파일 `content` 에 자리표시 `\| **{@label.parent}** \|` — 검사기가 그 루트가 받는 낱말 전부(문서 언어 · 한국어)로 펼친다 | 나) 규칙 파일은 그대로 두고 검사기가 `content` 의 머리글 꼴 글자가 표의 한국어 낱말이면 알아서 펼친다 — 파일은 안 바뀌나 글자로 짐작한다(설계 [DD-RM-92]<!--r997882335865--> «글자로 짐작하지 않는다» 와 같은 결) |
| 6 | 설계 «미정» — 본문 구절 맞춤(`doc-claims-bug` 의 «현재 버그 · 미구현 …») · **고르면 설계 [DD-RM-05]<!--r442485736559--> 의 «공통 규칙의 언어» 문단을 고친다(사슬 문서 멈춤)** | **나)** 언어마다 구절 목록을 규칙에 둔다(`content` 를 언어별로 — 문서 언어 목록 + 한국어 목록) · 영어 구절은 지금 한국어 구절의 뜻을 옮긴다 — 판정이 본문 언어와 무관하다(설계 [DD-RM-60]<!--r590342272312-->) | 가) 문서 언어가 `ko` 일 때만 그 규칙의 구절 맞춤을 돌린다 — 싸지만 영어 문서 project 에서는 규칙이 침묵한다 · 다) «미정» 그대로 두고 대기열로 |
| 7 | 표면 검토 기록의 까닭 이름 | **가)** 새 열쇠 `reason` 에 알림 이름 꼴(`check_surface.fail.<갈래>` · `hook.surface_fail.<갈래>` — 10 갈래) · `failure` · `skipped` 글은 표시 언어 문장 · 건너뜀 판정은 `reason` 으로, 열쇠가 없는 옛 행은 지금 글로도 | 나) `failure` 값을 이름으로 바꾸고 글은 `failure_text` 로 — 옛 행과 새 행의 같은 열쇠가 다른 뜻이 되어 읽는 쪽이 갈린다 |
| 8 | `Q-509` 칸을 3-3 들이기에서 닫나 | **가)** 닫는다 — 묶음 1 ~ 3 이 범위(2-다) 전부다 · 남은 것은 `Q-519` · `Q-520` · `Q-521` 이 따로 받는다 | 나) 열어 둔다 — 영어 표본 확인 등 마감 몫을 두고 싶을 때 |

## 8. 검증 계획

| # | 항목 | 통과 기준 |
|---|------|-----------|
| V1 | 한국어 루트 | 구조 낱말 37 이름의 ko 문장이 채운 뒤 지금 글자 그대로(이름마다 대조) · 변경 계약 · 표면 기록의 한국어 출력 그대로 |
| V2 | `IT-50` | «표시 영어 · 문서 한국어» 와 «표시 영어 · 문서 영어» 두 임시 project 의 알림 문장이 같은 영어 · 낱말만 한국어 / 영어 · 한 언어 사전에 낱말을 박으면 대조가 짚는다 · `edition_step` 곁 대응 |
| V3 | `IT-47` 넓힘 | 표면 검토 실패 · 건너뜀을 표시 한국어 · 영어로 한 번씩 · 이름 열쇠 없는 옛 건너뜀 행을 섞어 다시 읽힌다 — 같은 이름 · 옛 행도 건너뜀 |
| V4 | 변경 계약 | 영어 머리글(`\| **Parent** \|`)로 쓴 설계 신설이 규칙에 걸린다 · 영어 본문 구절(물음 6 나) 면)이 걸린다 · 알림이 표시 언어 |
| V5 | 회귀 · 배포 | 회귀 전체 · `check_all` · 원래 작업 폴더 `sync_all` 뒤 copy 배포 대조 · `D13` · `D25` 가 0 |

## 9. 되돌리기

커밋을 되돌린다(`git revert`) · 판 올림 커밋을 함께 되돌린다 · 원래 작업 폴더에서 `sync_all` 을 다시 돈다.
표면 검토 로그에 이미 쓴 `reason` 열쇠는 남아도 해가 없다 — 옛 읽는 쪽은 글로 찾는다.

## 결과

- **완료 805차** · 판 `v8.322`(이행 없음) · `Q-509` 를 닫았다 — Phase [display_language 7](../../Implementation/rule_monitoring/display_language/feature_task/phase_07.md)<!--r254641647471--> · [surface_checker 241](../../Implementation/rule_monitoring/surface_checker/feature_task/phase_241.md)<!--r693115955529--> · [relation_checkers 238](../../Implementation/rule_monitoring/relation_checkers/feature_task/phase_238.md)<!--r318783254888--> · [doc_checker 306](../../Implementation/rule_monitoring/doc_checker/feature_task/phase_306.md)<!--r926427638440-->.
- 계획대로 되지 않은 것은 [결과 보고](walkthrough.md)<!--r306734893215--> 가 갖는다.

## 조율표

| Phase | 무엇 | 자리 |
|---|---|---|
| (3-3 가) | 사전 자리표시 · 사전 두 벌 · `edition_step` 곁 대응 · 사전 대조 · `IT-50` 시험 · `implements` `DD-RM-92` · 판 올림 | `rule_monitoring/display_language` 의 새 Phase(장부 발급) |
| (3-3 나) | 표면 검토 까닭 이름 · 건너뜀 판정 · `IT-47` 넓힘 · `implements` `DD-RM-93` | `rule_monitoring/surface_checker` 의 새 Phase(장부 발급) |
| (3-3 다) | 변경 계약 공통 규칙 · 설계 «미정» 닫기 | `rule_monitoring/relation_checkers` 의 새 Phase(장부 발급) |
| (3-3 라) | `D23_ZONE` 알림 끼우기 | `rule_monitoring/doc_checker` 의 새 Phase(장부 발급) |

## 조정 기록

| 날짜 | 지시(원문 요지) | 결과 |
|---|---|---|
| 2026-11-23 | 조정자 «이어서 Q-509 묶음 3-3(알림과 기록 — 묶음 3 의 마지막) — 이번 걸음은 «Q-509 3-3 계획 멈춤» 까지입니다.» — 계획서 셋 · 담을 것(81 이름 표 · 변경 계약 · 표면 기록 · `D23_ZONE` · `implements` · 3-1 · 3-2 에서 배운 것 · 판 · Phase · 회귀 · 물음) · 커밋하지 않고 보고 | 이 계획서 · 진척 · 결과 보고 골격 — 81 이름을 다시 세고 이름마다 표로 · `D13` · `D25` 가 `implements` 둘로 풀림을 확인 · 물음 여덟 |
| 2026-11-23 | 조정자 «Q-509 3-3 계획 멈춤» — 물음 1 ~ 5 · 7 · 8 은 «가)», 물음 6 은 권고 «나)» 로 승인합니다(위임). · «작업 단계 시작» — 장부 가지를 3-3 계획서로 새로 엶(물결 1) · 번호 `Phase-rule_monitoring.display_language-7` · `Phase-rule_monitoring.surface_checker-241` · `Phase-rule_monitoring.relation_checkers-238` · `Phase-rule_monitoring.doc_checker-306` · 차례: 계획 커밋 → SDD 층 멈춤 → 구현 → 작업 멈춤 | 계획 커밋 |
| 2026-11-23 | 조정자 «Q-509 3-3 작업 멈춤» 승인(위임) — 이어서 «들이기 단계 시작» — 조건: 들이기 커밋 전 회귀 전체 · 6) 규칙 열쇠 표 가) 더한다 · 들이기 차례 1 ~ 8 · 최종 평가 목록은 조정자가 네 진척에서 모은다 | 들이기 |

## 결정

**앞선 결정은 다시 묻지 않는다** — 정본은 [사슬 층 계획서](../multilingual_doc_language/work_plan.md)<!--r199304331430--> · [3-2 계획서](../multilingual_seed_language/work_plan.md)<!--r738344412240--> 결정 표와 진척의 최종 평가 목록이다.

| 날짜 | 원문 | 무엇을 정했나 |
|---|---|---|
| 2026-11-23 | 사람 «Q-509 묶음 3 — 위임(사슬 승인 포함)» | 구현 3-1 ~ 3-3 의 결정과 멈춤 승인은 조정자 AI 세션 |
| 2026-11-23 | 조정자 위임 결정(사슬 층 물음 5 · 6 · 8 «가)») | en 알림의 구조 낱말은 자리표시로 · 표면 기록 등급 값 셋은 그대로 · 고유 규칙은 그 project 의 것 |
| 2026-11-23 | 조정자 «Q-509 3-3 계획 멈춤» — 물음 1 ~ 5 · 7 · 8 은 «가)», 물음 6 은 권고 «나)» 로 승인합니다(위임). | 물음 1 ~ 5 · 7 · 8 권고 가) · 물음 6 권고 나) — 1 의 조건: 자리표시는 사전의 다른 자리표시보다 «먼저» 채우고, 표에 없는 이름은 사전 대조 시험이 짚는다 · 6 의 영어 구절은 작업 멈춤 보고에 목록으로 · 8 의 최종 평가(사람)는 닫은 뒤 따로 |
| 2026-11-23 | 조정자 «다음 계획부터는 «가)» 로 정할 몫의 파일을 계획 단계 «고칠 안만» 에서 바로 «변경 대상» 으로 올려 주세요.» | 물음의 권고안 몫 파일을 처음부터 «변경 대상» 에 · 판 올림 · 들이기 파일도 미리 |

## 변경이력

- **2026-11-23 (2차)** — 닫았다 — «결과» 절 · 들이기 조정 기록(Claude Opus 5.5).

- **2026-11-23** — 최초 작성(계획 단계 · 커밋하지 않음 — 조정자 지시: «Q-509 3-3 계획 멈춤» 까지)(Claude Opus 5.5).

## 용어 요약표

| 용어 | 쉬운 설명 |
|---|---|
| 구조 낱말 자리표시 | 알림 사전 문장 안에 구조 낱말 대신 둔 `{@<중립 이름>}` — 꺼낼 때 그 project 의 문서 언어 낱말로 채운다 |
| 곁 대응 | 규격 문서의 한국어 문장을 그대로 보이면서 옆에 «한국어 낱말 → 문서 언어 낱말» 을 함께 보이는 것 |
| 까닭 이름 | 표면 검토가 돌지 못한 까닭을 언어와 무관하게 식별하는 이름 — 글은 표시 언어를 따른다 |
| 정의 밖 낱말 | 구조 낱말 정의에 들지 않는데 검사가 글자 그대로 읽는 값 · 칸 이름 · 줄머리 라벨 |
| 본문 구절 맞춤 | 변경 계약 규칙이 문서 본문의 구절(«현재 버그» 등)로 걸리는 것 |
