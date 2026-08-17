---
type: completed
updated: 2026-08-17
status: reviewed
---

# 완료 이력 — 151차 ~ 180차

| 항목 | 내용 |
|------|------|
| **진입점** | [`Project_Task`](../Project_Task.md) — 색인은 그 §3 |
| **성격** | 그때의 사실이다. 날짜·수치·판정을 뒤에 고치지 않는다 |

---

- **2026-08-17 (176차)** **완료 절을 «번호 없이도» 읽는다** — `검사 W13`·`W8` 이 `module_task.md` 에서 **조건이 성립할 수 없어** 침묵하고 있었다(`## 완료` 에 절 번호가 없다) — 🔴 **규격은 「대상이다」라고 적고 있었다** · 읽는 규칙 둘을 `task_section_of()` 하나로 모았다 · 위반 0건 · **장치만 비어 있었다** · 시험 380 → [경위](../Implementation/rule_monitoring/doc_checker/feature_task/phase_98.md)

- **2026-08-17 (175차)** **`Unit` 과 `module` 을 축으로 갈랐다** — 저장소 축은 `module`, 제품 구조 축은 `Unit`(`v8.70`): 체계 8파일 **34곳** · skill **18곳** · 저장소 문서 4건 — 🔴 **한글 「모듈」이 세입자였다**(코드 구조 뜻 7곳 → 「코드 단위」) · `v8.60` 의 **부분 개명**이 같은 나무를 `<unit>/`·`<module>/` 두 표기로 남겼다 · **축 1 보존을 함께 셌다**(더 바꾸는 실패는 검사가 못 잡는다) → [경위](../Works/unit_module_split/walkthrough.md)

- **2026-08-17 (174차)** **진입점·짝 문서에 `type` 을 맞췄다** — 자리 없던 문서 셋에 값을 줬다(`v8.69`): 진입점 둘 `moc` · 짝 문서 **`template` 신설** · 검사기 `L1` 예외와 `L4` 이름을 **함께** 열었다 — 🔴 **새 값을 둘 만들려다 하나로 줄였다**(`L1` 에 `README.md`+`moc` 예외가 이미 있었다) · 박제→갱신 전환이 `W5`·`W6` 를 깨웠다(볼드는 고치고 폭은 래칫) · 시험 **377** → [경위](../Works/type_moc_template/walkthrough.md)

- **2026-08-16 (173차)** **되돌리는 결함 하나** — `normalize_frontmatter.py` 가 `type` 을 **폴더로 유도**해 회수된 값을 계속 만들고 있었다 — 🔴 **한 번 돌리면 732건이 옛 값으로 되돌아간다** · 이름이 정하게 다시 썼다(**모르면 `None`**) · `hook H3` → `doc-trace` 가 찾았다 → [경위](../Implementation/rule_monitoring/helpers/feature_task/phase_04.md)

- **2026-08-16 (172차)** **새 `type` 을 실물에 붙이고 옛 값을 회수했다** — 예정 51 완료(`v8.68`): 5루트 **732건**(기계 641 · 이름 30 · 사람 판정 61) · 옛 넷 회수 — 🔴 **순서가 판정선이었다**(먼저 걷으면 전부 `검사 F4`) · 부착이 `F5` **97건**(규격이 예고한 자리 — 고쳤다)과 `W14` **165건**을 깨웠다 · 🔴 **예측 10건 → 실측 293건** — 「뒤집힘」이 아니라 «면제 변화»를 셌어야 했다 → [경위](../Works/type_attachment/walkthrough.md)

- **2026-08-16 (171차)** **`type`·`status` 규격을 코드가 받게 했다** — 예정 50 완료(`v8.67`): **병행 수용**으로 새 12개 등재·옛 넷 유지(한 판에 몰면 약 690건이 막힌다) · `status` 를 **집합**으로 읽어 등호 비교 **10곳** 보수 — 🔴 **목록이면 「침묵」 쪽으로 깨진다** · `검사 F5`(정탐 1건)·`W14`(**래칫**) 신설 · 시험 **374** → [경위](../Works/type_status_enforcement/walkthrough.md)

