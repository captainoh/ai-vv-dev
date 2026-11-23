#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""답변 가독성 측정기 (공용).

문서가 아니라 **대화 답변 자체**를 잰다. 규칙은 작업 원칙 WP-28·WP-29 로 같다.

  왜 별도 스크립트인가 — hook 은 도구 호출에는 걸리지만 **답변 텍스트에는 걸리지 않는다**.
  다만 Stop hook 은 답변을 마치려는 시점에 발동하며 대화 기록 경로를 받으므로,
  그 기록에서 마지막 턴의 답변을 꺼내 재는 것은 가능하다 (2026-07-31 실측 확인).

  🔴 지표 정의를 여기에 다시 쓰지 않는다. check_docs.py 에서 가져온다 —
     두 벌이 되면 반드시 갈라진다 (체계 §5.3 SSOT).

사용
  python check_answer.py --transcript <경로>        마지막 턴 답변을 잰다
  cat hook.json | python check_answer.py            Stop hook 입력(stdin JSON)에서 경로를 읽는다
  python check_answer.py --transcript <경로> --strict   상한을 넘으면 exit 2
  python check_answer.py --log <경로>               측정값을 JSONL 로 «누적»한다 (option)

🔴 기본은 «알린다»이지 «막는다»가 아니다.
   --strict 는 Stop hook 에서 답변을 되돌리게 만든다. 그것을 켤지는 사용자가 정한다.
   막으면 우회 동기가 생기고, 우회는 지표만 겨우 만족시키는 최소 행동으로 나타난다.

🔴 이 층의 출력은 «모델에 일부러 닿지 않는다» ([SDD_RM §3.2]<!--r198367223677-->).
   재는 대상이 AI 자신의 답변이라, 결과를 그 자리에서 알리면 규칙을 지키는 쪽이 아니라
   검사를 피하는 쪽이 싸진다 — 백틱으로 감싸기·표로 옮기기는 비용이 거의 0 이다.
   그래서 exit 0(알림형)이 이 층에서는 «결함이 아니라 선택»이다.
   🔴 대신 사람이 볼 자리를 --log 로 연다. 자동으로 읽는 장치는 붙이지 않는다 —
      붙이는 순간 그 경로로 다시 모델에 닿아 위에서 끊은 고리가 되살아난다.

🔴 --strict 여도 «전부» 되돌리지는 않는다 ([SDD_RM §3.2]<!--r198367223677--> 등급 축).
   가르는 기준은 «사실을 못 찾게 만드는가» 다 —
     되먹인다: R1 표지 없는 지칭어  → 원본을 영영 찾지 못한다
     삼킨다:   W5·W6·W7 밀도·폭·열 → 불편하지만 뜻은 전달된다
   hook H2 의 축(«그 자리에서 고치는 비용»)을 그대로 쓸 수 없다.
   답변은 되돌리는 비용이 파일보다 크기 때문이다.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from datetime import datetime
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from check_docs import (          # noqa: E402  — 지표 정의의 정본은 저쪽이다
    BOLD, REF_CLASSES, SECTION_MARKS, SECTION_REF, TERM_WIDTH, workspace_marks,
    LOOKBACK, Thresholds, count_cells, display_width, fence_mask, strip_quote, strip_tags,
    keyed_alias_view, mask_spans,
)
import display_language as DL  # noqa: E402 — 화면 알림 · 지적 문장은 사전에서 꺼낸다(DD-RM-89 · DD-RM-94)
import struct_words as SW  # noqa: E402 — 지칭어 표지 낱말은 낱말표의 «지칭어 표지» 갈래가 갖는다(DD-RM-91 · DD-RM-94)


