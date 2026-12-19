---
name: doc-seed
description: "Plant the minimum documentation_system into a project with no documents yet, after a human picks the project type. Use right after cloning a project with no documents, or when check_all says seeding would enable a step; projects with documents use doc-migrate. 사용 시점 — 새 project 를 clone 한 직후, 빈 저장소에 이 체계를 들일 때, '문서를 어디서부터 만들지' 싶을 때."
---

# doc-seed — 빈 project 에 씨앗을 심는다

**심는 것은 골격 전량이 아니라 «생성기가 돌 최소한» 이다.**

> [!IMPORTANT]
> **규칙 전문은 여기 없다.** 정본은 `<ai_agent_skills>/documents/documentation_system/README.md`<!--r788597774391--> 다.
> **도구 사용법 전문도 여기 없다.** 정본은 `documents/Guide/adopt_in_new_workspace.md`<!--r915970382932--> 의 [seed심기](../../documents/Guide/adopt_in_new_workspace.md)<!--r225416841694--> · [저장소설정](../../documents/Guide/adopt_in_new_workspace.md)<!--r515235086224--> 절이다.
> 이 문서는 **그 절차의 실행 순서**이며 서식·명령은 **절 번호로 가리킨다** — 옮겨 적으면 갈라진다(SSOT).
>
> 이 skill 이 푸는 문제는 *"규칙을 모른다"* 가 아니라 **"그 순간에 떠오르지 않는다"** 이다.

> **이 문서가 쓰는 기호**([체계 §1.2]<!--r786734686802-->):
> **가장 자주 틀리는 곳** 은 🔴 · **되고 있음·통과** 는 🟢

> **제3자가 읽고 파악할 수 있게 쓴다**([체계 §5.0]<!--r724535839762-->) —
> 이 문서를 읽는 사람은 그것을 쓰지 않은 사람이다. 몇 달 뒤의 자신도 그렇다.
> **판정 한 줄 — *"이 문서만 읽고 다른 문서를 열지 않아도 할 일이 되나."***

---

## 0. 언제 부르나

| 시점 | 무엇을 하나 |
|---|---|
| 새 project 를 작업공간에 clone 한 **직후** | [doc-seed §1]<!--r266027912267--> 부터 |
| `check_all` 이 *「seed 를 심으면 이 단계가 살아난다」* 고 알릴 때 | 〃 |
| *"문서를 어디서부터 만들지"* 싶을 때 | 〃 |

> **먼저 — 이 장치와 이 작업공간이 섰나.** 안 섰으면 [`doc-adopt`](../doc-adopt/SKILL.md) 가 그 앞을 맡는다.
> 배포기·plugin 등록·규격 저장소 링크가 **이 skill 의 앞에 선다** — 그 차례와 명령 줄이 거기 있다.
> **규격 저장소가 이 작업공간에 없으면 directory link 로 잇는다**([SR-100]<!--r405296724713--> · [ADR-0036](../../documents/Decisions/0036_link_spec_repo_into_workspace.md)<!--r506130074308-->).
> 링크가 없으면 아래 `<ai_agent_skills>` 명령을 부를 길도, 문서가 그 저장소를 가리키는 **상대 링크**도 서지 않는다.
> **«왜» 는 [`adopt_in_new_workspace`](../../documents/Guide/adopt_in_new_workspace.md)<!--r915970382932--> 의 [작업공간clone](../../documents/Guide/adopt_in_new_workspace.md)<!--r279462950301--> 이 갖는다** — 여기 옮겨 적지 않는다.

**부르지 않아도 되는 때** — 그 project 에 `documents/` 가 이미 있다.
**어느 갈래인지 모를 때도 여기가 아니다** — [`doc-adopt`](../doc-adopt/SKILL.md) 가 가른다.
**빈 폴더 하나를 만들려고** 부르지 않는다([체계 §2.1]<!--r675127520621--> 빈 골격 금지).

---

