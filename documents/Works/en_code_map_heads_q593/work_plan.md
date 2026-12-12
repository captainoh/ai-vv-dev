---
type: work_plan
updated: 2026-12-12
status: closed
tag: t180245800404
---

# 박제 지도 색인 생성기가 en 루트에도 표 머리를 문서 언어로 쓴다 `Q-593` — 계획

> **작업 단계를 마쳤다 — 계획은 승인됐다(2026-12-12 · 사람의 원문 «모두 권고대로» · 물음 1 ~ 5 권고).** 다음 멈춤은 «다 판 올림» 이다.

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **대기열** | `Q-593` — 착수 때(2026-12-12) 예정 행을 지우고 닻을 이 문서 1 절 제목으로 옮겼다 · 등록 때의 행 전문은 커밋 `891f74bbd` 의 `documents/Project_Task.md` 가 갖는다 |
| **이 걸음** | 작업 단계 마침 — 설계 승인(사람의 원문 «다 SDD 승인» · 낱말 권고대로 — 조정자 전달) → 낱말표 · 생성기 · 시험 · Phase · 신선도 → 멈춤 «다 판 올림» · 안내 한 줄(물음 5)은 넣지 않았다 — 진척 5차 결과 |
| **승인** | 2026-12-12 · 사람의 원문 «모두 권고대로»(조정자 전달 — 조정자가 «가 · 나 · 다 계획과 cf v8.340 을 모두 권고대로 할까요?» 로 묻고 «다 계획 승인 — 물음 1~5 권고대로» 로 읽었다고 사람에게 밝혔다) — 물음 1 칸 값 넣음 · 2 Phase 둘 · 3 영어 낱말 권고안(확정은 «다 SDD 멈춤» 에서 다시 묻는다) · 4 (가) 올림 · 판 거름 표에 안 적음(판 걸음은 «다 판 올림» 멈춤에서 다시 받는다) · 5 안내 한 줄 넣음 |
| **변경 대상** | 계획 단계 — `documents/Works/en_code_map_heads_q593/work_plan.md` · `documents/Works/en_code_map_heads_q593/work_task.md` · `documents/Works/en_code_map_heads_q593/walkthrough.md` · `documents/Project_Task.md`(«진행 중» 한 줄 · 착수 때 예정 행 지움) |
| **변경 대상** | 작업 단계(2026-12-12 승인 — 물음 1 · 2 · 3 권고) — `scripts/struct_vocab/ko.json` · `scripts/struct_vocab/en.json` · `scripts/struct_words.py`(`TABLE_HEADS` 한 행) · `scripts/gen_code_map_index.py` · `tests/test_gen_code_map_index.py` · `documents/SDD/020_SDD_rule_monitoring/220_structural_words.md`(22.5 절 `DD-RM-91` 두 행 · «확인할 자리» 줄) · `documents/SDD/020_SDD_rule_monitoring/CHANGELOG.md` |
| **변경 대상** | 작업 단계 — Phase(번호는 장부) `documents/Implementation/documentation_system/seed_tool/feature_task/` · `documents/Implementation/documentation_system/seed_tool/feature_task.md` · `documents/Implementation/documentation_system/seed_tool/feature_plan.md`(변경이력 줄) · `documents/Implementation/rule_monitoring/doc_checker/feature_task/` · `documents/Implementation/rule_monitoring/doc_checker/feature_task.md` · `documents/Implementation/rule_monitoring/doc_checker/feature_plan.md`(변경이력 줄) |
| **변경 대상** | 작업 단계 — 신선도 기준선 `documents/.doc_provenance.json`(읽고 판정한 쌍만 — 4.4) · 안내 `skills/doc-work/references/tag_generators.md`(물음 5 승인 — 한 줄) |
| **변경 대상** | 판 걸음(물음 4 (가) 승인 · «다 판 올림» 멈춤에서 다시 받는다) — `.doccheck.json` · `documents/documentation_system/CHANGELOG.md` · `documents/documentation_system/Changelog/`(새 판 파일 — 이름의 판 번호는 장부) · `documents/documentation_system/migration_table.md` |
| **변경 대상** | 닫기 — `documents/Works/en_code_map_heads_q593/work_plan.md` · `documents/Works/en_code_map_heads_q593/work_task.md` · `documents/Works/en_code_map_heads_q593/walkthrough.md` · `documents/Project_Task/completed_871_900/entry_2026-12-12_q592_en_seed_words.md`(`Q-593` 닻을 가리키는 유일한 곳 — 닻이 파일 닻이 되면 `--sync-refs` 가 경로를 붙인다 · 2026-12-12 `gen_tags --context r767495334769` 조회 1건 · 닫기 직전에 다시 조회) |
| **들이기 단계에서 고칠 공유 파일** | `documents/Project_Task.md`(«진행 중» 줄 지움) · `documents/Project_Task/completed_871_900.md` · `documents/Project_Task/completed_871_900/`(새 완료 항목 — 차수는 들이기 때) · `documents/Tag.md` · `documents/documentation_system/Tag.md` · `documents/Works/README.md` · `documents/metrics.md` |
| **제공 · 필요** | 제공 — 구조 낱말표의 표 머리 갈래 `table_head.code_map_index.*`(여섯 칸) · 칸 값 `value.code_map.unknown`(물음 1) · 필요 — `struct_words.table_head` · `struct_words.table_heads` · `struct_words.written` · `struct_words.TABLE_HEADS`(이미 있다 · 880 · 882차) |
| **사슬 층** | 설계(`SDD`) 한 층 — `DD-RM-91` 의 «생성기가 쓰고 다시 찾는 표 머리» 행에 박제 지도 색인을 더한다(3 절) · 요구 · 운용 · 시험 계획은 고치지 않는다(권고 · 3 절) |
| **사슬 항목** | 고치는 것 `DD-RM-91` · 신설 없음 |
| **판 올림 예측** | 올림 — 물음 4 (가) 승인 · 판 번호 `v8.344` 예상(가 · 나 묶음은 판을 올리지 않는다 — 조정자 전달) · 판 거름 표(`STEP_SINCE`)에는 적지 않는다 · 판정은 «다 판 올림» 멈춤에서 다시 받는다 |
| **검사 무게** | 보통 — 생성기 하나 · 구조 낱말 모듈 · 시험 둘 · 설계 문서 하나 · `check_all` 13단계(회귀 시험)가 돈다 |
| **필요한 번호** | 장부 발급(2026-12-12 · 조정자 · 물결 3) — `Phase-documentation_system.seed_tool-23` · `Phase-rule_monitoring.doc_checker-332` · 판 번호 `v8.344` 예상(판 걸음에서) · 완료 차수 1(들이기 때) · 요구 · 시나리오 · 설계 항목 · 시험 항목 · 대기열 신설 0 |
| **겹침** | 장부가 겹침을 넘겨 열었다(2026-12-12 · 사유: `Project_Task.md` 는 들이기 순서 가 → 나 → 다로 푼다 · `doc_checker/feature_plan.md` 는 가 묶음이 물음 1 (가)로 고치지 않아 건드리지 않는다 — 조정자 전달) · 판 걸음 파일은 이 묶음만 판을 올린다(조정자 전달) |
| **작업 폴더** | 떼어 낸 작업 폴더 `<data>\0.spec_worktrees\aas-worker-20261212-4` · 가지 `aas-worker-20261212-4` · 바탕 `891f74bbd`(원래 작업 폴더 `main` 과 같다 · 판 `v8.343`) · 병렬 가지(묶음 다 · 들이기 차례 가 → 나 → 다 의 마지막) |
| **자리 판정** | `doc-place` 1-b단계 «이 작업으로 종료되나» — 종료된다(생성기 하나의 표 머리를 고치고 끝난다) → `Works/<issue>/` · 병렬 묶음의 계획 단계는 `Works/<issue>/` 에 둔다(규격 [묶음병렬]<!--r397045887537-->) |
| **진척** | [work_task.md](work_task.md)<!--r361160872829--> · 결과는 [walkthrough](walkthrough.md)<!--r494035413982--> |
| **작성** | 2026-12-12 · Claude Opus 5.5(작업자 AI 세션 aas_worker_20261212_4 · 떼어 낸 작업 폴더) |