# ── 답변의 언어 (DD-RM-94 · documents/SDD/020_SDD_rule_monitoring/032_hook_answer.md §3.2.1<!--r793592764664-->) ──
#   🔴 표지 낱말은 언어를 고르지 않는다 — 낱말표의 고를 수 있는 언어마다 낱말을 «모두» 받는다(SR-230).
#      답변 글의 언어나 표시 언어로 좁히면 다른 언어로 읽는 사람에게 옳게 쓴 답변이 걸린다.
#   🔴 문서 검사(`check_docs`)는 이 합집합을 쓰지 않는다 — 문서는 그 루트의 문서 언어로 받는다(DD-RM-60).
#   🔴 한국어 낱말의 지금 정본은 `check_docs` 의 상수다 — 낱말표 ko 갈래는 그것과 같아야 하고 시험이 맞댄다
#      (두 벌 + 시험 · 2026-11-23 조정자 위임 결정 · `check_docs` 는 고치지 않는다).
REF_MARK_NAMES = {          # `check_docs.REF_CLASSES` 의 계열 이름 → 낱말표 이름
    "작업 원칙": "mark.ref.principle",
    "검사 코드": "mark.ref.check_code",
    "hook": "mark.ref.hook",
    "변종·표본": "mark.ref.variant_sample",
    "판 번호": "mark.ref.edition",
}
SECTION_MARK_NAME = "mark.section"


def language_marks(classes: list, sec_marks: tuple) -> tuple[list, tuple, frozenset]:
    """표지 낱말에 낱말표의 «고를 수 있는 모든 언어» 낱말을 더한다 — 더하기만 한다(DD-RM-27 규율 1).

    셋째 값은 «새로 더해진» 낱말이다 — `has_mark` 가 그 낱말만 낱말 경계로 읽는다.
    """
    langs = SW.available()
    have = {w for _n, _p, ms, _w in classes for w in ms} | set(sec_marks)
    out = []
    for name, pat, marks, want in classes:
        key = REF_MARK_NAMES.get(name)
        extra = [w for lg in langs for w in (SW.table(lg).get(key, []) if key else [])]
        out.append((name, pat, tuple(dict.fromkeys(tuple(marks) + tuple(extra))), want))
    secs = [w for lg in langs for w in SW.table(lg).get(SECTION_MARK_NAME, [])]
    merged = tuple(dict.fromkeys(tuple(sec_marks) + tuple(secs)))
    added = frozenset(w for _n, _p, ms, _w in out for w in ms) | frozenset(merged)
    return out, merged, added - have


def has_mark(pre: str, marks, added: frozenset) -> bool:
    """창 안에 표지가 있나 — 🔴 새로 더한 라틴 글자 낱말은 «낱말 경계» 로만 받는다(2026-11-23 · IT-51 흔한 말).

    한국어 낱말 · 원래 있던 낱말은 종전대로 글자 포함으로 본다 — 한국어 답변의 판정을 바꾸지 않는다.
    경계 없이 받으면 `checkout` · `explanation` · `filesystem` 이 표지로 읽혀 지적을 놓친다(2026-11-23 실측).
    """
    for k in marks:
        if k in added and _LATIN.search(k):
            if re.search(rf"(?<![A-Za-z]){re.escape(k)}(?![A-Za-z])", pre):
                return True
        elif k in pre:
            return True
    return False


def _display_lang() -> str:
    """지적 문장을 낼 표시 언어 — 묶은 것이 없으면 지금 폴더로 한 번 고른다(`DL.t` 와 같은 물러섬)."""
    return DL._bound if DL._bound is not None else DL.bind(Path.cwd())


def marker_example(name: str, want: str) -> str:
    """지적 문장 안의 예시 표지 — 표시 언어의 «쓰는 낱말» + 예시 번호(`작업 원칙 WP-28` · `principle WP-28`)."""
    key = REF_MARK_NAMES.get(name)
    if not key:
        return want
    return f"{SW.written(key, _display_lang())} {want.split()[-1]}"


_HANGUL = re.compile(r"[가-힣]")
_LATIN = re.compile(r"[A-Za-z]")


def answer_language(body: list[str]) -> str:
    """답변 언어 — 기록 칸 `lang` 전용이다. 🔴 판정에 쓰지 않는다(DD-RM-94).

    글자가 든 줄 가운데 한글이 든 줄의 비율로 가른다 — 0.6 이상 `ko` · 0.1 이하 `en` · 그 사이 `mixed`.
    한국어 답변에도 경로 · 표 행처럼 한글 없는 줄이 섞이므로 «한 줄이라도» 로 가르지 않는다.
    """
    ko = sum(1 for l in body if _HANGUL.search(l))
    en = sum(1 for l in body if not _HANGUL.search(l) and _LATIN.search(l))
    total = ko + en
    if total == 0:
        return "mixed"
    ratio = ko / total
    return "ko" if ratio >= 0.6 else "en" if ratio <= 0.1 else "mixed"


