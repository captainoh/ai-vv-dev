---
type: work_task
updated: 2026-10-29
status: draft
tag: t917204758454
---

# 진척 — 새 public 저장소로 공개한다

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **현재 단계** | 19. 공개 전 검증 — 0~7 끝 · 스테이징 `80cf7ec5`(2026-10-28 · 비공개) |
| **다음 작업** | 차례 20 공개 전환 — 2026-10-28 에 물었고 사용자가 «아직 하지 않는다» 로 보류 · tag 이름은 `v8.263`(결정 23) — 그 뒤 판이 `v8.264` 로 올라 전환 때 다시 묻는다 · 등급 A 라 Mac 회차가 먼저다(`32a65b80`) |
| **차단 요소** | 사용자 결정 — 공개 전환 시점 |

---

## 단계

| # | 단계 | 상태 |
|:-:|---|---|
| 1 | 앞 문서화 — 계획 · 진척 · 결과 보고 골격 · `Project_Task` 「진행 중」 | 끝 (2026-10-24) |
| 2 | 결정 받기 | 끝 (2026-10-24 · 권고안 · 결정 11 은 차례 17 전에 · 결정 13 ~ 21 은 2026-10-25 ~ 10-26) |
| 3 | 사전 실험 — `filter-repo` 결정성 · 비밀값 전용 검사 · `Works` 표본 검토 | 끝 (2026-10-24) — 아래 «사전 실험 기록» |
| 4 | 운용(`OCD`) → 검토 | 끝 (2026-10-24 · 승인 · `1cdfdb81`) |
| 5 | 요구(`SyRS`) → 검토 | 끝 (2026-10-25 · 승인 · `c0ab16c9`) |
| 6 | 설계(`SDD`) → 검토 | 끝 (2026-10-26 · 승인 · `1acb24cb`) — 가린 문서의 자리는 비밀 등급 체계에 미뤘다 |
| 7 | 운용(`OCD`) — 비밀 등급 → 검토 | 끝 (2026-10-26 · 승인 · `8f1580c0`) — `OC-0039` 신설 · `OC-0037` 흐름 2 · 5 · 6 |
| 8 | 요구(`SyRS`) — 비밀 등급 → 검토 | 끝 (2026-10-26 · 승인 · `77e8a1a7`) — `SR-148` ~ `SR-160` |
| 9 | 설계(`SDD`) — 비밀 등급 → 검토 | 끝 (2026-10-26 · 승인 · `4cdb76f5`) — 설계 항목 일곱 · `DD-TM-07` 고침 |
| 10 | Phase C 시험 먼저 | 끝 (2026-10-26) — 병기 관문 실패를 확인했다 · 본문 언어 관문은 처음부터 통과 |
| 11 | Phase B · C — 규약 · 공용 함수 | 끝 (2026-10-26 · 승인 · `728b4e14`) — [doc_checker Phase 258](../../Implementation/rule_monitoring/doc_checker/feature_task/phase_258.md)<!--r253584296774--> |
| 12 | Phase D — 본문 언어 · 번역 skill | 끝 (2026-10-26 · 승인 · `018ad0fc`) — [doc_procedure Phase 223](../../Implementation/skills/doc_procedure/feature_task/phase_223.md)<!--r937692599598--> |
| 13 | 판 올림 `v8.261` — 병기 · 본문 언어 | 끝 (2026-10-26 · 승인 · `09a410eb`) — [변경로그](../../documentation_system/Changelog/change_log_2026-10-26_v8.261_gloss_body_language.md)<!--r416029817288--> |
| 14 | Phase F — 비밀 등급(시험 먼저) | 끝 (2026-10-26 · 설계 고침 승인 · `76707386`) — [doc_checker Phase 259](../../Implementation/rule_monitoring/doc_checker/feature_task/phase_259.md)<!--r484349260259--> · [gen_tags Phase 52](../../Implementation/tag_tool/gen_tags/feature_task/phase_52.md)<!--r154996222036--> |
| 15 | 판 올림 — 비밀 등급 판 | 끝 (2026-10-26 · 승인 · `4a4e6ff7`) — [변경로그](../../documentation_system/Changelog/change_log_2026-10-26_v8.262_secret_grades.md)<!--r178745826855--> |
| 16 | 사업 문서 셋과 부록 A 를 `level_2` 로 옮긴다 | 끝 (2026-10-27 · 승인) — 판은 올리지 않는다(아래 변경이력 2026-10-26 3차) |
| 17 | Phase E — 내보내기 도구 · `LICENSE` · `README` | 끝 (2026-10-27 · Phase 1 ~ 5) — [public_export 계획서](../../Implementation/deploy/public_export/feature_plan.md)<!--r842516628623--> · Phase 6(`--verify`)은 차례 18 뒤 · 결정 11 이행은 아래 절 |
| 18 | 비공개 스테이징 — `ai-vv-dev` 를 비공개로 만들고 push | 끝 (2026-10-27 · 저장소는 사용자가 만들었다 · 관문 여섯 통과 · `main` `83d0160a` · 커밋 1,341 = 대응표 행 · 원격은 비공개) |
| 19 | 공개 전 검증 — 깨끗한 환경 두 겹(V8 ~ V13 · V15) | 아직 |
| 20 | 공개 전환 — 그 자리에서 다시 묻는다 | 아직 |
| 21 | 따르는 저장소 판 따라가기 | 아직 |
| 22 | 마감 | 아직 |

## 결정 11 이행 — plugin 이름 `ai-vv-dev` (2026-10-27 · 계획)

**셈의 근거**: `grep -rIn "ai-agent-skills" --exclude-dir=.git .` — 2026-10-27 에 37개 파일 · 66곳이었다. 다시 셀 때는 이 명령을 다시 돈다.

| 갈래 | 자리 | 어떻게 |
|---|---|---|
| plugin 선언 | `.claude-plugin/plugin.json` · `.claude-plugin/marketplace.json`(이름 둘) | 바꾼다 — 설치 열쇠가 `ai-vv-dev@ai-vv-dev` 가 되고 skill 앞머리가 `ai-vv-dev:` 가 된다 |
| skill 앞머리를 읽는 코드 | `hooks/session_close_notice.py` 의 `SKILL_MARK` · 시험 둘(`tests/helpers.py` · `tests/test_hook_h7.py`) | 바꾼다 — 안 바꾸면 `hook H7` 이 `doc-place` 호출을 못 알아본다 |
| 안내 문구 | `install/` 넷 · `skills/doc-adopt/SKILL.md` | 바꾼다 — 설치 명령이다 |
| 전역 설정 패치 | `profiles/claude/settings.patch.json` 의 `extraKnownMarketplaces` 열쇠 | 바꾼다 — 🔴 부트스트랩은 «병합» 이라 장치의 옛 열쇠가 남는다. 옛 열쇠를 걷는 길을 함께 정한다 |
| 살아 있는 문서 | `Guide/` 넷 · `Reference/` 둘 · `SDD/020_SDD_rule_monitoring/033_hook_code.md` 한 줄 | 바꾼다 — `SDD` 는 사슬 문서라 검토를 받는다 |
| Antigravity 어댑터 | `adapters/claude_hooks_to_antigravity/handler.ps1` 의 `HOOK_NAME` · 그 시험 | **그대로 둔다** — 이름이 아니라 설치된 hook 묶음의 식별자다. 바꾸면 옛 묶음이 남아 hook 이 두 번 돈다(계획서 4.1 의 병합 구역 표지와 같은 판단) |
| 박제 · 옛 이력 | `Analysis/` · `Works/` · `session_handoff/done/` · 변경이력 | **괄호로 덧붙인다** — `ai-agent-skills`(현 `ai-vv-dev`) · 본문은 그때의 사실로 둔다(사용자 결정 · 2026-10-27) |
| 장치마다 | 이 장치 · Mac mini | 사람이 한다 — 옛 plugin 을 지우고 새 이름으로 다시 설치한다 · 전역 설정의 옛 열쇠 `extraKnownMarketplaces."ai-agent-skills"` 는 **손으로 지운다**(사용자 결정 · 2026-10-27 — 부트스트랩에 한 번 쓰고 남는 코드를 넣지 않는다) |

