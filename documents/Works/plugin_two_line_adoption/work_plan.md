---
type: work_plan
updated: 2026-12-01
status: closed
tag: t678997257551
---

# 쉬운 설치 — plugin 두 줄로 채택까지 (묶음 가) — 계획

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **대기열** | [Q-538](../../Project_Task/completed_811_840/entry_2026-12-01_q538_plugin_two_line_adoption.md)<!--r150123586866--> · [Q-534]<!--r427777863534--> · [Q-540]<!--r204089825487--> — 셋 다 «전체» 를 다룬다 |
| **이 가지** | `aas-worker-20261201` — 바탕 `87ee1227`(= `origin/main` · 조정자 AI 세션 확인 2026-12-01) |
| **이 걸음** | 계획 단계 — 이 작업 문서 셋과 «진행 중» 한 줄을 제 가지에 커밋하고 보고한다 · 원래 작업 폴더에는 넣지 않는다(착수 차례 뒤) · 사슬 문서 · 코드는 고치지 않는다 |
| **변경 대상** | `skills/README.md`(32행 배포 문구 — Q-534 · 자리표 `<ai_agent_skills>` 의 뜻 한 줄 — Q-538) |
| **변경 대상** | `documents/documentation_system/042_non_chain.md`([작은지시]<!--r330907604190--> — Q-540) · `documents/documentation_system/980_glossary.md`(«작은 지시» 행) · `documents/documentation_system/Changelog/change_log_2026-12-01_v8.330_easy_install.md`(새 파일 · 들이기 때 이름을 정했다) · `.doccheck.json`(`doc_system_version`) |
| **변경 대상** | `documents/OCD/000_OCD_ai_agent_skills/030_cli_setup.md`(새 시나리오 — 물음 3) · `documents/OCD/000_OCD_ai_agent_skills.md`(§3.3 행에 번호 하나 — 2026-12-01 조정자 판단으로 더함) · `documents/OCD/CHANGELOG.md` |
| **변경 대상** | `documents/SyRS/000_SyRS_ai_agent_skills.md`(frontmatter `implements:` 에 `OC-0048` — 2026-12-01 조정자 판단으로 더함) · `documents/SyRS/000_SyRS_ai_agent_skills/018_spec_link.md`(새 요구 — 물음 2) · `documents/SyRS/000_SyRS_ai_agent_skills/070_sources.md`(출처 행) · `documents/SyRS/CHANGELOG.md` |
| **변경 대상** | `documents/Decisions/0047_plugin_install_spec_root.md`(새 ADR · 번호는 가칭 — 장부 밖이라 조정자 AI 세션이 확인) |
| **변경 대상** | `documents/SDD/030_SDD_skills.md`(frontmatter `implements:` 에 `SR-249` — 2026-12-01 조정자 판단으로 더함) · `documents/SDD/010_SDD_deploy/030_deployer.md`(211행 자산 표 · plugin 만의 채택 길) · `documents/SDD/010_SDD_deploy/CHANGELOG.md` · `documents/SDD/030_SDD_skills/010_scope.md`(자리표의 뜻) · `documents/SDD/030_SDD_skills/CHANGELOG.md` |
| **변경 대상** | `skills/doc-adopt/SKILL.md`([doc-adopt §0]<!--r322428296055--> 게이트 G1 · G2 · [doc-adopt §2]<!--r316137370207--> 설치기 경고) |
| **변경 대상** | `documents/Guide/install.md`(두 줄 채택 절) · `documents/Guide/support_and_limits.md`(55행 지원 수준) · `documents/Guide/application_scope.md`(SR-84 를 가리키는 자리) · `README.md`(120행 «앞으로 진행할 부분» · 설치 요약) · `documents/Guide/adopt_in_new_workspace.md`(0 절 갈래 표에 두 줄 갈래 · 짧은 절 하나 — 구현 단계에 · 2026-12-01 조정자 판단으로 더함) · `documents/Guide/invocation_map.md`(2 절 «시나리오 → 진입점» 표에 `OC-0048` 행 — 진입점이 서는 구현 단계에 · 2026-12-01 조정자 판단으로 더함) |
| **변경 대상** | `documents/Integration_Test/Integration_Test.md`(새 시험 항목 — 두 줄 채택) · `documents/Integration_Test/results/2026-12-01.md`(새 파일 · 첫 회차 박제 — 2026-12-01 조정자 결정 «박제한다» 로 더함) |
| **변경 대상** | `documents/Implementation/skills/doc_procedure/feature_plan.md`(frontmatter `implements:` 에 `DD-SK-20` — 구현 단계 · 2026-12-01 조정자 판단으로 더함) · `documents/Implementation/deploy/asset_sync/feature_task/` · `documents/Implementation/skills/doc_procedure/feature_task/` · `documents/Implementation/documentation_system/doc_rules/feature_task/`(Phase 셋 · 번호는 장부) · 이 폴더의 작업 문서 셋 |
| **변경 대상** | `documents/Implementation/documentation_system/doc_rules/feature_plan.md`(`updated` — Phase 213 을 닫을 때 변경 계약이 짚었다) · `documents/Works/public_release/work_plan.md` · `documents/Works/public_release/work_task.md`(대기열 `Q-538` 의 닻을 완료 항목으로 승계할 때 생성기가 참조에 경로를 채웠다 — 문장은 그대로) — 들이기 때 더함 |
| **걷은 것** | `documents/SDD/020_SDD_rule_monitoring/150_spec_repo_link.md` · 그 단위 `CHANGELOG.md`(2026-12-01 조정자 판단) — 물음 1 이 (다)라 hook 이 자리를 알리지 않아 고칠 규범이 없다 · [SR-249]<!--r749307026202--> 의 «도구가 사본의 규칙과 사전으로 돈다» 는 도구가 제 자리에서 데이터를 찾는 기존 설계로 이미 선다(실측 M1 — 사본의 `gen_tags.py` 가 요구 SR-84 를 풀었다) |
| **고칠 안만** | skill 열여섯(`doc-adopt` 밖)과 부속 여섯 파일의 `<ai_agent_skills>` 자리표 — 물음 1 이 (다)라 고치지 않는다 |
| **고칠 안만** | (가) 보조 — 시험 회차에서 marketplace 사본의 «Base directory» 줄이 서지 않으면 `hooks/session_handoff_notice.py` · `tests/test_hook_handoff_units.py` · `scripts/messages/ko.json` · `scripts/messages/en.json` 과 Phase 하나(`rule_monitoring/hooks`)가 «변경 대상» 으로 들어온다(물음 1) |
| **들이기 단계에서 고칠 공유 파일** | `documents/Project_Task.md`(진행 행 · 예정 셋 지우기 · 닫기) · 완료 이력 새 항목과 색인 · Phase 색인 네 벌 · `documents/Works/README.md` · Tag 사전 · 신선도 기준선(`documents/.doc_provenance.json`) · 체계 변경이력 색인(`documentation_system/CHANGELOG.md`) · 이행표(`documents/documentation_system/migration_table.md`) · `documents/Traceability.md` · 사슬 집계 |
| **손대지 않는 것** | 묶음 나(`aas_worker_20261201_2` · [Q-539](../../Project_Task/completed_811_840/entry_2026-12-01_q539_export_gate_stability.md)<!--r418535474518--> · Q-373)의 파일 — `scripts/export_public.py` · `tests/test_export_public.py` · `obsidian/tag-peek/` · `scripts/check_docs.py` 의 `D6` · `D37` · `R3` 처리 · 요구 [SR-84]<!--r447547107633--> 문장(물음 2 (가)일 때) · [ADR-0036](../../Decisions/0036_link_spec_repo_into_workspace.md)<!--r506130074308-->(박제) · 박제(지난 `walkthrough` · 완료 항목 · `public_release` 계획서) · 원래 작업 폴더 · 공개본 저장소 · 다른 저장소 |
| **제공 · 필요** | 제공 — 낱말 «plugin 자리»(GitHub marketplace 로 깐 규격 사본) · «두 줄 채택» · 자리표 `<ai_agent_skills>` 의 둘째 풀이(skill 자리의 두 단계 위) · 필요 — Claude 가 skill 본문 앞에 붙이는 «Base directory for this skill» 줄 · 요구 [SR-84]<!--r447547107633--> · [SR-89]<!--r482523507459--> · [SR-100]<!--r405296724713--> · 시나리오 [OC-0012]<!--r673771277108--> · [OC-0044]<!--r242783410934--> |
| **필요한 번호** | 시나리오 1 · 요구 1 · 설계 항목 1 ~ 2 · 시험 항목 1 · Phase 3 · 대기열 0 · ADR 1(`0047` · 장부 밖) — 받지 않았다 · 5 절 표 |
| **사슬 항목** | 새로 — `OC` 1 · `SR` 1 · `DD` 1 ~ 2 · `IT` 1 · 그대로 — 요구 [SR-84]<!--r447547107633-->(물음 2) · [SR-100]<!--r405296724713--> · 시나리오 [OC-0012]<!--r673771277108--> · [OC-0044]<!--r242783410934--> |
| **사슬 층 · 멈출 자리** | 0 실측 → 1 `Q-534` 한 줄 → 2 체계 [작은지시]<!--r330907604190--> → 멈춤 «`OCD` 승인» → 멈춤 «`SyRS` 승인»(ADR 함께) → 멈춤 «`SDD` 승인» → 코드 · skill · 안내 → 멈춤 «시험 계획 승인» → 시험 회차 → 판 · 들이기 — 6 절 |
| **판 올림 예측** | 올림 — 한 번 · 체계에 «작업 폴더 없이 되는 일» 이 하나 늘고(`Q-540`) 채택 길이 하나 는다(`Q-538`) · 번호는 들이기 차례 — 7 절 |
| **검사 무게** | 보통 — 코드를 고치지 않는다 · `skills/` 를 고쳐 13단계 회귀가 돈다 · 표면 검토는 `OCD` · `SyRS` · `SDD` · 시험 계획 넷 |
| **승인** | 사슬 문서(`OCD` · `SyRS` · `SDD` · 시험 계획) 승인 · 공개본 push · tag · 되돌리기 어려운 일은 사람이 이 창에 직접 · 작업 문서 승인 · 커밋 · 작은 판단은 조정자 AI 세션(사람 «둘 다 Q-375 처럼 (Recommended)») |
| **성격** | 조율형 `Works`([체계 §4.8.8]<!--r135776853986-->) — 묶음의 계획 · 실측 · 경위는 이 폴더 · 만드는 차례는 Feature 셋의 Phase |
| **자리 판정** | `doc-place` — 체계 · skill · hook · 배포는 계속 산다(`Implementation`) · 세 대기열 항목을 묶은 계획과 실측은 끝난다(`Works`) |
| **진척** | [work_task.md](work_task.md)<!--r269497028730--> · 결과는 [walkthrough](walkthrough.md)<!--r952635811330--> |
| **작성** | 2026-12-01 · Claude Opus 5.5(작업자 AI 세션 `aas-worker-20261201` · 묶음 가) |

