---
type: work_plan
updated: 2026-11-14
status: draft
---

# 셋 시범 `Q-439` — unit 030 skills · 000 진입 파일의 SDD 규정 부합 — 계획

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **대기열** | `Q-439` — 셋 시범 · SDD unit 별 규정 부합 검토 · 분석 먼저 두 걸음 |
| **범위** | `documents/SDD/030_SDD_skills.md` · 진입 파일 `documents/SDD/000_SDD_ai_agent_skills.md` |
| **짝** | 같은 때 다른 작업자 AI 세션 셋 — 020 rule_monitoring · 040 documentation_system · 050 tag_tool + 010 deploy |
| **변경 대상** | `documents/SDD/030_SDD_skills.md` · `documents/SDD/000_SDD_ai_agent_skills.md` · `documents/Traceability.md`(§4.2 의 `030_SDD_skills` 행과 그 아래 노트 한 줄만 — 짝 묶음과 같은 파일이다 · 분석 보고서 §4) · `documents/glossary.md`(«묶음» 한 행 — 작업 단계에서 더함 · 조정자 허락) · **들이기 차례에서 `main` 을 합친 뒤 반영할 짝 묶음의 안**(조정자 AI 세션이 모아 보낸다): `documents/Traceability.md` 197행 `SR-72` 행(020) · 040 의 T1 ~ T3 · 050+010 의 `D10` · `000` 접점 · `documents/Works/sdd_conformance_q439_030_000/work_plan.md` · `documents/Works/sdd_conformance_q439_030_000/work_task.md` · `documents/Works/sdd_conformance_q439_030_000/analysis_report.md` · `documents/Works/sdd_conformance_q439_030_000/walkthrough.md` |
| **들이기 단계에서 고칠 공유 파일** | `documents/Works/README.md`(생성물) · `documents/Tag.md`(새 문서의 닻) · `documents/Project_Task.md` · 완료 이력과 새 완료 항목 · `documents/.doc_provenance.json`(신선도 기준선) |
| **필요한 번호** | 갈래와 개수만 적는다 — 번호는 조정자 AI 세션이 장부로 준다. 요구 · 시나리오 · 설계 항목 0 · Phase 0 · 대기열 0 ~ 2(규정 의견을 대기열로 넘길 때) · 완료 차수 1(들이기에서) |
| **성격** | `Works` — 설계 두 파일의 규정 부합 검토와 손질이라 Feature 가 없다. 자리 판정(`doc-place` · 2026-11-14): 앞선 규범 확인 회차 [`spec_repo_sdd_normative`](../spec_repo_sdd_normative/work_plan.md)<!--r356886782143--> 와 같은 꼴 — 되풀이되는 시험이 아니라 한 번의 일이다 |
| **진척** | [work_task.md](work_task.md) · 분석은 [analysis_report.md](analysis_report.md) · 결과는 [walkthrough](walkthrough.md) |
| **작성자** | Claude (Opus 5.5) · 작업자 AI 세션 `aas-worker-20261114-4` |

---

## 1. 배경 · 목적

사람의 원문(조정자 AI 세션 전달 · 2026-11-14):

- «(2) 앞의 c4 걷은후에도 셋 시범을 진행하고자 함. 예로 ai_agent_skills 의 SDD 문서과 skill doc-sdd 와 documentation_system 의 SDD 규정에 부합하게 작성 되었는지를 분석해서 수정하는 작업을 unit별 SDD로 나누어 여러개의 AI 작업자 session이 동시에 작업을 진행하게 해서 검증의 강도를 높이고자 함.»
- «(2)셋 시범 — 대기열 등록 · 분석 먼저 두 걸음.»
- «(1) 셋 시범 — 상한 4 · 사슬 층 승인 위임 · 작업자 4 띄움 · 표면 예비 모델 <Gemini Flash 3.8 effort High> · 끝나면 최종 평가.»

