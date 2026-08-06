---
type: log
updated: 2026-08-06
status: draft
---

# 답변 검사기 (check_answer.py) — 진척

| 항목 | 내용 |
|------|------|
| **계획** | [implementation_plan.md](implementation_plan.md) |
| **Unit** | [rule_monitoring](../Work_Task.md) — 관찰 기록과 관리 Phase 는 그쪽이 갖는다 |
| **성격** | 누적 — 기존 줄은 고치지 않는다(`[18]`) |
| **옛 자리** | `Implementation/rule_monitoring/Work_Task.md` 의 **Phase 5, 7, 8** |

> **옛 `Phase NN` 번호를 그대로 둔다** — 외부가 그 번호로 인용한다.
> 새로 매기면 `Project_Task` 등의 참조가 끊긴다(체계 §3.14 가 절을 옮길 때 쓰는 방식).

---

## Phase 5 — 커스텀 output style 배치 ✅ (2026-07-31) · 트랙 B

- [x] 목적함수 재정의 — 토큰이 아니라 **가독성**(사용자 지적)
- [x] 가독성 실측 — 볼드 10줄당 6.5~10.7 · 폭초과 14~17% · 5열 표 다수
- [x] 측정 박제 → [answer_format_readability](../../../Analysis/answer_format_readability.md)
- [x] `profiles/claude/output-styles/readable-explanatory.md` 신설 (SoT)
- [x] `bootstrap_profile.ps1` **4단계 → 5단계** 확장. `-Validate` 에 실물 존재 확인 추가
- [x] `settings.local.patch.json` → `outputStyle: "Readable Explanatory"`
- [x] 배포·멱등·검증 통과 (2회차 「이미 최신」 · `-Validate` 통과 · 권한 39건 보존)
- [x] SDD §13.2·§3 트리 반영

## Phase 7 — 답변 측정기와 원칙 축소 ✅ (2026-07-31) · 트랙 B

- [x] **`Stop` hook 실현 가능성 확인 — 가능하다**
  - 대화 기록(`~/.claude/projects/<slug>/<세션>.jsonl`)에서 답변 텍스트를 꺼낼 수 있다
  - **함정**: 도구 결과도 `type: user` 로 기록된다. 한 세션 `user` 209건 중 **192건이 tool_result** 였다
  - 가르지 않으면 도구를 부를 때마다 턴이 초기화돼 **답변이 통째로 비어 보인다**(실제로 그렇게 났다)
- [x] **`scripts/check_answer.py` 신설** — 답변 가독성 측정기
  - [x] 지표 정의를 `check_docs.py` 에서 **가져다 쓴다**. 두 벌이 되면 갈라진다(체계 §4.3)
  - [x] 입력 3형태 — `--transcript` · stdin JSON(Stop hook) · 경로 없으면 **조용히 통과**
  - [x] 기본은 알림(exit 0), `--strict` 로 차단(exit 2). **차단은 기본값이 아니다**
  - [x] **합성 대화기록으로 검출 검증** — W5·W6·W7·R1 **4/4 탐지**, `--strict` exit 2 확인
        (통과만 보고 끝내면 미검증이다 — 체계 v7.15 의 교훈)
- [x] **작업 원칙 `[28]` 축소** — 강조·폭·표 열의 **수치를 원칙에서 뺐다**
  - 원칙은 *"강조는 희소해야 작동한다"* 는 **방향**만 정하고, 상한은 검사기가 갖는다
  - 근거: 저장소마다 분포가 달라 **원칙에 수치를 박으면 반드시 검사기와 갈라진다**(작업 원칙 `[21]`)
- [x] 출력 스타일 §2 의 수치를 **「지향」으로 명시** — 판정선과 지향점을 가른다
- [x] `doc-verify` skill 에 `check_answer.py` 실행법 등재

## Phase 8 — 남은 것 ⬜ · 트랙 B

- [ ] `Stop` hook 을 실제로 걸지 판단 — **알림형은 출력이 잘 안 보이고, 차단형은 우회를 부른다**
      현재는 **수동 실행 도구로만** 두었다. 사용자가 켜는 것을 전제한다
- [ ] 임계값 조이기 — 문서가 나아지면 `--metrics` 로 다시 재고 래칫 2단계
- [ ] **hook H2 의 사각지대 — `session_handoff/`** (2026-07-31 발견)
  - `doc_check_notice.py` 는 **`documents/` 를 품은 상위 디렉터리**를 프로젝트 루트로 삼는데,
    `session_handoff/` 는 그런 루트가 없어 **`documents/` 밖**으로 판정돼 조용히 빠진다
  - 실측: 이번 세션에 handoff 를 **4회 고쳤으나 hook 이 한 번도 울리지 않았다**.
    규격 밖 `status` 를 넣었어도 그 자리에서는 못 잡는다
  - **Phase 9 에서 `check_docs.py` 에만 `WORKSPACE_DOC_DIR` 을 넣고 hook 에는 넣지 않았다** —
    같은 사각지대를 한쪽만 메운 것이다
  - **지금 고치지 않는 근거**: 루트 탐색 로직 자체를 바꿔야 하고,
    Phase 9 에서 검사 L1 오탐 3건이 실제로 났던 자리다. 관찰과 함께 판단한다
