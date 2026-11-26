---
type: work_plan
updated: 2026-11-26
status: closed
tag: t246522311060
---

# Q-525 Tag Peek 원본을 이 저장소 하나로 — aas 쪽 마무리 계획

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **승인** | 사람 «Q-527 들인 뒤 Q-525 열기» · 원본 «aas 만 원본(권고)» · 받는 길 «배포 스크립트(권고)» · 물음 1 «SDD 에 넣는다(권고)» · 물음 2 «다섯 다 진행(권고)»(2026-11-26 · 조정자 AI 세션이 전함) · 위임 없음 — 설계 멈춤은 사람이 승인한다 |
| **대기열** | [Q-525](../../Project_Task/completed_811_840/entry_2026-11-26_q525_tag_peek_single_source.md)<!--r210753246537--> 전체 |
| **변경 대상** | `documents/Works/tag_peek_single_source/work_plan.md` · `documents/Works/tag_peek_single_source/work_task.md` · `documents/Works/tag_peek_single_source/walkthrough.md` |
| **변경 대상** | `documents/SDD/050_SDD_tag_tool/160_tag_peek.md`([DD-TT-14]<!--r678006650716--> 배포 규범에 한 구절) · `documents/SDD/050_SDD_tag_tool.md`(`updated`) · `documents/SDD/050_SDD_tag_tool/CHANGELOG.md` |
| **변경 대상** | `skills/doc-adopt/SKILL.md`(새 장치 · pull 차례에 Obsidian 플러그인 배포 선택 줄 — 사람 «Q-525 에 넣기» 2026-11-26) · `skills/doc-coordinate/references/worker_names.md`(약자 표 한 행) · `documents/Guide/install.md`(§5 한 줄) · `documents/Implementation/tag_tool/tag_peek/feature_plan.md`(배경 한 문장 · 변경이력) |
| **들이기 단계에서 고칠 공유 파일** | `documents/Project_Task.md`(`Q-525` 칸 닫기 · «진행 중» 줄 지우기) · `documents/Project_Task/completed_811_840.md` · `documents/Project_Task/completed_811_840/` 완료 기록(815차) · 생성물(Tag 사전 · `Works/README.md` · 추적표) · `documents/.doc_provenance.json` |
| **고치지 않는 것** | `obsidian/tag-peek/DESIGN.md`(그때의 기록 — [DD-TT-14]<!--r678006650716--> 가 박제로 정했다) · `obsidian/tag-peek/versions.json` · `obsidian/tag-peek/main.js` · 요구(`SyRS` — [SR-234]<!--r238752481558--> · [SR-245]<!--r165113563100--> 는 배포 길을 약속하지 않는다) · 다른 저장소(docs_vault) |
| **사슬 항목** | 설계 [DD-TT-14]<!--r678006650716--> 배포 규범 한 구절 · 요구 · 운용 고침 없음 · 새 번호 없음(장부 필요 없음) |
| **판 올림 예측** | 안 올림 — 규격과 검사기를 고치지 않는다 |
| **검사 무게** | 가벼움 — 문서만 · `check_all` · 설계 조각 표면 검토 · `skills/` 를 고치므로 들이기 뒤 `sync_all` |
| **자리 판정** | `doc-place` 를 밟았다(2026-11-26 · 1 · 1-b · 2 · 3단계) — 한 작업의 산물(계획 · 진척 · 보고) · 이 작업으로 `Q-525` 가 끝난다(종료) · 작업 문서가 놓이는 자리는 여기 하나라 조율형이 아니다(설계 · 안내서 · Feature 계획서는 그 자리에서 고친다) · 검증 문서 아님 · 성격 섞임 없음 — 코드 · 설계 항목 신설이 없어 Phase 를 열지 않는다 |
| **진척** | [work_task.md](work_task.md)<!--r189446332501--> · 결과는 [walkthrough](walkthrough.md)<!--r349166190150--> |

**최종 업데이트:** 2026-11-26 · **작성자:** Claude (Opus 5.5) · 작업자 AI 세션 `aas_worker_20261125_4`(떼어 낸 작업 폴더 · 바탕 `02aa468e` · 판 `v8.325`)

---

## 1. 배경 · 목적

Tag Peek 의 원본이 두 저장소에 있었다 — 이 저장소 `obsidian/tag-peek/`(대기열 `Q-522` 가 들임)와 개인 보관함 저장소(docs_vault).
그래서 이 저장소 판을 보관함에 놓으면 그 저장소가 추적하는 파일을 덮어쓰고, 이 저장소 판이 바뀌면 그 저장소에 미커밋이 생기며, BRAT · clone 으로 받는 장치는 계속 옛 판을 받는다(대기열 칸의 «지금 깨지는 것»).

