---
type: feature_plan
updated: 2026-12-17
status: draft
tag: t682138365086
source:
  - documents/SDD/030_SDD_skills.md
  - skills/doc-work/SKILL.md
  - skills/doc-work/references/skeleton.md
  - skills/doc-work/references/tag_generators.md
  - skills/doc-work/references/worker_side.md
  - skills/doc-work/references/queue_closing.md
  - skills/doc-work/references/staleness_update.md
  - skills/doc-verify/SKILL.md
  - skills/doc-verify/references/check_all_steps.md
  - skills/doc-verify/references/audit_by_hand.md
  - skills/doc-place/SKILL.md
  - skills/doc-trace/SKILL.md
  - skills/doc-migrate/SKILL.md
  - skills/doc-seed/SKILL.md
  - skills/doc-ocd/SKILL.md
  - skills/doc-syrs/SKILL.md
  - skills/doc-sdd/SKILL.md
  - skills/doc-sdd/references/placement.md
  - skills/doc-sdd/references/code_map.md
  - skills/doc-sdd/references/normative_round.md
  - skills/doc-impl/SKILL.md
  - skills/doc-edition/SKILL.md
  - skills/doc-adopt/SKILL.md
  - skills/doc-language/SKILL.md
  - skills/doc-split/
  - skills/doc-coordinate/SKILL.md
  - skills/doc-coordinate/references/handover.md
  - skills/doc-coordinate/references/worker_names.md
  - obsidian/chain-review/src/
  - install/deploy_obsidian_plugin.ps1
implements: [DD-DS-30, DD-SK-01, DD-SK-02, DD-SK-03, DD-SK-04, DD-SK-05,
             DD-SK-06, DD-SK-07, DD-SK-08, DD-SK-09, DD-SK-10, DD-SK-11, DD-SK-12,
             DD-SK-13, DD-SK-14, DD-SK-15, DD-SK-16, DD-SK-17, DD-SK-18, DD-SK-19,
             DD-SK-20, DD-SK-21, DD-SK-22]
---

# 문서 절차 스킬 묶음 — 계획

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **상위** | [스킬묶음](../../../SDD/030_SDD_skills/010_scope.md)<!--r794295322084--> 「문서 절차」 — 그 위는 설계가 가리킨다([체계 §5.9]<!--r333758366061--> 상향 단일) |
| **진척** | [feature_task.md](feature_task.md)<!--r662879854391--> |
| **대상** | `doc-work` · `doc-verify` · `doc-place` · `doc-trace` · `doc-migrate` · `doc-seed`<br>**`doc-ocd` · `doc-syrs` · `doc-sdd` · `doc-impl`** — 사슬 층별 skill(2026-08-23 · 넷째는 08-25)<br>**`doc-edition`** — 규격버전 이행(2026-09-08) · **`doc-adopt`** — 채택 게이트(2026-09-17)<br>**`doc-coordinate`** — 여러 저장소의 일을 나눠 맡기기(2026-10-29 · 조정자 AI 세션 쪽 · 작업자 AI 세션 쪽은 `doc-work` 의 소절)<br>**검토 화면** — 사람이 사슬 문서의 변경을 직접 보는 Obsidian 플러그인 `obsidian/chain-review/`(2026-11-17 · skill 이 아니다 · `doc-coordinate` 가 가리킨다) |
| **만든 경위(박제)** | [`Works/skillization`](../../../Works/skillization/work_plan.md)<!--r196404732546--> (2026-07-29 완료) |
| **작성자** | Claude (Opus 5, 1M context) |

> [!NOTE]
> **이 폴더는 «앞으로» 를 담는다.** 2026-07-29 에 무엇을 왜 만들었는지는
> `Works/skillization` 이 **박제로** 갖는다 — 옮기지 않았다([체계 §6.4]<!--r612884306329--> · v7.22 소급 금지).
> 여기는 *"이 셋이 **지금** 어떻게 분업하고 있나"* 와 앞으로의 변경을 적는다.

---

## 1. 왜 한 묶음으로 두나 [doc_procedure 계획서 §1]<!--t498123476038-->

넷 다 **같은 정본**(문서 관리 체계)을 가리키고 **같이 바뀐다.**

| 스킬 | 답하는 질문 | 언제 부르나 |
|---|---|---|
| `doc-work` | *"무엇을 남겨야 하나"* | 작업 **시작·종료** |
| `doc-place` | *"이 문서를 어디에 두나"* | 새 문서를 만들 때 |
| `doc-verify` | *"결함이 있나, 무엇이 오탐인가"* | 커밋 전·마이그레이션 후 |
| `doc-trace` | *"고친 코드에서 «어느 문서» 를 봐야 하나"* | hook `H3` 발화 · 이름을 바꿨을 때 |
| `doc-migrate` | *"기존 문서를 어떻게 옮기나"* | 다른 project 에 체계를 들일 때 |
| `doc-seed` | *"빈 project 에 무엇부터 만드나"* | 새 project 를 clone 한 직후 |
| `doc-adopt` | *"셋 중 «어느 길» 인가"* | 장치·작업공간·project 상태를 모를 때 |

**갈라 두면 한쪽만 고치게 된다.** 체계 v7.17 에서 실제로 났다 —
`doc-verify` 는 검사 13종, `doc-work` 은 10종이었고 **빠뜨린 3종이 서로 달랐다.**
정본이 불완전해 파생본이 각자 다르게 채운 결과였다.

---

## 2. 이 묶음이 지키는 제약

| 제약 | 내용 |
|---|---|
| **규칙 전문을 베끼지 않는다** | 절 번호로 가리킨다. 베끼면 네 번째 파생본이 된다 |
| **검사 코드 목록은 전수여야 한다** | [체계 §5.6]<!--r111260224460--> 이 정본 — 어느 skill 도 부분집합을 갖지 않는다 |
| **판정을 만들지 않는다** | `doc-trace` 가 후보만 내고 고르지 않는 근거 — `SyRS` [SR-28]<!--r760533883870--> |
| **오탐을 믿고 고치지 않는다** | `doc-verify` 가 못 박은 원칙. 그래서 `--fix` 를 만들지 않았다.<br>2026-08-06 에 **경고 기준선**이 그 원칙의 짝을 얻었다 — 늘었을 때 **정탐이면 고치고 오탐이면 기준선을 올린다**([경고기준선](../../../SDD/020_SDD_rule_monitoring/050_thresholds.md)<!--r571050023468-->) |

---

## 3. 현재 구조 [doc_procedure 계획서 §3]<!--t590603985623-->

```text
skills/
├─ doc-work/SKILL.md      시작·종료 절차 · 3종을 다 만든다(v7.23)
├─ doc-place/SKILL.md     내용으로 배치를 판정 (폴더 이름이 아니라)
├─ doc-verify/SKILL.md    check_docs.py 실행 + 결과 읽기
├─ doc-trace/SKILL.md     고친 코드 → 볼 문서 찾기 (역인덱스·변경 계약·grep)
├─ doc-ocd/ doc-syrs/ doc-sdd/ doc-impl/   사슬 층별 — 그 층에 무엇을 적나
├─ doc-migrate/SKILL.md   문서를 «가진» project 를 옮긴다   ┐ adoption 짝
└─ doc-seed/SKILL.md      문서가 «없는» project 에 심는다   ┘ 게이트가 서로를 가리킨다
```

**앞 넷의 방향이 다르다** — `doc-work` 은 **시간**(앞뒤), `doc-place` 는 **자리**,
`doc-verify` 는 **상태**, `doc-trace` 는 **관계**(코드 → 문서)를 본다.

**사슬 층별 넷은 «어느 층에 적나»** 를 답하고, **adoption 짝 둘은 «남의 project 가 이 체계를 쓰기 시작할 때»** 를 답한다
(adoption — 다른 project 가 이 체계를 쓰기 시작하게 하는 일 · [용어집](../../../glossary.md)<!--r181968203246-->).

> **이 그림이 2026-08-29 까지 «넷» 에 멈춰 있었다** — 그 사이 여섯이 늘었다.
> 목록이라 자동으로 낡는다. 실물은 `skills/` 가 갖고 여기는 **방향만** 적는 것이 맞다.

**사용법은 각 `SKILL.md` 가 정본이다.** 여기 옮겨 적지 않는다.

---

## 4. 변경 이력 — 이 묶음에 무엇이 있었나

| 시점 | 무엇 | 어디에 |
|---|---|---|
| 2026-07-29 | 세 스킬 신설 | [`Works/skillization`](../../../Works/skillization/work_plan.md)<!--r196404732546--> |
| 2026-08-01 | `doc-verify` 에 `--all-roots` + 「고치지는 않는다」 경고 | [`doc_checker`](../../rule_monitoring/doc_checker/feature_task.md)<!--r344324237103--> Phase 13 |
| 2026-08-04 | **`doc-trace` 신설** — [SR-36]<!--r819939602229--> 이 비워 둔 「찾는 절차」 | [`hooks`](../../rule_monitoring/hooks/feature_task.md)<!--r680742804093--> Phase 4 |
| 2026-08-09 | 판정 축을 체계에 맞췄다(`doc-place`·`doc-work`) | [Phase 1](feature_task/phase_01.md)<!--r516577897042--> |
| 2026-08-13 | **`doc-work` 에 「너무 많다」 쪽** — `§1.5` 금지문 · `§2.3` 예정 줄 삭제 · `§5` 한 행 | [Phase 2](feature_task/phase_02.md)<!--r477439109871--> |
| 2026-08-14 | 표기 정리(`W9`·`W2`) · 기호 정의 한 줄 — **내용은 안 바뀌었다** | [`Works/skills_axis_cleanup`](../../../Works/skills_axis_cleanup/walkthrough.md)<!--r417737377135--> |
| 2026-08-29 | **`doc-seed` 신설** — 들이기 짝이 갖춰졌다 · [doc_procedure 계획서 §3]<!--r590603985623--> 그림이 넷에서 열로 | [Phase 171](feature_task/phase_171.md)<!--r177355832758--> |
| 2026-08-29 (2차) | **「언제 부르나」를 `doc-place`·`doc-verify` 에** — 규격 이행 | [Phase 172](feature_task/phase_172.md)<!--r662082184273--> |
| 2026-08-29 (3차) | **`version:` 회수** — 배포 신선도를 해시로 옮겼다(전 skill 16) | [Phase 173](feature_task/phase_173.md)<!--r115367189860--> |
| 2026-08-14 | **걸치는 작업 지목** — `doc-place` 1-b · [doc-work §1.2]<!--r459597609410-->(체계 v8.43) | [Phase 3](feature_task/phase_03.md)<!--r464957836311--> |
| 2026-08-14 | **예정 항목을 닫을 때 볼 것 둘** — 역방향 확인 · 트리거 발동 반영 | [Phase 4](feature_task/phase_04.md)<!--r416238182315--> |
| 2026-08-14 | **[doc-work §2.7]<!--r633340905776--> 을 「근거 diff 를 먼저」로** — 「부분 신선」 | [Phase 5](feature_task/phase_05.md)<!--r514755208880--> |
| 2026-08-27 (2차) | **세 skill 의 규칙 11 을 실물에 맞췄다** — 신설 경위는 «그 문서의 변경이력» | [`Works/requirement_origin_placement`](../../../Works/requirement_origin_placement/walkthrough.md)<!--r871194615260--> |
| 2026-08-27 | **[doc-work §2.3]<!--r546520212205--> 에 「둘째 칸은 목적」 한 줄**(체계 `v8.149`) | [`Works/queue_purpose_column`](../../../Works/queue_purpose_column/walkthrough.md)<!--r197991601473--> |
| 2026-08-14 | 두 skill 절에 **`check_all` 7단계**(작업공간 축) 등재 | [Phase 6](feature_task/phase_06.md)<!--r955806639440--> |
| 2026-09-08 (3차) | **`doc-work` 종료 모드에 `### 2.0` 신설** — 사슬을 «맨 앞» 에서 묻는다. `OCD` 행과 「부를 skill」 열을 더했다 | [Phase 185](feature_task/phase_185.md)<!--r767311718616--> |
| 2026-09-08 (4차) | **실측 근거를 [ADR-0037](../../../Decisions/0037_doc_work_rule_measurements.md)<!--r538761210856--> 로** — 판단만 남겼다. 🔴 **감량은 -0.1% 로 실패** | [Phase 186](feature_task/phase_186.md)<!--r758715844957--> |

**2026-08-01 항목이 이 폴더가 생긴 이유다.** 스킬을 고쳤는데 적을 자리가 없어
**감시 층 폴더에 얹었다.** 앞으로 같은 변경은 여기 적는다.

---

