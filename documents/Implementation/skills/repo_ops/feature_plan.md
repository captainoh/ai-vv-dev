---
type: feature_plan
updated: 2026-10-30
status: draft
tag: t181589982462
source:
  - documents/SDD/030_SDD_skills.md
  - skills/subtree-absorb/SKILL.md
  - skills/wiki-compile/SKILL.md
  - skills/wiki-consult/SKILL.md
---

# 저장소 운용 스킬 묶음 — 계획

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **상위** | [스킬묶음](../../../SDD/030_SDD_skills/010_scope.md)<!--r794295322084--> 「저장소 운용」 |
| **대상** | `subtree-absorb` · `wiki-compile` · `wiki-consult` — **git·위키 운용** |
| **진척** | [feature_task.md](feature_task.md)<!--r684575233783--> |
| **작성자** | Claude (Opus 5, 1M context) |

> [!NOTE]
> **이 폴더는 «앞으로» 를 담는다.** 2026-07-29 에 무엇을 왜 만들었는지는
> [`Works/skillization`](../../../Works/skillization/work_plan.md)<!--r196404732546--> 이 **박제로** 갖는다.
> **소급해 옮기지 않는다**([체계 §6.4]<!--r612884306329-->).

---

## 1. 왜 이 셋이 한 묶음인가

**설계가 이미 정했다** — [스킬묶음](../../../SDD/030_SDD_skills/010_scope.md)<!--r794295322084-->.
*"묶음이 `Implementation/skills/<묶음>/` 의 단위다. 스킬 하나마다 폴더를 만들지 않는다."*

| 스킬 | 무엇을 하나 |
|---|---|
| `subtree-absorb` | 저장소를 하위 module 로 **흡수·되돌리기**(push-back) |
| `wiki-compile` | `Dev_Wiki` 상위 층(Pass B) 유지 |
| `wiki-consult` | 그 아카이브를 **읽기 전용**으로 조회 |

**셋 다 「이 저장소 밖의 저장소」를 다룬다.** 문서 절차 묶음과 `boundary` 가 다르다.

### 1.1 현재 구조 — 🔴 엔진이 이 저장소에 없다

```text
skills/
├─ subtree-absorb/SKILL.md          git 명령만 쓴다 — 엔진 없음
├─ wiki-compile/SKILL.md            + references/pass-prompts.md
└─ wiki-consult/SKILL.md            + references/consult-recipes.md
```

| 스킬 | 엔진 | 어디 |
|---|---|---|
| `subtree-absorb` | 없다 — `git subtree` 를 쓴다 | — |
| `wiki-*` | `restore_wiki.py` · `sync_wiki.py` 등 | 🔴 **`Dev_Wiki` 저장소** |

**이 묶음만 남의 저장소 도구를 부른다.**
[엔진자리](../../../SDD/030_SDD_skills/010_scope.md)<!--r316439777549--> 가 정한 두 자리
(저장소 `scripts/` · skill 안 `scripts/`) **어느 쪽도 아니다.**

- 결과: **이 저장소만으로 검증할 수 없다** — `Dev_Wiki` 가 있어야 한다.
- 결과 2: 그 도구가 바뀌어도 **변경 계약도 신선도도 안 알린다.**
- 조건: Pass A 가 2026-07-27 에 **동결**돼 지금은 값이 작다. 되살리면 다시 본다.

## 2. 왜 지금 여는가

**고친 기록이 어디에도 남지 않았다.**

| 이미 있던 자리 | 담는 것 | 왜 부족한가 |
|---|---|---|
| `Works/skillization` | **만든 경위**(박제) | 그 뒤 변경을 못 담는다 |
| `skill_layer_design` | **층 구조** | 개별 변경은 설계가 아니다 |
| `completed_000_early` | 완료 한 줄 | 무엇을 왜 고쳤는지 없다 |

**실측(2026-08-09)**: `subtree-absorb` 를 최근 100커밋에서 **4회** 고쳤는데
**그중 어느 것도 계획서·진척서에 남지 않았다.**

> **`pandoc-slide-optimizer` 는 1회인데 Feature 가 있다.**
> 기준은 **빈도가 아니라 「계속 사는가」**다([체계 §2.1]<!--r675127520621--> 조건 1).

