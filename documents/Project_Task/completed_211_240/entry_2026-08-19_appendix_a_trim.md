---
type: completed_entry
updated: 2026-08-19
status: reviewed
tag: t140413063040
---

# 213차 — 부록 A 를 적용 사례만 남기고 줄였다 (2026-08-19)

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **구간** | [211~240차](../completed_211_240.md)<!--r406366462049--> |
| **경위** | [Phase 131](../../Implementation/documentation_system/doc_rules/feature_task/phase_131.md)<!--r122455023056--> |
| **성격** | 그때의 사실이다. 날짜·수치·판정을 뒤에 고치지 않는다 |

---

**부록 A 는 「체계 규칙이 이 작업공간에 어떻게 적용됐나」만 담는다**(사용자 결정).
세 축으로 갈랐다 — **결정 근거는 `Decisions/`** · **앞으로 할 일은 `Project_Task`** · **적용 사례만 부록에.**

| 절 | 처리 |
|:-:|---|
| A-1 · A-5 | 남는다 |
| A-2 저장소 topology | `triangle_game/documents/Decisions/0003_repo_topology_subtree.md` 로 |
| A-3 · A-4 | 지웠다 |

**A-4 는 예정 7 과 두 벌이었다** — 옮긴 것이 아니라 지우고 예정 7 을 정본으로 못 박았다.
`Project_Task` 는 「한 줄 + 링크」가 규칙이라 표를 받을 수 없다.

**지우기 전에 확인했다** — A-3 의 실측 둘(낡은 노트 42% · 20:16)이
`Dev_Wiki/documents/Decisions/0001_pass_a_freeze.md` 에 그대로 있다. **유실 0.**

**번호를 재사용하지 않는다** — `Analysis/output_format_token_cost.md` 가 박제로 「부록 A-4」를
가리키고 있고 고칠 수 없다. `검사 R2` 는 `§N` 꼴만 보아 **그 자리를 영영 보지 않는다.**

**저장소를 넘는 링크는 평문으로 강등했다** — `triangle_game` 은 별개 git 저장소라
상대경로로 걸면 `검사 E3` 가 오류를 낸다.

`v8.101` · 예정 **87 해소**(물음 자체가 사라졌다 — 남은 둘이 전부 현행이라 `rule_file` 이 정확해졌다).
