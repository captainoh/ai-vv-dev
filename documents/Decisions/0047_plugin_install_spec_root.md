---
type: decision
id: ADR-0047
updated: 2026-12-01
status: accepted
tag: t585021706765
relates: [SR-249, SR-84, SR-100]
---

# ADR-0047 — plugin 으로만 깐 Claude 세션에서는 skill 자리표를 «그 skill 자리의 두 단계 위» 로도 푼다

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **결정** | skill 글의 자리표 `<ai_agent_skills>` 는 **작업공간의 규격 저장소**로 먼저 풀고, 그것이 없으면 **그 skill 폴더의 두 단계 위**(plugin 으로 깐 규격 사본의 맨 위)로 푼다. skill 글과 hook 은 바꾸지 않는다 |
| **적용 범위** | Claude 에서 GitHub marketplace 로 이 꾸러미를 깐 세션 · 자리표를 쓰는 skill 과 그 부속 파일. Codex · Antigravity 와 설치기로 세운 장치는 범위 밖 — 그대로 작업공간의 규격 저장소로 푼다 |
| **[ADR-0036](0036_link_spec_repo_into_workspace.md)<!--r506130074308--> 과의 관계** | **뒤집지 않는다.** 저쪽의 안 A(작업공간에 링크)는 그대로 서고, 안 B(`${CLAUDE_PLUGIN_ROOT}` 를 skill 표기로)는 **보류 그대로**다 — 이 결정은 skill 글에 새 표기를 넣지 않는다 |
| **성격** | **박제** — 2026-12-01 의 판단이다. 뒤집으려면 §5 의 조건을 먼저 본다 |
| **경위** | [묶음 가 계획서](../Works/plugin_two_line_adoption/work_plan.md)<!--r678997257551-->(물음 1 · 진척 «실측 2차») |
| **작성자** | Claude (AI) — 판정은 사람(«(다)로 바꿈» · 조정자 전달) |

---

## 1. 맥락

- 2026-12-01 공개본이 공개된 뒤, 사람이 «Claude 사용자가 plugin 두 줄로 채택까지» 를 다음 작업으로 정했다(«A 는 다음 작업으로»). 운용은 [OC-0048]<!--r279413549044-->, 요구는 [SR-249]<!--r749307026202--> 다.
- 그 길에는 작업공간에 규격 저장소가 없다. skill 열일곱과 부속 여섯이 스크립트를 `python <ai_agent_skills>/scripts/…` 로 부르는데, 자리표는 «작업공간의 규격 저장소» 로만 풀려 왔다(2026-12-01 읽기).
- 같은 날 이 장치에서 잰 것(계획서 진척 «실측» · «실측 2차»):
  - marketplace 로 깐 사본(설정 폴더 아래 · 작업공간 밖)에 `scripts/` · 규격 폴더 · 사전이 다 든다.
  - 세션 시작 hook 은 그 사본 자리에서 돌고, 출력이 모델 맥락에 실린다.
  - Claude 는 skill 을 부를 때 본문 앞에 «Base directory for this skill: <그 skill 폴더>» 한 줄을 붙인다. 본문의 `${CLAUDE_PLUGIN_ROOT}` · `${CLAUDE_SKILL_DIR}` 도 절대경로로 풀린다(시험용 plugin 으로 쟀다).

## 2. 결정

1. **풀이를 하나 더한다** — 자리표 `<ai_agent_skills>` 는 작업공간의 규격 저장소로 먼저 푼다. 없으면 그 skill 의 «Base directory» 두 단계 위로 푼다.
2. **작업공간 쪽이 먼저다** — 둘 다 있으면 작업공간의 규격 저장소를 쓴다([SR-249]<!--r749307026202--> 의 «그쪽이 먼저다»).
3. **skill 글은 그대로** — 새 표기를 넣지 않는다. 풀이의 뜻은 skill 범위 설계와 `skills/README.md` 한 줄이 갖는다.
4. **hook 은 보조로만 남긴다** — 세션 시작 hook 이 사본 자리를 알리는 길(계획 물음 1 (가))은 시험 회차에서 marketplace 사본의 «Base directory» 줄이 서지 않을 때만 더한다.

## 3. 버린 대안

| 안 | 무엇 | 왜 버렸나 |
|---|---|---|
| (가) 주로 | 세션 시작 hook 이 «`<ai_agent_skills>` = 사본 자리» 한 줄을 맥락에 싣는다 | 서기는 선다(실측). 그러나 그 hook 은 문서 체계 표지가 없는 폴더에서 말하지 않는다 — 아직 채택하지 않은 저장소가 바로 그 자리라 문턱을 옮겨야 한다. hook · python · 시험 · 알림 사전을 함께 고친다. **보조로만 남겼다** |
| (나) | skill 글에 `${CLAUDE_PLUGIN_ROOT}` 를 쓴다 | [ADR-0036](0036_link_spec_repo_into_workspace.md)<!--r506130074308--> 안 B 를 뒤집는다. Codex · Antigravity 에는 글자 그대로 보여 두 표기를 나란히 적어야 하고, skill 열일곱 · 부속 여섯을 고친다 |
| 요구 [SR-84]<!--r447547107633--> 를 넓힌다 | «작업공간에 있거나 plugin 으로 깔렸다» | 「포함」이 두 뜻이 된다 — 새 요구 [SR-249]<!--r749307026202--> 로 갈랐다(계획 물음 2) |

## 4. 결과

- 두 줄로 깐 Claude 세션에서 skill 이 사본의 스크립트를 부를 길이 선다 — hook 에 기대지 않는다.
- 대가: 그 «Base directory» 줄은 Claude 의 동작이라 Claude 가 바꾸면 사라질 수 있다. 시험 항목이 그것을 지킨다.
- 대가: 자리표의 풀이가 둘이 되어, 읽는 AI 가 «작업공간 쪽 먼저» 를 알아야 한다 — 그 문장은 skill 범위 설계가 갖는다.

## 5. 뒤집는 조건

- Claude 가 skill 본문 앞의 «Base directory» 줄을 그만 붙인다 — 그때 보조 (가)를 주로 올리거나 이 결정을 다시 연다.
- Codex · Antigravity 가 marketplace 로 까는 사본과 skill 본문 치환을 연다 — [ADR-0036](0036_link_spec_repo_into_workspace.md)<!--r506130074308--> 의 안 B 와 함께 다시 본다.

## 변경이력

- **2026-12-01** — 작성 — 사람 «(다)로 바꿈»(조정자 전달) · 계획 물음 1 · 2(Claude Opus 5.5).

## 용어 요약표

| 용어 | 쉬운 설명 |
|---|---|
| 자리표 `<ai_agent_skills>` | skill 글이 스크립트를 부를 때 쓰는 빈칸 — AI 가 규격 저장소 경로로 바꿔 친다 |
| plugin 으로 깐 규격 사본 | GitHub marketplace 로 깔 때 Claude 가 설정 폴더 아래 두는 저장소 복사본 — 작업공간 밖이다 |
| «Base directory» 줄 | Claude 가 skill 을 부를 때 본문 앞에 붙이는 «이 skill 의 폴더» 한 줄 |
| 두 줄 채택 | `/plugin marketplace add` 와 `/plugin install` 두 줄로 이 체계를 쓰기 시작하는 길 |
