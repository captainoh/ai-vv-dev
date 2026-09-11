---
type: work_task
updated: 2026-08-09
status: closed
tag: t882243522054
---

# 진척 — 치환 도구의 `write_text()` 걷어내기

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **진입점** | [계획서](work_plan.md)<!--r742582110058--> — 근거·판단은 그쪽 |
| **보고서** | [walkthrough](walkthrough.md)<!--r439103977117--> — 결과와 교훈 |

> **이 문서가 쓰는 기호**([체계 §1.2]<!--r786734686802-->): 🟢 **끝남** · 🟡 **진행 중** · ⬜ **아직**

---

## 단계

| # | 무엇 | 상태 |
|:-:|---|:---:|
| 1 | `doc-place` 배치 판정 — `Works/` 확정 | 🟢 |
| 2 | `check_doc_staleness.py:214` 수정 | 🟢 |
| 3 | `normalize_frontmatter.py:419` 수정 | 🟢 |
| 4 | `relink_docs.py:226` 수정 | 🟢 |
| 5 | 구문 검사 — `py_compile` 3파일 | 🟢 |
| 6 | 동작 검증 — `--update` 뒤 기준선이 LF 인가 | 🟢 |
| 7 | 회귀 — 기존 시험 전체 | 🟢 |
| 8 | 회귀 시험 신설 — **붙이기로 판단** | 🟢 |
| 9 | 검사 4종 · `Project_Task` 등재 **88차** | 🟢 |

## 기록

- **2026-08-09 (1단계)** 배치를 `Works/` 로 판정했다.
  셋 중 `check_doc_staleness.py` 만 `relation_checkers` Feature 소속이고
  나머지 둘은 `Implementation/` 에 등재가 없다 — 한 Feature 에 닫히지 않는다.
  근거는 [계획서 §3.](work_plan.md)  <!--tag:no_check,fixed-->

- **2026-08-09 (1단계)** 판정 중에 예정 23 작업이 남긴 **틀린 근거**를 발견했다 —
  *"이 저장소는 도구형이라 `Implementation/` 이 없다"*.
  도구형인 것은 맞으나(`documents/README.md`) `Implementation/` 은 **실재한다**.
  결론(`Works/` 배치)은 옳았고 근거만 틀렸다 → 그 줄을 취소선으로 정정했다.

- **2026-08-09 (2~4단계)** 세 곳을 `write_bytes(...encode("utf-8"))` 로 바꿨다.
  꼴은 이미 고쳐져 있던 `gen_changelog_index.py:129` 에 맞추고 주석도 남겼다.

- **2026-08-09 (6단계)** 동작이 실제로 바뀌었다 — `--update` 전 **CRLF**,
  수정 후 **LF**. 구문 검사로는 안 잡히는 결함이라 이 확인이 유일한 증거다.

- **2026-08-09 (8단계)** 계획서 §5 가 「범위 밖」으로 둔 시험을 **붙였다.**
  근거는 세 번째 재발이라는 것이다. 재는 자리를 **결과에서 원인으로** 바꿔
  `scripts/`·`hooks/` 소스에 `write_text(` 가 없는지 본다 → [walkthrough §2](walkthrough.md)<!--r439103977117--> §2.

- **2026-08-09 (8단계)** 실물 뮤테이션으로 검출력을 확인했다 —
  `scripts/` 에 한 줄짜리 파일을 심자 붉어지고 지우자 초록이 됐다.
  같은 뜻을 코드 안에도 넣었다(`test_detector_catches_planted`).

- **2026-08-09 (8단계)** 등재하면서 `tests/README.md` 표에
  **빠져 있던 `test_changelog_index.py`** 를 함께 채웠다(범위 밖 1건).

- **2026-08-09 (9단계)** 신선도가 `STALE 1`(`Integration_Test.md`)을 냈다.
  **정당한 STALE 이었다** — `tests/` 를 근거로 삼는데 시험이 늘었다.
  되풀이 시험이므로 **[IT-19]<!--r974738402295-->** 로 등재하고(`doc-place` 2단계) 그 뒤에 `--update` 했다.
  검사 4종 통과 · 시험 **184 passed, 1 xfailed**.

- **2026-08-09 (9단계)** `hook H3` 가 발화해 `doc-trace` 세 갈래를 밟았다.
  역인덱스가 **2건**을 냈고 둘 다 **「고칠 것 없음」** 으로 판정했다 —
  `System_Design/rule_monitoring/04_relation.md` 는 *"무엇을 비교하나"* 를 적고
  `Guide/doc_migration.md` 는 *"어떤 순서로 돌리나"* 를 적는다.
  **바꾼 것은 「어떻게 쓰나」라 둘 다 서술이 틀려지지 않는다.**

- **2026-08-09 (9단계)** grep 갈래가 **진짜 빠진 것**을 찾았다 —
  계획서 §3 이 약속한 `relation_checkers` 한 줄 링크를 안 남기고 있었다. 지금 남겼다.
  🔴 **`--update` 를 이미 돌린 뒤였다** — 읽지 않은 채 기준선이 지워질 뻔했다(거짓 신선).