---

## 1. 대기열 `Q-593` — 무엇을 바라나

**대기열 행의 요지**(행 전문은 커밋 `891f74bbd` 의 `documents/Project_Task.md`):

- `gen_code_map_index.py` 는 표 머리(«Unit · 주제 · 최신 판 …»)를 한국어 글자로 박아 쓰고 그 글자로 다시 찾는다.
- 그래서 박제 지도(`Analysis/code_map/`)를 둔 en project 에서 표 머리가 한국어로 남는다 — 심는 도구는 그 표를 심지 않는다.
- 근거: 882차 계획서 9 절 물음 4(2026-12-12 · 사람의 답 «모두 권고대로») — 심는 도구의 일이 아니라 그 묶음 밖에 두었다.
- 방안: 882차의 `table_head.*` 갈래 꼴 — 쓰기는 문서 언어로, 다시 찾기는 두 꼴을 다 받는다(설계 `DD-RM-91` «생성기가 쓰고 다시 찾는 표 머리» 행).
- 트리거: en project 가 박제 지도를 처음 둘 때 · 또는 `gen_code_map_index` 를 다른 일로 고칠 때(사건 트리거) — 아직 서지 않았다.

**사람의 원문**(2026-12-12 · 조정자 전달): «세 묶음 병렬로» · «일곱 모두 띄워».

