---
type: reference
updated: 2026-08-14
status: reviewed
tag: t259437139087
source: [scripts/check_change_contract.py, documents/change_contract.common.yaml, skills/change-contract/templates/change_contract.yaml]
---

# change-contract — 내부 동작과 규칙 스키마 (조회용)

| 항목 | 내용 |
|------|------|
| **무엇** | *"여기를 고치면 저기도 고쳐야 한다"* 를 **바꾼 파일에 맞춰** 알려주는 장치 |
| **수명주기** | **[갱신]** — 구현이 바뀌면 이 문서를 고친다 |
| **명령어 사용법 정본** | `skills/change-contract/SKILL.md` — **여기서 반복하지 않는다**(SSOT) |
| **왜 이렇게 만들었나** | [ADR-0001](../Decisions/0001_change_contract_design.md)<!--r664921806324--> **[박제]** |
| **성격** | **경보이지 차단이 아니다.** 오탐이 나므로 무시할 수 있어야 한다 |
| **구현물** | 엔진 `scripts/check_change_contract.py`(저장소 루트) · skill `skills/change-contract/`(`SKILL.md` · `templates/`) |

---

## 1. 흐름

```text
설치(프로젝트당 1회)
  엔진은 «설치하지 않는다» — check_docs.py 와 같이 하나를 공유한다 (2026-07-31 전환)
  1. (선택) documents/change_contract.yaml   <- templates/ 를 복사(빈 상태로 시작)
                                                공통 규칙으로 충분하면 만들지 않는다
  2. CLAUDE.md 에 "코드 수정 후 실행" 편입

사용  — 절차 정본은 skills/change-contract/SKILL.md 다. 여기서 되풀이하지 않는다
  python <ai_agent_skills>/scripts/check_change_contract.py --root .          # 커밋 안 한 변경
  python <ai_agent_skills>/scripts/check_change_contract.py --root . --all    # 규칙 전체
```

**종료 코드 1 = 확인할 항목 있음. 렌더·빌드를 막지 않는다.**

> **엔진을 프로젝트마다 복사하던 모델은 2026-07-31 에 버렸다** — 사본은 반드시 갈라지고,
> 규칙이 공통인데 그릇만 프로젝트별인 것이 앞뒤가 맞지 않았다.
> **이 문서는 그 뒤로도 옛 흐름을 적고 있었다**(2026-08-24 정정) — 가리키던
> `skills/change-contract/scripts/` 는 **없는 경로**였다.

---

## 2. 동작 원리

```text
git diff --name-only
    ↓  (1) 바뀐 파일 목록
규칙의 when.files 와 대조
    ↓  (2) 걸린 규칙만 추림
when.symbols / when.content 검사 (선택)
    ↓  (3) 무관한 수정에 매번 뜨지 않게 좁힘
then 의 각 경로가 이번 변경에 포함됐나?
    ↓  (4) 완료 판정 4상태
출력 — 안 한 것만 펼치고, 한 것은 접는다
```

### 2.1 바뀐 파일 수집

기본은 **커밋하지 않은 변경**이다.

```text
git diff --name-only HEAD                   # 수정·스테이지
git ls-files --others --exclude-standard    # 추적되지 않는 새 파일
```

`--base <ref>` 를 주면 `<ref>...HEAD` 범위를 본다.
작업이 여러 커밋에 걸쳐 있으면 기본값으로는 앞 커밋의 작업이 안 보이므로 `--base` 가 필요하다.

> 실제로 이 함정을 겪었다 — 문서를 이전 커밋에서 고쳤는데 *"안 고쳤다"* 고 떴다.

### 2.2 규칙 매칭 — 조건 세 가지

