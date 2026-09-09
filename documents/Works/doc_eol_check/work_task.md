---
type: work_task
updated: 2026-08-28
status: closed
tag: t866239838981
---

# 진척 — 문서의 줄끝을 검사가 보게 한다

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **현재 단계** | **Phase A·B·C 완료** (2026-08-28) |
| **다음 작업** | 없다 — 결과는 [walkthrough](walkthrough.md)<!--r808572276769--> |
| **차단 요소** | 없음 |

> **이 문서가 쓰는 기호**([체계 §1.2](../../documentation_system/010_notation.md)<!--r786734686802-->):
> ✅ **끝남** · ⬜ **아직**

## Phase A — 요구·규격 확장 · 소급 정리 ✅ (2026-08-28)
- [x] `SyRS` `SR-18` 을 「결과」 축까지 넓힌다
- [x] 체계 §5.6 에 `검사 E5` 규격을 세운다 — 판 번호·변경로그 포함
- [x] 소급 1건(`phase_83.md` 작업 트리 CR 2줄) 정리
- [x] 깨진 코드 스팬을 **새 대기열 항목**으로 연다

## Phase B — 생성기의 취약한 읽기 자리 제거 ✅ (2026-08-28)
- [x] `gen_tags.py` 의 `read_bytes().decode()` 자리를 훑는다
- [x] `anchor_by_file()` 의 frontmatter 판정이 CRLF 를 건너뛰지 않게 한다
- [x] 회귀 시험 — 자리는 [gen_tags Phase 27](../../Implementation/tag_tool/gen_tags/feature_task/phase_27.md)<!--r426608920880-->

## Phase C — `검사 E5` 신설 ✅ (2026-08-28)
- [x] 구현 · 등재처 전수 · 시험 셋(LF · CRLF · 혼합)
- [x] 자리는 [doc_checker Phase 170](../../Implementation/rule_monitoring/doc_checker/feature_task/phase_170.md)<!--r460117355138-->

## 변경이력

- **2026-08-28** — 신설. Phase A·B·C 를 열었다.

## 용어 요약표

| 용어 | 쉬운 설명 |
|---|---|
| CR 바이트 | 캐리지 리턴(값 13). Windows 줄끝 `CRLF` 의 앞 글자 |
| 소급 | 이미 있는 문서까지 새 규격에 맞추는 일 |
