# -*- coding: utf-8 -*-
"""시험이 함께 쓰는 것 — 경로 주입 · 합성 자료 만들기.

🔴 새 의존성을 들이지 않는다. 표준 라이브러리(`unittest`)만 쓴다 —
   이 저장소의 스크립트가 전부 표준만으로 도는데 시험에만 pytest 를 요구하면
   «검사기를 돌리려면 먼저 설치해야 하는» 상태가 된다.
"""

from __future__ import annotations

import json
import sys
import tempfile
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent

for sub in ("scripts", "hooks"):
    p = str(REPO / sub)
    if p not in sys.path:
        sys.path.insert(0, p)


# ── 합성 대화 기록 ────────────────────────────────────────────────

def user_turn(text: str = "고쳐 줘") -> dict:
    """«진짜» 사용자 발언 한 줄."""
    return {"type": "user", "message": {"role": "user", "content": text}}


def tool_result_turn(content: str = "ok") -> dict:
    """도구 결과 — 🔴 이것도 `type: user` 로 기록된다(2026-07-31 실측 209건 중 192건).

    `content` 로 hook 이 되먹인 stderr 를 그대로 실을 수 있다(H7 시험이 쓴다).
    """
    return {"type": "user", "message": {"role": "user", "content": [
        {"type": "tool_result", "tool_use_id": "x", "content": content},
    ]}}


def new_dir_notice_turn(rel: str) -> dict:
    """`doc_check_notice` 의 «폴더 첫 문서» 환기가 되먹여진 턴 (H7 시험용).

    🔴 실물과 같은 문구여야 한다 — H7 은 이 «문자열» 로 판정한다.
    """
    return tool_result_turn(
        f"[doc_check] {rel} — 새 문서다. **배치와 양식을 확인하라.**\n"
        "  · 어디에 둘까 — `doc-place`  «내용» 이 위치를 정한다(폴더 이름이 아니라)\n"
        "  🔴 이 폴더의 첫 문서다 — `doc-place` 로 검토 목록을 밟아야 한다(체계 §2.1)."
    )


def marked_new_dir_notice_turn(rel: str, lang: str) -> dict:
    """표지를 단 «폴더 첫 문서» 환기 — 그 언어 사전의 문장으로 (설계 «남의 문자열 셋에 묶여 있다»).

    위 `new_dir_notice_turn` 은 표지를 달기 전(2026-11-20 전)의 대본 꼴로 남긴다 — 그 꼴도 받는지 잰다.
    """
    import sys as _sys
    _sys.path.insert(0, str(REPO / "scripts"))
    _sys.path.insert(0, str(REPO / "hooks"))
    import display_language as DL  # noqa: PLC0415
    import harness  # noqa: PLC0415
    return tool_result_turn(
        f"{harness.MARK_NEW_DOC} {rel} — " + DL.message("H2.new_doc", lang) + "\n"
        + DL.message("H2.new_doc_where", lang) + "\n"
        + f"  🔴 {harness.MARK_NEW_DIR} " + DL.message("H2.new_dir", lang)
    )


def hook_attachment_turn(rel: str) -> dict:
    """🔴 hook stderr 의 «실물» 기록 형식 (2026-08-08 실전 확인에서 알아냈다).

    `type: "attachment"` 이며 `user` 가 **아니다.**
    이것을 모르고 `t == "user"` 로 좁혔다가 정탐을 죽인 적이 있다.
    """
    return {"type": "attachment", "attachment": {
        "hookEvent": "PostToolUse", "hookName": "doc_check_notice",
        "blockingError": (
            f'[python "…/doc_check_notice.py"]: [doc_check] {rel} — 새 문서다. '
            "**배치와 양식을 확인하라.**\n"
            "  🔴 이 폴더의 첫 문서다 — `doc-place` 로 검토 목록을 밟아야 한다(체계 §2.1)."
        ),
    }}


def skill_turn(skill: str = "ai-vv-dev:doc-place") -> dict:
    """skill 호출이 든 assistant 턴."""
    return {"type": "assistant", "message": {"role": "assistant", "content": [
        {"type": "tool_use", "name": "Skill", "input": {"skill": skill}},
    ]}}


