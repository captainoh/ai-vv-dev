---
type: work_plan
updated: 2026-08-18
status: closed
tag: t598669239247
source:
  - documents/SDD/sub/020_SDD_rule_monitoring.md
  - documents/documentation_system/README.md
  - scripts/check_docs.py
  - skills/doc-work/SKILL.md
  - skills/doc-verify/SKILL.md
  - skills/change-contract/SKILL.md
  - documents/Reference/claude_structure.md
---

# 규칙 준수를 기계가 감시하게 한다 — 계획

| 항목 | 내용 |
|------|------|
| **상위** | [`SDD` 감시 층](../../SDD/sub/020_SDD_rule_monitoring.md)<!--r141733652089--> — 그 위는 설계가 가리킨다([체계 §4.9]<!--r333758366061--> 상향 단일) |
| **진척** | [work_task.md](work_task.md)<!--r158006561814--> · 결과는 [walkthrough](walkthrough.md)<!--r958695121968--> |
| **작성자** | Claude (Opus 5, 1M context) |

> **이 문서는 2026-08-18 에 옮겨 왔다.** 원래 자리는 `Implementation/rule_monitoring/feature_plan.md`
> 였고, 그것은 **Feature 분할 때 위층에 남은 잔재**였다([조사](../../Analysis/unit_layer_necessity.md)<!--r672624951866-->).
> **본문은 옮겨 온 원문이다** — 절 번호만 짝 문서 §3.7 양식에 맞췄다.
> 경위: [Unit 층 해체](../rule_monitoring_unit_dissolution/work_plan.md)<!--r199106827126--> Phase C

---

## 1. 배경 · 목적

| 항목 | 내용 |
|------|------|
| **목적** | 규칙을 AI CLI 가 실제로 지키는지 **기계가 관찰**하게 한다 |
| **동기** | 검사기는 **결과물의 상태**만 본다. *"그때 그 절차를 밟았는가"* 와 *"그 판단이 맞는가"* 는 **아무도 보지 않는다** |
| **트랙 B 근거** | [answer_format_readability](../../Analysis/answer_format_readability.md)<!--r480605756650--> — 2026-07-31 측정(박제) |

**배경 · 설계 판단의 정본은 여기 없다.** 착수 시점(2026-07-31)의 진단은 2026-08-06(체계 `v8.22`)에 갈라 옮겼다.

| 무엇 | 어디 |
|---|---|
| **그때의 진단과 판단**(범주 구분 · 대안 12건) | [ADR-0007](../../Decisions/0007_rule_monitoring_kickoff.md)<!--r878035809022--> |
| **지금 어떤 구조인가** | [`SDD` 감시 층](../../SDD/sub/020_SDD_rule_monitoring.md)<!--r141733652089--> §1·§2 |
| **지금 무엇을 하지 않는가** | [`SDD` 감시 층](../../SDD/sub/020_SDD_rule_monitoring.md)<!--r141733652089--> §6 |

### 1.1 이 계획서의 출처

**2026-07-31 세션의 분석 답변**을 옮긴 것이다. 사용자가 *"documentation_system/README.md 의 규칙을
Claude CLI 가 잘 준수하는지 subagent 와 hook 으로 감시하는 방안"* 을 분석하도록 요청했고,
그 답변을 계획서로 등록했다.

**분석 시점에 확인한 사실**(2026-07-31 스냅샷 — 작업 원칙 [WP-21]<!--r476959438020-->, 이후 갱신하지 않는다)

| 항목 | 값 |
|---|---|
| `ai_agent_skills/documents` 문서 수 | 59개 |
| `check_docs.py` 오류(E) | 0건 |
| `check_docs.py` 경고 `W2` | 28건 (전부 `Reference/` 3파일) |
| 작업공간 내 hook 개수 | **0개** |

## 2. 범위

Claude Code hook **7개**(plugin 배포 · `H1`~`H5`·`H7`·`H8` · `H6` 폐기) + **검사기 3종** + **출력 형식 지표**.

