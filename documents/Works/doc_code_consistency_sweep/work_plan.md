---
type: work_plan
updated: 2026-08-15
status: closed
tag: t836940419171
---

# 코드↔문서 정합성 보수 — 계획

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **형태** | **조율형 `Works`**([체계 §4.8.8]<!--r135776853986-->) — 몫이 **네 Feature** 로 갈린다 |
| **변경 대상** | `check_docs.py` docstring · `SDD` 02 · 체계 §4.13 · 변경 계약 · `tests/README` |
| **상위 링크가 없는 이유** | 이번 판들(`v8.51`~`v8.55`)의 **파급 보수**라 이행할 요구가 아니다 |

> **이 문서가 쓰는 기호**([체계 §1.2]<!--r786734686802-->): 🔴 **가장 자주 틀리는 곳** · 🟢 **되고 있음**

---

## 1. 배경 — 기계가 안 보는 층에서 나왔다

`v8.51`~`v8.55` 에서 검사기와 체계를 여러 번 고쳤다.
검사가 보는 축(신선도 · 변경 계약 · `D3` · `D4` · `E3` · `R2`)은 **전부 통과**인데,
그 밖에서 다섯 건이 남아 있었다.

**가장 무거운 것은 코드 «안» 의 문서다.**

```python
def project_task_files(docs_dir: Path) -> list[Path]:
    """`Project_Task` 진입점 + 완료 아카이브 …"""
    for name, folder in zip(TASK_FILES, TASK_DIRS):   # ← Unit_Task 도 돈다
```

신선도는 문서의 `source:` 를 보지 **코드 주석을 보지 않고**, 변경 계약은
「파일 조합」을 보지 **그 안의 문장을 보지 않는다.**
이 저장소의 규율이 *"근거를 docstring 에 적는다"* 인데, **적기로 한 것은 낡을 수 있다.**

## 2. 범위

| 포함 | 제외 |
|------|------|
| 다섯 건(§4 조율표) | 이번 판과 무관한 낡음 |
| 변경 계약의 다중 루트 대응 | 계약 규칙 신설 |

## 3. 설계 판단

### 3.1 왜 조율형인가

산출물이 **네 Feature** 로 갈린다. [체계 §4.8.8]<!--r135776853986--> 은 *"자리가 둘 이상이면"* 조율형을 요구한다.

| 산출물 | 자리 |
|---|---|
| `scripts/check_docs.py` · `SDD` 02 | `Implementation/rule_monitoring/doc_checker/` |
| `documents/change_contract.common.yaml` | 〃 `relation_checkers/` |
| `tests/README.md` | 〃 `regression_tests/` |
| [체계 §4.14]<!--r358220900784--> | `Implementation/documentation_system/` |

**`source:` 선언으로 확인했다** — 각 Feature 계획서가 자기 산출물을 근거로 걸고 있다.
**규모로 판정하지 않는다** — 각 몫이 1~5줄이지만 [체계 §4.8.3]<!--r478213905566--> 이 이미 규모 판정을 없앴다.

### 3.2 변경 계약을 어떻게 넓히나

`provenance-baseline-updated` 의 `when.files` 가 `documents/.doc_provenance.json` **하나**다.
신선도 `--all-roots --update` 가 `<unit>/documents/.doc_provenance.json` 도 만든다.

**엔진이 `fnmatch` 를 쓴다**(145행) — 기존 규칙이 이미 `**/` 를 쓰고 있어 패턴을 넓힐 수 있다.
**`**/documents/…` 가 top 을 잡지 못한다** — `fnmatch` 에서 `**` 는 한 조각도
비울 수 있는 것이 아니다. **두 패턴을 나란히 둔다.**

## 4. 조율표 ([체계 §4.8.8]<!--r135776853986-->)

| Phase | 무엇 | 자리 |
|:-:|---|---|
| 1 | `project_task_files()` docstring · `SDD` 02 서술 2건 | **`doc_checker`** |
| 2 | [체계 §4.14]<!--r358220900784--> 의 같은 서술 | **`documentation_system`** |
| 3 | 변경 계약 `when.files` 다중 루트 | **`relation_checkers`** |
| 4 | `tests/README.md` 수치 5 → 9 | **`regression_tests`** |
| 5 | 검증 · 마감 | **여기**(이 폴더) |

**「여기」 칸을 비우지 않았다** — 조율형은 지휘소가 아니라 **자기 몫도 갖는다**([체계 §4.8.8]<!--r135776853986-->).

## 5. 검증 계획

| # | 항목 | 통과 기준 |
|---|------|-----------|
| V1 | 코드↔docstring | `project_task_files` 설명이 `TASK_FILES` 를 말한다 |
| V2 | 문서 3곳 일치 | docstring · `SDD` 02 · [체계 §4.14]<!--r358220900784--> 이 **같은 사실** |
| V3 | 계약 발화 | sub 기준선 경로가 규칙에 **걸린다**(`--all` 로 확인) |
| V4 | 회귀 | `check_all` 경고 증가 0 · 시험 306건 |

## 6. 되돌리기

전량 문서·주석 변경이므로 `git checkout --` 으로 원복한다.

---

## 용어 요약표

| 용어 | 쉬운 설명 |
|------|-----------|
| docstring | 함수 첫머리에 적는 설명. **코드 안의 문서**다 |
| 조율형 `Works` | 산출물이 여러 자리로 갈릴 때 만드는 작업 폴더([체계 §4.8.8]<!--r135776853986-->) |
| 조율표 | `Phase │ 무엇 │ 자리` 세 열 |
| 변경 계약 | *"여기 고쳤으면 저기도 봐라"* 를 적어 둔 규칙 데이터 |
| `fnmatch` | 파이썬의 경로 패턴 대조. `*` 가 `/` 도 넘는다 |
