---
type: guide
updated: 2026-10-29
status: draft
tag: t172115493465
source: [scripts/export_public.py]
---

# 공개본 내보내기 — 준비 · 한 번 내보내기 · 공개 전 검토 · 보내기

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **이 문서가 답하는 것** | *"공개본을 어떻게 내보내나"* · *"공개 전 검토에서 AI 와 사람은 각각 무엇을 하나"* · *"보낸 뒤 같은 장치의 공개 사본 clone 은 누가 움직이나"* |
| **답하지 않는 것** | 왜 이렇게 생겼나 — 설계 [DD-TM-07]<!--r284570143940--> · [DD-TM-08]<!--r461320478885--> 가 갖는다 |
| **도구** | `scripts/export_public.py` — 작업 저장소는 건드리지 않는다. 사본을 저장소 밖에 떠서 그것만 고친다 |
| **작성자** | Claude Opus 5.5 |

---

## 1. 준비 — 장치마다 한 번

| 무엇 | 어디에 |
|---|---|
| 정리 규칙 | `local.config.yaml`(git 밖)의 `public_export:` — 공개용 원격 · noreply · 이름 · 실제 주소 · 치환 규칙 · 비밀값 검사기 경로 |
| 비밀값 검사기 | gitleaks 공식 배포본 — 저장소 밖에 풀고 체크섬을 확인한다. 경로를 위 `gitleaks:` 에 적는다 |
| 정리 도구 | `pip install git-filter-repo` |
| 검토 규칙 | `documents/secret/level_2/public_review/rules.yaml` — 사람이 쓴다(낱말 자체가 비밀일 수 있다) |

- 칸 이름의 견본은 `local.config.example.yaml` 이 갖는다.
- **값은 저장소에 커밋하지 않는다** — 값 자체가 개인 정보다.

## 2. 한 번 내보내기 — 관문까지(보내지 않는다)

```powershell
python scripts/export_public.py --out <저장소 밖 빈 폴더>
```

| 관문 | 실패하면 |
|---|---|
| 비밀값 | 검사기 보고서(값은 가렸다)를 보고, 오탐이면 `.gitleaks.toml` 에 «경로와 값의 꼴» 로 예외를 더한다 |
| 개인 정보 | 정리 규칙이 놓친 꼴이다 — 장치 설정의 `replace:` 를 넓힌다 |
| 닻 번호 | 치환 규칙이 주석 안의 번호를 건드렸다 — 그 규칙을 좁힌다 |
| 공개본 자체 | 기준 사본(정리하지 않은 clone)보다 늘어난 지적 · 실패다 — `<출력>/work/self_check.txt` |
| 이어짐 | 앞선 공개본이 조상이 아니다 — **force push 하지 않는다.** 사람에게 묻는다 |
| 공개 전 검토 | 판정이 빈 후보가 있다 — 아래 3 |

- 커밋된 `main` 만 나간다 — 작업 트리의 미커밋 변경은 담기지 않는다.
- `--no-self` 는 공개본 자체 관문을 건너뛴다. 빠르지만 그러면 보내지 못한다.
- 정리 전에 **«정리 규칙이 마지막 보내기와 다르다»** 가 나오면, 일부러 바꾼 것인지 먼저 본다.
  일부러가 아니면 장치 설정을 그 판의 규칙 사본(`documents/secret/level_1/public_export/<날짜>_<공개8>/`)으로 되돌리고 다시 돈다 — 그대로 두면 이어짐 관문이 멈춘다.
- 끝에 출력의 규칙 파일(`work/mailmap` · `work/expressions`)과 기준 사본(`baseline/`)을 지운다 — 관문을 통과했든 멈췄든 같다.
  진단에 그것이 필요할 때만 `--keep` 을 주고, 다 보면 지운다. 정리한 사본 · 대응표 · 관문 보고서는 남는다.

## 3. 공개 전 검토 — 도구가 고르고 · AI 가 읽고 · 사람이 판정한다

**보고서**: `documents/secret/level_2/public_review/<날짜>_report.md` — 후보 하나가 `### R-NNN · <내용 해시>` 한 덩어리다.

### 3.1 AI 가 하는 일 — «판독» 과 «권고» 를 채운다

