# -*- coding: utf-8 -*-
"""`check_doc_staleness.py` — 요구 `SR-34` 수준의 회귀 시험 (2026-08-15).

`SyRS` 의 `SR-34` 검증 문구를 그대로 옮겼다 —
*"선언된 근거를 고친 뒤 **그 문서가 뜨는가** · 안 고친 것은 **안 뜨는가**"*.

🔴 **짝으로 둔다.** 「뜨는가」만 두면 조건을 넓혀 전부 `STALE` 로 만들어도 초록이다.
   이 검사기는 **침묵이 기본**이라 그쪽이 깨지면 아무도 눈치채지 못한다.

🔴 `--update` 는 **읽은 뒤에** 부르는 것이라 시험이 그 규율을 대신하지 못한다 —
   「거짓 신선」은 사람의 문제이고 기계가 못 잡는다(`요구 SR-28`).
   여기서 굳히는 것은 **해시 판정**뿐이다.

경위: `documents/Works/answer_log_and_req_tests/`
"""

from __future__ import annotations

import contextlib
import hashlib
import io
import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

import helpers  # noqa: F401  — sys.path 에 scripts/ 를 넣어 준다
import check_doc_staleness as S

sys.path.insert(0, str(Path(__file__).resolve().parent))
import message_assert as MA  # noqa: E402 — 출력은 «이름» 으로 단언한다


def _like(name: str, **known: object) -> str:
    """그 알림의 정규식 — 준 값은 그대로, 안 준 자리표시는 아무 글자나 받는다."""
    import re
    text = MA.rendered(name, **known)
    return re.sub(r"\\\{[^}]*\\\}", ".*?", re.escape(text))


DOC = """---
type: sdd
updated: 2026-08-15
status: reviewed
source:
  - scripts/engine.py
---

# 어떤 설계

본문.
"""


class Repo:
    """`documents/` 하나와 근거 파일 하나를 가진 최소 저장소."""

    def __enter__(self) -> "Repo":
        self._td = tempfile.TemporaryDirectory()
        self.root = Path(self._td.name)
        (self.root / "documents").mkdir()
        (self.root / "scripts").mkdir()
        self.doc = self.root / "documents" / "design.md"
        self.src = self.root / "scripts" / "engine.py"
        self.doc.write_bytes(DOC.encode("utf-8"))
        self.src.write_bytes(b"x = 1\n")
        self.baseline = self.root / "documents" / ".doc_provenance.json"
        return self

    def __exit__(self, *exc) -> None:
        self._td.cleanup()

    def snapshot(self) -> None:
        S.run(self.root, ["documents"], self.baseline, update=True, as_json=False)

    def check(self) -> int:
        return S.run(self.root, ["documents"], self.baseline, update=False, as_json=False)


def _doc_with(*sources: str) -> bytes:
    lines = "".join(f"  - {s}\n" for s in sources)
    return ("---\ntype: sdd\nupdated: 2026-11-07\nstatus: reviewed\nsource:\n" + lines
            + "---\n\n# 설계\n").encode("utf-8")


def _bytes_hash(data: bytes) -> str:
    """옛 코드의 값 — 바이트 그대로."""
    return hashlib.sha256(data).hexdigest()


def _set_baseline(r: Repo, value: str, doc: str = "documents/design.md",
                  src: str = "scripts/engine.py") -> None:
    base = json.loads(r.baseline.read_bytes().decode("utf-8")) if r.baseline.is_file() else {}
    base.setdefault(doc, {})[src] = value
    r.baseline.write_bytes(json.dumps(base, ensure_ascii=False, indent=2).encode("utf-8"))


def _quiet_check(r: Repo) -> int:
    with contextlib.redirect_stdout(io.StringIO()):
        return r.check()


def _migrate(r: Repo) -> tuple[int, str]:
    out = io.StringIO()
    with contextlib.redirect_stdout(out):
        rc = S.migrate_baseline(r.root, ["documents"], r.baseline)
    return rc, out.getvalue()


class EolFolding(unittest.TestCase):
    """줄끝만 다른 근거는 바뀐 것이 아니다 (`Q-347` · 2026-11-07)."""

    def test_crlf_and_lf_hash_the_same(self):
        with Repo() as r:
            r.src.write_bytes(b"x = 1\ny = 2\n")
            lf = S.sha256_of(r.src)
            r.src.write_bytes(b"x = 1\r\ny = 2\r\n")
            self.assertEqual(lf, S.sha256_of(r.src))

    def test_lf_file_keeps_its_old_value(self):
        """🔴 CR 이 없으면 옛 값과 같다 — LF 저장소의 기준선은 한 항목도 안 달라진다."""
        with Repo() as r:
            r.src.write_bytes(b"x = 1\ny = 2\n")
            self.assertEqual(_bytes_hash(b"x = 1\ny = 2\n"), S.sha256_of(r.src))

    def test_dir_folds_file_by_file(self):
        with Repo() as r:
            r.doc.write_bytes(_doc_with("scripts/"))
            r.src.write_bytes(b"x = 1\n")
            lf = S.sha256_of(r.root / "scripts")
            r.src.write_bytes(b"x = 1\r\n")
            self.assertEqual(lf, S.sha256_of(r.root / "scripts"))
            self.assertNotEqual(lf, S.byte_sha256_of(r.root / "scripts"))

    def test_nul_file_is_not_folded(self):
        """🔴 대조군 — 바이너리는 줄끝을 접지 않는다. git 도 안 건드리므로 옛 값 그대로다."""
        with Repo() as r:
            data = b"\x00\x01\r\n\x02"
            r.src.write_bytes(data)
            self.assertEqual(_bytes_hash(data), S.sha256_of(r.src))
            r.src.write_bytes(data.replace(b"\r\n", b"\n"))
            self.assertNotEqual(_bytes_hash(data), S.sha256_of(r.src))

    def test_lone_cr_is_not_folded(self):
        with Repo() as r:
            r.src.write_bytes(b"a\rb\n")
            self.assertEqual(_bytes_hash(b"a\rb\n"), S.sha256_of(r.src))

    def test_eol_only_change_is_silent(self):
        """🔴 옛 결함 — 같은 커밋을 CRLF 로 받으면 거짓 STALE 이 떴다."""
        with Repo() as r:
            r.snapshot()
            r.src.write_bytes(b"x = 1\r\n")
            self.assertEqual(0, _quiet_check(r))

    def test_content_change_in_crlf_flags(self):
        """🔴 대조군 — 줄끝을 접어도 내용이 바뀌면 뜬다."""
        with Repo() as r:
            r.snapshot()
            r.src.write_bytes(b"x = 2\r\n")
            self.assertEqual(1, _quiet_check(r))

    def test_nul_file_change_of_eol_flags(self):
        """바이너리는 그 바이트가 내용이다 — 줄끝처럼 보이는 바이트가 바뀌어도 뜬다."""
        with Repo() as r:
            r.src.write_bytes(b"\x00\r\n")
            r.snapshot()
            r.src.write_bytes(b"\x00\n")
            self.assertEqual(1, _quiet_check(r))


class OldValueAccepted(unittest.TestCase):
    """옛 해시도 받는다 — 옮기기 전의 저장소에 아무것도 안 뜬다."""

    def test_old_byte_value_is_ok(self):
        """🔴 없으면 코드가 들어가는 순간 옮기기 전의 저장소에 거짓 STALE 이 뜬다."""
        with Repo() as r:
            r.src.write_bytes(b"x = 1\r\n")
            r.snapshot()
            _set_baseline(r, _bytes_hash(b"x = 1\r\n"))
            self.assertEqual(0, _quiet_check(r))

    def test_old_byte_value_with_changed_content_flags(self):
        """🔴 대조군 — 옛 값을 받아도 내용이 바뀌면 뜬다."""
        with Repo() as r:
            r.src.write_bytes(b"x = 1\r\n")
            r.snapshot()
            _set_baseline(r, _bytes_hash(b"x = 1\r\n"))
            r.src.write_bytes(b"x = 2\r\n")
            self.assertEqual(1, _quiet_check(r))

    def test_update_writes_the_folded_value(self):
        with Repo() as r:
            r.src.write_bytes(b"x = 1\r\n")
            with contextlib.redirect_stdout(io.StringIO()):
                S.run(r.root, ["documents"], r.baseline, True, False, "documents/design.md")
            base = json.loads(r.baseline.read_bytes().decode("utf-8"))
            self.assertEqual(_bytes_hash(b"x = 1\n"), base["documents/design.md"]["scripts/engine.py"])

    def test_stamp_report_does_not_mark_an_old_value_as_changed(self):
        """옛 값이 맞는 쌍을 찍어도 «바뀌었다» 표시(`*`)가 안 붙는다."""
        with Repo() as r:
            r.src.write_bytes(b"x = 1\r\n")
            r.snapshot()
            _set_baseline(r, _bytes_hash(b"x = 1\r\n"))
            out = io.StringIO()
            with contextlib.redirect_stdout(out):
                S.run(r.root, ["documents"], r.baseline, True, False, "documents/design.md")
            self.assertNotIn("* documents/design.md", out.getvalue())


