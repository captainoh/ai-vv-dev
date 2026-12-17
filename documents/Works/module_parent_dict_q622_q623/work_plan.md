---
type: work_plan
updated: 2026-12-17
status: closed
tag: t332483123270
---

# 흡수한 module 만 루트로 돌릴 때 맨 위 루트의 번호와 사전을 잃지 않게 한다 `Q-622` · `Q-623` — 계획

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **대기열** | `Q-622` · `Q-623` — 착수 때 «예정» 행을 지우고 닻을 이 문서 1 · 2 절 제목으로 옮겼다 · 행 전문은 커밋 `d1a762b06` 의 `documents/Project_Task.md` 63 · 64행이 갖는다 · 마감에서 `Q-624` 는 닫지 않았다 — 판정의 «일부»(이 작업으로 안 풀림)만 그 행에 더하고 열어 두었다(구현하지 않는다) |
| **이 가지** | `aas-worker-20261217` — 착수 들이기 뒤 바탕 `82961ad01`(= 원래 작업 폴더 `main` = `origin/main` · 2026-12-17) |
| **이 걸음** | 작업 — 코드 · 단위 시험 · `Phase 66` · `Phase 336` · 다음 멈춤 «Q-622·623 구현 멈춤»(가지에만 커밋 · push 없음) · 계획은 2026-12-17 승인(물음 1 (나) · 물음 2 (가) · 물음 3 (가) · 물음 5 `SDD` 만) · `SDD` 층도 같은 날 승인 — [진척](work_task.md)<!--r706152170198--> 최종 평가 목록 1 · 2행 |
| **승인** | 멈춤 승인은 조정자 AI 세션이 한다(맡긴 범위) — 사람의 원문(2026-12-17 · 조정자 전달) «Q-621~Q-623 결정권한 위임(사슬 승인 포함).» · `Q-624` 는 위임 밖 — 닫을지는 사람이 정한다 |
| **변경 대상** | 작업 단계에서 고칠 파일 — 권고(물음 1 (나) · 물음 2 (가) · 물음 3 (가))대로일 때다. 안마다의 목록은 6 절<br>`scripts/gen_tags.py`(`workspace_dicts` · `_relink` · `sync_refs` · `main` 의 죽은 열쇠 갈래) · `scripts/check_docs.py`(`_worktree_layout` 만 — 물음 1 (나)) · `scripts/messages/ko.json` · `scripts/messages/en.json`(새 알림 낱말) · `tests/test_worktree_workspace.py` · `tests/test_gen_tags.py` · `documents/SDD/050_SDD_tag_tool/110_external.md`([SDD_tag_tool §11.5]<!--r877519856652--> · [SDD_tag_tool §11.12]<!--r952962551694--> · [SDD_tag_tool §11.13]<!--r311048614776-->) · `documents/SDD/050_SDD_tag_tool/060_file_refs.md`(«갱신도 같은 형제를 본다» 문단) · `documents/SDD/050_SDD_tag_tool/CHANGELOG.md` · `documents/Implementation/tag_tool/gen_tags/feature_task/`(새 Phase 파일 · 번호는 장부) · `documents/Implementation/tag_tool/gen_tags/feature_plan.md`(날짜) · `documents/Implementation/rule_monitoring/doc_checker/feature_task/`(새 Phase 파일 — 물음 1 (나) · 번호는 장부) · `documents/Implementation/rule_monitoring/doc_checker/feature_plan.md`(날짜 — 물음 1 (나))<br>계획 단계 — `documents/Works/module_parent_dict_q622_q623/work_plan.md` · `documents/Works/module_parent_dict_q622_q623/work_task.md` · `documents/Works/module_parent_dict_q622_q623/walkthrough.md` · `documents/Project_Task.md`(«진행 중» 한 줄 · «예정» 의 `Q-622` · `Q-623` 행 지움 — 착수 들이기에서 끝남) |
| **들이기 단계에서 고칠 공유 파일** | `documents/Project_Task.md`(진행 줄 지움 · `Q-624` 칸 — 사람의 판정을 따른다 · 대기열 새 행 — 물음 1 (가)를 고를 때만) · 완료 이력 새 항목과 색인 · Phase 색인 · `documents/Works/README.md` · Tag 사전 두 벌 · 신선도 기준선 · 판 올림 파일(체계 변경이력 · 이행표 · `.doccheck.json` 판 값) · `documents/Analysis/metrics.md` 의 «미정» 목록(생성물) |
| **손대지 않는 것** | `triangle_game` · `supabase2` · `firebase_proj`(읽기만 — 실측은 저장소 밖 scratch clone) · `scripts/check_docs.py` 의 `W4` 쪽과 `SDD/020_SDD_rule_monitoring`(묶음 나 몫) · `hooks/harness.py` 의 `original_folder`(물음이 다르다 — 그 함수의 주석) · 대기열 `Q-624` 의 구현 |
| **제공 · 필요** | 제공 — 알림 낱말 `gen_tags.unrelinked`(가칭 · 아직 없다) · `_relink` 의 새 인자(가칭 `by_outside` · 아직 없다) · 필요 — `gen_tags.resolve_one` · `gen_tags.read_external` · `gen_tags.dict_rows` · `gen_tags.spec_dict` · `check_docs.same_repo_trees` · `check_docs.workspace_of` · `check_docs.resolved` |
| **필요한 번호** | Phase 2(Feature `tag_tool/gen_tags` 하나 · Feature `rule_monitoring/doc_checker` 하나 — 물음 1 (나)일 때 · (가)면 1) · 대기열 0(물음 1 (가)면 1) · 요구 0 · 설계 항목 0 · 시험 0 |
| **사슬 항목** | 고침 — 설계 [DD-TT-09]<!--r672172461866--> 안의 [SDD_tag_tool §11.5]<!--r877519856652--> · [SDD_tag_tool §11.12]<!--r952962551694--> · [SDD_tag_tool §11.13]<!--r311048614776--> 문장 · 그대로 — 요구 [SR-88]<!--r621344577922--> · [SR-90]<!--r285873312318--> · [SR-131]<!--r504035265959--> · [SR-197]<!--r828456343667--> |
| **사슬 층 · 멈출 자리** | (`OCD` · `SyRS` — 열지 않는다 · 근거 7 절) → 멈춤 «Q-622·623 SDD 멈춤» → (시험 계획 — 열지 않는다 · 근거 7 절) → 코드 · 단위 시험 · Phase → 들이기 전 보고 |
| **판 올림 예측** | 올린다 · 이행 없음 — 따르는 저장소에서 `gen_tags --check` 의 결과와 `검사 D37` 수가 달라진다 · 근거 8 절 · 번호는 들이기 차례(나 → 가)를 따른다 |
| **검사 무게** | 보통 — 검사기 · 생성기를 고치므로 회귀 시험(13단계)이 돈다 · 표면 검토는 멈춤 중(`.doccheck.json` · 2027-01-10 까지) |
| **성격** | 조율형 `Works` — 계획 단계는 이 폴더 · 작업 단계에서 설계 한 층과 Feature 두 곳(`tag_tool/gen_tags` · `rule_monitoring/doc_checker`)에 Phase 하나씩 |
| **자리 판정** | `doc-place` 1-b단계 — 병렬 묶음의 계획 단계는 `Works/<issue>/` · 고치는 생성기 · 검사기는 계속 사는 Feature 라 Phase 는 `Implementation/` 쪽 |
| **진척** | [work_task.md](work_task.md)<!--r706152170198--> · 결과는 [walkthrough](walkthrough.md)<!--r429603065833--> |
| **작성** | 2026-12-17 · Claude Opus 5.5(작업자 AI 세션 · 떼어 낸 작업 폴더 · 묶음 가) |