## 1. 대상인가 먼저 가른다 [doc-seed §1]<!--t266027912267-->

| 그 project 에 | 부를 것 |
|---|---|
| 문서가 **없다**(greenfield) | **이 skill** |
| 문서가 **있다**(brownfield) | [`doc-migrate`](../doc-migrate/SKILL.md) — [체계 §11.1]<!--r118440139866--> 이 그렇게 가른다 |

**섞지 않는다** — 빈 project 에 옮김 절차를 밟으면 [체계 §11.2]<!--r978976547801--> 의 2단계(백업 복사)부터 성립하지 않는다.

---

## 2. 유형을 «사람이» 고른다

**기계가 정하지 않는다.** 유형 판별은 판정이고 판정은 사람의 몫이다(`OCD` §1).

```bash
python <ai_agent_skills>/scripts/seed_docs.py --root <project>
```

**인자 없이 부르면 심지 않고 유형 셋과 각각이 만들 것을 보여 준다.**

**`doc-migrate` 와 다른 점이 여기다** — 저쪽은 **기존 문서가 근거**라 AI 가 목록을 모아 제시하지만,
여기는 **고를 자료가 없다.** 정의만 보여 주고 사람이 답한다.

| 유형 | 언제 고르나 |
|---|---|
| `product` | 이 project 의 `MRS`(시장 요구)에 **적을 것이 있다** |
| `module` | 그 요구가 **상위 제품에 있다** — subtree 로 흡수돼 되돌려 보낸다 |
| `tool` | 애초에 제품이 아니다 — 개발자 자신이 쓰는 도구·설정·규약 |

**판별 순서의 정본은 [체계 §2.1]<!--r675127520621--> 이고 채택 범위 표를 여기 옮겨 적지 않는다**
(module형은 [체계 §2.3]<!--r639647583761-->).

---

## 3. 🔴 그 순간에 안 떠오르는 함정 — 다섯

**여기 적는 것은 실측된 것뿐이다.** 지어내지 않는다.

| 🔴 하지 말 것 | 왜 |
|---|---|
| **설정이 다 심어졌다고 여긴다** | seed 가 심는 설정은 **규칙 파일 빈 껍데기 하나**다. 나머지는 [doc-seed §5]<!--r574593728217--> 의 차례로 둔다 |
| 심고 **바로 `check_all`** 을 본다 | 생성물 둘을 먼저 만들어야 색인 단계가 산다([doc-seed §5]<!--r574593728217-->) |
| 사슬 골격을 심고 **트리거를 안 본다** | 도구가 등록하지만 **그 줄을 지우면 골격이 방치된다**([SR-69]<!--r422909862839-->) |
| 첫 실행의 오류 수백 건을 **도구 탓으로** 본다 | 그 project 가 아직 규격을 안 맞춘 것이다 |
| 유형을 **AI 가 고른다** | 고르면 그 project 의 구조가 도구의 기본값으로 굳는다 |

**첫째가 가장 크다** — [`adopt_in_new_workspace`](../../documents/Guide/adopt_in_new_workspace.md)<!--r915970382932--> 의 [도입한계](../../documents/Guide/adopt_in_new_workspace.md)<!--r338372841596--> 가
그것을 「알려진 한계」로 적고 있다.

---

## 4. 설정 — seed 가 심는 하나와 차례로 두는 넷 [doc-seed §4]<!--t212442170744-->

**갖출 것은 다섯이다 — seed 가 심는 것은 하나, 나머지 넷은 [doc-seed §5]<!--r574593728217--> 의 차례로 둔다.** «왜» 와 함정은
[`adopt_in_new_workspace`](../../documents/Guide/adopt_in_new_workspace.md)<!--r915970382932--> 의 [저장소설정](../../documents/Guide/adopt_in_new_workspace.md)<!--r515235086224--> 이 갖는다.

