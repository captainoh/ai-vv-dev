---
type: work_task
updated: 2026-08-03
status: closed
tag: t830326461694
source:
  - documents/Works/staleness_dedup/work_plan.md
---

# 신선도 검사기 공유 전환 — 진척

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **계획** | [work_plan.md](work_plan.md)<!--r716535836411--> |
| **입도** | 단계와 관찰. **왜 그렇게 했나는 [walkthrough](walkthrough.md)<!--r628951341828-->** 가 갖는다 |

> **이 문서가 쓰는 기호**([체계 §1.2]<!--r786734686802-->):
> 🔴 **가장 자주 틀리는 곳** · 🟢 **되고 있음·통과** · ⬜ **아직 안 한 것**

---

## 단계

- [x] **(1) 앞 문서화** — 계획서 작성 (2026-08-03)
- [x] **(2) 호출부 전환** — `CLAUDE.md` **7곳** · `Guide/workflow.md` **1곳**
- [x] **(3) 삭제** — `git rm md_to_video/scripts/check_doc_staleness.py`
- [x] 🟢 **(4) 검증** — 삭제 전후 결과 **완전히 동일**(`OK 64 · STALE 6 · UNTRACKED 7`)
- [x] **(5) 뒤 문서화** — `SDD` §4.2 「복사」 → **「해소됐다」** · 이 절 · [walkthrough](walkthrough.md)<!--r628951341828--> · `Project_Task`
- [x] 🟢 **완료 (2026-08-03)**

---

## 관찰 기록

> 각 단계의 관찰을 여기에 **누적**한다. 기존 줄은 고치지 않는다.

- **2026-08-03** **`metrics.md` 재생성이 막혔다 — 내 작업 탓이 아니다.**
  `tests/test_change_contract.py` 가 `ModuleNotFoundError` 로 **수집 단계에서 중단**한다.
  **2026-07-31 `check_change_contract.py` 공유 전환의 잔재**이며, 그 테스트는
  **로컬 사본을 import 하고 원본과 바이트 비교**하던 «동기화 검사» 다.
  → 판단·교훈은 [walkthrough §2.1](walkthrough.md)<!--r628951341828--> §2.1. **그 정리는 `md_to_video` 의 별도 작업.**

- **2026-08-03** **남은 로컬 호출 grep 0건**(박제 3곳·변경이력 제외).
  **「총 N곳 고쳤다」로 적지 않는다**(`doc-work` §3) — 위 grep 이 재실행 가능한 근거다.

---

## 📖 용어 요약표 ([WP-17]<!--r615032407641-->)

| 용어 | 쉬운 설명 |
|------|-----------|
| 공유 도구 | 저장소마다 복사하지 않고 한 곳의 것을 경로로 부르는 스크립트 |
| 호출부 | 그 스크립트를 부르는 문서·설정의 자리 |