- **시점: Phase 5 직전**(사용자 결정 · 2026-10-27) — Phase 1 ~ 4 는 이름과 무관하고, plugin 을 다시 설치하는 끊김을 한 번으로 모은다.

**이행(2026-10-27 · Phase 4 를 닫은 뒤)**
- [x] 코드 · 설정 · 시험 13곳 — 선언 셋 · `SKILL_MARK` · 설치 안내 넷 · `doc-adopt` · 설정 패치 · 시험 셋.
- [x] 살아 있는 문서 — `Guide/` 넷 · `Reference/` 둘(날짜 붙은 옛 기록 줄 둘은 «(현 …)») · 설계 `033` 한 줄(검토) · 각 변경이력 한 줄.
- [x] 박제 — `Analysis` 하나 · 설계 변경이력 셋 · `Works` 셋 — 옛 이름 뒤에 «(현 `ai-vv-dev`)», 코드 블록 안은 주석으로.
- 남긴 것(plugin 이름이 아니다): Antigravity hook 묶음 식별자와 그 시험 · 옛 재개 문서 파일 이름의 `ai-agent-skills_…` · 옛 분석의 저장소 폴더 이름 · 이 결정을 말하는 기록.
  다시 셀 때: `git grep -n "ai-agent-skills" -- . ':!documents/Tag.md' ':!documents/documentation_system/Tag.md' | grep -v "(현 \|현 ai-vv-dev"`
- 판을 올리지 않는다 — plugin 이름은 체계 규격이 아니다. 따르는 저장소 다섯과 작업공간 지침에 옛 이름이 0건이었다(2026-10-27 `git grep`).
- 커밋: `a516802d`(설계 `033` 한 줄은 검토 · 승인 · 표면 검토 지적 0).
- [x] Mac mini — 다시 설치 끝(2026-10-27 · 그 세션이 그쪽 사용자의 직접 승인을 받고 진행 · user 범위).
  `git pull --ff-only`(71커밋) → 설정 백업 → `claude plugin uninstall` → `claude plugin marketplace remove` → `marketplace add` → `install ai-vv-dev@ai-vv-dev` → 새 세션에서 `ai-vv-dev:pilot-hello` 가 불렸다.
  - **알게 된 것**: `claude plugin marketplace remove` 가 전역 설정의 옛 열쇠(`extraKnownMarketplaces` · `enabledPlugins`)까지 함께 지운다 — 손으로 지울 것이 없었다.
- [x] 이 장치 — 다시 설치 끝(2026-10-27 · 사용자 · 작업공간 폴더에서 project 범위). **작업공간 설정(project 범위)** 에서 켜 두었었다(Mac 은 user 범위) — 저장소가 바뀐 뒤 새 세션에서는 «마켓플레이스에서 plugin 을 못 찾음» 으로 불러오기가 실패했다.
  설정 백업(전역 · 작업공간) → `marketplace remove ai-agent-skills`(옛 plugin 도 함께 지움) → `marketplace add` → `install ai-vv-dev@ai-vv-dev --scope project` → `plugin list` 에 enabled · 두 설정 파일에 옛 이름 0줄.
  - `uninstall ai-agent-skills@ai-agent-skills --scope project` 는 «그 범위에 설치돼 있지 않다» 로 실패했다 — 켜 둔 자리(작업공간 `enabledPlugins`)와 설치 기록의 범위가 달랐다. 이어진 `marketplace remove` 가 옛 plugin 까지 지워 결과는 같다.
- **결정 11 이행을 닫는다** — 두 장치 모두 새 이름이다. 이 세션처럼 이름을 바꾸기 전에 뜬 세션은 `/reload-plugins` 나 새 세션으로 새 이름을 읽는다.

## 새 clone 어긋남 — 차례 19 전 정비 (2026-10-27)

**재현**: 저장소를 형제 저장소가 없는 임시 폴더에 `git clone --no-local` 하고 `check_all` 을 돌렸다(`ce0dc4fa`).
git 밖 파일(장치 설정 · 밖 이름 캐시 · 시험 캐시)과 형제 저장소가 없는 자리 — 공개본을 받은 사람의 자리다.
넷으로 알던 것이 다섯이었다 — 5 는 이번 재현에서 처음 보였다.

| # | 증상 | 원인 | 고침 · 자리 |
|:-:|---|---|---|
| 1 | 사전 `Tag.md` 의 한 행이 깨진 링크 · 10단계 «사전이 실물과 어긋난다» | `gen_tags.py` 가 사전 `Tag.md` 는 건너뛰지만 git 밖 캐시 `Tag_external.md` 는 문서로 세어 그 파일 닻을 사전에 올린다 | 캐시도 건너뛴다 — `gen_tags` Phase 53 |
| 2 | 깨진 링크 6 | 완료 기록 · 체계 `042` 본문의 형제 저장소 상대 링크 | 그 저장소의 GitHub 주소로 — 글로 바꾸면 완료 기록이 «한 줄 + 링크» 를 잃는다(`검사 W8` 이 1 → 8) |
| 3 | 신선도 MISSING | `Guide/install.md` 근거에 git 밖 `local.config.yaml` | 근거를 커밋되는 견본 `local.config.example.yaml` 로 |
| 4 | `검사 D35` 가 경고 기준선을 늘려 3단계 실패 | `.surface_check.json` 은 장치 설정(실행 파일 절대 경로)이라 git 밖이 맞다 — 새 clone 이면 어느 장치든 «빠졌다» | 알리되 경고 기준선에서 뺀다(사용자 결정) — `doc_checker` Phase 260 · 설계 `SDD_RM §5.5` 검토 |
| 5 | 문서 2건 STALE(근거 `tests/`) | 폴더 해시가 git 밖 `tests/.pytest_cache/` 를 센다(`__pycache__` 만 뺐다) | git 이 무시하는 파일은 뺀다(사용자 결정) — `relation_checkers` Phase 229 |

