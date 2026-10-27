---
type: completed
updated: 2026-08-08
status: reviewed
tag: t631815517565
---

# 완료 이력 — 차수 도입 이전

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **진입점** | [`Project_Task`](../Project_Task.md)<!--r589388193006--> — 색인은 그 §3 |
| **성격** | 그때의 사실이다. 날짜·수치·판정을 뒤에 고치지 않는다 |

---

- **2026-08-03** **hook `H5` 발화율 재측정 + `SDD` §3.2 「무엇을 검사하는가」 신설** — **측정은 미결이다**(표본 3턴 · 83% 가 그대로여도 나올 결과) · 🟢 **계열 변화는 유의**(절 참조 35턴 전부 → **0건**). 설계에 **기능의 정의가 없어** 코드를 읽어야만 알 수 있었다 → [경위](../Works/rule_monitoring_introduction/walkthrough.md)<!--r958695121968--> Phase 19

- **2026-08-02** 문서 체계 **v7.23·v7.24** — **작업 문서 3종 고정**(규모 판정 폐지) · 검사 **`D2`·`W8`** 신설 · **전수 읽기로 절 사이 충돌 12건** 정정 · 소급 25건 · **소급이 설계 결함을 드러냈다**(`Implementation/` 은 2종) → [보고](../Works/document_set_fixation/walkthrough.md)<!--r122453160231-->

- **2026-08-02** **hook `H5`(답변 검사기) 등재 — 1단 알림형**([SR-32]<!--r561898453301-->) — 검증 7종 통과 후 `Stop` 에 걸었다. **소음 실측이 2단을 막았다** — 42턴 중 **83% 가 `R1`**, 완화해도 69% 라 **오탐이 아니라 규칙 미준수**다 → [경위](../Works/rule_monitoring_introduction/walkthrough.md)<!--r958695121968--> Phase 16

- **2026-08-02** 문서 체계 **v7.25** — **§0.2 신설: 기호를 쓰면 그 문서 안에서 정의한다**(사용자 지시) · 🔴 **정의와 용법이 갈라져 있었다** — 체계는 🟢 를 「무시해도 되는 시점 표시」로 적었는데 실제 **140건이 「통과」 뜻**이었고 정의가 한 곳뿐이라 아무도 못 봤다 · `doc-work` §1.3<!--r450158098393-->·§2.6 반영 → [체계](../documentation_system/README.md)<!--r788597774391--> §0.2 · 경위: [v7.25 로그](../documentation_system/Changelog/change_log_2026-08-02_v7.25_symbol_define_in_doc.md)<!--r392885588346-->

- **2026-08-02** **저장소 전체에서 「🆕」를 제거했다**(**325건 / 33파일** · 문서·skill·프로필·코드 주석) — 🔴 **박제 문서도 포함**했다 — 표기는 «그때의 사실» 이 아니라 지워도 기록이 안 바뀐다. 🔴 **일괄 치환이 blockquote 를 깨뜨려 즉시 복구**했다 — **지우기와 다듬기를 한 정규식에 넣지 말 것.** 검사 `R1` **49 → 44** → [경위](../Works/rule_monitoring_introduction/walkthrough.md)<!--r958695121968--> Phase 15

- **2026-08-02** **본문에서 「🆕」와 개정 이력 서술을 걷어냈다**(감시 층 설계 · 사용자 지시) — 🔴 **「🆕」는 사실이 아니라 «지난번 대비» 라는 상대 표시**라 다음 갱신 때 낡고, 지우지 않으면 거짓이 된다. 무엇이 새것인지는 `git` 이 답한다(**39개 제거**). 가른 기준은 *"언제 바뀌었나는 빼고, 왜 지금 이 구조인가는 남긴다"* 이며, 대체물은 **현재형 상태 표기**(`미등록`·`미구현`·`미이식`)다 → [설계](../SDD/020_SDD_rule_monitoring.md)<!--r141733652089-->

- **2026-08-02** **[SR-33]<!--r875951831942-->·[SR-34]<!--r548586679669--> 설계 + 감시 층 분류 축 정정**(설계뿐 · 구현 없음) — 범주 B 를 **「행동의 시점」 → 「행동 자체」**로 넓혀 [SR-33]<!--r875951831942--> 이 들어올 자리를 열고, **「A=검사기 / B=hook」 대응을 깼다**(두 축을 한 열에 담았던 것). SDD §3.3 · §4.2 신설 → [설계](../SDD/020_SDD_rule_monitoring.md)<!--r141733652089--> · [경위](../Works/rule_monitoring_introduction/walkthrough.md)<!--r958695121968--> Phase 15

