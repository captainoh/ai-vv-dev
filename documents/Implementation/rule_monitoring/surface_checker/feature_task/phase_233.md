---
type: phase
updated: 2026-11-13
status: closed
tag: t214337793143
---

## Phase 233 — 세는 규칙 다섯을 고칠 수 있는 자리로 옮긴다 (2026-11-13)

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **상위** | [계획서](../feature_plan.md)<!--r914266666500--> · 앞 Phase [232](phase_232.md)<!--r784440014825--> · 묶음 [`W5` 계획서](../../../../Works/spec_text_cleanup_w5/work_plan.md)<!--r289076389237--> 5 절 조율표 |
| **대기열** | `Q-394` |
| **변경 대상** | 새 폴더 `scripts/measure/`(스크립트 다섯) · `scripts/check_docs.py` 주석 둘 · `scripts/surface_candidates.py` 주석 셋 · `tests/test_surface_c2_criterion.py` docstring 하나 |
| **상태** | 닫았다(2026-11-13) — 완료 696차 · 판 `v8.292`(이 Phase 와는 무관 — 규격 층) |
| **작성자** | Claude (Opus 5.5) · 작업자 AI 세션 `aas_worker_20261113` |

### 조정 기록

조정 기록은 묶음의 [진척](../../../../Works/spec_text_cleanup_w5/work_task.md)<!--r536380799959--> 이 갖는다.

### 1. 무엇이 문제였나

설계와 코드가 «세는 규칙의 정본» 이라 부르는 스크립트 다섯이 닫힌 작업 폴더(박제)에 있었다.
박제는 고치지 않으므로, 세는 규칙이 바뀌어야 할 때 고칠 자리가 없었다.

### 2. 무엇을 했나

- 다섯을 `scripts/measure/` 로 복사했다 — `count_c2_volume` · `count_append_exempt` · `count_record_tables` · `count_unitless` · `count_c2_target`.
  박제 폴더의 원본은 그때의 것으로 둔다. 새 파일 둘째 줄이 원본 자리를 적는다.
- `count_c2_target` 은 저장소 루트를 제 위치에서 셌다(`parents[3]`) — 새 자리 깊이에 맞춰 `parents[2]` 로 고쳤다.
- 가리키던 살아 있는 자리 여덟이 새 자리를 가리킨다 — 감시 설계 `010` · `020`(`SDD` 층에서) · 이 Phase 의 코드 주석 다섯 · 시험 docstring 하나.

### 3. 같은 수를 내나 — 맞댐(2026-11-13 · 이 작업 폴더)

| 스크립트 | 옛 자리 | 새 자리 | 결과 |
|---|---|---|---|
| `count_append_exempt` | 돈다 | 돈다 | 출력이 글자까지 같다 |
| `count_record_tables` | 돈다 | 돈다 | 〃 |
| `count_unitless` | 돈다 | 돈다 | 〃 |
| `count_c2_volume` | **멈춘다**(`KeyError: 'C2'`) | 고친 뒤 돈다 | 옮기기 전부터 고장이었다 |
| `count_c2_target` | **멈춘다**(`KeyError: 'why'`) | 고친 뒤 돈다 | 〃 |

**고장 둘은 옮긴 탓이 아니다** — 옛 자리에서도 같은 줄에서 멈췄다.
- `count_c2_volume` — `candidates()` 가 후보가 빈 항목의 키를 빼고 돌려준다. 그래서 `C2` 후보가 없는 파일에서 멈췄다 → `.get("C2", [])`.
- `count_c2_target` — 지금 답변 기록 로그의 줄에 `why` 키가 없을 수 있다 → 없으면 «`Yes` 로 시작하지 않음» 으로 읽는다(`.get("why", "")`).

**고칠 자리가 없어서 고장이 남아 있었다** — 이 Phase 가 옮기려던 까닭이 실제로 드러난 경우다.

### 4. 잰 값(이 날의 사실)

`count_c2_volume --root .` — 사슬 파일 70 · 분모 18841 · `C2` 후보 1891(10.04%) — 상한 10% 를 7줄 넘었다.
이 Phase 는 세는 자리를 옮기기만 했다 — 상한을 넘은 것은 따로 판정할 일이다.

## 변경이력

- **2026-11-13 (닫음)** — 닫았다 — 묶음 `W5` 마감 · 완료 696차.
- **2026-11-13** — 열었다 · 구현(묶음 `W5` 층 3).
