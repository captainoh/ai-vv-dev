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
| `workspace/CLAUDE.template.md` | 작업 원칙 27개 전문 | `<workspace>/CLAUDE.md` **와** `GEMINI.md` 에 **merge-block 주입** |
| `claude/settings.patch.json` | 모델·테마·marketplace 등록 | `~/.claude/settings.json` 에 병합 |
| `claude/settings.local.patch.json` | 출력 스타일 | `<workspace>/.claude/settings.local.json` 에 병합 |
| `mcp/servers.yaml` | MCP 구성 패턴 | `claude mcp add` 로 등록 |
| `memory_policy.md` | 자동 메모리 운영 규칙 | 읽기 전용 규약(적용 동작 없음) |

### 파일 이름이 `CLAUDE.template.md` 인데 `GEMINI.md` 에도 들어간다

역사적 이름이다. 내용은 **CLI 중립**이며 `CLAUDE.md`·`GEMINI.md` 두 파일에 같은 블록으로 주입된다.
CLI 고유 사항은 템플릿이 아니라 각 파일의 **마커 밖 부록**에 적는다.

두 파일을 한 템플릿에 묶은 이유는 **수동 동기화가 실제로 실패했기 때문**이다 —
2026-07-24 에 `CLAUDE.md` 에 추가된 `[21]` 스냅샷 예외가 `GEMINI.md` 에는 반영되지 않은 채 한 달 가까이 갈라져 있었다.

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

- **권한 목록(`permissions.allow`)** — 실험 과정에서 쌓인 일회성 명령이 섞여 있어, 넘기면 상대 장치에서 확인 없이 실행된다. 각자 `/fewer-permission-prompts` 로 축적한다.
- **자격증명·계정·장치 고유 값** — `.credentials.json`, `machineID`, `userID`, `oauthAccount`.
- **개인 대화 이력과 자동 메모리 *내용*** — 운영 **규칙**만 `memory_policy.md` 로 넘긴다.

## 관련 문서

- 설계·근거: `documents/portability_analysis/workspace_profile_portability/implementation_plan.md`
