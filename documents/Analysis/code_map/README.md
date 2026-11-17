---
type: code_map_index
updated: 2026-11-17
status: reviewed
tag: t616108860493
---

# 박제 지도 색인 — `Analysis/code_map/`

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **무엇** | 그때의 코드 읽기를 날짜를 밝혀 남긴 지도들의 색인 — Unit 폴더마다 «주제 × 날짜» 한 장씩 |
| **어떻게 읽나** | «그 뒤 바뀐 근거 파일» 이 낡음의 표시다 — 0 이면 지금 코드와 같은 코드를 그렸고, 크면 읽기 전에 새로 그릴지 사람이 정한다 |
| **규칙** | 규격 [박제지도]<!--r519830492315--> — 사람이 요청할 때만 그린다 · 고치지 않고 새 날짜로 다시 그린다 · 살아 있는 문서는 지도의 «절» 을 가리키지 않는다 |
| **성격** | 아래 표는 **생성물**이다 — `python scripts/gen_code_map_index.py --root .` 가 쓴다. 표 위 · 아래(변경이력 · 용어 요약표)는 사람이 쓴다 |

지도는 설계 문서(`SDD`)가 담지 않는 «서술» 의 자리다 — 설계는 규범만 담고, 코드가 지금 하는 일은 코드가 정본이다.
첫 지도는 2026-11-06 에 설계의 서술 칸을 옮긴 것이다(첫 옮김) — 경위는 [계획서](../../Works/spec_repo_sdd_normative/work_plan.md)<!--r356886782143--> 가 갖는다.

## 색인

| Unit | 주제 | 최신 판 | 이전 판 | 기준 커밋 | 그 뒤 바뀐 근거 파일 |
|---|---|---|---:|---|---:|
| `010_deploy` | [structure](010_deploy/structure_2026-11-06.md)<!--r962317193692--> | 2026-11-06 | 0 | `ecad7bd8` | 27 |
| `020_rule_monitoring` | [categories](020_rule_monitoring/categories_2026-11-10.md)<!--r121988316602--> | 2026-11-10 | 0 | `6694086a` | 14 |
| `020_rule_monitoring` | [checks](020_rule_monitoring/checks_2026-11-08.md)<!--r676488795941--> | 2026-11-08 | 0 | `56b6b650` | 14 |
| `020_rule_monitoring` | [hooks](020_rule_monitoring/hooks_2026-11-11.md)<!--r311790527047--> | 2026-11-11 | 0 | `bef61d5b` | 16 |
| `020_rule_monitoring` | [overview](020_rule_monitoring/overview_2026-11-11.md)<!--r807423566165--> | 2026-11-11 | 0 | `cef0e768` | 6 |
| `020_rule_monitoring` | [relation](020_rule_monitoring/relation_2026-11-10.md)<!--r430338643583--> | 2026-11-10 | 0 | `e24b0b27` | 16 |
| `030_skills` | [split_verify](030_skills/split_verify_2026-11-06.md)<!--r390479692027--> | 2026-11-06 | 0 | `c31ecede` | 1 |
| `030_skills` | [structure](030_skills/structure_2026-11-06.md)<!--r319460195563--> | 2026-11-06 | 0 | `c2401b56` | 44 |
| `040_documentation_system` | [interfaces](040_documentation_system/interfaces_2026-11-06.md)<!--r178715765211--> | 2026-11-06 | 0 | `1efa5b3f` | 2 |
| `040_documentation_system` | [structure](040_documentation_system/structure_2026-11-06.md)<!--r884068697486--> | 2026-11-06 | 0 | `a435cd8f` | 7 |
| `050_tag_tool` | [interfaces](050_tag_tool/interfaces_2026-11-06.md)<!--r304801288591--> | 2026-11-06 | 0 | `584b10af` | 2 |
| `050_tag_tool` | [structure](050_tag_tool/structure_2026-11-06.md)<!--r422382165913--> | 2026-11-06 | 0 | `03750f14` | 2 |

## 변경이력

- **2026-11-06 (4차)** — 문서 체계 지도 둘(`040_documentation_system/`)이 색인에 들었다(`Q-358` · Claude Opus 5.5).

- **2026-11-06 (3차)** — Tag 도구 지도 둘(`050_tag_tool/`)이 색인에 들었다(`Q-358` · Claude Opus 5.5).

- **2026-11-06 (2차)** — 스킬 지도 둘(`030_skills/`)이 색인에 들었다(`Q-358` · Claude Opus 5.5).

- **2026-11-06** — 씨앗을 심었다 — 첫 지도(`010_deploy/`)와 함께(`Q-358` · Claude Opus 5.5).

## 용어 요약표

| 용어 | 쉬운 설명 |
|---|---|
| 박제 지도 | 날짜를 밝히고 고치지 않는 «그때의 코드 읽기» |
| 기준 커밋 | 지도의 서술을 코드와 대조한 마지막 커밋(`basis_commit`) |
| 근거 파일 | 지도가 읽은 코드 파일(`covers`) — 기준 커밋 뒤에 바뀐 것을 센다 |
