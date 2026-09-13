---
type: guide
updated: 2026-09-07
status: draft
tag: t915970382932
source:
  - scripts/seed_docs.py
  - scripts/check_all.py
  - install/install.ps1
  - scripts/check_docs.py
  - scripts/check_doc_staleness.py
  - skills/change-contract/templates/change_contract.yaml
---

# 다른 장치·다른 project 에 이 도구 무리를 들이는 절차

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **이 문서가 답하는 것** | *"내 장치에 이것을 clone 했다. 이제 무엇을 어떤 순서로 하나"* |
| **답하지 않는 것** | **규칙** — 정본은 [문서 체계](../documentation_system/README.md)<!--r788597774391--> 다.<br>**옮기는 절차** — [`doc_migration`](doc_migration.md)<!--r386066372161--> 이 갖는다 |
| **바탕** | 운용 시나리오 [OC-0012](../OCD/000_OCD_ai_agent_skills.md)<!--r673771277108-->~[OC-0014](../OCD/000_OCD_ai_agent_skills.md)<!--r576518128301--> 를 절차로 편 것 |

> **이 문서가 쓰는 기호**([체계 §1.2](../documentation_system/010_notation.md)<!--r786734686802-->):
> **가장 자주 틀리는 곳** · 🟢 **되고 있음·통과**

> **판정은 사람이 한다.** 도구는 유형과 Unit 을 **묻고** 고른 대로 심을 뿐이다.
> 물음에 기계가 답하게 만들면 그 project 의 구조가 도구의 기본값으로 굳는다.

---

## 0. 전체 그림 — 갈래가 셋이다

```text
(1) 장치를 세운다              ← OC-0012 · 한 번만
     ↓
project 마다 하나를 고른다
     ├─ 문서가 «없다»  ──▶ (2) seeding      ← OC-0013
     └─ 문서가 «있다»  ──▶ (3) migration    ← OC-0014
```

**(2)와 (3)을 섞지 않는다.** 문서가 없는 project 에 migration 절차를 밟으면
[체계 §11.2]<!--r978976547801--> 의 2단계(백업 복사)부터 성립하지 않는다.

---

## 1. `OC-0012` — 장치를 세운다 (한 번만)

### 1-1. 작업공간을 만들고 clone 한다

```powershell
New-Item -ItemType Directory -Force C:\<작업공간>
Set-Location C:\<작업공간>
git clone <이 저장소> ai_agent_skills
git clone <다른 project> <이름>          # 필요한 만큼
```

**작업공간은 「여러 project 를 담는 폴더」다** — git 저장소가 아니어도 된다.

#### clone 대신 «링크» 로 이어도 된다 ([ADR-0036](../Decisions/0036_link_spec_repo_into_workspace.md)<!--r506130074308-->)

규격 저장소를 **이미 다른 작업공간에 두었으면** 다시 clone 하지 않는다.
**링크로 이으면 도구가 실물 폴더와 같게 지난다**([SR-100]<!--r405296724713-->).

```powershell
pwsh <규격저장소>\install\install.ps1 -LinkSpecRepoInto C:\<작업공간>
```

| 무엇 | 어떻게 |
|---|---|
| 자리 | **사람이 준다** — 도구가 고르지 않는다([SR-102]<!--r558065856281-->) |
| 멱등 | 이미 같은 곳을 가리키면 아무것도 안 한다 |
| 경고 둘 | 백업이 도는 폴더인가 · 그 작업공간이 git 인데 `.gitignore` 에 없나 |

**지울 때는 링크만 뗀다.**

```powershell
[System.IO.Directory]::Delete('C:\<작업공간>\ai_agent_skills')
```

> **`Remove-Item -Recurse` 를 쓰지 않는다** — 가리키던 **원본까지** 지운다.

**링크가 끊어지면 세션 시작에 `hook H1` 이 알린다**([SR-101]<!--r158422894425-->) —
그것이 없으면 「이 저장소에 해당 없음」과 구별되지 않는다.

### 1-2. 세션 재개 폴더를 만든다

```powershell
New-Item -ItemType Directory -Force C:\<프로젝트>\documents\session_handoff\done
```

**이것이 «작업공간 표지» 다.** 도구는 이 폴더를 위로 훑어 작업공간을 찾는다
(절대경로를 어디에도 적지 않는 방식 · `요구 SR-10`). 없으면 작업공간 축 검사가 **건너뛴다.**

