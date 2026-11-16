---
type: work_plan
updated: 2026-11-16
status: closed
tag: t347225696975
---

# 도구 결함 묶음 — 장부의 계획서 파서 · `--sync-refs` 의 물음과 쓰기 자리(대기열 `Q-452` · `Q-453`) — 계획

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **대기열** | `Q-452` · `Q-453` — 둘 다 전체를 다룬다 |
| **이 가지** | `aas-worker-20261116-2` · 바탕 `main` `a8599605` · 판 `v8.300` |
| **변경 대상** | `documents/SDD/020_SDD_rule_monitoring/250_number_ledger.md`(`DD-RM-80` · `DD-RM-81` 규범 줄) · `documents/SDD/020_SDD_rule_monitoring/CHANGELOG.md` · `documents/SDD/050_SDD_tag_tool/030_scope_modes.md`(`DD-TT-04` 규범 줄) · `documents/SDD/050_SDD_tag_tool/CHANGELOG.md` · `scripts/number_ledger.py` · `tests/test_number_ledger.py` · `scripts/gen_tags.py` · `tests/test_gen_tags.py` · `documents/Guide/system_internals.md`(`gen_tags` 모드 표 한 행) · `documents/Guide/invocation_map.md`(모드 표 한 행) · `documents/Implementation/rule_monitoring/doc_checker/feature_task/phase_289.md`(새 Phase) · `documents/Implementation/rule_monitoring/doc_checker/feature_plan.md`(변경이력 한 줄 · `updated`) · `documents/Implementation/tag_tool/gen_tags/feature_task/phase_57.md`(새 Phase) · `documents/Implementation/tag_tool/gen_tags/feature_plan.md`(변경이력 한 줄 · `updated`) · `documents/Works/tool_parser_fixes_q452_q453/work_plan.md` · `documents/Works/tool_parser_fixes_q452_q453/work_task.md` · `documents/Works/tool_parser_fixes_q452_q453/walkthrough.md` |
| **고칠 안만 — 이 묶음이 고치지 않는다** | `skills/doc-work/references/worker_side.md`(«병렬 가지에서 일한다» 행에 «표기만 맞출 때 `--sync-refs --refs-only`» — 물음 3 의 다른 안일 때만) — 그 skill 의 Phase 는 `doc_procedure` Feature 라 그 계획서가 같은 물결의 묶음과 겹친다(아래 «고칠 안만» 절) |
| **들이기 단계에서 고칠 공유 파일** | `documents/Project_Task.md`(`Q-452` · `Q-453` 닫기) · 완료 이력과 새 완료 항목 · 구간 색인 · `documents/Works/README.md` · 두 Feature 의 `feature_task.md`(Phase 색인 — 생성물) · `documents/Tag.md` · `documents/documentation_system/Tag.md` · 사슬 집계(생성물) · `documents/.doc_provenance.json`(신선도 기준선) · 경고 기준선 |
| **제공 · 필요** | 제공 — `--refs-only`(gen_tags 의 새 인자) · 필요 — 없다 |
| **사슬 항목** | 고침 — DD-RM-80 · DD-RM-81 · DD-TT-04 |
| **사슬 층 차례와 멈출 자리** | 걸음 1 설계 둘 → 멈춤 1(조정자 내용 검토 · 위임 아래 승인) → 걸음 2 코드 · 시험 · 안내서 · Phase 둘 → 멈춤 2(들이기 전 보고) → 들이기 |
| **판 올림 예측** | 안 올림 — 근거는 아래 «판 올림 예측» 절 |
| **검사 무게** | `scripts/` · `tests/` 를 고친다 — `check_all` 13단계(회귀 시험 전체)가 돈다 · 표면 검토는 사슬 문서 둘(`250` · `030_scope_modes`) |
| **필요한 번호** | 계열과 수만 — 번호는 조정자 AI 세션이 장부로 준다. Phase 2(`rule_monitoring/doc_checker` 1 · `tag_tool/gen_tags` 1) · 요구 · 시나리오 · 설계 항목 0 · 대기열 0(물음 4 가 «따로» 면 1) · 완료 차수 1(들이기). **받음**(2026-11-16 · 작업 단계 시작): Phase `rule_monitoring/doc_checker` 289 · `tag_tool/gen_tags` 57 |
| **결정**(2026-11-16) | 사람의 원문 — «Q-452+Q-453 묶음도 진행해줘.». 조정 쪽 결정 · 사람 위임(«ai_agent_skills 과 md_to_video 의 결정권한을 위임 함.» · «포함 · Q-441은 사람») — 물음 1 ~ 5 모두 권고대로(5 절 1 ~ 6 의 (가) · `--plan` 두 번은 이 묶음에 · 판 안 올림 — 들이기 때 `doc-edition` 으로 한 번 더) · «고칠 안만» 의 `worker_side.md` 는 안 고친다. 장부 스케줄: 열린 `Q-450` + `Q-451` 과 함께 물결 1 · 겹침 · 기능 의존 없음 |
| **자리 판정**(`doc-place` · `doc-impl` · 2026-11-16) | 조율형 `Works` — 고친 것이 계속 사는 Feature 둘(장부 `doc_checker` · Tag 도구 `gen_tags`)에 갈려 Phase 를 하나씩 연다 · 이 폴더는 재현 · 물음 · 조율표를 갖는다 |
| **진척** | [work_task.md](work_task.md)<!--r366409441911--> · 결과는 [walkthrough](walkthrough.md)<!--r583493771503--> |
| **작성자** | Claude (Opus 5.5) · 작업자 AI 세션 `aas-worker-20261116-2`(계획 단계) |