**조정 쪽 판단**(사람의 원문이 아니다): Q-593 ~ Q-596 세 묶음 병렬 — 가 Q-595 · Q-596 / 나 Q-594 / 다 Q-593 · 들이기 가 → 나 → 다 · 위임 없음 · 트리거가 안 선 것도 사람이 알고 연다.

### 1.1 목적이 아직 살아 있나 — 살아 있다

- 방안이 그 사이에 섰나(`doc-work §1.6` 차례 1): 안 섰다 — `gen_code_map_index.py` 는 바탕 `891f74bbd` 에서 머리 `TABLE_HEAD` 를 한국어 글자로 둔다.
  구조 낱말표에 이 표의 갈래(`table_head.code_map_index.*`)가 없다.
  근거: 2 절 재현 · `scripts/struct_vocab/ko.json` 의 `table_head.` 이름 목록.
- 트리거(차례 2): 안 섰다 — 이 저장소 밖에서 박제 지도를 둔 en project 는 2026-12-12 까지 보고된 것이 없다.
  사람이 그것을 알고 열었다(1 절 조정 쪽 판단).
- 결과: 지금 고치면 그 project 가 첫날부터 문서 언어 머리를 받는다 · 고치지 않으면 첫 en 지도가 한국어 머리로 시작한다.

## 2. 재현 — 지금 무엇이 남았나

### 2.1 스냅샷(2026-12-12 · 바탕 `891f74bbd`) — en 루트의 박제 지도 색인

**재현 길** — 스크래치 폴더에 git 저장소 하나 · `.doccheck.json` 에 `doc_language: en` · 씨앗 `documents/Analysis/code_map/README.md`(제목 · `## Index` · `## Change History` · `## Glossary`) · 지도 둘(`basis_commit` 이 이력에 있는 것 하나 · 없는 것 하나) → `python scripts/gen_code_map_index.py --root <그 폴더>`.

| 무엇 | 결과 |
|---|---|
| 첫 실행 | 표 머리가 한국어 — `\| Unit \| 주제 \| 최신 판 \| 이전 판 \| 기준 커밋 \| 그 뒤 바뀐 근거 파일 \|` · 알림 줄은 영어(`index updated`) |
| 칸 값 | 기준 커밋을 이력에서 못 찾은 행의 수가 한국어 `알 수 없음` |
| 사람이 표 머리를 영어로 고친 뒤 다시 실행 | `--check` 가 «어긋난다» 로 운다 → 실행하면 영어 머리 표를 그대로 둔 채 그 아래 한국어 머리 표를 새로 넣는다 — **표가 두 벌이 된다** |
| 씨앗의 표 뒤 자리 | 문서 언어 절 이름(`## Change History`)을 받는다 — 880차 이후 이미 두 꼴이다 · 이 묶음의 일이 아니다 |

