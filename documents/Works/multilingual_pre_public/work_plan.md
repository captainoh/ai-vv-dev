---
type: work_plan
updated: 2026-11-20
status: closed
tag: t348510132018
---

# 묶음 Q-509-1 — 다국어 지원의 공개 전 몫 · 계획

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **대기열** | `Q-509 의 일부` — 묶음 1(공개 전 몫)만 · 묶음 2(표시 언어) · 묶음 3(문서 언어)은 이 계획 밖 |
| **변경 대상** | `directives/common.md`(9행 «한국어로 응답한다.» → 사용자의 언어로 답한다) |
| **변경 대상** | `profiles/claude/output-styles/readable-explanatory.md`(8행 «한국어로 답한다.» → 사용자의 언어로 · 나머지 형식 규칙은 그대로) |
| **변경 대상** | `README.md`(영어 진입 — Quick Start 3줄 + 링크 · 문서 언어 안내) |
| **변경 대상** | `documents/Guide/install.md`(영어 Quick Start 절 하나 · 변경이력 한 줄) · `documents/Guide/verify.md`(영어 Quick Start 절 하나 · 변경이력 한 줄) |
| **변경 대상** | `skills/change-contract/SKILL.md` · `skills/doc-adopt/SKILL.md` · `skills/doc-coordinate/SKILL.md` · `skills/doc-edition/SKILL.md` · `skills/doc-impl/SKILL.md` · `skills/doc-language/SKILL.md` · `skills/doc-migrate/SKILL.md`(각 `description` 의 영어 «When to use») |
| **변경 대상** | `skills/doc-ocd/SKILL.md` · `skills/doc-place/SKILL.md` · `skills/doc-sdd/SKILL.md` · `skills/doc-seed/SKILL.md` · `skills/doc-split/SKILL.md` · `skills/doc-syrs/SKILL.md` · `skills/doc-trace/SKILL.md`(각 `description` 의 영어 «When to use») |
| **변경 대상** | `skills/doc-verify/SKILL.md` · `skills/doc-work/SKILL.md` · `skills/pandoc-slide-optimizer/SKILL.md` · `skills/pilot-hello/SKILL.md` · `skills/subtree-absorb/SKILL.md` · `skills/wiki-compile/SKILL.md` · `skills/wiki-consult/SKILL.md`(각 `description` — 영어 «When to use» 가 이미 있으면 그대로) |
| **변경 대상** | `documents/Implementation/skills/doc_procedure/feature_task/`(새 Phase 한 편 — 번호는 장부) · `documents/Implementation/skills/doc_procedure/feature_plan.md`(변경이력 한 줄) |
| **변경 대상** | `documents/Implementation/deploy/profile_bootstrap/feature_task/`(새 Phase 한 편 — 번호는 장부) · `documents/Implementation/deploy/profile_bootstrap/feature_plan.md`(변경이력 한 줄) |
| **변경 대상** | `documents/Works/multilingual_pre_public/work_plan.md` · `documents/Works/multilingual_pre_public/work_task.md` · `documents/Works/multilingual_pre_public/walkthrough.md` |
| **고치지 않는 것** | 요구 `SR-145` · `SR-146`(묶음 2 · 3 이 철회를 다룬다) · 출력 스타일의 한국어 형식 규칙(제목 · `확신도:` 라벨 — 묶음 2) · `scripts/check_answer.py`(묶음 2) · 작업공간 템플릿 `profiles/workspace/CLAUDE.template.md`(응답 언어 줄이 없다) |
| **들이기 단계에서 생성기가 맞출 파일** | `documents/Implementation/skills/doc_procedure/feature_task.md` · `documents/Implementation/deploy/profile_bootstrap/feature_task.md`(Phase 색인) · `documents/Tag.md` · `documents/documentation_system/Tag.md` · `documents/Works/README.md`(Works 색인) |
| **들이기 단계에서 고칠 공유 파일** | `documents/Project_Task.md`(Q-509 칸 — 진행 중 · 일부 · 그리고 새 대기열 행 하나 — `Q-512` Obsidian plugin 화면 글자의 다국어화(장부 발급) · 이 묶음 변경과 «따로 커밋») · `documents/.doc_provenance.json` · `.ledger/root/`(장부) |
| **제공 · 필요** | 제공 — 없음(문장만 바꾼다) · 필요 — `install/sync_all.ps1` · `install/install.ps1` 의 directives merge-block 배포 |
| **사슬 항목** | 없음 — 운용 · 요구 · 설계 · 시험 계획 어디에도 응답 언어 · README · description 문장을 정한 항목이 없다(2026-11-20 `git grep` «한국어로 응답 · 한국어로 답 · 응답 언어» 0건) · 경계 `SR-145` · `SR-146` 은 건드리지 않는다 |
| **판 올림 예측** | 안 올림(추정) — 규격 · 검사기를 고치지 않는다. 따르는 저장소의 검사 결과 · 쓸 수 있는 꼴이 그대로다. 판정은 들이기 때 «결과» 에 한 줄 |
| **검사 무게** | 중간 — `check_all`(회귀는 `skills/` 가 바뀌어 돈다) · `install/sync_all.ps1`(SKILL.md 가 바뀐다 · 생성기 뒤 `check_all` 앞) |
| **조율** | 자리가 둘이라 조율형이다([체계 §4.8.8]<!--r135776853986-->) — 아래 «조율표» · 자리 판정은 `doc-place`(2026-11-20 — 둘 다 계속 사는 Feature 라 Phase 는 그쪽 · 묶음 계획 단계라 계획서는 `Works/`) |
| **재료** | [Q-509](../../Project_Task/completed_781_810/entry_2026-11-23_q509_notices_records_language.md)<!--r753184697201--> · 조정자 분석(저장소 밖 · 사람이 지정할 때 남긴다) |
| **진척** | [work_task.md](work_task.md)<!--r113676979125--> · 결과는 [walkthrough](walkthrough.md)<!--r505030756244--> |