### 1-3. 각 CLI 로 배포한다

```powershell
Set-Location C:\<작업공간>\ai_agent_skills
Copy-Item local.config.example.yaml local.config.yaml   # 장치별 값은 여기만
.\install\install.ps1 -DryRun                            # 먼저 계획을 본다
.\install\install.ps1
.\install\bootstrap_profile.ps1 -WorkspaceRoot C:\<작업공간>
```

- `local.config.yaml` 은 git 미추적이라 **장치별 차이가 공유 설정을 오염시키지 않는다**
- Antigravity 는 copy 배포라 **저장소를 고친 뒤 다시 돌려야** 반영된다
- **`-WorkspaceRoot` 는 필수다** — 없으면 그 자리에서 멈춘다([환경 이동성](environment_portability.md)<!--r563313518715--> §6)
- **무엇이 따라오고 무엇이 안 오나**는 [환경 이동성](environment_portability.md)<!--r563313518715--> 이 갖는다

#### Codex 는 hook 을 «승인» 해야 돈다 (2026-09-11)

배포기가 `~/.codex/hooks.json` 을 심지만, **심는 것과 도는 것은 다르다.**

```powershell
codex          # 첫 화면에 "New hook - review required" 가 뜬다
               # → "Trust all and continue" 를 고른다
```

| 무엇 | 값 |
|---|---|
| 언제 뜨나 | `hooks.json` **내용이 바뀔 때마다** — 배포가 갱신하면 다시 뜬다 |
| 안 고르면 | **감시가 조용히 꺼진다** — 화면 밖에서는 안 보인다 |
| 스크립트만 바뀌면 | **안 뜬다** — 신뢰 해시는 «선언» 만 덮는다 |

**승인 전까지는 그 기계의 Codex 에서 문서 감시가 돌지 않는다.**
근거와 실측은 `SDD` §18.5 가 갖는다.

#### Antigravity 는 승인이 없다 — 대신 «조용한 실패» 가 있다 (2026-09-11)

배포기가 `~/.gemini/config/hooks.json` 을 심으면 **바로 돈다.** 승인 절차가 없다.

그 대신 **틀리면 오류 없이 꺼진다.** 안 도는 것 같으면 셋을 본다.

| 증상 | 볼 곳 |
|---|---|
| **아무 hook 도 안 돈다**(남의 것까지) | 그 파일 최상위에 **hook 이름이 아닌 키**가 있나 — 문자열 하나가 파일 전체를 죽인다 |
| 우리 것만 안 돈다 | 명령 경로가 **따옴표로 감싸져** 있나 |
| 편집해도 조용하다 | `matcher` 가 그 harness 의 도구 이름인가(`replace_file_content` 계열) |

**첫째가 가장 위험하다** — 그 기계에 따로 건 hook 까지 함께 꺼진다.
근거와 실측은 `SDD` §18.3.2 가 갖는다.

### 1-4. 도는지 본다

```powershell
python C:\<작업공간>\ai_agent_skills\scripts\check_all.py --root . --quiet
```

**요약의 마지막 줄까지 읽는다** — 건너뛴 단계는 **왜 건너뛰었는지 함께** 말한다.

| 건너뜀 문구 | 뜻 |
|---|---|
| *「…이 없다 — seed 를 심으면 이 단계가 살아난다」* | **아직 안 갖췄다** — §2 로 간다 |
| *「…이 없다 — 이 저장소에는 해당 없음」* | **정상**이다. 할 일이 없다 |
| *「코드 변경이 없다 — 회귀는 …가 바뀔 때 돈다」* | **정상**이다. 13단계는 코드를 고쳤을 때만 돈다 |

**이어서 «무엇으로 재고 있는지» 를 묻는다.**

```powershell
python ...\scripts\check_docs.py --root . --print-config
```

값과 **출처**(인자 · 설정 파일 · 코드 기본값), 그리고 **설정 파일의 자리와 유무**가 함께 나온다.
전부 「코드 기본값」이면 정상이다 — 아직 아무것도 안 정했다는 뜻이지 결함이 아니다.

---

## 2. `OC-0013` — 문서가 «없는» project 에 seed 를 심는다

### 2-1. 유형을 «사람이» 고른다

```powershell
python ...\scripts\seed_docs.py --root C:\<작업공간>\<project>
```

인자 없이 부르면 **심지 않고 유형 셋과 각각이 만들 것을 보여 준다.**

