---
type: feature_plan
updated: 2026-12-01
status: draft
tag: t709545326309
implements: [DD-TM-01, DD-TM-03, DD-TM-05, DD-TM-13, DD-TM-14, DD-RM-34, DD-RM-36]
source:
  - documents/SDD/010_SDD_deploy.md
  - install/install.ps1
  - install/sync_all.ps1
  - install/lib/
  - manifest.yaml
  - directives/
---

# 자산 배포·동기화 — 계획

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **상위** | [`../../../SDD/010_SDD_deploy.md`](../../../SDD/010_SDD_deploy.md)<!--r993724034032--> — 그 위는 설계가 가리킨다([체계 §5.9]<!--r333758366061--> 상향 단일) |
| **진척** | [feature_task.md](feature_task.md)<!--r119602390939--> |
| **대상** | `install/install.ps1` · `install/sync_all.ps1` — **함께 움직이는 둘** |
| **만든 경위(박제)** | [`Works/memory_rename`](../../../Works/memory_rename/work_plan.md)<!--r876464385462--> · [`Works/stale_cleanup`](../../../Works/stale_cleanup/walkthrough.md)<!--r568284025858--> · [`Works/mcp_integration`](../../../Works/mcp_integration/work_plan.md)<!--r324274611038--> |
| **작성자** | Claude (Opus 5, 1M context) |

> [!NOTE]
> **이 폴더는 «앞으로» 를 담는다.** 각 개선의 경위는 위 `Works/` 가 **박제로** 갖는다 —
> 옮기지 않았다([체계 §6.4]<!--r612884306329--> · v7.22 소급 금지).

---

## 1. 왜 둘을 한 묶음으로 두나 [asset_sync 계획서 §1]<!--t793076428541-->

**`sync_all.ps1` 이 `install.ps1` 을 부르는 래퍼**다.

```text
sync_all.ps1:34   $InstallScript = Join-Path $PSScriptRoot 'install.ps1'
sync_all.ps1:4    "install.ps1 배포 + 검증 + Claude 후속안내를 한 사이클로 묶는다"
```

**갈라 두면 한쪽만 고치게 된다.** 배포 대상이 늘었는데 래퍼의 검증·안내가 안 따라오면
*"돌렸는데 반영이 안 됐다"* 가 조용히 난다.

---

## 2. 이 층이 이행하는 요구

| 요구 | 내용 |
|---|---|
| **SR-01**[SR-01]<!--r510676956053--> | 하나의 원본에서 여러 CLI 로 배포한다 — 편집은 이 저장소에서만 |
| **SR-02**[SR-02]<!--r606710443839--> | **한 자산을 CLI 마다 다른 방식으로 놓을 수 있다** — 이 Feature 가 놓는 방식은 junction · copy · merge-block · transform |
| **SR-04**[SR-04]<!--r203713749482--> | **멱등** — 같은 입력으로 여러 번 돌려도 결과가 같다 |
| **SR-06**[SR-06]<!--r522389881670--> | 원본에서 **사라진 배포물을 정리**한다(stale) |
| **SR-07**[SR-07]<!--r435962722164--> | **실제로 바꾸기 전에 계획을 보여준다**(`-DryRun`) |

---

## 3. 현재 구조 (2026-08-01)

```text
install/install.ps1      352줄   CLI 별 배포 실행 — manifest.yaml 을 읽는다
install/sync_all.ps1      75줄   3개 CLI 한 사이클 래퍼 (배포 + 검증 + 후속안내)
manifest.yaml                    무엇을 어디로 보낼지의 선언
```

**CLI 별 반영 방식이 다르다**(체계와 `Guide/` 가 정본).

| CLI | 방식 | 재배포 필요 |
|---|---|---|
| Codex | 링크 — Windows junction · macOS·Linux symbolic link | ❌ 원본을 고치면 즉시 |
| Antigravity | copy | 🟢 **필요** |
| Claude | plugin(directory 소스) | ❌ `/reload-plugins` 만 |

**Claude 는 `install.ps1` 배포 대상이 아니다** — `sync_all.ps1` 이 그 사실을
후속안내로 알린다. 이 비대칭이 이 묶음의 가장 흔한 오해 지점이다.

---

## 4. 이 층이 지키는 제약

