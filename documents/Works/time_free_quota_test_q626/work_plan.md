---
type: work_plan
updated: 2026-12-17
status: closed
tag: t362650287451
---

# 시각에 기대는 시험 하나를 시각과 무관하게 고친다 `Q-626` — 계획

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **대기열** | `Q-626` — 착수 때 «예정» 행을 지우고 닻을 이 문서 1 절 제목으로 옮겼다가 닫을 때 완료 909차 항목으로 넘겼다 · 행 전문은 커밋 `86576e125` 의 `documents/Project_Task.md` 62행이 갖는다 |
| **이 걸음** | 닫음 — 완료 909차 · 들이기는 조정자 AI 세션의 «들이기 단계 시작» 뒤 |
| **승인** | «Q-626 계획 승인»(2026-12-17) — 물음 1 은 사람 «Q-626 물음 1 (나)» · 나머지는 조정자 AI 세션이 위임 안에서 · 결정 몫은 조정자 AI 세션(위임 · 사람의 원문 2026-12-17 «Q-624, Q-626 결정권한 위임(사슬 승인 포함)» · 조정자 전달) · 조정자의 확인과 결론 없는 확인이 어긋나면 사람에게 올라간다 |
| **변경 대상** | 계획 단계 — `documents/Works/time_free_quota_test_q626/work_plan.md` · `documents/Works/time_free_quota_test_q626/work_task.md` · `documents/Works/time_free_quota_test_q626/walkthrough.md` · `documents/Project_Task.md`(«진행 중» 한 줄 · «예정» 의 `Q-626` 행 지움) |
| **변경 대상** | 작업 단계 — `tests/test_check_surface.py`(시험 한 개의 몸통 넷째 줄까지 · 3 절) |
| **변경 대상** | 닫기 — 이 폴더의 작업 문서 셋 · `Q-626` 닻을 가리키는 곳 0건(2026-12-17 `gen_tags.py --context r357195324575` 조회) — 닫기 직전에 다시 조회한다 |
| **변경 대상** | 닫기에서 든 것 — `documents/.doc_provenance.json`(신선도 짝 둘: `Integration_Test/Integration_Test.md` · `SDD/020_SDD_rule_monitoring/090_tests.md` ← `tests/` — 본문을 읽고 고칠 것 없음으로 판정한 뒤 한 짝씩 찍었다) |
| **들이기 단계에서 고칠 공유 파일** | `documents/Project_Task.md`(«진행 중» 줄 지움) · `documents/Project_Task/completed_*`(새 완료 항목 — 차수는 들일 때 · 닻 승계) · `documents/Tag.md` · `documents/documentation_system/Tag.md` · `documents/Works/README.md` · `.doc_warnings.json`(바뀌면) |
| **고치지 않는 것** | `scripts/check_surface.py`(`classify_quota` 는 이미 `now=` 를 받는다) · 공유 본보기 `USAGE_OUT` · 같은 파일의 다른 시험 · 다른 시험 파일 · 다른 묶음 `Q-624` 의 작업 폴더 |
| **제공 · 필요** | 제공 없음 · 필요 — `S.classify_quota(..., now=)` · `S._parse_ts` (둘 다 있는 것을 쓴다) |
| **상위 링크** | 없다 — 시험이 재는 동작(설계 [DD-RM-51]<!--r518019415053--> 3 의 판별)은 바뀌지 않고, 시험이 실제 시각에 기대던 것만 걷는다(`doc-work §1.5` 셋 다 «아니다») |
| **사슬 항목** | 없음 — 4 절 |
| **판 올림 예측** | 안 올림 — 규격도 검사기도 안 고치고 시험 하나만 고친다(4 절) |
| **검사 무게** | 가볍다 — `check_all` · 회귀는 `tests/` 를 고쳐 13단계가 돈다(전체 `pytest` 는 뒤에서 돌려 파일로 받는다) · 검토자 호출 0 |
| **필요한 번호** | 0 — Phase 를 열지 않는다(4 절) · 새 대기열 · 요구 · 설계 항목 없음 |
| **작업 폴더** | 떼어 낸 작업 폴더 `<data>\0.spec_worktrees\aas-worker-20261217-6` · 가지 `aas-worker-20261217-6` · 바탕 `210f10d3a`(v8.355) · 함께 열린 묶음 `Q-624`(들이기는 이 묶음이 먼저) |
| **진척** | [work_task.md](work_task.md)<!--r608103868805--> · 결과는 [walkthrough](walkthrough.md)<!--r623313333542--> |
| **작성** | 2026-12-17 · Claude Opus 5.5(작업자 AI 세션 · 떼어 낸 작업 폴더) |

---

## 1. 대기열 `Q-626` — 무엇을 바라나