| 유형 | 언제 고르나 |
|---|---|
| `product` | 이 project 의 `MRS`(시장 요구)에 **적을 것이 있다** |
| `module` | 그 요구가 **상위 제품에 있다** — subtree 로 흡수돼 되돌려 보낸다 |
| `tool` | 애초에 제품이 아니다 — 개발자 자신이 쓰는 도구·설정·규약 |

**판별 순서의 정본은 [체계 §2.1]<!--r675127520621--> 이다** — 위에서부터 물어 내려간다.

### 2-2. 계획을 먼저 보고 심는다

```powershell
python ...\scripts\seed_docs.py --root <project> --type tool --dry-run
python ...\scripts\seed_docs.py --root <project> --type tool
```

- 심는 것은 **생성기가 돌 최소한**이다 — 채택하지 않은 폴더는 만들지 않는다
- 이미 있는 파일은 **건드리지 않는다**(멱등) — 여러 번 돌려도 안전하다
- **사슬 골격을 심으면 「채울 시점」이 `Project_Task.md` §2 에 함께 등록된다**
  ([체계 §5.6.1]<!--r337233200915--> 허용 조건 4) — 이 줄을 지우면 골격이 방치된다
- **본보기의 링크는 «백틱» 으로 낮춰 심긴다**(2026-09-06) — `[MRS](../MRS/MRS.md)` 가
  `` `MRS` `` 가 된다. 그 링크는 **이 규격 저장소의 실물**을 가리켜 심는 순간 깨진다.
  **예시 텍스트는 그대로 남는다** — 형식을 배우는 자리다.
  살아남는 링크는 **그 seed 가 실제로 심는 파일**뿐이다

**사슬 진입점 이름에는 project 이름이 들어간다**(`000_OCD_<project>.md` · [파일이름]<!--r374691477882-->).
**폴더 이름을 쓰되 규격 밖이면 거기서 멈춘다** — 소문자 + 밑줄이다([디렉터리이름]<!--r751197828005-->).

```powershell
python ...\scripts\seed_docs.py --root <project> --type tool --project-name my_app
```

**`My-App 2026` 같은 폴더 이름은 그대로 두면 «파일명» 에 공백이 든다**(2026-09-06 실측).
`--project-name` 을 주면 그 이름을 쓴다. **신설 직후가 이름을 고치기 가장 싼 시점이다.**
- **«조건부» 문서는 안 심고 «말로» 알린다**(2026-09-02) — `module` 유형이 그렇다.
  `Project_Task.md` 는 그 module 을 **단독으로 개발할 때만**, `module_task.md` 는
  **단독 저장소로도 살 때**만 둔다([체계 §2.3]<!--r639647583761-->).
  **그 판정은 사람 몫이라** 도구가 대신 정하지 않는다 — 출력의 그 줄을 **읽고** 손으로 둔다

### 2-3. 생성물을 만든다

```powershell
python ...\scripts\gen_works_index.py   --root <project>
python ...\scripts\gen_traceability.py  --root <project>
python ...\scripts\check_all.py --root <project> --quiet
```

**실측(2026-08-29 · 빈 git 저장소)** — seeding 전후가 이렇게 바뀐다.

| 무엇 | 전 | 후 |
|---|---:|---:|
| 통과 | 4 | **8** |
| 오류 | 1 | **0** |
| 이유 없는 건너뜀 | 7 | **0** |

---

## 3. `OC-0014` — 문서가 «있는» project 를 옮긴다

**절차 전문은 여기 없다.** [`doc_migration`](doc_migration.md)<!--r386066372161--> 이 도구 사용법을,
[체계 §11]<!--r219492372410--> 이 규칙을 갖는다. 이 절은 **부를 것과 순서**만 적는다.

1. `doc-migrate` skill 을 부른다 — 실행 순서와 **실제로 물린 함정 여섯**을 그것이 갖는다
2. 유형을 고른다 — 여기서는 **기존 문서가 근거**다. seeding 과 그 점이 다르다
3. 재분류는 `doc-place` 가 판정한다 — 폴더 이름이 아니라 **내용**이 자리를 정한다
4. 옮긴 뒤 `check_all` 로 검증한다

**먼저 커밋하고 태그를 붙인다**(`pre-doc-migration`) — 폴더를 지워도 되돌릴 수 있다.

---

## 4. 설정 파일 — 저장소마다 손으로 두는 것

**seed 는 설정을 심지 않는다**(§7). 문서 골격만 심으므로 이 절은 **갈래 (2)·(3) 둘 다** 밟는다.

