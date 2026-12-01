---
type: work_task
updated: 2026-12-01
status: draft
tag: t269497028730
---

# 진척 — 쉬운 설치 · plugin 두 줄로 채택까지 (묶음 가)

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **현재 단계** | 작업 단계 — 구현(skill · 안내 · Phase 셋) |
| **다음 작업** | 시험 계획(시험 항목 하나 — 번호를 청함) → 멈춤 «시험 계획 승인» → 시험 회차 |
| **차단 요소** | 없다 — 조정자 AI 세션의 다음 지시 |

## 조정 기록

| 날짜 | 지시(원문 요지) | 결과 |
|---|---|---|
| 2026-12-01 (12차) | 조정자 AI 세션 확인 «SDD 층 8f9a6b7b 확인 · Phase 셋 발급 — 구현 단계로 가세요.» — Phase 번호(장부): `asset_sync` 16 · `doc_procedure` 305 · `doc_rules` 213 · skill 을 고치면 들이기 전에 `sync_all` · `support_and_limits.md` 는 덧붙이기만 · 시험 계획 → 멈춤 «시험 계획 승인» · 시험 회차는 승인 뒤 · 로그인을 다시 요구하면 멈춤 | 자리표 줄 · `doc-adopt` G0 · 안내 여섯 · 계획서 `implements` · Phase 셋 → 검사 → 커밋 |
| 2026-12-01 (11차) | 사람이 작업자 창에 직접 «SDD 승인» — 앞서 조정자 AI 세션의 내용 검토 · 계획 밖 `documents/Implementation/skills/doc_procedure/feature_plan.md` 를 «변경 대상» 에(조정 쪽 판단) | `SDD` 층 커밋(SHA 는 보고에) · 다음은 구현 단계(`skills/README.md` 자리표 줄 · `doc-adopt` · 안내 · Phase 셋) |
| 2026-12-01 (10차) | 조정자 AI 세션 확인 — `SDD` 층으로 · 설계 항목 번호 `DD-SK-20`(장부) · 변경 대상 조정(조정 쪽 판단): `020_SDD_rule_monitoring/150_spec_repo_link.md` · 그 `CHANGELOG.md` 를 걷고 `documents/SDD/030_SDD_skills.md` 를 더함 · `010_SDD_deploy/CHANGELOG.md` 는 묶음 나와 L1(들이기 때 두 쪽 항목) · 표면 검토 → 멈춤 «SDD 승인»(커밋하지 않음) | `030_deployer.md` [배포규칙]<!--r662925089628--> 한 줄 · [배포매트릭스]<!--r759838578601--> Claude 칸 · `010_scope.md` §1.5 [DD-SK-20]<!--r233496784526--> · 진입 파일 `implements` · CHANGELOG 둘 → 표면 검토 → 멈춤 |
| 2026-12-01 (9차) | 커밋 메시지 `dd25ea07` — 조정자 전달 사람 원문(조정자 창) «amend 승인» · 이 작업자 창에서 이름 없이 «승인» → 이름으로 되물음(작업 원칙 WP-34) → 사람이 작업자 창에 직접 «둘 다 승인»(amend · `SyRS` 층) | `dd25ea07` 메시지에서 잘못 들어간 구절 «person «(1)... (2)...» not applicable;» 만 걷어 amend → `51aee4d4`(파일 차이 0) · 작업 가지에만 `--force-with-lease`(원격이 `dd25ea07` 일 때만) push · `main` · 원래 작업 폴더는 그대로 · `SyRS` 층 커밋(SHA 는 보고에) |
| 2026-12-01 (8차) | 조정자 AI 세션 확인 — `Q-534` · `Q-540` 문장 그대로 받음(조정 쪽 판단 · 위임 안) · 요구 번호 `SR-249`(장부) · `documents/Guide/adopt_in_new_workspace.md` 를 «변경 대상» 에 · 커밋 메시지(`dd25ea07`) 건은 사람에게 묻는 중 — 그 커밋 위에 쌓지 말고 작업 트리에서만 · `SyRS` 층(`SR-249` · `ADR-0047`) → 표면 검토 → 멈춤 «SyRS 승인»(커밋하지 않음) | `018_spec_link.md` 에 [SR-249]<!--r749307026202--> · 원천 표 한 행 · `SyRS/CHANGELOG.md` · `Decisions/0047_plugin_install_spec_root.md` · 계획 밖 `SyRS` 진입 파일(`implements` 에 `OC-0048`)은 묻는 중 → 표면 검토 → 멈춤 |
| 2026-12-01 (7차) | 사람이 작업자 창에 직접 «OCD 승인» — 앞서 조정자 AI 세션의 내용 검토(«마흔여섯» 에 날짜만 밝힘 · 옛 줄 지적은 범위 밖) | `OCD` 층 커밋(SHA 는 보고에) · 다음은 `Q-534` · `Q-540` → `SyRS` 층 |
| 2026-12-01 (6차) | 조정자 AI 세션 확인 — 시나리오 번호 `OC-0048`(장부 발급) · 계획 밖 파일 `documents/OCD/000_OCD_ai_agent_skills.md` 를 «변경 대상» 에 더함(조정 쪽 판단 · «§3.3 행에 OC-0048 하나만») · 묶음 나는 `OCD` 를 열지 않음 · `OCD` 초안 → 표면 검토 직접 회차 → 멈춤 «OCD 승인»(커밋하지 않음) | `030_cli_setup.md` 에 [OC-0048]<!--r279413549044--> · 진입 파일 §3.3 행 · `OCD/CHANGELOG.md` · 계획서 머리글 → 표면 검토 → 멈춤 «OCD 승인» |
| 2026-12-01 (5차) | 조정자 AI 세션 지시 «묶음 가 — 결정 1 이 (다)로 바뀌었습니다. 계획서를 고치고 OCD 층으로 가세요.» — 사람의 원문 «(다)로 바꿈» · 조정자 권고의 꼴 «(다)로 바꾸고, (가)는 시험 회차 결과에 따라 보조로만 둔다» · 변경 대상을 고친 뒤 알리고 `OCD` 층 → 표면 검토 직접 회차 → 멈춤 «OCD 승인»(커밋하지 않고 보고) | 계획서 8 절 물음 1 에 (다) · 머리글 «변경 대상» 에서 hook · 시험 · 메시지 두 벌 · Phase 하나를 걷고 «고칠 안만» 에 보조로 → 알림 · `OCD` 는 아래 |
| 2026-12-01 (4차) | 조정자 AI 세션 확인 «실측 M2 · M3 — 사람이 (가)를 골랐습니다.» — 사람의 원문 «임시 폴더 로그인» · 사람이 이 창에 직접 «로그인 끝» · 실제 `~/.claude` 를 건드리지 않음 · 권한 승인으로 막히면 멈춤 · 잰 뒤 임시 폴더를 지움 | M2 · M3 선다 → «실측 2차» 소절 · 임시 폴더 내용 지움(빈 폴더 하나 남음) · 셋째 길을 조정자 AI 세션에게 올림 |
| 2026-12-01 (3차) | 조정자 AI 세션 지시 «묶음 가 — «착수 차례» 입니다.» — 제 가지에 `origin/main`(`4e5b43fa`)을 합치고(rebase 아님) 착수 커밋을 원래 작업 폴더에 fast-forward · 문서만 · 사람의 원문 «가·나 병렬로» · «전부 권고 · 겹침 허용» | 합침 `6fdc4e8b`(부딪힘 `Project_Task.md` «진행 중» — 두 줄 다 살림 · 나 위 · 가 아래) · 예정 셋 지우고 닻을 계획서로 · 생성물 다시 만듦 · 원래 작업 폴더 HEAD 는 보고에 |
| 2026-12-01 (2차) | 조정자 AI 세션 지시 «묶음 가 — 사람 답 전달. 이번 걸음은 «0 걸음 실측 M1~M3» 까지이고, 착수 차례는 조정자가 따로 줍니다.» — 사람의 원문 «전부 권고 · 겹침 허용»(계획서 8 절 물음 일곱 모두 (가)) · 조정자 판단: 착수 들이기 때 예정 셋을 지우고 닻을 계획서 절 제목으로 · ADR 은 0047 · 장부에 이 가지를 열었다(겹침 셋 `Guide/support_and_limits.md` · `scripts/messages/ko.json` · `en.json` 은 허용 · 들이기 순서 나 → 가) · 머리글 «판 올림 예측» 은 «올림» 으로 시작하게 | 판 올림 예측 칸을 고침 · 실측 M1 은 예상대로 · M2 · M3 은 임시 설정 폴더가 로그인되지 않아 못 잼 → 아래 «실측» 절 · 멈추고 보고 |
| 2026-12-01 | 조정자 AI 세션 지시 «aas 묶음 «가» — 쉬운 설치(Q-538 · Q-534 · Q-540) 계획 단계. 이번 걸음은 «계획서를 쓰고 보고» 까지입니다.» — 계획서 · 작업 폴더 3종 · «진행 중» 한 줄은 이 작업 폴더에만 · 커밋 · push 는 작업 가지에만 · 사슬 문서 · 코드는 고치지 않는다 · 묶음 나의 파일(`export_public.py` · `test_export_public.py` · `obsidian/tag-peek` · `check_docs` 의 D6/D37/R3)은 손대지 않는다 · 번호는 장부로 조정자가 준다. 사람의 원문(조정자 전달): «가·나 병렬로» · 위임 «둘 다 Q-375 처럼 (Recommended)» · 작업자 «새로 둘 띄움 (Recommended)» · Q-540 «가에 넣음 (Recommended)» · Q-538 칸 «A 는 다음 작업으로» | 대기열 셋 · `public_release` 계획서 9.13 절 · 요구 [SR-84]<!--r447547107633--> · [ADR-0036](../../Decisions/0036_link_spec_repo_into_workspace.md)<!--r506130074308--> · [doc-adopt §0]<!--r322428296055--> · `skills/README.md` 32행 · 체계 [작은지시]<!--r330907604190--> 를 읽음 · skill 열일곱과 부속 여섯의 자리표를 셈 · 막힘 여덟 · 실측 셋 · 번호 개수 · 멈춤 넷 · 판 예상 · 물음 일곱 → 계획 커밋(SHA 는 보고에) → 보고 · 멈춤 |

