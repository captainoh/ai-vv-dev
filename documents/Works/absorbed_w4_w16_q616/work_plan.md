---
type: work_plan
updated: 2026-12-16
status: closed
tag: t639811992960
---

# 흡수한 module 의 같은 이름 작업 폴더를 `검사 W4` 가 가르고, 진입점 없는 module 을 `검사 W16` 이 묻기 `Q-616` · `Q-617` — 계획

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **대기열** | `Q-616` · `Q-617` — 착수 때 «예정» 행을 지우고 닻을 이 문서 1.1 · 1.2 절로 옮겼다 · 행 전문은 커밋 `dd67b7419` 의 `documents/Project_Task.md` 62 · 63행이 갖는다 |
| **이 걸음** | `SDD` — 멈춤 «가 SDD 승인» · 계획은 승인됐다(2026-12-16 · 10 절) |
| **변경 대상** | 계획 단계 — `documents/Works/absorbed_w4_w16_q616/work_plan.md` · `documents/Works/absorbed_w4_w16_q616/work_task.md` · `documents/Works/absorbed_w4_w16_q616/walkthrough.md` · `documents/Project_Task.md`(«진행 중» 한 줄 · «예정» 의 `Q-616` · `Q-617` 행 지움)<br>작업 단계(승인됐다 · 2026-12-16) — 6 절의 표 |
| **변경 대상** | 작업 단계 — `scripts/check_docs.py` · `scripts/enclosing_root.py` · `tests/test_check_docs.py` · `tests/test_check_docs_w16.py` · `tests/test_enclosing_root.py` · `documents/Implementation/rule_monitoring/doc_checker/feature_task/phase_335.md` · `documents/Implementation/rule_monitoring/doc_checker/feature_plan.md` · `documents/Integration_Test/Integration_Test.md` · `documents/Integration_Test/CHANGELOG.md`(마감 때 6 절의 표에서 경로로 옮겨 적었다 — 장부가 머리글 행만 읽는다) |
| **들이기 단계에서 고칠 공유 파일** | `.doccheck.json` · `documents/documentation_system/Changelog/change_log_2026-12-16_v8.353_w4_by_place.md` · `documents/documentation_system/migration_table.md` |
| **상위** | `Q-616` — 요구 [SR-32]<!--r561898453301-->(문서 규격 이탈을 기계가 검출한다) · [체계 §5.6]<!--r111260224460--> 의 `W4` 행 · `Q-617` — 요구 [SR-272]<!--r170968611060--> 의 검증 문장을 지키게 하는 구현 · `SR-272` 은 `W4` 를 덮지 않는다 |
| **변경 대상(설계)** | 감시 설계 [DD-RM-14]<!--r566646774720-->(`검사 W4` · `W16` 절) · [DD-RM-106]<!--r830442507092-->(자리 맞대기 공용 함수 · «미정» 한 줄) |
| **사슬 항목** | 요구는 신설하지 않는다(사람 «설계만(신설 없음)») · 설계는 `DD-RM-14` · `DD-RM-106` 을 고친다 · 시험 계획은 기존 시험 항목에 사례를 더한다 — 사슬 층은 `SDD` · 시험 계획 둘 |
| **제공 · 필요** | 제공 — `check_docs.py` 의 `W4` 자리 맞대기 · `enclosing_root.py` 에 «진입점 없는 module» 을 가르는 함수 하나(이름은 작업 단계에서) · 필요 — `enclosing_root.py` 의 `in_absorbed_module` · `join_link` · `norm` · `inside`(`Q-613` 이 만든 것) |
| **판 올림 예측** | 올린다(한 판) — 검사기의 판정이 바뀐다 · 번호는 들이기 때 앞 묶음(다 · 나) 뒤로 |
| **검사 무게** | 회귀 시험 13단계가 든다(`scripts/` · `tests/` 를 고친다) · 따르는 저장소의 지적 변화는 `triangle_game` 하나에서 잰다(4 절) |
| **필요한 번호** | 받았다(2026-12-16 장부) — `Phase-rule_monitoring.doc_checker-335` · `DD-RM` · `IT` 는 필요해지면 조정자 AI 세션에게 청한다 |
| **진척** | [work_task.md](work_task.md)<!--r922515862622--> · 결과는 [walkthrough](walkthrough.md)<!--r500919907935--> |
| **작성** | 2026-12-16 · Claude Opus 5.5(작업자 AI 세션 · 떼어 낸 작업 폴더 `aas-worker-20261216-4`) |

