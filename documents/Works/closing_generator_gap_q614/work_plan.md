---
type: work_plan
updated: 2026-12-16
status: closed
tag: t449578182771
---

# 닫기 커밋의 생성기 빈틈 — 밀린 링크 열쇠 · 닻을 막는 법 `Q-614` — 계획

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **대기열** | `Q-614` — 착수 때 «예정» 행을 지우고 닻을 이 문서 1 절로 옮겼다 · 행 전문은 커밋 `6fe4f45cf` 의 `documents/Project_Task.md` 62행이 갖는다 |
| **이 걸음** | 닫았다(2026-12-16) — [901차](../../Project_Task/completed_901_930/entry_2026-12-16_q614_generator_leftovers.md)<!--r163678126130--> · 판 `v8.352` · 결과는 [walkthrough](walkthrough.md)<!--r622026201413--> |
| **승인** | 2026-12-16 · 사람 «Q-614 계획 승인 — 보완 넷»(조정자 전달 · 위임 범위에서 갈린 두 곳을 조정자가 사람에게 올렸다) — 안 (3)+(1) 에 보완 넷(4.1 절) |
| **권고** | 안 (3)+(1) — `check_all` 10단계(`gen_tags --check`)가 «생성기가 남긴 몫» 도 묻고, 판 올림의 이행 한 걸음으로 따르는 쪽이 제 밀린 몫을 한 번 걷는다(4 절 · 보완은 4.1 절) |
| **변경 대상** | 계획 단계 — `documents/Works/closing_generator_gap_q614/work_plan.md` · `documents/Works/closing_generator_gap_q614/work_task.md` · `documents/Works/closing_generator_gap_q614/walkthrough.md` · `documents/Project_Task.md`(«진행 중» 한 줄 · «예정» 의 `Q-614` 행 지움)<br>작업 단계 — `documents/SyRS/000_SyRS_ai_agent_skills/012_tag_dictionary.md` · `documents/SyRS/000_SyRS_ai_agent_skills/070_sources.md` · `documents/Traceability.md` · `documents/SDD/050_SDD_tag_tool/030_scope_modes.md` · `documents/SDD/050_SDD_tag_tool.md` · `documents/Integration_Test/Integration_Test.md` · `scripts/gen_tags.py` · `scripts/messages/ko.json` · `scripts/messages/en.json` · `tests/test_gen_tags.py` · `documents/Implementation/tag_tool/gen_tags/` · `scripts/check_docs.py` · `scripts/check_all.py`(판 거름 표지 읽기) · `documents/SDD/020_SDD_rule_monitoring/050_thresholds.md`(«돌리되 세지 않는다» 소절) · `documents/SDD/020_SDD_rule_monitoring/CHANGELOG.md` · `skills/doc-work/references/tag_generators.md` · `skills/doc-verify/references/check_all_steps.md` · `documents/Guide/invocation_map.md` · `documents/documentation_system/Changelog/` · `documents/documentation_system/migration_table.md` · `.doccheck.json`(판 값) · 밀린 몫 걷기 — `documents/Project_Task/completed_871_900/entry_2026-12-14_q602_q603_per_repo_rows.md` · `documents/SDD/010_SDD_deploy/CHANGELOG.md` · `documents/Works/surface_review_per_repo_q602/walkthrough.md` · `documents/Works/surface_review_per_repo_q602/work_plan.md` · `documents/Works/surface_review_per_repo_q602/work_task.md` · 안내 — `documents/Guide/system_internals.md` · `documents/Guide/system_internals/043_generator_deep_dive.md` · `documents/Project_Task/`(각 층 `CHANGELOG.md` 포함 · 무엇은 5 절 표) |
| **제공 · 필요** | 제공: `gen_tags.py --check` 의 «남은 몫» 알림(파일 닻 · 링크 열쇠) · 필요: `gen_tags.plant_anchor` · `gen_tags.convert_links(dry=True)` · `check_all` 10단계 |
| **사슬 항목** | 요구 `SR-273` · `SR-274`(신설) · 설계 `DD-TT-04` 한 문단 또는 `DD-TT-15`(신설 — 안 쓰면 조정자가 거둔다) · 시험 `IT-54` · Phase `tag_tool/gen_tags` 65 — 장부 발급 · 6 절 |
| **판 올림 예측** | 올림 1(이행 있음 — 따르는 쪽이 생성기 둘을 한 번 돌려 한 커밋) — 7 절 |
| **검사 무게** | 중 — `check_all` 10단계의 판정이 넓어진다 · 회귀 시험(`tests/` 의 `gen_tags` 시험) |
| **진척** | [work_task.md](work_task.md)<!--r105027433654--> · 결과는 [walkthrough](walkthrough.md)<!--r622026201413--> |
| **작성** | 2026-12-16 · Claude Opus 5.5(작업자 AI 세션 · 떼어 낸 작업 폴더) |

