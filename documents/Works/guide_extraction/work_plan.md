---
type: plan
updated: 2026-07-30
status: closed
source: [README.md, HANDOVER.md, documents/System_Design/typed_manifest_design.md, documents/SyRS/SyRS.md]
---

# `Guide/` 추출 — 절차를 한 곳으로 모으고 루트 README 를 링크로 좁힌다 (계획)

| 항목 | 내용 |
|------|------|
| **목적** | 세 곳에 흩어진 절차를 **`documents/Guide/`** 로 모으고, 저장소 루트 `README.md` 를 **§3.11.2 규정대로** 좁힌다 |
| **근거 규정** | 체계 **v7.13** §3.11.2(루트 README) · §3.8(Guide) · §1.1(도구형 `Guide/` 채택) |
| **규모** | **대**(§3.7.3) — 여러 세션. 계획서 · `Work_Task.md` · `walkthrough.md` |
| **상위 문서** | **없다.** 이 작업은 `SyRS`·`System_Design` 을 **이행하지 않고 고친다** — v7.10 이 다루지 않는 「설계 변경」이다(예정 9번의 **3번째 사례**) |
| **선행 조건** | **0단계(SyRS 보완)가 1·4단계의 선행**이다 — 먼저 하지 않으면 `boundary` 진술이 소실된다 |
| **현재 상태** | **착수**(2026-07-30) — 진척은 [Work_Task.md](Work_Task.md) 가 갖는다 |

---

## 1. 배경·목적

### 1.1 문제 — 절차가 세 곳에 있고 중복 4건이 실재한다

| 문서 | 절차 비중 | 성격 |
|---|---:|---|
| `HANDOVER.md` | 대부분 | onboarding + Guide 혼재 |
| 루트 `README.md` | **79/137행 = 58%** | Guide + Reference + SyRS + MoC 4종 겸임 |
| `System_Design/typed_manifest_design.md` | **293/736행 = 40%** | SDD 에 Guide·Reference·ADR·Analysis 혼재 |

**확정된 중복 4건** (2026-07-30 실측)

| # | 무엇 | 어디 ↔ 어디 | 증거 |
|:---:|---|---|---|
| 1 | 재배포 트리거 5항목 | 루트 README ↔ SDD §5.2 | **문자 그대로 동일.** ADR-0002 개명에서 **양쪽을 다 고쳐야 했다** |
| 2 | `boundary`(범위 밖) | 루트 README ↔ `SyRS §3` | **이미 어긋났다** — `installLocation` 이 SyRS 에 없다 |
| 3 | 사전 준비 목록 | HANDOVER §3 ↔ SDD §5.0 | 형태만 다름(확인 명령 ↔ 근거 표) |
| 4 | 불변식 5항목 | HANDOVER §7 ↔ `CLAUDE.md §1` | **4/5 항목 중복** |

### 1.2 왜 지금인가 — 예외 판정이 반증됐다

- `documents/README.md §3` 은 *"`Guide/` 가 없다"* 를 **예외**로 선언했다
  - 근거: *"절차 정본이 루트 README 에 이미 있다. **옮기면 두 벌이 된다**(SSOT)"*
- **반증**: 옮기지 **않아서** 두 벌이 됐다 — 위 4건
- **체계 §1.1**: `Guide/` 는 도구형 **채택 목록**에 있다. 조건부도 아니다
- **실측**: 다른 3개 프로젝트(`triangle_game`·`supabase2`·`firebase_proj`)에는 **이미 `Guide/` 가 있다**
- **판정**: 예외가 아니라 **미이행**이었다(v7.13 에서 정정 완료)

### 1.3 실질 이득 — 검사망이 넓어진다

| | 현재 | 이 작업 후 |
|---|---|---|
| 절차 위치 | 루트 README (검사망 **밖**) | `documents/Guide/` (검사망 **안**) |
| 링크 깨짐 | ❌ 탐지 못 함 | ✅ E3 |
| frontmatter 규격 | ❌ 없음 | ✅ F1·F2 |
| `type`↔폴더 | ❌ | ✅ L1 |

