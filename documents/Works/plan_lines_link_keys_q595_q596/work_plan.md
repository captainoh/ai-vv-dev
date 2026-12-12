---
type: work_plan
updated: 2026-12-12
status: closed
tag: t193487894845
---

# Feature 계획서의 빠진 Phase 줄과 문서 여섯의 열쇠 없는 링크 `Q-595` · `Q-596` — 계획

> **한 줄 요약** — `Q-595` 는 규격 `v8.316` 이 «Phase 줄을 쓰지 않는다» 로 정한 뒤라 **목적이 사라졌다** — 고치지 않고 닫기를 권한다(2 절).
> `Q-596` 은 여섯 문서에 링크 열쇠 7곳을 붙인다 — 열쇠는 보이는 글을 안 바꾸는 표기라 박제를 깨지 않는다고 판정한다(3 절).
> 사슬 문서 · 코드 · 규격은 고치지 않고 판도 올리지 않는다. 물음은 9 절.

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **대기열** | `Q-595` · `Q-596` — 착수 때(2026-12-12) 예정 행 둘을 지우고 닻을 이 문서 1 절의 두 소제목으로 옮겼다 · 등록 때의 행 전문은 커밋 `891f74bbd` 의 `documents/Project_Task.md` 가 갖는다 |
| **이 걸음** | 닫음(2026-12-12) — 결과는 [walkthrough](walkthrough.md)<!--r188312992092--> · 들이기는 멈춤 «가 들이기 승인» 뒤 |
| **승인** | 2026-12-12 · 사람의 원문 «모두 권고대로»(조정자 전달 — 조정자가 «가 · 나 · 다 계획과 cf v8.340 을 모두 권고대로 할까요?» 로 묻고 «가 계획 승인 — 물음 1~3 권고대로» 로 읽었다고 사람에게 밝힘) — 물음 1 (가) · 2 (가) · 3 (가) |
| **변경 대상** | 계획 단계 — `documents/Works/plan_lines_link_keys_q595_q596/work_plan.md` · `documents/Works/plan_lines_link_keys_q595_q596/work_task.md` · `documents/Works/plan_lines_link_keys_q595_q596/walkthrough.md` · `documents/Project_Task.md`(«진행 중» 한 줄 · 착수 때 예정 행 둘 지움).<br>작업 단계(`Q-596`) — `documents/Analysis/aas_series/04_usage_workflow.md` · `documents/Analysis/aas_series/04a_obsidian_plugins.md` · `documents/Works/aas_parallel_token_usage/walkthrough.md` · `documents/Works/aas_parallel_token_usage/work_plan.md` · `documents/Works/aas_series_guide_03_tag_changing_docs/work_plan.md` · `documents/Works/short_form_trace_id_q563/work_task.md`.<br>작업 단계(`Q-595`) — 없다(물음 1 (가) — 두 Feature 계획서는 손대지 않는다).<br>닫기 · 들이기 — 이 폴더 셋 · `documents/Project_Task.md`(«진행 중» 줄 지움 · «예정» 에 `Q-597` 한 행 더함(물음 2 (가)) · «완료» 절은 생성물) · 새 완료 항목 파일 `documents/Project_Task/completed_871_900/entry_<날짜>_q595_q596_<이름>.md` · `documents/Project_Task/completed_871_900.md`(색인) · 생성물 `documents/Tag.md` · `documents/documentation_system/Tag.md` · `documents/Works/README.md` · `documents/metrics.md`(완료 생성기가 다시 쓰면).<br>두 닻을 가리키는 곳은 0건(2026-12-12 `gen_tags --context`) — 닫기의 `--sync-refs` 가 남의 파일에 경로를 붙일 자리가 없다 |
| **제공 · 필요** | 제공 없음 · 필요 — `gen_tags.py --convert-links --file`(있는 도구 그대로) |
| **사슬 항목** | 없다 — 고치는 `SR` · `OC` · `DD` · `IT` 없음(4 절) |
| **판 올림 예측** | 안 올린다 — 규격 · 검사기 · skill 을 고치지 않는다(6 절) |
| **검사 무게** | 가볍다 — 문서 여섯의 숨은 표기만 · 코드 없음이라 `check_all` 13단계(회귀 시험)는 건너뛴다 |
| **필요한 번호** | 대기열 `Q-597` 하나 — 조정자 장부 발급(2026-12-12 · 가지 `aas-worker-20261212-2`) · 예정 행의 닻은 `gen_tags --mint` 로 받은 `t338490278007` 을 들이기 때 그 행에 심는다 · 완료 차수 하나(들이기 때) · Phase · 요구 · 설계 번호는 없다 |
| **겹침** | 다른 두 묶음과 겹칠 파일 — `documents/Project_Task.md` · 생성물(Tag 사전 둘 · `Works/README.md` · 완료 색인)뿐이다 · 들이기 차례 가 → 나 → 다라 이 묶음이 먼저 넣는다 |
| **작업 폴더** | 떼어 낸 작업 폴더 `<data>\0.spec_worktrees\aas-worker-20261212-2` · 가지 `aas-worker-20261212-2` · 바탕 `891f74bbd` · 병렬 가지(묶음 가 · 나 `Q-594` · 다 `Q-593` 과 함께 열림 · 들이기 차례 가 → 나 → 다) |
| **자리 판정** | `doc-place` 1단계 «한 작업의 산물» → `Works/` · 끝나면 더 고칠 것이 없다(1-b단계 «종료된다») · 병렬 묶음의 계획 단계는 `Works/<issue>/` 에 둔다(규격 [묶음병렬]<!--r397045887537-->) |
| **진척** | [work_task.md](work_task.md)<!--r849879406859--> · 결과는 [walkthrough](walkthrough.md)<!--r188312992092--> |
| **작성** | 2026-12-12 · Claude Opus 5.5(작업자 AI 세션 · 떼어 낸 작업 폴더) |

