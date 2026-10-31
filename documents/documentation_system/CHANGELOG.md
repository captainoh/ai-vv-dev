---
type: changelog_index
updated: 2026-10-31
status: reviewed
entrypoint: directory
tag: t562333878984
---

# 체계 변경이력 — 색인

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **진입점** | [체계 문서맵](README.md)<!--r788597774391--> |
| **본문** | 각 변경은 [`Changelog/`](Changelog/) 안에 **한 파일**이다 |
| **성격** | 색인은 **`type: changelog_index`**(갱신 · 생성물 · v8.18 · v8.58 개명), 각 로그는 **`changelog_entry`**(박제) |
| **절별 이력** | `grep '체계 §5' Changelog/` — 히트 하나가 변경 하나다 |

> **절별 이력 파일은 만들지 않는다.** 항목의 **84%가 2개 이상 절에 걸쳐** 복제가 생긴다.
> 이 색인은 **생성물이다** — 손으로 고치지 말고 로그 파일을 고친 뒤 다시 만든다:
> `python <ai_agent_skills>/scripts/gen_changelog_index.py --root <루트>` (`--check` 로 어긋남만 확인)
>
> **로그의 머리글 표에서 「대상」 행을 빠뜨리지 않는다** — 생성기가 그 행에서 절 태그를 뽑는다.
> 빠져도 **아무 경보가 나지 않는다.** 규격은 [체계 §4.15](042_non_chain.md)<!--r684398677296-->.

---