**최종 업데이트:** 2026-11-20 · **작성자:** Claude (Opus 5.5) · 작업자 AI 세션 `aas-worker-20261120-e`

---

## 1. 배경 · 목적

**공개 저장소를 받은 사람이 설치하면 그 사람의 모든 AI CLI 가 한국어로 답한다.**
`directives/common.md` 9행 «한국어로 응답한다.» 가 Claude · Antigravity · Codex 의 전역 지침에 merge-block 으로 들어가고,
출력 스타일 8행 «한국어로 답한다.» 가 Claude 의 매 턴에 환기된다.
들어가는 길(루트 `README.md` · `Guide/`)도 한국어뿐이고, skill description 의 «사용 시점» 이 한국어뿐이라 영어 대화에서 skill 을 고르기 어렵다(정도는 재지 않았다 · 추정).

**목적은 Q-509(다국어 지원) 가운데 공개 «전» 에 있어야 할 몫만 먼저 들이는 것이다.**
경계를 뒤집는 묶음 2 · 3 과 떼어, 사슬 문서 없이 들일 수 있는 것만 담는다.

## 2. 범위

| 포함 | 제외 |
|------|------|
| 응답 언어 줄 둘(지침 · 출력 스타일) | 출력 스타일의 나머지 한국어 형식 규칙 · 답변 측정기 — 묶음 2 |
| 루트 `README.md` 영어 진입 | 규격 문서 번역 — `SR-144` 경계 그대로 |
| `Guide/install.md` · `verify.md` 의 영어 Quick Start | 나머지 `Guide/` — 한국어 정본에 링크 |
| skill description 21개의 영어 «When to use» | skill 본문 — 한국어 하나(사람 결정) |
| `sync_all` 배포 | 설치 · hook · 검사 메시지 — 묶음 2 · 구조 표현 — 묶음 3 |

## 3. 설계 판단

| 판단 | 대안 | 택한 이유 |
|------|------|-----------|
| 응답 언어는 «사용자의 언어로 답한다» 만 둔다 | 「한국어로」를 작업공간 부록 A 에 남긴다 | 사람 결정 «권고 가를 수용» — 한국어로 말하면 한국어로 답하므로 이 작업공간의 동작이 거의 같고 고칠 곳이 하나다 · 부록 A 는 저장소 밖 파일이라 작업공간마다 따로 적어야 한다 |
| 루트 README 는 Quick Start 3줄 + 링크 | 영어 설명을 길게 | 루트 README 는 절차 정본이 될 수 없다([체계 §4.12.2]<!--r242670707620-->) — 절차는 `Guide/` 가 갖는다 |
| Guide 는 install · verify 에 영어 Quick Start 절만 | Guide 전부를 영어로 한 벌 더 | 두 벌은 반드시 어긋난다 · 나머지는 한국어 정본으로 링크 |
| description 은 영어 «When to use» 를 앞 영어 문장 뒤에 덧붙인다 | 한국어 사용 시점을 영어로 옮겨 바꾼다 | 한국어 대화의 skill 선택을 해치지 않는다 · Q-375 결정 9(한·영 병기)를 넓히는 것이다 |

## 4. 영향 범위 (연관 코드)

