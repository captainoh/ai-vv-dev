---
type: completed_entry
updated: 2026-09-14
status: reviewed
tag: t565481394483
---

# 529차 · 2026-09-14 — 왕복이 «이미 담긴 갈림» 을 가르고, 보낸 뒤 기준점을 옮기게 했다

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **구간** | [511~540차](../completed_511_540.md)<!--r612568973250--> — 색인은 그 문서가 갖는다 |
| **경위** | [`roundtrip_contained_divergence`](../../Works/roundtrip_contained_divergence/walkthrough.md)<!--r973528283961--> |
| **조율한 Phase** | [`repo_ops` Phase 7](../../Implementation/skills/repo_ops/feature_task/phase_07.md)<!--r141449996884--> · [`repo_ops` Phase 8](../../Implementation/skills/repo_ops/feature_task/phase_08.md)<!--r732559679133--> · [`doc_procedure` Phase 202](../../Implementation/skills/doc_procedure/feature_task/phase_202.md)<!--r439101802648--> |
| **성격** | **박제** — 2026-09-14 의 사실이다 |
| **대기열** | 없다 — 대기열을 거치지 않고 착수했다. 도구 몫은 `triangle_game` 대기열 28번이 받아 닫았다 |
| **판** | 올리지 않았다 — 규격도 검사기도 고치지 않았다 |

---

## 무엇이 틀렸었나

`triangle_game` 의 두 module 을 되돌려 보내다 세 가지가 겹쳤다.
skill 이 단독 저장소를 «작업처가 아니다» 로 적어 운용 흐름과 반대로 말했고,
단독 쪽 커밋이 품은 쪽과 내용까지 같았는데 판이 달라 가드가 막았고,
풀려고 당겨 오자 예전에 보낸 판 번호가 «원격의 변경» 으로 읽혀 충돌했다.

## 무엇을 했나

- 운용 흐름 `OC-0026` 에 «이미 다 들어 있나» 를, `OC-0016` 에 «당겨 오기» 단계를 더했다
- 요구 `SR-120`(담긴 갈림) · `SR-121`(보낸 변경을 다시 묻지 않음)을 신설했다
- 설계 `DD-DS-25`(담김을 내용으로 잰다) · `DD-DS-26`(보낸 뒤 `--rejoin`)을 세웠다
- `subtree-absorb` 함정 5 를 고치고 함정 10 을 새로 넣었다
- 도구는 `triangle_game` 에서 구현하고 두 module 에 적용했다 — 기준점이 원격 끝과 같아졌다

## 기억할 것

**요구를 둘로 가른 근거는 실험이었다** — 이력만 잇는 합류와 기준점을 잇는 방식이 각각 한쪽만 만족시켰다.
**시험이 첫 실행에 다 통과하면 대조군을 붙인다** — 옛 방식으로 같은 상황을 만들어 실제로 충돌하는 것을 확인했다.
