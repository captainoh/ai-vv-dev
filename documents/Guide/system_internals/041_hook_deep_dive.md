---
type: guide
updated: 2026-12-19
status: reviewed
tag: t728719028696
source:
  - hooks/session_close_notice.py
  - hooks/doc_check_notice.py
  - scripts/check_docs.py
---

# 깊이 보기 — hook 두 파일

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **진입점** | [개발자용 안내](../system_internals.md)<!--r471284716543--> — 어느 절이 어느 파일에 있나는 그 파일 «깊이 보기 — 어느 파일에 있나» 가 갖는다 |
| **이 파일** | `§4.6` · `§4.7` — 진입 파일에서 뗐다(2026-11-20 · Q-517) · 절 번호는 바꾸지 않았다 |
| **왜 뗐나** | 진입 파일이 `검사 D69` 크기 문턱(103,000 B) 바로 아래였다 |
| **변경이력** | 이 파일은 변경이력을 갖지 않는다 — 진입 파일이 갖는다 |

---

### 4.6 깊이 보기 — `session_close_notice.py` 한 파일

**한 스크립트에 네 판정(`H3`·`H7`·`H8`·`H4`)이 살고, 넷의 «보는 범위» 가 다르다.**

#### 호출 순서

```text
main()
  ├─ --mode 를 읽는다                       stop | end (필수)
  ├─ stdin 의 JSON payload                  없으면 exit 0
  ├─ transcript_path 가 없으면              exit 0
  ├─ 표지 밖 편집 경로는 뺀다                남은 것이 없고 작업 폴더도 밖이면 exit 0 (DD-RM-68)
  ├─ edited_paths(기록, since_last_user=?)  ← 범위가 여기서 갈린다
  │     stop → 마지막 «진짜» 사용자 발언 이후만
  │     end  → 세션 전체
  ├─ classify(경로들)                       docs / handoff / other 세 통
  └─ mode_stop(...)  또는  mode_end(...)
```

**`classify()` 의 규칙 셋**

- `scratchpad`·`__pycache__`·기준선 파일 등 **`IGNORE_PARTS` 는 센 적이 없다**
- `/session_handoff/` 는 **따로** 센다 — `H4` 가 「**활성 파일을** 썼나」를 판정한다
  - **근거가 «파일명 날짜» 에서 «어느 파일인가» 로 바뀌었다**(`v8.169`) —
    활성 이름이 `session_handoff.md` 로 고정돼 날짜가 사라졌다.
    `done/` 로 치우기만 한 것은 **쓴 것으로 치지 않는다**
  - **«새로 썼나»/«고쳤나» 구별은 잃었다** — 그 몫은 `H1` 의 나이 환기와
    요구 SR-48·`검사 W15` 가 받는다. 시험이 그 손실을 박제한다
- **`.md` 면 `documents/` 밖이어도 문서**다 — 그래서 skill 편집은 `H3` 를 안 깨운다

#### `mode_stop()` — `H3` 와 `H7` 이 한 함수에 산다

```text
mode_stop(g, payload, all_paths, transcript)
  ├─ payload.stop_hook_active 면 exit 0        ← 이미 한 번 말했다
  │
  ├─ [H3]  len(g["other"]) >= 1 ?              ← «이 턴» 범위
  │        ├─ 발화: "문서가 아닌 파일 N건 …"
  │        ├─ 지목: doc-trace  (어느 문서인지는 «말하지 않는다» · SR-28)
  │        └─ missing_upfront_doc(all_paths) 면 한 줄 더  ← «세션 전체» 범위
  │
  ├─ [H7]  unfollowed_placement(transcript)     ← «세션 전체» 범위
  │        ├─ 표지 [H2:new_dir] 가 «줄 머리» 인 덩어리를 찾고(옛 한국어 문구도 받는다)
  │        ├─ 그 덩어리 «안»의 경로가 놓인 «폴더» 를 pending 에(이미 든 폴더의 하위 폴더는 그 몫 · 2026-11-27)
  │        ├─ doc-place 호출은 «횟수» 만 센다   (비우지 않는다 · 2026-08-14)
  │        ├─ 우리 자신의 H7 출력(표지 [H7:unfollowed_placement])을 만나면 pending 을 비우고
  │        │    호출 횟수도 0 으로 되돌린다 · 그 말에 답한 첫 호출은 안 센다(다음 차례 전까지 · 2026-12-19)
  │        │    자기 출력 = Stop 되먹임 줄의 꼴 «그리고» 알린 폴더가 호출보다 많을 때 — 인용과 되풀이를 거른다
  │        ├─ 요청 사본 줄(api-request-blob)은 읽지 않는다
  │        └─ 남은 pending 에서 호출 횟수만큼 덜어 낸다
  │
  ├─ [H13] unfollowed_work_start(transcript)   ← «세션 전체» 범위 (2026-11-27 · DD-RM-95)
  │        ├─ 표지 [H2:new_doc] 알림에서 work_plan · work_task · feature_task/phase_* 를 거둔다
  │        ├─ 작업 폴더는 폴더째 단위 하나 · Phase 파일은 하나가 단위 하나
  │        ├─ 이 세션에서 연 작업 폴더의 계획서가 경로를 적은 Phase 는 빼고
  │        ├─ doc-work 호출은 «횟수» 만 센다 · 자기 표지 [H13:unfollowed_work_start] 를 만나면 비운다
  │        └─ 남은 단위에서 호출 횟수만큼 덜어 낸다
  │
  ├─ [H8]  by_repo(all_paths) 로 저장소별로 묶고, 그 루트 기준 상대경로가
  │        │        documents/Project_Task* 로 시작하나            ← cwd 를 쓰지 «않는다»
  │        ├─ check_docs.bind_languages(root)            그 루트의 문서 언어로 묶는다(2026-12-10 · H9 도)
  │        ├─ check_docs.check_project_task(...) 를 «지금» 돌린다
  │        ├─ load_baseline(...) 과 코드별로 대조         기준선이 None 이면 침묵
  │        └─ 늘어난 코드만 "D5 26 → 27 (+1)" 꼴로 낸다
  │
  └─ return 2 if 하나라도 말했으면 else 0
```

