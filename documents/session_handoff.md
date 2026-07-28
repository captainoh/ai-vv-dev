---
type: runbook
updated: 2026-07-28
status: reviewed
---

# 세션 재개 런북

> [!NOTE]
> **수명주기: 갱신(덮어쓰기)** — **"지금 상태"만** 담는다. 과거는 남기지 않는다.
> 이력이 필요하면 각 작업의 `task.md`·`walkthrough.md` 를 본다.
> **기준 시각**: 2026-07-28

| 항목 | 내용 |
|------|------|
| **완료** | ① 작업방식 프로필 이식 ② 문서 체계 v7 확정 ③ wiki Pass A 동결 ④ **triangle_game 문서 마이그레이션** |
| **다음 할 일** | §2 — **1번(저장공간 28GB)이 가장 값이 크고 위험이 낮다** |
| **차단 요소** | 없음. `supabase/` 문서 이동만 저장소 흡수(보류)에 걸려 있다 |
| **미커밋** | `triangle_game` 10건 · `ai_agent_skills` 1건 (§4) |

---

## 1. 재개 방법

```powershell
cd <workspace>       # ★ 반드시 이 디렉토리에서
claude --resume                     # 세션 목록에서 선택
```

**규칙과 상태는 전부 파일에 있다.** 대화가 뭉개져도 아래를 읽으면 복구된다.

| 알고 싶은 것 | 어디 |
|---|---|
| 문서 체계 규칙 | `ai_agent_skills/documents/documentation_system.md` (**정본**) |
| 그 규칙이 나온 경위 | `ai_agent_skills/documents/documentation_system_v6.md` (아카이브) |
| triangle_game 문서 지도 | `triangle_game/documents/README.md` |
| 마이그레이션 경위 | `triangle_game/documents/Works/doc_system_migration/` |

---

## 2. 남은 일 (우선순위)

### 1️⃣ `triangle_game` 저장공간 회수 — **즉시 12.7GB, 위험 0**

**아직 하지 않았다.** `build/` 는 여전히 **28GB**, `.dart_tool/` 1.2GB.

```powershell
cd triangle_game

# 0단계 — 산출물 구조 (필수, 최우선). 지금 build/releases/ 에 .aab 2개(270MB)가 있다
New-Item -ItemType Directory -Force releases
Move-Item build\releases\*.aab releases\
#   → .gitignore 에 /releases/ 추가
#   → config\build_release_all.ps1:30 의 "build\releases" 를 "releases" 로

# 1단계 — 무비용 회수 12.7GB (재빌드 없음)
Remove-Item -Recurse -Force build\test_cache          # 12GB · flutter test 캐시 158개
Remove-Item -Force build\*.cache.dill.track.dill      # 655MB

# 2단계 — 전체 정리 +16GB (다음 빌드가 전체 재빌드가 된다)
flutter clean; flutter pub get

# 3단계 — git 조각 정리 (pack 33개 · 흩어진 객체 2,420개)
git gc
```

> **0단계를 건너뛰면 `flutter clean` 이 `.aab` 를 지운다.**
> 구조적 원인은 **배포 산출물이 `build/` 안에 있는 것**이다 — `build/` 는 *"통째로 지워도 되는 곳"*
> 이라는 약속인데 그 약속이 깨져 있다.
> `test_cache` 는 하루 약 1.3GB 씩 쌓이므로 **주기적 삭제를 시험 절차에 넣는다.**

### 2️⃣ `MRS` · `OCD` · `Integration_Test` 내용 — **사용자만 채울 수 있다**

형식만 만들어 두었다. 다른 문서가 링크를 걸 수 있는 상태다.

| 문서 | 상태 | 채우는 법 |
|------|------|-----------|
| `MRS/MRS.md` | 🚧 형식 + 재료 5개 링크 | 재료(`수익모델`·`수명분석`·`Marketing_전략`·`copy_app_방지전략`)에서 요구를 뽑는다 |
| `OCD/OCD.md` | 🚧 형식 + **화면 12개는 코드에서 도출됨** | 재료: `Works/youtube_storyboard/` 의 **화면별 상세 8건** |
| `Integration_Test/` | 🚧 형식 + **접점 5곳 명시** | **OCD 를 먼저 채운다** — 시험 항목이 시나리오에서 나온다 |