---

## 1. 대기열 `Q-622` — 무엇을 바라나

흡수한 module 만 루트로 돌릴 때 맨 위 루트의 번호를 «죽은 열쇠» 로 판정하지 않게 한다.
`gen_tags._relink` 가 경로 붙은 파일 열쇠를 이 루트와 형제 루트에서만 찾아, 못 찾으면 «사전에서 못 찾았다 · 죽은 열쇠» 로 센다.
설계 `SDD_tag_tool` 의 `110_external.md` 는 «module 만 루트로 돌리면 (3) 캐시로 내려간다» 고 적어 어긋난다.

대기열 방안: 캐시 · 규격 층에서 풀리는 번호는 «죽음» 이 아니라 «경로를 못 고침» 으로 낮춘다.
비교와 권고는 4 절 물음 2 · 3 이 갖는다.

## 2. 대기열 `Q-623` — 무엇을 바라나

같은 저장소 worktree 를 사전에서 뺄 때 흡수한 module 이 품은 맨 위 루트의 사전까지 빼지 않게 한다.
`gen_tags.workspace_dicts` 가 `same_repo_trees` 로 같은 저장소의 다른 worktree 를 빼는데, module 만 루트로 돌리면 맨 위 루트도 «같은 git 트리» 라 함께 빠진다.