| # | 무엇 | 없으면 |
|:-:|---|---|
| 1 | `.gitattributes`(줄끝 LF) + 재정규화 **단독 커밋** | `검사 E5` 가 **오류**로 쏟아져 진짜 오류가 묻힌다 |
| 2 | `documents/change_contract.yaml` — **빈 껍데기**(`rules: []`) · **seed 가 심는다**(2026-09-14) | 공통 규칙만 돈다 |
| 3 | `.surface_check.json` — **표면 검토 대상(`MRS`·`OCD`·`SyRS`·`SDD`)을 둔 저장소만** · **장치별 · git 에서 뺀다** | 표면 검토가 **안 돈다** |
| 4 | `.doccheck.json` 의 **`doc_system_version`** — 따라온 규격버전 | 밀린 것을 **밀린 줄 모른다** |
| 5 | `documents/.doc_warnings.json` — 경고 기준선 · **첫 검사 결과를 읽은 «뒤»** 굳힌다(2026-12-11) | 경고가 늘어도 알림이 울지 않는다 — 그 침묵이 «통과» 로 읽힌다 |

**다섯 다 `검사 D35` 가 존재를 잰다** — 그래서 이 표가 **그 검사의 정본**이다.
**3번은 표면 검토 대상 조건이 붙는다** — `MRS`·`OCD`·`SyRS`·`SDD` 가 하나도 없으면 검토할 문장이 없어
`검사 D35` 도 묻지 않는다.
**4번만 «파일» 이 아니라 «열쇠» 다**(2026-09-07 · [SR-91]<!--r920698034488-->) —
파일은 선택 사항이라 없어도 되지만, **그 열쇠가 없으면 이행 구간을 뽑을 수 없다**.
값은 seed 시점의 규격버전을 적는다 — 그 뒤로는 이행이 올린다.

**4번은 손으로 «만들지» 않는다**(2026-09-07 실측) — [doc-seed §5]<!--r574593728217--> 의 `edition_step.py --done` 이
**파일이 없으면 그 열쇠 하나로 새로 만든다.** 사람이 정하는 것은 **값(어느 판인가)** 뿐이다.
이미 있으면 **그 열쇠만 바꾸므로** 다른 설정을 잃지 않는다.
**「사람이 둔다」 라고 적지 않는다**(2026-09-14 · `Q-250`) — 뜻은 *«seed 도구가 안 심는다»* 였는데
AI 에게는 *«손대지 마라»* 로 읽혔다. **AI 가 [doc-seed §5]<!--r574593728217--> 의 차례대로 둔다** — 명령이 거기 있다.

**5번은 «읽은 뒤» 에 굳힌다**([SR-263]<!--r663111680590-->) — 읽기 전에 굳히면 고칠 경고가 기준에 묻혀 다시 드러나지 않는다.
없다는 지적(`검사 D35`)은 기준선이 세지 않는다 — 굳힌 직후 «줄었다» 가 뜨지 않는다.

**3번에는 템플릿이 없다** — `{"cmd": "<검토기 실행 명령>"}` 한 줄이고 **장치마다 다르다.**
그 저장소만 검토 대상이면 `--add-dir` 를 붙인다. 실물 파일은 git 밖이라 공개본에 없다 — 꼴의 예시는 새 작업공간 안내 [저장소설정]<!--r515235086224--> 의 4-2 가 갖는다.

- **검토기가 `agy` 면 `"log_file_arg": "--log-file"` 도 둔다** — 없으면 몫 소진 때 `agy` 가 알리지 않고 재시도해
  Stop 마다 3분 넘게 막히고 기록에는 «시간 초과» 만 남는다([DD-RM-51]<!--r518019415053-->). 그 시간 초과 때 검사기가 이 열쇠를 안내한다
- **git 에서 뺀다** — 절대경로가 들어간다. 이 줄이 없던 2026-09-02 에 **저장소 셋이 커밋했다**
- **새 장치에서는 다시 둔다** — git 밖이라 clone 으로 안 온다

**공통 규칙은 복사하지 않는다** — 검사기가 자기 위치에서 찾아 따라온다.