---

## 1. 배경 · 목적

**사람의 원문**(조정자 AI 세션 전달 · 2026-11-16 지시서):

- 이 묶음을 연 말 — 조정자의 분석(두 칸을 한 묶음으로 지금 병렬로 열 수 있다 · 작업자는 `Q-452` 를 찾은 이 세션 · 승인 주체를 따로 말하지 않으면 사슬 층은 위임 아래 조정자)에 «Q-452+Q-453 묶음도 진행해줘.»
- 위임 — «ai_agent_skills 과 md_to_video 의 결정권한을 위임 함.» · «포함 · Q-441은 사람». 이 묶음의 사슬 층은 **조정자가 내용 검토 뒤 승인**한다.
- 커밋 — «조정자가 승인한 것은 git 의 commit 및 push 작업을 너가 직접 수행하도록 한다.»
- 조정 쪽 결정으로 범위에 넣은 것 — `plan_bumps` 가 «판 올림 예측» 칸에 인용된 남의 판 예측을 읽어 뒤집는 것(같은 물결의 다른 묶음이 2026-11-16 계획 단계에서 겪었다).

**목적** — 대기열 두 칸 그대로다.

| 대기열 | 무엇 |
|---|---|
| `Q-452` | 장부 `number_ledger.py` 의 계획서 파서 — `plan_deps` 가 «제공» · «필요» 가 든 «첫» 머리글 행을 읽는다 · `num_paths` 가 `documents` 밖 Tag 를 정규화 없이 낸다 · (덧) `plan_bumps` 가 인용된 예측을 읽는다 |
| `Q-453` | `gen_tags.py --sync-refs` — `--check` 가 어느 표기가 어떻게 다른지 찍지 않는다 · 작업 단계에서 표기를 맞추면 공유 파일(Tag 사전 두 벌)까지 쓴다 |

## 2. 규칙을 먼저 읽었다(작업 원칙 WP-31)

