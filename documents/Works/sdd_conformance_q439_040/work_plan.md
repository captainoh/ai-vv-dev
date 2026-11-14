---
type: work_plan
updated: 2026-11-14
status: closed
tag: t185504647265
---

# 문서 체계 설계(unit 040)의 SDD 규정 부합 — 분석과 고침(`Q-439` 셋째 시범) — 계획

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **대기열** | `Q-439` 의 일부 — 셋째 병렬 시범(SDD unit 별 규정 부합 · 분석 먼저 두 걸음) 가운데 unit 040 · 항목은 네 unit 이 다 들어간 뒤 마지막 묶음이 닫는다 |
| **변경 대상** | 2걸음에서 고칠 파일 — `documents/SDD/040_SDD_documentation_system.md` · `documents/SDD/040_SDD_documentation_system/030_traceability.md` · `documents/SDD/040_SDD_documentation_system/031_seed.md` · `documents/SDD/040_SDD_documentation_system/032_edition.md` · `documents/SDD/040_SDD_documentation_system/033_absorb.md` · `documents/SDD/040_SDD_documentation_system/034_generated.md` · `documents/SDD/040_SDD_documentation_system/035_secret_grades.md` · `documents/SDD/040_SDD_documentation_system/CHANGELOG.md` · 이 폴더의 작업 문서. 고칠 안만 적고 고치지 않는 공유 파일 — `documents/Traceability.md` §4.2(`T1` ~ `T3`) · `Tag.md`(닻 3 은 조정자 발급) |
| **진척** | [work_task.md](work_task.md)<!--r423033709931--> · 분석은 [analysis.md](analysis.md)<!--r835425127406--> |
| **성격** | 단독 — 이 저장소 안 · 사슬 층은 `SDD` 하나 |
| **작성** | 2026-11-14 · Claude Opus 5.5(`ai_agent_skills` 작업자 AI 세션 `aas-worker-20261114-2` · 떼어 낸 작업 폴더 · 바탕 `2101f961`) |

---

## 1. 배경·목적

사람이 셋째 병렬 시범으로 «`SDD` 문서가 skill `doc-sdd` 와 `documentation_system` 의 SDD 규정에 맞게 쓰였는지 unit 별로 나눠 분석하고 고친다» 를 정했다.
작업자 넷이 unit 을 나눠 맡고, 이 작업은 unit 040(문서 체계 설계)이다.
**분석 먼저 두 걸음이다** — (1) 분석 보고서를 쓰고 멈춘다 → (2) 조정자 AI 세션이 고칠 범위를 정한다(사람 위임) → 고친다.

## 2. 범위

| 포함 | 제외 |
|------|------|
| 진입 파일과 짝 폴더 조각 일곱 · 변경이력 | 규격(`documents/documentation_system/`) 자체 — 이 unit 이 «설계하는» 대상이라 의견만 적는다 |
| 이 unit 이 쓴 `Traceability.md` 행의 고칠 안 | 진입 파일 `000_SDD_ai_agent_skills.md` · Traceability · glossary · Tag 사전의 고침 — 작업자 `_4` 또는 들이기 몫 |
| 고칠 안이 꼴 · 자리 · 날짜 · 용어인 것 | «미정» 을 규범으로 풀기 · 새 «하지 않는 것» — 결정 기록이 생기지 않는다(분석 `O6`) |

## 3. 설계 판단

| 판단 | 대안 | 택한 이유 |
|------|------|-----------|
| 규정을 먼저 읽고 설계를 그 다음에 읽었다 | 설계 실물부터 | 작업 원칙 [WP-31]<!--r820985017936--> — 옛 예가 본보기가 된다 |
| 닫은 회차(2026-11-06)의 판정을 뒤집지 않고 꼴만 고칠 안을 썼다 | 규칙부터 다시 판정 | 규격 [SDD칸갈래]<!--r215725026362--> «닫은 회차» 문단 — 사람이 다시 열면 손대는 줄만 지금 기준 |
| 절 번호를 밀지 않는다 | 차례대로 다시 매김 | 코드가 평문으로 `SDD_DS §3.10` ~ `§3.18` 을 가리킨다 |

## 4. 영향 범위 (연관 코드)

| 대상 | 영향 | 조치 |
|------|------|------|
| `scripts/` · `hooks/` 의 `SDD_DS §N` 평문 | 절 번호를 안 바꾸므로 없다 | 2걸음에서 번호를 바꾸지 않았는지 grep 으로 다시 본다 |
| `Analysis/code_map/040_documentation_system/` | `F1` 이 서술 두 줄을 걷으면 그 지도가 갖는다 | 지도는 박제라 고치지 않는다 — 없으면 걷기만 한다 |
| 신선도 기준선 | 설계를 고치면 쌍이 짚힌다 | 공유 파일이라 들이기 몫 |

## 5. 검증 계획

| # | 항목 | 통과 기준 |
|---|------|-----------|
| V1 | 분석이 규정 조항을 근거로 든다 | 어긋남마다 규정 근거 · 고칠 안 · 확신도 |
| V2 | 2걸음 뒤 기계 검사 | `check_docs --file` 이 고친 파일 모두에서 새 지적 0 |
| V3 | 절 번호 불변 | 설계의 `## 3.N` 제목 목록이 2걸음 앞과 같다 |
| V4 | 표면 검토 | 턴 끝 hook — 지적이 있으면 그 줄만 다시 본다 |

## 6. 되돌리기

1걸음은 이 폴더의 신설뿐이라 폴더를 지우면 원복이다.
2걸음은 설계 파일의 커밋 하나로 묶어 그 커밋을 되돌린다.

## 변경이력

- **2026-11-14 (2차)** — 닫았다 — 결과는 walkthrough(Claude Opus 5.5).

- **2026-11-14** — 최초 작성 — 1걸음(분석)까지(Claude Opus 5.5).

## 용어 요약표

| 용어 | 쉬운 설명 |
|---|---|
| 셋째 시범 | SDD 를 unit 별로 나눠 작업자 넷이 동시에 분석 · 고치는 병렬 시범(`Q-439`) |
| 두 걸음 | 분석 보고서로 멈춘 뒤 고칠 범위를 받고 고치는 차례 |
| 닫은 회차 | 사람이 판정을 받고 끝낸 규범 확인 회차 — 이 unit 은 2026-11-06 |
| 공유 파일 | 여러 작업자가 함께 쓰는 파일 — 이 작업은 고칠 안만 적는다 |
