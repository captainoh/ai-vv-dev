---
type: phase
updated: 2026-08-16
status: closed
---

## Phase 04 — `type_from_path` 가 회수된 값을 만들고 있었다 🟢 (2026-08-16)

| 항목 | 내용 |
|------|------|
| **변경 대상** | `normalize_frontmatter.py` · `Guide/doc_migration.md` |
| **계기** | `hook H3` → `doc-trace` — [부착 작업](../../../../Works/type_attachment/walkthrough.md) 직후 |
| **성격** | 🔴 **되돌리는 결함이었다** — 한 번 돌리면 방금 붙인 값이 옛 값이 된다 |

> **이 문서가 쓰는 기호**(체계 §0.2): 🟢 **끝남** — 상태 표시 전용

---

### 무엇이 잘못돼 있었나

`type_from_path()` 가 **폴더로 유도**해 `plan`·`log`·`report` 를 내놓았다.
그 넷은 같은 날 회수된 값이다 — 이 도구를 돌리면 **부착이 통째로 되돌아간다.**

- [x] 이름이 값을 정하게 다시 쓴다(체계 §4.2.0)
- [x] `phase`·`changelog_entry`·`rule_file` 을 이름·자리로 가른다
- [x] 🔴 **모르면 `None`** — 3종 밖 산출물은 내용을 읽어야 갈린다(요구 `SR-28`)
- [x] `Guide/doc_migration.md` 의 *"폴더가 정한다"* 를 고친다

### 왜 부착 작업에서 못 봤나

예정 50 이 이 파일의 **`VALID_STATUS` 사본만** 고쳤고, 예정 51 의 회수는
`check_docs.py` **한 곳**만 봤다. **같은 규격을 두 파일이 각자 구현하고 있었다** —
중복 파서를 통합하지 않기로 한 판단의 대가가 여기서 나왔다.
