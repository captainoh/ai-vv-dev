---
type: work_task
updated: 2026-08-22
status: closed
tag: t564506196387
---

# 펜스 판정 통합 — 진척

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **계획** | [work_plan.md](work_plan.md)<!--r915822857416--> — 조율표는 §4 |
| **성격** | **누적** — 기존 줄을 고치지 않는다 |
| **결과** | [walkthrough.md](walkthrough.md)<!--r673028082474--> |

---

## A-1 · `fence_mask()` 신설 (doc_checker Phase 143)

- [x] `fence_mask(lines)` 신설 — 펜스 문자 · 여는 길이 · 인용 깊이
- [x] `load()` 가 그것을 쓴다
- [x] `검사 E2` 를 **끝 상태** 판정으로
- [x] `검사 W9` 의 자체 토글 제거
- [x] `_section_index()` 의 자체 토글 제거

## A-2 · `gen_tags` 합류 (Phase 20)

- [x] `_mask_fences` 가 `fence_mask` 를 쓴다

## A-3 · `check_answer` 합류 (Phase 81)

- [x] `measure` 가 `fence_mask` 를 쓴다

## A-4 · 훼손 정리

- [x] 펜스 안에 붙은 열쇠 3개 제거
- [x] `Tag.md` 재생성

## A-5 · `SDD` 반영

- [x] 판정 근거를 감시 층 설계에 적는다

---

## 마감

**A단 전부 끝났다** — 계획과 달랐던 것 셋은 [walkthrough §1](walkthrough.md)<!--r673028082474--> §1 이 갖는다.
훼손은 **3건이 아니라 2건**이었고, 토글 자리는 **셋이 아니라 여섯**이었다.

## 변경이력

- **2026-08-22 (2차)** — A-1~A-5 마감. `status: closed`.

- **2026-08-22** — 착수.

## 용어 요약표

| 용어 | 쉬운 설명 |
|------|-----------|
| 끝 상태 | 파일을 다 훑은 뒤 「아직 펜스 안인가」. 안 닫힌 펜스를 이것으로 판정한다 |