**설정 다섯과 따로 — 저장소 루트 `CLAUDE.md` 를 둔다**(2026-11-13 · 체계 `v8.296`).
새 세션이 저절로 읽는 파일이라 그 저장소의 절차와 함정이 닿는 자리다 — `검사 D65` 가 있나와 그 안의 길을 잰다.
seed 도구는 심지 않는다 — 무엇을 적을지는 그 저장소가 정한다. 칸(머리글 · «이 일을 하면» · 불변식과 AI 가 멈출 자리 · 자주 틀리는 지점)은 [자동로드파일]<!--r680992916665--> 이 갖는다.
아직 적을 것이 없으면 머리글 표와 문서 지도 링크 한 줄로 시작한다 — 칸은 일이 생길 때 채운다.

### 4.1 `.doccheck.json` — 「임계값만」이 아니다 [doc-seed §4.1]<!--t737479398039-->

**임계값만이면 만들지 않는다** — 기본값이 곧 현재 동작이다. 지금 값이 무엇인지는
`check_docs.py --root <project> --print-config`([SR-72]<!--r126777639369-->).

**그러나 열쇠 다섯은 «임계값이 아니라 사실·상태» 라 다르다.**

| 열쇠 | 무엇 | 안 두면 |
|---|---|---|
| `src_dirs` | 그 project 의 **소스 폴더** | `검사 R4` 가 「없는 심볼」을 무더기로 낸다 |
| `ref_marks` | 그 저장소의 **식별자 어휘** | 그 계열이 자기 식별자를 무는 **덫**이 된다 |
| `section_marks` | 절 참조에 **더할 문서 이름** | 그 이름이 표지로 안 쳐져 `검사 R1` 이 문다 |
| `doc_system_version` | 따라온 **규격버전** | 이행 구간을 뽑을 수 없다 — [doc-seed §4]<!--r212442170744--> 의 4번 |
| `chain_id_scheme` | 사슬 ID **분류 번호를 켰나** — 값 `category2_serial2` | 끈 것이다 — 자릿수를 project 가 고른다. 켤지는 `doc-adopt` 의 물을 값 6 이 정한다([DD-SK-22]<!--r342843345185-->) |

- `src_dirs`(2026-09-01 · `DD-RM-25`): 기본값은 `scripts`·`hooks`·`install` 이다.
  실측에서 **154건 중 87%가 오탐**이었다. `check_src_coverage` 가 목록 밖 소스를 알리므로
  **그 알림을 보고 두면 된다.**
- `chain_id_scheme`(2026-12-03 · [DD-SK-22]<!--r342843345185-->): **켰을 때만 적는다 — 심기 «전» 에**([doc-seed §5]<!--r574593728217--> 의 2) 앞 줄).
  그러면 seed 도구가 열쇠를 읽어 그 실행에서 심는 사슬 진입 파일마다 «분류표» 절과 표 바로 위의 `<!--tag:category_table-->` 를 심는다 — **행은 비운다**(분류의 뜻은 사람이 정한다 · 2026-12-10 · [DD-DS-13]<!--r612952399365-->).
  **이미 있는 진입 파일은 도구가 안 고친다** — 심은 뒤에 켰으면 도구가 파일마다 알리고, 그 절은 손으로 둔다. 표가 없으면 `검사 D70` 이 운다.
  켠 채 심은 직후 작성예시 항목의 번호(`SR-0001` 등)는 옛 꼴이라 `검사 D70` 이 운다 — 결함이 아니다. 채울 때 분류 번호로 다시 매긴다.
- `ref_marks`(2026-09-02 · `DD-RM-27`): 계열 다섯의 표지를 **더한다**(덮지 않는다).
  **알려 주는 장치가 없다** — `검사 R1` 지적을 읽고 사람이 판단한다.
  왜 짝을 안 두나는 [ADR-0030](../../documents/Decisions/0030_no_ref_marks_coverage_check.md)<!--r895753515565--> 가 갖는다.

