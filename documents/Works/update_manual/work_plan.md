---
type: work_plan
updated: 2026-06-13
status: closed
tag: t616262437888
---

# 구현 계획서: manual.md 문서 내 코드 불일치 수정

- **작성일**: 2026-06-13
- **작성자**: Antigravity (AI Coding Assistant)

---

## 1. 개요
본 계획서는 `manual.md` 사용 설명서 문서와 실제 구현된 스크립트 코드 사이의 기능 및 파일 구성 불일치 문제를 해결하기 위한 수정 계획을 정의합니다.

## 2. 세부 수정 범위

### A. 2장 구성 파일 표 수정
- **수정 전**: 중복 스크립트인 `convert_pandoc_v8.ps1`을 포함하여 4개의 파일로 설명.
- **수정 후**: 중복 파일 `convert_pandoc_v8.ps1` 설명을 제거하고, `optimize_slides_v8.py` 및 `md_to_pptx_v8.ps1`이 담당하는 실제 역할을 최신 코드를 기반으로 갱신.

### B. 4장 스킬 등록 프로세스 수정
- **수정 전**: `convert_pandoc_v8.ps1`을 `convert_pandoc.ps1`로 작업 폴더에 복사하도록 설명.
- **수정 후**: 스킬 및 전처리 파이프라인에서 제외된 중복 파일이므로, 해당 복사 단계를 삭제.

---

## 3. 검증 계획
- 수정된 `manual.md` 내 표와 텍스트 설명이 실제 스크립트 기능과 부합하는지 재검토합니다.
