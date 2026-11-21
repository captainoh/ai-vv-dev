---
name: doc-migrate
description: "Move a project that already has documents onto the documentation_system spec, in an order that avoids moving documents twice. Use when moving an existing project's documents onto the spec; projects without documents use doc-seed. 문서를 이미 가진 project 를 documentation_system 규격으로 옮긴다. 옮기는 것이 아니라 «다시 쓰는» 일이라 순서가 정해져 있고, 그 순서를 어기면 문서를 두 번 옮기게 된다. project 유형을 먼저 사람에게 물어 채택 범위를 정하고, 파일 이동·frontmatter 정규화·경로 갱신·검증을 밟는다. 실제로 물린 함정(대소문자 개명 · rmdir 의 부분 실패 · 한글 경로의 8진 인용 · 대응표 자리 · 신선도 기준선 순서)을 그 자리에서 알린다. 사용 시점 — 다른 project 에 이 문서 체계를 들일 때, 저장소를 흡수한 뒤 문서를 재배치할 때, '기존 문서를 어떻게 옮기지' 싶을 때. 🔴 문서가 «없는» project 는 대상이 아니다 — 그쪽은 doc-seed 가 맡는다."
---

# doc-migrate — 기존 문서를 체계로 옮긴다

**옮기는 것이 아니라 «다시 쓰는» 일이다.**

> [!IMPORTANT]
> **규칙 전문은 여기 없다.** 정본은 `<ai_agent_skills>/documents/documentation_system/110_adoption.md`<!--r151825951950--> 다.
> **도구 사용법 전문도 여기 없다.** 정본은 `documents/Guide/doc_migration.md`<!--r386066372161--> 다.
> 이 문서는 **그 절차의 실행 순서**이며 서식·명령은 **절 번호로 가리킨다** — 옮겨 적으면 갈라진다(SSOT).
>
> 이 skill 이 푸는 문제는 *"규칙을 모른다"* 가 아니라 **"그 순간에 떠오르지 않는다"** 이다.

> **제3자가 읽고 파악할 수 있게 쓴다**([체계 §5.0]<!--r724535839762-->) —
> 이 문서를 읽는 사람은 그것을 쓰지 않은 사람이다. 몇 달 뒤의 자신도 그렇다.
> **판정 한 줄 — *"이 문서만 읽고 다른 문서를 열지 않아도 할 일이 되나."***

---

## 0. 언제 부르나

| 시점 | 무엇을 하나 |
|---|---|
| 문서를 **가진** project 를 이 체계로 들일 때 | [doc-migrate §1]<!--r659214571794--> 부터 |
| 저장소를 흡수한 뒤 **문서를 재배치**할 때 | 〃 — `subtree-absorb` 다음이다([doc-migrate §6]<!--r336775625986-->) |
| *"기존 문서를 어떻게 옮기지"* 싶을 때 | 〃 |

> **먼저 — 이 장치와 이 작업공간이 섰나.** 안 섰으면 [`doc-adopt`](../doc-adopt/SKILL.md) 가 그 앞을 맡는다.
> 배포기·plugin 등록·규격 저장소 링크가 **이 skill 의 앞에 선다** — 그 차례와 명령 줄이 거기 있다.
> **규격 저장소가 이 작업공간에 없으면 directory link 로 잇는다**([SR-100]<!--r405296724713--> · [ADR-0036](../../documents/Decisions/0036_link_spec_repo_into_workspace.md)<!--r506130074308-->).
> 링크가 없으면 아래 `<ai_agent_skills>` 명령을 부를 길도, 문서가 그 저장소를 가리키는 **상대 링크**도 서지 않는다.
> **«왜» 는 [`adopt_in_new_workspace`](../../documents/Guide/adopt_in_new_workspace.md)<!--r915970382932--> 의 [작업공간clone](../../documents/Guide/adopt_in_new_workspace.md)<!--r279462950301--> 이 갖는다** — 여기 옮겨 적지 않는다.

**부르지 않아도 되는 때** — 그 project 에 `documents/` 가 없다. 그쪽은 [`doc-seed`](../doc-seed/SKILL.md) 다.
**어느 갈래인지 모를 때도 여기가 아니다** — [`doc-adopt`](../doc-adopt/SKILL.md) 가 가른다.

---

## 0.1 대상인가 먼저 가른다

| 그 project 에 | 부를 것 |
|---|---|
| 문서가 **있다**(brownfield) | **이 skill** |
| 문서가 **없다**(greenfield) | [`doc-seed`](../doc-seed/SKILL.md) — [체계 §11.1]<!--r118440139866--> 이 그렇게 가른다 |