---

## 1. 대기열 — 무엇을 바라나

### 1.1 `검사 W4` 가 같은 이름 작업 폴더를 흡수한 module 과 top 사이에서 가르게 한다

`검사 W4`(종료된 issue 인데 계획서가 `closed` 가 아니다)는 완료 구역 링크에서 `Works/<이름>/` 의 «이름» 만 뽑아, 판정 루트 자기 `documents/Works/<이름>/` 을 본다.
흡수한 module 과 top 에 같은 이름 폴더가 있으면 한쪽의 완료 등재가 다른 쪽 폴더의 판정으로 읽힌다.
`Q-613`(900차)은 `검사 W16` · `hook H11` 만 «자리» 로 고쳤고 `검사 W4` 를 남겼다.

### 1.2 `Project_Task.md` 없는 흡수 module 의 단위를 `검사 W16` 이 물을지 정한다

자기 `Project_Task.md` 가 없는 흡수 module 의 작업 단위는 지금 어느 루트의 `검사 W16` 도 묻지 않는다.
설계 [DD-RM-106]<!--r830442507092--> 의 «미정»(`033_hook_code.md` 911행 · 2026-12-15)이 이 갈림을 받는다 —
의도라면 [SR-247]<!--r139490310639--> 에 `SyRS` 예외를 달고, 아니면 top 루트가 module 단위도 묻게 넓힌다.

## 2. 목적이 살아 있나 — 다시 쟀다 (2026-12-16)

`triangle_game`(main `23ae4675`)을 작업 폴더 밖(scratchpad)에 `git clone --local` 로 떠서 aas 의 `check_docs.py --all-roots` 로 쟀다. 원본 저장소에는 쓰지 않았다.

| 사례 | 심은 것 | 지금 결과 | 옳은 결과 |
|---|---|---|---|
| 지금 그대로 | 없음 — 세 `surface_sweep_q601` 계획서 모두 `closed` | `W4` 0건 | 0건 |
| A | `backend` 계획서만 `draft` | `backend` 루트가 1건(발췌 `module_task/` 링크로) | 1건 — 맞다 |
| B | top 계획서만 `draft` | top 루트가 1건 | 1건 — 맞다 |
| **E** | `backend` 계획서 `draft` · `backend` 발췌 항목 파일 지움 | **0건** | 1건 — top 완료 항목이 `backend/…/Works/surface_sweep_q601/` 를 가리키는데 top 은 이름만 보고 제 `documents/Works/surface_sweep_q601/`(`closed`)를 본다 |
| **F** | top 자기 완료 항목 지움 · top 계획서 `draft`(top 일은 아직 열림) | **1건(거짓)** | 0건 — `backend` · `hosting` 의 완료 항목 링크가 이름으로 top 폴더에 걸린다 |

- 결과: `Q-616` 의 목적은 살아 있다 — 거짓 침묵(E)과 거짓 warning(F)이 둘 다 재현된다.
  - 근거: 위 표 · 명령은 진척 단계 1 에 남겼다.
  - 확신도: 재현은 확인했다. 다만 따르는 저장소에서 지금 실제로 울거나 침묵하는 사례는 없다(지금 그대로 0건).
- 결과: `Q-617` 의 목적도 살아 있다 — 다만 실물이 없다.
  - 근거: 따르는 저장소 넷과 aas 에서 `git ls-files` 로 `*/documents/` 를 가진 흡수 module 을 셌다 — `triangle_game` 의 `backend` · `hosting` 둘뿐이고 둘 다 `Project_Task.md` 가 있다.
  - 근거: `SR-272` 검증 문장 «상위에도 module 에도 줄이 없으면 등록 없음 · 등재 없음을 알린다» 를 그 구성에서 `검사 W16` 이 지키지 못한다(`DD-RM-106` «미정» 이 스스로 적었다) — 요구와 구현 사이의 빈틈이다.
  - 확신도: 빈틈은 설계 문장과 코드(`check_unregistered_units` 가 `docs_dir / TASK_FILE` 이 없으면 곧장 돌아선다)로 확인했다. 실물이 없으니 «언제 깨지나» 는 추정이다.

