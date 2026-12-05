---
type: work_plan
updated: 2026-12-05
status: closed
tag: t716325217147
---

# 장부의 «판 올림 예측» 행 고르기 · 내보내기 알림의 남는 값 `Q-567` · `Q-568` — 계획

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **대기열** | [Q-567](../../Project_Task/completed_841_870/entry_2026-12-05_q567_q568_ledger_edition_row_push_log.md)<!--r814115677313--> · [Q-568]<!--r307806015327--> — 착수에서 예정 행을 지우고 두 닻을 이 문서 3 절 · 4 절 제목으로 옮겼다 · 닫기에서 완료 855차로 넘겼다 |
| **이 걸음** | **닫았다**(2026-12-05) — [완료 855차](../../Project_Task/completed_841_870/entry_2026-12-05_q567_q568_ledger_edition_row_push_log.md)<!--r814115677313--> · `f5ed42ab`(착수) · `4b16bc2f`(SDD) · `8ed57e23`(`Q-567` 코드) · `abe3eafb`(`Q-568` 코드) · 닫기 커밋 · 다음은 멈춤 «묶음 닫기»(조정자 확인 뒤 들이기) |
| **차례** | `Q-567` → `Q-568` — 고치는 파일이 겹치지 않는다(아래 «변경 대상») · 사슬 층은 `Q-567` 의 SDD 하나뿐이라 그 멈춤을 먼저 지난다 |
| **변경 대상** | 계획 단계 — `documents/Works/ledger_edition_row_push_log_q567_q568/work_plan.md` · `documents/Works/ledger_edition_row_push_log_q567_q568/work_task.md` · `documents/Works/ledger_edition_row_push_log_q567_q568/walkthrough.md` · `documents/Project_Task.md`(착수 때 «진행 중» 한 줄 · 예정 `Q-567` · `Q-568` 행 지움) · 닫기에서 닻이 완료 855차로 옮기며 경로를 얻는 853차 문서 둘 `documents/Project_Task/completed_841_870/entry_2026-12-05_q565_sync_refs_scope.md` · `documents/Works/sync_refs_scope_q565/walkthrough.md`(각 한 줄 · `--sync-refs --file` 로 그 둘만 · 조정자 «Q-567 닫기 계획 밖 — (가)»)<br>`Q-567` — `scripts/number_ledger.py` · `tests/test_number_ledger.py` · `documents/SDD/020_SDD_rule_monitoring/250_number_ledger.md` · `documents/SDD/020_SDD_rule_monitoring/CHANGELOG.md` · `documents/Implementation/rule_monitoring/doc_checker/feature_plan.md` · `documents/Implementation/rule_monitoring/doc_checker/feature_task.md`(생성물 색인) · `documents/Implementation/rule_monitoring/doc_checker/feature_task/phase_324.md`(새로)<br>`Q-568` — `scripts/export_public.py` · `tests/test_message_catalog.py`(`ValuedCalls` 설명 글의 보기 하나) · `documents/Implementation/deploy/public_export/feature_plan.md` · `documents/Implementation/deploy/public_export/feature_task.md`(생성물 색인) · `documents/Implementation/deploy/public_export/feature_task/phase_19.md`(새로) |
| **판 올림 예측** | 안 올림 — 둘 다 · 장부의 `schedule` 은 조정자가 부르는 명령이고 `check_all` 이 부르지 않는다 · 내보내기 알림은 이 저장소 안의 것이다(6 절 · 확신도: 높다고 본다 — 규격 본문을 안 고친다는 전제) |
| **판 올림 때 더할 파일** | 권고대로면 없다 — 판을 올리지 않는다(6 절) · 올리게 되면 `doc-edition` §A 여덟 걸음이 정하는 파일 · 이 행은 «판 올림 예측» 행 «뒤» 에 둔다 — `Q-567` 이 고치기 전까지는 앞에 두면 장부가 이 행을 읽는다(2.1 절) |
| **들이기 단계에서 고칠 공유 파일** | `documents/Project_Task.md`(진행 행 · 닫기) · 완료 이력 새 항목과 색인(`documents/Project_Task/completed_841_870.md` · 그 폴더의 새 항목 파일) · `documents/Works/README.md`(생성물) · Tag 사전 두 벌(`documents/Tag.md` · `documents/documentation_system/Tag.md`) · 신선도 기준선(`documents/.doc_provenance.json`) |
| **손대지 않는 것** | 다른 저장소 · `scripts/struct_words.py`(`has` 의 «낱말 포함» 은 «제공 · 필요» · «사슬 항목» 이 그대로 쓴다) · `scripts/struct_vocab/*.json`(옛 꼴 «판 올림» 을 남긴다) · `scripts/messages/*.json` · `SyRS` · `OCD` · `Integration_Test` · 앞 묶음의 닫힌 문서(9 절 물음 3 이 정하기 전에는) |
| **제공 · 필요** | 제공: `number_ledger.plan_bumps` 가 «판 올림 예측» 행을 이름 그대로 고른다 · 필요: `struct_words.words` · `struct_words.strip_gloss` · `display_language.t` |
| **필요한 번호** | Phase 둘(`rule_monitoring/doc_checker` 324 · `deploy/public_export` 19 — `gen_work_task_index.py --next` 의 2026-12-05 답 · 병렬 가지가 아니라 평소대로 받는다) · 요구 0 · 시나리오 0 · 설계 항목 0([DD-RM-81]<!--r429800395921--> 의 한 구절) · 시험 항목 0 · 대기열 0 |
| **사슬 항목** | 고치는 것: 설계 [DD-RM-81]<!--r429800395921-->(`Q-567`) · 신설 없음 |
| **사슬 층 · 멈출 자리** | 멈춤 «Q-567 묶음 계획»(여기) → 착수 커밋 · 착수 들이기(조정자 «착수 들이기 시작» 뒤) → 멈춤 «SDD»(`DD-RM-81` 한 구절) → `Q-567` 코드 · 시험 · Phase → `Q-568` 코드 · 시험 · Phase → 판 판정 → 멈춤 «묶음 닫기» → 들이기 |
| **검사 무게** | `Q-567` — 가벼움(함수 하나 · 시험 · 설계 한 구절의 표면 검토) · `Q-568` — 가벼움(호출 한 줄 · 시험 설명 글) |
| **계획 점검 물음 둘** | 바꾸는 진입점 · 명령을 설명하는 안내서가 있나 — `schedule` 의 «판 올림 예측» 행을 적는 자리는 [doc-work §1.5]<!--r402430726297--> · [체계 §5.9]<!--r333758366061--> 의 «묶음을 함께 열 계획서» 문단이고, 둘 다 행 «이름» 만 적어 고친 뒤에도 맞다(착수 때 다시 grep) / 바꾸는 함수를 바꿔 끼우는(mock) 시험이 있나 — `plan_bumps` 를 바꿔 끼우는 시험은 없다 · 직접 부르는 시험은 `tests/test_number_ledger.py` 의 `test_edition_read_from_first_phrase` 와 `EnglishRowNames` · `record_push` 를 바꿔 끼우는 시험은 착수 때 grep 한다 |
| **승인** | 계획 · 사슬 층은 조정자 AI 세션이 위임 안에서 승인한다 — 사람의 원문 «위임 같음»(2026-12-05 · = 앞 묶음들의 «aas 위임 — 사슬 승인 포함 (Recommended)») · 사람이 고른 두 항목 가운데 하나를 빼야 할 판단이 나오면 정하지 않고 멈춰 보고한다 |
| **성격** | 조율형 `Works`([체계 §4.8.8]<!--r135776853986-->) — 계획 · 경위는 이 폴더 · 코드 몫은 Feature 둘의 Phase 하나씩(`rule_monitoring/doc_checker` · `deploy/public_export`) |
| **자리 판정** | 선례(`Q-566` · `Q-559` 묶음)와 같은 갈래 — 이 요청의 판정과 경위는 끝나고(`Works/<issue>/`) 장부 · 내보내기 스크립트는 계속 산다(`Implementation` Phase) · `number_ledger.py` 의 설계 [DD-RM-81]<!--r429800395921--> 은 `doc_checker` 의 `implements` 에 있다 |
| **작업 폴더** | 떼어 낸 작업 폴더 `<data>\0.spec_worktrees\aas-worker-20261205-5` · 가지 `aas-worker-20261205-5` · 바탕 `e32c089a`(원래 작업 폴더 `main` = `origin/main` 과 같은 커밋 · `v8.338`) · 병렬 가지 아님(작업자 하나) |
| **진척** | [work_task.md](work_task.md)<!--r593155296329--> · 결과는 [walkthrough](walkthrough.md)<!--r399236633967--> |
| **작성** | 2026-12-05 · Claude Opus 5.5(작업자 AI 세션 · 떼어 낸 작업 폴더) |

