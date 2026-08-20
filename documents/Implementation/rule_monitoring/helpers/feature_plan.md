---
type: feature_plan
updated: 2026-08-17
status: draft
implements: [DD-RM-10]
source:
  - documents/SDD/rule_monitoring/06_helper.md
---

# helper 도구 — 계획

| 항목 | 내용 |
|------|------|
| **무엇인가** | 감시 층이 **보고만** 하는 자리 밖에서 **문서를 맞추는** 도구들 |
| **상위** | [`SDD §helper/normalize_frontmatter`](../../../SDD/rule_monitoring/06_helper.md) · [`SDD §helper/relink_docs`](../../../SDD/rule_monitoring/06_helper.md) — 도구마다 갈린다(체계 §3.4[SDD설명]<!--r426141148480-->) |
| **진척** | [feature_task.md](feature_task.md) |

> **세부 설계는 여기 두지 않는다** — 정본은 [`SDD §helper`](../../../SDD/rule_monitoring/06_helper.md) 다.
> 여기 옮겨 적으면 두 벌이 되어 갈라진다(체계 §4.3[SSOT]<!--r578290112078-->).

> **`implements` 와 `상위` 가 가리키는 것이 다르다** (2026-08-17).
> `상위` 는 이 Feature 의 **설계 문서**(`SDD §helper` — 요구 대응이 없는 자리)이고,
> `implements` 는 이 Feature 가 이행하는 **설계 항목**이다 — `DD-RM-10`[DD-RM-10]<!--r962239496057-->(`SDD` §11 줄끝 · `SR-18`[SR-18]<!--r838906753666-->).
> **두 도구가 그 규칙을 지킨다** — `normalize_frontmatter`·`relink_docs` 가 `write_bytes` 로 쓴다
> (실사고 3회 뒤 고쳤다). 입도가 다르므로 둘을 함께 둔다(체계 §4.2.5[implements]<!--r619387331328-->).

> **이 Feature 는 요구(`SR`)를 이행하지 않는다.** 그래서 `implements:` 가 없다 —
> 결함이 아니라 helper 의 정의다(`SDD §helper` 「검사기와 무엇으로 가르나」).

---

## 1. 무엇을 담나

| 도구 | 하는 일 |
|---|---|
| `scripts/normalize_frontmatter.py` | frontmatter 를 체계 규격에 맞춘다 |
| `scripts/relink_docs.py` | 문서를 옮긴 뒤 경로 참조를 갱신한다 |

**절차의 정본은** [`Guide/doc_migration.md`](../../../Guide/doc_migration.md) **가 갖는다.**
여기는 *"어떤 순서로 고쳐 나가나"* 만 적는다(체계 §3.4.1[SDD분리]<!--r750361799249-->).

## 2. 왜 이 Feature 가 생겼나

`Works/crlf_write_fix/` 가 배치 근거로 *"한 Feature 에 닫히지 않는다"* 를 적었는데,
닫히지 않은 이유는 **담을 Feature 가 없었기 때문**이었다.
체계 §3[문서상세]<!--r854400251458--> 333행이 열어 둔 예외(*"존재하지 않는 Unit 을 지어내야 한다"*)로 빠져나간 것이다.

**이 Feature 가 그 예외를 닫는다.** 경위: [`Works/helper_layer/`](../../../Works/helper_layer/walkthrough.md)

## 3. 어떤 순서로 고쳐 나가나

**계획된 Phase 는 없다.** 이 Feature 는 **사건 구동**이다 —
두 도구를 실제로 손볼 일이 생길 때 `Work_Task.md` 에 Phase 를 더한다.

> **골격이 아니다.** 담을 실물 2건이 이미 있고 이력도 1건 있다(아래 진척).
> 앞으로 할 일을 지어내 적지 않는 것뿐이다.

## 4. 경계 — 여기 아닌 것

| 무엇 | 어디로 |
|---|---|
| 검사기·hook (대응 `SR` 이 있다) | `doc_checker` · `relation_checkers` · `hooks` |
| 둘 이상 Unit 에 걸치는 helper | 공통 층 — **아직 없다**(`SDD §helper` 「두 Unit 에 걸치는 것」) |
| 마이그레이션 **절차** | [`Guide/doc_migration.md`](../../../Guide/doc_migration.md) |

---

## 변경이력

> **번호 대조**(2026-08-20) — 아래 이력 중 **`gen_tags` 관련 Phase 11~17** 은
> **그때의 번호**다. 그 12건은 [`tag_tool/gen_tags`](../../tag_tool/gen_tags/feature_task.md) 로 옮겨
> 거기서 **`01`~`12`** 가 됐다(`06`→`01` … `17`→`12`).
> **본문은 고치지 않는다** — 기록이므로 이 줄이 대조표 노릇을 한다(작업 원칙 `WP-21`).
> 옮긴 이유: `gen_tags` 는 **helper 가 아니다**([`SDD §helper`](../../../SDD/rule_monitoring/06_helper.md)).

