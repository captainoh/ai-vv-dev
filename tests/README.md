# tests/ — 감시 층 회귀 시험

**여기 있는 시험은 대부분 «실제로 났던 결함» 이다.**
docstring 에 날짜와 경위를 적어 둔다 — 무엇을 막고 있는지 모르면
나중에 «쓸데없어 보이는» 시험이 되어 지워진다.

## 돌리기

```bash
python -m pytest tests            # 전부 — 정본이다 (요구 SR-17 의 검증 칸)
python -m pytest tests -q         # 요약만
python tests/mutate.py            # 시험이 «비어 있지 않은가»
```

**`pytest` 가 없으면 시험이 돌지 않는다.**
**도구는 그대로다** — 검사기·hook·생성기는 여전히 **표준 라이브러리만**으로 돈다.
「새 의존성 없음」이 지키려던 것은 *"검사기를 돌리려면 먼저 설치해야 하는 상태"* 이고,
그 선은 지금도 지켜진다. 깨진 것은 **시험 쪽뿐**이라 문장을 그 선에 다시 그었다.

> 🔴 **`unittest discover` 로 돌리지 않는다.** 클래스 밖에 쓴 시험(맨 함수)을
> 그 실행기가 **수집하지 않아** 상당수가 **조용히 빠진 채 `OK` 가 나온다.**
> 부분 실행에는 여전히 쓸 수 있으나 **정본이 아니다**(2026-08-25 · `예정 107`).

## 왜 만들었나

검사기 3종과 hook 4개는 **매 턴 도는 자리**인데 안전망이 없었다.
2026-08-04 에 `H3` 가 **모든 턴에 발화하는** 결함이 났고,
잡은 것은 시험이 아니라 **hook 자신의 오작동**이었다. 운이 좋았다.

각 Phase 의 *"시험 N종"* 은 `Work_Task` 에 적힌 **1회성 합성 시험**이라,
돌린 뒤 버려졌다. 체계가 정한 3분법에서 **「되풀이되는 시험」 칸이 비어 있었다**.

## 무엇을 담나

