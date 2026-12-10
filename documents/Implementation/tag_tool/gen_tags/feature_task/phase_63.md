---
type: phase
updated: 2026-12-10
status: closed
tag: t317537767994
---

## Phase 63 — 문서 언어가 영어인 루트에서도 기록 행을 알아본다 ✅ (2026-12-10)

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **상위** | [계획서](../feature_plan.md)<!--r532428285252--> · 앞 Phase [62](phase_62.md)<!--r527012648618--> |
| **조율** | [en_seed_residue_q579 계획서](../../../../Works/en_seed_residue_q579/work_plan.md)<!--r303193979443--> — 병렬 묶음 나(들이기 순서 셋째) |
| **이행** | Tag 도구 설계 [DD-TT-03]<!--r660463774686--> 의 «「대상」 머리글 행» 제외 — 판정은 `check_docs.RECORD_ROW` 가 정본 — 대기열 `Q-584` |
| **변경 대상** | `scripts/gen_tags.py`(import · `main` 진입 · 기록 행 판독 두 곳) · `tests/test_gen_tags.py` · 이 파일 · 진입점 색인 |
| **상태** | **닫았다**(2026-12-10) — 완료 876차 · 판 `v8.339` |
| **작성자** | Claude (Opus 5.5) · 작업자 AI 세션 `aas-worker-20261210-7` |

### 조정 기록

조정 기록은 [진척](../../../../Works/en_seed_residue_q579/work_task.md)<!--r743270831052--> 이 갖는다.

### 무엇을 하나 — 코드를 쓰기 전에 적는다(2026-12-10)

- `gen_tags` 가 `RECORD_ROW` 를 import 한 순간의 값(한국어 낱말)으로 붙잡고, 진입에서 `SW.bind_root` 만 불렀다.
- 그래서 en 루트에서 `check_docs` 가 패턴을 다시 지어도 `gen_tags` 쪽 이름은 한국어 패턴에 머물러 `| **Change Target** |` 행을 기록 행으로 못 보고 `--sync-refs` 가 그 행의 참조 별명을 고쳤다(`Q-584` 를 재어 나온 고칠 곳 하나).

### 무엇을 바꿨나

- `import check_docs as CD` 를 두고 기록 행 판독 두 곳이 부를 때 `CD.RECORD_ROW` 를 읽는다 — 이름으로 붙잡지 않는다.
- 진입에서 `CD.bind_languages(root)` 를 부른다 — 표시 언어 · 문서 언어 · `check_docs` 의 구조 낱말 패턴을 함께 묶는다.

### 시험

- `tests/test_gen_tags.py` — en 루트에서 `| **Change Target** |` · `| **Target** |` · `| **변경 대상** |` 기록 행 셋 다 `--sync-refs` 뒤 그대로다.
- 재현(2026-12-10): 고침을 뺀 `gen_tags.py` 로 돌리면 그 시험이 실패하고 · 고친 뒤 통과한다.

## 변경이력

- **2026-12-10 (2차)** — 닫았다 — 완료 876차 · 판 `v8.339`(Claude Opus 5.5).

- **2026-12-10** — 열었다 · 코드 · 시험 — 번호는 장부(`Phase-tag_tool.gen_tags-63` · 조정자 전달)(Claude Opus 5.5).