## 실측 (2026-12-01)

**어떻게**: 이 Windows 장치에서 `CLAUDE_CONFIG_DIR` 를 이 세션의 scratchpad 아래 임시 폴더로 두고 `claude plugin marketplace add captainoh/ai-vv-dev` → `claude plugin install ai-vv-dev@ai-vv-dev`(Claude Code `2.1.332`) · 실제 `~/.claude` 와 사용자 설정은 건드리지 않았다.

| # | 잴 것 | 결과 | 예상과 |
|:-:|---|---|---|
| M1 | 사본에 `scripts/` · 규격 폴더 · `hooks/` 가 다 드나 | 다 든다 — 사본 자리 `<설정 폴더>/plugins/cache/ai-vv-dev/ai-vv-dev/0.1.0/` · 공개본 `143d31b6` · 46 MB · `scripts/` · `hooks/` · `skills/` · `documents/documentation_system/` · Tag 사전 둘 · `.claude-plugin/` · 사본의 `gen_tags.py --resolve r447547107633` 이 요구 SR-84 로 푼다 | 같다 |
| M2 | skill 본문의 `${CLAUDE_PLUGIN_ROOT}` 가 풀리나 | **못 쟀다** — 임시 설정 폴더는 로그인 전이다(`claude auth status` → `loggedIn: false`) · 세션을 띄울 수 없다 · 로그인은 사람의 몫이다 | 다르다(방법이 서지 않음) |
| M3 | `hook H1` 의 줄이 맥락에 실리나 | **못 쟀다** — M2 와 같은 까닭 | 다르다(방법이 서지 않음) |