- **2026-08-16 (170차)** **완료 «분리 방식» 을 검사가 보게 했다** — `검사 W13` 신설(「나누었는가」를 묻는 자리가 **없었다**) · `W12` 판정 원천에 **색인 표 첫 칸** 추가 — 🔴 **작성예시대로 쓰면 그 검사가 죽고 있었다**(괄호 표기만 읽었다) · 생성기가 초기 구간을 못 봐 **발췌를 지워도 「이미 최신」** 이었다 · `triangle_game` 초기 구간 **10건 승격** 후 재생성하자 손 작업이 빠뜨린 **5건**이 나왔다 · 시험 **353** → [경위](../Works/completed_split_checks/walkthrough.md)

- **2026-08-16 (169차)** **`v8.63`·`v8.64` 의 파급을 보수했다** — 16파일 **313KB 전수 정독** 후 1~4급 **15건**(`v8.65`): 🔴 **§3.12 와 §5.2 가 같은 문서의 수명주기를 반대로 말하고 있었다** — `v8.61` 이 §5.2 «안에서만» 잡아 **반만 고친 셈**이었다 · 「이행 노트」가 자기 진행을 못 따라감(넷은 이미 붙였다) · 「Unit → module」이 **절 하나에 갇혀** 다섯 곳이 멈춤 · 용어 6개 등재 → [경위](../Works/v865_consistency_sweep/walkthrough.md)

- **2026-08-16 (168차)** **진입점 `type` 을 코드가 받게 했다** — 🔴 **`v8.63` 이 규격에만 더하고 코드에 안 넣어** 실물에 붙이자 `검사 F4` 가 울었다(2건 · 사용자 지적) · `VALID_TYPE`·`TYPE_LIFECYCLE`·`FILENAME_TYPES` 셋에 함께 등록 — 🔴 **수명주기를 빠뜨리면 `.get(t, UPDATE)` 로 누적이 갱신으로 뒤집힌다** · 세 저장소 `Project_Task.md` 를 `project_task` 로 · 시험 **339** → [경위](../Works/completed_per_entry/walkthrough.md)

- **2026-08-16 (167차)** **구간 마감을 기계가 알린다** — `검사 W12` 신설(**문서 단위**라 `hook H2` 가 그 자리에서 잡는다) · 밀린 **16건** 이관(121~150 이 30건으로 · 낱말 유실 0) · `module_task` 둘을 `v8.63` 형식으로 · 🔴 **생성기가 손 작업을 지우는 것**을 착수 직전에 발견해 삭제 범위를 좁혔다 → [경위](../Works/completed_section_rollover/walkthrough.md)

- **2026-08-16 (166차)** **완료 항목을 «파일 하나»로 · `module_task` 를 생성물로** — `type` 둘 신설(24→26) · `gen_module_task.py` + `check_all` **9단계** · 🔴 **`검사 D7` 폐기** — 「사람이 옮겼나」가 「생성물이 최신인가」로 바뀌었다 · 저장소 둘 §3 분리(낱말 유실 0) · 시험 **327** → [경위](../Works/completed_per_entry/walkthrough.md)

- **2026-08-16 (165차)** **문서 종류에 맞춘 개명 — 저장소 셋** — 파일 **261** · 폴더 **30** · 링크 **1,578** · subtree 둘 **push-back** · 🔴 **회수는 «지우기» 가 아니라 «옮기기»** — 옛 이름을 빼면 `검사 L4` 가 침묵해 「검사 없는 자리」가 된다 · 개명이 결함 넷을 드러냈다 → [경위](../Works/rename_by_document_kind/walkthrough.md)

- **2026-08-16 (164차)** **`type` 을 문서 종류로 · `status` 를 축으로 갈랐다 — 규격 확정** — 체계 `v8.58`~`v8.62` 검증 통과: `type` **24개가 문서 하나씩에 대응**(겸직 소멸) · `status` **축 넷** · `withdrawn` 삭제 · **구역 두 층**과 「특수 구역」 정의 · 🔴 **실물 564 문서 미분류 0건** · 검증이 결함 1건을 잡아 `v8.62` 로 넓혔다 → [Phase 90](../Implementation/documentation_system/feature_task/phase_90.md)