def is_real_user_turn(entry: dict) -> bool:
    """진짜 사용자 발언인가 — 🔴 도구 결과도 `type: user` 로 기록된다.

    실측(2026-07-31): 한 세션의 `user` 항목 209건 중 **192건이 tool_result** 였다.
    이것을 가르지 않으면 도구를 부를 때마다 턴이 초기화돼 답변이 통째로 비어 보인다.
    """
    c = entry.get("message", {}).get("content")
    if isinstance(c, str):
        return True
    if isinstance(c, list):
        return not any(isinstance(b, dict) and b.get("type") == "tool_result" for b in c)
    return False


def last_turn_text(transcript: Path) -> str:
    """마지막 사용자 발언 이후의 assistant 텍스트를 모두 잇는다.

    한 턴은 텍스트 블록을 여러 개 낼 수 있다(도구 호출 앞뒤의 설명).
    마지막 블록만 보면 짧은 머리말만 재게 되므로 **턴 전체**를 모은다.

    🔴 **다른 harness 의 전사는 공용 모듈이 읽는다**([DD-RM-03]<!--r198367223677--> «다른 harness») —
       Antigravity 꼴이면 그쪽 답을 쓰고, 아니면(어댑터가 없을 때도) 아래 Claude 꼴로 읽는다.
    """
    try:
        sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "hooks"))
        import harness as _h
        agy = _h.agy_last_reply(transcript)
        if agy is not None:
            return agy
    except Exception:
        pass
    blocks: list[str] = []
    for line in transcript.read_text(encoding="utf-8", errors="replace").splitlines():
        try:
            d = json.loads(line)
        except Exception:
            continue
        t = d.get("type")
        if t == "user":
            if is_real_user_turn(d):
                blocks.clear()                 # 새 턴이 시작됐다
        elif t == "assistant":
            for b in d.get("message", {}).get("content", []):
                if isinstance(b, dict) and b.get("type") == "text" and b.get("text", "").strip():
                    blocks.append(b["text"])
    return "\n".join(blocks)