- 사람이 정했다(2026-11-26): 원본은 이 저장소 하나 · 다른 장치는 이 저장소를 받아 배포 스크립트로 깐다.
- docs_vault 쪽은 그 저장소의 작업자 AI 세션이 끝냈다 — 커밋 `04d6a18`(추적 끊음 · `.gitignore` · README 가 이 저장소를 가리킴).
- 이 계획은 aas 쪽 몫이다 — 결정을 설계에 남기고, 안내서가 받는 길을 말하게 하고, 대기열 칸을 닫는다.

## 2. 고칠 것

| # | 파일 | 요지 | 사슬 |
|:-:|---|---|:-:|
| 1 | `documents/SDD/050_SDD_tag_tool/160_tag_peek.md` | [DD-TT-14]<!--r678006650716--> 배포 규범 «… 이 plugin 은 짓지 않고 놓는다.» 뒤에 «원본은 이 저장소의 `obsidian/tag-peek/` 하나다 — 개인 보관함 저장소가 그 파일을 추적하거나 BRAT 같은 받기 도구로 나눠 주지 않고, 다른 장치도 이 배포 스크립트로 받는다.» · 왜 · 어기면 한 줄씩 | 설계 |
| 2 | `skills/doc-coordinate/references/worker_names.md` | 약자 표에 `docs_vault` → `vault`(사람 «vault») | — |
| 3 | `documents/Guide/install.md` | 안내서의 [install §5](../../Guide/install.md)<!--r397175342639--> 에 «다른 장치도 이 저장소를 받아 같은 스크립트로 놓는다» 한 줄 — docs_vault README 가 그 절을 가리킨다 | — |
| 4 | `documents/Implementation/tag_tool/tag_peek/feature_plan.md` | 배경에 «2026-11-26 대기열 `Q-525` 로 docs_vault 는 그 파일의 추적을 끊었다 — 원본은 이 저장소 하나다» · 옛 문장은 그때의 사실이라 둔다 | — |
| 6 | `skills/doc-adopt/SKILL.md` | 새 장치를 세우는 차례(1.1 절) 끝에 «(선택) Obsidian 플러그인 둘을 쓸 때» 배포 명령 · pull 차례(1.2 절)에 «플러그인을 쓰면 다시 놓는다» 한 줄 — 지금 그 skill · `install.ps1` · `sync_all.ps1` 어디에도 플러그인 배포가 없어, 그 차례대로 세운 장치에는 플러그인이 놓이지 않는다 · 명령 꼴은 안내서 절과 스크립트에 맞댄다(어긋나면 안내서가 정본) | — |
| 5 | `documents/Project_Task.md` · 완료 기록 815차 | 들이기에서 `Q-525` 칸을 닫는다 — 완료 기록 파일이 그 칸의 닻을 잇는다 | — |

## 3. 차례 · 멈춤

1. 계획 커밋(이 문서 셋 · «진행 중» 한 줄).
2. 설계 1 을 쓰고 표면 검토 → 멈춤 **«Q-525 설계 승인»**(사람 — 위임 없음).
3. 승인 뒤 2 ~ 4.
4. 들이기 — 5 · 생성물 · 신선도 · `check_all` · fast-forward · push · 원래 작업 폴더에서 `sync_all`. 판 올림 판정이 나오면 멈춘다.

## 4. 되돌리기

문서만 고친다 — 커밋을 되돌리면 된다. docs_vault 의 추적 끊음은 그 저장소의 커밋이라 이 계획이 되돌리지 않는다.

## 결과 (2026-11-26)

- 2 절의 여섯을 그대로 했다 — 설계 [DD-TT-14]<!--r678006650716--> 한 구절 · `doc-adopt` 배포 줄 · 약자 `vault` · 안내서 한 줄 · Feature 계획서 한 문장 · [완료 815차](../../Project_Task/completed_811_840/entry_2026-11-26_q525_tag_peek_single_source.md)<!--r210753246537--> · 판 그대로(`v8.325`).
- 계획과 달랐던 것: 계획 뒤에 `doc-adopt` 가 범위에 들었다(사람 «Q-525 에 넣기») — 까닭은 [결과 보고](walkthrough.md)<!--r349166190150--> 1 절.

## 변경이력

- **2026-11-26 (3차)** — 들이기 — «결과» 절 · `status: closed`(Claude Opus 5.5).

- **2026-11-26 (2차)** — 자리 판정(`doc-place`) · 범위 더함 `doc-adopt`(사람 «Q-525 에 넣기») (Claude Opus 5.5).

- **2026-11-26** — 최초 작성 — 사람의 답(물음 1 · 2)을 받은 계획(Claude Opus 5.5 · `aas_worker_20261125_4`).

## 용어 요약표

| 용어 | 쉬운 설명 |
|---|---|
| 원본 | 고치는 자리 — 배포본은 여기서 복사된다 |
| BRAT | 다른 저장소의 Obsidian plugin 을 받아 까는 도구 |
| docs_vault | 사람의 개인 보관함 저장소 — 이 저장소 밖 |
