---
type: phase
updated: 2026-10-28
status: closed
tag: t866613386671
---

## Phase 227 — 표면 검토가 `MRS` 를 받는다 · 공통 물음만 (2026-10-28)

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **상위** | [계획서](../feature_plan.md)<!--r914266666500--> · 앞 Phase [226](phase_226.md)<!--r399981182360--> |
| **조율** | [chain_doc_scope 계획서](../../../../Works/chain_doc_scope/work_plan.md)<!--r500859983802--> — 조율표의 E |
| **변경 대상** | `scripts/check_surface.py` 의 `LAYER_DIR` · `CHAIN_DIRS` · `item_digest` · `scripts/gen_surface_prompt.py` 의 `LAYER_SKILL` · `LAYER_ONLY` · `layer_items` · `scripts/surface_candidates.py` 의 `LOWER` · `hooks/surface_check_notice.py` 의 `CHAIN` |
| **상태** | **닫았다**(2026-10-28) |

---

### 무엇을 바꿨나

- [x] 층 표에 `MRS` — 경로 `documents/MRS/` 가 층 `MRS` 다. `CHAIN_DIRS` 는 층 표에서 짓게 했다(두 벌이던 목록).
- [x] `MRS` 는 `doc-ocd` 를 빌리되 **공통 물음(`C*`)만** — `LAYER_ONLY` · `layer_items`. 프롬프트와 항목 지문이 같은 함수를 부른다.
- [x] 후보 규칙 `LOWER` 에 `MRS` 의 «아래»(`OC` · `SR` · `DD` · `IT`).
- [x] hook 의 알림 경로에 `documents/MRS/`.
- [x] 시험 — `test_gen_surface_prompt.py` 의 `TestMrsLayer` 셋 · `test_check_surface.py` 하나(`MRS` 는 층 · 시험 문서는 아님) · `test_surface_hook.py` 의 경로 고정을 넷으로 · hook 경로와 검사기 층 표가 같은지 하나.

### 판단

- **`OCD` 의 항목 지문은 그대로다** — 거르기가 `MRS` 에만 걸려, 기존 `OCD` 문서가 «전부 새것» 으로 다시 검토되지 않는다.
- **시험 문서는 받지 않는다** — «어떻게 재나» 가 본업이라 하위층 혼입 물음이 오탐을 낸다([SR-43]<!--r150995637068-->).

### 실제로 돌려 봤다

따르는 저장소의 `MRS` 를 보내지 않았다 — 사업 내용이 밖으로 나가고 그쪽에 상태 파일을 쓴다.
대신 scratchpad 에 가짜 `MRS` 를 만들어 위반 둘을 심고 끝까지 돌렸다 — **물음 2(`C1` · `C2`) · 지적 2**, 심은 두 줄(하위층 ID · 날짜 없는 «지금»)을 정확히 짚었다.
