---
type: completed_entry
updated: 2026-09-14
status: reviewed
tag: t815878869510
---

# 521차 · 2026-09-14 — `gen_tags --rename` 을 `--sync-refs` 로 흡수해 사람 칸과 기록 행을 지키게 했다

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **구간** | [511~540차](../completed_511_540.md)<!--r612568973250--> — 색인은 그 문서가 갖는다 |
| **경위** | [`rename_mode_absorb`](../../Works/rename_mode_absorb/walkthrough.md)<!--r617690113714--> |
| **조율한 Phase** | [`gen_tags` Phase 42](../../Implementation/tag_tool/gen_tags/feature_task/phase_42.md)<!--r988477184398--> · [`doc_procedure` Phase 200](../../Implementation/skills/doc_procedure/feature_task/phase_200.md)<!--r556972020324--> — 조율형이라 경위는 walkthrough 가, 닫힌 Phase 는 이 행이 가리킨다 |
| **성격** | **박제** — 2026-09-14 의 사실이다 |
| **대기열** | `Q-253` — **완료**. 이 파일이 그 닻을 승계했다 |
| **판** | 올리지 않았다 — 따르는 저장소에서 달라지는 것이 없다 |

---

## 무엇이 틀렸었나

`gen_tags.py --rename` 을 한 번 돌리면 `Tag.md` 의 사람 칸(문서명 · `Tail_Nickname` · auto)이 빈 칸으로 저장됐다.
사전 별명이 아니라 닻 제목의 대괄호를 참조에 밀었고, 기록 행 · 코드 펜스 · 파일 링크의 관계어까지 덮었다.
이어서 `--sync-refs` 를 돌리면 참조 별명이 서로 되돌아갔다.

## 무엇을 했나

| 갈래 | 무엇 |
|---|---|
| 설계 | `SDD_tag_tool` 모드 표에서 «별명 반영» 을 회수로 · 두 경로를 여섯 자리로 맞댄 표 |
| 도구 | `rename()` 을 걷었다 · `--rename` 은 알림을 찍고 `--sync-refs` 로 돈다 |
| skill | `doc-work` §1.7 의 «`--rename` 을 돌리지 않는다» 행을 걷었다 |

## 드러난 것

- **결함이 넷이 아니라 여섯이었다** — 두 경로를 자리마다 맞대 보니 관계어 덮기와 좁은 훑기가 더 나왔다
- **대기열의 «방안» 은 결함 하나만 고쳤다** — 나머지는 `--sync-refs` 가 이미 지키는 규칙이라 흡수가 맞았다
- **옛 도구로 대조하려면 규격 사전을 지금 것으로 둬야 했다** — 도구가 사전을 자기 파일 옆에서 읽는다

## 남은 것

없다. 다른 저장소의 기존 지적 둘은 walkthrough 에 기록만 했다.

---

## 용어 요약표

| 용어 | 쉬운 설명 |
|---|---|
| 흡수 | 옛 인자를 남기고 하는 일은 다른 경로로 넘기는 것 |
| 사람 칸 | `Tag.md` 에서 사람이 채우는 세 열 — 문서명 · `Tail_Nickname` · auto |
| 닻 승계 | 예정 항목의 번호를 완료 항목이 그대로 물려받는 것 |
