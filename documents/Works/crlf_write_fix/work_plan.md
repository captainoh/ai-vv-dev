---
type: work_plan
updated: 2026-08-09
status: closed
tag: t742582110058
---

# 치환 도구의 `write_text()` 를 걷어낸다 — 계획서

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **목적** | 도구가 파일을 CRLF 로 되쓰는 것을 막는다. **같은 원인의 사고가 세 번**이다 |
| **상위 링크가 없는 이유** | 도구 결함 수정이라 **만족시킬 요구가 없다**. 세 파일 중 하나만 `SyRS` **SR-34**[SR-34]<!--r548586679669--> 의 신뢰성에 닿고 나머지 둘은 감시 층 밖이다 |
| **진입점** | 진척은 [`work_task`](work_task.md)<!--r882243522054--> · 결과는 [walkthrough](walkthrough.md)<!--r439103977117--> |

> **이 문서가 쓰는 기호**([체계 §1.2]<!--r786734686802-->): 🔴 **가장 자주 틀리는 곳** · 🟢 **확인됨**

---

## 1. 왜 하나

`Project_Task` **예정 24**(2026-08-09 등록)를 이행한다.

`.gitattributes` 로 줄끝을 고정한 **뒤에도** `--update` 가
`documents/.doc_provenance.json` 을 CRLF 로 다시 썼다.
blob 은 LF 라 커밋은 안전하지만, **기준선을 CRLF 로 기록하면
거짓 `STALE` 이 되살아난다** — 사고 경로가 닫히지 않았다.

**대응은 이미 적혀 있었다.**
[foldered_doc_spec walkthrough §1.3](../foldered_doc_spec/walkthrough.md)<!--r934678701839--> §1.3 이
*"치환은 `write_bytes()` 로 하거나 `open(..., newline="")` 을 쓴다"* 라 했는데,
넷 중 **한 곳만** 고쳐졌다.

## 2. 무엇을 고치나

| 파일·줄 | 무엇을 쓰나 | 소속 |
|---|---|---|
| `scripts/check_doc_staleness.py:214` | 신선도 기준선 | `relation_checkers` Feature |
| `scripts/normalize_frontmatter.py:419` | 문서 frontmatter | 마이그레이션 도구 |
| `scripts/relink_docs.py:226` | 문서 링크 | 마이그레이션 도구 |

**뒤 둘은 문서를 대량으로 고치는 도구다.** 한 번 돌리면 손댄 문서가 모두 CRLF 가 된다 —
CRLF 33개가 생긴 경위와 맞아떨어진다(정황 추정).

이미 고쳐진 자리가 정본 형태다 — `scripts/gen_changelog_index.py:129`.
주석까지 달려 있으므로 **같은 꼴로 맞춘다.**

## 3. 왜 `Works/` 인가 — 배치 근거

`doc-place` 1단계로 판정했다.

- **한 Feature 에 닫히지 않는다** — 셋 중 `check_doc_staleness.py` 만
  `relation_checkers` 소속이고, 나머지 둘은 `Implementation/` 어디에도 등재가 없다
- 선례인 예정 20(c)가 *"hook 의 항구적 동작 변경이라 `hooks` Feature 의 Phase"* 로
  간 것은 **한 Feature 안에 닫혔기 때문**이다. 이 건은 그 조건을 못 채운다
- **나누지 않는 이유**: 셋은 같은 결함·같은 수정이다.
  나누면 이력이 흩어지고, **하나만 고쳐서 이번 사달이 났다**는 교훈을 되풀이한다

`relation_checkers` 진척서에는 **한 줄 링크**만 남긴다([체계 §4.14]<!--r358220900784--> — 같은 표를 두 곳에 두지 않는다).

## 4. 검증

| 무엇 | 어떻게 |
|---|---|
| 구문 | `python -m py_compile <세 파일>`(`작업 원칙 WP-16`[WP-16]<!--r120904261970-->) |
| 동작 | `--update` 를 돌린 뒤 기준선이 **LF** 인지 본다 |
| 회귀 | 기존 시험 전체(`pytest`) — 깨지지 않는지만 본다 |
| 문서 | `check_all.py --root .` 4종 |

**동작 검증이 핵심이다** — 구문만 보면 이 결함은 안 잡힌다.
`write_text()` 는 문법적으로 완전히 정상이기 때문이다.

## 5. 범위 밖

| 무엇 | 왜 |
|---|---|
| 회귀 시험 신설 | 값을 판단한 뒤 정한다. 시험 없이 닫으면 네 번째가 난다 |
| 다른 저장소의 같은 결함 | 이 저장소부터 닫는다 |
| 이미 CRLF 인 파일 되돌리기 | `.gitattributes` 가 checkout 때 처리한다 |

---

## 변경이력

- **2026-08-09** — 최초 작성. `doc-place` 배치 근거를 §3 에 실었다.

## 용어 요약표

| 용어 | 쉬운 설명 |
|------|-----------|
| `write_text()` | 파이썬 파일 쓰기. Windows 에서 `\n` 을 `\r\n` 으로 바꾼다 |
| `write_bytes()` | 바이트 그대로 쓰기. 줄끝을 건드리지 않는다 |
| 거짓 STALE | 내용이 안 바뀌었는데 해시만 달라져 낡음으로 잡히는 것 |
| 기준선 | `source:` 파일의 해시를 적어 둔 파일(`.doc_provenance.json`) |
| blob | git 저장소 **안에** 담긴 파일 내용. 작업 트리와 다를 수 있다 |
