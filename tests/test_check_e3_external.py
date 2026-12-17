# -*- coding: utf-8 -*-
"""`검사 E3` 의 밖 갈래 — 루트 밖을 가리키는 끊긴 링크를 열쇠의 층으로 가른다 (`Q-624`).

요구: [SR-275]<!--r797912766133-->. 설계: [SDD_tag_tool §11.5]<!--r877519856652--> · [DD-RM-76]<!--r718028165068-->(`검사 D65` 도 같은 갈래).
요구의 검증 칸을 그대로 짝으로 둔다 — 알림 · 보류 · 대조군 둘(열쇠 없음 · 루트 안 경로).

🔴 «심은 결함» 으로 잰다 — 정상(알림 · 보류)만 보지 않고 «여전히 깨진 링크로 운다» 를 함께 본다.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))

import check_docs as C  # noqa: E402

sys.path.insert(0, str(Path(__file__).resolve().parent))
import message_assert as MA  # noqa: E402 — 출력은 «이름» 으로 단언한다

LF = chr(10)
FM = "---" + LF + "type: reference" + LF + "updated: 2026-12-17" + LF + "status: draft" + LF + "---" + LF + LF + "# 문서" + LF + LF
CACHE_KEY = "999888777666"        # 밖 캐시에만 있는 번호 — 출처 other_repo
LOCAL_KEY = "123412341234"        # 이 루트에 심긴 파일 닻
SPEC_KEY = "504035265959"         # 규격 사전(이 저장소 documents/Tag.md)에 있는 번호
UNKNOWN_KEY = "111222333444"      # 어느 층에도 없는 번호
OUT_PATH = "../../../other/documents/x.md"   # documents/Works/a.md 에서 루트 밖으로 나간다


def _w(p: Path, text: str) -> Path:
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_bytes(text.encode("utf-8"))
    return p


def _repo(tmp: Path, cache: bool) -> Path:
    root = tmp / "repo"
    _w(root / "documents" / "b.md", "---" + LF + "type: reference" + LF + "updated: 2026-12-17" + LF
       + "status: draft" + LF + f"tag: t{LOCAL_KEY}" + LF + "---" + LF + LF + "# 닻" + LF)
    if cache:
        _w(root / "documents" / "Tag_external.md",
           "| 별명 | 번호 | 출처 | 파일 | 절 |" + LF + "|---|---|---|---|---|" + LF
           + f"| x | `{CACHE_KEY}` | other_repo | documents/x.md | (파일) |" + LF)
    C.set_run_roots([root])
    return root


def _links(root: Path, line: str) -> list:
    p = _w(root / "documents" / "Works" / "a.md", FM + line + LF)
    return [f for f in C.check_links(C.load(p, root), root) if f.code == "E3"]


def _names(fs: list) -> list[str]:
    return [f.name for f in fs]


# ── 검증 1 — 캐시에서 다른 저장소로 풀리면 깨진 링크로 세지 않고 알린다 ─────────

def test_캐시에서_다른_저장소로_풀리면_알림이다(tmp_path: Path) -> None:
    root = _repo(tmp_path, cache=True)
    out = _links(root, f"[x]({OUT_PATH})<!--r{CACHE_KEY}-->")
    assert _names(out) == [C.NOTICE_E3]
    live, quiet = C.split_pending(out)
    assert live == [] and len(quiet) == 1


def test_알림은_링크마다_한_줄이고_세지_않는다(tmp_path: Path, capsys) -> None:
    root = _repo(tmp_path, cache=True)
    out = _links(root, f"[x]({OUT_PATH})<!--r{CACHE_KEY}--> · [y]({OUT_PATH})<!--r{CACHE_KEY}-->")
    C.report_pending(out)
    lines = capsys.readouterr().out.strip().splitlines()
    assert len(lines) == 2
    msg = MA.rendered(C.NOTICE_E3, t=OUT_PATH, src="other_repo")
    assert lines[0] == MA.rendered("check_docs.outside_repo_notice", path="documents/Works/a.md", line=9, message=msg)


def test_규격_사전에서_풀리면_캐시가_없어도_알림이다(tmp_path: Path) -> None:
    """(2)가 보류보다 앞이다 — 캐시 없는 clone 에서도 규격 사전으로 풀리는 링크는 알림이다."""
    root = _repo(tmp_path, cache=False)
    assert _names(_links(root, f"[x]({OUT_PATH})<!--r{SPEC_KEY}-->")) == [C.NOTICE_E3]


# ── 검증 2 — 캐시가 없으면 깨진 링크가 아니라 판정 보류다 ─────────────────────

def test_캐시가_없으면_판정_보류이고_실패시키지_않는다(tmp_path: Path, capsys) -> None:
    root = _repo(tmp_path, cache=False)
    out = _links(root, f"[x]({OUT_PATH})<!--r{UNKNOWN_KEY}-->")
    assert _names(out) == [C.PENDING_E3]
    live, quiet = C.split_pending(out)
    assert live == [] and not any(f.is_error for f in live)
    C.report_pending(quiet)
    assert capsys.readouterr().out.strip().splitlines() == [
        MA.rendered("check_docs.pending_no_cache", code="E3", count=1, cache="documents/Tag_external.md")]


def test_json_에서는_알림과_보류를_stderr_로_낸다(tmp_path: Path, capsys) -> None:
    root = _repo(tmp_path, cache=True)
    out = _links(root, f"[x]({OUT_PATH})<!--r{CACHE_KEY}-->")
    C.report_pending(out, file=sys.stderr)
    got = capsys.readouterr()
    assert got.out == "" and got.err.strip()


# ── 검증 3 · 대조군 — 여전히 깨진 링크로 운다 ────────────────────────────────

def test_대조군_열쇠가_없으면_깨진_링크다(tmp_path: Path) -> None:
    root = _repo(tmp_path, cache=True)
    assert _names(_links(root, f"[x]({OUT_PATH})")) == ["E3.broken_link"]


def test_대조군_어느_층에도_없는_번호면_깨진_링크다(tmp_path: Path) -> None:
    root = _repo(tmp_path, cache=True)
    assert _names(_links(root, f"[x]({OUT_PATH})<!--r{UNKNOWN_KEY}-->")) == ["E3.broken_link"]


def test_대조군_루트_안을_가리키는_끊긴_링크는_열쇠가_풀려도_깨진_링크다(tmp_path: Path) -> None:
    root = _repo(tmp_path, cache=True)
    assert _names(_links(root, f"[x](../nowhere.md)<!--r{CACHE_KEY}-->")) == ["E3.broken_link"]


def test_대조군_이_루트에서_풀리는_열쇠면_깨진_링크다(tmp_path: Path) -> None:
    """층을 합친 집합으로 판정하지 않는다 — (1)에서 풀리면 원본이 곁에 있어 경로를 고칠 것이다."""
    root = _repo(tmp_path, cache=True)
    assert _names(_links(root, f"[x]({OUT_PATH})<!--r{LOCAL_KEY}-->")) == ["E3.broken_link"]


def test_열쇠는_링크_바로_뒤의_것만_짝짓는다(tmp_path: Path) -> None:
    """같은 줄의 다른 자리 열쇠를 이 링크의 것으로 읽지 않는다."""
    root = _repo(tmp_path, cache=True)
    out = _links(root, f"[x]({OUT_PATH}) 뒤에 [y](b.md)<!--r{CACHE_KEY}-->")
    assert "E3.broken_link" in _names(out) and C.NOTICE_E3 not in _names(out)


# ── 검사 D65 — 같은 갈래 (DD-RM-76) ─────────────────────────────────────────

def _d65(root: Path, line: str) -> list:
    _w(root / ".doccheck.json", "{}")
    _w(root / "CLAUDE.md", "# 지침" + LF + LF + line + LF)
    return [f for f in C.check_root_instruction(root) if f.code == "D65"]


def test_D65_루트_밖_링크가_다른_저장소로_풀리면_알림이다(tmp_path: Path) -> None:
    root = _repo(tmp_path, cache=True)
    assert _names(_d65(root, f"[x](../other/documents/x.md)<!--r{CACHE_KEY}-->")) == [C.NOTICE_D65]


def test_D65_캐시가_없으면_링크는_보류다(tmp_path: Path) -> None:
    """링크 쪽이 해소 흐름에 넣은 열쇠는 열쇠 쪽이 다시 재지 않는다 — 보류 하나뿐이다(`Q-627` · DD-RM-76)."""
    root = _repo(tmp_path, cache=False)
    names = _names(_d65(root, f"[x](../other/documents/x.md)<!--r{UNKNOWN_KEY}-->"))
    assert names == [C.PENDING_D65]


def test_D65_대조군_열쇠가_없으면_끊긴_길이다(tmp_path: Path) -> None:
    root = _repo(tmp_path, cache=True)
    assert _names(_d65(root, "[x](../other/documents/x.md)")) == ["D65.target_missing"]


# ── 검사 D65 의 열쇠 쪽 — 문서 쪽 참조와 같은 층 (`Q-627` · DD-RM-76 · SDD_tag_tool §11.5) ──

SIB_KEY = "246824682468"          # 형제 루트에만 심긴 파일 닻


def test_D65_형제_루트에서만_풀리는_맨_열쇠는_조용하다(tmp_path: Path) -> None:
    root = _repo(tmp_path, cache=True)
    sib = tmp_path / "sib"
    _w(sib / "documents" / "s.md", "---" + LF + "type: reference" + LF + "updated: 2026-12-18" + LF
       + "status: draft" + LF + f"tag: t{SIB_KEY}" + LF + "---" + LF + LF + "# 형제" + LF)
    C.set_run_roots([root, sib])
    assert _d65(root, f"[형제 문서]<!--r{SIB_KEY}--> 를 본다") == []


def test_D65_캐시가_없으면_맨_열쇠는_보류다(tmp_path: Path) -> None:
    root = _repo(tmp_path, cache=False)
    assert _names(_d65(root, f"[어느 절]<!--r{UNKNOWN_KEY}--> 을 본다")) == [C.PENDING_D65]


def test_D65_대조군_캐시가_있으면_맨_열쇠는_운다(tmp_path: Path) -> None:
    root = _repo(tmp_path, cache=True)
    assert _names(_d65(root, f"[어느 절]<!--r{UNKNOWN_KEY}--> 을 본다")) == ["D65.section_key_unresolved"]


def test_D65_대조군_루트_안_링크의_틀린_열쇠는_운다(tmp_path: Path) -> None:
    """루트 안의 링크는 링크 쪽이 열쇠를 쓰지 않았으므로 열쇠 쪽이 그대로 잰다."""
    root = _repo(tmp_path, cache=True)
    assert _names(_d65(root, f"[b](documents/b.md)<!--r{UNKNOWN_KEY}-->")) == ["D65.section_key_unresolved"]


def test_D65_대조군_루트_안_끊긴_링크의_열쇠도_잰다(tmp_path: Path) -> None:
    root = _repo(tmp_path, cache=True)
    names = _names(_d65(root, f"[없음](documents/none.md)<!--r{UNKNOWN_KEY}-->"))
    assert names == ["D65.target_missing", "D65.section_key_unresolved"]


def test_D65_자기_문서의_파일_닻_열쇠는_풀린다(tmp_path: Path) -> None:
    root = _repo(tmp_path, cache=True)
    assert _d65(root, f"[b](documents/b.md)<!--r{LOCAL_KEY}-->") == []


SECRET = "documents/secret/level_1/s.md"
SECRET_KEY = "135713571357"


def test_D65_대상이_없는_비밀_참조는_조용하다(tmp_path: Path) -> None:
    root = _repo(tmp_path, cache=True)
    assert _d65(root, f"[비밀]({SECRET})<!--r{SECRET_KEY}--> · [비밀]({SECRET})") == []


def test_D65_비밀_대상에_닻이_없으면_D65_코드로_운다(tmp_path: Path) -> None:
    root = _repo(tmp_path, cache=True)
    _w(root / SECRET, FM)
    got = _d65(root, f"[비밀]({SECRET})<!--r{SECRET_KEY}-->")
    assert _names(got) == ["D65.private_anchor_missing"] and SECRET_KEY in got[0].message


def test_D65_비밀_대상에_닻이_있으면_조용하다(tmp_path: Path) -> None:
    root = _repo(tmp_path, cache=True)
    _w(root / SECRET, FM.replace("status: draft", f"status: draft{LF}tag: t{SECRET_KEY}"))
    assert _d65(root, f"[비밀]({SECRET})<!--r{SECRET_KEY}-->") == []


def test_E3_문서_안_비밀_링크는_그대로다(tmp_path: Path) -> None:
    """`judge_link` 에 기준 폴더 인자를 더했어도 `E3` 는 넘기지 않는다 — 대상 없는 비밀 참조는 전과 같이 조용하다."""
    root = _repo(tmp_path, cache=True)
    assert _links(root, f"[비밀](../secret/level_1/s.md)<!--r{SECRET_KEY}-->") == []