**곁에서 본 것 — 설계 단계에 넘길 것**

- 사본은 git 저장소가 아니다(`.git` 없음) · 폴더 이름이 판 번호(`0.1.0`)다 — `gen_tags.py` 가 출처를 «`0.1.0`» 으로 적는다. 저장소 이름으로 규격 저장소를 알아보는 자리가 있으면 그 이름이 다르다(확신도: 그런 자리가 있는지는 아직 찾지 않았다).
- `hook H1` 은 문서 체계 밖이면(표지 없음) 아무것도 하지 않고 끝난다(`session_handoff_notice.py` 의 `doc_system_root` 문턱 · 설계 [DD-RM-68]<!--r529845604762-->) — 아직 채택하지 않은 저장소가 바로 그 자리다. 물음 1 (가)의 알림 줄은 그 문턱 «앞» 에 두거나 다른 hook 에 두어야 `doc-adopt` 가 쓸 때 실린다(코드 읽기 · 확신도: 읽은 대로다).
- 임시 설정 폴더는 아직 지우지 않았다 — M2 · M3 을 그 폴더에서 이어 잴 수 있어서다. 실측을 접거나 끝내면 지운다.

### 실측 2차 — M2 · M3 (2026-12-01)

**어떻게**: 사람이 그 임시 설정 폴더로 한 번 로그인했다(사람 «임시 폴더 로그인» · «로그인 끝»).
scratchpad 에 시험 project 하나(표지 `.doccheck.json` · 재개 문서 하나 · 빈 git)를 두고, 그 안에서 `claude -p … --output-format stream-json --verbose` 로 돌렸다. 권한 승인으로 막힌 곳은 없었다.
M2 는 공개본 skill 에 `${CLAUDE_PLUGIN_ROOT}` 를 쓴 것이 없어, 본문에 그 표기와 `${CLAUDE_SKILL_DIR}` 를 쓴 시험용 skill 하나만 든 plugin 을 `--plugin-dir` 로 함께 실었다.

