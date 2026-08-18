---
type: phase
updated: 2026-08-09
status: closed
---

## Phase 58 — `F1`·`F3` 이 `SKILL.md` 를 모른다 ✅ (2026-08-08)

> **목적**: `skills/` 를 검사할 수 있게 만든다. 손잡이(`--docs skills`)는 이미 있는데
> 돌리면 **오탐이 45%** 라 실질적으로 못 쓴다.

- [ ] **실측 — `--docs skills` 를 돌린 결과**

  | 성격 | 건수 |
  |---|---:|
  | 오탐 — `F1` 누락 33 · `F3` 규격 밖 30 | **63** |
  | 실제 — `W9` 46 · `R1` 19 · `W2` 10 · `W5` 3 | **78** |

  `SKILL.md` 는 **CLI 규격 frontmatter**(`name`·`description`·`version`)를 쓴다.
  문서 체계의 `type`·`updated`·`status` 를 요구하면 **CLI 가 못 읽는 것을 강요**한다.

- [x] **면제를 넣었다** — `L1` 이 `CHANGELOG.md` 에 한 것과 같은 형태(79차).
  `check_frontmatter()` 앞에서 **파일 이름**으로 조기 반환한다
- [x] 🔴 **면제는 «파일 이름» 이지 «폴더» 가 아니다** — 폴더로 하면
  `references/` 아래 문서까지 통째로 빠져 **침묵**이 된다. 시험이 그 자리를 지킨다
- [x] **면제는 frontmatter 검사에만 걸린다** — 표·링크는 그대로 본다(시험 3종의 셋째)
- [x] **결과: `F1` 33 → 3 · `F3` 30 → 0.** `documents` 쪽 경고 증가 **0**
- [x] **남은 `F1` 3건은 이 Phase 밖** — `skills/README.md` 와 `references/*.md` 둘로,
  frontmatter 가 **아예 없다**. 면제 대상인지 아닌지는 별개 판정이다
- [x] **시험 3종 · 뮤테이션 1종** — 전체 **180 passed, 1 xfailed** · 뮤테이션 **18종** 통과
- [x] **세 목록 등재는 필요 없다**(`D3`) — 새 검사 «코드» 가 아니라 기존 `F1`·`F3` 의
  **대상 범위를 좁힌 것**이다. Phase 57 과 같은 판정
- [x] **규격에도 적었다** — 체계 §4.2[frontmatter]<!--r703342184161-->(이 저장소 v8.32) · `doc-verify` 의 `F1` 행
- [x] **신선도 `STALE` 11건을 전수 판정하고 갱신했다** — 전부 이 Phase 가 원인이다.
  `check_docs.py` 를 근거로 거는 SDD 3파일·`Guide/doc_migration`·계획서들,
  `skills/` 를 거는 `skill_layer_design`·`doc_procedure`, `tests/` 를 거는 `Integration_Test`.
  🔴 **수치가 박힌 곳만 실제로 열었다** — `Integration_Test` 의 *"빨간 시험 2건"* 은
  **과거 사건 서술**이고 총 개수가 아니다. SDD 의 `D2`(작업 문서 3종)는 **검사 이름**이다.
  새 검사 코드가 없으므로 **종수 서술도 그대로**다
- [x] **`doc-trace` 세 갈래를 밟아 확인했다**(`H3` 환기) — 역인덱스 `--who-uses` 가
  **6건**을 냈고 위 신선도 판정 목록과 **같았다**. 변경 계약 통과.
  grep 은 새 상수 `SKILL_FILE` 이 **내부 이름**이라 문서에 없다.
  🔴 **결론은 「고칠 것 없음」이고 그것이 정상 결과다** — 이 줄이 그 판단의 기록이다

---
