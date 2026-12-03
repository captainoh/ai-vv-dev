---
type: work_plan
updated: 2026-12-03
status: closed
tag: t662513111836
---

# 검토 화면(Chain Review) — 꾸민 꼴에서 연 편집기가 «파일 전체» 와 상관없이 바뀐 곳만 보이는 결함 `Q-552` — 계획

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **대기열** | `Q-552` — 예정 행 없이 바로 «진행 중» 으로 열었다(사람이 결함을 알리고 «고침 시작» · 조정자 전달) · 번호는 `gen_tags --next-queue`(병렬 가지가 아니다) · 사람의 원문은 1 절 |
| **변경 대상** | 계획 단계 — `documents/Works/chain_review_edit_render_whole_q552/work_plan.md` · `documents/Works/chain_review_edit_render_whole_q552/work_task.md` · `documents/Works/chain_review_edit_render_whole_q552/walkthrough.md` · `documents/Project_Task.md`(«진행 중» 한 줄) · 앞 묶음의 최종 평가 기록 `documents/Works/sweep_leftover_words_q545/work_task.md` · `documents/Works/changelog_section_h1_q549/work_task.md` · `documents/Works/chain_review_edit_inline_q547/work_task.md`.<br>작업 단계 — `documents/SDD/030_SDD_skills/0512_chain_review.md`(설계 [DD-SK-21]<!--r670836111717--> 규범 한 줄) · `documents/SDD/030_SDD_skills/CHANGELOG.md` · `obsidian/chain-review/src/engine/editdiff.ts`(판정 함수 하나) · `obsidian/chain-review/src/view.ts`(`drawEditor`) · `obsidian/chain-review/test/engine.test.ts` · `documents/Implementation/skills/doc_procedure/feature_task/phase_309.md`(새 Phase) · `documents/Implementation/skills/doc_procedure/feature_task.md`(생성물 색인) · `documents/Implementation/skills/doc_procedure/feature_plan.md`(`updated` · 변경이력 한 줄) |
| **들이기 단계에서 고칠 공유 파일** | `documents/Project_Task.md`(진행 행 · 닫기) · 완료 이력 새 항목과 색인 · Phase 색인 · `documents/Works/README.md`(생성물) · Tag 사전 두 벌 · 신선도 기준선 |
| **손대지 않는 것** | 요구 [SR-250]<!--r764920458037--> · [SR-217]<!--r437315466820-->(5 절) · 운용 [OC-0041]<!--r300445387112--> · 편집기 모듈 `editor.ts`(받는 값 `whole` 의 뜻이 그대로다) · 설정 칸(`main.ts`) · 화면 글 사전(새 글 없음) · 시험 계획(`Integration_Test/`) · 배포(`install/deploy_obsidian_plugin.ps1` 은 사람이 돌린다) · 다른 저장소 |
| **제공 · 필요** | 제공 — 엔진 함수 `editWhole`(이름은 작업 단계에서 정함 · `engine/editdiff.ts`) · 필요 — `editPlan` · `EDIT_CONTEXT`(`engine/editdiff.ts`) · `DiffEditor` 의 `whole`(`editor.ts`) |
| **필요한 번호** | Phase 1 — `skills/doc_procedure` 309(`gen_work_task_index --next`) · 요구 0 · 시나리오 0 · 설계 항목 0(`DD-SK-21` 을 고친다) · 시험 항목 0 · 대기열 1(`Q-552`) |
| **사슬 항목** | 고치는 것 — 설계 [DD-SK-21]<!--r670836111717--> 한 줄 · 신설 없음 |
| **사슬 층 · 멈출 자리** | 착수 → 멈춤 «설계»(`SDD` 0512 · 조정자 승인) → 실패 시험 → 고침 · 빌드 → 멈춤 «배포 앞»(사람이 놓고 화면 확인) → 들이기(조정자 «들이기 단계 시작» 뒤) |
| **판 올림 예측** | 안 올림 — 규격(`documentation_system/`)과 검사기를 고치지 않는다 · plugin 코드와 사슬 문서뿐이다(선례 `Q-547`) |
| **검사 무게** | 가벼움 — 사슬 문서 한 줄(`SDD`)의 표면 검토 · 화면 코드 한 자리 · 엔진 시험 하나 |
| **계획 점검 물음 둘** | 바꾸는 진입점 · 명령을 설명하는 안내서가 있나 — 없다, [install §5]<!--r397175342639--> 의 Chain Review 쓰임은 «파일 전체» 와 꾸민 꼴의 관계를 말하지 않는다 / 바꾸는 함수를 바꿔 끼우는(mock) 시험이 있나 — 없다, 화면(`view.ts`)은 엔진 시험이 닿지 않아 판정을 엔진 함수로 떼어 시험한다 |
| **승인** | 사슬 층은 조정자 AI 세션이 승인한다 — 사람의 위임 «aas 위임 다시 줌» · «사슬 승인 포함 (Recommended)»(2026-12-03 · 조정자 전달) |
| **성격** | 조율형 `Works`([체계 §4.8.8]<!--r135776853986-->) — 계획 · 경위는 이 폴더 · 설계와 화면 코드는 Feature `skills/doc_procedure` 의 Phase 하나(선례 [`Q-547`](../chain_review_edit_inline_q547/work_plan.md)<!--r621634649414--> → Phase 308) |
| **자리 판정** | `doc-place` 를 밟았다(2026-12-03) — 1단계 «한 작업의 산물» → 1-b단계 · 선례 `Q-547` 과 같은 갈래 — 이 결함의 계획과 경위는 끝나고(`Works/<issue>/`) 화면 코드와 설계는 계속 산다(`Implementation` Phase) · 작업 문서 자리가 둘이라 조율형 |
| **작업 폴더** | 떼어 낸 작업 폴더 `<data>\0.spec_worktrees\aas-worker-20261203-2` · 가지 `aas-worker-20261203-2` · 바탕 `ae0faee8`(`main` = `origin/main` 과 같은 커밋) · 병렬 가지가 아니다 |
| **진척** | [work_task.md](work_task.md)<!--r142461605357--> · 결과는 [walkthrough](walkthrough.md)<!--r250083448469--> |
| **작성** | 2026-12-03 · Claude Opus 5.5(작업자 AI 세션 · 떼어 낸 작업 폴더) |

