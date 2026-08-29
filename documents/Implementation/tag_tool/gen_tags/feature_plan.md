---
type: feature_plan
updated: 2026-08-28
status: draft
tag: t532428285252
implements: [DD-TT-01, DD-TT-02, DD-TT-03, DD-TT-04,
             DD-TT-05, DD-TT-06, DD-TT-07]
source:
  - documents/SDD/tag_tool_design.md
  - scripts/gen_tags.py
---

# `gen_tags` — Tag 사전과 참조를 맞추는 도구 · 계획

| 항목 | 내용 |
|------|------|
| **상위** | [`SDD` Tag 도구 설계](../../../SDD/tag_tool_design.md)<!--r400381723350--> — `DD-TT-01`~`07` |
| **진척** | [feature_task.md](feature_task.md)<!--r767435030204--> |
| **산출물** | [`scripts/gen_tags.py`](../../../../scripts/gen_tags.py) |

> **세부 설계는 여기 두지 않는다** — 정본은 [`SDD` Tag 도구 설계](../../../SDD/tag_tool_design.md)<!--r400381723350--> 다.
> 여기 옮겨 적으면 두 벌이 되어 갈라진다([체계 §4.3]<!--r578290112078-->).

> **이 문서가 쓰는 기호**([체계 §0.2]<!--r786734686802-->): 🟢 **끝남·통과** · ⬜ **아직** — 상태 표시 전용

> **`DD-TT-06` 이 2026-08-23 에 바뀌었다** — 파일 닻이 `H1` 에서 **frontmatter** 로 간다.
> 이 Feature 가 그것을 이행한다 — 조율형
> [`frontmatter_file_anchor`](../../../Works/frontmatter_file_anchor/work_task.md)<!--r284319585816--> 단계 B~D.
> **보존이 부여보다 먼저다** — `HEADER` 가 통짜 템플릿이라 심은 닻이 다음 실행에 사라진다.

---

## 1. 이 Feature 가 무엇인가

**Tag 표기를 훑어 사전을 만들고, 참조를 그 사전에 맞춘다.**
절 참조·추적 ID·파일 참조가 모두 이 도구를 지난다.

## 2. 왜 `helpers` 가 아닌가

**helper 는 요구 대응이 «없는» 것**이다(`SDD §helper` 판정 질문).
`gen_tags` 는 `SR-53`·`SR-55`~`SR-60` 을 **직접 이행한다** — 약속이지 수단이 아니다.

> **Phase 01~12 는 종전에 `rule_monitoring/helpers/` 에 있었다**(2026-08-20 이전).
> 그 Feature 는 helper 설계를 이행하므로 **자리를 잘못 잡은 것**이었고,
> 조율형 [`tag_alias_model`](../../../Works/tag_alias_model/work_plan.md)<!--r466326868214--> **Phase 5** 가 옮겼다.
> 번호는 `06`~`17` → `01`~`12` 로 다시 매겼다 — **번호 공간은 Feature 안에서 유일하다**([체계 §3.13.3]<!--r781179298565-->).

## 3. 다음에 할 것

**조율형 [`tag_alias_model`](../../../Works/tag_alias_model/work_plan.md)<!--r466326868214--> Phase 11** 이 받는다 —
표기 마이그레이션과 접두 제거.
**Phase 7~9 는 끝났다** — 사전 왕복(13) · 별명 생성기(14) · ID 기계 제거와 모드 분리(15).

> **아직 없는 것**: `--auto-anchor`(원문에 닻 심기) · 접두 제거(`PREFIX_REF`·`by_sec`).
> 뒤엣것은 **표기를 옮긴 뒤**에 지운다 — 지금 지우면 참조 3,090건이 무주공산이 된다.

## 변경이력

- **2026-08-29** — **닻 자리를 리터럴에서 뺐다**([Phase 28](feature_task/phase_28.md)<!--r210739166150-->).
  `check_docs.anchor_dirs()` 를 읽는다 — 판정을 베끼지 않는 것은 `doc_roots_or_self` 위임과 같은 형태다.
  🔴 `SYNC_DIRS` 는 축이 달라(«배포되는가») 함께 빼지 않았다.

- **2026-08-28 (321차)** — `GENERATED` 에 **`traceability`** 를 더했다(체계 `v8.152`).
  빠뜨리면 `--convert-links` 가 열쇠를 붙이고 그 생성기가 다음 실행에 지우는 **왕복**이 난다 —
  297차에 같은 것을 빠뜨렸고 **열쇠 없는 링크가 마침 0이라 안 났다.**
  🔴 짝 설계의 *「지금 «셋» 이다」* 도 함께 걷었다 — **개수를 손으로 적으면 늘 때마다 낡는다.**

