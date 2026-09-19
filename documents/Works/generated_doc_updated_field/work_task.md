---
type: work_task
updated: 2026-09-19
status: draft
tag: t425964315913
---

# 진척 — 생성물의 갱신일을 생성기가 쓴다

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **현재 단계** | Phase 1 대기 |
| **다음 작업** | `SyRS` 에 요구를 신설한다 |
| **차단 요소** | 없음 |
| **계획** | [work_plan.md](work_plan.md)<!--r920077420466--> |

> **층마다 멈춘다**([doc-work §1.3](../../../skills/doc-work/SKILL.md)<!--r194771593753-->) —
> 한 층을 고치면 거기서 사람의 검토를 받은 뒤 다음 층으로 내려간다.
> 위가 틀린 채 내려가면 그 아래를 다시 쓴다.

## Phase 1 — `SyRS` 요구 신설 ⬜

- [ ] `doc-syrs` 를 부른다 — 네 갈래 판정
- [ ] [SR-34](../../SyRS/000_SyRS_ai_agent_skills.md)<!--r548586679669--> 를 **넓히지 않고 신설**한다
      (저쪽은 `source:` 축이고 이것은 `updated` 축이다)
- [ ] 검증 열을 채운다
- [ ] 🛑 **검토를 받는다** — 다음 층으로 안 내려간다

## Phase 2 — `SDD` ⬜

- [ ] 어느 생성기가 · 언제 찍나를 설계 항목으로
- [ ] 계획서 §3 셋째 판단(날짜를 어디서 따나)을 다시 잰다
- [ ] `gen_migration_table.py` 도 대상인지 판정
- [ ] 🛑 **검토를 받는다**

## Phase 3 — 구현 ⬜

- [ ] `gen_changelog_index.py` · `gen_tags.py`
- [ ] 회귀 시험 — V1~V4
- [ ] `check_all.py --root .`

## Phase 4 — 규격과 판 ⬜

- [ ] [체계 §5.2](../../documentation_system/050_format.md)<!--r703342184161--> 에 생성물 조항
- [ ] `doc-edition` §A — 판을 올린다(변경로그 · 본문 표기 · 이행표 차례로)
- [ ] `walkthrough` 작성 · 마감

> **`walkthrough` 채우는 시점**(형식 골격 조건 4 ·
> [체계 §5.6.1](../../documentation_system/051_checks.md)<!--r337233200915-->)
> — **Phase 3 의 회귀가 통과하는 때**다.

## 변경이력

- **2026-09-19** — 최초 작성.
