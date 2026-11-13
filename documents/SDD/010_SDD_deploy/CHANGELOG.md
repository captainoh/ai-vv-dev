---
type: changelog
updated: 2026-11-13
status: reviewed
tag: t652601066923
---

# `typed_manifest_design` 변경이력

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **진입점** | [`SDD_deploy`](../010_SDD_deploy.md)<!--r993724034032--> — 설계 본문은 그쪽이 갖는다 |
| **성격** | 이 설계가 «어떻게 바뀌었나». 지금 «어떻게 생겼나» 는 진입점이 갖는다 |

> 새 항목이 위, 기존 항목이 아래에 오도록 쓰고 항목 사이를 빈 줄로 구분한다([WP-12]<!--r778184272634-->·[WP-18]<!--r490051484420-->).
> 표기는 `rev.NN` 으로 잇는다 — 2026-08-08 분리 전까지 진입점 §개정 이력이 갖고 있었다.
> **2026-08-25 부터는 날짜 · 차수 표기다** — 그 사이 진입 파일의 변경이력 절에 쌓였던 15건을 2026-10-29 에 이리로 모았다(글은 그대로 · 날짜순).

---

- **2026-11-13** — **`§13.9` 에 작업 원칙의 git 밖 사본 셋**([SR-199]<!--r672352014415--> · 대기열 `Q-412`) — 작업공간 `CLAUDE.md` · `GEMINI.md` 는 떼어 낸 폴더의 부모에, 원래 폴더의 `AGENTS.md` 는 떼어 낸 폴더 안에 바이트 그대로 · 다르면 새로 쓰고 알린다(위의 git 밖 설정 둘과 달리 사람이 고칠 파일이 아니다) · 원본이 없으면 알리고 실패가 아니다 · 지우는 길은 부모 사본을 남긴다 · «미정» 하나(Antigravity 가 조상 폴더의 `GEMINI.md` 를 싣는지).
  사람이 정한 자리 `0.spec_worktrees` 는 그대로다 — 다른 안(자리를 작업공간 안으로 · 세션 시작 hook 주입 · 떼어 낸 폴더 안 사본 셋)과 장단은 계획서 5 절이 갖는다.
  조정 쪽 결정 · 사람 위임(사람의 말이 아니다) «Q-412 계획 — 물음 1 · 2 · 3 · 5 (가) · 물음 4 는 사람 답 대기». 근거 원문 «aas 위임 — 다시 줌» · 실행 차례는 사람의 말 «A — Q-412 실행 · B — W5 계획»(2026-11-13).
  경위: [Q-412 계획서](../../Works/worktree_principles_loading/work_plan.md)<!--r724457907688-->(Claude Opus 5.5).

- **2026-11-12 (3차)** — **`§13.9` 손질 — 기본 자리 · 작업공간 안 거부 · 밖 캐시 복사 · 지우기 실패 글** — 자리는 사람이 주거나 `<작업공간의 부모>/0.spec_worktrees/<가지 이름>`(유도 · 절대 경로 안 박음) · 원래 폴더 안에 더해 작업공간 안도 거부 · `documents/Tag_external.md` 는 있으면 복사하고 없어도 실패가 아니다(`Q-373`) · 지우기 실패는 git 의 까닭을 그대로 · 폴더만 남으면 따로 알린다(`Q-407`).
  사용자 결정 «worktree 위치 — 권고 꼴 · W1 에 넣음. 단, workapace 이름은 0.spec_worktrees 로 한다.» · 조정 쪽 결정 · 사람 위임 «W1 계획 — ① 권고대로 · ② Q-407 포함 · …» · 경위: [W1 계획서](../../Works/worktree_first_snags/work_plan.md)<!--r843744718730-->(Claude Opus 5.5).

- **2026-11-12 (2차)** — **`§13.9` 의 «한 번 허락» 미정을 닫았다** — 사용자 설정 `permissions.allow` 의 규칙 한 줄이고 사람이 넣는다(사람의 말 «한 번 허락 — (가) 설정 규칙» · 그날 규칙 둘이 들었다). 조정 쪽 결정 · 사람 위임 «Q-404 마감 — … · 7 미정 닫음 …»(Claude Opus 5.5).

- **2026-11-12** — **`§13.9` 신설(`DD-TM-12`) — 규격 저장소의 떼어 낸 작업 폴더를 준비하는 네 번째 실행 경로** — 저장소 밖 자리 · 자기 가지 · git 밖 설정 둘을 바이트까지 복사 · 확인 걸음이 실패로 끝난다 · 미리보기와 멱등 · 그 worktree 하나만 지우는 길(가지는 안 지움) · «미정» 하나(«한 번 허락» 의 꼴) · 가지 이름은 작업자 세션 짧은 이름 꼴을 기본값으로 권한다(조정 쪽 결정 · 사람 위임 «Q-404 SDD — 승인 … · 가지 이름은 작업자 세션 이름 꼴 · …»). helper 가 아니다(`SR-197` · `SR-44` · `SR-45` 를 지키는 수단). 사용자 결정 «worktree 준비 — 스크립트 · Q-404 안에서»(2026-11-12 · 조정자 AI 세션 전달) · 경위: [Q-404 계획서](../../Works/spec_committed_read/work_plan.md)<!--r439236753753-->(Claude Opus 5.5).

- **2026-11-11 (2차)** — **`§13.8` 의 «미정» 을 풀었다 — 켜기는 설정 파일을 직접 고치고 도구 명령을 부르지 않는다** · «Claude Code 가 쓰는 꼴이 아니면 다시 쓰지 않는다» 한 항목을 더했다. 근거는 공식 문서(로컬 경로 marketplace 의 상대 경로 꾸러미는 설치 명령 없이 실린다)이고, 남은 추정은 첫 실제 켜기가 확인한다. 구현 걸음에서 정했다 — 멈춤 «`Q-370` 구현» 에서 함께 본다(조정 쪽 조건 «먼저 공식 문서로 가른다»).

- **2026-11-11** — **`§13.8` 신설(`DD-TM-11`) — 저장소마다 꾸러미를 켜는 세 번째 실행 경로** — 쓰는 자리는 대상 저장소의 로컬 설정 열쇠 하나 · 다른 열쇠는 바이트 그대로 · 표지(`.doccheck.json`)를 가진 git 저장소 루트만 · 꾸러미 출처는 등록된 marketplace · 미리보기와 멱등 · 끄기는 넣은 열쇠를 지운다 · 들이는 안내는 저장소 하나를 먼저 — [SR-192]<!--r578098237985--> · [SR-193]<!--r999064840503--> 를 받는다.
  «미정» 하나 — 도구 명령으로 켤지 파일을 직접 고칠지.
  진입 파일 `implements` 에 `SR-192` · `SR-193`.
  경위: [Q-370 계획서](../../Works/repo_session_plugin_scope/work_plan.md)<!--r956446864673-->