| 조건 | 뜻 | 언제 쓰나 |
|---|---|---|
| `files` | 이 파일이 바뀌었을 때 | 필수 |
| `symbols` | 그 파일의 **이 심볼 근처**가 바뀌었을 때 | 자주 고치는 큰 파일 |
| `content` | 바뀐 내용에 **이 낱말**이 있을 때 | 문서 규칙(예: "현재 버그") |
| `content_re` | 바뀐 내용이 **이 정규식**에 걸릴 때 | 낱말로는 못 가르는 **행 형태** |

> `files` 만 쓰면 그 파일을 건드릴 때마다 뜬다.
> `documents/**` 같은 넓은 규칙에 이것만 쓰면 **문서를 고칠 때마다 경고가 떠 곧 무시된다.**

> **셋의 결합 방식 (2026-08-07 · 실측으로 명시)**
>
> | 어디 | 결합 |
> |---|---|
> | `symbols` **안**의 여러 값 | **OR** — 하나만 걸리면 통과 |
> | `content` **안**의 여러 값 | **OR** |
> | `content_re` **안**의 여러 값 | **OR** |
> | `symbols` · `content` · `content_re` **사이** | **AND** — 있는 조건은 모두 통과해야 한다 |
>
> **적혀 있지 않아 실제로 틀리게 일반화한 적이 있다** — 한 계획 초안이
> *"`symbols` 는 AND"* 로 적었다. 코드를 읽고도 그렇게 됐다(`evaluate` 의 `any` 두 줄).
> **조건을 넓힐 때 이 표를 먼저 본다.**

### 2.3 심볼 판정 — hunk 헤더를 읽는다

**바뀐 줄만 보면 안 된다.**
함수 **안**의 한 줄을 고치면 함수 이름은 바뀐 줄에 나타나지 않는다.
그런데 *"설정 키 추가"* 가 정확히 그 형태다 — `merge_config_defaults` 안에 한 줄이 추가될 뿐이다.

git 은 이 문제를 위해 hunk 헤더에 **감싸는 함수**를 적어 준다.

```text
@@ -775,1 +775,4 @@ def merge_config_defaults(config_block: dict, fm: dict) -> dict:
                                  ↑ 이 부분을 심볼 판정에 함께 쓴다
```

그래서 엔진은 `git diff -U0` 출력에서
**바뀐 줄(`+`/`-`) + `@@` 헤더의 문맥**을 모두 이어 붙여 심볼을 찾는다.

### 2.4 완료 판정 — 네 가지 상태

| 상태 | 뜻 | 표시 |
|---|---|---|
| `done` | 이번 변경에 그 파일이 포함됨 | ✅ |
| `done_guess` | **git 이 못 보는 경로**라 수정 시각으로 추정 | ✅ (추정임을 명시) |
| `todo` | 추적 중인데 안 바뀜 → 진짜 미완료 | ⬜ |
| `manual` | 경로가 특정되지 않음(`(해당 문서)` 등) | ⬜ (사람 판단) |

> **`done` 의 한계 — 「파일」이지 「그 줄」이 아니다 (2026-08-07 · 실사고로 명시)**
>
> `done` 은 **그 파일이 이번 변경에 들어 있는가** 만 본다.
> 그래서 **한 문서 안에서 엉뚱한 구역만 고쳐도 만족된다.**
>
> 실제로 났다 — `Project_Task.md` 의 **완료 목록에 한 줄 더하는 것**만으로
> `work-task-updated` 가 접혔고, 그 옆의 **진행 중 표는 낡은 채로 남았다.**
> 실측: 최근 40커밋 중 진척서를 고친 **18건 가운데 13건**이 이 문서를 함께 고쳤다 —
> **규칙은 거의 늘 초록불이었다.**
>
> **침묵보다 나쁘다.** 경보가 없으면 사람이 의심이라도 하는데, **초록불은 확인을 멈추게 한다.**
>
> **엔진을 고쳐서는 못 푼다** — 구역 경계를 계약이 알아야 하기 때문이다.
> 이 자리는 **검사기가 맡는다** — 검사 `W11`([체계 §4.6]<!--r111260224460-->)이 그 한 형태다.
> **규칙을 넓히기 전에 «파일 단위로 판정되는가» 를 먼저 묻는다.**

