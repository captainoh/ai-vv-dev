# CLAUDE.md — ai_agent_skills 프로젝트 작업 지침

> 이 파일은 세션 시작 시 자동으로 읽힙니다.
> 상위 워크스페이스 규칙에 더해, **이 프로젝트에서만 적용되는 것**을 적습니다.

| 항목 | 내용 |
|------|------|
| 프로젝트 | 여러 AI CLI(Claude · Antigravity · Codex)가 **함께 쓰는 스킬·directives·명령의 단일 원본** |
| 진입 문서 | **`documents/README.md`(문서 지도 — 먼저)** · `README.md` · `manifest.yaml` |
| 핵심 성질 | 이 저장소는 **원본이고, 각 CLI 로 배포된다** — 배포본을 고치면 다음 동기화에 덮인다 |
| 도구 | 코드 생성 **없음** · 정적 분석 `[Parser]::ParseFile()` 구문 검사 (작업 원칙 `WP-3.4`·`WP-16` 의 이 저장소 적용) |

---

## 0. 작업을 시작하기 전에 — documents 를 먼저 본다

**현재 사실의 정본은 `documents/` 와 코드다.**

> [!NOTE]
> **2026-07-30 — 이 저장소의 `wiki/` 폴더를 삭제했다.**
> 프로젝트 위키(Pass A)는 2026-07-27 에 **동결**되었고, 그 뒤로 갱신되지 않았다.
> 낡은 사본을 남겨 두면 **없는 사실을 참조하게 되므로** 지웠다.
> - **그때의 스냅샷이 필요하면** `Dev_Wiki/wiki/projects/ai_agent_skills/` 에 **커밋되어 있다**(git 이력).
> - 🔴 **되돌릴 때는 `restore_wiki.py` 를 먼저** 돌린다 — 빈 `wiki/` 로 sync 하면
>  **커밋된 노트가 사라진다**(2026-07-12 실사고: 75개 유실).
> - 프로젝트 횡단 비교(`Dev_Wiki/wiki/_moc/*`)는 **계속 유지된다** → `wiki-compile` 스킬.

**구현·변경·디버깅·질문 답변을 시작하기 전에 `documents/` 를 먼저 본다.**
아래 순서를 따른다.

```text
(1) 지도 확보 ─ documents/ 에서 관련 문서를 찾아 1~2개만 읽는다
       · Grep 으로 후보를 찾고, 여러 노트는 한 턴에 병렬 Read (순차로 하나씩 금지)
       · ★ 통째로 읽지 말 것 — 필요한 문서만
          ↓  "어디에 무엇이 있는지" 지도를 얻는다
(2) 영토 확인 ─ 노트가 지목한 코드·문서를 필요한 만큼만 읽는다
       · 함수명·설정값·명령어는 반드시 여기서 재확인한다 (문서는 지도일 뿐)
          ↓  정확한 최신 사실을 얻는다
(3) 갱신     ─ 작업이 끝나면 관련 documents 만 손본다
       · 손댄 코드를 근거로 삼는 문서만. 전체 재작성 금지
```

> **왜 (1) 에서 통째로 읽지 않나** — 2026-07-20 실측에서 요약 전체를 읽는 비용과
> 필요한 코드만 선택적으로 읽는 비용이 **거의 같았다**.
> **싼 것은 요약이 아니라 선택이다.**

**(3) 을 빠뜨리지 말 것.** 갱신을 "나중에 몰아서" 하면 실제로는 하지 않게 된다.
2026-07-20 측정에서 **요약 노트의 42% 가 낡은 상태**였고, 그것이 위키를 동결한 이유 중 하나다.
작업 직후 관련 문서 1~2개만 손대면 그렇게 쌓이지 않는다.

**의도별 진입점 — 🔴 목록은 여기 두지 않는다**

**[`documents/README.md`](documents/README.md) 가 문서 지도의 정본이다.**
여기 옮겨 적으면 두 벌이 되어 반드시 어긋난다(§1 불변식 5).