| 파일 | 대상 | 요구 |
|---|---|---|
| `test_hook_h3.py` | `hooks/session_close_notice.py` | `SR-31` · `SR-33` |
| `test_hook_h2_new_doc.py` | `hooks/doc_check_notice.py` — **신설 환기** | `SR-40` |
| `test_hook_h7.py` | `hooks/session_close_notice.py` — **환기의 이행** | `SR-41` |
| `test_doc_seed_sequence.py` | skill `doc-seed` 5 절의 명령을 글에서 뽑아 빈 저장소에 돌린다 · 파일을 쓰는 줄의 인코딩 | — |
| `test_surface_state_ignored.py` | 장치 설정을 무시 규칙에 넣으라고 시키는 문서 — 표면 검토 상태 파일도 함께 | — |
| `test_check_docs.py` | `scripts/check_docs.py` | `SR-32` |
| `test_integration.py` | **이 장치의 «실제 배포 상태»** | `SR-01`·`SR-02`·`SR-09`·`SR-14` |
| `test_change_contract.py` | `scripts/check_change_contract.py` — 공통 + **고유** 규칙 | `SR-30` |
| `test_eol_write.py` | `scripts/`·`hooks/` 의 파일 쓰기 — **줄끝** | — |
| `test_tag_width.py` | Tag 의 «숨은 번호» 가 폭·식별자 계산에서 빠지나 — 체계 §5.3.1 | — |
| `test_gen_tags.py` | `gen_tags.py` — Tag 사전이 실물을 비추나 · 펜스 제외 · **동기화 범위와 제외 표시** | — |
| `test_check_d15.py` | `검사 D15` — 자릿수 · 하이픈 · 겹친 닻 · 닻 없는 참조 | — |
| `test_ref_marks.py` | [SR-77]<!--r782320190186--> — 표지 사전을 저장소가 넓힌다 · **공용 정밀도**(개수를 적지 않는다) | — |
| `test_indented_anchors.py` | 들여쓴 제목·표를 읽는 앵커 — **결함을 심어** 잰다 · **짝 가드** | `SR-32` |
| `test_anchor_ambiguity.py` | 닻이 **겹친 동안** 생성기가 «안 건드리나» — 승계 창의 손상 | — |
| `test_check_d32.py` | `검사 D32` — 문서 안 절 번호 유일성(겹친 짝 폴더까지) · **범위 좁힘** | — |
| `test_tag_directive.py` | 기계 지시 `tag:` — 파싱 · `no_check`(검사) · `fixed`(갱신) | — |
| `test_tag_path_form.py` | Tag 정규식이 «경로형» 을 읽나 — 검출 넷 · **동작** 하나 | — |
| `test_prefix_retirement.py` | 접두형 → 별명 내포형 이행 · **기록 행·코드 span 대조군** | — |
| `test_check_d16.py` | `검사 D16` — 기록 행의 추적 열쇠 · **죽은 번호 면제** | — |
| `test_hook_h9_repo.py` | hook `H9` — Stop 에서 저장소 단위 검사 · **침묵·기준선 대조군** | `SR-32` |
| `test_check_d24.py` | `검사 D24` — 머리글 표의 «두면 안 되는» 행 | — |
| `test_check_d25.py` | `검사 D25` — 요구가 사슬에서 멎는다 · `D10` 이행표 유무 | `SR-52` |
| `test_check_d29.py` | `검사 D29` — 별명 대조 · **재현율 하한**(지어낸 오배정 셋) · 허용 넷 | — |
| `test_check_d28.py` | `검사 D28` — 층 전용 코드 · **계열 지도의 완전성** | — |
| `test_check_ocd_chain.py` | `D26`·`D27` 신설 · `D10` 집합 대조 · `D21` 두 갈래 · `D25` 의 `OC` 축 | `SR-52` |
| `test_check_r3.py` | `검사 R3` — 소스가 없는 절을 가리킨다 · **축·`tests/` 대조군** | `SR-60` |
| `test_check_markers.py` | `검사 D17`·`D18` — 마커 · 정의 줄 · **박제 면제 대조군** | `SR-55` |
| `test_fence_mask.py` | `fence_mask()` — 인용 안 펜스 · 중첩 · 물결 · `검사 E2` 끝 상태 | `SR-32` |
| `test_surface_candidates.py` | `surface_candidates.py` — 후보 규칙 · **C1 넓히기·O3 뒤집기** | `SR-43` |
| `test_surface_marker.py` | `<!--surface:-->` 마커가 폭·검사에서 빠지나 | `SR-43` |
| `test_gen_surface_prompt.py` | `gen_surface_prompt.py` — 표면 항목만 · 가드 · 방향 · **근거 순서** | `SR-44` |
| `test_check_surface.py` | `check_surface.py` — 층·문서·절 판정 · 증분 · 지문 · 등급 · **규칙 자리** | `SR-44` |
| `test_surface_hook.py` | hook `H10` — **스위치가 아니라 `cmd` 가 문지기다** · 비정상 종료 · 조정자 AI 세션의 «본 줄» 막기 | `SR-45` · `SR-44` |
| `test_surface_grammar.py` | 문법 셋이 후보를 «좁히나» — 체계 §4.2.1·§3.3.2·§3.3.3 | `SR-43` |
| `test_queue_order.py` | `검사 W8` — `Project_Task` §2 예정이 번호순인가 | `SR-32` |
| `test_changelog_index.py` | `scripts/gen_changelog_index.py` — 자동 발견·멱등성·줄끝 | — |
| `test_gen_works_index.py` | `scripts/gen_works_index.py` — **씨앗**·제목 껍질·결손·멱등성 | — |
| `test_check_d30.py` | `검사 D30` — 구간 색인의 항목 수 ↔ 구간 파일의 차수 개수 | — |
| `test_hook_watched_trees.py` | `hooks/doc_check_notice.py` — **관문 트리**·되먹임 등급 | `SR-32` |
| `test_check_all.py` | `scripts/check_all.py` — 단계 묶음 | — |
| `test_edition_filter.py` | `scripts/check_all.py` · `scripts/check_docs.py` · `scripts/edition_step.py` — 판 거름 | DD-RM-65 |
| `test_hook_h8_closing.py` | `hooks/session_close_notice.py` — **마감 되먹임** | `SR-32` |
| `test_hook_handoff_units.py` | handoff 단위 함수 — `is_new`·`age_days` | `SR-37`·`SR-38` |
| `test_check_answer.py` | `scripts/check_answer.py` — 측정·**로그**·등급 2층 | `SR-39` |
| `test_doc_staleness.py` | `scripts/check_doc_staleness.py` — 근거 해시 · **부분 갱신의 단위**(`--file`·`--source`) | `SR-34` |
| `test_print_config.py` | `--print-config` — 출처 **네 값** · 자리와 «없음» · 열쇠를 **유도**하는가 · **디스크에 안 쓴다** | `SR-72` |
| `test_check_d46.py` | `검사 D46` — 밀림 발화 · 최신 침묵 · **`D35` 와 겹치지 않는가** | `SR-99` |
| `test_declares_entrypoint.py` | 진입점 선언을 **경계로** 찾나 — 재발 · 펜스 · frontmatter 없음 | `SR-32` |
| `mutate.py` | **시험 자신** | — |
| `helpers.py` | 경로 주입 · 합성 자료 | — |

## 🔴 두 갈래를 섞지 않는다

| 갈래 | 무엇을 보나 | 없으면 |
|---|---|---|
| **단위**(`test_hook_h3`·`test_hook_h2_new_doc`·`test_hook_h7`·`test_check_docs`) | **합성 자료** — 임시 저장소를 만들어 쓴다 | 해당 없음 |
| **접점**(`test_integration`) | **실제 배포 상태** — 작업공간·글로벌 경로 | **건너뛴다**(skip) |

접점 시험이 「없음」을 실패로 보고하면 **빨간 상태가 정상이 되어** 곧 무시된다.
장치마다 쓰는 CLI 가 다르고, 부트스트랩 전일 수도 있다.

