---
type: work_plan
updated: 2026-09-14
status: closed
tag: t286114324414
---

# 새 장치·새 project 에서 설정과 Tag 가 «실행 순서 안에서» 서게 한다 — 계획

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **대기열** | `Project_Task` 예정의 `Q-250` — 이 작업으로 닫는다. 곁가지 둘은 **등록만** 한다(아래 «범위») |
| **변경 대상** | 031_hook_doc.md §3.11.2<!--r518019415053--> · 040_SDD_documentation_system.md §3.10<!--r612952399365--> · §3.11<!--r190707131827--> · 030_SDD_skills.md §5.1<!--r394192543430--> · §5.2<!--r230790445721--> · skill 여섯 · Guide 둘 · `seed_docs.py` · `check_surface.py` · `check_all.py` |
| **판 올림** | 마감 때 판정한다 — 따르는 쪽 할 일은 이미 `v8.215` 행에 있다 |
| **성격** | **조율형** — 자리가 다섯이다([체계 §4.8.8]<!--r135776853986-->). 조율표는 아래 «조율표» 절 · 마감 때 바로잡았다 |
| **진척** | [work_task.md](work_task.md)<!--r669693405082--> · 결과는 [walkthrough](walkthrough.md)<!--r923299276981--> |

---

## 1. 배경·목적

`Q-250` 은 *«`.surface_check.json` 에 `log_file_arg` 를 빠뜨리지 않게 한다»* 였다.
그것을 재다가 **같은 모양의 빈 곳이 셋 더** 나와 한 작업으로 묶었다.

| 어디서 나왔나 | 무엇 |
|---|---|
| `Q-250` 자체 | `doc-seed` 가 표면 검토 설정을 `cmd` 한 줄로만 안내한다 |
| 새 **장치** 갈래 | git 에서 뺀 설정은 clone 으로 안 온다 — 다시 두라는 안내가 없다 |
| 새 **project** 갈래 | seed 절차를 그대로 밟으면 설정 넷 중 **`.doccheck.json` 하나만** 선다(2026-09-14 실측) |
| **Tag** 갈래 | `Tag.md` 의 **사람 칸**을 채우라는 걸음이 어느 skill 에도 없고, seed·migrate 에는 `gen_tags` 자체가 없다 |

**공통 원인은 하나다 — 명령이 «실행 순서» 밖에 있다.**
Guide 에만 있는 명령은 실험에서 아무도 안 돌렸고, [doc-seed §5]<!--r574593728217--> 에 적힌 명령은 전부 돌았다.
**링크는 읽히지만 실행되지는 않는다.**

## 2. 범위

| 포함 | 제외 |
|------|------|
| `doc-seed`·`doc-migrate` 의 실행 순서에 설정·Tag 걸음 | 따르는 저장소 넷에 `log_file_arg` 넣기 — **규격 `v8.215` 이행**이다 |
| [doc-work §1.7]<!--r155400701074--> 에 사람 칸 걸음 | `triangle_game` 계열의 `.surface_check.json` 추적 해제 — **그 저장소에 등록만** |
| seed 가 예시 닻을 복사하는 결함(B1) | `--rename` 이 사람 칸을 지우는 결함(B2) — **`Q-253` 으로 등록만** |
| 표면 검토 시간 초과에서 설정 열쇠 안내 | `검사 D35` 가 설정 «내용» 을 읽는 것 — 기각(아래 «설계 판단») |
| `check_all --quiet` 요약에 설정 결손을 드러내기 | |

## 3. 빈 곳

