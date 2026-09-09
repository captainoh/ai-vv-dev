---
type: work_plan
updated: 2026-09-02
status: closed
tag: t721613735486
source:
  - documents/SDD/020_SDD_rule_monitoring/050_thresholds.md
---

# 설정 규정과 판별 기능을 맞춘다 — 계획 (조율형)

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **무엇** | `검사 D35` 가 요구하는 것과 **절차·규격·seed** 가 말하는 것을 하나로 맞춘다 |
| **왜** | 설정 규정이 두 번 바뀌는 동안(9/1·9/2) **판별 기능 셋이 안 따라왔다** |
| **변경 대상** | 04a_checks.md §4.6<!--r111260224460--> · 05_thresholds.md §5.5<!--r806728040674--> · SyRS.md §1.2<!--r689615740742--> |
| **진척** | [work_task.md](work_task.md)<!--r484605314090--> · 결과는 [walkthrough](walkthrough.md)<!--r176318718429--> |
| **대기열** | 없다 — 이 세션의 조사에서 나왔다(2026-09-02) |

> **이 문서가 쓰는 기호**([체계 §1.2](../../documentation_system/010_notation.md)<!--r786734686802-->):
> 🔴 **가장 자주 틀리는 곳** · 🟢 **끝남** · ⬜ **아직**

---

## 0. 조율표 — 자리 다섯

| 단 | 무엇 | 자리 |
|---|---|---|
| 1 | `doc-seed` §4 — 셋째 파일 · 두 갈래 | [`doc_procedure` Phase 179](../../Implementation/skills/doc_procedure/feature_task/phase_179.md)<!--r835006645050--> |
| 2 | `Guide` 둘 — 낡은 문장 · 열쇠 목록 | **여기** |
| 3 | `seed_docs.py` — module형 조건부 | [`seed_tool` Phase 5](../../Implementation/documentation_system/seed_tool/feature_task/phase_05.md)<!--r285914043504--> |
| 4a | `04a_checks.md` — 게이트 둘 | [`doc_rules` Phase 149](../../Implementation/documentation_system/doc_rules/feature_task/phase_149.md)<!--r197848601763--> |
| 4b·5 | `SDD` §5.5·§5.7 | [`doc_checker` Phase 187](../../Implementation/rule_monitoring/doc_checker/feature_task/phase_187.md)<!--r965128461297--> |

**`Guide/` 만 Feature 가 없다** — 어느 `feature_plan` 의 `source:` 에도 없어 **여기가 갖는다.**
🔴 **되돌아 링크를 빠뜨리면 그 Phase 가 고아가 된다**([체계 §4.8.8]<!--r135776853986-->).

## 1. 무엇이 갈라져 있었나

| 규정 변경 | 날짜 | 판별 기능이 |
|---|---|---|
| `src_dirs`([SR-75]<!--r586499091243-->) | 09-01 | 🟢 왔다 — `check_src_coverage` |
| `ref_marks`([SR-77]<!--r782320190186-->) | 09-02 | ⬜ **아무도 안 본다** |
| module형 `Project_Task` 조건부 | 08-29 | ⬜ **무조건 심었다** |
| `module_task` 진입점은 사람이 | 09-02 | ⬜ 안내가 없었다 |

**`Guide` 의 마지막 손질은 08-29 다** — 설정 규정이 두 번 바뀌는 **앞**이다.

## 2. `검사 D35` 자체의 어긋남 넷

| # | 무엇 |
|:-:|---|
| 1 | `.surface_check.json` 을 **둘 곳이 절차에 없다** — 대응 문구가 막다른 길이다 |
| 2 | 사슬 게이트가 **코드에만** 있다 |
| 3 | 축 게이트가 **코드에만** 있다 |
| 4 | `.doccheck.json` 제외 근거가 **절반만** 성립 — `check_src_coverage` 는 `src_dirs` 만 본다 |

## 3. 요구 판정 — 넓히지 않고 신설

[SR-77]<!--r782320190186--> 은 *「넓힐 수 있다」* 만 갖고 [SR-75]<!--r586499091243--> 의 뒷절
*「안 정해 어긋나면 드러난다」* 에 해당하는 짝이 없다.

- 갈래: 넓히기 ❌ · **신설 ✅**([`doc-syrs`](../../../skills/doc-syrs/SKILL.md) §4.4 는 예외를 두지 않는다).
- 결정: 사용자 판정(2026-09-02) — **신설**.
- 결과: [SR-80]<!--r346598904280--> 을 세웠다.

## 4. 단계

| 단 | 무엇 | 상태 |
|---|---|---|
| 0 | §4.4 판정 · 전제 재검증 | 🟢 |
| 1 | `doc-seed` §4 | 🟢 |
| 2 | `Guide` 둘 | 🟢 |
| 3 | `seed_docs.py` + 시험 | 🟢 |
| 4 | 게이트 둘을 규격에 | 🟢 |
| 5 | `SR-80` · 이행 장치 | 🔴 **장치는 기각** |

## 5. 결과

**넷은 계획대로, 다섯째는 반증됐다.** 자세한 것은 [walkthrough](walkthrough.md)<!--r176318718429--> 가 갖는다.

## 변경이력

- **2026-09-02** — 작성·마감. 그 뒤의 이력은 git 이 갖는다.

## 📖 용어 요약표

| 용어 | 쉬운 설명 |
|---|---|
| 판별 기능 | 「필요한 설정·파일이 있나」를 재는 장치 — `검사 D35`·`check_src_coverage`·`seed_docs` |
| 게이트 | 검사가 **어떤 조건에서만** 묻도록 거는 조건 |
| 막다른 길 | 지적이 가리킨 문서에 **그 답이 없는** 상태 |
| 저장소 「사실」 | 임계값이 아니라 **그 저장소가 어떻게 생겼나** 를 담는 설정 |