---

## 1. 무엇을 바라나

**사람의 원문**(2026-12-05 · 조정자 AI 세션 창 · 조정자 전달):
«Q-567 와 Q-568 를 진행하고자 함.»
조정자 풀이 — 직전 답변의 «안 1 — 두 항목을 한 묶음으로, 작업자 하나에게(병렬 아님)» 다.
위임 범위는 같은 날 뒤에 정해졌다 — 사람의 원문 «위임 같음»(앞 묶음들의 «aas 위임 — 사슬 승인 포함 (Recommended)» 를 이 묶음에도 쓴다).

두 항목은 같은 날 앞 묶음들에서 나온 대기열이다.

- `Q-567` — 완료 853차(`Q-565`) 착수에서 실측했다. 장부가 계획서의 «판 올림 때 더할 파일» 행을 «판 올림 예측» 으로 읽어 «판정 못 함» 을 냈다. 그때는 행 차례를 바꿔 피했다.
- `Q-568` — 완료 854차(`Q-566` · `Q-559`)의 시험 `ValuedCalls` 가 찾은 남는 값 하나다. 지금 깨지는 것은 없다.

## 2. 확인 — 2026-12-05 스냅샷 (읽기만 · 이후 갱신하지 않는다)

바탕 `e32c089a` 에서 읽었다.

