---
type: phase
updated: 2026-12-19
status: closed
tag: t346393601338
---

## Phase 325 — 심는 차례를 글대로 따라 하면 검사가 통과한다 (2026-12-19)

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **상위** | [계획서](../feature_plan.md)<!--r682138365086--> · 앞 Phase [324](phase_324.md)<!--r851534976496--> · 경위: 조율형 — [공개 앞 고침 둘째 묶음 계획서](../../../../Works/release_round_20261219_fixes/work_plan.md)<!--r169682245822--> |
| **이행** | 설계 변경 없음 — 도구와 규격은 그대로이고 skill 과 안내의 글이 빠뜨린 걸음을 채웠다 |
| **변경 대상** | `skills/doc-seed/SKILL.md` · `skills/doc-adopt/SKILL.md` · `skills/doc-place/SKILL.md` · `skills/doc-language/SKILL.md` · `documents/Guide/adopt_in_new_workspace.md`(2-3 절) · `tests/test_doc_seed_sequence.py`(새 파일) · `tests/README.md` |
| **상태** | 닫았다(2026-12-19 · 작업 단계 마침) — 913차 · 판 `v8.359` |
| **작성자** | Claude (Opus 5.5) · 작업자 AI 세션 `aas-worker-20261219` |

### 조정 기록

조정 기록은 [진척](../../../../Works/release_round_20261219_fixes/work_task.md)<!--r853049771109--> 이 갖는다.

### 1. 무엇을 했나

- **`doc-seed` 5 절에 빠진 걸음 셋을 넣었다** — «미정» 목록 생성 · 뒤에 태어난 생성물의 닻 심기 · 루트 `CLAUDE.md`.
  첫 커밋 전 1단계의 exit 1 은 설계대로라는 한 줄도 두었다.
- **루트 `CLAUDE.md` 를 쓰는 줄에 인코딩을 적었다** — 없으면 Windows PowerShell 5.1 에서 한글이 깨지고 `검사 D65` 도 조용했다.
- **`doc-adopt`** — 두 줄 채택을 `plugins/` 폴더가 아니라 «두 단계 위에 검사기가 있나» 로 가른다.
- **`doc-place`** — 판정 표에 완료 이력 폴더 한 줄을 더했다.
- **`doc-language`** — 한국어가 아니면 아직 꺼져 있는 검사를 표로 알린다.
- **안내서 2-3 절의 명령을 걷었다** — 일부만 옮겨 적은 사본이라 그대로 따라 하면 실패했다. 차례는 `doc-seed` 하나가 갖는다.

### 2. 시험

`tests/test_doc_seed_sequence.py` — skill 글에서 명령을 뽑아 세 유형 × 두 언어의 빈 저장소에 차례로 돌리고, 커밋 뒤 `check_all` 이 0 인지 본다.
옛 글에서 넷 중 셋이 실패했다. 파일을 쓰는 명령은 흉내 내므로, 이 장치에 있는 PowerShell 로 그 줄을 실제로 돌려 UTF-8 인지 따로 잰다(없으면 건너뛴다).

## 변경이력

- **2026-12-19** — 열었다 · 고쳤다 · 닫았다(작업 단계 마침). Claude (Opus 5.5).

## 용어 요약표

| 용어 | 쉬운 설명 |
|---|---|
| 심기(seed) | 문서가 없는 저장소에 문서 체계의 최소한을 만드는 일 |
| 닻 | 다른 문서가 가리킬 수 있게 절이나 파일에 심는 번호 |
| 두 줄 채택 | 규격 저장소를 따로 받지 않고 plugin 설치로만 쓰는 채택 |