| 조정 | 내용 |
|---|---|
| `H6` 폐기 | 2026-08-04 — [SR-33]<!--r875951831942--> 을 `H3` 발화에 흡수했다([`SDD` 감시 층](../../SDD/sub/020_SDD_rule_monitoring.md)<!--r141733652089--> §3.3) |
| 감사 subagent 취소 | C 범주 위반 실측 **0건** |
| 회귀 시험 추가 | 2026-08-04 — 착수 때는 없던 항목이다. **감시하는 기계가 감시받지 않는다**가 드러나 넓혔다 |

### 2.1 도입 순서 — [체계 §4.5.5]<!--r569348331303--> 를 따른다

```text
1단계  H1(SessionStart)만 건다            가장 싸고, 실제로 샌 규칙이며, 아무것도 막지 않는다
         ↓  1~2주 — 오작동·소음 관찰
2단계  H2(PostToolUse, 비-strict)          오류 등급만 되먹인다. 오탐률을 실측한다
         ↓  오탐 0 확인
3단계  doc-auditor + 규칙 카드             doc-work §2 안에서만 부른다
         ↓  감사 결과가 실제 결함을 잡는지 확인
4단계  H3·H4 (알림형)                      오탐이 가장 많은 것을 마지막에
         ↓
(보류)  차단형 hook · CI                   지금 결정하지 않는다
```

**트랙 B 는 트랙 A 와 독립으로 돈다.**

```text
5단계  커스텀 output style 배치           완료 (2026-07-31)
         ↓
6단계  check_docs.py 에 검사 4종 추가       가독성 지표 3종 + 검사 R1(지칭어 표지)
        └ 2026-08-06 검사 R2 추가          가리키는 절이 실재하는가 — E3 가 못 보던 자리
         ↓  전 문서 측정 — 임계값을 분포 위에서 정한다
7단계  작업 원칙 [28] 을 «검사 통과» 한 줄로 축소   대책 4단의 4번
         ↓
8단계  Stop hook 으로 답변 자체 검사 가능성 확인
```

**옛 §6.2~§6.7 은 Feature 계획서로 옮겼다 (2026-08-06).**

| 옛 절 | 무엇 | 지금 자리 |
|---|---|---|
| §6.2 | 다중 문서 루트 · 검사 `R1` | [`doc_checker/`](../../Implementation/rule_monitoring/doc_checker/feature_plan.md)<!--r923254708673--> §6.2 |
| §6.3 | hook `H5` 등재 | [`hooks/`](../../Implementation/rule_monitoring/hooks/feature_plan.md)<!--r281039382772--> §6.3 |
| §6.4 | [SR-34]<!--r548586679669--> 신선도 이식 | [`relation_checkers/`](../../Implementation/rule_monitoring/relation_checkers/feature_plan.md)<!--r391690730822--> §6.4 |
| §6.5 | `source:` 규격 · `MISSING` 12→0 | [`relation_checkers/`](../../Implementation/rule_monitoring/relation_checkers/feature_plan.md)<!--r391690730822--> §6.5 |
| §6.6 | 「거짓 신선」 사다리 3단 | [`relation_checkers/`](../../Implementation/rule_monitoring/relation_checkers/feature_plan.md)<!--r391690730822--> §6.6 |
| §6.7 | `H3` 되먹임 전환 | [`hooks/`](../../Implementation/rule_monitoring/hooks/feature_plan.md)<!--r281039382772--> §6.7 |

> **절 번호를 새로 매기지 않았다** — 외부가 그 번호로 인용한다.
> 각 Feature 계획서 안에서 **`§6.3` 그대로** 쓴다([체계 §3.15]<!--r684398677296--> 가 절을 옮길 때 쓰는 방식).

## 3. 설계 판단 — 정본은 다른 곳이다

