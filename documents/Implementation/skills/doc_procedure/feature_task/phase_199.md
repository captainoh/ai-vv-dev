---
type: phase
updated: 2026-09-14
status: closed
tag: t107670069296
---

# Phase 199 — 설정과 Tag 명령을 skill 실행 순서 안으로 들였다 (2026-09-14)

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **상위** | [계획서](../feature_plan.md)<!--r682138365086--> · 설계 [옮김절차]<!--r394192543430--> · [심기절차]<!--r230790445721--> |
| **조율** | [`new_repo_settings`](../../../../Works/new_repo_settings/work_plan.md)<!--r286114324414--> 단계 F |
| **변경 대상** | `skills/doc-seed` §4·§5 · `skills/doc-migrate` §2·§5 · `skills/doc-work` §1.7 · `skills/doc-ocd` · `skills/doc-syrs` · `skills/doc-sdd` |
| **대기열** | `Q-250` |

---

## 무엇을 고쳤나

| skill | 무엇 |
|---|---|
| `doc-seed` | §5 가 **전체 차례**를 갖는다 — 줄끝(단독 커밋) → seed → 파일 닻 → 생성물 → 열쇠·참조·사전 → 규격버전 → 표면 검토 → 검사. §4 는 「사람이 둔다」를 버렸다 |
| `doc-migrate` | 줄끝은 옮기기 «전», 나머지는 «뒤» · 규칙 파일은 여기서 복사한다(seed 를 안 돌리므로) |
| `doc-work` §1.7 | `Tag.md` 사람 칸 걸음 · `--rename` 금지 |
| `doc-ocd`·`doc-syrs`·`doc-sdd` | 추적 ID 절 닻은 사전 「문서명」에 ID · auto 는 「수동」 |

**명령을 옮겨 적은 까닭** — 빈 project 실험에서 skill 에 적힌 명령은 전부 돌았고 Guide 에만 있던 명령은 하나도 안 돌았다.

## 검증

- 빈 project 에서 `doc-seed` §5 만 밟아 설정 넷 · `Tag.md` · 겹치지 않는 닻이 섰다
- 복사 배포를 다시 돌려 배포 시험이 통과했다