| 알고 싶은 것 | 어디로 |
|---|---|
| **무엇이 어디 있나** | 🔴 **[`documents/README.md`](documents/README.md)** — §1「무엇을 찾으시나요」·§2 정본 표 |
| 지금 어디까지 왔나 | [`documents/Project_Task.md`](documents/Project_Task.md) |
| 문서를 어떤 규칙으로 관리하나 | [`documents/documentation_system/README.md`](documents/documentation_system/README.md) |

**믿는 정도 — "문서는 지도, 코드는 영토"**

- 함수명·경로·설정값·명령을 **실제로 쓸 때는 반드시 코드에서 재확인**한다.
- `status: stale` 이거나 `updated:` 가 오래된 문서는 **신뢰를 보류**한다.
- **박제 문서**(`Decisions/`·`Analysis/`·`walkthrough`·시험 결과)는 **그때의 사실**이다 —
  *"지금 어떻게 하는가"* 의 답으로 읽지 않는다. 그 답은 [`Guide/`](documents/Guide/install.md) 가 갖는다.
- 🔴 **노후 배너가 붙은 문서는 배너를 먼저 읽는다** — 본문의 무엇이 지금 다른지 그 표가 알려준다.

**(3) 갱신 — 작업 후 관련 문서만**

절차는 **`doc-work` 스킬**이 갖는다(종료 모드). 무결성 검사는 `doc-verify`.

```bash
python scripts/check_all.py --root .              # 🔴 아래를 한 번에 (권장)

python scripts/check_docs.py --root .             # 서식·규격 + 경고가 «늘었나»
                                                  #   🔴 문서를 «고친 뒤» --update-baseline
python scripts/check_change_contract.py --root .  # 함께 고쳐야 할 곳
python scripts/check_doc_staleness.py --root .    # 신선도 — 🔴 문서를 «고친 뒤» --update
python scripts/gen_changelog_index.py --root . --check   # 생성물 대조(체계 변경이력 색인)
python scripts/gen_work_task_index.py --root . --check   # Phase 색인(체계 §3.12.3)
```

---

## 1. 이 프로젝트의 불변식 (깨면 안 됨)

1. **편집은 이 저장소에서만.** 글로벌 배포 경로(Codex junction · Antigravity copy 대상)는
   **직접 고치지 않는다** — 다음 동기화에 덮인다.
2. **편집 후 배포 — 생성기 «뒤» · `check_all` «앞»**: `install/sync_all.ps1` 로 파일시스템 배포를 한다.
   생성기 셋(전환·접기·동기화)이 `skills/` 를 다시 쓰므로 **손을 뗀 직후는 아직 «편집 중» 이다** —
   먼저 배포하면 copy 사본이 뒤처져 `check_all` 13단계가 깬다. 차례는 [doc-work §1.7](skills/doc-work/SKILL.md) 이 갖는다.
   - **Codex**: junction 이라 즉시 반영
   - **Antigravity**: copy 라서 **install 재배포 필요**
   - **Claude**: plugin(directory 소스 라이브)이라 install 대상이 아니며, 세션에서 `/reload-plugins` 만 하면 반영
   → 갱신을 빠뜨리면 **CLI 간 버전이 어긋난다.**
3. **merge-block 마커를 수정·삭제하지 않는다** — `# >>> ai_agent_skills >>>` / `# <<< ai_agent_skills <<<`
   (중복 주입 방지 장치다).
   - **마커 «안 내용»도 로컬에서 고치지 않는다** — 다음 배포에 **덮여 유실된다.**
     고칠 곳은 `profiles/workspace/CLAUDE.template.md`(SSOT)이고,
     이 장치에만 해당하는 것은 **마커 밖 부록 A** 에 적는다(배포기가 손대지 않는다).
4. **같은 파일은 한 번에 한 CLI 만 편집한다.** 여러 CLI 가 동시에 고치면 덮어쓰기 충돌이 난다
   (→ [`Analysis/multi_cli_concurrent_conflict.md`](documents/Analysis/multi_cli_concurrent_conflict.md)).
