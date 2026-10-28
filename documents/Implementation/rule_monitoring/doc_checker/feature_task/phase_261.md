---
type: phase
updated: 2026-10-28
status: closed
tag: t711317015429
---

## Phase 261 — `검사 W11` · `W15` 가 symlink 아래 루트에서 죽지 않는다 (2026-10-28)

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **상위** | [계획서](../feature_plan.md)<!--r923254708673--> |
| **조율** | [public_release 진척](../../../../Works/public_release/work_task.md)<!--r917204758454--> «차례 19» 의 6 — Mac 회차 |
| **변경 대상** | `scripts/check_docs.py` 의 `W11`(진행 중인데 끝났다) · `W15`(진행 중인데 오래됐다) · 시험 `test_check_docs` 하나 |
| **상태** | **닫았다**(2026-10-28) — Mac 재측정은 «조율» 의 진척이 갖는다 |

---

### 무엇이 틀렸나 (2026-10-28 · Mac 회차 M3)

Mac 에서 전체 시험 12건이 `ValueError`(상대경로를 못 만든다)로 죽었다 — `W11` · `W15` 의 시험이다.
두 검사는 `Project_Task` 의 링크 대상을 `resolve()` 하고, `load()` 는 풀지 않은 루트로 상대경로를 만든다.
macOS 의 임시 폴더 `/var` 는 `/private/var` 의 symlink 라 둘의 기준이 갈렸다.
**시험만의 일이 아니다** — 작업공간이 symlink 아래에 있으면 실사용에서도 검사기가 죽는다(추정 · 같은 꼴).

### 무엇을 바꿨나

- [x] 두 자리에서 `resolve()` 대신 `os.path.normpath` — 링크의 `..` 만 접고 symlink 는 풀지 않아 루트와 같은 기준이 된다.
  `resolve()` 를 쓴 다른 자리는 중복 셈(같은 파일을 두 번 세지 않기)이라 `load()` 와 엮이지 않는다 — 고치지 않았다.
- [x] 시험 하나 — 루트를 디렉터리 링크(Windows junction · POSIX symlink)로 거쳐 들어가도 `W11` 이 운다. Windows 에서도 재현된다(`resolve()` 가 junction 을 푼다).

### 판

판을 올리지 않는다 — 검사가 새로 울지 않는다. 죽던 자리에서 원래 내야 할 것을 낸다.

> **이 문서가 쓰는 기호**: 체크 칸 `[x]` 는 **끝남**
