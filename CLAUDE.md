# CLAUDE.md — ai_agent_skills 프로젝트 작업 지침

> 이 파일은 세션 시작 시 자동으로 읽힙니다.
> 상위 워크스페이스 규칙에 더해, **이 프로젝트에서만 적용되는 것**을 적습니다.

| 항목 | 내용 |
|------|------|
| 프로젝트 | 여러 AI CLI(Claude · Antigravity · Codex)가 **함께 쓰는 스킬·메모리·명령의 단일 원본** |
| 진입 문서 | **`documents/`(먼저)** · ~~위키~~(동결) · `README.md` · `manifest.yaml` |
| 핵심 성질 | 이 저장소는 **원본이고, 각 CLI 로 배포된다** — 배포본을 고치면 다음 동기화에 덮인다 |

---

## 0. 작업을 시작하기 전에 — documents 를 먼저 본다

이 프로젝트는 **Dev_Wiki LLM 위키**에 편입되어 있다
(`wiki/` = 작업 사본, `Dev_Wiki/wiki/projects/ai_agent_skills/` = **커밋되는 원본**).
위키는 `documents/` 와 코드를 압축 요약한 것이었으나, **2026-07-27 부로 갱신이 멈췄다**(아래 경고 참조).

> [!WARNING]
> **2026-07-27 — 프로젝트 위키(Pass A)는 동결되었습니다.**
> `Dev_Wiki/wiki/projects/*` 는 더 이상 갱신되지 않습니다. **최신 정보로 신뢰하지 마세요.**
> **현재 사실의 정본은 이 프로젝트의 `documents/` 와 코드입니다.**
> 위키는 그 시점의 참고 자료로만 보고, 쓰기 전에 반드시 코드·문서로 재확인하세요.
> 프로젝트 횡단 비교(`Dev_Wiki/wiki/_moc/*`)는 계속 유지됩니다.
> 근거: `ai_agent_skills/documents/documentation_system_v5.md` §9

**구현·변경·디버깅·질문 답변을 시작하기 전에 `documents/` 를 먼저 본다.**
동결된 위키 노트는 "어디를 볼지" 감을 잡는 보조 자료로만 쓴다.
아래 순서를 따른다. (`wiki-consult` 스킬은 동결된 노트를 읽으므로 **보조로만** 쓴다.)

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

> **왜 (1) 에서 통째로 읽지 않나** — 2026-07-20 실측에서 위키 전체를 읽는 비용과
> 필요한 코드만 선택적으로 읽는 비용이 **거의 같았다**.
> **싼 것은 요약이 아니라 선택이다.**

**(3) 을 빠뜨리지 말 것.** 갱신을 "나중에 몰아서" 하면 실제로는 하지 않게 되고,
그 결과가 2026-07-20 에 측정된 **전체 노트의 42% 가 낡은 상태**다.
작업 직후 관련 노트 1~2개만 손대면 그렇게 쌓이지 않는다.


**의도별 진입점**

| 알고 싶은 것 | 어디로 |
|---|---|
| 어떻게 동작하나 | `wiki/concepts/` (배포 모드 · 다중 CLI 매핑 · 스킬 이식성 · 메모리 공유/격리) |
| 어떻게 하나(절차) | `wiki/guides/` (설치·동기화 · 스킬 등록) |
| **왜 그렇게 정했나**(이미 버린 대안) | `wiki/decisions/` (단일 git 저장소 · 다중 CLI 동시 충돌 · MCP 통합 등) |
| 값·옵션 조회 | `wiki/reference/` |

**위키를 믿는 정도 — "위키는 지도, 코드는 영토"**

- 스킬 이름·경로·설치 명령을 **실제로 쓸 때는 반드시 `source:` 의 파일로 재확인**한다.
- `status: stale` 또는 `updated:` 가 오래된 노트는 **신뢰를 보류**하고 원본을 직접 읽는다.
- **`Dev_Wiki/wiki/projects/ai_agent_skills/` 는 직접 편집 금지.**
  고칠 것이 있으면 원본 `wiki/` 를 고치고 다시 동기화한다.

**(3) 갱신 — 작업 후, 관련 노트만** (Dev_Wiki 폴더에서):

> ⚠️ **아래 위키 갱신 절차는 2026-07-27 Pass A 동결로 더 이상 실행하지 않는다.**
> 스크립트는 지우지 않았으므로 동결을 되돌릴 때 그대로 쓸 수 있다.