def measure(text: str, root: Path | None = None) -> dict:
    """check_docs 와 같은 잣대로 답변을 잰다. 코드 펜스는 뺀다.

    🔴 `root`(작업공간)를 주면 저장소들의 표지 낱말을 «합집합» 으로 본다 (SR-77 · [SDD_RM §5.6]<!--r957812193192-->).
       답변은 저장소에 속하지 않는다 — 한 답변이 여러 저장소를 함께 말하므로
       한 저장소의 잣대로 재면 «옳게 쓴 답변» 이 걸린다(OC-0015 둘째 「어긋날 때」).
    """
    classes, sec_marks = (workspace_marks(root) if root is not None
                          else (REF_CLASSES, SECTION_MARKS))
    classes, sec_marks, added = language_marks(classes, sec_marks)   # 언어마다 낱말 — 고르지 않는다(DD-RM-94)
    # 🔴 창이 표지보다 좁으면 넣어도 안 읽힌다 — check_docs 와 같은 규칙이다 ([SDD_RM §5.6]<!--r957812193192-->)
    back = max([LOOKBACK] + [len(k) + 2 for k in sec_marks]
               + [len(k) + 2 for _n, _p, ms, _w in classes for k in ms])
    lines = text.splitlines()
    mask = fence_mask(lines)        # 판정의 정본은 check_docs 하나다 (2026-08-22)
    body = [l for i, l in enumerate(lines) if not mask[i] and l.strip()]
    n = max(len(body), 1)

    cols = 0
    for line in body:
        s = strip_quote(line)
        if s.startswith("|"):
            cols = max(cols, count_cells(s) - 1)

    bare: list[str] = []
    for line in body:
        s = strip_quote(line)
        if s.startswith("|"):                  # 표는 헤더가 표지 노릇을 한다 (작업 원칙 WP-29)
            continue
        # 🔴 문서 검사와 «같은 함수» 로 읽는다 (2026-09-14 · [SDD_RM §3.2]<!--r198367223677--> · Q-251) —
        #    숨은번호를 빼고(표지 거리를 먹지 않게), 열쇠 붙은 별명 «안» 은 찾지 않는다.
        #    2026-09-14 전에는 이 층만 숨은번호를 안 지워 `[체계 §5.2]<!--r…-->·§4.4` 의 둘째가 표지를 잃었다.
        s2, keyed = keyed_alias_view(line)
        clean = mask_spans(re.sub(r"`[^`]*`", lambda m: " " * len(m.group(0)), s2), keyed)
        marked = s2.replace("`", " ")
        for _name, pat, marks, want in classes:
            for m in pat.finditer(clean):
                pre = marked[max(0, m.start() - back):m.start()]
                if not has_mark(pre, marks, added):
                    bare.append(DL.t("check_answer.finding.bare_ref", ref=m.group(0),
                                     example=marker_example(_name, want)))
        for m in SECTION_REF.finditer(clean):
            pre = marked[max(0, m.start() - back):m.start()]
            if has_mark(pre, sec_marks, added) or ".md" in pre or pre.rstrip().endswith(")"):
                continue
            bare.append(DL.t("check_answer.finding.bare_section", ref=m.group(0)))

    return {
        "lines": len(body),
        "bold_per10": sum(len(BOLD.findall(l)) for l in body) / n * 10,
        # 🔴 표 행은 «넘친 줄» 로 세지 않는다 · 센 줄에는 남긴다 (2026-11-12 `W4` · `Q-371` ·
        #    [DD-RM-07]<!--r297807378910-->) — 문서 검사(`check_docs.metrics_of`)와 같은 규칙의 사본이다.
        "overflow_pct": sum(1 for l in body if display_width(strip_tags(l)) > TERM_WIDTH
                            and not l.lstrip().startswith("|")) / n * 100,
        "max_cols": cols,
        "bare_refs": list(dict.fromkeys(bare)),
        "lang": answer_language(body),   # 기록 전용 — 판정에 쓰지 않는다(DD-RM-94)
    }


def judge(m: dict, th: Thresholds) -> tuple[list[str], list[str]]:
    """(되먹일 것, 알리기만 할 것) 두 층으로 가른다 — [SDD_RM §3.2]<!--r198367223677-->.

    🔴 축은 «사실을 못 찾게 만드는가» 다. 문서 검사(hook H2)의 축과 다르다 —
       저쪽은 «그 자리에서 고치는 비용이 작은가» 를 물었다.
    🔴 1단(알림형)에서는 이 구분이 «쓰이지 않는다». 그래도 먼저 넣는 이유는
       2단으로 올릴 때 코드와 등재를 동시에 건드리지 않기 위해서다.
    """
    feedback: list[str] = []                  # 되먹인다 — 원본을 찾지 못하게 만든다
    notice: list[str] = []                    # 삼킨다 — 불편하지만 뜻은 전달된다

    long_enough = m["lines"] >= th.min_lines
    if long_enough and m["bold_per10"] > th.bold_per10:
        notice.append(DL.t("check_answer.finding.w5", value=f"{m['bold_per10']:.1f}",
                           limit=f"{th.bold_per10:g}"))
    if long_enough and m["overflow_pct"] > th.overflow_pct:
        notice.append(DL.t("check_answer.finding.w6", width=TERM_WIDTH, value=f"{m['overflow_pct']:.1f}",
                           limit=f"{th.overflow_pct:g}"))
    if m["max_cols"] > th.table_cols:
        notice.append(DL.t("check_answer.finding.w7", value=m["max_cols"], limit=th.table_cols))
    if m["bare_refs"]:
        head = " · ".join(m["bare_refs"][:4])
        more = (DL.t("check_answer.finding.more", count=len(m["bare_refs"]) - 4)
                if len(m["bare_refs"]) > 4 else "")
        feedback.append(DL.t("check_answer.finding.r1", count=len(m["bare_refs"]), head=head, more=more))
    return feedback, notice


_H = ""                        # 이번 실행의 harness — 껍데기가 계약을 지키는 데 쓴다
_OUT = sys.stdout              # 사람용 출력이 갈 자리


