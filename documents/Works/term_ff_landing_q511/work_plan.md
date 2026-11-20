---
type: work_plan
updated: 2026-11-20
status: closed
tag: t827425986336
---

# fast-forward 와 들이기의 표기를 하나로 맞춘다(`Q-511`) — 계획

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **대기열** | `Q-511` — 칸 전체를 다룬다 |
| **이 가지** | `aas-worker-20261120-g` · 바탕 `main` `5a9ee06c` · 판 `v8.314` |
| **변경 대상** | 사슬 — `documents/OCD/000_OCD_ai_agent_skills/070_work_split.md` · `documents/SyRS/000_SyRS_ai_agent_skills/011_compliance_watch.md` · `documents/SyRS/000_SyRS_ai_agent_skills/014_anchor_scope.md` · `documents/SyRS/000_SyRS_ai_agent_skills/030_boundary.md` · `documents/SyRS/000_SyRS_ai_agent_skills/070_sources.md` · `documents/SyRS/CHANGELOG.md` · `documents/OCD/CHANGELOG.md` · `documents/SDD/010_SDD_deploy/130_applicator.md` · `documents/SDD/010_SDD_deploy/140_exporter.md` · `documents/SDD/020_SDD_rule_monitoring.md` · `documents/SDD/020_SDD_rule_monitoring/210_queue_number.md` · `documents/SDD/020_SDD_rule_monitoring/250_number_ledger.md` · `documents/SDD/030_SDD_skills.md` · `documents/SDD/030_SDD_skills/010_scope.md` · `documents/SDD/030_SDD_skills/050_procedures.md` · `documents/SDD/030_SDD_skills/055_coordinate.md` · `documents/SDD/050_SDD_tag_tool/030_scope_modes.md` · `documents/SDD/040_SDD_documentation_system/033_absorb.md` · `documents/SDD/040_SDD_documentation_system/034_generated.md`(SDD 층에서 더함 — 셈이 «들이는» 을 갱신형 들이기 목록에서 놓쳤다 · 장부가 계획 밖으로 알렸다) · `documents/SDD/010_SDD_deploy/CHANGELOG.md` · `documents/SDD/020_SDD_rule_monitoring/CHANGELOG.md` · `documents/SDD/030_SDD_skills/CHANGELOG.md` · `documents/SDD/040_SDD_documentation_system/CHANGELOG.md` · `documents/SDD/050_SDD_tag_tool/CHANGELOG.md`<br>규격 본문 — `documents/documentation_system/042_non_chain.md` · `documents/documentation_system/050_format.md` · `documents/documentation_system/052_reference.md`<br>그 밖 갱신형 — `documents/glossary.md` · `documents/Guide/landing_and_fast_forward.md` · `documents/Guide/public_export.md` · `documents/Guide/invocation_map.md` · `documents/Guide/system_internals.md` · `documents/README.md` · `documents/Implementation/deploy/public_export/feature_plan.md` · `documents/Implementation/skills/doc_procedure/feature_plan.md` · `documents/Implementation/documentation_system/doc_rules/feature_plan.md` · `documents/Works/public_release/work_plan.md` · `skills/doc-coordinate/SKILL.md` · `skills/doc-coordinate/references/handover.md` · `skills/doc-work/references/worker_side.md` · `profiles/workspace/CLAUDE.template.md` · `profiles/workspace/CHANGELOG.md`<br>코드 · 시험(주석 · 문자열만) — `scripts/number_ledger.py` · `scripts/spec_worktree.py` · `tests/test_number_ledger.py`<br>이 일 — `documents/Works/term_ff_landing_q511/work_plan.md` · `documents/Works/term_ff_landing_q511/work_task.md` · `documents/Works/term_ff_landing_q511/walkthrough.md` |
| **들이기 단계에서 고칠 공유 파일** | `documents/Project_Task.md`(`Q-511` 닫기) · 완료 이력과 새 완료 항목 · 구간 색인 · `documents/Works/README.md` · `documents/Tag.md` · `documents/documentation_system/Tag.md` · `documents/Traceability.md` · `documents/.doc_provenance.json` · 경고 기준선 · `documents/metrics.md` — 모두 생성기로만 |
| **제공 · 필요** | 제공 — 작업 원칙 `WP-30` 사례 사전 한 행(낱말 `들이다`) · 용어집 행 이름 `fast-forward` · 필요 — 없다(새 명령 · 함수 · 열쇠 없음) |
| **사슬 항목** | 고침(낱말만 · 뜻은 그대로) — 시나리오 `OC-0041` 언저리(`070`) · 요구 `SR-208` · `SR-209` · `SR-221` 과 `011` · `030` 의 들이기 행 · 설계 `DD-SK-05` · `DD-SK-12` · `DD-RM-79` · `DD-RM-81` · `DD-RM-82` 와 위 설계 파일의 해당 줄 · 시험 계획 0(아래 3.4) — 항목 목록은 작업 단계에서 줄마다 확정한다(확신도: 파일은 셈으로 확인했고 항목 번호는 줄 언저리에서 읽은 추정이다) |
| **사슬 층 차례와 멈출 자리** | 걸음 1 `OCD` → **멈춤 1 «Q-511 OCD 층»** → 걸음 2 `SyRS` → **멈춤 2 «Q-511 SyRS 층»** → 걸음 3 `SDD` → **멈춤 3 «Q-511 SDD 층»** → 걸음 4 규격 본문 · 용어집 · Guide · skill · Feature 계획서 · 템플릿 · 코드 주석 → **멈춤 4 들이기 전 보고** → 들이기 단계 → 원래 폴더에서 배포(6 절) |
| **판 올림 예측** | 안 올림 — 근거는 7 절 |
| **검사 무게** | `scripts/` · `tests/` · `skills/` 를 고친다 — `check_all` 13단계(회귀 시험 전체)가 돈다 · `profiles/` 를 고친다 — 14단계 · 표면 검토는 사슬 문서 열 남짓(`OCD` 1 · `SyRS` 4 · `SDD` 11) |
| **필요한 번호** | 없다 — Phase · 요구 · 시나리오 · 설계 항목 · 시험 항목 0 · 완료 차수 1(들이기 때) |
| **결정** | 방식 — 사람 «낱말별 판단 에서 권고안을 수용 함.»(대기열 칸에 적힌 방식) · 위임 — 사람 «Q-510, Q-511 을 묶음 또는 병렬로 진행 하고자 함.» · 고른 답 «두 묶음 병렬 (권장)» · «위임 · Q-510 방식만 사람 (권장)»(2026-11-20 · 조정자 AI 세션이 전함). 8 절 물음은 조정자 AI 세션이 정한다 |
| **자리 판정**(`doc-place` · 2026-11-20) | 병렬 묶음의 계획 단계라 `Works`([묶음병렬]<!--r397045887537-->) · 고칠 자리가 여러 층에 흩어진 «표기» 일이라 한 Feature 의 Phase 로 열지 않는다 — 코드는 주석 · 문자열만 고쳐 동작이 그대로이므로 Phase 를 받지 않는다(물음 3) |
| **진척** | [work_task.md](work_task.md)<!--r548365320032--> · 결과는 [walkthrough](walkthrough.md)<!--r814351541712--> |
| **작성** | 2026-11-20 · Claude Opus 5.5(`ai_agent_skills` 작업자 AI 세션 · `Q-511`) |