> **증거**: ADR-0002 개명에서 루트 README 2곳을 고쳐야 했으나 **검사기는 침묵했다**(체계 §3.11.2 인용).

---

## 2. 범위

### 2.1 포함 — 8단계

| # | 단계 | 대상 |
|:---:|---|---|
| **0** | `SyRS` 보완 — **선행** | SR-20 정정 + **SR-26 신설** |
| **1** | `Guide/` 3문서 신설 | `install.md` · `workflow.md` · `verify.md` |
| **2** | 근거 분리 | 절차의 *"왜"* → `SyRS`/`Decisions` 링크(§3.8) |
| **3** | 중복 제거 | SDD §5 → Guide 링크 · HANDOVER §7 → `CLAUDE.md §1` |
| **4** | 루트 README 축약 | §3.11.2 규정대로 |
| **5** | `HANDOVER.md` 삭제 | 인바운드 6곳 처리 |
| **6** | `documents/README.md` 갱신 | §2 정본 표 · §3 예외 행 삭제 |
| **7** | 검증 | `check_docs` · `install.ps1 -DryRun`·`-Validate` |

### 2.2 제외 — 이유를 함께 적는다

| 제외 대상 | 왜 |
|---|---|
| **SDD 분해**(§2 결정 근거 → `Decisions/` · §10 검증 → `Integration_Test/` · §12 → `Reference/`) | 별 작업이다. 73 KB 를 5개로 쪼개고 ADR 번호·추적성을 재배선해야 한다 → 예정 등록 권고 |
| **SDD §10.4 잔여 검증 절차**(91행) | 위 분해의 일부다. `verify.md` 는 HANDOVER §5·§6 만 받는다 |
| `profiles/README.md`·`profiles/memory_policy.md` | `documents/` 밖이며 **`profiles/` 폴더 자체의 설명**이다. 링크만 갱신 |
| 다른 5개 프로젝트의 H1 통일 · `type: map` 정정 | 예정 7번(다른 프로젝트 적용)의 몫 |
| **W2 정탐 31건** | §0.1 이 *"손댈 때 함께"* 로 정했다 |

---

## 3. 설계 판단

### 3.1 `Guide/` 는 **3문서**로 한다 — `onboarding.md` 를 만들지 않는다

**수집원 → 목적지**

| Guide 문서 | 받는 것 |
|---|---|
| **`install.md`** | HANDOVER §3 사전 준비 · §4 설치<br>루트 README §부트스트랩 · §작업방식 프로필 적용 · §Claude(플러그인 패키징)<br>SDD §5.0 Prerequisites · §5.1 신규 장치 부트스트랩 |
| **`workflow.md`** | 루트 README §일상 워크플로<br>SDD §5.2 일상 편집→동기화 · §5.3 transform 빌드 · §5.4 신규 CLI 추가 · §5.5 신규 스킬 추가 |
| **`verify.md`** | HANDOVER §5 제대로 됐는지 확인 · §6 안 될 때(문제 해결) |

**`onboarding.md` 를 만들지 않는 근거**

- HANDOVER 의 고유 가치는 내용이 아니라 **순서**다 — *무엇을 받나 → 준비 → 설치 → 확인 → 지킬 것*
- 그 순서는 **루트 README 의 링크 순서**로 그대로 표현된다
- 별 문서를 만들면 **링크만 담는 얇은 중간층**이 된다
  - §1.4 가 같은 것을 `boundary`했다 — *"처음부터 링크만 담으면 옮길 것이 없다"*
- 체계 §3.8 의 *"onboarding 절차서"* 열거는 여전히 유효하다 — **`install.md` 가 그 역할을 겸한다**
- **확신도**: 중간 — 순서를 README 링크로 대체하는 것이 충분한지는 써 봐야 안다

### 3.2 SDD §5 전체를 옮긴다 — §5.4 는 `boundary`에 있다