1. 후보의 «자리»(`경로:줄 @<사본 커밋> (원본 <원본 커밋>)`)를 사본에서 연다 — `git -C <출력>/copy show <사본 커밋>:<경로>` 로 앞뒤 줄을 읽는다.
   출력이 이미 없으면 작업 저장소에서 `git show <원본 커밋>:<경로>` 로 연다.
2. **판독**에 한두 문장 — *무엇이* 적혔고 *왜* 비공개로 보이거나 안 보이나.
   - 실제 수치 · 이름 · 내부 사정이면 그렇다고 적는다. 기술 용어 · 측정값 · 가짜 값이면 그렇다고 적는다.
3. **권고**에 `그대로 낸다` 또는 `옮긴다` 하나.
4. **판정 칸은 비워 둔다** — 사람의 몫이다.

- **판독을 다른 모델로 보내지 않는다** — 비밀 후보를 보낼 곳이 하나 늘어난다. 이 저장소에서 일하는 AI 세션이 읽는다.
- 확신이 없으면 «확신 없음» 을 적는다 — 추정을 단정처럼 쓰지 않는다.

### 3.2 사람이 하는 일 — «판정» 을 채운다

| 판정 | 뜻 | 다음 |
|---|---|---|
| `그대로 낸다` | 공개해도 된다 | 다시 내보내면 `verdicts.tsv` 에 쌓이고, 같은 글자는 다시 묻지 않는다 |
| `옮긴다` | 공개하면 안 된다 | 그 문서를 작업 저장소에서 비밀 등급 폴더(`documents/secret/level_2/`)로 옮기고 커밋한 뒤 다시 내보낸다 |

- **판정의 열쇠는 «내용 해시» 다** — 자리가 달라도 같은 글자면 판정됨이고, 글자를 고치면 다시 묻는다.
- `옮긴다` 로 판정한 글자가 사본에 남아 있으면 관문이 멈춘다 — 줄을 지우는 것만으로는 이력에 남으므로, 문서를 옮겨 정리가 이력째 빼게 한다.

### 3.3 범위

- 앞선 공개본이 있으면 그 «뒤» 의 커밋만 본다 — 정리가 결정적이라 앞선 공개본의 끝이 새 사본에 같은 SHA 로 있다.
- 첫 공개는 이력 전체다. 커밋마다 «더한 줄» 을 보므로 중간에 지운 것도 잡힌다.

## 4. 등급 판정 — Mac 회차가 필요한가

**앞선 공개본 이후 작업 저장소에서 바뀐 경로를 본다.** 공개본 `main` 의 SHA 를 대응표로 풀어 원본 커밋을 얻는다.

