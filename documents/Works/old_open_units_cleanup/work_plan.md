---
type: work_plan
updated: 2026-11-27
status: closed
tag: t316937825893
---

# 옛 열린 단위 정리 — 닫히지 않고 남은 Phase 20 · Works 4 — 계획

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **대기열** | 없다 — 사람의 직접 요청(2026-11-27 · 조정자 전달 «대기열 후보 둘을 올리고, 지금 진행하고자 함.»)에서 연 일이다 · 출처는 [doc_work_enforcement 결과 보고 3 절](../doc_work_enforcement/walkthrough.md)<!--r292268971696-->의 후보 |
| **이 가지** | `aas-worker-20261127-3` — 바탕 `23386bfe`(= `origin/main` · 판 `v8.329`) · 물결 2 로 열림(2026-11-27 · 사람 «차례로(물결 2)») — 앞 묶음(`aas-worker-20261127-2`)이 들어간 뒤 새 `main` `14b6c259` 를 합쳤다(fast-forward) |
| **이 걸음** | 작업 단계 — 판정표(3 절)는 조정자가 승인했다(위임 «조정자에게 위임») · 착수 들이기부터 들이기 · push 까지 |
| **변경 대상** | 작업 단계에서 고칠 파일 — 권고(3 절)대로일 때다<br>**Phase 스무 개**(닫기 — `status` · `updated` · 닫음 한 줄 · 제목의 진행 표시)<br>`documents/Implementation/documentation_system/doc_rules/feature_task/phase_152.md` · `documents/Implementation/documentation_system/doc_rules/feature_task/phase_153.md` · `documents/Implementation/documentation_system/doc_rules/feature_task/phase_154.md` · `documents/Implementation/documentation_system/doc_rules/feature_task/phase_155.md` · `documents/Implementation/documentation_system/doc_rules/feature_task/phase_156.md`<br>`documents/Implementation/rule_monitoring/answer_checker/feature_task/phase_08.md`<br>`documents/Implementation/rule_monitoring/doc_checker/feature_task/phase_195.md` · `documents/Implementation/rule_monitoring/doc_checker/feature_task/phase_196.md` · `documents/Implementation/rule_monitoring/doc_checker/feature_task/phase_197.md` · `documents/Implementation/rule_monitoring/doc_checker/feature_task/phase_198.md` · `documents/Implementation/rule_monitoring/doc_checker/feature_task/phase_199.md` · `documents/Implementation/rule_monitoring/doc_checker/feature_task/phase_200.md` · `documents/Implementation/rule_monitoring/doc_checker/feature_task/phase_296.md`<br>`documents/Implementation/rule_monitoring/hooks/feature_task/phase_04.md` · `documents/Implementation/rule_monitoring/hooks/feature_task/phase_16.md` · `documents/Implementation/rule_monitoring/hooks/feature_task/phase_45.md` · `documents/Implementation/rule_monitoring/hooks/feature_task/phase_55.md`<br>`documents/Implementation/rule_monitoring/relation_checkers/feature_task/phase_51.md`<br>`documents/Implementation/skills/doc_procedure/feature_task/phase_182.md` · `documents/Implementation/skills/doc_procedure/feature_task/phase_183.md`<br>**Works 둘**(진척 · 보고의 `status` 만) `documents/Works/principles_template_compression/work_task.md` · `documents/Works/principles_template_compression/walkthrough.md` · `documents/Works/ref_marks_gap_and_stock/work_task.md`<br>**대기열** `documents/Project_Task.md`(«예정» 에 새 줄 둘 — 3 절 `answer_checker` Phase 08 · `hooks` Phase 55 · 번호는 장부로 조정자가 준다 · «진행 중» 한 줄은 착수 들이기로)<br>이 폴더의 작업 문서 셋 |
| **들이기 단계에서 고칠 공유 파일** | 완료 이력 새 항목과 구간 색인 · Phase 색인 여섯(`feature_task.md` — 생성물 · `doc_rules` · `answer_checker` · `doc_checker` · `hooks` · `relation_checkers` · `doc_procedure`) · `documents/Works/README.md`(생성물) · Tag 사전 두 벌 · 신선도 기준선 |
| **손대지 않는 것** | 사슬 문서(`SyRS` · `SDD` · 시험 계획) · 각 Feature 의 `feature_plan.md` 링크 줄(진행 표시가 없다 — 바꿀 것이 없다) · 박제된 완료 항목 · 결과 보고의 차수 어긋남(4 절) · `codex_subagent_visibility` · `public_release`(이미 대기열에 있다) · 원래 작업 폴더 · 다른 작업자의 대상(표면 검토 · `scripts/hooks`) |
| **제공 · 필요** | 제공 — 없다(코드 · 명령 · 낱말을 만들지 않는다) · 필요 — `scripts/gen_work_task_index.py`(Phase 색인 · `status` 를 읽는다) · `scripts/gen_works_index.py` 류 생성기(들이기 몫) |
| **필요한 번호** | 대기열 2 — 장부 `reserve` 로 받음: `Q-532`(`answer_checker` 08 의 (2)) · `Q-533`(`hooks` 55 의 재측정) · 요구 · 설계 항목 · 시험 · Phase 0 |
| **사슬 항목** | 없다 — 고치는 사슬 항목이 없다 · `answer_checker` Phase 08 의 남은 몫은 감시 설계 `050_thresholds.md` 의 «미정» 이 이미 «대기열» 로 갈라 둔 자리라 설계를 고치지 않는다 |
| **사슬 층 · 멈출 자리** | 사슬 층 없음 → 멈춤 «옛 단위 판정»(이 계획 단계 · 조정자 승인 — 사람의 답 «조정자에게 위임») → 작업 단계(상태 전환 · 예정 줄) → 들이기 전 보고 |
| **판 올림 예측** | 안 올림 — 규격 · 검사기를 고치지 않는다([판올림판정]<!--r822839541044-->) |
| **검사 무게** | 가볍다 — 문서 `status` 와 생성물뿐 · `check_all` 한 번 · 회귀 시험은 돌릴 코드 변경이 없다 |
| **승인** | 단위마다의 판정 «닫기 / 예정으로 옮기기 / 그대로» 는 조정자 AI 세션이 근거를 보고 승인한다(사람의 답 «조정자에게 위임») · 끝나면 최종 평가 목록으로 사람에게 올린다 |
| **자리 판정** | `doc-place` — 이 정리는 끝나는 일이다(`Works/<issue>/`) · 닫히는 Phase 는 각 Feature 의 것이라 자기 자리에서 고친다 · 새 Phase 를 열지 않는다(코드 · 규범을 바꾸지 않는 상태 정리) |
| **진척** | [work_task.md](work_task.md)<!--r779014965718--> · 결과는 [walkthrough](walkthrough.md)<!--r480113301095--> |
| **작성** | 2026-11-27 · Claude Opus 5.5(작업자 AI 세션 `aas-worker-20261127-3`) |

