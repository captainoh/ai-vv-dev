---
type: work_task
updated: 2026-09-07
status: closed
tag: t904023326668
---

# 설정 열쇠를 «유도» 한다 — 진척

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **계획** | [work_plan.md](work_plan.md)<!--r620186946781--> |
| **조율** | [phase_204](../../Implementation/rule_monitoring/doc_checker/feature_task/phase_204.md)<!--r814505833525--> |

> **이 문서가 쓰는 기호**: 🟢 **끝남** · ⬜ **아직**

---

## 단계

| 단 | 무엇 | 상태 |
|:-:|---|:-:|
| 0 | 착수 실측 | 🟢 |
| 1 | 코드 — 열쇠 유도 | 🟢 |
| 2 | 시험 — 오라클 교체 | 🟢 |
| 3 | 문서 셋 | 🟢 |
| 4 | 검사·마감 | 🟢 |

## 0단 — 착수 실측 🟢 (2026-09-07)

- 재현했다 — `task_stale_days`·`doc_system_version` 이 **한 줄도 안 나온다**
- 규격 근거를 확인했다 — `SDD` §5.3 「담는 것은 전부 낸다」 · `SR-72` 검증 칸 「전수」
- 🔴 **시험도 같은 결함**을 가졌음을 찾았다 — 오라클이 손으로 적은 목록이다

## 1단 — 코드 🟢 (2026-09-07)

- `CONFIG_EXTRA_KEYS` · `config_keys()` · `edition_origin()` · `_fmt_value()` 신설
- `rows` 를 `config_keys()` 에서 유도한다 — 손으로 적지 않는다
- `ORIGIN_ABSENT`(「없다 — 모름」) 신설 — 「상태」 축에는 기본값이 없다

## 2단 — 시험 🟢 (2026-09-07)

- `KEYS = C.config_keys()` — 오라클을 출력과 **한 목록**으로 묶었다
- 시험 둘을 더했다 — 「상태」 축 출처 · 목록을 손으로 안 적는지
- 🔴 `test_기본값만이면_전부_코드_기본값이다` 가 깨졌다 — 자세한 것은 walkthrough §1.2

## 3단 — 문서 셋 🟢 (2026-09-07)

- `Guide/adopt_in_new_workspace.md` §4-3 — 셋 → 넷 · 「상태」 축을 갈랐다
- `skills/doc-seed/SKILL.md` §4.1 — `section_marks` 추가 · §5 — 규격버전 기록 단계
- `skills/doc-migrate/SKILL.md` §5 — 설정 절차 신설(언급 **0건**이었다)

## 4단 — 검사·마감 🟢 (2026-09-07)

- 🔴 skill 을 고쳐 **배포 사본이 어긋났다** — `install/sync_all.ps1` 로 재배포했다
- `pytest tests` **1266 통과** · `check_all` 결과는 walkthrough §2

---

## 변경이력

- **2026-09-07** — 착수하고 마감했다. 단계 다섯을 모두 닫았다.

---

## 📖 용어 요약표

| 용어 | 쉬운 설명 |
|---|---|
| 단(段) | 작업을 나눈 **순서 단위** |
| 오라클 | 시험이 **정답으로 삼는 기준** |
| 배포 사본 | copy 방식으로 CLI 쪽에 복사된 skill 파일 |