def _harness(payload: dict | None) -> str:
    """어느 harness 인가 — 어댑터가 있으면 그것에 묻는다.

    🔴 **없으면 조용히 «모름» 이다** — 이 검사기는 `hooks/` 없이도 도는 도구다.
    """
    try:
        sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "hooks"))
        import harness as _h
        return _h.which(payload or {})
    except Exception:
        return ""


def payload_root(payload: dict | None) -> str:
    """hook payload 가 주는 작업 뿌리 — 공용 모듈이 harness 마다 고른다([DD-RM-03]<!--r198367223677--> «다른 harness»).

    🔴 키를 여기서 직접 읽지 않는다 — Antigravity 는 판에 따라 `cwd` 를 주지 않고 `workspacePaths` 만 준다
       (`agy 1.2.1` · 2026-09-11 · `1.5.10` 은 `cwd` 도 준다 · 2026-11-17 `Q-457`).
       어댑터가 없으면 종전대로 `cwd` 다.
    """
    d = payload or {}
    try:
        sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "hooks"))
        import harness as _h
        return _h.project_root(d)
    except Exception:
        return str(d.get("cwd") or "")


def payload_transcript(payload: dict | None) -> str:
    """hook payload 가 주는 대화 기록 경로 — `transcript_path` · `transcriptPath` 둘 다 받는다(공용 모듈)."""
    d = payload or {}
    try:
        sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "hooks"))
        import harness as _h
        return _h.transcript_path(d)
    except Exception:
        return str(d.get("transcript_path") or "")


def _outside_doc_system(where: str) -> bool:
    """hook 으로 불렸는데 문서 체계 밖이면 참 — 그때는 재지도 기록하지도 않는다([DD-RM-68]<!--r529845604762--> · [SR-194]).

    🔴 **어댑터가 없으면 «밖이 아니다»** — 이 검사기는 `hooks/` 없이도 도는 도구라, 문턱을 못 물으면 종전대로 돈다.
    """
    try:
        sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "hooks"))
        import harness as _h
        return _h.doc_system_root(where) is None
    except Exception:
        return False


_ASK = object()   # `_log_dir` 의 «아직 안 물었다» 표지 — `None` 은 «물었는데 모른다» 다


def _log_dir(root: Path, orig=_ASK) -> Path:
    """hook 으로 불렸을 때 기록을 쌓을 폴더 — 그 저장소 원래 작업 폴더의 부모다([DD-RM-72]<!--r405974970011--> · [SDD_RM §3.2]<!--r198367223677-->).

    🔴 세션 폴더의 부모가 아니다 — 저장소 하위 폴더로 연 세션도 표지 문은 위로 올라가며 통과하므로,
       세션 폴더의 부모를 쓰면 기록이 저장소 «안» 에 생긴다(2026-11-12 · `Q-400`).
    🔴 자리는 표면 검토 hook 과 같은 공용 함수(`harness.original_folder` 의 부모 = `harness.log_home`)가 정한다 — 사본을 만들지 않는다.
       종전의 «표지 루트의 부모» 는 module 루트에서 저장소 안, 떼어 낸 작업 폴더에서 그 모음 폴더였다(`Q-402` · `Q-408`).
       어댑터가 없으면 종전대로 «그 폴더의 부모» 다(`_outside_doc_system` 과 같은 물러섬).
    🔴 `orig` 를 주면 git 을 다시 부르지 않는다 — 기록 행의 칸(`_folder_keys`)과 같은 답을 쓴다(Q-494).
    """
    if orig is _ASK:
        orig = _original_folder(root)
    return orig.parent if orig is not None else root.parent


def _original_folder(root: Path) -> Path | None:
    """`root` 가 든 저장소의 원래 작업 폴더 — 공용 함수의 답이다([DD-RM-72]<!--r405974970011-->). 어댑터가 없으면 `None`."""
    try:
        sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "hooks"))
        import harness as _h
        return _h.original_folder(root)
    except Exception:
        return None


