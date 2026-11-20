"""이행표 생성기 — 줄 세우기 · 빈 칸 · 끊김 · 구간 (DD-DS-19 · DD-DS-20)."""
from __future__ import annotations

import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import gen_migration_table as G  # noqa: E402
sys.path.insert(0, str(Path(__file__).resolve().parent))
import message_assert as MA  # noqa: E402
BLANK = MA.message_head("gen_migration.blank_rows")
GAP = MA.message_head("gen_migration.gaps")

import tempfile


def _repo(vers: list[str]) -> Path:
    d = Path(tempfile.mkdtemp())
    log = d / G.LOG_REL
    log.mkdir(parents=True)
    for v in vers:
        (log / f"change_log_2026-09-07_{v}_slug.md").write_text("x", encoding="utf-8")
    (d / G.TABLE_REL).parent.mkdir(parents=True, exist_ok=True)
    return d


def _write(root: Path, start: str = "") -> None:
    cur = G.start_of(root / G.TABLE_REL)
    start = start or (G.fmt(cur) if cur else G.fmt(G.versions(root)[-1]))
    (root / G.TABLE_REL).write_bytes(
        G.build(root, "t111111111111", "2026-09-07", start).encode("utf-8"))


class MigrationTable(unittest.TestCase):
    def test_every_version_gets_a_row(self):
        """골라 내지 않는다 — 빠진 버전은 대조가 볼 것이 없어진다."""
        r = _repo(["v8.1", "v8.2", "v8.3"])
        _write(r)
        got = G.existing(r / G.TABLE_REL)
        self.assertEqual(set(got), {"v8.1", "v8.2", "v8.3"})

    def test_filled_cells_survive_regeneration(self):
        """사람이 적은 값을 잃지 않는다."""
        r = _repo(["v8.1", "v8.2"])
        _write(r)
        p = r / G.TABLE_REL
        p.write_bytes(p.read_text(encoding="utf-8")
                      .replace("| v8.1 |  |", "| v8.1 | 무언가를 한다 |")
                      .encode("utf-8"))
        _write(r)
        self.assertEqual(G.existing(p)["v8.1"], "무언가를 한다")

    def test_blank_cell_is_reported(self):
        r = _repo(["v8.1", "v8.2"])
        _write(r, start="v8.1")
        self.assertTrue(any(BLANK in x for x in G.check(r)))

    def test_none_mark_is_silent(self):
        """「이행 없음」은 판단이라 조용하다 — 빈 칸과 다르다."""
        r = _repo(["v8.1"])
        _write(r, start="v8.1")
        p = r / G.TABLE_REL
        p.write_bytes(p.read_text(encoding="utf-8")
                      .replace("| v8.1 |  |", f"| v8.1 | {G.NONE_MARK} |").encode("utf-8"))
        self.assertEqual([x for x in G.check(r) if BLANK in x], [])

    def test_ratchet_silences_versions_before_start(self):
        """시작 행보다 앞선 버전은 소급 대상이라 조르지 않는다."""
        r = _repo(["v8.1", "v8.2", "v8.3"])
        _write(r, start="v8.3")
        blank = [x for x in G.check(r) if BLANK in x]
        self.assertEqual(len(blank), 1)
        self.assertIn("v8.3", blank[0])
        self.assertNotIn("v8.1", blank[0])

    def test_gap_is_reported(self):
        """끊기면 구간 계산이 성립하지 않는다."""
        r = _repo(["v8.1", "v8.4"])
        _write(r, start="v8.4")
        self.assertTrue(any(GAP in x for x in G.check(r)))

    def test_gap_and_blank_are_measured_in_one_run(self):
        """두 실행으로 가르면 한쪽만 돌게 된다."""
        r = _repo(["v8.1", "v8.4"])
        _write(r, start="v8.1")
        got = G.check(r)
        self.assertTrue(any(BLANK in x for x in got))
        self.assertTrue(any(GAP in x for x in got))

    def test_span_excludes_the_given_version(self):
        """m «다음» 부터다 — m 은 이미 밟았다."""
        r = _repo(["v8.1", "v8.2", "v8.3"])
        _write(r)
        self.assertEqual(G.span(r, "v8.1"), ["v8.2", "v8.3"])

    def test_span_is_empty_when_already_latest(self):
        r = _repo(["v8.1", "v8.2"])
        _write(r)
        self.assertEqual(G.span(r, "v8.2"), [])

    def test_span_skips_none_mark(self):
        """이행이 필요 없는 버전은 목록에서 빠진다."""
        r = _repo(["v8.1", "v8.2", "v8.3"])
        _write(r)
        p = r / G.TABLE_REL
        p.write_bytes(p.read_text(encoding="utf-8")
                      .replace("| v8.2 |  |", f"| v8.2 | {G.NONE_MARK} |").encode("utf-8"))
        self.assertEqual(G.span(r, "v8.1"), ["v8.3"])

    def test_span_is_in_version_order(self):
        """전순서라 번호가 곧 차례다 — 의존 그래프를 두지 않는 근거."""
        r = _repo(["v8.10", "v8.2", "v8.9"])
        _write(r)
        self.assertEqual(G.span(r, "v8.1"), ["v8.2", "v8.9", "v8.10"])