---

## 1. 대기열 — 무엇을 바라나

닫기 커밋이 Tag 생성기(`gen_tags --plant-anchors` · `--convert-links`)를 빠뜨려 링크 열쇠 · 닻이 밀리는 빈틈을 막는다.
밀린 몫이 남으면 뒤에 저장소 전체로 생성기를 돌리는 작업마다 계획 밖 파일이 섞인다.
밀린 몫을 언제 · 누가 걷고, 닫기 절차나 검사가 앞으로 막을지 정한다.

## 2. 사실 — 지금 무엇이 밀려 있고 왜 아무도 안 우나

### 2.1 따르는 넷의 밀린 몫(2026-12-16 · 읽기만)

**센 방법** — 생성기 자신의 판정 함수를 «쓰지 않는 길» 로만 불렀다.

- 파일 닻: `gen_tags.plant_anchor(text, num)` 는 글을 돌려줄 뿐 쓰지 않는 순수 함수다 — `None` 이 아니면 «심을 파일» 로 셌다(`plant_all` 과 같은 제외: `module_task/` · 밖 이름 캐시).
- 링크 열쇠: `gen_tags.convert_links(..., dry=True)` — `--convert-links --check` 와 같은 길이다.
  «심은 뒤» 수는 심을 파일에 가짜 번호를 준 지도로 한 번 더 셌다.
- 루트는 `gen_tags` 와 같이 `_doc_roots` 로 갈랐다(흡수한 module 포함).
- `--plant-anchors` 에는 쓰지 않는 길(`--check` 와 함께 불러도 쓴다)이 없다 — 그래서 CLI 대신 함수를 불렀다.
- 세기 앞뒤로 다섯 저장소의 `git status --porcelain --ignored` 가 같았다 — 아무것도 쓰지 않았다.
- 센 도구: 스크래치 폴더의 `count_backlog.py`(저장소에 넣지 않았다).

| 저장소(루트) | 심을 파일 | 열쇠 붙일 링크(파일) | 심은 뒤 |
|---|---|---|---|
| `md_to_video` | 0 | 0 | 0 |
| `triangle_game`(.) | 3 | 15 (10) | 21 (11) |
| `triangle_game`(`backend`) | 3 | 2 (2) | 5 (2) |
| `triangle_game`(`hosting`) | 3 | 2 (2) | 5 (2) |
| `energy_tower` | 3 | 9 (5) | 15 (8) |
| `cloudflare_proj` | 3 | 11 (8) | 17 (11) |
| 참고 — `ai_agent_skills` | 3 | 14 (6) | 18 (10) |

- 심을 파일은 **넷 모두 `Works/surface_sweep_q601/` 의 작업 문서 셋**이다(`ai_agent_skills` 는 이 작업의 착수 문서 셋 — 들이기 때 심을 몫).
- 열쇠 붙일 링크는 완료 등재 · 구간 색인 · 닫힌 작업 문서 · 변경이력에 몰려 있다.
- 사람이 가를 몫(«표시 글자가 절을 말한다» — `ask`)은 세지 않았다 — 생성기도 고치지 않는다.

해석: 넷의 밀린 몫은 `Q-601` 정리 회차(2026-12-13 · 14)와 그 뒤 닫기 커밋들이 남긴 것이다.
근거: `git log` — `energy_tower` `df12b22` · `cloudflare_proj` `9f8e3fb` · `triangle_game` `0794d267` 의 닫기 메시지가 «Tag, completed index» 만 적고 심기 · 전환을 적지 않는다.

### 2.2 왜 검사가 조용한가

- **파일 닻 없음**: 이것을 묻는 검사가 없다.
  근거: `check_docs.py` · `check_all.py` · `hooks/` 에서 파일 닻 없음을 판정하는 자리를 찾지 못했다(`grep plant|파일 닻`).
  `check_all` 10단계(`gen_tags --check`)는 «사전이 실물과 맞나» 만 잰다 — 닻이 없으면 사전에 행도 없어 맞는다.