---

## 1. 배경 · 목적 [Q-538](../../Project_Task/completed_811_840/entry_2026-12-01_q538_plugin_two_line_adoption.md)<!--r150123586866-->

- 2026-12-01 공개본 `ai-vv-dev` 가 공개됐다(완료 831). 사람이 aas 묶음 둘을 함께 열었다 — 가(이 묶음 · 쉬운 설치)와 나(내보내기 관문).
- **`Q-538`** — Claude 사용자가 `/plugin marketplace add <소유자>/ai-vv-dev` → `/plugin install ai-vv-dev` 두 줄로 채택까지 가게 한다. clone · `pwsh` · 설치기 없이.
  사람 «A 는 다음 작업으로»(조정자 전달 · `public_release` 계획서 9.13 절).
- **`Q-534`** — `skills/README.md` 32행이 «Antigravity/Codex 는 `install` 이 junction» 이라 적는다. 실제는 Antigravity 는 복사 · Codex 는 junction · Claude 는 plugin 이 원본을 읽는다.
  `Q-538` 이 그 줄을 다시 쓰므로 같은 묶음에 싣는다. [Q-534]<!--r427777863534-->
- **`Q-540`** — 대기열에 행 하나를 더하는 일이 «작은 지시» 인지 규격이 정하지 않았다. 사람 «가에 넣음 (Recommended)» — 이 묶음의 판 올림에 함께 싣는다.
- **목적** — Claude 사용자는 두 줄(과 PyYAML 한 줄)로 skill 이 스크립트를 찾고 검사가 도는 상태에 이른다.
  그 길이 요구 [SR-84]<!--r447547107633--> 와 어떻게 서는지를 사슬에 적는다.
  대기열 등록의 길을 규격 문장 하나로 닫는다.

