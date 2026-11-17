---
type: walkthrough
updated: 2026-11-18
status: closed
tag: t511423236959
---

# 결과 보고 — 몸통 근거 측정 7회차 `Q-350`

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| 무엇을 했나 | 6회차를 닫은 판 `c602f6fb` 와 이 가지의 바탕 `29b97f17` 을 같은 그물로 재고, 후보 블록을 본문으로 견줬다 |
| 결과 | 문서 472 → 513 · 후보 68 → 53 · 새 블록 둘은 모두 **남긴다** — 이 시리즈가 뺄 것은 0 이다. 줄어든 17 은 다른 작업(`Q-358` · `Q-381` 설계 개편)이 이미 옮기거나 걷은 몫이다 |
| 성격 | **박제** — 2026-11-18 의 사실이다 |
| 작성 | 2026-11-18 · Claude Opus 5.5(작업자 AI 세션 `aas-worker-20261118-2`) |

---

## 1. 자리별 수

**세는 규칙은 [계획서 2 절](work_plan.md)<!--r102421405547--> 그대로다** — 4회차의 네 단계 · 규칙 어미의 `.` 는 글자 그대로.
측정 판은 물음 1 의 답대로 `29b97f17` 이다 — 함께 열린 `Q-349` · `Q-432` 의 변경은 들지 않는다.

| 자리 | 문서 | 후보 |
|---|--:|--:|
| `documentation_system` | 366 → 395 | 38 → 39 |
| `SDD` | 46 → 50 | **17 → 1** |
| `SyRS` | 14 → 14 | 5 → 6 |
| `Guide` · `Reference` | 11 · 7 → 11 · 7 | 3 · 3 → 2 · 3 |
| `session_handoff` | 14 → 14 | 2 → 2 |
| `OCD` | 1 → 8 | 0 → 0 |
| 최상위 · `secret` | 4 · 9 → 5 · 9 | 0 → 0 |
| **합계** | **472 → 513** | **68 → 53** |

`OCD` 의 문서 수가 는 것은 진입 파일과 조각 일곱으로 나눈 몫이다(완료 757차).
`SDD` 의 후보가 거의 다 사라진 것은 3 절이 푼다.

## 2. 견준 결과 — 본문으로

| 갈래 | 수 |
|---|--:|
| 그대로 | 49 |
| 옮겨짐(본문이 같은 채 다른 파일로) | 0 |
| 고쳐짐(같은 블록) | 2 |
| 새로 생김 | 2 |
| 사라짐 | 17 |

**고쳐진 둘 — 같은 블록이다**

| 블록 | 무엇이 바뀌었나 |
|---|---|
| `Reference/antigravity_structure.md` 의 실측 갈래 상자 | 2026-11-13 hook 정합 실측을 가리키는 줄 하나가 더해졌다 |
| `documentation_system/020_scope.md` 의 handoff 함정 상자 | 앞 두 줄(«판단 기준 한 줄») 뒤에 일반 문단이 끼어 상자가 둘로 갈렸다 — 실측 낱말이 든 뒤쪽만 후보로 남았다(체계 `v8.296` · `4d7b3b70`) |

**새로 생긴 둘 — 둘 다 남긴다**

| 블록 | 판정 |
|---|---|
| `SyRS` 의 `SR-219`(Antigravity 세션은 작업공간 지침을 끝까지 받는다) 밑 — 이웃 요구와 다른 점 · `OC-0008` 의 실측이 이 요구를 낳았다(`Q-376` · `27c3c0ca`) | **남긴다** — 요구가 선 까닭과 이웃 요구와의 경계다 |
| 체계 `041_chain.md` 의 [SDD칸갈래]<!--r215725026362--> 신호 표 밑 — «파일 셋» 문턱을 실측 두 점 사이에서 골랐다(`104609f3`) | **남긴다** — 문턱 값이 왜 셋인가를 그 표 바로 밑에서 말한다 |

앞 회차들의 갈래와 같다 — 새 근거는 모두 요구 · 규칙 바로 밑에서 «왜 이 값 · 이 경계인가» 를 말한다.

## 3. 사라진 17 — 다른 작업이 이미 옮기거나 걷었다

**이 회차에서 가장 큰 바뀜이다** — `SDD` 의 후보 17 가운데 16 이 사라졌다.
**이 시리즈가 판정해 옮긴 것이 아니다** — 규격이 설계를 «규범만 담게» 고치고(체계 `v8.279`), 이 저장소의 설계를 그에 맞춘 개편 `Q-358`(2026-11-06 · 묶음 넷)과 `Q-381`(2026-11-11 · `RM` · `Top`)이 서술을 박제 지도(`Analysis/code_map/`)와 변경이력으로 옮기거나 걷었다.
이 시리즈의 물음 «몸통의 근거를 따로 뺄 것인가» 를 설계 층에서는 그 규칙이 늘 답하게 된 셈이다.