---

## 1. 대기열 — 무엇을 바라나

### 1.1 `Q-595` — Feature 계획서 변경이력의 빠진 줄 둘

**대기열 행의 요지**(행 전문은 커밋 `891f74bbd` 의 `documents/Project_Task.md`):

- `Implementation/skills/doc_procedure/feature_plan.md` 에 Phase 320 줄 · `Implementation/rule_monitoring/doc_checker/feature_plan.md` 에 Phase 330 줄이 없다.
- Phase 를 열고 닫은 일이 그 Feature 계획서 쪽에서 안 보인다.
- 트리거: 두 Feature 계획서 가운데 하나를 다른 일로 고칠 때 · 또는 사람이 열 때.
- 방안: 각 계획서 변경이력에 그 Phase 를 연 날짜 줄을 더한다 — 날짜는 Phase 파일 frontmatter 와 git 이력에서 뽑는다.

### 1.2 `Q-596` — 문서 여섯의 열쇠 없는 링크

**대기열 행의 요지**(행 전문은 커밋 `891f74bbd` 의 `documents/Project_Task.md`):

- `gen_tags --convert-links` 가 고칠 자리가 여섯 문서에 남아, 그 명령을 돌리는 작업마다 계획 밖 파일이 되어 되돌리게 된다.
- 여섯: `Analysis/aas_series/04_usage_workflow.md` · `Analysis/aas_series/04a_obsidian_plugins.md` · `Works/aas_parallel_token_usage/walkthrough.md` · `Works/aas_parallel_token_usage/work_plan.md` · `Works/aas_series_guide_03_tag_changing_docs/work_plan.md` · `Works/short_form_trace_id_q563/work_task.md`.
- 트리거: 사람이 열 때 — 늦어도 `--convert-links` 를 돌리는 다음 작업 «앞».
- 방안: 여섯만 `--file` 로 좁혀 돌리고, 박제 문서(`walkthrough` · 닫힌 계획서)의 링크 열쇠는 글을 안 바꾸는 표기라 박제를 깨지 않는지 먼저 판정한다.

**사람의 원문**(2026-12-12 · 조정자 전달): «세 묶음 병렬로» · «일곱 모두 띄워».

**조정 쪽 판단**(사람의 원문이 아니다): 묶음 가 = `Q-595` · `Q-596` · 위임 없음 · 들이기 가 → 나 → 다 — 다 묶음 `Q-593` 의 판 걸음이 `--convert-links` 를 돌리기 전에 `Q-596` 이 들어가야 한다.

## 2. `Q-595` — 목적이 살아 있나 · 재현

### 2.1 재현 — 빠진 줄은 둘이 아니라 열넷이다(2026-12-12 스냅샷)

Phase 파일마다 그 Feature 계획서에 `feature_task/phase_NN.md` 를 가리키는 줄이 있나 맞대 보았다(끝 25개 Phase).

| Feature 계획서 | 가리키는 줄이 없는 Phase |
|---|---|
| `skills/doc_procedure` | 296 · 297 · 298 · 299 · 300 · 301 · 305 · 320 |
| `rule_monitoring/doc_checker` | 307 · 310 · 311 · 325 · 327 · 330 |