## 5. 다음에 손댈 때 함께 볼 것

**개수를 적지 않는다** — 「셋」이라 적어 둔 뒤 `doc-trace` 가 붙자 낡았다(2026-08-14 정정).
`doc-work` §4<!--r117155417855--> 의 `D4` 행이 같은 이유로 그렇게 정한다.

- **이 묶음의 스킬 하나를 고치면 나머지의 같은 항목**을 본다([doc_procedure 계획서 §1]<!--r498123476038--> 표가 대상 목록이다).
- **검사 코드**를 늘리면 **등재처 전부**가 일치해야 한다 — **`검사 D3`** 가 대조하며
  정본은 «소스» 다(체계 `v8.150`). 자리는 `CODE_REGISTRIES` 와 `_inline_registries()` 가 갖는다 —
  **개수를 여기 적지 않는다**([WP-21]<!--r476959438020-->).
- **`check_all` 단계**를 늘리면 **두 skill 절**에 등재한다 —
  [doc-verify §1](../../../../skills/doc-verify/SKILL.md)<!--r846239545048--> ·
  [doc-work §2.7](../../../../skills/doc-work/SKILL.md)<!--r633340905776-->.
  **`검사 D4`** 가 대조하나 **스크립트 이름으로 세므로** 같은 스크립트를 쓰는 단계는
  강제하지 못한다(6·7단계가 그랬다). 시험이 대신 지킨다.
- 규칙 문장을 넣고 싶어지면 **절 번호로 대체**한다.

### 5.1 변경 계약이 거는 자리

| 규칙 | 언제 | 무엇을 보라 하나 |
|---|---|---|
| `doc-system-axis-to-skill` | 체계의 **배치 판정 축**을 고쳤을 때 | `doc-place` · `doc-work` |
| `checker-to-skill` | **검사 묶음**이 바뀌었을 때 | `doc-verify` · `doc-work` |

정본은 [`change_contract.yaml`](../../../change_contract.yaml) 이다. 여기 옮겨 적지 않는다.

---

## 변경이력

- **2026-12-17** — Phase 323 닫음(`Q-609`) — `doc-coordinate` · `worker_side.md` 에 «조정자 판정:» 줄과 «놓침:» 줄(설계 [DD-SK-02]<!--r519361379610--> · [DD-SK-07]<!--r810316584678--> — `implements` 에 이미 있다) · 판 그대로 · 완료 908차(Claude Opus 5.5).

- **2026-12-11** — [Phase 319](feature_task/phase_319.md)<!--r340217086494--> 를 열고 닫았다 — `doc-seed` 가 첫 검사 결과를 읽은 뒤 경고 기준선을 굳히는 걸음(대기열 `Q-589` · 설계 [심기절차]<!--r230790445721-->) · 완료 878차(Claude Opus 5.5).

- **2026-12-10 (4차)** — [Phase 318](feature_task/phase_318.md)<!--r185521647448--> 를 닫았다 — 완료 항목은 들이기 단계(Claude Opus 5.5).

- **2026-12-10 (3차)** — [Phase 318](feature_task/phase_318.md)<!--r185521647448--> 를 열었다 — `doc-coordinate` 가 새 묶음마다 새 작업자 AI 세션을 띄운다(대기열 `Q-577` · 설계 [DD-SK-05]<!--r682768128807-->)(Claude Opus 5.5).

- **2026-12-10 (2차)** — [Phase 317](feature_task/phase_317.md)<!--r217333532002--> 를 닫았다 — 완료 항목은 들이기 단계(Claude Opus 5.5).

- **2026-12-10** — [Phase 317](feature_task/phase_317.md)<!--r217333532002--> 를 열었다 — `doc-coordinate` 의 적용 때를 한 저장소의 묶음 병렬까지 넓히고 단계 말 넷을 옮겨 적는다(대기열 `Q-573` · `Q-576` · 설계 [DD-SK-05]<!--r682768128807-->)(Claude Opus 5.5).

- **2026-12-05 (2차)** — [Phase 316](feature_task/phase_316.md)<!--r919545713991--> 를 닫았다 — 완료 856차(Claude Opus 5.5).

- **2026-12-05** — [Phase 316](feature_task/phase_316.md)<!--r919545713991--> 를 열었다 — 대기열 칸을 닫는 계획은 완료 항목의 파일 닻을 물려받을 번호의 닻을 조회해 «변경 대상» 에 미리 넣는다([doc-work §1.5]<!--r402430726297--> · 설계 [DD-SK-03]<!--r486446433449--> — `implements` 그대로 · 대기열 `Q-569` · 경위 [계획서](../../../Works/closing_anchor_plan_targets_q569/work_plan.md)<!--r807977925639--> · Claude Opus 5.5).

- **2026-12-04 (8차)** — [Phase 315](feature_task/phase_315.md)<!--r558713042521--> 를 닫았다 — 완료 850차 · 판 `v8.338` · 대기열 [Q-563](../../../Project_Task/completed_841_870/entry_2026-12-04_q563_short_form_trace_id.md)<!--r714202368572--> 닫음(Claude Opus 5.5).

- **2026-12-04 (7차)** — [Phase 315](feature_task/phase_315.md)<!--r558713042521--> 를 열었다 — 줄임꼴 추적 ID 의 뒤쪽 번호 처방을 `doc-verify` `D72` 행 · `tag_generators.md` 에 · 판 `v8.338` · 대기열 [Q-563](../../../Project_Task/completed_841_870/entry_2026-12-04_q563_short_form_trace_id.md)<!--r714202368572-->(Claude Opus 5.5).

- **2026-12-04 (6차)** — [Phase 314](feature_task/phase_314.md)<!--r152359808308--> 을 닫았다 — 완료 849차 · 판 `v8.337`(Claude Opus 5.5).

- **2026-12-04 (5차)** — [Phase 314](feature_task/phase_314.md)<!--r152359808308--> 를 열었다 — 링크 표시 글자 안의 추적 ID 처방을 `doc-verify` `D72` 행 · `tag_generators.md` 에 · 판 `v8.337` · 대기열 [Q-562](../../../Project_Task/completed_841_870/entry_2026-12-04_q562_link_text_trace_id.md)<!--r534670422049-->(Claude Opus 5.5).

- **2026-12-04 (4차)** — [Phase 313](feature_task/phase_313.md)<!--r249604224768--> 을 닫았다 — 완료 848차 · 판 `v8.336`(Claude Opus 5.5).

- **2026-12-04 (3차)** — [Phase 313](feature_task/phase_313.md)<!--r249604224768--> 을 열었다 — 사슬 문서 본문의 추적 ID 는 참조 Tag 로 · 안내서와 skill 다섯 · 판 `v8.336`(Claude Opus 5.5).

- **2026-12-04 (2차)** — [Phase 312](feature_task/phase_312.md)<!--r851376251347--> 를 닫았다 — 완료 845차 · 대기열 `Q-556` 닫음(Claude Opus 5.5).

- **2026-12-04** — [Phase 312](feature_task/phase_312.md)<!--r851376251347--> 를 열었다 — `doc-sdd` · `doc-verify` 에 요구 되풀이(`검사 D71`) · 대기열 `Q-556`(Claude Opus 5.5).

- **2026-12-03 (12차)** — [Phase 311](feature_task/phase_311.md)<!--r676865144739--> 를 닫았다 — 완료 844차 · 대기열 `Q-555` 닫음(Claude Opus 5.5).

- **2026-12-03 (11차)** — [Phase 311](feature_task/phase_311.md)<!--r676865144739--> 를 열었다 — 설계 [DD-SK-18]<!--r633947974302-->(꾸민 꼴이 취소선을 그린다 · 한 줄 안만)를 이룬다 · 대기열 `Q-555`(Claude Opus 5.5).

- **2026-12-03 (10차)** — [Phase 310](feature_task/phase_310.md)<!--r770294322083--> 를 닫았다 — 완료 843차 · 대기열 `Q-553` 닫음(Claude Opus 5.5).

- **2026-12-03 (9차)** — [Phase 310](feature_task/phase_310.md)<!--r770294322083--> 를 열었다 — 설계 [DD-SK-22]<!--r342843345185-->(들일 때 분류 번호를 켤지 묻는다)를 이룬다 · 대기열 `Q-553`(Claude Opus 5.5).

- **2026-12-03 (8차)** — [Phase 309](feature_task/phase_309.md)<!--r918045642108--> 를 닫았다 — 완료 842차 · 대기열 `Q-552` 닫음(Claude Opus 5.5).

- **2026-12-03 (7차)** — [Phase 309](feature_task/phase_309.md)<!--r918045642108--> 를 열었다 — 설계 [DD-SK-21]<!--r670836111717--> 새 항목(꾸민 꼴에서 연 편집기는 접지 않는다)을 이룬다 · 대기열 `Q-552`(Claude Opus 5.5).

- **2026-12-03 (6차)** — 설계 [DD-SK-21]<!--r670836111717--> 의 «미정» 을 닫았다 — 다시 칠하기 전에 기다리는 시간 300 ms 확정(코드 `RECOLOUR_PAUSE_MS` 그대로 · 대기열 `Q-547` · Claude Opus 5.5).

- **2026-12-03 (5차)** — [Phase 308](feature_task/phase_308.md)<!--r817293078625--> 를 닫았다 — 완료 841차 · 대기열 `Q-547` 닫음(Claude Opus 5.5).

- **2026-12-03 (4차)** — [Phase 308](feature_task/phase_308.md)<!--r817293078625--> 화면 확인 뒤 보완 2 — 새 창에서 블록 누르기가 누른 자리를 창마다 다른 `Element` 로 재지 않는다(대기열 `Q-547` · Claude Opus 5.5).

- **2026-12-03 (3차)** — [Phase 308](feature_task/phase_308.md)<!--r817293078625--> 화면 확인 뒤 보완 — 저장 · 다시 읽기의 다시 그리기와 묻기 창 뒤 편집기 포커스를 돌려준다(대기열 `Q-547` · Claude Opus 5.5).

- **2026-12-03 (2차)** — [Phase 308](feature_task/phase_308.md)<!--r817293078625--> 계획 4차 — 원문 상자를 걷고 변경 보기 자체를 편집기로(CodeMirror 6 · 엔진 `engine/editdiff.ts` 의 칠 · 설계 [DD-SK-21]<!--r670836111717--> 다시 · 대기열 `Q-547` · Claude Opus 5.5).

- **2026-12-03** — [Phase 308](feature_task/phase_308.md)<!--r817293078625--> 를 열었다 — 검토 화면 변경 탭에서 «고치기» 단추 없이 변경 보기 옆의 원문 상자로 바로 고친다(설계 [DD-SK-21]<!--r670836111717--> 고침 — `implements` 그대로 · 요구 [SR-250]<!--r764920458037--> · 대기열 `Q-547` · 경위 [계획서](../../../Works/chain_review_edit_inline_q547/work_plan.md)<!--r621634649414--> · Claude Opus 5.5).

- **2026-12-02 (2차)** — [Phase 307](feature_task/phase_307.md)<!--r333617209519--> 를 열었다 — 검토 화면 변경 탭에서 미커밋 마크다운 문서를 «고치기» 로 고쳐 저장한다(설계 [DD-SK-21]<!--r670836111717--> 를 `implements` 에 더함 · 요구 [SR-250]<!--r764920458037--> · 대기열 `Q-546` · 경위 [계획서](../../../Works/chain_review_edit_uncommitted/work_plan.md)<!--r471655742197--> · Claude Opus 5.5).

- **2026-12-02** — [Phase 306](feature_task/phase_306.md)<!--r704047158299--> 를 열었다 — 검토 화면 커밋 이력이 왼쪽 위 나무에서 마지막으로 누른 저장소를 따른다 · 이력 칸의 저장소 고르기 상자를 걷고 이름만 · 엔진 함수 `nextHistoryRepo`(설계 [DD-SK-14]<!--r884316655371--> 에 항목 더함 — `implements` 그대로). 경위: [계획서](../../../Works/chain_review_history_repo/work_plan.md)<!--r649923582519-->(Claude Opus 5.5).

- **2026-11-27 (2차 · doc-work 강제)** — [Phase 304](feature_task/phase_304.md)<!--r705023422122--> 를 열었다 — 지시서 «범위» 칸에 `doc-work` 줄을 늘 넣는다(설계 [DD-SK-03]<!--r486446433449--> — `implements` 그대로). 경위: [계획서](../../../Works/doc_work_enforcement/work_plan.md)<!--r735948563192-->(Claude Opus 5.5).