def stop_feedback_turns(text: str) -> list[dict]:
    """`Stop` hook 이 턴을 붙잡았을 때 남는 두 줄 — 실물 꼴(2026-12-19 실측).

    `user` 줄은 `isMeta` 이고 `origin` 이 없다. `H7` 은 이 꼴로 자기 출력을 알아본다.
    """
    return [
        {"type": "user", "isMeta": True,
         "message": {"role": "user", "content": "Stop hook feedback:\n" + text}},
        {"type": "system", "subtype": "stop_hook_summary", "hookErrors": [text]},
    ]


def relayed_turn(kind: str, text: str = "이어서 해 줘") -> dict:
    """다른 세션의 메시지(`peer`) · 부모 세션의 지시(`coordinator`) — `isMeta` 지만 차례다."""
    return {"type": "user", "isMeta": True, "origin": {"kind": kind},
            "message": {"role": "user", "content": text}}


def request_copy_turn(*entries: dict) -> dict:
    """요청 사본 줄 — 앞의 줄들을 다시 담는다. `cwd` 가 없다(실물과 같다)."""
    return {"type": "api-request-blob",
            "message": {"content": [json.dumps(e, ensure_ascii=False) for e in entries]
                        + [t for e in entries for t in _strings(e)]}}


def _strings(node) -> list[str]:
    if isinstance(node, str):
        return [node]
    if isinstance(node, dict):
        return [s for v in node.values() for s in _strings(v)]
    if isinstance(node, list):
        return [s for v in node for s in _strings(v)]
    return []


def edit_turn(*paths: str, tool: str = "Edit", ids: tuple = ()) -> dict:
    """편집 도구 호출이 든 assistant 턴. `ids` 를 주면 호출마다 번호(`id`)를 붙인다."""
    return {"type": "assistant", "message": {"role": "assistant", "content": [
        {"type": "tool_use", "name": tool, "input": {"file_path": p},
         **({"id": ids[i]} if i < len(ids) else {})}
        for i, p in enumerate(paths)
    ]}}


def write_transcript(dirpath: Path, *entries: dict, name: str = "t.jsonl") -> Path:
    """엔트리를 jsonl 로 떨군다 — 실물과 같은 형식이어야 한다."""
    f = dirpath / name
    with f.open("w", encoding="utf-8") as fh:
        for e in entries:
            fh.write(json.dumps(e, ensure_ascii=False) + "\n")
    return f


# ── 합성 문서 ────────────────────────────────────────────────────

FM = """---
type: {type}
updated: 2026-08-04
status: {status}
---
"""


NL = chr(10)


def write_doc(root: Path, rel: str, body: str,
              type_: str = "guide", status: str = "reviewed",
              entrypoint: str | None = None) -> Path:
    """`root` 아래에 문서 하나. frontmatter 는 통과하는 값으로 채운다.

    🔴 `entrypoint` 는 «무엇의» 진입점인가다 (v8.181 · 체계 §5.2) —
       `file`(자기 폴더) · `directory`(옆 폴더). 안 주면 진입점이 아니다.
    """
    f = root / rel
    f.parent.mkdir(parents=True, exist_ok=True)
    fm = FM.format(type=type_, status=status)
    if entrypoint:
        fm = fm.replace("status: " + status,
                        "status: " + status + NL + "entrypoint: " + entrypoint, 1)
    f.write_text(fm + body, encoding="utf-8")
    return f


class TempRepo:
    """임시 저장소 — `with TempRepo() as r:` 로 쓴다."""

    def __init__(self, marked: bool = False) -> None:
        # 🔴 hook 을 «끝까지» 돌리는 시험은 표지를 둔다 — 없으면 hook 이 체계 밖으로 보고 침묵한다(DD-RM-68)
        self.marked = marked

    def __enter__(self) -> "TempRepo":
        self._td = tempfile.TemporaryDirectory()
        self.root = Path(self._td.name)
        (self.root / "documents").mkdir()
        if self.marked:
            (self.root / ".doccheck.json").write_text("{}\n", encoding="utf-8")
        return self

    def __exit__(self, *exc) -> None:
        self._td.cleanup()

    def doc(self, rel: str, body: str, **kw) -> Path:
        return write_doc(self.root, rel, body, **kw)


def codes(findings) -> list[str]:
    """Finding 목록에서 코드만 — 순서를 지켜 뽑는다."""
    return [f.code for f in findings]


