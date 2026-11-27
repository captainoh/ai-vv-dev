---
type: phase
updated: 2026-11-27
status: closed
tag: t671300511259
---

# Phase 152 — 진입점 선언과 `Unit` 종속 해제를 ADR 둘로 세웠다 (2026-09-06)

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **상위** | [계획서](../feature_plan.md)<!--r836007015662--> |
| **조율** | [`entrypoint_declaration`](../../../../Works/entrypoint_declaration/work_plan.md)<!--r802616511092--> Phase 1 |
| **변경 대상** | `Decisions/ADR-DS-0028` 신설 · `ADR-DS-0029` 신설 · `Decisions/README.md` |

> **닫음**(2026-11-27) — 옛 열린 단위 정리(`Works/old_open_units_cleanup`)에서 닫았다 · ADR 둘은 `773f171d` 에서 섰고 조율 Works `entrypoint_declaration` 은 완료 444 로 닫혔다.

---

## 무엇을 만들었나

**ADR 을 둘로 나눴다.** 축이 다르기 때문이다 — 한 문서에 담으면
*「무엇이 달라져서 뒤집혔나」* 가 섞인다.

| ADR | 무엇을 정하나 |
|---|---|
| [ADR-DS-0028](../../../../documentation_system/Decisions/ADR-DS-0028_entrypoint_declared.md)<!--r374689345904--> | 진입점을 **선언으로** 옮긴다 — `entrypoint: file \| directory` |
| [ADR-DS-0029](../../../../documentation_system/Decisions/ADR-DS-0029_sdd_unit_independence.md)<!--r569434934601--> | SDD 문서 단위의 **`Unit` 종속을 관행으로** 내린다 |

## 무엇을 근거로 삼았나

| 실측 | 값 |
|---|---|
| 파일 둘 이상 폴더 중 이름으로 진입점이 잡히는 것 | **32 / 325**(10%) |
| `SDD_Top` 의 짝 폴더 | 다섯 저장소에서 **0건** |
| `sub/` 파일 중 `Unit` 짝 | **16 / 30** |
| `rule_file` 이 덮는 종류 | **둘** — 규칙서 13 · 설계 13 |
| `type` 값을 열쇠로 쓰는 표 | **23개** |

## 이번 Phase 가 «안» 한 것

**규격을 고치지 않았다.** 체계 개정은 Phase 153 이다.
ADR 은 *「왜 그렇게 정했나」* 를 박제할 뿐이고, 규칙은 규칙 파일이 갖는다.

**코드도 손대지 않았다.** 부착이 먼저이고 그 앞에 `VALID_FIELDS` 가 새 키를 받아야 한다.

## 변경이력

- **2026-11-27** — 닫음(`status: closed`) — `Works/old_open_units_cleanup` · Claude Opus 5.5.

- **2026-09-06 (2차)** — `G1` 검토 반영. ADR-DS-0028 §6.1 · ADR-DS-0029 §4.1 을 더해
  이름 관행의 새 꼴(`NNN_`)을 못 박았다. 규격 개정 항목 둘이 Phase 153 으로 늘었다.

- **2026-09-06** — 작성. `G1` 검토 대기 상태로 연다.