**최종 업데이트:** 2026-11-20 · **작성자:** Claude (Opus 5.5)

> **이 계획서는 «계획 단계» 의 산출물이다** — 조정자 AI 세션이 8 절 물음에 답하고 «작업 단계 시작» 을 줄 때까지 아무것도 고치지 않는다.

---

## 1. 배경 · 목적

**지금**: 작업자의 커밋을 원래 작업 폴더 `main` 에 넣는 같은 git 동작을 세 낱말로 적는다 — «앞으로 감기» · «빨리감기» · `fast-forward`.
- 그 단계의 이름 «들이기» 는 맨 동사 «들인다» 로도 쓰이는데, 같은 동사가 이 저장소에서 «채택»(«project 를 들인다» · «체계를 들일 때») · «포함»(«회귀 한 입구에 들인다») · «받아들인다» 뜻으로도 쓰인다.
- 결과: 읽는 사람이 같은 동작을 다른 동작으로 읽을 수 있다 — 동작 결함은 없다(대기열 칸 «지금 깨지는 것»).
- 재료: [들이기와 fast-forward](../../Guide/landing_and_fast_forward.md)<!--r864898470914--> — 낱말을 고르지 않고 셋을 밝혀 두었다.

**목적**: 대기열 칸에 사람이 받아들인 방식대로 갱신형 문서의 표기를 맞춘다.
- **fast-forward** — 영어 원문을 용어로 쓴다 · 문서마다 처음 나올 때 우리말로 푼다 · 용어집 행 이름도 `fast-forward` 로 바꾼다.
- **들이기** — 한국어를 용어로 둔다 · 문서마다 처음 나올 때 «들이기 단계(landing)» 로 병기한다 · 들이기 뜻의 맨 동사 «들인다»(와 그 활용)를 명사 «들이기 단계» 로 바꿔 쓴다.
- 작업 원칙 `WP-30` 사례 사전에 `들이다` 한 행을 더한다 — 템플릿 `profiles/workspace/CLAUDE.template.md` 에서.
- **박제 문서는 고치지 않는다.**

