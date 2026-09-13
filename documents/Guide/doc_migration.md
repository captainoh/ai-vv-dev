---
type: guide
updated: 2026-08-29
status: reviewed
tag: t386066372161
source:
  - scripts/normalize_frontmatter.py
  - scripts/relink_docs.py
  - scripts/check_docs.py
---

# 문서 체계 마이그레이션 — 도구로 옮기는 절차

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **이 문서가 답하는 것** | *"옛 문서 폴더를 체계로 옮길 때 무엇을 어떤 순서로 돌리나"* |
| **답하지 않는 것** | **규칙**([체계 §11]<!--r219492372410-->) · **어느 문서를 어디로**(그 프로젝트의 계획서, [체계 §11.5]<!--r935367514687-->) |
| **실검증** | `md_to_video` 75문서 (2026-07-30) — 경위: `md_to_video/documents/Works/doc_system_migration/` |

> **도구는 판정을 대신하지 않는다.** 「무엇을 어디로 옮길지」는 사람이 정하고,
> 도구는 **정한 것을 정확히 실행**한다. 대응표를 잘못 쓰면 도구는 그대로 잘못 옮긴다.

---

## 0. 도구 셋

| 스크립트 | 하는 일 | 프로젝트별로 다른 것 |
|---|---|---|
| [`normalize_frontmatter.py`](../../scripts/normalize_frontmatter.py) | 한글 키 → 규격 필드 · 변경이력 **말미**로 이동 · `type` 폴더 유도 | **없다** — 체계가 정한 규격뿐 |
| [`relink_docs.py`](../../scripts/relink_docs.py) | 저장소 전체의 경로 참조 갱신 | **대응표**(`--map`) |
| [`check_docs.py`](../../scripts/check_docs.py) | 검증 — 검사 코드는 [체계 §5.6](../documentation_system/051_checks.md)<!--r111260224460--> 이 갖는다 | 없다 |

---

## 1. 순서 — 이 순서여야 하는 이유가 있다

**Tag[r935367514687]** = [체계 §11.5]<!--r935367514687--> · **Tag[r978976547801]** = [체계 §11.2]<!--r978976547801-->

```text
(0) 계획서 작성 + 되돌릴 태그        ← Tag[r935367514687] · Tag[r978976547801]
      ↓
(0-1) 줄끝을 고정한다 — 단독 커밋    ← .gitattributes + git add --renormalize
      ↓
(1) 파일을 «먼저» 옮긴다             ← 폴더 구조를 세운다
      ↓
(2) normalize_frontmatter.py        ← type 을 폴더에서 유도한다
      ↓
(3) relink_docs.py                  ← 대상이 모두 자리를 잡은 뒤
      ↓
(4) check_docs.py + 회귀 + 신선도    ← 검증
```

### 왜 (0-1) 이 (1) 보다 먼저인가

**재정규화는 «모든 파일의 모든 줄» 을 바꾼다** — [개명과대량변경]<!--r331464676973--> 이 재는 바로 그 「대규모 내용 변경」이다.
개명과 한 커밋에 섞으면 유사도가 떨어져 **rename 검출이 깨진다.**

**뒤로 미루지 않는 이유는 등급이다** — 줄끝이 CRLF 면 `검사 E5` 가 **오류**로 대량 발생해
(4) 검증에서 `E1`·`E2`·`E3` 를 그 속에 묻는다. 옮기기 전에 한 번 털어 두면 그 뒤로는 안 난다.

### 왜 (1) 이 (2) 보다 먼저인가

**`type` 은 «파일 이름» 이 정한다**([체계 §5.2.0]<!--r227778700382--> · `v8.58`) — `work_plan.md`→`work_plan`.
이름이 규격에 없으면 **폴더가 받는다** — `Reference/`→`reference` · `Decisions/`→`decision`.
**3종 밖 산출물은 기계가 고르지 않는다** — `reference` 냐 `analysis` 냐는 내용을 읽어야 갈린다.
frontmatter 가 없는 문서는 `type` 을 정할 근거가 **폴더밖에 없다.**
옮기기 전에 정규화하면 그 근거가 없어 손으로 74번 정해야 한다.

