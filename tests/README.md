# tests/ — 감시 층 회귀 시험

**여기 있는 시험은 대부분 «실제로 났던 결함» 이다.**
docstring 에 날짜와 경위를 적어 둔다 — 무엇을 막고 있는지 모르면
나중에 «쓸데없어 보이는» 시험이 되어 지워진다.

## 돌리기

```bash
python -m unittest discover -s tests -t tests      # 전부
python -m unittest discover -s tests -t tests -v   # 이름까지
python tests/mutate.py                             # 시험이 «비어 있지 않은가»
```

새 의존성은 없다. 표준 라이브러리(`unittest`)만 쓴다 —
이 저장소의 스크립트가 전부 표준만으로 도는데 시험에만 `pytest` 를 요구하면
«검사기를 돌리려면 먼저 설치해야 하는» 상태가 된다.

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
| `test_check_docs.py` | `scripts/check_docs.py` | `SR-32` |
| `test_integration.py` | **이 장치의 «실제 배포 상태»** | `SR-01`·`SR-02`·`SR-09`·`SR-14` |
| `test_change_contract.py` | `scripts/check_change_contract.py` — 공통 + **고유** 규칙 | `SR-30` |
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
`IT-06`(마커 밖 보존)만 전후 비교라 실행이 필요해 아직 수동이다.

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
| 정본 | [`relation_checkers` 계획서 §6.7](../documents/Implementation/rule_monitoring/relation_checkers/implementation_plan.md) |

> **2026-08-07 Phase 0 에서는 «빨간 채»로 들어왔다.** 고치기 전에 침묵을 굳혀 두려던 것이고,
> 둘 중 하나는 (2) 에서 **초록이 됐다.** 남은 하나만 판정을 거쳐 `expectedFailure` 가 됐다 —
> **빨간색은 「아직 안 함」, 기대된 실패는 「안 하기로 함」이다.**

## 아직 없는 것

| 무엇 | 왜 |
|---|---|
| `check_doc_staleness.py`(`SR-34`) | 아직 안 붙였다 |
| `check_answer.py`(`SR-39`) | 〃 |
| `H1`·`H4`(`SR-37`·`SR-38`) | 〃 |

**빈칸으로 두지 않고 적는다** — 없는 것을 안 적으면 *"다 덮었다"* 로 읽힌다.
등재는 `documents/Integration_Test/Integration_Test.md` 가 갖는다.
