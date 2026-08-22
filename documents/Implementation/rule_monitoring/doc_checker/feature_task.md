---
type: feature_task
updated: 2026-08-06
status: draft
---

# 문서 상태 검사기 (check_docs.py) — 진척

| 항목 | 내용 |
|------|------|
| **계획** | [feature_plan.md](feature_plan.md) |
| **성격** | 누적 — 기존 줄은 고치지 않는다([WP-18]<!--r490051484420-->) |
| **옛 자리** | `Implementation/rule_monitoring/Work_Task.md` 의 **Phase 6, 13, 38, 43** |

> **옛 `Phase NN` 번호를 그대로 둔다** — 외부가 그 번호로 인용한다.
> 새로 매기면 `Project_Task` 등의 참조가 끊긴다([체계 §3.15]<!--r684398677296--> 가 절을 옮길 때 쓰는 방식).

---

## Phase 목록

| # | Phase | 상태 |
|--:|---|:--:|
| 6 | [가독성 지표와 검사 R1 을 검사기에 ✅ (2026-07-31) · 트랙 B](feature_task/phase_06.md) | 🟢 |
| 13 | [다중 문서 루트 검사 ✅ (2026-08-01) · SR-32SR-32](feature_task/phase_13.md) | 🟢 |
| 38 | [색 원 규칙을 «재주입 층» 과 «검사» 에 배치 ✅ (2026-08-04)](feature_task/phase_38.md) | 🟢 |
| 43 | [검사 `D3` 신설 · 전수 목록 대조 ✅ (2026-08-04)](feature_task/phase_43.md) | 🟢 |
| 53 | [검사 `W10` 신설 · 파일명은 영문으로 ✅ (2026-08-07)](feature_task/phase_53.md) | 🟢 |
| 54 | [검사 `W11` 신설 · 진행 중인데 끝나 있다 ✅ (2026-08-07)](feature_task/phase_54.md) | 🟢 |
| 57 | [`Project_Task` 를 «폴더로» 읽는다 ✅ (2026-08-08)](feature_task/phase_57.md) | 🟢 |
| 58 | [`F1`·`F3` 이 `SKILL.md` 를 모른다 ✅ (2026-08-08)](feature_task/phase_58.md) | 🟢 |
| 59 | [`Work_Task` 분할에 대비했다 ✅ (2026-08-09 · 체계 v8.38)](feature_task/phase_59.md) | 🟢 |
| 63 | [검사 `D4` 신설 · `check_all` 단계를 skill 절과 대조한다 ✅ (2026-08-13 · 체계 v8.39)](feature_task/phase_63.md) | 🟢 |
| 64 | [`skills/` 축을 관측 가능하게 ✅ (2026-08-13)](feature_task/phase_64.md) | 🟢 |
| 66 | [검사 `D5` · 완료 등재가 «경위» 를 가리키는가 ✅ (2026-08-13 · 예정 37)](feature_task/phase_66.md) | 🟢 |
| 69 | [검사 `D6` · 닫힌 예정 번호를 가리키는가 ✅ (2026-08-14 · 체계 v8.44)](feature_task/phase_69.md) | 🟢 |
| 70 | [절이 다른 파일로 가도 참조가 살아 있게 ✅ (2026-08-14 · 체계 v8.45)](feature_task/phase_70.md) | 🟢 |
| 73 | [검사 `L4` 신설: 파일명 ↔ `type` ✅ (2026-08-14)](feature_task/phase_73.md) | 🟢 |
| 76 | [`check_all` 7단계: 저장소 «밖» 을 본다 ✅ (2026-08-14)](feature_task/phase_76.md) | 🟢 |
| 77 | [`검사 W8` 길이를 «본문» 으로 센다 ✅ (2026-08-15)](feature_task/phase_77.md) | 🟢 |
| 79 | [계획서 §9: 「여기서 끝났다」를 적는다 ✅ (2026-08-15)](feature_task/phase_79.md) | 🟢 |
| 85 | [`check_all` 8단계: 흡수된 하위 저장소를 본다 ✅ (2026-08-15)](feature_task/phase_85.md) | 🟢 |
| 86 | [`Unit_Task` 를 검사가 본다 · 검사 `D7` 신설 ✅ (2026-08-15)](feature_task/phase_86.md) | 🟢 |
| 87 | [검사 `D8` — `Implementation` 의 완료 보고 ✅ (2026-08-15)](feature_task/phase_87.md) | 🟢 |
| 88 | [`project_task_files()` docstring · `SDD` 02 서술 ✅ (2026-08-15)](feature_task/phase_88.md) | 🟢 |
| 89 | [`검사 W11` 이 Phase 파일을 본다 ✅ (2026-08-16 · 체계 v8.57)](feature_task/phase_89.md) | 🟢 |
| 90 | [개명 과도기: 두 이름을 다 받고, 끝나면 회수한다 🟢 (2026-08-16)](feature_task/phase_90.md) | 🟢 |
| 91 | [항목 파일을 검사가 본다 · `D7` 폐기 🟢 (2026-08-16)](feature_task/phase_91.md) | 🟢 |
| 92 | [`gen_module_task.py` 신설 🟢 (2026-08-16)](feature_task/phase_92.md) | 🟢 |
| 93 | [생성기 삭제 범위 · `검사 W12` 신설 🟢 (2026-08-16)](feature_task/phase_93.md) | 🟢 |
| 94 | [`검사 W13` 신설 · `W12` 판정 원천 확장 🟢 (2026-08-16)](feature_task/phase_94.md) | 🟢 |
| 95 | [`type` 12개 등재 · `status` 집합화 · `F5`·`W14` 신설 🟢 (2026-08-16)](feature_task/phase_95.md) | 🟢 |
| 96 | [옛 `type` 값 넷을 회수한다 🟢 (2026-08-16)](feature_task/phase_96.md) | 🟢 |
| 97 | [`template` 값을 받고, 자리는 열고 이름은 잠근다 🟢 (2026-08-17)](feature_task/phase_97.md) | 🟢 |
| 98 | [완료 절을 «번호 없이도» 읽는다 🟢 (2026-08-17)](feature_task/phase_98.md) | 🟢 |
| 99 | [`D5` 를 「경위」 행으로 · 검사 셋 🟢 (2026-08-17)](feature_task/phase_99.md) | 🟢 |
| 100 | [생성기가 「경위」 를 옮기고 항목 수를 센다 🟢 (2026-08-17)](feature_task/phase_100.md) | 🟢 |
| 101 | [`sdd_top` 을 받고 층별 대조를 켠다 🟢 (2026-08-17)](feature_task/phase_101.md) | ⬜ |
| 102 | [설계 항목 ID 를 받고 존재·유일성을 잰다 🟡 (2026-08-17)](feature_task/phase_102.md) | ⬜ |
| 103 | [`검사 D12` 계열별 필수 행 🟢 (2026-08-17)](feature_task/phase_103.md) | ⬜ |
| 104 | [`검사 D13` 사슬 대조 🟢 (2026-08-17)](feature_task/phase_104.md) | ⬜ |
| 105 | [이행표 파서 · `D13` 입도를 절 단위로 🟢 (2026-08-17)](feature_task/phase_105.md) | ⬜ |
| 106 | [`검사 D14` 판 번호 ↔ 변경로그 🟢 (2026-08-17)](feature_task/phase_106.md) | ⬜ |
| 107 | [폭 계산에서 Tag 의 «숨은 번호» 를 뺐다 ✅ (2026-08-18)](feature_task/phase_107.md) | 🟢 |
| 108 | [`검사 D15` 신설: Tag 표기와 참조 무결성 ✅ (2026-08-18)](feature_task/phase_108.md) | 🟢 |
| 109 | [`ADR` 표지와 `검사 R2` 의 축 ✅ (2026-08-18)](feature_task/phase_109.md) | 🟢 |
| 110 | [숨은 번호가 검사 둘을 방해했다 ✅ (2026-08-18)](feature_task/phase_110.md) | 🟢 |
| 111 | [숨은 번호를 분량에서 뺐다 ✅ (2026-08-19)](feature_task/phase_111.md) | 🟢 |
| 112 | [`profiles/` 서식 축을 열지 않기로 했다 🟢 (2026-08-19)](feature_task/phase_112.md) | 🟢 |
| 113 | [`검사 D15` 가 «문서 밖» 닻도 본다 🟢 (2026-08-19)](feature_task/phase_113.md) | 🟢 |
| 128 | [`E3` 가 앵커를 본다 (코드) 🟢 (2026-08-19)](feature_task/phase_128.md) | 🟢 |
| 129 | [검사 `D15` 를 새 Tag 규격에 맞췄다 🟢 (2026-08-20)](feature_task/phase_129.md) | ⬜ |
| 130 | [`D15` 의 「닫히지 않은 대괄호」를 «균형» 으로 잰다 🟢 (2026-08-21)](feature_task/phase_130.md) | 🟢 |
| 131 | [`D15` 가 배포 자리를 «국소» 로 잰다 🟢 (2026-08-21)](feature_task/phase_131.md) | 🟢 |
| 132 | [보충 축의 «수집 시점» 과 «자기 중복» 을 고쳤다 🟢 (2026-08-21)](feature_task/phase_132.md) | 🟢 |
| 133 | [`검사 D15` 가 «자기 축이 없는 자리» 도 판정한다 🟢 (2026-08-21)](feature_task/phase_133.md) | 🟢 |
| 134 | [닻을 «거둘 자리» 가 없으면 해소를 판정하지 않는다 🟢 (2026-08-21)](feature_task/phase_134.md) | 🟢 |
| 135 | [검사 여덟의 «판정 절차» 를 설계로 내렸다 🟢 (2026-08-21)](feature_task/phase_135.md) | 🟢 |
| 136 | [죽어 있던 `검사 W4` 를 되살렸다 🟢 (2026-08-21)](feature_task/phase_136.md) | 🟢 |
| 137 | [`검사 D15` 에 «자리 판정» 둘을 넣는다 🟢 (2026-08-22)](feature_task/phase_137.md) | 🟢 |
| 138 | [자리 판정이 인라인 백틱을 거른다 🟢 (2026-08-22)](feature_task/phase_138.md) | 🟢 |
| 139 | [`no_check` 가 `검사 D15` 를 통째로 끈다 🟢 (2026-08-22)](feature_task/phase_139.md) | 🟢 |
| 140 | [`LINK_ONLY` 가 «기계 지시» 를 열쇠로 세고 있었다 🟢 (2026-08-22)](feature_task/phase_140.md) | 🟢 |
| 141 | [판정 정규식이 «경로형» 을 읽는다 🟢 (2026-08-22)](feature_task/phase_141.md) | 🟢 |
| 142 | [`검사 D16` 신설 · `RECORD_ROW` 일원화 🟢 (2026-08-22)](feature_task/phase_142.md) | 🟢 |
| 143 | [펜스 판정을 `fence_mask()` 하나로 모았다 🟢 (2026-08-22)](feature_task/phase_143.md) | 🟢 |
| 144 | [`검사 D17`·`D18` 신설 (마커) 🟢 (2026-08-22)](feature_task/phase_144.md) | 🟢 |
| 145 | [`검사 R3` 신설 (소스의 절 참조) 🟢 (2026-08-22)](feature_task/phase_145.md) | 🟢 |

