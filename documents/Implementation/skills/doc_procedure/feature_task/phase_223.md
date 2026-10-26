---
type: phase
updated: 2026-10-26
status: closed
tag: t937692599598
---

## Phase 223 ✅ — 본문 언어 skill `doc-language` · skill 설명 한·영 병기 (2026-10-26)

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **상위** | [계획서](../feature_plan.md)<!--r682138365086--> · 설계 [DD-DS-30]<!--r821061272031-->(본문 언어 — 심은 «뒤» 에 옮긴다) |
| **지킬 요구** | [SR-142]<!--r886899020309--> — project 가 본문 언어를 설정으로 갖는다 · [SR-143]<!--r711315136367--> — 같은 말은 같은 번역어 |
| **조율** | [public_release 계획서](../../../../Works/public_release/work_plan.md)<!--r213213563302--> 의 Phase D — 차례 12 |
| **변경 대상** | 새 skill `skills/doc-language/SKILL.md` · `doc-adopt` · `doc-work` · 모든 skill 의 `description` · 설계 `SDD_skills` 묶음 표 · `Guide/invocation_map` |
| **상태** | **닫았다**(2026-10-26) — 새 skill 하나 · 기존 skill 둘 · 설명 열넷 · 목록 둘. 규격 두 줄과 판은 조율형 계획서의 차례 13 |

---

### 계획

1. **앞 문서화** — 이 문서 · 계획서 `implements` (2026-10-26 · 지금)
2. **새 skill `doc-language`** — [SDD_DS §3.27.1]<!--r372366034733--> ~ [SDD_DS §3.27.3]<!--r441755489397--> 의 절차를 판정 순서로 세운다
3. **기존 skill 두 곳** — `doc-adopt` 의 «사람에게 물을 값» 에 문서 언어 · `doc-work` 의 골격 생성에 `doc_language` 한 줄
4. **skill 설명 한·영 병기** — 모든 skill 의 `description` «앞» 에 영어 한 문장(계획서 결정 9)
   - 앞에 두는 까닭: 설명이 이미 길다(가장 긴 것 1,692자 · 2026-10-26). CLI 가 자른다면 뒤에 붙인 영어부터 사라진다
5. **목록 둘** — 설계 `SDD_skills` 의 «문서 절차» 묶음 · `Guide/invocation_map` 의 «시나리오 → 도구»
6. **확인** — 전체 시험 · `check_all` → 결과를 읽은 다음 호출에서 커밋 · push

- 규격 두 줄(`.doccheck.json` 열쇠 목록 · 용어집 절의 «번역어» 구역)은 이 Phase 가 아니라 조율형 계획서의 차례 13(판 올림)이 맡는다 — 규격 조각은 판과 한 커밋이다.

### 진행

- (2026-10-26) 열었다.
- (2026-10-26) **새 skill `doc-language`** — 값 정하기 · 여섯 걸음 · 그대로 두는 것 · 병기 · 번역어 구역 · 이후 · 하지 않는 것. 자기 절 참조 셋에 닻을 심었다(`검사 D22`)
- (2026-10-26) **기존 skill 두 곳** — `doc-adopt` 의 «물을 값» 이 넷에서 다섯이 됐다(문서 본문 언어 · seed 직후) · `doc-work` §1.4 골격 표에 «본문 언어» 행
- (2026-10-26) **skill 설명 열넷** 앞에 영어 한 문장 — 이미 영어인 넷(`pandoc-slide-optimizer` · `pilot-hello` · `wiki-*` 둘)은 그대로
  - 처음 돌린 스크립트는 «한글로 시작하는 설명» 만 골라 다섯을 빠뜨렸다(`project` · `OCD` · `SDD` · `SyRS` · `Implementation` 으로 시작) — «첫 40자 안에 한글이 있나» 로 바꿔 다시 돌렸다
- (2026-10-26) **목록 둘** — 설계 `SDD_skills` 의 문서 절차 묶음 · 채택 게이트 표(«다섯 중 넷») · `Guide/invocation_map` 의 세 표에 `OC-0038` → `doc-language`