대기열 방안: 같은 git 트리의 상위 문서 루트(내 루트를 품은 것)는 제외에서 뺀다.
비교와 권고는 4 절 물음 1 이 갖는다.

## 3. 지금 어떻게 되어 있나 (2026-12-17 잼)

**두 대기열 행의 원인 판단(«추정») 은 실측으로 맞았다. 두 구멍은 서로 다른 자리에 있어 따로 고쳐야 한다.**

실측 자리와 조건:
- 대상 — `triangle_game` 을 저장소 밖 scratch 폴더에 clone 했다(`main2` · `b7e874af`). 원본 `triangle_game` 은 읽기만 했고 미커밋 0 이다.
- 도구 — 이 가지 바탕 `d1a762b06` 의 `scripts/`. 시험 고침은 scratch 사본에만 넣었다.
- 재는 함수를 직접 부르는 작은 스크립트(`workspace_of` · `same_repo_trees` · `workspace_dicts` · `external_entries`)와 `gen_tags` · `check_docs` 명령을 썼다.

### 3.1 `Q-623` — 퇴행이다

| 실행 | backend 루트에서 모은 사전 | 밖 캐시 | backend `검사 D37` |
|---|---|---|---|
| 커밋 `f777c7370` 직전의 `scripts/` | 3벌(맨 위 · backend · hosting) | 2022건 | (재지 않음) |
| 지금 `d1a762b06` | 없음(`[]`) | 0건 | 119건(+119) |
| 시험 고침 — 조상은 빼지 않는다 | 3벌 | 2022건 | 0 |

- 해석: 2026-12-01 의 커밋 `f777c7370`(`Q-373`)이 «같은 저장소의 다른 worktree» 를 사전에서 뺄 때, module 루트에서는 그 집합에 맨 위 루트(내 루트의 조상)가 들어간다. 그래서 맨 위 사전과 형제 module 사전까지 함께 빠진다.
  근거: `scripts/gen_tags.py:432` 의 `others = [t for t in same_repo_trees(root) if t != mine]` 와 439행의 `t in p.parents` · 위 표의 세 실행 · 원본 `triangle_game` 에서도 backend · hosting 이 `[]` 다.
- hosting 도 같다(지금 `[]` · 시험 고침 2106건).
- 원래 폴더의 module 루트는 작업공간이 맨 위 루트다(`workspace_of` = `triangle_game`). 그래서 다른 저장소의 사전은 본디 그 실행에서 모으지 않는다 — 이번 일의 범위가 아니다.

**남는 구멍 — module 루트가 «떼어 낸 worktree» 안에 있을 때**

| 실행(scratch clone 에 `git worktree add`) | backend 의 작업공간 | 모은 사전 | 밖 캐시 |
|---|---|---|---|
| 지금 | 원래 폴더의 부모 | `[]` | 0건 |
| 시험 고침 «조상은 빼지 않는다» 만 | 원래 폴더의 부모 | `[]` | 0건 |
| 위 + `gen_tags` 안에서 품은 문서 루트를 따로 더함 | 원래 폴더의 부모 | 3벌 | 0건 |
| 위 한 줄 + `_worktree_layout` 이 module 루트에는 딸린 worktree 규칙을 쓰지 않음 | 그 worktree 의 맨 위 | 3벌 | 2022건 |

- 해석: `check_docs._worktree_layout` 은 루트가 딸린 worktree «안» 에만 있으면 작업공간을 원래 폴더의 부모로 잡는다. 루트가 worktree 의 맨 위인지는 묻지 않는다. 그래서 module 루트에서는 내 worktree 의 맨 위 루트가 작업공간 밖에 놓인다.
  근거: `scripts/check_docs.py:2084-2111` · 위 표 · 셋째 줄은 사전을 모아도 `external_entries` 가 작업공간 밖 사전의 출처 이름을 못 지어 버린다(`gen_tags.py` 의 `d.relative_to(ws)` · `ValueError` → `continue`).