5. **절차를 여러 곳에 복사하지 않는다.** 다른 문서는 **링크만** 건다
   (복사하면 반드시 어긋난다 — SSOT). 정본은 대상에 따라 갈린다.
   - **명령어 사용법** → 각 **스킬의 `SKILL.md`**
   - **설치·동기화·검증 절차** → **`documents/Guide/`**
     ([install](documents/Guide/install.md) · [workflow](documents/Guide/workflow.md) · [verify](documents/Guide/verify.md))
   - **경계**(*"무엇은 하지 않는다"*) → [`documents/SyRS/000_SyRS_ai_agent_skills.md`](documents/SyRS/000_SyRS_ai_agent_skills.md) §3

---

## 2. 자주 틀리는 지점

- **스킬을 추가·수정하면 `manifest.yaml` 도 함께 본다.** 등록 절차는
  [`Guide/workflow.md`](documents/Guide/workflow.md) §5.1 이 정본이다.
- **CLI 마다 스킬 인식 방식이 다르다**(frontmatter 관용도·경로 규칙).
  한 CLI 에서 동작한다고 나머지도 되는 것은 아니다 → [`Reference/`](documents/Reference/) 의 CLI별 구조 3문서.
  🔴 **인식 확인은 `/skills` 목록이 아니라 «직접 호출» 로 한다** → [`Guide/verify.md`](documents/Guide/verify.md) §2-1.
- **`directives` 는 공유와 격리가 갈린다.** 어디에 쓰면 어느 CLI 가 보는지 확인하고 쓸 것
  → [`Analysis/shared_asset_isolation.md`](documents/Analysis/shared_asset_isolation.md).
  🔴 **자동 메모리와 다른 것이다** → [`Reference/claude_memory_system.md`](documents/Reference/claude_memory_system.md).
- **수치를 문서에 손으로 적지 않는다.** 스킬 개수처럼 바뀌는 값은 정본 한 곳에 두고 링크만 건다.
  단 **과거 기록(변경이력·완료 시점 스냅샷)은 그때의 사실**이므로 고치지 않는다.
- **Git 작업(commit · push · pull)은 AI 가 한다** — 검토 대상 사슬 문서(`MRS` · `OCD` · `SyRS` · `SDD` · 시험 계획)는 사람이 검토한 뒤다. 전문은 작업 원칙 [WP-3.11]<!--r251911173712--> 이 갖는다.

---

## 3. 답변 출력 형식 — 정본은 여기 없다

**정본은 작업공간 `CLAUDE.md` 의 `[28]` 이다.** 여기 옮겨 적지 않는다(§1 불변식 5 — SSOT).

- **왜 여기 없나**: 형식 규칙은 이 프로젝트만의 것이 아니라 **작업공간 전체**에 적용된다.
  2026-07-29 에 이 절에 전문을 두었다가 같은 날 **[28] 로 승격**했다.
- **측정 원본(박제)**: [출력 형식 토큰 분석](documents/Analysis/output_format_token_cost.md) — **수치는 여기가 정본**이다.
- **고칠 때**: `profiles/workspace/CLAUDE.template.md`(SSOT)를 고치고 `install/bootstrap_profile.ps1` 을 다시 돌린다.
  작업공간 루트 `CLAUDE.md`·`GEMINI.md` 의 **마커 안을 직접 고치면 다음 실행에 덮인다**(§1 불변식 3).

---

## 📖 용어 요약표

| 용어 | 쉬운 설명 |
|------|-----------|
| 드리프트(drift) | 원본은 바뀌었는데 문서가 안 따라가 서로 어긋난 상태 |
| 거짓 신선(false fresh) | 검토하지 않았는데 기준선만 갱신돼 "최신"으로 보이는 상태 |
| SSOT | Single Source Of Truth — 한 사실의 유일한 원본. 나머지는 링크만 |
| junction | 윈도우의 디렉터리 링크 — 원본을 고치면 즉시 반영된다 |
| merge-block | 남의 설정 파일에 우리 블록만 안전하게 끼워 넣는 마커 구간 |
| ADR | 결정 기록 — 왜 그렇게 정했는지와 버린 대안을 남긴 문서 |
| 승격 | 좁은 층(repo)에 있던 규칙을 **넓은 층(작업공간)으로 올리고** 원위치에는 링크만 남기는 일 |