- **2026-08-02** **자기 참조 표지 면제 — 판 번호만 해제**(작업 원칙 [WP-29]<!--r890902799592--> 개정) — 면제를 다 끄면 검사 `R1` 이 **18 → 198건**인데 계열별 비용이 **+10·+21·+113** 으로 갈려 판 번호만 해제했다 · 가른 기준은 «인용될 때 표지가 따라오는가» · 실측 `R1` **19 → 40건** 예측 일치 · 소급하지 않는다 → [분석](../Analysis/self_reference_marker_policy.md)<!--r513714290672-->

- **2026-08-02** **답변 검사기 Stop hook 등재 — 조사만**(이행 보류) — **지금 걸면 안 된다**: `check_answer.py` 에 `stop_hook_active` 처리가 없어 `--strict` 시 **무한루프**가 나고, 등급이 안 갈려 볼드 밀도로도 답변이 되돌려진다 · 이행은 Phase 8 이 이어받는다 → [분석](../Analysis/answer_check_hook_integration.md)<!--r687848215521-->

- **2026-08-02** **작업 원칙 [WP-30]<!--r893727172931--> 신설 — 뜻이 갈라지는 말은 영어 그대로** — 재개 문서에만 있던 사용자 지시를 승격했다(`warning` 을 「경계」로 옮기지 않는다) · **[WP-26]<!--r217174809785--> 확장이 아니라 새 번호인 근거**는 [WP-26]<!--r217174809785--> 이 스스로 «음차 표기만 금지» 로 범위를 닫고 있다는 것 · 기계 검사는 두지 않는다 → [경위](../Works/terminology_notation/work_plan.md)<!--r548091604777-->

- **2026-08-01** **산출물 Unit 신설** — 체계 v7.22 적용. `Implementation/skills/` · `Implementation/deploy/` 신설 · 짝 조건으로 **`System_Design/skill_layer_design`** · `SyRS` **SR-36**[SR-36]<!--r819939602229--> 신설 · **`Works/` 건은 옮기지 않았다**(전부 `closed` 박제라 수명주기가 어긋난다) → [계획](../Implementation/skills/doc_procedure/feature_plan.md)<!--r682138365086-->

- **2026-08-01** **`SyRS` 누락 3건 정정 + §5 충족 현황 신설** — 셋 다 «같은 날 만든 것»이 반영되지 않은 것이었다 · 🔴 **변경 계약이 셋 다 놓쳤다** — 한 파일 «안»의 두 절이 어긋난 것이라 파일 사이를 보는 장치로는 안 잡힌다 · 남은 요구는 [SR-33]<!--r875951831942-->·[SR-34]<!--r548586679669-->·`SR-35` 셋 → [SyRS](../SyRS/000_SyRS_ai_agent_skills.md)<!--r689615740742--> §5

- **2026-08-01** **변경 계약에 «되돌아 올라가는» 연쇄 신설**(`design-header-to-syrs`) — 설계를 신설·개편하면 `SyRS` 머리글·§0 원천 표를 묻는다 · **자기 참조 규칙이 무효임을 실측 확정** — `then.path` 가 `when.files` 와 같으면 엔진이 **100% 완료로 접는다** · 설계 §4.1 신설 → [경위](../Works/rule_monitoring_introduction/walkthrough.md)<!--r958695121968--> Phase 14

- **2026-08-01** 문서 체계 **v7.22** — **배치 판별을 「유형」에서 「산출물」로**(§3.7) · 실측 **스킬 9·검사기 5·배포기 3 인데 `Implementation/` 은 폴더 1개** · 도구형에 **Unit·OCD 조건부 개방**(§1.1) · **helper 구획 신설**(§3.3.0) · 전수 재판정 16건 · **소급하지 않는다** → [경위](../Works/placement_criterion/work_plan.md)<!--r979960907254-->

- **2026-08-01** 문서 체계 **v7.21** — **§1.2 「검사·수정 범위」 정책**(*"검사는 넓게, 수정은 좁게"*) · `check_docs.py --all-roots` · subtree 흡수 저장소의 문서 **89개가 검사에서 빠져 있었다** → [경위](../Works/rule_monitoring_introduction/walkthrough.md)<!--r958695121968--> Phase 13

- **2026-08-01** 문서 체계 **v7.20** — **변경이력의 자리를 «앞» 에서 «말미» 로**(§4.1) · **규격이 소수파였다**(실제 38/41 이 이미 끝) · 계기는 실측 — `grep` 결과 **40건이 전부 변경이력 구간** · 규격을 이행하던 `normalize_frontmatter.py` 도 함께 수정 · 변경 계약 연쇄 2건 → [경위](../Works/changelog_placement/work_plan.md)<!--r142540867210-->