## 2. 지금 무엇이 막나 — 읽은 것 (2026-12-01)

**확신도**: 문서 · 코드 읽기다. plugin 설치는 돌려 보지 않았다 — 4 절 실측이 그 자리다.

| # | 자리 | 지금 | 두 줄 채택에서 |
|:-:|---|---|---|
| B1 | skill 열일곱(`change-contract` · `doc-adopt` · `doc-coordinate` · `doc-edition` · `doc-impl` · `doc-language` · `doc-migrate` · `doc-ocd` · `doc-place` · `doc-sdd` · `doc-seed` · `doc-split` · `doc-syrs` · `doc-trace` · `doc-verify` · `doc-work` · `subtree-absorb`)과 부속 여섯(`change_contract.yaml` · `handover.md` · `code_map.md` · `split_verify.py` · `staleness_update.md` · `worker_side.md`) | 스크립트를 `python <ai_agent_skills>/scripts/…` 로 부른다 — 자리표는 «작업공간의 규격 저장소» 로 푼다 | plugin 사본은 `~/.claude/plugins/` 아래에 있고 작업공간에 없다 — AI 가 자리표를 풀 길이 없다 |
| B2 | `hooks/hooks.json` | 명령이 `${CLAUDE_PLUGIN_ROOT}` 로 자기 자리를 찾는다 | **이미 선다**(추정 — GitHub 원본 plugin 에서 hook 하나는 2026-10-28 Mac `M6` 에서 쟀다) |
| B3 | [doc-adopt §0]<!--r322428296055--> G1 | 전역 지침의 merge-block 표지를 본다 — 설치기만 심는다 | 늘 «아니오» → 설치기로 보낸다 |
| B4 | [doc-adopt §0]<!--r322428296055--> G2 | 작업공간에 규격 저장소 폴더가 있나 | 늘 «아니오» → 링크 · clone 으로 보낸다 |
| B5 | 요구 [SR-84]<!--r447547107633--> | «규격 저장소는 작업공간에 기본으로 포함된다 · 선택이 아니라 전제다» | 작업공간 밖의 사본만 있다 — 정면으로 부딪친다 |
| B6 | [ADR-0036](../../Decisions/0036_link_spec_repo_into_workspace.md)<!--r506130074308--> | 안 B(`${CLAUDE_PLUGIN_ROOT}` 를 skill 표기로)는 «보류» — 한 CLI 에서만 선다 | 안 B 를 쓰려면 새 ADR |
| B7 | PyYAML · 작업 원칙 merge-block · 출력 스타일 | 설치기가 놓는다 | plugin 이 깔 수 없다 — 빠진다 |
| B8 | `skills/README.md` 32행 | «Antigravity/Codex 는 `install` 이 junction» | 틀린 줄(Q-534) — 다른 네 자리(배포 설계 211행 · `directives/common.md` 40 ~ 41행 · 안내 `workflow.md` 107 ~ 108행 · `sync_all.ps1` 머리 주석)는 맞다 |