- 넷째 줄은 같은 장치의 시험 둘(`tests/test_worktree_workspace.py` · `tests/test_tag_external.py`)을 scratch 사본에서 23건 모두 통과했다.
  - 확신도: 시험 전부(13단계)는 아직 돌리지 않았다.
  - 첫 회에 둘이 실패했는데, 사본에 `hooks/` 가 없어 `check_surface.repo_name` 이 물러선 탓이었다 — `hooks/` 를 함께 두자 통과했다.

### 3.2 `Q-622` — `Q-623` 과 따로다

재현: clone 의 시험 가지에서 커밋 `bbace219` 가 평문으로 낮춘 줄 하나(backend `Works/surface_sweep_q601/work_plan.md:59`)를 맨 위 완료 항목의 파일 열쇠 `r761230768956` 을 단 링크로 되돌렸다.

| 실행 | 결과 |
|---|---|
| `gen_tags --root backend --check` — 지금 | «사전에서 못 찾았다: … 파일 열쇠 761230768956» · 종료 코드 1 |
| 같은 것 — `Q-623` 시험 고침을 넣고 캐시를 지은 뒤 | 같다 · 종료 코드 1 |
| `gen_tags --root . --check` — 루트 셋 | 죽은 열쇠 없음 · 종료 코드 0(형제 루트가 채운다) |
| `check_docs --root backend` — `Q-623` 시험 고침 · 캐시 있음 | 그 줄에 지적 없음 · `검사 D37` 0 |

- 해석: `_relink`(`gen_tags.py:1125-1129`)는 경로 붙은 파일 열쇠를 `by_file`(이 루트와 그 실행의 형제 루트)에서만 찾는다. 규격 층과 캐시 층은 보지 않는다. 그래서 `Q-623` 을 고쳐 캐시가 차도 죽은 열쇠는 남는다.
  근거: 위 표 첫째 · 둘째 줄.
- 설계와의 관계 — [SDD_tag_tool §11.12]<!--r952962551694--> 는 «`--root <module>` 로 부르면 형제가 없어 아무것도 안 바뀐다 — 그것이 맞다» 고 적는다. 경로를 안 고치는 것은 설계대로다. 어긋나는 것은 «결함으로 센다» 한 가지다.
  요구 [SR-90]<!--r285873312318--> 도 캐시를 «조회» 에 쓰고 «끊기지 않았다» 를 보장한다고 적는다 — 캐시에서 풀리는 번호를 «죽었다» 고 하면 이 요구와 어긋난다.
  근거: [SDD_tag_tool §11.12]<!--r952962551694--> «갱신 범위» 문단 · `documents/SyRS/000_SyRS_ai_agent_skills/016_anchor_resolve.md` 의 `SR-90`.
- 재료: `gen_tags.resolve_one` 이 이미 다섯 층(이 루트 · 형제 · 규격 · 캐시 · 미해소)을 차례로 푼다. 캐시를 읽는 길은 `Q-623` 이 먼저 고쳐져야 찬다 — 차례는 `Q-623` → `Q-622` 다.

### 3.3 `Q-624` 에 걸리는 사실 — 단독 저장소에서는 링크 자체가 깨진다

같은 줄을 담은 backend 를 저장소 밖에 단독 저장소로 복사해(push-back 뒤의 `supabase2` 꼴) 돌렸다.

| 실행 | 결과 |
|---|---|
| `check_docs --root .` — 지금 · `Q-623` 시험 고침 둘 다 | `검사 E3` «깨진 상대 링크 — 1건 (오류)» · 그 줄 |
| `gen_tags --root . --check` — 둘 다 | «사전에서 못 찾았다» · 종료 코드 1 |

- 해석: 경로 붙은 링크(`../../../../documents/…`)는 단독 저장소에서 가리킬 파일이 없다. 열쇠와 상관없이 `검사 E3` 오류다. `Q-622` · `Q-623` 은 이것을 풀지 못한다.
  근거: 위 표.

### 3.4 기록 어긋남 하나

- 대기열 `Q-624` 행은 평문 강등 커밋을 `b7e874af` 로 적었다. 실제 강등은 `bbace219`(`triangle_game` 의 체계 v8.352 따라가기 sweep)다 — `b7e874af` 는 `.doccheck.json` 셋만 바꿨다.
  근거: `git show b7e874af --stat` · `git log -S surface_sweep_q601`.
- 대응: 마감에서 `Q-624` 칸을 만질 때 함께 고친다(사람이 그 칸을 정한 뒤).

