---
type: log
updated: 2026-07-31
status: draft
---

# 진척 — 문서 규칙 준수 감시(hook·subagent)

| 항목 | 내용 |
|------|------|
| **현재 단계** | **Phase 5 완료**(트랙 B 착수) → 트랙 A 1단계·트랙 B 6단계 대기 |
| **다음 작업** | 트랙 B 6단계 — `check_docs.py` 에 가독성 지표 3종 추가 후 **전 문서 측정**. 임계값은 그다음에 정한다 |
| **차단 요소** | 없음. 다만 **사용자가 시점을 지시**한다 |

> **세부는 [계획서](implementation_plan.md)가 갖는다.** 여기는 무엇을 언제 했는지만 누적한다.

## Phase 0 — 계획 등록 ✅ (2026-07-31)

- [x] 규모 판정 — **「대」**(도입 4단계 · 단계 사이 관찰 기간)
- [x] 위치 판정 — `Works/doc_rule_monitoring/`(비기능 작업)
- [x] 상위 링크 판정 — **없음**. `SyRS` 에 대응 요구 부재, `skillization` 과 같은 개발 절차 작업
- [x] 계획서 작성 · `Project_Task.md` 「진행 중」 등록
- [x] 착수 전 실측 확보 — 문서 59개 · 오류 0건 · W2 28건 · **hook 0개**

## Phase 1 — H1(`SessionStart`) ⬜

- [ ] `/hooks` 로 plugin hook 스키마 실물 확인 (V5 대응)
- [ ] `hooks/` 신설 + `SessionStart` 스크립트
- [ ] V1 — 새 세션 첫 턴에 목록이 **context 에 보이는가**
- [ ] V2 — `session_handoff/` 없는 곳에서 조용히 통과하는가
- [ ] V3 — `/reload-plugins` 만으로 반영되는가(`sync_all.ps1` 불필요 확인)
- [ ] 1~2주 관찰 — 오작동·소음 기록

## Phase 2 — H2(`PostToolUse`) ⬜

- [ ] 변경 파일 단건 검사 연결 (🔴 `--strict` 금지 — V5)
- [ ] 관찰 기간 중 오탐 건수 실측 (V4 통과 기준: 0건)

## Phase 3 — `doc-auditor` subagent ⬜

- [ ] 🔴 **선행**: C 범주 위반을 손으로 세어 본다 (V6) — **0에 가까우면 이 Phase 를 취소한다**
- [ ] 규칙 카드 작성 (절 번호만 · 규칙 문장 금지)
- [ ] `agents/doc-auditor.md` + `doc-work` §2 연결

## Phase 4 — H3·H4 ⬜

- [ ] 알림형으로만 추가
- [ ] 오탐 유형 기록 → 유지 여부 판단

## Phase 5 — 커스텀 output style 배치 ✅ (2026-07-31) · 트랙 B

- [x] 목적함수 재정의 — 토큰이 아니라 **가독성**(사용자 지적)
- [x] 가독성 실측 — 볼드 10줄당 6.5~10.7 · 폭초과 14~17% · 5열 표 다수
- [x] 측정 박제 → [answer_format_readability](../../Analysis/answer_format_readability.md)
- [x] `profiles/claude/output-styles/readable-explanatory.md` 신설 (SoT)
- [x] `bootstrap_profile.ps1` **4단계 → 5단계** 확장. `-Validate` 에 실물 존재 확인 추가
- [x] `settings.local.patch.json` → `outputStyle: "Readable Explanatory"`
- [x] 배포·멱등·검증 통과 (2회차 「이미 최신」 · `-Validate` 통과 · 권한 39건 보존)
- [x] SDD §13.2·§3 트리 반영

## Phase 6 — 가독성 지표와 검사 R1 을 검사기에 ⬜ · 트랙 B

- [ ] `check_docs.py` 에 가독성 지표 3종 추가 (볼드 밀도 · 폭 초과 · 표 열 수)
- [ ] `check_docs.py` 에 **검사 R1**(표지 없는 지칭어) 추가 — 작업 원칙 `[29]`
  - [ ] 자기 절 참조 판정 — 그 번호가 **같은 파일의 제목으로 있으면** 자기 참조
  - [ ] 박제 문서·코드 블록·단일 계열 표 열 제외
- [ ] 🔴 **전 문서 측정 먼저.** 임계값은 분포를 보고 정한다 — 지금 근거는 표본 4건뿐이다
- [ ] 구현과 **동시에** 체계 §4.6 검사 표 + `doc-work`·`doc-verify` 두 skill 의 표에 R1 등재
- [ ] 작업 원칙 `[28]` 을 「검사 통과」 한 줄로 축소 (대책 4단의 4번)
- [ ] `Stop` hook 으로 답변 자체를 검사할 수 있는지 확인

## 관찰 기록

> 각 Phase 의 관찰 결과를 여기에 **누적**한다. 기존 줄은 고치지 않는다.

- **2026-07-31** — 착수 전 기준선. 이 작업의 출발점이 된 사건은 **같은 날 세션 시작 시 체계 §1.4 (1) 미발동**이며,
  경위는 [계획서 §1.1](implementation_plan.md) 에 있다.

---

## 📖 용어 요약표 (`[17]`)

| 용어 | 쉬운 설명 |
|------|-----------|
| Phase | 이 작업을 나눈 단계. 계획서 §6 의 도입 순서와 1:1 로 대응한다 |
| 기준선(baseline) | 바꾸기 **전에** 잡아 두는 값. 나중에 무엇이 달라졌는지 비교할 근거가 된다 |
| C 범주 | 판단이 필요해 기계가 못 잡는 규칙 위반(계획서 §1) |
| 오탐(false positive) | 정상인 것을 문제로 잡는 것 |
| 누적형 | 새 항목만 더하고 **기존 줄은 고치지 않는** 수명주기(체계 §5) |
