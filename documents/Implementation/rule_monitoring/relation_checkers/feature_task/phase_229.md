---
type: phase
updated: 2026-10-27
status: closed
tag: t125530521358
---

# Phase 229 — 폴더 근거의 해시가 git 이 무시하는 파일을 세지 않는다 ✅ (2026-10-27)

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **상위** | [계획서](../feature_plan.md)<!--r391690730822--> · 설계 [DD-RM-06]<!--r317732756789--> — SDD_RM §4.2 |
| **조율** | [public_release 진척](../../../../Works/public_release/work_task.md)<!--r917204758454--> «새 clone 어긋남» 의 5 · 짝은 [doc_checker Phase 260](../../doc_checker/feature_task/phase_260.md)<!--r172301595576--> · [gen_tags Phase 53](../../../tag_tool/gen_tags/feature_task/phase_53.md)<!--r337023093334--> |
| **변경 대상** | `scripts/check_doc_staleness.py` — `_dir_files` · `_sha256_of_dir` · `tests/test_doc_staleness.py` |

### 왜

새 clone 에서 근거가 `tests/`(폴더)인 문서 2건이 STALE 이었다.
폴더 해시가 git 밖 시험 캐시 `tests/.pytest_cache/` 까지 세어, 작업 저장소와 새 clone 의 해시가 갈렸다(`__pycache__` 만 뺐다).
그 캐시는 시험을 돌릴 때마다 바뀌기도 한다.

- 사용자 결정(2026-10-27): git 이 무시하는 것은 뺀다 — 이름 하나(`.pytest_cache`)만 더하면 다음 캐시가 또 샌다.
- 폴더 근거 다섯 중 git 밖 파일을 가진 것은 `tests/` 하나였다(`__pycache__` 제외) — 해시가 바뀌는 쌍은 둘이다.

### 할 것

- [x] 시험 먼저 셋 — 무시된 캐시는 해시를 안 바꾼다 · 아직 `git add` 하지 않은 새 파일은 운다(대조군) · 추적 파일의 변경은 운다(대조군).
  고치기 전 첫째만 실패했다.
- [x] `_dir_files` — 셀 파일을 git 에 묻는다(`ls-files -co --exclude-standard`). git 이 없으면 종전대로 폴더를 훑는다. 정렬은 종전과 같아 무시된 파일이 없는 폴더는 해시가 그대로다.
- [x] 설계 `§4` 폴더 해시 행과 한 문단 — 검토 · 승인(2026-10-27 · 표면 검토 지적 0).
- [x] 규격 `source:` 표의 폴더 행(체계 `050`)에 한 줄 · 판 `v8.263`.