| 자리 | 정한 것 | 이 묶음과의 관계 |
|---|---|---|
| 감시 설계 [DD-RM-80]<!--r507461917199--> | 계획 겹 — 계획서 «변경 대상» 칸의 링크 경로 · Tag 참조(사전으로 파일로 푼다) · 백틱 경로 | Tag 참조를 푼 경로의 꼴은 정하지 않았다 |
| 감시 설계 [DD-RM-81]<!--r429800395921--> | 스케줄의 재료 — «제공 · 필요» 행 · «사슬 항목» 행 · «판 올림 예측» 행 · «검사 무게» 행 | 행을 «어떻게 찾나» · 칸을 «어떻게 읽나» 는 정하지 않았다 |
| Tag 도구 설계 [DD-TT-04]<!--r525482671308--> | 모드 — 별명 반영은 `--sync-refs` 가 한다 · «한 인자 아래 위험도가 다른 두 동작을 두지 않는다»(`DD-DS-10`) | `--check` 의 출력 꼴 · `--sync-refs` 가 사전까지 쓰는 것은 정하지 않았다 |
| 설계 [DD-SK-05]<!--r682768128807--> | 계획 · 작업 단계는 공유 파일(Tag 사전 포함)을 고치지 않는다 | `Q-453` (2)가 그 규범을 지킬 도구 길이 없다는 것 |
| 계획서 꼴 [doc-work §1.5]<!--r402430726297--> | 머리글 행 넷 — «제공 · 필요» · «사슬 항목» · «판 올림 예측» · «검사 무게» | 장부가 읽는 행 이름의 정본 |

## 3. 재현 — 임시 복제본(2026-11-16)

실제 장부와 저장소는 건드리지 않았다.
이 가지(`a8599605`)를 작업 공간 밖 임시 폴더에 복제하고, 그 안에서 장부 `claim` · `schedule` 과 `gen_tags` 를 돌렸다.

**`Q-452` — 계획서 둘**

- 계획서 A: «필요한 번호» 행이 «제공 · 필요» 행보다 위 · «제공 — `newcmd`» · «변경 대상» 은 skill 을 숨은 열쇠 `[doc-coordinate §4]` 로만 · «판 올림 예측» 은 «올린다 — 한 판 · 같은 물결의 묶음 나는 «안 올림» 예측이다».
- 계획서 B: «필요 — `newcmd`» · «변경 대상» 은 같은 skill 을 경로 `skills/doc-coordinate/SKILL.md` 로 · «올린다 — 한 판».
- 맞는 답: B 는 A 뒤 물결(기능 의존 · 같은 파일) · 둘 다 판 올림.

| 결함 | 재현 결과 | 판정 |
|---|---|---|
| (1) `plan_deps` | A → `(set(), set())` — A 의 «제공 `newcmd`» 가 사라졌다(«필요한 번호» 칸을 읽었는데 그 칸에 «제공» · «필요» 낱말이 없다) | **재현됨** — 닫지 않고 고친다 |
| (2) `num_paths` | A 의 변경 대상 → `documents/../skills/doc-coordinate/SKILL.md` · B 는 `skills/doc-coordinate/SKILL.md` · 겹침 A∩B = 없음 | **재현됨** |
| (덧) `plan_bumps` | A → `False` — 칸 어디든 «안 올» 이 있으면 안 올림으로 읽는다 | **재현됨** |
| 셋을 합친 끝 | `schedule --plan A B` → «물결 1: A · B» · «판을 올리는 묶음: B» 뿐 | 기능 의존 · 같은 파일 · 판 올림 셋이 **조용히** 빠졌다 |
| 새 관찰 — `--plan` 을 두 번 | `schedule --plan A --plan B` → 스케줄에 B 하나만 · 오류 없음 | `nargs="+"` 라 뒤의 `--plan` 이 앞을 덮는다 — 물음 4 |

- `num_paths` 를 쓰는 곳은 넷이다 — `open-branch` 의 겹침 · `schedule` · 들이기 검사 `check` 의 계획 밖 판정(`plan_targets(…, num_paths(root))`) · `candidates`.
  계획 밖 판정에서 같은 꼴이면 실제로 고친 `skills/…` 가 «계획 밖» 으로 읽힌다 — 확신도: 중(코드 읽기 · 그 갈래는 따로 돌리지 않았다).

**`Q-453` — 새 계획서 하나**

