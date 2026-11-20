# ai-vv-dev

**사람과 AI 가 V&V 프로세스로 협업한다 — 문서가 그 매개다.**

*Human–AI collaboration through a V&V process, with documents as the medium. The docs are written in Korean.*

## In English

Skills, hooks and a documentation system for developing with AI CLIs (Claude Code, Antigravity, Codex).
The AI answers in your language; this repository's documents and specification are written in Korean.

- **Install** — the three lines under Quick Start below, then the English Quick Start in [Guide/install.md](documents/Guide/install.md).
- **Check** — the English Quick Start in [Guide/verify.md](documents/Guide/verify.md).
- **Your own documents in another language** — the [doc-language](skills/doc-language/SKILL.md) skill.

AI CLI(Claude Code · Antigravity · Codex)와 함께 개발할 때 쓰는 skill · hook · 문서 체계를 모은 저장소입니다.
운용 → 요구 → 설계 → 구현 → 시험을 문서로 잇고, 그 문서가 규칙을 지키는지 검사기가 봅니다.
왜 V&V 를 협업 모델로 삼았는지는 [ADR-0009](documents/Decisions/0009_vv_process_as_collaboration_model.md) 가 갖습니다.

## 무엇이 들어 있나

| 무엇 | 하는 일 | 자세히 |
|---|---|---|
| 문서 체계 | 문서의 자리 · 형식 · 수명주기를 규칙으로 정하고 검사기가 지킨다 | [documentation_system](documents/documentation_system/README.md) |
| skill · hook | 작업 앞뒤의 문서 절차를 부르고, 규칙을 그 자리에서 환기한다 | [system_internals](documents/Guide/system_internals.md) |
| 배포기 | skill · agent · 명령을 세 CLI 로 내보낸다 | [SDD_deploy](documents/SDD/010_SDD_deploy.md) |
| 적용기 | 작업 원칙 · 출력 스타일 · 설정을 새 장치에 되살린다 | [profiles](profiles/README.md) |

## Quick Start

```powershell
git clone https://github.com/captainoh/ai-vv-dev.git
cd ai-vv-dev
pwsh install/install.ps1 -DryRun     # 계획만 본다 — 실제 배포는 -DryRun 을 뺀다
```

사전 준비 · 프로필 적용 · Claude Code plugin 등록까지의 전체 절차는 [Guide/install.md](documents/Guide/install.md) 가 갖습니다.

## 어디부터 읽나

| 순서 | 알고 싶은 것 | 문서 |
|:---:|---|---|
| 1 | 설치 — 사전 준비부터 | [Guide/install.md](documents/Guide/install.md) |
| 2 | 무엇이 보이면 성공인가 | [Guide/verify.md](documents/Guide/verify.md) |
| 3 | 어디서 도나 · 알려진 한계 · 문서 속 커밋 번호 찾기 | [Guide/support_and_limits.md](documents/Guide/support_and_limits.md) |
| 4 | 내 project 에 문서 체계를 들이려면 | [Guide/adopt_in_new_workspace.md](documents/Guide/adopt_in_new_workspace.md) |
| 5 | 그 밖의 모든 문서 | [문서 지도](documents/README.md) |

## 라이선스

[MIT](LICENSE)

---

> 이 파일은 문서 검사망 밖이라 사실을 담지 않고 링크만 담습니다 —
> 근거: 문서 체계 [§4.12.2](documents/documentation_system/042_non_chain.md).
