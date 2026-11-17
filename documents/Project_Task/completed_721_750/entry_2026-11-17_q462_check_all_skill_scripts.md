---
type: completed_entry
updated: 2026-11-17
status: reviewed
tag: t964341949413
---

# 744차 · 2026-11-17 — skill 안 스크립트 · 틀(`.py` · `.yaml`)만 고친 커밋에서도 `check_all` 13단계 회귀가 돈다(`Q-462`) · 판 그대로

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **구간** | [721~750차](../completed_721_750.md)<!--r543676638923--> — 색인은 그 문서가 갖는다 |
| **닫은 칸** | `Q-462` — 이 파일이 그 닻이다 |
| **새 칸** | 없다 |
| **경위** | [계획서](../../Works/check_all_skill_scripts_q462/work_plan.md)<!--r190747123499--> · [진척](../../Works/check_all_skill_scripts_q462/work_task.md)<!--r124444564185--> · [결과 보고](../../Works/check_all_skill_scripts_q462/walkthrough.md)<!--r795971326013--> · Phase [doc_checker 294](../../Implementation/rule_monitoring/doc_checker/feature_task/phase_294.md)<!--r732513074288--> |
| **성격** | **누적** — 그때의 사실이다. 고치지 않는다(작업 원칙 [WP-21]<!--r476959438020-->) |

---

**물음**: `check_all` 의 시험 고르기(`TEST_DIRS`)가 `skills/` 에서 `.md` 만 받아, skill 안 `.py` 만 고친 변경은 13단계가 «코드 변경이 없다» 로 건너뛰었다 — [완료 737차](entry_2026-11-17_q461_chain_review_plugin.md)<!--r840073333077--> 가 넘긴 칸이다.

**답**: `skills/` 의 입력을 skill 폴더 안 `.md` · `.py` · `.yaml` 셋으로 넓혔다.
먼저 그 파일을 읽는 시험이 있는지 봤다 — 둘이다.
`test_split_verify` 가 `split_verify.py` 를 불러오고, 배포 해시 시험이 copy 배포되는 skill 폴더 안 파일을 다 읽는다.
그래서 회귀가 돌면 도구의 동작이 깨진 것과 «고친 뒤 배포를 빠뜨린 것» 이 잡힌다.

**대기열 행보다 넓혔다** — 행의 방안은 `.py` 하나였다.
해시 시험이 같은 까닭으로 읽는 `skills/change-contract/templates/change_contract.yaml` 도 같은 빈틈이어서 함께 막았다(조정 쪽 결정 · 위임).
`skills/` 바로 아래 생성물(`.doc_warnings.json`)은 확장자로 걸러져 경고 기준선 갱신이 회귀를 부르지 않는다.

| 무엇 | 값 |
|---|---|
| 결정 | 사람 «Q-462 열기» · 물음 1 (가) `.py` · `.yaml` 둘 · 물음 2 (가) `optimize_slides.py` · `hello.py` 동작 시험은 더하지 않음 — 조정 쪽 결정 · 사람 위임(«ai_agent_skills 과 md_to_video 의 결정권한을 위임 함.» · «위임 다시 줌») |
| 사슬 | 감시 설계 [DD-RM-21]<!--r933993586605--> 문장 하나(«`skills/` 는 `.md` 가 입력이고 `.py` 가 아니다» → skill 폴더 안 셋) · 요구 [SR-73]<!--r198006157012--> 그대로 |
| 걸음 | 계획(`acee3f75`) · 설계(`8ef81578`) · 코드(`fc58bbde`) · 들이기 |
| 확인 | 짝 시험 둘(skill 안 `.py` · `.yaml` 을 잡는다 / `skills/.doc_warnings.json` 은 안 잡는다) · 회귀 2863 passed · 표면 검토 지적 `C2` 하나를 날짜로 풀어 0 |
| 최종 평가 | 앞 묶음들의 답 — 사람 «최종평가 승인»(2026-11-17 오후 · 조정자 물음 «최종 평가 — 2026-11-17 aas 넷(2차)» 의 답) — 대상 일곱 행: (1) `DD-SK-13` `84320a2e` (2) `DD-SK-13` 3차 `b26ac68e` (3) `.doccheck.json` `src_dirs` `b26ac68e` (4) `DD-SK-13` 4차 `6ec47fc0` (5) `DD-RM-79` `8795b3a7` (6) `DD-DS-29` `8795b3a7` (7) `DD-SK-13` 5차 + `DD-SK-05` `f20d3288` — 완료 737 · 740 · 741 · 743 의 목록(설계 `DD-SK-07`) |
| 판 | 그대로 |
| 병렬 | 단독 |

## 용어 요약표

| 용어 | 쉬운 설명 |
|---|---|
| `TEST_DIRS` | `check_all` 이 «여기가 바뀌면 회귀를 돌린다» 고 보는 자리와 확장자 목록 |
| 배포 해시 시험 | 원본과 배포 사본의 내용을 지문(hash)으로 맞대는 시험 |