| 결함 | 재현 결과 | 판정 |
|---|---|---|
| (1) `--sync-refs --check` | 열린(draft) 새 문서에 별명이 틀린 참조 둘(`[DD-SK-99]` · `[doc-work §9.9]`) → «표기가 사전과 다르다 (절 이름 · 경로): <파일>» 한 줄 · exit 1 · 줄 · 지금 표기 · 맞출 표기는 없다 | **재현됨** |
| (2) 작업 단계의 `--sync-refs` | 새 계획서 하나에 참조 하나를 두고 `--sync-refs` → 그 문서와 함께 `documents/Tag.md` · `documents/documentation_system/Tag.md` 가 바뀌었다 | **재현됨** |
| 곁 관찰 | 닫힌 문서(`status: closed`)의 틀린 별명은 `--sync-refs` 가 맞추지도 `--check` 가 묻지도 않았다 | 박제를 건드리지 않는 설계로 읽힌다 — 이 묶음은 다루지 않는다 |

## 4. 원인 — 코드에서 읽음

| 결함 | 자리 | 원인 |
|---|---|---|
| `plan_deps` | `number_ledger.py` `plan_deps` | `next(v for k, v in rows.items() if "제공" in k or "필요" in k)` — 열쇠에 낱말 하나만 들어도 첫 행을 잡는다 |
| `plan_bumps` | 같은 파일 `plan_bumps` | 열쇠는 `k.startswith("판")` · 칸은 `("올린다" in cell or "올림" in cell) and "안 올" not in cell` — 칸 «어디든» 의 낱말로 가른다 |
| `num_paths` | 같은 파일 `num_paths` | `(Path(DOCS) / r["path"]).as_posix()` — 사전의 경로가 `../skills/…` 꼴이면 `..` 이 남는다 |
| `--plan` 두 번 | 같은 파일 인자 정의 | `sc.add_argument("--plan", nargs="+")` — 덧붙이지 않고 덮는다 |
| `--check` 출력 | `gen_tags.py` `sync_refs` · `main` | `sync_refs` 는 줄마다 고칠 것(`edits`)을 알면서 바뀐 «파일» 목록만 돌려준다 · `main` 은 파일 이름만 찍는다 |
| 사전 쓰기 | `gen_tags.py` `main` | `--sync-refs` 갈래가 끝나면 사전 빌드로 그대로 흘러 내용이 다르면 두 벌을 다시 쓴다 |

## 5. 고칠 안 — 권고와 다른 안

| # | 결함 | 권고 | 다른 안 |
|:-:|---|---|---|
| 1 | `plan_deps` | **(가) 행 이름으로 찾는다** — 열쇠에 «제공» 과 «필요» 가 «함께» 든 행만 읽는다 | (나) 열쇠가 글자 그대로 «제공 · 필요» 인 행만 — 꼴이 조금만 달라도(«제공·필요») 빠진다 |
| 2 | `plan_bumps` | **(가) 열쇠는 «판 올림» 이 든 행 · 칸은 첫 마디(첫 « — » 앞)로 가른다** — «안 올림» · «안 올린다» 면 아니오 · «올림» · «올린다» 면 예 · 그 밖이면 스케줄이 «판정 못 함: <계획서>» 를 찍는다 | (나) 칸 전체에서 낱말을 세되 «» 안(인용)을 뺀다 — 인용 꼴이 여럿이라 새기 쉽다 |
| 3 | `num_paths` | **(가) 저장소 루트 기준으로 정규화한 경로를 낸다**(`posixpath.normpath`) — 쓰는 곳 넷이 함께 맞는다 | (나) 견주는 쪽(`overlap`)에서 정규화 — 쓰는 곳마다 따로 고쳐야 한다 |
| 4 | `--plan` 두 번 | **(가) 이 묶음에 넣는다** — `action="extend"` 로 여러 번 준 것을 모두 받는다 · 같은 파서의 «조용히 빠짐» 이다 | (나) 새 대기열 칸으로 따로 둔다 |
| 5 | `--check` 출력 | **(가) 어긋난 참조마다 «파일:줄 — 지금 표기 → 맞출 표기» 를 찍는다 — 파일마다 앞 다섯 줄과 나머지 수** · `sync_refs` 의 반환형은 그대로 두고 선택 인자로 줄을 모은다(부르는 곳 · 시험이 안 깨진다) | (나) 파일마다 수만 더한다 — 어디인지는 여전히 열어 봐야 안다 |
| 6 | 사전 쓰기 | **(가) 새 인자 `--refs-only` — 참조만 맞추고 사전을 쓰지 않는다** · 장부에 등록된 병렬 가지에서 `--refs-only` 없이 돌려 사전이 바뀌면 «작업 단계면 `--refs-only` — 사전은 들이기 단계에서» 를 알린다(막지 않는다) | (나) `--sync-refs` 가 사전을 아예 쓰지 않는다 — 따르는 쪽의 판 걸음(`doc-edition` 걸음 6)과 생성기 차례가 바뀐다 · (다) 병렬 가지면 저절로 건너뛴다 — 들이기 단계도 같은 가지라 가를 수 없다 |