## 3. 방안 — 권고와 다른 안

### 3.1 `Q-617` — 진입점 없는 module 의 단위

| 안 | 무엇 | 사슬 | 걸리는 것 |
|---|---|---|---|
| **(나) 권고** | top 루트의 `검사 W16` 이 «자기 `Project_Task.md` 가 없는» 흡수 module 안의 단위도 묻는다 — 맞대기는 `DD-RM-106` 의 자리 맞대기 그대로 | `SyRS` 그대로(`SR-272` 검증이 이미 요구한다) · `SDD` 는 «미정» 을 규칙으로 바꾼다 | 진입점 있는 module 은 그 module 루트가 이미 묻는다 — 둘 다 물으면 같은 단위가 두 번 운다. 그래서 «진입점 없는» 으로 좁힌다 |
| (가) | «진입점 없는 흡수 module 은 `검사 W16` 이 묻지 않는다» 를 규칙으로 적는다 | `SR-247` · `SR-272` 에 예외 문장 · `SDD` 규칙 | `SR-272` 검증 문장 하나를 걷는다 — 요구를 좁힌다 · 여는 쪽 빈틈은 남고 닫는 쪽만 `hook H11` 이 받는다 |
| (다) | 실물이 생길 때까지 «미정» 으로 둔다 | 없음 | 요구와 구현의 빈틈이 그대로 남는다 · 대기열을 닫을 수 없다 |

- 권고 근거: (나)는 이미 있는 요구를 지키는 쪽이고 사슬을 덜 흔든다 — `SyRS` 층을 열지 않는다.
  - 근거: `SR-272` 검증 문장 · `doc-syrs §4.4`<!--r547809374974-->(넓히지 않는다 — (나)는 넓히지 않는다, 이미 적힌 것을 지킨다).
  - 확신도: 사슬 판단은 요구 문장을 직접 읽어 확인했다. 코드 몫이 작다는 것은 추정이다(`check_unregistered_units` 가 «이번 변경» 을 git 으로 이미 거두므로 거르는 조건 하나 · 맞대기는 공용 함수 재사용).
- (가)를 고를 때: 흡수 module 에 진입점을 두지 않는 운용을 «module 쪽 기록은 없다» 로 정하는 셈이다 — 사람이 그 운용을 원하면 (가)다.

### 3.2 `Q-616` — `검사 W4` 를 자리로

| 안 | 무엇 | 걸리는 것 |
|---|---|---|
| **(ㄱ) 권고** | 완료 구역 링크를 «이름» 이 아니라 그 링크가 적힌 파일 기준으로 풀어 «자리»(폴더)로 거둔다 · 빼는 것(«진행 중» 표)도 자리로 · 판정은 그 자리의 계획서 | 자리가 흡수 module 안이면 누가 판정하나를 정해야 한다 — 3.3 |
| (ㄴ) | 흡수 상태에서만 자리로(`DD-RM-106` 처럼) · 흡수 없는 저장소는 이름 그대로 | 흡수 없는 저장소에서도 «다른 폴더의 같은 이름» 은 없지만(한 `Works/` 에 같은 이름은 하나뿐), 루트 밖 링크(`../../other/Works/x/`)가 이름으로 걸리는 틈이 남는다 · 갈래가 둘이라 시험이 둘 |

- 권고 근거: `W4` 는 «Stop 마다 도는» `hook H11` 과 달리 `check_all` 에서만 돌아, 링크를 모두 풀어도 비용이 문제 되지 않는다 — `DD-RM-106` 이 흡수 상태로 좁힌 까닭(Stop 무게 · 따르는 저장소 새 지적)이 여기서는 약하다.
  - 근거: `DD-RM-106` 첫 문단의 «왜» · `DD-RM-55`(Stop 무게).
  - 확신도: 비용 판단은 추정이다. 흡수 없는 저장소에서 지적이 늘지 않는다는 것은 작업 단계에서 aas · 따르는 저장소 넷에 돌려 잰다(4 절).