---

## 1. 무엇을 바라나 [Q-552](../../Project_Task/completed_841_870/entry_2026-12-03_q552_chain_review_edit_render_whole.md)<!--r961470109709-->

**사람의 원문**(2026-12-03 · 조정자 AI 세션 창 · 조정자 전달):
«aas 의 chain reviewer 에서 변경탭 화면에서 직접 편집을 하면, 파일전체 보기 menu 설정가 관계 없이 파일의 일부분 수정된 부분만 보임.»
→ 조정자가 원인과 고칠 길을 올림 → 사람 «고침 시작».
**위임**: «aas 위임 다시 줌» · 범위 «사슬 승인 포함 (Recommended)».

## 2. 원인 — 코드를 따라감(2026-12-03 · 화면 재현은 안 함)

- 꾸민 꼴(렌더 보기)은 늘 파일 전체를 그린다 — 그래서 꾸민 꼴이 켜져 있으면 띠의 «파일 전체» 칸을 잠근다(`view.ts` 의 `lockWhole` · 설계 [DD-SK-18]<!--r633947974302--> «꾸민 꼴을 켜면 «파일 전체» 고르기는 쓰지 않는다»).
- 꾸민 꼴에서 블록을 누르면 그 문서만 날 글 편집기로 바뀐다([DD-SK-21]<!--r670836111717-->).
  그 편집기를 세우는 `drawEditor` 는 설정의 «파일 전체» 값만 넘기고 꾸민 꼴인지를 보지 않는다.
- 결과: «파일 전체» 가 꺼진 채 꾸민 꼴로 파일 전체를 보다가 블록을 누르면, 편집기가 `editPlan(…, EDIT_CONTEXT)` 로 바뀌지 않은 줄을 접어 바뀐 곳 둘레만 남는다 — 그리고 칸이 잠겨 사람이 켤 수도 없다.
  - 근거: `view.ts` `drawEditor` 의 `const whole = this.plugin.settings.wholeFile` · `editor.ts` `colour` 의 `editPlan(this.oldText, this.text(), this.whole ? null : EDIT_CONTEXT)` · 지금 설정 `rendered: true` · `wholeFile: false`(조정자가 docs_vault 의 plugin 설정에서 읽음).
  - 확신도: 높다 — 코드 두 자리를 직접 읽었다 · 화면 재현은 배포 뒤 사람이 한다.

## 3. 지켜야 할 것

- 꾸민 꼴이 파일 전체를 보이는 까닭(설계 [DD-SK-18]<!--r633947974302-->)은 그대로다 — 이 결함은 그 약속이 편집기로 넘어갈 때 끊긴 것이다.
- 원문 보기에서 연 편집기는 지금처럼 «파일 전체» 고르기를 따른다(설계 [DD-SK-21]<!--r670836111717--> 326행).

## 4. 안