- 확신도: 직접 돌려 보았다(2026-12-12 · 스크래치 폴더 `repro_en`).
- 첫 시도에서 씨앗 절을 `## Changelog` 로 적어 표가 `## Glossary` 앞에 들어갔다 — 영어 절 이름이 `Change History` 라 결함이 아니라 재현 쪽 실수였다.

### 2.2 누가 이 낱말을 다시 찾나 — 생성기 자신뿐

882차 결과 보고 1.1 절의 교훈(«행 전체로 훑으면 첫 칸만 보는 비교가 빠진다»)대로 **낱말 하나씩** `scripts` · `hooks` · `tests` · `install` 을 훑었다(`grep -rnF`, `.py` · `.ps1` · `.sh` · `.json`).

| 훑은 낱말 | 생성기 밖에서 찾은 것 |
|---|---|
| `\| Unit \|` · `최신 판` · `이전 판` · `그 뒤 바뀐` · `근거 파일 \|` | 없다 |
| `주제` · `기준 커밋` | 알림 문장 · 주석뿐 — 표를 찾는 코드가 아니다(`messages/ko.json` · `sweep_candidates.py` · `export_public.py` 주석 · 시험 설명문) |
| `알 수 없음` | `tests/test_gen_code_map_index.py` 의 기대값 한 줄(`\| \`deadbeef\` \| 알 수 없음 \|`) · 나머지는 `G.UNKNOWN` 을 쓴다 |
| `TABLE_HEAD` · `UNKNOWN` · `split_seed` · `written_counts` | `tests/test_gen_code_map_index.py` 만 이 생성기의 것을 쓴다 — 다른 `TABLE_HEAD` 는 다른 생성기의 자기 상수다 |
| `code_map_index` · `gen_code_map` | 문서 종류 목록(`check_docs.py` · `gen_tags.py` 의 생성물 목록) · `check_all.py` 단계 표 · 알림 사전 — 표 머리를 읽지 않는다 |

- 결과: 표 머리를 다시 찾는 곳은 생성기 안의 두 함수 — `written_counts`(적힌 수를 둘 때) · `split_seed`(옛 표를 자를 때)다.
  둘 다 `TABLE_HEAD in cur` 로 한 꼴만 찾는다 — 2.1 의 «표 두 벌» 이 거기서 난다.
- `검사 D60` 은 박제 지도를 가리키는 링크를 보지 색인의 표 머리를 읽지 않는다.
- 생성기 함수를 바꿔 끼우는(mock) 시험은 없다 — `tests/test_gen_code_map_index.py` 는 생성기를 실제로 부른다.
- 확신도: 낱말 하나씩 훑은 결과다 — 생성기 밖에서 열 이름을 글자로 비교하는 코드는 찾지 못했다.

### 2.3 고치는 길 — 880 · 882차 갈래를 그대로 쓴다

- 구조 낱말표(`scripts/struct_vocab/ko.json` · `en.json`)에 갈래 `table_head.code_map_index.{unit,topic,latest,earlier,basis,changed}` 를 더한다 — 차례는 `struct_words.TABLE_HEADS` 의 새 행이 갖는다.
- 생성기는 `SW.table_head("code_map_index")` + 구분 행으로 **쓰고**, `SW.table_heads("code_map_index")` 의 두 꼴(문서 언어 · 한국어)로 **다시 찾는다** — `gen_work_task_index.py`(882차)와 같은 꼴이다.
- 칸 값 `알 수 없음` 은 «생성기가 쓰기만 하는 낱말» 이다(물음 1) — `value.code_map.unknown` 이름으로 고른다.
  적힌 수를 둘 때는 숫자 칸만 담으므로 다시 찾지 않는다.
- `struct_words.localize` 는 `TABLE_HEADS` 의 모든 갈래를 행 «전체» 로만 맞댄다 — 이 표 머리는 심는 작성예시에 없어 심는 출력은 바뀌지 않는다(확신도: `templates.md` 의 박제 지도 예시에 이 표 머리가 없음을 보았다).
- 한국어 루트는 바이트 그대로여야 한다 — 쓰는 낱말이 지금 글자와 같다.

### 2.4 함께 본 것 — 이 저장소의 지도 색인

