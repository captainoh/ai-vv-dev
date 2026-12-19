---
type: changelog_entry
updated: 2026-12-19
status: reviewed
tag: t470848423327
---

# 2026-12-19 · v8.358 — 한 번 되짚은 뒤에 연 폴더도 `hook H7` 이 되짚고, 표면 검토 상태 파일을 무시 규칙에 넣는다

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **대상** | `hook H7`(`session_close_notice.py`) · skill `doc-seed` 5 절 · 안내 `adopt_in_new_workspace.md` 4-2 · `public_export.md` · 한국어 문구 둘 — 규격 본문은 고치지 않았다 |
| **색인** | [CHANGELOG](../CHANGELOG.md)<!--r562333878984--> |
| **성격** | **박제** — 그때의 사실이다 |
| **경위** | [Mac 회차(2026-12-19) 지적 넷 고침](../../Works/mac_round_20261219_fixes/work_plan.md)<!--r684088327100--> · `hooks` [Phase 179](../../Implementation/rule_monitoring/hooks/feature_task/phase_179.md)<!--r684112738964--> · `doc_procedure` [Phase 324](../../Implementation/skills/doc_procedure/feature_task/phase_324.md)<!--r851534976496--> · `public_export` [Phase 20](../../Implementation/deploy/public_export/feature_task/phase_20.md)<!--r850830560880--> · 설계 [H7이행되짚기]<!--r499634772542--> |

## 왜 올리나

[판올림판정]<!--r822839541044--> 의 첫 갈래가 «예» 다 — 따르는 저장소에서 `hook H7` 이 전에 조용하던 자리에서 새로 운다.
표면 검토를 둔 저장소는 무시 규칙 한 줄을 실제로 더해야 한다.

## 무엇이 바뀌었나

- `hook H7` 이 한 번 되짚으면 그 앞의 `doc-place` 호출과 그 말에 답한 첫 호출을 더 세지 않는다.
  종전에는 그 호출이 남아, 뒤에 연 폴더가 절차를 밟지 않아도 조용했다.
- `hook H7` 이 문구를 인용한 줄과 요청 사본 줄을 자기 출력으로 읽지 않는다.
- 새로 채택하는 project 의 무시 규칙에 `documents/.surface_state.json` 이 함께 든다.
- 공개본 내보내기의 출력 자리 안내에 «작업공간» 의 뜻과 배치 보기가 들었다 · 거부 문장의 한국어를 고쳤다.

## 따르는 쪽이 할 일

- `.surface_check.json` 을 둔 저장소만 — `.gitignore` 에 `documents/.surface_state.json` 한 줄을 더한다.
  이미 추적 중이면 같은 커밋에서 `git rm --cached documents/.surface_state.json` 으로 뺀다 — 파일은 남는다.
- `hook H7` 이 새로 울면 그 폴더의 배치 절차(`doc-place`)를 밟는다 — 고칠 문서는 없다.

## 용어 요약표

| 용어 | 쉬운 설명 |
|---|---|
| `hook H7` | 폴더의 첫 문서를 두고 배치 절차를 안 부르면 턴 끝에 되짚는 알림 |
| 무시 규칙 | `.gitignore` 에 적어 git 이 추적하지 않게 하는 줄 |
| 상태 파일 | 표면 검토가 어디까지 읽었는지 검사기가 적어 두는 파일 |