- 4 는 요구 [SR-76]<!--r571424791715--> 와 부딪히지 않는다 — 요구는 «알린다» 이고, 기준선은 «늘었나» 판정이다.
- 폴더 근거 다섯 중 git 밖 파일을 가진 것은 `tests/` 하나다(`__pycache__` 제외 · 2026-10-27) — 5 를 고쳐 다시 판정할 쌍은 둘이다.

**이행**
- [x] 2 — 여섯 곳(`5` 파일). 형제 저장소의 `main` 에 대상 파일 다섯이 있는 것을 확인했다.
  - 판을 올리지 않는다 — 체계 `042` 는 경위 링크의 주소만 바뀌었다. 규칙도 따르는 저장소가 읽는 자리도 그대로다.
- [x] 3 — 근거를 바꾸고 기준선 항목을 다시 지었다(옛 `local.config.yaml` 항목이 빠졌다).
- [x] 1 · 5 · 4 — 시험 먼저(고치기 전 실패를 봤다) — [gen_tags Phase 53](../../Implementation/tag_tool/gen_tags/feature_task/phase_53.md)<!--r337023093334--> · [relation_checkers Phase 229](../../Implementation/rule_monitoring/relation_checkers/feature_task/phase_229.md)<!--r125530521358--> · [doc_checker Phase 260](../../Implementation/rule_monitoring/doc_checker/feature_task/phase_260.md)<!--r172301595576-->.
  설계 넷(`SDD_tag_tool §11.7` · `SDD_RM §4` · `§5.2` · `§5.5` · `§13.3.1`)은 검토 · 승인을 받았다(2026-10-27 · 표면 검토 지적 0 — 한 파일은 시간 초과라 다시 돌렸다).
  - 코드가 바뀌어 STALE 42쌍이 떴다 — 바뀐 동작을 말하는 문서는 이번에 고친 설계 · 안내뿐이었다. 나머지는 «몫 아님» 으로 쌍마다 찍었다.
- [x] 새 clone 에서 다시 재현 — 미커밋 변경 35 파일을 얹어 `check_all` **exit 0 · 전 단계 통과** · 경고 늘지 않음 · D35 알림은 그대로(«새 clone 이면 정상이다» 덧붙음).
  - 시험은 새 clone 에서 2209 통과 · 7 건너뜀(작업 저장소 2214 · 2) — 다섯이 더 건너뛴다. 무엇이 왜인지는 공개 전 검증 V9 에서 본다.
- [x] 판 올림 — **`v8.263`** 으로 올린다(검사가 새로 울 수 있다 — 폴더 근거 STALE · 사전 행 · D35 셈). 규격 조각 셋(`050` · `051` · `052`) · 용어집 한 행 · 변경로그 · 이행표 칸.

## 차례 19 — 공개 전 검증 (2026-10-27 ~)

**릴리스 등급**(사용자 결정 · 2026-10-27): 운영체제 갈림길 코드가 바뀐 릴리스(A)는 Mac 회차를 거친 뒤 보내고, 문서 · 사이트 내용만 바뀐 릴리스(B)는 Windows 에서만 검증하고 보낸다.
첫 공개는 모든 것이 처음이라 A 다. 경위와 등급표는 계획서 결정 22 가 갖는다.

| # | 무엇 | 장소 | 상태 |
|:-:|---|---|---|
| 0 | 결정 기록 — ADR · 계획서 결정 22 · 내보내기 안내의 «등급 판정» · 설계 `SDD_deploy §14.7` | 작업 저장소 | 끝 — 설계는 검토 · 승인(표면 검토 지적 0) |
| 1 | 찾은 결함 — 설치 안내에 `PyYAML` · `pytest` · 알려진 한계에 «hook 의 `python` 명령» | Windows | 끝 |
| 2 | `0.public_workspace` + clone · 빈 가상환경으로 `check_all` · 전체 시험(V8 · V9) | Windows | 끝 — 아래 |
| 3 | 격리 폴더 설치 · 적용 · `-Validate` — public_export Phase 6 `--verify`(V10) | Windows | 끝 — [Phase 6](../../Implementation/deploy/public_export/feature_task/phase_06.md)<!--r855373535219--> · 설계 한 줄 검토 · 승인 |
| 4 | 빈 Claude 설정 세션 — plugin → 새 project 채택 → `doc-work` → 커밋(V11 · V12 · V13) | Windows | 끝(V11 · V12) — 아래 · V13 은 선택 |
| 5 | 사이트 Q-5 로컬 — `--source` 를 clone 으로 | Windows | 끝 — 아래 · 클라우드 배포는 차례 20 뒤 |
| 6 | Mac 회차 — 갈림길 넷 · GitHub 원본 plugin · zsh 안내 · Mac 기본 `python3` 로 시험 | Mac mini | 끝(2026-10-28) — 1차 실패 셋을 고쳐 2차 통과 · 아래 |
| 7 | 고칠 것 → Windows 에서 고쳐 다시 내보내고, 그 항목만 다시 잰다 | 둘 다 | 끝 — 4 의 지적 아홉 · 재측정 둘 · Mac 회차 1차의 실패 셋(2026-10-28) · 아래 |

- 1 — 이 장치에는 `PyYAML` · `pytest` 가 전역으로 깔려 있어 새 clone 검사에서도 안 보였다. 빈 가상환경이면 `check_all` 1단계가 «PyYAML 이 필요합니다» 로 멈춘다(`check_change_contract.py:48`).
  - 고친 안내를 스테이징에 다시 보냈다 — 관문 여섯 통과 · `83d0160a` 위에 이어 `8ca6ba40` · 커밋 1,343 · 공개 전 검토 새 후보 0.
- 2 — `<data>\0.public_workspace\ai-vv-dev`(스테이징 `8ca6ba40` 의 clone) · 빈 가상환경(Python 3.13.5).
  - 깔기 전: `check_all` 1단계 «PyYAML 이 필요합니다»(exit 2) · 3단계 실패 — 결함이 그대로 재현됐다.
  - 안내대로 `pyyaml` · `pytest` 만 깐 뒤: `check_all` **exit 0** · 전체 시험 **2185 통과** · 31 건너뜀 · 1 xfailed.
  - 건너뜀 31 의 사유: 정리 도구(`git-filter-repo`)가 없다 25 — 내는 사람만 쓴다 · 아직 배포 · 적용 전이다 5 — 3 이 그 자리다 · 이름 고정 시험 1 — 작업 저장소에서도 건너뛴다.
  - `check_all` 은 하위 단계를 `sys.executable` 로 부른다 — 가상환경 밖 Python 이 끼지 않는다.