---

## 📝 변경 이력

- **2026-11-07** — §1 불변식 5 의 `SyRS` 경로를 지금 파일 이름으로 고쳤다 — 옛 경로가 없는 파일을 가리켰다.

- **2026-09-26** — §1 불변식 2 에 배포의 **때**를 적었다 — 생성기 «뒤» · `check_all` «앞».
  «편집 후» 만 적혀 있어 이틀 사이 두 번 물렸다(잊음 한 번 · 생성기보다 먼저 한 번).
  경위: [Phase 216](documents/Implementation/skills/doc_procedure/feature_task/phase_216.md).

- **2026-09-16** — 머리글 표에 **도구** 행을 더했다(`[Parser]::ParseFile()`).
  작업공간 `CLAUDE.md` 부록 A-1 에 있던 것을 **저장소별 자리로 내렸다** — 3층 구조가 정한 자리다.
  경위: [`principles_template_compression`](documents/Works/principles_template_compression/work_plan.md).

- **2026-07-30** — 🔴 **`wiki/` 폴더를 삭제하고 §0 을 `documents/` 기준으로 재작성했다.**
  그 폴더는 2026-07-27 동결된 Pass A 의 **작업 사본**이었고, 정본(`Dev_Wiki`)보다 **오래된 상태로 멈춰** 있었다 —
  로컬 `index.md` 에 동결 배너가 없었다. **낡은 사본을 남기면 없는 사실을 참조하게 된다.**
  §0 의 위키 조회 절차(3단계·의도별 진입점·갱신 명령)를 `documents/` 기준으로 바꾸고,
  **진입점 목록은 [`documents/README.md`](documents/README.md) 링크로 대체**했다(§1 불변식 5 — 두 벌을 만들지 않는다).
  §2·§1 의 wiki 노트 링크 **4곳**을 `documents/` 대응 문서로 바꿨다.
  🔴 **삭제 전에 흘림 1건을 찾아 보충했다** — `wiki/guides/register-skill` 4단계 중
  *"인식 확인은 `/skills` 목록이 아니라 직접 호출로 한다"* 가 `Guide/` 어디에도 없었다 →
  [`Guide/verify.md`](documents/Guide/verify.md) **§2-1 신설**.
  머리글 표의 「메모리」도 **`directives`** 로 고쳤다(ADR-0002).
  🔴 **정본은 `Dev_Wiki` 에 커밋되어 있다** — 되돌릴 때 `restore_wiki.py` 를 먼저 돌린다(2026-07-12 실사고).

- **2026-07-29 (2차)** — 아래 §3 의 전문을 **작업공간 `[28]` 로 승격**하고 여기는 **링크만** 남겼다.
  같은 날 사용자가 적용 범위를 작업공간 전역으로 넓히기로 결정했기 때문이다.
  전문을 그대로 두면 **같은 규칙이 두 층에 생겨 반드시 갈라진다**(§1 불변식 5).
  절차: `profiles/workspace/CLAUDE.template.md` 수정 → `install/bootstrap_profile.ps1 -WorkspaceRoot <루트>` 실행.

- **2026-07-29** — **§3 답변 출력 형식** 신설. 사용자 결정으로 채택했다.
  전면 개조식이 아니라 **유형별 선택 적용**인 이유는 실측이 근거다 —
  표(-14.9%)·목록(-1.4%)에서는 이득이 없고, 산문 구간(-33~52%)에만 실질 이득이 있다.
  `확신도:` 라벨을 의무화한 이유는 개조식이 **확신을 과장하기 때문**이다.
  측정 원본: `documents/Analysis/output_format_token_cost.md` (박제).

- **2026-07-20 (2차)** — 위키 조회 흐름을 **3단계(지도 확보 → 영토 확인 → 갱신)** 로 명시.
  특히 **③ 작업 후 관련 노트만 갱신**을 흐름의 일부로 못 박았다(빠뜨리면 42% 가 낡는다).
- **2026-07-20** — 최초 작성. Wiki 사용규칙(§0)과 다중 CLI 배포 불변식을 명문화.