### 2.1 `Q-567` — 행 이름을 «포함» 으로 맞댄다

- `scripts/number_ledger.py:398` — `plan_bumps` 가 `next((v for k, v in rows.items() if SW.has(k, "label.edition_forecast")), None)` 로 행을 고른다.
- `scripts/struct_words.py:246` — `has` 는 «칸의 낱말이 그 이름의 낱말을 포함하나» 다(끝 괄호 병기를 뗀 뒤 `casefold`).
- `scripts/struct_vocab/ko.json:17` — `label.edition_forecast` 의 낱말은 «판 올림 예측» · «판 올림»(뒤의 것은 받기만 하는 옛 꼴) · `en.json:17` 은 «Edition Bump Forecast».
- 그래서 옛 꼴 «판 올림» 이 든 행은 다 걸린다 — 행 차례(`plan_rows` 는 파일 차례의 `dict`)에서 첫 행이 이긴다.
- 실제 행 이름(저장소 `documents/` · `grep '^| \*\*…판 올림…\*\*'` · 2026-12-05):

  | 행 이름 | 수 | 지금 | 고친 뒤(안 가) |
  |---|---:|---|---|
  | 판 올림 예측 | 109 | 읽는다 | 읽는다 |
  | 판 올림 | 6 | 읽는다(옛 꼴) | 읽는다(옛 꼴) |
  | 판 올림 때 더할 파일 | 6 | 걸린다 — 앞에 오면 이 행을 읽는다 | 안 읽는다 |
  | 판 올림 실제 횟수 | 1 | 걸린다 | 안 읽는다 |

- 같은 파일의 «변경 대상» 행은 이미 이름 그대로 맞댄다 — `plan_targets`(484~486행)가 `SW.strip_gloss(k).strip() in SW.words("label.change_target")` 로 고른다(설계 [DD-RM-91]<!--r358318052856--> 의 낱말표).
- 설계 [DD-RM-81]<!--r429800395921-->(`SDD §25.7`) 이 지금의 «포함» 을 규범으로 적고 있다 — ««판 올림 예측» 은 «판 올림» 이 든 행이다». 그래서 이 항목은 설계 층을 연다.
- `plan_bumps` 를 부르는 곳은 `cmd_schedule` 두 자리(703 · 730행)뿐이다 — `check`(장부 대조 · `check_all` 20단계)는 부르지 않는다.
- 다른 행 고르기(«제공 · 필요» · «사슬 항목»)도 «포함» 이다. 이 묶음의 범위가 아니다 — 지금 걸리는 실측이 없다(아래 3.3 물음 2).

