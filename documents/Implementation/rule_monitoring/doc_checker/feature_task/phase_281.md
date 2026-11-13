---
type: phase
updated: 2026-11-13
status: draft
tag: t153694871979
---

## Phase 281 — 새로 알리는 검사 셋 · `D62` 나뉜 문서의 지도 · `D63` 설계의 Feature 표 · `D64` `SKILL.md` 분량 (2026-11-13)

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **상위** | [계획서](../feature_plan.md)<!--r923254708673--> · 앞 Phase [280](phase_280.md)<!--r546307982661--> · 묶음 [`W10` 계획서](../../../../Works/new_alarm_checks_w10/work_plan.md)<!--r833033239155--> 4.4 조율표 |
| **대기열** | `Q-392` · `Q-384` |
| **이행** | 감시 설계 판정 절차([DD-RM-14]<!--r566646774720-->) 아래의 [DD-RM-73]<!--r429803589467--> · [DD-RM-74]<!--r607084416161--> · [DD-RM-75]<!--r499009739818--> · 설정 열쇠 [설정파일]<!--r284756006030--> 의 `skill_read_bytes` |
| **변경 대상** | `scripts/check_docs.py`(`check_entry_maps` · `check_feature_tables` · `check_skill_size` · `Thresholds.skill_read_bytes` · 코드 등재 넷) · 새 시험 `tests/test_check_d62_d64.py` · skill `doc-verify` §3<!--r210846598718--> · `doc-sdd` 자기검사 표 · `Guide/system_internals.md` 코드 표 |
| **상태** | 진행 중 — 구현 끝 · 판 걸음 · 마감은 묶음 `W10` 이 밟는다 |
| **작성자** | Claude (Opus 5.5) · 작업자 AI 세션 `aas_worker_20261113_4` |

### 조정 기록

조정 기록은 묶음의 [진척](../../../../Works/new_alarm_checks_w10/work_task.md)<!--r829776718306--> 이 갖는다.

### 1. 무엇을 했나

- **`D62`**(저장소 단위) — `entrypoint: directory` 진입 파일마다 짝 폴더 바로 아래 `.md` 의 이름(파일 이름 · 확장자를 뗀 이름)이 진입 파일 본문에 낱말 경계로 나오는지 본다. 펜스 안은 세고 변경이력 구역은 세지 않는다 · 조각 하나에 지적 하나.
- **`D63`**(저장소 단위) — `type: sdd` 문서가 `Implementation/<Unit>/<Feature>/feature_task.md` 를 링크로 하나라도 가리키면, 그 Unit 아래 `feature_task.md` 를 가진 폴더 가운데 안 가리킨 것을 Unit 마다 한 건으로 알린다.
- **`D64`**(문서 단위) — `skills/<이름>/SKILL.md` 의 바이트가 `skill_read_bytes`(기본 51,500)를 넘으면 바이트와 어림 토큰을 알린다. `run` 과 `run_one` 둘 다 부른다.
- **등재** — `CODE_ORDER` · `CODE_DESC` · 계열 지도(`D62` 전 계열 · `D63` 은 `sdd` · `D64` 는 보편) · 코드가 선 판(`v8.294`) · [doc-verify §3]<!--r210846598718--> · `doc-sdd` 자기검사 표(`D63` 이 `sdd` 층 코드라 `검사 D28` 이 요구한다) · Guide 코드 표.

### 2. 시험 먼저

`tests/test_check_d62_d64.py` 열아홉 — 고치기 전 코드에서 **열아홉 다 실패**했다(함수 · 설정 열쇠가 없다). 고친 뒤 다 통과.
요구 [SR-200]<!--r590622385998--> ~ [SR-202]<!--r483518776005--> 의 검증 칸을 그대로 짝으로 두었다 — 낱말 경계 · `entrypoint: file` · 설계 아닌 문서 · Unit 둘 · 설정 파일 · 편집 순간과 일괄 검사의 같음을 더했다.

### 3. 회귀

전체 회귀에서 `test_integration.py::TestDeployMatrix::test_copy_deployments_match_the_repo` 하나가 실패한다 — skill 둘(`doc-sdd` · `doc-verify`)을 고친 뒤 `sync_all` 전이라 copy 배포본이 뒤처졌다. 묶음 `W8` 때와 같은 예상 실패이고 `sync_all` 뒤에 다시 돌린다.

### 4. 실물에서 1건 — 계획의 실측(0)과 다르다

이 저장소에서 `D62` 가 하나 운다 — `Project_Task.md` 의 짝 폴더 `Project_Task/CHANGELOG.md`.
그 이름은 진입 파일의 «변경이력» 절 안 한 줄(«이력은 그 파일로 옮겼다»)에만 있다 — 계획의 계측기는 변경이력 구역을 빼지 않아 0 으로 셌다.
따르는 저장소 다섯은 그대로 0 이다(2026-11-13 · 새 함수로 직접 잼).
처리는 문서를 고치는 쪽으로 정했다(조정 쪽 결정 «W10 층 4 — (가)») — `Project_Task.md` 머리글 표에 «변경이력 → 짝 폴더의 `CHANGELOG.md`» 한 행을 두었고 `D62` 는 0 이 되었다.
검사 · 설계 · 요구는 그대로다 — 요구 [SR-200]<!--r590622385998--> 검증의 «변경이력에만 있으면 뜬다» 를 지킨다.

## 용어 요약표

| 용어 | 쉬운 설명 |
|---|---|
| 짝 폴더 | 진입 파일 옆에 선 같은 이름의 폴더 — 나뉜 조각이 들어 있다 |
| 저장소 단위 · 문서 단위 | 여러 파일을 함께 봐야 하는 검사 · 그 파일 하나로 끝나는 검사 |
| 예상 실패 | 고친 것이 아직 배포되지 않아 나는 실패 — 배포 뒤 사라진다 |