## 4. 계획 물음

### 물음 1 — `Q-623` 을 어디까지 고치나

| 안 | 무엇 | 고칠 파일 | 남는 것 |
|---|---|---|---|
| (가) | `workspace_dicts` 가 «내 루트의 조상» 은 같은 저장소 worktree 로 빼지 않는다(한 줄) | `scripts/gen_tags.py` | 떼어 낸 worktree 안의 module 루트 — 대기열 새 행 |
| **(나) 권고** | (가) + `_worktree_layout` 이 «루트가 worktree 의 맨 위일 때만» 딸린 worktree 규칙을 쓴다 | `scripts/gen_tags.py` · `scripts/check_docs.py`(그 함수만) | 없음 |
| (다) | (가) + `gen_tags` 안에서 품은 문서 루트를 따로 더한다 | `scripts/gen_tags.py` | `external_entries` 도 고쳐야 하고, 작업공간을 두 곳에서 구한다 — [SDD_tag_tool §11.13]<!--r311048614776--> 의 «함수는 하나» 와 어긋난다 |

- (나)를 권하는 까닭: 떼어 낸 worktree 안의 module 루트가 원래 폴더의 module 루트와 같은 답을 낸다(3.1 표 넷째 줄).
  규격 저장소 작업자가 따르는 저장소를 떼어 낸 폴더에서 다룰 일은 지금도 있다 — 그 자리에서 `검사 D37` 이 다시 오르면 같은 일을 또 연다.
  - 확신도: «또 연다» 는 추정이다.
- (나)의 값: `check_docs.py` 를 고친다 — 묶음 나와 같은 파일이다.
  - 조건: 고치는 자리는 `_worktree_layout` 한 함수(2084-2111행)이고, 묶음 나의 `W4` 쪽과 겹치지 않는다(추정 — 나의 계획서를 아직 못 읽었다).
  - 대응: 들이기 차례가 나 → 가라, 작업 단계 끝에 제 가지에 `main` 을 합치고 회귀를 다시 돈다.
- (나)가 바꾸는 다른 답: `검사 D6` 의 밖 이름(`_sibling_repo_names`)도 같은 함수를 쓴다. 떼어 낸 worktree 안의 module 루트에서만 원래 폴더의 module 루트와 같은 이름 집합이 된다 — 그 밖의 자리는 그대로다.
  `hooks/harness.py` 의 `original_folder` 는 이 함수를 쓰지 않는다(그 함수 주석이 «합치지 않는다» 고 적는다).

### 물음 2 — `Q-622` 의 «죽은 열쇠» 를 어떻게 다루나

| 안 | 무엇 | 사슬 |
|---|---|---|
| **(가) 권고** | `_relink` 가 `by_file` 에서 못 찾으면 규격 층과 캐시 층에 «있나» 만 묻는다. 있으면 죽은 열쇠가 아니라 «경로를 못 고쳤다 — 루트 전부로 돌리면 고친다» 알림으로 낮추고 세지 않는다 | 설계 문장만 — [SDD_tag_tool §11.12]<!--r952962551694--> 에 한 줄 |
| (나) | module 단독 실행에서도 품은 저장소를 형제로 넣어 경로까지 고친다 | 요구 [SR-88]<!--r621344577922--> «갱신 범위는 루트 목록» 과 [SDD_tag_tool §11.12]<!--r952962551694--> 를 바꾼다 |
| (다) | 그대로 두고 설계 문장을 «module 단독 실행에서는 죽은 열쇠로 운다» 로 고친다 | 설계 문장 · `SR-90` 과 어긋난 채 남는다 |

- (가)를 권하는 까닭: 설계가 이미 정한 «module 단독 실행은 경로를 안 고친다»([SDD_tag_tool §11.12]<!--r952962551694-->)와 «캐시는 끊기지 않았음을 보장한다»(`SR-90`)를 둘 다 지킨다. 바뀌는 것은 세는 법 하나다.
  루트 셋으로 돌리는 평소 실행(`check_all` 10단계)의 결과는 바뀌지 않는다(3.2 표 셋째 줄).
- (나)를 권하지 않는 까닭: 사람이 정한 갱신 범위(`Q-204` · 사용자 판정)를 넓힌다. 고친 경로가 push-back 으로 단독 저장소에 실려 가면 3.3 처럼 깨진다.