class Rewrite(unittest.TestCase):
    """다시 쓸 때 — 멱등과 머리 이어받기 (SR-127 · SR-130 · DD-DS-29)."""

    def _main(self, root: Path, *args: str) -> int:
        from unittest import mock
        with mock.patch.object(sys, "argv", ["gen_migration_table.py", "--root", str(root), *args]):
            return G.main()

    def test_rerun_is_byte_identical(self):
        """🔴 내용이 같으면 날짜도 안 바뀐다 — 종전에는 매 실행 그날로 다시 썼다."""
        r = _repo(["v8.1", "v8.2"])
        self.assertEqual(self._main(r, "--tag", "t111111111111", "--today", "2026-09-27"), 0)
        first = (r / G.TABLE_REL).read_bytes()
        self.assertEqual(self._main(r, "--today", "2026-09-28"), 0)
        self.assertEqual((r / G.TABLE_REL).read_bytes(), first)

    def test_head_is_inherited_when_content_changes(self):
        """🔴 새 판이 생겨 머리말부터 다시 지어도 닻과 상태가 남는다."""
        r = _repo(["v8.1", "v8.2"])
        self._main(r, "--tag", "t111111111111", "--today", "2026-09-27")
        p = r / G.TABLE_REL
        p.write_bytes(p.read_bytes().replace(b"status: reviewed", b"status: stale"))
        (r / G.LOG_REL / "change_log_2026-09-28_v8.3_slug.md").write_text("x", encoding="utf-8")
        self._main(r, "--today", "2026-09-28")
        text = p.read_text(encoding="utf-8")
        self.assertIn("tag: t111111111111", text)
        self.assertIn("status: stale", text)
        self.assertIn("<!--tag:head_table-->", text)
        self.assertIn("updated: 2026-09-28", text)
        self.assertIn("v8.3", G.existing(p))

    def test_first_run_without_tag_stops(self):
        """옛 파일도 `--tag` 도 없으면 지어내지 않고 멈춘다."""
        r = _repo(["v8.1"])
        self.assertEqual(self._main(r, "--today", "2026-09-28"), 2)
        self.assertFalse((r / G.TABLE_REL).exists())


class EditionKeyCheck(unittest.TestCase):
    """D35 가 «파일» 이 아니라 «열쇠» 를 잰다 (v8.189 · SR-91)."""

    def setUp(self):
        sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
        import check_docs
        self.C = check_docs

    def _root(self, cfg: str | None) -> Path:
        d = Path(tempfile.mkdtemp())
        (d / "documents").mkdir()
        if cfg is not None:
            (d / self.C.CONFIG_NAME).write_text(cfg, encoding="utf-8")
        return d

    def _edition_findings(self, root: Path):
        return [f for f in self.C.check_config_presence(root)
                if self.C.EDITION_KEY in f.message]

    def test_missing_key_is_reported(self):
        self.assertEqual(len(self._edition_findings(self._root('{"bold_per10": 7}'))), 1)

    def test_missing_file_reports_the_key_too(self):
        """파일이 없으면 열쇠도 없다 — 조용히 «최신» 으로 보지 않는다."""
        self.assertEqual(len(self._edition_findings(self._root(None))), 1)

    def test_present_key_is_silent(self):
        cfg = '{"%s": "v8.189"}' % self.C.EDITION_KEY
        self.assertEqual(self._edition_findings(self._root(cfg)), [])

    def test_blank_key_counts_as_missing(self):
        cfg = '{"%s": "  "}' % self.C.EDITION_KEY
        self.assertEqual(len(self._edition_findings(self._root(cfg))), 1)

    def test_other_axes_are_silent(self):
        """축마다 재면 같은 지적이 세 번 뜬다."""
        r = self._root('{"bold_per10": 7}')
        self.assertEqual(self.C.check_config_presence(r, docs="skills"), [])


if __name__ == "__main__":
    unittest.main()
