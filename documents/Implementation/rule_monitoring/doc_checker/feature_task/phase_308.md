---
type: phase
updated: 2026-11-26
status: closed
tag: t124703896795
---

## Phase 308 ✅ — 겹친 짝 폴더도 «문서 하나 = 절 번호 공간 하나» 로 센다 (2026-11-26)

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **상위** | [계획서](../feature_plan.md)<!--r923254708673--> · 앞 Phase [307](phase_307.md)<!--r284685492776--> · 설계 [DD-RM-49]<!--r960543003900-->(`SDD_RM §19.2` 자기 번호 공간) · SDD_RM 의 `검사 D32` 행 |
| **요구** | 새 요구 없음 — 규격 `체계 §4.15` 의 절 번호 규칙을 겹친 짝 폴더까지 넓힌다(SyRS 고치지 않음) |
| **번호** | 308 — 장부 발급(`Phase-rule_monitoring.doc_checker-308` · 2026-11-26 조정자 reserve) |
| **변경 대상** | `scripts/check_docs.py` · `scripts/messages/ko.json` · `scripts/messages/en.json` · `tests/test_nested_pair_folder.py` · `documents/documentation_system/044_folder_form.md` · `documents/documentation_system/052_reference.md` · `documents/documentation_system/980_glossary.md` · `documents/Guide/system_internals/041_hook_deep_dive.md` · `documents/SDD/020_SDD_rule_monitoring/190_doc_plain_ref.md` · `documents/SDD/020_SDD_rule_monitoring/020_overview.md` · `documents/SDD/020_SDD_rule_monitoring/980_glossary.md` · `documents/SDD/020_SDD_rule_monitoring/CHANGELOG.md` · `documents/Implementation/rule_monitoring/doc_checker/feature_task/phase_308.md` · `documents/Implementation/rule_monitoring/doc_checker/feature_plan.md` |
| **들이기 단계에서 고칠 공유 파일** | `.doccheck.json` · `documents/documentation_system/Changelog/` · `documents/documentation_system/CHANGELOG.md` · `documents/documentation_system/migration_table.md` · `documents/Project_Task.md` · `documents/Project_Task/` · `documents/documentation_system/Tag.md` · `documents/Implementation/rule_monitoring/doc_checker/feature_task.md` · 생성기(닻 심기 · 링크 전환)가 닿은 닫힌 Phase `documents/Implementation/rule_monitoring/relation_checkers/feature_task/phase_239.md` · `documents/Implementation/skills/doc_procedure/feature_task/phase_298.md` · `documents/Implementation/skills/doc_procedure/feature_task/phase_299.md` · `documents/Implementation/skills/doc_procedure/feature_task/phase_300.md` · `documents/Implementation/tag_tool/tag_peek/feature_task/phase_02.md` |
| **상태** | 닫았다(2026-11-26) — 사람 «번호 공간 SDD 승인» · [완료 823차](../../../../Project_Task/completed_811_840/entry_2026-11-26_phase308_document_number_space.md)<!--r985434959657--> · 판 `v8.327` |
| **작성자** | Claude (Opus 5.5) · 작업자 AI 세션 `aas-worker-20261126-8` |

---

### 조정 기록

- 2026-11-26 사람의 원문(조정자 전달): «짝 폴더 번호 공간 진행하고자 함. 먼저 해결하고자 하는 문제를 자세히 기술해줘.»
- 2026-11-26 사람의 결정(조정자 전달): «문서 하나 = 한 공간» — 짝 폴더가 몇 단으로 겹쳐도 같은 문서의 조각은 모두 한 번호 공간 · `검사 D32` 가 바깥 · 안쪽 사이의 겹침도 잡음 · 검사기 · 시험 · 규칙 문장(`체계 §4.15`)을 고침 · 판 올림 판정이 따름.
- 2026-11-26 사람의 답(조정자 전달): «번호 공간 계획 — 권고대로(v8.327)».
- 2026-11-26 조정자 지시: 병렬 묶음이다 — 계획 문서만 제 가지에 커밋하고 작업은 착수 차례를 기다린다. 공유 파일 · 장부 · 번호는 손대지 않는다.
- 2026-11-26 조정자 지시: 장부 열림 · Phase 308 발급 · 착수 차례를 넘긴다(이 묶음이 먼저). 사람의 원문 «둘 열고 판 둘(권고)» — 번호 공간 `체계 v8.327` → 작은 지시 `체계 v8.328`.
- 2026-11-26 조정자 확인: `scripts/messages` 의 `D32` 안내 문장 고침은 이 묶음에 넣는다 — 새 결정이 아니고 옆 묶음과 겹치지 않는다.
- 2026-11-26 사람의 답(조정자 전달): «번호 공간 SDD 승인» · 체계 용어집 겹침 «둘 다 두고 들일 때 풀기(권고)» — 옆 묶음이 들이기 순서 2번으로 `main` 을 합칠 때 두 행을 모두 살린다.

