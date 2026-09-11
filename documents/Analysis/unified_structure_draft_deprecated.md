---
type: analysis
updated: 2026-06-13
status: stale
tag: t885951368199
---

# 분석 보고서: AI 에이전트 CLI 연동형 통합 스킬 Git 프로젝트 구조 설계

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **진입점** | [문서 지도](../README.md)<!--r230848911510--> — 어느 문서가 어디 있나 |
| **성격** | **갱신** — 지금 상태를 유지한다 |

- **작성일**: 2026-06-13
- **작성자**: Antigravity (AI Coding Assistant)

> ⚠️ **[폐기 2026-06-14] 이 문서는 최초 개념 초안(rev.1)이며 현행 구현과 다릅니다.** 실구동 검증으로 다수가 바뀌었습니다(symlink→CLI별 상이, bootstrap.ps1→install.ps1 등). 특히 **배포 방식은 Codex=junction(즉시 반영, 기존 내용 편집만) / Antigravity=copy(재배포 필요) / Claude=플러그인 스냅샷**이며, "심볼릭 링크로 즉시 반영"이라는 본문 서술은 더 이상 유효하지 않습니다. **권위 문서: `typed_manifest_design.md`(최신 rev) 및 `pilot_verification_report.md`.** 본 문서는 이력 보존용으로만 둡니다.

---

## 1. 개요 및 설계 목표
현재 AI 에이전트 CLI 시장은 구글의 Antigravity CLI, 앤트로픽의 Claude Code, OpenAI 계열 도구 등으로 다양화되어 있으나, 각 에이전트가 스킬(Skill)이나 커스텀 지침(Rules)을 학습하고 로드하는 포맷은 파편화되어 있습니다.

본 설계는 **단일 Git 저장소를 통해 스킬 코드를 고도로 추상화하고 관리하며, 다종의 AI CLI가 해당 디렉터리를 공통으로 참조하여 최적의 지침으로 인지 및 실행할 수 있도록 하는 다중 연동 아키텍처**를 제안합니다.

---

## 2. 통합 스킬 Git 프로젝트 디렉터리 구조 설계

동일한 비즈니스 로직(예: 슬라이드 최적화 스크립트)을 단일화하고, 각 AI 에이전트 플랫폼에 최적화된 메타데이터를 서브셋으로 두는 구조입니다.

```text
ai-agent-skills/ (Git Repository Root)
├── skills/
│   └── pandoc_slide_optimizer/
│       ├── optimize_slides.py      # 1. 실제 동작 파이썬 스크립트 (공통)
│       ├── SKILL.md                # 2. Antigravity CLI용 스킬 명세서 (YAML+MD)
│       ├── .clauderules            # 3. Claude Code용 인라인 룰셋 파일
│       └── codex_prompt.txt        # 4. OpenAI Codex/API용 시스템 메시지 템플릿
├── pyproject.toml                  # CLI 전역 명령어 등록 설정 (Entry Points)
└── bootstrap.ps1                   # 플랫폼 감지 및 심볼릭 링크/설정 연동 스크립트
```

### 각 구성 요소의 상세 역할
1. **optimize_slides.py (공통 엔진)**: 실제 기능을 수행하는 엔진입니다. AI CLI에 구속되지 않고 표준 CLI 파라미터(`--input`, `--output`)를 통해 자율적으로 동작하도록 작성합니다.
2. **SKILL.md (Antigravity 용)**: YAML Frontmatter와 사용법(Markdown)을 포함하며, Antigravity 에이전트가 스킬을 함수 도구로 바인딩하여 자유롭게 지시하고 호출하는 가이드 역할을 합니다.
3. **.clauderules (Claude Code 용)**: 앤트로픽의 Claude Code가 프로젝트나 전역 컨텍스트에서 수행을 통제할 때 읽어들이는 룰 파일입니다. 에이전트의 페르소나와 작업 시 절대 금지할 규칙 등을 정의합니다.
4. **codex_prompt.txt (OpenAI/Codex 용)**: API 호출 시 주입하는 시스템 프롬프트(System message) 텍스트 파일로, 해당 도구를 사용하는 문맥과 입출력 스펙을 주입합니다.

---

## 3. AI 에이전트별 연동 및 참조 오케스트레이션

개발자가 새 환경에서 `ai-agent-skills` 저장소를 clone한 뒤 `bootstrap.ps1`을 실행하면 다음과 같이 각 AI CLI 환경에 스킬이 배포 및 연동됩니다.

```mermaid
flowchart TD
    Git[Git Repository: ai-agent-skills] --> Boot[bootstrap.ps1 실행]
    Boot --> Detect1[Antigravity CLI 감지]
    Boot --> Detect2[Claude Code 감지]
    Boot --> Detect3[Python Entry Points 빌드]

    Detect1 --> Link1["Symlink 생성 <br> (skills/ -> ~/.gemini/config/plugins/.../skills/)"]
    Detect2 --> Merge1["~/.clauderules 생성 및 병합 <br> (.clauderules -> ~/.clauderules)"]
    Detect3 --> Install["pip install -e . <br> (스크립트를 OS 전역 명령어로 등록)"]
```

### A. Antigravity CLI 참조 구조
- **연동**: 글로벌 스킬 플러그인 로드 폴더(`~/.gemini/config/plugins/.../skills/`)로 심볼릭 링크를 생성하여 [SKILL.md](file:///C:/Users/<user>/.gemini/config/plugins/science/skills/pandoc_slide_optimizer/SKILL.md)를 연동합니다.
- **호출**: 에이전트는 명세에 정의된 툴 사용 규격에 맞춰 `optimize_slides.py`를 서브프로세스로 안전하게 실행합니다.

### B. Claude CLI / Claude Code 참조 구조
- **연동**: 각 스킬 폴더 내에 정의된 개별 `.clauderules` 문서들을 병합(Concatenate)하여 사용자 글로벌 홈 디렉터리의 `~/.clauderules` 파일로 빌드합니다.
- **호출**: Claude Code가 구동되면서 `~/.clauderules`에 기재된 스킬 명세와 룰셋을 프롬프트 주입 문맥으로 즉시 로드하여 스킬의 실행 규격과 작동 환경을 인지합니다.

### C. OpenAI Codex / Custom API CLI 참조 구조
- **연동**: 전역 명령어로 설치된 파이썬 진입점을 통해 스크립트를 실행 가능한 상태로 둡니다.
- **호출**: 커스텀 API 래퍼나 툴 파서 스크립트를 통해 `codex_prompt.txt`를 프롬프트에 동적으로 빌드하여 주입합니다.

---

## 4. 기대 효과 및 결론
- **단일 소스 관리 (Source of Truth)**: 스킬의 비즈니스 로직 소스 코드는 오직 하나만 유지되어 중복 관리를 배제합니다.
- **이식성 극대화**: 전역 CLI 명령어 등록과 심볼릭 링크 오케스트레이션을 활용하여 사용자의 절대 경로를 완전히 격리합니다.
- **에이전트 호환성**: 플랫폼 성격에 맞게 설정 메타데이터만 템플릿화하여 연동하므로 향후 신규 AI 도구가 추가되더라도 확장 및 대응이 용이합니다.

## 변경이력

- **2026-09-11** — 변경이력 구역을 뒤늦게 열었다(소급 · `v8.210`).
