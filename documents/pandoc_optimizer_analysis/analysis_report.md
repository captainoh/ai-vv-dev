# 분석 보고서: convert_pandoc_v8.ps1 스크립트 필요성 분석

- **작성일**: 2026-06-13
- **작성자**: Antigravity (AI Coding Assistant)

---

## 1. 분석 요약

`convert_pandoc_v8.ps1` 스크립트는 현재 구성에서 **꼭 필요한 스크립트가 아니며, 완전히 삭제하거나 제거해도 무방한 중복 파일**입니다. 

그 이유는 다음과 같습니다.
1. **파이썬 스크립트 자체의 완결성**: [optimize_slides_v8.py](file:///<workspace>/AI_Tools/skill_v8_backup/optimize_slides_v8.py) 파이썬 파일 내부에 이미 Pandoc 컴파일 및 생성된 PPTX의 글머리 기호(bullet) 레벨 보정 후처리 로직(`generate_pptx()` 함수)이 완전히 구현되어 있습니다. 따라서 파이썬 실행만으로 전체 프로세스가 완결됩니다.
2. **동일 스크립트와의 100% 중복**: 함께 동봉된 [md_to_pptx_v8.ps1](file:///<workspace>/AI_Tools/skill_v8_backup/md_to_pptx_v8.ps1) 파일과 코드가 마지막 줄의 빈 줄 개행 하나를 제외하고 **100% 완전히 일치**합니다.
3. **설명서와의 불일치**: [manual.md](file:///<workspace>/AI_Tools/skill_v8_backup/manual.md)에서는 해당 파일이 `optimize_slides_v8.py`를 내부적으로 호출하는 보조 스크립트라고 설명하고 있으나, 실제 코드 내부에는 파이썬 최적화 스크립트를 호출하는 로직이 전혀 없고, 독자적으로 `pandoc`을 실행할 뿐입니다.

---

## 2. 세부 분석 내용

### A. optimize_slides_v8.py와의 관계
[optimize_slides_v8.py](file:///<workspace>/AI_Tools/skill_v8_backup/optimize_slides_v8.py) 파일의 31~125라인에는 `generate_pptx()` 함수가 정의되어 있으며, 이 함수는 다음을 수행합니다.
- `pandoc` 명령어 호출을 통해 PPTX 파일 생성
- `python-pptx` 라이브러리를 사용한 글머리 기호 레벨 보정(Level Shift) 및 빈 줄의 불릿(buNone) 제거 후처리

즉, `optimize_slides_v8.py`를 실행하면 별도의 PowerShell 스크립트 없이도 최적화 마크다운 생성부터 최종 PPTX 컴파일 및 후처리까지 한 번에 수행됩니다.

### B. md_to_pptx_v8.ps1과의 코드 비교
[convert_pandoc_v8.ps1](file:///<workspace>/AI_Tools/skill_v8_backup/convert_pandoc_v8.ps1)과 [md_to_pptx_v8.ps1](file:///<workspace>/AI_Tools/skill_v8_backup/md_to_pptx_v8.ps1)은 사실상 쌍둥이 파일입니다. 두 파일 모두:
1. 입력 파일 경로 검증 및 `pandoc` 설치 확인
2. `pandoc` 실행을 통해 마크다운을 PPTX로 컴파일
3. 인라인 파이썬 코드(`$fixPy`)를 임시 파일로 작성 후 실행하여 글머리 기호 레벨 보정

두 파일 간의 유일한 차이는 파일 마지막의 개행 문자 1개뿐이며, 완전히 동일한 동작을 수행하므로 둘 중 하나는 불필요합니다.

### C. manual.md 설명서 분석 및 설계 결함
[manual.md](file:///<workspace>/AI_Tools/skill_v8_backup/manual.md)의 역할 설명 표에는 다음과 같이 기술되어 있습니다.
- `md_to_pptx_v8.ps1`: 사용자가 실행하는 메인 스크립트
- `convert_pandoc_v8.ps1`: 내부적으로 `optimize_slides_v8.py`를 호출하여 임시 최적화 마크다운을 생성하고 변환하는 보조 스크립트

그러나 실제 `convert_pandoc_v8.ps1`에는 `optimize_slides_v8.py`를 호출하는 코드가 **존재하지 않습니다.**
만약 원래 설계대로 동작하려면 `md_to_pptx_v8.ps1`이 진입점으로서 파이썬 최적화기 (`optimize_slides_v8.py`)를 먼저 호출하고, 그 결과물을 `convert_pandoc_v8.ps1`로 넘겨 컴파일해야 하지만, 현재는 구조적으로 꼬여 두 스크립트가 완전히 동일한 컴파일러 역할을 중복 수행하고 있습니다.

---

## 3. 권장 조치 사항

1. **`convert_pandoc_v8.ps1` 삭제**: 중복 파일이므로 삭제를 권장합니다.
2. **단독 파이썬 실행 권장 (에이전트 스킬)**: 
   - [SKILL_v8.md](file:///<workspace>/AI_Tools/skill_v8_backup/SKILL_v8.md)에 기술된 것처럼, AI 에이전트 환경이나 `uv` 환경에서는 `optimize_slides_v8.py`만 단독 실행하는 것이 의존성 관리 및 동작 일관성 면에서 가장 깔끔합니다.
3. **PowerShell 스크립트 단일화 및 수정**:
   - 로컬 환경에서 사용자가 직접 PowerShell로 변환 작업만 단독으로 수행하고 싶을 경우를 대비하여 `md_to_pptx_v8.ps1` 하나만 유지하되, 필요 시 실제 `optimize_slides_v8.py`를 호출하는 흐름으로 병합 및 개선하는 것이 좋습니다.