- **2026-11-06 (2차)** — **미정에서 풀린 줄의 왜 칸에 `(추정)` 을 달았다** — `§13.4` 마커 2종 · `§8` 전역 폴더 분리. 표에 `(추정)` 이 안 보인 채 사람의 답을 받았다 — 규격 [SDD칸갈래]<!--r215725026362--> ««미정» 을 풀 때도 같다» 는 AI 가 옛 설계에 쓴 칸을 빼지 않는다(조정자 AI 세션의 판단 · 사용자가 이 고침의 커밋을 승인했다 «가) 안으로 진행할 것.»). 규칙 문장은 그대로다.

- **2026-11-06** — **규범 확인 회차 — 설계를 규범만 담게 고쳤다**(`Q-358` 묶음 1).
  사용자 결정 «Q-358 deploy 표 — 권고대로»(조정자 AI 세션 전달) — 행과 근거는 [묶음 1 표](../../Works/spec_repo_sdd_normative/tables_01_deploy.md)<!--r981844309126--> 가 갖는다.
  **이 답이 코드 · 2026-06 설계에서 온 규칙의 결정 기록이다** — 그 전에는 사람의 말이 안 보였다. 칸의 `(추정)` 은 남는다.
  세웠다 — `§3` 번호에 «배포의 규칙»(`[배포규칙]`) · `§1` 번호에 «이름». 미정이 규범으로 풀렸다 — `§13.4` 마커 2종 · `§8` 전역 폴더 분리.
  더했다 — `§14.7` 비공개인 동안의 Mac 회차(2026-10-30 사람의 결정을 설계가 못 따라갔다).
  걷었다 — `§5.3` · `§11.2` 의 리뷰 · 커밋 · CI 흐름과 `§6` «CI(후속)» · `§6` 스킬 `version:`([ADR-0024](../../Decisions/0024_retire_skill_version_field.md)<!--r759469513600--> 으로 회수됐다) · `§7` 마이그레이션(끝난 만드는 차례) · `§14` 의 코드 자리 줄 셋.
  «미정» 표지 — `§6` 저장소 판(옛 문장은 표지 안에 인용했다).
  지도로 옮겼다 — `§0` 저장소 위치 · 옛 `§1` · 옛 `§3` · `§4` 발췌 · `§5.1` · `§5.2` · `§6` Claude 로딩 설명 · 옛 `§8` 위험 표 · `§10` · `§13.2` 입력 표와 옵션 · `§13.6` → [`Analysis/code_map/010_deploy/`](../../Analysis/code_map/010_deploy/). 닻은 함께 갔고 살아 있는 참조는 설계 항목으로 바꿔 걸었다(`Traceability.md` 다섯 행 · 진입점 `§0`).
  다듬었다 — `§14.5` 제목의 수 · `§14.1` 의 4 · 5 · 6(실패해도 다 돌고 안 보낸다 · 번호는 그대로다) · «커밋은 사람이 한다» → «도구는 커밋하지 않는다» · `§12` 아래 hook 한 줄 · 진입점 머리 표(작성 · 선행 문서 · 상태) · `§13.2` 의 «2개 파일».
  **옮긴 경위 — 본문에서 여기로** — `§13` 머리 «이 절이 없어서 설계도가 절반이었다 — `§1`~`§12` 는 전부 배포기 이야기다» 는 `rev.21`(2026-07-30)의 사실이다 · 진입점 머리의 «「설계 골격 · 구현 착수 전 · 승인 대기」를 지웠다»(2026-08-17)는 [`deploy_chain`](../../Works/deploy_chain/work_plan.md)<!--r813886507332--> 이 경위를 갖는다 · `§11` «그 결과로 설계가 어떻게 바뀌었는지만 적는다» 를 뺐다.
  코드 · 코드 주석 · 닻 번호는 고치지 않았다 — 새 닻 하나(`[배포규칙]`)를 심었다. 판은 올리지 않았다.

- **2026-10-30** — **`§14.3` 에 «뺀 닻 목록» 을 더했다**([SR-184]<!--r821945798631--> 을 받는다) — `history-map` 의 대응표 옆에 `excluded_anchors.txt`(닻 번호 12자리 한 줄에 하나 · 정렬 · 머리 · 경로 없음)를 둔다 · 정리 «전» 사본의 끝에서 뺄 경로 안 `.md` 의 파일 닻 · 절 닻을 거둔다 · 뺄 것이 없어도 빈 파일을 둔다.
  머리 표의 «대응표 가지» 행 · `§14.1` 의 7(보내는 것) · `§14.9` 의 보내기 결과 줄(`· 뺀 닻 <n>`)을 함께 고쳤다. 사용자 결정 «둘 다 권고대로»(조정자(조정자 AI 세션) 전달) — 안은 요구 층 보고의 것이다.
  층 검토에서 사용자 승인(2026-10-30) — «보완 넣고 승인». 보완 하나: «찾는 법» 에 «싣는 tag 가 끝 판이 아니면 메시지에 그 tag 의 SHA 앞 8자리를 가진 `history-map` 커밋에서 읽는다» — 목록은 내보낼 때마다 다시 지어져 가지 끝은 옛 판과 어긋날 수 있다. 메시지 꼴(`commit map for main <공개8>`)은 바꾸지 않는다.
  경위: [public_release 진척](../../Works/public_release/work_task.md)<!--r917204758454--> «사이트 게재 릴리스 — 비공개 유지» 절

- **2026-10-29 (5차)** — **`§14.10` 에 «기본 자리» 를 더했다** — `--out` 이 없으면 장치 설정 `public_export.out_root` 아래에 회차 폴더(`<날짜>-<시각>_<종류>`)를 짓는다 · `--out` 이 이긴다 · 둘 다 없거나 `out_root` 폴더가 없으면 멈춘다 · 지은 자리도 거부 셋을 받는다.
  `§14.1` 의 0 을 «자리를 정하고 본다» 로, `§14` 요소 표와 설정 칸 목록에 `out_root` 를 더했다.
  검토에서 보완 셋을 더했다(사용자 승인) — 지은 자리를 맨 먼저 한 줄로 찍는다(`--out` 도 같은 꼴) · 회차 이름의 날짜시각은 그 장치의 로컬 시각 · `out_root` 가 상대경로면 멈춘다.
  경위: 안내가 권하던 세션 scratchpad(운영체제의 임시 폴더 아래)가 이 장치에서 검색 색인 대상이고 저장소 센스의 임시 파일 정리가 켜져 있었다(2026-10-29 측정) — 사용자 결정 · [public_export Phase 13](../../Implementation/deploy/public_export/feature_task/phase_13.md)<!--r965662988672-->

- **2026-10-29 (4차)** — **`§14.10` 의 3 «대응 보존» 이 이미 옮긴 대응도 «알려진 것» 으로 친다** — 공개 이력에도 이미 옮긴 파일들에도 없는 행만 옮긴다. 데이터 소유에 «한 행은 한 파일에만 있다» 를 더했다.
  앞선 출력 29개를 읽기만 해 미리 세니, 옮길 대응이 있는 출력 12개의 행 합 11,634 가운데 서로 다른 행이 2,997 이었다 — 같은 상태로 여러 번 돌린 출력이 같은 행을 갖는다.
  요구 [SR-168]<!--r623155926118--> 는 그대로다 — 이미 옮긴 행은 «그 출력에만 있는 것» 이 아니다.
  경위: [public_export Phase 12](../../Implementation/deploy/public_export/feature_task/phase_12.md)<!--r909159055880-->