**배포를 «실행하지» 않는다** — 셋 다 읽기만 한다.
`IT-06`(마커 밖 보존)은 여기 없다 — `test_merge_block.py` 가 합성한 파일에 병합 함수만 돌려 자동으로 잰다.

## 🔴 fixture 는 «내가 아는 것» 만 담는다 (2026-08-08)

**시험 152개가 전부 초록인 채로 hook 하나가 한 번도 발화하지 못한 적이 있다.**

원인은 **기록 형식을 잘못 안 것**이다 — hook 출력은 `type: "attachment"` 로 기록되는데
`tool_result`(type user)라고 믿고 fixture 를 만들었다. **시험이 그 오해를 그대로 굳혔다.**

| 실물 | `type` | 어디에 |
|---|---|---|
| hook stderr | **`attachment`** | `attachment.blockingError` |
| 도구 호출 | `assistant` | `content[].tool_use` |
| 도구 결과 | `user` | `content[].tool_result` |

- **실물 fixture 를 helpers 에 둔다** — `hook_attachment_turn()`. 형식을 각자 지어내지 않는다.
- **시험을 더 쓰는 것으로는 안 나온다.** 같은 오해를 여러 번 굳힐 뿐이다.
- **실동작 확인이 대체 불가능한 이유가 이것이다** — 합성 자료는 «주변 소음» 도 안 담는다.
  같은 확인에서 이 hook 의 **소스 코드**가 자기 출력으로 오인된 결함도 함께 나왔다.

> 경위: [`hooks` 진척 Phase 55](../documents/Implementation/rule_monitoring/hooks/feature_task.md) ·
> 설계 [`SDD §3.8`](../documents/SDD/sub/SDD_rule_monitoring/03c_hook_code.md)

## 쓰는 방식 — 짝으로 둔다

**«잡는가» 와 «안 잡는가» 를 함께 시험한다.**
한쪽만 두면 검사를 넓히다가 오탐이 늘어도 초록이다 —
검사기의 가장 큰 위험은 못 찾는 것이 아니라 **오탐을 믿고 잘못 고치는 것**이다
(`doc-verify` §2).

`mutate.py` 가 그 한 겹을 더 본다. **초록인 시험과 무언가를 지키는 시험은 다르다** —
검사 하나를 통째로 죽였는데 시험이 그대로 통과하면 그 자리는 비어 있는 것이다.

## 「기대된 실패」가 하나 있다 — 깨진 것이 아니다

`test_change_contract.py` 의 `test_entry_table_row_added` 는 **`expectedFailure`** 다.

| 무엇 | 값 |
|---|---|
| 왜 | 그 시나리오를 잡으려면 조건을 넓혀야 하는데 **발화가 3 → 14회**로 뛴다(100커밋 실측) |
| 그래서 | **고치지 않기로 «재 보고» 판정했다.** 한계를 시험으로 남긴다 |
| 누가 풀면 | `unexpected success` 로 알려 준다 — 그때 보통 시험으로 되돌린다 |
| 정본 | [`relation_checkers` 계획서 §6.7](../documents/Implementation/rule_monitoring/relation_checkers/feature_plan.md) |

> **2026-08-07 Phase 0 에서는 «빨간 채»로 들어왔다.** 고치기 전에 침묵을 굳혀 두려던 것이고,
> 둘 중 하나는 (2) 에서 **초록이 됐다.** 남은 하나만 판정을 거쳐 `expectedFailure` 가 됐다 —
> **빨간색은 「아직 안 함」, 기대된 실패는 「안 하기로 함」이다.**

## 아직 없는 것

**「요구 수준」과 「단위 함수」는 다른 층이다**(2026-08-15 에 갈랐다).
요구 수준은 `SyRS` 의 **「검증」 문구**를 그대로 확인하는 것이고,
단위 함수는 그 안의 함수 하나만 본다.

| 무엇 | 요구 수준 | 단위 함수 |
|---|:-:|---|
| `check_doc_staleness.py`(`SR-34`) | 🟢 **9건**(2026-08-15 — 다중 루트 4건 포함) | — |
| `check_answer.py`(`SR-39`) | 🟢 **12건**(2026-08-15) | — |
| `H1`(`SR-37`) | — **확인으로 갈음**(2026-08-15) | 🟢 `age_days` **5건** |
| `H4`(`SR-38`) | — **만들지 않는다**([ADR-0014](../documents/Decisions/0014_sr38_not_implemented.md)) | 🟢 `is_new` **4건** |

🔴 **종전에는 넷을 「아직 안 붙였다」로만 적어 단위 시험 9건을 가렸다.**
그러면 *"아무것도 없다"* 로 읽혀 **이미 있는 것을 다시 쓰게 된다.**

**빈칸으로 두지 않고 적는다** — 없는 것을 안 적으면 *"다 덮었다"* 로 읽힌다.
등재는 `documents/Integration_Test/Integration_Test.md` 가 갖는다.
