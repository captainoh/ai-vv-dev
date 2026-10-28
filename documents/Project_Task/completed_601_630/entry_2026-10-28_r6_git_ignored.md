---
type: completed_entry
updated: 2026-10-28
status: reviewed
tag: t316640173211
---

# 625차 · 2026-10-28 — `검사 R6` 가 git 이 무시하는 빌드 산출물을 소스로 세지 않게 했다(판 `v8.265`)

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **구간** | [601~630차](../completed_601_630.md)<!--r630562673631--> — 색인은 그 문서가 갖는다 |
| **경위** | [doc_checker Phase 263](../../Implementation/rule_monitoring/doc_checker/feature_task/phase_263.md)<!--r762841348702--> — 실측 · 판단 · 계획과 다른 것은 그쪽이 갖는다 |
| **대기열** | `Q-321` — `cloudflare_proj` 세션 인계(2026-10-24). 이 파일이 그 닻을 이어받았다 |
| **성격** | **누적** — 그때의 사실이다. 고치지 않는다(작업 원칙 [WP-21]<!--r476959438020-->) |

---

## 무엇을 했나

**건너뛸 이름 목록에 `build` 만 있어, `dist/` 에 빌드하는 저장소가 산출물을 «검사 범위 밖 소스» 로 셌다.**
처방이 산출물을 `src_dirs` 에 넣으라고 이끌었다.

| 자리 | 무엇 |
|---|---|
| 검사기 | `검사 R6` 가 git 이 보는 파일만 센다(`git ls-files -co --exclude-standard`) · git 밖이면 이름 목록 · 처방에 `.gitignore` 갈래 |
| 설계 · 체계 · skill | [DD-RM-25]<!--r159520905471--> · `051_checks` 의 R6 행 · `doc-verify` 의 R6 처방 — 설계는 사람 검토 |
| 판 | `v8.265` — 이행표: 산출물을 `src_dirs` 에 넣어 피했다면 걷는다 · `.gitignore` 에 넣는다 |

| 실측 | 전 → 후 |
|---|---|
| `cloudflare_proj` | 90 → 3 — 문턱 아래 |
| `triangle_game` · `supabase2` · `md_to_video` | 867 → 431 · 128 → 94 · 64 → 64 — 추적되는 소스는 그대로 |

| 넘긴 것 | 어디로 |
|---|---|
| 따르는 저장소의 남은 R6(진짜 소스 — `triangle_game` 의 `lib/` 등) | 각 저장소 설정의 몫 — 판을 밟을 때 이행표가 알린다 |