- **열쇠 없는 링크**: `검사 D15` 의 `md_link_without_key` 가 있으나 **박제 · 누적 문서에서는 돌지 않는다.**
  근거: `scripts/check_docs.py` 4844행 `if not doc.frozen_lines:` · `frozen_lines` 는 수명주기가 박제 · 누적이면 참(같은 파일 560행).
  `ai_agent_skills` 에서 `check_tags` 를 직접 불러 보니 `D15` 4건이 모두 별명 겹침이고 열쇠 없는 링크는 0건이었다 — 위 표의 14건이 전부 그 면제 자리다.
- **그런데 생성기는 그 자리를 고친다** — 열쇠는 «링크 보수» 라 박제에도 붙인다.
  해석: 검사는 «고칠 수 없는 자리» 로 비켜 가고 생성기는 «고쳐도 되는 자리» 로 다룬다 — 이 어긋남이 밀린 몫이 소리 없이 쌓이는 구멍이다.
  근거: `gen_tags.convert_links` 에는 `frozen` 판정이 없다(1651~1712행) · `검사 D15` 는 있다(위).

### 2.3 왜 닫기 커밋이 빠뜨리나

- 생성기 차례는 **이미 적혀 있다** — skill `doc-work` 곁 문서 `tag_generators.md` 의 «생성기 차례» 가 심기를 맨 앞, 전환을 그 뒤에 둔다.
- 그런데 같은 문서가 «계획 범위로 묶인 일에서는 전환을 고른 파일로 좁힌다» 고 한다(`Q-561`) — 심기에는 좁히는 길(`--file`)이 없다.
  해석: 밀린 몫이 하나라도 있으면 저장소 전체 심기 · 전환이 계획 밖 파일을 건드리므로, 계획을 지키는 작업자는 되돌리거나 건너뛴다 — 그래서 밀린 몫이 다음 몫을 낳는다.
  근거: `ai_agent_skills` `f48cdd5ff`(`Q-613` 닫기) 메시지 «plant-anchors/convert-links reverted during work» · 대기열 행이 전한 `et` `f26c710` · `tg` `6e43b236` · `cf` `18960b9` 의 되돌림.

## 3. 세 방안 견줌

| 견줄 것 | (1) 밀린 몫 걷기 회차 | (2) 닫기 절차에 생성기 차례 | (3) 닫기 때 검사가 알림 |
|---|---|---|---|
| 막는 힘 | 지금 몫만 · 다시 쌓인다 | 약함 — 이미 적혀 있는데 샜다(2.3) | 강함 — `check_all` 이 닫기 커밋 전에 운다 |
| 이행 · 판 | 판 안 올림 · 저장소마다 작은 지시 하나 | 판 안 올림(`skills/` 만) | 판 올림 · 이행 한 걸음 = (1) 을 흡수 |
| 거짓 지적 | 없음 | 없음 | 낮음 — 생성기와 같은 판정 함수를 쓴다(2 절) |
| 비용 | 저장소당 명령 둘 · 한 커밋 | 문서 한 줄 | 코드 · 시험 · 사슬 층 · 10단계 몇 초 더 |
| 기존 검사 · hook 과 겹침 | 없음 | 없음 | `검사 D15` 의 열쇠 없는 링크(비박제)와 겹친다 — 8 절 물음 Q2 |

- (1) 혼자는 오늘 몫만 치운다 — 2.3 의 고리가 그대로라 다음 정리 회차가 또 남긴다.
- (2) 혼자는 [doc-work §1.3]<!--r194771593753--> 의 실측(«늘 붙는 규칙은 늘 안 지켜진다»)과 같은 자리에 선다 — 차례는 이미 있다.
- (3) 혼자는 첫날 넷 모두에서 운다 — 밀린 몫이 0 이 아니기 때문이다. 그래서 (1) 을 이행 걸음으로 붙인다.
- hook 과는 겹치지 않는다 — 커밋 시점에 hook 이 없고, 저장소 전체를 보는 일은 파일마다 도는 hook 의 몫이 아니다(skill `doc-work` 의 2.7 절과 같은 까닭).

## 4. 권고 — 안 (3)+(1)

**`gen_tags --check`(`check_all` 10단계)가 «생성기가 남긴 몫» 을 함께 묻고, 판 올림 이행에서 따르는 쪽이 제 밀린 몫을 한 번 걷는다.**