| # | 무엇 | 확신도 |
|:-:|---|---|
| G1 | [doc-seed §4]<!--r212442170744--> 에 `log_file_arg` 가 없다 | 확인 |
| G2 | [doc-seed §4]<!--r212442170744--> 에 **«git 에서 뺀다»** 가 없다 — `triangle_game` 계열 셋이 절대경로를 커밋했다 | 커밋은 확인 · 인과는 추정 |
| G3 | 새 장치 절차에 «장치별 설정을 저장소마다 다시 둔다» 가 없다 | 확인 |
| G5 | [system_internals §6.1]<!--r748235408284--> 은 설정을 다섯, [doc-seed §4]<!--r212442170744--> 는 넷으로 센다 — 다섯째가 이 저장소 고유다 | 확인 |
| G6 | [doc-seed §5]<!--r574593728217--> 실행 순서에 `.gitattributes`·규칙 파일 걸음이 없다 | 확인 — 실험 |
| G7 | 「사람이 둔다」가 AI 에게 *«손대지 마라»* 로 읽힌다 | 추정 |
| G8 | `doc-migrate` 는 설정을 **옮긴 뒤** 에 두고 `edition_step` 이 0건이다 | 확인 |
| G9 | `check_all --quiet` 에서 `검사 D35` 가 **0줄 · 통과** 로 보인다 | 확인 — 실험 |
| T | `Tag.md` 사람 칸 걸음이 skill 에 없다 · seed·migrate 에 Tag 걸음이 없다 | 확인 |
| B1 | seed 가 예시 번호 `t123456789012` 를 문서 5개에 복사한다 — `--plant-anchors` 가 못 푼다 | 확인 — 실험 |

## 4. 설계 판단

| 판단 | 대안 | 택한 이유 |
|---|---|---|
| 표면 검토는 **시간 초과 «그 순간» 에만** 설정 열쇠를 안내한다 | `검사 D35` 가 설정 내용을 읽는다 | 그 설정은 장치별인데 경고 기준선은 커밋돼 공유된다 — 다른 장치에서 «늘었다» 헛경보가 난다. `검사 D35` 도 스스로 «존재만 잰다» 로 막고 있다 |
| `check_all --quiet` 요약에 **설정 결손을 한 줄** 낸다 | `doc-seed` 에서 `--quiet` 를 뺀다 | 도구 한 곳이면 모든 절차가 받는다 |
| 명령을 skill 실행 순서에 **옮겨 적는다** | Guide 링크만 둔다 | 링크만 둔 명령은 실험에서 돌지 않았다. [doc-seed §5]<!--r574593728217--> 는 이미 명령을 적는 절이다 |
| seed 는 예시 닻을 **옮기지 않는다** — 번호는 `--plant-anchors` 가 준다 | seed 가 번호를 뽑는다 | «번호의 닻은 여기서 발급하지 않는다 — `gen_tags` 가 정본» 이 이미 코드의 원칙이다 |

### 4.1 사람이 정할 것 — `SDD` §3.10 과 구현이 갈라져 있다

`SDD` §3.10(`DD-DS-13`)은 seed 의 1층을 이렇게 적는다 —
*`documents/`·`Project_Task.md`·`Works/README.md`·`Traceability.md`·**`CHANGELOG.md`·기준선 둘·`change_contract.yaml`***.
**`seed_docs.py` 는 뒤 셋을 심지 않는다**(`BASE` 넷뿐 · 2026-09-14 실험).
그리고 이것을 정한 ADR 이 없다 — `Guide` 가 «알려진 한계» 로만 적는다.

| 갈래 | 무엇 |
|---|---|
| (a) 구현을 설계에 맞춘다 | seed 가 `change_contract.yaml` 빈 껍데기를 심는다 — 내용이 `rules: []` 로 정해져 있어 기계가 해도 된다 |
| (b) 설계를 구현에 맞춘다 | `SDD` §3.10 에서 셋을 빼고 «실행 순서가 둔다» 로 고친다 |

**기준선 둘은 (b) 가 맞다** — `adopt_in_new_workspace` 가 «읽은 뒤에 찍는다» 로 정하고, seed 시점에는 읽을 것이 없다.
**`change_contract.yaml` 은 (a)·(b) 둘 다 선다** — 이 판단을 설계 층 검토에서 받는다.

## 4.2 조율표 ([체계 §4.8.8]<!--r135776853986-->)

| 단계 | 무엇 | 자리 |
|:-:|---|---|
| **C·E** | seed 예시 닻 · 규칙 파일 빈 껍데기 | [`seed_tool` Phase 6](../../Implementation/documentation_system/seed_tool/feature_task/phase_06.md)<!--r733457348617--> |
| **E** | `check_all` 4단계 모양 · 요약 `검사 D35` · `discover()` | [`doc_checker` Phase 226](../../Implementation/rule_monitoring/doc_checker/feature_task/phase_226.md)<!--r511195781241--> |
| **E** | 시간 초과의 로그 열쇠 안내 | [`surface_checker` Phase 224](../../Implementation/rule_monitoring/surface_checker/feature_task/phase_224.md)<!--r437573962771--> |
| **F** | skill 실행 순서 · 사람 칸 · ID 문서명 | [`doc_procedure` Phase 199](../../Implementation/skills/doc_procedure/feature_task/phase_199.md)<!--r107670069296--> |
| A·B·D·G | 착수 · 설계 층 · Guide · 재실험 · 마감 | **여기**(이 폴더) |

