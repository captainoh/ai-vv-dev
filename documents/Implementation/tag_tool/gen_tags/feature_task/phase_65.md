---
type: phase
updated: 2026-12-16
status: closed
tag: t375315324418
---

## Phase 65 — 물음이 생성기의 남은 몫을 재고 · 심기를 고른 파일로 좁힌다 ✅ (2026-12-16)

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **상위** | [계획서](../feature_plan.md)<!--r532428285252--> · 앞 Phase [64](phase_64.md)<!--r121539271493--> |
| **조율** | [closing_generator_gap_q614 계획서](../../../../Works/closing_generator_gap_q614/work_plan.md)<!--r449578182771--> — 대기열 `Q-614` |
| **이행** | Tag 도구 설계 [DD-TT-15]<!--r780546173969-->(물음의 남은 몫) · [DD-TT-04]<!--r525482671308--> 의 두 문단(심기 `--file` · 심기 미리 보기) |
| **변경 대상** | `scripts/gen_tags.py` · `scripts/check_docs.py`(`검사 D15` 면제 주석) · `scripts/messages/ko.json` · `scripts/messages/en.json` · `tests/test_gen_tags.py` · 이 파일 · 계획서 `implements` · 진입점 색인 |
| **상태** | 닫았다 — 901차 · 판 `v8.352` |
| **작성자** | Claude (Opus 5.5) · 작업자 AI 세션(aas-worker-20261216) |

### 조정 기록

조정 기록은 [진척](../../../../Works/closing_generator_gap_q614/work_task.md)<!--r105027433654--> 이 갖는다.

### 무엇을 하나 — 코드를 쓰기 전에 적는다(2026-12-16)

- 닫기 커밋이 계획 범위로 묶여 `--plant-anchors` · `--convert-links` 를 건너뛰었고, 남은 닻 · 열쇠를 아무 장치도 짚지 않았다.
- 인자 없는 `--check`(`check_all` 10단계)는 사전 대조만 했다.
- `--plant-anchors` 는 저장소 전체에만 심었고, `--check` 와 함께여도 그대로 썼다(2026-12-16 실측).

### 무엇을 바꿨나

- `gen_tags.run_root` — 인자 없는 물음이면 먼저 `report_leftovers` 로 남은 몫을 재고, 본래 일(`run_root_body`)을 한 뒤 남은 몫이 있으면 1.
  심을 파일 닻은 «파일», 붙일 열쇠는 «파일:줄»(파일마다 `DIFF_SHOW` 줄과 나머지 수), 사람 판단 링크는 알림(stderr)이다.
  고치는 명령은 끝 안내 한 줄에 둔다 — 계획서의 구현 메모에 따른 결정이다.
  Tag 를 안 쓰는 저장소(닻 0 · 사전 없음)에서는 재지 않는다.
- 판정은 `plant_all(dry=True)` · `convert_links(dry=True)` 그대로다 — 따로 세우지 않았다.
- `plant_targets` · `plantable` 을 떼어 냈다 — 심기가 훑는 목록과 «닻을 둘 수 있나» 를 `--file` 맞대기와 함께 쓴다.
- `plant_chosen` — `--plant-anchors --file` 은 고른 파일에만 심고 사전을 쓰지 않는다. 경로가 없거나 대상 밖(frontmatter 없음 · 발췌 사본)이면 아무것도 쓰지 않고 1.
- `--plant-anchors --check` — 심을 파일만 찍고 0. `--file` 과 함께면 고른 범위만.
- `main` — `--file` 은 쓰는 모드 셋(`--plant-anchors` · `--convert-links` · `--sync-refs`) 가운데 하나와만.
- `check_docs.check_tags` — `검사 D15` 의 박제 · 누적 면제 자리에 «기계 몫은 Tag 사전 단계가 잰다» 주석.
- 판 거름 — `LEFTOVER_SINCE` 앞의 따르는 저장소는 남은 몫을 그대로 찍되 실패로 세지 않는다(exit 0) · 사람용 한 줄(`left_held`)과 표지 `HELD_TAG`(`[gen_tags:held count= have= early=]`)를 낸다.
  `check_all.HELD_LINE` 이 그 표지도 읽어 요약을 «통과» 가 아니라 판 거름으로 낸다. 첫 구현은 재지 않고 돌아와 [SR-189]<!--r928319159156--> 를 어겼다 — 사람 «(가) 돌리되 세지 않게».
- 알림 사전 — `plant_at` · `left_anchor` · `left_keys` · `left_hint` 신설, `file_needs_mode` · `help.file` · `help.check` · `help.plant_anchors` 문구.

### 시험

- `tests/test_gen_tags.py` — 시험 계획 [IT-54]<!--r733504262491--> 의 사례 아홉을 단위로 옮겼다(물음 · `check_all` 10단계 · 고친 뒤 조용함 · 사람 판단 알림 · 바닥 · 심기 `--file` 셋 · 미리 보기 · 모드 둘).
- 사전 대조만 재던 시험 일곱은 «조용하다» 앞에 심기(한 곳은 심기 → 전환)를 더했다 — 갓 만든 사전에는 닻이 없어 새 물음이 짚는다.
- 판 거름 시험은 «찍히고 · exit 0 · 표지와 판이 나오고 · 판을 밟으면 실패» 로, `check_all` 의 판 거름 줄이 «통과» 가 아님을 보는 시험 하나를 더했다.

## 변경이력

- **2026-12-16 (3차)** — 닫았다 — 들이기. 들이기에서 심기 미리 보기가 끝 줄에 «심었다» 를 찍는 것을 보고 «심을 것이다 — 아무것도 쓰지 않았다»(`plant_would`)로 고쳤다 · 시험이 그 줄을 본다(Claude Opus 5.5).
- **2026-12-16 (2차)** — 판 거름을 «돌리되 세지 않게» 고쳤다 · `check_all` 표지 읽기 · 시험 둘(Claude Opus 5.5).
- **2026-12-16** — 열었다 · 코드 · 시험 — 번호는 장부(`Phase-tag_tool.gen_tags-65` · 조정자 전달)(Claude Opus 5.5).