- **2026-11-27 (2차)** — [Phase 303](feature_task/phase_303.md)<!--r986969162538--> 를 열었다 — 검토 화면 머리 줄(경로 · 문서 열기 단추)이 스크롤한 꾸민 꼴 줄 · 표 줄 번호 · 좌우 경계에 가려지던 결함 — `.cr-diff-head` 에 쌓임 순서(설계 그대로 — `implements` 그대로)(Claude Opus 5.5).

- **2026-11-27** — [Phase 302](feature_task/phase_302.md)<!--r802379956718--> 를 열었다 — 검토 화면 변경 탭의 변경 표시 막대를 목차 왼쪽으로(본문 · 경계 · 막대 · 목록) · 경계의 너비 재기와 숨기기 선택자가 사이에 낀 막대를 넘는다(설계 [DD-SK-18]<!--r633947974302--> 배치 구절 — `implements` 그대로). 경위: [계획서](../../../Works/chain_review_ruler_left/work_plan.md)<!--r797604434214-->(Claude Opus 5.5).

- **2026-11-23 (`Q-509` 구현 묶음 3-2)** — [Phase 278](feature_task/phase_278.md)<!--r843690894960--> 을 열고 닫았다(완료 804차) — `doc-language` · `doc-adopt` · `skeleton.md` 가 «구조 낱말은 심을 때 이미 그 언어 · 표의 낱말만» 을 가르친다. 조율은 [3-2 계획서](../../../Works/multilingual_seed_language/work_plan.md)<!--r738344412240-->.

- **2026-11-20 (`Q-516`)** — 3 절 그림과 그 아래 문장의 «들이기 짝» 을 «adoption 짝» 으로 — «들이기 단계»(landing)와 가른다 · 사람 «가) adoption (권장)» · Phase 없음(낱말만). 경위: [계획서](../../../Works/landing_words_q514_q516/work_plan.md)<!--r443473408815-->.

- **2026-11-20 (`Q-509` 묶음 1)** — [Phase 276](feature_task/phase_276.md)<!--r498667420045--> — skill description 17개에 영어 «When to use» 한 문장을 더했다(넷은 이미 영어 쓰임이 있어 그대로) · 조율은 [묶음 계획서](../../../Works/multilingual_pre_public/work_plan.md)<!--r348510132018-->(Claude Opus 5.5).

- **2026-11-20 (`Q-511`)** — `doc-coordinate` · `worker_side` · `handover` 의 낱말만 맞췄다 — 들이기 단계 첫 등장에 `landing` 병기 · 들이기 뜻 맨 동사를 «넣는다» · «들이기 단계를 마친 …» 으로 · «앞으로 감기» 를 `fast-forward` 와 그 풀이로. 동작이 그대로라 Phase 를 열지 않았다(조정자 «물음 3 가»). 경위: [Q-511 계획서](../../../Works/term_ff_landing_q511/work_plan.md)<!--r827425986336-->(Claude Opus 5.5).

- **2026-11-20 (`Q-510` 닫음)** — [Phase 275](feature_task/phase_275.md)<!--r255517596047--> 을 열고 닫았다(완료 787차 · `v8.315`) — `doc-impl` 차례 3 이 변경이력을 옮긴 Feature 의 짝 `CHANGELOG.md` 를 안다([체계 §5.1]<!--r682374265893-->). 경위: [Q-510 계획서](../../../Works/feature_plan_changelog_q510/work_plan.md)<!--r940224524584-->(Claude Opus 5.5).

- **2026-11-20 (`Q-508`)** — [Phase 274](feature_task/phase_274.md)<!--r964639669270--> 을 열고 닫았다 — 나눈 뒤 확인 도구가 번호 형제 파일 꼴을 `--parts` 로 좁게 읽고 근거 밖 줄에 가리킴 수를 단다(설계 [DD-SK-01]<!--r359949656133-->)(Claude Opus 5.5).

- **2026-11-19 (`Q-499` · `Q-505`)** — [Phase 272](feature_task/phase_272.md)<!--r416340357215--> · [Phase 273](feature_task/phase_273.md)<!--r950865017456--> 을 열었다 — `doc-coordinate` 4 절 «들이기 단계는 하나» 불릿의 설계 사본을 가리킴으로 줄임 · 도구를 바꾸는 묶음을 같은 회차 들이기에서 앞세움(설계 [DD-SK-05]<!--r682768128807-->). 경위: [묶음 계획서](../../../Works/coordinate_ledger_q496_q499_q505/work_plan.md)<!--r439967225456-->(Claude Opus 5.5).

- **2026-11-19 (`Q-482` · `Q-487` · `Q-490`)** — [Phase 269](feature_task/phase_269.md)<!--r871442660155--> · [Phase 270](feature_task/phase_270.md)<!--r259907553639--> · [Phase 271](feature_task/phase_271.md)<!--r122256870776--> 을 열고 닫았다 — Chain Review 의 문서 열기 · 저장소 목록을 설계와 맞춤 · `doc-coordinate` 에 남은 설계 사본을 가리킴으로 · 스킬 설계를 진입 파일과 짝 폴더로 나눔(Claude Opus 5.5).

- **2026-11-19 (`Q-475`)** — [Phase 268](feature_task/phase_268.md)<!--r675430133713--> 을 열고 닫았다 — `doc-coordinate` 가 설계 조정절차의 규범 표(지시서 칸 · 메시지 꼴 · 최종 평가 목록 열)를 옮겨 적지 않고 가리킨다 · 함정 · 경험 자리는 그대로(Claude Opus 5.5).

- **2026-11-19 (`Q-478`)** — [Phase 267](feature_task/phase_267.md)<!--r701263504965--> 을 열고 닫았다 — `doc-sdd` 9 절이 머리 문장의 이름 · 수를 묻는다(체계 `v8.308`) · 이 줄은 `Q-475` 들이기에서 늦게 더했다(Claude Opus 5.5).

- **2026-11-17 (`Q-467`)** — [Phase 266](feature_task/phase_266.md)<!--r669747104243--> 를 열었다 — 검토 화면의 새 창에 빈 탭이 생기는 결함 — 새 창에서만 «지금 탭으로 쓸 수 있는 탭»(`navigation` 접근자 · 창은 `getContainer` 로 부를 때마다) · 흔적 줄도 같은 가름(설계 [DD-SK-13]<!--r437301324414--> 8차 — `implements` 그대로). 경위: [계획서](../../../Works/chain_review_newtab/work_plan.md)<!--r221500495826-->(Claude Opus 5.5).

- **2026-11-17 (`Q-466`)** — [Phase 265](feature_task/phase_265.md)<!--r659550846597--> 를 열었다 — 검토 화면의 새 창 결함 — 기존 잎을 불러와 앞에 세움 · 타이머 · 관찰자를 잎의 창에서 · 열지 못하면 그 잎에 까닭 · 열림 흔적 한 줄(설계 [DD-SK-13]<!--r437301324414--> 7차 — `implements` 그대로). 경위: [계획서](../../../Works/chain_review_popout/work_plan.md)<!--r112491247443-->(Claude Opus 5.5).

- **2026-11-17 (`Q-465`)** — [Phase 264](feature_task/phase_264.md)<!--r643565918802--> 를 열었다 — 검토 화면의 수에 단위(나무 «줄» · 머리 «자») · 덩어리 머리의 숨은번호를 작은 표시로 · 나무와 diff 경계를 끌어(키보드로도) 바꾸고 폭 기억(설계 [DD-SK-13]<!--r437301324414--> 6차 — `implements` 그대로). 경위: [계획서](../../../Works/chain_review_units/work_plan.md)<!--r103032588924-->(Claude Opus 5.5).

- **2026-11-17 (`Q-464`)** — [Phase 263](feature_task/phase_263.md)<!--r164434812101--> 을 열었다 — 검토 화면 diff 의 줄마다 옛 · 새 번호 · 덩어리 머리는 마크다운 제목 · 문서 열기는 Obsidian / VSCode 단추 둘(설계 [DD-SK-13]<!--r437301324414--> 5차 — `implements` 그대로). 경위: [계획서](../../../Works/chain_review_line_numbers/work_plan.md)<!--r929405298523-->(Claude Opus 5.5).

- **2026-11-17 (`Q-463`)** — [Phase 262](feature_task/phase_262.md)<!--r446055753977--> 을 열었다 — 검토 화면의 «가지의 커밋» 기준이 가지 이름을 박지 않는다 · 보기 열기가 읽기를 기다리지 않는다 · 큰 갈래 상한(설계 [DD-SK-13]<!--r437301324414--> 4차 — `implements` 그대로). 경위: [계획서](../../../Works/chain_review_base_fix/work_plan.md)<!--r358231169745-->(Claude Opus 5.5).

- **2026-11-17 (`Q-461`)** — [Phase 261](feature_task/phase_261.md)<!--r369743942223--> 을 열었다 — 검토 화면(Obsidian 플러그인 `aas-chain-review`) · 배포 스크립트 · 시험 고리 · `check_all` `TEST_DIRS` 한 줄 · 안내서 새 절 · `doc-coordinate` §6 한 줄(설계 [DD-SK-13]<!--r437301324414--> — `implements` 에 더함 · `source:` 에 플러그인 원본과 배포 스크립트). 경위: [계획서](../../../Works/chain_review_app/work_plan.md)<!--r574612527439-->(Claude Opus 5.5).

- **2026-11-17 (`Q-455`)** — [Phase 260](feature_task/phase_260.md)<!--r666590579081--> 을 열고 닫았다 — `doc-work` 작업자 쪽과 `doc-coordinate` §3 · §6 이 «멈춤 보고는 직접 회차를 끝낸 뒤» 차례를 갖는다(설계 [DD-SK-11]<!--r341076145645-->). 경위: [`Q-455` 계획서](../../../Works/stop_report_after_surface_q455/work_plan.md)<!--r346355517014-->.

- **2026-11-16 (`Q-444`)** — [Phase 259](feature_task/phase_259.md)<!--r776491907158--> 을 열고 닫았다 — `doc-coordinate` 에 «맡긴 범위의 멈춤»(조정자 승인 · 최종 평가 목록에 올릴 자리 · 한 화면으로 모아 «최종 평가 — <범위 이름>») · 좁은 말이 이긴다는 한 줄 · `worker_side.md` 에 목록 한 행(설계 [DD-SK-07]<!--r810316584678--> — `implements` 에 이미 있다) · 판은 안 올린다(Claude Opus 5.5).

- **2026-11-16 (`Q-450` · `Q-451`)** — [Phase 258](feature_task/phase_258.md)<!--r113204312948--> 을 열고 닫았다 — `doc-place` 가 병렬 묶음 계획서의 자리를 체계 묶음병렬로 가리키고, `doc-sdd` «하위» 행이 Unit 폴더 링크를 허용한다. 경위: 조율형 `rule_touchup_q450_q451`.

- **2026-11-16 (`Q-446`)** — [Phase 257](feature_task/phase_257.md)<!--r423424333929--> 을 열고 닫았다 — `doc-coordinate` 가 설계 `DD-SK-05` 의 들이기 차례 규범(준비된 묶음부터 · 앞서 들어갈 묶음은 지킴 · 스케줄 순서는 동률 가르기)을 가리킨다 · 판 안 올림 · `implements` 그대로(`DD-SK-05` 가 이미 들었다)(Claude Opus 5.5).

- **2026-11-15 (`Q-441` 닫음)** — [Phase 256](feature_task/phase_256.md)<!--r748089936445--> 을 열고 닫았다 — skill `doc-sdd` · `doc-work` 가 규정 회차의 새 자리를 가리킨다 · 판 `v8.300` · 설계 항목을 이행하지 않는다 — `implements` 그대로(Claude Opus 5.5).

- **2026-11-14 (`W21` 닫음)** — [Phase 255](feature_task/phase_255.md)<!--r804725362381--> 을 열고 닫았다(완료 718차 · 판 안 올림) — `doc-coordinate` 장부 단락의 차례(`schedule` · `limit` · `close-branch` · `check`) · 교대 점검 · `doc-work` 의 병렬 계획서 머리글 행과 계획 점검 물음 둘 · 작업자 쪽 작업 중 · 들이기 걸음(부딪힘 등급은 설계 [DD-SK-05]<!--r682768128807--> 가 정본).(Claude Opus 5.5).

- **2026-11-14 (`W20` 닫음)** — [Phase 254](feature_task/phase_254.md)<!--r617859748803--> 을 열고 닫았다(완료 713차 · 판 `v8.299`) — `doc-coordinate` · `doc-work` · 작업 원칙 `WP-33` 이 번호 장부를 안다 — 지시서 번호 칸 · 장부 스크립트 줄 · 교대 점검 · 작업자 쪽 들이기(`Q-437`)(Claude Opus 5.5).