- **2026-07-31** 문서 체계 **v7.19** — **도구형에 `Implementation/` 조건부 개방**(§1.1) · 도구형 **판별 단서** 신설(§3.7 — «제품 기능인가» 는 답이 늘 같아 판별하지 못한다) · 사슬을 `Implementation` → `System_Design` → `SyRS` 로 · `Works/` **16건 전수 판정** → [경위](../Works/rule_monitoring_introduction/walkthrough.md)<!--r958695121968--> Phase 11

- **2026-07-30** **`triangle_game` 계열 3저장소 frontmatter 전수 정규화** — 359문서(270+79+10) · `F1` **244→0** · `F4` **26→0** · `F2` **2→0** · `L1` **28→0** · **`documents_backup/` 306파일 삭제**(본문 탐침 + md5 대조로 미발견 0 확인 후) · `W4` 2건은 **의도적으로 남겼다** → [Guide](../Guide/doc_migration.md)<!--r386066372161-->

- **2026-07-30** **마이그레이션 도구 개선 — 실적용이 빈칸 7개를 드러냈다** — `updated` 근거 없음 **89→0**(git 최초 커밋일 폴백 · `--follow` 필수 · 2단 폴백) · `--git-root`·`--git-prefix` 신설 · `status` 기본값이 키 없는 문서를 통과시킨 2건 · `check_docs.py` 3건 → [Guide](../Guide/doc_migration.md)<!--r386066372161-->

- **2026-07-30** **마이그레이션 도구 2종 승격 + `Guide/doc_migration.md` 신설** — `normalize_frontmatter.py`·`relink_docs.py` 를 `scripts/` 로 · **그대로 옮기지 않았다** — 대응표를 **`--map` 외부 파일로 분리** · 결함 3건 반영 · 검증: 멱등성(74문서 변경 0) + 합성 시험 · **함정 5건을 절차서에 박제** → [Guide](../Guide/doc_migration.md)<!--r386066372161-->