```powershell
$remote = 'https://github.com/<owner>/<public-repo>.git'
$pub = (git ls-remote $remote refs/heads/main).Split("`t")[0]
git fetch -q $remote history-map
$old = (git show FETCH_HEAD:commit_map.tsv | Where-Object { $_.EndsWith("`t$pub") }).Split("`t")[0]
git diff --name-only $old HEAD
```

| 등급 | 바뀐 경로(하나라도 맞으면) | 보내기 전에 |
|:-:|---|---|
| A | `install/**` · `hooks/**` · `adapters/**` · `profiles/**` · `.claude-plugin/**` · `packaging/**` · `manifest.yaml` | Windows 1겹 → **Mac 회차** — 바뀐 갈림길 항목을 잰다 |
| B | 그 밖 전부 | Windows 1겹 |

- Python 도구(`scripts/**` · `skills/*/scripts/**`)는 B 다 — 최소 판(3.9)을 지원 범위에 적었다(2026-10-28 · 첫 Mac 회차에서 macOS 기본 3.9.6 으로 전체 시험 통과). **최소 판을 올리는 릴리스는 A 다.**
- 첫 공개는 A 다. 등급과 근거는 [ADR-0043](../Decisions/0043_release_verification_tiers.md)<!--r860753275525--> 이 갖는다.
- 원격이 비어 있으면(첫 공개) 위 명령의 대응표가 없다 — 그때는 A 다.

## 5. 1겹 검증 — 받은 그대로 이 장치에서 돈다

**매 릴리스 돈다.** 가짜 홈 · 빈 가상환경에서 배포기 · 적용기 · `check_all` · 전체 시험을 돌리고, 끝에 실제 홈이 그대로인지 견준다.

| 언제 | 받는 곳 | 명령 |
|---|---|---|
| 첫 공개 — 원격이 아직 비공개 | 스테이징 원격 | `python scripts/export_public.py --out <빈 폴더> --verify` |
| 공개 뒤 — 원격이 곧 공개본 | `--push` 없이 내보낸 사본 | `python scripts/export_public.py --out <빈 폴더 A>` → `python scripts/export_public.py --out <빈 폴더 B> --verify --source <빈 폴더 A>\copy` |

- 공개 뒤에 원격에서 받아 재면 이미 나간 뒤다 — 보내기 전 사본을 잰다. 정리가 결정적이라 다시 내보내면 같은 SHA 가 나간다.
- 결과는 관문과 같은 꼴(통과 · 실패)로 찍고, 단계마다 로그를 `<빈 폴더>\verify\logs\` 에 남긴다.
- 빈 가상환경에는 설치 안내의 필수 Python 패키지만 깐다 — 안내와 도구가 갈리면 시험이 잡는다.
- 설치 안내의 «최초 1회 견본 복사»(`local.config.example.yaml` → `local.config.yaml`)를 밟는다 — 안 밟으면 Codex 가 기본값(꺼짐)으로 빠진다.
- MCP 등록은 건너뛴다 — 그 장치의 Claude 설정을 쓰기 때문이다.
- A 등급이면 이어서 Mac 회차를 밟는다 — 위 «등급 판정» 절.

## 6. 보내기

```powershell
python scripts/export_public.py --out <저장소 밖 빈 폴더> --push
```

- 관문을 «다» 지나야 보낸다 — `main` 은 fast-forward 로만, 대응표는 `history-map` 가지에 커밋 하나로.
- 공개용 원격을 «공개» 로 바꾸는 것은 도구가 하지 않는다 — 사람이 그 자리에서 정한다.
- 결과 줄은 `보냈다 — main <공개8> (원본 <원본8>)` 이다 — 진척 기록에는 **둘을 함께** 옮겨 적는다.
- 보낼 때마다 보낸 기록 표 `documents/secret/level_2/public_export/pushes.tsv` 에 한 줄이 더해진다 — **커밋한다**(장치 사이로 잇는다).
- 규칙이 바뀐 판(첫 보내기 포함)이면 규칙 사본이 `documents/secret/level_1/public_export/<날짜>_<공개8>/` 에 남는다 — 커밋되지 않고 이 장치에만 산다.

## 7. 보낸 뒤 — 같은 장치의 공개 사본 clone [공개사본clone]<!--t273156711016-->

**같은 장치에 공개용 원격의 clone 을 두고 다른 세션 · 도구가 그것을 읽을 때만** 밟는다. clone 이 없으면 건너뛴다.

| 누가 | clone 에 하는 일 |
|---|---|
| 내보낸 세션 — 작업 저장소에서 `--push` 를 돌린 세션 | **clone 을 움직이는 유일한 쪽**이다 — 빨리감기(7.1) · tag(7.2) |
| 그 밖의 세션 · 도구 — plugin 원본으로 쓰는 세션 · `--source` 로 읽는 도구 | 읽기만 한다 — clone 에서 커밋 · pull · tag 를 하지 않는다 |

### 7.1 보낼 때마다 — 빨리감기

```powershell
git -C <공개 사본 clone> pull --ff-only
git -C <공개 사본 clone> rev-parse HEAD   # 보내기 출력의 «main <SHA>» 로 시작해야 한다
```

- `pull --ff-only` 가 실패하면(clone 에 원격에 없는 커밋이 있다) 멈추고 사람에게 묻는다 — clone 을 되돌리거나 덮어쓰지 않는다.
- clone 을 plugin 원본(directory)으로 읽는 Claude 세션이 열려 있으면, 빨리감기 뒤 그 세션에서 `/reload-plugins` 를 한다.

### 7.2 공개 전환 때 — tag

**공개 전환(가시성을 public 으로 바꾸기)과 같은 확인 안에서 밟는다** — tag push 도 밖으로 나가는 쓰기다.

```powershell
git -C <공개 사본 clone> tag -a <tag 이름> -m "public switch" <전환 커밋>
git -C <공개 사본 clone> push origin <tag 이름>
```

- **tag 는 공개 사본 clone 에서 만든다** — 작업 저장소에는 공개본의 커밋이 없고, 내보내기는 tag 를 옮기지 않는다.
- `<전환 커밋>` 은 7.1 에서 확인한 `HEAD` 다.
- `<tag 이름>` 은 전환 때 정한다 — 이 저장소의 규칙은 [public_release 계획서](../Works/public_release/work_plan.md)<!--r213213563302--> 결정 23 이다.
- GitHub 화면에서 tag 를 만들었다면 내보낸 세션이 `git -C <공개 사본 clone> fetch --tags` 로 clone 에 들여온다.

## 변경이력

- **2026-10-29 (2차)** — 출력에만 남던 것을 출력 밖으로 옮긴 도구 변경을 반영했다 — §2 정리 전 규칙 지문 알림 · 끝의 걷기(`--keep`), §3.1 자리의 원본 커밋, §6 결과 줄의 두 SHA · 보낸 기록 표 · 규칙 사본. 경위: [Phase 10](../Implementation/deploy/public_export/feature_task/phase_10.md)<!--r735683194208-->

- **2026-10-29** — §7 «보낸 뒤 — 같은 장치의 공개 사본 clone» 을 더했다 — 누가 clone 을 움직이나 · 보낼 때마다 빨리감기 · 공개 전환 때 clone 에서 tag. 경위: [Phase 9](../Implementation/deploy/public_export/feature_task/phase_09.md)<!--r133361874521-->

- **2026-10-28** — §4 의 Python 도구를 등급 B 로 내렸다 — 첫 Mac 회차가 최소 판(3.9)을 재어 지원 범위에 적었다. 최소 판을 올리는 릴리스는 A 다. 경위: [public_release 진척](../Works/public_release/work_task.md)<!--r917204758454--> «차례 19» 의 6

- **2026-10-27 (3차)** — §5 «1겹 검증» 을 더했다 — `--verify` 와 `--source`(공개 뒤에는 보내기 전 사본을 잰다). 보내기는 §6 이 됐다. 경위: [Phase 6](../Implementation/deploy/public_export/feature_task/phase_06.md)<!--r855373535219-->

- **2026-10-27 (2차)** — §4 «등급 판정» 을 더했다 — 운영체제 갈림길이 바뀐 릴리스는 Mac 회차를 거친다([ADR-0043](../Decisions/0043_release_verification_tiers.md)<!--r860753275525-->). 보내기는 §5 가 됐다. 바뀐 경로 명령은 차례 18 의 공개본으로 돌려 원본 `01b4670c` 로 풀리는 것을 봤다.

- **2026-10-27** — 신설(public_export Phase 4). 경위: [Phase 4](../Implementation/deploy/public_export/feature_task/phase_04.md)<!--r710306170149-->

## 용어 요약표

| 용어 | 쉬운 설명 |
|---|---|
| 공개본 | 작업 저장소에서 개인 정보와 «안 냄» 등급을 뺀 사본 |
| 관문 | 보내기 전에 모두 통과해야 하는 검사 |
| 기준 사본 | 정리하지 않은 clone — 공개본 자체 관문이 견주는 기준 |
| 후보 | 공개 전 검토 규칙에 걸린 «더한 줄» |
| 판독 · 권고 · 판정 | AI 가 읽고 적는 것 · AI 의 제안 · 사람이 정한 것 |
| 내용 해시 | 줄의 글자로 지은 번호 — 판정을 다시 묻지 않는 열쇠 |
| 공개 사본 clone | 공개용 원격을 같은 장치에 받아 둔 것 — 작업 저장소와 커밋 번호가 다르다 |
| 빨리감기(fast-forward) | 내 쪽에 새 커밋이 없을 때 원격의 끝으로 그대로 옮겨 가는 것 |
| 원본 커밋 | 정리하기 전 작업 저장소의 커밋 — 출력이 사라져도 작업 저장소에서 풀린다 |
| 규칙 사본 · 보낸 기록 표 | 보낸 판의 정리 규칙(이 장치에만) · 보낼 때마다 공개 SHA · 원본 SHA · 규칙 지문을 쌓는 표 |