**목록 정본은 [`system_internals` §6](system_internals.md)<!--r471284716543--> 이다** — 여기는 **순서**만 적는다.
손으로 둘 것은 셋뿐이고, 나머지는 도구가 만들거나 이 저장소에서 공유한다.

### 4-1. 줄끝을 «먼저» 고정한다

```powershell
Set-Content -Path C:\<작업공간>\<project>\.gitattributes -Value "* text=auto eol=lf"
Set-Location C:\<작업공간>\<project>
git add --renormalize .
git commit -m "Docs: normalize line endings to LF"
```

**이것이 첫 단계인 이유는 등급이다** — 없으면 Windows 체크아웃이 CRLF 로 떨어져
`검사 E5` 가 **오류**로 대량 발생하고, 진짜 오류가 그 속에 묻힌다.

**재정규화는 «단독 커밋» 이다** — 모든 파일의 모든 줄이 바뀌므로
파일 이동과 한 커밋에 섞으면 git 이 개명을 추적하지 못한다([`doc_migration`](doc_migration.md)<!--r386066372161--> §3-3 과 같은 이유).

### 4-2. 고유 규칙 파일을 «빈 껍데기» 로 둔다

```powershell
Copy-Item C:\<작업공간>\ai_agent_skills\skills\change-contract\templates\change_contract.yaml `
          C:\<작업공간>\<project>\documents\change_contract.yaml
```

- **공통 규칙은 복사하지 않는다** — 검사기가 자기 위치에서 찾아 **따라온다**
- **`rules: []` 로 시작한다** — 규칙을 상상으로 채우면 노이즈가 되고 그 순간 장치가 죽는다
- 없어도 검사는 돈다. 공통 규칙만 도는 상태가 될 뿐이다

**같은 자리에서 셋째도 둔다 — `.surface_check.json`.**

```powershell
Set-Content -Path C:\<작업공간>\<project>\.surface_check.json `
  -Value '{ "cmd": "<검토기 실행 명령>" }'
```

- **사슬 문서를 둔 저장소만** — `OCD`·`SyRS`·`SDD` 가 하나도 없으면 검토할 문장이 없다
- **템플릿이 없다** — 명령이 **장치마다 다르다.** 실물은 `ai_agent_skills` 의 것을 본다
- **git 에서 제외한다** — 절대경로가 들어간다([SR-10]<!--r837442057675--> 과 같은 이유)
- 없으면 표면 검토가 **안 돈다** — 그 사실은 **사슬 문서를 고칠 때만** 뜬다
- **검토기가 `agy` 면 `"log_file_arg": "--log-file"` 도 둔다**(2026-09-13) — 검사기가 그 로그를 지켜보다
  몫 소진(`429`)을 **몇 초 만에** 알아채고 초기화까지 부르지 않는다. 없으면 `agy` 가 알리지 않고
  3분 넘게 재시도해 Stop 마다 막히고 로그에는 «시간 초과» 만 남는다([검토자순환차단]<!--r518019415053-->)

**셋 다 `검사 D35` 가 존재를 잰다** — 목록 정본은 [`system_internals`](system_internals.md)<!--r471284716543--> §6.1 이다.

### 4-3. 임계값은 «재고 나서» — 대개 두지 않는다

```powershell
python ...\scripts\check_docs.py --root <project> --print-config   # (1) 지금 값과 출처
python ...\scripts\check_docs.py --root <project> --metrics        # (2) 그 저장소의 분포
```

**(1) 이 먼저다** — 무엇을 조정할 수 있는지 모르는 채로 분포만 보면 고칠 곳을 못 찾는다.
그 출력의 첫 줄이 **파일의 자리와 유무**를 알려 준다.

**임계값만이면 대개 안 만든다** — 기본값이 곧 현재 동작이라 없어도 같은 판정이 나온다.
분포가 크게 달라 조여야 할 때만 만든다([`SDD` §5.1](../SDD/020_SDD_rule_monitoring/050_thresholds.md)<!--r214130400267-->).

**그러나 열쇠 넷은 «임계값이 아니라 사실·상태» 라 다르다** — 안 두면 기본값이 틀리거나 아예 없다.
`src_dirs` 는 [SR-75]<!--r586499091243--> 가, `ref_marks`·`section_marks` 는 [SR-77]<!--r782320190186--> 이,
`doc_system_version` 은 [SR-91]<!--r920698034488--> 이 연 자리다.