> 실측(2026-07-30): 계획서는 원래 「종류별로 옮기고 즉시 정규화」였다.
> **dry-run 이 44문서의 `type` 을 못 정하는 것을 보고 순서를 뒤집었다.**

### 왜 (3) 이 (1) 뒤인가

대상이 아직 안 옮겨졌으면 **없는 파일을 가리키는 링크**를 만든다.

---

## 2. (0) 준비

```powershell
cd <프로젝트>
git status --short          # 🔴 깨끗해야 한다 — 섞이면 되돌릴 수 없다
git tag pre-doc-migration   # 되돌릴 지점 (사용자가 실행 — 작업 원칙 [3.11])
```

**줄끝 고정 — 이것만 «단독 커밋» 이다**

```powershell
Set-Content -Path .\.gitattributes -Value "* text=auto eol=lf"
git add --renormalize .
git commit -m "Docs: normalize line endings to LF"   # 🔴 다른 것을 섞지 않는다
```

- **파일을 옮기기 «전» 에 한다** — 개명과 섞이면 rename 검출이 깨진다([개명과대량변경]<!--r331464676973-->)
- 설정 목록의 정본은 [`system_internals` §6](system_internals.md)<!--r471284716543--> 이 갖는다
- **고유 규칙 파일**(`documents/change_contract.yaml`)은 옮긴 «뒤» 에 둔다 —
  경로가 정해져야 규칙을 적을 수 있다

**되돌리기**

```powershell
git restore --source=pre-doc-migration --staged --worktree -- documents/
```

> **`documents/` 만 되돌린다.** 코드까지 되돌리면 그 사이 코드 작업이 사라진다.
> `documents_backup/` 은 만들지 않는다 — 「어느 쪽이 정본인가」 혼란만 만들고, git 이 이미 갖고 있다.

---

## 3. (1) 파일 이동 — Windows 함정 둘

### 3-1. 대소문자만 바뀌는 개명은 임시 이름을 거친다

```bash
mkdir Decisions      # ❌ Windows 에선 기존 decisions/ 를 가리킨다 (대소문자 무시)
mv decisions __tmp && mv __tmp Decisions   # ✅
```

`git config core.ignorecase` 가 **Windows 기본 `true`** 라, 파일시스템 `mv` 로는 git 에 **보이지 않는다.**

**`git mv` 를 두 번 쓰면 된다** (2026-09-03 실측 · `v8.170` 개명에서 확인).

```bash
git mv documents/Implementation/Deploy documents/Implementation/tmp_deploy
git mv documents/Implementation/tmp_deploy documents/Implementation/deploy
git status --porcelain   # R 로 잡히는지 «눈으로» 확인한다
```

| 갈래 | 결과 |
|---|---|
| `git mv Deploy deploy` (한 번에) | `fatal: renaming 'Deploy' failed: Invalid argument` — **소리 내어 실패한다** |
| `git mv` 두 번 | 🟢 **된다** — 파일명이 그대로여도 `R` 로 기록된다(실측 65건) |

**종전 서술을 정정한다** — *「파일명을 그대로 두면 이 방법이 통하지 않아 `git mv --force` 가 필요하다」*
고 적혀 있었으나, 두 번 나누면 `--force` 없이 된다.

### 3-2. `rmdir` 는 첫 실패에서 멈추지 않는다

```bash
rmdir a b c    # a 가 비어 있지 않아 실패해도 b·c 는 지워진다 (exit 1)
```

exit 1 을 보고 「전부 실패」로 판단하면 **같은 작업을 두 번** 한다. 무엇이 남았는지 `ls` 로 확인하라.

### 3-3. 개명과 «대규모 내용 변경» 을 한 커밋에 섞지 마라 [개명과대량변경]<!--t331464676973-->