class MigrateBaseline(unittest.TestCase):
    """옮기기는 바이트 해시가 기준선과 같은 항목만 바꾼다 — 거짓 신선을 만들지 않는다."""

    def _crlf_old_value(self, r: Repo) -> None:
        r.src.write_bytes(b"x = 1\r\n")
        r.snapshot()
        _set_baseline(r, _bytes_hash(b"x = 1\r\n"))

    def _value(self, r: Repo) -> str:
        return json.loads(r.baseline.read_bytes().decode("utf-8"))["documents/design.md"]["scripts/engine.py"]

    def test_byte_match_moves_to_the_folded_value(self):
        with Repo() as r:
            self._crlf_old_value(r)
            rc, out = _migrate(r)
            self.assertEqual(0, rc)
            self.assertEqual(_bytes_hash(b"x = 1\n"), self._value(r))
            self.assertRegex(out, _like("staleness.migrate_result", moved=1))

    def test_stale_pair_is_not_moved_and_stays_stale(self):
        """🔴 대조군(라 갈래) — 바이트 · 정규화 둘 다 기준선과 다르면 안 옮기고 STALE 로 남는다."""
        with Repo() as r:
            self._crlf_old_value(r)
            r.src.write_bytes(b"x = 2\r\n")
            old = self._value(r)
            self.assertEqual(1, _quiet_check(r))
            rc, out = _migrate(r)
            self.assertEqual(0, rc)
            self.assertEqual(old, self._value(r), "STALE 항목을 고쳐 적었다 — 거짓 신선이다")
            self.assertEqual(1, _quiet_check(r), "STALE 이 꺼졌다")
            self.assertRegex(out, _like("staleness.migrate_result", stuck=1, before=1, after=1))

    def test_stale_count_is_the_same_on_a_mix(self):
        """🔴 대조군 — 옮길 것 · 그대로 · STALE 이 섞여도 앞뒤 수가 같다."""
        with Repo() as r:
            third = r.root / "scripts" / "third.py"
            fourth = r.root / "scripts" / "fourth.py"
            third.write_bytes(b"z = 1\n")
            fourth.write_bytes(b"w = 1\r\n")
            r.doc.write_bytes(_doc_with("scripts/engine.py", "scripts/third.py", "scripts/fourth.py"))
            self._crlf_old_value(r)
            _set_baseline(r, _bytes_hash(b"w = 0\r\n"), src="scripts/fourth.py")
            self.assertEqual(1, _quiet_check(r))
            rc, out = _migrate(r)
            self.assertEqual(0, rc)
            self.assertRegex(out, _like("staleness.migrate_result", moved=1, same=1, stuck=1, before=1, after=1))
            self.assertEqual(1, _quiet_check(r))

    def test_after_moving_lf_copy_is_silent(self):
        """🔴 이 일의 값 — 옮긴 뒤에는 LF 로 받아도 안 뜬다."""
        with Repo() as r:
            self._crlf_old_value(r)
            _migrate(r)
            r.src.write_bytes(b"x = 1\n")
            self.assertEqual(0, _quiet_check(r))

    def test_without_moving_lf_copy_stays_false_stale(self):
        """대조군 — 안 옮기면 LF 로 받은 곳에 거짓 STALE 이 남는다. 옮기기가 왜 있나의 값이다."""
        with Repo() as r:
            self._crlf_old_value(r)
            r.src.write_bytes(b"x = 1\n")
            self.assertEqual(1, _quiet_check(r))

    def test_after_moving_content_change_flags(self):
        """🔴 대조군 — 옮긴 뒤에도 내용이 바뀌면 뜬다."""
        with Repo() as r:
            self._crlf_old_value(r)
            _migrate(r)
            r.src.write_bytes(b"x = 2\r\n")
            self.assertEqual(1, _quiet_check(r))

    def test_nul_file_keeps_its_value(self):
        """🔴 대조군 — 바이너리는 값이 그대로라 옮길 것이 없다."""
        with Repo() as r:
            data = b"\x00\r\n"
            r.src.write_bytes(data)
            r.snapshot()
            _set_baseline(r, _bytes_hash(data))
            rc, out = _migrate(r)
            self.assertEqual(0, rc)
            self.assertEqual(_bytes_hash(data), self._value(r))
            self.assertRegex(out, _like("staleness.migrate_result", moved=0, same=1))

    def test_dir_source_moves(self):
        with Repo() as r:
            r.doc.write_bytes(_doc_with("scripts/"))
            r.src.write_bytes(b"x = 1\r\n")
            r.snapshot()
            _set_baseline(r, S.byte_sha256_of(r.root / "scripts"), src="scripts/")
            rc, out = _migrate(r)
            self.assertEqual(0, rc)
            self.assertRegex(out, _like("staleness.migrate_result", moved=1))
            r.src.write_bytes(b"x = 1\n")
            self.assertEqual(0, _quiet_check(r))

    def test_doubled_declaration_counts_once(self):
        with Repo() as r:
            r.doc.write_bytes(_doc_with("scripts/engine.py", "scripts/engine.py"))
            self._crlf_old_value(r)
            _rc, out = _migrate(r)
            self.assertRegex(out, _like("staleness.migrate_result", moved=1, same=0))

    def test_baseline_outside_root_is_written(self):
        with Repo() as r, tempfile.TemporaryDirectory() as d:
            self._crlf_old_value(r)
            outside = Path(d) / "b.json"
            outside.write_bytes(r.baseline.read_bytes())
            with contextlib.redirect_stdout(io.StringIO()):
                self.assertEqual(0, S.migrate_baseline(r.root, ["documents"], outside))
            self.assertIn(_bytes_hash(b"x = 1\n"), outside.read_text(encoding="utf-8"))

    def test_missing_source_keeps_its_value(self):
        with Repo() as r:
            self._crlf_old_value(r)
            old = self._value(r)
            r.src.unlink()
            _migrate(r)
            self.assertEqual(old, self._value(r))

    def test_untracked_pair_is_not_stamped(self):
        """옮기기는 찍기가 아니다 — 기준선에 없는 쌍을 새로 적지 않는다."""
        with Repo() as r:
            self._crlf_old_value(r)
            (r.root / "scripts" / "new.py").write_bytes(b"n = 1\n")
            r.doc.write_bytes(_doc_with("scripts/engine.py", "scripts/new.py"))
            _migrate(r)
            base = json.loads(r.baseline.read_bytes().decode("utf-8"))
            self.assertEqual(["scripts/engine.py"], list(base["documents/design.md"]))

    def test_nothing_to_do_does_not_write(self):
        """🔴 옮길 것 없는 저장소의 판 커밋이 빈 diff 로 끝난다."""
        with Repo() as r:
            r.snapshot()
            before = r.baseline.read_bytes()
            with mock.patch.object(Path, "write_bytes", side_effect=AssertionError("썼다")):
                rc, out = _migrate(r)
            self.assertEqual(0, rc)
            self.assertEqual(before, r.baseline.read_bytes())
            self.assertIn(MA.rendered("staleness.migrate_nothing"), out)

    def test_guard_refuses_when_counts_differ(self):
        """🔴 앞뒤 STALE 수가 다르면 쓰지 않는다 — 규칙이 어긋나도 거짓 신선을 커밋하지 않는다."""
        with Repo() as r:
            self._crlf_old_value(r)
            r.src.write_bytes(b"x = 2\r\n")
            before = r.baseline.read_bytes()
            with mock.patch.object(S, "_may_move", lambda v, p: True):
                rc, out = _migrate(r)
            self.assertEqual(1, rc)
            self.assertEqual(before, r.baseline.read_bytes())
            self.assertIn(MA.rendered("staleness.migrate_mismatch"), out)

    def test_it_prunes_too(self):
        with Repo() as r:
            r.snapshot()
            _set_baseline(r, "abc", doc="documents/gone.md")
            rc, out = _migrate(r)
            self.assertEqual(0, rc)
            self.assertIn(MA.rendered("staleness.pruned_note", docs=1, pairs=1), out)
            self.assertNotIn("documents/gone.md", json.loads(r.baseline.read_bytes().decode("utf-8")))

    def test_refuses_to_mix_with_update(self):
        with Repo() as r:
            for extra in (["--update"], ["--file", "documents/design.md"],
                          ["--source", "scripts/engine.py"]):
                p = subprocess.run([sys.executable, str(Path(S.__file__)), "--root", str(r.root),
                                    "--migrate-baseline", *extra],
                                   capture_output=True, text=True, encoding="utf-8")
                self.assertEqual(2, p.returncode, extra)

    def test_source_without_file_is_refused_in_every_mode(self):
        """🔴 `--source` 를 `--file` 없이 주면 모아 찍기(`--all-users`) 밖의 어느 모드든 거절한다 (2026-11-12 `W4` · 감시 설계 §4.2).
        종전에는 `--all-roots` · `--who-uses` 가 먼저 돌아 `--source` 를 «버렸고»,
        `--update` 까지 함께면 모든 루트를 찍었다(거짓 신선)."""
        with Repo() as r:
            r.snapshot()
            before = r.baseline.read_bytes()
            for extra in (["--all-roots", "--update"], ["--who-uses", "scripts/engine.py"]):
                p = subprocess.run([sys.executable, str(Path(S.__file__)), "--root", str(r.root),
                                    "--source", "scripts/engine.py", *extra],
                                   capture_output=True, text=True, encoding="utf-8")
                self.assertEqual(2, p.returncode, extra)
            self.assertEqual(before, r.baseline.read_bytes())

    def test_all_roots_moves_each_root(self):
        with Repo() as r:
            sub = r.root / "unit"
            (sub / "documents").mkdir(parents=True)
            (sub / "scripts").mkdir()
            (sub / "scripts" / "engine.py").write_bytes(b"u = 1\r\n")
            (sub / "documents" / "d.md").write_bytes(_doc_with("scripts/engine.py"))
            subbase = sub / "documents" / ".doc_provenance.json"
            subbase.write_bytes(json.dumps({"documents/d.md": {"scripts/engine.py": _bytes_hash(b"u = 1\r\n")}}).encode("utf-8"))
            self._crlf_old_value(r)
            with contextlib.redirect_stdout(io.StringIO()), \
                    mock.patch("check_docs.find_doc_roots", return_value=[r.root, sub]):
                rc = S.run_all_roots(r.root, ["documents"], False, False, True)
            self.assertEqual(0, rc)
            self.assertEqual(_bytes_hash(b"x = 1\n"), self._value(r))
            self.assertEqual(_bytes_hash(b"u = 1\n"),
                             json.loads(subbase.read_bytes().decode("utf-8"))["documents/d.md"]["scripts/engine.py"])