| 열쇠 | 안 두면 | 알려 주나 |
|---|---|---|
| `src_dirs` | `검사 R4` 가 「없는 심볼」을 무더기로 낸다 | 🟢 `check_src_coverage` |
| `ref_marks`·`section_marks` | 그 계열이 **자기 식별자를 무는 덫**이 된다 | ⬜ **없다** — 지적을 읽고 판단한다 |
| `doc_system_version` | **어디까지 따라왔나를 모른다** — 이행 구간을 못 뽑는다 | 🟢 `검사 D35` |

**마지막 하나는 «상태» 라 축이 또 다르다**(2026-09-07) — 앞 셋은 안 두면 기본값이 «틀리고»,
이것은 **기본값이 아예 없다.** 없으면 「모름」이지 최신이 아니다.
목록 정본은 [`system_internals`](system_internals.md)<!--r471284716543--> §6.1 이다.

**`--print-config` 가 이 넷을 함께 낸다**(2026-09-07) — 위 (1) 의 출력에 있다.
목록은 그대로 펴서 보이고 `ref_marks` 만 **`계열(낱말 수)`** 로 줄여 낸다.

**만들기로 했으면 자리가 둘이다** — 저장소 루트(문서 검사)와 작업공간 루트(`H5` 답변 검사).
한쪽에만 두면 문서와 답변이 다른 잣대로 재진다.

### 4-4. 기준선 둘은 «읽은 뒤에» 찍는다

```powershell
python ...\scripts\check_doc_staleness.py --root <project>            # (1) 먼저 «읽는다»
python ...\scripts\check_doc_staleness.py --root <project> --update   # (2) 그 뒤에만
python ...\scripts\check_docs.py --root <project> --update-baseline   # 경고 래칫
```

순서를 뒤집으면 「거짓 신선」이다 — §5 가 같은 것을 다시 짚는다.

---

## 5. 첫 실행 결과를 읽는 법

| 등급 | 무엇 | 어떻게 |
|---|---|---|
| **오류**(`E*`) | 렌더가 깨지거나 목적지를 잃는다 | **즉시 고친다** |
| 경고(그 밖) | 규격에서 벗어났다 | 기준선을 굳히고 **늘지 않게** 지킨다 |

```powershell
python ...\scripts\check_docs.py --root <project> --update-baseline
```

**문서를 실제로 고치기 «전» 에 기준선을 굳히지 않는다** — 그 순간 「거짓 신선」이 된다.
읽는 법의 정본은 `doc-verify` skill 이다.

**남의 project 에서 오류가 수백 건 나오는 것은 정상이다** — 도구가 어긋난 것이 아니라
그 project 가 아직 규격을 안 맞춘 것이다. 줄이는 일은 그 project 의 몫이다.

**다만 첫 실행의 오류 상당수는 «설정 하나» 로 사라진다.**

| project | `검사 E5` | 갖춘 설정 |
|---|---:|---|
| `md_to_video` | **68** | 고유 규칙 파일만 |
| `triangle_game` | **239** | 〃 (문서 루트 셋) |
| `supabase2` | **82** | **없다** |

**2026-08-29 스냅샷이다** — 이후 갱신하지 않는다(작업 원칙 [WP-21]<!--r476959438020-->).
셋 다 `.gitattributes` 가 없어 나는 것이고, 셋 다 `[기준선] 없다` 로 끝난다 —
**「경고가 늘었는가」를 판정할 수 없는 상태**다. §4 를 먼저 밟으면 둘 다 해소된다.

---

## 6. 막히면 어디를 보나

| 물음 | 부를 것 |
|---|---|
| *"이 문서를 어디에 두나"* | `doc-place` |
| *"작업 시작·종료에 무엇을 남기나"* | `doc-work` |
| *"이 지적이 진짜인가 오탐인가"* | `doc-verify` |
| *"기존 문서를 어떻게 옮기나"* | `doc-migrate` |
| *"규칙 원문"* | [문서 체계](../documentation_system/README.md)<!--r788597774391--> |

---

## 7. 알려진 한계