git 은 rename 을 **내용 유사도**로 알아본다. 개명하면서 내용을 크게 바꾸면 **이동으로 인식되지 않고
「삭제 + 추가」로 기록**되어 `git log --follow` 가 옛 이력에 닿지 못한다.

| 실측 (2026-07-30) | 결과 |
|---|---|
| `md_to_video` — 개명 + **frontmatter 641행을 본문으로 이동**을 한 커밋에 | **끊김 1건**(`task.md` → `Project_Task.md`). `--find-renames=20%` 로도 안 잡힌다 |
| 같은 커밋의 나머지 74건 | 🟢 rename 인식 — 본문 비중이 커서 유사도가 유지됐다 |
| `triangle_game` — **`git mv` 로 개명만** 따로 | 🟢 **270문서 중 끊김 0건** |

**순서를 나눈다.**

```powershell
git mv <옛 이름> <새 이름>          # (1) 개명만 — 커밋
# 커밋
python …\normalize_frontmatter.py --root documents --apply   # (2) 내용 정비 — 별 커밋
```

**이미 섞어 커밋했다면** — 이력을 재작성하지 말고 **안내 한 줄을 남긴다.**
`git filter-repo` 는 커밋 해시를 전부 바꾸는데 **얻는 것이 안내와 같다.**

```markdown
> 🔴 **2026-07-30 이전 이력은 이 경로로 이어지지 않는다.**
> `git log --oneline -- documents/task.md`  (61커밋)
```

#### 끊김을 «세는(count)» 방법 — 한글 파일명에 함정이 있다

```bash
# ❌ git ls-files 는 한글 경로를 8진 이스케이프로 인용해 출력한다 → git log 가 못 찾는다
git ls-files 'documents/**/*.md' | while read f; do git log --follow -- "$f"; done

# ✅ quotepath 를 끈다
git -c core.quotepath=false ls-files 'documents/**/*.md' | while IFS= read -r f; do
  n=$(git log --follow --oneline -- "$f" | wc -l); [ "$n" -le 1 ] && echo "$f"
done
```

실측: 잘못 세면 **86건**, 바르게 세면 **4건**(그마저 전부 신규 문서)이었다.
**1커밋이라고 다 끊긴 것이 아니다** — 마이그레이션 중 **새로 쓴 문서**는 1커밋이 정상이다.
반드시 **옛 경로에 이력이 있는지** 함께 확인하라.

### 3-4. 옮기기 전에 «흘림» 을 대조한다

**버리거나 밖으로 내보내는 문서는, 그 안에만 있는 내용이 없는지 먼저 확인한다.**

실측: 세션 런북을 작업공간 루트(git 아님)로 옮기기 전 대조에서
*"GUI 코드를 고쳤으면 서버를 재시작한다"* 가 **`Guide/` 어디에도 없는 것**을 찾았다.
옮긴 뒤에 찾았으면 git 이력을 뒤져야 했다.

---

## 4. (2) frontmatter 정규화

```powershell
# 🔴 반드시 사본에 먼저
cp -r documents /tmp/copy
python <ai_agent_skills>\scripts\normalize_frontmatter.py --root /tmp/copy
python <ai_agent_skills>\scripts\normalize_frontmatter.py --root /tmp/copy --apply
#   → 대표 문서 3~4개를 눈으로 확인한 뒤
python <ai_agent_skills>\scripts\normalize_frontmatter.py --root documents --apply
```

| 출력 | 뜻 |
|---|---|
| `[!] type 'concept' 이 §4.2 목록 밖` | **규격 «키» 에 규격 밖 «값»** — 폴더에서 재유도했다 |
| `[!] status 값 '구현 완료' 이 …` | 〃 · 한글 문장은 본문 NOTE 로 보존된다 |
| `updated <- … (git 최초 커밋일)` | 본문에 날짜가 없어 **git 에서 구했다**. 정상이다 |
| `[손으로] updated 근거 없음` | 본문에도 git 에도 없다 → **옛 경로**로 직접 조회(아래) |

