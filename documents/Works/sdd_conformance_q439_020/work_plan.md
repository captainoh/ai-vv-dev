---
type: work_plan
updated: 2026-11-14
status: closed
tag: t653974913166
---

# 감시 층 설계(unit 020 `rule_monitoring`)가 SDD 규정에 맞게 쓰였나 — 분석 먼저(대기열 `Q-439` · 셋 시범) — 계획

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **대기열** | [Q-439](../../Project_Task/completed_721_750/entry_2026-11-14_q439_030_000_sdd_conformance.md)<!--r852617197828--> 의 일부(unit 020 몫) — 셋 시범 · SDD 를 Unit 별로 나눠 작업자 넷이 동시에 분석하고 고친다 |
| **이 가지** | `aas-worker-20261114` · 바탕 `main` `2101f961` · 판 `v8.299` |
| **변경 대상**(2걸음 — 조정자가 범위를 정한 뒤) | `documents/SDD/020_SDD_rule_monitoring.md` · `documents/SDD/020_SDD_rule_monitoring/010_categories.md` · `documents/SDD/020_SDD_rule_monitoring/020_overview.md` · `documents/SDD/020_SDD_rule_monitoring/031_hook_doc.md` · `documents/SDD/020_SDD_rule_monitoring/032_hook_answer.md` · `documents/SDD/020_SDD_rule_monitoring/033_hook_code.md` · `documents/SDD/020_SDD_rule_monitoring/034_hook_session.md` · `documents/SDD/020_SDD_rule_monitoring/035_hook_exec_guard.md` · `documents/SDD/020_SDD_rule_monitoring/040_relation.md` · `documents/SDD/020_SDD_rule_monitoring/050_thresholds.md` · `documents/SDD/020_SDD_rule_monitoring/060_helper.md` · `documents/SDD/020_SDD_rule_monitoring/090_tests.md` · `documents/SDD/020_SDD_rule_monitoring/100_chain.md` · `documents/SDD/020_SDD_rule_monitoring/110_eol.md` · `documents/SDD/020_SDD_rule_monitoring/130_tag_integrity.md` · `documents/SDD/020_SDD_rule_monitoring/140_path_integrity.md` · `documents/SDD/020_SDD_rule_monitoring/150_spec_repo_link.md` · `documents/SDD/020_SDD_rule_monitoring/160_skill_tag_layer.md` · `documents/SDD/020_SDD_rule_monitoring/170_spec_example.md` · `documents/SDD/020_SDD_rule_monitoring/180_harness_port.md` · `documents/SDD/020_SDD_rule_monitoring/190_doc_plain_ref.md` · `documents/SDD/020_SDD_rule_monitoring/200_source_plain_ref.md` · `documents/SDD/020_SDD_rule_monitoring/210_queue_number.md` · `documents/SDD/020_SDD_rule_monitoring/220_structural_words.md` · `documents/SDD/020_SDD_rule_monitoring/230_secret_grades.md` · `documents/SDD/020_SDD_rule_monitoring/250_number_ledger.md` · `documents/SDD/020_SDD_rule_monitoring/980_glossary.md` · `documents/SDD/020_SDD_rule_monitoring/CHANGELOG.md` · `documents/Works/sdd_conformance_q439_020/` — 파일마다 무엇을 고치나는 아래 «변경 대상» 절의 표가 갖는다 |
| **들이기 때만**(공유 파일 · 작업 단계에서 안 고친다) | `documents/Traceability.md`(§4.2 한 행 · 고칠 안만) · `documents/Project_Task.md`(`Q-439` 칸) · 완료 이력 · `Tag.md` · 생성물 · 기준선 · `sync_all` |
| **성격** | 분석 먼저 두 걸음 — (1) 분석 보고서(고치지 않음) → (2) 조정자가 고칠 범위를 정함(위임) → 고침 |
| **자리 판정**(`doc-place` · 2026-11-14) | `Works/<issue>/` — 이 작업은 2걸음에서 설계를 고치고 **끝나면 종료된다**(조사만이 아니라 `Analysis/` 하나로 두지 않는다 · 고칠 것이 계속 사는 곳은 사슬 문서이지 작업 문서 자리가 아니다). 분석 보고서는 이 작업의 1걸음 산물이라 같은 폴더에 둔다 — `type: analysis` 는 「재 보니 어떻더라」 의 박제 성격을 따랐다. 검사(`L4`)는 조용하다 |
| **짝** | 같은 때 `aas_worker_20261114_2`(040) · `_3`(050 + 010) · `_4`(030 + 000 진입 파일)이 다른 unit 을 분석한다 |
| **진척** | [work_task.md](work_task.md)<!--r129614106922--> · 분석 결과는 [analysis_report.md](analysis_report.md)<!--r362244234560--> · 결과 보고는 [walkthrough](walkthrough.md)<!--r166875593661--> |
| **작성자** | Claude (Opus 5.5) · 작업자 AI 세션 `aas-worker-20261114` |

---

## 1. 배경 · 목적