| 절 | 옮기나 | 근거 |
|---|:---:|---|
| §5.0 Prerequisites | ✅ `install.md` | 절차 + 확인 명령 |
| §5.1 부트스트랩 | ✅ `install.md` | 절차 |
| §5.2 일상 동기화 | ✅ `workflow.md` | 절차 · **중복 1의 당사자** |
| §5.3 transform 빌드 | ✅ `workflow.md` | 절차 |
| §5.4 신규 CLI 추가 | ⚠️ `workflow.md` | **`boundary`에 있다** — 설계 확장 절차다 |
| §5.5 신규 스킬 추가 | ✅ `workflow.md` | 절차 |

- **§5.4 판단**: *"어떻게 하나"* 이므로 Guide 다. 다만 **설계에 CLI 를 더하는 것**이라 SDD 성격도 있다
- **대응**: `workflow.md` 로 옮기고 **SDD 에 링크 + 「설계상 고려사항」 한 단락만 남긴다**
- **확신도**: 중간

### 3.3 근거는 지우지 않고 **링크로 바꾼다** (§3.8)

- **§3.8 규정**: *"`Guide` 에는 «왜» 를 쓰지 않는다. 절차만 쓴다. 이유는 `Decisions/` 또는 `Analysis/` 로."*
- **현재 루트 README 절차에는 근거가 붙어 있다**
  - 예: *"**권한 목록은 이식하지 않는다.** 일회성 실험 명령이 섞이면 새 장치에서 확인 없이 실행되기 때문이다"*
- **근거를 지우기만 하면 «왜인지 모르는 절차»** 가 된다
- **처리 규칙**

| 근거 성격 | 어디로 | Guide 에 남기는 것 |
|---|---|---|
| `boundary` 진술(*"안 한다"*) | `SyRS §3` | `→ SR-21` 링크 |
| 설계 판단 | `Decisions/` | ADR 링크 |
| 측정 결과 | `Analysis/` | 링크 |

### 3.4 HANDOVER §7 은 Guide 로 가지 않는다

- **정본**: `ai_agent_skills/CLAUDE.md §1 불변식`
- **대조 결과**

| HANDOVER §7 | `CLAUDE.md §1` |
|---|---|
| 1. 원본은 이 저장소에서만 고친다 | ✅ 불변식 1 |
| 2. **마커 안을 고치지 않는다** | ⚠️ **정확히 같지 않다** — 불변식 3 은 *"마커를 수정·삭제하지 않는다"* |
| 3. merge-block 마커를 지우지 않는다 | ✅ 불변식 3 |
| 4. 편집 후 배포한다 | ✅ 불변식 2 |
| 5. 커밋·푸시는 사람이 한다 | ✅ 작업 원칙 `[3.11]` |

- **2번은 `CLAUDE.md §1` 에 보충해야 한다** — *"마커 **안 내용**을 로컬에서 고치면 다음 배포에 덮인다"*
- **결과**: 루트 README 에는 *"지켜야 할 것 → `CLAUDE.md §1`"* **링크 한 줄**만 남는다

### 3.5 새 발견 — `SyRS` 에 없는 `boundary`가 하나 더 있다

HANDOVER §2 「못 받는 것」과 `SyRS §3` 을 대조했다.

| HANDOVER §2 | SyRS 대응 |
|---|---|
| 권한 목록 | ✅ SR-21 |
| 자격증명 · 계정 정보 | ✅ SR-22 |
| 자동 메모리 **내용** | ✅ SR-23 |
| **프로젝트 소스 코드** | ❌ **없다** |
| 외부 스킬(hyperframes 등) | ✅ SR-25 |

- **판정**: **SR-26 신설**이 필요하다 — *"프로젝트 소스 코드 이식 — 이 저장소는 **방식**만 담는다"*
- **확신도**: 높음 — `SyRS §3` 전문을 대조
- **의미**: 중복 2건(README·HANDOVER)에서 **양쪽 다 SyRS 로 못 옮겨진 항목**이 2개였다(`installLocation` + 소스 코드)

