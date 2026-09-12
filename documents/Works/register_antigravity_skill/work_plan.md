---
type: work_plan
updated: 2026-06-13
status: closed
tag: t266458547918
---

# 구현 계획서: Antigravity 스킬 등록 (Pandoc Slide Optimizer)

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **진척** | [work_task.md](work_task.md)<!--r972260697581--> — 어디까지 했나 |
| **성격** | **박제** — 2026-06-13 의 사실이다. 고치지 않는다(작업 원칙 [WP-21]<!--r476959438020-->) |

- **작성일**: 2026-06-13
- **작성자**: Antigravity (AI Coding Assistant)

---

## 1. 개요
본 계획서는 `pandoc-slide-optimizer` 기능을 Antigravity AI 에이전트의 공식 스킬(Skill)로 등록하기 위한 작업 계획을 정의합니다.

## 2. 세부 작업 절차

### A. 대상 디렉터리 생성
스킬 등록을 위해 다음 경로를 생성합니다.
- 스킬 루트 폴더: `C:\Users\<user>\.gemini\config\plugins\science\skills\pandoc_slide_optimizer`
- 스크립트 폴더: `C:\Users\<user>\.gemini\config\plugins\science\skills\pandoc_slide_optimizer\scripts`

### B. 파일 복사 및 경로 보정
1. **스킬 명세서 복사 및 보정**:
   - 원본: `<workspace>\AI_Tools\skill_v8_backup\SKILL_v8.md`
   - 대상: `C:\Users\<user>\.gemini\config\plugins\science\skills\pandoc_slide_optimizer\SKILL.md`
   - 보정 사항: 내부 하드코딩된 사용자명 경로(`<user>` $\rightarrow$ `<user>`)로 변경하여 저장
2. **최적화 파이썬 스크립트 복사**:
   - 원본: `<workspace>\AI_Tools\skill_v8_backup\optimize_slides_v8.py`
   - 대상: `C:\Users\<user>\.gemini\config\plugins\science\skills\pandoc_slide_optimizer\scripts\optimize_slides.py`

### C. 검증 계획
- 지정된 경로에 파일들이 정상적으로 복사 및 생성되었는지 확인합니다.
- `SKILL.md` 파일 내부의 경로 치환이 올바르게 수행되었는지 재검사합니다.

## 변경이력

- **2026-09-11** — 변경이력 구역을 뒤늦게 열었다(소급 · `v8.210`).

## 용어 요약표

| 용어 | 쉬운 설명 |
|---|---|
| `SKILL.md` | skill 한 편의 본문. frontmatter 의 `name`·`description` 으로 불린다 |
| Antigravity | 이 작업공간이 쓰는 AI CLI 의 하나. plugin 폴더 스캔으로 skill 을 읽는다 |
| plugin | 여러 skill 을 묶어 CLI 에 등록하는 단위 |
