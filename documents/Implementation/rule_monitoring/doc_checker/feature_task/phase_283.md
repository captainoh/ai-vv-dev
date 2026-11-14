---
type: phase
updated: 2026-11-14
status: closed
tag: t838440161251
---

## Phase 283 — 장치 설정 물려받기 · `검사 D66` · 회귀 시험의 실행 환경 (2026-11-14)

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **상위** | [계획서](../feature_plan.md)<!--r923254708673--> · 앞 Phase [282](phase_282.md)<!--r529426810359--> · 경위: 조율형 Phase B — 묶음 [`W15` 계획서](../../../../Works/repo_env_config_w15/work_plan.md)<!--r767846227329--> 조율표 |
| **대기열** | `Q-425` · `Q-427` |
| **이행** | 감시 설계 [DD-RM-77]<!--r170893669089--> · [DD-RM-78]<!--r116480448600--> |
| **변경 대상** | 새 모듈 `scripts/device_config.py` · `hooks/surface_check_notice.py`(`load_config`) · `scripts/check_surface.py`(`reviewer_config`) · `scripts/check_docs.py`(`검사 D35` 물려받기 · 새 `D66` · 코드 등재 · 판 거름 · 열쇠 목록 · `--print-config`) · `scripts/check_all.py`(13단계 `test_python`) · 새 시험 `tests/test_device_config.py` · `tests/test_surface_hook.py` 한 개 · 규격 검사 목록 행 · skill `doc-verify` §3<!--r210846598718--> · `Guide/system_internals.md` 코드 표 |
| **상태** | 닫았다(2026-11-14) — 완료 706차 · 판 `v8.297` |
| **작성자** | Claude (Opus 5.5) · 작업자 AI 세션 `aas_worker_20261113_7` |

### 조정 기록

조정 기록은 묶음의 [진척](../../../../Works/repo_env_config_w15/work_task.md)<!--r800116501284--> 이 갖는다.

### 1. 무엇을 했나

- **찾는 함수 하나** — `scripts/device_config.py` 의 `find` · `containing_root` · `both`. 그 루트에 장치 설정이 없으면 위로 올라가 `documents/` 를 가진 첫 폴더에서 찾고, `.git` 을 가진 폴더(git 최상위)를 넘지 않는다 · git 밖이면 물려받지 않는다.
  hook `load_config` · 표면 검사기 `reviewer_config` · `검사 D35` 가 이 함수를 쓴다(hook 은 `scripts/` 를 가져오기 경로에 넣는다 — `doc_check_notice` 선례).
- **`D35`** — 장치 설정은 물려받은 것도 «있음» 으로 센다.
- **`D66`**(저장소 단위 · 경고) — module 루트와 품은 저장소에 장치 설정이 둘 다 있고 JSON 값이 다르면 한 건 · 경고 기준선의 «늘었나» 에 세지 않는다(`count_warnings`) · 등재(`UNIVERSAL_CODES` · `CODE_ORDER` · `CODE_DESC` · 판 거름 `v8.297` · 규격 검사 목록 · `doc-verify` §3<!--r210846598718--> · Guide 코드 표).
- **13단계** — `check_all.test_python` 이 `.doccheck.json` 의 `test_python` 명령으로 실행 파일을 한 번 풀고, 조각은 그 실행 파일로 띄운다. 없으면 `sys.executable` · 꼴이 틀리거나 풀지 못하면 «건너뜀» 과 그 이유를 낸다(실패로 세지 않는다).
- **열쇠 목록** — `config_keys()` 에 `test_python` · `--print-config` 가 값과 출처를 낸다.

### 2. 시험

- `tests/test_device_config.py` 열여섯 — 물려받기(품은 쪽 · 자기 것 우선 · git 최상위에서 멈춤 · git 밖) · `D35` 의 물려받은 «있음» · `D66`(다름 · 꼴만 다른 같은 값 · 한쪽만 · 기준선 밖 · 판 거름) · `test_python`(열쇠 없음 · 풀림 · 못 풂은 건너뜀 · 꼴 틀림 · 열쇠 목록).
- `tests/test_surface_hook.py` 의 «설정이 없으면 `cmd` 가 없다» 를 저장소 밖 빈 자리로 옮겼다 — 저장소 안 빈 자리는 이제 품은 저장소의 설정을 물려받는다(설계대로의 바뀜).

### 3. 잰 값(2026-11-14 · 이 날의 사실)

- **실제 conda 환경으로 13단계** — 시험용 파일 아홉(잠자는 시험 여덟 · `numpy` · `fastapi` 가져오기 하나)에 `test_python: ["conda", "run", "-n", "mdvideo311", "--no-capture-output", "python"]` → 실행 파일 `…\envs\mdvideo311\python.exe` 로 풀림 · 조각 여덟 · 42 통과.
  설계의 «알려진 한계»(활성화가 넣던 실행 경로가 빠진다)는 이 측정의 `numpy`(DLL 을 쓰는 패키지)에서 드러나지 않았다 — 한계는 그대로 둔다(다른 패키지는 재지 않았다).

## 변경이력

- **2026-11-14 (닫음)** — 닫았다 — 묶음 `W15` 마감 · 완료 706차 · 판 `v8.297`.
- **2026-11-14** — 열었다 · 구현(묶음 `W15` 구현 층).