### 3.3 자리가 흡수 module 안일 때 누가 판정하나

| 안 | 무엇 | 걸리는 것 |
|---|---|---|
| **(1) 권고** | module 에 자기 진입점(`Project_Task.md` 나 `module_task.md`)이 있으면 그 module 루트가 판정하고, 없으면 top 루트가 판정한다 | E 사례(발췌가 빠진 경우)는 top 이 침묵한다 — 발췌 누락은 `check_all` 9단계(module 발췌)가 이미 잡는다 |
| (2) | top 루트가 제 완료 구역이 가리키는 자리를 module 안까지 모두 판정한다 | 같은 계획서 하나가 top · module 두 루트에서 두 번 운다(사례 A) — [경보양]<!--r384691331686--> (1) |

- 권고 근거: `Q-617` 의 (나)와 같은 갈림 규칙이 된다 — «자기 진입점이 없는 흡수 module 의 단위는 top 이 묻는다». 두 검사에 같은 문장 하나.
  - 확신도: 9단계가 E 를 받는다는 것은 `gen_module_task.py --check` 의 뜻으로 추정했다 — 작업 단계에서 E 사례로 확인한다.

## 4. 검증 — 무엇으로 재나

- 시험(`tests/test_check_docs.py` 의 `W4` 갈래 · `tests/test_check_docs_w16.py` · `tests/test_enclosing_root.py`)에 사례를 더한다 — 위 표의 E · F, 진입점 없는 module 의 등록 있음 · 없음, 진입점 있는 module 에서 두 번 울지 않음, 품은 상위에서 아직 열린 module 일(10 절 (6) 두 사례).
- 따르는 저장소 넷과 aas 에 고친 검사기를 돌려 `W4` · `W16` 수가 바뀌는지 잰다 — 바뀌면 멈춰 보고한다. 원본에는 쓰지 않는다(scratchpad clone).
- 전체 `pytest` 는 뒤에서 돌려 파일로 받고 종료 코드를 따로 남긴다.

## 5. 사슬 층 — 차례와 멈춤

| 층 | 권고 안에서 | 멈춤 이름 |
|---|---|---|
| `SyRS` | **열지 않는다**(2026-12-16 승인 — 10 절) · 계획 때 권고는 요구 신설 1 이었다 | — |
| `SDD` | `020_overview.md` 의 `검사 W4` 절(거두는 것 · 빼는 것을 자리로 · 3.3 갈림) · `검사 W16` 절 한 줄 · `033_hook_code.md` 911행 «미정» 을 규칙으로 · 두 설계 변경이력 | «가 SDD 승인» |
| 시험 계획 | 묶음 다(`Q-618`)가 `Integration_Test.md` 를 나눈 뒤 — 원래 폴더 main 을 이 가지에 합친 다음 그 자리의 `검사 W16` · `W4` 시험 항목에 사례를 더한다 | «가 시험 계획 승인» |
| 구현 | `check_docs.py` · `enclosing_root.py` · 시험 · `doc_checker` Phase 하나 | 멈춤 없이 들이기까지(층 승인이 끝난 뒤) |

- `SyRS` 를 여는 근거: `검사 W4` 에는 지금 상위 요구가 없다(`Q-566` 도 `SDD` 만 고쳤다) — `doc-syrs §0`<!--r457232371623--> 은 «상위 요구가 없다» 를 대개 요구 쪽 결손으로 본다.
  - 다른 답: `Q-566` 처럼 `SyRS` 를 열지 않고 `SDD` 만 고친다 — 그러면 «같은 이름을 가른다» 가 `W16` · `H11` 에는 요구로, `W4` 에는 설계로만 남는다.
  - 확신도: 요구 신설이 맞는지는 판단이다 — 이 멈춤에서 정한다.
