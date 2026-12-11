---
type: changelog_entry
updated: 2026-12-11
status: reviewed
tag: t898090453868
---

# 2026-12-11 · v8.342 — skill 의 설명이 정한 길이를 넘으면 검사 D73 이 알린다

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **대상** | `051_checks.md` — [체계 §5.6]<!--r111260224460--> 의 `D73` 행 · `check_docs.py`(`검사 D73` · 설정 열쇠 `skill_desc_chars` · `CODE_SINCE`) |
| **색인** | [CHANGELOG](../CHANGELOG.md)<!--r562333878984--> |
| **성격** | **박제** — 그때의 사실이다 |
| **경위** | [skill_desc_budget_q582](../../Works/skill_desc_budget_q582/work_plan.md)<!--r634580022741--> · 완료 881차 · 요구 [SR-265]<!--r949490439210--> · 설계 [DD-RM-104]<!--r489399932377--> |

## 왜 올리나

[판올림판정]<!--r822839541044--> 의 «검사가 새로 울 수 있다» 가 «예» 다.

- 새 검사 `D73` 이 `skills/<이름>/SKILL.md` frontmatter `description` 의 글자 수를 잰다 — 상한(기본 400 · `.doccheck.json` 의 `skill_desc_chars`)을 넘으면 그 skill · 글자 수 · 상한을 알린다(문서 단위 warning).
- 까닭: Claude Code 는 skill 목록에 문맥 창의 1 % 남짓만 쓰고, 넘치면 덜 불린 skill 부터 설명을 앞부분만 남긴다 — 2026-12-11 이 저장소 skill 21 개 중 7 개가 앞 52~59자만 남아 있었고 재는 장치가 없었다.
- 규격 조각을 고쳤다 — `051_checks.md` 에 `D73` 행을 더했다.

**`CODE_SINCE` 에 `D73` 을 `v8.342` 로 적었다** — 이 판을 밟기 전의 따르는 저장소에서 새 검사가 울지 않는다([DD-RM-65]<!--r731524318750-->).

## 무엇이 바뀌었나

| 자리 | 바뀐 것 |
|---|---|
| 검사 | `D73` — 문서 단위 warning · 바이트가 아니라 글자로 잰다 · 따옴표 · 맨 값 · 블록 값을 읽는다 · 설명이 없는 `SKILL.md` 와 `skills/` 가 없는 저장소에서는 침묵한다 |
| 설정 열쇠 | `skill_desc_chars` — 기본 400 |
| 규격 | [체계 §5.6]<!--r111260224460--> 표에 `D73` 행 |

## 따르는 쪽이 할 일

이행 있음 — `skills/` 를 가진 project 만.

- `check_docs.py --docs skills` 를 돌려 `D73` 을 본다 — 걸린 skill 은 설명의 첫 문장에 «무엇을 · 언제» 를 남기고 경고 · 근거 · 경위를 본문으로 옮긴다.
- 상한을 바꾸려면 `.doccheck.json` 에 `skill_desc_chars` 를 둔다.
- `skills/` 가 없는 project 는 할 일이 없다 — 검사가 침묵한다.

## 용어 요약표

| 용어 | 쉬운 설명 |
|---|---|
| skill 목록 예산 | Claude Code 가 skill 이름과 설명을 늘 싣는 데 쓰는 문맥 몫 — 넘치면 설명이 잘린다 |
| 문서 단위 warning | 줄이 아니라 문서 하나에 한 번 내는 경고 |