착수 시점의 설계(hook 4개 구조 표)는 **요구의 원천이 아니어서** 2026-08-06(`v8.21`)에 지웠다.
`SyRS` §0 원천 표가 드는 것은 이 계획서의 **§1~§3** 이다.

**본문에 과거를 남기지 않는다**([체계 §3.5]<!--r942332757555-->) — 배너를 달아 두면 **«경고» 가 «면허» 가 된다.**
판단이 바뀐 경위(`H6` 폐기 · subagent 취소 · `H3` 되먹임 전환)는
[work_task.md](work_task.md)<!--r158006561814-->과 [`SDD` 감시 층](../../SDD/sub/020_SDD_rule_monitoring.md)<!--r141733652089--> 가 갖는다.

### 3.1 위험 다섯

| # | 위험 | 왜 생기나 | 대응 |
|:-:|---|---|---|
| 1 | **규칙 카드가 네 번째 파생본이 된다** | [체계 §11]<!--r837793185004--> 발췌 · `doc-work` · `doc-verify` 가 이미 서로 다른 부분집합을 갖는다. **v7.17 이 겪은 실패**다 | 카드에 **절 번호만**. 규칙 문장을 베끼지 않는다 |
| 2 | **경보 피로** | [체계 §6]<!--r276227597986--> — *"체계가 자리 잡기 전 도구를 만들면 경보만 쌓인다"* | 알림형만. 건수가 아니라 **«고쳐진 비율»** 을 본다 |
| 3 | **대리 지표 우회** | hook 은 흔적만 본다. `H3` 을 만족시키려 의미 없는 문서 한 줄을 쓸 수 있다 | `H3` 을 차단형으로 만들지 않는다. 내용은 subagent 가 본다 |
| 4 | **CLI 간 준수 격차** | hook 은 **Claude 전용**이다 | 감수하되 명시한다. Codex·Antigravity 는 skill 층에 계속 의존 |
| 5 | **plugin hook 스키마 미검증** | 근거가 [claude_structure](../../Reference/claude_structure.md)<!--r423836016114--> 「Plugin」 절의 **문서 실측**뿐이다 | 1단계에서 `/hooks` 로 **실물 확인**. 안 되면 `settings.local.json` 으로 후퇴 |

## 4. 영향 범위 (연관 코드)

| 대상 | 영향 | 조치 |
|------|------|------|
| `hooks/hooks.json` · `hooks/*.ps1`(신설) | 전량 신설 | plugin 형제 디렉터리에 배치 |
| `.claude-plugin/plugin.json` | hook 등록이 필요한지 확인 | **설치 전 `/hooks` 로 실물 스키마 확인** — 문서 근거만으로 단정하지 않는다 |
| `agents/doc-auditor.md`(신설) | 전량 신설 | 3단계에서 |
| `skills/doc-work/SKILL.md` §2 | 종료 절차에 subagent 호출 한 줄 | 3단계에서 |
| `manifest.yaml` | hook·agent 등록 필요 여부 | [Guide/workflow §5.1](../../Guide/workflow.md)<!--r812776368279--> §5.1 이 정본 |
| `install/sync_all.ps1` | **영향 없음(예상)** | plugin 은 directory 소스 라이브라 install 대상이 아니다 — 1단계에서 실검증 |
| `documents/Reference/claude_structure.md` | hook 실측이 추가되면 갱신 | 4단계 이후 |
| [`SDD` 감시 층](../../SDD/sub/020_SDD_rule_monitoring.md)<!--r141733652089--> **§2·§2.1** | **«변경 대상» 이다** — §2 가 검사기를 *"**한 저장소**의 문서를 전수로 본다"* 로, §2.1 이 보는 단위를 *"저장소 전체"* 로 정의한다. 다중 루트가 들어오면 **둘 다 거짓이 된다** | 9단계에서 **구현과 동시에** 고친다 |
| `skills/doc-verify/SKILL.md` | 절차에 「문서 루트를 전수로 돈다」 한 줄 | 9단계 |
| `documents/Guide/verify.md` · `skills/doc-work/SKILL.md` | 검사 명령이 적혀 있으면 | 9단계에서 확인 |
| **[체계 §1.2]<!--r730113140384-->** | **검사·수정 범위 정책**이 없다 — 판단 10 을 규격으로 올린다 | 9단계 |