### 3.6 루트 README 최종 구성 (§3.11.2 + B안)

```text
# ai_agent_skills
  Overview            이 저장소가 무엇인가 (HANDOVER §1 + 현행 도입부)
  받는 것 / 못 받는 것  표 요약 + → SyRS §3 링크        (HANDOVER §2)
  Quick Start         clone + install 3줄 + → Guide/install.md   ← B안
  디렉터리 구조         현행 유지 (구조 설명은 Overview 성격)
  어디부터 읽나         1) install → 2) verify → 3) CLAUDE.md §1
  문서 지도            → documents/README.md
  범위 밖              제목만 나열 + → SyRS §3
  버전관리             현행 유지 (짧다)
```

- **담지 않는 것**(§3.11.2): 절차 전문 · 요구 전문 · 설계 근거 · 불변식

### 3.7 작업 순서 — 선행을 먼저 치운다

```text
0. SyRS 보완 (SR-20 정정 + SR-26 신설)     ← 2·4단계의 선행
     ↓
1. Guide 3문서 신설 (내용 이관)
     ↓
2. 근거 분리 (SyRS/Decisions 링크로)        ← 0 이 끝나야 링크 대상이 있다
     ↓
3. 중복 제거 (SDD §5 → 링크 · CLAUDE.md §1 보충)
     ↓
4. 루트 README 축약                        ← Guide 가 실재해야 링크가 열린다
     ↓
5. HANDOVER.md 삭제 (인바운드 6곳)
     ↓
6. documents/README.md (§2 정본 표 · §3 예외 행 삭제)
     ↓
7. 검증
```

> **4·6 을 1보다 먼저 하면 E3(깨진 링크)가 난다.** `Guide/` 가 없는데 링크를 걸게 된다.

---

## 4. 영향 범위 (연관 코드)

| 대상 | 무엇이 바뀌나 | 단계 |
|---|---|:---:|
| `documents/SyRS/SyRS.md` | SR-20 에 `installLocation` · **SR-26 신설** | 0 |
| `documents/Guide/install.md` | **신설** | 1 |
| `documents/Guide/workflow.md` | **신설** | 1 |
| `documents/Guide/verify.md` | **신설** | 1 |
| `documents/System_Design/typed_manifest_design.md` | §5.0~§5.5 → Guide 링크 (§5.4 는 한 단락 남김) · 개정 이력 rev.19 | 3 |
| `ai_agent_skills/CLAUDE.md` | §1 불변식에 *"마커 안 내용"* 보충 | 3 |
| `README.md` (루트) | **전면 축약** — §3.6 구성으로 | 4 |
| `HANDOVER.md` | **삭제** | 5 |
| `documents/README.md` | §2 정본 표 1줄(→`Guide/`) · §3 예외 행 **삭제** | 6 |
| **박제·누적 6곳** | HANDOVER 인바운드 — 노후 배너(§5.3 (b)) | 5 |
| **skill** `doc-place`·`doc-work` | *"`README` §범위 밖"* 참조 확인 — 그 절이 사라진다 | 2·4 후 |

**HANDOVER 인바운드 실측 6곳**

| 성격 | 위치 | 처리 |
|---|---|---|
| 활성 1 | 루트 `README.md:8` | 축약 시 함께 제거(4단계) |
| 박제 4 | `Works/workspace_profile_portability/Work_Task.md` ×3 · `doc_system_migration` ×1 | 노후 배너 |
| 누적 2 | `CHANGELOG.md` ×2 | 배너 불필요 — 변경이력은 시점을 스스로 밝힌다 |

> **stub 은 남기지 않는다** — §4.10 은 `top ↔ sub` **저장소 간 이동**에만 적용된다.
> HANDOVER 를 찾는 사람은 GitHub 에서 **README 가 먼저 뜨므로** 도달한다.

---

## 5. 검증 계획