**본 것 · 막지 않는 것**: `scripts/` 의 `<ai_agent_skills>` 는 사용법 주석이다(`check_change_contract.py` · `check_doc_staleness.py` · `gen_surface_prompt.py` · `seed_docs.py`) — 스크립트는 제 자리에서 데이터를 찾는다(9.13 절 (a)).
`scripts/messages/ko.json` 427행 · 1790행은 사람에게 보이는 글이라 물음 1 의 답에 따라 함께 본다.

## 3. 범위

| 넣는다 | 넣지 않는다 |
|---|---|
| Claude 의 두 줄 채택 — skill 이 스크립트를 찾고 검사가 돈다 | Codex · Antigravity 의 plugin 설치(그 CLI 에 같은 길이 없다) |
| 두 줄 채택에서 빠지는 것을 «드러낸다»(doc-adopt · 지원 범위 안내) | 작업 원칙 · 출력 스타일을 plugin 이 심게 하기(물음 4 (나)일 때만 넣는다) |
| `Q-534` 한 줄 · `Q-540` 규격 문장 | 공개본 내보내기 · push · tag(묶음 나와 사람의 몫) |
| 시험 계획에 두 줄 채택 항목 하나 | 설치기(`install.ps1`) 길의 변경 |

## 4. 실측 먼저 — 0 걸음

설계를 고르기 전에 셋을 잰다. **공개본이 공개돼 GitHub 인증 없이 잴 수 있다**(9.13 절 (d)의 막힘이 풀렸다).

| # | 잴 것 | 어떻게 | 무엇을 가르나 |
|:-:|---|---|---|
| M1 | GitHub marketplace 로 깐 plugin 사본에 `scripts/` · `documents/documentation_system/` · `hooks/` 가 다 드나 | 빈 설정 폴더(`CLAUDE_CONFIG_DIR` 를 임시 폴더로)에서 `claude plugin marketplace add captainoh/ai-vv-dev` → `claude plugin install ai-vv-dev` → 사본 폴더를 연다 | 사본이 규격 저장소로 설 수 있나(물음 2) |
| M2 | skill 본문의 `${CLAUDE_PLUGIN_ROOT}` 가 풀리나 | 그 세션에서 skill 하나를 직접 부르고 모델이 받은 본문을 본다 | 물음 1 (나)가 서나 |
| M3 | `hook H1`(세션 시작)이 내는 줄이 모델 맥락에 실리나 · 그 안의 `${CLAUDE_PLUGIN_ROOT}` 가 사본 자리로 풀리나 | 같은 세션의 첫 맥락을 본다 | 물음 1 (가)가 서나 |

- 내려받기가 든다(공개본 · 수 MB 추정) — **사람의 허락을 받은 뒤** 돈다(물음 5).
- 결과는 진척의 «실측» 절에 적는다. 셋 중 하나라도 예상과 다르면 물음을 다시 올린다.

## 5. 필요한 번호 — 개수만 (받지 않았다)

| 계열 | 개수 | 무엇에 |
|---|:-:|---|
| 시나리오 `OC` | 1 | «Claude 사용자가 plugin 두 줄로 채택한다» — [OC-0012]<!--r673771277108--> 와 흐름이 다르다(clone · 배포기 · 링크가 없다) |
| 요구 `SR` | 1 | «Claude 에서 plugin 으로 깐 사본은 작업공간 밖이어도 규격 저장소로 선다 — 그 자리를 세션이 안다» — [SR-84]<!--r447547107633--> 를 넓히지 않는다 |
| 설계 항목 `DD` | 1 ~ 2 | 규격 자리 풀기(감시 설계 `150_spec_repo_link`) · 두 줄 채택의 배포 꼴(배포 설계 `030_deployer` — 기존 항목 고침으로 될 수 있다) |
| 시험 항목 `IT` | 1 | 두 줄 채택 — 빈 설정에서 skill 하나가 스크립트를 부르고 검사가 돈다 |
| Phase | 3 | `deploy/asset_sync` · `skills/doc_procedure` · `documentation_system/doc_rules` — (가) 보조가 들어오면 `rule_monitoring/hooks` 하나가 는다 |
| 대기열 `Q` | 0 | 셋을 닫는다 |
| ADR | 1 | 장부 밖 — 지금 다음 빈 번호는 `0047` 이다(조정자 AI 세션이 확인) |