- 이 저장소의 `documents/Analysis/code_map/README.md` 는 한국어 루트라 머리가 그대로다.
- 지도 `020_rule_monitoring/checks_2026-11-08.md` 의 `covers` 에 `scripts/struct_words.py` 가 있다 — 기준 커밋 `56b6b650` 뒤 이미 바뀐 파일이라 수(14)가 늘지 않는다.
  `covers` 에 `scripts/gen_code_map_index.py` · `scripts/struct_vocab/` 를 적은 지도는 없다.
  확신도: `git diff --name-only 56b6b650 -- scripts/struct_words.py` 와 `covers` 목록으로 보았다 — 작업 단계에서 생성기를 다시 돌려 확인한다.

## 3. 사슬 판정

`doc-work §1.3` 의 판정 한 줄 — 끝나면 시스템이 하는 일이 달라지나.
달라진다 — en 루트의 박제 지도 색인이 문서 언어 머리로 쓰이고 두 꼴을 받는다.

| 층 | 판정 | 근거 |
|---|---|---|
| `OCD` | 고치지 않는다 | 새 역할 · 새 흐름이 없다 — 박제 지도를 그리는 운용은 그대로다 |
| `SyRS` | 고치지 않는다 | [SR-231]<!--r558831521414--> · [SR-232]<!--r196314130291--> 가 «검사 · 생성기가 읽는 정의 밖 낱말을 문서 언어로» 를 이미 요구하고, 880 · 882차도 같은 판정으로 설계만 고쳤다 — 넓히지 않는다 |
| `SDD` | 고친다 — `DD-RM-91` | 22.5 절 «생성기가 쓰고 다시 찾는 표 머리» 행이 표를 하나씩 이름으로 적는다 — 박제 지도 색인의 표 머리를 더한다 · «확인할 자리» 줄의 생성기 목록에 `gen_code_map_index.py` 를 더한다 |
| `SDD` — `DD-DS-33` | 고치지 않는다 | 색인의 규범(무엇을 세나 · «알 수 없음» 이어야 한다)은 그대로다 — 낱말의 언어는 `DD-RM-91` 이 갖는다 · 원천 파일이 바뀌어 신선도가 그 쌍을 알리면 읽고 판정한다(4.4) |
| 시험 계획 | 고치지 않는다 | 되풀이되는 접점 시험이 새로 생기지 않는다 — 회귀 시험만 더한다 |

- 결과: 사슬 층 하나(`SDD`) — 그 층에서 멈춘다(멈춤 «다 SDD 멈춤»).
- 확신도: 880 · 882차 선례와 같은 결이라 높다 — 사람이 «요구까지» 로 답하면 `SyRS` 부터 연다.

## 4. 무엇을 바꾸나

### 4.1 구조 낱말 — `scripts/struct_vocab/ko.json` · `en.json` · `scripts/struct_words.py`

| 이름 | 한국어(지금 글자) | 영어(권고 — 물음 3) |
|---|---|---|
| `table_head.code_map_index.unit` | Unit | Unit |
| `table_head.code_map_index.topic` | 주제 | Topic |
| `table_head.code_map_index.latest` | 최신 판 | Latest |
| `table_head.code_map_index.earlier` | 이전 판 | Earlier |
| `table_head.code_map_index.basis` | 기준 커밋 | Base commit |
| `table_head.code_map_index.changed` | 그 뒤 바뀐 근거 파일 | Covered files changed since |
| `value.code_map.unknown`(물음 1) | 알 수 없음 | unknown |

- `TABLE_HEADS` 에 `"code_map_index": ("unit", "topic", "latest", "earlier", "basis", "changed")` 한 행 — «생성기가 다시 찾는다» 묶음에 둔다.
- 영어 낱말을 고른 차례(`DD-RM-91` «영어 낱말을 고르는 차례»): en 알림 사전이 이미 «기준 커밋» 을 `base commit` 으로(`gen_code_map.keep_count`) · «알 수 없음» 을 `unknown` 으로 부른다 · 나머지는 짧은 이름꼴이다.
  «판» 은 여기서 지도의 날짜판이라 규격의 판(`edition`)과 뜻이 갈린다 — 그래서 `Latest` · `Earlier` 로 짧게 둔다.