- **2026-10-29 (3차)** — **`§14.10` 출력을 지우는 길과 출력의 자리(DD-TM-10)를 신설했다** — [SR-168]<!--r623155926118-->~[SR-169]<!--r818623738267--> 을 받는다.
  `--clean` 이 표지(`work/` · `copy/` · `verify/`)를 보고, 공개용 원격의 `history-map` 으로 공개 이력을 받아, 공개 이력에 없는 대응 행과 어디에도 없는 규칙을 옮긴 뒤에만 지운다 — 원격에 못 닿으면 멈춘다.
  `--out` 은 작업 저장소 · 그 부모 폴더 · 다른 git 작업 트리 안을 거부한다. `§14` 요소 표에 «출력 정리» 행, `§14.1` 에 0 «자리를 본다» 와 끝 한 줄을 더했다(앞 번호는 그대로).
  경위: [public_export Phase 11](../../Implementation/deploy/public_export/feature_task/phase_11.md)<!--r490321456113-->

- **2026-10-29 (2차)** — **`§14.9` 출력에만 남기지 않는다(DD-TM-09)를 신설했다** — [SR-164]<!--r926540207504-->~[SR-167]<!--r518427042428--> 을 받는다.
  보낸 기록 표(`level_2`) · 규칙 사본(`level_1`) · 정리 전 규칙 지문 견주기 · 끝의 중간물 걷기(`--keep`)다.
  `§14.8` 의 보고서 자리에 원본 커밋을 더했고, `§14.1` 동작에 견주기 · 기록 두 줄과 8 «걷는다» 를 더했다(앞 번호는 그대로).
  `§14` 요소 표의 «작업 트리를 바꾸지 않는다» 를 «비밀 등급 폴더의 기록만 쓴다» 로 바로잡았다 — 검토 보고서가 이미 작업 트리에 쓰고 있었다.
  경위: [public_export Phase 10](../../Implementation/deploy/public_export/feature_task/phase_10.md)<!--r735683194208-->

- **2026-10-29** — **본문 `§3` ~ `§14` 를 짝 폴더의 조각 셋으로 나눴다** — `030_deployer`(배포기) · `130_applicator`(적용기) · `140_exporter`(공개본 내보내기).
  문장은 그대로이고 진입 파일에 `§15` 파일 지도를 두었다 — 한 번에 안 읽혔다(35,977 토큰 · 읽기 도구 한 번 상한 25,000).
  **이력을 이 파일 하나로 모았다** — 2026-08-08 «분리만» 뒤에도 진입 파일의 변경이력 절에 15건(2026-08-25 ~ 10-27)이 다시 쌓여 두 곳이 함께 자랐다. 글은 그대로 날짜순으로 옮겼다.
  진입 파일의 `rev.7` 에 표지를 붙였다(«설계도 rev.7») — 조각과 다른 파일이 되어 «이 문서» 예외가 서지 않는다.
  경위: [sdd_deploy_split 계획서](../../Works/sdd_deploy_split/work_plan.md)<!--r881450498416-->

- **2026-10-27 (5차)** — 본문의 장치 경로 둘을 자리표 · 일반 예시로 바꿨다(§1 실측 발견의 OneDrive 비동기화 근거 · [버전관리전략]<!--r442098046017--> 의 «절대경로 금지» 예시) — 공개본 정리 규칙에 작업공간 밖 폴더의 경로 꼴(`<data>`)을 더하자, 이 문서를 근거로 둔 문서가 공개본에서 STALE 로 떴다(근거의 내용 해시가 정리로 바뀐다). 뜻은 그대로다.
  §1 의 그 줄에는 실측 날짜(2026-06-13 · 저장소 첫 커밋)를 붙였다 — 표면 검토 `C2`(현재를 말하는 문장에 «언제» 가 없다).
  경위: [public_export Phase 7](../../Implementation/deploy/public_export/feature_task/phase_07.md)<!--r169462772734-->

- **2026-10-27 (4차)** — §14.7 에 «`--verify` 가 받는 곳은 보내기 전이어야 한다» 를 더했다 — 공개 뒤에는 원격이 곧 공개본이라 `--push` 없이 내보낸 사본을 잰다(public_export Phase 6 구현 중 드러남).

- **2026-10-27 (3차)** — §14.7 의 겹을 릴리스 등급에 맞췄다 — 1겹은 매 릴리스 이 장치(격리 폴더 · 빈 가상환경 · 빈 Claude 설정), 2겹은 운영체제 갈림길이 바뀐 «A 등급» 만 Mac 에서([ADR-0043](../../Decisions/0043_release_verification_tiers.md)<!--r860753275525--> · 사용자 결정).
  경위: [public_release 진척](../../Works/public_release/work_task.md)<!--r917204758454--> «차례 19»

- **2026-10-27 (2차)** — 저장소 구조 나무에 `LICENSE` 를 넣고 `README.md` 의 설명을 «링크만» 으로 맞췄다 — 공개본에 받는 사람의 문서를 붙였다(루트 `README` 규칙 체계 `§4.12.2`).
  경위: [public_export Phase 5](../../Implementation/deploy/public_export/feature_task/phase_05.md)<!--r301014510450-->

- **2026-10-27** — 공개본 내보내기를 구현하며 맞췄다 — 저장소 구조 나무에 `.gitleaks.toml` · §14.2 메일 대응이 **이름도** 하나로 모은다(연습 정리에서 이름 칸에 장치 사용자명이 남았다) · §14 «정리 규칙의 자리» 에 이름.
  **본문의 개인 경로 넷을 자리표로 바꿨다**(`<user>` · `<workspace>`) — 끝 판에 개인 값이 있으면 정리가 이 파일의 내용 해시를 바꿔, 이 파일을 근거로 둔 문서가 공개본에서 STALE 로 뜬다(2026-10-27 실측 · 사용자 결정 «살아 있는 문서만»).
  경위: [public_export Phase 3](../../Implementation/deploy/public_export/feature_task/phase_03.md)<!--r779866275977-->

- **2026-10-26 (3차)** — **§14.8 을 세웠다 — 공개 전 비공개 요소 검토([DD-TM-08]<!--r461320478885-->)** — [SR-149]<!--r710252314919-->~[SR-152]<!--r738560632298--> 을 받는다. 차례에 «공개 전 검토» 를 넣어 §14.1 이 일곱 걸음이 됐다.
  **§14.2 · §14.4 · §14.5 를 비밀 등급에 맞췄다** — 뺄 경로는 장치 설정이 아니라 정책 문서가 정하고 지난 경로까지 뺀다([SR-148]<!--r693704114690-->) · 가린 문서는 `level_2` 에 두고 참조는 비밀 참조로 남긴다 · 닻 번호 관문은 «같아야 한다» 로 단순해졌다(비밀 폴더의 닻은 두 쪽 사전에 다 없다).
  판독에 외부 모델을 더하지 않았다 — 비밀 후보를 보낼 곳이 하나 늘어난다.
  경위: [비밀 등급 분석](../../Analysis/secret_level_folders.md)<!--r270607382171--> · [public_release 계획서](../../Works/public_release/work_plan.md)<!--r213213563302-->