**목적** — 설계 `030` 과 진입 파일 `000` 이 규정에 맞게 쓰였는지 조항별로 가르고, 고칠 안을 낸다.
**사슬 층(SDD) 승인은 이 시범에서 조정자 AI 세션에게 위임됐다** — 사람에게 묻지 않고 조정자 AI 세션에게 보고한다.

## 2. 두 걸음

| 걸음 | 무엇 | 멈출 자리 |
|---|---|---|
| 1 | **분석** — 고치지 않는다. 분석 보고서 · 계획서 · 진척을 제 가지에 커밋한다 | 커밋하고 멈춰 조정자 AI 세션에게 보고 |
| 2 | 조정자 AI 세션이 고칠 범위를 정한 뒤 고친다 | 사슬 문서 멈춤 — 턴 끝 hook 의 표면 검토 · 조정자 AI 세션 검토 |

## 3. 잣대 — 무엇에 비춰 보나

작업 원칙 `WP-31` 대로 규칙을 먼저 읽었다 — 기존 설계는 본보기로 삼지 않는다.

- `doc-sdd` skill 본문 — 세 갈래 판정 · 골격 · 설계 항목 ID · 쓰지 않는 것 열하나 · 사람만 잡는 자리
- `doc-sdd` 곁 문서 `references/normative_round.md` — 규범 확인 회차의 차례와 맞대기
- 규격 [체계 §4.4]<!--r426141148480--> · [체계 §4.4.0]<!--r606469517216--> · [체계 §4.4.1]<!--r750361799249--> · [체계 §4.4.2]<!--r399211200371--> · [SDD본문]<!--r210782629101--> · [SDD칸갈래]<!--r215725026362--> · [SDD미정]<!--r601549541654-->
- 표기 [색원상태]<!--r136815639996--> · 작성예시 `templates.md` 의 «SDD_Top» · «SDD_sub»

**닫은 회차는 뒤집지 않는다** — `030` 은 2026-11-06(`Q-358` 묶음 2), `000` 은 2026-11-11(`Q-381` 묶음 10)에 사람이 표를 받았다.
그 회차에서 사람이 받은 판정(정한 것 · 미정)은 그대로 두고, 이번에 손댈 줄만 지금 기준을 따른다([SDD칸갈래]<!--r215725026362--> «닫은 회차» 문단).
오늘 묶음 `W19` · `W20` · `W21` 이 고친 `DD-SK-03` · `05` · `08` · `09` · `12` 의 사람 승인 문장은 뜻을 바꾸지 않는 쪽으로만 안을 낸다.

## 4. 금지선

- 원래 작업 폴더 · 공유 파일(대기열 · 진행 행 · Tag 사전 · 완료 이력 · 생성물 · 기준선 · `sync_all`)을 고치지 않는다
- `.ledger/` 에 쓰지 않는다 · 번호는 갈래와 개수만 적는다
- 계획 밖 파일을 고치게 되면 먼저 멈춘다 · 다른 저장소는 손대지 않는다
- 걸음 1 에서는 설계를 고치지 않는다

## 변경이력

- **2026-11-14** — 최초 작성(걸음 1 · 분석). Claude (Opus 5.5).

## 용어 요약표

| 용어 | 쉬운 설명 |
|---|---|
| 셋 시범 | 작업 단계를 여럿이 함께 여는 셋째 병렬 시범 — 이번에는 SDD unit 별로 넷이 나눠 본다 |
| 분석 먼저 두 걸음 | 걸음 1 은 고치지 않고 보고서만 · 걸음 2 에서 조정자 AI 세션이 정한 범위만 고친다 |
| 닫은 회차 | 사람이 표를 받아 끝낸 규범 확인 회차 — 그 판정은 새 기준으로 뒤집지 않는다 |
| 진입 파일 | 설계 계열의 첫 파일 `000_SDD_ai_agent_skills.md` — 어느 설계가 어느 Unit 을 받나를 안내한다 |
