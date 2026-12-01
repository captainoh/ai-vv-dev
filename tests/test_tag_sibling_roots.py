# -*- coding: utf-8 -*-
"""루트를 넘는 번호를 같은 작업 트리 안에서 푼다 (SR-131 · SR-55 · SDD_tag_tool §11.5 · §6 · Q-301 2단계).

Top 과 흡수한 module 은 각각 루트다. 한 루트의 문서가 다른 루트의 문서를 번호로 가리키면 —
🔴 종전에는 그 번호를 자기 루트에서만 찾아 «못 풀었다» 로 울었고, 그 경고를 끄려고 번호를 지운 처방이
   한 번 나갔다(`v8.248` · 2026-10-11 `triangle_game`). 번호가 정본이므로 «푸는 쪽» 이 넓어져야 한다.

축 넷을 함께 잰다 — 해소 · 전환 · 갱신 · 검사(`D37`). 한 축만 넓히면 고친 것이 다른 축의 경고를 만든다.
대조군 둘 — module 만 루트로 돌리면 전과 같다 · 같은 번호가 형제 둘에 있으면 풀지 않는다.
"""
from __future__ import annotations

import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import message_assert as MA  # noqa: E402

REPO = Path(__file__).resolve().parent.parent
GEN = REPO / "scripts" / "gen_tags.py"
CHK = REPO / "scripts" / "check_docs.py"

DOC = "---\ntype: reference\nupdated: 2026-10-11\nstatus: reviewed\ntag: t{num}\n---\n\n# {title}\n\n{body}\n"


def _w(p: Path, text: str) -> None:
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_bytes(text.encode("utf-8"))


def _tree(tmp: Path, top_body: str = "본문.", sub_body: str = "본문.", extra=None) -> Path:
    """Top(`documents/`) 과 흡수한 module(`sub/documents/`) — 같은 git 작업 트리."""
    _w(tmp / "documents" / "a.md", DOC.format(num="111111111111", title="최상위", body=top_body))
    _w(tmp / "sub" / "documents" / "b.md", DOC.format(num="222222222222", title="모듈 문서", body=sub_body))
    for rel, text in (extra or {}).items():
        _w(tmp / rel, text)
    for c in (["init", "-q", "."], ["add", "-A"],
              ["-c", "user.email=t@t", "-c", "user.name=t", "commit", "-qm", "x"]):
        subprocess.run(["git", *c], cwd=str(tmp), capture_output=True)
    return tmp


def _gen(root: Path, *args: str) -> subprocess.CompletedProcess:
    return subprocess.run([sys.executable, str(GEN), "--root", str(root), *args],
                          capture_output=True, text=True, encoding="utf-8")


def _chk(root: Path, *args: str) -> str:
    out = subprocess.run([sys.executable, str(CHK), "--root", str(root), *args],
                         capture_output=True, text=True, encoding="utf-8")
    return out.stdout + out.stderr


# ── 전환 · 갱신 — Top 의 문서가 module 문서를 링크로 가리킨다 ─────────────────────────

def test_conversion_keys_a_link_into_a_sibling_root(tmp_path: Path) -> None:
    """🔴 경로가 형제 루트에 들면 그 루트의 파일 닻을 단다 — 실측 `triangle_game` 초기 구간 «경위» 9 개."""
    root = _tree(tmp_path, top_body="[모듈 문서](../sub/documents/b.md) 를 본다.")
    _gen(root, "--convert-links")
    assert "](../sub/documents/b.md)<!--r222222222222-->" in (root / "documents/a.md").read_text("utf-8")


def test_update_does_not_call_a_sibling_key_dead(tmp_path: Path) -> None:
    """🔴 전환만 넓히면 다음 `--check` 가 그 번호를 «사전에서 못 찾았다» 로 울린다 — 갱신도 형제를 본다."""
    root = _tree(tmp_path, top_body="[모듈 문서](../sub/documents/b.md)<!--r222222222222--> 를 본다.")
    _gen(root)                                         # 사전을 세운다
    out = _gen(root, "--check")
    assert "못 찾았다" not in out.stdout + out.stderr


def test_update_follows_a_moved_sibling_file(tmp_path: Path) -> None:
    """번호가 정본이다 — module 문서가 옮겨 가도 Top 의 링크 경로가 따라온다(번호에 의한 갱신)."""
    root = _tree(tmp_path, top_body="[모듈 문서](../sub/documents/b.md)<!--r222222222222--> 를 본다.")
    (root / "sub/documents/x").mkdir()
    (root / "sub/documents/b.md").rename(root / "sub/documents/x/b.md")
    _gen(root, "--sync-refs")
    assert "](../sub/documents/x/b.md)<!--r222222222222-->" in (root / "documents/a.md").read_text("utf-8")


# ── 해소 ─────────────────────────────────────────────────────────────────

def test_resolve_finds_a_sibling_root(tmp_path: Path) -> None:
    root = _tree(tmp_path)
    out = _gen(root, "--resolve", "r222222222222").stdout
    assert MA.rendered("gen_tags.resolved", num="222222222222", where="형제 루트") in out


def test_module_alone_does_not_see_the_top(tmp_path: Path) -> None:
    """대조군 — 형제 목록은 «그 실행의 루트 목록» 이다. module 만 돌리면 형제가 없다(캐시가 맡는다)."""
    root = _tree(tmp_path)
    out = _gen(root / "sub", "--resolve", "r111111111111").stdout
    assert MA.rendered("gen_tags.unresolved", num="111111111111") in out


# ── 검사 `D37` ──────────────────────────────────────────────────────────────

def test_d37_resolves_through_a_sibling_root(tmp_path: Path) -> None:
    """module 문서가 Top 의 닻을 번호로 가리킨다 — 모든 루트를 함께 재면 «풀린다»."""
    root = _tree(tmp_path, sub_body="[최상위]<!--r111111111111--> 를 따른다.")
    out = _chk(root, "--all-roots")
    assert "r111111111111" not in out


def test_d37_still_fires_when_the_module_runs_alone(tmp_path: Path) -> None:
    """대조군 — module 만 루트로 돌리면 Top 이 형제가 아니다 · 캐시에도 없으니 운다.

    밖 캐시 «파일» 은 비워 둔다 — 없으면 번호마다 판정하지 않고 «판정 보류» 로 간다(Q-373 · SDD_tag_tool §11.5).
    """
    root = _tree(tmp_path, sub_body="[최상위]<!--r111111111111--> 를 따른다.")
    (root / "sub" / "documents" / "Tag_external.md").write_bytes(b"")
    out = _chk(root / "sub")
    assert "D37" in out and "r111111111111" in out


def test_number_in_two_siblings_is_not_resolved(tmp_path: Path) -> None:
    """🔴 같은 번호가 형제 둘에 있으면 어느 쪽인지 정할 수 없다 — 풀지 않는다(SR-131)."""
    twin = DOC.format(num="333333333333", title="겹친 닻", body="본문.")
    root = _tree(tmp_path, top_body="[겹친 닻]<!--r333333333333--> 를 본다.",
                 extra={"sub/documents/c.md": twin, "other/documents/c.md": twin})
    out = _gen(root, "--resolve", "r333333333333").stdout
    first = out.split("── sub")[0] if "── sub" in out else out
    assert "333333333333 — 형제 루트" not in first
