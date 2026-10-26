---
type: phase
updated: 2026-10-27
status: closed
tag: t210470297476
---

## Phase 2 — 사본 · 정리 · 대응표 ✅ (2026-10-27)

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **상위** | [계획서](../feature_plan.md)<!--r842516628623--> — [DD-TM-07]<!--r284570143940--> 의 [SDD_deploy §14.1]<!--r505962367531--> 1 ~ 3 · [SDD_deploy §14.2]<!--r142470163266--> · [SDD_deploy §14.3]<!--r308453377920--> |
| **되는 항목** | `Project_Task` «진행 중» 의 공개본 줄 — 차례 17 |
| **경위** | [public_release 계획서](../../../../Works/public_release/work_plan.md)<!--r213213563302--> Phase E · [Phase 1](phase_01.md)<!--r959277374465--> 의 실패 여섯을 통과로 바꾼다 |

- [x] `scripts/export_public.py` — `export_copy()` · `excluded_paths()` · `load_rules()` · 명령 줄(`--repo` · `--out` · `--config`)
- [x] 사본: `git clone --no-local --single-branch --no-tags --branch main` — 저장소 밖 폴더에
- [x] 정리: `git filter-repo` 한 번 — 메일 대응 · 내용과 메시지 치환 · 뺄 경로(`--invert-paths --paths-from-file`) · 빈 커밋과 합류 커밋을 지우지 않는다
- [x] 대응표: `.git/filter-repo/commit-map` → `commit_map.tsv`(옛 SHA 순 · 탭) — 출력 폴더에 두고 사본에는 넣지 않는다
- [x] 시험 열하나 통과 — `tests/test_export_public.py`

- **뺄 경로는 이력 전체에서 모은다** — `git log main --name-only` 의 경로 중 «안 냄» 등급 아래 것과, 그 하나하나의 `--follow` 경로. 끝에서 지운 비밀 문서도 옛 커밋에 남기 때문이다.
- **정책은 사본 끝의 것을 읽는다** — 공개본이 그 판으로 나간다. 표에 없는 등급은 «안 냄» 이다.
- **명령 줄은 `--out` 이 저장소 «밖» 이고 비어 있을 때만 돈다** — 사본이 작업 트리에 섞이지 않게.
- **판을 올리지 않는다** — 새 도구는 이 저장소의 공개본을 내보낼 때만 쓰이고, 따르는 저장소의 검사 · 쓸 수 있는 꼴 · 읽는 자리가 달라지지 않는다.
- **실제 저장소로는 아직 돌리지 않았다** — 장치 설정의 실제 값과 관문이 Phase 3 에 함께 선다. 그때 `--verify` 가 잰다.
