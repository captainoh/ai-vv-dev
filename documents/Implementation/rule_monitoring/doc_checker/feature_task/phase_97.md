---
type: phase
updated: 2026-08-17
status: closed
tag: t288422277173
---

## Phase 97 — `template` 값을 받고, 자리는 열고 이름은 잠근다 🟢 (2026-08-17)

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **변경 대상** | `check_docs.py` · `tests/test_check_docs.py` |
| **계기** | 조율형 [`type_moc_template`](../../../../Works/type_moc_template/work_plan.md)<!--r679324046182--> — **Phase B** |
| **성격** | 규격(체계 `v8.69`)이 먼저 섰다 — 코드가 그것을 받는다 |

> **이 문서가 쓰는 기호**([체계 §1.2]<!--r786734686802-->): 🔴 **가장 자주 틀리는 곳** · 🟢 **끝남** — 상태 표시 전용

---

### 할 것

- [x] `VALID_TYPE` 에 `template`
- [x] `TYPE_LIFECYCLE` 에 `template: UPDATE`
- [x] `NEEDS_CHANGELOG` 에 `template`([체계 §5.2.4]<!--r105895485722--> — `moc`·`reference`·`guide` 와 같은 줄)
- [x] `검사 L1` 예외를 `rule_file` 에서 **둘**로 — `("rule_file", "template")`
- [x] `검사 L4` 이름 표에 `templates.md → template`
- [x] 시험 셋 신설 · `TestNewTypeValues.NEW` 에 값 추가

### 두 축이라 자리도 둘이다

| 검사 | 무엇을 막나 | 안 넣으면 |
|---|---|---|
| `L1` 예외 | 등록된 폴더 안의 짝 문서 | `SDD/` 안에 서면 그 자리에서 운다 |
| `L4` 이름 | 이름과 값의 어긋남 | 지금 결함이 **되풀이된다** |

**`L1` 예외만 넣으면 「어디에 두어도 된다」가 되고, `L4` 만 넣으면 「어디에 둘 수 있나」가 빈다.**

### 폴더 표가 아니라 예외로 간 근거

`FOLDER_TYPES` 에 값을 더하면 **새 폴더가 생길 때마다 또 더해야 한다**(`rule_file` 선례).
실물이 그것을 요구한다 — `documents/SDD/020_SDD_rule_monitoring/` 처럼 **등록된 폴더 안에**
폴더가 된 문서가 선다. 폴더 표로 갔다면 `SDD` 에 값 둘을 더했어야 했다.

### 실측 — 이 자리가 비어 있어 무슨 일이 났나

**짝 문서가 `guide` 인 채로 살았고 아무 검사도 울지 않았다.**
`L1` 은 체계 폴더를 **모르는 폴더**로 보아 판정 자체를 건너뛰었고,
`L4` 는 그 이름을 표에 갖고 있지 않았다. **침묵과 허용이 구별되지 않는 자리**였다.

### 남은 것

**실물 부착은 Phase C 다** — 이 단이 끝나야 `templates.md` 에 값을 붙일 수 있다.