### 1. 무엇이 문제인가

`체계 §4.15` 는 «폴더 하나가 절 번호 공간 하나다» 라고 적었고, 검사기도 폴더마다 공간을 따로 셌다.
2026-11-26 `SyRS` 의 `011_compliance_watch.md` 가 조각이면서 다시 진입이 되어 하위 짝 폴더를 열었다 — 겹친 짝 폴더의 첫 사례다.
그러자 같은 문서의 바깥 조각과 하위 조각이 서로 다른 공간이 되었다.

- 바깥 조각과 하위 조각이 같은 절 번호를 써도 `검사 D32` 가 못 본다.
- 안쪽 진입을 가리키는 링크는 바깥 폴더만 보고, 하위 조각의 절은 «없는 절» 로 읽는다.
- 읽는 사람에게는 한 문서인데 검사기는 둘로 센다.

### 2. 실측 (2026-11-26 · 코드를 고치지 않고 함수만 바꿔 끼워 잼)

| 저장소 | 겹친 짝 폴더 | 지금 `D32` | 문서 단위 `D32` |
|---|---:|---:|---:|
| ai_agent_skills | 1 | 0 | 0 |
| md_to_video | 0 | 0 | 0 |
| triangle_game | 0 | 0 | 0 |
| cloudflare_proj | 0 | 0 | 0 |

- 절 참조 판정: 공간이 넓어지는 참조는 181개 · 101파일이다(전부 14 → 20 파일 · `SyRS` 진입 · `SyRS §N` 표지). 판정이 뒤집힌 것은 0이다.
- 진입 파일까지 세면 오탐이 4건 난다 — 체계 진입의 지도 제목 셋, 낱말로 시작하는 제목 `#### 4 와 7 은 …` 하나.
- 함정 하나 — `entrypoint: file` 진입은 자기 폴더 안에 있다. «진입의 부모가 절 노드면 오른다» 만 쓰면 제자리를 돈다(시제품이 멈췄다).

### 3. 고칠 것

#### 3.1 코드 — `scripts/check_docs.py`

1. 맨 바깥 절 노드 폴더까지 오르는 도우미를 둔다.
   진입의 부모가 지금 폴더와 다르고 절 노드일 때만 오르고, 방문한 폴더는 다시 오르지 않는다.
2. `_space_of_path` — 그 문서의 맨 바깥 진입 + 모든 단의 절 노드 폴더에 든 조각을 낸다. 절 노드가 아닌 하위 폴더는 넣지 않는다.
   진입을 가리키는 링크는 바깥이든 안쪽이든 문서 전체를 본다(`SDD_RM §19.2` 와 같다).
3. `check_section_numbers`(`검사 D32`) — 맨 바깥 짝 폴더로 묶는다. 진입 파일은 지금처럼 세지 않는다. 알림 이름은 그대로다.
4. 주석과 docstring 의 «폴더 하나 = 절 번호 공간 하나» 를 고친다.

바꾸지 않는 것 — `in_section_node` · `section_node_dirs`(`검사 W14` 용어표 · `L2` 상위 위임 · `D62` 지도). 이것들은 공간이 아니라 «조각인가 · 어느 지도인가» 를 묻는다.
`gen_tags` 는 검사기의 번호 공간을 가져다 쓰므로 코드는 그대로 두고, 구현 뒤 `--check` 로 결과를 잰다.

#### 3.2 시험 — `tests/test_nested_pair_folder.py`

- 바꾼다 — 하위 조각의 번호 공간 시험을 «문서 전체» 단언으로 바꾼다. 하위 조각 · 바깥 조각 · 바깥 진입 · 안쪽 진입 어디서 재도 같은 다섯 파일이어야 한다.
- 더한다 — 바깥 조각의 `## 2.` 와 하위 조각의 `## 2.` 가 겹치면 `검사 D32` 가 한 건을 낸다. 지금 코드에서는 실패해야 한다.
- 더한다 — 하위 조각의 맨 `§2` 가 바깥 조각의 제목으로 살아 있다.
- 더한다 — `entrypoint: file` 꼴 폴더와 그 안 짝 폴더에서도 공간 계산이 끝나고 같은 답을 낸다.
- 머리 docstring 의 번호 공간 줄을 «문서 하나가 한 공간이다» 로 고친다.