- **2026-08-19 (5차)** — **코드 span 안의 절 번호도 따라간다**([Phase 17](../../tag_tool/gen_tags/feature_task/phase_12.md)).
  `v8.95` 가 열쇠를 span 밖으로 뺀 뒤 **161건**이 «번호를 못 고치는» 상태였다.
  **열쇠가 밖에 있다는 것이 실마리였다** — 그것으로 지금 번호를 찾아 span 안을 맞춘다.

- **2026-08-19 (4차)** — **병기된 설계 항목을 보게 했다**([Phase 16](../../tag_tool/gen_tags/feature_task/phase_11.md)).
  「절 제목」 패턴이 여는 괄호 바로 뒤만 인정해 `DD-RM-03`[DD-RM-03]<!--r198367223677-->·`DD-RM-04`[DD-RM-04]<!--r782887839036--> 가 **사전에 못 들어갔다.**
  **정의처 줄 보호도 함께 넣었다** — 닻이 줄 끝에 오는 계열에서 참조 열쇠가 겹쳐 붙었다(54줄 복구).
  `검사 D11` 의 이중 계수도 그 원인이었다 — **17 → 0**.

- **2026-08-19 (3차)** — **ID 인용에 열쇠를 붙인다**([Phase 15](../../tag_tool/gen_tags/feature_task/phase_10.md)).
  제외 넷을 세웠다 — 정의처 · **frontmatter** · **링크 목적지** · 자리표시자.
  **앞의 둘은 실제로 깨뜨린 뒤에 알았다**(frontmatter 52줄 · 링크 22곳). 둘 다 «기계가 읽는 자리» 다.
  참조 집계도 고쳤다 — 닻이 심긴 ID 는 열쇠로 세야 한다.

- **2026-08-19 (2차)** — **닻을 `documents/` 밖에서도 읽는다**([Phase 14](../../tag_tool/gen_tags/feature_task/phase_09.md)).
  `WP` 의 집이 `profiles/` 라 `ANCHOR_DIRS` 를 열었고, **닻 우선**으로 선언 모양과의 중복을 없앴다.
  `ADR` 은 frontmatter 에 주석을 못 넣어 **H1 제목**도 정의처로 읽는다(`v8.92`). 시험 3건 · 전체 491 통과.

- **2026-08-19** — **동기화 범위를 넓히고 제외 표시를 붙였다**([Phase 13](../../tag_tool/gen_tags/feature_task/phase_08.md)).
  `gen_tags --sync-refs` 의 대상에 `profiles/`·`directives/` 를 넣었다 — 판정은 **「배포되는가」**(`DD-DS-06`[DD-DS-06]<!--r455034603227-->).
  사람이 붙이는 `<!--tag:skip-->` 로 **예시와 가리킴을 가른다**. 시험 3건 · 전체 488 통과.

- **2026-08-19 (9차)** — **`--sync-refs` 로 넓혔다**([Phase 12](../../tag_tool/gen_tags/feature_task/phase_07.md)).
  대상에 `documents/` 를 넣어 **3,015건**을 붙였다(626 파일).
  예외 셋을 두었다 — 「대상」 행 · **생성물 색인**(무한 왕복) · 닻 없는 번호 53건.

- **2026-08-18 (8차)** — **열쇠를 숨은 번호로 뒤집었다**([Phase 11](../../tag_tool/gen_tags/feature_task/phase_06.md)).
  7차가 **절 번호를 열쇠**로 삼아 이름만 채웠는데, 그러면 절이 이사해도 `§1.2` 가 틀린 채 남는다.
  **절 번호는 「자리」의 이름이고 숨은 번호는 「내용」의 이름이다** — 자리는 비었다가 다시 찬다.
  마이그레이션은 도구가 했다(126곳 · 손으로 고친 곳 0).

- **2026-08-18 (7차)** — **`SKILL.md` 의 절 이름을 사전이 채운다**([Phase 10](../../tag_tool/gen_tags/feature_task/phase_05.md)).
  `체계 §3.8.3`[구성]<!--r478213905566--> → `체계 §3.8.3`[구성]<!--r478213905566-->. **절 번호가 열쇠이고 이름은 파생값**이라 사전이 바뀌면 따라온다.
  `_live_text()` 의 docstring 이 *「길이는 유지」* 라 적혀 있었으나 **줄 수만** 유지한다 —
  그 말을 믿고 문자 인덱스로 치환했다가 표가 깨졌다. 줄 단위로 고치고 docstring 도 바로잡았다.