| 무엇 | 어떻게 |
|---|---|
| 판정 | 심을 파일(`plant_anchor` 가 `None` 아님) · 열쇠 붙일 링크(`convert_links(dry=True)`) — 생성기 자신의 함수를 그대로 부른다 · 사본 판정을 두지 않는다 |
| 자리 | `gen_tags --check` — `check_docs` 에 두면 `gen_tags` ↔ `check_docs` 가 서로 부른다(지금 `gen_tags` 가 `check_docs` 를 부른다) |
| 알림 | 파일:줄과 고칠 명령(`--plant-anchors` · `--convert-links` · 범위로 묶인 일이면 `--convert-links --file`)을 찍고 exit 1 |
| 빼는 것 | 사람이 가를 몫(`ask`) · `module_task/` · 밖 이름 캐시 · 비밀 등급 — 생성기가 이미 빼는 것과 같다 |
| 이행 | 판 올림 한 번 · 이행 칸: «`gen_tags --root . --plant-anchors` → `--convert-links` → 인자 없이 사전 · 한 커밋» |

- 근거: 2.2 절 — 지금 조용한 까닭이 «물을 자리가 없다» 와 «박제 면제» 둘이고, 둘 다 생성기 판정을 그대로 쓰면 풀린다.
- 근거: 2.3 절 — 고리를 끊으려면 밀린 몫을 0 으로 만들고, 0 이 아니게 된 순간 운다.
- 확신도: 거짓 지적이 낮다는 것은 추정이다 — 판정이 같은 함수라 «생성기가 고칠 것» 과 «검사가 짚을 것» 이 갈릴 길은 없어 보이나, 병렬 묶음의 작업 단계에서는 착수 문서 셋이 들이기 전까지 운다(지금 10단계가 사전 늦음으로 우는 것과 같은 성질).
- 이것은 열쇠를 «고치는» 것이 아니다 — 요구 [SR-58]<!--r415299667129--> 대로 `--check` 는 쓰지 않는다.

**(2) 는 한 줄만 손본다(선택)** — `tag_generators.md` 의 «좁힌 전환» 문단에, 범위로 묶인 일이면 10단계의 새 알림이 자기 파일을 가리킬 때 `--file` 로 그 파일만 고친다는 한 마디.
심기에 `--file` 을 더할지는 8 절 물음 Q3 이다.

### 4.1 승인 — 보완 넷 (2026-12-16)

사람의 원문(조정자 전달): «Q-614 계획 승인 — 보완 넷».
경위: 조정자 AI 세션이 결론 없는 확인을 했다 — 하위 agent 에게 diff · 코드 · 규격 · 대기열 원문만 주고 작업자 결론은 뺐다.
답은 방향 (3)+(1) 에 동의했으나 두 곳(심기 `--file` · 밀린 몫 커밋 자리)이 갈려 조정자가 사람에게 올렸다.
아래 넷은 사람이 승인한 문장이다 — 이대로 반영한다.

1. **심기에 범위와 미리 보기를 더한다** — `--plant-anchors` 가 `--file` 을 받고, `--check` 와 함께면 쓰지 않고 «심을 파일» 만 알린다.
   근거: `scripts/gen_tags.py` 2133~2136행(`--file` 은 전환 · 맞추기만) · 2276~2281행(심기는 `--check` 에도 쓴다).
   결과: 실패만 걸고 좁히는 길이 없으면 작업자가 전체 심기를 돌려 계획 밖 파일이 섞이는 원래 문제가 되풀이된다.
2. **밀린 몫 걷기는 판 따라가기 커밋 «바로 앞» 에 따로 한 커밋으로 둔다** — 따라가기 커밋에 섞지 않는다.
   근거: skill `doc-edition` 의 `SKILL.md` 242~243행 «한 판이 한 커밋이다». 이행 칸에 그 순서를 적는다.
3. **전환의 `ask`(표시 글자가 절을 말하는 링크)는 실패에 넣지 않고 알림으로만 낸다** — 사람 판단 몫이라 넣으면 영구 실패가 된다.
   근거: `scripts/gen_tags.py` 1699행 언저리.
