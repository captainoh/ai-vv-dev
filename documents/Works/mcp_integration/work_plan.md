---
type: work_plan
updated: 2026-08-04
status: closed
tag: t324274611038
---

> [!IMPORTANT]
> **결정: 편입하지 않는다 (2026-08-04 · 사용자).** 아래 검토안의 권고(「선언 편입」)를
> **채택하지 않았다.** 본문은 **그때의 검토**이므로 고치지 않는다 — 결론만 여기 적는다.
>
> | 무엇 | 정한 것 |
> |---|---|
> | Claude | **현행 유지** — `profiles/mcp/servers.yaml` + 부트스트랩이 `claude mcp add` 로 등록 |
> | Codex · Antigravity | **편입하지 않는다** — 사용자가 직접 설치 |
> | 대신 제공하는 것 | **어느 서버를 어느 CLI 에 넣는지 목록** → [Guide/install](../../Guide/install.md)<!--r701349874799--> §4.2 |
>
> **근거** — 세 CLI 의 등록 메커니즘이 서로 달라(§1 표) 배포기가 **CLI 별 분기**를 갖게 되고,
> 그 분기가 곧 [SR-20]<!--r974458169538--> 이 막은 **「설정 파일 동기화」로 되돌아간다.**
> §2 가 적은 「현 범위와의 충돌」이 해소되지 않는다는 판단이다.
>
> `boundary` 로 등재했다 → [SyRS](../../SyRS/000_SyRS_ai_agent_skills.md)<!--r689615740742--> **SR-29**[SR-29]<!--r499982228672-->.

# 설계 검토: MCP 서버 설치/관리를 ai_agent_skills에 편입할 것인가

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **진척** | [work_task.md](work_task.md)<!--r289359624703--> — 어디까지 했나 |
| **성격** | **박제** — 2026-08-04 의 사실이다. 고치지 않는다(작업 원칙 [WP-21]<!--r476959438020-->) |

- **작성일**: 2026-06-18
- **작성자**: Claude Code (Opus 4.8)
- **상태**: 설계 검토(제안) — 구현 착수 전, 의사결정 대기
- **대상**: `manifest.yaml`, `install/install.ps1`, `local.config.yaml`, README §범위 밖
- **선행 맥락**: Obsidian MCP를 3개 CLI(Claude Code·Codex·Antigravity)에 **각기 다른 메커니즘으로 수동 설치**한 경험(`Dev_Wiki/documents/obsidian_mcp_install/obsidian_ai_mcp_guide.md`).

> **상위**: **없다.** 이 검토는 `System_Design` 을 이행하지도 `SyRS` 요구를 만족시키지도 않는다 —
> **범위 자체를 정하는 판단**이며, 결론이 나면 그때 `SyRS` §3(`boundary`)이 바뀐다([체계 §5.9]<!--r333758366061--> · v7.10).
> (2026-07-31 검사 L2 로 표기 누락이 드러나 보충했다.)

---

## 0. 결론 요약

**"MCP 서버 *선언(declaration)*은 편입 권장, 경로·비밀 등 장치 종속 값은 분리"가 정답.** 단, 현재 명시된 "범위 밖"(설정 파일 동기화 제외)과 충돌하므로 **조건부 채택**이며, 비밀 비커밋·플레이스홀더 치환을 전제로 한다.

---

## 1. 배경 — 왜 이 논의가 나왔나

`obsidian-mcp`를 동일 볼트로 3개 CLI에 붙이는 데 **서로 다른 3가지 방식**이 필요했다:

| CLI | 설치 방식 | 설정 위치 |
|---|---|---|
| Claude Code | `claude mcp add -s user -- npx -y obsidian-mcp "<vault>"` | `~/.claude.json` `mcpServers` |
| Codex | `codex mcp add obsidian -- npx -y obsidian-mcp "<vault>"` | `~/.codex/config.toml` `[mcp_servers.obsidian]` |
| Antigravity | `~/.gemini/config/mcp_config.json` 수기 작성 | 동 파일 `mcpServers` |

→ 이는 ai_agent_skills가 존재하는 이유인 **중복·드리프트·멀티마스터** 문제와 동형(同形)이다. "본인 소유 크로스-CLI 자산을 단일 SoT에서 일관 배포"라는 목표에 MCP 서버 정의가 자연스럽게 들어맞는다.

---

## 2. 현 범위와의 충돌

README·설계 §2.5/§9는 다음을 **명시적 범위 밖**으로 둔다:
- "설정 파일(`settings.json` ↔ `config.toml`) 동기화" — 문법·의미 변환 위험 + 장치 고유성 때문.
- "자격증명(`auth.json` 등)" — `.gitignore` 영구 제외.

**MCP 설정은 바로 그 `~/.claude.json`·`config.toml`의 부분집합**이며, 다수 MCP가 API 키·포트·절대경로를 동반한다. 즉 현 원칙과 정면으로 부딪힌다.

---

## 3. 편입 찬반

### 찬성 (Why yes)
1. **문제 형태 동일** — 위 §1의 3중 수동 설치 = 프로젝트가 푸는 드리프트 문제 그 자체.
2. **MCP 서버 = 스킬과 같은 본인 소유 크로스-CLI 자산** — 단일 SoT·git 버전관리·타입형 manifest 배포에 적합.
3. **기존 구조 재사용** — memory의 `merge-block`처럼 "관리 블록/키만 주입"하는 멱등 병합을 MCP에도 적용 가능.