---

## 1. 배경 · 목적

[doc_work_enforcement 결과 보고 3 절](../doc_work_enforcement/walkthrough.md)<!--r292268971696-->이 «닫히지 않은 채 오래 남은 단위» 를 대기열 후보로 남겼다.
새 `검사 W16` 은 이번 변경만 보므로 이것들을 묻지 않는다 — 일부러 그렇게 했다(경보량).
남겨 두면 Phase 색인에 진행 중(🟡)으로 보여 «지금 무엇이 열려 있나» 를 흐린다.

**사람의 원문**(2026-11-27 · 조정자 AI 세션 전달): «대기열 후보 둘을 올리고, 지금 진행하고자 함.»
진행 방식의 답 «저장소마다 동시에» · 판정의 답 «조정자에게 위임».

## 2. 스냅샷 다시 재기 (2026-11-27 · `23386bfe`)

`status` 가 `closed` · `skeleton` 이 아닌 `phase` 와 Works 를 `rglob` 으로 다시 셌다.

| 갈래 | 원 스냅샷 | 다시 잰 값 | 같나 |
|---|---|---|---|
| Phase | 20 | 20 — 모두 `draft` | 같다 |
| Works | 4 | 4 — 계획서 `draft` 둘 + 계획서는 닫혔고 진척 · 보고가 덜 닫힌 둘 | 같다 |

- 원 스냅샷은 Works 를 «폴더 안 문서 하나라도 닫히지 않음» 으로 셌다 — 계획서만 세면 둘이다.
  - 확신도: 높음 — 두 셈을 모두 돌려 맞댔다.

## 3. 판정표 (권고 — 2026-11-27 조정자가 그대로 승인)

**한 줄 요약** — 닫기 20 · 예정으로 옮긴 뒤 닫기 2 · 그대로 2.
사슬 문서를 고쳐야 하는 단위는 없다.

### 3.1 Phase — 할 일이 그 Phase 안에서 끝났고 `status` 만 남았다 (18)

공통 근거: 본문이 과거형으로 «했다» 고 적고, 일을 한 커밋이 곧 그 Phase 를 쓴 커밋이다.
같은 조율 Works 의 형제 Phase 는 이미 `closed` 다 — 닫는 걸음만 빠졌다.