- 3 — `--verify` 를 만들어 스테이징 `8ca6ba40` 으로 돌렸다: 가짜 홈에서 설치 · 확인 · 적용 · 확인 · 빈 가상환경 패키지 · `check_all` · 전체 시험(2190 통과) · 실제 홈 10곳 그대로 — 여덟 관문 통과(V10).
  - 첫 실행이 드러낸 둘 — 설치 안내의 «최초 1회 견본 복사» 를 안 밟아 Codex 가 빠졌다 · pwsh 로그의 한글이 깨졌다. 둘 다 고쳐 다시 돌렸다.
  - 공개 뒤에는 원격이 곧 공개본이라 `--source` 로 «보내기 전 사본» 을 잰다 — 설계 `SDD_deploy §14.7` 에 한 줄(검토 · 승인).
- 4(진행 중) — 빈 Claude 설정(`CLAUDE_CONFIG_DIR`)의 세션에서 plugin 이 깔렸다 — skill 20 · agent 8 · hook 6. 격리는 `claude plugin list` 로 먼저 재 봤다(빈 설정은 «plugin 없음», 실제 설정은 그대로).
  - 그 세션의 지적(2026-10-27): skill 이 정본 경로를 `ai_agent_skills/…` 로 적는다 — 공개본에 없는 이름이라 받은 사람의 AI 가 그 폴더를 찾는다.
    실제 결함으로 판정 · **가안**(사용자 결정): 경로 꼴 14곳(skill 10파일)을 자리표 꼴 `<ai_agent_skills>/…` 로 맞추고, 자리표의 뜻을 [지원 범위와 한계](../../Guide/support_and_limits.md)<!--r925536952542--> 의 «저장소 이름» 행에 적었다.
    자리표 꼴 86곳은 이미 그 꼴이라 두었다. 상대 링크는 못 쓴다 — Codex(연결)와 Antigravity(사본)에서 같은 상대 경로가 다른 곳을 가리킨다.
  - 판을 올리지 않는다 — skill 의 가리킴 꼴만 바뀌었다. 규칙도 따르는 저장소가 읽는 자리도 그대로다.
  - clone 은 읽기 전용 — 그 세션에 «커밋하지 말고 결론만 넘겨 달라» 를 전했다(사용자 지시).
  - 그 세션의 1차(공개본 grep) · 2차(`check_all` — 같은 `8ca6ba40` 에서 exit 0, 이 세션의 두 결과와 일치) 결과. 사용자 결정 셋(2026-10-27 · 모두 권고안):
    - A · B — 장치 경로가 공개본 이력에 남았다(`<data>\…` 의 작업공간 밖 폴더 · 장치 소프트웨어의 임시 폴더). **정리 규칙(장치 설정)에 더한다** → `<data>` · `<temp>`. 박제 문서는 그대로 두고 공개본 이력에서만 바뀐다.
      **Phase 3 결정(«폴더 이름의 부분 꼴은 치환하지 않는다»)과 조정했다** — 경로 꼴만 더했다(전부 문서 안 · 코드 0). 세션 폴더 꼴(`C--MyData-…`)은 코드 속에도 있어 그 결정대로 두었다.
      정리 결과가 달라져 지금 스테이징과 이어지지 않는다 — **스테이징을 다시 세운다**(사용자가 GitHub 저장소를 지우고 빈 비공개로 다시 만든 뒤 «첫 공개» 로 다시 보낸다).
    - C — 비공개 저장소(`triangle_game` · `md_to_video` · 작업 저장소)로 가는 GitHub 링크는 그대로 두고 [지원 범위와 한계](../../Guide/support_and_limits.md)<!--r925536952542--> 에 한 줄. auto mode 의 실행 거부 관찰도 한 줄.
    - 경고 기준선의 W5 «27 → 25» 는 공개본 탓이 아니다 — 작업 저장소에서도 같다. 줄어든 값을 기준선에 굳혔다.
  - V11 의 «hook 이 우나» 는 아직 — 그 세션은 파일을 고치지 않아 울 조건이 없었다.
- 스테이징을 두 번 다시 세웠다 — [public_export Phase 7](../../Implementation/deploy/public_export/feature_task/phase_07.md)<!--r169462772734-->. 사용자가 저장소를 두 번 지우고 다시 만들었다.
  - 첫 회 뒤 전수 셈에서 짧은 꼴(`<temp>`) 한 줄이 샜다 — 규칙을 보태고 둘째 회는 «보내기 전» 에 셌다(0건).
  - **새 스테이징 `b8d28d03`** — 관문 여섯 통과 · 커밋 1,347 · 비공개. `--verify` 여덟 관문 통과(세 CLI · 시험 2198 · 실제 홈 그대로).
  - 2 · 3 의 결과(옛 `8ca6ba40`)는 새 이력에서 `--verify` 가 다시 쟀다.
  - `0.public_workspace\ai-vv-dev` clone 을 새 이력으로 다시 받았다(2026-10-27 · 사용자 결정 «권고안» — 같은 자리에 새로 clone).
    - 옛 clone 은 미커밋 0 · stash 0 을 확인하고 이름만 바꿔 비켜 둔 뒤 새로 받았다 — `b8d28d03` · 커밋 1,347 · 깨끗함.
    - 옛 폴더(`ai-vv-dev.old-8ca6ba40`) 지우기는 auto mode 가 «되돌릴 수 없는 삭제» 로 막았다 — 사람이 지운다.
    - 빈 설정의 plugin 은 다시 깔 것이 없다 — `claude plugin update` 가 «directory 원본은 폴더에서 바로 읽는다» 고 답했다.
      그 세션을 새로 열거나 `/reload-plugins` 하면 새 이력이 실린다.
- 4 — V11 · V12 끝(2026-10-27 · 새 이력 `b8d28d03` 의 clone 을 plugin 원본으로 쓴 빈 설정 세션).
  - 빈 git 저장소 `sample_project` 에 공개 문서만 보고 채택했다 — `doc-adopt` → `doc-seed`(도구형 · 한국어 · 규격판 v8.263) → `doc-work` 착수 · 마감 → 커밋 셋(`4e49b7e` 까지). `check_all` 은 두 번 다 오류 없이 지났다.
  - hook 은 오류 없이 실행됐다(Python 3.13.5) — H2 신설 환기 · 마감 환기 · H5 답변 기록 · H7 «doc-place 를 안 불렀다».
    H7 은 그 세션의 누락을 제대로 잡았다 — 결함이 아니다.
  - 지적 아홉을 코드 · 규격과 맞춰 판정했다 — 결함 일곱 · 부분 결함 하나(작성예시는 `templates.md` 에 있으나 `doc-work` 가 링크하지 않는다) · 안내 빠짐 하나.
  - 같은 파일 두 번째 Write 에 신설 환기가 다시 뜬 것은 재현했다 — 편집 셋을 한 번에 보낸 턴에서, hook 이 실행될 때 transcript 에 그 Write 줄이 아직 없었다.
    그 줄까지 넣어 함수를 다시 돌리면 «이미 건드림» 으로 판정된다. 단일 호출은 실행 중에 이미 기록돼 있었다(이 세션 실측).