## 2. 왜 지금 — 트리거는 아직 오지 않았다

- 대기열 칸의 트리거는 *«다음에 doc-coordinate 나 용어집을 고칠 때»* 다 — **아직 오지 않았다.**
- **사람이 이 사실을 알고 연다**(조정자 AI 세션이 전함 — «Q-510, Q-511 을 묶음 또는 병렬로 진행 하고자 함.»).

## 3. 셈 — 갱신형 / 박제 (2026-11-20 · 이 가지 `5a9ee06c`)

**재는 법** — `git grep -c -I <낱말>` 으로 파일마다 줄 수를 세고, 문서마다 `scripts/check_docs.py` 의 `Doc.lifecycle`([체계 §5.2.2]<!--r724679467044--> 유도)로 «갱신 · 누적 · 박제» 를 갈랐다.
닫힌 `Works` 폴더(`work_plan` 이 `status: closed`)의 `reference` 표 · 분석 메모는 박제로 다시 셌다.
스크립트는 저장소 밖 임시 파일이다 — 들이기 전에 같은 명령으로 다시 센다.

### 3.1 낱말별 줄 수 — 생애 갈래별

| 낱말 | 갱신 | 누적 | 박제 · 코드 |
|---|---|---|---|
| «앞으로 감기» (251줄 · 136파일) | 21줄 · 9파일 | 125줄 | 박제 99줄 · 코드 6줄 |
| «빨리감기» (24줄 · 10파일) | 8줄 · 4파일 | 8줄 | 박제 7줄 · 장부 json 1 |
| `fast-forward` (63줄 · 37파일) | 27줄 · 11파일 | 7줄 | 박제 26줄 · 코드 3줄 |
| «들인다» (148줄 · 94파일) | 47줄 | 24줄 | 박제 74줄 · 시험 3줄 |

- 조정자가 `origin/main` 에서 센 셈(Works 111 · SDD 6 · …)과 같은 갈래다 — 이 가지는 `origin/main` 과 같다.
- **누적형**(작업 진척 · 변경이력 · 완료 이력 · `Project_Task.md` 완료 구역)은 기존 줄을 고치지 않는다 — 박제와 같이 둔다. 새로 쓰는 변경이력 줄만 새 표기를 따른다.
- **«들인다» 47줄 중 들이기 뜻은 열 남짓이다** — 나머지는 «받아들인다» · «읽어 들인다» · «project 를 들인다»(채택) 다. 이 갈라짐이 `WP-30` 한 행의 근거다.

### 3.2 고칠 자리 — 갱신형만

| 갈래 | 고칠 일 | 자리 |
|---|---|---|
| fast-forward | «앞으로 감기» · «빨리감기» → `fast-forward` · 첫 등장에 우리말 풀이 | `OCD 070` · `SyRS 030` · `SDD` 다섯(`130` · `030_SDD_skills` · `250` · `055` · `140`) · `doc-coordinate` · `worker_side` · Guide 둘 · 용어집 · `public_export` Feature 계획서 |
| 들이기 병기 | 문서마다 첫 등장을 «들이기 단계(landing)» 로 | 들이기 뜻으로 쓰는 갱신형 문서 — 변경 대상 표의 사슬 · 규격 본문 · 그 밖 갱신형 |
| 맨 동사 | 들이기 뜻의 «들인다 · 들이는 · 들일» → «들이기 단계에서 …» 로 | 줄마다 뜻을 읽어 고른다 — 후보 163줄 중 들이기 뜻만 |
| `WP-30` | 사례 사전에 `들이다` 행 | `profiles/workspace/CLAUDE.template.md` · 그 변경이력 |