### 2.2 `Q-568` — 조건식 두 갈래에 같은 값을 넘긴다

- `scripts/export_public.py:1305` — `print(DL.t("export.push_logged_copied" if copied else "export.push_logged", log=PUSH_LOG, copied=copied))`.
- `scripts/messages/ko.json:1183~1184`(`en.json` 같은 줄) — `export.push_logged` 는 `{log}` 하나 · `export.push_logged_copied` 는 `{log}` · `{copied}` 둘.
- 뒤 갈래에서 `copied` 는 `None` 이다(`record_push` 가 사본을 안 남긴 때) — 그 값은 버려질 뿐 찍히지 않는다.
- `tests/test_message_catalog.py:191` — `ValuedCalls` 설명 글이 이 자리를 «남는 값은 허용한다» 의 보기로 든다. 남는 값 허용은 `Q-566` 묶음의 결정이다(조정자 «Q-566 묶음 계획 승인» — 안 (가) · 남는 값 허용).
- `SyRS`(`SR-164` · `SR-165`) · 설계에 이 알림의 인자를 적은 자리는 없다(grep `push_logged` — 코드 · 사전 · 시험 · 닫힌 작업 문서뿐).

## 3. `Q-567` — «판 올림 예측» 행을 이름 그대로 고른다

### 3.1 방안 비교

| 안 | 무엇 | 좋은 점 | 나쁜 점 |
|---|---|---|---|
| (가) 이름 그대로 | 끝 괄호 병기를 뗀 행 이름이 낱말표의 낱말과 «같은» 행만 — «변경 대상» 과 같은 규칙 | 옛 꼴 «판 올림» · 영어 · 병기를 그대로 받는다 · 다른 이름의 행은 다 빠진다 · 한 파일 안의 두 규칙이 하나로 준다 | 설계 한 구절을 고친다 |
| (나) 건너뛸 이름 | «포함» 을 남기고 «판 올림 때 더할 파일» 을 건너뛴다 | 설계 문장이 거의 그대로다 | «판 올림 실제 횟수» 가 또 걸린다 · 새 이름이 생길 때마다 목록이 는다 |
| (다) 옛 꼴 빼기 | 낱말표에서 «판 올림» 을 뺀다 · «포함» 은 그대로 | 코드를 안 고친다 | 옛 꼴 행 6개를 못 읽는다 · «판 올림 예측» 을 품은 다른 이름은 여전히 걸린다 · 공유 낱말표를 건드린다 |

### 3.2 권고 — (가)

- 무엇: `plan_bumps` 가 «변경 대상» 과 같은 규칙으로 행을 고른다.
  - 대응: 두 함수가 함께 쓰는 작은 도우미(이름이 같은 행의 칸 목록)를 두고, `plan_targets` 는 이어 붙이고 `plan_bumps` 는 첫 칸을 쓴다(작업 원칙 WP-3.7 — 같은 규칙을 두 벌 쓰지 않는다).
  - 조건: 첫 칸의 «첫 마디» 판정(첫 « — » 앞)은 그대로다.
- 근거: 이 행은 이름이 정해진 행이다 — 계획서 머리글의 행 이름은 [doc-work §1.5]<!--r402430726297--> 가 «판 올림 예측» 으로 정한다. «포함» 은 이름이 정해지지 않은 행을 위한 것이다.
- 설계: [DD-RM-81]<!--r429800395921--> 의 «행 이름» 구절을 고친다 — ««판 올림 예측» 은 이름이 낱말표의 그 낱말과 같은 행이다(끝 괄호 병기는 뗀다) — 그 낱말을 품은 다른 행(«판 올림 때 더할 파일»)은 읽지 않는다» · 왜 · 어기면(2026-12-05 실측 · `Q-567`).
- 시험(`tests/test_number_ledger.py`) — 먼저 쓴다:
  - «판 올림 때 더할 파일» 이 «판 올림 예측» 보다 앞에 와도 예측 칸을 읽는다(지금은 실패해야 한다).
  - «판 올림 실제 횟수» 하나만 있으면 «판정 못 함»(`None`).
  - 옛 꼴 «판 올림» · 병기 «판 올림 예측 (edition)» 은 읽는다.
  - 영어 묶음(`EnglishRowNames`)은 그대로 통과한다.