**마감 때 세웠다** — 착수에서 자리를 «하나» 로 봤다(walkthrough §3.6).

## 5. 단계

| Phase | 무엇 | 멈춤 |
|:-:|---|:-:|
| 0 | 이 3종 · `Project_Task` 등록 · `Q-253` · `triangle_game` 곁가지 등록 | |
| 1 | **설계 층** — `SDD` §3.11.2 · §3.11 · §5.1·§5.2 · §3.10(판단 대기) | **검토** |
| 2 | B1 — `seed_docs.py` + 시험 | |
| 3 | 도구 — `check_surface.py` 안내 · `check_all.py` 요약 + 시험 | |
| 4 | skill·Guide — `doc-seed` · `doc-migrate` · [doc-work §1.7]<!--r155400701074--> · 사슬 skill 셋 · Guide 둘 | |
| 5 | 배포(Antigravity 는 복사) · `pytest` · `check_all` · 빈 project 로 **다시 실험** | |
| 6 | 마감 — 차수 다시 세기 · 닻 승계 · 판 올림 판정 · 커밋 | |

**Phase 1 에서 멈춘다** — [doc-work §1.3]<!--r194771593753--> 의 층 검토 규율이다.
**Phase 5 의 재실험이 이 작업의 판정이다** — 빈 project 에서 skill 순서만 밟아 설정 넷과 Tag 가 서면 닫는다.

## 6. 영향

| 무엇 | 어떻게 |
|---|---|
| 기존 저장소 | 달라지는 것 없음 — seed·migrate 는 새로 들일 때만 돈다 |
| 표면 검토 | 시간 초과 문구에 한 줄이 붙는다 · `log_file_arg` 가 있으면 그대로 |
| `check_all --quiet` | 요약에 줄이 늘 수 있다 — 설정이 빠진 저장소에서만 |

## 7. 검증

```powershell
python -m pytest tests -q
python scripts/check_all.py --root .
# 빈 project 재실험 — skill 순서만 밟는다
```

## 8. 되돌리기

Phase 마다 한 커밋이다. 도구 두 줄은 그 커밋만 되돌리면 종전 문구로 돌아간다.

## 9. 결과

**빈 project 에서 `doc-seed` 순서만 밟아 설정 넷과 Tag 가 섰다** — §5 의 판정 기준을 채웠다.
계획과 달라진 것은 셋이다 — `SDD` §3.10 이 도구와 이미 갈라져 있었고, `CHANGELOG.md` 가 이름만 같은 두 종류였으며,
Tag 사람 칸의 auto 를 「수동」 으로 두는 것을 계획이 빠뜨렸다. 원인과 교훈은 [walkthrough](walkthrough.md)<!--r923299276981--> 가 갖는다.

**판을 올리지 않는다** — 따르는 저장소 넷에서 오늘 달라지는 것이 없다(근거는 walkthrough §5).

## 변경이력

- **2026-09-14** — 마감. 「결과」 절을 더하고 `closed` 로 바꿨다.

- **2026-09-14** — 신설. `Q-250` 에 답변-78·79 의 발견을 합쳐 착수했다.

## 📖 용어 요약표

| 용어 | 쉬운 설명 |
|---|---|
| 실행 순서 | skill 이 명령을 **차례대로 적어 둔** 자리. 실제로 돌려지는 곳이다 |
| 장치별 설정 | 기계마다 값이 달라 git 에서 빼 두는 설정. clone 해도 따라오지 않는다 |
| 사람 칸 | `Tag.md` 에서 사람이 채우는 세 열 — 문서명 · `Tail_Nickname` · auto |
| 예시 닻 | 본보기에 넣어 둔 자리 표시 번호. 실물로 옮기면 닻이 겹친다 |
| 헛경보 | 실제로 안 늘었는데 «늘었다» 로 뜨는 경고 |