물음 1 이 (나)이면 Phase 는 그대로이고 «변경 대상» 에 skill 열여섯과 부속 여섯이 더해진다. 물음 3 이 (나)이면 `OC` 는 0 이다.

## 6. 사슬 층마다의 변경과 멈출 자리 — 권고(물음 1 ~ 4)대로일 때

| 차례 | 무엇 | 층 | 멈춤 |
|:-:|---|---|---|
| 0 | 실측 M1 ~ M3 | — | 결과가 예상과 다르면 조정자 AI 세션에게 |
| 1 | `skills/README.md` 32행 — `Q-534` | skill 안내 | 없다(조정자 승인) |
| 2 | 체계 [작은지시]<!--r330907604190--> 에 대기열 등록 한 줄 · 용어표 — `Q-540` | 체계(규범 · 사슬 밖) | 조정자 AI 세션의 내용 검토(위임) |
| 3 | 새 시나리오 — 행위자 · Trigger · 흐름 · 어긋날 때(PyYAML 없음 · 작업 원칙 안 실림 · hook 이 안 돎) | `OCD` | **멈춤 «OCD 승인»(사람)** |
| 4 | 새 요구 · 출처 행 · 새 ADR(자리표를 «skill 자리의 두 단계 위» 로도 푼다 · ADR-0036 안 B 는 보류 그대로) | `SyRS` · ADR | **멈춤 «SyRS 승인»(사람 — ADR 을 함께 본다)** |
| 5 | 규격 자리 풀기 설계 항목 · 배포 표의 Claude 칸 · skill 범위의 자리표 뜻 | `SDD` | **멈춤 «SDD 승인»(사람)** |
| 6 | `skills/README.md` 의 자리표 풀이 한 줄 · `doc-adopt` G1 · G2 · 안내 넷 · Phase 셋 | 구현 | 없다(조정자 승인) |
| 7 | 두 줄 채택 시험 항목 | 시험 계획 | **멈춤 «시험 계획 승인»(사람)** |
| 8 | 시험 회차(빈 설정 세션) — marketplace 사본의 skill 에 «Base directory» 줄이 붙는지 함께 본다 · 결과는 박제 | 시험 결과 | 결과 보고(조정자) · 줄이 서지 않으면 (가) 보조를 더하고 다시 묻는다 |
| 9 | 판 · 들이기 · 마감 | — | 들이기 차례(조정자) |

**조율표**(2026-12-01 · 번호는 장부)

| Phase | 무엇 | 자리 |
|---|---|---|
| [Phase 16](../../Implementation/deploy/asset_sync/feature_task/phase_16.md)<!--r200525009351--> | 두 줄 채택 — 배포의 규칙 · 안내 · `Q-534` 배포 줄 | `Implementation/deploy/asset_sync` |
| [Phase 305](../../Implementation/skills/doc_procedure/feature_task/phase_305.md)<!--r902078697625--> | 자리표의 둘째 풀이 · `doc-adopt` G0 | `Implementation/skills/doc_procedure` |
| [Phase 213](../../Implementation/documentation_system/doc_rules/feature_task/phase_213.md)<!--r789198956804--> | 대기열 등록 예외 · 판(`Q-540`) | `Implementation/documentation_system/doc_rules` |

- **층마다 표면 검토를 턴 안에서 돌리고** 물음 · 지적의 내용을 보고에 담는다([doc-work §1.8]<!--r408603174538-->).
- 2 를 `OCD` 앞에 두는 까닭 — `Q-540` 은 사슬과 무관하고 작아, 사슬 멈춤 사이에 끼면 두 일이 한 보고에 섞인다.

## 7. 판 판정 예상

- **올림 한 번**(예상 `v8.330` — 묶음 나가 먼저 올리면 그 다음).
  - 근거: `Q-540` 이 체계에 «작업 폴더 없이 되는 일» 을 하나 더한다 — 따르는 저장소에서 달라진다([판올림판정]<!--r822839541044--> 둘째 갈래 · 전례 `v8.328`).
  - 근거: `Q-538` 은 채택 길을 더하고 `doc-adopt` 를 고친다 — 따르는 저장소의 문서 꼴은 그대로다.
  - 이행: 이행표 칸은 «이행 없음» 으로 예상한다 — 따르는 저장소가 바꿀 파일이 없다.
- 확신도: 예상이다 — 판정은 [doc-work §2.0.1]<!--r112445614290--> 대로 마감에 다시 한다.

## 8. 사람에게 물을 결정 — 파일 작업 «전» 에 한 번에