- **2026-11-14 (`W19` 닫음)** — [Phase 253](feature_task/phase_253.md)<!--r841606963457--> 을 열고 닫았다(완료 712차) — `doc-coordinate` 가 작업 단계 · 들이기 단계를 받는다([SR-208]<!--r747468997534-->)

- **2026-11-14 (`W17` 닫음)** — [Phase 252](feature_task/phase_252.md)<!--r866860916043--> 을 열고 닫았다(완료 709차) — `doc-coordinate` 가 한 저장소의 작업자 둘(핑퐁)을 받는다(`Q-433`) · 이 줄은 W17 마감 때 빠져 W18 뒤에 더했다(Claude Opus 5.5).

- **2026-11-12 (`W4-0` 닫음)** — [Phase 251](feature_task/phase_251.md)<!--r194745164885--> 을 닫았다 — `sync_all` 뒤 사본 대조 통과 · 판은 안 올림 · 완료 692차.

- **2026-11-12 (`W4-0`)** — [Phase 251](feature_task/phase_251.md)<!--r194745164885--> 을 열었다 — 작업자 쪽 곁 문서에 턴 안에서 부르는 표면 검토 명령을 적었다(검토자 명령은 넘기지 않는다 · [DD-SK-11]<!--r341076145645--> · 대기열 `Q-411`).

- **2026-11-12 (W3 닫음)** — [Phase 250](feature_task/phase_250.md)<!--r161037786860--> 을 닫았다 — `sync_all` 뒤 사본 대조 통과 · 판은 안 올림 · 완료 691차.

- **2026-11-12 (W3)** — [Phase 250](feature_task/phase_250.md)<!--r161037786860--> 을 열었다 — [doc-ocd §4.4]<!--r728655237174--> 의 실물 예시(`OC-0006` 의 «Phase 2 에서 신설한다» 줄)가 걷혀, 문장을 규칙으로 바꿨다 · «그 요구가 서면 그 줄은 걷는다».

- **2026-11-12 (W2 닫음)** — [Phase 249](feature_task/phase_249.md)<!--r492990458351--> 을 닫았다 — 묶음 W2 마감 · 판은 안 올림 · 완료 690차.

- **2026-11-12 (W2)** — [Phase 249](feature_task/phase_249.md)<!--r492990458351--> 을 열었다 — 떼어 낸 작업 폴더의 준비는 조정자 AI 세션이 작업자 AI 세션을 띄우기 직전에 돌린다(조정자 쓰기 금지의 예외 · [DD-SK-12]<!--r510474408079--> · 사람의 말 «W2 준비 — (가)»).

- **2026-11-12** — [Phase 248](feature_task/phase_248.md)<!--r539770264965--> 을 열었다 — 규격 저장소의 작업자 AI 세션을 떼어 낸 작업 폴더에서 쓰게 한다(`doc-coordinate` §4 · 함정 13 · `worker_side.md`). 경위: [Q-404](../../../Works/spec_committed_read/work_plan.md)<!--r439236753753-->.

- **2026-11-11** — [Phase 247](feature_task/phase_247.md)<!--r572032170937--> — `DD-SK-11` 표면 검토를 누가 맡나 · 들이기 끝의 «켤지». 경위: [Q-370](../../../Works/repo_session_plugin_scope/work_plan.md)<!--r956446864673--> (Claude Opus 5.5 · 작업자 AI 세션)

- **2026-11-11** — `doc-ocd` · `doc-syrs` · `doc-sdd` 의 표면 물음 `C2` 끝에 «규칙을 말하는 문장은 대상 밖» 을, 같은 skill 의 «쓰지 않는 것» 절 표에 «규칙을 말한다 → 낡지 않는다» 한 행을 더했다(한쪽만 고치면 갈라진다 — 340차와 같다).
  `doc-sdd` `C1` 에 «짝 Unit» 칸(`Q-367`)과 «이름으로 부른 것은 섞임이 아니다» · `doc-ocd` `C1` 에 «이름으로 부른 것» 을 더했다.
  근거는 재측정 [surface_answer_recheck](../../../Analysis/surface_answer_recheck.md)<!--r977367766052--> — 오탐 12 의 과반이 규범 문장이었다. 경위는 [`surface_review_refit`](../../../Works/surface_review_refit/work_plan.md)<!--r985223781830-->. Phase 를 열지 않았다 — 그 작업이 `Works` 다(Claude Opus 5.5).

- **2026-11-08 (2차)** — [Phase 246](feature_task/phase_246.md)<!--r397305279791--> 을 열고 닫았다 — `doc-coordinate` 함정 24(사람이 작업자 창에서 직접 연 턴의 끝 알림이 조정자 AI 세션을 깨우지 않았다 · 지시서에 «끝나면 `SendMessage` 로 보고»). 설계 항목을 이행하지 않는다 — `implements` 그대로 · 판 올리지 않음(Claude Opus 5.5).

- **2026-11-08** — [Phase 245](feature_task/phase_245.md)<!--r979990899859--> 를 열고 닫았다 — 조정자 AI 세션의 이름 꼴(제목 `조정자_<YYYY-MM-DD>` · 짧은 이름 `coordinator-<YYYYMMDD>` · «새» 를 쓰지 않는다)을 `doc-coordinate` §4 에. 설계 항목을 이행하지 않는다 — `implements` 그대로 · 판 올리지 않음(Claude Opus 5.5).

- **2026-11-07 (4차)** — [Phase 244](feature_task/phase_244.md)<!--r266770940690--> 표의 `Q-364` 참조가 닫힌 자리로 옮겨 갔다(생성기 · 글은 그대로다 · 677차).

- **2026-11-07 (3차)** — [Phase 244](feature_task/phase_244.md)<!--r266770940690--> 을 열고 닫았다 — 큰 `SKILL.md` 셋을 곁 문서로 떼어 한 번에 읽히게 했다 · 판 올리지 않음. 설계 항목을 이행하지 않는다 — `implements` 그대로(Claude Opus 5.5).

- **2026-11-07 (2차)** — [Phase 243](feature_task/phase_243.md)<!--r345094920903--> 을 열고 닫았다 — `doc-sdd` §12 차례 6: 표를 커밋하고 표에서 멈추는 꼴. 설계 항목을 이행하지 않는다 — `implements` 그대로 · 판 `v8.284`(Claude Opus 5.5).

- **2026-11-07** — [Phase 242](feature_task/phase_242.md)<!--r420745180208--> 을 열고 닫았다 — 시범 되먹임 4차의 skill 몫: 사례집 1.4절 · `doc-sdd` §12 두 곳 · `doc-coordinate` 함정 16 · 23. 설계 항목을 이행하지 않는다 — `implements` 그대로 · 판은 조율형 `sdd_pilot_feedback_round4` 차례 C 에서 올린다(Claude Opus 5.5).

- **2026-11-06** — [Phase 241](feature_task/phase_241.md)<!--r677058652344--> 을 열고 닫았다 — 규격 재료 손질: 사례집 1.3절 · `doc-sdd` §12 두 곳 · `doc-coordinate` 함정 22 · 23 · `doc-edition` 걸음 7 한 줄. 규칙 문장은 되먹임 4차로 미뤘다. 설계 항목을 이행하지 않는다 — `implements` 그대로 · 판 올리지 않음(Claude Opus 5.5).

- **2026-11-05 (2차)** — [Phase 240](feature_task/phase_240.md)<!--r546308282908--> 을 열고 닫았다 — 작업자 AI 세션의 이름 꼴을 `doc-coordinate` §4 에 · 약자 값은 `references/worker_names.md` 로(출처 목록에 더했다) · 함정 21. 설계 항목을 이행하지 않는다 — `implements` 그대로 · 판 올리지 않음(Claude Opus 5.5).

- **2026-11-05** — [Phase 239](feature_task/phase_239.md)<!--r876679045752--> 를 열고 닫았다 — 시범 되먹임 3차를 skill 에: `doc-sdd` 맞대기 · 설계 안 문장 · 어긋남 줄 · 판정 사례 스물다섯 · `doc-coordinate` 표면 결과를 읽는 법 · 함정 다섯 · `doc-work` 생성기 차례 · 대기열 셋(Claude Opus 5.5).

- **2026-11-04 (3차)** — [Phase 238](feature_task/phase_238.md)<!--r708802606224--> 을 열고 닫았다 — 시범 되먹임 2차를 skill 에: `doc-sdd` 규범 확인 회차의 규칙 단위 판정 · 결정 기록을 찾는 자리 · 옮기기 전 뽑기 · 섞임의 정한 몫 · 미정 몫 · 첫 옮김 표 · 판정 사례 열여덟 · `doc-work` §1.8 두 줄 · `doc-coordinate` 함정 15 · 대기열 `Q-367` 신설. 설계 항목을 이행하지 않는다 — `implements` 그대로. 판은 조율형 `sdd_pilot_feedback_round2` Phase D 에서 올린다.

- **2026-11-04 (2차)** — [Phase 237](feature_task/phase_237.md)<!--r245250963586--> 을 열고 닫았다 — 시범 되먹임을 skill 에: `doc-sdd` 확인표의 «섞임» · «(추정)» · 지도의 씨앗과 기준 커밋 · `doc-work` 모아 찍기 · `doc-coordinate` 함정 둘 · 판정 사례 여섯 · 대기열 `Q-360` ~ `Q-365`. 판은 조율형 `sdd_pilot_feedback` Phase E 에서 올린다.

- **2026-11-04** — [Phase 236](feature_task/phase_236.md)<!--r987560775214--> 을 열고 닫았다 — `doc-sdd` 가 «규범만» 을 판정 문 · 새 §11 박제 지도 만들기 · 새 §12 규범 확인 회차 · 판정 사례집(`references/normative_cases.md`)으로 받는다 · 표면 물음 `S2` · `S3` 거둠 · «소급하지 않는다» 여섯 자리를 `체계 §6.4` 에 맞춤 · `doc-place` · `doc-work` · `doc-verify` 한 줄씩. 경위: 조율형 `sdd_normative_restructure` Phase D.

- **2026-10-31 (3차)** — [Phase 235](feature_task/phase_235.md)<!--r779131523918--> 을 닫았다 — 검증에서 곁 문서의 빈 자리 둘(첫 턴 뒤 점검표 · 시작 지시문이 점검표를 열게)을 메웠다. 완료 기록은 조율형 몫 A 의 마감이 갖는다.

- **2026-10-31 (2차)** — [Phase 235](feature_task/phase_235.md)<!--r779131523918--> 을 열었다 — `doc-coordinate` §8 을 «AI 세션 무리 교대» 로 다시 쓰고 · 함정 둘 · 곁 문서 `references/handover.md`(점검표 셋 · 시작 지시문 꼴) · `doc-work §1.8` 의 상태 질의 행. 출처 목록에 그 곁 문서를 더했다. 경위: 조율형 몫 B — [session_group_handover 계획서](../../../Works/session_group_handover/work_plan.md)<!--r480946101903-->.

- **2026-10-31** — **용어를 바꿨다** — 조정자(조정자 AI 세션) · 작업자(작업자 AI 세션) · 세션 무리(AI 세션 무리 = 조정자 AI 세션 + 작업자 AI 세션) — 머리글 표의 대상 칸. 본문만 바꾸고 옛 기록은 그대로 둔다(대기열 `Q-356` · 사용자 «권고안 수용. …» · 조정자 AI 세션 전달).
  경위: [ai_session_terms 계획서](../../../Works/ai_session_terms/work_plan.md)<!--r719701584173-->

- **2026-10-30 (4차)** — [Phase 234](feature_task/phase_234.md)<!--r874863390513--> 을 열고 닫았다 — `doc-coordinate` §3 · §4 · «그 순간에 안 떠오르는 것» · `doc-work §1.8` 을 데스크톱 앱 밖의 조정자(조정자 AI 세션) · 작업자(case 2 · 3)에 맞췄다. `implements` 에 `DD-SK-10`. 조율형 Phase B — 경위: [coordination_env_cases 계획서](../../../Works/coordination_env_cases/work_plan.md)<!--r350241584139-->

- **2026-10-30 (3차)** — [Phase 233](feature_task/phase_233.md)<!--r709843856007--> 을 닫았다 — 설계 `49560673` · skill `89b4bf1f` · `Q-339` 은 완료 640 이 승계했다.

- **2026-10-30 (2차)** — [Phase 233](feature_task/phase_233.md)<!--r709843856007--> — `doc-work §1.8` «작업 문서가 없는 일» 행에 한 구절(마지막 커밋을 도구가 지었으면 그 뒤 빈 커밋 하나에 꼴을 붙인다).