4. **`검사 D15` 박제 면제 주석을 고친다** — «손 수정 대상이 아니다 · 기계 몫(열쇠 · 닻)은 10단계가 잰다» 로 고쳐 [체계 §6.2.1]<!--r827212297369--> 의 «Tag 부착·갱신도 링크 보수다 — 박제라고 빼지 않는다» 와 잇는다(`scripts/check_docs.py` 4838행 언저리).
   10단계 실패 메시지는 «어느 파일» 을 적어 병렬 묶음에서 남의 몫과 갈라 보이게 한다.

**그래서 4 절 표가 이렇게 바뀐다**

| 무엇 | 승인안 |
|---|---|
| 알림 | 파일(과 줄)을 적고 exit 1 · `ask` 는 알림만(exit 에 들지 않는다) |
| 심기 | `--plant-anchors --file <경로>` 로 좁힌다 · `--plant-anchors --check` 는 쓰지 않고 «심을 파일» 만 찍는다 |
| 이행 | 판 따라가기 커밋 «바로 앞» 의 별도 한 커밋 — «심기 → 전환 → 인자 없이 사전» |
| `검사 D15` | 판정은 그대로 · 박제 면제 주석만 고친다 |

## 5. 변경 대상(권고안 · 층마다 멈춘다)

| 층 | 파일 | 무엇 |
|---|---|---|
| `SyRS` | `documents/SyRS/000_SyRS_ai_agent_skills/012_tag_dictionary.md` · `documents/SyRS/CHANGELOG.md` · 원천 표 `documents/SyRS/000_SyRS_ai_agent_skills/070_sources.md` · `documents/Traceability.md` | 요구 신설 1 — «생성기가 고칠 몫이 남으면 검사가 알린다» |
| `SDD` | `documents/SDD/050_SDD_tag_tool/030_scope_modes.md`(DD-TT-04 한 문단) · `documents/SDD/050_SDD_tag_tool/CHANGELOG.md` · 설계 진입 파일 `implements` | `--check` 의 판정 넓힘 |
| 시험 계획 | `documents/Integration_Test/Integration_Test.md` 의 `check_all` · Tag 도구 시험 항목 행 | 새 알림 · 빼는 것 · exit 코드 |
| 구현 | `scripts/gen_tags.py` · `scripts/messages/ko.json` · `scripts/messages/en.json` · `tests/` 의 `gen_tags` 시험 · `documents/Implementation/tag_tool/gen_tags/` Phase 65 | 판정 · 심기 `--file` · `--check` 미리 보기 · 문구 · 시험 |
| 구현(주석만) | `scripts/check_docs.py` | `검사 D15` 박제 면제 주석(보완 4) · 판정은 그대로 |
| 안내 | `skills/doc-work/references/tag_generators.md` · `skills/doc-verify/references/check_all_steps.md` · `documents/Guide/invocation_map.md` | 10단계가 묻는 것 · 고치는 명령 |
| 판 | `documents/documentation_system/CHANGELOG.md` · `Changelog/` 한 항목 · `documents/documentation_system/migration_table.md` | 판 올림 · 이행 칸 |
| 닫기 | `documents/Project_Task.md` · `documents/Project_Task/` 구간 파일 · 이 폴더 셋 | 완료 등재 · 닻 승계 |

- 파일 이름은 계획 단계의 추정이다 — 층마다 열어 맞춘다 · 늘면 그 층에서 멈춘다.
- 구현 메모(설계 규범이 아니다 · 2026-12-16 조정자): 물음의 실패 문구에 남은 파일 이름과 고치는 명령(`--plant-anchors --file` · `--convert-links --file`)을 함께 낼지는 구현 층에서 정한다.
- 남긴 것(후속 후보 · 계획 밖 파일이라 이번에 넣지 않는다 — 조정 쪽 판단): `검사 D15` 설계 [DD-RM-11]<!--r484801294454-->(`130_tag_integrity.md`)에 [DD-TT-15]<!--r780546173969--> 를 가리키는 한 줄 · `scripts/check_all.py` 의 «Tag 사전» 단계 설명을 «남은 몫» 까지 넓히기.
- 남긴 것(대기열 후속 후보 · 사람의 원문(2026-12-16 · 조정자 전달) «(가) 후속으로»): `documents/Integration_Test/Integration_Test.md` 나누기 — `검사 D69` · 105,631 바이트 · 문턱 103,000.
- `Q-614` 닻을 가리키는 곳은 이 계획서 밖에 0건이다(`gen_tags --context r163678126130`) — 닫기가 더 건드릴 파일은 지금 없다.

