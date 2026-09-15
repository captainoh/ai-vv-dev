---
type: completed_entry
updated: 2026-09-15
status: reviewed
tag: t403105175618
---

# 532차 · 2026-09-15 — 어디서도 안 풀리는 소스 숨은번호를 알리고, 닻 자리에 파일 하나를 받게 했다

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **구간** | [511~540차](../completed_511_540.md)<!--r612568973250--> — 색인은 그 문서가 갖는다 |
| **경위** | [`source_key_resolution`](../../Works/source_key_resolution/walkthrough.md)<!--r954932310576--> |
| **조율한 Phase** | [`doc_checker` Phase 232](../../Implementation/rule_monitoring/doc_checker/feature_task/phase_232.md)<!--r656814452828--> · [`gen_tags` Phase 43](../../Implementation/tag_tool/gen_tags/feature_task/phase_43.md)<!--r445389358413--> · [`doc_rules` Phase 168](../../Implementation/documentation_system/doc_rules/feature_task/phase_168.md)<!--r847299619941--> · [`doc_procedure` Phase 205](../../Implementation/skills/doc_procedure/feature_task/phase_205.md)<!--r712947423806--> |
| **성격** | **박제** — 2026-09-15 의 사실이다 |
| **대기열** | `Q-261` — **완료**. 이 파일이 그 닻을 승계했다 |
| **판** | `v8.222` 로 올렸다 — `검사 R3` 가 새로 울 수 있고, 닻 자리에 `.md` 파일을 적을 수 있다 |

---

## 무엇이 틀렸었나

소스 주석의 숨은번호가 잘못 친 번호거나 닻을 거두지 않는 자리(저장소 루트 `README.md`)를 가리켜도 아무 검사도 알리지 않았다.
`검사 R3` 는 닻을 찾은 번호만 견주고 `검사 D52` 는 숨은번호가 있으면 조용했으며, 닻 자리 설정은 폴더만 받았다.

## 무엇을 했나

| 갈래 | 무엇 |
|---|---|
| 요구 | [SR-60]<!--r482523573845--> 본문 한 줄 · 검증 한 줄 · [SR-64]<!--r640388215771--> 검증 한 줄 — 신설하지 않았다 |
| 설계 | [SDD_RM §20.3.1]<!--r244029596230--> 세 층으로 풀어 셋 다 못 풀면 `R3` · [SDD_RM §13.3.1]<!--r196456795896--> 닻 자리 칸은 폴더이거나 `.md` 파일 |
| 검사기 · 태그 도구 | 칸을 가르는 함수 하나를 Tag 판정 · 판독기 · 사전 생성기가 함께 쓴다 · 판독기가 코드에 적힌 폴더 대신 설정을 읽는다 |
| 규격 · skill | `051_checks` `R3` 행 · `052_reference` 닻 자리 · `980_glossary` · `doc-verify` · `doc-work` · `v8.222` |

## 드러난 것

- **«같은 목록을 읽는다» 는 전수로 대조하기 전에는 믿지 않는다** — 셋 중 하나가 코드에 적힌 폴더를 읽고 있었다
- **조용한 판정을 넓힐 때는 그 조용함을 못 박은 시험부터 찾는다**
- **계획 단계의 «위험» 은 함수를 열기 전까지 추정이다** — 심기 범위는 이미 좁았다

## 남은 것

`md_to_video` 는 `v8.222` 행으로 `anchor_extra` 에 `README.md` 를 적는다 · `triangle_game` 세 문서 루트는 이 판의 할 일이 0 건이다.

---

## 용어 요약표

| 용어 | 쉬운 설명 |
|---|---|
| 안 풀리는 숨은번호 | 이 루트의 닻 · 규격 사전 · 밖 캐시 어디에도 없는 `<!--r번호-->` |
| 파일 칸 | `anchor_extra` 에 폴더 대신 적은 `.md` 파일 하나 |
| 닻 승계 | 예정 항목의 번호를 완료 항목이 그대로 물려받는 것 |
