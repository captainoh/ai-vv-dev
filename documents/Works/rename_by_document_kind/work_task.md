---
type: log
updated: 2026-08-16
status: draft
---

# 문서 종류에 맞춘 개명 — 진척

| 항목 | 내용 |
|------|------|
| **계획서** | [`work_plan.md`](work_plan.md) |
| **보고서** | [`walkthrough.md`](walkthrough.md) |
| **성격** | **조율형** — 자리 여섯. 조율표는 계획서 §4 |

> **이 문서가 쓰는 기호**(체계 §0.2): 🟡 **진행 중** · 🟢 **끝남** — 상태 표시 전용

---

## 1단 — 관용 🟢

- [x] **A** 코드 관용 → [`doc_checker` Phase 90](../../Implementation/rule_monitoring/doc_checker/feature_task/phase_90.md)
- [x] **B** 계약 관용 → [`relation_checkers` Phase 85](../../Implementation/rule_monitoring/relation_checkers/feature_task/phase_85.md)
- [x] 검증 **V2** — 세 저장소가 **전부** 통과 · **V3** 회귀 시험 314건

## 2단 — 개명 🟢

- [x] **D** `ai_agent_skills/documents` — 파일 158 · 폴더 15 · 링크 1,137
- [x] **E1** `triangle_game` **top** — 파일 62 · 폴더 10 · 링크 353
- [x] **E2** `triangle_game` **prefix 둘** — 파일 4 · 폴더 2
- [x] **F** `md_to_video` — 파일 37 · 폴더 3 · 링크 88
- [x] 교차 저장소·`session_handoff` 링크 — 손으로 **10건**
- [x] `pull` 로 분기 확인 — 원격 둘이 **각 1커밋** 앞서 있었다(충돌 3건)
- [x] **E3** push-back — `supabase2` `4803cdc` · `firebase_proj` `7b739fa` · **V7 통과**
- [x] 검증 **V1**(`검사 E3` 0건 · 세 저장소) · **V5**(rename 64+13건) · **V9**(세 루트)

## 3단 — 회수

- [ ] **A** 옛 이름 분기 제거 · **B** 계약 정리
- [ ] **C** skill 5건 → [`doc_procedure` Phase 08](../../Implementation/Skills/doc_procedure/feature_task/phase_08.md)
- [ ] **G** 체계 규칙 파일 **평문 93건** · `Guide`·`SDD` 의 이름 언급 — 변경이력 구역은 제외
  - [x] **지금 거짓이 된 서술 넷은 먼저 고쳤다** — 아래 참조
- [ ] 검증 **V4**(잔재 0) · **V6**(`검사 L4` 가 잡는다 — **마감선**)

---

## 진척 기록

- **2026-08-16 (6차)** — **2단을 닫았다** — push-back 둘이 나갔다.
  `supabase2` `a63b368→4803cdc` · `firebase_proj` `ef4d2c6→7b739fa` · `origin/main2` `8212336→5aa1c66`.

  | 무엇 | 결과 |
  |---|---|
  | `pull` 분기 | 원격 둘이 **각 1커밋** 앞섬 — 지난 왕복의 병합 커밋 |
  | 충돌 | `backend` 2 · `hosting` 1 — **전부 우리 개명 대 저쪽 옛 이름**. 우리 쪽을 취했다 |
  | **되살아난 옛 파일** | `Unit_Task.md` 둘이 병합으로 **다시 생겼다** — 지웠다 |
  | **V7** | 🟢 `{System_Design => SDD}` · `{Unit_Task.md => module_task.md}` — **rename 으로** 나갔다 |
  | fast-forward | 🟢 원격 tip 이 split 의 조상 — 강제 밀어넣기 없음 |

  **라벨 보수가 두 번 더 필요했다** — 앞선 보수기가 세 갈래를 놓쳤다:
  **subtree 루트**(3) · **경로형 라벨**(37) · **이름만 쓴 라벨**(62) · 문장형(7).
  🔴 **`subtree pull` 이 그것을 드러냈다** — 저쪽 옛 이름과 충돌해야 눈에 띄었다.

- **2026-08-16 (5차)** — **개명이 결함 셋을 드러냈다.** 셋 다 개명이 만든 것이 아니라
  **개명이 없었으면 안 보였을** 것이다.

  | 무엇 | 어디 |
  |---|---|
  | 링크 라벨 **111건**이 없는 파일 이름을 부르고 있었다 | 세 저장소 |
  | 신선도가 **자기 참조**라 `source: documents/` 는 영영 STALE | `check_doc_staleness.py` |
  | `triangle_game` 의 `source:` 깊이 **2건**이 틀렸다 | `doc_system_migration` |

  **신선도 결함이 가장 무겁다** — 기준선을 그 폴더 «안에» 쓰므로 쓰는 순간 무효가 된다.
  붉은 시험을 먼저 쓰고 고쳤다(**315건** 통과). 경위는 [Phase 90](../../Implementation/rule_monitoring/doc_checker/feature_task/phase_90.md).

- **2026-08-16 (4차)** — `doc-trace` 세 갈래로 **코드 변경의 뒤 문서화**를 밟았다(`hook H3`).
  **이름 언급과 「지금 거짓이 된 서술」을 갈랐다** — 앞엣것은 Phase G(3단),
  뒤엣것은 **즉시** 고친다. 거짓이 된 서술을 미루면 다음 사람이 그것을 믿는다(작업 원칙 `[21]`).

  | 어디 | 무엇이 거짓이 됐나 |
  |---|---|
  | `Guide/system_internals.md` | *"진입점 이름 `Work_Task.md` 를 «유지»한다 — 바꾸면 셋이 깨진다"* |
  | `Guide/system_internals.md` | `검사 L4` 가 보는 이름을 **둘로** 적고 있었다 |
  | `SDD/…/02_overview.md` | `TASK_FILES` 를 **`Unit_Task` 계열만** 으로 적었다 · `검사 W11` 판정 범위 |
  | `SDD/…/03c_hook_code.md` | 앞 문서화 판정을 `implementation_plan.md` **한 이름**으로 |

- **2026-08-16 (3차)** — **2단 개명을 저장소 셋에서 끝냈다**(push-back 제외).
  파일 **261** · 폴더 **30** · 링크 **1,578**. `검사 E3` 는 세 저장소 **0건**.
  **대응표가 자기 자신을 치환당했다** — 보수기가 그 파일을 제외 목록에 안 넣어
  표의 왼쪽 열이 오른쪽으로 덮였고, 항등식이 되어 **루트 간 링크 40건이 조용히 안 고쳐졌다.**
  `relink_docs.py` 가 **그 함정을 주석으로 경고하고 있었다**(경위 → 보고서 §1).

- **2026-08-16 (2차)** — **1단 관용 완료.** 코드 아홉 자리 · 계약 트리거 넷 ·
  회귀 시험 **314건 + 관용 시험 6건**. 세 저장소가 전부 통과했다(V2).

- **2026-08-16** — 착수. 조율형 3종과 Phase 파일 셋을 세웠다.