class PruneOrphans(unittest.TestCase):
    """기준선은 추적하지 않는 키를 남기지 않는다 — 걷기는 찍기가 아니다 (`Q-341` · `Q-363`)."""

    def _setup(self, r: Repo) -> Path:
        self.other = r.root / "documents" / "other.md"
        self.other.write_bytes(_doc_with("scripts/engine.py", "scripts/second.py"))
        (r.root / "scripts" / "second.py").write_bytes(b"y = 1\n")
        r.snapshot()
        return self.other

    def _stamp(self, r: Repo, **kw) -> None:
        with contextlib.redirect_stdout(io.StringIO()):
            self.assertEqual(0, S.run(r.root, kw.pop("scan", ["documents"]), r.baseline, True, False,
                                      "documents/design.md", **kw))

    def _base(self, r: Repo) -> dict:
        return json.loads(r.baseline.read_bytes().decode("utf-8"))

    def test_gone_doc_key_is_dropped(self):
        """옛 경로 키 — 파일이 없다."""
        with Repo() as r:
            self._setup(r).unlink()
            self._stamp(r)
            self.assertNotIn("documents/other.md", self._base(r))

    def test_immutable_doc_key_is_dropped(self):
        """박제로 바뀐 문서."""
        with Repo() as r:
            other = self._setup(r)
            other.write_bytes(other.read_bytes().replace(b"type: sdd", b"type: analysis"))
            self._stamp(r)
            self.assertNotIn("documents/other.md", self._base(r))

    def test_doc_without_source_is_dropped(self):
        with Repo() as r:
            other = self._setup(r)
            other.write_bytes(b"---\ntype: sdd\nstatus: reviewed\n---\n\n# x\n")
            self._stamp(r)
            self.assertNotIn("documents/other.md", self._base(r))

    def test_secret_doc_key_is_dropped(self):
        """기준선 파일은 커밋되어 공개본에 실린다 — 비밀 문서의 경로가 남으면 안 된다."""
        with Repo() as r:
            d = r.root / "documents" / "secret" / "level_1"
            d.mkdir(parents=True)
            (d / "x.md").write_bytes(_doc_with("scripts/engine.py"))
            r.snapshot()
            base = self._base(r)
            base["documents/secret/level_1/x.md"] = {"scripts/engine.py": "abc"}
            r.baseline.write_bytes(json.dumps(base).encode("utf-8"))
            self._stamp(r)
            self.assertNotIn("documents/secret/level_1/x.md", self._base(r))

    def test_undeclared_source_key_is_dropped(self):
        """문서는 살아 있고 선언에서 그 근거만 빠졌다 — 칸 둘에 없던 셋째 갈래다."""
        with Repo() as r:
            other = self._setup(r)
            other.write_bytes(_doc_with("scripts/engine.py"))
            self._stamp(r)
            self.assertEqual(["scripts/engine.py"], list(self._base(r)["documents/other.md"]))

    def test_other_docs_are_not_stamped(self):
        """🔴 걷기는 찍기가 아니다 — 남의 STALE 은 그대로 STALE 이다."""
        with Repo() as r:
            self._setup(r)
            before = self._base(r)["documents/other.md"]["scripts/second.py"]
            (r.root / "scripts" / "second.py").write_bytes(b"y = 2\n")
            self._stamp(r)
            self.assertEqual(before, self._base(r)["documents/other.md"]["scripts/second.py"])
            with contextlib.redirect_stdout(io.StringIO()):
                self.assertEqual(1, r.check(), "다른 문서의 STALE 이 꺼졌다")

    def test_source_scope_keeps_declared_unread_source(self):
        """`--source` 로 좁혀도 선언에 있는 다른 근거는 안 지운다."""
        with Repo() as r:
            self._setup(r)
            r.doc.write_bytes(_doc_with("scripts/engine.py", "scripts/second.py"))
            with contextlib.redirect_stdout(io.StringIO()):
                S.run(r.root, ["documents"], r.baseline, True, False, "documents/design.md")
                S.run(r.root, ["documents"], r.baseline, True, False, "documents/design.md",
                      ["scripts/engine.py"])
            self.assertEqual({"scripts/engine.py", "scripts/second.py"},
                             set(self._base(r)["documents/design.md"]))

    def test_sibling_folder_source_is_kept(self):
        """짝 폴더 덧붙임은 선언에 없어도 산 근거다."""
        with Repo() as r:
            entry = r.root / "documents" / "big.md"
            entry.write_bytes(b"---\ntype: sdd\nentrypoint: directory\nstatus: reviewed\n---\n\n# x\n")
            (r.root / "documents" / "big").mkdir()
            (r.root / "documents" / "big" / "a.md").write_bytes(b"# a\n")
            r.doc.write_bytes(_doc_with("documents/big.md"))
            with contextlib.redirect_stdout(io.StringIO()):
                S.run(r.root, ["documents"], r.baseline, True, False)
                self._stamp(r)
            self.assertEqual({"documents/big.md", "documents/big/"},
                             set(self._base(r)["documents/design.md"]))

    def test_moved_doc_is_untracked_not_inherited(self):
        """🔴 문서를 옮겨도 해시를 이어 주지 않는다 — 새 경로는 읽은 뒤 찍는다."""
        with Repo() as r:
            other = self._setup(r)
            other.rename(r.root / "documents" / "moved.md")
            self._stamp(r)
            self.assertNotIn("documents/moved.md", self._base(r))
            out = io.StringIO()
            with contextlib.redirect_stdout(out):
                r.check()
            self.assertIn("UNTRACKED documents/moved.md", out.getvalue())

    def test_narrow_scan_keeps_keys_outside_it(self):
        """🔴 «추적 목록에 없다» 로 정하면 `--scan` 을 좁혔을 때 산 키까지 지운다."""
        with Repo() as r:
            self._setup(r)
            sub = r.root / "documents" / "sub"
            sub.mkdir()
            (sub / "n.md").write_bytes(_doc_with("scripts/engine.py"))
            with contextlib.redirect_stdout(io.StringIO()):
                S.run(r.root, ["documents"], r.baseline, True, False)
                S.run(r.root, ["documents/sub"], r.baseline, True, False, "documents/sub/n.md")
            self.assertIn("documents/other.md", self._base(r))

    def test_full_update_keeps_its_old_behaviour(self):
        with Repo() as r:
            self._setup(r).unlink()
            r.snapshot()
            self.assertEqual(["documents/design.md"], list(self._base(r)))

    def test_says_what_it_dropped(self):
        with Repo() as r:
            self._setup(r).unlink()
            out = io.StringIO()
            with contextlib.redirect_stdout(out):
                S.run(r.root, ["documents"], r.baseline, True, False, "documents/design.md")
            self.assertIn(MA.rendered("staleness.pruned_note", docs=1, pairs=2), out.getvalue())

    def test_nothing_to_drop_says_nothing(self):
        with Repo() as r:
            self._setup(r)
            out = io.StringIO()
            with contextlib.redirect_stdout(out):
                S.run(r.root, ["documents"], r.baseline, True, False, "documents/design.md")
            self.assertNotIn(MA.message_head("staleness.pruned_note"), out.getvalue())