**어느 저장소를 여나는 편집 «경로» 가 정한다**(2026-09-16 · `DD-RM-55`) —
경로에서 올라가 `documents/Project_Task.md` 를 가진 첫 조상이 루트이고, 못 찾으면 건너뛴다.
`H8`·`H9`·`H11` 이 같은 규칙을 쓴다.

**같은 함수인데 문턱이 독립이다** — `H7` · `H13` 은 문서만 고친 턴에도 돌아야 한다.
폴더의 첫 문서는 문서 작업이라 `H3` 의 문턱을 **영영 안 넘기 때문**이다.

**세 범위가 한 화면에 있다**

| 판정 | 보는 범위 | 왜 |
|---|---|---|
| `H3` 발화 | **이 턴** | 방금 무엇을 고쳤나 |
| 앞 문서화 한 줄 | **세션 전체** | 계획이 어딘가엔 있었나 |
| `H7` | **세션 전체** | 환기는 앞 턴에 왔을 수 있다 |
| `H13` | **세션 전체** | 작업 단위를 연 턴과 `doc-work` 를 부른 턴이 다를 수 있다 |
| `H8` | **이 턴의 편집 + 저장소 현재 상태** | 트리거는 편집이고, 판정은 «지금 파일» 을 다시 읽는다 |

#### `mode_end()` — `H4`

```text
mode_end(g, today=None)
  ├─ 셋 다 0 이면 침묵                     아무것도 안 고친 세션
  ├─ 편집 요약 한 줄 출력
  ├─ handoff 를 «새로» 썼으면 → 규격 확인만 하고 끝      handoff_is_new() · 파일명 날짜
  ├─ «기존» 것을 갱신했으면  → 갈래 둘 + 승격 상기       (2026-08-14 · 체계 §2.4 v8.47)
  └─ «두 열» 을 나란히 제시
        [쓴다]    미완료 · 막힌 지점 · 미커밋 · 맥락 없이는 못 이어감
        [안 쓴다] 다음 할 일이 Project_Task 에 · 완결 · 상태 깨끗
```

**두 열을 함께 내는 것이 규격이다.** 왼쪽만 옮겨 적었더니
*"미완료가 남았으니 무조건 써야 한다"* 로 읽혔고, 미완료는 거의 늘 남는다.

**`H4` 는 `exit 2` 를 쓰지 않는다** — `SessionEnd` 에서는 **이어서 할 턴이 없다.**

---

### 4.7 깊이 보기 — `doc_check_notice.py` 와 `check_docs.run_one()`

**편집마다 도는 유일한 장치다.** 그래서 «빠르게 · 조용하게 · 틀려도 안전하게» 가 설계 축이다.

#### 호출 순서