| # | 결과 | 예상과 |
|:-:|---|---|
| M3 | 선다 — 세션 첫 기록이 사본(`…/plugins/cache/ai-vv-dev/ai-vv-dev/0.1.0`)을 plugin 자리로 싣고, `SessionStart:startup` hook 이 돌아(`${CLAUDE_PLUGIN_ROOT}` 가 사본 자리로 풀린 명령) 재개 문서 알림 다섯 줄을 냈다 · 모델이 그 줄을 그대로 옮겼다 — 맥락에 실린다 | 같다 |
| M2 | 선다 — skill 을 부르자 본문의 `${CLAUDE_PLUGIN_ROOT}` 가 그 plugin 폴더의 절대경로로, `${CLAUDE_SKILL_DIR}` 가 그 skill 폴더로 풀려 모델에게 갔다 · 본문 앞에 «Base directory for this skill: <skill 폴더>» 한 줄이 붙는다 | 같다 |

**설계 단계에 넘길 것**

- **skill 이 제 자리를 이미 안다** — Claude 가 모든 skill 본문 앞에 «Base directory for this skill» 을 붙인다. plugin 사본의 skill 이면 그 두 단계 위가 규격 사본 자리다.
  그래서 물음 1 의 두 안 말고 셋째 길이 있다 — `<ai_agent_skills>` 를 «skill 자리의 두 단계 위» 로도 풀게 하는 한 줄(skill 범위 설계 · `skills/README.md`)이다. hook 이 없어도 서고, skill 글을 고치지 않는다.
  확신도: 그 줄이 붙는 것은 시험용 plugin(`--plugin-dir`)과 이 세션의 directory 원본 plugin 에서 보았다 · marketplace 사본의 skill 에서는 보지 않았다(같은 장치에서 같은 판이라 다를 까닭은 모른다).
