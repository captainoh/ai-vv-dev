---
type: feature_task
updated: 2026-11-19
status: draft
entrypoint: directory
tag: t326981465361
---

# 표면 검사기 — 진척

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **진입점** | [feature_plan.md](feature_plan.md)<!--r914266666500--> |
| **성격** | 누적 — 기존 줄은 고치지 않는다([WP-18]) |
| **경위** | 조율형 [`chain_surface_check`](../../../Works/chain_surface_check/work_plan.md)<!--r238873886194--> Phase 1 |

---

## Phase 목록

| # | Phase | 상태 |
|--:|---|:--:|
| 1 | [후보 규칙과 그 결함 둘](feature_task/phase_01_candidates.md)<!--r201767624732--> | 🟢 |
| 2 | [`SKILL.md` 표시와 프롬프트 생성기](feature_task/phase_02_prompt_generator.md)<!--r635959255660--> | 🟢 |
| 3 | [검사기 본체와 증분](feature_task/phase_03_checker.md)<!--r646860943709--> | 🟢 |
| 4 | [hook `H10` 과 설정](feature_task/phase_04_hook.md)<!--r298861159047--> | 🟢 |
| 5 | [규칙 변경 감지와 전수](feature_task/phase_05_scope.md)<!--r861693251293--> | 🟢 |
| 6 | [후보 재료에 `Phase N` 을 넣었다](feature_task/phase_06_phase_candidate.md)<!--r724246464008--> | 🟢 |
| 7 | [대조가 헐거웠던 두 곳을 조였다](feature_task/phase_07_evidence.md)<!--r251406535111--> | 🟢 |
| 8 | [로그가 «판정한 문서» 를 적게 했다](feature_task/phase_08_judged_doc.md)<!--r985215099938--> | 🟢 |
| 9 | [후보 재료 둘을 넓혔다 (`tests/` · 「지금」)](feature_task/phase_09_materials.md)<!--r697596342564--> | 🟢 |
| 10 | [재료 둘을 더 넓혔다 (접두 없는 파일명 · 날짜 없는 수치)](feature_task/phase_10_material_gap.md)<!--r896928132243--> | 🟢 |
| 11 | [물음에서 「기계가 이미 재는 자리」를 뺐다](feature_task/phase_11_question_scope.md)<!--r390328698858--> | 🟢 |
| 12 | [`존재` 갈래의 「덮는 검사」 대조표를 규격에 세웠다](feature_task/phase_12_existence_map.md)<!--r368661508466--> | 🟢 |
| 13 | [`C2` 재료에 «분수» 를 넣고 «한글 수사» 는 뺐다](feature_task/phase_13_unitless.md)<!--r207795677809--> | 🟢 |
| 14 | [「바뀐 자리」를 좌표 없는 문서에도 보내고 «먼저» 보게 한다](feature_task/phase_14_changed_first.md)<!--r324073135890--> | 🟢 |
| 15 | [전수 회차를 «판정 대상» 단위로 접고 편향을 뺐다](feature_task/phase_15_sweep_mode.md)<!--r681737397718--> | 🟢 |
| 16 | [결과를 «절로 접어» 보인다 🟢 (2026-08-28)](feature_task/phase_16_fold_display.md)<!--r345664975979--> | 🟢 |
| 17 | [화면 라벨을 뜻에 맞췄다 🟢 (2026-08-28)](feature_task/phase_17_screen_label.md)<!--r432134893698--> | 🟢 |
| 18 | [`C2` 의 물음을 뒤집었다 🟢 (2026-08-28)](feature_task/phase_18_c2_question.md)<!--r333382572703--> | 🟢 |
| 19 | [후보의 «자» 를 박고 목록을 §7 에 맞췄다 🟢 (2026-08-28)](feature_task/phase_19_candidate_ruler.md)<!--r461806466879--> | 🟢 |
| 20 | [판정 규칙을 «엔진 위치» 에서 읽는다 (2026-09-01)](feature_task/phase_20_engine_rules_root.md)<!--r388226469422--> | 🟢 |
| 21 | [검토 결과에 «누구의 편집인가» 를 붙인다 (2026-09-01)](feature_task/phase_21_session_attribution.md)<!--r978039825763--> | 🟢 |
| 22 | [쉘로 고친 편집은 «모른다» 로 받는다 (2026-09-01)](feature_task/phase_22_shell_edit_blind_spot.md)<!--r895032302405--> | 🟢 |
| 23 | [본문을 실어 보내고, 돌지 못한 회차를 남긴다 (2026-09-01)](feature_task/phase_23_carry_body.md)<!--r318141080194--> | 🟢 |
| 24 | [로그 행이 «어느 저장소» 인지 밝힌다 (2026-09-01)](feature_task/phase_24_log_names_repo.md)<!--r681951951100--> | 🟢 |
| 25 | [요약을 지적보다 «먼저» 찍는다 (2026-09-05)](feature_task/phase_25.md)<!--r691049953650--> | 🟢 |
| 26 | [「이미」를 «좁혀서» 후보에 넣었다 (2026-09-08)](feature_task/phase_26.md)<!--r306041641140--> | 🟢 |
| 27 | [머리글 표를 «구역» 으로 찾는다 (2026-09-08)](feature_task/phase_27.md)<!--r560089343029--> | 🟢 |
| 28 | [`Y3` 후보 규칙을 회수했다 (2026-09-10)](feature_task/phase_28.md)<!--r615416755022--> | 🟢 |
| 29 | [전수를 문서마다 별 프로세스로 흩는다 🟢 (2026-09-10)](feature_task/phase_29.md)<!--r897615282132--> | 🟢 |
| 222 | [«시스템 재고» 를 한글 수사로 센 자리를 `C2` 후보에 넣는다](feature_task/phase_222.md)<!--r879612530481--> | 🟢 |
| 223 | [검토자가 검토를 다시 부르는 순환을 끊고, 몫 소진을 곧바로 알아챈다](feature_task/phase_223.md)<!--r417370261731--> | 🟢 |
| 224 | [로그 인자 없이 시간 초과로 끝나면 그 열쇠를 안내한다 (2026-09-14)](feature_task/phase_224.md)<!--r437573962771--> | 🟢 |
| 225 | [표면 검사의 «판정 대상» 표시를 실제로 읽은 파일로 바로잡는다 ✅ (2026-10-15)](feature_task/phase_225.md)<!--r523529568941--> | 🟢 |
| 226 | [표면 검사가 «절 좌표» 를 좌표 꼴일 때만 쓰게 한다 ✅ (2026-10-15)](feature_task/phase_226.md)<!--r399981182360--> | 🟢 |
| 227 | [표면 검토가 `MRS` 를 받는다 · 공통 물음만 (2026-10-28)](feature_task/phase_227.md)<!--r866613386671--> | 🟢 |
| 228 | [SDD 표면 검토가 코드 · 시험 «파일» 을 하위층으로 짚지 않는다 (2026-10-28)](feature_task/phase_228.md)<!--r893468005752--> | 🟢 |
| 229 | [조정자 AI 세션의 «본 줄» 캐시를 막는다 (2026-11-06)](feature_task/phase_229.md)<!--r437021304403--> | 🟢 |
| 230 | [표면 검토기의 기록과 재검토를 손본다 ✅ (2026-11-07)](feature_task/phase_230.md)<!--r566758554844--> | 🟢 |
| 231 | [표면 기록의 저장소 이름과 회차 행 (2026-11-12)](feature_task/phase_231.md)<!--r907822755941--> | 🟢 |
| 232 | [손으로 부른 표면 검사기도 같은 설정을 읽는다 (2026-11-12)](feature_task/phase_232.md)<!--r784440014825--> | 🟢 |
| 233 | [세는 규칙 다섯을 고칠 수 있는 자리로 옮긴다 (2026-11-13)](feature_task/phase_233.md)<!--r214337793143--> | 🟢 |
| 234 | [`C2` 부피의 자를 표면 검토 범위에 맞추고 상한을 짝으로 옮긴다 (2026-11-13)](feature_task/phase_234.md)<!--r767449092184--> | 🟢 |
| 235 | [위반만 찾은 회차에도 검토자 원문을 남긴다 (2026-11-13)](feature_task/phase_235.md)<!--r287811273287--> | 🟢 |
| 236 | [여러 문서를 흩어 검토하고, 상태는 잠금 아래에서 합쳐 쓴다 (2026-11-14)](feature_task/phase_236.md)<!--r159516442991--> | 🟢 |
| 237 | [Phase 237 ✅ — 표면 검토 hook 의 시간 상한 1200초 · 예산 건너뜀 안내 (2026-11-16)](feature_task/phase_237.md)<!--r532335865296--> | 🟢 |
| 238 | [Phase 238 ✅ — 상태 잠금 · 바꿔치기 · 읽기가 Windows 경합을 견딘다 (2026-11-17)](feature_task/phase_238.md)<!--r303968054092--> | 🟢 |
| 239 | [Phase 239 ✅ — 재진입 회차에서 검사기를 «부르지도» 못한 갈래도 기록만 남긴다 (2026-11-19)](feature_task/phase_239.md) | 🟢 |

## Phase 목록

---

## 변경이력

- **2026-08-25** — 폴더를 열었다.
