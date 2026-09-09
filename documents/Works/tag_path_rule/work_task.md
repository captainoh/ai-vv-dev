---
type: work_task
updated: 2026-08-22
status: closed
tag: t528478998093
---

# 진척 — Tag 경로 규칙 재편

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **현재 단계** | 단계 A~D 완료 |
| **다음 작업** | 없다 — 결과는 [walkthrough](walkthrough.md)<!--r712809825131--> |
| **차단 요소** | 없음 |

> **조율표는 [계획서 §4](work_plan.md) 가 갖는다** — 여기 두 벌로 적지 않는다.  <!--tag:no_check,fixed-->

## 단계 A — 규격 재편 🟢 (2026-08-22)

→ [doc_rules Phase 135](../../Implementation/documentation_system/doc_rules/feature_task/phase_135.md)<!--r160462487290-->

- [x] A-1 `04b_reference.md` 신설 · [체계 §5.3]<!--r578290112078--> 묶음 이관
- [x] A-2 옛 §4.3.1 흡수 · §4.3.2 → §4.3.1 재번호
- [x] A-3 링크만 쓰는 형태 금지 · 경로 세 조항(부착·유지·갱신)
- [x] A-4 [SR-55]<!--r788271081410--> 정합 · [SR-63]<!--r268744601819--> 배포 자산 제외
- [x] A-5 옛 닻 존치 — `Tag.md` `auto` 열을 수동으로
- [x] A-6 체계 판 상승 · `Changelog/` 항목 · 이동 stub([체계 §5.10]<!--r591963742349-->)

## 단계 B — 검사 🟢 (2026-08-22)

→ [doc_checker Phase 137](../../Implementation/rule_monitoring/doc_checker/feature_task/phase_137.md)<!--r679917608474-->

- [x] B-1 Tag 가 링크 표시 글자 안이면 위반 (기대 47건)
- [x] B-2 표지 `§번호` 가 링크인데 열쇠가 없으면 위반 (기대 49건)
- [x] B-3 심은 결함 2 · 정상 3 으로 시험

## 단계 C — 도구 🟢 (2026-08-22)

→ [gen_tags Phase 16](../../Implementation/tag_tool/gen_tags/feature_task/phase_16.md)<!--r913066566384-->

- [x] C-1 `file_index()` 를 전 닻으로 넓힌다
- [x] C-2 부착 신설 — 경로 없음 × 파일 닻 × `documents/`
- [x] C-3 `Tag.md` 에 「종류」 열

## 단계 D — 이행 🟢 (2026-08-22)

- [x] D-1 중첩형 47 평탄화 → V1
- [x] D-2 닻 심기 후 링크만 49 변환 → V2
- [x] D-3 `--sync-refs` 로 241 부착 → V3
- [x] D-4 재번호 파급 96(md 46 · 코드 50) → V5

> 🔴 **기계 치환은 `write_bytes` 로 한다** — `write_text` 는 Windows 에서
> LF 를 CRLF 로 바꿔 전 파일이 diff 에 뜬다(과거 사고 2건).

## 변경이력

- **2026-08-22 (2차)** — 단계 A~D 를 닫았다. 실측·교훈은 [walkthrough](walkthrough.md)<!--r712809825131--> 가 갖는다.

- **2026-08-22** — 최초 작성. 단계 A~D 를 열었다.

> **이 문서가 쓰는 기호**([체계 §1.2]<!--r786734686802-->): 🔴 **가장 자주 틀리는 곳** · ⬜ **아직** · 🟢 **끝남**