**뺀 것과 까닭**

- 생성물 — `Tag.md` 둘 · `Traceability.md` · `Works/README.md` · `documentation_system/CHANGELOG.md`(색인) · `migration_table.md` — 생성기가 들이기 단계에서 다시 만든다.
- `documents/Implementation/rule_monitoring/doc_checker/feature_plan.md` — 맨 명사 «들이기» 둘뿐이고, 같은 물결의 `Q-510` 이 이 파일을 고친다 · 겹침을 피해 뺐다(물음 4).
- 채택 뜻만 있는 문서 — `OCD 060`(«체계를 들이기로») · `Integration_Test.md` `IT-38`(«들이는 안내») · `Guide/invocation_map.md` 의 «project 를 들인다» 줄 — 들이기 단계가 아니므로 고치지 않는다.
- `documents/secret/level_2/public_review/2026-10-30_2_report.md` — `type: reference` 지만 날짜가 붙은 검토 보고라 그때의 사실로 보아 뺐다(확신도: 이름과 자리로 읽은 판단이다).
- 맨 명사 «들이기»(«들이기 검사» · «들이기 순서»)는 그대로 둔다 — 바꾸는 것은 맨 동사와 첫 등장 병기뿐이다(물음 1).

### 3.3 코드 · 시험 속 낱말 — 범위에 드나

- **«앞으로 감기» 는 넣는다** — `scripts/number_ledger.py` 세 줄(모듈 설명 · 주석 · `print` 문자열 하나) · `scripts/spec_worktree.py` 한 줄(모듈 설명) · `tests/test_number_ledger.py` 두 줄(설명문).
  - 근거: 사람이 읽는 말이고 `print` 하나는 작업자가 따라 치는 안내다 · 시험이 이 낱말을 `assertIn` 으로 잡지 않는다(확인: 시험 속 두 줄은 docstring 이다).
  - 결과: 동작이 그대로라 Phase 를 받지 않는다 · 회귀 시험은 `check_all` 13단계로 확인한다.
- **`fast-forward` 는 이미 맞다** — `scripts/export_public.py` · `tests/test_export_public.py` 는 고칠 것이 없다.
- **«들이기» 는 넣지 않는다** — 코드의 들이기는 이미 명사(«들이기 검사» · `SHARED_ROW = "들이기 단계에서 고칠 공유 파일"`)이고, 첫 등장 병기는 문서의 규칙이다.
  - `SHARED_ROW` 는 계획서 머리글 행 이름과 맞물린 열쇠라 손대지 않는다.
- 장부 json(`.ledger/root/Q-*.json`)은 기록이라 고치지 않는다.

### 3.4 시험 계획

- `Integration_Test.md` 의 들이기 계열 낱말은 `IT-38` «들이는 안내» 하나이고 채택 뜻이다 — **시험 계획은 고치지 않는다.**

## 4. 고칠 꼴

- **fast-forward 첫 등장** — `fast-forward(앞선 가지의 커밋을 그대로 이어 붙여 합침 커밋을 만들지 않는 합침)` 꼴로 한 번 · 그 뒤로는 `fast-forward` 만.
  - 이미 `fast-forward` 를 쓰는 문서도 첫 등장에 풀이가 없으면 더한다.
- **용어집** — 행 이름 «빨리감기(fast-forward)» → «fast-forward» · 뜻 칸 첫머리에 우리말 풀이 · 변경이력 한 줄. 행의 숨은 닻은 그대로 둔다(읽는 자리가 옮겨지지 않는다).
- **들이기 첫 등장** — «들이기 단계(landing)» · 용어집 «들이기 단계» 행 이름에도 `(landing)` 을 붙인다.
- **맨 동사** — 보기: «원래 작업 폴더에는 커밋 단위로만 들인다» → «원래 작업 폴더에는 들이기 단계에서 커밋 단위로만 넣는다».
  - 요구 제목(`SR-209` · `SR-221` 의 «들이는 번호»)도 같은 꼴로 바꾼다 — 뜻은 그대로다.