def _folder_keys(root: Path, orig: Path | None) -> dict:
    """기록 행이 밝히는 저장소 · 떼어 낸 작업 폴더 (Q-494 · [DD-RM-72]<!--r405974970011--> · 2026-11-19).

    🔴 표면 검토 기록(`check_surface.repo_name` · `worktree_name`)과 같은 꼴이다 —
       `repo` 는 원래 작업 폴더 이름, `worktree` 는 떼어 낸 폴더에서 돈 회차에만 둔다.
       어댑터를 못 읽으면 `repo` 는 루트 이름이고 `worktree` 는 두지 않는다.
    """
    keys = {"repo": orig.name if orig is not None else root.name}
    try:
        if orig is not None and orig.resolve() != root.resolve():
            keys["worktree"] = root.name
    except OSError:
        pass
    return keys


def write_log(path: str, m: dict, feedback: list[str], notice: list[str],
              harness: str = "", folder: dict | None = None) -> None:
    """측정값 한 줄을 JSONL 로 덧붙인다 — «사람이 나중에 재는» 자리다 ([SDD_RM §3.2]<!--r198367223677-->).

    🔴 통과한 턴도 남긴다. 발화율은 분모가 있어야 나오므로 걸린 것만 적으면 못 잰다.
    🔴 **한 파일에 harness 가 섞인다** — 그래서 `harness` 필드를 적는다([SDD_RM §18.6]<!--r291712787125-->).
       자리를 나누면 회전이 따로 돌고 조회할 곳이 둘이 된다.
    🔴 실패해도 조용히 넘어간다 — 기록이 턴을 막는 일은 만들지 않는다.
    🔴 `newline=""` 이 없으면 Windows 가 `LF` 를 CRLF 로 바꾼다 — 회전은 `write_bytes`
       라 한 파일에 줄끝이 섞인다(요구 SR-18 · `Q-181` · 2026-09-01).
    """
    rec = {
        "at": datetime.now().astimezone().isoformat(timespec="seconds"),
        # 🔴 자리를 harness 마다 나누지 «않는다» — 조회할 곳이 둘이 되면
        #    사람이 「어디를 보나」를 매번 묻는다. 가르는 것은 «필드» 다 ([SDD_RM §18.6]<!--r291712787125-->).
        "harness": harness or "unknown",
        # 🔴 어느 저장소 · 어느 떼어 낸 작업 폴더의 턴인가 (Q-494 · [DD-RM-72]<!--r405974970011-->) — `_folder_keys`
        **(folder or {}),
        "lines": m["lines"],
        "bold_per10": round(m["bold_per10"], 2),
        "overflow_pct": round(m["overflow_pct"], 1),
        "max_cols": m["max_cols"],
        "bare_refs": len(m["bare_refs"]),
        "lang": m.get("lang", "mixed"),   # 답변 언어 — 판정에 쓰지 않는다(DD-RM-94)
        "codes": [s[1:s.index("]")] for s in feedback + notice if "]" in s],
    }
    try:
        f = Path(path).expanduser()
        f.parent.mkdir(parents=True, exist_ok=True)
        with f.open("a", encoding="utf-8", newline="") as fh:
            fh.write(json.dumps(rec, ensure_ascii=False) + "\n")
        rotate_log(f)
    except Exception:
        pass


LOG_MAX_LINES = 5000          # 회전 상한 — 넘으면 «앞» 을 버린다
LOG_CHECK_BYTES = 512 * 1024  # 이보다 작으면 줄을 세지 않는다 (싼 검사 먼저)


def rotate_log(f: Path) -> None:
    """로그가 상한을 넘으면 앞부분을 버린다 (2026-08-15 · [SDD_RM §3.2]<!--r198367223677-->).

    🔴 날짜별 파일로 나누지 «않는다» — 읽는 자리가 갈리면 「나중에 재는」 일이
       파일을 모으는 일부터 시작하게 된다. 파일 하나를 유지하는 편이 값이 크다.
    🔴 크기로 먼저 거른다 — 매 턴 전체를 읽으면 턴마다 비용이 붙는다.
    🔴 `write_text` 가 아니라 `write_bytes` 다 — Windows 에서 LF 가 CRLF 로 바뀌어
       JSONL 이 조용히 두 배가 된다(2026-07 실사고와 같은 원인).
    """
    try:
        if f.stat().st_size < LOG_CHECK_BYTES:
            return
        lines = f.read_text(encoding="utf-8").splitlines()
        if len(lines) <= LOG_MAX_LINES:
            return
        keep = "\n".join(lines[-LOG_MAX_LINES:]) + "\n"
        f.write_bytes(keep.encode("utf-8"))
    except Exception:
        pass