> 🔴 **코드에서 역도출하지 말 것.** 세 문서 모두 본문에 경고를 박아 두었다.
> 코드에서 뽑은 요구는 요구가 아니라 **구현의 반영**이라, 모든 요구가 자동으로 "충족됨"이 되어
> *만들었어야 하는데 안 만든 것*이 영영 보이지 않는다.

### 3️⃣ `glossary.md` 채우기 — 정의 없는 **57건**

```powershell
python triangle_game\tools\harvest_glossary.py     # 후보 갱신
```

후보 §2 의 목록(`MatchMode`·`QuizSolveResult`·`aisim_labeler`·`duel_composer`…)에서
**코드를 읽어 확인된 것만** `glossary.md` 에 추가한다. **추측으로 채우지 않는다.**

### 4️⃣ 마이그레이션 마무리

| 할 일 | 비고 |
|------|------|
| 개별 Feature 문서에 **상위 링크** | 현재는 Unit `README.md` 까지만 |
| `documents_backup/` **삭제** (67MB) | 2️⃣3️⃣ 이 끝난 뒤 |
| `documents/supabase/` 10개 이동 | 🚫 **저장소 흡수 대기** |

### 5️⃣ 다른 프로젝트로 확대

`md_to_video`(제품형) · `ai_agent_skills`·`Dev_Wiki`(도구형) 는 아직 옛 구조다.
절차는 `documentation_system.md` §10, 재분류 기준은 §10.3.

> **triangle_game 에서 배운 것**: 폴더 이름이 아니라 **안에 든 것**이 위치를 정한다.
> 실사 없이 시작하면 중간에 기준이 흔들린다 — **`분류표.md` 를 먼저 만든다.**

---

## 3. ⏸️ 보류 중인 결정

### 3.1 저장소 통합 (`supabase2` · `firebase_proj`)

> **2026-07-28 결정: 당분간 보류. 필요할 때 다시 논의한다. 착수하지 말 것.**

재논의 때 다시 재지 않도록 측정 결과를 남긴다.

| 측정 | 값 |
|------|-----|
| 동시 커밋일 | `supabase2` **38/46 = 82.6%** · `firebase_proj` **9/11 = 81.8%** |
| 태그 | `triangle_game` **70** · 나머지 **0** |
| **빌드 시점 결합** | **0건** — 앱은 pub.dev 의 SDK 에 의존 |
| **경계 접점** | **5곳** — `metrics.md` §5 가 정본 |
| CI/CD · git hook | 세 저장소 모두 **0** |

**결론 요지**

- **subtree > submodule** — submodule 의 pinning 은 자식이 *빌드 시점 의존*일 때만 사실을 기록한다.
  여기 결합은 **런타임**이라 포인터가 실제 배포 조합을 보장하지 못한다.
- **버전 조합의 실제 손잡이는 git 이 아니라 `app_configs.min_version`** → `Decisions/0001`.
- **병합해야만 가능한 것 3가지, 지금 쓰는 것 0개** — ① 저장소 경계를 넘는 변경 계약
  ② 앱+백엔드 교차 변경의 원자적 commit ③ 경계를 넘는 `git bisect`.
- 재개한다면 **`firebase_proj` 부터**(28파일·정체), 방식은 **B안**(`hosting/firebase.json` 그대로).
  ⚠️ 루트에서 `firebase deploy` 를 그냥 치면 hosting 이 아니라 **remoteconfig 가 배포된다.**

### 3.2 Dev_Wiki 전면 폐지 (Pass B)

**흡수가 끝나면 조건이 충족된다** — `_moc` 4개 중 3개가 한 프로젝트 내부가 되고
남는 횡단 노트는 `tech-stack` 하나다. 근거: `Dev_Wiki/documents/Decisions/0001_pass_a_freeze.md`.

폐지 절차는 `documentation_system.md` **§9.5**. 🔴 **4번(위치 규칙을 자동 로드 파일에)이 실체다** —
없애는 것만으로는 효과가 없다.

---

## 4. 미커밋 (커밋은 사용자가 직접 — `[3.11]`)