- **2026-08-28 (318차)** — **읽기를 `read_doc()` 한 자리로 모았다**([Phase 27](feature_task/phase_27.md)<!--r426608920880-->).
  `anchor_by_file()` 이 frontmatter 를 `"---" + LF` 로 판정해 **CRLF 파일을 통째로 건너뛰었고**,
  그 파일을 가리키는 링크에 열쇠가 안 붙었다(2026-08-27 실사고).
  파싱 자리 **여섯**을 그리로 모았고, 🔴 **바이트를 되비교하는 자리는 그대로 두었다** —
  접어서 읽으면 멱등 판정이 무너진다. 경위: 조율형 [`doc_eol_check`](../../../Works/doc_eol_check/work_plan.md)<!--r985975293337-->.

- **2026-08-27** — **루트 판정을 공통 자리로 위임했다**(`Q-125` · 312차) — `check_docs.doc_roots_or_self`.
  자기 사본을 두면 나머지 넷을 고칠 때 **다섯 벌**이 된다.
  앞 문서화는 [`generators_multi_root`](../../../Works/generators_multi_root/work_plan.md)<!--r223485317569-->.

- **2026-08-26 (297차)** — `GENERATED` 에 **`works_index`** 를 더했다(체계 `v8.148`).
  Phase 를 열지 않았다 — 기능이 아니라 **목록 한 칸**이다.
  🔴 빠뜨리면 두 생성기가 서로 덮는다(cover) — `--convert-links` 가 붙인 열쇠를
  `gen_works_index` 가 다음 실행에 지운다. 297차에 실제로 빠뜨렸고
  **열쇠 없는 링크가 마침 0이라 안 났다.** 시험으로 굳혔다.
  경위: [`works_index`](../../../Works/works_index/walkthrough.md)<!--r469759654017-->

- **2026-08-26** — **[Phase 26](feature_task/phase_26.md)<!--r546399298080-->** — `--check` 메시지 낱말을 판정 범위에 맞췄다.
  `moved` 가 「다시 쓸 파일」이라 **경로 재작성도** 그 줄로 나오는데 낱말이 「절 이름」만 말했다.
  🔴 근거는 **재현된 오독 둘**이다 — 2026-08-26 에 두 세션이 각각 한 번씩 범위를 잘못 읽었다.
  경위: [`alias_target_mismatch`](../../../Works/alias_target_mismatch/walkthrough.md)<!--r204320549825-->

- **2026-08-26 (2차)** — **루트마다 돈다**([Phase 25](feature_task/phase_25.md)<!--r834586603782-->).
  [SR-53]<!--r500305489772--> 의 「루트 목록」이 미이행이었다 — 짝 도구 둘은 이행했는데
  이 도구만 `<root>/documents` 하나를 전제했다. `main` 을 `run_root` 로 떼고 반복한다.

- **2026-08-26** — **두 닻의 정의를 적은 주석을 현재 규격에 맞췄다**(코드 주석만).
  `ADR-DS-0021` 이 파일 닻을 frontmatter 로 옮긴 뒤에도 주석이 `H1` 을 그렇게 부르고 있었다.
  **`is_file` 갈래는 지우지 않았다** — 실물 0 인 죽은 길임을 주석이 밝힌다.
  **짝 설계·규격은 이미 맞았다** — 뒤처진 것은 주석 하나뿐이었다.

- **2026-08-26** — **절 닻의 «번호» 를 뽑아 준다**([Phase 24](feature_task/phase_24.md)<!--r287280164277-->).
  `--mint N` 은 아무것도 고치지 않고 겹치지 않는 값만 찍는다.
  파일 닻은 `--plant-anchors` 가 뽑아 줬으나 **절 닻에는 그 자리가 없어**
  사람이 번호를 지어내게 되어 있었다. **어디에 심을지는 판정하지 않는다.**

- **2026-08-24** — **「생성물」 목록이 한 파일 안에서 두 벌이었다**
  ([Phase 23](feature_task/phase_23.md)<!--r357882092544-->). `GENERATED`(셋)와 `_is_generated()`(둘)가
  서로 다른 값을 갖고 있었다 — 회수된 `index` 를 빼고 **한 벌로** 모았다.
  **건너뛰는 것은 그대로다** — 생성 색인의 열쇠는 **그 색인의 생성기**가 낸다(체계 `v8.128`).