class SourceChanged(unittest.TestCase):
    """SR-34 — 「근거를 고치면 그 문서가 뜨는가 · 아니면 안 뜨는가」."""

    def test_untouched_source_is_silent(self):
        """🔴 침묵이 기본이다 — 아무것도 안 고쳤으면 조용해야 한다."""
        with Repo() as r:
            r.snapshot()
            self.assertEqual(0, r.check(), "안 고쳤는데 STALE 이 떴다")

    def test_changed_source_is_flagged(self):
        """정탐 — 선언된 근거가 바뀌면 그 문서를 짚는다."""
        with Repo() as r:
            r.snapshot()
            r.src.write_bytes(b"x = 2\n")
            self.assertEqual(1, r.check(), "근거가 바뀌었는데 안 떴다")

    def test_editing_the_doc_alone_is_silent(self):
        """🔴 문서만 고친 것은 대상이 아니다 — 이 검사는 «근거» 를 본다."""
        with Repo() as r:
            r.snapshot()
            r.doc.write_bytes((DOC + "\n한 줄 더.\n").encode("utf-8"))
            self.assertEqual(0, r.check(), "문서 편집으로 STALE 이 떴다")

    def test_update_clears_it(self):
        """이행 — 읽고 판정한 뒤 `--update` 를 부르면 다시 조용해진다."""
        with Repo() as r:
            r.snapshot()
            r.src.write_bytes(b"x = 2\n")
            self.assertEqual(1, r.check())
            r.snapshot()
            self.assertEqual(0, r.check(), "갱신 뒤에도 STALE 이 남았다")

    def test_missing_source_is_reported(self):
        """근거가 사라진 것은 «없어졌다» 로 따로 보고한다 — STALE 과 다른 부류다."""
        with Repo() as r:
            r.snapshot()
            r.src.unlink()
            self.assertEqual(1, r.check(), "근거가 없어졌는데 통과했다")


class MultiRoot(unittest.TestCase):
    """예정 42(b) — 흡수한 Unit 의 `documents/` 도 본다 (체계 §2.2).

    🔴 **침묵 쪽 고장이다.** sub 의 `source:` 를 안 보면 경고가 «느는» 것이 아니라
       그 문서가 **영영 검사 밖**에 남는다. 실측(2026-08-15): `hosting` 에 1건 있었다.

    🔴 기준선은 **루트마다** 갖는다 — `source:` 가 루트 상대이고,
       push-back 하면 sub 기준선이 원 저장소로 따라가 **단독에서도 성립**하기 때문이다.
       top 에 모으면 prefix 밖이라 실리지 않는다.
    """

    def _repo(self, td: str) -> Path:
        root = Path(td)
        for d in ("documents", "scripts", "unit/documents", "unit/scripts"):
            (root / d).mkdir(parents=True)
        (root / "documents/design.md").write_bytes(DOC.encode("utf-8"))
        (root / "scripts/engine.py").write_bytes(b"x = 1\n")
        # 🔴 `source:` 는 «그 루트» 기준 상대경로다 — `unit/scripts/…` 가 아니다.
        #    처음 이 시험을 `unit/scripts/worker.py` 로 썼더니 sub 에서 MISSING 이 떴고,
        #    정탐 시험이 그 rc 1 을 「잡았다」로 읽어 **거짓 통과**했다.
        #    침묵 시험이 짝으로 있어서 드러났다.
        (root / "unit/documents/design.md").write_bytes(
            DOC.replace("scripts/engine.py", "scripts/worker.py").encode("utf-8"))
        (root / "unit/scripts/worker.py").write_bytes(b"y = 1\n")
        return root

    def test_sub_root_is_scanned(self):
        """정탐 — sub 의 근거가 바뀌면 짚는다."""
        with tempfile.TemporaryDirectory() as td:
            root = self._repo(td)
            S.run_all_roots(root, ["documents"], update=True, as_json=False)
            (root / "unit/scripts/worker.py").write_bytes(b"y = 2\n")
            self.assertEqual(1, S.run_all_roots(root, ["documents"], update=False,
                                                as_json=False),
                             "sub 루트의 근거가 바뀌었는데 안 떴다")

    def test_baseline_lands_in_each_root(self):
        """기준선이 **루트마다** 선다 — push-back 으로 따라가야 한다."""
        with tempfile.TemporaryDirectory() as td:
            root = self._repo(td)
            S.run_all_roots(root, ["documents"], update=True, as_json=False)
            for rel in ("documents/.doc_provenance.json",
                        "unit/documents/.doc_provenance.json"):
                self.assertTrue((root / rel).is_file(), f"{rel} 이 없다")

    def test_untouched_multi_root_is_silent(self):
        """🔴 침묵이 기본이다 — 짝이 없으면 조건을 넓혀도 초록이 된다."""
        with tempfile.TemporaryDirectory() as td:
            root = self._repo(td)
            S.run_all_roots(root, ["documents"], update=True, as_json=False)
            self.assertEqual(0, S.run_all_roots(root, ["documents"], update=False,
                                                as_json=False))

    def test_single_root_is_unchanged(self):
        """회귀 — 루트가 하나면 종전과 같이 돈다."""
        with Repo() as r:
            S.run_all_roots(r.root, ["documents"], update=True, as_json=False)
            self.assertTrue(r.baseline.is_file())
            self.assertEqual(0, S.run_all_roots(r.root, ["documents"], update=False,
                                                as_json=False))


class TestDirSourceIsNotSelfReferential(unittest.TestCase):
    """근거가 «폴더» 이고 그 안에 기준선 파일이 있으면 영영 STALE 이 된다.

    🔴 실측(2026-08-16 · triangle_game): `source: documents/` 인 문서 4건이
       --update 를 돌려도 STALE 로 남았다. 기준선을 «그 폴더 안에» 쓰므로
       쓰는 순간 폴더 해시가 바뀌어 방금 만든 기준선이 무효가 된다.
       경보가 꺼지지 않으면 곧 무시된다(체계 §5.6.3).
    """

    DOC_DIR_SRC = (
        "---\ntype: plan\nupdated: 2026-08-16\nstatus: draft\n"
        "source:\n  - documents/\n---\n\n# x\n"
    )

    def test_dir_source_clears_after_update(self):
        with Repo() as r:
            r.doc.write_bytes(self.DOC_DIR_SRC.encode("utf-8"))
            S.run(r.root, ["documents"], r.baseline, update=True, as_json=False)
            self.assertEqual(0, S.run(r.root, ["documents"], r.baseline,
                                      update=False, as_json=False),
                             "기준선을 쓴 직후인데 STALE 이다 — 자기 참조다")


class DirHashOrderIsPortable(unittest.TestCase):
    """폴더 해시의 파일 순서는 운영체제와 무관하다 (2026-10-28 · 공개본 Mac 회차).

    🔴 실측: 경로 객체 그대로 정렬해 Windows(대소문자 무시)와 macOS(구분)의 순서가 달랐다 —
       같은 폴더가 Mac 에서만 STALE 6건. 키를 «Windows 의 순서» 에 맞춰 이미 쌓인 기준선을 지킨다.
    🔴 파일을 만들지 않고 키만 잰다 — Windows 는 대소문자만 다른 두 파일을 한 폴더에 못 만든다.
    """

    BASE = Path("/w/src")

    def order(self, *rels: str) -> list[str]:
        key = S._hash_order(self.BASE)
        return [p.relative_to(self.BASE).as_posix() for p in sorted((self.BASE / r for r in rels), key=key)]

    def test_case_is_ignored_like_windows(self):
        """대문자 이름이 앞에 오지 않는다 — POSIX 의 단순 정렬이면 `README.md` 가 맨 앞이다."""
        self.assertEqual(self.order("README.md", "handler.ps1"), ["handler.ps1", "README.md"])

    def test_separator_sorts_like_backslash(self):
        """구분자는 역슬래시로 견준다 — `/`(0x2F) 로 견주면 숫자보다 앞서 순서가 Windows 와 갈린다."""
        self.assertEqual(self.order("a/b.txt", "a0.txt"), ["a0.txt", "a/b.txt"])

    def test_case_only_twins_have_a_fixed_order(self):
        """대소문자만 다른 둘 — 2차 키(원래 경로)로 언제나 같은 순서다."""
        self.assertEqual(self.order("a.md", "A.md"), ["A.md", "a.md"])
        self.assertEqual(self.order("A.md", "a.md"), ["A.md", "a.md"])