- 7(진행 중) — 4 의 지적을 고친다(사용자 승인 2026-10-27). 자리는 셋이다.
  - skill — `doc-adopt` 의 clone 폴더 이름 · G1 을 재는 명령 · 낡은 «작업공간 표지» 걸음(체계 v8.169 에 바뀌었다) / `doc-work` 의 완료 구간 작성예시 링크 · 짝 링크 오류(검사 E3)가 한 번 뜨는 것은 정상이라는 한 줄 → `skills/doc_procedure`.
  - hook — 마감 환기의 Analysis 경로 · 신설 환기의 억제를 «지금 이 호출» 을 빼고 세기 · 형식 골격 walkthrough 는 마감 흔적이 아니다 → `rule_monitoring/hooks`.
    마지막 것은 발동 조건이 바뀌어 설계 `SDD_RM §3.7.1` 을 먼저 고치고 검토를 받는다.
  - 규격 — 형식 골격의 배너 작성예시(`templates.md`) → `documentation_system/doc_rules` · 판을 올릴지 판정한다.
  - hook 이 바뀌어 이번 릴리스도 등급 A 다 — 첫 공개라 원래 A 였고 Mac 회차가 남아 있다.
  - 고쳤다(2026-10-27) — [hooks Phase 162](../../Implementation/rule_monitoring/hooks/feature_task/phase_162.md)<!--r238002749196--> · [doc_procedure Phase 224](../../Implementation/skills/doc_procedure/feature_task/phase_224.md)<!--r575354606048--> · [doc_rules Phase 181](../../Implementation/documentation_system/doc_rules/feature_task/phase_181.md)<!--r986969758239-->. 설계 `SDD_RM §3.7.1` 은 검토 · 승인.
    - 같은 낡은 «재개 폴더 = 작업공간 표지» 절이 안내 `adopt_in_new_workspace` 1-2 에도 있어 함께 고쳤다.
    - 판을 올리지 않는다 — 셋 다 따르는 저장소에서 검사가 새로 울거나 쓸 꼴 · 읽는 자리가 바뀌지 않는다(체계 §13.2 판정).
    - 스테이징에 이어 보냈다 — 관문 여섯 통과 · `b8d28d03` 위에 이어 **`d64c66d1`** · `--verify` 여덟 관문 통과. 공개본 clone 은 빨리감기만 했다.
    - 보내기 «전» 새 커밋의 추가 줄을 장치 흔적 꼴로 셌다 — 한 줄이 걸렸다. Phase 7 마감 기록에 쓴 장치 소프트웨어의 **맨 이름**이다(경로 규칙은 경로 꼴만 바꾼다).
      정리 규칙(장치 설정)에 맨 이름 규칙을 짧은 꼴 규칙 «뒤» 에 보탰다 → `<temp>`. 앞선 이력에는 0건이라 이어짐이 깨지지 않았다(관문이 다시 쟀다) — 결정 B 의 범위 안이다.
    - 빈 설정 세션의 재검증(2026-10-27 · `d64c66d1`) — 통과 여섯(1 · 3 · 4 · 5 · 7 · 9) · (8) 앞 절반 통과.
      - **(8) 뒤 절반 실패** — 같은 세션에서 골격을 먼저 쓰면 마감 Write 가 «이미 건드림» 으로 눌려 마감 환기가 끝내 안 뜬다. 트리거만 고치고 같은 «파일당 1회» 를 나눠 쓰는 억제를 안 봤다 — 이 세션의 실수다.
      - **G1 거짓 양성** — 설치기가 `CLAUDE_CONFIG_DIR` 를 따르지 않아 기본 폴더의 다른 설치 표지를 읽었다.
      - **새 결함 둘** — 완료 항목 예시의 경위 링크 깊이 · `templates.md` 의 옛 아카이브 꼴과 `entrypoint` 빠짐.
      - H7 이 그 세션의 `doc-place` 누락을 다시 잡았다 — 새 폴더의 첫 파일(`work_plan`)은 목록에서 빠졌다. 병렬 Write 에서 «폴더 첫 문서» 판정이 실행 순서에 따라 갈린 것으로 보인다(기록만 · 고치지 않는다).
    - 2차 수정(사용자 승인 2026-10-27) — G1 은 알려진 한계 · 주석([doc_procedure Phase 225](../../Implementation/skills/doc_procedure/feature_task/phase_225.md)<!--r470605254602-->) · 예시 셋([doc_rules Phase 182](../../Implementation/documentation_system/doc_rules/feature_task/phase_182.md)<!--r158776050177-->) · 마감 억제는 설계 `SDD_RM §3.7.1` 검토 뒤 hooks Phase 163.
      (6) 경위 경로 자리표는 이 세션에서 실물로 확인했다 — Phase 를 닫을 때 뜬 마감 환기가 `<ai_agent_skills>/documents/Analysis/…` 를 냈다.
    - 마감 억제를 고쳤다 — [hooks Phase 163](../../Implementation/rule_monitoring/hooks/feature_task/phase_163.md)<!--r244142134012--> · 설계는 검토 · 승인. 끝-대-끝(골격 «없음» → 마감 «있음» → 다시 «없음») 통과.
    - 스테이징에 이어 보냈다 — 관문 여섯 통과 · `d64c66d1` 위에 이어 **`e21eb19d`** · 새 커밋 셋의 추가 줄에 장치 흔적 0 · `--verify` 여덟 관문 통과. 공개본 clone 은 빨리감기만 했다.
    - 2차 재측정(2026-10-27 · `e21eb19d`) — **넷 다 통과 · 새 결함 0.** 같은 세션의 «골격 Write → 마감 Write → 다시 Edit» 에서 [마감] 은 마감 때 한 번만 떴고 경로는 자리표 꼴이었다. `check_all` 전 단계 통과(경고는 D35 하나 — 그 세션이 표면 검토기를 두지 않기로 한 것).
      그 세션이 착수 때 `status: active` 를 적어 `검사 F2` 가 운 것은 그 세션의 실수이고, 검사기는 제대로 잡았다.
- 5 — 사이트 로컬 검증 끝(2026-10-28 · `cloudflare_proj` 세션 · 스테이징 `e21eb19d`). **원본 쪽 결함 0.**
  - 공개 사본에서 만든 사이트 공개본이 작업 사본 짝에서 만든 것과 바이트까지 같다 — 달라진 것은 보고서의 셈뿐(비밀 참조 셋이 «글» → «대상 없음»). 그 셋은 모두 부록 A 를 가리키는 한 번호다.
  - 사이트 저장소의 전체 검사 통과 · 새는 정보 0 · 공개 사본 전체에 사이트의 값 꼴을 대 봐도 실제 장치 경로 0(남은 것은 자리표와 «예:» 경로).
  - 그쪽 물음 셋에 답했다 — 안내의 `D:\AI_WorkSpace` 는 예시 · 공개 전환은 가시성만 바꿔 SHA 가 그대로 · 공개 전환 tag 와 «뺀 닻 목록» 은 사용자 결정(2026-10-28 · 권고안) — tag 를 단다(계획서 결정 23) · 뺀 닻 목록은 대기열 `Q-324`(트리거: 두 번째 공개 릴리스).
  - 기록 · 커밋은 그쪽 몫이다(그 저장소의 Q-5 Phase).