- 6 의 알림은 장부를 읽기만 한다 — 장부 함수를 부를 수 없으면 알림 없이 지나간다(세션 시작 hook 의 장부 알림과 같은 꼴).
  - 확신도: 중 — 작업 단계의 작업자가 이 인자를 «안다» 는 것을 도구 알림으로 대신하는 것이 충분한지는 재지 않았다. 부족하면 «고칠 안만» 의 skill 한 줄(물음 3).

**설계에 넣을 문장 꼴**(규범형 세 칸 · 받는 자리)

> `DD-RM-80` — **계획서 «변경 대상» 칸의 Tag 참조는 저장소 루트 기준의 정규화된 경로로 풀어야 한다** — 사전의 경로는 `documents/` 기준이라 그 밖의 문서(skill · 스크립트)는 `..` 이 남는다.
> 왜: 겹침과 계획 밖 판정이 경로 «글자» 로 견준다 — 2026-11-16 재현에서 `documents/../skills/doc-coordinate/SKILL.md` 와 `skills/doc-coordinate/SKILL.md` 가 겹치지 않았다. 어기면: 같은 skill 을 고치는 두 묶음이 한 물결에 들고, 계획에 적은 파일이 «계획 밖» 으로 읽힌다.

> `DD-RM-81` — **스케줄은 머리글 행을 행 이름으로 찾아야 하고, 판 올림은 «판 올림 예측» 칸의 첫 마디로 갈라야 한다 — 첫 마디가 올림 · 안 올림 어느 쪽도 아니면 «판정 못 함» 으로 알린다. `--plan` 은 여러 번 주어도 모두 받는다.**
> 왜: 낱말이 든 첫 행 · 칸 어디든의 낱말로 읽으면 «필요한 번호» 행이나 칸에 인용한 남의 예측을 읽는다(2026-11-16 재현 · 같은 날 다른 묶음의 계획 단계). 어기면: 기능 의존과 판 올림이 스케줄에서 조용히 빠진다.

> `DD-TT-04` — **물음(`--check`)은 어긋난 참조마다 «파일:줄 — 지금 표기 → 맞출 표기» 를 찍어야 한다(파일마다 앞 다섯 줄과 나머지 수). `--sync-refs --refs-only` 는 참조만 맞추고 사전을 쓰지 않아야 한다.**
> 왜: 파일 이름만으로는 어디를 왜 고치나를 다시 열어 찾아야 한다 · 참조 고침과 공유 사전 다시 쓰기는 쓰는 자리가 달라 한 인자에 묶으면 `DD-DS-10` 과 어긋난다 — 병렬 묶음의 작업 단계는 공유 파일을 쓰지 않는다([DD-SK-05]<!--r682768128807-->). 어기면: 작업 단계가 사전을 고쳐 손으로 되돌리거나 들이기에서 부딪힌다(2026-11-16 같은 물결의 다른 묶음).