#### 3.3 규격 문장 — 체계(`rule_file`)

- `044_folder_form.md` «절 번호» 행 → «**문서 하나가 절 번호 공간 하나다** — 짝 폴더가 몇 단으로 겹쳐도 같은 문서의 조각은 모두 한 공간이고, 조각 사이에서도 번호는 유일하다(아래 · 이 문서 v8.327)».
- 같은 파일 `[절번호유일]` 절 — 제목을 «문서 안에서» 로 바꾸고 닻은 그대로 둔다. «짝 폴더가 겹쳐도 공간은 하나다» 문단을 하나 더한다.
- `052_reference.md` 의 «자기 절» 행 — «한 파일, 또는 폴더형 진입점과 그 조각 전부» 뒤에 «(겹친 짝 폴더의 조각까지)».
- `980_glossary.md` 의 «번호 공간» — 같은 말을 덧붙인다. 계획 뒤에 더했다(2026-11-26 · 작업 단계) — 변경 계약 `rule-file-to-glossary` 가 같은 정의를 가진 용어표를 짚었다.

#### 3.4 설계 문장 — SDD_RM(사슬 · 사람 검토에서 멈춘다)

- `190_doc_plain_ref.md`(`SDD_RM §19.2`) — «짝 폴더가 겹치면 맨 바깥 진입까지 올라가 한 공간으로 묶는다 · `entrypoint: file` 진입은 제 폴더 안에 있어 오르기를 거기서 멈춘다» 한 줄.
- `020_overview.md` 의 `검사 D32` 대상 행 — «문서 하나가 절 번호 공간 하나다(겹친 짝 폴더의 조각은 바깥 문서와 함께 센다 · 진입 파일은 세지 않는다)».
- `980_glossary.md` 의 «번호 공간» — «(겹친 짝 폴더 포함)».
- `CHANGELOG.md` 한 항목.

#### 3.5 판 — `v8.327` · 이행 없음

- `체계 §13.2` 셋째 갈래 «기존 표기가 규격 밖이 되었다» 가 예다. 바깥 조각과 하위 조각이 같은 번호를 쓰는 꼴은 전에는 허용됐고 이제는 규격 밖이다. 실물은 0이다.
- 판 거름 표(`CODE_SINCE`)에는 적지 않는다. 따르는 셋은 겹친 짝 폴더가 없어 침묵하고, `D32` 전체를 걸면 옛 폴더 안 겹침까지 걸러진다([DD-RM-65]<!--r731524318750-->).

### 4. 차례

1. 착수 차례를 받으면 시험을 먼저 쓴다 — 새 시험이 지금 코드에서 실패하는지 확인한다.
2. 코드 → 규격 문장 → SDD_RM 셋.
3. **멈춤** — SDD 문장 승인(«번호 공간 SDD 승인»).
4. 승인 뒤 들이기 단계 — 판 `v8.327` 여덟 걸음 · 생성기 · 신선도 · `check_all` · 커밋 · push. 공유 파일은 이 단계에서만 고친다.

### 5. 무엇을 했나 (2026-11-26)

- 계획대로 했다. 계획과 다른 것은 셋이다.
  - 체계 용어집 `980_glossary.md` 의 «번호 공간» 행을 더 고쳤다 — 변경 계약이 짚었다. 옆 묶음도 같은 파일을 고쳐 사람이 «둘 다 두고 들일 때 풀기» 로 정했다.
  - `scripts/messages` 의 `D32` 안내 문장(ko · en)을 «문서 하나» 로 맞췄다 — 문서 추적 환기 뒤 grep 으로 찾았다.
  - Guide `041_hook_deep_dive.md` 의 `D32` 한 줄(«폴더 안 · 폴더로 묶는다»)을 «문서 안 · 맨 바깥 짝 폴더로 묶는다» 로 고쳤다 — 들이기의 신선도 판정에서 찾았다.
- 시험: 새 시험 넷이 고치기 전 코드에서 넷 다 실패했고, 고친 뒤 관련 시험 133개가 통과했다. 회귀 전체는 들이기의 `check_all` 이 돌렸다.
- 숨은번호 열쇠가 바뀐 참조는 0건이다(`gen_tags --check`).

## 용어 요약표

| 용어 | 쉬운 설명 |
|---|---|
| 번호 공간 | 절 번호가 겹치면 안 되는 범위 |
| 겹친 짝 폴더 | 짝 폴더의 조각이 다시 진입이 되어 옆에 연 하위 짝 폴더 |
| 판 거름 | 따르는 저장소가 아직 밟지 않은 판의 검사를 실패로 세지 않는 장치 |