- **2026-10-30** — [Phase 233](feature_task/phase_233.md)<!--r709843856007--> 을 열었다 — 조정 지시의 마지막 커밋을 도구가 지었으면 그 뒤 빈 커밋에 조정 기록을 붙인다는 한 행을 설계 `DD-SK-04` 에 더하고 `doc-work §1.8` 에 잇는다(`Q-339`). 조율: [coordination_log_tool_commit](../../../Works/coordination_log_tool_commit/work_plan.md)<!--r604379575889--> 의 Phase B

- **2026-10-29 (12차)** — [Phase 232](feature_task/phase_232.md)<!--r387532779704--> 을 닫았다 — 조정자 승인(사용자가 이 작업에 한해 맡김) 뒤 `8bfddb6e` · `138b276f` · `Q-337` 은 완료 639 가 승계했다.

- **2026-10-29 (11차)** — [Phase 232](feature_task/phase_232.md)<!--r387532779704--> — `doc-work §1.8` 에 «작업 문서가 없는 일» 한 행 · `doc-coordinate` 지시서 · 확인 절에 한 줄씩(결과 커밋 메시지 끝의 꼴).

- **2026-10-29 (10차)** — [Phase 232](feature_task/phase_232.md)<!--r387532779704--> 을 열었다 — 작업 문서가 없는 조정 지시의 기록 자리(결과 커밋 메시지)를 설계 `DD-SK-04` 에 넓히고 `doc-work` · `doc-coordinate` 에 잇는다(`Q-337`). 조율: [coordination_log_commit_message](../../../Works/coordination_log_commit_message/work_plan.md)<!--r472157251414--> 의 Phase B

- **2026-10-29 (9차)** — [Phase 231](feature_task/phase_231.md)<!--r722108998039--> 을 닫았다 — 조정자 승인(사용자가 이 작업에 한해 맡김) 뒤 `247d7ca8` · `Q-336` 은 완료 638 이 승계했다.

- **2026-10-29 (8차)** — [Phase 231](feature_task/phase_231.md)<!--r722108998039--> 을 열었다 — 스킬 층 설계의 «실재하는 Feature» 표를 걷고 대응을 각 Feature 계획서의 `상위` 행으로 넘긴다(`Q-336`). 이 계획서 `상위` 행에 「문서 절차」 를 더했다.

- **2026-10-29 (7차)** — [Phase 230](feature_task/phase_230.md)<!--r880987246500--> 을 닫았다 — `doc-coordinate` 와 `doc-work §1.8` 이 배포됐다(`sync_all` · push). 조율: [multi_session_coordination 결과 보고](../../../Works/multi_session_coordination/walkthrough.md)<!--r128612118910-->

- **2026-10-29 (6차)** — [Phase 230](feature_task/phase_230.md)<!--r880987246500--> — 배포 앞 검토의 보완: `doc-coordinate` 함정 표의 머리 문장을 «겪었거나 쌓이기 전에 잡은 것 · 다섯째는 단일 세션 작업에서» 로 정확히 하고, 여섯째(배포 앞 멈춤이 붙잡는 것은 push · 작업공간 주입뿐)를 더했다.

- **2026-10-29 (5차)** — [Phase 230](feature_task/phase_230.md)<!--r880987246500--> — 새 skill `doc-coordinate`(조정자 절차 · 함정 다섯은 그날 실제로 물린 것) · `doc-work` 의 작업자(작업자 AI 세션) 쪽 소절 [doc-work §1.8]<!--r408603174538--> · 호출 지도의 세 표.

- **2026-10-29 (4차)** — [Phase 230](feature_task/phase_230.md)<!--r880987246500--> 을 열었다 — `doc-coordinate`(여러 저장소의 일을 나눠 맡기기). `implements` 에 `DD-SK-02` ~ `DD-SK-09` 를 더했다. 조율: [multi_session_coordination](../../../Works/multi_session_coordination/work_plan.md)<!--r269553403061--> 의 Phase B

- **2026-10-29 (3차)** — [Phase 229](feature_task/phase_229.md)<!--r868273319692--> — `doc-split` 차례에 «결정 받기»(옮기기 전에 한 번에) · 실제로 물린 함정 셋 · 확인 도구의 거짓 차이 한 줄. 경위: [sdd_deploy_split](../../../Works/sdd_deploy_split/work_plan.md)<!--r881450498416-->

- **2026-10-29 (2차)** — [Phase 228](feature_task/phase_228.md)<!--r842570476213--> — `doc-work` 위치 판정과 `doc-place` 분해에서 `doc-split` 으로 오는 한 줄씩. 조율: [doc_split_skill](../../../Works/doc_split_skill/work_plan.md)<!--r566475926770-->

- **2026-10-29** — [Phase 227](feature_task/phase_227.md)<!--r128065003955--> — 새 skill `doc-split` 과 나눈 뒤 확인 도구 `split_verify.py`([DD-SK-01]<!--r359949656133-->). 조율: [doc_split_skill](../../../Works/doc_split_skill/work_plan.md)<!--r566475926770-->

- **2026-10-28** — [Phase 226](feature_task/phase_226.md)<!--r547583239354--> — `doc-work §1.3` · `§2.0` 판정표에 `MRS` · 시험 행 · `doc-adopt` · `doc-place` 의 좁은 «사슬 문서» 괄호를 걷었다. 조율: [chain_doc_scope](../../../Works/chain_doc_scope/work_plan.md)<!--r500859983802-->

- **2026-10-27 (2차)** — [Phase 225](feature_task/phase_225.md)<!--r470605254602--> — `doc-adopt` 의 G1 확인은 `CLAUDE_CONFIG_DIR` 로 바꾼 설정 폴더를 대변하지 않는다 — 주석 한 줄 · 안내의 알려진 한계

- **2026-10-27** — [Phase 224](feature_task/phase_224.md)<!--r575354606048--> — 공개본을 처음 받은 세션이 짚은 자리: `doc-adopt` 의 clone 폴더 이름 · G1 · G2 를 재는 명령 · 낡은 «재개 폴더 = 작업공간 표지» 걸음 / `doc-work` 의 완료 구간 작성예시 링크 · 짝 링크가 한 번 우는 것은 정상이라는 한 줄

- **2026-10-26** — [Phase 223](feature_task/phase_223.md)<!--r937692599598--> — 새 skill `doc-language`(본문 언어를 정하고 심긴 문서의 본문만 옮긴다) · `doc-adopt` 의 물을 값 다섯째 · `doc-work` 골격에 본문 언어 · skill 설명 열넷 앞에 영어 한 문장. `DD-DS-30` 을 이행한다.

- **2026-10-23** — [Phase 222](feature_task/phase_222.md)<!--r820810691354--> — `doc-edition` §7.1 이 «판마다 한 커밋 · push 는 구간 끝에 한 번» 만 남긴다. 작업공간 기본값이 «Git 작업은 AI 가 한다» 로 바뀌어 «이 구간만 AI» 예외가 흡수됐다. 조율: [`git_ai_default`](../../../Works/git_ai_default/work_plan.md)<!--r443226902065--> Phase B

- **2026-10-14 (2차)** — [Phase 221](feature_task/phase_221.md)<!--r974939078760--> — `doc-sdd` 판정 순서에 넷째 걸음을 더했다 — 코드에서 뽑은 칸은 코드에 대조하고 근거 자리를 적는다([SDD칸갈래]<!--r215725026362-->). «사람만 잡는 자리» 한 항목(`행위` — 표면 검사에 싣지 않는다) · 조율 `sdd_code_derived_cells` Phase B

- **2026-10-14** — [Phase 220](feature_task/phase_220.md)<!--r556481117018--> — `doc-sdd` 의 본문 칸 표를 걷고 정본([SDD본문]<!--r210782629101-->)을 가리키게 했다. 판정 순서 셋 · 조건부 칸 물음 셋(표면 `S2` · `S3`, «코드 자리» 는 `외부`). 조율 `sdd_readability_cells`

- **2026-09-28** — [Phase 219](feature_task/phase_219.md)<!--r336168526432--> — `doc-place` 5단계 · «판정 후» 2번과 `doc-sdd` «고칠 때» 표가 «같은 저장소 안은 stub 없음» 을 말한다 · stub 틀에 `status` (대기열 `Q-289`)

- **2026-09-27** — [Phase 218](feature_task/phase_218.md)<!--r176395830320--> — [doc-work §2.3]<!--r546520212205--> 에 «되풀이 항목도 회차마다 닫는다» 한 항목 · [doc-work §2.7]<!--r633340905776--> 의 `Q-270` 을 시리즈 이름으로. 규칙은 체계 [되풀이회차]<!--r467557148354--> 가 갖는다(`v8.239`).

- **2026-09-26 (4차)** — [Phase 217](feature_task/phase_217.md)<!--r540804540669--> — [doc-edition §3]<!--r590873371850--> 걸음 6 에 이행표 생성기(`gen_migration_table.py`) 한 줄 · 걸음 7 을 «이행표 칸» 으로 — 줄은 생성기가 세우고 칸만 채운다. 생성기는 `--sync-refs` «앞» 이다(머리글 별명을 번갈아 뒤집는다). `Q-281` 을 닫는다

- **2026-09-26 (3차)** — [Phase 216](feature_task/phase_216.md)<!--r223535231875--> — [doc-work §1.7]<!--r155400701074--> 생성기 차례 끝에 **배포**(`install/sync_all.ps1`) 한 줄 · 기준점은 «`check_all` 직전» · 조건은 «그 파일이 있는 저장소». 저장소 `CLAUDE.md` 불변식 2 의 «편집 후» 도 같은 때로 고쳤다. 계기: [`stale_ownership`](../../../Works/stale_ownership/walkthrough.md)<!--r746709061249--> 「남은 것」

- **2026-09-26 (2차)** — [Phase 215](feature_task/phase_215.md)<!--r752008863871--> — `doc-work` §2.7 이 «내 것» 을 «이번 변경이 근거를 바꾼 쌍» 으로 정한다(문서가 누구 것이든 · «몫 아님» 도 판정) · 첫 코드 블록의 전량 `--update` 를 `--file` · `--source` 로 · `doc-verify` 에 ◆ 의 뜻 한 줄. 경위: [`stale_ownership`](../../../Works/stale_ownership/work_plan.md)<!--r144463480978-->

- **2026-09-26 (소급)** — **계획서가 가리키지 않던 Phase 11건을 보충한다**(`Q-280`) — 그 Phase 들이 변경 때 이 목록에 오지 않았다.
  **Phase 는 세우지 않았다** — 기록 보충이다. 날짜는 각 Phase 제목의 것이고, 제목에 없으면 그 파일이 처음 커밋된 날이다. 경위: [`phase_plan_link`](../../../Works/phase_plan_link/work_plan.md)<!--r751056622628-->
  - [Phase 15](feature_task/phase_15.md)<!--r480269000864--> — 사슬 층별 skill 셋을 들이고 순서를 장치로 만들었다 (2026-08-23)
  - [Phase 16](feature_task/phase_16.md)<!--r103674767569--> — 사슬의 넷째 층에 skill 을 세웠다 (2026-08-25)
  - [Phase 170](feature_task/phase_170.md)<!--r828443067964--> — `doc-migrate` skill (2026-08-29)
  - [Phase 175](feature_task/phase_175.md)<!--r548656225620--> — `S1` 이 낱말이 아니라 «판정 한 줄» 을 묻는다 (2026-09-01)
  - [Phase 180](feature_task/phase_180.md)<!--r692319533087--> — `doc-sdd` 의 경로 판정을 «`Unit`» 으로 (2026-09-02)
  - [Phase 181](feature_task/phase_181.md)<!--r643043135228--> — 문서를 쓰는 skill 9개에 「제3자」 한 줄을 세웠다 (2026-09-05)
  - [Phase 188](feature_task/phase_188.md)<!--r734618058428--> — 죽은 지목을 고치고 `검사 D47` 을 등재했다 (2026-09-09)
  - [Phase 192](feature_task/phase_192.md)<!--r104608041475--> — `doc-work` §1 을 «밟는 차례» 로 세우고 §4 의 75종 중복을 걷었다 (2026-09-10)
  - [Phase 207](feature_task/phase_207.md)<!--r516733773816--> — 번호를 만나면 «조회부터» 를 차례에 넣었다 (2026-09-16)
  - [Phase 208](feature_task/phase_208.md)<!--r194403956291--> — 채택 갈래를 가르는 `doc-adopt` 를 세웠다 (2026-09-17)
  - [Phase 209](feature_task/phase_209.md)<!--r301918090291--> — 닫을 때 «이름도 옮긴다» 와 `검사 D55` 를 절차에 실었다 (2026-09-17)

