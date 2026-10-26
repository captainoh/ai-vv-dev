---
type: runbook
updated: 2026-10-26
status: closed
tag: t151183207529
---

# 세션 재개 — `ai_agent_skills` 공개본 만들기(public_release) 차례 15 부터

<!--tag:head_table-->
| 항목 | 값 |
|---|---|
| 브랜치 | `main` — 원격과 같다(이 문서를 커밋 · push 한 뒤) |
| 미커밋 · 미푸시 | 0 · 0 |
| 막힌 지점 | 없음 — 차례 15(비밀 등급 판 올림)부터 바로 간다 |
| 넘긴 세션 | 2026-10-26 · 차례 14(Phase F) 를 `76707386` 으로 커밋 · push 하고 넘겼다 |

## 1. 재개 명령

1. 진척을 연다 — [public_release 진척](../../Works/public_release/work_task.md)<!--r917204758454--> 의 머리글 표가 **현재 단계 · 다음 작업** 을 갖는다.
   결정 21 개와 차례 1 ~ 22 는 [public_release 계획서](../../Works/public_release/work_plan.md)<!--r213213563302--> 가 갖는다.
2. 차례 15 는 **판 올림** 이다 — `doc-edition` skill 의 «A. 내는 쪽» 여덟 걸음을 밟는다. 지금 판은 `v8.261`(`.doccheck.json`), 다음은 `v8.262` 다.
3. 고친 뒤 생성기 차례와 검사:

```bash
python -X utf8 scripts/gen_tags.py --root . --plant-anchors
python -X utf8 scripts/gen_work_task_index.py --root .
python -X utf8 scripts/gen_changelog_index.py --root .
python -X utf8 scripts/gen_migration_table.py --root .      # 판 올림 때만
python -X utf8 scripts/gen_completed_index.py --root .
python -X utf8 scripts/gen_tags.py --root . --convert-links
python -X utf8 scripts/gen_tags.py --root . --sync-refs
python -X utf8 scripts/gen_traceability.py --root .
python -X utf8 scripts/gen_tags.py --root .
pwsh -NoProfile -File install/sync_all.ps1
python -X utf8 scripts/check_all.py --root .
```

## 2. 이 세션에서 바뀐 «환경»

- **비밀 등급 폴더가 도구에 들어왔다**(`76707386`) — 새 모듈 `scripts/doc_scope.py` 를 지나 `documents/secret/<등급>/` 아래는 검사 · 생성기 · 신선도 기준선 · 표면 검토가 안 본다.
  설계는 [비밀 등급 설계](../../SDD/020_SDD_rule_monitoring/230_secret_grades.md)<!--r426489581873--> · [DD-TT-13]<!--r131723856081-->(Tag 도구) 가 갖는다.
- **새 검사 셋** — `D57` · `D58`(오류) · `D59`(경고). 규격 표(`051_checks.md`)에 행은 있으나 **판 표기가 없다** — 차례 15 에서 `이 문서 v8.262` 를 붙인다.
- **새 문서 종류 `secret_policy`** — `secret/policy.md` 한 자리에만 선다(`검사 L4` 가 자리로 잠근다). 정책 문서 자체는 차례 16 에서 만든다.
- **`gen_tags` 가림의 옛 결함을 고쳤다** — 같은 줄에 다른 편집이 있으면 인접 `fixed` · `no_check` 링크가 공백으로 써지던 것. 비밀 참조도 같은 가림을 지난다.
- **결정 21 — 부록 A(체계 `990`)는 공개하지 않는다**(사용자 결정). 차례 16 에서 사업 문서 셋과 함께 `level_2` 로 옮긴다.
- **사이트 저장소(`cloudflare_proj`)와 조율 중** — 그쪽 세션이 공개 사본의 역할 나누기를 알려 왔고 답했다. 그쪽 예정 `Q-5` 가 받았다.
  - **사용자 판단이 남았다** — 결정 3(작업 기록을 공개 사본에 넣는다)이 사이트 요구 `SR-0301`(작업 기록은 내부 정보)과 부딪힌다.
    사이트 게재 목록만 고치면 이쪽은 그대로다. 작업 기록을 아예 내보내지 않기로 하면 결정 3 을 고친다 — **차례 17(내보내기 도구) 전에** 정한다.