```text
main()                                            PostToolUse 마다
  ├─ tool_name 이 WATCHED_TOOLS 인가              Write·Edit·MultiEdit·NotebookEdit
  │     아니면 exit 0
  ├─ tool_input.file_path 를 꺼낸다               없으면 exit 0
  ├─ 고친 파일 위로 표지가 없으면               exit 0 (DD-RM-68)
  ├─ 확장자가 .md 이고 실재하는가                  아니면 exit 0
  ├─ find_root(target)                           문서 루트를 거슬러 찾는다
  │     감시 트리(documents · skills) 밖이면 None → exit 0
  ├─ bind_root_languages(root)                   그 루트의 표시 언어 · 문서 언어를 묶는다(2026-12-10)
  │     ← 안 묶으면 구조 낱말이 import 때의 한국어로 남아 영어 문서 루트에 거짓 지적
  ├─ is_new 판정 = is_tracked(...) is False
  │                and not already_touched(...)   ← 두 조건의 «곱»이다
  ├─ check_docs.run_one(root, target, th, is_new) ← 문서 단위 검사만
  ├─ closing 판정 = is_closing(target) and not closing_said(...)   ← 마감 환기(2026-08-13 · 억제는 2026-10-27)
  ├─ is_new 면 new_doc_notice(...) 를 먼저 낸다
  ├─ closing 이면 closing_notice(...) 를 낸다
  └─ 셋 중 하나라도 있으면 exit 2 (stderr)        전부 없으면 exit 0
```

#### 마감 환기 — 종료 절차를 그 자리에서 상기시킨다

| 항목 | 값 |
|---|---|
| 트리거 | `walkthrough.md` 작성 · frontmatter `status: closed` |
| **제외** | **완료 등재** — `검사 D5` 가 사후 대조하고, 등재는 마감의 **마지막** 조각이다 |
| 억제 | `already_touched()` **재사용** — 파일당 1회 |
| 말하는 것 | [기계가 못 보는 규칙 **넷**](../../Analysis/doc_work_uncheckable_rules.md)<!--r439762827303--> — 이름만, 전문은 안 베낀다 |

**판정은 편집 «후» 파일을 읽는다** — `tool_input` 은 `Write`·`Edit`·`MultiEdit` 마다 필드가 달라
파싱하지 않는다. `PostToolUse` 시점에는 파일이 이미 디스크에 있다.

**「상기는 앞에서」가 완료 등재를 뺀 근거다.** 실측: 넣으면 발화 **31회**, 빼고 억제하면 약 **10회**.

#### `is_new` 는 두 조건의 곱이다

| 조건 | 무엇을 보나 | 없으면 |
|---|---|---|
| `is_tracked(...) is False` | `git ls-files --error-unmatch` (5초 timeout) | 판정 불가 → 조용히 넘어간다 |
| `not already_touched(...)` | **이 세션에서 두 번째 편집인가** | 커밋 전 파일을 고칠 때마다 되풀이된다 |

**`already_touched()` 가 없으면 환기가 무한히 반복된다.**
`git` 은 *"추적되지 않는다"* 만 알 뿐 *"방금 만들었다"* 를 모르기 때문이다.
그것은 `session_close_notice.edited_paths()` 를 **빌려 쓴다** — 세는 방식을 공유한다.

#### 되먹이는 것은 «일부» 다

```python
FEEDBACK_PREFIX = ("E", "F", "L", "W9", "D70")  # 오류·frontmatter·배치 + 색 원(2026-08-14) + 분류 번호(2026-12-03)
NEW_DOC_EXTRA   = ("W2", "W9")           # 신설 문서면 W2 를 더 본다
```

- 평소에는 `W*` 를 통째로 삼킨다 — 밀도·폭 경고를 편집마다 내면 곧 무시된다
- **신설 문서에는 `W2` 를 더 낸다** — 방금 쓴 줄이라 그 자리에서 3초면 고친다
- 삼킨 것은 *"모아 보려면 `doc-verify`"* 로 안내한다
- **평문 절 참조(`R2`·`D22`)는 «새로 쓴 줄» 에 걸린 것만 낸다**(2026-09-13) — 커밋된 판에 같은 글자의 줄이 없는 줄이다. git 이 모르면 내지 않는다
- **소스를 고치면 `R3`·`D52` 를 같은 판정으로 낸다**(2026-09-14) — 검사 설정의 소스 폴더 안 · 아는 언어만. 문서용 검사는 돌리지 않고, 새로 쓴 줄만 읽는다([DD-RM-53]<!--r840607828503-->). **시험 폴더 파일은 `R3` 만 · 주석 · 문서 문자열만**(2026-09-15)

#### `run_one()` 이 도는 검사 — 열셋