| 한계 | 내용 |
|---|---|
| Unit 을 도구가 열지 않는다 | 제품 구성 단위라 **판정이 사람의 몫**이다([체계 §3]<!--r195714997360-->) |
| `검사 D31` 의 표기 전제 | 설계↔Unit 대응을 `` `<Unit>/` `` 꼴로 찾는다 — **다른 표기면 오탐**이 난다 |
| **seed 가 설정을 안 심는다** | 심는 것은 문서 골격뿐이다 — §4 를 **사람이 밟아야** 한다 |
| 검사 메시지가 한국어다 | 다른 언어를 쓰는 팀은 지적을 읽지 못한다 — 분석이 예정에 있다 |

## 변경이력

- **2026-09-07** — **§4-3 의 열쇠를 셋 → 넷으로 넓혔다** — `doc_system_version` 이 빠져 있었다.
  🔴 **축이 하나 더 있었다** — 앞 셋은 «사실» 이라 안 두면 기본값이 «틀리고»,
  이것은 «상태» 라 **기본값이 아예 없다.** 없으면 「모름」이지 최신이 아니다.
  🔴 **이 문서와 `doc-seed` §4.1 이 «서로 다른 셋» 을 적고 있었다** —
  가이드대로 세팅하면 규격버전이 빠지고 skill 대로 하면 `section_marks` 가 빠진다.
  경위: [`config_key_enumeration`](../Works/config_key_enumeration/walkthrough.md)<!--r958038804792-->

- **2026-08-29 (4차)** — **§1-4 건너뜀 표에 한 행**을 더했다 — 13단계(회귀)의 조건부 건너뜀이다.
  처음 돌리는 사람이 그 줄을 **결함으로 읽지 않게** 한다([SR-68]<!--r932290108020--> 과 같은 자).

- **2026-08-29 (3차)** — **`--print-config` 를 §1-4 와 §4-3 에 걸었다**([SR-72]<!--r126777639369-->).
  §4 는 *「무엇을 두나」* 에 답했는데 *「지금 무엇으로 재고 있나」* 에는 답하지 못했다.
  §4-3 에서는 **`--metrics` 앞**에 둔다 — 조정할 수 있는 것을 모르면 분포를 봐도 고칠 곳을 못 찾는다.
  운용 [OC-0012](../OCD/000_OCD_ai_agent_skills.md)<!--r673771277108--> 에 6단계가 함께 생겼다.

- **2026-08-29 (2차)** — **§4 「설정 파일」을 신설**하고 뒤 절 번호를 하나씩 밀었다(4~6 → 5~7).
  종전 판은 문서 골격만 다루어 **「무엇을 손으로 두어야 하나」에 답하지 못했다** —
  `seed_docs.py` 는 설정을 하나도 심지 않는데 그 사실이 어디에도 없었다.
  순서를 넷으로 적었고 **줄끝 고정이 첫째**다 — 없으면 `검사 E5` 가 오류 등급으로 쏟아져
  진짜 오류가 묻힌다(실측 68·239·82건을 §5 에 붙였다).
  **목록은 옮겨 적지 않았다** — 정본은 [`system_internals` §6](system_internals.md)<!--r471284716543--> 이고
  여기는 순서만 갖는다. §7 에 한계 한 줄을 함께 넣었다.

- **2026-08-29** — 신설. 운용 시나리오 셋을 제3자용 절차로 폈다.
  실측은 빈 git 저장소 하나와 기존 project 셋(`md_to_video`·`triangle_game`·`supabase2`)에서 얻었다.

## 용어 요약표

| 용어 | 쉬운 설명 |
|------|-----------|
| 작업공간 | 여러 project 를 담는 폴더. **git 저장소가 아니어도 된다** |
| `seed` / seeding | 도구가 돌기 위한 **최소한**의 파일 / 그것을 심는 일 |
| greenfield | 문서가 **없는** 새 project |
| brownfield | 문서를 **이미 가진** project |
| 멱등(idempotent) | 여러 번 돌려도 결과가 같은 것 |
| 기준선(baseline) | 경고의 현재 개수를 굳혀 둔 파일 |
| 거짓 신선 | 문서를 읽지 않고 기준선만 찍어 검사를 통과시키는 것 |
| 사슬 골격 | 사슬을 잇는 자리의 빈 문서. **채울 시점을 함께 등록**해야 한다 |
| 줄끝(EOL) | 줄바꿈 바이트. LF 하나냐 CRLF 둘이냐 — `검사 E5` 가 잰다 |
| 재정규화 | git 이 작업 트리를 **새 줄끝 규칙으로 다시 읽게** 하는 것 |
| 래칫(ratchet) | 나빠지는 쪽으로만 잠그는 방식. 좋아지면 다시 재서 조인다 |