- **`WP-30` 한 행**(초안):
  `| 들이다 | **landing** · *adopt* · *include* | 들이기 단계면 명사 «들이기 단계»(첫 등장 «들이기 단계(landing)») · 채택은 «도입한다» · 포함은 «넣는다» |`
- 변경이력 — 고친 사슬 문서의 묶음 `CHANGELOG.md` 마다 한 줄 · 그 밖은 그 문서의 변경이력 구역에 한 줄.

## 5. 차례

1. 걸음 1 — `OCD 070` → 멈춤 1 «Q-511 OCD 층»(커밋하지 않고 보고 → 승인 뒤 층 커밋)
2. 걸음 2 — `SyRS` 넷 · `SyRS/CHANGELOG.md` → 멈춤 2 «Q-511 SyRS 층»
3. 걸음 3 — `SDD` 열하나 · 묶음 변경이력 → 멈춤 3 «Q-511 SDD 층»
4. 걸음 4 — 규격 본문 셋 · 용어집 · Guide 넷 · `README.md` · Feature 계획서 셋 · `public_release` 계획서 · skill 셋 · 템플릿 · 코드 주석 → 다시 센다(3 절 명령) → `check_all`(뒤에서 · 파일 · 종료 코드) → 멈춤 4 들이기 전 보고
5. 들이기 단계 — 조정자 «들이기 단계 시작» 뒤 · `origin/main` 합침 → 회귀 → `land` → 마감 · 생성기 · 신선도 · `check_all` → 커밋 → `fast-forward` · push

## 6. 배포 판정 — 들인 뒤 원래 폴더에서

| 무엇 | 왜 | 쓰는 곳 |
|---|---|---|
| `install/sync_all.ps1` | `skills/` 셋을 고친다 — Codex 는 junction · Antigravity 는 copy 라 재배포 | 각 CLI 의 전역 배포 경로 |
| `install/bootstrap_profile.ps1 -WorkspaceRoot <workspace>` | 템플릿(`WP-30` 행)을 고친다 | 작업공간 `CLAUDE.md` · `GEMINI.md` 마커 안 · 작업공간 저장소들의 추적 안 된 `AGENTS.md` 마커 안 |

- **`bootstrap_profile` 은 다른 저장소 폴더의 `AGENTS.md` 에도 쓴다**(추적 중인 `AGENTS.md` 는 건너뛴다) — 금지선 «다른 저장소는 손대지 않는다» 와 만나므로 물음 5 로 올린다.
- **적재 상한** — 지금 작업공간 `GEMINI.md` 23,407 바이트 · 상한 24,000 · 한 행(약 250 바이트)을 더하면 여유가 300 바이트 남짓이다. 적용기가 넘치면 알린다(확신도: 바이트는 2026-11-20 `wc -c` 로 쟀고, 더해질 크기는 초안 행으로 어림했다).

## 7. 판 올림 판정(예측)

**안 올린다** — 판정 한 줄 «따르는 저장소에서 무엇이 달라지나»([판올림판정]<!--r822839541044-->)의 넷 모두 아니오다.

- 검사가 새로 울 수 있나 — 아니오. 검사기를 고치지 않는다(코드는 주석 · 문자열만).
- 쓸 수 있는 것이 늘거나 줄었나 — 아니오. `type` · 꼴 · 열쇠가 그대로다.
- 기존 표기가 규격 밖이 되나 — 아니오. 낱말을 강제하는 검사가 없고, 규격 본문(`042` · `050` · `052`)은 낱말만 바꾼다.
- 읽는 자리가 옮겨지나 — 아니오. 절 번호 · 파일 이름 · 닻이 그대로다.
- 확신도: 걸음 4 에서 규격 본문을 실제로 고친 뒤 다시 판정한다 — 절 이름에 «들이기» 가 들어 별명 · 절 참조가 바뀌면 «읽는 자리» 를 다시 묻는다(예: `042 §4.8.11` 제목).
- `Q-510` 과 한 물결이다 — 저쪽이 판을 올리면 판 걸음은 한 번에 하나라 이쪽은 영향이 없다(안 올리므로).

