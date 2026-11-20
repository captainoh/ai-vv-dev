---
type: work_plan
updated: 2026-11-20
status: closed
tag: t575827054976
---

# 번호 장부가 새 Feature 의 첫 Phase 를 발급한다 — 계획

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **대기열** | [Q-518](../../Project_Task/completed_781_810/entry_2026-11-20_q518_ledger_new_feature.md)<!--r981854147632--> |
| **이 가지** | `aas-worker-20261120-j` · 바탕 `main` `b70ff907` · 판 `v8.317` · Q-509 구현 묶음 2-2 와 병렬(조정자 AI 세션 조정자_2026-11-20) |
| **변경 대상** | `documents/SDD/020_SDD_rule_monitoring/250_number_ledger.md`(감시 설계 25.4 절 [DD-RM-79]<!--r220421373998--> 의 `reserve Phase` 불릿 하나 — 아래 4 절) |
| **변경 대상** | `documents/SDD/020_SDD_rule_monitoring/CHANGELOG.md`(새 항목 하나) |
| **변경 대상** | `scripts/number_ledger.py`(`cmd_reserve` 의 Feature 갈래 · 새 도우미 하나 — 아래 4 절) |
| **변경 대상** | `tests/test_number_ledger.py`(`FeatureAndClose` 곁에 새 시험 묶음 — 아래 6 절) |
| **변경 대상** | `documents/Implementation/rule_monitoring/doc_checker/feature_task/`(새 Phase 한 편 — 번호는 장부) |
| **변경 대상** | `documents/Works/ledger_new_feature_q518/work_plan.md` · `documents/Works/ledger_new_feature_q518/work_task.md` · `documents/Works/ledger_new_feature_q518/walkthrough.md` |
| **들이기 단계에서 고칠 공유 파일** | `documents/Project_Task.md`(«진행 중» 한 줄 · 닫을 때 «완료» 로) · `documents/Project_Task/`(완료 항목 · 구간 색인) · `documents/Works/README.md`(생성물) · `documents/Implementation/rule_monitoring/doc_checker/feature_task.md`(Phase 색인 — 생성물) · `documents/Tag.md` · `documents/documentation_system/Tag.md` · `documents/metrics.md` · `documents/Traceability.md` · `documents/.doc_provenance.json`(신선도 기준선) · `documents/.doc_warnings.json`(경고 기준선) · `.ledger/`(장부 커밋본) · 판을 올리면 `.doccheck.json`(판 열쇠) · `documents/documentation_system/Changelog/`(새 판 파일) · `documents/documentation_system/migration_table.md` · `documents/documentation_system/CHANGELOG.md` |
| **제공 · 필요** | 제공 — `reserve Phase` 가 계획서 «변경 대상» 에 적힌 새 Feature 를 받는 동작(명령 이름 · 인자는 늘지 않는다) · 필요 — `number_ledger.plan_targets` · `number_ledger.plan_at`(있는 것 · 그대로 쓴다) |
| **사슬 항목** | 고침 — DD-RM-79 의 불릿 하나(규범을 바꾼다) · 요구 · 시나리오 · 시험 항목은 고치지 않는다(아래 3 절) |
| **사슬 층 · 멈출 자리** | 걸음 1 `SDD` 한 층(파일 `250` + 변경이력) → 멈춤 `Q-518 SDD 층` → 걸음 2 시험(실패 확인) → 코드 → Phase → 들이기 준비 보고 — 7 절 |
| **판 올림 예측** | 올림 — 장부가 받는 것이 늘었다(«쓸 수 있는 것이 늘었다» · 앞선 예 `v8.311`) · 따르는 쪽 이행은 «없음» · 검사가 새로 울 자리는 없다 — 8 절 |
| **검사 무게** | 보통 — `scripts/` · `tests/` 를 고쳐 `check_all` 13단계(회귀 시험)가 돈다 · 사슬 문서 한 파일(`250`)이라 표면 검토 한 회차 · 장부 대조(20단계) |
| **필요한 번호** | Phase 1(Feature `rule_monitoring/doc_checker`) · 대기열 0 · 요구 0 · 시나리오 0 · 설계 항목 0 · 시험 항목 0 · 완료 차수 1 은 들이기 단계 — 받지 않았다(조정자 AI 세션이 장부로 준다) |
| **결정** | 위임 — 사람 «Q-518를 병렬로 진행가능한가?» · 고른 답 «지금 병렬로 (권장)» · «위임 — 사슬 승인 포함 (권장)»(2026-11-20 · 조정자 AI 세션이 전함) — 계획 승인 · `SDD` 층 승인 · 판 올림 판정 · 커밋 · push 는 조정자 AI 세션이 한다 · 끝에 사람의 최종 평가 |
| **성격** | 조율형 `Works` — 계획 단계는 이 폴더 · 작업 단계에서 Feature `rule_monitoring/doc_checker` 에 Phase 하나(장부를 고친 앞 Phase 들과 같은 자리) |
| **진척** | [work_task.md](work_task.md)<!--r153986796935--> · 결과는 [walkthrough](walkthrough.md)<!--r120211597685--> |
| **작성** | 2026-11-20 · Claude Opus 5.5(작업자 AI 세션 `aas-worker-20261120-j` · 떼어 낸 작업 폴더 · 바탕 `b70ff907`) |