**빈 project 에 이 절차를 밟지 않는다** — [체계 §11.2]<!--r978976547801--> 의 2단계(백업 복사)부터 성립하지 않는다.

## 1. 유형을 «사람이» 고른다 [doc-migrate §1]<!--t659214571794-->

**기계가 정하지 않는다.** 유형 판별은 판정이고 판정은 사람의 몫이다(`OCD` §1).

**AI 가 하는 일은 «근거를 모아 제시하는 것»** 이다 — greenfield 와 다른 점이 여기다.
저쪽은 고를 자료가 없어 정의만 보여 주지만, 여기는 **기존 문서가 근거**다.

1. 기존 문서를 훑어 **무엇이 있는지 목록**을 낸다
2. 그 목록으로 [체계 §2.1]<!--r675127520621--> 의 판별 순서를 **실물에 대고 묻는다** —
   *"이 project 의 `MRS` 에 적을 것이 있나"* 에 답할 자료가 이미 있다
3. 유형 셋과 각각의 **채택 범위**를 함께 보인다
4. 사람이 고른다

**채택 범위 표를 여기 옮겨 적지 않는다** — 도구형·제품형은 [체계 §2.1]<!--r675127520621-->, module형은 [체계 §2.3]<!--r639647583761--> 이 갖는다.

## 2. 순서 — 어기면 두 번 옮긴다

[체계 §11.1]<!--r118440139866--> 이 정한 넷을 그대로 밟는다. **(3)이 (4)보다 먼저인 이유**가 이 skill 이 환기할 것이다 —
흡수 전에 재작성하면 흡수 후 **다시 재배치**하게 된다.

절차 표는 [체계 §11.2]<!--r978976547801--> 가, 도구 사용법은 `Guide/doc_migration.md` 가 갖는다.

**줄끝은 옮기기 «전» 에 고정한다**(2026-09-14 · `Q-250`) — 늦으면 옮기는 동안 돌리는 검사를 `검사 E5` 오류가 가린다.
**재정규화는 단독 커밋**이다 — 파일 이동과 섞으면 git 이 개명을 추적하지 못한다.

```powershell
Set-Content -Path <project>/.gitattributes -Value "* text=auto eol=lf"
git -C <project> add --renormalize .
git -C <project> commit -m "Docs: normalize line endings to LF"
```

**나머지 설정·Tag·판은 옮긴 «뒤» 다**([doc-migrate §5]<!--r402748365405-->) — 규칙 파일은 `documents/` 에 놓이고, 닻과 열쇠는 문서가 제자리에 선 뒤라야 맞는다.

## 3. 🔴 그 순간에 안 떠오르는 함정 — 여섯

**지어낸 것이 아니다.** Guide 가 실측으로 갖고 있고, 여기는 **언제 물리는지**만 적는다.

| 함정 | 언제 물리나 | 정본 |
|---|---|---|
| 대소문자만 바뀌는 개명 | `Task.md` → `task.md` 같은 이름 정리 | Guide §3-1 |
| `rmdir` 가 첫 실패에서 안 멈춘다 | 옛 폴더를 지울 때 | Guide §3-2 |
| 개명과 대규모 내용 변경을 한 커밋에 | 「한 번에 끝내자」 싶을 때 | Guide §3-3 |
| 한글 경로를 git 이 8진으로 인용한다 | 옮긴 파일을 세거나 `git log` 로 되짚을 때 | Guide §3-3 |
| 대응표를 저장소 «안» 에 둔다 | 경로 갱신을 시작할 때 | Guide §5-1 |
| 신선도 기준선의 **순서** | 마지막 검증에서 | Guide §6 |

**마지막 둘이 가장 늦게 물리고 가장 비싸다** — 대응표가 저장소 안에 있으면 그 자신이 갱신 대상이 되고,
기준선을 순서 틀리게 찍으면 **거짓 신선**이 된다.

## 4. 재분류는 «내용» 이 정한다

**폴더 이름이나 옛 파일명이 아니라 그 문서가 답하는 질문**이 새 자리를 정한다([체계 §11.3]<!--r162479871438-->).

→ **`doc-place` 를 부른다.** 여기서 반복하지 않는다.

## 5. 마친 뒤 [doc-migrate §5]<!--t402748365405-->