### 물음 3 — 캐시 파일이 «없을» 때

| 안 | 무엇 |
|---|---|
| **(가) 권고** | 규격 층에서도 안 풀리고 캐시 파일이 없으면 «판정 보류 N 건 — 밖 캐시가 없다» 한 줄로 알리고 세지 않는다 — `검사 D37` · `검사 R3` 의 보류([SDD_tag_tool §11.5]<!--r877519856652--> · 사람의 결정 «전부 권고» 2026-12-01 · `Q-539`)와 같다 |
| (나) | 캐시가 없으면 종전처럼 죽은 열쇠로 센다 |

- (가)를 권하는 까닭: 같은 번호를 검사(`D37`)는 보류하고 생성기(`gen_tags --check`)는 결함으로 세면, 깨끗한 clone 에서 10단계만 실패한다. 받는 쪽이 고칠 것이 없다.
- (가)의 값: 캐시 없는 clone 에서 정말 끊긴 파일 열쇠도 보류에 묻힌다 — `Q-539` 가 받아들인 대가와 같다.

### 물음 4 — `Q-624` 판정의 방향(위임 밖 — 사람에게 올린다)

- 예상: `Q-624` 는 이 묶음으로 풀리지 «않는다». 방안 (나) «규칙이 필요 없다» 로 닫을 근거가 서지 않는다.
  근거: 3.3 — push-back 된 단독 저장소에서는 경로 붙은 module → 맨 위 링크가 `검사 E3` 오류다. `Q-622` · `Q-623` 은 품은 저장소 «안» 의 판정만 고친다.
- 마감에서 이 판정과 근거를 `Q-624` 칸에 적고, 닫을지는 사람이 정한다.
  - 조정 쪽에 묻는 것: 그 칸의 «이번 사례» 커밋 표기(`b7e874af` → `bbace219`)를 마감 때 함께 고쳐도 되나.

### 물음 5 — 층과 멈춤

- 권고: 설계 한 층만 연다 → 멈춤 «Q-622·623 SDD 멈춤» → 코드 · 단위 시험 · Phase → 들이기 전 보고. 근거는 7 절이다.

## 5. 권고대로일 때의 걸음

1. 설계 — `110_external.md` 의 [SDD_tag_tool §11.13]<!--r311048614776--> 에 «루트가 worktree 의 맨 위일 때만» 과 «내 루트의 조상은 빼지 않는다», [SDD_tag_tool §11.12]<!--r952962551694--> 에 «캐시 · 규격 층에서 풀리면 죽은 열쇠가 아니다 · 캐시가 없으면 보류», `060_file_refs.md` 의 «갱신도 같은 형제를 본다» 문단에 한 줄, `CHANGELOG.md`. → 멈춤 «Q-622·623 SDD 멈춤»
2. 코드 — `check_docs._worktree_layout` · `gen_tags.workspace_dicts` · `gen_tags._relink` 와 그 부르는 자리 · 알림 낱말 두 언어(«경로를 못 고쳤다 — 그 원본이 이 실행의 루트 밖에 있다») · `check_docs._sibling_repo_names` docstring 의 낡은 «`검사 D6` 밖 번호용»(지금 부르는 곳은 `검사 D23` · 공개본).
3. 단위 시험 — `tests/test_worktree_workspace.py` 에 넷(조정자 2026-12-17 수정 요청 — [SDD_tag_tool §11.13]<!--r311048614776--> 의 계약 줄이 참이 되게): (i) 떼어 낸 worktree 안 module 루트의 `workspace_of` 가 그 worktree 맨 위 (ii) 그 module 루트의 `workspace_dicts` 가 맨 위 · 형제 module 사전을 담고 원래 폴더 · 다른 worktree 사전은 뺀다 (iii) 원래 폴더 안 module 루트에서 맨 위(조상) 사전이 남는다 (iv) module 루트의 `same_repo_trees` 가 바뀌지 않는다 · 기존 계약 여섯은 그대로 통과. 그 밖에 원래 폴더의 module 루트 · 떼어 낸 worktree 안의 module 루트 · 맨 위 루트(대조군)의 사전 · 캐시 층에서 풀리는 파일 열쇠 · 캐시 없음 · 정말 끊긴 열쇠(대조군). 고치기 전 코드에서 실패하는 것을 먼저 본다.
4. Phase 둘 · `feature_plan` 날짜 · 회귀 시험 전부 · scratch clone 에서 3 절 실측을 다시 돈다.
5. 들이기 — 장부 `land` · 제 가지에 `main` 합침 · 회귀 · 판 올림 · 완료 등재 · `Q-624` 칸 · 생성기 · 원래 작업 폴더 fast-forward · `sync_all` · push.