- **물음 1 (가)는 선다** — hook 줄은 맥락에 실린다(M3). 다만 앞 «곁에서 본 것» 의 문턱 때문에, 채택 전 저장소에서 실리려면 줄을 `doc_system_root` 문턱 앞에 둬야 한다.
- M2 는 `--plugin-dir` 로 실은 plugin 에서 쟀다 — marketplace 설치와 같은 skill 적재 길이라고 보았다(확신도: 추정).
- 임시 설정 폴더의 내용(자격 증명 `.credentials.json` 포함)과 시험 project · 시험용 plugin 을 지웠다. 빈 `m_cfg` 폴더 하나는 지우지 못했다(«Device or resource busy» — 로그인에 쓴 PowerShell 창이 그 폴더 안에 있는 것으로 보인다). 그 창을 닫은 뒤 지운다.

## `OCD` 층 표면 검토 (2026-12-01)

- 내 문장의 지적 하나(`030` L205 «지금» 에 날짜 없음 · C2)는 고쳤다 — 재회차에서 걷혔다.
- 진입 파일 L132 «시나리오 마흔여섯» 은 «(2026-11-17 나눌 때)» 를 밝혔다 — 이번 신설로 더 어긋나서다(조정자 판단 (가)).
- 옛 문장 · 범위 밖 · 그대로 — `030` L33 · 34(`OC-0008` · O1) · L46(`OC-0008` · C1) · 진입 파일 L92(C1 · C2 «미작성») · L111 · 117 · 120(O1 · `OC-0005` ~ `OC-0007` 비교) · 재회차에서 새로 짚인 L18 · L122(C2 «조각 일곱») · L52(O1 §1). 대기열에 올리지 않는다(조정자 판단).

**남겨 둔 신선도 하나**(2026-12-01): `documents/Guide/invocation_map.md` 가 `OCD` 진입 파일 · 짝 폴더를 근거로 STALE 이다 — `OC-0048` 행은 진입점이 서는 구현 단계에 넣고 그때 기준선을 찍는다(조정자 판단). 그때까지 `check_all` 2단계가 그 한 건을 짚는다.

**`Q-534` · `Q-540` 의 신선도 짝 — 영향 없음 판정**(2026-12-01 · 기준선은 들이기 때 찍는다 — 공유 파일):
- `skills/` 변경(`skills/README.md` 배포 한 줄) → `SDD/030_SDD_skills.md` · `030_SDD_skills/010_scope.md` · `050_procedures.md` · `055_coordinate.md` — 넷 다 그 줄 · 배포 꼴을 말하지 않는다(`grep` «README» · «배포» · «junction» · «복사»). `010_scope.md` 는 `SDD` 층에서 따로 고친다.
- `042_non_chain.md` 변경(대기열 등록 예외) → `SDD/040_SDD_documentation_system/033_absorb.md` · `documentation_system/templates.md` — 둘 다 «작은 지시» · «대기열 등록» 을 말하지 않는다(`grep`).
- 판 판정 환기(변경 계약) — 계획서 7 절 «올림» 이 답이다 · `검사 D14`(본문의 `v8.330` 에 변경로그 없음)는 들이기 차례의 판 여덟 걸음에서 풀린다.

**`SyRS` 층 표면 검토**(2026-12-01 · 직접 회차):
- `018_spec_link.md` 1차 — 물음 7 · 지적 1 «C2 L222» — 내 문장(«그 CLI 에는 … 사본이 없다» 에 시점 없음) → «2026-12-01 에 … 없었다» 로 고침 · 2차 물음 7 · 지적 0.
- `070_sources.md` — 물음 7 · 지적 2 «C1 L37 · L46» · «C2 L24» — 옛 문장 · 범위 밖 · 그대로.

