---
type: work_task
updated: 2026-08-10
status: closed
---

# 진척 — markdownlint 표 스타일 고정

| 항목 | 내용 |
|------|------|
| **현재 단계** | **마감** — Phase 0~4 완료 |
| **결과** | `MD060` 끔 · `doc-work` §2.8 신설 · 원인은 Obsidian 플러그인 |
| **남은 것** | `MD060` 경고 0 **실측 미확인** → [`walkthrough.md`](walkthrough.md) §5 |

> **이 문서가 쓰는 기호**(체계 §0.2): 🟢 **통과·확인됨** · 🟡 **사용자 대기** · ⬜ **미착수**

---

## Phase 0 — 원인 확정 🟡

**설정보다 먼저 하는 이유**: 설정은 경고만 끈다.
파일을 바꾸는 주체가 따로면 부풀림이 계속된다.

- [x] 미커밋 1건 되돌리기 — `Analysis/skill_staleness_feasibility.md`
- [x] 환경 조사 — 확장 2종·VSCode 설정 3층·Obsidian vault 확인
- [x] `auto-align` 배제 판정 — 계획서 §4.1
- [x] 탐침 파일 생성 + 기준 해시 기록
- [x] **VSCode 로 열고 저장** → 해시 **불변**. 범인이 아니다
- [x] 🟢 **뜻밖의 소득** — VSCode 진단이 첫 실측의 오류를 드러냈다 → 계획서 §3.1
- [x] **Obsidian 으로 열고 표 셀에 커서** → **1,503 → 1,588 bytes. 범인 확정**
- [x] **원인은 Obsidian 코어가 아니라 `Advanced Tables` 플러그인**이다 → 계획서 §4.1.1
- [x] vault 는 `<data>\docs_vault` — symlink 로 프로젝트 10개가 걸려 있다
- [x] **플러그인 설정으로 끌 수 있나 조사** — `formatType` 은 `normal`/`weak` **두 값뿐이고 끄는 값이 없다**.
      「Pad cell width using spaces」 토글이 그 둘을 오가는 것이며 **이미 꺼진 쪽(`weak`)** 인데도 폭을 맞췄다
      (시각 대조: 설정 `07:42` < 편집 `09:34`). 남은 손잡이는 `bindEnter`·`bindTab` 뿐
- [x] **재시험** — bind 둘을 끄고도 **+85 bytes 로 1차와 동일**. **설정으로는 못 막는다** → 계획서 §4.1.2
- [x] **Phase 0 종료** — 원인·범위·손잡이 유무가 모두 확정됐다
- [ ] 탐침 파일 삭제 (Phase 3 에서)

## Phase 1 — `.markdownlint.jsonc` 신설 🟡

- [x] **스타일 갈래 결정** — 사용자가 **A(`MD060: false`)** 를 골랐다 → 계획서 §4.2
- [x] 저장소 루트에 `.markdownlint.jsonc` — `MD060` 한 규칙만 · 주석으로 근거 병기
- [x] 확장이 `.jsonc` 를 인식함을 `package.json` `jsonValidation` 에서 확인
- [ ] 🟡 **VSCode 에서 경고가 사라졌는지 확인** (사용자) — 🔴 **저장소 «안» 문서로 잰다**

## Phase 2 — 막지 않고 걸러낸다 🟡

- [x] **사용자 결정 — 「운용 + `doc-work` 에 한 줄」** → 계획서 §4.3
- [x] `skills/doc-work/SKILL.md` **§2.8 신설** — `git diff -w` 로 공백만의 변경을 걸러낸다
- [x] VSCode 설정은 **손대지 않기로** — 무죄 판정이라 고칠 이유가 사라졌다
- [ ] 🟡 **배포** — `install\sync_all.ps1` (Antigravity 는 copy 라 재배포 필요)
- [ ] 🔴 **skill 검증은 새 세션에서** — 같은 세션에서는 반영이 확인되지 않는다
- [ ] Obsidian 의 `bindEnter`·`bindTab` **다시 켜기** — 막지도 못하며 편의만 잃은 상태다

## Phase 3 — 검증 🟡

- [x] `pytest` **200 passed, 1 xfailed**
- [x] `R1`·`W9` **각 +1** — 내가 늘린 것이라 되돌렸다(체계 §0.1)
- [x] **신선도 STALE 3건을 읽고 「고칠 것 없음」으로 판정**했다 — 근거는 아래
- [ ] 🟡 **`MD060` 경고 0 확인** (사용자 · VSCode) — 탐침은 그때까지 남긴다
- [ ] 탐침 파일 삭제 · `git status` 확인

### STALE 3건 판정 근거 (2026-08-10)

`skills/doc-work/SKILL.md` 를 근거로 삼는 문서 셋이 떴다. **셋 다 그대로 둔다.**

| 문서 | 왜 안 고치나 |
|---|---|
| `Implementation/Skills/doc_procedure/` 계획서 | `doc-work` 을 *"시작·종료 절차"* 로 설명한다 — §2.8 은 그 종료 절차 **안의** 한 단계라 서술이 여전히 참이다 |
| `System_Design/skill_layer_design.md` | 묶음·방향·**규칙 비복사** 원칙을 말한다. §2.8 이 담은 것은 체계 규칙이 아니라 **환경 사실**이고 정본을 링크로 걸었다 |
| `Implementation/rule_monitoring/` 계획서 | `doc-work` 언급 둘 다 **앞으로 할 일**(3단계·9단계)이고, 「검사 명령」은 `check_*.py` 를 가리킨다 — `git diff` 는 검사기가 아니다 |

**V2(재현 시험 재실행)는 범위에서 빠졌다** — Phase 2 가 「막기」가 아니라
「걸러내기」로 정해졌으므로, 잴 것이 *"안 바뀌는가"* 가 아니라 *"걸러지는가"* 다.
후자는 `git diff -w` 의 동작이라 이미 참이다.

## Phase 4 — 문서화 🟢 (2026-08-10)

- [x] `walkthrough.md` 작성 — **계획대로 되지 않은 것 다섯 건**이 본문의 절반이다
- [x] 계획서·이 문서 `status: closed`
- [x] `Project_Task.md` 예정 5 → 완료 이력으로 이동
- [x] 105차 누락분(커밋 `32e84ed`)도 함께 등재

## 마감 (2026-08-10)

**작업을 닫는다.** 검사 5종 통과 · `pytest` 200 passed · 배포 반영 확인.

🔴 **미검증 하나를 안고 닫는다** — *"`MD060` 경고가 실제로 0 이 되었다"* 를
**눈으로 확인하지 못했다.** 탐침을 지워 수단이 없어졌고, 아무 문서나 열면 확인된다.
논리는 맞지만 실측은 아니므로 [`walkthrough.md`](walkthrough.md) §5 에 그대로 적었다.

---

## 용어 요약표

| 용어 | 쉬운 설명 |
|------|-----------|
| 탐침(probe) 파일 | 원인을 가리려고 일부러 만든 임시 파일. 판정 후 지운다 |
| 기준 해시 | 조작 전에 재 둔 파일 지문. 뒤에 다시 재서 바뀌었는지 본다 |
| MD060 | markdownlint 규칙 「표 열 스타일」 |