## 3. 함정 — 이 세션에서 실제로 걸린 것

- **`python -` 를 쓰지 않는다** — 빈 heredoc 이 grep 앞에 붙어 출력 파일이 242MB 까지 불었다.
  끊고(TaskStop) 출력 파일을 지웠다. 여러 줄은 Write 로 `.py` 를 지어 돌린다.
- **`check_all` 의 남은 지적은 이미 판정한 것이다** — 쫓지 않는다.
  - 변경 계약 ⚠ 넷(용어 정본 · 규격 짝 · 판 판정 둘) — 차례 15 가 답한다.
  - `D25` +1 — `DD-TM-07` · `DD-TM-08` 을 받는 구현이 없다. 설계 커밋(`4cdb76f5`)부터 있었고 Phase E(차례 17)가 받는다.
- **소스 주석의 숨은 열쇠는 사전 별명 그대로 쓴다** — `r524222906977` 은 `SDD_RM §23.2` 가 아니라 `DD-RM-62` 다. 다르게 적으면 별명 어긋남이 된다.
- **차례 16 에서 부록 A 를 옮기면 가리키는 문서 아홉의 경로를 손으로 고친다** — 비밀 폴더로 간 뒤에는 `--sync-refs` 가 비밀 참조를 맞추지 않는다(설계대로다).
- **폭 상한(`검사 W6`)은 파일의 40% 다** — 한 줄을 고쳐 넘으면 의미 단위로 쪼갠다. IDE 의 `MD013`(80칸) 경고는 이 저장소 규칙이 아니다.
- **Git** — 검사 결과를 읽은 «다음 호출» 에서 커밋한다 · push 전에 `fetch` · 사슬 문서(`OCD` · `SyRS` · `SDD`)가 든 변경은 사람 검토 뒤 커밋한다.

## 4. 다음에 할 것 — 프로젝트가 갖는다

예정은 [`Project_Task.md`](../../Project_Task.md)<!--r589388193006--> 가 정본이다.
«진행 중» 의 공개본 줄이 [public_release 진척](../../Works/public_release/work_task.md)<!--r917204758454--> 을 가리킨다. 여기 옮겨 적지 않는다.

## 5. 이 파일을 닫는 법

- 조건: 다음 세션이 이 파일을 읽고 위의 «바뀐 환경» 과 «함정» 두 절을 넘겨받으면 닫는다 — 남은 일(차례 15 ~ 22)은 이미 진척이 갖는다.
- 닫기 전에 **미완 항목을 `Project_Task.md` 로 올린다**([체계 §2.4]<!--r531007037728-->) — 이번에는 «진행 중» 줄이 이미 그것이다.
- 닫을 때 **`done/2026-10-26_public-release-step15.md` 로 개명해 옮긴다** — 활성 이름이 고정이라 그대로 옮기면 다음 것과 부딪힌다.

## 용어 요약표

| 용어 | 쉬운 설명 |
|---|---|
| 판 올림 | 문서 체계의 판 번호를 올리는 절차 — 변경로그 · 설정 · 본문 판 표기 · 이행표 |
| 비밀 등급 폴더 | `documents/secret/<등급>/` — 공개 사본에서 빠지는 문서의 자리 |
| 비밀 참조 | 공개 문서에서 비밀 폴더를 가리키는 링크 — 공개 사본에서는 대상이 의도적으로 없다 |
| 가림 | 도구가 손대지 않게 줄의 한 구간을 같은 길이의 공백으로 덮어 두는 것 |
| 결정 21 | 부록 A 를 공개하지 않는다는 사용자 결정 |
