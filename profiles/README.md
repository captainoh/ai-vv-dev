---
type: reference
updated: 2026-12-02
status: reviewed
---

# profiles/ — 작업방식 프로필 (cross-harness agent profile)

이 디렉토리는 **배포되지 않는다.**
`install.ps1` 은 `manifest.yaml` 의 `profiles` 규칙을 `map: {}` 로 만나 아무 일도 하지 않고 지나간다.

대신 `install/bootstrap_profile.ps1` 이 **입력으로 읽어** 새 장치에 적용한다.

## 왜 배포가 아니라 부트스트랩인가

`skills/`·`agents/`·`commands/` 는 **파일을 그 자리에 두면 CLI 가 알아서 읽는다** — 그래서 junction·copy 로 배포한다.

반면 여기 있는 것들은 **파일을 둔다고 적용되지 않는다.**

- `settings.patch.json` → 기존 설정과 **병합**해야 한다(덮어쓰면 상대 설정이 사라진다)
- `mcp/servers.yaml` → `claude mcp add` **명령을 실행**해야 한다(`~/.claude.json` 직접 편집 금지 — 장치·계정 고유 값이 섞여 있다)
- `workspace/CLAUDE.template.md` → 작업공간 루트라는 **가변 경로**에, 그것도 **여러 파일**에 놓여야 하고
  각 파일의 사용자 영역(변경이력·부록·CLI 고유 메모)은 건드리지 않아야 한다

즉 **경로 치환·병합·명령 실행**이 필요하므로 별도 적용기가 있다.

## 구성

| 경로 | 흡수한 자산 | 적용 방식 |
|------|-------------|-----------|
| `workspace/CLAUDE.template.md` | 작업 원칙 27개 전문 | `<workspace>/CLAUDE.md` **와** `GEMINI.md` 에 **merge-block 주입** · Codex 용으로 **저장소마다 `AGENTS.md`**(git 밖) |
| `claude/settings.patch.json` | 모델·테마·marketplace 등록 | `~/.claude/settings.json` 에 병합 |
| `claude/settings.local.patch.json` | 출력 스타일 | `<workspace>/.claude/settings.local.json` 에 병합 |
| `mcp/servers.yaml` | MCP 구성 패턴 | `claude mcp add` 로 등록 |
| `memory_policy.md` | 자동 메모리 운영 규칙 | 읽기 전용 규약(적용 동작 없음) |

### 파일 이름이 `CLAUDE.template.md` 인데 `GEMINI.md` 에도 들어간다

역사적 이름이다. 내용은 **CLI 중립**이며 `CLAUDE.md`·`GEMINI.md` 두 파일에 같은 블록으로 주입된다.
**Codex 는 저장소 폴더에서 연 세션이 작업공간 루트를 읽지 않아**, 같은 블록이 작업공간 바로 아래 저장소마다 `AGENTS.md` 에도 들어간다 — 그 파일은 git 에서 뺀다(ADR-0040).
CLI 고유 사항은 템플릿이 아니라 각 파일의 **마커 밖 부록**에 적는다.

두 파일을 한 템플릿에 묶은 이유는 **수동 동기화가 실제로 실패했기 때문**이다 —
2026-07-24 에 `CLAUDE.md` 에 추가된 [WP-21]<!--r476959438020--> 스냅샷 예외가 `GEMINI.md` 에는 반영되지 않은 채 한 달 가까이 갈라져 있었다.

### merge-block 경계

```markdown
<!-- >>> ai_agent_skills profile >>> -->
   작업 원칙 — 부트스트랩이 매번 이 구간만 통째로 교체한다. 직접 고치지 말 것
<!-- <<< ai_agent_skills profile <<< -->

## 변경이력      ← 마커 밖: 사용자 소유
## 부록 A        ← 마커 밖: 사용자 소유
```

마커는 전역 메모리의 `# >>> ai_agent_skills >>>` 와 **일부러 다르다**(관리 대상이 다르므로 혼동 방지).

## 변수

부트스트랩이 치환한다.

| 변수 | 뜻 |
|------|-----|
| `${REPO_ROOT}` | 이 repo 를 clone 한 실제 경로 |
| `${WORKSPACE_ROOT}` | 작업공간 루트(`-WorkspaceRoot` 인자) |

**이 디렉토리의 어떤 파일에도 절대경로를 직접 적지 않는다.**
적는 순간 그 장치에서만 동작하는 프로필이 된다.

## 이식하지 않는 것

**정본은 `documents/SyRS/000_SyRS_ai_agent_skills.md`<!--r689615740742--> §3 (SR-20[SR-20]<!--r974458169538-->~26) 이다.** 여기 옮겨 적지 않는다 — 두 벌이 되면 어긋난다.

요약하면 **권한 목록**(SR-21[SR-21]<!--r726447997241-->) · **자격증명·장치 고유 값**(SR-22[SR-22]<!--r173552441202--> · SR-20[SR-20]<!--r974458169538-->) · **개인 대화 이력과 자동 메모리 *내용***(SR-23[SR-23]<!--r696691495862-->) 이다.
자동 메모리는 *내용*만 제외하고 운영 **규칙**은 `memory_policy.md` 로 넘긴다.

## 관련 문서

| 알고 싶은 것 | 어디 |
|---|---|
| **구조** — 적용 4단계 · 규약 3층 · 마커 2종 · 치환 순서 | `documents/SDD/010_SDD_deploy.md`<!--r993724034032--> **§13** |
| **이 파일들이 어느 단계로 가나**(입력 → 단계 → 출력) | 같은 문서 **§13.2** — 위 「구성」 표와 **축이 다르다**(경로 순 ↔ 단계 순) |
| **요구** — 무엇을 만족해야 하나 · 무엇은 안 하나 | `documents/SyRS/000_SyRS_ai_agent_skills.md`<!--r689615740742--> (SR-08[SR-08]<!--r780487409877-->·09·13~16 · §3) |
| **절차** — 어떻게 실행하나 | `documents/Guide/install.md`<!--r701349874799--> |
| **경위** — 왜 그렇게 정했나 · 무엇이 틀렸었나 | `documents/Works/workspace_profile_portability/` |

---

## 변경이력

- **2026-12-02** — 맨 끝 «그 앞» 줄을 «2026-09-02 앞» 으로 — 변경이력 항목은 날짜로 시작한다(`검사 W17` · 대기열 `Q-548`).

- **2026-09-02** — frontmatter 를 넣었다(`검사 F1`). 이 폴더에 검사 축이 열리면서 규격 대상이 됐다 — 경위는 [profile_shape_exemption](../documents/Works/profile_shape_exemption/walkthrough.md)<!--r551316516259--> 가 갖는다.

- **2026-09-02 앞** — `git log -- profiles/README.md` 가 갖는다.

---

## 📖 용어 요약표 (작업 원칙 [WP-17]<!--r615032407641-->)

| 용어 | 쉬운 설명 |
|---|---|
| 프로필(profile) | 장치를 바꿔도 같은 작업방식이 되게 하는 설정 묶음 |
| 부트스트랩 | 파일을 두는 것만으로는 적용되지 않는 것을 **실제로 적용하는** 절차 |
| 마커 구간(merge-block) | 남의 파일 안에서 이 repo 가 관리하는 범위. 그 밖은 손대지 않는다 |
| 배포 조각 | 다른 파일의 마커 구간에 그대로 끼워지는 본문. frontmatter 를 가질 수 없다 |
