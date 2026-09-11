---
type: phase
updated: 2026-08-09
status: closed
tag: t977878774189
---

## Phase 13 — 다중 문서 루트 검사 ✅ (2026-08-01) · SR-32[SR-32]<!--r561898453301-->

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **진입점** | [`feature_task`](../feature_task.md)<!--r344324237103--> — Phase 색인은 그쪽이 갖는다 |
| **성격** | **박제** — 2026-08-09 의 사실이다 |

> **사용자 지적에서 출발했다** — *"`SyRS` → `Works` 로 바로 이어졌는데
> 중간에 `System_Design` 이 없는 것이 적절한가. `SyRS` → `System_Design` → `Implementation` 이어야 하지 않나."*

- [x] **배치 오판을 바로잡았다** — `Works/multi_doc_root/` 로 만들었다가 이 폴더로 편입
  - 원인: 체계 v7.19 도구형 단서의 **「그 대상」을 좁게** 잡았다.
    「다중 루트 지원」으로 보면 `Works/`, **「검사기·감시 층」으로 보면 `Implementation/`**
  - 증거는 이 폴더에 있다 — 6단계 검사 4종 · 10단계 변경 계약처럼 **검사기를 계속 키워 왔다**
  - 사슬도 끊겨 있었다: 상위를 [SR-32]<!--r561898453301--> 로 직접 걸어 **`rule_monitoring_design` 을 건너뛰었다**
- [x] **계획을 계획서로 옮겼다** — 판단 **8~12** · §5 영향 4행 · **§6.2 9단계**
- [x] **발견 방식을 실측으로 확인** — `triangle_game` 에서 두 축이 정확히 작동
  - `find -type d -name documents` → 루트 **3개**(`documents`·`backend/documents`·`hosting/documents`)
  - `git log --grep=git-subtree-dir` → prefix **2개**(`backend`·`hosting`)
- [x] **`check_docs.py --all-roots` 구현** — `find_doc_roots` · `subtree_prefixes` · `report_roots`
  - **루트마다 «그 루트를 root 로» 돌린다** — 상대 링크와 `.doccheck.json` 이 그 저장소 기준이어야 한다
  - **`quotepath` 함정에 걸렸다** — git 이 한글 경로를 `"..."` 로 인용해
    `"backend` 같은 조각이 나왔다. `-z` + `core.quotepath=false` 로 해소
  - **`subprocess` import 를 빠뜨려 첫 실행이 죽었다** — 이 파일은 그때까지 git 을 안 썼다
- [x] `rule_monitoring_design` **§2·§2.1 수정 + §2.2 신설** — *"한 저장소"* → *"문서 루트 전수"*
- [x] `doc-verify` SKILL 에 `--all-roots` + **「찾았다고 고치지는 않는다」** 경고
- [x] **[체계 §2.2]<!--r730113140384--> 「검사·수정 범위」 신설**(v7.21) — *"검사는 넓게, 수정은 좁게"*
- [x] **검증 6종 통과** — 아래 「관찰 기록」

**착수 계기는 실수다** — v7.20 적용에서 `triangle_game` 의 subtree 문서 **89개를 안 봤다.**
대상이 0건이라 사고는 없었지만 **그것은 운이지 검사가 맞았던 것이 아니다.**