- 확신도: 높다고 본다 — `plan_rows` · `plan_targets` 를 읽었고, 실제 행 이름 넷을 세었다. 따르는 저장소의 행 이름은 6 절에서 따로 세었다.

### 3.3 물음

1. 안 (가)로 가나 — 도우미를 «변경 대상» 과 함께 쓰는 것까지.
2. «제공 · 필요» · «사슬 항목» 의 «포함» 은 그대로 둔다 — 지금 걸리는 실측이 없고, 그 두 행은 이름에 낱말 둘(«제공» · «필요»)이 «함께» 드는 규칙이라 (가)로 바꾸면 규범이 달라진다. 맞나.

## 4. `Q-568` — 뒤 갈래에 남는 값을 넘기지 않는다

### 4.1 방안 비교

| 안 | 무엇 | 좋은 점 | 나쁜 점 |
|---|---|---|---|
| (가) 호출을 둘로 | `if copied:` 앞 갈래만 `copied=` · 뒤 갈래는 `log=` 하나 | 갈래마다 넘기는 값이 사전 문장과 같다 · `ValuedCalls` 가 그대로 읽는다 | 한 줄이 네 줄이 된다 |
| (나) 자리표시를 더한다 | `export.push_logged` 문장에 `{copied}` 를 더한다 | 코드가 그대로다 | 뒤 갈래의 값은 `None` 이라 «None» 이 찍힌다 — 알림이 틀린다 |
| (다) 값 꾸러미 | `**({"copied": copied} if copied else {})` | 한 줄이다 | 읽기 어렵다 · `ValuedCalls` 는 `**d` 를 «못 푸는 호출» 로 세기만 한다 — 대조가 빠진다 |

### 4.2 권고 — (가)

- 무엇: `export_public.py` 의 그 호출을 두 갈래로 나눈다 · 알림 문장은 그대로다.
- 시험(`tests/test_message_catalog.py`):
  - `ValuedCalls` 가 그대로 통과한다(빠진 값 0).
  - 설명 글의 보기(`export_public.py` 의 `export.push_logged`)는 고친 뒤 거짓이 된다 — 그 보기만 걷고 «남는 값은 허용한다» 와 그 결정의 출처(`Q-566` 묶음)는 남긴다(4.3 물음 2).
- 근거: 남는 값은 찍히지 않아 지금 깨지는 것은 없다 — 고치는 까닭은 «두 갈래가 같은 값을 받는다» 고 잘못 읽히는 것이다(대기열 칸).
- 확신도: 높다고 본다 — 호출 한 줄과 사전 두 문장을 읽었다. `record_push` 를 바꿔 끼우는 시험은 착수 때 grep 한다.

### 4.3 물음

1. 안 (가)로 가나.
2. 시험의 «남는 값 허용» 은 그대로 둔다(보기만 걷는다) — 고친 뒤 남는 값이 0 이 되므로 «남는 값도 막는다» 로 조일 수 있다. 그러나 그것은 `Q-566` 묶음에서 정한 «남는 값 허용» 을 뒤집는 일이라 이 묶음에서 정하지 않는다. 조이기를 원하면 따로 대기열로 올린다. 맞나.

## 5. 사슬 층