## 6. 사슬 층 판정

| 층 | 바뀌나 | 근거 | 확신도 |
|---|---|---|---|
| 운용 · 요구 | 안 바뀐다 | 약속(스케줄이 의존을 보인다 · 작업 단계는 공유 파일을 안 쓴다)은 그대로고, 도구가 그 약속을 어기던 자리를 고친다 — «어떻게» 다 | 중 |
| 감시 설계 `250`(`DD-RM-80` · `DD-RM-81`) | **바뀐다 — 규범 둘** | 파서가 읽는 꼴의 정본 자리 | 높음 |
| Tag 도구 설계 `030_scope_modes`(`DD-TT-04`) | **바뀐다 — 규범 하나** | 모드와 출력의 정본 자리 | 높음 |
| 안내서 | 바뀐다 — 모드 표 한 행씩(`system_internals` · `invocation_map`) | 새 인자 `--refs-only` | 높음 |
| skill | 안 바뀐다(권고) | 도구 알림이 그 자리를 받는다 — 물음 3 | 중 |
| 체계 | 안 바뀐다 | 계획서 꼴(행 이름)은 이미 [doc-work §1.5]<!--r402430726297--> 가 정했다 | 높음 |

**층 차례와 멈출 자리**

| 걸음 | 고치는 것 | 멈춤 |
|---|---|---|
| 1 설계 | `250` 규범 둘 · 감시 설계 변경이력 · `030_scope_modes` 규범 하나 · Tag 도구 설계 변경이력 | 표면 검토(턴 끝 hook) → **멈춤 1** — 조정자 내용 검토 · 위임 아래 승인 → 커밋 |
| 2 코드 · 시험 · 안내서 | `number_ledger.py` · `gen_tags.py` · 시험 둘 · 안내서 둘 · Phase 둘 · Feature 계획서 둘 · 작업 문서 | 회귀 시험 → **멈춤 2** — 들이기 전 보고 → 커밋 |
| 들이기 | 공유 파일(머리글 «들이기 단계에서 고칠 공유 파일») | 조정자의 «들이기 단계 시작» 으로만 |

**조율표**

| Phase | 무엇 | 자리 |
|---|---|---|
| 걸음 1 · 물음 · 재현 | 설계 셋 · 재현 기록 | 여기(이 폴더) |
| 걸음 2 — 장부 | 파서 넷 · 시험 | [`doc_checker` Phase 289](../../Implementation/rule_monitoring/doc_checker/feature_task/phase_289.md)<!--r946924778171--> — 그 Phase 는 «경위» 로 이 계획서를 되건다 |
| 걸음 2 — Tag 도구 | `--check` 출력 · `--refs-only` · 시험 | [`gen_tags` Phase 57](../../Implementation/tag_tool/gen_tags/feature_task/phase_57.md)<!--r563654152579--> — 그 Phase 는 «경위» 로 이 계획서를 되건다 |

## 7. 변경 대상 — 파일마다 무엇을

| 파일 | 고칠 것 | 걸음 |
|---|---|---|
| `documents/SDD/020_SDD_rule_monitoring/250_number_ledger.md` | `DD-RM-80` · `DD-RM-81` 에 5 절의 규범 한 줄씩 | 1 |
| `documents/SDD/020_SDD_rule_monitoring/CHANGELOG.md` | 새 항목 하나 | 1 |
| `documents/SDD/050_SDD_tag_tool/030_scope_modes.md` | `DD-TT-04` 에 5 절의 규범 한 줄 | 1 |
| `documents/SDD/050_SDD_tag_tool/CHANGELOG.md` | 새 항목 하나 | 1 |
| `scripts/number_ledger.py` | `plan_deps` · `plan_bumps` · `num_paths` · `--plan` 인자(5 절 1 ~ 4) | 2 |
| `tests/test_number_ledger.py` | 재현의 계획서 A · B 를 시험으로 — 물결 둘 · 판 올림 둘 · 겹침 · `--plan` 두 번 · «판정 못 함» | 2 |
| `scripts/gen_tags.py` | `--check` 의 줄 출력 · `--refs-only` · 병렬 가지 알림(5 절 5 · 6) | 2 |
| `tests/test_gen_tags.py` | `--check` 가 줄 · 지금 표기 · 맞출 표기를 찍는다 · `--refs-only` 가 사전을 안 쓴다 | 2 |
| `documents/Guide/system_internals.md` | `gen_tags` 모드 표(`--convert-links` 행 곁)에 `--refs-only` 한 행 | 2 |
| `documents/Guide/invocation_map.md` | 모드 표(전환 · 접기 행 곁)에 한 행 | 2 |
| Phase 둘 · Feature 계획서 둘 | 새 Phase · 변경이력 한 줄 · `updated` | 2 |
| 이 폴더 세 파일 | 계획 · 진척 · 결과 보고 | 1 · 2 |

