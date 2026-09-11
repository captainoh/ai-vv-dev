---
type: analysis
updated: 2026-06-13
status: reviewed
tag: t582158215024
---

# 분석 보고서: SKILL.md 내 절대 경로 제거 및 이식성 향상 방안

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **진입점** | [문서 지도](../README.md)<!--r230848911510--> — 어느 문서가 어디 있나 |
| **성격** | **박제** — 2026-06-13 의 사실이다. 고치지 않는다(작업 원칙 [WP-21]<!--r476959438020-->) |

- **작성일**: 2026-06-13
- **작성자**: Antigravity (AI Coding Assistant)

---

## 1. 개요 및 문제 제기
현재 [SKILL_v8.md](file:///<workspace>/AI_Tools/skill_v8_backup/SKILL_v8.md) (설치 대상 [SKILL.md](file:///C:/Users/<user>/.gemini/config/plugins/science/skills/pandoc_slide_optimizer/SKILL.md)) 파일 내부의 실행 명령어 예시에는 특정 로컬 경로 및 사용자명(예: `C:/Users/<user>/...`)이 절대 경로로 하드코딩되어 있습니다.

이러한 설계는 다음과 같은 이식성 저해 요인이 됩니다.
1. **환경 변경 시 미작동**: 사용자명이 달라지거나 OS 환경(Mac/Linux 등)이 변경되는 경우 스킬이 동작하지 않습니다.
2. **배포 제약**: 해당 스킬을 다른 사용자와 공유하거나 패키지로 배포할 때 매번 매뉴얼로 경로를 수정해야 하는 불편함이 발생합니다.

---

## 2. 해결을 위한 대응 방안 분석

### 방안 A. CLI 도구화 및 진입점(Entry Point) 등록 (강력 권장)
파이썬 스크립트가 포함된 디렉터리를 정식 CLI 패키지(예: `pyproject.toml` 정의)로 구성하여 `pip` 혹은 `uv`를 통해 전역 명령어로 설치해 사용하는 방식입니다.

* **동작 방식**:
  - 스킬 디렉터리에 `pyproject.toml`을 배치하여 `pandoc-slide-optimizer` 명령어를 등록합니다.
  - 사용자는 최초 1회 `uv pip install -e .` 또는 `pip install -e .`로 설치합니다.
* **SKILL.md 수정안 예시**:
  ```bash
  # 절대 경로 없이 전역 명령어처럼 호출
  uv run pandoc-slide-optimizer --input input.md --output output.md ...
  ```
* **장단점**:
  - **장점**: 이식성이 가장 완벽하며, 업계 표준에 부합하는 구조적 완성도를 가집니다.
  - **단점**: 패키지 구성을 위한 최소한의 파이썬 설정 파일 작성이 요구됩니다.

---

### 방안 B. 에이전트 내장 매크로 `{SKILL_DIR}` 예약어 활용
Antigravity 에이전트 런타임은 스킬이 로드된 물리적 경로를 자체적으로 인식하고 있습니다. `SKILL.md` 내부의 경로를 템플릿화하고 실행 시점에 동적 치환하는 방식입니다.

* **동작 방식**:
  - `SKILL.md`에는 예약어 토큰(예: `{SKILL_DIR}`)을 사용해 경로를 기재합니다.
  - 에이전트가 명령어를 실행하기 전 `{SKILL_DIR}`을 현재 스킬이 위치한 절대 경로로 계산하여 실행합니다.
* **SKILL.md 수정안 예시**:
  ```bash
  uv run {SKILL_DIR}/scripts/optimize_slides.py --input input.md ...
  ```
* **장단점**:
  - **장점**: 별도의 라이브러리 설치나 설정 파일 없이 이식성을 극대화할 수 있습니다.
  - **단점**: 에이전트 플랫폼이 해당 매크로 치환 기능(Parser)을 지원해야만 작동합니다.

---

### 방안 C. 환경 변수(Environment Variable) 설정 유도
명령어 경로를 사용자 환경 변수에 바인딩하고, `SKILL.md`에서는 쉘 환경 변수 명을 호출하도록 구성합니다.

* **동작 방식**:
  - 사용자 환경(OS)에 `PANDOC_SLIDE_OPTIMIZER_PATH` 변수를 설정합니다.
  - `SKILL.md`에서는 `$PANDOC_SLIDE_OPTIMIZER_PATH`를 사용해 명령어를 기술합니다.
* **SKILL.md 수정안 예시**:
  ```bash
  # Windows PowerShell
  uv run $env:PANDOC_SLIDE_OPTIMIZER_PATH --input input.md ...
  ```
* **장단점**:
  - **장점**: 플랫폼 기능 제약 없이 쉘 단위에서 완벽하게 처리 가능합니다.
  - **단점**: OS마다 환경 변수 호출 문법이 다르고(PowerShell: `$env:VAR` vs Linux: `$VAR`), 설치 시 사용자가 매뉴얼로 환경 변수를 세팅해야 하므로 사용성이 다소 떨어집니다.

---

## 3. 권장 대응 시나리오

1. **최적의 아키텍처 (장기적 관점)**: **방안 A (CLI 도구화)**
   - `pandoc_slide_optimizer` 디렉터리에 `pyproject.toml`을 정의하여 시스템에 명령어로 등록하면, 절대 경로를 완전히 숨기면서 깨끗한 `SKILL.md` 작성이 가능합니다.
2. **즉각적이고 간편한 해결 (단기적 관점)**: **방안 B (에이전트 템플릿 치환 유도)**
   - 에이전트 플랫폼이 템플릿 치환을 보장한다면 `{SKILL_DIR}` 형식을 도입하고, 보장하지 않는다면 에이전트에게 "경험적으로 쉘 실행 직전 스킬 실제 절대 경로를 탐색해 치환할 것"이라는 지침 문구를 `SKILL.md`에 추가하여 이식성을 방어합니다.

## 변경이력

- **2026-09-11** — 변경이력 구역을 뒤늦게 열었다(소급 · `v8.210`).