---

## 5. 심은 뒤 — 생성물을 만들고 검사한다 [doc-seed §5]<!--t574593728217-->

```powershell
# 1) 줄끝을 «맨 먼저» 고정하고 그것만 커밋한다 — 저장소가 아니면 git init 부터
git -C <project> init
Set-Content -Path <project>/.gitattributes -Value "* text=auto eol=lf"
git -C <project> add .gitattributes
git -C <project> commit -m "Docs: fix line endings to LF"

# 2) 심는다 — 계획을 먼저 본다 (규칙 파일 빈 껍데기가 함께 심긴다)
#    분류 번호를 켰으면(doc-adopt 의 물을 값 6) 그 열쇠를 «먼저» 적는다 — 도구가 읽어 분류표 절을 심는다(§4.1)
Set-Content -Path <project>/.doccheck.json -Value '{ "chain_id_scheme": "category2_serial2" }' # 켰을 때만 — 끄면 이 줄을 건너뛴다
python <ai_agent_skills>/scripts/seed_docs.py --root <project> --type <유형> --dry-run
python <ai_agent_skills>/scripts/seed_docs.py --root <project> --type <유형>

# 3) Tag — 파일 닻부터
python <ai_agent_skills>/scripts/gen_tags.py --root <project> --plant-anchors

# 4) 생성물 — Works 색인은 목적지의 닻을 읽어 링크에 열쇠를 붙인다 (그래서 3 뒤다)
python <ai_agent_skills>/scripts/gen_works_index.py   --root <project>
python <ai_agent_skills>/scripts/gen_traceability.py  --root <project>
python <ai_agent_skills>/scripts/gen_completed_index.py --root <project>
python <ai_agent_skills>/scripts/gen_undecided.py     --root <project>

# 5) Tag — 남은 링크에 열쇠 · 참조 맞추기 · 사전 · 밖 이름 캐시는 git 밖 (기기마다 만든다 · 조건 없음 · 체계 v8.251)
python <ai_agent_skills>/scripts/gen_tags.py --root <project> --convert-links
python <ai_agent_skills>/scripts/gen_tags.py --root <project> --sync-refs
python <ai_agent_skills>/scripts/gen_tags.py --root <project>
python <ai_agent_skills>/scripts/gen_tags.py --root <project> --plant-anchors   # 한 번 더 — 3 뒤에 태어난 Tag.md · metrics.md 의 닻
Add-Content -Path <project>/.gitignore -Value "Tag_external.md"

# 6) 규격버전 — 값(어느 판인가)은 사람이 정한다
python <ai_agent_skills>/scripts/edition_step.py --root <project> --done <현재 규격버전>

# 7) 표면 검토 — 사슬 문서를 심었을 때만 · 장치별이라 git 에서 뺀다 (검토기가 agy 면 §4 의 열쇠를 더한다)
Set-Content -Path <project>/.surface_check.json -Value '{ "cmd": "<검토기 실행 명령>" }'
Add-Content -Path <project>/.gitignore -Value ".surface_check.json", "documents/.surface_state.json"   # 설정 · 검사기가 쓰는 상태

# 7-1) 루트 CLAUDE.md — 없을 때만 · 머리글 표와 문서 지도 링크로 시작한다 (칸은 §4 의 끝 · 문서 언어로 쓴다)
#      -Encoding 을 빼지 않는다 — Windows PowerShell 5.1 이 한글을 그 장치의 옛 인코딩으로 써서 깨진다
if (-not (Test-Path <project>/CLAUDE.md)) { Set-Content -Path <project>/CLAUDE.md -Encoding utf8 -Value '# CLAUDE.md', '', '| 항목 | 내용 |', '|---|---|', '| 문서 지도 | [documents/README.md](documents/README.md) |' }

# 8) 검사 — 커밋 «전» 이면 1단계(변경 계약)의 exit 1 은 정상이다(아래) · 요약 끝의 «갖춰야 할 것이 없다» 줄(D35 · check_all.d35_gaps)까지 읽는다
python <ai_agent_skills>/scripts/check_all.py --root <project> --quiet

# 9) 경고 기준선 — 8) 의 결과를 «읽은 뒤» 굳힌다 (고칠 것이 있으면 고친 뒤 · 읽기 전에 굳히면 고칠 경고가 묻힌다)
python <ai_agent_skills>/scripts/check_docs.py --root <project> --update-baseline
```