**사람의 원문**(조정자 전달 · 2026-11-14):
«(2) 앞의 c4 걷은후에도 셋 시범을 진행하고자 함. 예로 ai_agent_skills 의 SDD 문서과 skill doc-sdd 와 documentation_system 의 SDD 규정에 부합하게 작성 되었는지를 분석해서 수정하는 작업을 unit별 SDD로 나누어 여러개의 AI 작업자 session이 동시에 작업을 진행하게 해서 검증의 강도를 높이고자 함.»
«(2)셋 시범 — 대기열 등록 · 분석 먼저 두 걸음.»
«(1) 셋 시범 — 상한 4 · 사슬 층 승인 위임 · 작업자 4 띄움 · 표면 예비 모델 <Gemini Flash 3.8 effort High> · 끝나면 최종 평가.»

- **물음**: 감시 층 설계(진입 파일 + 조각 26 + 용어 + 변경이력)가 지금 규정에 맞나.
- **규정**(작업 원칙 WP-31 — 규칙을 먼저 읽었다): skill `doc-sdd`(`SKILL.md` 의 `doc-sdd §1` · `doc-sdd §3` · `doc-sdd §4` · `doc-sdd §7` · `doc-sdd §9` · `references/normative_round.md` · `placement.md`),
  체계 [체계 §4.4]<!--r426141148480--> · [SDD본문]<!--r210782629101--> · [SDD칸갈래]<!--r215725026362--> · [SDD미정]<!--r601549541654--> · [체계 §5.2]<!--r703342184161--> ~ [체계 §5.2.5]<!--r619387331328--> · [체계 §4.15]<!--r684398677296-->.
- **이 unit 의 처지**: 규범 확인 회차를 2026-11-11 에 닫았다(묶음 5 ~ 9 · 사람 «권고대로»).
  닫은 회차의 사람 판정은 뒤집지 않고([SDD칸갈래] «닫은 회차» 문단), 회차 뒤에 쓴 줄과 회차 때 이미 서 있던 규칙의 잔존 위반을 본다.

## 2. 방법

| 걸음 | 무엇 |
|---|---|
| 기계 | `check_docs.py` 전수 · 020 파일마다 `--file` — 020 에서 나온 지적은 `D25`(`DD-RM-72` · 이미 `Q-440`) 하나다 |
| 사람 눈(갈래 다섯) | 조각 26 을 다섯 갈래로 나눠 하위 agent 가 같은 점검표로 읽었다 — 하위층 문서 · 대기열 지칭 · «언제» 없는 현재 · 서술 · «미정» 꼴 · 주요 결정 · `DD-RM` 꼴 · 규범 세 칸과 `(추정)` · 결정 기록 없는 «하지 않는 것» · 머리글 · frontmatter · «확인할 자리» 이름 대조 |
| 직접 | 진입 파일 · 용어(`980`) · 변경이력(`CHANGELOG.md`) · `Traceability.md` §4.2 의 이 설계 행 |
| 검산 | 갈래 보고의 H 지적은 본문(필요하면 코드)을 직접 열어 확인했다 — 확인 기록은 보고서의 «검산» 절 |

## 3. 판정 갈래 — 등급

| 등급 | 뜻 |
|---|---|
| **H** | 규정이 명시해 막는 것으로 사슬 · 기계 · 읽는 사람을 오도한다 — 대기열로 미룸 · «미정» 꼴 결함 · 고친 버그를 사실로 적음 · «미정» 두 벌 |
| **M** | 규정 명시 위반이나 국소다 — «언제» 없는 현재 · 서술 잔존 · `(추정)` 누락 · `source:` 누락 |
| **L** | 꼴 · 정합 |
| **W** | **위임 기록 의존** — 근거가 «조정 쪽 결정 · 사람 위임(사람의 말이 아니다)» 뿐인데 확정 규범으로 적혔다. 규정 의견 1 이 풀릴 때까지 등급을 매기지 않는다 |

## 4. 변경 대상 — 2걸음에서 고칠 파일(조정자가 범위를 정한 뒤)

**지적이 있는 파일 전부다.** 조정자가 등급 · 행으로 범위를 좁히면 그 행이 든 파일만 남는다.

