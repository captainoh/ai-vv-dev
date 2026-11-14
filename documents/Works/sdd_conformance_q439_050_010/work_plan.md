---
type: work_plan
updated: 2026-11-14
status: closed
tag: t591592108381
---

# 셋 시범 Q-439 — `tag_tool` · `deploy` 설계의 규정 부합 — 계획

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **변경 대상** | 2걸음에서 고친 파일 — `documents/SDD/010_SDD_deploy.md` · `documents/SDD/010_SDD_deploy/030_deployer.md` · `documents/SDD/010_SDD_deploy/130_applicator.md` · `documents/SDD/010_SDD_deploy/140_exporter.md` · `documents/SDD/010_SDD_deploy/CHANGELOG.md` · `documents/SDD/050_SDD_tag_tool.md` · `documents/SDD/050_SDD_tag_tool/030_scope_modes.md` · `documents/SDD/050_SDD_tag_tool/070_notation.md` · `documents/SDD/050_SDD_tag_tool/100_anchor_alias.md` · `documents/SDD/050_SDD_tag_tool/110_external.md` · `documents/SDD/050_SDD_tag_tool/140_context.md` · `documents/SDD/050_SDD_tag_tool/CHANGELOG.md` · 이 폴더 — 줄마다의 어긋남 번호는 4 절 |
| **기준** | 규격 [체계 §4.4]<!--r426141148480--> · [SDD본문]<!--r210782629101--> · [SDD칸갈래]<!--r215725026362--> · [SDD미정]<!--r601549541654--> · [체계 §4.4.2]<!--r399211200371--> · skill `doc-sdd`(`SKILL.md` 와 `references/` 넷) — 규칙 판 `v8.299` |
| **분석 보고서** | [analysis.md](analysis.md)<!--r626164026375--> |
| **진척** | [work_task.md](work_task.md)<!--r307393441574--> |
| **대기열** | `Q-439` 의 일부 — 셋째 병렬 시범(SDD unit 별 규정 부합 · 분석 먼저 두 걸음) 가운데 unit 050 · 010 · 항목은 네 unit 이 다 들어간 뒤 마지막 묶음이 닫는다 |
| **조정** | 조정자 AI 세션(`local_957d82fd`)의 지시로 쓴다 — 지시와 결과는 진척의 «조정 기록» |
| **지금 상태** | **닫았다**(2026-11-14) — 분석 · 고침 · 들이기 · 완료 720차 · 결과는 [walkthrough](walkthrough.md)<!--r980311864617--> |

**최종 업데이트:** 2026-11-14 · **작성자:** Claude (Opus 5.5) — 작업자 AI 세션 `aas-worker-20261114-3`

---

## 1. 배경 · 목적

사람이 이 저장소의 설계 문서가 skill `doc-sdd` 와 문서 관리 체계의 설계 규정에 맞게 쓰였는지를
Unit 별로 나눠 작업자 넷이 함께 분석하고 고치게 했다 — 검증의 강도를 높이려는 것이다.
이 세션은 Unit 둘을 맡는다 — `050_SDD_tag_tool` 과 `010_SDD_deploy`.

**사람의 결정**(원문 · 조정자 AI 세션이 전했다).

| 원문 | 받은 물음의 요지 |
|---|---|
| «(2) 앞의 c4 걷은후에도 셋 시범을 진행하고자 함. …unit별 SDD로 나누어 여러개의 AI 작업자 session이 동시에 작업을 진행하게 해서 검증의 강도를 높이고자 함.» | 셋 시범을 할까 |
| «(2)셋 시범 — 대기열 등록 · 분석 먼저 두 걸음.» | 어떤 차례로 |
| «(1) 셋 시범 — 상한 4 · 사슬 층 승인 위임 · 작업자 4 띄움 · 표면 예비 모델 <Gemini Flash 3.8 effort High> · 끝나면 최종 평가.» | 상한 · 승인 · 표면 예비 |

**두 걸음**:

1. 분석 보고서(고치지 않음) — 이 계획의 범위다.
2. 조정자 AI 세션이 고칠 범위를 정한 뒤(사람의 위임) 고친다.

## 2. 범위

| 무엇 | 파일 |
|---|---|
| `tag_tool` 설계 | `documents/SDD/050_SDD_tag_tool.md` · `documents/SDD/050_SDD_tag_tool/` 아홉 파일(`CHANGELOG.md` 포함) |
| `deploy` 설계 | `documents/SDD/010_SDD_deploy.md` · `documents/SDD/010_SDD_deploy/` 네 파일(`CHANGELOG.md` 포함) |

**범위 밖 — 고칠 안만 적는다**: 진입 파일 `000_SDD_ai_agent_skills.md` · `Traceability.md` · glossary · Tag 사전은
작업자 `_4` 또는 들이기 몫이다. skill `doc-sdd` 와 체계 문서의 문장은 «규정 의견» 으로만 적는다.

## 3. 방법

1. 규정을 먼저 읽는다(작업 원칙 [WP-31]<!--r820985017936-->) — 체계 `041_chain.md` 의 SDD 절 전부 · `050_format.md` 의 `entrypoint` 와 폴더가 된 문서 · skill `doc-sdd` 의 `SKILL.md` 와 `placement` · `normative_round`.
2. 두 Unit 의 열여섯 파일을 다 읽는다 — 진입 파일 · 조각 · 변경이력.
3. 규정 조항마다 맞대고, 코드 · 시험 · 다른 설계 · `Traceability.md` 와 사실을 맞댄다(`git log` · 파일 존재 · `check_docs.py`).
4. **닫은 회차를 다시 열지 않는다**([SDD칸갈래]<!--r215725026362--> «닫은 회차» 문단) — 두 설계는 2026-11-06 규범 확인 회차(`Q-358` 묶음 1 · 3)를 지났다.
   회차가 판정한 문장은 «기록만» 으로 갈라 적고, 회차 «뒤» 에 들어온 문장과 회차가 다루지 않은 칸을 주로 본다.