## 6. 번호 — 장부 발급(2026-12-16 · 조정자 AI 세션)

| 계열 | 받은 번호 | 쓰는 층 |
|---|---|---|
| `SR` | `SR-273` · `SR-274`(2026-12-16 추가 발급) | `SyRS` |
| `DD-TT` | `DD-TT-15` — `DD-TT-04` 한 문단으로 되면 쓰지 않고 보고한다(조정자가 거둔다) | `SDD` |
| 시험 항목(`IT`) | `IT-54` | 시험 계획 |
| Phase(`tag_tool/gen_tags`) | 65 | 구현 |

장부 가지 `aas-worker-20261216` 은 조정자 AI 세션이 열었다(단일 묶음).

## 7. 판 올림 · 따르는 쪽이 할 일

- **올림 1** — `check_all` 10단계가 넓어져 따르는 쪽에서 새로 울 수 있다([판올림판정]<!--r822839541044--> 의 «검사기를 고쳤나»).
- **따르는 쪽 할 일** — 판 따라가기 커밋 «바로 앞» 에 따로 한 커밋으로 `gen_tags --root . --plant-anchors` → `--convert-links` → 인자 없이 `gen_tags` · 그 뒤 판 따라가기 커밋(보완 2 — 한 판이 한 커밋이다).
- 예상 몫은 2.1 절 표다 — `md_to_video` 는 0 · 나머지 셋은 파일 셋 심기와 링크 15~21건.
- `triangle_game` 은 흡수한 module 둘에도 같은 몫이 있다 — 저장소 루트에서 한 번 부르면 루트 셋을 다 돈다(`gen_tags` 가 `_doc_roots` 로 돈다).
- 해석: 판 따라가기 이행 칸에 밀린 몫 걷기를 넣으면 «누가 걷나» 가 따로 서지 않는다 — 판을 따라가는 작업자가 걷는다.
  근거: `migration_table.md` 의 `v8.250` 행이 이미 같은 꼴(«`--convert-links` 를 한 번 돌린다»)을 쓴다.
- **판정(2026-12-16 · 구현)** — 올린다 · `v8.352`. 검사가 새로 울 수 있어 판 거름을 둔다 — `gen_tags.LEFTOVER_SINCE`(그 판 앞의 따르는 저장소는 남은 몫을 재지 않고 한 줄 알린다).
  9차(2026-12-16)부터는 남은 자리를 그대로 찍되 실패로 세지 않고 판 거름 표지와 그 판을 낸다 — 사람 «(가) 돌리되 세지 않게».
  `check_all.STEP_SINCE` 에 10단계를 적지 않았다 — 단계 통째를 거르면 종전 사전 대조까지 숨는다.

## 8. 물을 것

| # | 물음 | 권고 |
|---|---|---|
| Q1 | 안 (3)+(1) 로 가나 · (1) 만 · (2) 만 | (3)+(1) |
| Q2 | `검사 D15` 와 겹치는 비박제 문서의 열쇠 없는 링크를 10단계도 짚나 | 짚는다 — 판정은 생성기 하나 · `D15` 는 그대로 둔다(줄이 같으면 두 번 운다 · 지금도 10단계와 `D15` 는 축이 다르다) |
| Q3 | 심기에도 `--file` 을 더하나 | 더하지 않는다 — 이행 뒤 밀린 몫이 0 이면 저장소 전체 심기가 제 파일만 건드린다 · 요구가 하나 더 는다 |
| Q4 | 알림 등급 — 실패(exit 1)인가 알림(exit 0)인가 | 실패 — 10단계가 이미 «사전이 낡으면 실패» 다 · 알림이면 또 샌다 |

위임 범위 안이라 조정자 AI 세션이 답한다 — 사람에게 올릴 것은 없다고 본다(판 올림 · 다른 저장소 쓰기는 이행 칸만 정하고 실제 이행은 따르는 쪽의 판 따라가기 지시로 따로 연다).

**답(2026-12-16 · 4.1 절 승인에 따른 조정 쪽 판단)**

| # | 답 |
|---|---|
| Q1 | (3)+(1) · (2) 는 `tag_generators.md` 문구만 — 심기도 좁힌다 · 10단계가 밀린 몫을 짚으면 생성기를 돌린다 |
| Q2 | 짚는다 — `검사 D15` 는 그대로 두고 주석만 보완 4 대로 |
| Q3 | 더한다 — 보완 1(권고와 달라졌다) |
| Q4 | 실패(exit 1) — 단 `ask` 는 알림(보완 3) |