**최종 업데이트:** 2026-11-20 · **작성자:** Claude (Opus 5.5)

---

## 1. 배경 · 목적

**문제** — 번호 장부의 `reserve Phase --feature <Unit>/<Feature>` 는 원래 작업 폴더에 그 Feature 의 `feature_task/` 폴더가 없으면 거부한다.
새 Feature 는 병렬 가지에서 «만들어지는» 것이라, 그 가지가 들이기 단계를 밟기 전에는 원래 작업 폴더에 폴더가 있을 수 없다.
- 근거: 2026-11-20 Q-509 묶음 2-1 이 새 Feature `rule_monitoring/display_language` 를 만들었고, `reserve` 가 «Feature 가 없다» 로 거부했다([묶음 2-1 결과 보고](../multilingual_catalog_base/walkthrough.md)<!--r690325845710--> «계획대로 되지 않은 것»).
- 결과: 조정자 AI 세션이 원래 작업 폴더에 빈 Feature 폴더를 잠깐 만들어 발급하고 지웠다(사람 «빈 폴더로 발급 (권장)»).
  그 사이 작업 단계의 `check_all` 20단계(장부 대조)가 그 Phase 를 «장부 밖» 으로 짚은 채 남았다.
- 결과: 새 Feature 를 만드는 병렬 묶음마다 같은 우회가 되풀이된다 — 원래 작업 폴더에 손으로 쓰는 일이라 금지선과도 부딪힌다.

**목적** — `reserve Phase` 가 «원래 작업 폴더에 있는 Feature» 외에 «그 가지의 계획서 «변경 대상» 에 적힌 새 Feature» 도 받게 한다.
거부의 본래 뜻(꼴을 틀린 인자를 막는다)은 그대로 둔다.

**왜 지금** — 대기열 트리거(«다음에 새 Feature 를 만드는 묶음을 열 때»)는 아직 오지 않았다.
사람이 그것을 알고 열었다(«Q-518를 병렬로 진행가능한가?» · «지금 병렬로 (권장)»).
- 근거: Q-509 구현 묶음 2-3 이 `number_ledger.py` 의 출력 문장을 고칠 예정이라, 이 묶음이 그 전에 들어가면 같은 파일을 두 묶음이 함께 고치지 않는다(조정자 지시).

## 2. 지금 동작(2026-11-20 · `b70ff907` · 실측)