`tests/test_check_surface.py` 의 시험 `TestClassify::test_zero_left_is_exhausted_until_the_later_reset` 이 늘 실패한다.
본보기 출력 `USAGE_OUT` 의 초기화 시각 «2026-12-16T23:03:08Z» 를 기대값에도 박아 두고, 비교 기준으로는 실제 지금 시각을 쓰기 때문이다.
그 시각이 지난 뒤로는 남은 시간이 0 이하가 되어 기본 쉼(`QUOTA_DEFAULT` 900초)으로 떨어지고, 기대값은 음수가 된다(2026-12-17 실측 «900 != -15844»).

사람이 고른 방안은 (가)다(2026-12-17 «Q-626 (가) 병렬 열기»).
시험 안에서 `now` 를 박은 시각보다 앞의 고정 시각으로 넣어 준다.
코드(`classify_quota`)는 이미 `now=` 를 받으므로 고치지 않는다 — 시험만 고친다.

## 2. 지금 코드 — 무엇이 어떻게 도나(2026-12-17 · 이 가지 `c3a59adc2`)

`classify_quota` 는 `now` 를 받고, 안 주면 `time.time()` 을 쓴다(`scripts/check_surface.py` 1158행).
두 한도 줄이 다 문턱 이하면 두 초기화 시각 중 «늦은» 것까지 쉰다 — `rest = int(max(ends) - now)` 이고, 0 이하면 `hit.reset` 이나 `QUOTA_DEFAULT`(900초)로 떨어진다(같은 파일 1176~1178행).

시험(`tests/test_check_surface.py` 553~558행)은 `now = _time.time()` 를 넘긴다.
본보기 `USAGE_OUT`(490~491행)의 두 시각은 주간 «2026-12-16T23:03:08Z» · 5시간 «2026-12-12T15:52:22Z» 다.
시험이 들어온 커밋은 `3a95a9406`(2026-12-12 · `Q-604` 구현)이라, 그때는 두 시각이 다 앞에 있었고 시험은 «둘 다 앞이면 늦은 쪽» 을 쟀다.
지금은 둘 다 지나 `rest` 가 음수 → 900 으로 떨어지고, 기대값 «늦은 시각 − 지금» 은 음수다.

## 3. 방안 (가)의 세부 — 시험 몸통만 고친다

`now` 를 «늦은 초기화 시각 − 3600초» 로 고정한다 — 물음 1 의 답 (나)(사람 «Q-626 물음 1 (나)» · 2026-12-17).
이른 초기화(5시간 줄 «2026-12-12T15:52:22Z»)는 이미 지났고 늦은 초기화(주간 줄)는 한 시간 뒤다.

```python
    def test_zero_left_is_exhausted_until_the_later_reset(self):
        # 실제 지금 시각을 쓰지 않는다 — 늦은 초기화보다 한 시간 앞에 고정한다(Q-626)
        later = S._parse_ts("2026-12-16T23:03:08Z")
        now = later - 3600
        v, rest, _ = S.classify_quota(self.usage_cmd(0, 0), "Gemini Models", self.hit(), now=now)
        self.assertEqual(v, "exhausted")
        self.assertEqual(rest, 3600)
```

- **왜 (나)인가** — 코드 주석 «앞 것이 풀려도 뒤 것이 막는다» 를 그대로 재현한다.
  - 결과: 코드가 늦은 쪽 대신 이른 쪽을 쓰게 바뀌면 `rest` 가 음수가 되어 기본 쉼(900)으로 떨어지고, 이 시험이 그것을 잡는다.
  - 근거: 조정자 AI 세션의 결론 없는 확인(작업자 결론을 빼고 시험 코드 · `classify_quota` · 문제 설명만 준 확인)의 답 — 작업자 권고 (가) «이른 초기화 − 3600» 과 어긋나 사람에게 올라갔다.
- `assertAlmostEqual(..., delta=2)` 를 `assertEqual(rest, 3600)` 로 좁힌다 — 물음 2 의 답(위임 안 조정자 승인).
  - 근거: `now` 가 고정이라 값이 하나로 정해진다 — 실제 시각과 부르는 데 걸린 시간 때문에 둔 여유가 필요 없어진다.
  - 확신도: 확인했다 — `_parse_ts` 는 초 단위 값(`1797462188.0`)을 낸다(2026-12-17 `python -c` 로 읽음) · 고친 뒤 `pytest tests/test_check_surface.py` 56건 통과(2026-12-17).

## 4. 판정 — 같은 꼴 · 사슬 · 판 · Phase