| 단위 | 하려던 것 · 근거 요지 | 권고 | 확신도 |
|---|---|---|---|
| `doc_rules` 152 | ADR 둘(`DS-0028` · `0029`) — `773f171d` · Works `entrypoint_declaration` 닫힘(완료 444) | 닫기 | 높음 |
| `doc_rules` 153 | `entrypoint` 필드 · 번호 접두(`v8.181` · `v8.182`) — `e04e2723` | 닫기 | 높음 |
| `doc_rules` 154 | 규격에서 `sdd_top` 회수(`v8.184`) — `8c8c31f0` | 닫기 | 높음 |
| `doc_rules` 155 | 낱말 `SDD_Top` 과 파일명 가르기(`v8.185`) — `e8f47b9a` · 완료 445 | 닫기 | 높음 |
| `doc_rules` 156 | 개명 마무리(`v8.186`) — `5c05bbb7` · 완료 항목 있음 | 닫기 | 높음 |
| `doc_checker` 195 | 진입점 판정을 선언으로 — `6814e881` · 도우미 셋이 코드에 있다 | 닫기 | 높음 |
| `doc_checker` 196 | 검사 `D38` ~ `D40`(`v8.183`) — `54285ca8` | 닫기 | 높음 |
| `doc_checker` 197 | 코드에서 `type: sdd_top` 회수 — `8c8c31f0` · 남은 것은 «걷었다» 주석뿐 | 닫기 | 높음 |
| `doc_checker` 198 | 개명이 멈춘 자리(계약 경로) — `bc1faff2`(제목이 다른 커밋) · 옛 경로 0건 | 닫기 | 높음 |
| `doc_checker` 199 | `SyRS` 경로 박은 검사 넷을 선언 조회로 — `9dcc5e4d` | 닫기 | 높음 |
| `doc_checker` 200 | `SDD/sub/` 회수 — `c1cb801f`(제목 «Phase 199») · 그 폴더 없음 | 닫기 | 높음 |
| `doc_checker` 296 | `OCD` 진입 파일 + 조각 읽기 — `404b83e6` · Works `ocd_split` 닫힘(완료 757) · 머리 «상태» 행도 고친다 | 닫기 | 높음 |
| `hooks` 04 | `hook H3` · `H4` 실발화 — 뒤 Phase 28 · 30 · 33 · 42 · 75 가 발화를 기록 | 닫기 | 높음 |
| `hooks` 16 | `hook H5` Stop 등재 — `ddb8b2f0` · `hooks/hooks.json` 에 있다 · 재측정은 Phase 19 | 닫기 | 높음 |
| `hooks` 45 | `hook H2` 신설 환기 — Phase 48 이 «45 가 남긴 실전 확인» 을 닫았다(`3e7c53fd`) | 닫기 | 높음 |
| `relation_checkers` 51 | 요구 `SR-30` 침묵을 빨간 시험으로 — 나머지는 Phase 52(`c855f5b9`) | 닫기 | 높음 |
| `doc_procedure` 182 | 진입점 선언을 skill 셋에 — `e04e2723` · 반영이 실재 | 닫기 | 높음 |
| `doc_procedure` 183 | `D38` ~ `D40` 을 `doc-verify` 에 — `54285ca8` | 닫기 | 높음 |

- 커밋 제목이 내용과 어긋난 것 둘(`bc1faff2` → 198 · `c1cb801f` → 200) — 닫음 줄에는 해시와 Works 진척을 함께 적는다.

### 3.2 Phase — 남은 몫 하나가 살아 있다 (2)

| 단위 | 근거 요지 | 권고 | 확신도 |
|---|---|---|---|
| `answer_checker` 08 | 남은 것 셋 중 (1) Stop hook 은 `hooks` Phase 16 이 걸었다 · (3) `session_handoff/` 사각지대는 본문이 2026-09-03 해소라 적는다 · **(2) 임계값 조이기만 산다** — 감시 설계 `050_thresholds.md` 가 «조이는 때 — 미정 … 갈림: 의도라면 조이는 때(트리거)를 정한다(대기열)» 로 적는다 · 예정에 맞는 줄 없음 | **예정으로 옮기기** — (2) 를 새 예정 줄로 낸 뒤 Phase 를 닫는다 · 설계는 고치지 않는다 | 높음 |
| `hooks` 55 | `hook H7` 신설까지 끝 · 남은 칸 «적용 후 재측정» 하나 — 측정은 `--log` 가 필요한데 꺼져 있다(Phase 67) · `Analysis/skill_follow_through_measurement.md` 는 전후 비교를 하지 않았다 · 예정에 맞는 줄 없음 | **예정으로 옮기기** — «`hook H7` 적용 전후 이행률 비교(기준 12.7% · 38.5%)» · 가치가 낮다고 보면 닫기만 | 중간 — 목적이 아직 사는지가 판단이다 |