- 6 — Mac 회차 계획(2026-10-28 · 스테이징 `e21eb19d` · 재는 것은 ADR-0043 의 «첫 공개 = 넷 전부 + 셋»).
  - 원칙: Mac mini 의 실제 홈 · 실제 Claude 설정은 건드리지 않는다 — 배포 · 적용은 `--verify`(가짜 홈)로, Claude plugin 은 빈 설정(CLAUDE_CONFIG_DIR)으로 잰다. 작업 폴더는 저장소 밖 임시 폴더.
  - M1 zsh 로 안내 따라가기 — 설치 안내 §1 의 macOS 블록을 그대로 친다(가상환경 포함). 막힌 줄 · 고쳐 친 줄을 적는다.
  - M2 · M3 배포기 · 적용기 — 공개 사본 clone 에서 `export_public.py --verify --source <clone>` (최소 설정 파일 `--config`). 여덟 관문 결과.
  - M4 Codex hook 명령 꼴 — M2 의 가짜 홈에 심긴 `.codex/hooks.json` 의 `command` 가 POSIX 꼴인가(`cmd.exe` 가 없나).
  - M5 hook 실행 명령 — 빈 설정 Claude 세션에서 hook 이 도는가: `python` 이 PATH 에 있을 때(가상환경을 켠 셸) · 없을 때(`python3` 만) 둘 다.
  - M6 GitHub 원본 plugin — 빈 설정 세션에서 `/plugin marketplace add captainoh/ai-vv-dev` → `/plugin install ai-vv-dev` → skill 하나 호출 · hook 하나 발화. 비공개라 GitHub 인증이 필요하다.
  - M7 Mac 기본 `python3` 의 판 — 그 판으로 만든 가상환경에서 전체 시험. 통과하면 «최소 판» 으로 지원 범위에 적고 Python 도구를 등급 B 로 내린다(ADR-0043).
  - 마친 뒤: 지원 범위 안내의 macOS 줄을 결과로 고친다 · 고칠 것이 나오면 7 을 다시 연다.
  - 1차 결과(2026-10-28 · Mac mini · macOS 26.6.2 arm64 · pwsh 7.5.4 · `/usr/bin/python3` 3.9.6) — 통과 M1 · M4 · M6 · 실패 M2/M3 · M5 일부 · M7. 실패 원인은 모두 Mac 에서만 드러난다.
    - M2 설치 — 검증 도구가 가짜 홈을 쓰면 pwsh 사용자 모듈을 못 찾는다(설치기 결함 아님) → [public_export Phase 8](../../Implementation/deploy/public_export/feature_task/phase_08.md)<!--r881724109878-->.
    - M3 검사 — 신선도 폴더 해시의 파일 순서가 Windows(대소문자 무시)와 macOS(구분)에서 달라 STALE 6 → 설계 `SDD_RM §4` 한 줄 검토 뒤 relation_checkers Phase 230.
    - M3 시험 — 검사기 `W11` · `W15` 가 symlink 아래 루트에서 죽는다 → [doc_checker Phase 261](../../Implementation/rule_monitoring/doc_checker/feature_task/phase_261.md)<!--r711317015429--> · 링크 시험의 junction 전제 → [regression_tests Phase 71](../../Implementation/rule_monitoring/regression_tests/feature_task/phase_71.md)<!--r900073010774-->.
    - M7 — 시험 파일 하나가 3.10 문법을 `from __future__` 없이 썼다(같은 Phase 71). 고친 뒤 3.9 에서 통과하면 최소 판을 «3.9 이상» 으로 적는다.
    - M5 — conda · 가상환경 없는 Mac 에서 hook 의 `python` 이 «command not found». 선언은 고치지 않고(사용자 결정) 설치 안내에 «가상환경을 켠 셸에서 claude 를 띄운다» · 대기열 `Q-325`.
    - 설치 안내 macOS 블록 세 줄(git 은 없을 때만 · `python3` 판 확인 · 위 hook 한 줄)을 고쳤다.
  - 3차 수정(사용자 승인 2026-10-28) — 설계와 무관한 몫(`48a3f507`)과 신선도 정렬([relation_checkers Phase 230](../../Implementation/rule_monitoring/relation_checkers/feature_task/phase_230.md)<!--r178913311064--> · 설계 검토 승인)을 고쳤다.
    정렬 키를 Windows 순서에 맞춰 이 장치의 기준선은 그대로다 — 대문자 이름이 섞인 폴더 근거(`skills/` · `profiles/` · `adapters/`)의 문서가 하나도 STALE 로 뜨지 않았다.
    스테이징에 이어 보냈다 — 관문 여섯 통과 · `e21eb19d` 위에 이어 **`e63daa02`** · 새 커밋 여덟의 추가 줄에 장치 흔적 0(걸린 두 줄은 예시 경로 인용) · `--verify` 여덟 관문 통과. 공개본 clone 은 빨리감기만 했다.
  - 2차 결과(2026-10-28 · `e63daa02`) — **M2/M3 통과**(여덟 관문 · 보조 측정 없이 · 신선도 STALE 0 · 시험 실패 0) · **M7 통과** — 3.9.6 에서 «3.9 고유» 실패 0, `check_all` exit 0.
    - 3.9 에서 남은 실패 둘은 환경 차이다 — 배포 대조 시험(`TestDeployMatrix`)이 Mac 실제 홈의 옛 배포본과 견줬다. 가짜 홈에서는 통과했다. 그 시험은 실제 장치의 배포를 재는 것이 목적이라 그대로 둔다.
    - 결과로 고쳤다 — 설치 안내 §1.2 Python «3.9 이상» · 지원 범위의 macOS 줄 · 내보내기 안내 §4 의 Python 도구를 등급 B 로(ADR-0043 의 «첫 Mac 회차에서 최소 판을 재면 B 로 내린다»).
    - 설계 `SDD_deploy` 의 «Python 3.x» 표(어느 스크립트가 Python 을 쓰나)는 그대로 둔다 — 최소 판과 축이 다르고 틀린 말이 아니다.
  - 마지막 문서 변경(등급 B)을 스테이징에 이어 보냈다 — 관문 여섯 통과 · `e63daa02` 위에 이어 **`80cf7ec5`** · 새 줄의 장치 흔적 0 · `--verify` 여덟 관문 통과 · 아직 비공개. 공개본 clone 은 빨리감기만 했다.
  - 뒷정리(2026-10-28 · 사용자 지시) — 이 장치의 옛 clone 폴더는 이미 지워져 있었다(확인함). Mac 의 회차 폴더(`~/vv_mac_round` · `~/.venvs/ai-vv-dev` · 비게 된 `~/.venvs`)는 Mac 세션이 그쪽 사용자 승인을 받아 지웠다 — 실제 CLI 설정 · triangle_game 은 그대로다.