- 대기열 행은 그중 320 · 330 둘만 짚었다.
  근거: 2026-12-11 들이기 보고가 그 둘을 본 것이다.
- 열넷이 다 2026-11-20 이후에 연 Phase 다(Phase 파일 제목의 날짜 — 296 · 301 은 11-26 · 307 은 11-23 · 325 · 327 은 12-10).

### 2.2 규격이 그 줄을 쓰지 말라고 한다 — 목적이 사라졌다

- **규격**: [체계 §5.1]<!--r682374265893--> 셋째 대상 문단 — *«Phase 를 닫을 때 Feature 계획서 변경이력(또는 짝 `CHANGELOG.md`)에 Phase 줄을 쓰지 않는다(2026-11-20 · 체계 v8.316) — 그 링크는 생성물 Phase 색인(`feature_task.md`)이 갖는다. 이미 있는 Phase 줄은 그때의 사실이라 지우지 않는다.»*
- **결정**: [ADR-DS-0033](../../documentation_system/Decisions/ADR-DS-0033_feature_plan_no_phase_lines.md)<!--r683780466469--> — 사람의 원문 «가) 모든 계획서에서 안 씀 (권장)»(2026-11-20).
- **skill**: `doc-impl` «Phase 를 닫을 때» 가 같은 말을 한다(`skills/doc-impl/SKILL.md` 133~135줄).
- **결과**: 열넷은 «빠진 것» 이 아니라 규격대로 «안 쓴 것» 이다.
  대기열 행의 방안(«변경이력에 연 날짜 줄을 더한다»)을 따르면 규격을 어긴다.
  확신도: 규격 · ADR · skill 세 자리를 열어 확인했다.
- **Phase 를 연 일은 어디서 보이나**: 각 Feature 의 생성물 Phase 색인(`feature_task.md`)이 Phase 파일을 전수로 한 행씩 싣는다 — 320 · 330 도 거기 있다.

### 2.3 함께 본 것 — 규격 뒤에도 Phase 줄이 계속 쓰였다

그 반대 방향의 어긋남이 더 크다 — 2026-11-20 이후 날짜의 변경이력 줄 가운데 `](feature_task/phase_` 를 가진 줄을 세었다(count).

| 계획서 | 줄 수 |
|---|---|
| `skills/doc_procedure/feature_plan.md` | 35 |
| `rule_monitoring/doc_checker/feature_plan.md` · 짝 `CHANGELOG.md` | 29 · 4 |
| `documentation_system/doc_rules/feature_plan.md` | 14 |
| `tag_tool/gen_tags/feature_plan.md` | 12 |
| `seed_tool` · `display_language` | 7 · 7 |
| 그 밖 여덟 계획서 | 1~3 씩 |

- 보기: 2026-12-11 `doc_checker` 의 Phase 331 줄 · `doc_procedure` 의 Phase 319 줄.
- 확신도: 추정 — 11-20 당일 줄은 결정 «전» 의 것이 섞여 있다. 세는 명령은 `grep -E "^- \*\*2026-(11-(2[0-9]|30)|12-)" <계획서> | grep -c "](feature_task/phase_"`.
- 이 묶음이 고칠 일은 아니다 — 옛 줄은 «지우지 않는다» 가 규격이다.
  다만 규칙이 그 순간에 안 떠오른다는 증거라 대기열에 올릴지 묻는다(9 절 물음 2).

## 3. `Q-596` — 재현 · 박제 판정

### 3.1 재현 — 여섯에 7곳(2026-12-12 · 떼어 낸 폴더 밖 사본에서 시험 실행)

`git archive HEAD` 로 만든 사본에서 `gen_tags.py --convert-links --file <여섯>` 을 돌렸다 — «링크 전환: 7곳».

| 문서 | 붙는 열쇠 | 수명주기 |
|---|---|---|
| `Analysis/aas_series/04_usage_workflow.md` | `04a_obsidian_plugins.md` 두 곳 | 박제(`analysis`) |
| `Analysis/aas_series/04a_obsidian_plugins.md` | `04_usage_workflow.md` 한 곳 | 박제(`analysis`) |
| `Works/aas_parallel_token_usage/walkthrough.md` | `work_plan.md` · `work_task.md` | 박제(`walkthrough`) |
| `Works/aas_parallel_token_usage/work_plan.md` | `walkthrough.md` | 박제(`closed`) |
| `Works/aas_series_guide_03_tag_changing_docs/work_plan.md` | `walkthrough.md` | 박제(`closed`) |
| `Works/short_form_trace_id_q563/work_task.md` | `work_plan.md` · `walkthrough.md` | 박제(`closed`) |

