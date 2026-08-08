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
        "  🔴 이 폴더의 첫 문서다 — `doc-place` 로 검토 목록을 밟아야 한다(체계 §1.1)."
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
            "  🔴 이 폴더의 첫 문서다 — `doc-place` 로 검토 목록을 밟아야 한다(체계 §1.1)."
        ),
    }}


def skill_turn(skill: str = "ai-agent-skills:doc-place") -> dict:
    """skill 호출이 든 assistant 턴."""
    return {"type": "assistant", "message": {"role": "assistant", "content": [
        {"type": "tool_use", "name": "Skill", "input": {"skill": skill}},
    ]}}


def edit_turn(*paths: str, tool: str = "Edit") -> dict:
    """편집 도구 호출이 든 assistant 턴."""
    return {"type": "assistant", "message": {"role": "assistant", "content": [
        {"type": "tool_use", "name": tool, "input": {"file_path": p}} for p in paths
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


def write_doc(root: Path, rel: str, body: str,
              type_: str = "guide", status: str = "reviewed") -> Path:
    """`root` 아래에 문서 하나. frontmatter 는 통과하는 값으로 채운다."""
    f = root / rel
    f.parent.mkdir(parents=True, exist_ok=True)
    f.write_text(FM.format(type=type_, status=status) + body, encoding="utf-8")
    return f


class TempRepo:
    """임시 저장소 — `with TempRepo() as r:` 로 쓴다."""

    def __enter__(self) -> "TempRepo":
        self._td = tempfile.TemporaryDirectory()
        self.root = Path(self._td.name)
        (self.root / "documents").mkdir()
        return self

    def __exit__(self, *exc) -> None:
        self._td.cleanup()

    def doc(self, rel: str, body: str, **kw) -> Path:
        return write_doc(self.root, rel, body, **kw)


def codes(findings) -> list[str]:
    """Finding 목록에서 코드만 — 순서를 지켜 뽑는다."""
    return [f.code for f in findings]