- 사이트 로컬 게시(2026-10-28 · 사용자 지시) — `cloudflare_proj` 세션에 «로컬에서 공개 사본(`80cf7ec5`)의 documentation_system 이 보이게» 를 요청했다. 클라우드 배포는 차례 20 뒤 · 기록 · 커밋은 그 저장소 몫이다.
  - 끝났다(같은 날) — 사이트 저장소에 공개본 16편(v8.263)을 싣고 로컬 서버에서 16편이 모두 열렸다. 사이트 검사 전체 통과 · 원본 쪽 결함 0 · 사이트 PR `captainoh/cloudflare_proj#28`(합치는 것은 사용자).
  - 출처는 커밋 `80cf7ec5` 다 — 공개 전환 때 tag `v8.263` 을 달면 사이트가 그 tag 로 다시 싣는다(그쪽 대기열 Q-5). 전환하면 이 세션이 알린다.
- 다른 작업이 차례 20 의 조건을 바꿨다(2026-10-28 · [chain_doc_scope](../chain_doc_scope/walkthrough.md)<!--r949890548543--> · `32a65b80`).
  - **등급이 A 가 됐다** — 그 커밋이 `profiles/**`(작업 원칙 템플릿) · `hooks/**`(표면 검토 hook 경로)를 고쳤다. 전환 전에 Mac 회차를 거친다 — 바뀐 항목은 부트스트랩 주입과 hook 경로 둘이다.
  - **판이 `v8.264` 로 올랐다** — 결정 23 은 tag 이름을 «그날 판» 으로 정했고 사용자는 `v8.263` 을 골랐다. 전환할 때 이름을 다시 묻는다.
- 앞선 내보내기 출력 정리(2026-10-29 · 사용자 지시 · 대기열 `Q-333`) — 2026-10-27 ~ 28 의 출력 29개(내보내기 22 · 검증 7)와 짝 로그 12개를 지웠다.
  - 도구 `export_public.py --clean` 으로 지웠다([public_export Phase 11](../../Implementation/deploy/public_export/feature_task/phase_11.md)<!--r490321456113--> · [Phase 12](../../Implementation/deploy/public_export/feature_task/phase_12.md)<!--r909159055880-->). 첫 출력 하나로 결과를 본 뒤 나머지 28개를 돌렸다 — 멈춘 출력 0.
  - 옮긴 것 — 공개 이력에 없던 대응 2,997행(파일 7 · 겹침 0)을 `documents/secret/level_2/public_export/commit_maps/` 에(커밋) · 규칙 지문 5종의 사본을 `level_1` 에(이 장치에만 · git 이 무시).
  - 확인 — 실행 전에 풀리지 않던 기록 속 커밋 번호 17개(보고서 «자리» 14 · 이 진척의 백틱 표기 3)가 실행 뒤 모두 옮긴 대응으로 풀린다. 대기열 칸의 «18개» 는 셈 규칙이 달랐다 — 이 셈은 백틱으로 감싼 8자리만 본다.
  - 그 세션 scratchpad 의 다른 파일은 건드리지 않았다 — 출력은 2026-10-28 11:49 뒤 아무도 쓰지 않았다.

## 사전 실험 기록 (2026-10-24)

### (가) `filter-repo` 결정성 — 끝

작업 저장소에서 독립 clone 셋(A · B · C)을 저장소 밖에 만들어 같은 정리(mailmap · 경로 치환)를 돌렸다.
도구는 이미 깔린 `git_filter_repo` 모듈(판 `a40bce548d2c` · `python -m git_filter_repo`)이다.

| 물음 | 결과 |
|---|---|
| 같은 입력이면 같은 SHA 인가(A 대 B) | **같다** — 커밋 1,302개 전부 |
| 5커밋 앞에서 정리한 사본(C)이 A 의 같은 자리와 같은가 | **같다** — 다시 정리해 올리면 공개본이 fast-forward 로 이어진다 |
| 작성자 | 1,302개 전부 noreply 주소로 바뀌었다(실험은 자리표 주소) |
| 정리 뒤 개인 표지(이력 전수) | 1차 **2건 남음** → 규칙을 고쳐 2차 **0건** |
| 메시지 속 SHA | `filter-repo` 가 새 SHA 로 고쳐 준다(옛 `8d6f339f` → 새 값) |
| 파일 «내용» 속 SHA | 고쳐 주지 않는다 — `HEAD` 의 문서 4개가 옛 `8d6f339f` 를 그대로 가리킨다 → commit-map 이 필요하다(계획대로) |

- 1차에 남은 두 꼴: 소문자 드라이브(`<data>/…`) · JSON 이스케이프(`<data>\\…`).
  - 대응: 치환 규칙을 정규식(대소문자 무시 · 구분자 하나 이상)으로 바꿨다. **설계(`SDD`)에 규칙의 꼴로 남긴다.**
- 결과: 결정 6 은 «다시 정리 → fast-forward push» 로 선다.

### (나) 비밀값 전용 검사 — 끝

설치를 허락받았다(gitleaks). `winget` 설치가 출력 없이 10분 넘게 멈춰 끊고, 공식 배포본(8.30.1 · 체크섬 확인)을 저장소 밖 임시 폴더에 풀어 바로 돌렸다 — 장치에는 아무것도 설치하지 않았다.

| 대상 | 결과 |
|---|---|
| 작업 저장소 이력 전수(약 33 MB) | 1건 — **오탐** |
| (가)의 정리한 사본 이력 전수 | 같은 1건 — **오탐** |

- 그 1건: `documents/.doc_provenance.json` 의 한 줄 — 이름에 «token» 이 든 문서(`output_format_token_cost.md`)의 **내용 해시**를 API 키로 읽었다. 실제 비밀값은 0건이다.
- 예외를 «지문» 으로 두면 안 된다 — 지문에 커밋 SHA 가 들어 있어 정리할 때마다 바뀐다(작업 `4fee4b91…` · 정리본 `fec2755e…`).
  - 대응: **경로와 값의 꼴**(그 파일의 16진 해시)로 예외를 둔다 — 설계(`SDD`)에 남긴다.

### (다) `Works` 표본 검토 — 끝 · 사업 문서 셋을 뺀다

`documents/` 전수에서 «내부 사정» 꼴을 셌다.

| 꼴 | 결과 |
|---|---|
| 이메일(noreply 밖) · 계정 이름 · 앱 식별자 · 스토어 ID · 고객 · 전화 | 0건 |
| 돈 · 사업 낱말 | 문서 셋에 몰려 있다 — `Analysis/monetization_and_oss_assessment.md` · 그 완료 기록 · 시장 경쟁 조사 완료 기록 |

