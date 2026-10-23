---
type: changelog_entry
updated: 2026-10-23
status: reviewed
tag: t170126207498
---

# 2026-10-23 · v8.258 — Tag 도구가 `Traceability.md` 사람 칸의 링크 경로를 맞춘다

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **대상** | `gen_tags.py` 의 `--sync-refs` · `--convert-links` · `--check` — 설계 [SDD_tag_tool §3.6]<!--r808002707771--> · `gen_traceability.py` 의 경계 함수 |
| **색인** | [CHANGELOG](../CHANGELOG.md)<!--r562333878984--> |
| **성격** | **박제** — 그때의 사실이다 |
| **경위** | [gen_tags Phase 51](../../Implementation/tag_tool/gen_tags/feature_task/phase_51.md)<!--r649329490451--> · 대기열 `Q-315` |

## 왜 올리나

[판올림판정]<!--r822839541044--> 네 갈래 가운데 **하나**가 예다.

| 갈래 | 무엇이 |
|---|---|
| 검사가 **새로 울 수 있다** | `--check`(`check_all` 10단계)가 `Traceability.md` 사람 칸의 낡은 링크 경로를 «표기가 사전과 다르다» 로 알린다 — 종전에는 그 파일을 통째로 건너뛰었다 |

**나머지 셋은 아니다.**
새로 쓸 수 있는 값이 없고, 규격 밖이 된 표기가 없고, 읽는 절 번호 · 파일 이름이 그대로다.

## 무엇이 바뀌었나

| 자리 | 종전 | 이제 |
|---|---|---|
| `--sync-refs` · `--check` | `type: traceability` 를 통째로 건너뛴다 | 생성 구간(`Traceability §1` · `§2` 의 표) **밖** 링크의 «경로» 를 맞춘다 · 별명은 두지 않는다 |
| `--convert-links` | 그 파일은 머리글 표까지만 본다 | 생성 구간 밖 전부에서 열쇠 없는 링크에 열쇠를 붙인다 |
| `gen_traceability.py` | — | `generated_lines()` 가 생성 구간을 낸다 — `splice()` 와 같은 경계이고 동작은 그대로다 |

- **별명을 두는 까닭** — 이행 선언 표(`Traceability §4.0`~`§4.2`)는 표시 글자를 기계가 읽는다
  - `check_docs` 가 «절» 칸에서 `§N` 을 뽑는다 — 별명을 사전에 맞추면 그 글자가 사라진다
  - 처음에는 별명까지 맞췄다가, 이 저장소에서 요구 114건 중 111쌍의 매핑이 조용히 빈 것을 보고 되돌렸다(2026-10-23)
- **실측(2026-10-23)** — 이 저장소의 «열쇠의 파일과 링크 경로가 다른 링크» 가 35 → 2(일부러 안 고치는 「대상」 기록 행)
  - `triangle_game` 에서는 새 코드의 `--check` 가 새로 짚는 것이 0 이었다

## 따르는 쪽이 할 일

1. `gen_tags.py --root <저장소> --sync-refs` 를 돌린다 — `Traceability.md` 사람 칸의 낡은 경로가 맞춰진다
2. `check_all` 을 돌린다 — 10단계가 `Traceability.md` 를 짚지 않으면 끝이다
3. `Traceability.md` 가 없거나 짚는 것이 없으면 이행 없음이다