| 어디서 | 블록 | 간 곳 · 커밋 |
|---|---|---|
| `SDD_Top` | «이 표는 두지 않는다» 양방향 어긋남 | 본문에서 걷었다 · `d4a70a70` |
| `SDD_deploy` `030_deployer` | 실측 자료의 정본 표 | 박제 지도 `010_deploy` · `eb945c03` |
| `SDD_RM` 진입점 | «이 문서가 없어서 문제가 났다» · 설계 항목 범위 | 걷었다 · 나누기 경위의 수는 설계 변경이력 · `8244d16a` |
| `SDD_RM` `020_overview` | 조용히 꺼진 검사 · `phase` 를 넣지 않은 까닭 | 박제 지도 `020_rule_monitoring` 개관 · `8244d16a` |
| `SDD_RM` `031_hook_doc` | 94개 중 8개 · 40회 지목 | 박제 지도 hook 편 · `4f5fca66` |
| `SDD_RM` `033_hook_code` | 상한을 넘으면 건너뛰던 때의 실측 문단 | 그 문단만 박제 지도 hook 편으로 · 상자는 남고 실측 낱말이 빠졌다 · `4f5fca66` |
| `SDD_RM` `130_tag_integrity` | 오탐 33건 | 박제 지도 검사 편 · `63903a01` |
| `SDD_skills` | 스킬 자리가 없던 때 · 배포본 껍데기 · `version:` 회수 | 같은 파일 변경이력 «본문에서 여기로» · 박제 지도 `030_skills` · `cccc7aa5` |
| `SDD_DS` `030_traceability` | 철회 상자 · 도입 비용 0 | 철회 상자는 남고 실증 문단이 빠졌다(`612e1f55`) · 도입 비용은 박제 지도 `040` (`9d9f168e`) |
| `SDD_tag_tool` `010_core` | 옛 판을 칸 수로 가른다 | 박제 지도 `050_tag_tool` · `d87f87ea` |
| `Guide/invocation_map.md` | `D44` · `D45` 를 만들지 않았다 | 같은 자리에 고쳐 썼다 — 실측 낱말이 빠지고 경위는 박제 지도를 가리킨다 · `63903a01` |

`SDD` 에 남은 후보 하나는 6회차가 «남긴다» 로 판정한 `SDD_tag_tool` 표기 조각의 실사고다.
확신도: 간 곳은 첫 문장의 낱말과 `git log -S` 로 짚었다 — 블록마다 전문을 맞대 보지는 않았다.

## 4. 결론

- **뺄 것은 0 이다** — 일곱 회차 연속 «이행하지 않는다» 다.
- **이 시리즈가 아닌 길로 설계 층의 몸통이 비었다** — 후보가 68 → 53 으로 처음 크게 줄었다.
- 확신도: «0» 은 «없다» 가 아니라 «이 그물로는 안 걸렸다» 다 — 그물의 한계(실측 낱말 넷 · 블록 밖은 안 봄 · 규칙 어미 아홉)는 그대로다.

**물음 4 의 권고 — (나) 8주로 늘려 잇는다.**
근거: 설계 층은 «규범만» 규칙이 늘 걸러 이 그물에 걸릴 것이 거의 없고, 남은 후보 39 가 몰린 체계 문서는 일곱 회차 동안 새 근거가 모두 «남긴다» 였다.
그래도 문서는 계속 는다(397 → 472 → 513) — 닫기((다))보다 간격을 늘리는 쪽을 권한다.
결정은 사람의 몫이다(조정자 확인 2026-11-18 · 앞 회차들처럼).

## 5. 계획대로 되지 않은 것

| 무엇 | 어떻게 |
|---|---|
| 계획서는 «사라짐» 을 문서 나누기나 규칙 변경 몫으로 짐작했다 | 실제로는 설계 개편 두 작업이 17 중 16 을 옮겼다 — 간 곳을 찾느라 커밋을 블록마다 짚는 걸음이 하나 더 들었다 |
| «옮겨짐» 갈래가 0 이었다 | 옮긴 블록은 박제 지도로 가며 상자가 아닌 문단 · 표가 되어 범위 밖으로 나갔다 — 본문 대조로는 «사라짐» 에 든다. 간 곳은 3 절이 따로 적었다 |

## 6. 그물 — 다음 회차가 그대로 돌린다