### git 최초 커밋일 폴백 — 89건이 자동 해결된다

본문에 날짜가 없는 문서가 **매우 많다**(실측: `triangle_game` 279문서 중 **89건**).
도구가 `git log --follow` 로 **최초 커밋일**을 구한다.

```powershell
# 제자리에서 — .git 을 자동으로 찾는다
python …\normalize_frontmatter.py --root documents --apply

# 🔴 사본에서 돌릴 때는 저장소와 위치를 알려 줘야 한다 (사본 경로는 저장소 밖이다)
python …\normalize_frontmatter.py --root /tmp/copy `
       --git-root <프로젝트> --git-prefix documents
```

| 왜 이렇게 하나 | |
|---|---|
| **`--follow`** | 마이그레이션으로 파일이 옮겨졌다. 따라가지 않으면 **이동 시점이 「최초」로 잡혀 날짜가 거짓**이 된다 |
| **2단 폴백** | `--diff-filter=A` 가 **빈 값인 경우가 있다**(실측 3건) — 그 커밋이 rename 으로 잡히면 「추가」로 기록되지 않는다. 그때는 follow 사슬의 가장 오래된 커밋을 쓴다 |

**그래도 안 나오면** 옛 경로로 직접 조회한다 — 개명·이동 전 이름을 알아야 한다.

```powershell
git log --follow --format=%ad --date=short -- <옛 경로> | Select-Object -Last 1
```

> **`updated` 에 오늘 날짜를 찍지 않는다.** 문서를 검토한 것이 아니므로 거짓이 된다.

### 「있는지」와 「맞는지」는 다른 질문이다

없는 frontmatter 는 **비어 있는 것이 보인다.** 그런데 `type: concept` 은 **채워져 있어 보인다.**
실측(`md_to_video`)에서 `type` 5건·`status` 3건이 3개월간 통과해 왔다 — 옛 검사기가 **값을 보지 않았다.**

---

## 5. (3) 경로 갱신 — 대응표를 쓴다

### 5-1. 대응표는 저장소 «밖» 에 둔다

**저장소 안에 두면 백업 사본이 갈아 끼워진다.** (`--map` 대상 파일 자신은 도구가 보호하지만
`map.orig.json` 같은 사본은 보호되지 않는다 — 실측 확인)

```powershell
# scratchpad 나 /tmp 에 둔다
python <ai_agent_skills>\scripts\relink_docs.py --repo . --map <scratchpad>\map.yaml `
       --exclude <계획서 폴더 이름>
```

형식은 [`relink_docs.py`](../../scripts/relink_docs.py) docstring 이 정본이다. 여기 옮겨 적지 않는다.

### 5-2. `--exclude` 를 빠뜨리지 않는다

| | |
|---|---|
| **대부분의 문서** | 경로를 **가리킨다** → 고쳐야 한다 |
| **마이그레이션 계획서** | 경로를 **이야기한다** → 고치면 **대응표의 두 열이 같아진다** |

실측 피해: 31곳. 손으로 복원했다. **돌리기 전에 「그 경로를 주제로 삼는 문서」를 세어 제외하라.**

### 5-3. 도구가 자동으로 가르는 것 — 알고 있어라

| 종류 | 경로 기준 |
|---|---|
| markdown 링크 · 코드 주석 | **파일 기준** (`../documents/x.md`) |
| **설정 파일**(`.yaml`·`.json`·`.toml`) · frontmatter **`source:`** | **저장소 루트 기준** (`documents/x.md`) |

기계가 읽는 경로를 파일 기준으로 계산하면 **가드 테스트가 깨진다**(실측 11건).
`md_to_video` 에서는 `change_contract.yaml` 의 가드가 즉시 잡아냈다.

### 5-4. 남은 것 — 도구가 못 잡는 3부류