| 저장소 | 내용 |
|--------|------|
| `triangle_game` | **신규** `documents/Task.md` · `glossary.md` · `metrics.md` · `Works/…/glossary_candidates.md` · `tools/update_metrics.py` · `tools/harvest_glossary.py` **수정** `documents/README.md` · `System_Design/SDD_Top.md` · `Integration_Test/…` · `Works/…/task.md` |
| `ai_agent_skills` | **신규** `documents/session_handoff.md`(이 문서) |
| 나머지 4개 | 없음 |

> 되돌리려면 `git -C triangle_game reset --hard HEAD` (직전 커밋 `43ba34f`).

---

## 5. ⚠️ 함정

### 5.1 손으로 센 수치를 믿지 말 것

**저장소 경계 접점을 손으로 `grep` 해 "3곳"으로 여러 문서에 적었는데 실제로는 5곳이었다.**
놓친 둘은 **호출이 여러 줄에 걸쳐** 있어 한 줄 검색에 안 걸렸다.

→ `python triangle_game\tools\update_metrics.py --check` 로 확인한다. **`metrics.md` §5 가 정본이다.**

### 5.2 `documents_backup/` 은 gitignore 되어 있다

`triangle_game/documents_backup/`(67MB)은 마이그레이션 전 사본이다.
**남겨 두면 "어느 쪽이 정본인가"가 생긴다.** 2️⃣3️⃣ 이 끝나면 지운다 — git 이력에도 있다.

### 5.3 `mechanism_study.md` 가 아직 위키 우선을 설명한다

`Dev_Wiki/documents/mechanism_study.md` 는 과거 기록이 아니라 **동작 원리 설명 문서**인데
*"개발 전 위키를 먼저 조회"* 가 남아 있다. Dev_Wiki 마이그레이션(2️⃣5️⃣) 때 함께 처리한다.

### 5.4 wiki 노트에 "거짓 신선"이 남아 있다

`recompile_stale.py rebaseline` 이 프로젝트 단위로만 동작해, 5건만 검토했는데 15개 노트의
기준선이 갱신됐다. **Pass A 동결로 실질 영향은 사라졌지만**, 되돌릴 경우 기억할 것.

---

## 6. 이 작업공간에서 확정된 규칙 (요약)

전문은 `documentation_system.md`.

| 규칙 | 내용 |
|------|------|
| 수명주기 3분류 | **갱신**(고쳐도 됨) · **누적**(새 항목만) · **박제**(못 고침) |
| **자동 생성** | `metrics.md` 는 생성기가 **쓴다**(§4.5·§4.5.5) · `glossary.md` 는 **쓰지 않는다**(§3.11.1). 가르는 것은 **수명주기** |
| 하위 Unit 문서 | **그 Unit 아래** — `subtree split` 이 prefix 밖을 안 가져가고, 밖으로 옮긴 것은 **삭제로 기록**된다 |
| 문서 이동 | 원위치에 **stub**. **애매하면 top** (승격은 삭제로, 강등은 추가로 나타나 비대칭) |
| 추적성 | **상향 단일 방향**. 하향은 backlink 로 얻는다 |
| 링크 | 표준 마크다운 **상대경로** |
| 검사 기준 문서 | `MRS`·시험 계획은 **코드에서 역도출 금지** — 동어반복이 된다 |

---

## 📖 용어 요약표 ([17])

| 용어 | 쉬운 설명 |
|------|-----------|
| 런북(runbook) | "지금 상태에서 어떻게 재개·운영하나"의 실행 지침 |
| 갱신/누적/박제 | 고쳐도 됨 / 새 항목만 추가 / 아무것도 못 고침 |
| 경계 접점 | 두 저장소가 **이름(문자열)으로** 맞물려 컴파일러가 못 잡는 자리 |
| 역도출 | 결과물에서 거슬러 올라가 상위 문서를 만드는 일. **검사 기준 문서에는 금지** |
| 동어반복 | 항상 참이라 아무것도 걸러내지 못하는 진술 |
| 거짓 신선 | 검토하지 않았는데 기준선만 갱신돼 "최신"으로 보이는 상태 |
| stub | 내용 없이 "진짜는 여기 있다"만 적어 둔 자리표시 문서 |
| `--check` 모드 | 파일을 쓰지 않고 **낡았는지만** 알려 주는 실행 방식 |