- `OCD` 는 열지 않는다 — 운용 흐름(누가 어떤 차례로 쓰나)은 그대로다.

## 6. 고칠 파일 (작업 단계 · 권고 안 기준)

| 파일 | 무엇 |
|---|---|
| `documents/SDD/020_SDD_rule_monitoring/020_overview.md` | `검사 W4` 절 · `검사 W16` 절 |
| `documents/SDD/020_SDD_rule_monitoring/033_hook_code.md` | `DD-RM-106` «미정» 한 줄을 규칙으로 |
| `documents/SDD/020_SDD_rule_monitoring/CHANGELOG.md` | 변경이력 — **묶음 나도 쓴다**(들이기 때 맨 위 줄 부딪힘 · `L1` 로 풀 것) |
| `documents/Integration_Test/Integration_Test.md` · `documents/Integration_Test/CHANGELOG.md`(묶음 다가 나눈 뒤의 자리 — 합친 뒤 확정 · 2026-12-16) | 시험 항목에 사례 · 변경이력 |
| `scripts/check_docs.py` | `check_closed_issues` · `_open_issues` 자리 맞대기(품은 상위의 «진행 중» 도 읽는다 — 10 절 (6)) · `check_unregistered_units` 가 진입점 없는 module 단위도 거둔다 · `check_tags`(`D15`) 함수 설명 한 줄 — `Q-620` 짝(10 절 (5)) |
| `scripts/enclosing_root.py` | 진입점 없는 module 을 가르는 함수 하나 |
| `tests/test_check_docs.py` · `tests/test_check_docs_w16.py` · `tests/test_enclosing_root.py` | 사례 |
| `documents/Implementation/rule_monitoring/doc_checker/feature_task/phase_335.md`(새 파일) · `feature_task.md`(색인 생성) · `feature_plan.md`(`implements` 를 볼 뿐 — 요구 신설이 없어 안 바뀔 수 있다) | 구현 Phase |
| `documents/Guide/system_internals.md` | 확인만 — `W4` · `W16` 동작 서술이 있으면 맞춘다(지금 252행은 목록뿐이라 안 고칠 듯) |
| 판 올림 — `documents/documentation_system/CHANGELOG.md` · `documents/documentation_system/Changelog/change_log_<날짜>_<판>_….md`(새 파일) · `documents/documentation_system/migration_table.md` · 필요하면 `documents/documentation_system/051_checks.md` 의 `W4` 행 | 판 한 칸 |
| `documents/Traceability.md` | 생성기 재실행 — 요구를 신설하지 않으므로 바뀌지 않을 수 있다(`implements` 가 바뀌면 바뀐다) |
| 닫기 — `documents/Project_Task.md` · `documents/Project_Task/completed_901_930/entry_<날짜>_q616_….md`(새 파일) · `documents/Project_Task/completed_901_930.md`(색인 생성) · `documents/Tag.md` · `documents/documentation_system/Tag.md`(사전 생성) · `documents/Works/README.md`(Works 색인 생성) · `documents/metrics.md`(«미정» 목록 생성 — 한 줄 줄어든다) | 닫기 · 생성기 |

- 닫기가 건드릴 참조: 닻 `t971749599121` · `t327704910591` 을 가리키는 곳은 0건(2026-12-16 `gen_tags --context` 조회) — 닫기 직전에 한 번 더 조회한다.
- 계획 점검 물음 둘(`doc-work §1.5`): 바꾸는 진입점을 설명하는 안내서는 `Guide/system_internals.md` 하나 · 바꾸는 함수를 mock 으로 바꿔 끼우는 시험은 없다 — `tests/` 에서 `monkeypatch` · `mock` 과 그 함수 이름(`check_closed_issues` · `_open_issues` · `check_unregistered_units` · `enclosing_task_root` · `in_absorbed_module`)이 한 줄에 함께 든 곳 0건(2026-12-16 `grep`).

## 7. 필요한 번호 — 조정자 AI 세션이 장부로

