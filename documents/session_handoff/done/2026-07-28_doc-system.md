---
type: runbook
updated: 2026-07-28
status: closed
tag: t931676317867
---

# 세션 런북 — 2026-07-28 · 문서 체계

> [!IMPORTANT]
> **휘발성 문서다.** 재개에 필요한 것만 담는다.
> **결정·이력·측정값은 여기 없다** — 프로젝트 문서에 있다(§3).
> 작업공간 루트는 git 저장소가 아니라 **백업이 없기 때문**이다
> (규칙: `ai_agent_skills/documents/documentation_system.md` §1.4).

> [!NOTE]
> **2026-07-29 완료 판정 — 닫는다** (체계 §2.4 · v7.11 절차의 **첫 적용**)
>
> | 남긴 일 | 판정 근거 | 판정 |
> |---|---|---|
> | 문서 체계 **skill 화** | `ai_agent_skills/documents/Project_Task.md` **「완료」** | ✅ **완료** |
> | **`supabase2` 흡수** | `triangle_game/documents/Project_Task.md` **「예정」 1번** | ❌ 미완료 |
>
> **부분 완료지만 닫는다** — 미완 항목이 `Project_Task.md` 예정에 **계획서 링크와 함께** 있어
> 이 파일 없이도 재개할 수 있다(§1.4 «부분 완료라도 닫을 수 있다»).
>
> ⚠️ **이 파일은 옛 형식이다** — `session:` 이 프로젝트가 아니라 `CLI / 주제`이고 **두 프로젝트에 걸쳐** 있다.
> v7.11 이 *"프로젝트마다 파일 하나"* 로 정한 이유가 이 케이스다.
> **과거 파일을 새 규칙에 맞춰 쪼개지 않는다** — 그러면 그때의 사실이 바뀐다(`[21]`).

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **다음에 할 일** | ~~🔴 **`supabase2` 흡수** — 계획서 §2 의 **결정 2건**부터~~ → **미완. 정본은 `triangle_game/documents/Project_Task.md` 예정 1번** |
| **그다음** | ~~문서 체계 **skill 화** — 계획서 검토부터~~ ✅ **2026-07-29 완료** → [walkthrough](../../ai_agent_skills/documents/Works/skillization/walkthrough.md) |
| **차단 요소** | 없음 |
| **커밋** | ✅ **전부 완료** — 세 저장소 모두 clean (§4) |
| **세션 종료** | 2026-07-28 · 이 문서는 **더 이상 갱신하지 않는다** |

---

## 1. 재개

```powershell
cd <workspace>
claude --resume        # 또는 --continue
```

> 세션은 **디렉토리별로 저장**되므로 다른 위치에서 열면 목록에 안 보인다.

---

## 2. 🔴 내일 첫 순서

### ① `supabase2` 흡수 — 계획서 §2 의 **결정 2건**

**계획서**: `triangle_game/documents/Works/backend_absorption/implementation_plan.md`
실사·절차·검증은 다 적혀 있다. **막힌 것은 결정 둘뿐이다.**

| 결정 | 무엇을 고르나 |
|------|---------------|
| ① **stub 누적 방침** | 승격이 **약 27건** 예상 — 전부 남길까 / 한 파일로 모을까 / 승격을 줄일까 |
| ② **`cd backend` 규칙 위치** | ps1 **13개**가 경로를 가정한다 — 스크립트가 유도할까 / 사람이 지킬까 / 래퍼를 둘까 |

> 정해지면 Phase 1(흡수)은 `firebase_proj` 에서 검증된 순서 그대로다.
> 도구: `triangle_game/tools/sync_subtree.ps1 -Prefix backend`

### ② 문서 체계 **skill 화** — 진행 예정

**계획서**: `ai_agent_skills/documents/skillization_plan.md` — **검토 대기 상태**

| | 내용 |
|---|---|
| 제안 | skill 4개(`doc-work` · `doc-place` · `subtree-absorb` · `doc-verify`) + 공용 `check_docs.py` |
| 착수 순서 | `check_docs.py` → `doc-work` → `doc-place` → `subtree-absorb` |
| **먼저 볼 것** | 계획서 **§7 검토가 필요한 판단 4건**(개수 분할 · 다른 CLI 배포 · 커밋 훅 여부) |