| 날짜 | 판 | 제목 | 대상 |
|---|---|---|---|
| 2026-10-31 | `v8.278` | [module 발췌의 구간 색인이 진입점 선언을 단다](Changelog/change_log_2026-10-31_v8.278_module_index_entrypoint.md)<!--r728948041687--> | 생성기(`gen_module_task` 의 구간 색인 머리) · [module진척]<!--r183608548257--> 한 단락 · 양식의 `module_task.md` 예시(선언 한 줄 · 안내 한 줄) |
| 2026-10-31 | `v8.277` | [밖 이름 캐시가 «품은 저장소» 의 사전도 모은다](Changelog/change_log_2026-10-31_v8.277_external_cache_top_dict.md)<!--r687827687281--> | 생성기(`gen_tags` 의 사전 발견 · 캐시 항목의 출처 표기) · 규격 조각은 고치지 않았다 |
| 2026-10-31 | `v8.276` | [신선도 검사가 생성물의 STALE 을 «다시 지어라» 로 따로 알리고, 기준선은 다시 지은 뒤에 찍는다](Changelog/change_log_2026-10-31_v8.276_generated_doc_rebuild.md)<!--r391786620849--> | 검사기(`check_doc_staleness` 의 보고 · JSON) · [갱신트리거]<!--r378925760456--> 한 단락 · `doc-work` 마감 차례 한 단락 |
| 2026-10-31 | `v8.275` | [나뉜 문서의 조각까지 절을 찾고 · git 이 무시하는 소스를 읽지 않고 · Kotlin 을 읽는다](Changelog/change_log_2026-10-31_v8.275_split_refs_git_sources_kotlin.md)<!--r803405247655--> | 검사기(`check_docs` 의 절 노드 판정 · 평문 판독기의 표지 갈래 · 소스 목록 · `SOURCE_LANGS` «kotlin») · 규격 조각은 고치지 않았다 |
| 2026-10-30 | `v8.274` | [`검사 R4` 가 Dart 선언 꼴 · 세 언어의 읽는 자리를 알아보고 문서 이름을 뺀다](Changelog/change_log_2026-10-30_v8.274_r4_dart_doc_names.md)<!--r443265453009--> | 검사기(`check_docs` 의 `SOURCE_LANGS` «dart» · «javascript» · «powershell» · «sql» 수집 규칙 · `R4` 의 문서 이름 빼기) · [검사목록]<!--r111260224460--> 의 `R4` 행 한 줄 |
| 2026-10-30 | `v8.273` | [따르는 저장소마다 «STALE 쓸이» 시리즈를 대기열에 둔다](Changelog/change_log_2026-10-30_v8.273_stale_sweep_series.md)<!--r649863860154--> | [STALE쓸이시리즈]<!--r742590258533--> 신설 — [되풀이회차]<!--r467557148354--> 곁의 규칙 한 절 |
| 2026-10-30 | `v8.272` | [subtree 를 둘 이상 품은 저장소에서는 `split` 을 부르지 않는다](Changelog/change_log_2026-10-30_v8.272_split_skip_multi_subtree.md)<!--r730335491945--> | 요구 [SR-126]<!--r884240184051--> 검증 한 줄 · 요구 [SR-180]<!--r885529886844--> 신설 · 설계 [DD-DS-27]<!--r960626236787--> · skill `subtree-absorb` 함정 11 — 이행물은 품은 저장소의 왕복 도구다 |
| 2026-10-30 | `v8.271` | [마지막 커밋을 도구가 지었으면 그 뒤 빈 커밋에 조정 기록을 붙인다](Changelog/change_log_2026-10-30_v8.271_tool_commit_log.md)<!--r735992457904--> | [다중세션운용]<!--r507203020869--> 규칙 표 — «작업 문서가 없는 일» 행에 한 구절 |
| 2026-10-29 | `v8.270` | [작업 문서가 없는 조정 지시는 결과 커밋 메시지에 원문을 남긴다](Changelog/change_log_2026-10-29_v8.270_commit_message_log.md)<!--r556687065381--> | [다중세션운용]<!--r507203020869--> 규칙 표 — «자리» 행 한 마디 · 새 행 «작업 문서가 없는 일» · 용어 요약표 한 행 |
| 2026-10-29 | `v8.269` | [다중 세션 운용 — 조정 기록은 받은 저장소의 작업 문서에](Changelog/change_log_2026-10-29_v8.269_multi_session.md)<!--r565858897547--> | 새 소절 [다중세션운용]<!--r507203020869--> · 용어 요약표 네 행(다중 세션 운용 · 조정자(조정자 AI 세션) · 작업자(작업자 AI 세션) · 조정 기록 · 사본 보고) |
| 2026-10-29 | `v8.268` | [커진 문서를 나누는 skill `doc-split` · 나뉜 문서의 짝 폴더도 근거다](Changelog/change_log_2026-10-29_v8.268_doc_split.md)<!--r762476257243--> | [체계 §4.15]<!--r684398677296--> «경로» 행 · 새 소절 [꼴고르기]<!--r360079279269--> · 신선도 검사기([DD-RM-64]<!--r206470931883-->) · 새 skill `doc-split`([DD-SK-01]<!--r359949656133-->) |
| 2026-10-28 | `v8.267` | [SDD 표면 검토가 코드 · 시험 «파일» 을 하위층으로 짚지 않는다](Changelog/change_log_2026-10-28_v8.267_sdd_c1_files.md)<!--r245490961490--> | `doc-sdd` 의 표면 물음 `C1` · 표면 검토 후보 규칙(`surface_candidates`) — 규격 문장은 그대로다([SDD칸갈래]<!--r215725026362-->) |
| 2026-10-28 | `v8.266` | [`검사 R4` 가 TypeScript 선언 꼴을 알아본다](Changelog/change_log_2026-10-28_v8.266_r4_typescript.md)<!--r622596861532--> | 검사기(`check_docs` 의 `SOURCE_LANGS` «javascript» 수집 규칙) — 규격 문장은 그대로다 |
| 2026-10-28 | `v8.265` | [`검사 R6` 는 git 이 무시하는 파일을 세지 않는다](Changelog/change_log_2026-10-28_v8.265_r6_git_ignored.md)<!--r628326475999--> | `051_checks` 의 `R6` 행 · 검사기(`check_docs.check_src_coverage`) · 설계 [DD-RM-25]<!--r159520905471--> |
| 2026-10-28 | `v8.264` | [«사슬 문서» 를 한 곳에서 정의하고 목적별 이름 셋을 단다](Changelog/change_log_2026-10-28_v8.264_chain_doc_scope.md)<!--r836700880379--> | 용어 요약표(`980_glossary`)의 정의 넷 · [체계 §4.8.8]<!--r135776853986--> · [체계 §5.9]<!--r333758366061--> 의 `검사 L2` 범위 · `051_checks` 의 `L2` · `D35` 행 · `020_scope` 의 비밀 등급 «두지 않는 것» · `041_chain` 머리글 · 검사기 둘(`check_docs` · `check_surface`) |
| 2026-10-27 | `v8.263` | [새 clone 에서도 같은 답 — 캐시 닻 · 장치 설정 · 폴더 해시](Changelog/change_log_2026-10-27_v8.263_fresh_clone_parity.md)<!--r122693347261--> | [체계 §5.3.1]<!--r813540782699--> 의 «캐시 파일의 규격» 표 · [체계 §5.4]<!--r877926471159--> 의 `source:` 표 · `검사 D35` 행(체계 `051`) · 도구 셋(`gen_tags.py` · `check_docs.py` · `check_doc_staleness.py`) |
| 2026-10-26 | `v8.262` | [비밀 등급 폴더 · 정책 문서 · 비밀 참조](Changelog/change_log_2026-10-26_v8.262_secret_grades.md)<!--r178745826855--> | 새 절 [비밀등급]<!--r657903605243-->(체계 `§2.5`) · 새 소절 [비밀참조]<!--r425452391688--> · [체계 §3]<!--r195714997360--> 의 폴더 나무 · [type목록]<!--r227778700382--> 과 [필수구역]<!--r105895485722--> 의 `secret_policy` 행 · [체계 §5.6]<!--r111260224460--> 의 `D57` · `D58` · `D59` · `L4` 와 비밀 등급 안내 · 용어 «비밀 등급 폴더» · «정책 문서» · «비밀 참조» |
| 2026-10-26 | `v8.261` | [구조 낱말 뒤의 병기를 받는다 · 본문 언어와 번역어 구역](Changelog/change_log_2026-10-26_v8.261_gloss_body_language.md)<!--r416029817288--> | [체계 §5.1]<!--r682374265893--> 의 «규격은 낱말로 작동한다» 단락 · [glossary]<!--r989667223799--> 의 «본문 언어와 번역어 구역» 소절 · 용어 «병기» · «본문 언어» · «번역어 구역» |
| 2026-10-23 | `v8.260` | [`Project_Task` 의 변경이력 구역은 안내 문장 하나다](Changelog/change_log_2026-10-23_v8.260_project_task_changelog_line.md)<!--r576597592778--> | [체계 §4.13.1]<!--r498091526149--> · [체계 §6.2]<!--r311804512308--> · [체계 §5.2.4]<!--r105895485722--> · `templates.md` 의 `Project_Task` 작성예시 · 용어 «안내 문장(변경이력)» — 설계 [DD-DS-13]<!--r612952399365--> · `seed_docs.py` |
| 2026-10-23 | `v8.259` | [`검사 D56` 이 이행 선언 «절» 칸의 낡은 `§N` 을 알린다](Changelog/change_log_2026-10-23_v8.259_decl_section_number_drift.md)<!--r609680433380--> | [체계 §5.6]<!--r111260224460--> 의 `D56` 행 · 용어 «보이는 번호» — 설계 [SDD_RM §10.10]<!--r475879152131--> · `check_docs.py` |
| 2026-10-23 | `v8.258` | [Tag 도구가 `Traceability.md` 사람 칸의 링크 경로를 맞춘다](Changelog/change_log_2026-10-23_v8.258_traceability_human_paths.md)<!--r170126207498--> | `gen_tags.py` 의 `--sync-refs` · `--convert-links` · `--check` — 설계 [SDD_tag_tool §3.6]<!--r808002707771--> · `gen_traceability.py` 의 경계 함수 |
| 2026-10-23 | `v8.257` | [`검사 D15` 가 «홀로 깨진 링크» 도 잡는다](Changelog/change_log_2026-10-23_v8.257_d15_lone_broken_link.md)<!--r694820458916--> | `check_docs.py` 의 `검사 D15` 판정 2 — 설계 [DD-RM-19]<!--r847302615594--> · `gen_tags.py` 의 `--sync-refs` 적용 차례 — 설계 [SDD_tag_tool §7.7]<!--r232566107945--> |
| 2026-10-22 | `v8.256` | [`SyRS` 도 «폴더가 된 문서» 로 나눌 수 있다](Changelog/change_log_2026-10-22_v8.256_syrs_folder_document.md)<!--r494510046282--> | 050_format.md 의 [type목록]<!--r227778700382--> 아래 메모(신설) · `check_docs.py` 의 SyRS 판독기 다섯 자리 · `gen_traceability.py` 의 `SyRS` 단 |
| 2026-10-21 | `v8.255` | [사슬 집계가 소제목 꼴 `MRS` 를 세고, 그것을 받은 운용을 4.0 선언에서 거둔다](Changelog/change_log_2026-10-21_v8.255_mrs_heading_chain.md)<!--r707234633342--> | 041_chain.md 의 [이행표]<!--r399211200371--> 「자리」 행과 «4.0 의 꼴» 행(신설) · `check_docs.py` 의 선언 판독기 · `gen_traceability.py` 의 `MRS` 단 |
| 2026-10-14 | `v8.254` | [SDD 의 «코드에서 뽑은 칸» 은 코드에 대조해 쓰고, 대조할 수 있는 계약은 시험으로 옮긴다](Changelog/change_log_2026-10-14_v8.254_sdd_code_derived_cells.md)<!--r497170308811--> | 041_chain.md 의 [SDD칸갈래]<!--r215725026362-->(신설 — [SDD본문]<!--r210782629101--> 안) · templates.md 「SDD_sub」 의 동작 · 데이터 소유 칸 · 980_glossary.md 두 행 · `doc-sdd` skill 의 판정 순서 넷째 걸음과 «사람만 잡는 자리» 한 항목 |
| 2026-10-14 | `v8.253` | [SDD 본문 칸을 정본에 두고 «해당할 때만 쓰는 칸» 을 더한다 (동작 · 데이터 소유 · 코드 자리)](Changelog/change_log_2026-10-14_v8.253_sdd_body_cells.md)<!--r597623377233--> | 041_chain.md 의 [SDD본문]<!--r210782629101-->(신설)과 [SDD분리]<!--r750361799249--> 의 `SDD_sub` «담는 것» 행 · templates.md 의 「SDD_sub」(신설) · 980_glossary.md 세 행 · `doc-sdd` skill 의 «본문 — 무엇을 담나» 절과 «사람만 잡는 자리» 세 항목 |
| 2026-10-11 | `v8.252` | [환경 변수는 «읽는 자리» 가 선언이다 (`검사 R4`)](Changelog/change_log_2026-10-11_v8.252_r4_env_read.md)<!--r417804366278--> | 051_checks.md 의 `R4` 행 · 980_glossary.md 의 «선언(코드 심볼)» 행과 «안 풀리는 숨은번호» 행(형제 루트 — `v8.250` 때 빠뜨림) · `check_docs.py` 의 언어 표(Python) |
| 2026-10-11 | `v8.251` | [밖 이름 캐시는 채택 저장소에서도 git 밖이다](Changelog/change_log_2026-10-11_v8.251_external_cache_untracked.md)<!--r214720095860--> | 052_reference.md 의 «캐시 파일의 규격» 표 git 칸 · `doc-seed` 의 Tag 단계 · `gen_tags.py --external` |
| 2026-10-11 | `v8.250` | [루트를 넘는 번호를 같은 작업 트리 안에서 푼다](Changelog/change_log_2026-10-11_v8.250_sibling_root_numbers.md)<!--r384037299529--> | 052_reference.md 의 [밖참조]<!--r339827672678--> 문단 · `gen_tags.py`(해소 · 전환 · 갱신) · `check_docs.py`(`D37` · `R3`) |
| 2026-10-11 | `v8.249` | [발췌본의 열쇠는 «대상의 닻» 에서 단다](Changelog/change_log_2026-10-11_v8.249_module_task_number_first.md)<!--r277042379957--> | 042_non_chain.md §4.14.2<!--r183608548257--> 의 «숨은 열쇠» 문단(`v8.248` 것을 다시 썼다) · 052_reference.md 의 배포본 표 아래 한 줄 · `templates.md` 의 `module_task.md` 견본 · 980_glossary.md 의 «발췌 쪽 색인» · `gen_module_task.py` |
| 2026-10-11 | `v8.248` | [발췌본이 상위의 열쇠를 들고 오지 않는다](Changelog/change_log_2026-10-11_v8.248_module_task_keys.md)<!--r635798654012--> | 042_non_chain.md §4.14.2<!--r183608548257--> 의 평문 강등 문단 · 051_checks.md 의 `D5` 행 · `gen_module_task.py` · `검사 D5` |
| 2026-10-11 | `v8.247` | [완료 구역의 «초기 구간» 은 나누는 날 닫힌다](Changelog/change_log_2026-10-11_v8.247_initial_section_closes.md)<!--r456747027689--> | 042_non_chain.md §4.13.2<!--r263143846134--> 새 절 [초기구간]<!--r555925399849--> · 같은 절의 생성기 칸 규칙(구간 · 기간) · 051_checks.md 의 `W12` 행 · 980_glossary.md 의 «초기 구간» 행 |
| 2026-10-10 | `v8.246` | [`Project_Task.md` 의 «완료» 절을 생성기가 쓴다](Changelog/change_log_2026-10-10_v8.246_completed_index_generated.md)<!--r590457661801--> | 042_non_chain.md §4.13.2<!--r263143846134--> 새 절 · §4.13.1<!--r498091526149--> 의 §3 행 · §4.8.9<!--r837563644203--> · 060_lifecycle.md §6.2<!--r311804512308--> · `templates.md` 의 완료 절 예시 · 051_checks.md 의 `D30` 행 · 새 `scripts/gen_completed_index.py` · `scripts/gen_common.py` · `scripts/check_all.py` 16단계 · `scripts/check_docs.py` 의 `D30` |
| 2026-10-10 | `v8.245` | [`module_task.md` 진입점의 «완료» 표를 생성기가 쓴다](Changelog/change_log_2026-10-10_v8.245_module_task_entry_table.md)<!--r221342901367--> | 020_scope.md §2.3<!--r639647583761--> 의 채택 표 · 운영 규칙 1번 · 결과 배치 · 042_non_chain.md §4.14.2<!--r183608548257--> · `templates.md` 의 `module_task.md` 예시 · `scripts/gen_module_task.py` · `scripts/gen_common.py` 의 `_UPDATED` |
| 2026-10-08 | `v8.244` | [`검사 D23` 이 밖 저장소의 대기열 번호를 뗀다](Changelog/change_log_2026-10-08_v8.244_d23_cross_repo.md)<!--r454764195263--> | 042_non_chain.md §4.13.1<!--r612974380513--> 의 D23 서술 · 051_checks.md §5.6<!--r111260224460--> 의 D23 행 · `scripts/check_docs.py` 의 `check_closed_queue_rows()`·`_adr_not_closing()` |
| 2026-10-08 | `v8.243` | [`검사 D55` 가 이미 발급된 번호에 새 닻을 붙인 줄을 짚는다](Changelog/change_log_2026-10-08_v8.243_d55_reissued_anchor.md)<!--r240294871760--> | 051_checks.md §5.6<!--r111260224460--> 의 D55 행 · `scripts/check_docs.py` 의 `check_queue_issue()` |
| 2026-10-08 | `v8.242` | [`검사 D55` 가 같은 변경에서 발급하고 닫은 대기열 번호를 판정한다](Changelog/change_log_2026-10-08_v8.242_d55_closed_in_change.md)<!--r575767236891--> | 051_checks.md §5.6<!--r111260224460--> 의 D55 행 · `scripts/check_docs.py` 의 `check_queue_issue()` · `scripts/gen_tags.py` 가 사전 행 정규식을 가져오는 자리 |
| 2026-09-30 | `v8.241` | [`검사 D23` 이 ADR 머리글 표가 밝힌 관계를 따르고, «진행 중» 을 그 줄에 알린다](Changelog/change_log_2026-09-30_v8.241_d23_declared_relation.md)<!--r265834125365--> | `042_non_chain.md` 의 [판정후삭제]<!--r612974380513--> — `검사 D23` 서술을 이 절로 되돌리고 규칙 둘을 더했다 · `051_checks.md` 의 [검사목록]<!--r111260224460--> D23 행 · `980_glossary.md` 한 행(«닫지 않음 선언») · `scripts/check_docs.py` 의 D23 · `doc-verify` 3절 D23 행 |
| 2026-09-28 | `v8.240` | [생성기의 «쓰기» 는 공용이고, 틀로 다시 짓는 생성기는 옛 머리를 이어받는다](Changelog/change_log_2026-09-28_v8.240_generated_head_inherit.md)<!--r813206446777--> | `050_format.md` 의 [체계 §5.5.4]<!--r179541641369--> 표 한 행과 인용 두 줄 · [체계 §5.5.5]<!--r569348331303--> (7) 표 한 행 · `980_glossary.md` 용어 한 행(«머리 이어받기») |
| 2026-09-27 | `v8.239` | [되풀이 예정 항목을 회차마다 닫고 새 번호로 잇는다](Changelog/change_log_2026-09-27_v8.239_recurring_queue_renewal.md)<!--r425527047838--> | `042_non_chain.md` 의 [체계 §4.13.1]<!--r498091526149--> 안에 절 하나 — [되풀이회차]<!--r467557148354--> · `980_glossary.md` 두 행(«되풀이 예정 항목» · «시리즈 이름») · `doc-work` 2.3 절 한 항목 |
| 2026-09-26 | `v8.238` | [변경 계약이 «그 Feature 계획서가 그 Phase 를 가리키나» 를 본다](Changelog/change_log_2026-09-26_v8.238_phase_plan_link_contract.md)<!--r200030524070--> | 변경 계약 엔진 `scripts/check_change_contract.py`(`0.4.0`) · 공통 계약 `documents/change_contract.common.yaml` 의 `phase-to-feature-plan` · `skills/doc-impl` §4 |
| 2026-09-25 | `v8.237` | [새 Phase 번호를 `gen_work_task_index.py --next` 가 답한다](Changelog/change_log_2026-09-25_v8.237_phase_number_next.md)<!--r271174415949--> | `042_non_chain.md` 의 [Phase분할]<!--r781179298565--> 표 · `scripts/gen_work_task_index.py` |
| 2026-09-25 | `v8.236` | [밖 저장소의 대기열 번호를 적는 꼴을 정하고 `검사 D6` 이 건너뛰게 했다](Changelog/change_log_2026-09-25_v8.236_cross_repo_queue_ref.md)<!--r478812740514--> | `042_non_chain.md` 의 [항목닻]<!--r403408924054--> 표 · `051_checks.md` §5.6<!--r111260224460--> 의 D6 행 · `check_docs.py` D6 |
| 2026-09-25 | `v8.235` | [`검사 D55` 가 같은 대기열 번호를 두 줄에 쓴 것을 짚는다](Changelog/change_log_2026-09-25_v8.235_d55_duplicate_queue_number.md)<!--r542723657881--> | `051_checks.md` §5.6<!--r111260224460--> 의 D55 행 · `check_docs.py` `check_queue_issue()` |
| 2026-09-25 | `v8.234` | [신규 기능의 «사슬을 세우는 Phase» 를 짜는 법](Changelog/change_log_2026-09-25_v8.234_new_feature_phase_layout.md)<!--r600436200571--> | `042_non_chain.md` §4.8<!--r255637057060--> · §4.8.1<!--r437816781805--> · `980_glossary.md` |
| 2026-09-22 | `v8.233` | [한 변경에서 «이어 낸» 대기열 번호는 `검사 D55` 가 받는다](Changelog/change_log_2026-09-22_v8.233_d55_consecutive_queue_numbers.md)<!--r354068609815--> | 규격 `051_checks`(§5.6 의 D55 행) · `scripts/check_docs.py`(`check_queue_issue`) · 설계 `SDD_RM` §21.3 · `tests/test_check_d55.py` |
| 2026-09-19 | `v8.232` | [생성물의 갱신일은 그 생성기가 쓴다](Changelog/change_log_2026-09-19_v8.232_generated_doc_updated.md)<!--r738707902609--> | 규격 `050_format`(§5.2 조항) · `scripts/gen_common.py`(신설) · 생성기 여섯 · `tests/test_generated_updated.py`(신설) |
| 2026-09-19 | `v8.231` | [절이 없는 문서는 판 번호를 «항목» 에 적는다](Changelog/change_log_2026-09-19_v8.231_sectionless_edition_mark.md)<!--r702921708646--> | 규격 `130_edition`(§13.4.1 신설) · `skills/doc-edition/SKILL.md`(함정 4) |
| 2026-09-17 | `v8.230` | [왕복은 `split` 이 죽어도 완주한다](Changelog/change_log_2026-09-17_v8.230_split_fallback.md)<!--r546547363527--> | [SR-126]<!--r884240184051--> 신설 · [DD-DS-27]<!--r960626236787--> 신설 — 이행물은 품은 저장소의 왕복 도구다 |
| 2026-09-17 | `v8.229` | [`subtree split` 이 죽는 자리에 대체 경로를 둔다](Changelog/change_log_2026-09-17_v8.229_subtree_split_fallback.md)<!--r132680570628--> | `skills/subtree-absorb/SKILL.md` — **함정 11** 신설 |
| 2026-09-17 | `v8.228` | [대기열 번호는 «이 저장소가 발급한» 것 다음이다](Changelog/change_log_2026-09-17_v8.228_queue_number_issuance.md)<!--r856924846549--> | [체계 §4.13.1]<!--r498091526149--> 승계 절 · `check_docs.py`(`검사 D55` 신설) · `gen_tags.py`(`--next-queue`) · `doc-work §2.3` |
| 2026-09-17 | `v8.227` | [계획서를 고쳤을 때 «Phase 를 세웠나» 를 묻는다](Changelog/change_log_2026-09-17_v8.227_feature_plan_to_phase.md)<!--r122309587985--> | `documents/change_contract.common.yaml` — 규칙 `feature-plan-to-phase` 신설 |
| 2026-09-17 | `v8.226` | [경고 기준선은 저장소 «상태» 를 계산하지 않는다](Changelog/change_log_2026-09-17_v8.226_baseline_state_codes.md)<!--r300630632603--> | `check_docs.py`(`STATE_CODES` 신설 · `count_warnings` · `load_baseline`) · 규격 `051_checks` |
| 2026-09-16 | `v8.225` | [지칭어 검사가 «예시로 표시한 자리» 를 뺀다](Changelog/change_log_2026-09-16_v8.225_ref_mark_directive.md)<!--r983099990529--> | 규격 `051_checks`(`검사 R1` 예외 8) · `052_reference`(지시 표) · `980_glossary` · `check_docs.py`(`검사 R1`·`D51`) |
| 2026-09-16 | `v8.224` | [폭 검사는 «읽는 화면에 보이는 글자» 만 센다](Changelog/change_log_2026-09-16_v8.224_visible_width.md)<!--r684328100895--> | 규격 `051_checks` · `check_docs.py`(`visible_width` 신설 · `metrics_of`) |
| 2026-09-15 | `v8.223` | [시험 폴더의 주석 · 문서 문자열이 가리킨 절도 낡으면 알린다](Changelog/change_log_2026-09-15_v8.223_test_comment_refs.md)<!--r852558440601--> | 규격 `051_checks`·`980_glossary` · `check_docs.py` · `hooks/doc_check_notice.py` |
| 2026-09-15 | `v8.222` | [어디서도 안 풀리는 소스 숨은번호를 알리고, 닻 자리에 파일 하나를 받는다](Changelog/change_log_2026-09-15_v8.222_unresolved_source_key.md)<!--r941329236857--> | 규격 `051_checks`·`052_reference`·`980_glossary` · `check_docs.py` · `gen_tags.py` |
| 2026-09-15 | `v8.221` | [한 번 준 추적 ID 는 지우지 않는다 — 설계 항목의 철회 꼴 · 합침 꼴](Changelog/change_log_2026-09-15_v8.221_trace_id_never_deleted.md)<!--r313434308384--> | 규격 `050_format`·`051_checks`·`052_reference`·`templates`·`980_glossary` · `check_docs.py` |
| 2026-09-15 | `v8.220` | [추적 ID 를 적은 제목 — 정의처에는 ID 이름의 닻, 인용에는 참조 Tag](Changelog/change_log_2026-09-15_v8.220_trace_id_heading_tags.md)<!--r305295930680--> | 규격 `050_format`·`051_checks`·`052_reference`·`templates`·`980_glossary` · `check_docs.py` |
| 2026-09-14 | `v8.219` | [소스 주석에서 «열쇠를 붙일 수 없는 절» 의 적는 법 · 화면에 찍히는 주석은 대상 밖](Changelog/change_log_2026-09-14_v8.219_source_ref_quiet_forms.md)<!--r929288795436--> | 규격 `052_reference`·`051_checks`·`980_glossary` · `check_docs.py` |
| 2026-09-14 | `v8.218` | [소스 주석의 절 참조에 숨은번호를 붙이고, 검사기가 «없음» 과 «낡음» 을 알린다](Changelog/change_log_2026-09-14_v8.218_source_ref_keys.md)<!--r992826432158--> | 규격 `052_reference`·`051_checks`·`980_glossary` · `check_docs.py` · `hook H2`(`doc_check_notice.py`) |
| 2026-09-14 | `v8.217` | [회수된 `session` 키를 검사기가 짚고, 옛 서술을 규격에 맞춘다](Changelog/change_log_2026-09-14_v8.217_session_key_retired.md)<!--r636383575446--> | 규격 `020_scope`·`templates`·`980_glossary` · 작업 원칙 `WP-3.6` 템플릿 · `doc-work` · `check_docs.py` · `normalize_frontmatter.py` |
| 2026-09-14 | `v8.216` | [옳은 표기를 틀리게 읽던 판독 일곱을 고친다](Changelog/change_log_2026-09-14_v8.216_ref_reader_misreads.md)<!--r945921154335--> | 규격 `052_reference`·`051_checks` · 작업 원칙 `WP-29` 템플릿 · `doc-verify` · `check_docs.py` · `check_answer.py` · `gen_tags.py` |
| 2026-09-13 | `v8.215` | [표면 검토자가 검토를 다시 부르는 순환을 끊고 몫 소진을 곧바로 알아챈다](Changelog/change_log_2026-09-13_v8.215_surface_reviewer_guard.md)<!--r632479874994--> | `scripts/check_surface.py` · `hooks/surface_check_notice.py` · 설정 `.surface_check.json` |
| 2026-09-13 | `v8.214` | [숨은번호 없는 절 참조를 «어떤 꼴이든» 알린다](Changelog/change_log_2026-09-13_v8.214_plain_section_refs.md)<!--r887981703289--> | 규격 `052_reference`·`051_checks`·`980_glossary` · `check_docs.py` · `gen_tags.py` · `hooks/doc_check_notice.py` |
| 2026-09-12 | `v8.213` | [`metrics` 를 열쇠 부착 면제에 넣었다](Changelog/change_log_2026-09-12_v8.213_metrics_exempt.md)<!--r914535440057--> | `gen_tags.py` · `check_docs.py` — 면제 목록 **둘** |
| 2026-09-12 | `v8.212` | [밖 참조가 «별명 없이» 적히면 짚는다](Changelog/change_log_2026-09-12_v8.212_plain_outside_ref.md)<!--r120756194755--> | `SDD` §13.2 판정 표 · `check_docs.py`(`검사 D15`) |
| 2026-09-12 | `v8.211` | [완료 이력에 «경위 링크를 더하는 것» 은 고침이 아니다](Changelog/change_log_2026-09-12_v8.211_provenance_link_not_edit.md)<!--r901745289959--> | [체계 §4.8.7]<!--r336404081098--> 아래 「경위 보강」 소절 신설 |
| 2026-09-11 | `v8.210` | [표지 사전 어긋남을 «후보» 로 낸다](Changelog/change_log_2026-09-11_v8.210_ref_marks_candidates.md)<!--r961810907112--> | [체계 §5.6]<!--r111260224460--> 검사 코드 표 · `SDD` §5.7 · `check_docs.py` |
| 2026-09-11 | `v8.209` | [끊김 검사가 «설계 → 구현» 도 본다](Changelog/change_log_2026-09-11_v8.209_chain_gap_third_axis.md)<!--r186684624270--> | [체계 §5.6]<!--r111260224460--> 검사 코드 표 · `SDD` §10.5 · `check_docs.py` |
| 2026-09-11 | `v8.208` | [추적 ID 를 «별명» 으로 세우고 항목 닻을 규격화한다](Changelog/change_log_2026-09-11_v8.208_trace_id_anchors.md)<!--r395370196702--> | [체계 §4.1]<!--r940905576882--> · [체계 §4.2]<!--r567375572245--> · [체계 §5.3.1]<!--r813540782699--> · `templates.md` · `doc-ocd` · `doc-sdd` |
| 2026-09-11 | `v8.207` | [`SyRS` 표 꼴을 걷고 작성예시를 실물에 맞춘다](Changelog/change_log_2026-09-11_v8.207_syrs_flat_form.md)<!--r477243489575--> | [체계 §4.3]<!--r792946692768--> · [체계 §5.6]<!--r111260224460--> · `templates.md` · `doc-syrs` · `doc-verify` |
| 2026-09-10 | `v8.206` | [한 검사 코드가 싣던 «뜻 셋» 을 갈랐다](Changelog/change_log_2026-09-10_v8.206_check_code_split.md)<!--r348868479183--> | 체계 §5.6 에 `R5`·`R6` 신설 · `scripts/check_docs.py` · `SDD` §2.3·§5.1 |
| 2026-09-10 | `v8.205` | [판 도구가 «다중 루트» 를 알린다](Changelog/change_log_2026-09-10_v8.205_edition_multi_root.md)<!--r440293877856--> | `edition_step.py` · skill `doc-edition`(함정 5 · §10.1) · `SDD` §3.15 |
| 2026-09-10 | `v8.204` | [규격버전 이행 구간에서는 «AI 가» 커밋한다](Changelog/change_log_2026-09-10_v8.204_edition_commit_delegation.md)<!--r367397722672--> | `skills/doc-edition/SKILL.md` §6·§7·§7.1·§11 · `OCD` OC-0025<!--r171016481964--> · `directives/common.md` · `CLAUDE.template.md` |
| 2026-09-10 | `v8.203` | [생성물도 머리글 표 «선언» 을 갖는다](Changelog/change_log_2026-09-10_v8.203_module_task_head_table.md)<!--r874215741230--> | `gen_module_task.py` — 산출물에 `<!--tag:head_table-->` 를 찍는다 |
| 2026-09-10 | `v8.202` | [사슬을 «여나» 를 먼저 묻고, 열면 «층마다 검토» 를 받는다](Changelog/change_log_2026-09-10_v8.202_chain_open_and_review.md)<!--r974455298559--> | `skills/doc-work/SKILL.md` §1.3 재작성 · §1.4 첫 줄 · §2.0 되짚기 |
| 2026-09-10 | `v8.201` | [`doc-work` §1 이 «밟는 차례» 를 따른다](Changelog/change_log_2026-09-10_v8.201_doc_work_section_order.md)<!--r682575198714--> | `skills/doc-work/SKILL.md` §1 재배치 · §4 지목화 · `CODE_REGISTRIES` |
| 2026-09-10 | `v8.200` | [판을 밟은 뒤 «밖 참조를 맞춘다»](Changelog/change_log_2026-09-10_v8.200_edition_sync_refs.md)<!--r631127434483--> | `skills/doc-edition/SKILL.md` §7·§11 · `SDD` §5.3 한 행 |
| 2026-09-10 | `v8.199` | [검사 묶음과 표면 전수를 «흩어» 돌린다](Changelog/change_log_2026-09-10_v8.199_check_parallel_run.md)<!--r885324454652--> | `scripts/check_all.py` · `scripts/check_surface.py` |
| 2026-09-10 | `v8.198` | [`doc-edition` 이 판을 «내는 쪽» 도 맡는다](Changelog/change_log_2026-09-10_v8.198_edition_skill_both_sides.md)<!--r483230555960--> | `skills/doc-edition/SKILL.md` **재구성** · `doc-work` §2.0.1<!--r112445614290--> 축소 · 판 올림 환기 문구 |
| 2026-09-10 | `v8.197` | [계약이 «이미 답했다» 를 볼 수 있게 한다 (`answered_by`)](Changelog/change_log_2026-09-10_v8.197_answered_by.md)<!--r828982061629--> | `check_change_contract.py` — `when.answered_by` **신설(선택)** · `doc_check_notice.py` |
| 2026-09-10 | `v8.196` | [판을 «언제» 올리나를 규격이 정한다](Changelog/change_log_2026-09-10_v8.196_edition_bump_rule.md)<!--r895973372305--> | **[체계 §13]<!--r795932179997--> 신설** · `130_edition.md` · `README.md` 지도 · `980_glossary.md` |
| 2026-09-09 | `v8.195` | [절번호를 사람 칸에 두지 않고, `auto` 를 빈칸으로 남기지 않는다](Changelog/change_log_2026-09-09_v8.195_no_blank_auto.md)<!--r727028073866--> | [체계 §5.3.1]<!--r813540782699--> · `042_non_chain.md` |
| 2026-09-09 | `v8.194` | [별명이 «세 조각» 이 되고 원천이 사전 하나로 모인다](Changelog/change_log_2026-09-09_v8.194_alias_three_parts.md)<!--r499565761087--> | [체계 §5.3.1]<!--r813540782699--> · `templates.md` · `migration_table.md` |
| 2026-09-09 | `v8.193` | [`SyRS` 요구 한 건이 «소제목 절» 이 된다](Changelog/change_log_2026-09-09_v8.193_syrs_item_sections.md)<!--r831184811653--> | [체계 §4.3]<!--r792946692768--> · [체계 §5.6]<!--r111260224460--> · `templates.md` |
| 2026-09-09 | `v8.192` | [`SKILL.md` 의 «절» 에는 닻을 심는다](Changelog/change_log_2026-09-09_v8.192_skill_md_anchor_reopened.md)<!--r267349661843--> | [체계 §5.3.1]<!--r813540782699--> · [체계 §6]<!--r694602488538--> · [체계 §5.2]<!--r703342184161--> · `SDD` §14 |
| 2026-09-09 | `v8.191` | [머리글 표를 «선언» 으로 밝힌다](Changelog/change_log_2026-09-09_v8.191_head_table_declaration.md)<!--r904531424748--> | `050_format.md` §5.1.1 · `052_reference.md` §5.3.1 · `templates.md` · `980_glossary.md` |
| 2026-09-07 | `v8.190` | [시나리오의 「어떤 상황인가」를 필수로 올린다](Changelog/change_log_2026-09-07_v8.190_scenario_context.md)<!--r311607889106--> | `041_chain.md` §4.2.1 · `check_docs.py` · skill 셋 · 실물 시나리오 |
| 2026-09-07 | `v8.189` | [`검사 D35` 가 «파일» 말고 «열쇠» 하나를 함께 잰다](Changelog/change_log_2026-09-07_v8.189_version_key_check.md)<!--r905982403672--> | `051_checks.md` §5.6 — `검사 D35` 한 줄 |
| 2026-09-06 | `v8.188` | [절 번호를 한 칸 밀어 `000_` 을 진입점 전용으로 만들었다](Changelog/change_log_2026-09-06_v8.188_section_shift.md)<!--r152458783298--> | 체계 조각 **12** 개명 · 절 **93** 이동 · 참조 **7,000여** |
| 2026-09-06 | `v8.187` | [`sub/` 한 단을 회수하고 개명 절차를 세웠다](Changelog/change_log_2026-09-06_v8.187_sub_retired.md)<!--r571443027732--> | 체계 조각 **6** · `templates.md` · `doc-sdd` · `doc-work` |
| 2026-09-06 | `v8.186` | [개명을 마쳤다 · 「개명 전까지」 표기를 없앤다](Changelog/change_log_2026-09-06_v8.186_rename_done.md)<!--r878192820901--> | 체계 조각 **14** · 설계 **6** · 폴더 **2** · 참조 · 시험 5 |
| 2026-09-06 | `v8.185` | [낱말 `SDD_Top` 과 파일명을 가른다](Changelog/change_log_2026-09-06_v8.185_word_vs_filename.md)<!--r320838829112--> | `040_format.md` §4.7.5 · `980_glossary.md` · `doc-sdd/SKILL.md` |
| 2026-09-06 | `v8.184` | [`type: sdd_top` 을 회수한다](Changelog/change_log_2026-09-06_v8.184_sdd_top_retired.md)<!--r417314319106--> | `040_format.md` §4.1.1·§4.2.0·§4.2.4 · `050_lifecycle.md` · `check_docs.py` · skill 둘 |
| 2026-09-06 | `v8.183` | [진입점의 «이름 규칙» 을 회수하고 검사 셋을 세운다](Changelog/change_log_2026-09-06_v8.183_name_lock_retired.md)<!--r504403724244--> | `040_format.md` §4.7.5 · `check_docs.py`(`FILENAME_TYPES`·`NAME_VOCAB_FILES`·검사 셋) |
| 2026-09-06 | `v8.182` | [번호 접두를 세 자리로 하고 `×10` 관행을 적는다](Changelog/change_log_2026-09-06_v8.182_number_prefix.md)<!--r717398145312--> | `040_format.md` §4.7.2 재작성 · §4.7.5 · §4.2 표기 정리 |
| 2026-09-06 | `v8.181` | [진입점을 선언으로 옮기고 `Unit` 종속을 관행으로 내린다](Changelog/change_log_2026-09-06_v8.181_entrypoint.md)<!--r463704523797--> | `040_format.md` §4.2·§4.2.0·§4.1.1·§4.7.2·§4.7.5 · `031_chain.md` §3.4 · `032_non_chain.md` §3.15 |
| 2026-09-05 | `v8.180` | [「제3자가 읽고 파악하게」를 문서 일반 규칙으로 올린다](Changelog/change_log_2026-09-05_v8.180_third_party_readability.md)<!--r514956392737--> | `040_format.md` §4.0 신설 · `031_chain.md` §3.2.1 · skill 9개 |
| 2026-09-05 | `v8.179` | [갱신 재료를 «원본이 곁에 있나» 로 가른다](Changelog/change_log_2026-09-05_v8.179_update_source_axis.md)<!--r153887348882--> | 042_reference.md §4.3.1<!--r813540782699--> 「밖 참조도 «자리가 형태를 정한다»」 — 「2층까지」 문단 교체 |
| 2026-09-05 | `v8.178` | [시나리오의 「흐름」에도 라벨을 붙인다](Changelog/change_log_2026-09-05_v8.178_flow_label.md)<!--r809717265366--> | 031_chain.md<!--r374333725022--> §3.2.1 「오는 항목」 표 — 흐름 행 · `templates.md` 예시 · `041_checks.md` `검사 D26` 설명 |
| 2026-09-05 | `v8.177` | [밖 참조의 «별명» 도 기계가 갱신한다](Changelog/change_log_2026-09-05_v8.177_external_alias_sync.md)<!--r306145317485--> | 042_reference.md §4.3.1<!--r813540782699--> 「밖 참조도 «자리가 형태를 정한다»」 소절 신설 · 「별명이 «문서명 + 절» 을 담는다」에 «절 번호를 옮기지 않는다» 추가 |
| 2026-09-05 | `v8.176` | [시나리오 규격을 «소급» 으로 뒤집고 `D26` 을 오류로 올린다](Changelog/change_log_2026-09-05_v8.176_scenario_backfill.md)<!--r475164945956--> | 031_chain.md<!--r374333725022--> §3.2.1 「소급하지 않는다」 → 「소급한다」 |
| 2026-09-05 | `v8.175` | [시나리오 규격을 «줄» 에서 «항목» 으로 옮긴다](Changelog/change_log_2026-09-05_v8.175_ocd_scenario_items.md)<!--r728614659236--> | 031_chain.md<!--r374333725022--> §3.2.1 전면 재작성 |
| 2026-09-04 | `v8.174` | [저장소 «밖» 참조를 2층으로 푼다](Changelog/change_log_2026-09-04_v8.174_external_reference.md)<!--r206606214204--> | 042_reference.md §4.3.1<!--r813540782699--> 「저장소 «밖» 참조」 3소절 신설 · 040_format.md `tag_external` 등재 · 041_checks.md `D37` |
| 2026-09-04 | `v8.173` | [이름 사전 둘을 규격에 세웠다 («안» 과 «밖»)](Changelog/change_log_2026-09-04_v8.173_tag_dictionaries.md)<!--r518364373738--> | 032_non_chain.md §3.12<!--r782348426187--> 상시 문서 표 2행 · **§3.12.3 신설** |
| 2026-09-04 | `v8.172` | [한 줄에 닻이 여럿일 수 있다 (통과 상태)](Changelog/change_log_2026-09-04_v8.172_multi_anchor.md)<!--r151597574611--> | 042_reference.md §4.3.1<!--r813540782699--> 「다중 닻」 소절 신설 · 041_checks.md `D36` 등재 |
| 2026-09-03 | `v8.171` | [기계 지시의 «적용 범위» 를 자리로 정한다](Changelog/change_log_2026-09-03_v8.171_directive_scope.md)<!--r220795530545--> | 042_reference.md §4.3.1<!--r813540782699--> 「기계 지시」 — 「범위」 행·소절 신설 |
| 2026-09-03 | `v8.170` | [이름 규칙을 「지도에 있나」 한 축으로 정한다](Changelog/change_log_2026-09-03_v8.170_naming_by_map.md)<!--r461946114535--> | 040_format.md §4.7<!--r329403770371--> 전면 · `4.7.3`~`4.7.6` 신설 |
| 2026-09-03 | `v8.169` | [재개 문서를 저장소 «안» 으로 옮기고 Top 개념을 없앤다](Changelog/change_log_2026-09-03_v8.169_handoff_inside_repo.md)<!--r160585424682--> | 010_scope.md §1.4<!--r531007037728--> 전면 · `040_format.md` `session:` 회수 |
| 2026-09-02 | `v8.168` | [`SDD` 의 층을 «`Unit` 이 있나» 로 가른다](Changelog/change_log_2026-09-02_v8.168_sdd_sub_by_unit.md)<!--r214999817041--> | 031_chain.md §3.4<!--r426141148480--> — 「경로」 행 교체 · 파생 다섯 절 |
| 2026-09-02 | `v8.167` | [`modules:` 를 frontmatter 규격에 등재한다](Changelog/change_log_2026-09-02_v8.167_modules_field.md)<!--r583959661622--> | 040_format.md §4.2<!--r703342184161--> — 표 한 행 |
| 2026-09-02 | `v8.166` | [두 `Task` 가 한 저장소에 있을 때의 운영 규칙 넷](Changelog/change_log_2026-09-02_v8.166_module_task_dual_ownership.md)<!--r323713342443--> | 010_scope.md §1.3<!--r639647583761--> · 032_non_chain.md §3.14.2<!--r183608548257--> |
| 2026-09-02 | `v8.165` | [닻이 겹친 번호는 생성기가 손대지 않는다](Changelog/change_log_2026-09-02_v8.165_ambiguous_anchor_hold.md)<!--r666903902861--> | 042_reference.md §4.3.1<!--r813540782699--> — 소절 하나 신설 |
| 2026-09-01 | `v8.164` | [「안 만들었다」 선언에 규격을 세웠다](Changelog/change_log_2026-09-01_v8.164_absence_declaration_spec.md)<!--r398705380268--> | 040_format.md §4.1.1<!--r561244327749--> — 소절 하나 신설 |
| 2026-09-01 | `v8.163` | [생성 색인의 「통째로」를 「표 본문」으로 고쳤다](Changelog/change_log_2026-09-01_v8.163_generated_index_head_region.md)<!--r368856159670--> | 040_format.md §4.2.4<!--r105895485722--> — 표 한 칸 · 인용 한 문단 |
| 2026-08-30 | `v8.162` | [「좁게 시작한다」에 규격 자리를 주었다](Changelog/change_log_2026-08-30_v8.162_narrow_start.md)<!--r960548683361--> | 041_checks.md §4.6.2<!--r502275761147--> — 절 하나 신설 |
| 2026-08-30 | `v8.161` | [절 번호는 폴더 안에서 유일하다](Changelog/change_log_2026-08-30_v8.161_section_number_uniqueness.md)<!--r505112564611--> | 032_non_chain.md §3.15<!--r684398677296--> — 절 한 개 신설 · 머리글 표 1행 |
| 2026-08-30 | `v8.160` | [`phase` 계열을 `검사 L2` 가 재게 했다](Changelog/change_log_2026-08-30_v8.160_phase_upstream_link.md)<!--r826675451738--> | 040_format.md §4.1.1<!--r561244327749--> · §4.9<!--r333758366061--> · 041_checks.md<!--r111260224460--> |
| 2026-08-30 | `v8.159` | [진행 중 항목의 «나이» 를 재는 `W15` 를 열었다](Changelog/change_log_2026-08-30_v8.159_task_staleness_check.md)<!--r329788129834--> | 041_checks.md §4.6<!--r111260224460--> — 검사 목록에 `W15` 한 행 |
| 2026-08-30 | `v8.158` | [머리글 필수 행을 `Implementation` 계열까지 열었다](Changelog/change_log_2026-08-30_v8.158_impl_header_rows.md)<!--r942619440794--> | 040_format.md §4.1.1<!--r561244327749--> — 계열 표 2행 · 읽는 규칙 한 줄 |
| 2026-08-29 | `v8.157` | [§10 이 brownfield 전용임을 밝혔다](Changelog/change_log_2026-08-29_v8.157_greenfield_branch.md)<!--r903387521688--> | 100_adoption.md §10.1<!--r118440139866--> — 안내 한 줄 |
| 2026-08-29 | `v8.156` | [module 에 `Project_Task.md` 를 조건부로 연다](Changelog/change_log_2026-08-29_v8.156_module_project_task.md)<!--r790996412998--> | 010_scope.md §1.3<!--r639647583761--> — 채택 표 한 행 · 경계 규칙 신설 |
| 2026-08-28 | `v8.155` | [이행 선언에 `MRS` 자리와 절 열쇠를 달았다](Changelog/change_log_2026-08-28_v8.155_declaration_seed_and_keys.md)<!--r113484800007--> | Traceability.md §4.0·§4.2 · templates.md — `Traceability` 양식 신설 |
| 2026-08-28 | `v8.154` | [이행표를 `Traceability.md` §4 로 옮겼다](Changelog/change_log_2026-08-28_v8.154_declaration_moved.md)<!--r690409176780--> | 031_chain.md §3.4.2<!--r399211200371--> — 자리 규격 재작성 · 진입점 다섯 · 검사 넷 |
| 2026-08-28 | `v8.153` | [문서가 «없는 코드 심볼» 을 가리키면 알린다 (`검사 R4`)](Changelog/change_log_2026-08-28_v8.153_doc_symbol_liveness.md)<!--r509233231691--> | 041_checks.md §4.6<!--r111260224460--> — 검사 행 신설 · 코드 스팬 규격 · 등재처 넷 |
| 2026-08-28 | `v8.152` | [사슬 집계를 담을 `type` 을 열었다 (`traceability`)](Changelog/change_log_2026-08-28_v8.152_traceability_type.md)<!--r184251530396--> | 040_format.md §4.2.0<!--r227778700382--> · §4.2.4<!--r105895485722--> · 020_map.md · templates.md |
| 2026-08-28 | `v8.151` | [문서의 줄끝을 검사가 본다 (`검사 E5`)](Changelog/change_log_2026-08-28_v8.151_doc_line_endings.md)<!--r734699740853--> | 041_checks.md §4.6<!--r111260224460--> — 검사 행 신설 · 등재처 넷 |
| 2026-08-27 | `v8.150` | [`검사 D3` 의 정본을 «소스» 로 옮겼다](Changelog/change_log_2026-08-27_v8.150_code_registry_source.md)<!--r207192966183--> | 041_checks.md §4.6<!--r111260224460--> · `SDD/020_SDD_rule_monitoring/020_overview.md` §2.4 · 두 skill §4 |
| 2026-08-27 | `v8.149` | [예정 표의 둘째 칸은 «목적» 이다](Changelog/change_log_2026-08-27_v8.149_queue_purpose_column.md)<!--r590068824602--> | 032_non_chain.md §3.13.1 — 「목적칸」 소절 신설 · 표기 행 수정 · `templates.md` 예정 표 |
| 2026-08-26 | `v8.148` | [`Works/` 색인을 생성기가 쓴다 (`works_index`)](Changelog/change_log_2026-08-26_v8.148_works_index.md)<!--r463232119743--> | 032_non_chain.md §3.8.9<!--r837563644203--> 신설 · 040_format.md §4.2.0<!--r227778700382--> · §4.2.4<!--r105895485722--> |
| 2026-08-26 | `v8.147` | [별명과 목적지가 어긋난 링크를 잡는다 (`D29`)](Changelog/change_log_2026-08-26_v8.147_alias_target_mismatch.md)<!--r797249269225--> | 041_checks.md §4.6<!--r111260224460--> — 검사 행 · 「허용」 절 |
| 2026-08-26 | `v8.146` | [검사 코드의 «계열 지도» 를 세운다 (`D28`)](Changelog/change_log_2026-08-26_v8.146_layer_code_map.md)<!--r210521510459--> | 041_checks.md §4.6<!--r111260224460--> — 검사 행 · 「층 전용 · 보편」 절 |
| 2026-08-26 | `v8.145` | [`OCD` 축을 재는 장치를 세운다 (`D26`·`D27`)](Changelog/change_log_2026-08-26_v8.145_ocd_chain_checks.md)<!--r647864802167--> | 031_chain.md §3.2<!--r567375572245--> §3.2.1 · §3.4.2<!--r399211200371--> · 041_checks.md §4.6<!--r111260224460--> |
| 2026-08-26 | `v8.144` | [이행표를 «조건부» 로 세우고 끊김을 잰다 (`D25`)](Changelog/change_log_2026-08-26_v8.144_impl_table_conditional.md)<!--r127793077437--> | 031_chain.md §3.4.2<!--r399211200371--> — 소절 둘 · 041_checks.md §4.6<!--r111260224460--> — 검사 행 |
| 2026-08-26 | `v8.143` | [머리글 표의 «금지» 축을 잰다 (`D24`)](Changelog/change_log_2026-08-26_v8.143_forbidden_header_row.md)<!--r670653318461--> | 041_checks.md §4.6<!--r111260224460--> — 검사 행 신설 |
| 2026-08-26 | `v8.142` | [루트가 여럿이면 «루트마다» 돈다](Changelog/change_log_2026-08-26_v8.142_tag_per_root.md)<!--r702967452668--> | 042_reference.md §4.3.1 — 소절 신설 |
| 2026-08-26 | `v8.141` | [대기열 항목이 «닻» 을 갖는다 (`Q-n`)](Changelog/change_log_2026-08-26_v8.141_queue_items_carry_an_anchor.md)<!--r635778673917--> | 032_non_chain.md §3.13.1<!--r498091526149--> · 030_documents.md §3.0.1<!--r680459066554--> |
| 2026-08-25 | `v8.140` | [판정의 근거를 둘로 넓혔다](Changelog/change_log_2026-08-25_v8.140_verdict_has_two_sources.md)<!--r257161105345--> | 032_non_chain.md §3.13.1 — `v8.138` 소절의 검사 문단 · `검사 D23` |
| 2026-08-25 | `v8.139` | [차단 요소 칸은 세 값으로 시작한다](Changelog/change_log_2026-08-25_v8.139_block_cell_has_three_values.md)<!--r905865548217--> | 032_non_chain.md §3.13.1 — 소절 신설 · `검사 W8` 확장 |
| 2026-08-25 | `v8.138` | [판정이 나면 §2 의 줄을 지운다](Changelog/change_log_2026-08-25_v8.138_delete_the_queue_row_after_a_verdict.md)<!--r446670312265--> | 032_non_chain.md §3.13.1 — 소절 신설 · **`검사 D23`** |
| 2026-08-25 | `v8.137` | [자리표시는 `nnnn` 으로 적는다](Changelog/change_log_2026-08-25_v8.137_placeholder_is_nnnn.md)<!--r933592405102--> | 031_chain.md §3.3 — 소절 신설 · 갱신형 16곳 치환 |
| 2026-08-25 | `v8.136` | [갱신형 본문의 절 참조도 열쇠를 갖는다](Changelog/change_log_2026-08-25_v8.136_body_section_refs_get_keys.md)<!--r611147879714--> | 042_reference.md §4.3.1<!--r813540782699--> — 소절 신설 · `검사 D22` 신설 |
| 2026-08-25 | `v8.135` | [별명 길이에 상한을 두지 않는다](Changelog/change_log_2026-08-25_v8.135_alias_has_no_length_cap.md)<!--r766349532824--> | 042_reference.md §4.3.1 — 별명 규칙 표에 한 행 · 소절 신설 |
| 2026-08-25 | `v8.134` | [`검사 E3` 의 root 밖 단서는 근거를 갖는다](Changelog/change_log_2026-08-25_v8.134_e3_note_needs_evidence.md)<!--r800462913478--> | 041_checks.md §4.6 — `E3` 행 |
| 2026-08-25 | `v8.133` | [작업 문서는 자기 진행 상태를 근거로 걸지 않는다](Changelog/change_log_2026-08-25_v8.133_source_excludes_progress.md)<!--r443786438669--> | 040_format.md §4.5.3 — `source:` 규격 표에 한 행 · 소절 신설 |
| 2026-08-25 | `v8.132` | [사슬 문서의 «절 하나» 문법 셋](Changelog/change_log_2026-08-25_v8.132_chain_section_grammar.md)<!--r554788471650--> | 031_chain.md §3.2.1 · §3.3.2 · §3.3.3 — 신설 |
| 2026-08-25 | `v8.131` | [예정 항목은 «마지막 줄» 에 더한다](Changelog/change_log_2026-08-25_v8.131_queue_items_go_last.md)<!--r192799423877--> | 032_non_chain.md §3.13.1 — 「세는(count) 규칙」 소절의 형제로 신설 |
| 2026-08-24 | `v8.130` | [수치는 «세는(count) 법» 을 데리고 다닌다](Changelog/change_log_2026-08-24_v8.130_numbers_carry_how_they_were_counted.md)<!--r331904263766--> | 042_reference.md §4.3.1<!--r813540782699--> — 「소급하지 않는다」 문단 |
| 2026-08-24 | `v8.129` | [뒤집힌 결정을 규격이 뒤늦게 따라간다](Changelog/change_log_2026-08-24_v8.129_spec_follows_the_reversal.md)<!--r785008495725--> | 042_reference.md §4.3.1<!--r813540782699--> — 추적 ID 소절 세 자리 |
| 2026-08-24 | `v8.128` | [생성 색인은 열쇠 규칙의 예외가 아니다](Changelog/change_log_2026-08-24_v8.128_generated_index_not_exempt.md)<!--r954434465534--> | 042_reference.md §4.3.1<!--r813540782699--> · 041_checks.md §4.6<!--r111260224460--> 검사 `W2` 행 |
| 2026-08-23 | `v8.127` | [`SKILL.md` 에는 닻을 심지 않는다](Changelog/change_log_2026-08-23_v8.127_skill_md_no_anchor.md)<!--r855686421145--> | 042_reference.md §4.3.1<!--r813540782699--> |
| 2026-08-23 | `v8.126` | [모든 항목이 상위를 갖는 것은 아니다](Changelog/change_log_2026-08-23_v8.126_not_every_item_has_a_parent.md)<!--r880098509924--> | 040_format.md §4.2.5<!--r619387331328--> |
| 2026-08-23 | `v8.125` | [설계가 설계를 이행할 수 있다](Changelog/change_log_2026-08-23_v8.125_design_implements_design.md)<!--r272116604885--> | 040_format.md §4.2.5<!--r619387331328--> |
| 2026-08-23 | `v8.124` | [사슬 규칙을 «방향» 에서 «소유» 로](Changelog/change_log_2026-08-23_v8.124_chain_ownership_rule.md)<!--r174257079118--> | 040_format.md §4.9<!--r333758366061--> · 010_scope.md §1.1<!--r675127520621--> · 020_map.md · 031_chain.md · 100_adoption.md · templates.md |
| 2026-08-23 | `v8.123` | [「미정」을 적는 형태에 층을 준다](Changelog/change_log_2026-08-23_v8.123_undecided_form_hierarchy.md)<!--r889422904932--> | 030_documents.md §3.0.1<!--r680459066554--> · OCD.md |
| 2026-08-23 | `v8.122` | [파일 닻이 frontmatter 로 간다](Changelog/change_log_2026-08-23_v8.122_file_anchor_in_frontmatter.md)<!--r607480002033--> | 042_reference.md §4.3.1<!--r813540782699--> · 040_format.md §4.2<!--r703342184161--> · 041_checks.md §4.6<!--r111260224460--> · templates.md |
| 2026-08-23 | `v8.121` | [사슬 꼭대기는 «채택 범위» 가 정한다](Changelog/change_log_2026-08-23_v8.121_chain_top_by_adoption.md)<!--r853697050563--> | 010_scope.md §1.1 · 020_map.md · 031_chain.md §3.3 · 040_format.md §4.2.5 · 100_adoption.md · templates.md |
| 2026-08-22 | `v8.120` | [숨을 수 없는 자리에는 마커를 쓴다](Changelog/change_log_2026-08-22_v8.120_marker_for_places_that_cannot_hide.md)<!--r363398813126--> | 042_reference.md §4.3.1<!--r813540782699--> — 「마커」 소절 신설 · 자리 표에 5행 |
| 2026-08-22 | `v8.119` | [사슬 문서는 대기열을 가리키지 않는다](Changelog/change_log_2026-08-22_v8.119_chain_docs_do_not_point_at_the_queue.md)<!--r454615261099--> | 030_documents.md §3.0.1 신설 — §3.0 바로 뒤 |
| 2026-08-22 | `v8.118` | [자리가 형태를 정한다](Changelog/change_log_2026-08-22_v8.118_position_defines_the_form.md)<!--r755231238223--> | 042_reference.md §4.3.1<!--r813540782699--> — 소절 신설 · 머리표 교체 |
| 2026-08-22 | `v8.117` | [예정 항목의 숫자는 세는(count) 규칙을 데리고 다닌다](Changelog/change_log_2026-08-22_v8.117_queue_numbers_carry_their_rule.md)<!--r938103560083--> | 032_non_chain.md §3.14<!--r358220900784--> — 「진행 중」 소절 앞에 신설 |
| 2026-08-22 | `v8.116` | [기록 행은 평문을 두고 열쇠만 덧붙인다](Changelog/change_log_2026-08-22_v8.116_record_row_keeps_the_key.md)<!--r932646769267--> | 050_lifecycle.md §5.2.1<!--r827212297369--> — `v8.115` 소절을 대신한다 |
| 2026-08-22 | `v8.115` | [「대상」 기록 행은 접두형을 지킨다](Changelog/change_log_2026-08-22_v8.115_record_row_keeps_the_prefix.md)<!--r596491606519--> | §5.2.1 — 「기계 지시 표시도 링크 보수다」 아래에 소절 신설 |
| 2026-08-22 | `v8.114` | [기계 지시층을 열었다](Changelog/change_log_2026-08-22_v8.114_tag_directive_layer.md)<!--r656906825304--> | §4.3.1 — 「제외 표시」 아래에 **지시층 소절** 신설 |
| 2026-08-22 | `v8.113` | [「유지」는 조항이 아니었다](Changelog/change_log_2026-08-22_v8.113_keep_is_not_a_clause.md)<!--r530928735984--> | §4.3.1 — 「경로는 «파생값» 이다」 소절의 표에서 **「유지」 행을 지웠다** |
| 2026-08-22 | `v8.112` | [기계 지시 표시도 링크 보수다](Changelog/change_log_2026-08-22_v8.112_machine_directive_is_link_repair.md)<!--r532062311040--> | §5.2.1 — 「Tag 부착·갱신도 링크 보수다」 아래에 소절 신설 |
| 2026-08-22 | `v8.111` | [가리킴 규격을 새 파일로 떼고, §4.3.1 을 §4.3.2 로 흡수했다](Changelog/change_log_2026-08-22_v8.111_reference_split_and_path_rule.md)<!--r714029648971--> | [체계 §4.3]<!--r578290112078--> 묶음 전체 — `040_format.md` → `042_reference.md` |
| 2026-08-21 | `v8.110` | [검사 표는 «약속» 만 적는다 · 검사 범위를 다섯 축으로 고쳤다](Changelog/change_log_2026-08-21_v8.110_check_promise_not_procedure.md)<!--r505400732852--> | §4.6 — 검사 아홉의 행 · 「검사 범위」 인용 블록 · 「수명주기 판정」 인용 블록 |
| 2026-08-21 | `v8.109` | [「별명은 유일하다」를 철회했다](Changelog/change_log_2026-08-21_v8.109_alias_is_not_unique.md)<!--r297939156096--> | §4.3.2 — 표기 표 「별명」 행 · 「별명은 «유일하다»」 소절 · 사전 절 |
| 2026-08-21 | `v8.108` | [낱말을 셋으로 가르고, 배포본 규정을 넣었다](Changelog/change_log_2026-08-21_v8.108_tag_word_and_deploy.md)<!--r631326378989--> | §4.3.2 — 낱말 구분 표 신설 · 「배포본은 닻을 갖지 않는다」 신설 |
| 2026-08-20 | `v8.107` | [코드 span 표기는 군더더기가 됐다](Changelog/change_log_2026-08-20_v8.107_span_is_redundant.md)<!--r600146476427--> | §4.3.2 「코드 span 표기는 «군더더기» 가 됐다」 신설 |
| 2026-08-20 | `v8.106` | [별명은 유일하고 `[` 를 담지 않는다](Changelog/change_log_2026-08-20_v8.106_alias_is_unique.md)<!--r505210033283--> | §4.3.2 표기 표 「별명」 행 · 「별명은 «유일하다»」 신설 |
| 2026-08-20 | `v8.105` | [별명이 문서명을 담고 접두를 뗀다](Changelog/change_log_2026-08-20_v8.105_alias_carries_prefix.md)<!--r434244426146--> | §4.3.2 「별명이 문서명 + 절을 담는다」·「사전은 사람이 정하는 값을 담는다」 신설 · 표기 표 참조 행 |
| 2026-08-20 | `v8.104` | [자리도 본보기가 된다](Changelog/change_log_2026-08-20_v8.104_place_as_example.md)<!--r294210307312--> | §5.4 「자리도 본보기가 된다」 신설 |
| 2026-08-20 | `v8.103` | [파일 참조도 Tag 로 가리킨다](Changelog/change_log_2026-08-20_v8.103_tag_file_reference.md)<!--r535820658342--> | §4.3.2 「파일을 가리킬 때」 신설 · §4.10 「갈래가 둘이다」 신설 및 제목 개정 |
| 2026-08-19 | `v8.102` | [짝 문서가 절 번호 대신 «이름» 을 쓴다](Changelog/change_log_2026-08-19_v8.102_twin_names_not_numbers.md)<!--r750729103577--> | 체계 §4 머리 · `templates.md` 제목 15 · 규칙 참조 19 |
| 2026-08-19 | `v8.101` | [부록 A 를 A-1·A-5 로 줄였다](Changelog/change_log_2026-08-19_v8.101_appendix_a_trim.md)<!--r426059078267--> | 체계 부록 A · `Project_Task` 예정 7 |
| 2026-08-19 | `v8.100` | [3·4순위 결정 근거를 ADR 로 뗐다](Changelog/change_log_2026-08-19_v8.100_adr_extraction_2.md)<!--r421707863431--> | 체계 §4.14.2 · §3.3.1 · `Decisions/README.md` |
| 2026-08-19 | `v8.99` | [결정 근거 둘을 ADR 로 뗐다 · 지도 결손을 메웠다](Changelog/change_log_2026-08-19_v8.99_adr_extraction.md)<!--r434081170689--> | 체계 §4.2.0<!--r227778700382--> · §5.4 · `Decisions/README.md` |
| 2026-08-19 | `v8.98` | [앵커 금지를 검사가 잰다](Changelog/change_log_2026-08-19_v8.98_anchor_check.md)<!--r716876097049--> | 체계 §5.6[검사목록]<!--r111260224460--> `E3` 행 · §4.3.1 앵커 행 |
| 2026-08-19 | `v8.97` | [`§3` 재번호가 닿지 않은 자리를 정리했다](Changelog/change_log_2026-08-19_v8.97_renumber_fallout.md)<!--r362942013525--> | `짝 문서` 절 번호·앵커 · `체계 §4.1`~`§3.15` 잔여 참조 · `체계 §5.6` 제목 |
| 2026-08-19 | `v8.96` | [`§3` 계열을 V-model 순서로 다시 매겼다](Changelog/change_log_2026-08-19_v8.96_section3_renumber.md)<!--r645429417180--> | `체계 §4.1`~`§3.14` **38개 절** — 한 칸씩 밀었다 |
| 2026-08-19 | `v8.95` | [열쇠는 코드 span «밖» 에 둔다](Changelog/change_log_2026-08-19_v8.95_key_outside_code_span.md)<!--r404676851124--> | `체계 §5.3.2` 제외 규칙 — 인라인 코드 span |
| 2026-08-19 | `v8.94` | [설계 항목 ID 를 요구 ID 와 병기해도 된다](Changelog/change_log_2026-08-19_v8.94_design_id_co_notation.md)<!--r863172543177--> | `체계 §5.2.5` — 「병기」 행 신설 |
| 2026-08-19 | `v8.93` | [제외 표시의 «자리» 를 표 안에서 정했다](Changelog/change_log_2026-08-19_v8.93_skip_mark_in_table.md)<!--r749773204037--> | `체계 §5.3.2` 제외 표시 — 「자리」 행 신설 |
| 2026-08-19 | `v8.92` | [추적 ID 에 닻을 심고 `WP` 계열을 열었다](Changelog/change_log_2026-08-19_v8.92_id_anchors_and_wp.md)<!--r775327070840--> | `체계 §5.3.2` 추적 ID 덩이(하위 절 둘 신설) · `체계 §6.2.1` 한 문단 |
| 2026-08-19 | `v8.91` | [동기화 범위와 제외 표시를 규격에 적었다](Changelog/change_log_2026-08-19_v8.91_sync_scope_and_skip.md)<!--r742510521770--> | `체계 §5.3.2` — 하위 절 둘 신설(동기화 범위 · 제외 표시) |
| 2026-08-19 | `v8.90` | [「사용자가 시점을 지시한다」의 출처를 바로잡았다](Changelog/change_log_2026-08-19_v8.90_scope_boundary_fix.md)<!--r390566908390--> | `체계 §6.4` — 「규모가 한 세션을 넘는다」 예외의 대응 칸 |
| 2026-08-19 | `v8.89` | [이행 정책 인용을 체계 §6.4 로 돌렸다](Changelog/change_log_2026-08-19_v8.89_policy_citations_repointed.md)<!--r198756804916--> | `체계 §4.1` · `체계 §4.7` · `체계 §5.2` — 「소급」 절의 인용처 |
| 2026-08-19 | `v8.88` | [표기 규칙에서 이행 정책을 뺐다](Changelog/change_log_2026-08-19_v8.88_notation_policy_moved.md)<!--r636395385549--> | `체계 §1.1` · `체계 §1.2` · `체계 §1.2.1` — 옛 문서 처리를 `체계 §6.4` 로 넘겼다 |
| 2026-08-19 | `v8.87` | [규정이 바뀌면 «그때» 전면 개편한다](Changelog/change_log_2026-08-19_v8.87_reform_scope.md)<!--r304299721631--> | `체계 §6.4`(신설) — 개편 범위의 판정 |
| 2026-08-18 | `v8.86` | [참조의 열쇠를 숨은 번호로, 박제에도 붙인다](Changelog/change_log_2026-08-18_v8.86_ref_hidden_key.md)<!--r568723461798--> | `체계 §5.3.2` 참조 표기 · `체계 §6.2.1` 링크 보수의 범위 |
| 2026-08-18 | `v8.85` | [「Unit Implementation」이라는 옛 이름을 뺐다](Changelog/change_log_2026-08-18_v8.85_unit_naming.md)<!--r592801898472--> | `체계 §4.4` · `체계 §4.5` — 제목과 경로 |
| 2026-08-18 | `v8.84` | [사전이 추적 ID 도 담는다](Changelog/change_log_2026-08-18_v8.84_tag_id_index.md)<!--r881893181338--> | `체계 §5.3.2` — 사전이 담는 것 |
| 2026-08-18 | `v8.83` | [이름 사전은 여럿일 수 있다](Changelog/change_log_2026-08-18_v8.83_multi_tag_dictionary.md)<!--r137245965864--> | `체계 §5.3.2` — 사전의 배치 규격 |
| 2026-08-18 | `v8.82` | [절을 «이름» 으로 가리킨다 (Tag)](Changelog/change_log_2026-08-18_v8.82_section_tags.md)<!--r447517194754--> | `체계 §5.3.2`(신설) · `§4.2.0` 에 `tag_index` 한 행 |
| 2026-08-18 | `v8.81` | [Phase 번호는 Feature 안에서 유일하다](Changelog/change_log_2026-08-18_v8.81_phase_number_space.md)<!--r351280742965--> | `체계 §4.12.3` — 「자리」 표에 **번호 공간** 행 · 근거 노트 · **짝 문서 §3.14** |
| 2026-08-17 | `v8.80` | [`§helper` 도구 ID 는 «가리켜질 때» 다](Changelog/change_log_2026-08-17_v8.80_conditional_helper_ids.md)<!--r267954419898--> | 체계 §4.2.5<!--r619387331328--> 한 구절 |
| 2026-08-17 | `v8.79` | [이행표를 규격으로 승격했다 (기계도 읽는다)](Changelog/change_log_2026-08-17_v8.79_mapping_table_spec.md)<!--r324778986637--> | 체계 **§3.3.2 신설** |
| 2026-08-17 | `v8.78` | [frontmatter 목록은 여러 줄에 걸쳐도 된다](Changelog/change_log_2026-08-17_v8.78_multiline_fm_list.md)<!--r989345108896--> | 체계 §4.2<!--r703342184161--> · 짝 문서 |
| 2026-08-17 | `v8.77` | [조건부 필수 행 · 라벨은 «낱말 포함»](Changelog/change_log_2026-08-17_v8.77_conditional_header_rows.md)<!--r555973001112--> | 체계 §4.1.1<!--r561244327749--> — 두 곳 |
| 2026-08-17 | `v8.76` | [특수 용도 ID 를 만들지 않는다](Changelog/change_log_2026-08-17_v8.76_no_special_ids.md)<!--r361672570767--> | 체계 §4.2.5<!--r619387331328--> — 두 줄 |
| 2026-08-17 | `v8.75` | [요구를 넓히지 않고 신설한다 · 구체적으로 적는다](Changelog/change_log_2026-08-17_v8.75_requirement_granularity.md)<!--r465012246450--> | 체계 **§3.2.2 신설** · §4.2.5(머리글 표로 옮기지 않는다) |
| 2026-08-17 | `v8.74` | [설계 항목 ID `DD-<약칭>-NN`](Changelog/change_log_2026-08-17_v8.74_design_item_ids.md)<!--r414893972870--> | 체계 §4.2.5<!--r619387331328--> · §4.1.1 · 짝 문서 · `check_docs.py` · `ADR-DS-0014` |
| 2026-08-17 | `v8.73` | [`sdd_top` 신설 · 형태를 «머리글 행» 으로](Changelog/change_log_2026-08-17_v8.73_sdd_top_form.md)<!--r507469839504--> | 체계 §3.3.1<!--r153137256415--> · §3.13.1 · §4.2.0 · §4.2.4 · §4.2.5 · §5.2 · 짝 문서 · `check_docs.py` |
| 2026-08-17 | `v8.72` | [`implements` 는 «바로 위» 를 가리킨다](Changelog/change_log_2026-08-17_v8.72_implements_one_step_up.md)<!--r945852825424--> | 체계 §4.2<!--r703342184161--> · **§4.2.5 신설** · `templates.md` |
| 2026-08-17 | `v8.71` | [항목 파일에 「경위」 행을 두고 검사를 그 자리로 옮겼다](Changelog/change_log_2026-08-17_v8.71_completed_entry_trace.md)<!--r336133971749--> | 체계 §3.12.2<!--r242670707620--> · §4.6(`D9` 신설 · `W13` 확장) · `templates.md` |
| 2026-08-17 | `v8.70` | [`Unit` 과 `module` 을 축으로 갈랐다](Changelog/change_log_2026-08-17_v8.70_unit_module_split.md)<!--r682495367112--> | 체계 §1 · §1.1 · §1.2 · §1.3 · §2 · §3.0 · §3.3.1 · §3.4 · §3.6.1 · §3.7.1 · §4.5.5 · §4.9 · §4.10 · 부록 A · 용어 · `templates.md` |
| 2026-08-17 | `v8.69` | [진입점은 `moc`, 짝 문서는 `template`](Changelog/change_log_2026-08-17_v8.69_type_moc_template.md)<!--r152344895771--> | 체계 §4.2.0<!--r227778700382--> · §4.2.2 · §4.2.4 · §5.2 · §3.14 · `templates.md` |
| 2026-08-16 | `v8.68` | [새 `type` 을 실물에 붙이고 옛 값을 회수했다](Changelog/change_log_2026-08-16_v8.68_type_attachment.md)<!--r695631552477--> | 5루트 문서 **732건** · 체계 §4.2.0<!--r227778700382-->·§4.2.2 · `check_docs.py` · `doc-work` |
| 2026-08-16 | `v8.67` | [`type`·`status` 규격을 코드가 받게 했다](Changelog/change_log_2026-08-16_v8.67_type_status_enforcement.md)<!--r430449833510--> | 체계 §4.2.0<!--r227778700382--> · §4.2.1 · §4.6 · `check_docs.py` 외 3개 · skill 둘 · `SDD §2.3` |
| 2026-08-16 | `v8.66` | [완료 «분리 방식» 을 검사가 보게 했다](Changelog/change_log_2026-08-16_v8.66_split_checks.md)<!--r151710304859--> | 체계 §3.12.2<!--r242670707620--> · §4.6 · `check_docs.py` · `gen_module_task.py` · skill 둘 |
| 2026-08-16 | `v8.65` | [`v8.63`·`v8.64` 의 파급을 보수했다](Changelog/change_log_2026-08-16_v8.65_propagation_sweep.md)<!--r615488148861--> | 체계 §4.12 · §5.2 · §4.2.0 · §4.6 · §2 · §1.3 · README · `98_glossary` · `templates.md` · skill 둘 |
| 2026-08-16 | `v8.64` | [구간 마감을 기계가 알린다](Changelog/change_log_2026-08-16_v8.64_section_rollover.md)<!--r693311092542--> | 체계 §5.6 표(`W12` 신설) · §3.13.2 |
| 2026-08-16 | `v8.63` | [완료 항목이 «파일 하나»가 된다](Changelog/change_log_2026-08-16_v8.63_completed_per_entry.md)<!--r287442705595--> | 체계 §3.12.2<!--r242670707620--> · §3.13.2 · §4.2.0 · §4.2.4 · `templates.md` |
| 2026-08-16 | `v8.62` | [`glossary` 도 변경이력을 갖는다](Changelog/change_log_2026-08-16_v8.62_glossary_keeps_changelog.md)<!--r666119839879--> | 체계 §4.2.4<!--r105895485722--> — `type` × 최상위 구역 표 |
| 2026-08-16 | `v8.61` | [전수 정독이 찾은 13건을 보수했다](Changelog/change_log_2026-08-16_v8.61_full_read_repair.md)<!--r103428416525--> | 규칙 파일 **13개** 말미 · 체계 §5.2<!--r311804512308--> · §4.2.4 · §3.0 · §2 · `98_glossary` · `CHANGELOG` |
| 2026-08-16 | `v8.60` | [`v8.58`·`v8.59` 의 파급을 보수했다](Changelog/change_log_2026-08-16_v8.60_propagation_repair.md)<!--r706032679676--> | 체계 §4.1.1<!--r561244327749--> · §4.2.0 · §4.2.1 · §4.2.2 · §4.2.3 · §4.2.4 · §5.2 · §3.14 · §4.6 예시 · §2 · §3.0 · §11 · `templates.md` |
| 2026-08-16 | `v8.59` | [「특수 구역」을 정의하고 구역을 두 층으로 나눴다](Changelog/change_log_2026-08-16_v8.59_zone_two_layers.md)<!--r302617034343--> | 체계 §5.2<!--r311804512308--> · §4.2.4 이름 · `980_glossary.md` |
| 2026-08-16 | `v8.58` | [`type` 을 문서 종류로, `status` 를 축으로 갈랐다](Changelog/change_log_2026-08-16_v8.58_type_by_document_kind.md)<!--r423047531037--> | 체계 §4.2<!--r703342184161--> · **§4.2.0 신설** · §4.2.1 · §4.2.2 · **§4.2.3·§4.2.4 신설** · §4.1.1 · §5.2 · `templates.md` |
| 2026-08-16 | `v8.57` | [`§1 진행 중` 의 축을 「닫히는가」로 바로잡았다](Changelog/change_log_2026-08-16_v8.57_running_section_link_target.md)<!--r674675317809--> | 체계 §3.12.1<!--r989667223799--> — `Project_Task` 「진행 중」 행의 링크 대상 |
| 2026-08-16 | `v8.56` | [`§1 진행 중` 에는 「끝나는 작업」만 둔다](Changelog/change_log_2026-08-16_v8.56_running_section_finite_only.md)<!--r185193894211--> | 체계 §3.12.1<!--r989667223799--> — `Project_Task` 양식 표의 §1 행 |
| 2026-08-15 | `v8.55` | [이번 판들의 파급을 보수했다](Changelog/change_log_2026-08-15_v8.55_consistency_sweep.md)<!--r750450159993--> | 체계 §5.2<!--r311804512308--> 표 · `98_glossary` · §3.7.3 표기 · §2 지도 · 진입점 대응표 · `updated` 3건 |
| 2026-08-15 | `v8.54` | [`§3.7.3` 의 근거를 실측으로 바꾸고 검사 `D8` 을 붙였다](Changelog/change_log_2026-08-15_v8.54_implementation_no_walkthrough_check.md)<!--r736149585848--> | 체계 §4.7.3 근거 문단 · §4.6 표에 `D8` |
| 2026-08-15 | `v8.53` | [`§5` 를 판정하고 경위 링크를 걸었다](Changelog/change_log_2026-08-15_v8.53_lifecycle_rationale_link.md)<!--r452751973401--> | 체계 §5.3<!--r667619027834--> (b) — 경위 링크 1건 |
| 2026-08-15 | `v8.52` | [`Unit_Task` 를 검사가 «본다» · 검사 `D7` 신설](Changelog/change_log_2026-08-15_v8.52_unit_task_checks.md)<!--r637140065054--> | 체계 §5.6 표 한 행(`D7`) · **§3.13.2 「기계는 어디까지 보나」 신설** · 두 skill 절 |
| 2026-08-15 | `v8.51` | [흡수된 Unit 의 `Unit_Task.md` 규격](Changelog/change_log_2026-08-15_v8.51_unit_task_spec.md)<!--r430387799288--> | 체계 §1.3<!--r639647583761--> 표 한 행 · **§3.13.2 신설** · `templates` 작성예시 |
| 2026-08-15 | `v8.50` | [규칙과 검사를 「전수로」 잇지 않는다](Changelog/change_log_2026-08-15_v8.50_no_exhaustive_rule_check_link.md)<!--r715725738799--> | 체계 §5.6 머리에 **한 문단** |
| 2026-08-15 | `v8.49` | [문서 지도에 규칙 데이터와 체계 폴더를 넣었다](Changelog/change_log_2026-08-15_v8.49_map_adds_rule_data.md)<!--r579067580746--> | 체계 §3 문서 지도에 **세 줄** |
| 2026-08-15 | `v8.48` | [항목 길이는 «본문» 으로 센다(count)](Changelog/change_log_2026-08-15_v8.48_task_item_length_metric.md)<!--r106458612620--> | 체계 §3.12.1<!--r989667223799--> (4) 계측 명시 · §3.12.2 (4) **정정** |
| 2026-08-14 | `v8.47` | [세션 handoff 가 닫히지 않던 규칙 공백을 메웠다](Changelog/change_log_2026-08-14_v8.47_handoff_rule_gaps.md)<!--r970390662107--> | 체계 §1.4<!--r531007037728--> 세 곳 · `ADR-DS-0011` §1.1 · `templates.md` §1.4 |
| 2026-08-14 | `v8.46` | [체계 §4 을 셋으로 갈랐다 (입구 · 사슬 · 사슬 밖)](Changelog/change_log_2026-08-14_v8.46_split_section_3.md)<!--r868039344559--> | 체계 §4 → `030_documents.md`(입구) · `031_chain.md` · `032_non_chain.md` |
| 2026-08-14 | `v8.45` | [§4.6 을 떼어 `040_format.md` 를 cap 안으로 넣었다](Changelog/change_log_2026-08-14_v8.45_split_section_4_6.md)<!--r272752239602--> | 체계 §5.6 → `041_checks.md` · 진입점 대응표 한 행 |
| 2026-08-14 | `v8.44` | [닫힌 예정 번호를 가리키는 것을 검사가 본다](Changelog/change_log_2026-08-14_v8.44_check_d6_queue_reference.md)<!--r543538668408--> | 체계 §5.6 검사 표에 **`D6`** 한 행 |
| 2026-08-14 | `v8.43` | [산출물이 둘 이상의 자리에 걸칠 때를 정했다](Changelog/change_log_2026-08-14_v8.43_cross_cutting_work.md)<!--r223959153374--> | 체계 §4.7.8 신설 |
| 2026-08-14 | `v8.42` | [「손댈 때 함께」가 닿지 않는 자리를 규칙이 스스로 말하게 했다](Changelog/change_log_2026-08-14_v8.42_fix_when_touched_blind_spot.md)<!--r572651912756--> | 체계 §0.1<!--r157026667174--> — 「일괄 치환하지 않는다」 문단에 사각지대 한 덩어리 |
| 2026-08-13 | `v8.41` | [작업의 «마감 시점» 을 정의했다](Changelog/change_log_2026-08-13_v8.41_work_closing_moment.md)<!--r760029094698--> | 체계 §4.7.7 신설 · §5.2 표 한 칸(링크) |
| 2026-08-13 | `v8.40` | [`task` 두 문서에 **읽을 경로**를 냈다](Changelog/change_log_2026-08-13_v8.40_task_docs_read_path.md)<!--r652610941750--> | 진입점 §1(어디를 볼 것인가 — 행 1개 · 주석 1블록) |
| 2026-08-13 | `v8.39` | [검사 `D4` 신설 · `check_all` 단계를 skill 절과 대조한다](Changelog/change_log_2026-08-13_v8.39_check_d4_step_registry.md)<!--r591546176724--> | 체계 §5.6(`D4` 행) |
| 2026-08-09 | `v8.38` | [`Work_Task` 를 **Phase 별 폴더**로](Changelog/change_log_2026-08-09_v8.38_work_task_per_phase.md)<!--r384974791330--> | 체계 §3.12.3<!--r781179298565--> 신설 · §4.6 의 **`W3`·`D2`** 설명 |
| 2026-08-09 | `v8.37` | [배치 판정에서 **조건을 예시 앞으로** 옮겼다](Changelog/change_log_2026-08-09_v8.37_axis_before_examples.md)<!--r367684498541--> | 체계 §4.7 판별 기준 표 |
| 2026-08-09 | `v8.36` | [`SDD_Top` 을 **진입점**으로도 세울 수 있게 했다](Changelog/change_log_2026-08-09_v8.36_sdd_top_entry.md)<!--r793443466813--> | 체계 §4.3 · §3.3.1 — SDD 경로와 분리 기준 |
| 2026-08-09 | `v8.35` | [핵심 원칙에 **둘**을 더했다 (넷 → 여섯)](Changelog/change_log_2026-08-09_v8.35_two_more_principles.md)<!--r672904663886--> | 체계 문서맵 머리글 「핵심 원칙」 |
| 2026-08-09 | `v8.34` | [ID **자릿수**를 체계가 정하지 않는다](Changelog/change_log_2026-08-09_v8.34_id_width_to_project.md)<!--r857575719316--> | 체계 §4.2 · §3.2.1 · 짝 문서 |
| 2026-08-09 | `v8.33` | [ID 자릿수를 정하고 `OC-NNNN` 계열을 열었다](Changelog/change_log_2026-08-09_v8.33_id_scheme.md)<!--r358622986643--> | 체계 §4.2 · §3.2.1 · 짝 문서 |
| 2026-08-08 | `v8.32` | [`SKILL.md` 는 frontmatter 규격 밖이다](Changelog/change_log_2026-08-08_v8.32_skill_md_frontmatter_exempt.md)<!--r499581789355--> | 체계 §4.2<!--r703342184161--> — 규격 표 아래 면제 한 덩어리 |
| 2026-08-08 | `v8.31` | [`Project_Task` 서술의 「완료 구역」을 「누적 구역」으로 넓혔다](Changelog/change_log_2026-08-08_v8.31_project_task_no_changelog.md)<!--r916856816557--> | 체계 §3 지도 · §3.12 · §5.2 · 짝 문서 |
| 2026-08-08 | `v8.30` | [변경이력의 **이름**을 규격으로 못 박았다](Changelog/change_log_2026-08-08_v8.30_changelog_heading_word.md)<!--r275425119826--> | 체계 §4.1<!--r682374265893--> — 위치 규정 바로 뒤에 「이름」 한 덩어리 |
| 2026-08-08 | `v8.29` | [혼재가 없으면 「분리만」 한다 · 변경이력은 `L1` 예외](Changelog/change_log_2026-08-08_v8.29_split_without_index.md)<!--r294051828212--> | 체계 §4.1<!--r682374265893--> 예외(형태 둘) · §4.6(`L1`) |
| 2026-08-08 | `v8.28` | [누적 구역이 커지면 폴더로 뺀다 (`Project_Task` §3)](Changelog/change_log_2026-08-08_v8.28_accumulated_zone_split.md)<!--r755670495166--> | 체계 §4.12 · **§3.12.2 신설** · §3.12.1 · §3.14 · §4.1 · §4.6(`W8`·`W4`) · §5.2 · 체계 §3 · 짝 문서 |
| 2026-08-07 | `v8.27` | [머리글 표의 수명주기를 **규격으로 세웠다**(승격은 기각)](Changelog/change_log_2026-08-07_v8.27_header_table_lifecycle.md)<!--r611150949142--> | `체계 §6.2`(문단 신설 · 표 2행) · `체계 §5.1.1`(정정) · 짝 문서(공통 골격) |
| 2026-08-07 | `v8.26` | [진입점 §1 의 **두 「고친다」를 갈랐다**](Changelog/change_log_2026-08-07_v8.26_split_two_fix_rows.md)<!--r112235093081--> | 진입점 §1(어디를 볼 것인가 표 · 겹침 규칙) |
| 2026-08-07 | `v8.25` | [짝 문서에 **공통 골격(머리글 표)** 을 넣고, 체계 §6.2 연결을 보충했다](Changelog/change_log_2026-08-07_v8.25_header_table_template.md)<!--r675461029144--> | `체계 §5.1.1` · 짝 문서(머리글 표 · `source:` · 공통 골격 절) |
| 2026-08-07 | `v8.24` | [머리글 표를 **규격으로 세웠다**(체계 §5.1.1 신설)](Changelog/change_log_2026-08-07_v8.24_header_table_spec.md)<!--r573421286522--> | `체계 §5.1` · `체계 §5.1.1`(신설) · 결정 지도 · `ADR-DS-0013`(신설) |
| 2026-08-07 | `6차` | [검사 W11 신설 — 진행 중인데 그 작업이 끝나 있다](Changelog/change_log_2026-08-07_6th_check_w11_closed_while_running.md)<!--r786353189443--> | `체계 §5.6` |
| 2026-08-07 | `5차` | [검사 W10 신설 — 파일명·폴더명이 영문인가](Changelog/change_log_2026-08-07_5th_check_w10_ascii_names.md)<!--r367205601994--> | `체계 §5.6` |
| 2026-08-06 | `v8.23` | [전수 정합성 점검에서 나온 결함 9건을 고쳤다](Changelog/change_log_2026-08-06_v8.23_consistency_audit_fixes.md)<!--r720190689970--> | `체계 §1` · `체계 §4` · `체계 §5` · `체계 §6` · 용어 요약표 · 부록 A · 짝 문서 |
| 2026-08-06 | `v8.22` | [「갱신 내용」 구역을 없애고, 계획서 §1~§3 을 갈라 옮겼다](Changelog/change_log_2026-08-06_v8.22_drop_update_section.md)<!--r737198279831--> | `체계 §5.1` · 짝 문서 §3.1·§3.4 · `SDD` §6 · `SyRS` §0<!--r605496512559--> · 계획서 2건 |
| 2026-08-06 | `v8.21` | [계획서 본문에 과거를 남기지 않는다 · v8.20 을 **좁혔다**](Changelog/change_log_2026-08-06_v8.21_no_past_in_plan_body.md)<!--r518087233558--> | `체계 §4.4`(신설) · `체계 §6.2`(v8.20 을 좁힘) · `rule_monitoring` 계획서 §4 |
| 2026-08-06 | `v8.20` | [계획서의 **「착수 시점」 구역**을 박제로 등재했다](Changelog/change_log_2026-08-06_v8.20_plan_frozen_region.md)<!--r766952597898--> | `체계 §6.2`(수명주기 표 · 계획서 행) |
| 2026-08-06 | `v8.19` | [`SDD` ↔ 계획서 경계를 **시간축**으로 다시 그었다](Changelog/change_log_2026-08-06_v8.19_sdd_plan_boundary.md)<!--r151273456035--> | `체계 §4.0` · `체계 §4.3` · `체계 §4.3.1` · `체계 §4.13` |
| 2026-08-06 | `v8.18` | [`type: index` 신설 · 색인을 `log` 에서 떼어냈다](Changelog/change_log_2026-08-06_v8.18_index_doc_type.md)<!--r907234763593--> | `체계 §5.2` · `체계 §5.2.2` · `체계 §6.2` · `체계 §4.14` · `scripts/check_docs.py` |
| 2026-08-06 | `v8.17` | [`STALE` 이 「`source:` 도 보라」고 함께 말한다](Changelog/change_log_2026-08-06_v8.17_stale_asks_about_source.md)<!--r759346800970--> | `체계 §5.4` · `SDD` §4.2 · `scripts/check_doc_staleness.py` |
| 2026-08-06 | `v8.16` | [짝 문서의 낡은 포인터 둘을 고치고 변경이력을 색인으로 넘겼다](Changelog/change_log_2026-08-06_v8.16_pair_doc_pointers_and_changelog.md)<!--r701069279441--> | 짝 문서(머리글 표 · `source:` · 변경이력 구역) |
| 2026-08-06 | `v8.15` | [진입점의 결정 근거를 `Decisions/` 로 뽑았다](Changelog/change_log_2026-08-06_v8.15_entry_point_rationale.md)<!--r815599924279--> | 진입점(머리글 · §1 주석 · §3 · 용어 요약표) · 결정 지도 |
| 2026-08-06 | `v8.14` | [나머지 규칙 파일의 결정 근거를 `Decisions/` 로 뽑았다](Changelog/change_log_2026-08-06_v8.14_extract_rationale_remaining.md)<!--r486594026114--> | `체계 §1.2.1` · `체계 §2.4` · `체계 §5.2` · `체계 §5.2.1` · `체계 §5.2.2` · 결정 지도 |
| 2026-08-06 | `v8.13` | [읽기 범위의 **기본값**을 「전부」로 뒤집었다](Changelog/change_log_2026-08-06_v8.13_read_scope_default.md)<!--r383321904046--> | 진입점 §1(표 · 주석) |
| 2026-08-06 | `v8.12` | [진입점에 「판정할 때」를 열고, 낡은 요약 셋을 걷었다](Changelog/change_log_2026-08-06_v8.12_entry_point_read_scope.md)<!--r955203040673--> | 진입점(머리글 표 · §1 · §2 · §3) · `체계 §6.2`(잘못된 인용 정정) |
| 2026-08-06 | `v8.11` | [검사 `R2` 신설: 가리키는 절이 실재하는지 본다](Changelog/change_log_2026-08-06_v8.11_check_r2_section_refs.md)<!--r969962135251--> | `체계 §5.6`(검사 표) · `체계 §5.3.1`(예시 정정) · `체계 §1.2.1` · `체계 §2.2` |
| 2026-08-06 | `v8.10` | [「폴더가 된 문서」 규격을 체계 §5 에서 체계 §4 으로 옮겼다](Changelog/change_log_2026-08-06_v8.10_foldered_doc_spec_to_section3.md)<!--r863764069627--> | `체계 §4.14`(신설) · `체계 §5.1` · `체계 §5.1.1`(제거) · `체계 §5.3.1` · 짝 문서 §3.9·§3.14 |
| 2026-08-05 | `v8.9` | [「폴더가 된 문서」의 구조를 규격으로 세웠다](Changelog/change_log_2026-08-05_v8.9_foldered_doc_spec.md)<!--r949329322470--> | `체계 §5.1.1`(신설) · `체계 §4.9` · `체계 §6` · `체계 §2`(링크 2건) |
| 2026-08-05 | `v8.8` | [체계 §4·§4 의 결정 근거를 `Decisions/` 로 뽑았다](Changelog/change_log_2026-08-05_v8.8_extract_rationale_sections_3_4.md)<!--r682320278106--> | `체계 §4.7` · `체계 §4.7.3` · `체계 §4.11.2` · `체계 §5.1` · `체계 §5.6` |
| 2026-08-05 | `v8.7` | [정합성 감사에서 나온 4건을 고쳤다](Changelog/change_log_2026-08-05_v8.7_consistency_audit_fixes.md)<!--r858336301026--> | `체계 §5.1` · 진입점 · `documents/README.md` |
| 2026-08-05 | `v8.6` | [Project_Task 의 「완료」와 「예정」이 자리를 바꿨다](Changelog/change_log_2026-08-05_v8.6_project_task_section_order.md)<!--r320083896551--> | `체계 §4.12.1` · `체계 §5.6`(W8) · `체계 §6.2` · 짝 문서 §3.12 |
| 2026-08-05 | `v8.5` | [stub 2개를 지우고 「링크 보수」를 규격으로 세웠다](Changelog/change_log_2026-08-05_v8.5_drop_stubs_link_repair.md)<!--r642500867751--> | `체계 §6.2.1`(신설) · `체계 §5.10` · 루트 배치 |
| 2026-08-05 | `v8.4` | [사슬 ID 를 SR 로 바로잡고, 색인 대조를 검사에 넣었다](Changelog/change_log_2026-08-05_v8.4_chain_id_and_link_checks.md)<!--r619118410179--> | `체계 §4.7.1` · `체계 §5.2` · 짝 문서 §3.2.1~§3.6 |
| 2026-08-05 | `v8.3` | [SyRS 절을 신설하고 변경이력 색인 생성기를 붙였다](Changelog/change_log_2026-08-05_v8.3_syrs_section_and_index_generator.md)<!--r639258571056--> | `체계 §4.2.1` · `체계 §5.6`(D3) · 진입점 |
| 2026-08-05 | `v8.2` | [진입점·짝 문서를 폴더 안으로, 변경이력을 «변경 하나 = 파일 하나» 로](Changelog/change_log_2026-08-05_v8.2_relocate_and_changelog_files.md)<!--r113969949622--> | 체계 배치 · `체계 §5.10` |
| 2026-08-05 | `v8.1` | [규칙 파일 13개의 이름을 한글에서 영문으로 바꾸고 체계 §5.7 을 고쳤다](Changelog/change_log_2026-08-05_v8.1_rename_ascii_filenames.md)<!--r196954425023--> | `체계 §5.7` |
| 2026-08-05 | `v8.0` | [한 파일을 진입점 + 규칙 파일 9개 + Decisions + CHANGELOG 로 갈랐다](Changelog/change_log_2026-08-05_v8.0_split_into_folder.md)<!--r857801451990--> | 체계 전체 구조 |
| 2026-08-04 | `v7.33` | [체계 §1.2.1 에 «적용 범위» 를 더했다 — .md 로 한정되지 않는다](Changelog/change_log_2026-08-04_v7.33_notation_symbol_scope.md)<!--r717120812650--> | `체계 §1.2.1` |
| 2026-08-04 | `v7.32` | [체계 §1.2.1 신설 — 색 원 계열(🟡🟢⬜)은 «상태» 전용이다](Changelog/change_log_2026-08-04_v7.32_notation_color_state_only.md)<!--r336598644629--> | `체계 §1` · `체계 §1.2` · `체계 §1.2.1` · `체계 §6` |
| 2026-08-04 | `5차` | [검사 D3 신설 — 검사 코드 전수 목록을 기계가 대조한다](Changelog/change_log_2026-08-04_5th_check_d3_registry.md)<!--r953207790319--> | — |
| 2026-08-04 | `3차` | [검사 W9 신설 · 출력 스타일에 색 원 규칙 배치](Changelog/change_log_2026-08-04_3rd_check_w9_color_circle.md)<!--r356400965520--> | `체계 §1.2.1` · `체계 §3.1` |
| 2026-08-04 | `2차` | [documents/ 전량에 체계 §1.2.1 과 작업 원칙 WP-30WP-30 을 이행했다](Changelog/change_log_2026-08-04_2nd_apply_color_rule_all_docs.md)<!--r957434494142--> | `체계 §1.2.1` |
| 2026-08-03 | `v7.31` | [체계 링크규칙 신설 — 다른 문서의 절을 가리킬 때 «절마다 한 번은 링크»한다](Changelog/change_log_2026-08-03_v7.31_link_cross_doc_section.md)<!--r889843740951--> | `체계 §1.1` · `체계 §5.3.1` · `체계 §5.9` · `체계 §7` |
| 2026-08-03 | `v7.30` | [체계 §5.4 의 source: 규격을 실측으로 다시 세웠다](Changelog/change_log_2026-08-03_v7.30_source_field_spec.md)<!--r188473382099--> | `체계 §5.2.2` · `체계 §5.4` |
| 2026-08-03 | `v7.29` | [체계 §5.4 를 실물에 맞췄다](Changelog/change_log_2026-08-03_v7.29_source_field_align.md)<!--r208547029364--> | `체계 §5.2` · `체계 §5.3` · `체계 §5.4` |
| 2026-08-03 | `v7.28` | [boundary 뜻의 「경계」를 영어로 바꿨다](Changelog/change_log_2026-08-03_v7.28_boundary_term_english.md)<!--r841972414036--> | `체계 §1.1` · `체계 §2.1` · `체계 §4.2` · `체계 §4.11.2` · `체계 §5.4` |
| 2026-08-03 | `v7.27` | [체계 §4.0 을 신설해 네 문서를 나란히 세웠다](Changelog/change_log_2026-08-03_v7.27_four_docs_side_by_side.md)<!--r746378124093--> | `체계 §4.0` · `체계 §4.3` · `체계 §4.7.1` · `체계 §4.7.2` · `체계 §4.13` · `체계 §5.3` |
| 2026-08-03 | `v7.26` | [체계 §2.4 에 「닫으면 링크가 깨진다」를 넣었다](Changelog/change_log_2026-08-03_v7.26_handoff_close_link.md)<!--r425025296826--> | `체계 §2.4` · `체계 §6.2` |
| 2026-08-02 | `v7.25` | [체계 §1.2 신설 — 기호를 쓰면 그 문서 안에서 정의한다](Changelog/change_log_2026-08-02_v7.25_symbol_define_in_doc.md)<!--r392885588346--> | `체계 §1` · `체계 §1.1` · `체계 §1.2` · `체계 §4.7.3` |
| 2026-08-02 | `v7.24` | [전수 읽기로 절 사이 충돌 12건을 찾아 일괄 정정했다](Changelog/change_log_2026-08-02_v7.24_full_read_conflict_audit.md)<!--r179959624128--> | `체계 §2.1` · `체계 §2.2` · `체계 §3` · `체계 §4.7` · `체계 §4.7.3` · `체계 §5` · `체계 §5.2.1` · `체계 §5.5.4` · `체계 §5.6` · `체계 §5.6.1` · `체계 §6.2` · `체계 §11.3` · `체계 §11.4` · `체계 §12` |
| 2026-08-02 | `v7.23` | [작업 규모 3단계를 폐지하고 문서 3종을 고정했다](Changelog/change_log_2026-08-02_v7.23_work_docs_three_fixed.md)<!--r242992223444--> | `체계 §3` · `체계 §4.7.3` · `체계 §4.12.1` · `체계 §5.6` · `체계 §5.6.1` · `체계 §5.9` |
| 2026-08-01 | `v7.22` | [배치 판별을 «유형» 에서 «산출물» 로 옮겼다](Changelog/change_log_2026-08-01_v7.22_placement_by_artifact.md)<!--r736323534842--> | `체계 §1.1` · `체계 §2.1` · `체계 §4.3.0` · `체계 §4.7` |
| 2026-08-01 | `v7.21` | [체계 §2.2 에 「검사·수정 범위」 정책을 신설](Changelog/change_log_2026-08-01_v7.21_subrepo_check_scope.md)<!--r619849367369--> | `체계 §2.2` · `체계 §3.2` · `체계 §7.2` |
| 2026-08-01 | `v7.20` | [변경이력의 자리를 «Part 2(앞)» 에서 «말미» 로 옮겼다](Changelog/change_log_2026-08-01_v7.20_changelog_to_tail.md)<!--r331280173401--> | `체계 §4.4` · `체계 §4.7` · `체계 §5.1` |
| 2026-07-31 | `v7.19` | [도구형에 Implementation/ 을 조건부로 열었다](Changelog/change_log_2026-07-31_v7.19_toolform_implementation.md)<!--r306956409364--> | `체계 §2.1` · `체계 §4.7` · `체계 §5.9` |
| 2026-07-30 | `v7.18` | [체계 §6.3 의 (b) 노후 표시에 «형식 규격» 이 없었다](Changelog/change_log_2026-07-30_v7.18_stale_banner_spec.md)<!--r549030122143--> | `체계 §4.10` · `체계 §6.2` · `체계 §6.3` |
| 2026-07-30 | `v7.17` | [규격이 자기 자신과 어긋나 있었다](Changelog/change_log_2026-07-30_v7.17_spec_self_inconsistency.md)<!--r878488616246--> | `체계 §2.4` · `체계 §5.2` · `체계 §5.2.1` · `체계 §5.2.2` · `체계 §5.6` |
| 2026-07-30 | `v7.16` | [체계 §5.9 상위 링크 판정에 «설계 변경» 제3의 경우를 넣었다](Changelog/change_log_2026-07-30_v7.16_uplink_design_change.md)<!--r870792252583--> | `체계 §5.9` · `체계 §6` · `체계 §6.2` |
| 2026-07-30 | `v7.15` | [frontmatter 필드 규격에 relates 를 등재하고, 규격 밖 «키»를 잡](Changelog/change_log_2026-07-30_v7.15_frontmatter_relates.md)<!--r963163946005--> | `체계 §4.9` · `체계 §5.2` · `체계 §5.2.2` |
| 2026-07-30 | `v7.14` | [체계 §2.1 조건 2 «단층으로 둔다» 를 «기본은 단층» 으로 완화하고, 나누는](Changelog/change_log_2026-07-30_v7.14_single_layer_default.md)<!--r508855311122--> | `체계 §2.1` · `체계 §2.2` · `체계 §2.3` · `체계 §4.3` · `체계 §4.3.1` · `체계 §5.7` |
| 2026-07-30 | `v7.13` | [README.md 라는 이름이 두 문서를 가리키던 것을 갈랐다](Changelog/change_log_2026-07-30_v7.13_readme_name_split.md)<!--r634216480889--> | `체계 §2.3` · `체계 §3` · `체계 §4.8` · `체계 §4.11` · `체계 §4.11.2` · `체계 §5.3` · `체계 §5.6` · `체계 §5.6.1` |
| 2026-07-30 | `v7.12` | [수명주기를 «구역 단위»로 실제 규격화하고, 박제 정정 절차를 신설했으며, 작성예시](Changelog/change_log_2026-07-30_v7.12_lifecycle_by_region.md)<!--r356545081781--> | `체계 §2` · `체계 §2.4` · `체계 §3` · `체계 §4` · `체계 §4.6.1` · `체계 §4.7.1` · `체계 §4.9` · `체계 §4.10` · `체계 §4.13` · `체계 §5.2.1` · `체계 §5.2.2` · `체계 §5.6` · `체계 §6` · `체계 §6.2` · `체계 §6.3` |
| 2026-07-30 | — | [「작업공간」과 「워크스페이스」를 섞어 쓰고 있었다](Changelog/change_log_2026-07-30_workspace_term_unify.md)<!--r663824470106--> | — |
| 2026-07-29 | `v7.11` | [session_handoff 의 수명주기를 다시 썼다](Changelog/change_log_2026-07-29_v7.11_session_handoff_lifecycle.md)<!--r902766468080--> | `체계 §2.4` |
| 2026-07-29 | `v7.10` | [v7.9 가 만든 과잉 규칙 하나를 좁혔다](Changelog/change_log_2026-07-29_v7.10_narrow_v79_rule.md)<!--r155646381641--> | `체계 §5.9` |
| 2026-07-29 | `v7.9` | [전체 감사 후 일괄 정정](Changelog/change_log_2026-07-29_v7.9_full_audit_correction.md)<!--r763323962375--> | `체계 §1.1` · `체계 §2.2` · `체계 §2.3` · `체계 §2.4` · `체계 §4.3` · `체계 §4.7` · `체계 §5.2.1` · `체계 §5.6.1` · `체계 §5.9` · `체계 §7` · `체계 §8.2` · `체계 §9` · `체계 §11.4` · `체계 §12` |
| 2026-07-29 | `v7.8` | [Integration_Test/ 를 도구형·Unit형에 조건부로 열었다](Changelog/change_log_2026-07-29_v7.8_integration_test_scope.md)<!--r447650175965--> | `체계 §2.1` · `체계 §2.3` · `체계 §3` · `체계 §4.6.1` |
| 2026-07-29 | `v7.7` | [SyRS(시스템 요구) 층을 전 유형에 도입](Changelog/change_log_2026-07-29_v7.7_syrs_all_types.md)<!--r206895742139--> | `체계 §2.1` · `체계 §3` · `체계 §5.6.1` · `체계 §5.9` |
| 2026-07-29 | `v7.6` | [도구형에 System_Design/ 을 조건부로 열었다](Changelog/change_log_2026-07-29_v7.6_toolform_system_design.md)<!--r118781148656--> | `체계 §2.1` · `체계 §8` |
| 2026-07-29 | `v7.5` | [단계 번호에서 원문자(①)를 뺐다](Changelog/change_log_2026-07-29_v7.5_drop_circled_numerals.md)<!--r403752327472--> | `체계 §1.1` · `체계 §5.6` · `체계 §6` |
| 2026-07-28 | `v7.4` | [이름으로 층을 가르도록](Changelog/change_log_2026-07-28_v7.4_layer_by_name.md)<!--r112122705502--> | `체계 §2.4` · `체계 §4.13` |
| 2026-07-28 | `v7.3` | [task 3층을 찾는 법](Changelog/change_log_2026-07-28_v7.3_task_three_layers.md)<!--r148627021973--> | `체계 §4.11` · `체계 §4.13.1` |
| 2026-07-28 | `v7.2` | [metrics.md 생성기 만드는 법](Changelog/change_log_2026-07-28_v7.2_metrics_generator.md)<!--r215021483562--> | `체계 §5.5` · `체계 §5.5.3` · `체계 §5.5.5` |
| 2026-07-28 | `v7.1` | [glossary.md 생성 방식](Changelog/change_log_2026-07-28_v7.1_glossary_generation.md)<!--r185772677609--> | `체계 §4.11.1` · `체계 §5.5` |
| 2026-07-28 | `v7` | [rev.6 을 일반 가이드로 일반화](Changelog/change_log_2026-07-28_v7_generalize_from_rev6.md)<!--r122523024406--> | `체계 §2.1` · `체계 §2.3` · `체계 §9` · `체계 §10` · `체계 §11` · `체계 §12` |