| 계열 | 개수 | 쓰는 곳 |
|---|---|---|
| 요구 `SR` | 0 | 신설하지 않는다(10 절) |
| 설계 `DD-RM` | 0 | 기존 절을 고친다 — 새 항목이 필요해지면 그때 청한다 |
| 시험 `IT` | 0 ~ 1 | 기존 항목에 사례를 더할 생각 — 필요해지면 그때 청한다 |
| `Phase-rule_monitoring.doc_checker` | 1 — `335` 받음 | 구현 |
| 대기열 `Q` | 0 | 남길 것이 생기면 그때 |

## 8. 판 올림

**올린다(한 판)** — `검사 W4` 의 판정 대상이 바뀌고 `검사 W16` 이 새 단위를 묻는다. 따르는 저장소의 지적 수가 바뀔 수 있다.
이행은 없을 것으로 본다(따르는 쪽이 고칠 문서 없음) — 4 절의 측정이 다르면 고친다. 판 번호는 들이기 때 앞 묶음 뒤로 받는다.
갈래는 `doc-edition` 의 첫 갈래(검사가 새로 울 수 있다)다 — 이행 없음 · 판 기록에 «`W4` 판정 대상 변경 알림» · 코드 표에 «그 검사가 서는 판»(10 절 (4)).

## 9. 결과

(닫을 때 쓴다.)

## 10. 승인과 보완 (2026-12-16)

**정해진 것** — `Q-617` (나) · `Q-616` (ㄱ) 모든 저장소 · 갈림 (1) · 판 올림은 권고대로 · **`SyRS` 는 열지 않는다**.
사람의 원문 «설계만(신설 없음)» · 위임 «위임(사슬 승인 포함)» — 경위는 [진척 조정 기록](work_task.md)<!--r922515862622-->.

### (1) `SyRS` 층이 없는 까닭

- 이 고침은 «무엇을 약속하나» 가 아니라 «어떻게 맞대나» 만 바꾼다(`doc-syrs §1`<!--r533116839053-->).
  - 근거: `Q-616` 의 가까운 상위는 요구 [SR-32]<!--r561898453301-->(문서 규격 이탈을 기계가 검출한다)와 [체계 §5.6]<!--r111260224460--> 의 `W4` 행이다 — 저 행이 «종료 판정의 정본은 완료 등재» 를 이미 약속한다.
  - 근거: 선례 `Q-566`(`검사 W4` 의 «진행 중» 빼기)도 `SDD` 만 고쳤다.
- `SR-272` 은 `W4` 를 덮지 않는다 — 저쪽은 `SR-247` · `SR-47`(등록 · 등재가 있나)의 몫이다.
- `Q-617` 은 `SR-272` 검증 문장 «상위에도 module 에도 줄이 없으면 등록 없음 · 등재 없음을 알린다» 를 지키게 하는 구현이다.
- 그래서 사슬 층은 `SDD` · 시험 계획 둘이다. 5 절의 계획 때 권고(요구 신설 1)는 걷었다.

### (2) 판정 루트의 «진입점» — 검사마다 «그 검사가 읽는 파일이 있는가»

| 검사 | 읽는 파일 | module 이 판정하는 때 | top 이 판정하는 때 |
|---|---|---|---|
| `검사 W16` · `hook H11` | `Project_Task.md` 의 «진행 중» 표(·완료 아카이브) | module 에 `Project_Task.md` 가 있다 | 없다 — `module_task.md` 만 있어도 top |
| `검사 W4` | `project_task_files` — `Project_Task.md` · `module_task.md` 와 그 아카이브 | 그 목록이 비지 않는다 | 비었다 |

- 결과: `module_task.md` 만 있는 module 에서는 두 검사의 판정 루트가 갈린다 — `W16` 은 top · `W4` 는 module.
  - 근거: `scripts/enclosing_root.py` 61행(`documents/Project_Task.md` 만 본다) · `scripts/check_docs.py` 2275행(`W16` 은 `Project_Task.md` 가 없으면 돌아선다) · 1537 · 1538행과 1567 ~ 1580행(`W4` 는 `module_task.md` 와 그 아카이브도 읽는다).