## 5. 검증 계획

| # | 항목 | 통과 기준 |
|:-:|------|-----------|
| V1 | `H1` 이 실제로 주입되는가 | 새 세션 첫 턴에 `session_handoff/` 목록이 **context 에 보인다** |
| V2 | `H1` 이 오작동하지 않는가 | `session_handoff/` 가 없는 디렉터리에서 **오류 없이 조용히 통과** |
| V3 | 배포 경로가 맞는가 | `/reload-plugins` 만으로 반영. `install/sync_all.ps1` **불필요** 확인 |
| V4 | `H2` 오탐률 | 2단계 관찰 기간 중 **오탐 0건** |
| V5 | `H2` 가 `--strict` 를 쓰지 않는가 | `검사 W2` 28건이 **작업을 막지 않는다** |
| V6 | subagent 착수 조건 | C 범주 위반 **실측 건수**를 기록. 0이면 3단계 취소 |
| V7 | 문서 무결성 | `python scripts/check_docs.py --root .` 오류 0건 |

> **`V1` 은 «hook 이 실행됐다» 가 아니라 «context 에 보인다» 로 잡는다.**
> 실행돼도 출력이 주입되지 않으면 목적이 달성되지 않는다 —
> 체계 [SR-14]<!--r561515173240--> 가 *"간접층은 실패를 조용히 통과시킨다"* 로 기록한 것과 같은 함정이다.

> **`scripts/check_all.py` 는 이 Unit 이 직접 갖는다 (2026-08-09 명시).**
> 네 검사를 묶는 **진입점**이라 한 Feature 에 속하지 않는다 —
> 각 검사기는 `doc_checker`·`relation_checkers`·`answer_checker` 가 나눠 갖는다.
> **이 줄이 없어 무소속으로 오판할 뻔했다**(예정 32 조사) →
> [`Analysis`](../../Analysis/works_to_feature_mapping.md)<!--r501519728295--> §4.

## 6. 되돌리기

전량 신설이므로 **파일 삭제로 원복**된다.
`hooks/` 디렉터리를 지우고 `/reload-plugins` 하면 이전 상태가 된다.
기존 파일을 고치는 것은 3단계의 `skills/doc-work/SKILL.md` 한 줄뿐이며, 그것도 되돌리기 쉽다.

---

## 변경이력

> **옮겨 오기 전의 이력은 여기 다시 적지 않는다** — 그때의 사실은
> `Implementation/rule_monitoring/feature_plan.md` 로 `git` 에 남아 있다([체계 §3.5]<!--r942332757555-->).

- **2026-08-18** — Unit 축에서 이 자리로 옮겼다. 절 번호를 짝 문서 §3.7 양식에 맞추고
  폐지된 「규모」 행(체계 v7.23)을 뺐다. 상대경로가 한 단계 얕아졌다.
  경위: [Unit 층 해체](../rule_monitoring_unit_dissolution/work_plan.md)<!--r199106827126--> Phase C

---

## 용어 요약표

| 용어 | 쉬운 설명 |
|------|-----------|
| 트랙 A · 트랙 B | 문서 규칙 감시 · 출력 형식 규칙 감시. 서로 독립으로 돈다 |
| 알림형 | 작업을 **막지 않고** 알리기만 하는 등급. 차단형의 반대 |
| 되먹임형 | 결과를 다시 읽혀 **다음 행동을 바꾸게** 하는 등급 |
| C 범주 | 판단이 필요해 기계가 못 잡는 규칙 위반 |
| 경보 피로 | 경보가 잦아 사람이 **무시를 학습**하는 상태 |