| 물음 | 판정 | 근거 |
|---|---|---|
| 같은 파일에 같은 꼴(지금 시각 + 박은 시각)이 더 있나 | **없다** — 이 하나뿐 | `grep -n "_time.time()" tests/test_check_surface.py` → 554 · 607 · 633 · 645 · 651행. 607행은 «물러섬 뒤 쉼 − 지금» 을 `TRANSIENT_REST` 와 견주고, 633 · 645 · 651행은 «지금 + N초» 를 만들어 넘긴다 — 박은 시각과 섞지 않는다. 박은 시각은 490 · 491 · 557행뿐이고, 491행(이미 지난 5시간 시각)을 쓰는 `TestUsageParse` 는 시각을 읽기만 하고 지금과 견주지 않는다 |
| 이 시험을 이름으로 가리키는 시험 계획 · 사슬 문서 | **없다** | `grep -rln "test_zero_left_is_exhausted\|TestClassify" documents skills` → `Works/d23_handed_queue_q610/work_task.md`(박제 · 회귀 실패 기록) 와 이 계획서뿐 · `Integration_Test/` 에 `test_check_surface` 를 이름으로 가리키는 곳 없음 |
| 사슬 층을 여나(`doc-work §1.3`) | **안 연다** — 시스템이 하는 일도 그것을 적고 부르는 법도 안 바뀐다 | 고치는 것은 회귀 시험 한 개의 입력 시각뿐 |
| 판 올림 | **안 올림** | 규격(`documents/documentation_system/`) · 검사기(`scripts/` · `hooks/`)를 안 고친다 |
| Phase 를 여나 | **안 연다** — `Works/` 로 닫는다 | 이 시험을 낳은 `Q-604` 도 `Works/surface_quota_429_q604/` 로 닫았다 · 고친 뒤 `surface_checker` Feature 의 동작이 바뀌지 않는다(`doc-place §1` 1-b «종료된다») |

다른 시험 파일에도 «지금 시각» 과 날짜 글이 함께 나오는 곳이 일곱 파일 있다(`grep -rln "time\.time()\|datetime\.now\|date\.today" tests/*.py | xargs grep -ln "202[6-9]-..."`).
이 묶음의 범위가 아니다 — 2026-12-17 회귀에서 시각 때문에 실패한 것은 이 하나뿐이었다(`Works/d23_handed_queue_q610/work_task.md` 36행).

## 5. 차례와 멈춤

| 차례 | 무엇 | 멈춤 |
|---|---|---|
| 1 | 이 계획서 | «Q-626 계획 승인» — 사람(위임 뒤에는 조정자 AI 세션) |
| 2 | 시험 몸통 고침 → 그 시험 하나 · 그 파일 · 전체 회귀(뒤에서) | 없음 — 사슬 층이 없다 |
| 3 | 들이기 — 조정자 AI 세션의 차례를 받아 기준 가지 합치기 · 완료 등재 · 생성기 · `check_all` · fast-forward · `sync_all` · push | 들이기 차례(조정자 AI 세션) |

표면 검토는 멈춤 중이다(`.doccheck.json` `surface_review_pause` · until 2027-01-10) — 직접 회차를 돌리지 않는다.

## 6. 물음 — 조정자 AI 세션에게

1. 고정할 `now` 를 «이른 초기화 − 3600»(권고 · 처음 잰 것 그대로)로 둘까, «늦은 초기화 − 3600»(지난 초기화도 함께 잼)으로 둘까.
   - 답: **(나) «늦은 초기화 − 3600»** — 사람의 원문 «Q-626 물음 1 (나)»(2026-12-17 · 조정자 전달). 결론 없는 확인이 작업자 권고와 어긋나 사람에게 올라갔다.
2. 기대값 비교를 `assertEqual` 로 좁히는 것(권고)을 함께 넣을까.
   - 답: **넣는다** — 조정자 AI 세션 승인(위임 «Q-624, Q-626 결정권한 위임(사슬 승인 포함)» 안).

## 7. 결과

- 시험 한 개만 고쳤다 — `now = later - 3600` · `assertEqual(rest, 3600)`(작업 커밋 `fee57abde`) · 계획 밖 파일 없음.
- 그 파일 56건 · 전체 회귀 통과 3679 · 건너뜀 3 · 예상 실패 1 · 종료 코드 0(2026-12-17).
- 판 그대로 · 사슬 층 없음 · Phase 없음 · 완료 909차.
- 계획대로 되지 않은 것은 [결과 보고](walkthrough.md)<!--r623313333542--> 가 갖는다.

## 변경이력

- **2026-12-17 (4차)** — 닫기 — 7 절 «결과» · 1 절 닻을 완료 909차로 넘김 · `status: closed`(Claude Opus 5.5 · 작업자 AI 세션).

- **2026-12-17 (3차)** — 계획 승인을 반영했다 — 머리글 «이 걸음» · «승인» · 3 절을 물음 1 의 답 (나)로 고쳐 씀 · 6 절에 답(Claude Opus 5.5 · 작업자 AI 세션).

- **2026-12-17 (2차)** — 계획을 채웠다 — 2 ~ 6 절 · 머리글의 작업 단계 · 닫기 행(Claude Opus 5.5 · 작업자 AI 세션).

- **2026-12-17** — 신설(착수 · Claude Opus 5.5 · 작업자 AI 세션).

## 용어 요약표

| 용어 | 쉬운 설명 |
|---|---|
| 본보기 출력(`USAGE_OUT`) | 실제 사용량 명령 대신 시험이 쓰는 가짜 출력 글 |
| 초기화 시각 | 검토자 몫이 다시 차는 시각 |
| 착수 들이기 | 함께 연 묶음이 «진행 중» 한 줄과 작업 문서 첫 꼴만 먼저 원래 작업 폴더에 넣는 걸음 |