계획 점검 물음 둘([doc-work §1.5]<!--r402430726297--> 묶음 계획서 문단):

- 바꾸는 진입점 · 명령을 설명하는 안내서가 있나 — `gen_tags` 모드 표가 안내서 둘에 있다(위 표). skill `doc-coordinate` 의 `schedule --plan …` 구절은 그대로 맞다(한 `--plan` 에 여럿).
- 바꾸는 함수를 바꿔 끼우는(mock) 시험이 있나 — `sync_refs` 를 부르는 시험이 있다(`tests/test_external_alias_sync.py`) → 반환형을 바꾸지 않고 선택 인자를 더해 그 시험을 건드리지 않는다. 세션 시작 hook(`hooks/session_handoff_notice.py`)은 장부 함수를 부르지만 `num_paths` 는 쓰지 않는다.

## 8. 고칠 안만 — 이 묶음이 고치지 않는다

| 파일 · 자리 | 안 | 권고 | 같은 물결의 묶음과 겹침 |
|---|---|---|---|
| `skills/doc-work/references/worker_side.md` «병렬 가지에서 일한다» 행 | «작업 중 표기만 맞출 때는 `gen_tags.py --sync-refs --refs-only` — 사전은 들이기 단계에서» 한 구절 | **안 고친다** — 도구 알림(5 절 6)이 그 자리를 받는다 | **있다** — 이 skill 의 Phase 는 `doc_procedure` Feature 라 그 계획서(`documents/Implementation/skills/doc_procedure/feature_plan.md`)의 변경이력이 `Q-450` + `Q-451` 묶음의 대상과 겹친다 |

## 9. 판 올림 예측 — 안 올림

[판올림판정]<!--r822839541044--> 의 네 갈래를 물었다.

| 갈래 | 답 |
|---|---|
| 검사가 새로 울 수 있나 | 아니오 — `--check` 는 같은 조건에서 울고 출력 줄만 는다 · 장부의 «판정 못 함» 은 스케줄 출력이다(검사 단계가 아니다) |
| 쓸 수 있는 것이 늘거나 줄었나 | 아니오 — 문서의 꼴은 그대로다 · 새 인자는 도구의 것이다 |
| 기존 표기가 규격 밖이 되나 | 아니오 |
| 읽는 자리가 옮겨졌나 | 아니오 |

- 확신도: 중 — 갈림은 하나다. 새 인자 `--refs-only` 를 «쓸 수 있는 것이 늘었다» 로 읽으면 한 판 올림이다. 따르는 쪽은 그 인자를 몰라도 달라지는 것이 없어(`--sync-refs` 의 기본 동작 그대로) «안 올림» 으로 읽었다 — 물음 5.

## 10. 물음 — 조정자가 정할 것 · 사람에게 물을 것