| 제약 | 왜 |
|---|---|
| **마커 구간만 갈아 끼운다** | 남의 전역 설정을 파괴하지 않는다(SR-03[SR-03]<!--r252337437180-->) |
| **`-Prune` 은 `-DryRun` 을 자동 선행** | 파괴적 동작 전에 미리보기를 강제한다(SR-11[SR-11]<!--r314712644277-->) |
| **절대경로를 선언에 적지 않는다** | 장치마다 경로가 다르다(SR-14[SR-14]<!--r561515173240-->) |
| **배포본을 직접 고치지 않는다** | 다음 동기화에 덮인다(overwrite) — 원본은 이 저장소뿐 |

---

## 5. 다음에 손댈 때 함께 볼 것

- `install.ps1` 을 고치면 **`sync_all.ps1` 의 검증·안내가 따라오는지** 본다([asset_sync 계획서 §1]<!--r793076428541-->).
- 배포 대상을 늘리면 **`manifest.yaml` 등록**을 함께 본다
  ([신규스킬추가](../../../Guide/workflow.md)<!--r306856030345--> 이 정본).
- 반영 확인은 **직접 호출**로 한다 — `/skills` 목록은 근거가 못 된다
  ([`Guide/verify`](../../../Guide/verify.md)<!--r285635143294--> 의 [호출로확인](../../../Guide/verify.md)<!--r648752998348-->).
- **`profiles/` 를 건드리면** [`profile_bootstrap`](../profile_bootstrap/feature_plan.md)<!--r580529733832--> 도 본다 —
  같은 `deploy` Unit 이고 배포 경로가 겹친다.
- **`install/lib/merge_block.ps1` 을 고치면 적용기도 함께 바뀐다** — 배포기와 적용기가 같은 함수를 부른다([DD-TM-05]<!--r739298124456-->).
  [`profile_bootstrap`](../profile_bootstrap/feature_plan.md)<!--r580529733832--> 의 병합 결과도 확인한다.

---

## 변경이력

- **2026-11-23 (Q-523)** — [Phase 14](feature_task/phase_14.md)<!--r232019503661--> 를 열고 닫았다(완료 809차) — 설치 스크립트 다섯의 첫 줄 `#requires -Version 7.0` · Windows PowerShell 5.1 은 지원하지 않음(요구 SR-12 · 시험 `tests/test_powershell_help.py`) · 계획은 [Q-523 계획서](../../../Works/powershell51_parse_failure/work_plan.md)<!--r677443126089-->.

- **2026-11-20 (Q-507)** — [Phase 12](feature_task/phase_12.md)<!--r268294084044--> 을 열고 닫았다(완료 785차) — 미등록 자산 걷기가 «장치가 남기는 이름»(`.DS_Store` · `._*` · `Thumbs.db` · `desktop.ini`)과 숨김 속성만 건너뛰고 그 밖의 점 이름은 센다(설계 DD-TM-01 · 시험 `tests/test_validate_exit_code.py`) · 계획은 [Q-507 계획서](../../../Works/deploy_dotname_q507/work_plan.md)<!--r445876367556-->.

- **2026-11-19 (Q-497)** — [Phase 11](feature_task/phase_11.md)<!--r490799480535--> 을 열고 닫았다(완료 781차) — 미등록 자산 걷기가 숨김 파일(점 이름 마디 · 숨김 속성)을 세지 않는다(설계 DD-TM-01 · 시험 `tests/test_validate_exit_code.py`) · 조율은 [묶음 2 계획서](../../../Works/deploy_codex_q497_q502/work_plan.md)<!--r248732924534-->.

- **2026-11-19 (Q-481)** — [Phase 10](feature_task/phase_10.md)<!--r461085564964--> — 배포기 `-Validate` 가 규칙이 맡는 자산 폴더 아래 어느 규칙에도 들지 않는 파일을 «미등록 자산» 결손으로 센다(설계 DD-TM-01 · 시험 계획 IT-45 · 시험 `tests/test_validate_exit_code.py`) · 조율은 [묶음 2 계획서](../../../Works/deploy_export_q481_q488/work_plan.md)<!--r472629281830-->.

- **2026-11-19 (Q-479)** — [Phase 09](feature_task/phase_09.md)<!--r151647614729--> — 배포기 `-Validate` 가 결손을 세어 끝에서 종료 코드로 · `sync_all.ps1` 이 그 값을 넘겨받는다(설계 DD-TM-01 의 «-Validate» 계약 · 시험 `tests/test_validate_exit_code.py`) · 조율은 [Q-479 계획서](../../../Works/validate_exit_code_q479/work_plan.md)<!--r229047495254-->.