| 대상 | 영향 | 조치 |
|------|------|------|
| 이 장치의 전역 지침(`~/.claude/CLAUDE.md` · `~/.gemini/GEMINI.md` · `~/.codex/AGENTS.md`) | `sync_all` → `install.ps1` 이 merge-block 을 다시 쓴다 | 저장소 밖 쓰기다 — **적용은 사람에게 다시 묻는다**(조정자 알림 · 2026-11-20) |
| skill description 길이 | 덧붙이면 길어진다 — 지금 최대 893자(`doc-edition`) · 884자(`doc-coordinate`) | CLI 마다 상한을 먼저 확인한다(아래 물음 2) |
| Codex · Antigravity 사본 | description 이 함께 배포된다 | `sync_all` 뒤 `check_all` 13단계가 사본을 대조한다 |
| 출력 스타일 | 8행만 바뀌고 나머지 규칙은 한국어 라벨을 그대로 쓴다 | 영어 사용자에게 어색한 라벨은 묶음 2 몫으로 남긴다 |

## 5. 물음 — 작업 단계 전에 사람이 정한다

| # | 물음 | 권고 |
|:-:|---|---|
| 1 | 들이기 뒤 `sync_all` 로 이 장치의 전역 지침 세 파일에 쓰는 것을 허락하나 | **정함** — 사람 «허락»(2026-11-20) |
| 2 | description 상한에 걸리는 skill 은 어떻게 하나 — 근거는 아래 «상한 확인» | **정함** — 사람 «권고대로»(2026-11-20 · `when_to_use` 필드는 쓰지 않는다): «When to use» 를 한 문장 ≤ 120자로 · 핵심 쓰임을 앞에 둔다 · 1,024자를 넘으면 그 skill 의 한국어 사용 시점을 줄인다 |

**상한 확인**(2026-11-20 · 공식 문서를 하위 에이전트가 읽었다 — 단위가 글자인지 바이트인지는 어느 문서도 밝히지 않는다)

| CLI | 문서가 말하는 것 | 출처 |
|---|---|---|
| Claude Code · Agent Skills 규격 | `description` 은 1~1,024자 · Claude Code 는 목록에서 `description` + `when_to_use` 를 1,536자에서 자른다 · 목록 전체 예산은 문맥 창의 1% · 넘치면 덜 쓰는 skill 의 설명부터 뺀다 | agentskills.io/specification · code.claude.com/docs/en/skills |
| Codex | 필드 상한은 문서에 없다 · 목록 예산은 문맥 창의 2%(모르면 8,000자) · 많으면 설명을 줄인다 — «핵심 쓰임과 트리거 낱말을 앞에» | learn.chatgpt.com/docs/build-skills |
| Gemini CLI · Antigravity | 상한이 문서에 없다 · Antigravity 전용 문서는 찾지 못했다 | geminicli.com/docs/cli/creating-skills |

- **결과**: 지금 최대 893자(`doc-edition`)라 1,024자까지 여유가 131자다. 덧붙이는 영어가 길수록 목록 예산에서 설명이 빠질 위험도 함께 커진다.
- **열린 갈래**: Claude Code 는 `when_to_use` 필드를 따로 받는다 — 그쪽에 두면 `description` 은 그대로지만 Codex · Gemini 가 읽는지는 문서에 없다(확인 전).

## 6. 검증 계획

| # | 항목 | 통과 기준 |
|---|------|-----------|
| V1 | 응답 언어 | 새 세션에서 영어로 물으면 영어로 · 한국어로 물으면 한국어로 답한다(사람 확인) |
| V2 | description 길이 | 21개 모두 CLI 상한 안 — 잰 값을 진척에 남긴다 |
| V3 | 문서 검사 | `check_all` 에서 새 지적 0 · 회귀 시험 통과 |
| V4 | 배포 사본 | `sync_all` 뒤 Codex · Antigravity 사본이 원본과 같다(`check_all` 13단계) |
| V5 | README · Guide | 링크가 풀린다 · 루트 README 가 [체계 §4.12.2]<!--r242670707620--> 꼴(Quick Start 3줄 + 링크)이다 |

## 7. 되돌리기

커밋을 되돌리고(`git revert`) `sync_all` 을 다시 돌린다 — 전역 지침의 응답 언어 줄이 원래대로 돌아온다.

## 결과

- **완료 789차** · 판 그대로(`v8.315` 위) — 규격 · 검사기 · 설정 열쇠를 고치지 않았다([판올림판정]<!--r822839541044-->) · 따르는 저장소 할 일 없음.
- 계획대로 되지 않은 것은 [결과 보고](walkthrough.md)<!--r505030756244--> 가 갖는다.

## 조율표