- **2026-10-26 (2차)** — §14 요소 표가 가리키는 [OC-0037]<!--r247832808336--> 의 흐름 번호를 맞췄다(7 · 8 → 9 · 10) — 운용에 «공개 전 비공개 요소 검토» 흐름 둘이 더해졌다. 그 검토의 설계는 비밀 등급 설계 층에서 정한다.

- **2026-10-26** — **§14.4 의 «가린 문서의 자리» 를 미뤘다** — 비밀 등급 폴더 체계가 정한다(사용자 결정 · 2026-10-26).
  2026-10-25 에 적었던 «작업 저장소에서 먼저 저장소 밖으로 옮긴다» 는 접었다 — 문서가 앞으로의 git 기록을 잃는다. 사업 문서 셋은 `level_2`(커밋하되 내보내지 않음)로 간다.
  «사본에서 생성물을 맞추지 않는다» 는 그대로 남겼다. 경위: [비밀 등급 분석](../../Analysis/secret_level_folders.md)<!--r270607382171-->

- **2026-10-25** — **§14 를 세웠다 — 공개본 내보내기([DD-TM-07]<!--r284570143940-->)** — [SR-132]<!--r197321930535-->~[SR-139]<!--r473781334833--> 을 받는다.
  배포기 · 적용기에 이은 세 번째 실행 경로다 — 작업 저장소의 사본을 정리해 비공개 스테이징에 올리고, 공개 전환은 사람이 한다.
  설계를 가른 근거 셋은 2026-10-24 · 25 사전 실험이다 — 정리의 결정성 · 문서 «안» 커밋 표기는 안 고쳐짐 · 가린 문서만 바꾼 커밋이 이번 이력에는 없음.
  «닻 번호를 건드리지 않는다» 와 그 관문은 `cloudflare_proj` 세션의 요청(2026-10-25)을 받아 밝혔다 — 그 사이트가 공개본의 번호로 절 주소를 짓는다.
  경위: [public_release 계획서](../../Works/public_release/work_plan.md)<!--r213213563302-->

- **2026-10-23** — **§11.2 의 근거에서 «커밋은 사람이 한다» 를 걷었다** — 작업공간 기본값이 «Git 작업은 AI 가 한다» 로 바뀌었다.
  배포기가 자동 커밋하지 않는 근거는 **결정성 고정** 하나로 두고, 누가 커밋하나는 작업 원칙 [WP-3.11]<!--r251911173712--> 에 맡겼다.
  §4 의 manifest 발췌와 `manifest.yaml` 주석 셋에서 «사용자» 를 뺐다.
  경위: [git_ai_default 계획서](../../Works/git_ai_default/work_plan.md)<!--r443226902065-->

- **2026-09-26 (4차)** — §13.6 에 **V10** 을 더했다 — [DD-TM-06]<!--r216361529123--> 를 적용한 뒤 Codex 세션 기록으로 쟀다. 여섯 저장소 통과 · `triangle_game` 은 추적 파일이라 빠진다.

- **2026-09-26 (3차)** — **§13.3.1 을 세웠다 — Codex 에는 작업 원칙을 저장소마다 둔다**([DD-TM-06]<!--r216361529123-->).
  [SR-128]<!--r202652121437--> · [SR-129]<!--r736723529876--> 을 받는다 — `implements` 에 더했다. §13.2 의 3단계 두 행과 §13.3 표의 작업공간 행에 저장소 `AGENTS.md` 를 적었다.
  **새 단계는 세우지 않았다** — 입력과 마커가 같고 출력 자리만 늘었다. 결정(안 A · 장치에만)은 [ADR-0040](../../Decisions/0040_codex_principles_per_repo_local.md)<!--r495858475957--> 이 갖는다.

- **2026-09-26 (2차)** — **`source:` 를 처음 걸었다** — 배포기 · 래퍼 · 적용기 · `manifest.yaml` · `adapters/` 다섯.
  `Implementation/deploy` 의 Feature 셋이 맡은 코드이며, **`profiles/` 는 뺐다** — 한 달 24회 변경 중 21회가 템플릿·출력 스타일 문장이라 이 설계의 몫(적용기 구조)이 아니다. 그 폴더는 `profile_bootstrap` 계획서가 근거로 건다.
  **계획서를 근거로 걸지 않았다** — 계획서가 이미 이 문서를 근거로 걸어 서로를 부르게 된다.
  첫 기준선 전에 설계를 마지막으로 크게 고친 2026-09-15 이후 다섯의 변경을 대조했고, **구조도의 `lib/` 설명이 실물과 달랐다** —
  폴더가 생기기 전의 예정(«타깃 해석·검증») 그대로였는데, 2026-09-15 에 생긴 실물은 마커 인식·교체 함수 하나다. 고쳤다.

- **2026-09-26** — **구조도의 `install.ps1`·`install.sh` 설명을 고쳤다** — 2026-09-18 macOS 적용부터 `install.ps1` 이 세 플랫폼의 배포기이고
  (POSIX 링크는 symbolic link), `install.sh` 는 copy 계열 mode 를 못 다뤄 보조다(`Guide/install` §1.2 와 같은 사실).
  🔴 **이 문서는 `source:` 가 없어 신선도 검사가 이 어긋남을 알리지 못했다** — STALE 쓸이 2회차에서 이웃 근거를 읽다 찾았다.
  같은 날 `§12` 배포 매트릭스 아래에 «`junction` 은 방식 이름이고 POSIX 에서는 symbolic link» 한 줄을 더했다(표면 검사 `C2` 가 날짜 없는 현재 서술로 짚은 자리).

- **2026-09-15 (rev.26, Claude Opus 5)**: **§13.4.1 DD-TM-05 신설** — 마커를 어떻게 알아보나 · 마커 밖은 바이트 그대로.
  줄 전체가 마커인 줄만 읽고 줄바꿈은 먹지 않는다 · 끝 마커가 없으면 고치지 않고 알린다 · 2회차는 바이트까지 같다.
  🔴 **규칙이 설계에 없고 두 스크립트의 주석에만 있었다** — 적용기만 2026-08-05 사고 뒤 고쳐졌고 배포기는 그대로였다.
  인식과 교체를 PowerShell 두 경로의 한 벌로 두고, bash 판은 같은 사례를 돌리는 시험이 묶는다. 이행 선언의 [SR-03]<!--r252337437180--> · [SR-04]<!--r203713749482--> 행에 이 절을 더했다.
  경위: [`merge_block_preservation`](../../Works/merge_block_preservation/work_plan.md)<!--r469383443415-->