**재판정(2026-11-20 · 들이기 단계 · `v8.315` 위) — 안 올린다.** `Q-510` 이 올린 `v8.315` 를 합친 뒤에도 이 묶음의 변경은 낱말뿐이라 아래 판단이 그대로다.

**재판정(2026-11-20 · 걸음 4 뒤) — 안 올린다.**
- 규격 본문 `042` · `050` · `052` 는 본문 낱말만 바꿨다 — 절 제목 · 별명 · 표 행 이름(«들이기 단계에서 고칠 공유 파일»)은 그대로라 읽는 자리가 옮겨지지 않았다.
- 코드(`number_ledger.py` · `spec_worktree.py` · 시험)는 주석 · docstring · 안내 문자열 하나만 바꿨다 — 검사가 새로 울 일이 없다.
- 변경 계약 `spec-changed-edition-judgment` · `code-changed-edition` 의 물음에 대한 답이 이 단락이다 · `rule-file-to-glossary` — 새 낱말이 없다(«들이기 단계» 는 이미 용어집에 있고 `landing` 은 병기다) · `feature-plan-to-phase` — Phase 를 열지 않는다(조정자 «물음 3 가»).

## 8. 물음 — 조정자 AI 세션이 정한다

| # | 물음 | 권고 |
|:-:|---|---|
| 1 | 맨 명사 «들이기»(«들이기 검사» · «들이기 순서»)도 «들이기 단계» 로 바꾸나 | **가) 그대로 둔다** — 대기열 칸이 고정한 것은 «맨 동사 대신 명사» 이고, 명사 «들이기» 는 이미 채택 · 포함 뜻과 갈린다 · 나) 다 바꾸면 갱신형만 수백 줄이 늘고 diff 가 흐려진다 |
| 2 | 코드 · 시험 속 «앞으로 감기» 여섯 줄을 범위에 넣나 | **가) 넣는다**(3.3) · 나) 문서만 |
| 3 | 코드를 주석 · 문자열만 고치는데 Phase 를 받나 | **가) 받지 않는다** — 동작이 그대로이고 이 계획서가 이유를 갖는다 · 나) `rule_monitoring/number_ledger` 에 Phase 하나 |
| 4 | `doc_checker/feature_plan.md`(맨 명사 «들이기» 둘)를 빼나 | **가) 뺀다** — `Q-510` 이 같은 파일을 고친다 · 나) `Q-510` 들이기 뒤 이쪽 들이기에서 병기만 더한다 |
| 5 | 들인 뒤 `bootstrap_profile` 을 원래 폴더에서 돌리나 — 다른 저장소 폴더의 추적 안 된 `AGENTS.md` 마커 안도 쓴다 | **가) 사람에게 물어 돌린다**(조정자가 미리 묻는다) · 나) 이번에는 템플릿만 들이고 적용은 사람이 다음 부트스트랩 때 |

## 변경이력

- **2026-11-20** — 계획 단계로 처음 썼다(Claude Opus 5.5) — 셈 · 고칠 꼴 · 차례 · 배포 판정 · 판 예측 · 물음 다섯.

## 용어 요약표

| 용어 | 쉬운 설명 |
|---|---|
| fast-forward | 앞선 가지의 커밋을 그대로 이어 붙이는 git 합침 — 합침 커밋을 만들지 않는다. 명령은 `--ff-only` |
| 들이기 단계(landing) | 작업자 AI 세션이 제 가지의 커밋을 원래 작업 폴더 `main` 에 넣는 단계 — 한 저장소에 한 번에 하나 |
| 맨 동사 | 명사 없이 홀로 쓰인 동사 «들인다» — 채택 · 포함 뜻과 갈리지 않는다 |
| 갱신형 · 누적형 · 박제 | 고쳐 쓰는 문서 · 새 줄만 더하는 문서 · 한 번 쓰면 고치지 않는 문서 |
| 첫 등장 병기 | 문서마다 처음 나올 때만 다른 말을 괄호로 함께 적는 것 |
| 생성물 | 도구가 다시 만드는 파일 — 손으로 고치지 않는다 |
