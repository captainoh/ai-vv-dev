---
type: work_task
updated: 2026-08-29
status: closed
tag: t812557222355
---

# 진척 — 용어 트리거를 상시 규칙으로 승격

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **현재 단계** | Phase 2 완료 → Phase 3 |
| **다음 작업** | 마감 — `Q-48` 을 §3 으로, 재개 문서를 닫는다 |
| **차단 요소** | 없음 |

## Phase 1 — 승격 자리와 발화 조건 실측 ✅ (2026-08-29)

- [x] 파일 단위 발화 기준선 — 최근 80커밋에 **13회** · 정밀도 23%
- [x] 좁힘 조건 넷을 재고 **`content_re` 꺾쇠 낱말**(11회 · 27%)을 택했다
- [x] 자리 확정 — `documents/change_contract.yaml` 의 `rule-file-to-glossary`
- [x] 🔴 **참 표본이 3건뿐이라 재현율은 못 잰다** — 근거·수치는 규칙의 `note` 가 갖는다

## Phase 2 — 밀린 용어를 정본에 옮긴다 ✅ (2026-08-29)

- [x] 다섯 용어를 `980_glossary.md` 에 더했다 — `씨앗`·`생성 색인`·`works_index`·`마스킹`·`계열 글자`
- [x] 확인은 세는(count) 명령으로 남긴다 — 「총 N건」을 적지 않는다

```bash
for t in 씨앗 works_index "생성 색인" 마스킹 "계열 글자"; do   grep -c "$t" documents/documentation_system/980_glossary.md; done
```

## Phase 3 — 마감 ⬜

- [ ] `Q-48` 을 §3 완료로(닻 승계 후 §2 에서 지운다)
- [ ] 2026-08-26 재개 문서를 `done/` 으로
- [ ] `check_all.py` 전량

## 변경이력

- **2026-08-29** — Phase 1·2 완료. 승격 자리를 변경 계약으로 확정하고 밀린 용어 다섯을 옮겼다.

- **2026-08-29** — 신설.