- 판단: 조정 쪽 보완과 같다 — 갈리는 것이 옳다.
  - 근거: `module_task.md` 는 완료 행만 담는 발췌본이라 «진행 중» 표가 없다([체계 §4.14.2]<!--r183608548257-->) — `W16` 이 그 module 에서 물을 자리가 없다. 거꾸로 `W4` 는 그 발췌의 완료 행으로 module 안 폴더를 판정할 수 있다.
  - 확신도: 코드 줄은 직접 읽어 확인했다. 갈리는 것이 사람에게 혼란을 주는지는 추정이다 — 설계 `DD-RM-106` 에 한 줄로 밝혀 둔다.

### (3) `Q-616` 자리 풀기

- 링크를 «그 링크가 적힌 파일» 의 폴더 기준으로 잇고 `..` 를 접는다(`os.path.normpath`) — 아카이브 깊이가 제각각이라 `docs_dir` 기준으로 풀면 틀린다.
- `#` 뒤는 떼고, `://` 가 든 링크(URL)는 버린다.
- 거두는 것: 풀린 자리가 그 루트의 `documents/Works/<이름>/` 안이면 그 폴더 · 갈림 (1) 에 따라 **자기 진입점(`project_task_files`)이 빈 흡수 module** 의 `documents/Works/<이름>/` 안이면 그 폴더도.
  - 해석: 조정 쪽 보완 문장(«`docs_dir/Works/<이름>/` 안일 때만»)에 갈림 (1) 의 top 몫을 더했다 — 빠뜨리면 진입점 없는 module 의 종료 표시를 아무도 묻지 않는다.
  - 근거: 갈림 (1) 의 승인 · `Q-617` 과 같은 문장.
- **`normpath` 면 족하다**고 판단했다.
  - 근거: 견주는 두 쪽(풀린 링크 · 그 루트의 `Works/`)이 같은 루트 문자열에서 나와 앞머리가 같다 · 실경로가 필요한 것은 git 이 낸 경로와 견주는 `W16` 이다(`DD-RM-106` 경로 절).
  - 근거: 심볼릭 링크가 어긋난 링크는 «안 거둠» 쪽(침묵)으로 간다.
  - 고침(같은 날 · 조정자 보완): 대소문자만 어긋난 링크는 `검사 E3` 이 울지 않는다 — `E3` 은 `dest.exists()` 로 판정해 대소문자를 가리지 않는 파일 시스템에서 통과한다(`check_docs.py` 약 890행). 그래서 그 링크는 거두지 않고 침묵하며, 설계 `DD-RM-14` 소절에 그렇게 밝혔다 · module 판정은 `DD-RM-106` 공용 함수 꼴(대소문자 접기 포함)을 받는다.
  - 확신도: 추정이다 — `Works/` 아래 심볼릭 링크는 지금 저장소에 없다고 보았을 뿐 세지 않았다.
- 실측(2026-12-16 · 이름 대 자리로 거둔 issue 수 · 측정 스크립트는 scratchpad):

  | 저장소(루트) | 이름으로 | 자리로 | 이름으로만 걸린 것 |
  |---|---|---|---|
  | aas | 572 | 570 | 2 — 다른 저장소 링크(URL · 옛 본문 언급) |
  | `md_to_video` | 82 | 81 | 1 — aas 의 `Works/` 를 가리키는 링크 |
  | `triangle_game` top | 141 | 133 | 8 — `backend` · `hosting` · aas 쪽 링크 · 그중 `wiki_compile` 은 top 에도 같은 이름 폴더가 있다(`closed`) |
  | `energy_tower` · `cloudflare_proj` · `tg` `backend` · `hosting` | 같다 | 같다 | 0 |

  - 결과: 자리로 바꾸면 «남의 폴더 링크가 이름으로 걸리던 것» 만 빠지고 새로 거두는 것은 없다 · 지금 `W4` 지적 수는 어느 저장소에서도 바뀌지 않을 것으로 본다(이름으로만 걸린 것 가운데 같은 이름 폴더가 있는 `wiki_compile` 은 `closed`).
  - 확신도: 거둔 집합은 쟀다 · 지적 수는 고친 검사기로 작업 단계에서 다시 잰다.