## 3. 채택 조건 — 셋 다 충족한다

**도구형이 `Implementation/` 을 가지려면 조건이 셋이다**([체계 §2.1]<!--r675127520621--> · v7.19).

| # | 조건 | 확인 |
|:-:|---|---|
| 1 | 대상이 **계속 사는가** | 🟢 `subtree-absorb` 최종 **2026-08-05** |
| 2 | **`SDD` 짝**이 있는가 | 🟢 [스킬묶음]<!--r794295322084--> |
| 3 | **실재하는가** | 🟢 skill 셋 실물 |

**위키 Pass A 는 2026-07-27 동결됐으나 skill 은 살아 있다** —
`wiki-compile` 은 상위 층(Pass B)을 계속 맡고, 동결을 되돌릴 때의 절차도 갖는다.

## 4. 이 묶음 밖

| 무엇 | 어디로 |
|---|---|
| `doc-*` 네 스킬 | [`doc_procedure`](../doc_procedure/feature_plan.md)<!--r682138365086--> |
| `change-contract` | **다른 저장소에도 설치된다** — `boundary` 가 다르다 |
| `pilot-hello` | **제품이 아니다**(배포 검증용) — 폴더를 만들지 않는다 |

## 5. 앞으로 — 사건 구동

**계획된 Phase 는 없다.** 셋을 고칠 일이 생길 때 `Work_Task.md` 에 더한다.
**앞으로 할 일을 지어내 적지 않는다.**

**2026-08-14 — 셋의 표기를 정리했다**(`W9`·`W2` · 기호 정의 한 줄). 내용은 그대로다.
경위는 [`Works/skills_axis_cleanup`](../../../Works/skills_axis_cleanup/walkthrough.md)<!--r417737377135--> 이 갖는다.

---

## 변경이력

- **2026-10-30 (2차)** — [Phase 10](feature_task/phase_10.md)<!--r470077834223--> 을 닫았다 — triangle_game 도구가 설계 «검증할 자리» 여덟 행을 통과했다 · 짓는 걸음에 커미터와 «메시지는 바이트 그대로» 를 더했다.

- **2026-10-30** — [Phase 10](feature_task/phase_10.md)<!--r470077834223--> 을 열고 고쳤다 — `subtree-absorb` 함정 11 의 원인 · 대응을 2026-10-30 측정에 맞췄다(둘 이상 품으면 split 을 부르지 않는다 · 판 `v8.272`). 닫기는 triangle_game 도구 검증 결과를 받은 뒤다. 조율형 Phase B 다 — 경위: [subtree_split_skip 계획서](../../../Works/subtree_split_skip/work_plan.md)<!--r972323426475-->

- **2026-09-26 (소급)** — **계획서가 가리키지 않던 Phase 4건을 보충한다**(`Q-280`) — 그 Phase 들이 변경 때 이 목록에 오지 않았다.
  **Phase 는 세우지 않았다** — 기록 보충이다. 날짜는 각 Phase 제목의 것이고, 제목에 없으면 그 파일이 처음 커밋된 날이다. 경위: [`phase_plan_link`](../../../Works/phase_plan_link/work_plan.md)<!--r751056622628-->
  - [Phase 1](feature_task/phase_01.md)<!--r734298775074--> — 자리를 열었다 (2026-08-09)
  - [Phase 2](feature_task/phase_02.md)<!--r788023521099--> — 현재 구조와 엔진 경계를 적었다 (2026-08-14)
  - [Phase 5](feature_task/phase_05.md)<!--r176945522566--> — 사라진 경위 문서 지목을 걷었다 (2026-09-09)
  - [Phase 9](feature_task/phase_09.md)<!--r159161906746--> — `subtree-absorb` 에 **함정 11** 을 실었다 (2026-09-17)

- **2026-09-14 (2차)** — [Phase 8](feature_task/phase_08.md)<!--r732559679133--> — `subtree-absorb` «재사용 도구» 목록에 `-Action Rejoin` · Pull `-Message` 를 실었다. 도구를 고친 뒤 관련 문서 검토에서 찾았다.