# ── 이행 선언을 «옮긴다» — 실물과 같은 모양으로 (2026-08-28 · 체계 §4.4.2) ────
#   🔴 시험 자료가 옛 자리에 표를 두면 회수된 갈래를 재게 된다.
#      쓴 문서에서 표를 «떼어» `Traceability.md` §4 로 옮기고 포인터를 남긴다 —
#      저장소가 실제로 밟은 이행과 같은 절차라 시험이 규격을 따라간다.
import re as _re

_SEP = _re.compile(r"^\|[\s:|-]+\|\s*$")
_OC_ROW = _re.compile(r"^\|\s*\[?~*`?OC-")
_SR_ROW = _re.compile(r"^\|\s*\[?~*`?SR-")
_PTR = "> 이행 선언은 `Traceability.md` §4 가 갖는다."


def _cut_table(lines: list, row_re) -> tuple:
    """표 «전체» 를 떼어 (본문 행들, 시작, 끝) 로 돌려준다. 없으면 (None, 0, 0)."""
    idx = [i for i, l in enumerate(lines) if row_re.match(l)]
    if not idx:
        return None, 0, 0
    lo, hi = min(idx), max(idx)
    while lo > 0 and lines[lo - 1].startswith("|"):
        lo -= 1
    while hi + 1 < len(lines) and lines[hi + 1].startswith("|"):
        hi += 1
    body = [l for l in lines[lo:hi + 1] if not _SEP.match(l)][1:]
    return body, lo, hi


def move_impl_tables(docs: Path) -> Path:
    """쓴 문서의 이행표를 `Traceability.md` §4 로 옮기고 포인터를 남긴다."""
    oc_rows, sr_rows = [], []
    for f in sorted(docs.rglob("*.md")):
        if f.name == "Traceability.md":
            continue
        text = f.read_text(encoding="utf-8")
        kind = ""
        m = _re.match(r"^---\n(.*?)\n---\n", text, _re.S)
        if m:
            for l in m.group(1).splitlines():
                if l.startswith("type:"):
                    kind = l.split(":", 1)[1].strip()
        lines = text.split("\n")
        if kind == "syrs":
            body, lo, hi = _cut_table(lines, _OC_ROW)
            if body:
                oc_rows += body
                lines[lo:hi + 1] = [_PTR]
        elif kind in ("sdd", "sdd_top"):
            body, lo, hi = _cut_table(lines, _SR_ROW)
            if body:
                name = f.name[:-3]
                for l in body:
                    c = [x.strip() for x in l.strip().strip("|").split("|")]
                    while len(c) < 3:
                        c.append("")
                    sr_rows.append(f"| {c[0]} | `{name}` | {c[1]} | {c[2]} |")
                lines[lo:hi + 1] = [_PTR]
        else:
            continue
        f.write_bytes("\n".join(lines).encode("utf-8"))
    out = docs / "Traceability.md"
    out.write_bytes((
        "---\ntype: traceability\nupdated: 2026-08-28\nstatus: reviewed\n---\n\n"
        "# 사슬 집계\n\n## 4. 이행 선언\n\n### 4.1 운용 → 요구\n\n"
        "| 시나리오 | 이 요구들이 이행한다 |\n|---|---|\n" + "\n".join(oc_rows) +
        "\n\n### 4.2 요구 → 설계\n\n| 요구 | 어느 설계 | 절 | 이행물 |\n|---|---|---|---|\n"
        + "\n".join(sr_rows) + "\n").encode("utf-8"))
    C_clear()
    return out


def C_clear() -> None:
    """선언 파서의 캐시를 비운다 — 시험마다 다른 자료를 쓴다."""
    import check_docs as _C
    _C._declaration.cache_clear()


def syrs_files(repo: Path = REPO) -> list[Path]:
    """이 저장소 SyRS 를 이루는 파일 — 진입 파일 + 짝 폴더의 조각(이름순).

    🔴 실물 SyRS 의 문장을 찾는 시험은 «진입 파일 하나» 를 읽지 않는다 —
       2026-10-22 에 «폴더가 된 문서» 로 나눠 요구가 조각으로 갔다(`DD-RM-58`).
    """
    entry = repo / "documents" / "SyRS" / "000_SyRS_ai_agent_skills.md"
    return [entry] + sorted((entry.parent / entry.stem).glob("*.md"))