- **2026-08-16 (163차)** **여덟 건을 오늘 작업이 만들었다** — 16개 파일 전수 정독 후 13건 보수(`v8.61`): 🔴 **용어 요약표가 변경이력 구역 «안»에 들어가 있었다**(11건) — `v8.59` 가 정의한 「특수 구역」의 모양이다 · `updated:` **11건** 미갱신(어느 검사도 안 잡는다) · §5.2 `Project_Task` 행이 같은 표 안에서 모순 · **전부 «일괄 편집»에서 났다** → [Phase 92](../Implementation/documentation_system/feature_task/phase_92.md)

- **2026-08-16 (162차)** **규격이 «틀린 지시» 를 하고 있었다** — 체계 전수 정합성 12건 보수(`v8.60`): 🔴 **§3.14 가 변경이력 로그에 `status: closed` 를 달라고 했다** — `v8.58` 이 그것을 작업 문서 전용으로 좁힌 뒤였다 · **8건이 «두 표가 같은 집합을 나눠 갖는» 자리**에서 나왔다 — 구조가 만든 결함 · `metrics` 값 신설 · `module_task` 개명 → [Phase 91](../Implementation/documentation_system/feature_task/phase_91.md)

- **2026-08-16 (161차)** **축이 「폴더」였던 것이 원인이다** — `v8.56` 정정(`v8.57` · 사용자 지적): 「진행 중」 행은 **닫히는 단위**를 건다 — `Works/…/Work_Task.md` 또는 `Work_Task/phase_NN.md` · 🔴 **규칙만 고쳤으면 감시가 0인 채였다** — `검사 W11` 이 `endswith("Work_Task.md")` 로 걸러 Phase 링크를 안 봤다 · **결과(그 행을 내린 것)는 유지된다** → [경위](../Works/running_section_link_target/walkthrough.md)

- **2026-08-16 (160차)** **조건이 성립할 수 없는 검사는 실패하지 않는다** — 체계 §3.12.1 에 「§1 에는 끝나는 작업만」(`v8.56`): 🔴 **`검사 W11` 이 두 달간 초록이었는데 「보고 있다」가 아니라 「볼 수 없다」였다** — 조건이 「진척서가 `closed`」인데 `Implementation/` 은 규격상 그 상태가 안 된다 · **검사도 규칙도 안 고치고 대상만 바로잡았다** → [경위](../Works/running_section_scope/walkthrough.md)

- **2026-08-16 (159차)** **감시 층 도입 완료 — §1 에서 내렸다** — 10단계·검증 `V1`~`V7`·요구 **열한 건**이 모두 닫혀 승격할 미완 **0건** · 🔴 **「`H4` 대기」는 하루 전에 이미 낡은 문장이었다**(`ADR-0014`) · **Feature 는 계속 산다** — 진척은 §3 완료가 Phase 단위로 갖는다 → [Phase 20](../Implementation/rule_monitoring/feature_task/phase_20.md)

- **2026-08-15 (158차)** **세션 마감** — 답변-82 의 요구 확장/신설 분석을 **예정 49 로 보존**(안 남기면 답변과 함께 사라진다) · `triangle_game` handoff 갱신 — 🔴 **「분기 0」 전제가 낡았다**(그날 갈라져 `pull` 이 선행이었고 `hosting` 충돌 5건) · **새 handoff 는 만들지 않았다** — 미커밋 0 · 막힌 지점이 `Project_Task` 에 들어갔다 → [예정 49](../Project_Task.md) · [진척](../Implementation/rule_monitoring/feature_task.md)

- **2026-08-15 (157차)** **요구가 구현보다 좁았다 — 이틀 연속** — `SyRS` `SR-34` 에 **「문서 루트 전수」** 를 넣고 이행물 「수동」 표기·시험 건수(5→9)를 고쳤다 · 🔴 **`SR-32` 가 하루 전 같은 이유로 넓혀졌는데 옆 요구에서 아무 장치도 안 울렸다** — `implements:` 는 «어느 요구인지» 만 말하고 «범위가 바뀌었는지» 는 말하지 않는다 → [Phase 19](../Implementation/rule_monitoring/feature_task/phase_19.md)