## 6. 안마다 고칠 파일

| 안 | 더하는 파일 |
|---|---|
| 물음 1 (가) | `scripts/gen_tags.py` · `tests/test_worktree_workspace.py` · 설계 `110_external.md` · Feature `tag_tool/gen_tags` Phase 하나 · 대기열 새 행 하나(들이기 단계) |
| 물음 1 (나) | (가)에서 대기열 새 행을 빼고 `scripts/check_docs.py` · Feature `rule_monitoring/doc_checker` Phase 하나와 그 `feature_plan` 날짜를 더한다 |
| 물음 2 (가) · 물음 3 둘 다 | `scripts/gen_tags.py` · `scripts/messages/ko.json` · `scripts/messages/en.json` · `tests/test_gen_tags.py` · 설계 `110_external.md` · `060_file_refs.md` |
| 물음 2 (나) | (가) 의 파일 + 요구 `016_anchor_resolve.md` 의 `SR-88` · 멈춤 «Q-622·623 SyRS 멈춤» 이 더 선다 |

## 7. 사슬 층 판정

| 층 | 여나 | 근거 |
|---|---|---|
| `OCD` | 열지 않는다 | 누가 어떤 흐름으로 쓰나는 그대로다 — 운용 [OC-0022]<!--r114099798263-->(push-back)를 바꾸지 않는다 |
| `SyRS` | 열지 않는다(물음 2 (나)면 연다) | 고치는 두 갈래 모두 요구 `SR-88` · `SR-90` · `SR-131` · `SR-197` 의 문장 «안» 이다 — 퇴행을 되돌리고, `SR-90` 이 이미 보장한 «끊기지 않았다» 를 생성기가 지키게 한다 |
| `SDD` | 연다 | [SDD_tag_tool §11.12]<!--r952962551694--> · [SDD_tag_tool §11.13]<!--r311048614776--> 가 지금의 동작을 문장으로 적는다 — 동작이 바뀌면 그 문장이 바뀐다 |
| 시험 계획 | 열지 않는다 | 바뀌는 것은 단위 시험(`tests/test_worktree_workspace.py` 는 [SDD_tag_tool §11.13]<!--r311048614776--> 의 «계약» 이 이름으로 부른다)이다. 되풀이되는 접점 시험이 새로 생기거나 바뀌지 않는다 — 가장 가까운 `IT-54`(생성기가 고칠 몫이 남으면 실패하나)는 죽은 열쇠를 재지 않는다 |

- 확신도: `SyRS` · 시험 계획을 열지 않는다는 판정은 요구 문장과 시험 표를 읽고 내린 것이다. 조정자 AI 세션의 내용 검토에서 뒤집힐 수 있다.

## 8. 판 판정

- 판단: 올린다 · 이행 없음.
- 근거 — 묻는 것 «따르는 저장소에서 무엇이 달라지나»([판올림판정]<!--r822839541044-->):
  - module 을 품은 저장소(`triangle_game`)에서 module 루트로 돈 `gen_tags --check` 가 캐시 · 규격 층에서 풀리는 파일 열쇠를 결함으로 세지 않는다.
  - 같은 자리에서 `검사 D37` 수가 줄어든다(3.1 — backend 119 → 0).
  - 밟을 것은 없다 — 알아야 할 것만 있다.
- 앞선 예: 체계 v8.250(형제 루트 번호 · `gen_tags` 의 같은 갈래)이 판을 올렸다.
- 번호: 들이기 차례가 나 → 가라, 묶음 나가 판을 올리면 그다음 번호다 — 들이기 단계에서 정한다.

## 9. 검증 계획