| 층 | `Q-567` | `Q-568` |
|---|---|---|
| `OCD` | 없다 | 없다 |
| `SyRS` | 없다 — [SR-212]<!--r254033739609--> 는 «의존을 평가해 무리와 들이기 순서를 보인다» 이고 행을 고르는 법은 이루는 법이다 | 없다 — `SR-164` · `SR-165` 는 기록과 사본을 약속하고 알림 문장의 인자는 적지 않는다 |
| `SDD` | 연다 — [DD-RM-81]<!--r429800395921--> 의 «행 이름» 한 구절과 변경이력 | 없다 — 알림 문장과 넘기는 값의 짝은 설계에 적혀 있지 않다 |
| `Integration_Test` | 없다 — `schedule` 을 재는 시험 항목이 없다(grep `number_ledger` · `SR-212` · `DD-RM-81`) · 단위 시험만 | 없다 — [IT-47]<!--r731190652700--> 의 방법 · 판정 칸이 그대로 맞다 |
| `Implementation` | `doc_checker` Phase 324 | `public_export` Phase 19 |

## 6. 판 판정 예측

판정 한 줄은 «따르는 저장소에서 무엇이 달라지나» 다([판올림판정]<!--r822839541044-->).

| 갈래 | `Q-567` | `Q-568` |
|---|---|---|
| 검사가 새로 울 수 있나 | 아니다 — `plan_bumps` 는 `schedule` 만 부른다 · `check_all` 은 부르지 않는다 | 아니다 |
| 쓸 수 있는 것이 늘거나 줄었나 | 아니다 — 받던 이름(«판 올림 예측» · «판 올림» · 영어 · 병기)은 그대로 받는다 | 아니다 |
| 기존 표기가 규격 밖이 되나 | 아니다 | 아니다 |
| 읽는 자리가 옮겨지나 | 아니다 — 설계 절 번호 · 파일 이름은 그대로 | 아니다 |

- 결과: 둘 다 안 올림.
- 근거(따르는 저장소의 행 이름 · 작업공간 `0.main_workspace/*/documents` 읽기만 · 2026-12-05): «판 올림 예측» 121 · «판 올림» 8 · «판 올림 때 더할 파일» 6 · «판 올림 실제 횟수» 1 — 저장소 이 곳의 수를 포함한다. 고친 뒤 읽지 않게 되는 것은 뒤의 둘뿐이고, 둘 다 예측 칸이 아니다.
- 확신도: 높다고 본다 — 다만 행 이름을 «판 올림 예측 — …» 처럼 이름 칸에 덧말을 붙인 계획서는 고친 뒤 «판정 못 함» 이 된다. 위 grep 에서 그런 이름은 없었다.

## 7. 따르는 저장소 영향

- 고치는 저장소는 이 저장소 하나다.
- `Q-567`: 따르는 저장소에서 장부 `schedule` 을 부르는 조정자는 «판정 못 함» 을 덜 받는다 — 늘지 않는다(6 절).
- `Q-568`: 내보내기는 이 저장소의 공개본 걸음이다 — 따르는 저장소와 무관하다.

## 8. 필요한 번호

- Phase 둘 — `rule_monitoring/doc_checker` 324 · `deploy/public_export` 19(`gen_work_task_index.py --next` · 2026-12-05). 착수 때 같은 명령으로 다시 받는다.
- 요구 · 시나리오 · 설계 항목 · 시험 항목 · 대기열 — 0.

## 9. 사람만 정할 것 · 조정자에게 묻는 것

**답(2026-12-05)** — 조정자 «Q-567 묶음 계획 승인»: 넷 다 권고대로 · 물음 3 은 «착수 뒤 `gen_tags --check` 가 실제로 짚는 것만» 그 파일을 «변경 대상» 에 더하고 `--sync-refs --file` 로 맞춘다 · 짚히지 않는 파일은 손대지 않는다.
위임 원문: 사람 «Q-567 와 Q-568 를 진행하고자 함.» · «위임 같음»(= «aas 위임 — 사슬 승인 포함 (Recommended)»).