| 부류 | 왜 못 잡나 | 어떻게 |
|---|---|---|
| **형제 파일명 링크** (`conti_editor_design.md`) | 옛 위치를 알아야 대상이 정해진다 | 대응표 `bare:` 절 (파일별) |
| **깊이가 바뀐 공통 문서** (`../../metrics.md`) | 폴더 층이 늘면 `../` 개수가 달라진다 | 대응표에 넣거나 뒤에 일괄 |
| **백틱 안의 경로** | **`E3` 가 잡지 못한다**(markdown 링크가 아니다) | `grep '`\.\./'` 로 직접 |

---

## 6. (4) 검증

```powershell
python <ai_agent_skills>\scripts\check_docs.py --root .
<프로젝트의 회귀 테스트>
<프로젝트의 신선도 검사>
```

| 확인 | 통과 기준 |
|---|---|
| `E1`·`E2`·`E3` | **0** — 오류다 |
| `E5` CR 바이트 | **0** — (0-1) 을 밟았으면 이미 0 이다. 남아 있으면 «그 단계를 건너뛴 것» 이다 |
| `F1`·`F2`·`F3`·`F4` | **0** |
| `L1` type↔폴더 · `D1` 빈 폴더 | **0** |
| `W1` 표 칸 수 | **0** — 표 셀 안의 파이프 문자는 백틱 안이라도 `\|` 로 이스케이프 |
| `W2` 모호 폭 문자 | 🟡 **박제·변경이력 구역은 그대로 둔다** — 남은 범위는 [체계 §6.4]<!--r612884306329--> 가 판정한다 |
| 회귀 테스트 | **문서 이동이 코드를 깨지 않았는지** |
| 신선도 | **아래** |

### 신선도 기준선 — 순서를 지켜라

```powershell
<신선도 검사>            # (1) STALE 이 0 인지 «먼저» 본다
<신선도 검사> --update   # (2) 그 뒤에만 기준선을 재기록한다
```

경로가 전부 바뀌므로 `UNTRACKED` 가 대량 발생하는 것은 **정상**이다.
**`STALE` 이 있는 상태로 `--update` 하면 「거짓 신선」이 된다** —
*"근거가 바뀌었으니 다시 읽어라"* 는 경보가 **영구히 침묵**한다.

---

## 7. 마친 뒤

| 무엇 | 어디에 |
|---|---|
| 계획과 달라진 것 | 계획서에 **「결과」 절** 추가([체계 §4.8.3]<!--r478213905566-->) |
| 3종이 갖춰졌나 | `check_docs.py` **`D2`** — 작업 폴더는 계획서·`work_task`·`walkthrough` 를 다 갖는다 |
| 판정·함정 | 진척서(`work_task`·`feature_task`) — **이것이 진짜 산출물이다** |
| 완료 한 줄 | `Project_Task.md`(누적 — 기존 줄 불변) |
| 문서 지도 | `documents/README.md` 재작성 — **문서 목록을 손으로 나열하지 마라**(반드시 낡는다) |
| 옛 검사기·규칙 문서 | 대체가 자리 잡은 **뒤에만** 삭제 |

---

## 변경이력

- **2026-08-29** — **(0-1) 줄끝 고정을 절차에 넣었다** — §1 그림 · §2 명령 · §6 검증 한 행.
  **자리가 (1) 보다 앞인 근거는 §3-3 이 이미 잰 것이다** — 재정규화는 모든 줄을 바꾸므로
  개명과 한 커밋에 섞이면 rename 검출이 깨진다. §3-3 은 그 위험을 「대규모 내용 변경」으로
  적어 두었는데, **재정규화가 그 전형이라는 것을 아무도 잇지 않았다.**
  등급도 근거다 — CRLF 는 `검사 E5` 를 **오류**로 내므로 (4) 에서 진짜 오류가 묻힌다.
  실측(2026-08-29 · 세 project 에서 68·239·82건)은
  [`adopt_in_new_workspace` §5](adopt_in_new_workspace.md)<!--r915970382932--> 가 갖는다 — 여기 옮겨 적지 않는다.