```powershell
# (동결 — 실행하지 않음)
python restore_wiki.py    --config ./wiki.config.yaml --only ai_agent_skills   # ★ 0단계 (필수)
python provenance.py check --config ./wiki.config.yaml --only ai_agent_skills  # 드리프트 확인(토큰 0)
# → 해당 노트 본문 갱신 후
python recompile_stale.py rebaseline --config ./wiki.config.yaml --only ai_agent_skills
python sync_wiki.py --config ./wiki.config.yaml --only ai_agent_skills --check-drift
```

> **복원(`restore_wiki.py`)이 0단계인 이유**: 프로젝트 `wiki/` 는 gitignore 라 클론 직후 비어 있다.
> 그 상태로 sync 하면 **커밋된 노트가 사라진다**(2026-07-12 실사고 — 75개 노트 유실).
>
> **`rebaseline` 은 프로젝트 단위로만 동작한다.** 일부만 검토하고 돌리면 나머지도
> "신선"으로 표시되는 **거짓 신선**이 된다 → 부분 갱신 시 미검토 목록을 기록으로 남길 것.

> 📌 2026-07-20 기준 이 프로젝트에 **drift 8건**이 남아 있다. 관련 노트를 참조하기 전에
> `provenance.py check` 로 해당 노트가 낡았는지 먼저 확인할 것.

---

## 1. 이 프로젝트의 불변식 (깨면 안 됨)

1. **편집은 이 저장소에서만.** 글로벌 배포 경로(Codex junction · Antigravity copy 대상)는
   **직접 고치지 않는다** — 다음 동기화에 덮인다.
2. **편집 후 배포**: `install/sync_all.ps1` 로 파일시스템 배포를 한다.
   - **Codex**: junction 이라 즉시 반영
   - **Antigravity**: copy 라서 **install 재배포 필요**
   - **Claude**: plugin(directory 소스 라이브)이라 install 대상이 아니며, 세션에서 `/reload-plugins` 만 하면 반영
   → 갱신을 빠뜨리면 **CLI 간 버전이 어긋난다.**
3. **merge-block 마커를 수정·삭제하지 않는다** — `# >>> ai_agent_skills >>>` / `# <<< ai_agent_skills <<<`
   (중복 주입 방지 장치다).
   - 🆕 **마커 «안 내용»도 로컬에서 고치지 않는다** — 다음 배포에 **덮여 유실된다.**
     고칠 곳은 `profiles/workspace/CLAUDE.template.md`(SSOT)이고,
     이 장치에만 해당하는 것은 **마커 밖 부록 A** 에 적는다(배포기가 손대지 않는다).
4. **같은 파일은 한 번에 한 CLI 만 편집한다.** 여러 CLI 가 동시에 고치면 덮어쓰기 충돌이 난다
   (→ `wiki/decisions/multi-cli-concurrent-conflict`).
5. **절차를 여러 곳에 복사하지 않는다.** 다른 문서는 **링크만** 건다
   (복사하면 반드시 어긋난다 — SSOT). 정본은 대상에 따라 갈린다.
   - **명령어 사용법** → 각 **스킬의 `SKILL.md`**
   - 🆕 **설치·동기화·검증 절차** → **`documents/Guide/`**
     ([install](documents/Guide/install.md) · [workflow](documents/Guide/workflow.md) · [verify](documents/Guide/verify.md))
   - 🆕 **경계**(*"무엇은 하지 않는다"*) → [`documents/SyRS/SyRS.md`](documents/SyRS/SyRS.md) §3

---

## 2. 자주 틀리는 지점

- **스킬을 추가·수정하면 `manifest.yaml` 도 함께 본다.** 등록 절차는
  `wiki/guides/register-skill` 이 정본이다.
- **CLI 마다 스킬 인식 방식이 다르다**(frontmatter 관용도·경로 규칙).
  한 CLI 에서 동작한다고 나머지도 되는 것은 아니다 → `wiki/concepts/multi-cli-mapping`.
- **메모리는 공유와 격리가 갈린다.** 어디에 쓰면 어느 CLI 가 보는지 확인하고 쓸 것
  → `wiki/concepts/memory-sharing-isolation`.
- **수치를 문서에 손으로 적지 않는다.** 스킬 개수처럼 바뀌는 값은 정본 한 곳에 두고 링크만 건다.
  단 **과거 기록(변경이력·완료 시점 스냅샷)은 그때의 사실**이므로 고치지 않는다.
- **Git 커밋·푸시는 사용자가 직접 한다.**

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