def _run() -> tuple[int, dict]:
    DL.bind_from_argv()  # 도움말도 표시 언어로 — 만들기 «전» 에 묶는다(DD-RM-88)
    ap = argparse.ArgumentParser(description=DL.t("check_answer.help.description"))
    ap.add_argument("--transcript", help=DL.t("check_answer.help.transcript"))
    ap.add_argument("--root", default="", help=DL.t("check_answer.help.root"))
    ap.add_argument("--strict", action="store_true",
                    help=DL.t("check_answer.help.strict"))
    ap.add_argument("--quiet", action="store_true", help=DL.t("check_answer.help.quiet"))
    ap.add_argument("--log", metavar=DL.t("check_answer.help.metavar_path"),
                    help=DL.t("check_answer.help.log"))
    args = ap.parse_args()

    # 🔴 --transcript 가 주어지면 stdin 을 «읽지 않는다».
    #    읽으면 파이프가 닫힐 때까지 멈춘다 — 수동 실행에서 무한 대기가 된다(2026-08-02 실측).
    #    stop_hook_active 는 hook 경로에서만 오므로 이 분기로 잃는 것이 없다.
    payload: dict = {}
    if not args.transcript and not sys.stdin.isatty():
        try:
            payload = json.loads(sys.stdin.read() or "{}")
        except Exception:
            payload = {}
        if not isinstance(payload, dict):
            payload = {}

    # 🔴 이미 이 hook 때문에 되돌아온 턴이면 관여하지 않는다 — 없으면 무한루프가 된다.
    #    되돌린 답변이 또 걸리고, 그 답변이 또 걸린다. session_close_notice.py 와 같은 방어다.
    global _H, _OUT
    _H = _harness(payload)
    # 🔴 Codex·Antigravity 는 stdout 에 «유효 JSON» 만 있어야 한다([SDD_RM §18.3]<!--r684526218737-->).
    #    이 검사기의 사람용 출력은 그 자리에서 stderr 로 간다 — 모델에는 닿지 않는다([SDD_RM §3.2]<!--r198367223677-->).
    _OUT = sys.stderr if _H in ("codex", "antigravity") else sys.stdout
    if payload.get("stop_hook_active") or _reentered(payload, _H):
        return 0, payload
    # 🔴 hook 으로 불렸을 때만 문턱을 묻는다 — 손으로 부른 회차(`--transcript`)는 어디서든 잰다.
    #    밖이면 기록도 남기지 않는다 — 모든 project 의 부모 폴더에 기록이 흩어지던 자리다(2026-11-11).
    if payload and _outside_doc_system(args.root or payload_root(payload) or "."):
        return 0, payload

    # 화면 알림의 표시 언어 — 그 루트의 차례로 한 번 고른다(DD-RM-88). 루트를 고르는 길은 아래 측정과 같다.
    DL.bind(Path(args.root or payload_root(payload) or ".").resolve())
    path = args.transcript or payload_transcript(payload)
    if not path:
        print(DL.t("check_answer.no_transcript_path"), file=sys.stderr)
        return 0, payload                          # 🔴 알 수 없으면 조용히 통과한다. 막지 않는다

    p = Path(path)
    if not p.is_file():
        print(DL.t("check_answer.transcript_missing", path=p), file=sys.stderr)
        return 0, payload

    text = last_turn_text(p)
    if not text.strip():
        return 0, payload

    # 🔴 harness 변수에 기대지 «않는다» ([SDD_RM §18.5]<!--r836101048345-->) — payload 가 뿌리를 준다(Claude · Codex 는 `cwd` · Antigravity 는 판에 따라 `cwd` 또는 `workspacePaths` — 공용 모듈이 고른다).
    #    `${CLAUDE_PROJECT_DIR}` 의 짝이 Codex 에는 없고, 배포 «시점» 에는
    #    어느 저장소에서 돌지 알 수 없다. 그래서 그 값을 «받아서» 쓴다.
    root = Path(args.root or payload_root(payload) or ".").resolve()
    th = Thresholds.load(root, {})
    m = measure(text, root)
    feedback, notice = judge(m, th)

    if args.log or payload:
        # 🔴 원래 작업 폴더는 한 번만 묻는다 — 기록 자리와 행의 칸이 같은 답을 쓴다(git 부르기가 늘지 않는다 · Q-494).
        orig = _original_folder(root)
        folder = _folder_keys(root, orig)
    if args.log:
        # 🔴 통과·미통과를 가리지 않고 남긴다. harness 는 «필드» 로 가른다([SDD_RM §18.6]<!--r291712787125-->)
        #    손으로 준 `--log` 는 그 경로가 이긴다 — 사람이 고른 자리다([SDD_RM §3.2]<!--r198367223677-->).
        write_log(args.log, m, feedback, notice, harness=_harness(payload), folder=folder)
    elif payload:
        # 🔴 hook 은 경로를 넘기지 않는다 — 검사기가 «그 저장소 원래 작업 폴더의 부모» 로 정한다([DD-RM-72]<!--r405974970011--> · [SDD_RM §3.2]<!--r198367223677-->).
        #    harness 변수에 기대지 않아 harness 마다 같은 규칙 하나다.
        write_log(str(_log_dir(root, orig) / ".answer_metrics.jsonl"), m, feedback, notice,
                  harness=_harness(payload), folder=folder)

    if not feedback and not notice:
        if not args.quiet:
            print(DL.t("check_answer.pass", lines=m["lines"], bold=f"{m['bold_per10']:.1f}",
                       overflow=f"{m['overflow_pct']:.1f}", cols=m["max_cols"]), file=_OUT)
        return 0, payload

    # 🔴 --strict 여도 되먹임 등급이 «비어 있으면» 막지 않는다.
    #    볼드 밀도 하나로 답변을 되돌리면 곧 우회 대상이 된다([SDD_RM §3.2]<!--r198367223677-->).
    blocking = bool(args.strict and feedback)
    where = sys.stderr if blocking else _OUT

    print(DL.t("check_answer.head", lines=m["lines"], count=len(feedback) + len(notice)), file=where)
    for s in feedback:
        print(f"  {s}", file=where)
    for s in notice:
        print(f"  {s}", file=where)
    if blocking:
        print(DL.t("check_answer.redo_hint"), file=where)
    return (2 if blocking else 0), payload