- **비밀 문서를 가리키는 링크 둘**(`../../secret/level_2/Analysis/parallel_token_usage_2026-12-10.md`)은 도구가 건드리지 않았다 — 그대로 둔다.
- **목록이 다 찼다**: 같은 사본에서 여섯을 고친 뒤 범위 없이 `--convert-links` 를 돌리면 «붙일 것이 없다» 였다.
  다른 파일의 «사람 판단» 알림(`third_party_readability/work_task.md` 등 · 표시 글자가 절을 말하는 링크)은 도구가 고치지 않는 자리라 이 묶음 밖이다.
- **신선도**: 여섯은 어느 문서의 `source:` 도 아니고 `.doc_provenance.json` 에도 없다 — 고쳐도 STALE 이 생기지 않는다.

### 3.2 박제 판정 — 열쇠를 붙여도 박제를 깨지 않는다(권고)

- **근거 1 — 보이는 글이 그대로다.** 열쇠는 링크 바로 뒤의 HTML 주석(`<!--r…-->`)이라 렌더된 글 · 링크 대상 · 날짜 · 수치가 하나도 안 바뀐다.
  박제가 지키는 것은 «그때의 사실» 이다([체계 §6.4]<!--r612884306329--> «박제의 사실 서술» · 작업 원칙 [WP-21]<!--r476959438020-->).
- **근거 2 — 선례가 있다.** 커밋 `6fb790e38`(2026-09-05)이 닫힌 `Works/recall_gaps/walkthrough.md` 의 머리글 링크에 열쇠를 붙였다.
  규격버전 이행표 `v8.250` 행은 따르는 저장소에 «저장소 루트에서 `--convert-links` 를 한 번 돌린다» 를 시킨다 — 범위에 박제를 빼지 않는다.
- **근거 3 — 안 붙이면 비용이 되풀이된다.** `--convert-links` 를 돌리는 작업마다 이 여섯이 계획 밖 파일로 떠 되돌려야 한다(대기열 행 · 882차 판 걸음).
- **다른 안**: 박제는 손대지 않고 도구가 박제를 건너뛰게 한다 — 도구 · 규격이 바뀌어 판이 오르고 사슬 판정이 다시 든다. 권하지 않는다.
- 확신도: 근거 1 · 2 는 확인했다. «열쇠는 박제 수정이 아니다» 를 규격이 글로 적은 자리는 찾지 못했다 — 그래서 사람에게 묻는다(9 절 물음 3).

## 4. 사슬 판정

[doc-work §1.3]<!--r194771593753--> 의 판정 한 줄 — *시스템이 «하는 일» 이 달라지나.*

- `Q-595`(가): 아무것도 안 바뀐다 · (나): 계획서 변경이력 줄만 — 둘 다 사슬 밖.
- `Q-596`: 문서 여섯의 숨은 표기만 — 사슬 밖.
- 결과: `MRS` · `OCD` · `SyRS` · `SDD` · 시험 계획 — 여는 층 없음.
  [doc-syrs §0]<!--r457232371623--> 을 열어 보았다 — 새로 보장할 것이 없어 «상위 요구가 없다» 가 결손이 아니다.
- **상위 링크**([doc-work §1.5]<!--r402430726297-->): 셋째 답 «답할 수 없다(문서 손질)» — `상위` · `변경 대상`(사슬 문서) 행을 두지 않는다.

## 5. 시험

| 무엇 | 어떻게 | 통과 |
|---|---|---|
| 여섯이 다 바뀌었나 | `gen_tags.py --root . --convert-links --file <여섯>` → 이어 범위 없이 `gen_tags.py --root . --convert-links` 를 사본에서 | 둘째가 «붙일 것이 없다» |
| 보이는 글이 그대로인가 | `git diff --word-diff` 에서 바뀐 조각이 `<!--r…-->` 뿐인가 | 다른 조각 0 |
| 붙은 열쇠가 맞는 파일인가 | 열쇠마다 `gen_tags.py --resolve r<번호>` | 링크 대상 파일과 같다 |
| 문서 검사 | `check_all.py --root .` | 새 지적 0 · 13단계는 코드 변경 없음으로 건너뜀 |
| 장부 | `check_all` 20단계(병렬 가지 · 계획 밖 warning) | 계획 밖 0 |

## 6. 판 판정 예측

