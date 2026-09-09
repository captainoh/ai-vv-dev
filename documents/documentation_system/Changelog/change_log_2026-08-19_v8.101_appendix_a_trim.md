---
type: changelog_entry
updated: 2026-08-19
status: reviewed
tag: t426059078267
---

# 2026-08-19 · v8.101 — 부록 A 를 A-1·A-5 로 줄였다

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **대상** | 체계 부록 A · `Project_Task` 예정 7 |
| **색인** | [체계 변경이력](../CHANGELOG.md)<!--r562333878984--> |
| **성격** | **박제** — 그때의 사실이다. 고치지 않는다(작업 원칙 [WP-21]<!--r476959438020-->) |

---

**부록 A 는 「체계 규칙이 이 작업공간에 어떻게 적용됐나」만 담는다**(2026-08-19 사용자 결정).

| 절 | 처리 |
|:-:|---|
| A-1 프로젝트 분류 · A-5 작업 원칙 접점 | 🟢 **남는다** |
| A-2 저장소 topology 결정 | **옮겼다** — `triangle_game/documents/Decisions/0003_repo_topology_subtree.md` |
| A-3 파생 요약층 정리 | **지웠다** — 실측 둘이 `Dev_Wiki` ADR 에 그대로 있다 |
| A-4 마이그레이션 대상 | **지웠다** — `Project_Task` 예정 7 과 **두 벌**이었다 |

### 세 축으로 갈랐다

**결정 근거는 `Decisions/`, 앞으로 할 일은 `Project_Task`, 적용 사례만 부록에.**
A-2 는 «체계의 결정» 이 아니라 **그 제품의 결정**이라 `triangle_game` 으로 갔다.

### 지우기 전에 확인했다

| 무엇 | 어디에 남아 있나 |
|---|---|
| A-3 「낡은 노트 42%」·「20:16」 | `Dev_Wiki/documents/Decisions/0001_pass_a_freeze.md` |
| A-4 대상 표 | 예정 7(남은 것) · 완료 이력(끝난 4건) |

### 번호를 재사용하지 않는다

A-2·A-3·A-4 를 **비워 둔다.** 옛 기록이 그 번호로 가리키고 있고,
그중 `Analysis/output_format_token_cost.md` 는 **박제라 고칠 수 없다.**

**어느 검사도 그 자리를 보지 않는다** — `검사 R2` 는 `§N` 꼴만 보고 「부록 A-4」는 그 모양이 아니다.
그래서 이 로그가 그 사실을 남긴다.

### 저장소를 넘는 링크는 평문이다

`triangle_game` 은 별개 git 저장소라 상대경로 링크가 `검사 E3` 를 부른다.
`doc_checker` 계획서와 부록 A-1 모두 **링크 강등**으로 적었다.

경위: [Phase 131](../../Implementation/documentation_system/doc_rules/feature_task/phase_131.md)<!--r122455023056-->
