---
type: feature_plan
updated: 2026-11-26
status: draft
tag: t386593867271
implements: [DD-TT-14]
source:
  - documents/SDD/050_SDD_tag_tool/160_tag_peek.md
  - obsidian/tag-peek/
---

# `tag-peek` — 읽는 화면에서 참조 번호를 따라가는 편집기 plugin · 계획

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **상위** | [`SDD` Tag 도구 설계](../../../SDD/050_SDD_tag_tool.md)<!--r400381723350--> — 이행하는 항목은 frontmatter `implements` 가 갖는다 |
| **진척** | [feature_task.md](feature_task.md)<!--r736389957029--> |
| **산출물** | `obsidian/tag-peek/`(plugin 원본 · 빌드 없음) · `tests/test_tag_peek_plugin.py` |
| **작성자** | Claude (Opus 5.5) · 작업자 AI 세션 `aas-worker-20261124` |

> **세부 설계는 여기 두지 않는다** — 정본은 [DD-TT-14]<!--r678006650716--> 다.
> 여기 옮겨 적으면 두 벌이 되어 갈라진다.

---

## 1. 이 Feature 가 무엇인가

사람이 편집기의 보관함으로 문서를 읽는 동안, 참조 번호를 가리키면 그 절을 그 자리에 보이고 누르면 그 절로 가는 plugin 을 이 저장소에서 기르고 배포한다.
원본은 개인 보관함 저장소(docs_vault)에서 자랐고, 대기열 `Q-522` 가 그 원본을 같은 git 객체로 들였다.
2026-11-26 대기열 `Q-525` 로 docs_vault 는 그 파일의 추적을 끊었다 — 원본은 이 저장소 하나다([DD-TT-14]<!--r678006650716--> 배포 규범).

**계속 사는 것** — 규격(Tag 표기)이 바뀌면 이 plugin 이 따라가야 하고, 그것을 시험 고리가 알린다.

## 2. 고칠 때 볼 것

- **원본은 빌드 없는 `main.js` 하나다** — 고친 파일이 곧 보관함에 놓이는 파일이다(사람의 결정 «JS 그대로»).
- **화면 글자는 한국어 한 벌이다** — 여러 언어로 내는 일은 따로 대기열에서 정한다.
- **고친 뒤에는 시험 고리를 돌린다** — `check_all` 13단계가 `obsidian/` 의 `.js` · `.css` 변경에도 돈다.

## 변경이력

- **2026-11-26** — 1 절에 한 문장 — docs_vault 가 추적을 끊어 원본이 이 저장소 하나다(대기열 `Q-525` · 사람 «aas 만 원본(권고)»)(Claude Opus 5.5).

- **2026-11-24** — 열었다 — Phase 1(대기열 `Q-522`)이 원본을 들이고 배포 · 시험을 붙인다(Claude Opus 5.5).

## 용어 요약표

| 용어 | 쉬운 설명 |
|---|---|
| 보관함 | 편집기가 한 번에 여는 폴더 — plugin 은 그 안 `.obsidian/plugins/<id>/` 에 놓인다 |
| 시험 고리 | 회귀 시험이 plugin 의 검사 도구를 불러 결과를 맞대는 자리 |