### (4) 판 올림

`doc-edition` 의 첫 갈래(검사가 새로 울 수 있다) — 이행 없음 · 판 기록에 «`W4` 판정 대상 변경 알림» · 코드 표에 «그 검사가 서는 판». 판 번호는 들이기 때 다 · 나 뒤.

### (5) `D15` 함수 설명 한 줄 — 넣는다(`Q-620` 짝)

`scripts/check_docs.py` 의 `check_tags`(`D15`) 설명이 «사전이 최신인가는 10단계 몫» 만 말하고 생성기의 남은 몫(파일 닻 · 링크 열쇠)을 말하지 않는다(4749 ~ 4750행).

- 판단: 이 묶음 안에 넣는다 — 같은 파일을 이 묶음이 고치고, 묶음 나(`Q-620`)는 그 파일을 피해 넘겼다.
  - 근거: 조정자 AI 세션 전달(2026-12-16) · 묶음 나의 `Q-620` 이 `check_all.py` 단계 설명을 같은 낱말로 넓힌다.
  - 대응: 낱말은 묶음 나가 들어간 뒤 그 단계 설명과 맞춘다 — 그 전에는 쓰지 않는다(구현 층).
  - 확신도: 한 줄짜리라 계획 밖 위험은 낮다고 본다(추정).

### (6) `SDD` 보완으로 는 몫 — 품은 상위의 «진행 중» 도 뺀다 (조정자 보완 5(a))

- 판정 루트에 품은 상위가 있으면 `검사 W4` 가 그 상위의 «진행 중» 표가 가리키는 자리도 뺀다 · module 루트는 제 task 파일의 완료 구역만 거둔다(5(b)).
  - 근거: 상위에서 아직 열린 module 일이 발췌의 완료 행 링크로 «종료» 로 읽히면 `Q-566` 과 같은 꼴의 거짓 warning 이 난다 · `검사 W16` 이 두 자리를 보는 것과 같다.
- 결과: 구현 — `_open_issues` 가 품은 상위의 `Project_Task.md` «진행 중» 도 읽는다(품은 상위 찾기는 `DD-RM-106` 공용 함수를 다시 쓴다) · 시험 사례 +2 쯤(상위에서 열린 module 일은 빠짐 · 닫힌 것은 그대로 거둠).
  - 근거: 파일은 6 절 «변경 대상» 안이다(`scripts/check_docs.py` · `tests/`) — 계획 밖 파일은 없다.
  - 확신도: 사례 수는 추정이다 — 시험 계획 층에서 정한다.

## 변경이력

- **2026-12-16 (4차)** — 마감 — 1.1 · 1.2 절 제목의 대기열 닻을 완료 904차로 넘기고 `status: closed`(Claude Opus 5.5 · 작업자 AI 세션).

- **2026-12-16 (3차)** — `SDD` 보완 반영 — 4 · 6 절에 품은 상위의 «진행 중» 몫 · 10 절 (3) 의 `검사 E3` 문장을 고침 · 10 절 (6) 신설(Claude Opus 5.5 · 작업자 AI 세션).


- **2026-12-16 (2차)** — 계획 승인 뒤 보완 — 10 절 신설 · 머리글 «상위» · «사슬 항목» · «필요한 번호» · 5 ~ 8 절에서 요구 신설을 걷었다(Claude Opus 5.5 · 작업자 AI 세션).

- **2026-12-16** — 신설(착수 · 계획 · Claude Opus 5.5 · 작업자 AI 세션).

## 용어 요약표

| 용어 | 쉬운 설명 |
|---|---|
| 흡수한 module | subtree 로 들여 제 `documents/` 를 가진 하위 폴더 |
| 진입점 | 그 문서 루트의 `Project_Task.md`(또는 발췌 `module_task.md`) — 검사가 «진행 중» · 완료를 읽는 자리 |
| 자리로 맞댄다 | 링크를 실제 폴더 자리로 풀어 견준다 — 이름이 같아도 다른 폴더면 다르다 |
| 거짓 침묵 | 울어야 할 결함에 검사가 아무 말도 하지 않는 것 |