- **2026-11-14** — [Phase 08](feature_task/phase_08.md)<!--r478134968074--> — Claude 가 아닌 CLI 의 전역 지침 조각에 «저장소 루트의 `CLAUDE.md` 를 먼저 연다» 한 줄 · `implements` 에 [DD-TM-13]<!--r820958177023--> · `source:` 에 `directives/`(묶음 `W16` · `Q-430`).

- **2026-09-26 (소급)** — **계획서가 가리키지 않던 Phase 4건을 보충한다**(`Q-280`) — 그 Phase 들이 변경 때 이 목록에 오지 않았다.
  **Phase 는 세우지 않았다** — 기록 보충이다. 날짜는 각 Phase 제목의 것이고, 제목에 없으면 그 파일이 처음 커밋된 날이다. 경위: [`phase_plan_link`](../../../Works/phase_plan_link/work_plan.md)<!--r751056622628-->
  - [Phase 2](feature_task/phase_02.md)<!--r607908824667--> — 설계 항목을 가리킨다 (2026-08-17)
  - [Phase 3](feature_task/phase_03.md)<!--r715599507293--> — `install.ps1` 이 규격 저장소 링크를 만들어 준다 (2026-09-08)
  - [Phase 4](feature_task/phase_04.md)<!--r888503771997--> — 사본에서 닻을 참조로 낮춘다 (2026-09-09)
  - [Phase 5](feature_task/phase_05.md)<!--r621034924149--> — 쓰기 자리를 `Write-TextExact` 로 모았다 (2026-09-09)

- **2026-09-26 (2차)** — `source:` 에 `install/lib/` 를 더했다 — [Phase 06](feature_task/phase_06.md)<!--r367494709266--> 이 만든 공용 함수의 자리인데 근거로 걸려 있지 않아, 그것이 바뀌어도 이 계획서가 불리지 않았다(사용자 결정). §5 에 «적용기도 같은 함수를 부른다» 한 줄. **Phase 는 세우지 않았다** — 코드가 아니라 근거 선언만 바꿨다.

- **2026-09-26** — [Phase 07](feature_task/phase_07.md)<!--r276698982779--> — 2026-09-18 macOS 적용(`ac85e60d`)을 뒤늦게 기록했다. 배포기가 POSIX 에서 symbolic link 를 만들고 홈을 `$HOME` 으로 푼다. CLI 별 방식 표와 용어를 플랫폼별로 고쳤다.

- **2026-09-15** — [Phase 06](feature_task/phase_06.md)<!--r367494709266--> — merge-block 이 마커 밖을 바이트 그대로 둔다. 인식 · 교체를 공용 함수(`install/lib/merge_block.ps1`)로 빼고 bash 판을 바이트 위치로 잘라 붙이게 고쳤다. `implements` 에 [DD-TM-05]<!--r739298124456--> 를 더했다.

- **2026-08-01** — 최초 작성. 체계 **v7.22** 에 따라 **배포기를 키우는 자리**로 신설했다.
  **`profile_bootstrap` 과 같은 Unit 의 두 번째 묶음이다** —
  앞은 «새 장치에서 규약을 재현», 이쪽은 «자산을 CLI 로 내보내기» 로 대상이 갈린다.
  **관련 `Works/` 3건을 옮기지 않았다** — 전부 종료된 issue 이며,
  박제를 갱신형 폴더에 넣으면 수명주기가 어긋난다. 과거는 링크로 잇는다.

---

## 📖 용어 요약표 ([WP-17]<!--r615032407641-->)

| 용어 | 쉬운 설명 |
|------|-----------|
| 래퍼(wrapper) | 다른 스크립트를 불러 한 사이클로 묶는 스크립트 |
| junction | 윈도우의 폴더 링크 — 원본을 고치면 즉시 반영된다. macOS·Linux 에서는 symbolic link 가 같은 자리를 맡는다 |
| merge-block | 남의 설정 파일에 우리 블록만 안전하게 끼워 넣는 마커 구간 |
| 멱등(idempotent) | 여러 번 실행해도 결과가 같은 성질 |
| stale 배포물 | 원본에서 사라졌는데 배포처에 남아 있는 것 |
| 박제 | 종료 시 굳혀 더 고치지 않는 문서 |