| 자리 | 지금 하는 일 |
|---|---|
| `cmd_reserve` 의 Phase 갈래 | 원래 작업 폴더 `documents/Implementation/<feature>/feature_task/` 가 폴더인지 본다 · 아니면 «거부 — Feature 가 없다» 와 있는 Feature 목록(앞 20개)을 찍고 `EXIT_REFUSE` |
| `issued_max`(Phase) | `gen_work_task_index.next_phase` 로 그 Feature 폴더의 «최대 + 1» 을 센다 — 폴더가 없으면 빈 목록이라 `1` 이다(코드 읽기 · `glob` 이 없는 폴더에서 빈 값을 낸다) |
| `ledger_max` | 커밋 전 · 커밋본 장부에서 같은 Feature 의 발급 최대를 센다 — 가지가 둘이 같은 새 Feature 에 받아도 겹치지 않는다 |
| 가지 등록(`open-branch --plan`) | 계획서 경로를 `.ledger/pending/branches/<가지>.json` 의 `plan` 에 적는다 — 계획 단계의 계획서는 작업자 가지에 있으므로 조정자가 그 작업 폴더의 절대경로를 넘긴다(`plan_at` 이 그 경로를 푼다) |
| 계획서 «변경 대상» 읽기(`plan_targets`) | 백틱 경로를 저장소 루트 기준으로 받는다 · «/» 로 끝나면 폴더 대상 · 아직 없는 경로도 «새로 만듦» 으로 받는다 |

- 확신도: 위 표는 `scripts/number_ledger.py` 와 `scripts/gen_work_task_index.py` 를 읽은 것이다 — 폴더가 없을 때 `next_phase` 가 `1` 을 내는 것은 시험으로 아직 확인하지 않았다(6 절 시험이 확인한다).
- 결과: 거부만 걷으면 번호 세기는 이미 맞다 — 고칠 곳은 «받을지» 판정 한 군데다.

**묶음 2-1 의 계획서는 새 Feature 를 이렇게 적었다**(그대로 옮김):
`documents/Implementation/rule_monitoring/display_language/feature_plan.md`(새 Feature) · `documents/Implementation/rule_monitoring/display_language/feature_task/`(새 Phase 한 편 — 번호는 장부).
- 결과: 지금 규칙(체계 «묶음을 함께 열 계획서» · Q-491 의 폴더 대상)대로 쓰면 새 Feature 는 이미 «변경 대상» 에 경로로 남는다 — 새 표기를 만들 필요가 없다.

## 3. 사슬 층 판정([doc-work §1.3]<!--r194771593753--> · [doc-work §1.5]<!--r402430726297-->)

| 층 | 고치나 | 왜 |
|---|---|---|
| `OCD` | 아니다 | 누가 어떤 흐름으로 쓰나는 그대로다 — 조정자 AI 세션이 발급하고 작업자가 쓴다 |
| `SyRS` | 아니다 | [SR-209]<!--r810789761507--> «사슬 안 번호는 장부로 발급» 의 약속은 그대로다 — 오히려 지금이 그 약속을 못 지키는 자리다(우회로 장부 밖 번호가 났다) |
| `SDD` | **고친다** | 감시 설계 25.4 절 [DD-RM-79]<!--r220421373998--> 가 «그 Feature 폴더가 없으면 거부» 를 규범으로 적었다 — 그 문장이 이 동작을 정한다 |
| 시험 계획 | 아니다 | 되풀이 접점 시험이 새로 생기지 않는다 · 단위 시험(`tests/test_number_ledger.py`)이 받는다 |
| 규격(`documentation_system`) | 아니다 | 계획서 «변경 대상» 의 꼴은 바뀌지 않는다 — 이미 쓰는 꼴을 장부가 한 군데 더 읽을 뿐이다 |

- 상위 링크: **설계 변경**이다([doc-work §1.5]<!--r402430726297--> 차례 1) — 머리글 «변경 대상» 에 `250` 을 적었다.

## 4. 고칠 꼴 — 안 셋과 권고