- **2026-08-25** — **`§0.1` 제목에서 날짜를 걷었다.**
  걷기 전에 사실을 옮긴다 — **`§0.1` 이행표는 2026-08-17 신설**이다.
  근거는 `doc-sdd` §7 10번이며, 경위는
  [`chain_timepoint_writing`](../../Works/chain_timepoint_writing/work_plan.md)<!--r357795266395-->.

- **2026-08-21 (rev.25, Claude Opus 5)**: **§13.7 [DD-TM-04]<!--r633091377038--> 신설** — 배포본의 닻을 낮춘다.
  적용기가 마커를 주입할 때 원문의 닻 표기를 참조 표기로 바꾼다. 상위는 [SR-61]<!--r805214130710--> 이다.
  🔴 **규칙은 여기 적지 않았다** — [DD-DS-12]<!--r790384449790-->(규격 축)가 갖고,
  이 절은 *"이 적용기가 어떻게 지키나"* 만 정한다.
  🔴 **원본 템플릿은 고치지 않는다** — 원문에서 닻을 빼면 참조가 갈 곳을 잃는다.
  변환 자리를 «주입 직전» 으로 정한 근거와 멱등성 영향을 함께 적었다.
  경위: [`deploy_anchor_demotion`](../../Works/deploy_anchor_demotion/work_plan.md)<!--r320809675545-->

- **2026-07-31 (rev.24, Claude Opus 5)**: **적용기에 5번째 단계 「Output Style 배치」를 넣었다.** `profiles/claude/output-styles/*.md` → `~/.claude/output-styles/`. §13.2 의 흐름표(파일 6 ↔ 단계 4 → **파일 7 ↔ 단계 5**)·단계별 제약 표·§3 트리를 함께 고쳤다. **왜 `CLAUDE.md` 가 아니라 별도 자리인가** — `CLAUDE.md` 는 세션 시작에 **한 번** 주입되지만 output style 은 harness 가 **매 턴** 리마인더로 되돌려준다. 2026-07-31 실측에서 같은 세션의 `CLAUDE.md WP-3.6`[WP-3.6]<!--r465709526470--> 규칙은 **누락**됐고 output style 지시는 **한 번도 새지 않았다** — 차이는 규칙의 중요도가 아니라 **재주입 여부**였다. 그래서 «매번 지켜야 하는 것»(출력 형식)은 이 자리에 둔다. **2단계와 4단계는 짝이다** — 2단계가 `outputStyle` 에 **이름**을 쓰고 4단계가 그 이름의 **실물**을 놓는다. 하나만 돌면 **아무 오류 없이 기본 스타일로 되돌아간다**(SR-14[SR-14]<!--r561515173240--> 가 기록한 *"간접층은 실패를 조용히 통과시킨다"* 와 같은 구조) → `-Validate` 에 **실물 존재 확인**을 추가했다. 근거 측정: [answer_format_readability](../../Analysis/answer_format_readability.md)<!--r480605756650-->(박제). 경위: [rule_monitoring](../../Works/rule_monitoring_introduction/work_plan.md)<!--r598669239247--> §2.2.

- **2026-07-30 (rev.23, Claude Opus 5)**: **같은 것을 한 문서 안에서 두 이름으로 부르고 있었다.** §1 실측 표는 `CLAUDE.md`·`GEMINI.md`·`AGENTS.md` 를 **「메모리/룰」**, §12 배포 매트릭스는 **똑같은 세 파일**을 **「directives」** 로 불렀다. §1 행 이름을 **`directives`(룰·지침)** 로 통일하고, **«메모리라고 부르지 않는 이유» 각주**를 달았다 — 이 세 파일은 **세션 시작에 자동 로드되는 지침**이지 «기억»이 아니며([ADR-0002](../../Decisions/0002_memory_asset_rename.md)<!--r783790280724--> 의 개명 근거가 그것이다), Claude 하네스가 스스로 쌓는 **자동 메모리**(`~/.claude/projects/<path>/memory/`)와 **다른 것**이다. 함께 **§7 마이그레이션 4단계의 `memory 조각` → `directives 조각`** 을 고쳤다. **여기서 «계수의 신뢰성» 문제가 드러났다** — rev.18 이 *"총 **6곳**을 새 이름으로 고쳤다"* 고 적었으나 그 뒤 **세 번에 걸쳐 누락이 나왔다**: rev.21 이 §0 요약(7번째) · rev.23 이 §1 표(8번째)와 §7(9번째). **손으로 센 «몇 곳» 은 믿을 수 없다**(작업 원칙 [WP-21]<!--r476959438020-->). 대응: **개명 작업에서는 계수를 적지 말고 grep 전수 결과를 근거로 남긴다** — 이 교훈은 [체계 §6.3](../../documentation_system/060_lifecycle.md)<!--r667619027834--> v7.18 의 *"쓰기 전에 갈래를 세어(count) 본다"* 와 같은 부류다. **개정 이력의 「메모리」 표기는 고치지 않았다** — 누적형 구역이며 그때의 사실이다.

- **2026-07-30 (rev.22, Claude Opus 5)**: **§3 은 파일을 나열하고 §13.2 는 단계를 나열하는데 «둘이 이어지지 않았다».** §13.2 의 4단계 표에 `settings.patch.json`·`servers.yaml`·`CLAUDE.template.md` 가 **한 번도 나오지 않았다**(grep 0건) — 각 단계는 *"어디에 쓰나"*(출력)만 적고 **«무엇을 읽나»(입력)를 적지 않았다.** 제3자는 §3 에서 파일을 보고 §13.2 에서 단계를 보지만 **`settings.local.patch.json` 이 몇 번 단계에서 쓰이는지 알 수 없었다.** → **§13.2 에 「무엇이 어느 단계로 가나」 흐름표 신설**(입력 → 단계 → 출력 → 제약). **파일 6개 ↔ 단계 4개로 개수가 맞지 않는다** — `memory_policy.md`(읽기 전용 규약)와 `README.md`(「왜 적용인가」 정본)는 **적용 동작이 없다.** 그 사실이 어디에도 없어 *"6단계겠지"* 로 오해할 여지가 있었다. 함께 **§3 트리에서 `profiles/README.md` 누락을 정정**했다(rev.21 이 6파일 중 **5개만** 적었고, 빠진 그것이 하필 **`boundary` 설명의 정본**이었다) + 각 파일에 `[적용 N]` 단계 표시. **「무엇을 담는가」는 넣지 않았다** — 그것은 [`profiles/README.md`](../../../profiles/README.md) §구성 이 갖는다. **축이 다르다**: 그쪽은 **경로** 순으로 *"이 파일이 무엇인가"*, 이 표는 **단계** 순으로 *"입력이 어디로 가나"*. 내용을 옮기면 **8번째 중복**이 된다. **새 절을 만들지 않고 §13.2 «안»에 넣었다** — `glossary`(§13.3)·루트 `README`(§13.6)가 하위 절을 참조하고 있어 번호를 밀면 끊어진다. 원천: [workspace_profile_portability §4.2](../../Works/workspace_profile_portability/work_plan.md)<!--r966536980818--> §4.2 — 다만 그 트리의 **자산 라벨 `(B)(J)(H)` 는 옮기지 않았다.** 그것은 **박제 스냅샷(§2.1)의 행 번호**이므로 갱신형 설계도로 오면 **뜻을 알기 위해 개발 기록을 읽어야** 한다.