**`SDD` 층 표면 검토**(2026-12-01):
- `030_deployer.md` — 턴 끝 hook 회차가 먼저 봄 · 물음 · 지적 «C2 L213 · L41 · L201»(다른 CLI 칸의 «Go 스캐너 symlink 미추적 · 심링크 공식 지원» · §3.1 «Claude 만 자동 로드» · «현재 설계» 제목) — 옛 문장 · 범위 밖 · 그대로(L213 은 내가 Claude 칸을 고친 줄이지만 짚은 구절은 다른 칸의 옛 글) · 직접 회차는 «새로 볼 줄이 없다» 로 건너뜀.
- `010_scope.md` 1차 — 물음 2 · 지적 1 «C2 L81 · L82 · L48» — L81 · L82 는 내 문장(Claude 와 다른 CLI 의 동작에 시점 없음) → «2026-12-01 실측 · Claude Code `2.1.332`» · «2026-09-08 확인» 을 밝힘 · L48 은 옛 문장 · 그대로 · 2차 물음 2 · 지적 0.

**남겨 둔 `검사 D25` 둘**(2026-12-01): `OC-0048` 을 받는 요구 · `SR-249` 를 받는 설계가 사슬에 없다고 짚는다 — 운용 → 요구 매핑 행은 `documents/Traceability.md` §4.1(들이기 단계 공유 파일)이 들이기 때 받고, 요구 → 설계는 `SDD` 층이 받는다(조정자 판단). 같은 까닭으로 `검사 D10`(SyRS `implements` 에만 `OC-0048` — 이행 선언에 없다) 하나도 들이기 때 §4.1 행과 함께 풀린다.
`SDD` 층(2026-12-01)에서 같은 뿌리가 더 늘었다 — `D10`(`SDD_skills` 진입 `implements` 에만 `SR-249`) · `D25`(`SR-249` 를 받는 설계 이행표 없음) · `D33` · `D68` 은 `Traceability.md` §4.2 행이 들이기 때 받는다 · `D25`(`DD-SK-20` 을 받는 구현 없음)는 구현 단계에 `doc_procedure` 의 `feature_plan.md` `implements` 가 받는다(그 파일은 2026-12-01 조정자 판단으로 «변경 대상» 에 더했다).

**`SDD` 층의 신선도 짝 — 판정**(2026-12-01 · 기준선은 들이기 때 찍는다): `SDD_deploy` · `SDD_skills` 를 근거로 삼는 Feature 계획서 — `deploy/asset_sync` 는 구현 단계에 그 Phase 를 열 때 함께 본다 · `skills/doc_procedure` 는 이미 «변경 대상» 이다 · `deploy/adapters` · `deploy/profile_bootstrap` · `deploy/public_export` · `skills/pandoc_slide` · `skills/repo_ops` 는 두 줄 채택 · 자리표 풀이를 말하지 않는다(무관) · `metrics.md` 는 생성물이고 새 항목에 «미정» 이 없다(무관).

**구현 걸음의 검사**(2026-12-01 · `check_all`):
- 회귀 시험 실패 둘 — `test_tag_peek_plugin` 의 «저장소 문서 논리 검사»(git 이 추적하는 문서만 복사해 재는데 새 Phase 셋이 커밋 전이라 그 닻을 가리키는 참조 셋이 «닻 없음» — 커밋 뒤 다시 돈다) · `test_integration` 의 `TestDeployMatrix`(skill 을 고쳐 Antigravity copy 사본이 뒤처짐 — 들이기 때 원래 작업 폴더에서 `install/sync_all.ps1`).
- `검사 D62` 셋 · Phase 색인(5단계) — 새 Phase 셋이 Feature 진입 파일 색인에 없다 — 들이기 단계 공유 파일(`gen_work_task_index.py`).
- `검사 W16` 셋 — 새 Phase 셋이 `Project_Task.md` «진행 중» 에 없다 — 이 묶음의 «진행 중» 줄은 조율 진척을 가리키고 Phase 셋은 조율표가 잇는다 · `Project_Task.md` 는 들이기 단계 공유 파일이라 작업 단계에서 고치지 않는다(조정자 AI 세션에게 알림).

## 단계