### 4.2 생성기 — `scripts/gen_code_map_index.py`

- `TABLE_HEAD` 상수를 «한국어 꼴» 로 남기고(옛 표 · 시험이 쓴다) 쓰는 머리는 `table_head()` 함수가 문서 언어로 낸다 — `gen_work_task_index.py` 와 같은 꼴.
- `written_counts` · `split_seed` 는 `table_heads()` 의 두 꼴을 차례로 찾는다 — 먼저 찾은 꼴로 자른다.
- `build` 의 `UNKNOWN` 은 `SW.written("value.code_map.unknown")` 으로 고른다(물음 1) — 묶기는 `main` 의 `SW.bind_root(top)` 뒤다.
- 표 앞 · 표 뒤 · 적힌 수를 두는 규칙은 그대로다(`DD-DS-33`).

### 4.3 설계 — `documents/SDD/020_SDD_rule_monitoring/220_structural_words.md` 22.5 절

- «생성기가 쓰고 다시 찾는 표 머리» 행 — 표 목록에 «박제 지도 색인의 표 머리(`Analysis/code_map/README.md` · 씨앗이 있는 루트만)» 를 더하고 사람의 원문을 단다.
- 같은 절 «확인할 자리» 줄 — 생성물에 쓰는 자리에 `gen_code_map_index.py` 를 더한다.
- `documents/SDD/020_SDD_rule_monitoring/CHANGELOG.md` 에 한 줄.

### 4.4 신선도 — 읽고 판정한 쌍만

원천이 바뀌면 알릴 쌍(2026-12-12 `source:` 목록 조회):

| 문서 | 원천 | 볼 것 |
|---|---|---|
| `documents/SDD/040_SDD_documentation_system/036_code_map_undecided.md` | `scripts/gen_code_map_index.py` | `DD-DS-33` 의 규범이 그대로인가 |
| `documents/SDD/040_SDD_documentation_system/031_seed.md` | `scripts/struct_words.py` | 심는 규범이 그대로인가(`localize` 동작은 바뀌지 않는다) |
| `documents/SDD/020_SDD_rule_monitoring/032_hook_answer.md` | `scripts/struct_words.py` | 답변 측정의 표지 사전이 그대로인가 |

- 쌍마다 읽고 판정한 뒤 `--file <문서> --source <원천> --update` 를 한 번씩 돌린다 — 묶어 돌리지 않는다.

### 4.5 Implementation — Phase(물음 2)

- 권고: 두 Phase — `documentation_system/seed_tool`(구조 낱말표 · `TABLE_HEADS` — 880 · 882차가 같은 자리에 두었다) · `rule_monitoring/doc_checker`(생성기 — 이 생성기를 들인 Phase 269 ~ 273 의 Feature 다).
- 이 생성기를 받는 Feature 의 정본: `rule_monitoring/doc_checker` — 근거 `doc_checker/CHANGELOG.md` 의 Phase 269 줄 · Phase 269 ~ 273 · 305 가 이 생성기를 다뤘다.
- 각 Feature 의 진입점 색인은 `gen_work_task_index.py` 로 다시 만들고, 계획서 변경이력에 «열었다 · 닫았다» 줄을 단다.

### 4.6 안내서 — 물음 5

- `skills/doc-work/references/tag_generators.md` 의 생성기 차례 아래 «표 머리는 그 루트의 문서 언어로 쓴다» 문단이 발췌 색인 · 완료 표 · 사슬 집계 · Phase 목록 · `Works` 색인의 갈래를 적는다 — 박제 지도 색인만 빠지게 된다.
- `documents/Guide/system_internals.md` · `documents/Guide/invocation_map.md` · `skills/doc-verify/references/check_all_steps.md` 는 이 생성기를 이름과 단계로만 부른다 — 명령 · 인자가 바뀌지 않아 고치지 않는다.
- **판단(2026-12-12 · 작업 단계)** — 위 첫 줄은 틀렸다: `tag_generators.md` 에 그 문단이 없다. 그 문단은 `documents/Guide/system_internals/043_generator_deep_dive.md`(계획 밖)에 있고, 그 문서는 이 생성기를 다루지 않는다 — 빠진 자리가 없어 넣지 않았다. 사람의 원문 «판 올림 · 안내 안 넣음»(2026-12-12 · 조정자 전달 «다 안내 넣지 않음 승인»).

