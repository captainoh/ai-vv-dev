# -*- coding: utf-8 -*-
"""Tag 정규식이 «경로형» `[별명](경로)<!--r번호-->` 를 읽나 (체계 §5.3.1 · v8.113).

🔴 «평이형 대조군» 을 함께 둔다 — 경로형만 재면 종전에 되던 것이 깨져도 안 보인다.
🔴 성격이 둘이다 — 못 잡는 것(검출)과 잘못 하는 것(동작). 뒤엣것이 문서를 낡게 한다.
"""
from __future__ import annotations

import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))

import check_docs as C  # noqa: E402
import gen_tags as G  # noqa: E402

NUM = "478213905566"


# ── 검출 누락 넷 ─────────────────────────────────────────────────────
def test_tag_twice_sees_the_path_form() -> None:
    """열쇠가 두 번 붙은 표기 — 경로가 끼어도 잡아야 한다."""
    plain = f"[a]<!--r{NUM}-->[b]<!--r{NUM}-->"
    path = f"[a](x.md)<!--r{NUM}-->[b](y.md)<!--r{NUM}-->"
    assert C.TAG_TWICE.search(plain)          # 대조군
    assert C.TAG_TWICE.search(path)


def test_tag_alias_strips_the_path_form() -> None:
    """별명을 떼는 데 쓴다 — 못 떼면 `검사 R1` 판정에 글자가 남는다."""
    plain = f"[체계 §5.6]<!--r{NUM}-->"
    path = f"[체계 §5.6](04a_checks.md)<!--r{NUM}-->"
    assert C.TAG_ALIAS.sub("", plain) == ""   # 대조군
    assert C.TAG_ALIAS.sub("", path) == ""


def test_title_tag_is_stripped_from_the_path_form() -> None:
    """사전의 「절」 칸에서 표기를 뗀다."""
    plain = f"3.7.3 문서 구성 [구성]<!--t{NUM}-->"
    path = f"3.7.3 문서 구성 [구성](03b.md)<!--t{NUM}-->"
    assert G.TAG_IN_TITLE.sub("", plain) == "3.7.3 문서 구성"   # 대조군
    assert G.TAG_IN_TITLE.sub("", path) == "3.7.3 문서 구성"


def test_span_key_reads_the_path_form() -> None:
    """코드 span 뒤의 열쇠 — 경로가 끼면 못 읽었다."""
    plain = f"[구성]<!--r{NUM}-->"
    path = f"[구성](03b.md)<!--r{NUM}-->"
    assert G.SPAN_KEY.match(plain).group(1) == NUM      # 대조군
    assert G.SPAN_KEY.match(path).group(1) == NUM


# ── 동작 결함 하나 ───────────────────────────────────────────────────
def _repo(tmp: Path, ref: str) -> Path:
    docs = tmp / "documents"
    (docs / "documentation_system").mkdir(parents=True)
    (docs / "documentation_system" / "03b.md").write_bytes(
        f"## 9.9 새 이름 [체계 §10.9]<!--t{NUM}-->\n".encode("utf-8"))
    (docs / "a.md").write_bytes((ref + "\n").encode("utf-8"))
    return docs / "a.md"


def _sync(root: Path, *args: str) -> None:
    gen = Path(__file__).resolve().parent.parent / "scripts" / "gen_tags.py"
    subprocess.run([sys.executable, str(gen), "--root", str(root), "--sync-refs", *args],
                   capture_output=True, text=True, encoding="utf-8")


def test_section_number_follows_on_the_path_form(tmp_path: Path) -> None:
    """🔴 «동작» 결함이다 — 경로를 붙이면 절 번호 갱신이 멈췄다.

    체계 §5.3.1 `v8.113` 의 「갱신」 조항이 *"닻 종류를 가리지 않는다"* 고 정한다.
    """
    f = _repo(tmp_path, f"체계 §2.1[구성](documentation_system/03b.md)<!--r{NUM}--> 다")
    _sync(tmp_path)
    got = f.read_text(encoding="utf-8")
    # 🔴 절 번호는 «별명 안» 으로 따라온다(v8.105) — 접두는 떨어진다.
    # 🔴 «§9.9» 다 — 닻의 대괄호는 «§10.9» 지만 제목은 «9.9» 다(v8.194).
    #    별명이 이제 대괄호가 아니라 «실제 절 번호» 에서 나온다(`SR-107`).
    assert f"[체계 §9.9](documentation_system/03b.md)<!--r{NUM}-->" in got, got


def test_plain_form_still_follows(tmp_path: Path) -> None:
    """대조군 — 경로 없는 형태는 종전대로 따라온다."""
    f = _repo(tmp_path, f"체계 §2.1[구성]<!--r{NUM}--> 다")
    _sync(tmp_path)
    # 🔴 «§9.9» 다 — 닻의 대괄호는 «§10.9» 지만 제목은 «9.9» 다(v8.194).
    #    별명이 이제 대괄호가 아니라 «실제 절 번호» 에서 나온다(`SR-107`).
    assert f"[체계 §9.9]<!--r{NUM}-->" in f.read_text(encoding="utf-8")


def test_auto_key_does_not_double_up_on_the_path_form(tmp_path: Path) -> None:
    """🔴 추론이 경로형 위에 열쇠를 «덧씌우지» 않는다 — 중첩의 씨앗이다.

    🔴 절 번호를 «닻이 있는» 것으로 둔다 — 없는 번호면 추론이 그냥 물러서서
       이 시험이 «맞는 이유로» 통과하지 않는다.
    """
    f = _repo(tmp_path, f"체계 §10.9[구성](documentation_system/03b.md)<!--r{NUM}--> 다")
    _sync(tmp_path, "--auto-key")
    got = f.read_text(encoding="utf-8")
    assert got.count("<!--r") == 1, got
    assert "(documentation_system/03b.md)" in got, got