```text
check_fence      코드펜스가 닫혔나            E2
check_tables     표 칸 수 · 고아 행           E1 · W1
check_links      상대 링크 · 앵커 금지         E3
check_ambiguous  모호 폭 문자                 W2
check_frontmatter                            F1~F4 · W3 · L3
check_type_status  type × status            F5   ← 옛 값 집합이 비어 지금은 전부 판정한다
check_zones      최상위 구역(머리글·이력·용어)  W14  ← 래칫
check_placement  type ↔ 폴더                  L1
check_filename_type 파일명 ↔ type           L4   ← walkthrough 는 Works/ 안만
check_upstream   상위 링크 표기               L2   ← 계획서·사슬 문서에 더해 phase 도(v8.160) · 시험 계획 포함 · 시험 결과 제외(v8.264)
check_readability 볼드 밀도 · 폭 · 표 열 수    W5·W6·W7
check_references 지칭어 표지                  R1
check_section_refs 가리키는 절이 있나          R2   ← 평문 절 참조 판독기(SDD §19)
check_body_section_keys 평문 절 참조에 열쇠   D22  ← 같은 판독기 · 2026-09-13 부터 이 묶음에도
check_circle_emphasis 색 원이 줄 머리에        W9
name_finding     이름이 규격에 맞나            W10  ← 영문(전 축) + 꼴(문서 축)
check_section_numbers 문서 안 절 번호 유일성   D32  ← 진입점 «선언» 이 분모 · 맨 바깥 짝 폴더로 묶는다(2026-11-26)
check_declaration_mismatch 이행표 ↔ implements   D33  ← sdd 만 · 두 방향
check_exclusion_row        「제외」 행의 규격      D34  ← moc 만 · 있을 때만 돈다
check_multi_anchor         한 줄에 닻이 여럿인가   D36  ← 접히지 않은 통과 상태
_external_index            밖 참조가 두 층에서 풀리나 D37  ← 규격 사전 + 캐시
_sibling_numbers           형제 루트에서 풀리나   D37·R3 ← 같은 작업 트리 · 그 실행의 루트 목록(v8.250)
```

**여기 없는 것이 이 층을 이해하는 핵심이다.**
`W4`·`W8`·`W11`·**`W15`**·`R3`·`R4`·`D1`~`D6`·`D8`·`D9` 는 **저장소 단위**라 이 경로에서 **돌지 않는다.**
**`R3`·`R4` 는 소스를 함께 읽어야 판정된다** — 문서 하나로는 답이 안 나온다.
다만 **소스를 고칠 때는** `H2` 의 소스 갈래가 그 파일의 새로 쓴 줄에 `R3`·`D52` 를 돌린다(2026-09-14) — `run_one()` 과는 다른 길이다.
`Project_Task.md` 를 고쳐도 그 양식 검사(`W8`)는 **편집 순간에 뜨지 않는다.**

**`L4` 만 폴더 조건을 갖는다** — 계획서·진척 계열 이름은 어디서든 보지만
`walkthrough.md` 는 **`Works/` 안에서만** 본다. `Implementation/` 아래는 `L1` 이
그 폴더의 값만 허용해 **두 검사가 서로 반대를 요구하기 때문**이다([system_internals §9]<!--r328813998982-->).

**`W10` 만 예외처럼 보인다** — 저장소를 훑지만 판정은 파일 하나로 끝나므로 여기 있다.
**«저장소를 훑는 것»과 «저장소 단위인 것»은 다르다** — 가르는 기준은 «대조가 필요한가» 다.

#### 신설 환기와 `H7` 의 결합

```text
new_doc_notice(rel, target)
  ├─ 공통 3줄            표지 [H2:new_doc] + «새 문서다 · 배치와 양식» 문장(사전) + doc-place 지목
  ├─ is_new_dir(target) ?
  │     참  → "🔴 [H2:new_dir] …"          ← 이 «표지» 를 H7 이 뒤에 읽는다
  │     거짓 → "(제자리면 그대로 두면 된다)"
  └─ 아래에 run_one 결과를 이어 붙인다
```

**`doc-verify` 지목은 뺐다**(2026-08-08) — 45세션 실측에서 **40발화 / 0호출**이었다.
양식은 이 hook 자신이 이미 검사해 되먹이므로 **중복이었고**, 소음이 옆의 `doc-place` 까지 묻었다.

#### 이 장치가 못 보는 것

| 사각지대 | 왜 |
|---|---|
| **Bash 로 고친 파일** | 도구가 «명령 문자열» 만 준다 — 해석하면 판정이 되어 요구 SR-28[SR-28]<!--r760533883870--> 을 넘는다 |
| 저장소 단위 결함 | 일부러 뺐다 — 편집마다 남의 문서 결함이 뜨면 곧 무시된다 |
| `.md` 가 아닌 파일 | 코드·설정은 `H3` 가 «턴 끝»에서 본다 |

---

## 변경이력

이 파일은 변경이력을 갖지 않는다 — [개발자용 안내](../system_internals.md)<!--r471284716543--> 의 변경이력이 갖는다.

## 용어 요약표

이 파일의 용어는 [개발자용 안내](../system_internals.md)<!--r471284716543--> 의 용어 요약표가 받는다.
