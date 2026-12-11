---
type: guide
updated: 2026-12-11
status: reviewed
tag: t812776368279
source: [install/sync_all.ps1, install/install.ps1, manifest.yaml]
---

# 일상 워크플로 — 편집에서 동기화까지

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **이 문서가 답하는 것** | *"고친 것을 어떻게 각 CLI 에 반영하나"* |
| **답하지 않는 것** | **왜 CLI 마다 방식이 다른가** — [설계 문서](../SDD/010_SDD_deploy.md)<!--r993724034032--> 가 정본 |
| **앞 문서** | 최초 설치는 [install.md](install.md)<!--r701349874799--> · 확인은 [verify.md](verify.md)<!--r285635143294--> |

> **권장 — 원클릭 동기화.**
> `pwsh install/sync_all.ps1` 한 번이면 (1) 배포 → (2) `-Validate` 검증 → (3) Claude 후속 안내까지 한 사이클로 처리한다.
> 삭제·개명 정리는 `-Prune`(실삭제 전 후보 미리보기 자동) · 미리보기만 보려면 `-DryRun`.
> 아래는 그 내부에서 일어나는 단계 설명이다.

---

## 1. 편집 — 즉시 반영되는 것과 안 되는 것

**원본은 이 저장소에서만 고친다.** 배포본을 직접 고치면 다음 배포에 덮인다(overwrite)
(→ 불변식은 `ai_agent_skills/CLAUDE.md` §1 이 정본).

| CLI | 기존 스킬 **내용** 편집 |
|-----|---|
| **Codex**(junction) | ✅ **즉시 반영** — 재배포 불필요 |
| **Claude**(plugin · directory 소스 라이브) | **`/reload-plugins`**(또는 새 세션)만으로 반영 — install 불필요 |
| **Antigravity**(copy) | ❌ 즉시 반영 안 됨 → `install.ps1` 재배포 필요 |

> **명령 이름이 판에 따라 다르다** (2026-08-23 실측).
> `/reload-plugins` 가 **없는 판**이 있다 — 그때는 **`/reload-skills`** 를 쓴다.
> 실측: 그 판에서 `/reload-skills` 가 *"37 skills available (3 added)"* 로 반영했다.
> **둘 중 되는 것을 쓴다** — 문서가 한쪽만 적으면 없는 명령을 쫓게 된다.

> **즉시 반영은 «Codex + 기존 스킬 내용 편집» 조합에만 성립한다.**

---

## 2. `install.ps1` 재실행이 필요한 경우 [workflow §2]<!--t771154763258-->

아래 중 **하나라도** 해당하면 재배포한다.

| 트리거 | 왜 필요한가 |
|---|---|
| 스킬·커맨드·에이전트 **신규 추가** | Codex 도 신규 per-item junction 생성이 필요하다 |
| **Antigravity 스킬 내용** 편집 반영 | copy 재복사 |
| `manifest.yaml` 변경 | 배포 선언이 바뀌었다 |
| `directives/*.md` 변경 | merge-block 재주입 |
| `agents/*.md` 변경 | transform TOML 재생성 |

- **Claude 는 이 목록의 대상이 아니다** — directory 소스 라이브라 `/reload-plugins` 만으로 반영된다
  (최초 1회 `marketplace add`+`install` 은 예외 → [install §3](install.md)<!--r927160511843-->)

> **이 표가 이 문서의 정본이다.** [설계 문서](../SDD/010_SDD_deploy.md)<!--r993724034032--> 는 여기를 링크한다 —
> 같은 목록을 두 곳에 적으면 반드시 어긋난다([체계 §5.3]<!--r578290112078-->).

### 2.1 ⚠️ 삭제·개명은 일반 `install` 로 정리되지 않는다 [workflow §2.1]<!--t904495258092-->

```powershell
pwsh install/install.ps1 -Prune -DryRun   # 삭제 후보 먼저 확인
pwsh install/install.ps1 -Prune           # 실제 정리
```

- **왜**: stale 배포물(gemini copied 실폴더 · codex junction · transform TOML)이 남아 **계속 로드된다**
- **안전장치**: junction 은 링크만 · transform 은 **DO-NOT-EDIT 헤더의 SoT 가 사라진 산출물만** 제거 · 사용자 수기 파일은 보존

---

## 3. 커밋 — 사람이 한다

```powershell
git add / commit / push        # 🔴 AI 에게 맡기지 않는다 (작업 원칙 [3.11])
```

---

## 4. 타 장치에서 받기

```powershell
git pull
pwsh install/install.ps1            # 재배포
pwsh install/install.ps1 -Prune     # 삭제·개명을 pull 했다면
```

| 무엇 | pull 즉시 반영 | 필요한 조치 |
|---|:---:|---|
| Codex junction 이 가리키는 **기존** 스킬 내용 | ✅ | 없음 |
| 신규 스킬 · gemini(copy) · `directives` · transform | ❌ | `install.ps1` |
| Claude(plugin · directory 소스) | ❌ | `/reload-plugins` |
| **삭제·개명 반영** | ❌ | **`-Prune`** |

---

## 5. 자산 종류별 절차

### 5.1 신규 스킬 추가 [신규스킬추가]<!--t306856030345-->