**물음 2 의 답대로 코드를 싣는다** — 6회차의 함정(규칙 어미의 `.` 를 정규식으로 읽으면 수가 어긋난다)을 회차마다 다시 밟지 않게 한다.
`c43a53a1` 에서 397 · 65, `8b618dab` · `c602f6fb` 에서 472 · 68 이 나와 기록과 같았다.

```python
# 세기 — python net.py --repo <저장소> --commit <커밋> [--dump out.json]
import argparse, json, re, subprocess
from collections import Counter

EXCL_DIRS = {"Analysis", "Decisions", "Project_Task", "Implementation", "Integration_Test", "Works"}
EXCL_NAMES = {"Tag.md", "CHANGELOG.md", "980_glossary.md"}
EVID = re.compile(r"실측|실사고|실증|실제로 그랬")
RULE_ENDS = ["한다.", "않는다.", "해야", "쓴다.", "둔다.", "정한다.", "금한다", "말 것", "적는다."]  # «.» 는 글자 그대로

def git(repo, *a):
    return subprocess.run(["git", "-C", repo, *a], capture_output=True, check=True).stdout

def files(repo, commit):
    for p in git(repo, "ls-tree", "-r", "--name-only", commit, "documents/").decode("utf-8").splitlines():
        parts = p.split("/")
        if p.endswith(".md") and not (len(parts) > 2 and parts[1] in EXCL_DIRS) and parts[-1] not in EXCL_NAMES:
            yield p

def blocks(text):
    cur, out = [], []
    for line in text.splitlines():
        if line.startswith(">"):
            cur.append(line)
        elif cur:
            out.append("\n".join(cur)); cur = []
    return out + (["\n".join(cur)] if cur else [])

ap = argparse.ArgumentParser()
ap.add_argument("--repo", required=True); ap.add_argument("--commit", required=True); ap.add_argument("--dump")
a = ap.parse_args()
docs, cands, rows = Counter(), Counter(), []
for p in files(a.repo, a.commit):
    place = p.split("/")[1] if p.count("/") > 1 else "(최상위)"
    docs[place] += 1
    for b in blocks(git(a.repo, "show", f"{a.commit}:{p}").decode("utf-8", "replace")):
        if EVID.search(b) and not any(e in b for e in RULE_ENDS):
            cands[place] += 1; rows.append({"file": p, "body": b})
print(f"{a.commit} · 문서 {sum(docs.values())} · 후보 {sum(cands.values())}")
for k in sorted(docs):
    print(f"  {k}: 문서 {docs[k]} · 후보 {cands[k]}")
if a.dump:
    json.dump(rows, open(a.dump, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
```

```python
# 견주기 — python compare.py old.json new.json
import json, re, sys, difflib

old, new = (json.load(open(f, encoding="utf-8")) for f in sys.argv[1:3])
norm = lambda b: re.sub(r"\]\([^)]*\)", "]()", b)  # 링크 대상만 다른 것은 같은 본문

def take(lst, pred):
    for i, x in enumerate(lst):
        if pred(x):
            return lst.pop(i)

o, n, same, moved, edited = list(old), list(new), [], [], []
for x in list(n):
    if take(o, lambda r: r["file"] == x["file"] and r["body"] == x["body"]):
        n.remove(x); same.append(x)
for x in list(n):
    y = take(o, lambda r: norm(r["body"]) == norm(x["body"]))
    if y:
        n.remove(x); moved.append((y, x))
for x in list(n):
    best = max(o, key=lambda r: difflib.SequenceMatcher(None, r["body"], x["body"]).ratio(), default=None)
    if best and difflib.SequenceMatcher(None, best["body"], x["body"]).ratio() >= 0.6:
        o.remove(best); n.remove(x); edited.append((best, x))  # 눈으로 «같은 블록» 인지 확인한다
print(f"그대로 {len(same)} · 옮겨짐 {len(moved)} · 고쳐짐 {len(edited)} · 새로 {len(n)} · 사라짐 {len(o)}")
```

## 변경이력

- **2026-11-18** — 측정 · 판정 · 그물 코드(Claude Opus 5.5).

- **2026-11-18** — 형식 골격(착수).

## 용어 요약표

| 용어 | 쉬운 설명 |
|---|---|
| 그물 | 후보 블록을 거르는 네 단계 세는 규칙 |
| 후보 블록 | 실측 낱말이 있고 규칙 어미가 없는 인용 블록 |
| 박제 지도 | 그때의 코드 읽기를 남긴 `Analysis/code_map/` 문서 — 고치지 않는다 |
| 규범만 담는 설계 | 설계 문서에 «무엇을 지켜야 하나» 만 남기고 경위 · 실측은 다른 자리로 보내는 규칙(체계 `v8.279`) |