- **2026-07-30 (rev.21, Claude Opus 5)**: **이 설계도는 절반이었다 — «적용기»가 한 번도 나오지 않았다**(`profile_layer_upstream`). `profiles`·`bootstrap_profile` grep 결과 **0건**. §1~§12 는 전부 배포기(`install.ps1`) 이야기이고, 실행 경로가 둘이라는 사실이 설계도에 없었다. **§13 신설** — 배포기↔적용기 구조 대비 · 적용 4단계와 각 단계의 설계 제약 · **규약 3층** · **마커 2종**의 근거 · **치환 순서 제약**(YAML 은 파싱 «후») · 멱등 장치 2개 · 검증 상태(V8·V9 미완). **담지 않은 것** — *"왜 배포가 아닌가"*(→ [`profiles/README.md`](../../../profiles/README.md)) · 절차(→ [`Guide/install.md`](../../Guide/install.md)<!--r701349874799-->) · 이식 제외(→ [`SyRS §3`](../../SyRS/000_SyRS_ai_agent_skills.md)<!--r689615740742-->). **§3 디렉터리 구조에서 실재하는 항목 6개가 빠져 있었다** — `profiles/`·`scripts/`·`packaging/`·`documents/`·`CLAUDE.md`·`local.config.example.yaml`, 그리고 `install/` 은 **4파일 중 2개만** 적혀 있었다(`bootstrap_profile.ps1`·`sync_all.ps1` 누락). §4 는 **배포 모드가 6종인데 5종만** 있었다 — **`none` 행과 `profiles` 규칙을 추가**했다. **`none` 누락이 `profiles/` 누락의 원인이다** — *"배포되지 않는 자산"* 이라는 범주가 표에 없어 그것을 적을 자리도 없었다. **§0 요약의 `Memory` 를 `Directives` 로 정정**(rev.18 이 6곳을 고칠 때 놓친 7번째). 요구 쪽 반영은 [`SyRS`](../../SyRS/000_SyRS_ai_agent_skills.md)<!--r689615740742--> SR-08[SR-08]<!--r780487409877-->·09·14~16.

- **2026-07-30 (rev.20, Claude Opus 5)**: **§2·§9·§10·§11·§12 에서 «설계가 아닌 것»을 각자의 정본으로 보냈다** (`sdd_decomposition` 3단계). **605행 → 385행**(-36% · 63 KB → 35 KB). **이 문서에 5종이 섞여 있었다** — ADR(§2·§11·§12.1·§12.3) · `boundary`(§9) · Reference(§10.1) · 시험 결과(§10.3·§12.3.1) · 절차(§10.4). 보낸 곳: **ADR-0003[ADR-0003](../../Decisions/0003_single_repo_typed_manifest.md)<!--r298886917933-->~0006** 신설 · `boundary` → [`SyRS §3`](../../SyRS/000_SyRS_ai_agent_skills.md)<!--r689615740742--> · 실측 자료 → [`Reference/`](../../Reference/codex_structure.md)<!--r543143367129--> · 검증 결과 → [`results/2026-06-14.md`](../../Integration_Test/results/2026-06-14.md)<!--r257430676829-->. **삭제한 것** — §10.1 은 `Reference/` 와 중복이며 그 Codex 항목(*"에이전트 = YAML"*)은 **[ADR-0005](../../Decisions/0005_codex_agent_toml.md)<!--r855065486632--> 가 TOML 로 정정한 낡은 정보**였다. §10.3·§10.4 는 `results` 가 이미 대체했다(그쪽 §3.1 이 *"§10.4 전부 완료"*). §12.2 는 `codex_structure.md` 와 중복. **남긴 것** — 구조(§3)·스키마(§4)·Workflow 설계 관점(§5)·버전관리(§6)·마이그레이션(§7)·한계(§8)·**호환성 판정(§10.1)**·`copy` 모드와 transform 정책(§11)·**배포 매트릭스(§12.5→§12)**. **§12 매트릭스의 자산명을 `memory` → `directives` 로 정정**했다([ADR-0002](../../Decisions/0002_memory_asset_rename.md)<!--r783790280724--> 미반영분). 원문자 `④⑤⑥` 는 ADR 로 옮길 때 `(4)(5)(6)` 으로 고쳤다(§0.1).

- **2026-07-30 (rev.19, Claude Opus 5)**: **§5 Workflow 를 `Guide/` 로 넘기고 설계 관점만 남겼다** (`guide_extraction` 3단계). **199행 → 67행**(문서 736 → 604행 · 73 KB → 62 KB). **이 절은 SDD 가 담을 것이 아니었다** — 절차이며, 그 목록 중 **재배포 트리거 5항목은 저장소 루트 `README.md` 와 문자 그대로 중복**되어 [ADR-0002](../../Decisions/0002_memory_asset_rename.md)<!--r783790280724--> 개명에서 **양쪽을 다 고쳐야 했다**. 남긴 것은 넷이다 — (1) **필수 패키지의 근거**(코드 추적용. 설치 명령은 Guide) (2) **`install.ps1` 내부 동작·스위치**(배포기가 무엇을 하는가) (3) **transform 단방향 원칙** (4) **신규 CLI 추가의 설계상 고려사항** — *"스키마를 고치지 않아도 되는가"* 는 §2.4 타입형 manifest 채택의 **검증 기준**이므로 설계에 남는다. 정본: [Guide/install.md](../../Guide/install.md)<!--r701349874799--> · [workflow.md](../../Guide/workflow.md)<!--r812776368279--> · [verify.md](../../Guide/verify.md)<!--r285635143294-->. 옮기다 흘린 `local.config.yaml` 생성 단계는 Guide 에 보충했다.

- **2026-07-30 (rev.18, Claude Opus 5)**: **자산 `memory` → `directives` 개명 반영**. manifest 자산 `id`·`src`·`overlay` 와 디렉터리 트리(§구조)·배포 모드 표(`merge-block` 사용 자산)·재배포 트리거 목록·Claude 행 각주 총 **6곳**을 새 이름으로 고쳤다. 개명 근거는 충돌이 아니라 **이름-내용 불일치** — 그 폴더는 기억이 아니라 **자동 로드 지침**을 담는다([ADR-0002](../../Decisions/0002_memory_asset_rename.md)<!--r783790280724-->). **설계 자체는 바뀌지 않았다**(자산 종류·mode·배포 대상 동일) — 바뀐 것은 이름뿐이다. 검증: `install.ps1 -DryRun` 이 `rule 'directives' (mode=merge-block)` 로 **같은 3 CLI 대상**(AGENTS.md·GEMINI.md·CLAUDE.md)을 잡고 `-Validate` 통과.