### 반대/주의 (Why caution)
1. **명시적 범위 밖과 충돌**(§2).
2. **장치 종속 값 + 비밀** — 예: `C:/Users/.../Obsidian Vault`는 하드코딩 절대경로(이식성 1순위 규칙 위반), API 키/토큰은 자격증명 원칙 위반 → **그대로 커밋 불가**.
3. **포맷 3종 이질성**(JSON top-level `mcpServers` / TOML `[mcp_servers.*]` / 별도 JSON 파일) + 일부 MCP는 **원격·인증형**(예: claude.ai M365)이라 비이식.

---

## 4. 권장 설계 (조건부 채택안)

**"무엇을(서버 정의)"과 "장치값(경로·키)"을 분리**하면 충돌이 해소된다 — 프로젝트가 이미 가진 `local.config.yaml`(gitignored, 장치별 오버라이드, 개선 2.6) 패턴을 그대로 활용한다.

- **repo(커밋)**: MCP 서버 *템플릿* 선언 — `name`, `command`, `args`(플레이스홀더 `${OBSIDIAN_VAULT}`), 배포 대상 CLI 목록.
- **`local.config.yaml`(gitignored)**: `OBSIDIAN_VAULT=...`, API 키 등 장치/비밀 값.
- **install.ps1 신규 `mcp` 핸들러**: 템플릿 + 로컬값 치환 → 3개 CLI 포맷으로 **멱등 병합**(관리 마커/관리 키만 갱신, 사용자 수기 서버 보존). `-Prune`로 stale 제거, `-Validate`로 등록·연결 점검.
- **비밀 비커밋 강제**(env 참조만). 원격·인증형 MCP는 제외(자체 인증 위임).

### manifest 스케치(예시)
```yaml
mcp_servers:
  - name: obsidian
    command: npx
    args: ["-y", "obsidian-mcp", "${OBSIDIAN_VAULT}"]   # 값은 local.config 에서 주입
    deploy: [claude, codex, gemini]
rules:
  - id: mcp
    src: mcp_servers
    mode: mcp            # 신규 핸들러: CLI별 포맷으로 멱등 병합
    map:
      claude: "~/.claude.json"                          # mcpServers 키 병합
      codex:  "~/.codex/config.toml"                    # [mcp_servers.<name>] 병합
      gemini: "~/.gemini/config/mcp_config.json"        # mcpServers 키 병합
```

이는 §2.5 "범위 밖"을 폐기하는 게 아니라, **"설정 파일 *전체* 동기화는 여전히 제외하되, 본인 소유 MCP 서버 *선언*만 한정 편입"** 으로 **정밀화**하는 것이다.

---

## 5. 대안 (경량)

풀 자동 동기화가 과하면, **스크립트형 설치 헬퍼**만 추가한다(예: `install/add_mcp.ps1` 또는 commands 스킬). "큐레이트된 MCP 셋을 3개 CLI에 일괄 등록"하되 **상태는 동기화하지 않는** 방식. 이번 obsidian 설치를 1줄 명령으로 재현하는 수준 → 빠르고 비밀 노출 위험 낮음, 대신 드리프트 방지 효과는 약함.

---

## 6. 권고 요약

| 항목 | 권고 |
|---|---|
| MCP 서버 *선언*(name/command/args 템플릿) | **편입 권장** |
| 경로·API 키·포트 등 장치/비밀 값 | **분리**(`local.config.yaml`/env, 커밋 금지) |
| 원격·인증형 MCP(M365 등) | **제외**(자체 인증 위임) |
| 구현 형태 | install.ps1 `mode: mcp` 핸들러 + `-Validate` 연결점검, 또는 경량 `add_mcp` 헬퍼 |
| 문서 | 설계 §2.5/§9 "범위 밖"을 "MCP 선언만 한정 편입"으로 정밀화 |

---

## 7. 미결 / 후속

- `mcp` 핸들러의 멱등 병합 시 **사용자 수기 MCP 서버 보존** 전략(관리 키 마커링) 상세 설계.
- Codex `Auth: Unsupported`·Claude 원격 MCP 인증형 등 **인증 모델 차이**의 배포 범위 한정 기준.
- `-Validate`에서 "등록"과 "연결 성공"을 구분 점검(파트: `claude mcp list`는 연결까지, `codex mcp list`는 enabled까지만).
- 동시사용 충돌분석(`multi_cli_concurrent_conflict_analysis.md`)과의 정합 — MCP도 세션 시작 시 로드되므로 동일한 "재시작 필요" 주의 적용.

## 변경이력

- **2026-09-11** — 변경이력 구역을 뒤늦게 열었다(소급 · `v8.210`).

## 용어 요약표

| 용어 | 쉬운 설명 |
|---|---|
| MCP | Model Context Protocol — AI CLI 가 바깥 도구를 부르는 규약 |
| `mcpServers` | MCP 서버 목록을 담는 설정 열쇠 |
| `local.config.yaml` | **그 장치에서만** 통하는 설정. 저장소에 커밋하지 않는다 |
| 선언 편입 | 설정을 `manifest.yaml` 의 선언으로 옮겨 배포기가 다루게 하는 것 |
