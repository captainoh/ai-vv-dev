# 구현 계획서: Pandoc Markdown 개조식 변환 및 슬라이드 빌드

- **작성일**: 2026-06-13
- **작성자**: Antigravity (AI Coding Assistant)

---

## 1. 개요
본 계획서는 [corrected_structure_and_maintainability.md](file:///<workspace>/AI_Tools/documents/unified_skill_git_project/corrected_structure_and_maintainability.md) 문서를 슬라이드 가독성이 우수한 **계층형 개조식(Hierarchy Outline)** 형태의 Pandoc Markdown 문서([input_for_pandoc.md](file:///<workspace>/AI_Tools/documents/unified_skill_git_project/input_for_pandoc.md))로 변환 및 저장하고, `pandoc-slide-optimizer` 스킬을 사용하여 최종 PPTX 파일까지 빌드하기 위한 절차를 정의합니다.

## 2. 개조식 변환 설계 (Hierarchy Structure)
- **문장 구조 간소화**: 서술형 줄글과 단순 설명 텍스트를 모두 `* ` 및 `- ` 기호를 활용한 개조식 항목으로 치환합니다.
- **계층 구조 적용**: 상위 핵심 명제 아래에 서브 속성 및 디테일을 들여쓰기(Indent) 형태로 하위 불릿화하여 계층적 흐름을 구성합니다.
- **테이블 리스트화**: Pandoc 슬라이드 템플릿에서의 가독성 극대화를 위해 기존 표(Table)로 표기되었던 비교 정보들을 계층형 리스트 구조로 대대적으로 개편합니다.

## 3. 스킬 실행 매개변수 설정
- **입력 파일**: `<workspace>\AI_Tools\documents\unified_skill_git_project\input_for_pandoc.md`
- **출력 파일**: `<workspace>\AI_Tools\documents\unified_skill_git_project\input_for_pandoc.md` (동일 경로)
- **참조 PPTX 템플릿**: `<workspace>\AI_Tools\template_pandoc.pptx` (템플릿 서식 동기화)
- **최소 줄수 (--min-lines)**: 22
- **최대 줄수 (--max-lines)**: 60
- **슬라이드 레벨 (--slide-level)**: 2

## 4. 세부 작업 절차
1. **마크다운 변환 및 저장**:
   - 원본 문서를 가공하여 [input_for_pandoc.md](file:///<workspace>/AI_Tools/documents/unified_skill_git_project/input_for_pandoc.md)를 생성합니다.
2. **슬라이드 최적화 및 빌드 스크립트 실행**:
   ```bash
   python C:/Users/<user>/.gemini/config/plugins/science/skills/pandoc_slide_optimizer/scripts/optimize_slides.py --input "<workspace>/AI_Tools/documents/unified_skill_git_project/input_for_pandoc.md" --output "<workspace>/AI_Tools/documents/unified_skill_git_project/input_for_pandoc.md" --min-lines 22 --max-lines 60 --slide-level 2 --reference-doc "<workspace>/AI_Tools/template_pandoc.pptx"
   ```
3. **최종 PPTX 검증**:
   - `input_for_pandoc.pptx` 파일 및 후처리 보정 완료 상태를 검증합니다.