- **2026-08-15 (156차)** **빠진 것은 «실행» 이 아니라 «적힌 자리» 였다** — `IT-22`(신선도)·`IT-23`(답변 검사기) 신설: 🔴 `SR-34`·`SR-39` 시험 **21건**이 **같은 명령으로 이미 돌고 있었는데** `verifies` 가 비어 아무 검사도 안 울렸다 · `IT-15`(문서 검사기)에 얹으면 **문장이 거짓**이 된다 · **선례를 규칙으로 올렸다** — 「검사기·hook 하나에 항목 하나」 → [Phase 64](../Implementation/rule_monitoring/regression_tests/feature_task/phase_64.md)

- **2026-08-15 (155차)** **skill 이 규칙 위반을 «유도» 하고 있었다** — skill↔문서 정합성 4건: 🔴 `doc-work` §1.1 이 *"세 파일을 다 만든다"* 로만 적어 **`Implementation/` 의 walkthrough 제외가 없었다** — 어제 정리한 **11건이 그렇게 생겼다** · §2.3 에 **넷째 단계**(`Unit_Task` 발췌)가 빠져 있었다 · **검사는 생긴 뒤에 잡고 절차는 생기기 전에 막는다** → [Phase 7](../Implementation/Skills/doc_procedure/feature_task/phase_07.md)

- **2026-08-15 (154차)** **코드 «안» 의 문서는 어느 검사도 안 본다** — 코드↔문서 정합성 5건 보수(조율형 · 네 Feature): 🔴 `project_task_files()` 가 `Unit_Task` 를 도는데 **docstring 은 `Project_Task` 만 말하고 있었다** · 같은 문장이 `SDD` 02·체계 §3.13 에도 · 변경 계약이 **sub 기준선을 못 잡는** 잠재 침묵 · `tests/README` 5 → 9 → [경위](../Works/doc_code_consistency_sweep/walkthrough.md)

- **2026-08-15 (153차)** **코드가 체계보다 앞선 자리를 찾았다** — 체계 정합성 분석 후 5건 보수(`v8.55`): 🔴 **`_completed_zone` 이 `Unit_Task` 를 이미 면제하는데 §5.2 표에 그 행이 없었다** — **코드가 앞서면 검사가 정상이라 아무도 의심하지 않는다** · `98_glossary` 5행 · `updated:` 3건 · `phase_NN` 표기 정합 · 지도·대응표 · **누적 갭은 분모를 못 세 예정 48 로** → [Phase 86](../Implementation/documentation_system/feature_task/phase_86.md)

- **2026-08-15 (152차)** **이름만 바꾼 채 남아 있었다** — 예정 47 닫힘: **검사 `D8` 신설**(`Implementation/` 의 완료 보고 · `D2` 순회에 얹되 코드는 분리) · 🔴 **순서를 뒤집었다** — 정리를 먼저 하면 0건이 되어 「도는지」를 못 본다 · **변종(`walkthrough_*.md`)까지 보게 해 `md_to_video` 2건이 드러났다** — 정확한 이름만 봤다면 계속 남았다 · 체계 §3.7.3 **근거를 실측으로 교체**(`v8.54`) → [Phase 87](../Implementation/rule_monitoring/doc_checker/feature_task/phase_87.md)

- **2026-08-15 (151차)** **규칙은 맞았고 이유가 틀렸다** — 예정 24 닫힘: `triangle_game` 의 `Implementation/**/walkthrough.md` **9건**을 `Work_Task/phase_01_*.md` 로 · 🔴 **체계 §3.7.3 의 근거(「영원히 비어 있는 골격」)가 빗나갔다** — 39~350행이었고 **박제에 「그 뒤의 변경」이 덧붙고** 있었다 · `D2`·`L4` **사이로 빠져나갔다** → [진척](../../../triangle_game/documents/Works/doc_system_migration/work_task.md)