- 편집기가 접을지는 «파일 전체 또는 꾸민 꼴» 로 정한다(`wholeFile || rendered`).
- 편집기를 다시 세우는 비교(`ed.whole !== whole`)도 같은 값을 쓴다 — 꾸민 꼴을 켜고 끌 때 편집기가 그 값으로 다시 선다(친 글은 그대로 옮긴다 · 지금 배치 바꿈과 같은 길).
- 판정을 엔진 함수 하나로 뗀다 — 화면(`view.ts`)은 엔진 시험이 닿지 않으므로 이 결함을 잡는 시험을 엔진에 둔다(설계 [DD-SK-21]<!--r670836111717--> «접을 구간은 엔진이 낸다» 와 같은 자리).
- 시험을 먼저 더해 실패를 보고(함수가 없다), 고친 뒤 통과를 본다.

## 5. 사슬 판정

- **요구**: 바뀌지 않는다 — [SR-250]<!--r764920458037--> 은 고쳐 저장하는 약속이고 접기를 말하지 않는다 · [SR-217]<!--r437315466820--> 은 보는 약속이고 «파일 전체» 와 꾸민 꼴의 관계는 설계가 정한다.
  - 근거: 두 요구의 본문(`gen_tags --context`) · skill [doc-syrs §0]<!--r457232371623--> 의 «약속인가 수단인가» — 접는지는 수단이다.
- **설계**: [DD-SK-21]<!--r670836111717--> 에 규범 한 줄 — 꾸민 꼴에서 연 편집기는 «파일 전체» 고르기와 상관없이 접지 않는다.
- **운용 · 시험 계획**: 바뀌지 않는다.

## 6. 판

안 올린다 — 규격과 검사기를 고치지 않는다(머리글 «판 올림 예측»).

## 7. 차례와 멈춤

1. 착수 — 이 계획서 · 진척 · walkthrough 골격 · «진행 중» 한 줄 · 앞 묶음 최종 평가 기록 세 곳.
2. 설계 — `SDD` 0512 [DD-SK-21]<!--r670836111717--> 한 줄 · 변경이력 · 표면 검토 직접 회차 → **멈춤 «설계»**(미커밋 · 조정자 승인).
3. 코드 — 엔진 시험 먼저(실패 확인) → 엔진 함수 · `drawEditor` → 엔진 시험 · 빌드 · 회귀 · Phase 309 → 커밋 → **멈춤 «배포 앞»**(빌드 md5 보고).
4. 화면 확인(사람 · [install §5]<!--r397175342639--> 의 길) → 들이기(조정자 «들이기 단계 시작» 뒤 · fast-forward · push).

## 8. 화면 확인 목록 (사람 · 배포 뒤)

1. «파일 전체» 끔 · 꾸민 꼴 켬 — 고칠 수 있는 문서에서 블록을 누르면 편집기에 파일 전체가 보이고 접힌 구간이 없다.
2. 같은 편집기에서 꾸민 꼴을 끄면 «파일 전체» 고르기를 따라 접힌다 · 친 글은 남는다.
3. 원문 보기에서 «파일 전체» 를 켜고 끄면 지금처럼 편집기가 따른다.

**결과(2026-12-03 · 작업자 AI 세션이 사람 지시로 배포 · 확인)**: 셋 다 통과 — 경위와 본 것은 [진척](work_task.md)<!--r142461605357--> 조정 기록.

닫았다(2026-12-03) — 완료 [842차](../../Project_Task/completed_841_870/entry_2026-12-03_q552_chain_review_edit_render_whole.md)<!--r961470109709--> · 판 그대로 · 계획대로 되지 않은 것은 [walkthrough](walkthrough.md)<!--r250083448469--> 1 절이 갖는다.

## 변경이력

- **2026-12-03 (3차)** — 닫았다 · 8 절에 완료 842차(Claude Opus 5.5).

- **2026-12-03 (2차)** — 8 절에 화면 확인 결과 한 줄(Claude Opus 5.5).

- **2026-12-03** — 착수 · 원인 · 안 · 사슬 판정(Claude Opus 5.5).

## 용어 요약표

| 용어 | 쉬운 설명 |
|---|---|
| 꾸민 꼴(렌더 보기) | 마크다운을 그려 보이는 변경 보기 — 늘 파일 전체를 보인다 |
| 접기 | 바뀌지 않은 긴 구간을 앞뒤 세 줄만 두고 감추는 것 |
| 조율형 `Works` | 계획 · 경위는 `Works/` 에, 계속 사는 코드 · 설계는 Feature Phase 에 두는 작업 |
| fast-forward | 앞선 가지의 커밋을 그대로 이어 붙여 합침 커밋 없이 넣는 합침 |