**받는 조건을 어디서 얻나** 가 갈림이다.

| 안 | 무엇 | 좋은 점 | 나쁜 점 |
|---|---|---|---|
| **(가) 계획서 «변경 대상»**(권고) | Feature 폴더가 없으면 그 가지의 등록 계획서 «변경 대상» 을 읽어, `documents/Implementation/<Unit>/<Feature>/` 아래 경로(파일이든 폴더 대상이든)가 있으면 받는다 | 인자가 늘지 않는다 · 근거가 이미 사람이 승인한 계획서다 · 꼴을 틀린 인자(2026-11-14 사고)는 계획서에도 없으니 여전히 거부된다 | 계획서 없이 연 가지(`--plan` 없음)는 새 Feature 를 못 받는다 — 거부 문구가 길을 찍는다 |
| (나) 명시 인자 `--new-feature` | 인자를 주면 폴더를 안 본다 | 단순하다 | 2026-11-14 사고(조정자의 꼴 실수)를 다시 연다 — 인자 하나를 더 붙이는 실수로 같은 일이 난다 · 근거가 장부 밖에 안 남는다 |
| (다) 둘 다 | (가) 를 먼저, 안 되면 (나) 를 사유와 함께 | 계획서 없는 가지도 받는다 | 길이 둘이 되어 (나) 의 약점이 그대로 남는다 · 지금 그런 가지의 실례가 없다 |

**권고: (가).**
- 근거: 병렬 가지는 계획서로 연다는 것이 이미 규칙이다(`open-branch --plan` · 스케줄이 계획서를 읽는다) — 계획서 없이 연 가지는 `--allow-unscheduled` 사유를 단 예외다.
- 근거: «변경 대상» 은 계획 밖 감시(`outside_plan`)와 겹침 판정이 이미 읽는 칸이라, 같은 칸을 근거로 삼으면 세 판정이 한 원천을 본다.
- 확신도: 계획서 없이 연 가지가 새 Feature 를 만든 실례는 장부 기록에서 찾지 않았다 — 찾으면 (다) 를 다시 볼 일이다.

**고칠 꼴(가)** — `cmd_reserve` 의 Phase 갈래만 바뀐다.

1. 꼴 검사를 먼저 한다 — `--feature` 는 `<Unit>/<Feature>` 두 마디여야 한다(앞 `documents/` · `Implementation/` 이 붙거나 마디 수가 다르면 지금과 같이 거부).
   - 왜: 폴더가 없어도 받게 되면, 지금은 폴더 검사가 겸하던 꼴 검사가 따로 서야 한다.
2. 원래 작업 폴더에 `feature_task/` 가 있으면 지금처럼 받는다.
3. 없으면 그 가지의 등록 JSON 의 `plan` 을 `plan_at` 으로 풀어 `plan_targets` 로 «변경 대상» 을 읽는다.
   `documents/Implementation/<Unit>/<Feature>/` 아래 대상이 하나라도 있으면 받는다 — 발급 출력에 «새 Feature — 계획서 «변경 대상» 에서 받음» 한 줄을 덧붙인다.
4. 그것도 없으면 거부한다 — 문구는 다음 걸음을 찍는다([DD-RM-79]<!--r220421373998--> 25.5 «거부 · 오류 문구는 다음에 칠 명령을 찍어야 한다»): 있는 Feature 목록(지금처럼) · «새 Feature 면 계획서 «변경 대상» 에 `documents/Implementation/<Unit>/<Feature>/feature_task/` 를 적고 `open-branch <가지> --plan <계획서>` 로 등록한다».