- **2026-09-26** — [Phase 214](feature_task/phase_214.md)<!--r884213206060--> — `doc-impl` §4 「Phase 를 닫을 때」를 넷에서 **다섯**으로 — 셋째가 «계획서 변경이력에 그 Phase 링크 한 줄» 이다. 변경 계약이 그 링크를 잰다(엔진 `0.4.0` · `relation_checkers` Phase 226). 🔴 **이 계획서의 옛 꼴(«Phase N 을 더했다» 낱말만)은 이제 안 접힌다** — 이 줄부터 링크로 적는다. 경위: [`phase_plan_link`](../../../Works/phase_plan_link/work_plan.md)<!--r751056622628-->

- **2026-09-25 (2차)** — **Phase 213** 을 더했다 — `doc-impl` §4 에 «새 Phase 번호는 `--next` 가 답한다» · `doc-work` §2.2 에 가리킴 한 줄.
  경위: [`phase_number_issue`](../../../Works/phase_number_issue/work_plan.md)<!--r980864089618-->

- **2026-09-25** — **Phase 212** 를 더했다 — 신규 기능 요약 세 곳(`doc-work` §1.2 · `doc-impl` §1 · `doc-place` 1-b·§4)의 «첫 Phase» 를 규격 원문(«앞 Phase» · 층마다 나눠도 된다)에 맞췄다.
  경위: [`new_feature_phase_layout`](../../../Works/new_feature_phase_layout/work_plan.md)<!--r236076792411-->

- **2026-09-22** — **Phase 211** 을 더했다 — 자리 판정의 요약 세 곳(`doc-work` §1.2 · `doc-impl` §1 · `doc-place` 1-b·§4)을 규격 원문에 맞췄다.
  `source:` 에 빠져 있던 `doc-impl` 을 더했다 — 「대상」 행은 이미 갖고 있었다.
  경위: [`placement_judgment_gaps`](../../../Works/placement_judgment_gaps/work_plan.md)<!--r174387340903-->

- **2026-09-19** — **Phase 210** 을 더했다 — 판 `v8.231` 이 낸 갈래를
  `doc-edition` 내는 쪽 함정 4 에 실었다(절이 없는 문서는 항목에 판을 적는다).
  경위: [`edition_mark_exemption`](../../../Works/edition_mark_exemption/walkthrough.md)<!--r471343177034-->

- **2026-09-17** — **`doc-adopt` 를 이 묶음에 넣었다** — 채택 갈래를 가르는 자리다.
  설계 [채택게이트]<!--r609750303863--> 가 «넷 중 셋» 으로 뒤집힌 데 따른 것이다.
  경위: [`doc_adopt_skill`](../../../Works/doc_adopt_skill/work_plan.md)<!--r511936290015-->

- **2026-09-15 (4차)** — [Phase 206](feature_task/phase_206.md)<!--r824638403000--> — `doc-verify` `R3` 설명에 시험 폴더 갈래 한 줄.

- **2026-09-15 (3차)** — [Phase 205](feature_task/phase_205.md)<!--r712947423806--> — `doc-verify` `R3` 처방과 `doc-work` «어디서도 못 풀었다» 행에 안 풀리는 숨은번호의 할 일 셋(잘못 친 번호 · 루트 문서 닻 · 다른 저장소)을 적었다.

- **2026-09-15 (2차)** — [Phase 204](feature_task/phase_204.md)<!--r598701075485--> — `doc-sdd` 설계 항목 ID 표에 철회 · 합침 · `D54` 행 · 자기검사 한 줄 · `doc-verify` `D54` 처방.

- **2026-09-15** — [Phase 203](feature_task/phase_203.md)<!--r381661722373--> — `doc-sdd` 설계 항목 ID 의 닻 · 병기의 참조 Tag · `D53`·`D54` 등재와 처방.

- **2026-09-14 (4차)** — [Phase 202](feature_task/phase_202.md)<!--r439101802648--> — `doc-edition` «다 밟은 뒤» 절에 «단독 쪽 커밋이 있으면 갈렸다로 막힌다» 세 줄 — 내용까지 같으면 먼저 당겨 온다. 앞 문서화는 조율형 [`roundtrip_contained_divergence`](../../../Works/roundtrip_contained_divergence/work_plan.md)<!--r350054920577--> 가 갖는다.

- **2026-09-14 (3차)** — [Phase 201](feature_task/phase_201.md)<!--r466794248731--> — `doc-work` §2.3 의 «흡수한 module» 문단을 발췌 규칙의 지금 모양으로 — `modules:` 가 판정 · 항목 파일 전체 · 생성기만 옮긴다. 앞 문서화는 조율형 [`semantic_drift_residue`](../../../Works/semantic_drift_residue/work_plan.md)<!--r634557332341--> 가 갖는다.

- **2026-09-14 (2차)** — [Phase 200](feature_task/phase_200.md)<!--r556972020324--> — `doc-work` §1.7 의 «`--rename` 을 돌리지 않는다» 행을 걷었다 — `--rename` 이 `--sync-refs` 로 흡수됐다. 앞 문서화는 조율형 [`rename_mode_absorb`](../../../Works/rename_mode_absorb/work_plan.md)<!--r377706437025--> 가 갖는다.

- **2026-09-14** — [Phase 199](feature_task/phase_199.md)<!--r107670069296--> — 설정과 Tag 명령을 `doc-seed`·`doc-migrate` 실행 순서 안으로 들이고 `doc-work` §1.7 에 사람 칸 걸음을 더했다. 앞 문서화는 조율형 [`new_repo_settings`](../../../Works/new_repo_settings/work_plan.md)<!--r286114324414--> 가 갖는다.

- **2026-09-10 (4차)** — [Phase 194](feature_task/phase_194.md)<!--r238977784240--> — **이행 구간의 커밋을 AI 에게 위임한다.**
  `doc-edition` §7.1 을 신설하고 §6 흐름도·§7 7번·§11·`description` 을 맞췄다.
  **막던 것은 권한이 아니라 규약이었다** — 다른 세션에서 한 줄 지시로 작동했는데
  **그 길이 skill 에 없었다.** 범위 표지는 **권고**다(기계가 그 범위를 가르지 못한다).
  앞 문서화는 조율형
  [`edition_commit_delegation`](../../../Works/edition_commit_delegation/work_plan.md)<!--r479673655987--> 이 갖는다.

- **2026-09-10 (6차)** — [Phase 193](feature_task/phase_193.md)<!--r466983708226--> — **«사슬을 여나» 를 먼저 묻고,
  열면 «층마다 검토» 를 받는다**(사용자 지시). 🔴 **착수와 종료가 비대칭이었다** —
  §2.0 은 「위층을 바꿨나」를 묻는데 §1 에는 그 물음이 없어 §1.3 이 **이미 쓴다고 전제**했다.
  **실측**: `Works` 계획서 297개 중 「변경 대상」 249건에서 **체계·skill·도구만이 58%** 다.
  🔴 **첫 안이 순환이었다**(사용자 지적) — 「사슬 문서를 고친다」는 물음의 되풀이다.
  첫 칸을 **「무엇이 «달라지나»」** 로 옮기니 풀렸다. **기준은 네 층 §0 이 이미 갖는다**(SSOT).
  **층별 검토를 기본값으로** 세웠다 — 같은 날 한 작업에서 층 사이 지적이 **넷** 나왔고
  넷 다 그 자리에서 멈춰 아래층을 다시 안 썼다. 면제구(*「끝까지」*)를 함께 적었다.
  경위: [Phase 193](feature_task/phase_193.md)<!--r466983708226-->

- **2026-09-10 (4차)** — [Phase 191](feature_task/phase_191.md)<!--r667513322391--> — **판을 밟은 뒤 «밖 참조를 맞춘다»** 를
  걸음으로 세웠다(`doc-edition` §7 여섯 → **일곱**). 🔴 **`check_all` 은 별명을 맞추지 않는다** —
  10단계가 *「표기가 사전과 다르다」* 를 알리기만 하고 `--sync-refs` 는 그 묶음에 없다.
  **알맹이는 «못 하는 것» 이다** — 규격 저장소가 그 기계에 없으면 갱신 재료가 0 이라
  아무것도 안 바뀌는데 **도구가 조용히 끝나** *「맞췄다」* 로 읽힌다.
  그 제약이 [SR-90]<!--r285873312318--> 과 ADR 에만 있고 **판을 밟는 사람이 보는 자리에는 없었다.**
  사용자가 *「캐시의 별명을 갱신에 쓰면 되지 않나」* 를 물어 **기각 근거를 다시 확인**했다 —
  성질(사본이다)이라 조건과 달리 사라지지 않는다. 함정 목록은 **실측이 0건이라 안 건드렸다.**
  경위: [Phase 191](feature_task/phase_191.md)<!--r667513322391-->

- **2026-09-10 (3차)** — 검사기 병렬화의 파급으로 skill 셋을 손댔다.
  `doc-work` §2.7 · `doc-verify` §1 에 **「그 순서는 «읽는 순서» 다 — 실행은 병렬이다」** 를 넣었고,
  `doc-edition` §3 표에 **변경로그 `H1` 형식**을 등재했다(그 형식이 어느 규정에도 없어
  색인 생성기가 **조용히 건너뛰었다** — 판을 올리는 도중에 물렸다).
  앞 문서화는 조율형
  [`check_parallelism`](../../../Works/check_parallelism/work_plan.md)<!--r635290969455--> 이 갖는다.

- **2026-09-12** — [Phase 198](feature_task/phase_198.md)<!--r964267401957--> — **판을 올린 뒤 «보냈나» 를 묻는다.** `doc-edition` **§10.2 신설** · §11 체크박스.
  §10 의 화살표가 **한 방향뿐**이라 실사고가 났다 — 세 루트를 올리고도 단독 저장소 둘이 밀린 채 남았다.
  **`push` 실행은 넣지 않았다**(§7.1 이 금한다 · 도구가 저장소 고유다).

- **2026-09-10 (2차)** — [Phase 190](feature_task/phase_190.md)<!--r631913828827--> — **`doc-edition` 이 «내는 쪽» 도 맡는다**
  (`SDD` §5.3 · [SR-36]<!--r819939602229--> 이행). [Phase 189](feature_task/phase_189.md)<!--r929239144855--> 가 이은 위임이
  **한 칸 더** 남아 있었다 — `doc-work` §2.0.1 이 체계 §13 으로만 보내는데 그 §13 에는 **실행 절차가 없다.**
  **skill 을 A(내는 쪽)·B(따르는 쪽) 두 쪽으로 다시 썼다** — 174행 → **324행**.
  한 skill 에 둔 근거는 **공유 산출물**이다(이행표·`.doccheck.json` 을 한쪽은 쓰고 한쪽은 읽는다).
  **절 번호를 밀었다** — 밖에서 가리키는 것이 `§0` 하나뿐이고 그 번호는 안 움직인다.
  **함정 다섯은 실측만** 담았다(`v8.197` · 조회 다섯 번 · 재실행 한 바퀴).
  경위: [`edition_bump_skill`](../../../Works/edition_bump_skill/walkthrough.md)<!--r995021007360-->

- **2026-09-10** — [Phase 189](feature_task/phase_189.md)<!--r929239144855--> — **마감에 «판을 올릴지» 를
  묻게 하고 끊긴 위임을 이었다.** `doc-work` **§2.0.1 신설** · `doc-edition` 의
  *「그쪽은 `doc-work` 가 맡는다」* 를 **체계 §13**<!--r795932179997--> 으로 돌렸다.
  **번호를 밀지 않았다** — `§2.7`·`§2.3` 이 절 닻을 갖고 가리켜지므로 `§2.0.1` 로 열었다.

- **2026-09-09 (2차)** — [Phase 187](feature_task/phase_187.md)<!--r983978233153--> — `doc-work` §1.3<!--r450158098393-->
  골격 생성에 **선언 한 행**을 넣었다. 체계 §5.1.1 이 규격이고 이 표는 **그 순간에 떠올리게 하는 것**이다.

- **2026-09-08 (2차)** — `doc-work` §2.7 과 `doc-trace` §3 에 **`--source`** 를 넣었다.
  **이 묶음의 판단이 아니라 파급이다** — 신선도 도구의 갱신 단위가 «문서» 에서 «근거» 로
  내려간 것을 두 skill 이 따라간 것이고, 경위는
  [Phase 90](../../rule_monitoring/relation_checkers/feature_task/phase_90_source_scope.md)<!--r835361210280--> 이 갖는다.
  🔴 **`doc-work` §2.7 의 한 문장이 그 작업의 표적이었다** — *「읽은 것만 찍는다」* 에서
  읽은 것은 **문서**이고 찍히는 것은 **근거**였다.

