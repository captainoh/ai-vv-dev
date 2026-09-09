---
type: completed_entry
updated: 2026-09-01
status: reviewed
tag: t414652450486
---

# 398차 — 갖춰야 할 설정 파일이 빠졌나를 잰다 · `검사 D35` (2026-09-01)

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **구간** | [391~420차](../completed_391_420.md)<!--r479231018917--> |
| **경위** | [Phase 186](../../Implementation/rule_monitoring/doc_checker/feature_task/phase_186.md)<!--r382235227382--> |
| **대기열** | 예정 `Q-184` 를 이 항목으로 닫았다 — 닻을 승계했다 |
| **성격** | 그때의 사실이다. 날짜·수치·판정을 뒤에 고치지 않는다 |

---

> **이 문서가 쓰는 기호**([체계 §1.2](../../documentation_system/010_notation.md)<!--r786734686802-->):
> **가장 자주 틀리는 곳** 은 🔴 · **되고 있음** 은 🟢

`doc-seed` 가 *「손으로 둘 것은 둘」* 이라 안내하는데 **따랐는지 아무도 재지 않았다.**

## 실측

| 저장소 | `.gitattributes` | `change_contract` | `.surface_check` | `D35` |
|---|:--:|:--:|:--:|--:|
| `ai_agent_skills` | 있다 | 있다 | 있다 | **0** |
| `md_to_video` | 있다 | 있다 | 있다 | **0** |
| `triangle_game` | 없다 | 있다 | 없다 | **2** |
| `supabase2` | 없다 | 없다 | 없다 | **3** |

**세는 규칙**: 각 저장소 루트(계약은 `documents/` 아래)에서 파일 존재를 센다.

## 🔴 셋의 실패 양상이 다르다

| 빠진 것 | 무엇이 일어나나 |
|---|---|
| `.gitattributes` | **오류를 쏟는다** — 줄끝 |
| `change_contract.yaml` | **조용히 일부만** 돈다 — 공통 규칙만 |
| `.surface_check.json` | **고칠 때만** 운다 |

그래서 *「검사가 꺼진다」* 하나로 묶을 수 없다. 메시지를 자리마다 적었다.

## 🔴 실측을 한 번 잘못 읽었다

착수 전 분석에서 *「`.gitattributes` 가 없어도 `E5` 가 0건이니 «예방» 이다」* 로 판단했다.
**출력을 거르는 패턴이 틀려 «빈 결과» 를 0으로 읽은 것**이었다.

| 저장소 | `.gitattributes` | `E5` |
|---|:--:|--:|
| `ai_agent_skills` · `md_to_video` | 있다 | **0** |
| `triangle_game` | 없다 | **239건** |
| `supabase2` | 없다 | **85건** |

**완벽히 상관한다** — `doc-seed` 의 *「없으면 오류로 쏟아진다」* 가 원래 맞았다.
계획했던 「`doc-seed` 갱신 둘」 중 **하나가 취소**됐다.

🔴 **빈 출력과 0은 다르다.**

## 등재할 자리가 다섯이었다

`UNIVERSAL_CODES` → `CODE_DESC` → `CODE_ORDER` → 문서 셋(체계 §5.6 · `doc-verify` · `doc-work`)
→ `system_internals` 의 범위 표기.

**`검사 D3` 이 문서 쪽 셋을 잡아 줬고**, 코드 쪽 둘은 **출력이 안 나와서** 알았다.

## `doc-migrate` 는 손대지 않았다

그 skill 은 설정을 한 번도 언급하지 않지만 **마무리에서 `check_all` 을 부른다** —
`D35` 가 그 자리에서 걸린다. 같은 목록을 세 곳에 두면 갈라진다(SSOT).

## 남은 것

🟡 **`doc-seed` 를 고쳐 copy 배포본이 어긋났다** — `install/sync_all.ps1` 재배포가 필요하다.
`pytest tests` 는 그 한 건만 빨갛고 **1,085 passed** 다.
