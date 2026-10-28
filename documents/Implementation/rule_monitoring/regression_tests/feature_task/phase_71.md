---
type: phase
updated: 2026-10-28
status: closed
tag: t900073010774
---

## Phase 71 — 시험 둘을 macOS · Python 3.9 에 맞춘다 (2026-10-28)

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **상위** | [계획서](../feature_plan.md)<!--r395295832341--> |
| **조율** | [public_release 진척](../../../../Works/public_release/work_task.md)<!--r917204758454--> «차례 19» 의 6 — Mac 회차 |
| **변경 대상** | 시험 `test_hook_link_state` · `test_e3_outside_root` |
| **상태** | **닫았다**(2026-10-28) — Mac 재측정은 «조율» 의 진척이 갖는다 |

---

### 무엇이 틀렸나 (2026-10-28 · Mac 회차 M3 · M7)

| 시험 | 증상 | 원인 |
|---|---|---|
| `test_hook_link_state` 셋 | macOS 에서 실패 | Windows junction 을 전제했다 — POSIX 의 디렉터리 링크는 symlink 라 `is_symlink()` 가 참이고, 정리의 `rmdir` 가 `NotADirectoryError` 다 |
| `test_e3_outside_root` | macOS 기본 Python 3.9 에서 «수집» 단계 오류 — 시험 묶음 전체가 멈췄다 | `list[str] \| None` 를 `from __future__ import annotations` 없이 썼다 — 실행 중 평가는 3.10 부터다 |

### 무엇을 바꿨나

- [x] 링크를 떼는 함수를 플랫폼으로 가른다(junction 은 `rmdir` · symlink 는 `unlink`). «`is_symlink()` 가 거짓» 단정은 Windows 에서만 건다 — POSIX 에서는 참이지만 여전히 `exists()` · `is_dir()` 로는 못 가른다.
- [x] `from __future__ import annotations` 한 줄. 같은 꼴을 저장소 전체에서 셌다 — `scripts` · `hooks` · `tests` · `install` 의 `.py` 가운데 그 import 없이 `X | None` 을 쓰는 곳은 이 파일 하나였다.

### 판

판을 올리지 않는다 — 시험만 바뀌었다.

> **이 문서가 쓰는 기호**: 체크 칸 `[x]` 는 **끝남**