- **2026-09-08** — **`doc-edition` 을 더했다**([Phase 184](feature_task/phase_184.md)<!--r857902425538-->).
  규격버전 이행이 **자주 하는 일인데 부를 것이 없었다** — 절차의 정본이 `--help` 와
  이행표뿐이었다. `검사 D46` 과 **짝**이다: 검사가 트리거이고 skill 이 절차다.

- **2026-09-06 (2차)** — **진입점 검사 셋을 skill 둘에 등재했다**(체계 `v8.183` · Phase 183).
  Phase 182 가 *「적을 코드가 아직 없다」* 로 미룬 `doc-verify` 몫을 마쳤다.

- **2026-09-06** — **진입점 선언을 skill 셋에 반영했다**(체계 `v8.181` · Phase 182).
  `doc-sdd` 경로 표 · `doc-work` 골격 목록 · `doc-place` 진입점 서술.
  **`doc-verify` 는 안 고쳤다** — 새 검사가 아직 없어 적을 코드가 없다(Phase 5).
  조율은 [`entrypoint_declaration`](../../../Works/entrypoint_declaration/work_plan.md)<!--r802616511092--> 가 갖는다.

- **2026-09-05 (3차)** — **문서를 쓰는 skill 9개 머리에 「제3자」 한 줄을 세웠다.**
  자리를 머리로 고른 근거는 **발화 지점**이다 — skill 은 작업을 «시작할 때» 열린다.
  **층별 판정선 표는 복제하지 않았다** — 복제한 세부는 낡는다(「필수 N」이 세 값으로 갈렸다).
  앞 문서화는 [`third_party_readability`](../../../Works/third_party_readability/work_plan.md)<!--r174458832968--> 가 갖는다 — Phase B.

- **2026-09-11 (3차)** — **규격 저장소 «링크» 로 가는 길을 냈다**(Phase 197).
  `doc-seed`·`doc-migrate`·`doc-verify`·`doc-edition` 네 곳에 한 줄씩.
  🔴 **결정·요구·설계·구현·절차서는 다 서 있었고 skill 층만 비어 있었다.**
  **판은 올리지 않았다** — 절 번호가 안 밀리고 검사도 안 바뀐다.

- **2026-09-11 (2차)** — **`doc-ocd`·`doc-sdd` 에 항목 닻과 결정 절을 적었다**(Phase 196 · 체계 `v8.208`).
  `doc-ocd` 는 시나리오 닻을, `doc-sdd` 는 주요 결정의 소제목 꼴을 갖게 됐다.
  🔴 **`doc-syrs` 는 손댈 것이 없었다** — 한 판 앞(`v8.207`)에서 이미 맞췄다.

- **2026-09-11** — **`doc-syrs` 를 «평면 꼴» 로 맞췄다**(Phase 195 · 체계 `v8.207`).
  §3.3 절 구성 · §4.2 · §4.5 가 표 꼴을 가르치고 있었고, §5 는 2026-08-28 에
  거짓이 된 서술을 달고 있었다. `doc-verify` §3 에 `검사 D50` 을 등재했다.

- **2026-09-05 (2차)** — **`doc-syrs` §7 에 «표면 검사 `C2` 지적을 판정하는 표»를 넣었다**(`Q-211`).
  `C2` 가 날짜·수치·시점 낱말을 무는데 요구 문서에서 그 셋이 **약속과 관측 두 뜻**을 갖는다 —
  낱말로는 안 갈려 사람이 §7-11 로 판정해야 한다.
  🔴 **적어 둔 자리가 없어 한 세션에서 세 번 되풀이했다.**
  실측: 요구 행 89 중 **28이 걸리고 규격 위반은 1건**이었다.
  경위: [`syrs_observation_move`](../../../Works/syrs_observation_move/walkthrough.md)<!--r322060879838-->

- **2026-09-05** — **`doc-work` 에 §1.0「내가 «안 만든 것» 을 만났을 때」를 신설했다**(435차).
  세 절에 한 항목씩 함께 넣었다 — 밖 참조 도구(§1.7) · 대기열 「방안」 물음(§1.5) ·
  사슬 순서를 가리키는 줄(§1.3).
  🔴 **「모든 작업 앞에 규정을 훑어라」로 넓히지 않았다** — 늘 붙는 규칙은 늘 안 지켜진다([SR-41]<!--r659844952337-->).
  물린 두 사례의 공통점이 **«내가 안 만든 것»** 이라 그 축으로 좁혔다.
  경위: [`recall_gaps`](../../../Works/recall_gaps/walkthrough.md)<!--r215832105293-->
  같은 날 그 표의 합류 행을 **「절 닻 둘을 나란히 남긴다」**로 고쳤다 —
  `tag:` 라고 적으면 frontmatter 의 **파일 닻**으로 읽힌다(그 오독이 실제로 났다).

- **2026-09-07** — **`검사 D41`·`D42`·`D43` 을 두 skill 의 검사 표에 등재했다**
  (`doc-work` §3 · `doc-verify` §3). 셋 다 «선언이 없는 실물을 가리킨다» 를 잰다 —
  hook 선언 · 배포 선언 · 소스 머리말이다.
  🔴 **등재 누락을 `검사 D3` 가 그 자리에서 짚었다** — 등재처 넷 중 셋을 이름으로 냈다.
  손으로 세지 않아도 되는 자리라 이 이력은 «무엇을 넣었나» 만 적는다.
  상위: [DD-RM-28](../../../SDD/020_SDD_rule_monitoring/140_path_integrity.md)<!--r236557190545--> ·
  [Phase 205](../../rule_monitoring/doc_checker/feature_task/phase_205.md)<!--r573145764430--> ·
  [Phase 206](../../rule_monitoring/doc_checker/feature_task/phase_206.md)<!--r287889905599-->

- **2026-09-04** — **`검사 D36` 을 두 skill 의 검사 표에 등재하고**
  `doc-work` §1.7 생성기 차례에 **`--fuse-anchors`** 를 넣었다.
  자리는 **전환 뒤 · 물음 앞**이다 — 닻이 제자리에 있어야 접을 것이 정해지고,
  접은 뒤라야 `--check` 가 남은 어긋남을 잰다.
  🔴 **대상이 없으면 아무것도 안 하므로 늘 두어도 해가 없다** —
  「합류 뒤에만」으로 두면 합류가 드물어 그 절차가 잊힌다.
  상위: [DD-TT-08](../../../SDD/050_SDD_tag_tool.md)<!--r400381723350--> · 체계 `v8.172`

- **2026-09-02 (3차)** — **`doc-seed` §4 의 「손으로 둘 것」을 둘 → 셋으로 맞췄다**(Phase 179 · 411차).
  `검사 D35` 는 셋을 재는데 절차서는 둘만 말했다 — 그 검사의 대응 문구가 **이 절을 가리킨다.**
  🔴 **목록 정본에는 셋 다 있었다** — 빠진 것은 «절차» 다.
  함께: `.doccheck.json` 의 두 갈래를 §4.1 로 갈랐다(임계값 ↔ 저장소 «사실»).

- **2026-09-02 (2차)** — **`doc-syrs` §3.3 에 «§1 이냐 §2 냐» 를 가르는 자로 가는 길을 냈다**(Phase 178 · 410차).
  절 구성 표가 두 절의 «뜻» 만 적고 **판정하는 법**을 안 적었다.
  🔴 **틀려도 아무 소리가 안 난다** — §2 에 넣으면 상위가 가로지름이 되는데
  위 방향(`OC`→`SR`)은 기계가 안 본다. 실측으로 요구 셋이 하루를 조용히 지났다.

- **2026-09-02** — **닻 승계에 «생성기는 그 뒤에» 를 박았다**(Phase 177 · 407차).
  종전 세 단계가 «언제 돌리나» 를 안 말해 번호가 두 자리에 사는 창이 생겼다.
  🔴 **이 줄은 보조다** — 주 방어는 생성기 쪽 가드다(순서 규칙은 그때 안 떠오른다).

- **2026-09-01** — **`doc-work` §1.4<!--r402430726297--> 에 «신설» 로 가는 길을 냈다**(Phase 176 · 399차).
  갈래는 셋 그대로 두고 표 앞에 물음 한 줄을, 둘째·셋째 갈래의 조치 칸에
  `doc-syrs` 로 가는 길을 붙였다. 🔴 **물음은 `doc-syrs` §0·§1 이 이미 갖고 있었고**
  그리로 가는 길만 없었다 — 판정 내용을 옮겨 적지 않았다(SSOT).

- **2026-08-30 (2차)** — **`doc-syrs` `C1` 에 캐비엇 한 줄**을 달았다 —
  *「관찰은 대상 밖이다. 걸리는 것은 문장 끝의 매핑 꼬리표」*.
  표면 검토가 짚은 **12건 중 8건이 「관찰」** 이었다(374차).

- **2026-08-30** — **`검사 D32` 를 자기검사 표에 등재했다**(`doc-work` §3 · `doc-verify` §3).
  폴더가 된 문서의 절 번호 유일성이다 — 🔴 **절 닻을 «먼저» 심는다** 를 함께 적었다.

- **2026-08-28 (340차)** — `doc-ocd`·`doc-syrs`·`doc-sdd` **셋의 §7** 에서
  「낡는 내용」의 **가르는 기준**을 바꿨다 — 종전 *「대상이 바뀌면 거짓이 되는가」* 는
  읽는 사람이 쓸 수 없었고, **「«언제» 를 밝혔나」** 로 세 경우를 갈랐다.
  같은 절의 표면 항목 `C2` 물음도 함께 뒤집었다(**한쪽만 고치면 갈라진다**).
  판정은 [ADR-0021](../../../Decisions/0021_surface_check_by_external_model.md)<!--r825763168345--> §7,
  경위는 [`surface_c2_target`](../../../Works/surface_c2_target/walkthrough.md)<!--r227965190663-->.

- **2026-08-28 (318차)** — `doc-verify` §3 · `doc-work` §3 에 **`E5`** 를 등재했다.
  함께 `doc-work` §4 의 등급 행을 **「도구가 조용히 건너뛴다」** 까지 넓혔다 —
  CRLF 는 렌더를 안 깨뜨리므로 종전 「오류」 정의로는 담기지 않는다.

- **2026-08-26 (302차)** — **[Phase 169](feature_task/phase_169.md)<!--r974293470103-->** — §1.7 표 첫 행에
  **새 절 닻은 `--mint` 로 받는다**를 넣었다. 그 행은 *「조회한다」* 까지만 적어
  **가리킬 대상이 이미 있는 경우만** 전제하고 있었다.
  🔴 **생성기 차례에는 안 넣었다** — `--mint` 는 아무것도 안 고치고 예약도 안 한다.
  앞 문서화는 [`mint_in_procedure`](../../../Works/mint_in_procedure/work_plan.md)<!--r752321179009--> 가 갖는다.

- **2026-08-26 (300차)** — `doc-verify` §3 · `doc-work` §3 에 **`E4`·`D30`** 을 등재했다.
  🔴 `E4` 는 298차 신설인데 두 skill 어디에도 없었다 — `CODE_ORDER` 에서 빠져
  `검사 D3` 가 조용했다. 경위: [`section_count_check`](../../../Works/section_count_check/walkthrough.md)<!--r153801566663-->

- **2026-08-26 (297차)** — **[Phase 166](feature_task/phase_166.md)<!--r292794355865-->** — `doc-work` §2.7 과
  `doc-verify` §1 에 **11단계**를 실었다. 개수 대신 **서수**만 더했다 — 총계는 다음 단계가 붙으면 낡는다.
  앞 문서화는 조율형 [`works_index`](../../../Works/works_index/work_plan.md)<!--r150187615195--> 가 갖는다.

- **2026-08-26 (6차)** — **[Phase 161](feature_task/phase_161.md)<!--r936234743918-->** — `§2.7` 에
  **「남의 STALE 이 섞여 있으면 `--file` 로 내 것만 찍는다」**를 넣었다.
  경고 기준선에는 그 모드가 «없다»는 것도 함께 적었다 — **총계라 성립하지 않는다.**

- **2026-08-26 (4차)** — `doc-verify`·`doc-work` 에 **`검사 D29`** 행을 더했다(체계 `v8.147`).
  별명과 목적지가 어긋난 링크를 잡는다 — 허용 규칙 넷은 체계 §5.6 이 갖는다.
  경위: [`alias_target_mismatch`](../../../Works/alias_target_mismatch/walkthrough.md)<!--r204320549825-->