**`done_guess` 가 필요한 이유** — 어떤 저장소는 문서 폴더를 gitignore 한다(예: 위키 정본을 다른 곳에 두는 layout B).
그러면 그 경로는 `git diff` 에 영원히 안 나타나 **항상 미완료로 뜬다.**
그래서 추적되지 않는 경로는 **트리거 파일보다 나중에 수정됐는지**로 판정하고, 추정임을 출력에 밝힌다.

### 2.5 출력 — 접는 것이 핵심이다

```text
✔ [config-key-added] 설정 키를 추가·변경했다
    ← scripts/agent1_build_timeline.py
    ✅ 이미 함께 고친 곳 5개 (그중 1개는 수정 시각 추정)
```

안 한 것만 펼치고 한 것은 개수로 접는다. **근거는 [ADR-0001](../Decisions/0001_change_contract_design.md)<!--r664921806324--> 의 「결과」.**

---

## 3. 규칙 파일 스키마

```yaml
version: 1
rules:
  - id: config-key-added                  # 짧고 고유
    title: 설정 키를 추가·변경했다          # 사람이 읽을 한 줄
    when:
      files: ["src/config_defaults.py"]
      symbols: ["DEFAULTS", "merge_config"]     # 선택
      content: ["TODO", "현재 버그"]             # 선택
      content_re: ["^-\|\s*[0-9]+\s*\|"]        # 선택 — 행 «형태»
    then:
      - path: ui/catalog.py
        what: 카탈로그 행 + 라벨 번역 추가        # ⚠ 없으면 못 따른다
        guard: tests/test_catalog.py::test_covers_every_key
    note: |
      왜 이 규칙이 생겼는지(선택). 실제 사고를 적어 두면 다음 사람이 이해한다
```

### `guard:` 필드가 만드는 것 — 자동화 후보 목록

```text
$ python scripts/check_change_contract.py --all
  - ui/catalog.py                    ↳ 가드: tests/test_catalog.py::test_covers_every_key
  - docs/schema.md                   ↳ 가드 없음(자동화 후보)
```

**가드가 없는 항목이 다음에 자동화할 후보다.** 설계 의도는 [ADR-0001](../Decisions/0001_change_contract_design.md)<!--r664921806324-->.

---

## 4. 이식 구조 — 사본을 두지 않는다

```text
엔진   ai_agent_skills/scripts/check_change_contract.py   <- 하나뿐. 모두가 이것을 부른다
공통   ai_agent_skills/documents/change_contract.common.yaml
고유   <project>/documents/change_contract.yaml           <- 선택. 없어도 된다
```

엔진에는 프로젝트 지식이 없다. 경로만 `--root`·`--contract` 로 맞춘다.
의존성은 **PyYAML + 표준 라이브러리 + git** 뿐이다.

### 드리프트 방지 — 사본을 없애는 쪽으로 갔다

**종전에는 「원본 1개 + 사본 N개」였다** — 사본 상단에 *"여기서 고치지 말라"* 를 적고
바이트 동일을 시험으로 고정했다. **두 겹을 쌓아 막던 구조다.**

**2026-07-31 에 그 구조 자체를 버렸다.** 사본은 반드시 갈라지고,
규칙이 공통인데 그릇만 프로젝트별인 것이 앞뒤가 맞지 않았다.
`check_docs.py` 와 같이 **하나를 공유**한다 — 막을 드리프트가 애초에 없다.

엔진에 프로젝트 이름이 새어 들어가지 않는지는 **여전히 시험이 고정한다.**

```python
for leaked in ("agent1_build_timeline", "conti_model", "subtitle"):
    assert leaked not in src, "엔진에 프로젝트 지식이 새어 들어갔다"
```

### 배포

`skills/` 아래 폴더를 추가하면 **manifest 수정 없이** 배포된다(`skills-codex`·`skills-gemini` 가 `granularity: per-item`).