class DirSourceSkipsIgnored(unittest.TestCase):
    """폴더 근거는 git 이 «무시하는» 파일을 세지 않는다 (2026-10-27 · public_release 새 clone 재현).

    🔴 실측: `tests/.pytest_cache/` 를 세어 작업 저장소와 새 clone 의 해시가 달랐다 —
       새 clone 에서 문서 2건이 STALE. 그 캐시는 시험을 돌릴 때마다 바뀌기도 한다.
    🔴 짝을 둔다 — 아직 `git add` 하지 않은 새 파일과 추적 파일의 변경은 «여전히» 운다.
    """

    DOC_DIR_SRC = (
        "---\ntype: sdd\nupdated: 2026-10-27\nstatus: draft\n"
        "source:\n  - scripts/\n---\n\n# x\n"
    )

    def _repo(self, r: "Repo") -> None:
        r.doc.write_bytes(self.DOC_DIR_SRC.encode("utf-8"))
        (r.root / ".gitignore").write_bytes(b".pytest_cache/\n")
        _git_init(r.root)
        _commit(r.root)
        r.snapshot()

    def test_ignored_cache_does_not_move_the_hash(self):
        with Repo() as r:
            self._repo(r)
            cache = r.root / "scripts" / ".pytest_cache" / "v" / "cache"
            cache.mkdir(parents=True)
            (cache / "lastfailed").write_bytes(b"{}\n")
            self.assertEqual(0, r.check(), "git 이 무시하는 캐시가 폴더 해시를 바꿨다")

    def test_untracked_new_file_still_flags(self):
        with Repo() as r:
            self._repo(r)
            (r.root / "scripts" / "new.py").write_bytes(b"y = 2\n")
            self.assertNotEqual(0, r.check(), "아직 add 하지 않은 새 파일을 놓쳤다")

    def test_tracked_change_still_flags(self):
        with Repo() as r:
            self._repo(r)
            r.src.write_bytes(b"x = 2\n")
            self.assertNotEqual(0, r.check())


DOC2 = """---
type: sdd
updated: 2026-08-26
status: reviewed
source:
  - scripts/other.py
---

# 남의 설계

본문.
"""


class PartialUpdate(unittest.TestCase):
    """Q-126 — `--file` 부분 갱신이 «남의 것을 안 건드리는가» (294차).

    🔴 이 시험이 지키는 것은 «지우지 않는 것» 이다.
       부분 갱신을 새로 쓰는 식으로 짜면 «남의 문서가 통째로 날아간다».
       그때도 그 문서 자신은 초록이라 «고친 쪽만 보면» 안 드러난다.
    """

    def _two_doc_repo(self, r: "Repo") -> Path:
        other = r.root / "documents" / "other.md"
        other.write_bytes(DOC2.encode("utf-8"))
        (r.root / "scripts" / "other.py").write_bytes(b"y = 1\n")
        return other

    def test_partial_update_keeps_other_docs(self):
        with Repo() as r:
            self._two_doc_repo(r)
            r.snapshot()
            before = json.loads(r.baseline.read_text(encoding="utf-8"))
            self.assertEqual(len(before), 2, "두 문서가 기준선에 올라야 한다")

            r.src.write_bytes(b"x = 2\n")          # 내 근거만 바꾼다
            S.run(r.root, ["documents"], r.baseline, update=True, as_json=False,
                  only=str(r.doc))

            after = json.loads(r.baseline.read_text(encoding="utf-8"))
            self.assertEqual(len(after), 2, "🔴 남의 문서가 사라지면 안 된다")
            self.assertEqual(before["documents/other.md"], after["documents/other.md"],
                             "🔴 안 고친 문서의 해시는 그대로여야 한다")
            self.assertNotEqual(before["documents/design.md"],
                                after["documents/design.md"],
                                "고친 문서는 새 해시여야 한다")

    def test_partial_update_clears_only_its_own_stale(self):
        with Repo() as r:
            self._two_doc_repo(r)
            r.snapshot()
            r.src.write_bytes(b"x = 2\n")
            (r.root / "scripts" / "other.py").write_bytes(b"y = 2\n")

            S.run(r.root, ["documents"], r.baseline, update=True, as_json=False,
                  only=str(r.doc))
            self.assertEqual(r.check(), 1, "🔴 남의 STALE 은 남아 있어야 한다")

    def test_file_that_declares_no_source_is_refused(self):
        """근거를 선언하지 «않은» 문서는 이 기준선의 대상이 아니다."""
        with Repo() as r:
            plain = r.root / "documents" / "plain.md"
            plain.write_bytes(b"---\ntype: sdd\n---\n\n# \xea\xb7\xb8\xeb\x83\xa5\n")
            r.snapshot()
            rc = S.run(r.root, ["documents"], r.baseline, update=True,
                       as_json=False, only=str(plain))
            self.assertEqual(rc, 2, "대상이 아니면 거절한다")


@contextlib.contextmanager
def _cwd(path: Path):
    old = Path.cwd()
    import os
    os.chdir(path)
    try:
        yield
    finally:
        os.chdir(old)


class FileResolvesAgainstRoot(unittest.TestCase):
    """Q-282 — `--file` 을 «루트 기준» 으로 먼저 푸는가 (Phase 228).

    🔴 ◆ 안내문은 루트 기준 경로를 준다. 종전에는 현재 폴더 기준으로만 풀어
       저장소 밖에서 안내대로 치면 `relative_to` 가 오류 추적으로 죽었다(2026-09-26 실사고).
    🔴 현재 폴더 기준은 «뒤» 로 남았다 — 저장소 안에서 치던 명령은 결과가 같아야 한다.
    """

    def _stamp(self, r: "Repo", only: str, sources=None) -> tuple[int, str]:
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            rc = S.run(r.root, ["documents"], r.baseline, update=True, as_json=False,
                       only=only, only_sources=sources)
        return rc, out.getvalue()

    def test_root_relative_path_from_another_folder(self):
        with Repo() as r, tempfile.TemporaryDirectory() as elsewhere:
            r.snapshot()
            r.src.write_bytes(b"x = 2\n")
            with _cwd(Path(elsewhere)):
                rc, _ = self._stamp(r, "documents/design.md")
            self.assertEqual(rc, 0)
            self.assertEqual(r.check(), 0, "루트 기준 경로로 찍혀 STALE 이 풀려야 한다")

    def test_folder_relative_path_still_works(self):
        with Repo() as r:
            r.snapshot()
            r.src.write_bytes(b"x = 2\n")
            with _cwd(r.root / "documents"):
                rc, _ = self._stamp(r, "design.md")
            self.assertEqual(rc, 0, "현재 폴더 기준도 여전히 통해야 한다")
            self.assertEqual(r.check(), 0)

    def test_file_outside_root_is_one_line_and_exit_2(self):
        with Repo() as r, tempfile.TemporaryDirectory() as elsewhere:
            stray = Path(elsewhere) / "x.md"
            stray.write_bytes(b"# x\n")
            rc, out = self._stamp(r, str(stray))
            self.assertEqual(rc, 2)
            self.assertTrue(MA.has_parts(out, "staleness.outside_root"), out)
            self.assertNotIn("Traceback", out)

    def test_missing_file_is_one_line_and_exit_2(self):
        with Repo() as r:
            rc, out = self._stamp(r, "documents/nope.md")
            self.assertEqual(rc, 2)
            self.assertTrue(MA.has_parts(out, "staleness.file_not_found"), out)

    def test_source_notation_is_normalized(self):
        """`./` · 역슬래시가 섞여도 선언과 맞춘다 — 경로는 풀지 않고 표기만 맞춘다."""
        with Repo() as r:
            r.snapshot()
            r.src.write_bytes(b"x = 2\n")
            rc, out = self._stamp(r, "documents/design.md", [".\\scripts\\engine.py"])
            self.assertEqual(rc, 0, out)
            self.assertEqual(r.check(), 0)