- 안 올린다 — 규격(`documents/documentation_system/`) · 검사기 · hook · skill 을 고치지 않는다([doc-work §2.0.1]<!--r112445614290-->).
- «안 올린다» 는 닫기 때 `walkthrough` 에 한 줄 남긴다.

## 7. 차례

1. 계획 승인(이 멈춤).
2. 작업 — `Q-596` 전환(`--file` 여섯) · 5 절 시험 · `Q-595` 는 (가)면 손댈 것 없음.
3. 닫기 — `walkthrough` · 진척 · 계획서 `closed` · 완료 항목(`Q-595` 닻을 물려받는다 · `Q-596` 닻은 표 행 닻) · 물음 2 가 (가)면 «예정» 한 행.
4. 들이기 — 조정자 «들이기 단계 시작» 뒤 · 기준 가지 합치기 · 장부 `land` · fast-forward · push.

## 8. 되돌리기

- 전환은 숨은 표기만이라 그 커밋 하나를 `git revert` 하면 된다 — 다른 파일이 그 열쇠를 읽지 않는다.

## 9. 사람에게 물을 것

**물음 1 — `Q-595` 를 어떻게 닫나** (2 절)

- (가) **권고** — 고치지 않고 닫는다. 완료 항목에 «목적 소멸 — 규격 `v8.316` 이 Phase 줄을 쓰지 않게 정했다 · 빠진 열넷은 규격대로» 를 적는다.
- (나) 대기열 행대로 두 줄(또는 열넷)을 더한다 — 규격 `v8.316` 을 어긴다. 권하지 않는다.

**물음 2 — 규격 뒤에도 Phase 줄이 계속 쓰인 일(2.3 절)을 대기열에 올리나**

- (가) **권고** — 한 행 올린다(대기열 번호 하나 · 조정자 장부). 목적: 작업자가 Phase 를 닫을 때 그 줄을 안 쓰게 — 방안 후보 `doc-impl` 의 그 문장을 «닫는 차례» 표 안으로 옮기기 · 또는 2026-11-20 뒤 날짜의 새 Phase 줄을 알리는 검사. 트리거: 다음 Phase 닫기에서 같은 줄이 또 쓰일 때.
- (나) 올리지 않는다 — `walkthrough` «남은 것» 에 한 줄만 남긴다.

**물음 3 — 박제 문서 다섯 · 분석 둘에 링크 열쇠를 붙여도 되나** (3.2 절)

- (가) **권고** — 붙인다. 보이는 글이 그대로이고 선례(`6fb790e38` · 이행표 `v8.250`)가 있다.
- (나) 박제는 두고 도구가 박제를 건너뛰게 고친다 — 판이 오르고 사슬 판정이 다시 든다.

## 변경이력

- **2026-12-12 (5차)** — 들이기 — 1 절 두 소제목의 닻(`Q-595` · `Q-596`)을 걷었다 — 883차 완료 항목이 이었다(Claude Opus 5.5).

- **2026-12-12 (4차)** — 닫았다 — `status: closed` · «이 걸음» 행 · 결과는 walkthrough(Claude Opus 5.5).

- **2026-12-12 (3차)** — 계획 승인을 적었다 — 머리글 «승인» 행 · «이 걸음» · 변경 대상에서 물음 1 (나)의 두 Feature 계획서를 뺌 · 필요한 번호 `Q-597`(조정자 장부) · 사람의 원문 «모두 권고대로»(조정자 전달 · Claude Opus 5.5).

- **2026-12-12 (2차)** — 계획 본문(2~9 절 · 머리글 표의 변경 대상 · 사슬 항목 · 판 올림 예측 · 검사 무게 · 필요한 번호 · 겹침)을 채웠다 · 첫 꼴 배너를 한 줄 요약으로 바꿨다(Claude Opus 5.5).

- **2026-12-12** — 최초 작성(착수 들이기의 첫 꼴 · Claude Opus 5.5).

## 용어 요약표

| 용어 | 쉬운 설명 |
|---|---|
| 착수 들이기 | 병렬 묶음이 계획서를 쓰기 전에 «진행 중» 한 줄과 작업 문서 첫 꼴만 원래 작업 폴더에 먼저 넣는 걸음 |
| 링크 열쇠 | 링크 뒤에 붙는 숨은번호(`<!--r…-->`) — 파일이 옮겨도 Tag 사전이 새 자리를 잇는다 |
| 닻 | 문서 안 한 자리를 가리키는 숨은번호(`<!--t…-->`) |
| 박제 | 한 번 쓰면 고치지 않는 문서 — 고치면 그때의 사실이 거짓이 된다 |
