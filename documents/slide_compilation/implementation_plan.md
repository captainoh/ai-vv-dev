# 구현 계획서: corrected_structure_and_maintainability.md 슬라이드 변환 및 PPTX 생성 (V2 - 템플릿 적용)

- **작성일**: 2026-06-13
- **작성자**: Antigravity (AI Coding Assistant)

---

## [V2 계획] 템플릿 PPTX 파일 적용 빌드
사용자의 요청에 따라 [template_pandoc.pptx](file:///<workspace>/AI_Tools/template_pandoc.pptx) 파일을 reference-doc으로 지정하여 프레젠테이션 디자인 테마를 동기화합니다.

### 1. 변환 매개변수 설정
- **입력 파일**: `<workspace>\AI_Tools\documents\unified_skill_git_project\corrected_structure_and_maintainability.md`
- **출력 파일**: `<workspace>\AI_Tools\documents\unified_skill_git_project\input.md`
- **참조 PPTX 템플릿**: `<workspace>\AI_Tools\template_pandoc.pptx`
- **최소 줄수 (--min-lines)**: 22
- **최대 줄수 (--max-lines)**: 60
- **슬라이드 레벨 (--slide-level)**: 2

### 2. 세부 작업 절차
- **스킬 스크립트 재구동**:
  ```bash
  python C:/Users/<user>/.gemini/config/plugins/science/skills/pandoc_slide_optimizer/scripts/optimize_slides.py --input "<workspace>/AI_Tools/documents/unified_skill_git_project/corrected_structure_and_maintainability.md" --output "<workspace>/AI_Tools/documents/unified_skill_git_project/input.md" --min-lines 22 --max-lines 60 --slide-level 2 --reference-doc "<workspace>/AI_Tools/template_pandoc.pptx"
  ```
- **결과 확인**:
  - `template_pandoc.pptx` 템플릿 서식이 반영된 최종 `input.pptx` 생성을 검증합니다.
  - 글머리 기호 보정이 새로운 마스터 슬라이드 테마에 정상 반영되었는지 체크합니다.

---

## [V1 계획] 초기 슬라이드 변환 및 PPTX 생성 (2026-06-13 작성)
- **대상**: 마크다운 파일 슬라이드 최적화 및 기본 PPTX 변환. (기 완료)