class SourceScope(unittest.TestCase):
    """Q-219 — 부분 갱신의 «단위» 가 문서가 아니라 «근거» 인가 (Phase 90).

    🔴 이 시험이 지키는 것은 «안 읽은 것을 안 찍는 것» 이다.
       종전에는 `--file X --update` 가 X 의 근거를 «통째로» 다시 찍어,
       근거 둘이 함께 바뀐 문서에서 읽지 않은 근거까지 신선해졌다.
       `SR-34` 의 검증 칸(*「안 고친 것은 안 뜨는가」*)을 그 자리에서 깬다.

    🔴 조용한 결함이라 짝으로 둔다 — 안 바뀐 근거는 다시 찍어도 «해시가 같아»
       흔적이 없다. 그래서 «둘이 함께 바뀐» 조건을 시험이 직접 만든다.
    """

    TWO = """---
type: sdd
updated: 2026-09-08
status: reviewed
source:
  - scripts/engine.py
  - scripts/second.py
---

# 근거가 둘인 설계

본문.
"""

    def _two_source_repo(self, r: "Repo") -> Path:
        """`design.md` 를 근거 «둘» 짜리로 바꾸고 둘째 근거를 만든다."""
        r.doc.write_bytes(self.TWO.encode("utf-8"))
        second = r.root / "scripts" / "second.py"
        second.write_bytes(b"z = 1\n")
        return second

    def _stamp(self, r: "Repo", sources: list[str] | None):
        return S.run(r.root, ["documents"], r.baseline, update=True, as_json=False,
                     only=str(r.doc), only_sources=sources)

    def test_named_source_is_stamped_and_the_other_stays_stale(self):
        """🔴 이 결함 자체 — 하나만 읽었으면 하나만 찍힌다."""
        with Repo() as r:
            second = self._two_source_repo(r)
            r.snapshot()
            r.src.write_bytes(b"x = 2\n")            # 근거 둘이 «함께» 바뀐다
            second.write_bytes(b"z = 2\n")

            self._stamp(r, ["scripts/engine.py"])

            base = json.loads(r.baseline.read_text(encoding="utf-8"))["documents/design.md"]
            self.assertEqual(base["scripts/engine.py"], S.sha256_of(r.src),
                             "읽은 근거는 찍혀야 한다")
            self.assertNotEqual(base["scripts/second.py"], S.sha256_of(second),
                                "🔴 안 읽은 근거가 함께 찍히면 «거짓 신선» 이다")
            self.assertEqual(r.check(), 1, "🔴 남은 근거는 여전히 STALE 이어야 한다")

    def test_without_source_scope_the_old_behaviour_stands(self):
        """종전 명령(`--file` 만)은 그대로 돈다 — 옛 절차를 세우지 않는다."""
        with Repo() as r:
            second = self._two_source_repo(r)
            r.snapshot()
            r.src.write_bytes(b"x = 2\n")
            second.write_bytes(b"z = 2\n")

            self._stamp(r, None)
            self.assertEqual(r.check(), 0, "둘 다 찍혀 조용해진다")

    def test_other_docs_survive_source_scope(self):
        """Q-126 이 세운 것을 안 깨뜨린다 — 남의 문서가 날아가지 않는다."""
        with Repo() as r:
            other = r.root / "documents" / "other.md"
            other.write_bytes(DOC2.encode("utf-8"))
            (r.root / "scripts" / "other.py").write_bytes(b"y = 1\n")
            self._two_source_repo(r)
            r.snapshot()
            before = json.loads(r.baseline.read_text(encoding="utf-8"))

            r.src.write_bytes(b"x = 2\n")
            self._stamp(r, ["scripts/engine.py"])

            after = json.loads(r.baseline.read_text(encoding="utf-8"))
            self.assertEqual(len(after), 2, "🔴 남의 문서가 사라지면 안 된다")
            self.assertEqual(before["documents/other.md"], after["documents/other.md"])

    def test_source_that_is_not_declared_is_refused(self):
        """맞지 않는 근거를 «조용히» 넘기지 않는다 — 안 찍고 안 알리면 찍은 줄 안다."""
        with Repo() as r:
            self._two_source_repo(r)
            r.snapshot()
            rc = self._stamp(r, ["scripts/없는것.py"])
            self.assertEqual(rc, 2, "그 문서의 근거가 아니면 거절한다")

    def test_it_warns_when_two_changed_sources_are_stamped_together(self):
        """알림 — 좁히지 «않았는데» 바뀐 근거가 둘 이상이면 그 자리에서 말한다."""
        with Repo() as r:
            second = self._two_source_repo(r)
            r.snapshot()
            r.src.write_bytes(b"x = 2\n")
            second.write_bytes(b"z = 2\n")

            buf = io.StringIO()
            with contextlib.redirect_stdout(buf):
                self._stamp(r, None)
            self.assertIn("거짓 신선", buf.getvalue(), "🔴 함께 찍었다는 것을 밝혀야 한다")

            # 좁혔으면 그 알림은 «뜨지 않는다» — 늘 뜨면 신호가 갉힌다
            r.src.write_bytes(b"x = 3\n")
            second.write_bytes(b"z = 3\n")
            buf = io.StringIO()
            with contextlib.redirect_stdout(buf):
                self._stamp(r, ["scripts/engine.py"])
            self.assertNotIn("거짓 신선", buf.getvalue())


# ── «내 것» — 이번 변경이 근거를 바꾼 STALE 쌍 (2026-09-26 · Phase 227) ─────────────────
#  🔴 짝으로 둔다 — V1(내 것)만 두면 표시를 모든 STALE 에 달아도 초록이다. V2 가 그 판정선이다.
HAVE_GIT = shutil.which("git") is not None


def _git(root: Path, *args: str) -> None:
    subprocess.run(["git", *args], cwd=str(root), capture_output=True, check=False)


def _git_init(root: Path) -> None:
    _git(root, "init", "-q")
    _git(root, "config", "user.email", "t@example.com")
    _git(root, "config", "user.name", "t")


def _commit(root: Path) -> None:
    _git(root, "add", "-A")
    _git(root, "commit", "-qm", "c")


def _json(root: Path, baseline: Path) -> dict:
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        S.run(root, ["documents"], baseline, update=False, as_json=True)
    return json.loads(buf.getvalue())


@unittest.skipUnless(HAVE_GIT, "git 이 없다 — «이번 변경» 은 git 이 답한다")
class ChangedByThisChange(unittest.TestCase):
    """마감 때 «내 것» 이 남의 것과 섞여 안 보였다 — 2회차 쓸이의 근거 변경 커밋 12개 중 8개."""

    DOC_DIR = "---\ntype: sdd\nupdated: 2026-09-26\nstatus: reviewed\nsource:\n  - scripts/\n---\n\n# 폴더 근거\n"

    def test_V1_uncommitted_source_change_is_mine(self):
        """정탐 — 근거를 고치고 커밋하지 않았으면 그 쌍이 «내 것» 이다."""
        with Repo() as r:
            _git_init(r.root)
            r.snapshot()
            _commit(r.root)
            r.src.write_bytes(b"x = 2\n")
            out = _json(r.root, r.baseline)
            self.assertEqual(out["stale_changed"], [["documents/design.md", "scripts/engine.py"]])

    def test_V2_committed_source_change_is_not_mine(self):
        """🔴 판정선 — 근거가 «지난 커밋» 에서 바뀌었으면 STALE 이지만 내 것이 아니다."""
        with Repo() as r:
            _git_init(r.root)
            r.snapshot()
            _commit(r.root)
            r.src.write_bytes(b"x = 2\n")
            _commit(r.root)
            out = _json(r.root, r.baseline)
            self.assertEqual(len(out["stale"]), 1, "STALE 자체는 그대로 떠야 한다")
            self.assertEqual(out["stale_changed"], [], "이번 변경 밖의 쌍에 «내 것» 표시가 붙었다")

    def test_V3_dir_source_counts_files_inside(self):
        """폴더 근거 — 그 안의 파일이 이번 변경에 있으면 내 것이다."""
        with Repo() as r:
            r.doc.write_bytes(self.DOC_DIR.encode("utf-8"))
            _git_init(r.root)
            r.snapshot()
            _commit(r.root)
            r.src.write_bytes(b"x = 2\n")
            out = _json(r.root, r.baseline)
            self.assertEqual(out["stale_changed"], [["documents/design.md", "scripts/"]])

    def test_V5_sub_root_paths_are_root_relative(self):
        """하위 문서 루트 — 바뀐 파일 목록(저장소 꼭대기 기준)을 그 루트 기준으로 맞춘다."""
        with tempfile.TemporaryDirectory() as td:
            root = MultiRoot()._repo(td)
            _git_init(root)
            S.run_all_roots(root, ["documents"], update=True, as_json=False)
            _commit(root)
            (root / "unit/scripts/worker.py").write_bytes(b"y = 2\n")
            sub = root / "unit"
            out = _json(sub, sub / "documents/.doc_provenance.json")
            self.assertEqual(out["stale_changed"], [["documents/design.md", "scripts/worker.py"]])

    def test_report_names_mine_first(self):
        """사람이 읽는 보고 — 요약 한 줄과 줄마다의 표시."""
        with Repo() as r:
            _git_init(r.root)
            r.snapshot()
            _commit(r.root)
            r.src.write_bytes(b"x = 2\n")
            buf = io.StringIO()
            with contextlib.redirect_stdout(buf):
                S.run(r.root, ["documents"], r.baseline, update=False, as_json=False)
            text = buf.getvalue()
            self.assertIn(MA.rendered("staleness.mine", count=1), text)
            self.assertIn(MA.rendered("staleness.tag_mine") + ": scripts/engine.py", text)
            self.assertIn(MA.rendered("staleness.hint_review", doc="documents/design.md",
                                      source="scripts/engine.py"), text)