| # | 단계 | 상태 |
|:-:|---|---|
| 1 | 계획서 · 물음 | 끝 — 답 받음(모두 권고) |
| 2 | 착수 들이기(«진행 중» 한 줄 · 예정 셋 지우기 · 대기열 닻 셋을 계획서로) | 끝 — `ad7a1c6d` |
| 3 | 실측 M1 ~ M3 | 끝 — 셋 다 예상대로 |
| 4 | `Q-534` 한 줄 · `Q-540` 체계 문장 | 끝 — `skills/README.md` 배포 한 줄 · 체계 [작은지시]<!--r330907604190--> 에 대기열 등록 예외 문단 · 용어표 한 행 |
| 5 | `OCD` — 멈춤 | 끝 — [OC-0048]<!--r279413549044--> · 사람 «OCD 승인»(2026-12-01 · 작업자 창 직접) |
| 6 | `SyRS` · ADR — 멈춤 | 끝 — [SR-249]<!--r749307026202--> · `ADR-0047` · 사람 «둘 다 승인»(2026-12-01 · 작업자 창 직접) |
| 7 | `SDD` — 멈춤 | 끝 — [DD-SK-20]<!--r233496784526--> · 배포의 규칙 한 줄 · 사람 «SDD 승인»(2026-12-01 · 작업자 창 직접) |
| 8 | skill · 안내 · Phase 셋 | 고침 — [Phase 16](../../Implementation/deploy/asset_sync/feature_task/phase_16.md)<!--r200525009351--> · [Phase 305](../../Implementation/skills/doc_procedure/feature_task/phase_305.md)<!--r902078697625--> · [Phase 213](../../Implementation/documentation_system/doc_rules/feature_task/phase_213.md)<!--r789198956804--> · 지원 수준(1 절 · README)은 시험 회차 뒤 · Phase 색인은 들이기 때 |
| 9 | 시험 계획 — 멈춤 · 시험 회차 | 대기 |
| 10 | 판 · 들이기 · 마감 | 대기 |

## 변경이력

- **2026-12-01 (10차)** — 구현 걸음 — 조정 기록 · 단계 · 머리글(Claude Opus 5.5).

- **2026-12-01 (9차)** — `SDD` 층 승인 · 조정 기록 두 행 · 표면 검토 · 남겨 둔 경고(Claude Opus 5.5).

- **2026-12-01 (8차)** — `SyRS` 층 승인 · `dd25ea07` amend(→ `51aee4d4`) · 조정 기록 두 행 · 표면 검토 · 남겨 둔 `검사 D25` 둘(Claude Opus 5.5).

- **2026-12-01 (7차)** — `Q-534` · `Q-540` 걸음 · 신선도 짝 판정 · `invocation_map.md` 의 남겨 둔 STALE(Claude Opus 5.5).

- **2026-12-01 (6차)** — `OCD` 층 승인 — 사람 «OCD 승인» · 조정 기록 · 단계 · 머리글(Claude Opus 5.5).

- **2026-12-01 (5차)** — 조정 기록 두 행(물음 1 (다) · `OC-0048` 과 `OCD` 층)(Claude Opus 5.5).

- **2026-12-01 (4차)** — «실측 2차» 소절(M2 · M3 선다 · skill 이 제 자리를 안다는 셋째 길 · 임시 폴더 지움) · 조정 기록 한 행 · 머리글과 단계 상태(사람 «임시 폴더 로그인» · «로그인 끝» · Claude Opus 5.5).

- **2026-12-01 (3차)** — 착수 들이기 조정 기록(Claude Opus 5.5).

- **2026-12-01 (2차)** — 사람의 답을 조정 기록에 · «실측» 절(M1 끝 · M2 · M3 못 잼)(Claude Opus 5.5).

- **2026-12-01** — 착수(계획 단계)(Claude Opus 5.5 · 작업자 AI 세션 `aas-worker-20261201`).

## 용어 요약표

| 용어 | 쉬운 설명 |
|---|---|
| 착수 들이기 | 함께 연 묶음이 «진행 중» 한 줄을 원래 작업 폴더에 먼저 넣는 일 |
| 조정 기록 | 조정자 AI 세션의 지시와 그 결과를 받은 저장소에 남기는 표 |
| 실측 | 문서가 아니라 실제로 돌려 본 결과 — 계획서 4 절 |