> **`subtree-absorb` skill 은 `supabase2` 흡수 *전에* 만드는 편이 낫다** —
> 흡수하며 바로 쓰이고, 이번에 실측한 함정 4건이 아직 생생하다.

---

## 3. 이 세션의 결과는 **어디에 있나**

여기 옮겨 적지 않는다. 아래가 정본이다.

| 무엇 | 어디 |
|------|------|
| 문서 체계 규칙 (**v7.4 확정**) | `ai_agent_skills/documents/documentation_system.md` |
| skill 화 계획 | `ai_agent_skills/documents/skillization_plan.md` |
| `triangle_game` 이력·예정 | `triangle_game/documents/Project_Task.md` |
| `hosting` 흡수 경위·함정 | `triangle_game/documents/Works/hosting_absorption/walkthrough.md` |
| 문서 마이그레이션 경위 | `triangle_game/documents/Works/doc_system_migration/` |
| `supabase2` 흡수 계획 | `triangle_game/documents/Works/backend_absorption/implementation_plan.md` |

---

## 4. 커밋 상태 — ✅ **전부 커밋됨**

| 저장소 | 마지막 커밋 | 미커밋 |
|--------|-------------|:---:|
| `triangle_game` | `e754a39` Plan: supabase2 absorption; update Project_Task | **0** |
| `ai_agent_skills` | `765b82a` v7.4: workspace-scoped session handoff; skillization plan | **0** |
| `Dev_Wiki` | `f6a1466` Exclude firebase_proj (absorbed into triangle_game) | **0** |

> **이 런북 자신은 git 밖이다** — 작업공간 루트는 저장소가 아니다(체계 §2.4).
> 그래서 여기에 영속 가치가 있는 것을 담지 않는다. 정본은 §3 이 가리킨다.

### 되돌릴 지점

| 태그 | 무엇 이전 |
|------|-----------|
| `pre-absorb-hosting` (`a94bad8`) | `firebase_proj` 흡수 이전 |
| `pre-doc-migration` | ⚠️ **만들지 않았다** — 문서 마이그레이션 이전은 `a925cf8` 커밋 |

---

## 5. 손에 익혀 둘 것 — 이번에 만든 도구

```powershell
cd triangle_game
python tools\update_metrics.py --check        # 수치가 낡았나
python tools\harvest_glossary.py              # 용어 후보 수확
.\tools\sync_subtree.ps1                      # subtree 상태
.\tools\sync_subtree.ps1 -Action Deploy       # 안전 배포
```

---

## 6. ⚠️ 함정 (이번에 실제로 밟은 것)

| 함정 | 대응 |
|------|------|
| **손으로 센 수치는 조용히 틀린다** | 접점을 "3곳"으로 적었는데 실제 **5곳**. `metrics.md` §5 가 정본 |
| `Everything up-to-date` 는 **미시험**일 수 있다 | 변경을 커밋한 뒤 보내야 왕복이 검증된다 |
| push-back 대상이 **로컬 작업 사본이면 거부**된다 | 원격 URL 로 |
| `git log -- <prefix>` 로는 **이력이 안 보인다** | `git log <merge>^2` |
| 루트에서 `firebase deploy` → **remoteconfig 가 나간다** | `cd hosting` 또는 스크립트 |

---

## 📖 용어 요약표 ([17])

| 용어 | 쉬운 설명 |
|------|-----------|
| 휘발성 | 세션이 끝나면 가치가 사라지는 정보. 잃어도 아깝지 않다 |
| stub | 내용 없이 "진짜는 여기 있다"만 적어 둔 자리표시 문서 |
| 승격 | 문서를 하위 Unit 에서 제품 단위로 올리기 |
| push-back | 통합 저장소의 하위 디렉토리를 원래 저장소로 되돌려 보내는 것 |
| skill | AI 가 **필요할 때 불러 쓰는 절차 묶음**. 매 세션 로드되지 않는다 |