| 파일 | 지적(보고서 행 묶음) |
|---|---|
| `documents/SDD/020_SDD_rule_monitoring.md` | 진입 — 주요 결정 절 꼴 · 지도 두 벌 |
| `documents/SDD/020_SDD_rule_monitoring/010_categories.md` | B |
| `documents/SDD/020_SDD_rule_monitoring/020_overview.md` | A |
| `documents/SDD/020_SDD_rule_monitoring/031_hook_doc.md` | B |
| `documents/SDD/020_SDD_rule_monitoring/032_hook_answer.md` | A |
| `documents/SDD/020_SDD_rule_monitoring/033_hook_code.md` | C |
| `documents/SDD/020_SDD_rule_monitoring/034_hook_session.md` | A |
| `documents/SDD/020_SDD_rule_monitoring/035_hook_exec_guard.md` | A |
| `documents/SDD/020_SDD_rule_monitoring/040_relation.md` | C |
| `documents/SDD/020_SDD_rule_monitoring/050_thresholds.md` | D |
| `documents/SDD/020_SDD_rule_monitoring/060_helper.md` | A |
| `documents/SDD/020_SDD_rule_monitoring/090_tests.md` | B |
| `documents/SDD/020_SDD_rule_monitoring/100_chain.md` | D |
| `documents/SDD/020_SDD_rule_monitoring/110_eol.md` | B |
| `documents/SDD/020_SDD_rule_monitoring/130_tag_integrity.md` | E |
| `documents/SDD/020_SDD_rule_monitoring/140_path_integrity.md` | D |
| `documents/SDD/020_SDD_rule_monitoring/150_spec_repo_link.md` | D |
| `documents/SDD/020_SDD_rule_monitoring/160_skill_tag_layer.md` | E |
| `documents/SDD/020_SDD_rule_monitoring/170_spec_example.md` | E |
| `documents/SDD/020_SDD_rule_monitoring/180_harness_port.md` | D |
| `documents/SDD/020_SDD_rule_monitoring/190_doc_plain_ref.md` | E |
| `documents/SDD/020_SDD_rule_monitoring/200_source_plain_ref.md` | E |
| `documents/SDD/020_SDD_rule_monitoring/210_queue_number.md` | E |
| `documents/SDD/020_SDD_rule_monitoring/220_structural_words.md` | E |
| `documents/SDD/020_SDD_rule_monitoring/230_secret_grades.md` | E |
| `documents/SDD/020_SDD_rule_monitoring/250_number_ledger.md` | E |
| `documents/SDD/020_SDD_rule_monitoring/980_glossary.md` | 직접 · E — 빠진 낱말 · 조각 용어표를 모을 때 |
| `documents/SDD/020_SDD_rule_monitoring/CHANGELOG.md` | 직접 — 머리글 낡은 두 문장 · 2걸음의 변경 기록 |
| `documents/Analysis/code_map/020_rule_monitoring/<새 파일>_2026-11-NN.md` | **새로 만듦**(조건부) — 걷는 서술을 박제 지도로 보낼 때만 |
| `documents/Works/sdd_conformance_q439_020/` 의 네 문서 | 이 작업 문서 |

- **고치지 않는 것**: `240_code_map_refs.md`(지적 0) · 코드(`scripts/` · `hooks/`) — 이 시범은 문서 정합이다.
- **고칠 안만 적는 것**: `documents/Traceability.md` §4.2 의 `SR-72` 행(197행) — 공유 파일이라 들이기 몫이다.
- **`Decisions/` 에 새 ADR** 은 넣지 않는 것을 권한다 — 걷는 «버린 대안» 은 박제 지도 · 변경이력이 받는다(번호가 들지 않는다). 조정자가 ADR 로 정하면 번호 하나가 든다(아래 «필요한 번호» 절).

## 5. 필요한 번호 — 갈래와 개수만 적는다(고르지 않는다 · 조정자가 장부로 준다)

| 갈래 | 개수 | 조건 |
|---|---|---|
| 대기열 `Q-` | 0 | 규정 의견을 대기열로 올리면 의견마다 하나 — 조정자 판단 |
| `ADR` | 0 ~ 1 | 버린 대안을 `Decisions/` 로 보내기로 정할 때만 |
| Feature Phase(`spec_layer`) | 0 ~ 1 | 이 고침을 구현 층에도 남기기로 정할 때만 — 앞선 회차는 Works 로만 했다 |
| `DD-RM` | 0 | 새 설계 항목이 없다 |
| 절 닻(`gen_tags --mint` · 장부 밖) | 0 ~ 5 | «주요 결정» 절을 세우기로 정할 때 그 절 수만큼 |

## 6. 사슬 층 · 판

- **`SDD` 를 고친다** — 사슬 문서다. 이 시범에서 사람은 사슬 층 승인을 조정자에게 맡겼다 — 고친 뒤 조정자에게 올리고 멈춘다.
- **`SyRS` · `OCD` 는 고치지 않는다.**
- **판** — 올리지 않는다(예측). 규격도 검사기도 고치지 않는다 — 규정 의견은 고치지 않고 올린다.

## 변경이력

- **2026-11-14** — 처음 썼다 — 1걸음(분석) 계획 · 변경 대상 · 번호 갈래(Claude Opus 5.5).

## 용어 요약표

| 용어 | 쉬운 설명 |
|---|---|
| 셋 시범 | 작업자 넷이 서로 다른 unit 을 동시에 고치는 셋째 병렬 시범 |
| 분석 먼저 두 걸음 | 먼저 고치지 않고 보고서만 내고, 고칠 범위는 조정자가 정한 뒤 고친다 |
| 회차 뒤 · 잔존 | 규범 확인 회차(2026-11-11 닫음) 뒤에 쓴 줄 · 그 전부터 남은 위반 |
| 위임 기록 의존(W) | 사람의 말 없이 조정자 위임만 근거로 «확정» 으로 적힌 규범 줄 |