| # | 항목 | 통과 기준 |
|:---:|---|---|
| 1 | 링크 무결성 | **E3 0건** — 특히 루트 README → `Guide/`, Guide → `SyRS` |
| 2 | frontmatter | **F1·F2 0건** — 신설 3문서가 `type: guide` |
| 3 | 배치 정합 | **L1 0건** — `Guide/` 에 `type: guide` 만 |
| 4 | 중복 소멸 | 재배포 트리거·`boundary`·사전 준비·불변식이 **각각 한 곳에만** 존재 |
| 5 | `boundary` 보전 | `SyRS §3` 이 README·HANDOVER 의 `boundary` 진술을 **빠짐없이** 담는다(`installLocation`·소스 코드 포함) |
| 6 | 배포 무영향 | `install.ps1 -DryRun`·`-Validate` 결과가 **작업 전과 동일** |
| 7 | 루트 README 규정 준수 | §3.11.2 「담지 않는 것」 5종이 **없다** |
| 8 | skill 정합 | `README §범위 밖` 을 참조하는 skill 문구가 갱신됐다 |

- **4번이 이 작업의 실질 검증이다** — 문서를 옮긴 것이 아니라 **중복을 없앤 것**이 목적이다
- **되풀이되는가**: 아니다 → 검증 기록은 `walkthrough.md` 에(§3.6.1)

---

## 6. 되돌리기

| 단계 | 되돌리는 법 | 위험 |
|---|---|:---:|
| 0 (SyRS) | `git revert` — 표 2행 | 낮음 |
| 1 (Guide 신설) | 파일 3개 삭제 | 낮음 |
| 2·3 (근거 분리·중복 제거) | `git revert` | **중간** — 원본을 지운 자리라 되돌리려면 내용 복원이 필요 |
| 4 (README 축약) | `git revert` | **중간** — 같은 이유 |
| 5 (HANDOVER 삭제) | `git revert` 로 파일 복원 | 낮음 — git 이 내용을 갖고 있다 |
| 6·7 | `git revert` | 낮음 |

> **커밋을 단계별로 나눈다.** 특히 **2·3·4 를 한 커밋에 넣지 않는다** —
> 원본을 지우는 단계이므로 되돌릴 지점이 필요하다.

---

## 변경이력

- **2026-07-30** — 최초 작성. 체계 **v7.13** 개정(§3.11.2 신설)이 선행으로 끝난 뒤 착수한다.
  이 작업의 목적은 **문서를 옮기는 것이 아니라 중복 4건을 없애는 것**이다 —
  옮기기만 하고 원본을 남기면 지금과 같은 상태가 된다.
  작성 중 **`SyRS` 누락 2건**(`installLocation` · 프로젝트 소스 코드)을 새로 발견해 0단계에 넣었다.

---

## 용어 요약표 (`[17]`)

| 용어 | 쉬운 설명 |
|------|-----------|
| Guide | **절차만** 담는 문서. 왜는 쓰지 않는다(체계 §3.8) |
| onboarding | 처음 받는 사람이 시작할 수 있게 돕는 안내 |
| Quick Start | 저장소 첫 화면의 최소 실행 명령 3줄. 정본은 `Guide/` |
| 담지 않는 것으로 정의 | 무엇을 빼는지로 문서 역할을 못 박는 방식(§3.11.2) |
| 검사망 | `check_docs.py` 가 훑는 범위. `documents/` 안뿐이다 |
| 얇은 중간층 | 링크만 담아 **옮길 내용이 없는** 문서. 만들지 않는 편이 낫다 |
| 노후 배너 | 박제 문서가 낡았음을 맨 위에 알리는 줄(§5.3 (b)) |
| SR-NN | `SyRS` 의 요구 식별자. `boundary` 진술의 정본 |
| 설계 변경 | 설계를 이행하지 않고 **설계 문서 자체를 고치는** 작업 |
| 선행 조건 | 그것이 끝나야 다음을 할 수 있는 것. 여기서는 0 → 2·4 |