- **2026-08-26 (5차)** — **[Phase 160](feature_task/phase_160.md)<!--r829594227331-->** — `존재` 갈래 중
  **기계가 «전부» 재는 물음 셋**을 `doc-ocd` 에서 뺐다(`검사 D26` · `검사 D21` 둘).
  `doc-sdd` 의 `implements` 물음은 **절반만 덮여(overwrite)** 범위를 적고 남겼다.

- **2026-08-26 (4차)** — **[Phase 159](feature_task/phase_159.md)<!--r638624755578-->** — `doc-work` §1.7 에
  「번호를 엉뚱한 절에 붙인다」 한 줄과 생성기 차례의 **`--check`** 한 줄을 넣었다.
  🔴 **§2.7 은 이미 옳았고 이 절만 갈려 있었다.** 노이즈는 0 이다(실측).
  같은 하루에 오배정 실사고가 **다섯** 났다.

- **2026-08-26 (3차)** — **[Phase 158](feature_task/phase_158.md)<!--r204246057054-->** — 층 전용 코드 다섯을 등재했다.
  `doc-ocd` `L2` · `doc-sdd` `D21`·`L2` · `doc-impl` `D20`·`D27`.
  🔴 **`검사 D28` 이 이 자리를 이제 «잰다»** — 손으로 맞추던 것이 기계로 넘어갔다(체계 `v8.146`).
  경위: [`check_code_layer_map`](../../../Works/check_code_layer_map/walkthrough.md)<!--r289662971448-->

- **2026-08-26 (3차)** — **[Phase 156](feature_task/phase_156.md)<!--r593797795160-->** — `C1` 물음에서
  「머리글 `하위` 목록」을 뺐다(`doc-sdd`·`doc-syrs`). `검사 D21` 이 그 자리를 이미 재고
  통과시키는데 검토자가 각 3회 되풀이 짚어 **오탐이 신호를 갉았다.**
  🔴 **이행표 셋째 칸은 남겼다** — `검사 D10` 은 첫 칸만 본다(실측).
  **규격은 섰는데**(체계 §4.4.2 `v8.144`) **재는 코드가 0 이라 그 물음이 «유일한 장치» 다** —
  근거를 skill 그 자리에 적었다(peer 지적 · 2026-08-26).

- **2026-08-26 (2차)** — **[Phase 155](feature_task/phase_155.md)<!--r236105938441-->** — `doc-ocd` 의 낡은 서술 여섯을 걷고
  `D26`·`D27` 을 다섯 skill 에 등재했다.
  🔴 **넷이 「실물은 지금 …」 꼴의 현재 상태 서술**이었고 넷 다 해소된 것이었다 —
  `doc-ocd` §7 8번이 사슬 문서에 대해 금지하는 형태인데 **skill 자신은 그 규율 밖에 있었다.**
  `W7` 오기는 **세 skill**에 번져 있었다(한 줄을 베꼈다).
  🔴 *"`검사 D3` 명부에 층별 skill 넷을 넣는다"* 는 **성립하지 않았다** — [Q-129](../../../Project_Task/completed_271_300/entry_2026-08-26_check_code_layer_map.md)<!--r219077204280--> 로 열었다.
  경위: [`ocd_chain_checks`](../../../Works/ocd_chain_checks/walkthrough.md)<!--r777515044092-->

- **2026-08-26** — **[Phase 152](feature_task/phase_152.md)<!--r287242986068-->** — 층별 skill 의 자기검사 표를 실물에 맞췄다(`doc-syrs` 다섯 · `doc-sdd` 둘).
  앞 문서화는 조율형 [`chain_gap_check`](../../../Works/chain_gap_check/work_plan.md)<!--r407922787353--> 가 갖는다.

- **2026-08-28** — 두 skill 의 검사 표에 **`R4`(없는 코드 심볼)** 를 등재했다(`검사 D3`).
  `doc-work` 의 `R3` 설명에서 *「이쪽은 `.py` 다」* 를 **「소스다」** 로 고쳤다 —
  검사가 언어 표를 쓰게 되어 그 문장이 낡았다([SR-19]<!--r666153105159-->).
  경위: [`doc_symbol_liveness`](../../../Works/doc_symbol_liveness/walkthrough.md)<!--r243475014676-->.

- **2026-08-26** — **마감에 «닻 승계» 단계가 들어왔다**([Phase 17](feature_task/phase_17.md)<!--r876242929257-->).
  대기열 항목의 첫 칸이 `[Q-n]<!--t번호-->` 가 되어(체계 `v8.141`),
  닫을 때 그 번호를 완료 항목의 `tag:` 로 옮긴다. **지우기 «전» 에 한다.**
  반대 방향 grep 도 두 표기를 찾게 했다.

- **2026-08-22 (2차)** — 두 skill 의 검사 표에 **`R3`** 를 등재했다(`검사 D3`).
  경위: [`source_ref_guard`](../../../Works/source_ref_guard/walkthrough.md)<!--r867568268881-->.

- **2026-08-22** — 두 skill 의 검사 표에 **`D17`·`D18`(마커)** 를 등재했다(`검사 D3`).
  경위: [`marker_rollout`](../../../Works/marker_rollout/walkthrough.md)<!--r204075159414-->.

- **2026-08-17** — **유형 이름을 `module형` 으로**(체계 `v8.70` · [Phase 14](feature_task/phase_14.md)<!--r739452043450-->).
  `doc-place` §0 표와 `doc-work` §6·§2.3 이 옛 이름을 쓰고 있었다.
  🔴 **규격만 고치면 AI 가 없는 유형 이름을 계속 쓴다** — `v7.22` 의 실사고가 그것이었다.

- **2026-08-16 (10차)** — **`type` 은 파일 이름이 정한다**([Phase 13](feature_task/phase_13.md)<!--r319505049682-->).
  §1.3 골격 표에 그 안내를 넣고 **옛 값이 회수됐음**을 밝혔다.
  🔴 **값 목록은 옮겨 적지 않았다** — [체계 §5.2.0]<!--r227778700382--> 이 정본이다(SSOT).

- **2026-08-30** — **`검사 W15` 를 두 표에 등재**([Phase 174](feature_task/phase_174.md)<!--r735525552206-->).
  진행 중 항목이 **열린 채 오래됐나**를 재는 검사다.
  🔴 **등재처가 «넷» 이었다** — `체계 §5.6` · 두 skill 에 더해
  `Guide/system_internals.md` 의 코드 표도 대상이다. `검사 D3` 가 그것을 짚었다.
  🔴 **skill 을 고치면 배포를 다시 돌린다** — Gemini 쪽은 copy 라 낡는다.
  경위: [`task_staleness_check`](../../../Works/task_staleness_check/walkthrough.md)<!--r905003033854-->

- **2026-08-16 (9차)** — **`검사 F5`·`W14` 를 두 표에 등재**([Phase 12](feature_task/phase_12.md)<!--r138902583508-->).
  `W14` 행에 *"지금 다 고치라는 뜻이 아니다"* 를 적었다 — **래칫**이기 때문이다.

- **2026-08-16 (8차)** — **`검사 W13` 을 두 표에 등재**([Phase 11](feature_task/phase_11.md)<!--r586340073387-->).
  `W12` 가 `W11` **앞**에 있던 것도 번호순으로 되돌렸다 —
  [체계 §5.6]<!--r111260224460--> 은 `v8.65` 에서 고쳤는데 **skill 쪽 둘만 남아 있었다.**

- **2026-08-16 (7차)** — **`L4` 범위 서술을 실제와 맞췄다**([Phase 10](feature_task/phase_10.md)<!--r892768180866-->).
  *"`Works/` 안만 본다"* 는 종전 서술인데, 지금은 **셋을 본다** —
  고정 이름 · 접두(`entry_*`·`completed_*`) · 폐기된 이름.
  🔴 **`Works/` 한정은 `walkthrough.md` 하나뿐이다.**

- **2026-08-16 (6차)** — **skill 이 생성기를 부르게 했다**([Phase 9](feature_task/phase_09.md)<!--r208842608998-->).
  `doc-work` §2.3 의 넷째 단계가 「손으로 옮긴다」에서 「생성기를 돌린다」로 바뀌었고,
  검사 표에서 **`D7` 행이 세 곳에서 함께** 사라졌다(`검사 D3` 가 그 일치를 센다(count)).
  🔴 **배포는 남아 있다** — `install/sync_all.ps1` 은 사용자가 실행한다.

- **2026-08-16 (5차)** — **skill 5건을 새 이름으로**([Phase 8](feature_task/phase_08.md)<!--r316069218889-->).
  **자리가 둘인 곳은 둘 다 적었다** — `진척서(work_task·feature_task)` 처럼.
  한쪽만 적으면 다른 자리에서 **틀린 지시**가 된다.
  🔴 **배포는 남아 있다** — `install/sync_all.ps1` 은 사용자가 실행한다.

- **2026-08-16 (4차)** — **문서 종류에 맞춘 개명**([Phase 8](feature_task/phase_08.md)<!--r316069218889--> · 조율형 [`rename_by_document_kind`](../../../Works/rename_by_document_kind/work_plan.md)<!--r757328101927-->).
  skill 5건이 **새 파일 이름을 말하게 한다** — 🔴 **아직 하지 않았다**(3단).
  개명이 저장소 셋에서 다 끝나기 전에 새 이름을 말하면
  아직 안 옮긴 저장소에게 **틀린 지시**가 된다.

- **2026-08-15 (3차)** — **skill 이 체계에서 갈라진 자리 넷**을 메웠다([Phase 7](feature_task/phase_07.md)<!--r679339673640-->).
  🔴 **§1.1 이 규칙 위반을 «유도» 하고 있었다** — *"세 파일을 다 만든다"* 로만 적어
  `Implementation/` 의 `walkthrough` 제외가 없었다. 어제 정리한 **11건**이 그렇게 생겼다.
  **§2.3 에는 [체계 §4.14.2]<!--r183608548257--> 흐름의 «넷째 단계» 가 없었다** — 검사 표의 `D7` 행에만 있어
  **검사가 잡은 뒤에야** 알게 됐다.
  **검사는 생긴 뒤에 잡고 절차는 생기기 전에 막는다** — 둘은 대체재가 아니다.

- **2026-08-15 (2차)** — 두 skill 의 신선도 명령줄에 **`--all-roots`** 를 반영했다.
  `doc-verify` §1 에는 **8단계와 대가가 다른 이유**를 한 문단으로 적었다 —
  같은 옵션 이름이라 *"왜 하나는 단계를 더하고 하나는 바꾸나"* 가 곧 되물어질 자리다.
- **2026-08-15** — 두 skill 의 **검사 코드 표에 `D7`**(Unit 발췌 누락)을 등재했다.
  이쪽은 **`검사 D3` 가 강제한다** — 코드는 세 목록을 대조하므로 빠뜨리면 그 자리에서 뜬다.
  아래 7단계 건과 반대 방향이다: **단계**는 이름으로 세어 침묵하고 **코드**는 잡힌다.

- **2026-08-14** — 두 skill 의 검사 절에 **`check_all` 7단계**(작업공간 축)를 등재했다.
  🔴 **`검사 D4` 가 강제하지 못하는 자리다** — `D4` 는 **스크립트 이름**으로 세는데
  `check_docs` 는 이미 두 절에 있어 침묵한다. 6단계 때 `doc-verify` §1 이 적어 둔 그대로다.
  **손으로 등재하고 시험이 대신 지킨다**(`tests/test_check_all.py`).

- **2026-08-01** — 최초 작성. 체계 **v7.22**(배치 판별을 산출물 기준으로)에 따라
  **스킬을 키우는 자리**로 신설했다. **`Works/skillization` 을 옮기지 않았다** —
  그것은 `closed` 박제이고, 박제를 갱신형 폴더에 넣으면 수명주기가 어긋난다.
  과거는 링크로 잇고 **앞으로의 변경만** 여기 쌓는다.

---

> **이 문서가 쓰는 기호**([체계 §1.2](../../../documentation_system/010_notation.md)<!--r786734686802-->): 🔴 **가장 자주 틀리는 곳** · 🟢 **되고 있음·통과**

## 📖 용어 요약표 ([WP-17]<!--r615032407641-->)

| 용어 | 쉬운 설명 |
|------|-----------|
| 묶음 | 함께 바뀌는 스킬끼리 묶은 단위 |
| 파생본 | 정본을 베껴 만든 사본. 정본이 바뀌면 조용히 갈라진다 |
| 전수(全數) 목록 | *"여기 없는 것은 없다"* 로 못 박은 목록 |
| 오탐 | 정상인 것을 결함으로 잡는 것. 믿고 고치면 더 나빠진다 |
| 박제 | 종료 시 굳혀 더 고치지 않는 문서 |
