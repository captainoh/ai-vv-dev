---
type: completed_entry
updated: 2026-09-15
status: reviewed
tag: t377617960824
---

# 534차 · 2026-09-15 — 시험 파일의 주석이 가리킨 절도 낡으면 알리게 했다

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **구간** | [511~540차](../completed_511_540.md)<!--r612568973250--> — 색인은 그 문서가 갖는다 |
| **경위** | [`test_comment_section_refs`](../../Works/test_comment_section_refs/walkthrough.md)<!--r187751552885--> |
| **조율한 Phase** | [`doc_checker` Phase 233](../../Implementation/rule_monitoring/doc_checker/feature_task/phase_233.md)<!--r732019242715--> · [`hooks` Phase 160](../../Implementation/rule_monitoring/hooks/feature_task/phase_160.md)<!--r510250168722--> · [`doc_rules` Phase 169](../../Implementation/documentation_system/doc_rules/feature_task/phase_169.md)<!--r224852650287--> · [`doc_procedure` Phase 206](../../Implementation/skills/doc_procedure/feature_task/phase_206.md)<!--r824638403000--> |
| **성격** | **박제** — 2026-09-15 의 사실이다 |
| **대기열** | `Q-262` — **완료**. 이 파일이 그 닻을 승계했다 |
| **판** | `v8.223` 로 올렸다 — 시험 주석에서 `검사 R3` 가 울 수 있고, 설정 `test_dirs` 를 쓸 수 있다 |

---

## 무엇이 틀렸었나

요구는 시험 «자산» 만 뺐는데 구현은 시험 «폴더» 를 통째로 뺐다. 그래서 규격에 없는 절을 가리키는 시험 주석 5곳이 조용히 남았다.

## 무엇을 했나

| 갈래 | 무엇 |
|---|---|
| 요구 | [SR-60]<!--r482523573845--> «시험 파일의 주석 · 문서 문자열은 시험 자산이 아니다» · [SR-118]<!--r253011835071--> «시험 주석에는 숨은번호를 요구하지 않는다» — 신설하지 않았다 |
| 설계 | [SDD_RM §20.4.1]<!--r408728618760--> 시험 폴더는 주석 · 문서 문자열만 `R3` · 시험 폴더 목록 한 곳 · `R4` 게이트 |
| 검사기 · hook | `R3` 시험 갈래 · `R4`·`R6` 같은 목록 · `hook H2` 시험 파일과 숨은번호만 든 줄 |
| 규격 · skill | `051_checks` `R3` 행 · `doc-verify` · 안내서 · `v8.223` |

## 드러난 것

- **폴더 이름을 세 검사가 제각각 적으면 요구의 선이 구현에서 넓혀져도 안 보인다**
- **«비었으면 조용» 한 게이트는 목록을 넓힐 때 열린다** — 저장소마다 전후 대조를 돌려야 잡힌다
- **절 번호를 기계로 밀 때 이어진 뒤 번호가 빠진다** — 숨은번호가 그 자리를 막는다

## 남은 것

복사 배포를 돌리지 않아 배포 일치 시험이 실패한다 · `md_to_video` · `triangle_game` 은 `v8.223` 판 기록만 올리면 된다.

---

## 용어 요약표

| 용어 | 쉬운 설명 |
|---|---|
| 시험 폴더 | 시험 소스를 두는 폴더 — 설정 `test_dirs`, 기본 `tests`·`test` |
| 닻 승계 | 예정 항목의 번호를 완료 항목이 그대로 물려받는 것 |