1. `Q-567` 안 (가)(3.3 물음 1) · «제공 · 필요» · «사슬 항목» 은 그대로(3.3 물음 2).
2. `Q-568` 안 (가)(4.3 물음 1) · 시험의 «남는 값 허용» 은 그대로 두고 보기만 걷는다(4.3 물음 2).
3. 닻을 옮기면 앞 묶음 문서의 참조가 바뀐다 — 착수에서 닻을 이 문서 3 절 · 4 절 제목으로 옮기면(선례), 지금 경로 없이 적힌 참조 다섯이 새 경로를 얻을 수 있다(추정 — 착수 뒤 `gen_tags --check` 가 답한다).
   - `Q-567`: `documents/Project_Task/completed_841_870/entry_2026-12-05_q565_sync_refs_scope.md`(36행) · `documents/Works/sync_refs_scope_q565/walkthrough.md`(61행)
   - `Q-568`: `documents/Project_Task/completed_841_870/entry_2026-12-05_q566_q559_w4_scope_message_args.md`(41행) · `documents/Works/w4_scope_message_args_q566_q559/walkthrough.md`(71행) · `documents/Works/w4_scope_message_args_q566_q559/work_plan.md`(199행)
   - 처리 권고: 853 · 854차 선례대로 그 다섯만 `--sync-refs --file` 로 맞추고 «변경 대상» 에 더한다 — 닫기에서 닻이 완료 항목으로 옮길 때 한 번 더 같은 다섯이 바뀐다.
   - 지시서대로 그 파일은 조정자의 결정 전에는 고치지 않는다.
4. 항목을 빼야 할 판단 — 없다. 두 항목 모두 고치는 파일이 겹치지 않고, 사슬 층은 `Q-567` 의 SDD 한 구절뿐이다.

## 결과

- `Q-567` — 안 (가) · 설계 [DD-RM-81]<!--r429800395921--> «행 이름» 구절 · `_named_cells` 를 «변경 대상» 과 함께 쓴다 · 시험 먼저 · 장부 시험 85 통과 · Phase `doc_checker` 324.
- `Q-568` — 안 (가) · 호출 둘로 · `ValuedCalls` 설명 글의 보기만 걷음 · 남는 값 0 · Phase `public_export` 19.
- 판 — 안 올림(6 절 네 갈래 그대로) · 남은 것 없음 · 경위는 [walkthrough](walkthrough.md)<!--r399236633967-->.

## 변경이력

- **2026-12-05 (3차)** — 닫기 — «이 걸음» 행 · 결과 절 · 닻을 완료 855차로(Claude Opus 5.5 · 작업자 AI 세션).

- **2026-12-05 (2차)** — 착수 — 조정자 «Q-567 묶음 계획 승인» 을 9 절에 · 위임 원문을 1 절 · «승인» 행에 · 닻을 3 · 4 절 제목으로(Claude Opus 5.5 · 작업자 AI 세션).

- **2026-12-05** — 계획 첫 판 — 스냅샷 · 두 항목의 방안 비교와 권고 · 사슬 층 · 판 예측 · 물음(Claude Opus 5.5 · 작업자 AI 세션).

## 용어 요약표

| 용어 | 쉬운 설명 |
|---|---|
| 장부(번호 장부) | 조정자 AI 세션이 사슬 안 번호를 발급하고 묶음 스케줄을 짜는 스크립트 `number_ledger.py` 와 그 기록 |
| `schedule` | 계획서 머리글 행을 읽어 묶음의 물결 · 들이기 순서를 찍는 장부 명령 |
| 판 올림 예측 | 계획서 머리글에서 이 묶음이 규격 판을 올릴지 미리 적는 행 — 첫 마디가 «올림» · «안 올림» |
| 낱말표(구조 낱말표) | 행 이름 같은 구조 낱말을 언어마다 적은 표 — `scripts/struct_vocab/*.json` |
| 옛 꼴 | 낱말표에서 받기만 하고 새로 쓰지는 않는 옛 이름 — 여기서는 «판 올림» |
| 끝 괄호 병기 | 이름 끝에 괄호로 붙인 다른 언어 낱말 — 맞댈 때 떼고 본다 |
| 남는 값 | 알림 호출이 넘겼지만 사전 문장에 자리가 없어 버려지는 값 |
| 닻 | 문서 안 숨은번호의 정의 자리(`<!--t…-->`) — 참조가 그 번호로 그 자리를 찾는다 |
| 조율형 `Works` | 작업 문서 자리가 둘 이상일 때, 계획 · 경위를 한 `Works` 폴더에 모으고 Feature Phase 와 서로 잇는 꼴 |