**명령을 여기 적는 까닭** — 2026-09-14 빈 project 실험에서 **이 절에 적힌 명령은 전부 돌았고 Guide 에만 있던 명령은 하나도 안 돌았다.**
«왜» 와 함정은 Guide 가 갖고, 이 절은 **차례와 명령 줄**만 갖는다.

- **줄끝이 맨 먼저다** — 심은 뒤에 고정하면 줄끝 재정규화 커밋에 seed 산출물이 섞인다
- **계획을 먼저 본다** — `--dry-run` 이 심을 것을 그대로 찍는다
- **Tag 는 생성물 «앞» 에 닻을, «뒤» 에 참조를 맞춘다** — `Works` 색인 생성기가 목적지 닻을 읽어 열쇠를 붙이기 때문이다. 전체 차례는 [doc-work §1.7]<!--r155400701074-->
- **`Project_Task.md` 의 «완료» 절도 생성물이다**(체계 `v8.246`) — seed 는 제목(씨앗)만 심고 본문은 4) 의 생성기가 쓴다.
  그 줄이 없어 갓 심은 저장소의 첫 `check_all` 16단계가 실패했다(2026-10-21 · `Q-311`)
- **닻을 두 번 심는 까닭** — `Tag.md` 와 `metrics.md` 는 첫 닻 심기 «뒤» 에 태어나 자기 닻이 없다. 한 번으로 끝내면 `check_all` 10단계가 실패한다.
  생성물을 앞으로 옮겨도 안 된다 — module형은 처음에 Tag 가 하나도 없어 사전 생성기가 지나간다(2026-12-19 실측)
- **첫 커밋 «전» 의 1단계 exit 1 은 설계대로다** — 심은 파일이 미커밋이라 «함께 볼 곳» 을 알린다. 경보이지 차단이 아니고, 커밋하면 사라진다. **다른 단계의 exit 1 은 고칠 것이다**
- **`Tag.md` 사람 칸은 여기서 채울 것이 없다** — seed 는 추적 ID 를 만들지 않는다. ID 를 만드는 skill(`doc-ocd`·`doc-syrs`·`doc-sdd`)이 그때 채운다
- **규격버전은 `--done` 으로 «사람이» 적는다**(2026-09-07) — `--next` 는 **첫 값을 못 만든다.**
  열쇠가 없으면 현황만 찍고 끝난다. 안 적으면 새 project 가 태어나자마자 `검사 D35` 가 운다
- **이미 있는 파일은 안 건드린다**(멱등) — 여러 번 돌려도 안전하다
- **건너뜀 문구를 끝까지 읽는다** — *「해당 없음」* 과 *「seed 를 심으면 살아난다」* 는 다른 말이다
- **요약 끝의 «갖춰야 할 것이 없다(검사 D35)» 줄을 읽는다** — 표시 언어가 달라도 `D35` 로 찾는다(알림 이름 `check_all.d35_gaps`). 경고라 단계 줄은 «통과» 로 보인다. 2026-09-14 전에는 그 줄조차 없어 설정 셋이 빠진 채 「통과」로 끝났다
- **기준선은 8) 을 읽은 «뒤» 다**(2026-12-11 · [SR-263]<!--r663111680590-->) — 이 걸음이 없던 때 심은 project 에는 기준선이 서지 않아, 경고가 늘어도 알림이 울지 않았다.
  굳히고 나면 남은 경고는 «늘었나» 에서 안 보인다 — 고칠 것은 굳히기 «전» 에 고친다
