---
type: work_task
updated: 2026-09-06
status: draft
tag: t330044044420
---

# 진척 — 진입점 선언 전환

| 항목 | 내용 |
|------|------|
| **진입점** | [계획서](work_plan.md)<!--r802616511092--> |
| **현재 단계** | Phase 1 작성 완료 — **G1 검토 대기** |
| **다음 작업** | **G1 승인 뒤** Phase 2(체계 개정) |
| **차단 요소** | 없음 |

> **이 문서가 쓰는 기호**([체계 §0.2](../../documentation_system/00_notation.md)<!--r786734686802-->):
> ✅ **끝남** · ⬜ **아직** · **G1**~**G6** 은 사용자 검토 지점이다

---

## Phase 1 — ADR 둘 🟡 (2026-09-06 · G1 대기)

- [x] `ADR-DS-0028` — 진입점·종류를 선언으로. 판단 1~9 를 담는다
- [x] `ADR-DS-0029` — SDD 문서 단위의 Unit 종속 해제
- [x] 버린 대안을 남긴다 — 0028 에 여섯, 0029 에 셋 — `type` 다중값 · `entry` 낱말 · `none` 명시 · 원래 type 물려받기
- [x] `relates` 를 단다 — `ADR-DS-0016`·`ADR-DS-0010`·`ADR-DS-0022`
- [x] `Decisions/README.md` 지도에 두 줄
- **G1 — 사용자 검토**: ADR 둘의 결정문과 버린 대안 → 진척은 [Phase 152](../../Implementation/documentation_system/doc_rules/feature_task/phase_152.md)

## Phase 2 — 체계 개정 ⬜

- [ ] 체계 §4.2 필드 표에 `entrypoint` — 값 `file`·`directory`
- [ ] 체계 §4.2.0 에 「`type` 과 축이 다르다」 한 줄
- [ ] 체계 §4.1.1 · §3.15 의 진입점 서술을 선언 기준으로
- [ ] 체계 §3.4 에서 **Unit 종속을 관행으로** 내린다
- [ ] 체계 §4.7.2 **번호 접두에 셋째 경우**를 연다 — 진입점 대응표의 순서
- [ ] 체계 §4.7.5 에 이름 관행 새 꼴 — `00_SDD_<project>` · `NN_SDD_<Unit>`
- [ ] 체계 §4.2.0 에서 `sdd_top` 회수를 **예고**한다(회수는 Phase 6)
- [ ] 변경로그 `Changelog/change_log_2026-09-06_v8.181_entrypoint.md`
- [ ] `doc-place`·`doc-sdd`·`doc-work`·`doc-verify` 갱신
- **§4.7.5 의 「진입점」 행은 여기서 안 지운다** — Phase 5 다
- **G2 — 사용자 검토**: 개정 초안과 변경로그

## Phase 3 — 부착 ⬜

- [ ] `VALID_FIELDS` 에 `entrypoint` 를 **먼저** 받게 한다(검사 F3)
- [ ] 4개 저장소 진입점 **76건**에 선언 — `file` 또는 `directory`
- [ ] 세는 명령을 적어 둔다 — 손으로 세지 않는다
- [ ] V1·V2 확인
- **G3 — 사용자 검토**: 부착 수와 형태별 내역

## Phase 4 — 코드 전환 ⬜

- [ ] `name_shape_ok()` 면제를 선언으로
- [ ] `_section_ids()` 짝 폴더 탐색을 선언으로
- [ ] `_design_id_census()` 의 **경로 의존 한 줄 제거**
- [ ] 검사 D31 의 `SDD_Top.md` 경로 박음 제거
- [ ] SDD 조각 13건을 `type: sdd` 로 · 체계 조각은 `rule_file` 유지
- [ ] 검사 D32 분모를 **대응표 유도**로
- [ ] `name_shape_ok()` 의 `SDD_` 면제를 **`NN_` 접두 뒤까지** 보게 한다
- [ ] `seed_docs.py` 골격에 선언 추가
- [ ] V3·V5·V6 확인 — **전후 비교로 잰다**
- **G4 — 사용자 검토**: V3·V6 전후 대조 결과

## Phase 5 — 이름 규칙 회수 ⬜

- [ ] 체계 §4.7.5 「진입점」 행 회수
- [ ] `FILENAME_TYPES` 의 `SDD_Top.md` 잠금 정리
- [ ] 새 검사 셋 — `file` 중복 · `directory` 짝 없음 · 짝 있는데 선언 없음
- [ ] V4 확인 후 기준선 갱신
- **G5 — 사용자 검토**: 새 검사 셋의 초기 지적 수

## Phase 6 — `sdd_top` 회수 ⬜

- [ ] `HEADER_ROWS` 의 「형태」 요구를 `entrypoint` 조건으로
- [ ] 검사 D10 형태 대조 · D31 지적 자리를 선언 기준으로
- [ ] `VALID_TYPE`·`CHAIN_SERIES`·`DOWN_DOCS` 등에서 `sdd_top` 제거
- [ ] 실물 3건을 `type: sdd` 로
- [ ] V7·V8 확인 — **`triangle_game` 의 W14 한 건이 뜨는 것이 통과 조건**
- [ ] `walkthrough.md` 작성 · `Project_Task` §3 이동 · 예정 `Q-199` 닫기
- **G6 — 사용자 검토**: 마감과 완료 등재

## 범위 밖 — 별도로 등록한다

- `sub/` 재정의·실물 이동 — 경로 **923건**. 별도 `Works`
- 파일 번호와 절 번호 어긋남 **4건** — 예정 `Q-212`

## 변경이력

- **2026-09-06 (4차)** — `G1` 검토에서 **이름 관행의 새 꼴**이 정해졌다 —
  `00_SDD_<project>.md` · `NN_SDD_<Unit>.md`. ADR 둘에 절을 더하고
  Phase 2 에 체계 §4.7.2·§4.7.5 를, Phase 4 에 이름 꼴 면제를 넣었다.

- **2026-09-06 (3차)** — Phase 1 을 마쳤다. ADR 둘과 지도 두 줄. `G1` 검토 대기.

- **2026-09-06 (2차)** — Phase 를 여섯으로 늘리고 검토 지점 **G1~G6** 을 넣었다.

- **2026-09-06** — 착수. Phase 1~5 의 단계 목록을 세웠다.