- **2026-07-30** **`check_docs.py` 를 다른 프로젝트에 실적용**(예정 7번 해소) — `md_to_video` 74문서에서 **E3 32·L1 3·W1 1건** · **`F4` 가 3개월 묵은 결함을 드러냈다**(옛 검사기는 값을 보지 않았다) · 그 프로젝트의 `check_md_format.py` 를 **대체·삭제**([체계 §8.1]<!--r510853750960-->) → [경위](https://github.com/captainoh/md_to_video/blob/main/documents/Works/doc_system_migration/work_plan.md)

- **2026-07-30** **`wiki/` 폴더 삭제 · `CLAUDE.md` §0 을 `documents/` 기준으로 재작성** — 동결(2026-07-27)된 Pass A 사본이 정본보다 **낡아 있었다** · 추적 파일 6개 제거 · wiki 링크 **4곳** 대체 · **삭제 전 흘림 1건 보충** → [Guide/verify.md](../Guide/verify.md)<!--r285635143294--> §2-1

- **2026-07-30** **노후 배너 범위 한정** — 체계 **v7.18** · **§5.3 (b) 에 형식 규격이 없었다**((c)는 4단계 규격 보유) · 배너가 `memory` **네 갈래를 통칭**해 개명 안 된 3갈래(하네스 경로·`memory_policy.md`·동결 위키 노트)까지 바뀐 것으로 읽혔다 · 배너 5개를 **대조표로 전환** · `doc-verify` 에 「붙일 때」 절 → [계획·결과](../Works/stale_banner_scope/work_plan.md)<!--r228296536842-->

- **2026-07-30** **문서 정합성 감사 A·B·C 완료** — 체계 **v7.17** · **`runbook` 이 규격 3곳에서 누락** · §4.6 표 **10 → 14종**(«전수» 명시) · **검사 F4** 신설 · `verifies` **7 → 11개** · IT-12[IT-12]<!--r245597531679-->·IT-13[IT-13]<!--r917223873912--> 신설 → [계획·결과](../Works/doc_consistency_audit/work_plan.md)<!--r320772121896-->

- **2026-07-30** **프로필 적용 층을 상위 문서에 역반영** — `SDD` 에 `profiles`·`bootstrap_profile` 이 **0건**이었다 · **SDD §13 신설** · `SyRS` **SR-08[SR-08]<!--r780487409877-->·09·14~16 신설** + SR-13[SR-13]<!--r848351712714--> 확장 · 중복 **7번째** 발견 → [계획·결과](../Works/profile_layer_upstream/work_plan.md)<!--r367122708126-->

- **2026-07-30** 루트 `README.md` **`## Overview` 절 신설** — 요약 문단 + 「한눈에」 표 + 하위 5절(푸는 문제·할 수 있게 되는 것·동작 방식·무엇이 아닌가·현재 상태) · 디렉터리 구조 **표 전환** · 링크 **15 → 33개** · 구조 목록 누락 4건 보충 → [루트 README](../README.md)<!--r230848911510-->

- **2026-07-30** 문서 체계 **v7.16** — §4.9 상위 링크 판정에 **«설계 변경» 제3의 경우** 신설 · **`변경 대상`** 항목 · 판정 표 2행 → 3행 → [체계](../documentation_system/README.md)<!--r788597774391--> · 경위: [v7.16 로그](../documentation_system/Changelog/change_log_2026-07-30_v7.16_uplink_design_change.md)<!--r870792252583-->

- **2026-07-30** 문서 체계 **v7.15** — frontmatter 필드 규격에 **`relates` 등재** · 규격 밖 «키»를 잡는 **검사 F3 신설** · `lifecycle` 중복 2건 제거 → [체계](../documentation_system/README.md)<!--r788597774391--> · 경위: [v7.15 로그](../documentation_system/Changelog/change_log_2026-07-30_v7.15_frontmatter_relates.md)<!--r963163946005-->

- **2026-07-30** **SDD 분해 완료** — 5종을 가름 · **ADR-0003[ADR-0003](../Decisions/0003_single_repo_typed_manifest.md)<!--r298886917933-->~0006 신설** · `typed_manifest_design.md` **605 → 386행**(-36%) · 층 분리는 **불필요 판정** → [walkthrough](../Works/sdd_decomposition/walkthrough.md)<!--r554423333453-->

- **2026-07-30** 문서 체계 **v7.14** — §1.1 조건 2 **«단층 강제» → «기본은 단층»** 완화 · **나누는 순서 신설**(성격 분해 먼저 → 층 분리) · §1.3·§3.3·§3.3.1 일반화 → [체계](../documentation_system/README.md)<!--r788597774391--> · 경위: [v7.14 로그](../documentation_system/Changelog/change_log_2026-07-30_v7.14_single_layer_default.md)<!--r508855311122-->

- **2026-07-30** 문서 체계 **v7.13** — 두 `README` 역할 분리(§3.11 상시 문서 표 · **§3.11.2 저장소 진입점** 신설 · H1 제목 규격) · 검사 범위를 `documents/` 로 명시 → [체계](../documentation_system/README.md)<!--r788597774391--> · 경위: [v7.13 로그](../documentation_system/Changelog/change_log_2026-07-30_v7.13_readme_name_split.md)<!--r634216480889-->

- **2026-07-30** **`Guide/` 추출 완료** — 절차를 `Guide/` 3문서로 통합 · 중복 4건 소멸 · 루트 README 137→93행 · `HANDOVER.md` 삭제 → [walkthrough](../Works/guide_extraction/walkthrough.md)<!--r423062868562-->

- **2026-07-30** **`memory` → `directives` 개명 이행 완료** — manifest·디렉터리·문서 15곳 · 박제 배너 7개 · 배포 검증 통과 → [계획·결과](../Works/memory_rename/work_plan.md)<!--r876464385462-->

- **2026-07-30** `memory` 용어 충돌 **판정 완료** — `directives` 로 개명 결정(이행은 예정 9번) → [ADR-0002](../Decisions/0002_memory_asset_rename.md)<!--r783790280724-->

- **2026-07-30** 문서 체계 **v7.12** — 수명주기 **구역 규격화** · **박제 정정 절차(§5.3)** 신설 · `type`→수명주기 유도(§4.2.2) · 검사 W4·L1·L3 · **작성예시 441행 분리** → [walkthrough](../Works/doc_system_refactor/walkthrough.md)<!--r988797882420-->

- **2026-07-30** 세션 로드 구조 조회 문서 신설 — 세션 1턴에 주입되는 5계층 전수 → [레퍼런스](../Reference/claude_session_context.md)<!--r940307286501-->

- **2026-07-29** 문서 체계 절차 **skill 화** — 검사기 1 + skill 4(`doc-work`·`doc-place`·`subtree-absorb`·`doc-verify`) → [walkthrough](../Works/skillization/walkthrough.md)<!--r784388288558-->

- **2026-07-29** 문서 체계 **마이그레이션** — 도구형 부분 적용으로 재작성(이동 23 · 분해 1 · 신규 6) → [walkthrough 대신 계획서 §11](../Works/doc_system_migration/work_plan.md)<!--r853573408802--> §11

- **2026-07-29** 문서 체계 **v7.10** — `Works` 상향 링크 규칙을 *"이행하는 작업이면"* 으로 좁혔다 → [체계](../documentation_system/README.md)<!--r788597774391--> · 경위: [v7.10 로그](../documentation_system/Changelog/change_log_2026-07-29_v7.10_narrow_v79_rule.md)<!--r155646381641-->

- **2026-07-29** 문서 체계 **v7.9** — 전체 감사 후 일괄 정정(규격 충돌 2 · 파급 누락 9 · 서식 3 · 외부 감사 4 · 보강 3) → [체계](../documentation_system/README.md)<!--r788597774391--> · [감사 보고](../Analysis/documentation_system_analysis.md)<!--r998281511099-->

- **2026-07-29** 문서 체계 **v7.8** — `Integration_Test/` 를 도구형·Unit형에 조건부 개방, `Works/` 와 가르는 판정 순서 신설 → [체계](../documentation_system/README.md)<!--r788597774391--> · 경위: [v7.8 로그](../documentation_system/Changelog/change_log_2026-07-29_v7.8_integration_test_scope.md)<!--r447650175965-->

- **2026-07-29** 문서 체계 **v7.7** — `SyRS`(시스템 요구) 층을 전 유형에 도입, 골격 문서 규칙 + W3 검사 → [체계](../documentation_system/README.md)<!--r788597774391--> · 경위: [v7.7 로그](../documentation_system/Changelog/change_log_2026-07-29_v7.7_syrs_all_types.md)<!--r206895742139-->

- **2026-07-29** 문서 체계 **v7.6** — 도구형에 `System_Design/` 조건부 개방 → [체계](../documentation_system/README.md)<!--r788597774391--> · 경위: [v7.6 로그](../documentation_system/Changelog/change_log_2026-07-29_v7.6_toolform_system_design.md)<!--r118781148656-->

- **2026-07-29** 문서 체계 **v7.5** — 단계 번호에서 원문자(`①`) 제거, W2 검사 추가 → [체계](../documentation_system/README.md)<!--r788597774391--> · 경위: [v7.5 로그](../documentation_system/Changelog/change_log_2026-07-29_v7.5_drop_circled_numerals.md)<!--r403752327472-->

- **2026-07-29** 출력 형식 규칙 확정 — 원칙 [WP-28]<!--r774547223735--> 신설 → [측정](../Analysis/output_format_token_cost.md)<!--r923916503026-->

- **2026-07-28** 문서 체계 **v7~v7.4** 확정 (일반 가이드화 · glossary/metrics 생성 규정 · task 3층 · 작업공간 단위 문서) → [체계](../documentation_system/README.md)<!--r788597774391--> · 경위: [v7.4 로그](../documentation_system/Changelog/change_log_2026-07-28_v7.4_layer_by_name.md)<!--r112122705502-->

- **2026-07-27** 작업방식 프로필 이식 체계 구축 → [walkthrough](../Works/workspace_profile_portability/walkthrough.md)<!--r720299963524-->

- **2026-07-19** `change-contract` 스킬 설계·구현 → [ADR-0001](../Decisions/0001_change_contract_design.md)<!--r664921806324-->

- **2026-06-19** 메모리 공유·격리 분석 → [분석](../Analysis/shared_asset_isolation.md)<!--r226905524817-->

- **2026-06-14** 배포 파이프라인 3개 CLI 실구동 검증 → [시험 결과](../Integration_Test/results/2026-06-14.md)<!--r257430676829-->

- **2026-06-14** stale 배포물 정리 이슈 대응 → [walkthrough](../Works/stale_cleanup/walkthrough.md)<!--r568284025858-->

- **2026-06-13** Antigravity 스킬 등록 → [walkthrough](../Works/register_antigravity_skill/walkthrough.md)<!--r389186599788-->

- **2026-06-13** `manual.md` 코드 불일치 수정 → [계획](../Works/update_manual/work_plan.md)<!--r616262437888-->

- **2026-06-13** 파일럿 스킬 검증 → [walkthrough](../Works/pilot_agent_verification/walkthrough.md)<!--r995146790173-->

> 위 항목의 날짜는 **그때의 사실**이다. 이후 고치지 않는다([WP-21]<!--r476959438020-->).