**`SDD` 불릿 새 꼴(안)** — 25.4 절의 그 불릿을 이렇게 바꾼다.
- **`reserve Phase --feature <Unit>/<Feature>` 는 두 마디 꼴만 받고, 그 Feature 가 원래 작업 폴더에 있거나 그 가지의 계획서 «변경 대상» 에 그 Feature 아래 경로가 있어야 한다 — 둘 다 아니면 거부하고 있는 Feature 와 계획서에 적는 길을 찍어야 한다**
  - 왜: 꼴을 틀린 인자(예, 경로 전체)를 받아 «1» 을 발급했다(2026-11-14 · 조정자 실수 · `release` 로 지움). 그런데 폴더만 보면 병렬 가지가 만드는 새 Feature 를 못 받아, 조정자가 원래 작업 폴더에 빈 폴더를 만들어 우회했다(2026-11-20 · Q-518).
  - 어기면: 없는 Feature 의 번호가 장부에 남거나, 새 Feature 마다 원래 작업 폴더에 손을 댄다.

## 5. 검사 20(장부 대조) · `land` 와 맞물리나

| 자리 | 이 고침 뒤 | 판정 |
|---|---|---|
| `check` — 새 Phase 파일 | `new_aliases` 가 분기점 뒤 새 파일 `…/<Feature>/feature_task/phase_01.md` 를 `Phase-<Unit>.<Feature>-1` 로 읽는다 · 장부에 이 가지 몫으로 있으므로 통과 | 맞물린다 — 2-1 에서 «장부 밖» 으로 남던 자리가 사라진다 |
| `check` — 계획 밖 | 계획서에 그 Feature 를 적었으니 계획 안이다 | 바뀌지 않는다 |
| `land` | 커밋 전 장부 파일을 이 가지의 작업 폴더 `.ledger/<공간>/` 로 옮겨 적을 뿐 — Feature 폴더를 보지 않는다 | 바뀌지 않는다 |
| 같은 새 Feature 를 두 가지가 만든다 | `ledger_max` 가 커밋 전 장부를 세어 `1` · `2` 로 갈린다 · 그런 두 묶음은 이미 스케줄이 «같은 Feature» 겹침으로 다른 물결에 둔다(25.7 절) | 바뀌지 않는다 |
| 들이기 뒤 | 그 Feature 폴더가 원래 작업 폴더에 생기므로 다음 발급은 2 절 첫 행 그대로다 | 바뀌지 않는다 |

- 확신도: `check` · `land` 는 Feature 폴더를 읽지 않는다는 것은 코드 읽기다(`new_aliases` · `cmd_land`) — 6 절 시험 하나가 «발급 → 새 Phase 파일 → `check` 통과» 를 끝까지 잇는다.

## 6. 시험 — 고치기 전에 깨지는 것부터

`tests/test_number_ledger.py` 의 `W21Base` 위에 새 묶음 `NewFeature`(이름은 작업 때 정한다).

| 시험 | 고치기 전 | 무엇을 지키나 |
|---|---|---|
| 계획서 «변경 대상» 에 새 Feature 의 `feature_task/` 폴더를 적고 연 가지 → `reserve Phase` 가 `Phase-U.New-1` 을 낸다 | 깨진다 | 4 절 3 |
| 같은 것을 `feature_plan.md` 파일 경로로만 적었다 → 받는다 | 깨진다 | «그 Feature 아래 경로» 의 뜻 |
| 계획서에 없는 새 Feature → 거부 · 문구에 «계획서» 와 `open-branch` 가 든다 | 깨진다(문구) | 4 절 4 |
| `--feature documents/Implementation/U/F` 꼴(계획서에 그 Feature 가 있어도) → 거부 | 지킨다 | 4 절 1 · 2026-11-14 사고 |
| 같은 새 Feature 를 두 가지가 계획서에 적었다 → 두 번째는 `2` | 깨진다 | 5 절 넷째 행 |
| 발급 → 작업 폴더에 새 Phase 파일 → `check` 통과 | 깨진다 | 5 절 첫 행 |
| 기존 `test_missing_feature_refused` | 지킨다 | 그대로 둔다 |

