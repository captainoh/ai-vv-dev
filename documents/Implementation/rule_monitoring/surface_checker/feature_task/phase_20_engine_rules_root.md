---
type: phase
updated: 2026-09-01
status: closed
tag: t388226469422
---

## Phase 20 — 판정 규칙을 «엔진 위치» 에서 읽는다 (2026-09-01)

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **변경 대상** | `check_surface`·`gen_surface_prompt`·`surface_check_notice` · `SDD` 03a_hook_doc.md §3.11.1<!--r507957193423--> |
| **경위** | `md_to_video` 예정 `Q-20` — 그 저장소에서 검사기가 예외로 죽는다 |
| **성격** | 누적. 착수 시 단계 목록을 두고 마감 때 결과를 채운다 |

> **이 문서가 쓰는 기호**([체계 §1.2](../../../../documentation_system/010_notation.md)<!--r786734686802-->):
> 🔴 **가장 자주 틀리는 곳** · 🟢 **끝남**

---

### 1. 무엇이 결합돼 있었나

판정 규칙(`SKILL.md`)을 **대상 저장소** 아래에서 찾는다.
`skills/` 가 없는 저장소에서는 그 자리에서 예외가 난다.

```bash
python ai_agent_skills/scripts/check_surface.py --root md_to_video \
       --file documents/SDD/SDD.md --dry-run
# FileNotFoundError: …\md_to_video\skills\doc-sdd\SKILL.md
```

| 자리 | 무엇을 `--root` 아래에서 찾나 | 남의 저장소에서 |
|---|---|---|
| `check_surface.item_digest` | `skills/doc-*/SKILL.md` | 예외로 죽는다 |
| `gen_surface_prompt.build` | 같은 파일 | 같다 |
| `surface_check_notice` | — | 🔴 **삼킨다** |

🔴 **셋째가 이 Phase 를 「두 줄 고치기」로 끝내지 못하게 한다.**
hook 은 `r.stdout` 만 읽고 `returncode` 를 보지 않아, 검사기가 죽어도 아무 말이 없다.
[SR-45]<!--r779814695026--> 는 *「돌지 못한 편집은 그 사실이 남는다」* 인데
앞 둘만 고치면 `md_to_video` 에서만 살아나고 다른 저장소에서는 그대로 조용하다.

### 2. 왜 «엔진 위치» 인가

| 안 | 판정 |
|---|---|
| **엔진 위치에서 유도** | 채택 |
| 대상 우선 · 엔진 대체 | 기각 — 저장소마다 판정 기준이 갈린다 |
| 설정에 `rules_root` 필수 | 기각 — 설정이 없으면 **또 죽는다** |

선례가 같은 저장소에 있다 — `check_change_contract.COMMON_CONTRACT` 가
공통 계약을 엔진 위치에서 유도하고 `--contract` 로 덮는다(cover).
[`Q-96` 을 닫은 351차](../../../../Project_Task/completed_331_360/entry_2026-08-29_q96_closed.md)<!--r411249625605-->
가 그 자리를 **「설계대로」** 로 판정했다.

🔴 [ADR-0023](../../../../Decisions/0023_reject_externalizing_spec_vocabulary.md)<!--r266369460375--> **과 축이 다르다** —
저쪽은 *「규격 «어휘» 를 인자로 빼지 않는다」* 이고, 이것은 어휘가 아니라 **자원의 «자리»** 다.

### 3. 무엇을 고쳤나

| 자리 | 고친 것 |
|---|---|
| `gen_surface_prompt` | `rules_root()`·`skill_file()` 신설 · `build` 첫 인자가 «규칙» 자리 |
| `check_surface` | `item_digest`·`build_prompt` 가 규칙 자리를 받는다 · `--rules-root` |
| `check_surface.run_one` | 규칙 파일이 없으면 **한 줄을 남기고 `exit 0`** |
| `surface_check_notice` | 검사기의 **비정상 종료**를 `stderr` 끝줄과 함께 낸다 |

`gen_surface_prompt` 의 옛 `--root` 는 **없앴다.** 뜻이 「대상」에서 「규칙」으로 뒤바뀌므로,
그 인자를 쓰던 명령이 **조용히 다른 것을 읽느니** 그 자리에서 실패하는 편이 낫다.

### 4. 실증 — 남의 저장소에서 «끝까지» 돌았다

```bash
python ai_agent_skills/scripts/check_surface.py --root md_to_video        --file documents/SyRS/000_SyRS_ai_agent_skills.md --cmd "<검토자>"
# [위반·후보밖] Y2 §1 — 후보 밖 [53] — 정규식이 못 본 자리일 수 있다
# [위반] C2 §0 — Yes
# [표면] documents/SyRS/000_SyRS_ai_agent_skills.md — 물음 7 · 지적 2
```

🔴 **`--dry-run` 으로는 부족하다** — 프롬프트만 확인하면 대조·상태 저장·로그가 안 돈다.
그래서 그 저장소에 `.surface_check.json` 을 두고 **실제 검토자로 한 회차**를 돌렸다.
`.gitignore` 는 이미 두 항목을 갖고 있었다.

| 무엇 | 결과 |
|---|---|
| 시험 | `pytest tests` **1025 passed · 1 xfailed** |
| 새 시험 | 이식 3건(`test_check_surface`) · hook 2건(`test_surface_hook`) |
| 기존 시험 | **고칠 것이 없었다** — 인자가 이 저장소 루트라 새 뜻과 값이 같다 |

### 5. 남긴 것

로그(`.surface_answers.jsonl`)가 **어느 저장소인지 안 적는다.** 자리가 작업공간 루트라
저장소 둘의 기록이 한 파일에 섞이는데 행에는 저장소 상대경로만 있다.
이번에 실물이 처음 생겼으므로 **예정 `Q-173`** 으로 등록했다.