| Phase | 무엇 | 자리 |
|---|---|---|
| 1 | skill description 21개의 영어 «When to use» | [doc_procedure 계획서](../../Implementation/skills/doc_procedure/feature_plan.md)<!--r682138365086--> 의 Phase 276(장부 발급 `Phase-skills.doc_procedure-276`) |
| 2 | 지침 · 출력 스타일의 응답 언어 줄 | [profile_bootstrap 계획서](../../Implementation/deploy/profile_bootstrap/feature_plan.md)<!--r580529733832--> 의 Phase 22(장부 발급 `Phase-deploy.profile_bootstrap-22`) |
| 3 | 루트 `README.md` · `Guide/install.md` · `Guide/verify.md` | 이 계획서 — 문서 몫 |

## 결정

| 날짜 | 사람의 원문 | 무엇을 정했나 |
|---|---|---|
| 2026-11-20 | «(1) 영어 지원 범위는 2-다 까지로 결정. (2) Q-375와 별도로 대기열에 등록.» · «세 축으로 간다» · «Q-375 판정 때» | Q-509 의 범위 · 축 · 트리거 |
| 2026-11-20 | «(1) Q-509 문구: 넣는다.» | skill 본문 · 규격 문서는 한국어 하나 |
| 2026-11-20 | «먼저 따로» | 묶음 1 을 묶음 2 · 3 과 떼어 먼저 들인다 |
| 2026-11-20 | «묶음 1 지금 열기» | 트리거(Q-375 판정) 전에 묶음 1 을 연다 |
| 2026-11-20 | «권고 가를 수용» | 응답 언어는 «사용자의 언어로» 만 둔다 — 「한국어로」를 부록 A 에 남기지 않는다 |
| 2026-11-20 | «언어설정이 장치마다가 안이라, git project별로 이루어져야 할 것으로 보임.» · «권고 다) 수용» | 표시 언어는 project 기본(커밋되는 설정) + 개인 덮어쓰기(git 밖) — 묶음 2 몫 · 대기열 Q-509 칸의 «사용자 · 장치 · 설치 때 고른다» 는 묶음 2 계획 때 고친다 · 이 묶음의 범위는 그대로 |
| 2026-11-20 | «권고대로» | description 은 1,024자 안에서 영어 «When to use» 한 문장(≤ 120자)을 앞쪽 영어 문장 바로 뒤에 더한다 · `when_to_use` 필드는 쓰지 않는다(계획서 물음 2) |
| 2026-11-20 | «(1) 정할 물음 : 권고안으로 채택.» | 묶음 2 몫(이 계획 밖 · 묶음 2 계획서로 옮긴다): project 밖 출력(설치)은 `-Language` 인자 · 없으면 en / 열쇠가 없으면 `doc_language` · 그것도 없으면 ko / 카탈로그는 JSON 한 벌 / en 문장은 AI 가 쓰고 사람이 표본 확인 |
| 2026-11-20 | «묶음2의 계획서는 묶음1이 완료된 후에 진행하는 것으로 한다.» | 묶음 2 계획서는 이 묶음을 닫은 뒤에 쓴다 |
| 2026-11-20 | «따로 대기열로» | Obsidian plugin(`obsidian/chain-review`) 화면 글자의 다국어화는 묶음 2 밖 새 대기열 항목 — 이 묶음의 들이기에 따로 커밋으로 등록(조정자 판단) |
| 2026-11-20 | «허락» | 들이기 뒤 `sync_all` 이 이 장치의 전역 지침 세 파일에 쓴다(계획서 물음 1) |

## 변경이력

- **2026-11-20 (2차)** — 닫았다 — «결과» 절(Claude Opus 5.5).

- **2026-11-20** — 최초 작성(계획 단계 · 커밋하지 않음 — 조정자 지시: «변경 대상» · «사슬 항목» · «판 올림 예측» 을 채워 장부 schedule 에 넣는다 · 둘째 물결).

## 용어 요약표

| 용어 | 쉬운 설명 |
|---|---|
| 묶음 1 | Q-509 가운데 공개 «전» 에 들일 몫 — 응답 언어 줄 · README · Guide 진입 · description |
| merge-block | 남의 설정 파일에 우리 블록만 끼워 넣는 마커 구간 |
| When to use | skill 을 언제 부르는지 적은 영어 문장 — 영어 대화에서 skill 을 고를 때 쓰인다 |
| 조율형 | 한 작업의 몫이 둘 이상의 자리에 갈려 계획을 한곳에 두고 각 자리로 잇는 꼴 |
| 둘째 물결 | 겹치는 앞 작업이 들어간 뒤에 시작하는 차례 |