- **끝에 «이 저장소에서 꾸러미를 켤지» 사람에게 묻는다**([DD-SK-11]<!--r341076145645-->) — `install/enable_repo_plugin.ps1 -Repo <저장소> -DryRun` 으로 미리 보이고, 사람이 허락하면 `-DryRun` 없이 돌린다. 안 켜면 그 저장소 폴더로 연 세션에 skill 과 검사가 없다(`check_all` 19 단계가 알린다)

---

## 6. Unit 을 열 때 — 도구가 있다

기능을 열 때 자리는 둘이다 — `Implementation/<Feature>/`(한 단 · 규격의 기본)와 `Implementation/<Unit>/<Feature>/`(Unit 이 있을 때) 다([체계 §2.1]<!--r675127520621-->).
**손으로 만들지 않는다** — 진입점(`feature_task.md`)이 빠지면 색인 생성기가 **조용히 건너뛴다.**

```bash
python <ai_agent_skills>/scripts/seed_docs.py --root <project> --add-feature <Feature>          # 한 단
python <ai_agent_skills>/scripts/seed_docs.py --root <project> --add-feature <Unit>/<Feature>   # Unit 이 이미 있을 때
```

**Unit 은 도구가 열지 않는다** — 제품 구성 단위라 판정이 사람의 몫이다([체계 §3]<!--r195714997360-->).
없는 Unit 을 주면 멈추고 한 조각 꼴을 알린다. **이미 있는 Unit 이름을 한 조각으로 주면** 그 안에 열 수 없으므로 멈춘다(2026-10-21 · `Q-312`).

---

## 7. `doc-migrate` 와 가르는 선

| 이 skill | `doc-migrate` |
|---|---|
| **없는 것을 만든다** | **있는 것을 다시 쓴다** |
| 고를 자료가 없다 — 정의만 보인다 | **기존 문서가 근거**다 |
| 되돌릴 것이 없다 | `pre-doc-migration` 태그를 먼저 박는다 |

**장치 자체를 세우는 것**(clone·배포기·`session_handoff/`)은 **둘 다 아니다** —
[`doc-adopt`](../doc-adopt/SKILL.md) 가 **차례와 명령 줄**을, [`adopt_in_new_workspace`](../../documents/Guide/adopt_in_new_workspace.md)<!--r915970382932--> 의 [장치세우기](../../documents/Guide/adopt_in_new_workspace.md)<!--r508007576606--> 이 **«왜»** 를 갖는다.
**2026-09-17 에 바뀌었다** — 종전에는 *「장치당 한 번이라 skill 로 두지 않았다」* 였다.
되풀이되는 것은 장치 절차가 아니라 **「어느 갈래인가」 라는 판정**이고 그것은 project 마다 선다.

**규격버전을 적는 6단계는 [`doc-edition`](../doc-edition/SKILL.md) 이 짝이다** —
첫 값은 `--next` 로 못 만들고, `--done` 은 **트리가 더러운 것이 정상**이며,
문서 루트가 여럿이면 **루트마다** 밟는다. 함정 여섯이 그 skill 에 있다.

---

## 용어 요약표

| 용어 | 쉬운 설명 |
|------|-----------|
| greenfield | 문서가 **없는** 새 project |
| brownfield | 문서를 **이미 가진** project |
| seed / seeding | 도구가 돌기 위한 **최소한**의 파일 / 그것을 심는 일 |
| 채택 범위 | 그 유형이 **어느 폴더·문서를 갖는가**. 유형이 정한다 |
| 사슬 골격 | 사슬을 잇는 자리의 빈 문서. **채울 시점을 함께 등록**해야 한다 |
| 멱등(idempotent) | 여러 번 돌려도 결과가 같은 것 |
| 재정규화 | git 이 작업 트리를 **새 줄끝 규칙으로 다시 읽게** 하는 것 |
