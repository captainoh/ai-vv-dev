---
type: phase
updated: 2026-09-03
status: closed
tag: t312695558187
---

## Phase 152 — hook `H10` 이 «개명» 을 읽게 한다 🟢 (2026-09-03)

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **변경 대상** | `hooks/surface_check_notice.py` — `changed_chain_docs()` 한 줄 |
| **경위** | [`naming_rule_and_rename`](../../../../Works/naming_rule_and_rename/walkthrough.md)<!--r389253167992--> 가 낸 실사고 |
| **상위** | [SR-43]<!--r150995637068--> — 조용히 넘어가지 않는다 |

> **이 문서가 쓰는 기호**([체계 §1.2]<!--r786734686802-->): 🔴 **가장 자주 틀리는 곳** · 🟢 **통과**

### 무엇이 깨졌나

`git status --porcelain` 은 개명을 **`R  옛 -> 새`** 로 낸다.
hook 이 `line[3:]` 을 통째로 경로로 써서 **그 문자열 전체가 파일명**이 됐다.

```text
OSError: [Errno 22] Invalid argument:
  '…/documents/SDD/SDD_Deploy.md -> documents/SDD/010_SDD_deploy.md'
```

Windows 는 `>` 를 경로에 못 쓰므로 **`Errno 22` 로 죽는다.**

### 왜 «조용한» 실패인가

검사기가 죽어도 hook 은 막지 않는다([SR-27]<!--r239583953602-->) — 그래서
**「검토 없이 지나갔다」 한 줄만 남는다.** 설정을 둔 사용자에게는 「통과」와 구별되지 않고,
🔴 **개명이 잦지 않아 여태 안 드러났다.**

**실사고 3건**(2026-09-03) — `SDD_Deploy.md`·`SDD_Deploy/CHANGELOG.md`·`SDD_Skills.md`.

### 어떻게 고쳤나

```python
rel = line[3:].split(" -> ")[-1].strip().strip('"')   # «간 자리» 를 본다
```

🔴 **`check_all.changed_test_inputs()` 가 이미 같은 꼴을 쓰고 있었다** —
같은 저장소 안에서 한쪽만 고쳐져 있었다(작업 원칙 [WP-3.7]<!--r599264244146-->).

**판정을 «간 자리» 로 하는 것에 뜻이 있다** — 사슬 밖으로 옮긴 문서는 안 부른다.

### 시험

`TestRenamedPathIsRead` **3건** — 개명이 목적지를 내나 · 보통 수정이 그대로인가 ·
사슬 밖으로 옮기면 빠지나.

### 놓친 검토는 없었다

세 문서의 실제 변경을 `git diff -M` 으로 확인했다 — **11줄이고 전부 이름 치환**이다.
표면 검사가 볼 «새 문장» 이 없었다.