- «계약» 은 대부분 기술 용어 «변경 계약» 이라 셈에서 뺐다.
- **사용자 판정(2026-10-24): 사업 문서 셋을 공개본에서 뺀다** — 이력 전체에서 지운다.
  - 대상: `documents/Analysis/monetization_and_oss_assessment.md` · `documents/Project_Task/completed_361_390/entry_2026-09-01_monetization_assessment.md` · `documents/Project_Task/completed_451_480/entry_2026-09-09_market_competition_survey.md`
  - 시장 경쟁 조사는 따로 문서가 없고 수익화 Analysis 에 «덧붙임» 으로 들어 있다 — 그래서 셋이다.
  - 그 셋을 가리키는 참조(완료 색인 행 · 사전)는 내보낼 때 글자만 남긴다.

## 변경이력

- **2026-10-29** — 앞선 내보내기 출력 29개와 짝 로그를 지운 기록을 «차례 19» 끝에 더했다(대기열 `Q-333`).

- **2026-10-27 (3차)** — 차례 18 을 마쳤다. 사용자가 GitHub 에 빈 비공개 저장소를 만들었고(`gh repo view` — `PRIVATE` · 비어 있음), 내보내기 도구가 관문 여섯을 지나 `main` 과 `history-map` 을 보냈다.
  공개 전 검토는 후보 24 모두 판정된 상태였다 — 오늘 더한 줄에서 새 후보가 없었다.
  한 가지만 받은 clone 에서 [지원 범위와 한계](../../Guide/support_and_limits.md)<!--r925536952542--> 의 «옛 커밋 번호 찾기» 를 돌려 `8d6f339f` → `f6469069`(같은 날짜 · 같은 메시지)로 풀리는 것을 봤다.

- **2026-10-27 (2차)** — 차례 17 을 마쳤다 — 내보내기 도구 · 관문 · 공개 전 검토 · 받는 사람의 문서([Phase 5](../../Implementation/deploy/public_export/feature_task/phase_05.md)<!--r301014510450-->). 지원 범위 · 알려진 한계는 계획서 차례 19 의 «`README` 에 적는다» 대신 `Guide/support_and_limits.md` 에 두고 `README` 가 링크한다 — 루트 `README` 규칙(체계 `§4.12.2`).

- **2026-10-27** — 차례 16 을 마쳤다(사용자 승인). 함께 받은 결정 셋:
  `templates.md` 에 정책 문서 본보기를 넣지 않는다 — 규격(체계 `§2.5`)이 표 꼴을 갖고 실물도 하나 있다.
  결정 3 과 사이트 요구 `SR-0301` 의 충돌은 풀렸다 — 결정 3 은 그대로다([계획서](work_plan.md)<!--r213213563302--> 변경이력).
  사이트 세션에 부록 A 링크가 비밀 참조로 바뀐 것을 알린다 — 다시 게재할 때 «못 푼 링크» 로 셀 수 있다.
  판 `v8.262` 의 이행표 칸에 subtree 주의 한 줄을 더했다 — 계획서 영향 표에 있던 것을 차례 15 에서 빠뜨렸다.

- **2026-10-26 (3차)** — 차례 15 를 마쳤다(`4a4e6ff7` · 승인). 차례 16 — 정책 문서(`secret/policy.md`) · `.gitignore` 한 줄 · 사업 문서 셋과 부록 A 를 `secret/level_2/` 로 옮겼다.
  옮긴 네 문서 안의 상대 링크 12개는 새 자리에 맞췄다(비밀 폴더 안은 검사가 안 보므로 대상이 있는지 따로 확인했다).
  부록 A 를 «링크로» 가리키는 곳은 체계 문서맵 한 줄뿐이었다 — 계획서의 «아홉» 은 옛 개명 기록 속 파일 이름 언급까지 센 수다. 그 기록은 그때의 사실이라 그대로 두었다.
  **판을 올리지 않는다** — 부록 A 는 이 작업공간의 적용 사례라 따르는 저장소가 읽지 않는다(2026-10-26 셈: 따르는 저장소 둘의 참조 0건 · 사이트 저장소는 게재 목록에서 이미 뺐다).

- **2026-10-26 (2차)** — 차례 14 를 마쳤다 — 구현이 설계 셋(`D59` · `D37` · 인자)을 고치게 했고 사용자가 승인했다. `gen_tags` 가림의 옛 결함도 함께 고쳤다.
  결정 21(부록 A 를 공개하지 않는다)을 받아 차례 16 이 함께 옮긴다.

- **2026-10-26** — 범위에 비밀 등급 폴더 최소분을 넣어 단계를 다시 짰다(16 → 22 · 사용자 승인). 분석은 [비밀 등급 분석](../../Analysis/secret_level_folders.md)<!--r270607382171--> 에 남겼고, 폴더별 읽기 · 쓰기 권한은 [Q-323]<!--r906636774046--> 으로 넘겼다.
  설계 층의 가린 문서 처리(저장소 밖으로 먼저 옮긴다)는 접었다 — 사업 문서 셋은 `level_2` 로 간다(결정 15).

- **2026-10-25** — 요구 층 승인 · 커밋. 설계 층을 썼다 — 설계 셋에 항목 넷.
  `SR-135` 확인 실험: 가린 문서 셋을 이력째 빼도 커밋 수가 그대로였다(1,306) — 그 문서만 바꾼 커밋이 이번 이력에는 없다. 그래도 설계는 빈 커밋을 지우지 않는 쪽으로 둔다.
  가린 문서는 작업 저장소에서 «먼저» 추적 밖으로 옮기는 안을 설계에 적었다 — 검토에서 정한다.

- **2026-10-24 (7차)** — 운용 층 승인 · 커밋. 요구 층을 썼다 — 16건 신설, 기존 요구는 넓히지 않았다.

- **2026-10-24 (6차)** — 운용 층을 썼다. `Guide/invocation_map.md` 의 «시나리오 → 도구» 표에는 두 시나리오의 행을 아직 더하지 않았다 — 도구가 Phase D · E 에서 생길 때 더한다(신선도 판정 «지금은 몫 아님»).

- **2026-10-24 (5차)** — 사전 실험 (나) · (다)를 마쳤다 — 비밀값 실제 0건(오탐 1 · 예외는 경로 · 꼴로) · 사업 문서 셋을 공개본에서 뺀다(사용자 판정).

- **2026-10-24 (4차)** — 결정을 권고안대로 받았다. 사전 실험 (가)를 마쳤고 (나) · (다)는 사용자 답을 기다린다.

- **2026-10-24 (3차)** — 결정 하나를 받았다 — 공개 저장소 이름 `ai-vv-dev`. 나머지 결정 열하나는 대기다.

- **2026-10-24 (2차)** — 공개를 스테이징 · 검증 · 전환 셋으로 나눠 단계가 14 → 16 이 됐다.

- **2026-10-24** — 앞 문서화로 만들었다.

## 용어 요약표

| 용어 | 쉬운 설명 |
|---|---|
| 앞 문서화 | 손대기 전에 무엇을 왜 바꾸는지 적는 단계(작업 원칙 WP-27 의 1) |
| 사전 실험 | 설계에 들어가기 전에 가능 여부를 재는 실험 — 결과가 설계를 바꾼다 |