- **2026-06-22 (rev.17, Claude Code Opus 4.8)**: **Claude 플러그인 로딩 모델 정정 — "스냅샷"→"directory 소스 라이브 로딩"**. 재검증(2026-06-22) 결과 rev.7~16의 "로컬 마켓플레이스=스냅샷 복사, 편집 시 `marketplace update`+재설치 필요" 결론이 **사실 오류**로 확정. 근거: `~/.claude/settings.json`의 `extraKnownMarketplaces.ai-agent-skills`(현 `extraKnownMarketplaces.ai-vv-dev`) 소스 타입이 **`directory`**(repo 절대경로) → Claude가 **라이브 repo 폴더를 직접 스캔**. 실측: 6/20 추가된 `wiki-consult`(version 0.2.0)가 6/22 세션에 description 본문까지 로딩됨에도 6/14 설치 캐시(`plugins/cache/.../0.1.0/skills/`)에는 폴더 자체가 부재 → 로딩이 캐시가 아닌 라이브 디렉터리에서 이뤄짐을 증명(콘텐츠·버전 모두 라이브 우선). **정정 결론**: 신규 스킬·기존 스킬 내용 편집 모두 **`/reload-plugins`(또는 새 세션)만으로 반영**되며 `marketplace update`·재설치·install.ps1 불필요. 단 **새 머신 최초 1회** `/plugin marketplace add`+`/plugin install`은 여전히 필요(settings.json은 repo 밖이라 git 미동기화). §5.1.1(A)·§5.2(통합 case 표 신설)·§5.5·§10.4.3 정정.

- **2026-06-15 (rev.16, Claude Code Opus 4.8)**: **§5.0 사전 설치 패키지(Prerequisites) 신설**. repo 실측 의존성 기반으로 정리 — 필수(Git / PowerShell 5.1+·pwsh / **powershell-yaml**[install.ps1 필수] / Python 3 / mac·linux는 bash+**yq**[install.sh 필수]), 대상 AI CLI 최소 1개(local.config `enabled` 기준), 선택(pandoc·python-pptx = pandoc-slide-optimizer 전용, 미설치 시 graceful). winget/Homebrew **설치 예 + 확인 명령** 포함(§5.0.1~5.0.3 **Windows·macOS 양쪽** 예시 — Node.js winget/brew, pandoc winget/brew 등). 근거=`install.ps1`(`#requires 5.1`·powershell-yaml 가드)·`install.sh`(yq)·각 스킬 `SKILL.md`/스크립트.

- **2026-06-15 (rev.15, Claude Code Opus 4.8)**: **Codex `/skills` 미표시 관찰 반영 — §5.1.1(B)·§10.4.1 정정**. 사용자 실측: Codex `/skills` 목록에 ai-agent-skills(현 `ai-vv-dev`) 스킬(pilot-hello·pandoc-slide-optimizer)이 **표시되지 않음**. 옛 라인 "`/skills` … 노출 확인 → 호출로 엔드투엔드 점검"은 목록 노출을 전제해 사실과 불일치 → **인식 검증을 '직접 호출(인사 출력)'로 갈음**(rev.7 PASS 근거가 본래 인사메시지였음), '배포' 검증은 PowerShell 파일시스템 확인으로 분리 명시. §10.4.1 절차 2단계의 `/skills` 목록 조회 가정도 동일 정정. (Claude·Codex 공통으로 **관리 대상 스킬은 `/skills` 목록 비대상** 패턴 재확인.)

- **2026-06-15 (rev.14, Claude Code Opus 4.8)**: **§5.1 부트스트랩에 CLI별 install.ps1 후속 작업 신설(§5.1.1)**. install.ps1은 파일시스템 배포까지만이고 런타임 로더 인식은 CLI별 추가 작업이 필요함을 명문화 — **Claude**(`/plugin marketplace add`+`/plugin install`·스냅샷 모델·update 후 재설치), **Codex**(`codex.enabled` 선행·완전 재시작=등록 트리거·`/skills` 확인·`/subagents` 미표시 대비 `Get-ChildItem agents *.toml` 파일시스템 확인), **Antigravity**(실폴더 copy·`reparse=False` 확인·재시작 스캔·즉시반영 불가) 별 **실행 예** 추가. 근거=§10.4·§12.5(신규 사실 없음, 분산 내용 통합). **[같은 날 정정]** (A) Claude 검증 명령 `/skills`→**`/plugin details` + namespace 직접 호출(`ai-agent-skills:<skill>`(현 `ai-vv-dev:<skill>`))**로 교체 — 실측(`/plugin list --enabled` PASS이나 `/skills` 목록 미표시)으로 **플러그인 스킬은 `/skills` 비대상(정상), `/plugin` 소관 + namespace 노출**임이 확인됨(claude-code-guide 검증).

- **2026-06-14 (rev.13, Claude Code Opus 4.8)**: **Codex `/subagents` 미표시 관찰 반영(§10.4.4-목적 A 판정 보정)**. rev.11의 "에이전트 목록 노출=PASS"는 실은 **파일시스템 목록(`Get-ChildItem`)** 확인이었고, Codex **`/subagents` 명령에는 미표시**임이 드러남 → 목적 A를 "배포·변환 검증 완료 / 런타임 `/subagents` 등록 미확정"으로 보정. **§10.4.5 신설**(관찰·워크어라운드 `Get-ChildItem … -Filter *.toml`·원인 후보·다음 진단), §8 한계표에 행 추가. 변환 파이프라인 자체는 정상(영향 밖).

- **2026-06-14 (rev.12, Claude Code Opus 4.8)**: **stale 배포물 정리 대응**(외부 리뷰 `subagent_review_stale_cleanup_issue.md`). (A안) §5.1·§5.2·§5.5 문구 정정 — install 재실행은 신규추가·내용변경 반영이고 **삭제·개명은 자동 정리 안 됨 → `install.ps1 -Prune`** 명시. (B안) `install.ps1`에 **`-Prune` 구현**(junction=링크만·copy=managed 실폴더·transform=DO-NOT-EDIT 헤더 SoT 소멸분만 제거, 사용자 수기 파일 보존, `-DryRun` 병용 시 후보만 출력). stale 3종 주입 테스트로 선택적 제거·사용자 파일 보존·`-Validate` 통과 확인.

- **2026-06-14 (rev.11, Claude Code Opus 4.8)**: **Codex 에이전트 TOML 실로드 검증 PASS**(§10.4.4-목적 A). `~/.codex/agents/pilot-reviewer.toml`이 Codex 커스텀 에이전트 목록에 노출 확인 + TOML 파싱·필수3필드·멀티라인 보존·재생성 IDENTICAL 사전검증 통과 → agent(md)→Codex TOML 파이프라인 엔드투엔드 완료. §10.4.4·`pilot_verification_report.md` §0.5 갱신.