- **2026-08-18 (6차)** — **정의처를 계열의 「집」으로 판정한다**([Phase 09](../../tag_tool/gen_tags/feature_task/phase_04.md)).
  같은 ID 가 둘이면 알리고 **exit 1** 을 낸다 — 전에는 첫 자리만 남기고 조용히 버렸다.
  그 검출을 켜자 **정의처 15건이 인용을 가리키고 있던 것**이 드러났다.
  `feature_plan` 의 이행 표와 `SyRS` 의 요구 표가 글자가 같아
  **파일을 읽는 순서가 정의처를 정하고 있었다.** 설계는 `DD-DS-05`[DD-DS-05]<!--r421715615669--> 가 받았다.

- **2026-08-18 (5차)** — **사전이 추적 ID 를 담는다**([Phase 08](../../tag_tool/gen_tags/feature_task/phase_03.md)).
  정의처 패턴 **넷**으로 `SR`·`OC`·`DD`·`IT`·`ADR` **118개**를 뽑는다(`SR-54`[SR-54]<!--r709669863690--> · `DD-DS-05`[DD-DS-05]<!--r421715615669-->).
  **번호를 매번 새로 뽑지 않는다** — 무작위라 사전이 매 실행에 바뀐다.
  곁들여 **생성물 색인을 폭 검사에서 뺐다** — `CHANGELOG.md` 가 이미 83%였다.
  앞 문서화는 조율형 [`tag_id_index`](../../../Works/tag_id_index/work_plan.md) 이 갖는다.

- **2026-08-18 (4차)** — **사전을 발견된 모든 자리에 만든다**([Phase 07](../../tag_tool/gen_tags/feature_task/phase_02.md)).
  `documents/` 아래 `Tag.md` 를 **발견**해 전부 갱신하고, **파일 열과 머리글 링크만**
  그 사전 자리 기준 상대경로로 만든다(`SR-53`[SR-53]<!--r500305489772--> · `DD-DS-04`[DD-DS-04]<!--r422655843319--> · 체계 `v8.83`).
  **`검사 E3` 가 머리글 링크를 그 자리에서 잡았다** — 표만 고치면 중첩 사전에서 깨진다.
  앞 문서화는 조율형 [`tag_dictionary_scope`](../../../Works/tag_dictionary_scope/work_plan.md) 이 갖는다.

- **2026-08-18 (3차)** — **Tag 사전 생성기를 만들었다**([Phase 06](../../tag_tool/gen_tags/feature_task/phase_01.md)).
  닻을 훑어 `documents/Tag.md` 를 낸다 — 번호가 **읽는 화면에 안 보이므로**
  참조를 «쓸 때» 찾는 창구가 필요하다(체계 §4.3.2[Tag규격]<!--r813540782699--> · `v8.82`).
  **코드 펜스 안은 세지 않는다** — 규격 문서가 자기 예시로 사전을 오염시킨다.
  앞 문서화는 조율형 [`tag_identifiers`](../../../Works/tag_identifiers/work_plan.md) 이 갖는다.

- **2026-08-16 (2차)** — **`type_from_path` 가 회수된 값을 만들고 있었다**([Phase 04](feature_task/phase_04.md)).
  폴더로 유도해 `plan`·`log`·`report` 를 내놓았다 — 같은 날 회수된 값이다.
  **한 번 돌리면 방금 붙인 732건이 옛 값으로 되돌아간다.**
  `hook H3` 가 환기하고 `doc-trace` 가 찾았다 — **같은 규격을 두 파일이 각자 구현**하던 대가다.

- **2026-08-16** — **`normalize_frontmatter` 의 `status` 집합화**([Phase 03](feature_task/phase_03.md)).
  `withdrawn` 을 걷고 값 판정을 **원소마다** 로 바꿨다 —
  통째로 비교하면 규격이 허용한 `[closed, corrected]` 를 **본문으로 옮겨 버린다.**

- **2026-08-09 (2차)** — 상위 표기를 **`SDD §helper/<도구>`** 로 고쳤다(체계 §3.4[SDD설명]<!--r426141148480--> 규격).
  「승격」 규칙은 `SDD §helper` 가 갖게 되어 여기서 반복하지 않는다.

- **2026-08-09** — 최초 작성. `SDD §8` 신설과 함께 Feature 를 열었다.

## 용어 요약표

| 용어 | 쉬운 설명 |
|------|-----------|
| helper | 감시 층의 대상을 **고치는** 도구. 검사기는 보고만 한다 |
| 사건 구동 | 미리 Phase 를 짜지 않고 **일이 생길 때** 더하는 방식 |
| Feature | Unit 안의 기능 단위. 코드 이력이 쌓이는 자리 |