- **2026-09-14** — [Phase 7](feature_task/phase_07.md)<!--r141449996884--> — **단독 저장소도 작업처로 보고, 담긴 갈림과 멈춘 기준점을 가르게 했다.** `subtree-absorb` 함정 5 를 «금지» 에서 «보내기 전에 당겨 와야 한다» 로 · **함정 10 신설** · §0.2 표 한 행.
  함정 5 가 운용 흐름과 반대로 말하고 있었다. 앞 문서화는 조율형 [`roundtrip_contained_divergence`](../../../Works/roundtrip_contained_divergence/work_plan.md)<!--r350054920577--> 가 갖는다.

- **2026-09-12** — [Phase 6](feature_task/phase_06.md)<!--r165603394120--> — **왕복 앞에서 «왜 판이 다른지» 를 가르게 했다.** `subtree-absorb` §0 표 한 행 · **§0.2 신설**.
  이 skill 이 규격버전을 **한 번도 언급하지 않았다**(실측 0회) — 막히면 우회하게 되는 자리였다.

- **2026-09-05** — **`subtree-absorb` 에 함정 9「합류에서 절 닻이 갈린다」를 넣었다**.
  `OC-0017` 의 4~9단계는 **git 충돌 화면에서 사람이 하는 편집**이라 생성기 차례로 덮이지 않는다 —
  앞뒤(닻 심기·접기 · subtree Pull/Push)만 절차에 실려 있었다.
  함께 「함정 8건」이 세 자리(description · §0 표 · §3 제목)에서 낡아 셋 다 고쳤다.
  경위: [`subtree_anchor_conflict`](../../../Works/subtree_anchor_conflict/walkthrough.md)<!--r999895436484-->

- **2026-08-29 (2차)** — **`version:` 이 빠졌다** — 이 묶음만의 판단이 아니라 **전 skill 16개**에 걸친
  규격 회수다([ADR-0024](../../../Decisions/0024_retire_skill_version_field.md)<!--r759469513600-->).
  배포 신선도는 이제 `test_integration` 이 **해시로** 잰다 — 사람이 올리는 값에 안 기댄다.

- **2026-08-29** — **`subtree-absorb` 에 「언제 부르나」를 넣었다** — 규격 이행([Phase 4](feature_task/phase_04.md)<!--r705800297323-->).
  기존 §0 을 **§0.1 로 내렸다** — 뒤를 밀면 함정 8건을 번호로 가리키던 곳이 죽는다.

- **2026-08-28** — **`change-contract` 에 SSOT 배너를 넣었다**(`Q-80` · 343차).
  그 skill 은 **「규칙 작성법」을 가르치는 문서**인데 스키마 정본은
  `SDD/020_SDD_rule_monitoring/040_relation.md` §4.1(`DD-RM-05`)이다 — 가리키는 줄이 머리에 없었다.
  설계 [`SDD_skills`](../../../SDD/030_SDD_skills.md)<!--r455557823047--> §1.1 이
  *「소급하지 않는다」* 를 **«소급한다»** 로 뒤집었고, 이 Feature 가 그 유일한 대상이었다.
  경위: [`skill_spec_retrofit`](../../../Works/skill_spec_retrofit/walkthrough.md)<!--r537623677388-->

- **2026-08-17** — **`subtree-absorb` 를 `module형` 으로**(체계 `v8.70` · [Phase 03](feature_task/phase_03.md)<!--r333441121145-->).
  이 skill 을 부르는 순간이 **module 이 태어나는 순간**이라, 옛 이름을 두면 실물이 계속 그 이름으로 태어난다.

- **2026-08-09** — 최초 작성. **고친 기록을 담을 자리가 없다**는 진단으로 열었다.

## 용어 요약표

| 용어 | 쉬운 설명 |
|------|-----------|
| 묶음 | 함께 바뀌는 스킬의 단위. `Implementation/skills/` 아래 한 칸 |
| push-back | 흡수한 하위 디렉토리를 **원래 저장소로 되돌려 보내는** 것 |
| Pass A / Pass B | 프로젝트별 위키 노트(동결) / **프로젝트 횡단 비교**(유지) |
| 사건 구동 | 미리 Phase 를 짜지 않고 **일이 생길 때** 더하는 방식 |