- **2026-07-30 (3차)** — **§3-3 신설** — **개명과 대규모 내용 변경을 한 커밋에 섞으면 rename 검출이 깨진다.**
  실측 대조: `md_to_video`(섞음) **끊김 1건** ↔ `triangle_game`(`git mv` 분리) **끊김 0건**.
  이미 섞었으면 이력을 재작성하지 말고 **안내 한 줄**을 남긴다(`filter-repo` 는 해시를 전부 바꾸고 얻는 것이 같다).
  **끊김을 세는 방법에도 함정이 있다** — `git ls-files` 가 한글 경로를 8진 이스케이프로 인용해
  잘못 세면 **86건**, `core.quotepath=false` 로 바르게 세면 **4건**(전부 신규 문서)이었다.

- **2026-07-30 (2차)** — `triangle_game` 279문서 + `backend` 79 + `hosting` 10 적용에서 배운 것을 반영했다.
  **`updated` 근거가 없는 문서가 89건**이었다(`md_to_video` 는 1건) — 손으로 할 규모가 아니라
  **git 최초 커밋일 폴백**을 도구에 넣었다(89 → 0). `--follow` 와 **2단 폴백**이 필수인 이유를 §4 에 적었다.
  검사기도 셋을 고쳤다 — **`README.md`=`moc` 면제** · **`glossary*`=`reference` 면제**([체계 §5.2.2]<!--r724679467044--> 의 명시 예외) ·
  **`Works/` 에 `reference` 허용**(issue 가 조회용 산출물을 낸다). 5개 저장소에서 `L1` 0건을 역확인했다.

- **2026-07-30** — 최초 작성. `md_to_video` 75문서 마이그레이션(1단계) 실검증을 근거로 한다.
  **함정을 절차에 넣은 것이 이 문서의 요점이다** — 도구만 두면 다음 사람이 같은 곳에서 넘어진다.
  실제로 넘어진 곳: Windows 대소문자 2회 · 대응표 자기 오염 31곳 · 루트/파일 기준 혼동 11건 ·
  단어 중간 일치 4건 · 키만 검사 8건.
  **대응표를 저장소 밖에 두라**는 규칙은 **도구로 막을 수 없어** 여기에만 있다.

---

## 📖 용어 요약표 ([WP-17]<!--r615032407641-->)

| 용어 | 쉬운 설명 |
|------|-----------|
| 대응표(map) | 「옛 경로 → 새 경로」를 적은 파일. `relink_docs.py` 의 입력 |
| 멱등(idempotent) | 두 번 돌려도 결과가 같은 성질. 중간에 멈춰도 이어 돌릴 수 있다 |
| 흘림 | 옮기는 과정에서 원본에만 있던 내용이 빠지는 것. **옮기기 전 대조**로만 잡힌다 |
| 재정규화 | git 이 작업 트리를 **새 줄끝 규칙으로 다시 읽게** 하는 것. 모든 줄이 바뀐다 |
| rename 검출 | git 이 「지우고 새로 만듦」을 **개명으로 알아보는** 것. 내용이 많이 바뀌면 깨진다 |
| 거짓 신선 | 문서를 고치지 않고 기준선만 다시 찍어 경보가 침묵한 상태 |
| 가드(guard) | 안 하면 **테스트가 빨간불**이 되게 만든 강제 장치. 글로 적은 규칙보다 강하다 |
| `core.ignorecase` | git 이 대소문자 차이를 무시하는 설정. Windows 기본 `true` |
| 변경이력의 자리 | [체계 §5.1]<!--r682374265893--> 이 정한 위치 — **본문 뒤 · 용어 요약표 앞**.<br>**v7.20 에서 바뀌었다** — 그 전에는 `Part 2`(본문 앞)였다 |
| 모호 폭 문자 | `①` 처럼 터미널·뷰어마다 폭이 갈리는 글자([체계 §1.1]<!--r157026667174-->) |