**계획 점검 물음 둘**([doc-work §1.5]<!--r402430726297--> 의 묶음 계획서 문단)
- 바꾸는 진입점 · 명령을 설명하는 안내서가 있나 — `reserve` 의 인자는 바뀌지 않는다 · `doc-coordinate` 에 «빈 폴더» 우회를 적은 자리가 없다(`skills/` · `documents/Guide` · 규격 검색 · 2026-11-20).
- 바꾸는 함수를 바꿔 끼우는(mock) 시험이 있나 — `cmd_reserve` · `plan_targets` 를 바꿔 끼우는 시험은 없다(`tests/` 검색 · 2026-11-20). 확신도: 검색어는 함수 이름 둘이다.

## 7. 차례 · 커밋 단위 · 멈춤

| 걸음 | 무엇 | 멈춤 · 커밋 |
|:-:|---|---|
| 1 | 감시 설계 `250` 25.4 절 불릿 · 감시 설계 변경이력 한 항목 | 멈춤 `Q-518 SDD 층` — 표면 검토 직접 회차 뒤 보고 · 승인 뒤 그 층 커밋 |
| 2 | 시험(6 절) — 고치기 전 실패 확인 | — |
| 3 | `number_ledger.py` → 시험 통과 · 장부 시험 묶음 전체 | — |
| 4 | Phase(번호는 장부) · 진척 | 커밋 하나(코드 · 시험 · Phase) · 들이기 준비 보고 |
| 5 | 들이기 단계(조정자 «들이기 단계 시작» 뒤) — `main` 합치기 · 판 올림 걸음 · 마감 · `check_all` · 앞으로 감기 · push | 조정자 지시대로 |

## 8. 판 올림 예측 — 올림

[판올림판정]<!--r822839541044--> 네 갈래로 본다.

| 갈래 | 예/아니오 | 왜 |
|---|---|---|
| 검사가 새로 울 수 있다 | 아니오 | 20단계는 오히려 덜 운다 — 거부가 줄 뿐 새 경고가 없다 · 그래서 `STEP_SINCE` · `CODE_SINCE` 에 적을 것이 없다 |
| 쓸 수 있는 것이 늘었다 | **예** | 따르는 저장소에서도 조정자 AI 세션이 새 Feature 의 첫 Phase 를 장부로 받을 수 있게 된다 |
| 기존 표기가 규격 밖이 되었다 | 아니오 | — |
| 읽는 자리가 옮겨졌다 | 아니오 | — |

- 결과: 올린다 · 이행표 칸은 «이행 없음» — 알아야 할 것은 «새 Feature 는 계획서 «변경 대상» 에 적으면 장부가 받는다 · 빈 폴더 우회를 하지 않는다».
- 근거: 앞선 예 `v8.311`(장부가 시험 항목 번호를 받는다)이 같은 갈래로 올렸고 «이행 없음» 이었다.
- 번호: `v8.318` 이 후보다 — 다만 Q-509 묶음 2-2 가 먼저 들어가 판을 올리면 그 다음 번호다. 들이기 때 `main` 의 다음 번호로 정한다.
- 본문 판 표기: 규격 조각을 고치지 않으므로 적을 자리가 없다(doc-edition 함정 4).

## 9. 물음 — 조정자 AI 세션이 정할 것(권고와 함께)

1. **받는 조건** — (가) 계획서 «변경 대상» (권고) · (나) `--new-feature` 인자 · (다) 둘 다.
2. **Phase 자리** — Feature `rule_monitoring/doc_checker`(권고 — 장부를 고친 앞 Phase 들이 거기 있다) · 다른 자리.
3. **판 올림** — 올림 · «이행 없음»(권고) · 안 올림(그 판단을 walkthrough 에 한 줄).
4. **2-2 와의 겹침** — 이 묶음의 «변경 대상» 은 `number_ledger.py` · `tests/test_number_ledger.py` · `250` · 감시 설계 변경이력이다 — 2-2(설치 · 어댑터)가 감시 설계 변경이력을 함께 고치면 장부로 갈라 주기 바란다.