1. 외부 참조를 갱신한다 — `README.md`·`CLAUDE.md`·wiki `source:`([체계 §11.2]<!--r978976547801--> 5단계)
2. `documents_backup/` 을 **지운다** — 남기면 *"어느 쪽이 정본인가"* 가 된다. git 이력에 있다
3. **규칙 파일 · Tag · 규격버전 · 표면 검토를 둔다**(2026-09-14 · `Q-250`) — 옮기는 것만으로는 안 선다.
   **migrate 는 seed 도구를 안 돌리므로** seed 가 심는 규칙 파일도 여기서 복사한다.

   ```powershell
   Copy-Item <ai_agent_skills>/skills/change-contract/templates/change_contract.yaml <project>/documents/change_contract.yaml
   python <ai_agent_skills>/scripts/gen_tags.py --root <project> --plant-anchors
   python <ai_agent_skills>/scripts/gen_tags.py --root <project> --convert-links   # «사람 판단» 줄을 읽는다(알림 이름 gen_tags.convert_ask)
   python <ai_agent_skills>/scripts/gen_tags.py --root <project> --sync-refs
   python <ai_agent_skills>/scripts/gen_tags.py --root <project>
   python <ai_agent_skills>/scripts/edition_step.py --root <project> --done <현재 규격버전>
   ```

   - **옮긴 문서에 추적 ID 가 있으면** `Tag.md` 사람 칸을 채운다 — 「문서명」에 그 ID · auto 는 「수동」([doc-work §1.7]<!--r155400701074-->)
   - **표면 검토 설정**은 [doc-seed §4]<!--r212442170744--> 3번 그대로다 — 장치별이라 git 에서 뺀다
   - **규격버전 걸음은 [`doc-edition`](../doc-edition/SKILL.md) 이 짝이다** — 첫 값은 `--next` 로 못 만들고
     문서 루트가 여럿이면 **루트마다** 밟는다. 함정 여섯이 거기 있다
   - **`.doccheck.json` 의 «사실» 열쇠 셋을 여기서 본다**(brownfield 가 더 크게 문다) —
     `src_dirs`·`ref_marks`·`section_marks` 다. 옮겨 온 문서에 식별자가 많을수록
     `검사 R4`·`R1` 이 **오탐을 무더기로** 낸다. 목록과 까닭은 [doc-seed §4.1]<!--r737479398039--> 이 갖는다

   ```powershell
   python <ai_agent_skills>/scripts/check_docs.py --root <project> --print-config   # 지금 값과 출처
   ```
   - **목록과 «왜»** 는 [`adopt_in_new_workspace`](../../documents/Guide/adopt_in_new_workspace.md)<!--r915970382932--> 의 [저장소설정](../../documents/Guide/adopt_in_new_workspace.md)<!--r515235086224--> 이 갖는다
   - 안 두면 `검사 D35` 가 알린다 — `check_all --quiet` 요약 **끝 줄**이다. 그때는 이미 옮기기가 끝나 있다
4. `check_all.py` 를 돌린다 — 읽는 법은 `doc-verify` 가 갖는다
5. **작업 기록은 `doc-work` 가 맡는다** — 이 skill 은 옮기는 절차만 갖는다
6. **이 저장소에서 꾸러미를 켤지 사람에게 묻는다**([DD-SK-11]<!--r341076145645-->) — `install/enable_repo_plugin.ps1 -Repo <저장소> -DryRun` 으로 미리 보이고, 사람이 허락하면 `-DryRun` 없이 돌린다. 안 켜면 그 저장소 폴더로 연 세션에 skill 과 검사가 없다

## 6. `subtree-absorb` 와 가르는 선 [doc-migrate §6]<!--t336775625986-->

| skill | 무엇을 하나 |
|---|---|
| `subtree-absorb` | **저장소**를 흡수하고 되돌려 보낸다 |
| **이 skill** | **문서**를 새 규격으로 다시 쓴다 |

**둘 다 필요하면 흡수가 먼저다** — [체계 §11.1]<!--r118440139866--> 의 (3)이 (4)보다 앞선다.

## 용어 요약표

| 용어 | 쉬운 설명 |
|---|---|
| brownfield | **기존 문서가 있는** project. 옮기고 다시 쓰는 일이다 |
| greenfield | 아무것도 없는 새 project. `seed_docs.py` 가 맡는다 |
| 재작성 | 단순 이동이 아니라 **새 규격에 맞춰 다시 쓰는** 것([체계 §11.3]<!--r162479871438-->) |
| 대응표 | 옛 경로 → 새 경로 표. **저장소 밖**에 둔다 |
| 거짓 신선 | 문서를 읽지 않고 기준선만 찍어 검사를 통과시키는 것 |