class GeneratedDocs(unittest.TestCase):
    """생성물(`generated_by:`)의 STALE 은 «다시 지어라» 로 따로 알린다 (2026-10-31 · relation_checkers Phase 232 · Q-343).

    🔴 생성물은 «읽고 판정할» 문서가 아니라 «다시 지을» 문서다 — 다시 짓지 않고 찍으면 거짓 신선이다.
    🔴 검사기는 생성기를 돌리지 않는다 — 알리기만 한다. 판정과 종료 코드는 그대로다.
    """

    GEN = ("---\ntype: reference\ngenerated_by: tools/update_metrics.py\nupdated: 2026-10-31\n"
           "status: reviewed\nsource: [scripts/engine.py]\n---\n\n# 수치\n")

    def _report(self, r: Repo) -> str:
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            S.run(r.root, ["documents"], r.baseline, update=False, as_json=False)
        return buf.getvalue()

    def test_generated_stale_names_its_generator(self):
        """정탐 — 생성물이 STALE 이면 생성기를 짚고 «다시 지은 뒤» 찍으라고 한다."""
        with Repo() as r:
            (r.root / "documents" / "metrics.md").write_bytes(self.GEN.encode("utf-8"))
            r.snapshot()
            r.src.write_bytes(b"x = 2\n")
            text = self._report(r)
            self.assertIn(MA.rendered("staleness.regen", count=1), text)
            self.assertIn(MA.rendered("staleness.hint_regen", generator="tools/update_metrics.py",
                                      doc="documents/metrics.md"), text)

    def test_json_lists_generated_docs_to_rebuild(self):
        with Repo() as r:
            (r.root / "documents" / "metrics.md").write_bytes(self.GEN.encode("utf-8"))
            r.snapshot()
            r.src.write_bytes(b"x = 2\n")
            out = _json(r.root, r.baseline)
            self.assertEqual(out["regenerate"], [["documents/metrics.md", "tools/update_metrics.py"]])
            self.assertEqual(len(out["stale"]), 2, "생성물도 STALE 목록에 그대로 든다")

    def test_exit_code_is_unchanged(self):
        """판정은 그대로다 — 경보이지 차단이 아니다."""
        with Repo() as r:
            (r.root / "documents" / "metrics.md").write_bytes(self.GEN.encode("utf-8"))
            r.snapshot()
            r.src.write_bytes(b"x = 2\n")
            self.assertEqual(1, r.check())

    def test_plain_doc_keeps_the_old_report(self):
        """대조군 — 생성물이 아니면 처방 · JSON 이 종전과 같다."""
        with Repo() as r:
            r.snapshot()
            r.src.write_bytes(b"x = 2\n")
            self.assertNotIn("regenerate", _json(r.root, r.baseline))
            text = self._report(r)
            self.assertNotIn(MA.message_head("staleness.regen"), text)
            self.assertNotIn(MA.message_head("staleness.hint_regen"), text)

    def test_fresh_generated_doc_is_silent(self):
        """대조군 — 근거가 그대로면 생성물이어도 아무것도 안 뜬다."""
        with Repo() as r:
            (r.root / "documents" / "metrics.md").write_bytes(self.GEN.encode("utf-8"))
            r.snapshot()
            self.assertEqual(0, r.check())
            self.assertNotIn("regenerate", _json(r.root, r.baseline))


class NoGitNoMark(unittest.TestCase):
    """V4 — git 이 답하지 못하면 표시 없이 종전 보고와 같다."""

    def test_V4_no_git_no_key(self):
        with Repo() as r:                              # git init 하지 않는다
            r.snapshot()
            r.src.write_bytes(b"x = 2\n")
            out = _json(r.root, r.baseline)
            self.assertEqual(len(out["stale"]), 1)
            self.assertNotIn("stale_changed", out, "재료가 없는데 «내 것» 을 갈랐다")


def _md(fm: str, body: str = "본문.\n") -> bytes:
    return f"---\n{fm}updated: 2026-10-29\nstatus: draft\n---\n\n# 제목\n\n{body}".encode("utf-8")


class SplitRepo:
    """나뉜 문서 하나(진입 파일 + 짝 폴더)와 그것을 근거로 건 문서를 가진 저장소 — `SR-163`.

    documents/split.md        entrypoint: directory — 진입 파일
    documents/split/010_a.md  나뉜 파일 — 진입 파일을 근거로 건다(자기 폴더)
    documents/user.md         진입 파일을 근거로 건 «다른» 문서
    documents/hub.md          entrypoint: file — 같은 이름 폴더가 있어도 넓히지 않는다
    documents/hub_user.md     hub.md 를 근거로 건 문서
    """

    def __enter__(self) -> "SplitRepo":
        self._td = tempfile.TemporaryDirectory()
        self.root = Path(self._td.name)
        d = self.root / "documents"
        (d / "split").mkdir(parents=True)
        (d / "hub").mkdir()
        (d / "split.md").write_bytes(_md("type: sdd\nentrypoint: directory\n"))
        self.frag = d / "split" / "010_a.md"
        self.frag.write_bytes(_md("type: sdd\nsource:\n  - documents/split.md\n"))
        (d / "user.md").write_bytes(_md("type: sdd\nsource:\n  - documents/split.md\n"))
        (d / "hub.md").write_bytes(_md("type: sdd\nentrypoint: file\n"))
        (d / "hub" / "x.md").write_bytes(_md("type: sdd\n"))
        (d / "hub_user.md").write_bytes(_md("type: sdd\nsource:\n  - documents/hub.md\n"))
        self.baseline = d / ".doc_provenance.json"
        return self

    def __exit__(self, *exc) -> None:
        self._td.cleanup()

    def snapshot(self) -> None:
        with contextlib.redirect_stdout(io.StringIO()):
            S.run(self.root, ["documents"], self.baseline, update=True, as_json=False)


class SiblingFolderSource(unittest.TestCase):
    """`DD-RM-64` — 진입 파일(`entrypoint: directory`)을 근거로 걸면 짝 폴더도 근거다.

    🔴 짝으로 둔다 — «나뉜 파일을 고치면 뜬다» 와 «안 고치면 안 뜬다».
    """

    def test_fragment_change_flags_the_citer(self):
        """`SR-163` 검증 칸 그대로 — 나뉜 파일 하나를 고치면 진입 파일을 건 문서가 뜬다."""
        with SplitRepo() as r:
            r.snapshot()
            r.frag.write_bytes(r.frag.read_bytes() + "더한 줄.\n".encode("utf-8"))
            out = _json(r.root, r.baseline)
            self.assertIn(["documents/user.md", "documents/split/"], out["stale"])

    def test_untouched_split_is_silent(self):
        with SplitRepo() as r:
            r.snapshot()
            out = _json(r.root, r.baseline)
            self.assertEqual([], out["stale"])

    def test_first_run_is_untracked_not_stale(self):
        """덧붙인 근거는 기준선에 «따로» 적힌다 — 종전 기준선에서는 STALE 이 아니라 UNTRACKED 다."""
        with SplitRepo() as r:
            r.snapshot()
            base = json.loads(r.baseline.read_text(encoding="utf-8"))
            del base["documents/user.md"]["documents/split/"]       # 종전 기준선 흉내
            r.baseline.write_bytes(json.dumps(base, ensure_ascii=False).encode("utf-8"))
            out = _json(r.root, r.baseline)
            self.assertEqual([], out["stale"])
            self.assertIn(["documents/user.md", "documents/split/"], out["untracked"])

    def test_own_folder_is_not_added(self):
        """나뉜 파일이 자기 진입 파일을 걸면 자기를 고칠 때마다 자기가 뜬다 — 덧붙이지 않는다."""
        with SplitRepo() as r:
            docs = S.collect_source_docs(r.root, ["documents"])
            self.assertEqual(["documents/split.md"], docs["documents/split/010_a.md"])

    def test_entrypoint_file_is_not_widened(self):
        with SplitRepo() as r:
            docs = S.collect_source_docs(r.root, ["documents"])
            self.assertEqual(["documents/hub.md"], docs["documents/hub_user.md"])

    def test_listed_folder_is_not_doubled(self):
        with SplitRepo() as r:
            (r.root / "documents" / "user.md").write_bytes(
                _md("type: sdd\nsource:\n  - documents/split.md\n  - documents/split/\n"))
            docs = S.collect_source_docs(r.root, ["documents"])
            self.assertEqual(["documents/split.md", "documents/split/"], docs["documents/user.md"])

    def test_who_uses_finds_the_citer_by_a_fragment(self):
        with SplitRepo() as r:
            buf = io.StringIO()
            with contextlib.redirect_stdout(buf):
                S.who_uses(r.root, ["documents"], ["documents/split/010_a.md"])
            self.assertIn("documents/user.md", buf.getvalue())

    def test_report_says_where_the_folder_came_from(self):
        with SplitRepo() as r:
            r.snapshot()
            r.frag.write_bytes(r.frag.read_bytes() + "더한 줄.\n".encode("utf-8"))
            buf = io.StringIO()
            with contextlib.redirect_stdout(buf):
                S.run(r.root, ["documents"], r.baseline, update=False, as_json=False)
            self.assertIn("documents/split/" + MA.rendered("staleness.implied_note", doc="documents/split"),
                          buf.getvalue())