## 5. 시험

| 시험 | 무엇을 확인하나 |
|---|---|
| `tests/test_gen_code_map_index.py` — en 루트 쓰기 | 표 머리 행이 `SW.table_head("code_map_index", "en")` · 기준 커밋 없는 행의 칸이 `unknown`(물음 1) |
| 〃 — en 루트에서 한국어 옛 표 갈기 | 한국어 머리 표가 있는 씨앗을 돌리면 표가 **한 벌**이고 영어 머리다 · 적힌 수를 두는 규칙(앞 칸이 같은 행)이 한국어 옛 표에서도 선다 |
| 〃 — 한국어 루트 바이트 그대로 | 지금 시험이 그대로 통과한다(`G.TABLE_HEAD` · 기대값 `알 수 없음`) |
| `tests/test_struct_words.py` — 있는 시험 | «모든 표의 모든 칸이 두 언어에 있다» 가 새 갈래를 저절로 받는다 · `tests/test_struct_vocab.py` 가 두 표의 이름 집합을 맞댄다 |

- `check_all` 13단계(회귀 시험)를 뒤에서 돌려 파일로 받고 종료 코드를 따로 남긴다.
- en 루트 재현(2.1)을 작업 단계 끝에 한 번 더 돌린다 — 표 한 벌 · 영어 머리.

## 6. 판 판정 예측

- 권고 (가) 올림 — en 루트의 생성물 꼴이 바뀐다 · 문서 언어가 en 이고 박제 지도를 둔 따르는 저장소는 생성기를 다시 돌리기 전까지 `check_all` 17단계가 운다.
  선례: `v8.343`(882차 — Phase 색인 표 머리) · 판 거름 표(`STEP_SINCE`)에는 적지 않는다(`v8.341` · `v8.343` 과 같은 판단).
- 다른 안 (나) 안 올림 — 박제 지도를 둔 en project 가 아직 없다(1.1 트리거) · 한국어 루트는 바이트 그대로다.
- 확신도: 추정이다 — 판정은 판 걸음에서 `doc-edition §A` 로 한다.
- `doc-edition` 함정 6 과 선례가 갈린 자리(882차 결과 보고 1.5)는 그대로 남는다 — 이 묶음이 풀지 않는다.

## 7. 차례

1. 계획 승인 «다 계획 승인» → 장부 번호(Phase · 판).
2. 작업 단계 — 설계 층(4.3) → 멈춤 «다 SDD 멈춤»(커밋하지 않고 보고 · 표면 검토 직접 회차 뒤).
3. 구조 낱말 · 생성기 · 시험(4.1 · 4.2 · 5) → Phase 둘 · 신선도(4.4) · 안내(4.6) → 커밋.
4. 판 판정 → 멈춤 «다 판 올림» → 판 걸음.
5. 닫기 — 결과 보고 · 계획서 · 진척 `closed`.
6. 들이기(가 · 나 다음) — `main` 합침 → 공유 파일 → 장부 `land` → fast-forward · 배포 · `check_all` · push.

## 8. 되돌리기

- 생성기 · 낱말표 · 시험은 한 커밋이라 그 커밋을 되돌리면 끝난다 — en 루트의 색인은 다음 실행에 한국어 머리로 돌아간다(옛 생성기는 영어 머리를 못 찾아 표 두 벌이 되므로 en 루트의 색인은 손으로 한 벌을 지운다).
- 설계 행은 변경이력 한 줄과 함께 되돌린다.

## 9. 사람에게 물을 것