| 물음 | 권고 | 다른 안 | 누가 |
|---|---|---|---|
| 1 `Q-452` 셋을 어떻게 고치나 | 5 절 1 ~ 3 의 (가) | 각 행의 (나) | 조정자 |
| 2 `Q-453` 둘을 어떻게 고치나 | 5 절 5 · 6 의 (가) | 각 행의 (나) · (다) | 조정자 |
| 3 skill 한 구절 | 넣지 않는다 — 도구 알림 | `worker_side.md` 에 한 구절 · `doc_procedure` Phase 는 같은 물결의 묶음이 들어간 뒤(물결을 가르거나 들이기에서 그 계획서 변경이력 한 줄) | 조정자 — 물결 |
| 4 `--plan` 두 번 | 이 묶음에 넣는다 | 새 대기열 칸 | 조정자 — 범위 |
| 5 판 | 안 올림 | 한 판 올림(새 인자를 «쓸 수 있는 것» 으로 읽음) | 조정자 |

**사람에게 물을 것 — 권고는 «없다»**.
다섯 모두 대기열 행과 기존 규범(`DD-DS-10` · `DD-SK-05` · 계획서 꼴)에서 답이 난다고 읽었다.

## 11. 검증 · 되돌리기

- 걸음 1: `check_docs --file` 설계 넷 · 표면 검토(턴 끝 hook).
- 걸음 2: 3 절의 재현을 시험으로 옮겨 먼저 실패를 보고(고치기 전) 고친 뒤 통과를 본다 · `check_all` 13단계 회귀 전체 · 재현 스크립트를 고친 코드로 다시 돌려 «물결 둘 · 판 올림 둘» 을 본다.
- 되돌리기: 걸음마다 한 커밋 — `git revert <커밋>` 으로 그 걸음만 되돌린다.

## 12. 결과

- 걸음 1 커밋 `2044b3ee`(설계 셋 · 표면 검토 두 문서 물음 2 · 지적 0) · 걸음 2 커밋 `0e1b7e7b`(코드 둘 · 시험 열하나 · 안내서 둘 · Phase 289 · 57) — 둘 다 조정자 AI 세션의 내용 검토 뒤 위임 아래 승인됐다.
- 물음 다섯은 모두 권고대로(조정 쪽 결정 · 사람 위임) · 판 안 올림(들이기에서 다시 판정 — 앞 묶음이 `v8.301` 로 올린 뒤).
- 계획대로 되지 않은 것은 [결과 보고](walkthrough.md)<!--r583493771503--> 가 갖는다 — 시험 인자 묶음 · 안내서 자리 · 재현 스크립트 되돌림 · 추정의 재현 · `candidates` 의 `--plan` · 표면 기록의 때.

## 변경이력

- **2026-11-16 (4차)** — 들이기 단계 — 결과 절 · 닫음(Claude Opus 5.5).

- **2026-11-16 (3차)** — 걸음 2 — 조율표 «자리» 칸을 Phase 289 · 57 링크로(Claude Opus 5.5).

- **2026-11-16 (2차)** — 작업 단계 시작 — 머리글 «결정» 행 · Phase 경로를 장부 번호 289 · 57 로(Claude Opus 5.5).

- **2026-11-16** — 착수(계획 단계) — 임시 복제본에서 결함 다섯을 재현하고(넷 + `--plan` 두 번) 원인 · 고칠 안 · 사슬 층 · 물음 다섯을 적었다(Claude Opus 5.5).

## 용어 요약표

| 용어 | 쉬운 설명 |
|---|---|
| 계획서 파서 | 장부가 계획서 머리글 표에서 변경 대상 · 의존 · 판 올림을 읽는 함수들 |
| 정규화 | `documents/../skills/a.md` 를 `skills/a.md` 처럼 `..` 없는 한 꼴로 맞추는 것 |
| 첫 마디 | 칸에서 첫 « — » 앞의 말 — 판 올림 여부를 거기서만 읽는다 |
| `--refs-only` | 참조만 맞추고 공유 Tag 사전은 쓰지 않는 `gen_tags` 의 새 인자(안) |
| 조용히 빠짐 | 오류 없이 입력 일부가 버려지는 것 — 이 묶음이 고치는 결함의 공통 꼴 |