| # | 항목 | 통과 기준 |
|---|---|---|
| V1 | 고치기 전 실패 | 새 단위 시험이 바탕 코드에서 실패한다 |
| V2 | 단위 시험 | 새 시험과 `tests/test_worktree_workspace.py` · `tests/test_tag_external.py` · `tests/test_gen_tags.py` 통과 |
| V3 | 회귀 | `check_all` 13단계(시험 전부) 통과 |
| V4 | 실측 재현 | scratch clone 에서 3.1 · 3.2 표를 다시 돌려 backend · hosting 사전 3벌 · 캐시 2022 · 2106건 · `검사 D37` 0 · 단독 module 실행의 죽은 열쇠 0(알림 1) |
| V5 | 대조군 | 원래 폴더의 맨 위 루트 · 이 저장소 자신 · 깨끗한 clone 의 답이 바뀌지 않는다 |
| V6 | 이 저장소 | `check_all` 이 늘어난 경고 없이 통과한다 |

## 10. 되돌리기

- 코드: 고친 함수 셋(`_worktree_layout` · `workspace_dicts` · `_relink` 갈래)을 이 묶음의 커밋으로 되돌리면 지금 동작으로 돌아간다.
- 설계: 바꾼 문장을 `CHANGELOG.md` 가 적으므로 그 항목대로 되돌린다.
- 판: 올린 판은 되돌리지 않는다 — 되돌림도 새 판으로 알린다.

## 11. 결과

- 고른 안: `Q-623` (나) · `Q-622` (가) · 캐시 없음 (가) — 조정자 AI 세션 «Q-622·623 계획 승인»(위임 안).
- `SDD` 층: [SDD_tag_tool §11.5]<!--r877519856652--> · §11.10 · [SDD_tag_tool §11.12]<!--r952962551694--> · [SDD_tag_tool §11.13]<!--r311048614776--> · `060` — 사람의 «둘 다 수정 요청» 으로 여섯 자리를 고친 뒤 승인(커밋 `7dc4277b6`) · 구현 수정 요청 때 §11.12 «단:» 줄과 §11.13 조상 규칙을 좁혔다(커밋 `d12127006`).
- 구현: `gen_tags` Phase 66 · `doc_checker` Phase 336 — 커밋 `e86d7663d` · `d12127006`. 시험 계획 층은 열지 않았다.
- 판: `v8.354` · 이행 없음 · 완료 906차 · 계획과 다른 것은 [walkthrough](walkthrough.md)<!--r429603065833--> 가 갖는다.

## 변경이력

- **2026-12-17 (4차)** — 닫기 — 11 절 «결과» · 1 · 2 절 닻을 완료 906차로 넘김 · `status: closed`(Claude Opus 5.5 · 작업자 AI 세션).

- **2026-12-17 (3차)** — 5 절 걸음 2 · 3 — SDD 수정 요청에 따라 알림 낱말 · docstring 한 곳 · 단위 시험 넷을 적었다(Claude Opus 5.5 · 작업자 AI 세션).

- **2026-12-17 (2차)** — 계획 — 실측(3 절) · 계획 물음 다섯 · 걸음 · 안마다 고칠 파일 · 사슬 층 판정 · 판 판정 · 검증 · 되돌리기 · 머리글 행(Claude Opus 5.5 · 작업자 AI 세션).

- **2026-12-17** — 신설(착수 · Claude Opus 5.5 · 작업자 AI 세션).

## 용어 요약표

| 용어 | 쉬운 설명 |
|---|---|
| 흡수한 module | 다른 저장소를 하위 폴더로 들여와 함께 관리하는 부분(`triangle_game` 의 `backend` · `hosting`) |
| 맨 위 루트 | module 을 품은 저장소 자신의 문서 루트 |
| 죽은 열쇠 | 링크에 달린 번호를 사전에서 못 찾아 결함으로 세는 것 |
| 착수 들이기 | 함께 연 묶음이 «진행 중» 한 줄과 작업 문서 첫 꼴만 먼저 원래 작업 폴더에 넣는 걸음 |
| worktree | 한 저장소를 다른 폴더에 하나 더 펼친 작업 폴더 — 떼어 낸 작업 폴더 |
| 작업공간 | 사전을 찾는 범위 — 대개 루트의 부모 한 겹 |
| 밖 캐시 | 다른 저장소의 번호를 모아 둔 사본(`Tag_external.md`) — 조회에만 쓴다 |
| 퇴행(regression) | 예전에는 되던 것이 나중 변경으로 안 되게 된 것 |
| push-back | 품은 저장소에서 고친 module 을 그 module 의 원래 저장소로 되돌려 보내는 것 |
| 판정 보류 | 재료(캐시)가 없어 «끊겼다» 를 가르지 못할 때 세지 않고 한 줄로만 알리는 것 |