## 4. 변경 대상 — 2걸음에서 고칠 파일

**조정자 AI 세션이 고칠 범위를 정하면 아래에서 고른다.** 줄마다 보고서의 어긋남 번호를 붙였다.

| 파일 | 어긋남 |
|---|---|
| `documents/SDD/010_SDD_deploy.md` | D01 · D02 · D03 · D04 · D05 · D06 |
| `documents/SDD/010_SDD_deploy/030_deployer.md` | D02 · D08 · D10 · D11 · D12 · D13 |
| `documents/SDD/010_SDD_deploy/130_applicator.md` | D01 · D07 · D08 · D09 · D11 · D14 · D15 |
| `documents/SDD/010_SDD_deploy/140_exporter.md` | D01 |
| `documents/SDD/010_SDD_deploy/CHANGELOG.md` | 고친 것의 이력 · D06(제목) |
| `documents/SDD/050_SDD_tag_tool.md` | T01 · T02 · T03 · T04 · T09 · T12 |
| `documents/SDD/050_SDD_tag_tool/030_scope_modes.md` | T10 |
| `documents/SDD/050_SDD_tag_tool/060_file_refs.md` | T08 |
| `documents/SDD/050_SDD_tag_tool/070_notation.md` | T03 · T12 |
| `documents/SDD/050_SDD_tag_tool/100_anchor_alias.md` | T06 · T08 |
| `documents/SDD/050_SDD_tag_tool/110_external.md` | T03 · T05 · T06 · T08 · T11 |
| `documents/SDD/050_SDD_tag_tool/140_context.md` | T07 · T08 |
| `documents/SDD/050_SDD_tag_tool/CHANGELOG.md` | 고친 것의 이력 |
| `documents/Works/sdd_conformance_q439_050_010/` 세 문서 · `walkthrough.md` | 진척 · 결과 |

**고치지 않는 파일**: `010_core.md` · `120_rollout.md` — 어긋남이 «기록만»(T13) 뿐이다.

**범위 밖이지만 고칠 안이 있는 파일**(들이기 또는 짝 작업자 몫 — 고치지 않는다):

| 파일 | 왜 |
|---|---|
| 이행 선언(`Traceability`) | D10 을 절 이동으로 고치면 `SR-10` 행의 «절» 칸이 바뀐다 |
| skill `doc-sdd` | 규정 의견 R2 · R6 · R9 — 짝 `_4`(030 skills) 몫이거나 규정 회차 몫 |
| 체계 사슬 문서 규정(`041_chain`) | 규정 의견 R1 · R3 · R4 · R5 · R7 · R8 — 규정 회차 몫 |

## 5. 번호 — 갈래와 개수(고르지 않는다)

2걸음의 범위에 따라 다르다. 보고서의 «고칠 안» 을 다 받으면 이만큼이다 — **번호는 조정자 AI 세션이 장부로 준다.**

| 갈래 | 개수 | 어디에 |
|---|---|---|
| 절 닻(Tag 번호 · `--mint`) | 최대 9 | D02 · T03 — 주요 결정 소제목 절(`deploy` 4 · `tag_tool` 2) · 전체 구조 절(Unit 마다 1) · D10 이식성 절 1 |
| 설계 항목 ID(`DD-TM-` · `DD-TT-`) | 0 | 가리켜지는 항목만 준다 — 새로 가리켜질 항목이 없다 |
| 요구(`SR-`) · 대기열(`Q-`) · Phase | 0 | 고칠 안에 없다. 규정 의견을 대기열로 올리면 그 수만큼 `Q-` 가 더 든다(조정자 판단) |

## 6. 되돌릴 근거

1걸음은 이 폴더의 새 문서 셋만 더한다 — 그 커밋 하나를 되돌리면 끝이다.

## 변경이력

- **2026-11-14 (2차)** — 닫았다 — 대기열 칸을 «Q-439 의 일부» 로 · 범위 밖 표를 경로 없이 이름으로(장부 겹침 판정에 안 들게) · 결과는 walkthrough(Claude Opus 5.5).

- **2026-11-14** — 새로 썼다 — 1걸음(분석) 계획 · 변경 대상 · 번호 갈래(Claude Opus 5.5).

## 용어 요약표

| 용어 | 쉬운 설명 |
|---|---|
| 셋 시범 | 작업자 AI 세션 넷이 Unit 을 나눠 같은 때 설계를 분석하고 고치는 셋째 병렬 시범(`Q-439`) |
| 두 걸음 | 분석 보고서(고치지 않음) → 고칠 범위를 정한 뒤 고침 |
| 닫은 회차 | 사람이 판정을 마친 규범 확인 회차 — 새 기준 때문에 다시 열지 않는다 |
| 늘 쓰는 칸 | 설계에 늘 있어야 하는 본문 칸 — 전체 구조 · 요소 표 · 주요 결정 |
| 장부 | 사슬 안 번호를 조정자 AI 세션이 발급하는 도구(`number_ledger.py`) |
