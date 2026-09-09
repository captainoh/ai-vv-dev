---
type: work_plan
updated: 2026-09-09
status: closed
tag: t455944366838
---

# 재개 문서의 낡음 문턱에 손잡이를 단다 — 계획

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **변경 대상** | `check_docs.py`(`Thresholds`) · `session_handoff_notice.py` · `SDD` 050_thresholds.md<!--r214130400267--> §5.1 |
| **대기열** | `Q-227` — 이 작업이 닫는다 |
| **진척** | [work_task.md](work_task.md)<!--r997477682745--> · 결과는 [walkthrough](walkthrough.md)<!--r613952877213--> |
| **성격** | **조율형**([체계 §4.8.8]<!--r135776853986-->) — 자리가 둘이다 |

> **이 문서가 쓰는 기호**([체계 §1.2]<!--r786734686802-->): 🔴 **가장 자주 틀리는 곳** · 🟢 **되고 있음**

---

## 1. 배경 — 저자가 조정을 예고했는데 돌릴 자리가 없다

```python
#   🔴 14 는 첫 값이라 근거가 얇다. 관측한 뒤 조정한다(체계 §5.6.2).
STALE_DAYS = 14
```

**같은 축의 짝은 이미 빠져 있다** — `check_docs` 의 `task_stale_days` 는
`.doccheck.json` 으로 조절된다. **어긋난 것은 값이 아니라 손잡이의 유무**다.

## 2. 「어느 루트에서 읽나」는 이미 답이 있다

예정 칸이 *「함께 정할 것」* 으로 남긴 물음인데 **코드가 이미 답했다.**

```python
def find_project(start: Path) -> Path | None:
    """`documents/session_handoff/` 를 가진 가장 가까운 상위 디렉터리를 찾는다."""
```

**hook 이 이미 저장소 루트를 찾아 쓴다** — `.doccheck.json` 이 사는 자리와 같다.
`v8.169` 에 재개 문서가 저장소 안으로 들어오면서 함께 정해졌다.

## 3. 🔴 손잡이만 달면 반쪽이다 — 관측을 함께 한다

주석이 요구한 것은 둘이다 — *「근거가 얇다」* 와 *「**관측한 뒤** 조정한다」*.

**2026-09-09 실측 (작업공간 전수)**

| 재개 문서 | 나이 |
|---|---:|
| `md_to_video` | **57일** |
| `triangle_game` | **25일** |

**2026-08-14 실측(31일·15일)과 같은 모양이다** — 둘 다 «그 프로젝트를 안 열어서»
판정 대상이 된 적이 없다. **표본 2로는 14를 올리거나 내릴 근거가 없다.**

**세는 규칙**: 작업공간의 `documents/session_handoff/*.md`(`done/`·`README` 제외)에서
`updated:` 를 읽어 오늘과의 차를 낸다.

**값은 14로 둔다.** 이 작업이 하는 것은 «근거가 생겼을 때 코드를 안 고치고 돌릴 수 있게» 하는 것뿐이다.

## 4. 설계 — `Thresholds` 에 필드를 더한다

| 갈래 | 판정 |
|---|---|
| **`Thresholds` 필드 신설** | 🟢 채택 — `config_keys()` 가 집어 `--print-config` 에 뜬다 |
| hook 이 `.doccheck.json` 을 직접 읽는다 | ❌ 파서가 둘이 되고 **손잡이가 있어도 아무도 모른다** |

**이름은 `handoff_stale_days`** — `task_stale_days` 와 나란히 읽히고 축이 갈린다.

### 비용은 «지연 import» 로 0 에 가깝다

| 무엇 | 값 |
|---|---:|
| `check_docs` import | **56 ms** |
| hook 지금 실행 | **66 ms** |

**hook 은 재개 문서가 «없으면» 두 번 일찍 돌아간다** — `find_project` 와 `active.is_file()`.
그 뒤에 import 하면 대부분의 세션에서 비용이 **0**이다.
`session_close_notice.py` 가 이미 이 꼴이다(함수 안 import).

## 5. 조율표

| 자리 | 무엇 | Phase |
|---|---|---|
| `doc_checker` | `Thresholds` 필드 · `--print-config` | [Phase 214](../../Implementation/rule_monitoring/doc_checker/feature_task/phase_214.md)<!--r836885667853--> |
| `hooks` | hook 이 지연 import 로 읽는다 | [Phase 154](../../Implementation/rule_monitoring/hooks/feature_task/phase_154.md)<!--r534035443235--> |

## 6. 결과

**닫았다.** 손잡이를 달고 **값은 14 그대로** 두었다.

| 무엇 | 값 |
|---|---|
| 열쇠 | `handoff_stale_days` — `--print-config` 에 뜬다 |
| 비용 | 재개 문서 없으면 **66 ms**(종전과 같다) |
| 시험 | 넷 — 그중 하나가 **지연 import 방어** |

계획과 달랐던 셋은 [walkthrough §1](walkthrough.md)<!--r613952877213--> 이 갖는다.

---

## 변경이력

- **2026-09-09** — 착수. 관측을 함께 하기로 하고 지연 import 를 골랐다.

---

## 용어 요약표

| 용어 | 쉬운 설명 |
|---|---|
| 손잡이(knob) | 설정 파일로 값을 **밖에서 바꿀 수 있게** 한 자리 |
| 지연 import | 필요한 순간에만 모듈을 읽어 **평소 비용을 0으로** 만드는 방식 |
| 재개 문서 | 세션을 넘길 때 남기는 인계 문서 |
| 문턱(threshold) | 「이보다 오래면 알린다」의 경계값 |