### 3.3 Works (4)

| 단위 | 근거 요지 | 권고 | 확신도 |
|---|---|---|---|
| `principles_template_compression` | 끝났다(`1ceffc19` · `bb38b8ab`) · 완료 541 · 계획서 `closed` · 진척 · 보고만 `reviewed` — `reviewed` 는 작성 진행도라 종료가 아니다([체계 §5.2.1]<!--r497268568364--> · `doc-work §2.4`) | **닫기** — 진척 · 보고를 `closed` 로 | 높음 |
| `ref_marks_gap_and_stock` | 끝났다(닫기 `c26ae604`) · 완료 항목 있음 · 계획서 · 보고 `closed` · 진척만 `draft`(본문은 «완료 — 508차») | **닫기** — 진척을 `closed` 로 | 높음 |
| `codex_subagent_visibility` | 남은 것은 사람이 Codex 세션에서 한 번 확인하는 것 · 이미 예정 `Q-12` 에 있다(`9cab29dd` 가 되돌렸다) | **그대로** | 높음 |
| `public_release` | 남은 것은 되돌릴 수 없는 공개 전환(사람 판정) · 이미 예정 `Q-375` 에 있다(`5af402f7`) | **그대로** | 높음 |

## 4. 설계 판단

| 판단 | 대안 | 택한 이유 |
|---|---|---|
| 닫을 때 Phase 본문에 «닫음(날짜) — 근거» 한 줄을 넣는다 | `status` 만 바꾼다 | 몇 달 뒤 닫힌 Phase 를 읽는 사람이 «왜 지금 닫혔나» 를 알 수 있다 |
| 새 Phase 를 열지 않는다 | 정리용 Phase 를 Feature 마다 연다 | 코드 · 규범을 바꾸지 않는 상태 정리다 — 경위는 이 Works 가 갖는다 |
| `feature_plan.md` 의 링크 줄은 두다 | 링크 글을 고친다 | 진행 표시가 없어 바꿀 것이 없다 |
| 결과 보고의 차수 어긋남(`ref_marks` 진척 «508차» · 완료 제목 «509차»)은 두다 | 맞춘다 | 둘 다 박제다 — 그때의 사실을 고치지 않는다 |
| `hooks` 55 는 조정자가 «닫기만» 을 고를 수 있게 둔다 | 예정으로 고정 | 재측정의 가치는 판단이다(확신도 중간) |

## 5. 검증 계획

| # | 항목 | 통과 기준 |
|---|---|---|
| V1 | 스냅샷 다시 재기 | 정리 뒤 같은 셈에서 Phase 0 · Works 2(`Q-12` · `Q-375` 몫) |
| V2 | 색인 | `gen_work_task_index.py --check` 가 조용하다 · 닫은 Phase 가 🟢 |
| V3 | 문서 검사 | `check_all.py` 통과 · 경고가 늘지 않는다 |
| V4 | 사슬 무변경 | `git diff --stat` 에 `SyRS` · `SDD` · `Integration_Test` 가 없다 |

## 6. 되돌리기

상태 전환과 예정 줄뿐이다 — 그 커밋을 되돌리면 원상이다.

## 7. 결과

판정표대로 들어갔다 — 닫기 20 · 예정으로 옮긴 뒤 닫기 2([Q-532]<!--r310563285717--> · [Q-533]<!--r165007215564-->) · 그대로 2 · 완료 829차.
판은 `v8.329` 그대로다 — 규격 · 검사기를 고치지 않았다([판올림기각]<!--r270071254259-->).
사슬 문서는 고치지 않았다.
계획대로 안 된 것은 [결과 보고](walkthrough.md)<!--r480113301095--> 가 갖는다.

## 변경이력

- **2026-11-27 (2차)** — 7 절 결과 · 닫음 · 판 «안 올림» 의 까닭(Claude Opus 5.5).

- **2026-11-27** — 최초 작성(계획 단계 · 커밋 전 · Claude Opus 5.5).

## 용어 요약표

| 용어 | 쉬운 설명 |
|---|---|
| 옛 열린 단위 | 일은 끝났거나 멈췄는데 `status` 가 닫히지 않아 진행 중으로 보이는 Phase · Works |
| 스냅샷 | 그날 센 값 — 이후 고치지 않는다 |
| 예정으로 옮기기 | 남은 몫을 `Project_Task.md` «예정» 줄로 내고 원 단위는 닫는 것 |
| 착수 들이기 | 병렬 묶음이 «진행 중» 한 줄을 원래 작업 폴더에 먼저 넣는 커밋 |