답 예시: «Q-518 계획 — 권고대로» · «Q-518 계획 — 1 은 (다)».

### 9.1 조정자 AI 세션의 답 (2026-11-20)

«Q-518 계획 — 권고대로»(물음 1 가 · 2 doc_checker · 3 올림 · 이행 없음) — 위임 «위임 — 사슬 승인 포함 (권장)» 범위.
- 물음 4: 장부가 2-2(작업 폴더 e)와 같은 물결로 판정했고 겹침이 없다 · 2-2 가 감시 설계 변경이력을 고치게 되면 들이기 때 둘 다 남긴다.
- 번호: Phase `rule_monitoring/doc_checker` 304(장부 발급).

## 10. 되돌리기

- 코드: 이 묶음의 작업 커밋 하나를 되돌리면 지금 동작(폴더 없으면 거부)으로 돌아간다 — 장부 파일의 꼴은 바뀌지 않는다.
- `SDD`: 층 커밋 하나를 되돌린다.
- 판: 판 올림 커밋을 되돌리면 이행표 줄이 함께 빠진다 — 따르는 쪽이 이미 밟았으면 «이행 없음» 이라 밟은 것이 없다.

## 11. 결과

| 걸음 | 결과 |
|---|---|
| 계획 | 조정자 «Q-518 계획 — 권고대로»(안 (가) · Phase 자리 doc_checker · 판 올림 · 이행 없음) |
| `SDD` 층 | 감시 설계 `250` 25.4 절 [DD-RM-79]<!--r220421373998--> 불릿 · 변경이력 — 표면 물음 2 · 지적 0 · 조정자 승인 · 커밋 `f6c3d3e0` |
| 코드 · 시험 | `cmd_reserve` · 새 `planned_feature` · 시험 `NewFeature` 여섯(고치기 전 5 실패 · 1 지킴) · [Phase 304](../../Implementation/rule_monitoring/doc_checker/feature_task/phase_304.md)<!--r984219036664--> · 커밋 `6361cd30` |
| 들이기 | 판 `v8.318`(이행 없음) · 완료 794차 · `Q-518` 칸 지움 |

계획대로 되지 않은 것은 [결과 보고](walkthrough.md)<!--r120211597685--> 가 갖는다.

## 변경이력

- **2026-11-20 (들이기)** — 결과 절 · `status: closed`(작업자 AI 세션 `aas-worker-20261120-j`).

- **2026-11-20** — 계획 단계 첫 판(작업자 AI 세션 `aas-worker-20261120-j`).

## 용어 요약표

| 용어 | 쉬운 설명 |
|------|-----------|
| 번호 장부 | 병렬로 일하는 가지들이 같은 번호를 쓰지 않게, 조정자 AI 세션이 번호를 발급해 적어 두는 자리(`.ledger/`) |
| 원래 작업 폴더 | 저장소의 본 checkout — 병렬 가지는 따로 떼어 낸 작업 폴더에서 일한다 |
| 새 Feature | 이번 가지에서 처음 만드는 `Implementation/<Unit>/<Feature>/` — 들이기 전에는 원래 작업 폴더에 없다 |
| 변경 대상 | 계획서 머리글에서 이 묶음이 고칠 파일을 경로로 적는 칸 — 장부의 겹침 · 계획 밖 판정이 읽는다 |
| 폴더 대상 | «변경 대상» 의 «/» 로 끝나는 경로 — 그 아래 파일 전부를 뜻한다 |
| 들이기 단계(landing) | 병렬 가지를 원래 작업 폴더의 `main` 에 합쳐 넣는 단계 |
| 장부 대조 | `check_all` 20단계 — 새 번호가 장부에 그 가지 몫으로 있는지 본다 |
| 판 올림 | 규격 저장소의 버전을 하나 올리는 일 — 따르는 저장소가 알아야 할 변화가 있을 때 |