| CLI | 반영 |
|---|---|
| Claude Code | directory 소스 라이브 로딩 → `/reload-plugins` 만 |
| Codex | junction → `install/sync_all.ps1` |
| Antigravity | copy → `install/sync_all.ps1` |

---

## 5. 앞으로 (후속 후보)

1. **`guard: 없음` 항목 승격** — 예: *"스키마 문서에 새 설정 키가 표로 존재하는가"* 는 정규식으로 검사 가능
2. **다른 프로젝트 도입** — 빈 템플릿으로 시작해 사고가 날 때마다 한 줄씩
3. **git 훅 연결** — 커밋 시 자동 실행(차단 없이 경고만). 도입 순서는 [체계 §4.5.4]<!--r179541641369--> 참조

---

## 변경이력

- **2026-08-14** — `content_re`(정규식 조건)를 등재했다. `content` 는 **단순 포함**이라
  행의 **형태**를 못 가른다 — 실측에서 `-| `(아무 행 삭제)는 40커밋 중 **27건**(68%) 발화했고,
  「첫 칸이 숫자인 행」으로 좁히면 **15건**(38%)이었다. 기존 `content` 는 손대지 않고 키를 더했다.

- **2026-08-07 (2차)** — §2.4 에 **`done` 의 한계**를 명시했다 — 「파일」이지 「그 줄」이 아니다.
  🔴 **실사고에서 나왔다** — 완료 목록에 한 줄 더하는 것만으로 규칙이 접혀,
  같은 문서의 **진행 중 표가 낡은 채로 통과**했다. **못 잡은 것이 아니라 «잡았다» 고 잘못 말했다.**
  **엔진으로는 못 푼다**(구역 경계를 계약이 알아야 한다) — 검사 `W11` 이 그 자리를 맡는다.

- **2026-08-07** — §2.2 에 **조건 셋의 결합 방식**을 명시했다(`symbols`·`content` 안은 OR, 사이는 AND).
  🔴 **적혀 있지 않아 실제로 틀리게 일반화한 적이 있다** — 한 계획 초안이 *"`symbols` 는 AND"* 로 적었다.
  코드를 읽고도 그렇게 됐으므로 **조회용 문서가 그 자리를 메워야 한다.**

- **2026-07-29** — `change_contract/design_and_usage.md` 에서 **내부 동작만 분해**해 조회용 문서로 만들었다([체계 §10.3]<!--r162479871438-->).
  설계 근거는 [ADR-0001](../Decisions/0001_change_contract_design.md)<!--r664921806324--> 로 갔다 — 수명주기가 다르기 때문이다
  (동작은 구현이 바뀌면 **고쳐야** 하고, 결정은 **고치면 안 된다**).

- **2026-07-19** — 원 문서 최초 작성 (Claude Code Opus 4.8).

---

## 용어 요약표 ([WP-17]<!--r615032407641-->)

| 용어 | 쉬운 설명 |
|------|-----------|
| 변경 계약 | *"여기를 고치면 저기도 고쳐야 한다"* 를 적어 둔 규칙 파일 |
| hunk 헤더 | `git diff` 의 `@@ … @@` 줄. 변경을 **감싸는 함수 이름**이 들어 있다 |
| 트리거 파일 | 규칙을 발동시킨, 실제로 바뀐 파일 |
| 가드(guard) | 빠뜨리면 테스트가 실패해 진행이 막히는 장치 |
| `done_guess` | git 이 못 보는 경로를 **수정 시각으로 추정**해 완료 판정한 상태 |
| gitignore | git 이 추적하지 않도록 지정한 파일·폴더 |
| SSOT | 한 사실의 유일한 원본. 나머지는 링크만 건다 |
| 드리프트 | 원본과 사본이 갈라져 서로 달라진 상태 |
| junction | Windows 의 폴더 바로가기. 원본을 고치면 즉시 반영된다 |