- **2026-08-23** — **`DD-TT-07`(규격 밖 표기의 생성 차단)이 섰고 `Phase 21` 이 이행했다.**
  이 도구가 중첩형을 «만들던» 세 갈래를 막는다 — 추론 · 부착 · 접두형 이행.
  **자리 판정의 정본은 `check_docs` 로 갔다** — `RECORD_ROW`·`fence_mask` 와 같은 길이다.
  `implements` 를 `DD-TT-01`~`07` 로 넓혔다 — **`06` 이 빠져 있었다**(2026-08-20 신설분).
  앞 문서화는 조율형 [`tag_nest_prevention`](../../../Works/tag_nest_prevention/work_plan.md)<!--r465516478408--> 가 갖는다.

- **2026-08-22 (3차)** — **`DD-TT-03` 의 펜스 제외가 «부분 해제» 됐다** — 마커는 본다.
  이행이 시작되면 이 도구가 **정의 줄과 마커 번호**를 다루게 된다.
  경위: [`marker_notation`](../../../Works/marker_notation/walkthrough.md)<!--r791524608395-->.

- **2026-08-22 (2차)** — **설계가 실물을 따라왔다** — `DD-TT-03` 의 소스 갈래가
  「훑는다」에서 **「훑지 않는다」**로 바뀌었다. 이 도구는 처음부터 `*.md` 만 훑었고,
  [SR-60]<!--r482523573845--> 은 **한 번도 이행된 적이 없었다**. 경위: [`tag_notation_by_position`](../../../Works/tag_notation_by_position/walkthrough.md)<!--r209713855481-->.

- **2026-08-22** — **[Phase 20](feature_task/phase_20.md)<!--r980470566635-->** — 펜스 판정을 `check_docs` 에서 가져온다.
  🔴 이 도구는 **글자를 고치므로** 펜스를 못 알아보면 그 안에 열쇠를 붙인다(실측 3건).
  경위: [`fence_mask_unification`](../../../Works/fence_mask_unification/walkthrough.md)<!--r673028082474-->.

- **2026-08-22 (229차)** — **접두형을 «살리지 않고 옮긴다»**([Phase 19](feature_task/phase_19.md)<!--r811432933846-->).
  `SKILL_REF` → **`PREFIX_REF`** 로 개명했다 — `skills/` 전용이 아닌 지 오래다.
  🔴 **저장소는 한 글자도 안 바뀌었다** — 남은 15건이 전부 도구가 안 보는 자리였다.
  앞 문서화는 조율형 [`prefix_ref_retirement`](../../../Works/prefix_ref_retirement/work_plan.md)<!--r128164531133--> 이 갖는다.

- **2026-08-22 (228차)** — **경로형에서 절 번호 갱신이 멈추던 것을 고쳤다**([Phase 18](feature_task/phase_18.md)<!--r660720307950-->).
  `SKILL_REF` 의 그룹이 넷 → **다섯**이다. `SPAN_KEY`·`TAG_IN_TITLE` 도 경로를 받는다.
  앞 문서화는 조율형 [`tag_regex_path_blind`](../../../Works/tag_regex_path_blind/work_plan.md)<!--r358574652939--> 이 갖는다.

- **2026-08-22 (227차)** — **갱신 제외를 `fixed` 로 이름 지었다**([Phase 17](feature_task/phase_17.md)<!--r248278085249-->).
  이 도구가 보는 지시는 `fixed` 하나다 — `no_check` 는 검사 축이라 `check_docs.py` 가 본다.
  앞 문서화는 조율형 [`tag_directive_layer`](../../../Works/tag_directive_layer/work_plan.md)<!--r205349603384--> 이 갖는다.

- **2026-08-20** — Feature 를 열었다. `helpers` 에서 Phase **12건**을 옮겨 왔다.
  **설계가 형제로 서면서**([`SDD` Tag 도구 설계](../../../SDD/tag_tool_design.md)<!--r400381723350-->) 짝 Unit 도 형제가 됐다 —
  `SDD_Top` §1 이 **설계 하나 = Unit 하나**를 지킨다.

## 용어 요약표

| 용어 | 쉬운 설명 |
|------|-----------|
| 닻(anchor) | 원문에 심는 `[별명]<!--t번호-->`. **이름의 원본**이다 |
| 참조 | 그것을 가리키는 `[별명]<!--r번호-->` |
| 사전 | `Tag.md` — 번호로 원문을 찾는 창구. **생성물**이다 |
| helper | 요구 대응이 **없는** 보조 도구. `gen_tags` 는 여기 해당하지 않는다 |