- **2026-06-14 (rev.10, Claude Code Opus 4.8)**: **§5.2/§5.5 동기화 워크플로 정정**(rev.7 배포모델 변경 미반영분). 옛 문구 "junction 자산은 모든 CLI에 즉시 반영 / manifest 바꾼 경우에만 install 재실행"이 부정확 — 실제로는 **즉시 반영 = Codex(junction) + 기존 스킬 *내용* 편집** 조합에만 성립. Antigravity(copy)·Claude(plugin 스냅샷)는 항상 재배포 필요, **신규 스킬 추가는 Codex조차 per-item junction 생성 위해 install 필요**. §5.2에 재배포 필요 케이스 목록·§5.5 정정 추가.

- **2026-06-14 (rev.9, Claude Code Opus 4.8)**: **§12.3 `.agents/skills` 통합 후보 실로드 검증 → 기각**. `pilot-agent` 격리 배치 후 실구동: **Codex PASS**(`~/.agents/skills` 스캔 확인) / **Antigravity FAIL**(미스캔, `install.ps1`로 local-skills 복사 후에야 인식). 단일 경로 통합 불가 → **현 개별 경로(codex junction + gemini copy) 확정 유지**. §12.3 헤더·§12.3.1 결과표·§10.4.4-목적 B·§12.6 갱신. (부수: install.ps1이 신규 스킬도 멱등 배포 재확인)

- **2026-06-14 (rev.8, Claude Code Opus 4.8)**: **문서↔실코드 정합성 동기화 + §12.3 검증 셋업**. (a) **§4 manifest 스키마 블록을 실제 `manifest.yaml`과 동기화**(옛 rev.1~2 잔존 정정): gemini `skill_fm` passthrough, `skills`→`skills-codex`(junction)/`skills-gemini`(copy) 분리, `gemini-plugin-manifest`(copy-file) 추가, commands `{codex:prompts}`만, `agents` junction 규칙 제거, `agents-as-codex-yaml`→`agents-as-codex-toml`(TOML/generate_only), memory 경로 정정. 모드표에 `copy`/`copy-file` 추가. (b) §0·§6 marketplace `source` "git ref+sha"→`"./"` 정정(rev.7 반영). (c) §8 위험표 "Codex 미검증"→해소. (d) **§12.3.1 신설**: `~/.agents/skills` 통합 후보 검증용 `pilot-agent` 스킬 생성·격리 배치(.agents에만 실폴더 copy) + **검증 세부 절차 기술**(사전조건 재확인 명령 / 절차 A Antigravity·B Codex·C 결과기록 / 기대결과 / 정리 명령) — 양 CLI 재시작 인식 대기.

- **2026-06-14 (rev.7, Claude Code Opus 4.8)**: **실구동 검증 진행** — (a) Codex live load PASS(§10.4.1, 인사메시지 확인), (b) Claude 플러그인 설치 PASS(§10.4.3, `source` 타입 `git`→`./` 정정·스냅샷 모델 확정), (c) **Antigravity 스킬 미인식 원인분석 + 조치(§10.4.2)**: symlink 미추적 추정 → manifest `skills` 규칙을 `skills-codex`(junction)/`skills-gemini`(copy)로 분리, install.ps1 copy 모드 보강(reparse point 제거·StrictMode `$null` 가드). **Antigravity 재시작 후 2개 스킬 인식 PASS → 원인=symlink 확정.** 배포 매트릭스(§10.3·§12.5) gemini skills junction→copy 정정. **3개 CLI 실구동 검증 모두 완료.**

- **2026-06-14 (rev.6, Claude Code Opus 4.8)**: **§10.4 잔여 검증 세부 절차 보강**. Codex 배포 계층 실측 검증 결과(파일시스템 계층 전부 정상: per-item junction·`.system` 보존·transform TOML 결정성·merge-block 멱등)를 §10.4.0으로 확정 기록하고, 남은 3개 항목(Codex live load / Antigravity local-skills / Claude 플러그인 설치)을 각각 `목적/사전조건/절차/기대결과/판정/실패 시 조치` 형식의 실행 절차로 확장. §12.6 잔여(`~/.agents/skills` 통합, Codex `agents/*.toml` 실로드)도 §10.4.4로 흡수.

- **2026-06-13 (rev.5, Claude Code Opus 4.8)**: 3개 CLI 구조 재조사(디스크+인터넷, `../cli_structure_reference/`) 반영(**§12 신설**) — (a) **[정정]** Codex 에이전트는 `~/.codex/agents/<name>.toml`(name/description/developer_instructions) → `agents-as-codex-yaml`(skill/yaml) 규칙을 **`agents-as-codex-toml`**(TOML)로 교체, 핸들러 신규 구현, (b) Codex 스킬 **심링크 공식 지원** 확인(junction 정당), (c) `.agents/skills`·`~/.agents/skills`가 **Antigravity·Codex 공통 경로**(통합 후보), (d) Antigravity subagent는 동적(정적 파일 폐기) 재확인.

- **2026-06-13 (rev.4, Claude Code Opus 4.8)**: 외부 검토(`manifest_design_improvements.md`) 반영(**§11 신설**) — 2.3 Junction 백업 타임스탬프화, 2.4 transform 자동커밋 폐기(생성만+CI diff-check, 규칙 WP-3.11[WP-3.11]<!--r251911173712--> 정합), 2.5 파생물 DO-NOT-EDIT 헤더 강제, 2.6 gitignored `local.config.yaml` 장치별 오버라이드, 2.7 Codex `copy`+`skill_fm.strip` fallback 명문화 및 install.ps1 `copy` 모드 추가. (2.1·2.2는 rev.3에서 기해소)

- **2026-06-13 (rev.3, Claude Code Opus 4.8)**: **파일럿 검증 수행**(§10.3 재작성). 검증 결과로 설계/구현 정정 — (a) Codex 스킬은 폴더 존재로 인식(설치기는 다운로더일 뿐) → raw junction OK, 단 `~/.codex/skills/.system` 보존 위해 **per-item junction** 채택, (b) Codex frontmatter는 `name`/`description`만 허용(skill-creator 규격) → `version`/`allowed-tools` 위험 플래그, (c) Claude 플러그인은 skills뿐 아니라 **agents/commands까지 번들** → Claude는 junction **전면 제외**, (d) 메모리 경로 정정(`~/.claude/CLAUDE.md`·`~/.codex/AGENTS.md`), (e) Junction 무권한 생성 확인.

- **2026-06-13 (rev.2, Claude Code Opus 4.8)**: CLI별 버전관리 포맷 호환성 조사 결과 반영(**§10 신설**). **Claude 플러그인 패키징 채택**(§2.7·§3·§6) — repo를 Claude 플러그인/마켓플레이스 구조로도 구성해 네이티브 버전관리 UX 확보. 에이전트 transform 출력 포맷을 Codex용 **YAML**로 보정.

- **2026-06-13 (rev.1, Claude Code Opus 4.8)**: 최초 설계 골격 작성.

## 용어 요약표

| 용어 | 쉬운 설명 |
|------|-----------|
| `rev.NN` | 이 설계 문서의 **판 번호**. 분리 전부터 이어 온 표기다 |
| 누적 | 새 항목만 더하고 **기존 줄은 고치지 않는** 수명주기 |