def _reentered(payload: dict, h: str) -> bool:
    """Antigravity 에는 `stop_hook_active` 가 없다 — `executionNum` 이 그 자리다."""
    if h != "antigravity":
        return False
    try:
        return int(payload.get("executionNum") or 0) > 0
    except (TypeError, ValueError):
        return False


def _quiet_exit() -> int:
    """실패해도 그 harness 의 «조용함» 꼴로 빠진다 — Codex · Antigravity 는 JSON 이 있어야 한다."""
    try:
        sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "hooks"))
        import harness as _h
        _h.silent(harness=_H or None)
    except Exception:                                       # noqa: BLE001
        pass
    return 0


def main() -> int:
    """harness 계약을 지키는 껍데기 — 그 자리가 요구하면 stdout 에 JSON 을 남긴다."""
    try:
        code, payload = _run()
    except Exception as e:                                  # noqa: BLE001
        # 🔴 스스로 죽을 때는 `exit 0` 으로 빠진다 (Q-480 `B09` · [DD-RM-01]<!--r711883871262-->) —
        #    판정 밖 예외가 traceback 과 0 아닌 종료 코드로 끝나 작업을 멈췄다. 까닭은 stderr 한 줄.
        print(DL.t("check_answer.hook_failed", error=e), file=sys.stderr)
        return _quiet_exit()
    if _H in ("codex", "antigravity"):
        try:
            sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "hooks"))
            import harness as _h
            return _h.silent(harness=_H, payload=payload)   # 🔴 «말하지 않아도» JSON 을 낸다
        except Exception:                                   # noqa: BLE001
            sys.stdout.write("{}")
            return 0
    return code


if __name__ == "__main__":
    sys.exit(main())