**답(2026-12-01 · 조정자 전달)**: 사람 «전부 권고 · 겹침 허용» — 물음 일곱 모두 (가)다. 물음 1 은 실측 M3 이 안 서면 다시 묻는다.
조정자 판단: 착수 들이기 때 예정 셋을 지우고 닻을 이 계획서 절 제목으로 옮긴다 · ADR 번호는 `0047`.
**바뀐 답(2026-12-01 · 조정자 전달)**: 물음 1 은 사람 «(다)로 바꿈» — 실측 M2 에서 셋째 길이 보였다(진척 «실측 2차» 절). 아래 물음 1 의 (다)다.

### 물음 1 — skill 이 plugin 사본의 스크립트를 어떻게 찾나

| 안 | 무엇 | 고치는 곳 | 대가 |
|---|---|---|---|
| **(가) 권고** | `hook H1`(세션 시작)이 작업공간에 규격 저장소가 없을 때 «`<ai_agent_skills>` = 그 plugin 자리» 한 줄을 맥락에 싣는다 — skill 글은 그대로 | hook 하나 · 메시지 · 시험 · skill 범위 설계의 자리표 뜻 | python 이 PATH 에 없으면 hook 이 안 돌아 skill 도 길을 잃는다(같은 python 이 스크립트에도 든다 — 새 대가는 작다) · 모델이 자리표를 바꿔 쳐야 한다 |
| (나) | skill 글에 `${CLAUDE_PLUGIN_ROOT}` 를 쓴다(ADR-0036 안 B 를 새 ADR 로 연다) | skill 열일곱 · 부속 여섯 | Codex · Antigravity 에는 그 표기가 글자 그대로 보인다 — 두 표기를 나란히 적어야 한다 · ADR-0036 을 뒤집는다 |

- 근거: (가)는 CLI 에 매이지 않는 글을 지키고([ADR-0036](../../Decisions/0036_link_spec_repo_into_workspace.md)<!--r506130074308--> 안 A 의 근거), Claude 가 이미 푸는 자리(hook 명령)만 쓴다.
- 확신도: (가)가 서는지는 실측 M3 이 가른다 — 모른다. M2 가 서고 M3 이 안 서면 (나)로 다시 묻는다.

**(다) — 정한 길(2026-12-01 · 사람 «(다)로 바꿈»)**

| 안 | 무엇 | 고치는 곳 | 대가 |
|---|---|---|---|
| **(다) 정함** | 자리표 `<ai_agent_skills>` 를 «작업공간의 규격 저장소 — 없으면 이 skill 자리의 두 단계 위» 로 푼다 · Claude 가 skill 본문 앞에 «Base directory for this skill» 을 붙이므로 AI 가 그 자리를 안다 · skill 글 · hook 은 그대로 | skill 범위 설계의 자리표 뜻 · `skills/README.md` 한 줄 | 그 줄이 Claude 의 동작이라 판이 바뀌면 사라질 수 있다 · 작업공간에 규격 저장소가 있으면 그쪽이 먼저다 |

- 근거: 실측 M3 · M2(진척 «실측 2차» 절) — hook 줄도 서지만, hook 은 문서 체계 밖에서 말하지 않아 채택 전 저장소에서는 문턱을 옮겨야 한다. (다)는 hook · python 에 기대지 않는다.
- 확인 조건(조정자 권고의 꼴 «(다)로 바꾸고, (가)는 시험 회차 결과에 따라 보조로만 둔다»): «Base directory» 줄은 시험용 plugin 과 directory 원본 plugin 에서만 보았다 — 시험 회차(6 절 차례 8)에서 marketplace 사본의 skill 로 다시 본다. 서지 않으면 (가)를 보조로 더하고 머리글의 «고칠 안만» 둘째 행이 «변경 대상» 으로 옮겨진다.

### 물음 2 — 요구 [SR-84]<!--r447547107633--> 와의 관계

| 안 | 무엇 |
|---|---|
| **(가) 권고** | SR-84 는 그대로 두고 새 요구 하나 — «Claude 에서 plugin 으로 깐 사본은 작업공간 밖이어도 규격 저장소로 선다 · 그 자리를 세션이 안다» · SR-84 와 축이 다르다고 적는다(작업공간 «안» 의 전제 대 «밖» 의 대체) |
| (나) | SR-84 를 고쳐 «작업공간에 있거나 plugin 으로 깔렸다» 로 넓힌다 |

- 근거: `doc-syrs` 는 넓히지 않고 신설한다. SR-84 를 넓히면 «포함» 이 두 뜻이 되어 [SR-89]<!--r482523507459--> · [SR-100]<!--r405296724713--> 의 판정이 흐려진다(SR-100 이 같은 이유로 신설됐다).

### 물음 3 — 운용 시나리오

| 안 | 무엇 |
|---|---|
| **(가) 권고** | 새 시나리오 하나 — 두 줄 채택(행위자: 사람 · AI · 도구 · clone 과 배포기가 없다) |
| (나) | [OC-0012]<!--r673771277108--> 에 갈래 흐름을 더한다 |

- 근거: OC-0012 의 흐름 1 ~ 3(clone · 배포기)이 통째로 없다 — 갈래로 붙이면 일곱 걸음 중 셋이 «해당 없음» 이 된다.

