---
type: phase
updated: 2026-08-24
status: closed
tag: t357882092544
---

## Phase 23 — 「생성물」 목록이 한 파일 안에서 두 벌이었다 🟢 (2026-08-24)

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **변경 대상** | `scripts/gen_tags.py` |
| **경위** | 조율형 [`generated_index_exemption`](../../../../Works/generated_index_exemption/work_plan.md)<!--r841278902834--> — **단계 D** |

> **이 문서가 쓰는 기호**([체계 §1.2]<!--r786734686802-->): 🟢 **통과**

---

### 같은 물음에 두 답을 갖고 있었다

| 자리 | 무엇을 생성물로 보나 |
|---|---|
| `GENERATED`(`--sync-refs`) | `changelog_index` · `tag_index` · **`index`** |
| `_is_generated()`(`--convert-links`) | `changelog_index` · `tag_index` |

`index` 는 **회수된 옛 값**이라 실물이 0건이다. 지금은 무해하나,
**목록이 갈린 것 자체가 결함**이다 — 한쪽만 고치면 두 갈래가 다른 것을 건너뛴다.

### 한 것

- [x] `GENERATED` 에서 죽은 값 `index` 제거
- [x] `_is_generated()` 가 정규식 대신 **`GENERATED` 를 본다** — 목록을 한 벌로
- [x] 주석에 *"그 자리의 열쇠는 생성기가 낸다"* 를 적었다 — 이 도구의 몫이 아니다

### 건너뛰는 것은 그대로다

🔴 **생성 색인을 계속 건너뛴다.** `검사 D15` 가 그 자리를 보게 됐다고 해서
이 도구가 붙이면 안 된다 — 붙여도 **다음 생성에 지워져 왕복**이 된다.
열쇠는 **그 색인의 생성기**가 낸다(체계 `v8.128`).