class WhoUsesMatchesPathSegments(unittest.TestCase):
    """`--who-uses` 는 경로 «조각» 단위로 맞춘다 — 2026-11-26 재현 꼴 그대로 ([DD-RM-06] · Phase 239).

    종전 맞춤은 글자 포함(`n in s or s in n`)이라 `000_SyRS_ai_agent_skills/011_….md` 를 물으면
    `source: skills/` 를 건 문서가 떴다. 짝으로 둔다 — «안 뜨는가» 만 두면 전부 끊어도 초록이다.
    """

    DOCS = {
        "documents/skills_user.md": "skills/",
        "documents/skill_file_user.md": "skills/a/SKILL.md",
        "documents/script_user.md": "scripts/x.py",
        "documents/ignore_user.md": ".gitignore",
        "documents/readme_user.md": "documents/guide/README.md",
    }

    def _asked(self, *targets: str) -> set[str]:
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            (root / "documents" / "SyRS" / "000_SyRS_x_skills").mkdir(parents=True)
            (root / "documents" / "SyRS" / "000_SyRS_x_skills" / "011_a.md").write_bytes(_md("type: syrs\n"))
            for doc, src in self.DOCS.items():
                (root / doc).write_bytes(_md(f"type: sdd\nsource:\n  - {src}\n"))
            buf = io.StringIO()
            with contextlib.redirect_stdout(buf):
                S.who_uses(root, ["documents"], list(targets))
        return {ln.strip() for ln in buf.getvalue().splitlines()
                if ln.startswith("  documents/") and "←" not in ln}

    def test_folder_name_containing_a_source_is_not_a_hit(self):
        """재현 — 폴더 «이름» 안의 `skills/` 글자에 걸리지 않는다."""
        self.assertEqual(set(), self._asked("documents/SyRS/000_SyRS_x_skills/011_a.md"))

    def test_file_inside_a_source_folder_is_a_hit(self):
        self.assertEqual({"documents/skills_user.md", "documents/skill_file_user.md"},
                         self._asked("skills/a/SKILL.md"))

    def test_folder_asked_finds_files_cited_inside_it(self):
        """역방향 — 폴더를 물으면 그 안 파일을 건 문서도 나온다(끝 `/` 는 있어도 없어도)."""
        want = {"documents/skills_user.md", "documents/skill_file_user.md"}
        self.assertEqual(want, self._asked("skills"))
        self.assertEqual(want, self._asked("skills/"))

    def test_dot_paths_and_spellings_are_kept(self):
        """앞의 `./` 만 벗긴다 — 점으로 시작하는 이름 · 역슬래시 표기가 맞는다."""
        self.assertEqual({"documents/ignore_user.md"}, self._asked(".gitignore"))
        self.assertEqual({"documents/ignore_user.md"}, self._asked("./.gitignore"))
        self.assertEqual({"documents/script_user.md"}, self._asked(".\\scripts\\x.py"))

    def test_tail_of_a_path_is_not_a_hit(self):
        """경로의 «꼬리» 만 같아서는 맞지 않는다 — `README.md` · `x.py` · `gitignore`."""
        self.assertEqual(set(), self._asked("README.md"))
        self.assertEqual(set(), self._asked("x.py"))
        self.assertEqual(set(), self._asked("gitignore"))
        self.assertEqual(set(), self._asked("other/.gitignore"))


class AllUsersStamp(unittest.TestCase):
    """Q-365 — 근거 하나로 모아 찍기 (`--source X --all-users` · 감시 설계 §4.2 · Phase 235).

    🔴 지키는 것 셋 — 미리보기는 아무것도 안 찍는다 · 그 근거 «하나» 의 쌍만 찍는다(SR-34 의
       «안 고친 것은 안 뜨는가») · 그 근거를 안 둔 문서는 건드리지 않는다.
    """

    def _repo(self, r: "Repo") -> tuple[Path, Path]:
        """근거 engine.py 를 둔 문서 셋 — 그중 하나는 second.py 도 둔다 · 남의 문서 하나."""
        for name in ("a.md", "b.md"):
            (r.root / "documents" / name).write_bytes(_doc_with("scripts/engine.py"))
        two = r.root / "documents" / "two.md"
        two.write_bytes(_doc_with("scripts/engine.py", "scripts/second.py"))
        second = r.root / "scripts" / "second.py"
        second.write_bytes(b"z = 1\n")
        (r.root / "documents" / "other.md").write_bytes(DOC2.encode("utf-8"))
        (r.root / "scripts" / "other.py").write_bytes(b"o = 1\n")
        return two, second

    def _call(self, r: "Repo", *extra: str) -> tuple[int, str]:
        p = subprocess.run([sys.executable, str(Path(S.__file__)), "--root", str(r.root),
                            "--source", "scripts/engine.py", "--all-users", *extra],
                           capture_output=True, text=True, encoding="utf-8")
        return p.returncode, p.stdout

    def test_preview_stamps_nothing(self):
        with Repo() as r:
            self._repo(r)
            r.snapshot()
            r.src.write_bytes(b"x = 2\n")
            before = r.baseline.read_bytes()
            rc, out = self._call(r)
            self.assertEqual(0, rc)
            self.assertIn(MA.rendered("staleness.all_users_preview", count=4), out)   # design · a · b · two
            self.assertEqual(before, r.baseline.read_bytes(), "🔴 미리보기는 찍지 않는다")
            self.assertEqual(_quiet_check(r), 1)

    def test_preview_names_other_changed_sources(self):
        with Repo() as r:
            _, second = self._repo(r)
            r.snapshot()
            r.src.write_bytes(b"x = 2\n")
            second.write_bytes(b"z = 2\n")
            _, out = self._call(r)
            self.assertIn(MA.rendered("staleness.preview_row_others", doc="documents/two.md",
                                      key="scripts/engine.py", others="scripts/second.py"), out)

    def test_update_stamps_only_that_source_for_every_user(self):
        with Repo() as r:
            two, second = self._repo(r)
            r.snapshot()
            r.src.write_bytes(b"x = 2\n")               # 근거 하나가 문서 넷을 STALE 로
            second.write_bytes(b"z = 2\n")              # two.md 는 다른 근거도 바뀐다
            (r.root / "scripts" / "other.py").write_bytes(b"o = 2\n")
            rc, out = self._call(r, "--update")
            self.assertEqual(0, rc, out)
            self.assertRegex(out, _like("staleness.all_users_stamped", count=4))
            base = json.loads(r.baseline.read_text(encoding="utf-8"))
            for d in ("documents/design.md", "documents/a.md", "documents/b.md", "documents/two.md"):
                self.assertEqual(base[d]["scripts/engine.py"], S.sha256_of(r.src), d)
            self.assertNotEqual(base["documents/two.md"]["scripts/second.py"], S.sha256_of(second),
                                "🔴 안 읽은 근거가 함께 찍히면 «거짓 신선» 이다")
            self.assertNotEqual(base["documents/other.md"]["scripts/other.py"],
                                S.sha256_of(r.root / "scripts" / "other.py"), "남의 문서는 그대로")
            self.assertEqual(_quiet_check(r), 1, "남은 근거는 여전히 STALE")

    def test_unknown_source_is_refused(self):
        with Repo() as r:
            self._repo(r)
            r.snapshot()
            before = r.baseline.read_bytes()
            p = subprocess.run([sys.executable, str(Path(S.__file__)), "--root", str(r.root),
                                "--source", "scripts/nowhere.py", "--all-users", "--update"],
                               capture_output=True, text=True, encoding="utf-8")
            self.assertEqual(2, p.returncode)
            self.assertEqual(before, r.baseline.read_bytes())

    def test_all_users_mixes_are_refused(self):
        with Repo() as r:
            r.snapshot()
            before = r.baseline.read_bytes()
            for argv in (["--all-users", "--update"],
                         ["--source", "scripts/engine.py", "--all-users", "--file", "documents/design.md"],
                         ["--source", "scripts/engine.py", "--all-users", "--all-roots", "--update"]):
                p = subprocess.run([sys.executable, str(Path(S.__file__)), "--root", str(r.root), *argv],
                                   capture_output=True, text=True, encoding="utf-8")
                self.assertEqual(2, p.returncode, argv)
            self.assertEqual(before, r.baseline.read_bytes())

    def test_source_alone_still_refused_and_points_to_all_users(self):
        with Repo() as r:
            r.snapshot()
            p = subprocess.run([sys.executable, str(Path(S.__file__)), "--root", str(r.root),
                                "--source", "scripts/engine.py", "--update"],
                               capture_output=True, text=True, encoding="utf-8")
            self.assertEqual(2, p.returncode)
            self.assertIn("--all-users", p.stdout)


if __name__ == "__main__":
    unittest.main()