### 물음 4 — «채택까지» 의 끝 — 두 줄로 빠지는 것을 어떻게 하나

| 안 | 무엇 |
|---|---|
| **(가) 권고** | 끝은 «skill 이 스크립트를 부르고 검사가 돈다» 다 · PyYAML 은 안내에 한 줄(`pip install pyyaml`)로 · 작업 원칙 · 출력 스타일이 안 실리는 것은 `doc-adopt` 와 지원 범위 안내가 «알려진 한계» 로 드러낸다 — 설치기 길로 가면 다 실린다 |
| (나) | `hook H1` 이 작업 원칙도 맥락에 싣는다 — 두 줄만으로 원칙까지 |

- 근거: (나)는 매 세션 맥락에 원칙 전문(수십 KB)을 싣는다 — 전역 지침 적재와 겹치면 두 번 실린다. 범위가 이 묶음의 두 배다.
- 확신도: 원칙 없이 skill 이 어디까지 맞게 도는지는 시험 회차에서 처음 본다 — 모른다.

### 물음 5 — 실측 M1 ~ M3 을 누가 어디서

| 안 | 무엇 |
|---|---|
| **(가) 권고** | 이 세션이 이 Windows 장치에서 빈 설정 폴더(임시)로 `claude plugin …` 명령을 돌려 공개본을 받는다 — 사람의 허락을 받은 뒤 · 끝나면 임시 폴더를 지운다 |
| (나) | 사람이 빈 설정 세션에서 두 줄을 쳐 보고 결과를 전한다 |

- 근거: 명령형(`claude plugin marketplace add` · `install`)은 대화 창 없이 돈다 — 사람의 손이 들지 않는다. 내려받기라 허락은 든다.

### 물음 6 — 판

| 안 | 무엇 |
|---|---|
| **(가) 권고** | 묶음 전체에 판 올림 한 번 — `Q-540` 과 `Q-538` 을 한 판에 싣는다 |
| (나) | 두 번 — `Q-540` 을 먼저 들이고 따로 올린다 |

- 근거: 사람 «가에 넣음 (Recommended)» 이 «가의 판 올림에 함께 싣는다» 였다. 다만 `Q-538` 이 사슬 멈춤 넷을 지나 오래 걸리면 `Q-540` 이 그만큼 묶인다 — 그때 (나)로 다시 묻는다.

### 물음 7 — `Q-540` 의 방안 [Q-540]<!--r204089825487-->

| 안 | 무엇 |
|---|---|
| **(가) 권고** | 대기열 등록을 [작은지시]<!--r330907604190--> 의 명시 예외로 둔다 — «대기열(`Project_Task.md` «예정»)에 행 하나를 더하는 일은 조건 3 이 아니어도 작은 지시다 · 규범 · 결정을 담지 않는 행일 때» |
| (나) | 조건 3 을 «규범을 바꾸지 않는 행 더하기» 까지 넓힌다 |
| (다) | 대기열 등록도 작업 폴더를 연다 |

- 근거: 그 규칙의 «왜 4 가 있나» — 판 판단을 적을 자리가 없는 일을 막는다. 대기열 등록은 체계 · 검사기를 고치지 않아 판 판단이 없다.
  «왜 완료 이력이 없나» — 남는 것이 커밋 하나이고 그 메시지가 사람의 원문을 갖는다. 등록이 바로 그 꼴이다(`a688c1b2` · `87ee1227`).
- (나)는 모든 문서의 «행 더하기» 로 새어 나간다 — 경계가 다시 흐려진다(2026-11-26 사고의 꼴). (다)는 전례 여럿을 거꾸로 돌리고 등록마다 작업 문서 셋이 생긴다.

## 9. 따르는 저장소에 닿는 것

| 무엇 | 닿는 곳 |
|---|---|
| 판 올림 | 따르는 저장소마다 판 따라가기(skill `doc-edition`) — 이행표 «이행 없음» 이면 판 표기만 |
| `Q-540` | 따르는 저장소의 대기열 등록이 규격으로 작은 지시가 된다 — `cloudflare_proj` 의 `Q-24` 꼴이 전례에서 규칙으로 선다 |
| `doc-adopt` · 안내 | 새로 채택하는 저장소가 두 줄 길을 받는다 · 이미 채택한 저장소는 바뀌지 않는다 |
| 자리표의 둘째 풀이 | 작업공간에 규격 저장소가 있으면 그쪽이 먼저다(물음 1 (다)) — 지금 장치의 세션에는 보이는 차이가 없다 |
| 공개본 | 들인 뒤의 내보내기 · push · tag 는 이 묶음 밖 — 사람과 묶음 나의 몫 |

## 10. 검증 · 되돌리기

- 검증: `check_all` 전 단계 · 표면 검토 넷 · 시험 회차(빈 설정 세션에서 두 줄 → skill 하나가 스크립트를 부른다 → `check_docs` 가 돈다).
- 되돌리기: Phase 마다 커밋이 하나 이상이라 그 커밋을 되돌린다. 자리표의 둘째 풀이는 `skills/README.md` 한 줄과 설계 한 문장을 걷으면 된다. 판 올림은 들이기 커밋에 묶인다.