## 9. 최종 평가 목록 자리

진척 `work_task.md` 의 «최종 평가 목록» 절 — 사슬 층이 조정자 AI 세션의 승인으로 들어갈 때마다 한 행을 더한다.

## 변경이력

- **2026-12-16 (11차)** — 닫았다 — `status: closed` · «이 걸음» · `Q-614` 닻을 901차 완료 항목으로 넘겼다(Claude Opus 5.5 · 작업자 AI 세션).

- **2026-12-16 (10차)** — «변경 대상» 에 `050_thresholds.md` · 설계 이력 — 조정자 «Q-614 050_thresholds — (가)»(Claude Opus 5.5 · 작업자 AI 세션).

- **2026-12-16 (9차)** — «변경 대상» 에 `scripts/check_all.py` — 사람 «(가) 돌리되 세지 않게» 에 따른 범위(조정 쪽 판단)(Claude Opus 5.5 · 작업자 AI 세션).

- **2026-12-16 (8차)** — «변경 대상» 에 밀린 몫 걷기 다섯 파일과 `system_internals` 두 파일 — 조정자 «Q-614 밀린 몫 — (가)» · «Q-614 system_internals — (가)»(Claude Opus 5.5 · 작업자 AI 세션).

- **2026-12-16 (7차)** — 구현 — 7 절에 판 올림 판정(`v8.352` · 판 거름)(Claude Opus 5.5 · 작업자 AI 세션).

- **2026-12-16 (6차)** — 시험 계획 승인 반영 — 남긴 것에 시험 계획 나누기(사람 «(가) 후속으로») · «이 걸음» 을 구현으로(Claude Opus 5.5 · 작업자 AI 세션).

- **2026-12-16 (5차)** — `SDD` 층 — 5 절에 구현 메모 · 남긴 것(후속 후보 둘) · «이 걸음» 을 시험 계획으로. 조정자 «Q-614 SDD 승인»(Claude Opus 5.5 · 작업자 AI 세션).

- **2026-12-16 (4차)** — `SyRS` 승인 반영 — 머리글 «변경 대상» 에 작업 단계 경로를 백틱으로 옮김(장부 «계획 밖» 셋 풀기) · «사슬 항목» 과 6 절에 `SR-274` · «이 걸음» 을 `SDD` 로. 조정자 «Q-614 SyRS 승인 — 한 줄 고쳐서»(Claude Opus 5.5 · 작업자 AI 세션).

- **2026-12-16 (3차)** — 승인 반영 — 머리글 «이 걸음» · «승인» · «사슬 항목» · 4.1 절 보완 넷 · 5 절 구현 행 · 6 절 받은 번호 · 7 절 이행 순서 · 8 절 답. 사람의 원문(조정자 전달) «Q-614 계획 승인 — 보완 넷»(Claude Opus 5.5 · 작업자 AI 세션).

- **2026-12-16 (2차)** — 계획 본문 — 밀린 몫 실측 · 검사가 조용한 까닭 · 세 방안 견줌 · 권고 (3)+(1) · 변경 대상 · 번호 · 판 · 물을 것(Claude Opus 5.5 · 작업자 AI 세션).

- **2026-12-16** — 신설(착수 · Claude Opus 5.5 · 작업자 AI 세션).

## 용어 요약표

| 용어 | 쉬운 설명 |
|---|---|
| 링크 열쇠 | 링크 뒤에 붙는 숨은 번호(`<!--r…-->`) — 파일이 옮겨져도 링크를 잇게 한다 |
| 닻 | 문서 · 절에 심는 숨은 번호(`<!--t…-->` · `tag:`) — 열쇠가 가리키는 자리 |
| 밀린 몫 | 생성기를 돌리면 바뀔 파일이 커밋되지 않고 남은 것 |
| 심기 · 전환 | `gen_tags --plant-anchors`(파일 닻을 심는다) · `--convert-links`(열쇠 없는 링크에 열쇠를 붙인다) |
| 박제 · 누적 면제 | 이미 쓴 줄을 고치지 않는 문서에서 검사가 일부 판정을 건너뛰는 것(`frozen_lines`) |
| 판 올림 · 이행 칸 | 규격 판 번호를 올리고, 따르는 저장소가 그 판으로 옮길 때 할 일을 이행표 한 칸에 적는 것 |