```text
skills/<new_skill>/{SKILL.md, scripts/} 생성
   → frontmatter 에 name·description 기재(`version` 은 2026-08-29 에 회수됐다), 🔴 절대경로 금지 (→ SR-10)
   → install.ps1 재실행 (신규 폴더라 배포 산출물이 없다)
       · Codex   : 신규 폴더의 per-item junction 생성
       · gemini  : 신규 폴더 copy
       · Claude  : install.ps1 무관 — /reload-plugins 만으로 반영
```

- 스킬 등록 시 **`manifest.yaml` 도 함께 본다** — 등록 절차는 각 `SKILL.md` 가 정본이다
- `description` 은 첫 문장에 «무엇을 · 언제» 를 담고 상한 안에 둔다 — 꼴은 스킬 설계 [스킬구성]<!--r375666842708-->, 길이는 `검사 D73` 이 잰다(skill 목록 예산이 넘치면 설명이 앞부분만 남는다 · 2026-12-11)

### 5.2 포맷이 다른 자산(transform) 빌드 — 단방향·온디맨드 [workflow §5.2]<!--t632889912168-->

```text
SoT(예: agents/foo.md) 수정
   → install 또는 별도 build 시 handler 1회 실행
   → codex/prompts/foo.md 산출
   → git diff 로 리뷰 후 커밋
```

- **원칙**: 주기 폴링 ✗ / 양방향 ✗ / **산출물 직접 편집 ✗** — 항상 SoT 에서 재생성한다

### 5.3 신규 CLI 추가 [workflow §5.3]<!--t540927048433-->

```text
1. clis: 에 <new_cli> 항목 추가 (root, skill_fm)
2. 그 CLI 가 SKILL.md 표준이면 → 기존 rule 의 map 에 한 줄 추가로 끝
3. 포맷이 다르면 → adapters/<handler> 추가 + transform rule 1개 추가
```

> **설계상 고려사항**은 [SDD_deploy §5.4](../SDD/010_SDD_deploy/030_deployer.md)<!--r674045653667--> 가 갖는다 —
> 이 절차는 *"어떻게"* 만 담는다.

---

## 6. 다음 단계

| 하고 싶은 것 | 볼 곳 |
|---|---|
| 반영됐는지 확인 | [verify.md](verify.md)<!--r285635143294--> |
| 반영이 안 될 때 | [verify.md](verify.md)<!--r285635143294--> §문제 해결 |
| 배포 구조가 왜 이런가 | [설계 문서](../SDD/010_SDD_deploy.md)<!--r993724034032--> |
| **문서를 쓰거나 고칠 때** | **`doc-work` skill** — 시작·종료 절차와 4단 검사 |
| **문서를 어디에 둘까** | **`doc-place` skill** |
| **검사 결과를 읽는 법** | **`doc-verify` skill** · 고친 코드의 문서 찾기는 `doc-trace` |

> **이 문서는 «배포·적용» 절차만 갖는다.** 문서 작업 절차의 정본은 **skill** 이며
> 여기 옮겨 적지 않는다 — 두 벌이 되면 반드시 갈라진다([체계 §4.12.2]<!--r242670707620-->).
> 규칙 전문은 [문서 관리 체계](../documentation_system/README.md)<!--r788597774391--> 가 갖는다.

---

## 변경이력

- **2026-12-11** — 5.1 절에 `description` 의 꼴과 길이(스킬 설계 «스킬구성» · `검사 D73`)를 가리키는 한 줄을 더했다. 경위: 대기열 `Q-582` · Phase 320(Claude Opus 5.5).

- **2026-07-30** — 최초 작성. `guide_extraction` 1단계.
  원천은 **저장소 루트 `README.md` §일상 워크플로 · 설계 문서 §5.2~§5.5** 다.
  **재배포 트리거 5항목의 정본을 이 문서로 정했다** —
  그 목록은 루트 README 와 설계 문서에 **문자 그대로 중복**되어 있었고,
  2026-07-30 자산 개명([ADR-0002](../Decisions/0002_memory_asset_rename.md)<!--r783790280724-->)에서 **양쪽을 다 고쳐야 했다**. 그것이 이 문서가 생긴 이유다.

---

## 용어 요약표 ([WP-17]<!--r615032407641-->)

| 용어 | 쉬운 설명 |
|------|-----------|
| junction | Windows 폴더 링크. 원본을 고치면 **즉시 반영**된다 |
| copy 배포 | 파일을 복사해 두는 방식. 원본을 고쳐도 **재배포해야** 반영된다 |
| 라이브 로딩 | 원본 디렉터리를 그대로 읽는 방식. Claude 가 그렇다 |
| merge-block | 설정 파일에 우리 구간만 마커로 끼워 넣는 방식 |
| transform | 원본을 다른 형식으로 바꿔 배포하는 방식(`agents/*.md` → Codex TOML) |
| stale 배포물 | 원본에서 사라졌는데 배포처에 남아 있는 것. `-Prune` 이 정리한다 |
| SoT | Source of Truth — 원본. 산출물을 직접 고치지 않는다 |
| per-item junction | 폴더 하나마다 따로 만드는 링크. 신규 스킬은 그래서 재배포가 필요하다 |