| # | 물음 | 권고 | 다른 안 |
|:-:|---|---|---|
| 1 | 칸 값 `알 수 없음` 도 문서 언어로 쓰나 | **넣는다** — `DD-RM-91` «생성기가 쓰기만 하는 낱말» 행이 «칸 값» 을 이미 문서 언어로 요구한다(880차 결정) · 이름 `value.code_map.unknown` | 표 머리만 고친다(대기열 행의 글자대로) — 칸 값은 새 대기열 한 행 |
| 2 | Phase 를 몇에 두나 | **둘** — `seed_tool`(낱말표) · `doc_checker`(생성기) — 880 · 882차 선례 | `doc_checker` 하나 — 낱말표도 생성기 Phase 가 갖는다 · `seed_tool` 계획서를 안 건드린다 |
| 3 | 영어 낱말 | **4.1 표대로** — `Unit` · `Topic` · `Latest` · `Earlier` · `Base commit` · `Covered files changed since` · `unknown` — 확정은 «다 SDD 멈춤» 에서 | `Latest map` · `Earlier maps` 처럼 «판» 을 «map» 으로 풀어 쓴다 |
| 4 | 판을 올리나 | **(가) 올림** · 판 거름 표에는 적지 않는다(`v8.341` · `v8.343` 선례) | (나) 안 올림 — 박제 지도를 둔 en project 가 아직 없다 |
| 5 | 안내 `tag_generators.md` 에 한 줄 더하나 | **넣는다** — 생성기마다 표 머리 언어를 적는 문단에서 이 생성기만 빠진다 | 안 넣는다 — 생성기 차례 줄이 이미 있고, 설계 `DD-RM-91` 이 정본이다 |

## 변경이력

- **2026-12-12 (닫기)** — 닫았다 — `Q-593` 닻은 완료 885차 파일이 이었다(1 절 제목에서 걷음)(Claude Opus 5.5).

- **2026-12-12 (6차)** — 4.6 에 물음 5 판단(안내 넣지 않음) — 판 걸음 `v8.344`(Claude Opus 5.5).

- **2026-12-12 (5차)** — 작업 단계 마침 · 이 걸음 · 안내 한 줄을 넣지 않은 까닭은 진척에(Claude Opus 5.5).

- **2026-12-12 (4차)** — 설계 승인 «다 SDD 승인»(낱말 권고대로) · 이 걸음(Claude Opus 5.5).

- **2026-12-12 (3차)** — 계획 승인(사람의 원문 «모두 권고대로» · 물음 1 ~ 5 권고) · 장부 번호 Phase 둘 · 겹침 사유 · 판 예측(Claude Opus 5.5).

- **2026-12-12 (2차)** — 계획 본문 — 목적 · 재현(en 루트 · 낱말 하나씩 훑기) · 사슬 판정(설계만) · 고칠 자리 · 시험 · 판 예측 · 물음 다섯(Claude Opus 5.5).

- **2026-12-12** — 최초 작성(착수 들이기의 첫 꼴 · Claude Opus 5.5).

## 용어 요약표

| 용어 | 쉬운 설명 |
|---|---|
| 착수 들이기 | 병렬 묶음이 계획서를 쓰기 전에 «진행 중» 한 줄과 작업 문서 첫 꼴만 원래 작업 폴더에 먼저 넣는 걸음 |
| 박제 지도 | 그때 코드가 어떤 차례로 돌았나를 적은 코드 읽기 지도(`Analysis/code_map/`) — 고치지 않는다 |
| 박제 지도 색인 | 지도마다 «읽은 시점 뒤로 바뀐 근거 파일 수» 를 모은 생성 표 — `gen_code_map_index.py` 가 쓴다 |
| 표 머리 | 표의 첫 줄(열 이름) — 생성기가 그 글자로 자기 표를 다시 찾기도 한다 |
| 표 머리 갈래 | 구조 낱말표에서 표 하나의 열 이름을 묶은 이름(`table_head.<표>.*`) — 행 전체로만 맞댄다 |
| 칸 값 | 표 칸에 생성기가 쓰는 정해진 낱말(여기서는 «알 수 없음») |
| en 루트 | `.doccheck.json` 의 `doc_language` 가 `en` 인 문서 루트 |
| 닻 | 문서 안 한 자리를 가리키는 숨은번호(`<!--t…-->`) |
| 판 거름 표 | 따르는 저장소의 판이 낮으면 그 단계를 건너뛰게 하는 `check_all` 의 표(`STEP_SINCE`) |
| mock | 시험에서 진짜 함수 대신 가짜를 끼워 넣는 것 |