## 11. 결과 (2026-12-01)

- 들였다 — 판 `v8.330`(이행 없음) · 완료 [832차](../../Project_Task/completed_811_840/entry_2026-12-01_q538_plugin_two_line_adoption.md)<!--r150123586866--> 가 대기열 셋의 닻을 이었다(1 절 제목 · 1 절 `Q-534` 줄 · 8 절 물음 7 제목에서 옮겼다).
- 물음 1 은 (다)로 갔다 · 시험 [IT-53]<!--r577045571424--> 은 부분 회차 — 남은 몫은 대기열 · 계획대로 되지 않은 것은 [결과 보고](walkthrough.md)<!--r952635811330--> 1 절.

## 변경이력

- **2026-12-01 (9차)** — 닫았다 — 11 절 «결과» · `status: closed` · 대기열 셋의 닻을 완료 항목으로 옮겼다(조정자 «들이기 단계 시작» · 사람 위임 · Claude Opus 5.5).

- **2026-12-01 (8차)** — 머리글 «변경 대상» 에서 `150_spec_repo_link.md` · 그 `CHANGELOG.md` 를 «걷은 것» 으로 · `documents/SDD/030_SDD_skills.md` · `documents/Implementation/skills/doc_procedure/feature_plan.md` 를 더함(조정자 판단 · Claude Opus 5.5).

- **2026-12-01 (7차)** — 머리글 «변경 대상» 에 `documents/Guide/adopt_in_new_workspace.md` 를 더함 — 채택 안내가 시나리오별 절이라 두 줄 길이 빠진다(조정자 판단 · Claude Opus 5.5).

- **2026-12-01 (6차)** — 머리글 «변경 대상» 에 `documents/Guide/invocation_map.md` 를 더함 — 신선도가 `OCD` 변경으로 짚었고, 그 표가 시나리오마다 진입점을 적는다(조정자 판단 · Claude Opus 5.5).

- **2026-12-01 (5차)** — 머리글 «변경 대상» 에 `OCD` 진입 파일을 더함 — 새 시나리오의 번호를 §3.3 행이 나열한다(조정자 판단 · Claude Opus 5.5).

- **2026-12-01 (4차)** — 물음 1 을 (다)로 — 사람 «(다)로 바꿈»(조정자 전달) · 8 절에 (다)와 확인 조건 · 머리글 «변경 대상» 에서 (가)에만 쓰이던 hook · 시험 · 메시지 두 벌과 Phase 하나를 걷고 «고칠 안만» 에 보조로 남김 · 5 · 6 · 9 · 10 절을 맞춤(Claude Opus 5.5).

- **2026-12-01 (3차)** — 착수 들이기 — 대기열 `Q-538` · `Q-534` · `Q-540` 의 예정 칸을 지우고 그 닻을 1 절 제목 · 1 절 `Q-534` 줄 · 8 절 물음 7 제목으로 옮겼다(조정자 «착수 차례» · Claude Opus 5.5).

- **2026-12-01 (2차)** — 8 절에 사람의 답(«전부 권고 · 겹침 허용» · 조정자 전달)과 조정자 판단 둘 · 머리글 «판 올림 예측» 을 장부가 읽게 «올림» 으로 시작(Claude Opus 5.5).

- **2026-12-01** — 착수(계획 단계) — 대기열 셋의 근거를 읽고 막힘 여덟(B1 ~ B8) · 실측 셋 · 번호 개수 · 사슬 멈춤 넷 · 판 예상 · 물음 일곱을 적었다(조정자 지시 «aas 묶음 «가» — 쉬운 설치(Q-538 · Q-534 · Q-540) 계획 단계» · 사람 «가·나 병렬로» · Claude Opus 5.5).

## 용어 요약표

| 용어 | 쉬운 설명 |
|---|---|
| 두 줄 채택 | Claude 에서 `/plugin marketplace add` 와 `/plugin install` 두 줄로 이 체계를 쓰기 시작하는 길 — clone · 설치기 없이 |
| plugin 자리 | GitHub marketplace 로 깔 때 Claude 가 사본을 두는 폴더 — 작업공간 밖이다 |
| 자리표 `<ai_agent_skills>` | skill 글이 스크립트를 부를 때 쓰는 빈칸 — AI 가 규격 저장소 경로로 바꿔 친다 |
| `${CLAUDE_PLUGIN_ROOT}` | Claude 가 hook 명령 등에서 plugin 자리로 바꿔 주는 변수 |
| 작은 지시 | 작업 폴더 없이 결과 커밋만 남기는 일 — 경계는 체계 [작은지시]<!--r330907604190--> |
| 착수 들이기 | 함께 연 묶음이 «진행 중» 한 줄을 원래 작업 폴더에 먼저 넣는 일 |
| 실측 | 문서가 아니라 실제로 돌려 본 결과 |
