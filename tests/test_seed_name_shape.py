# -*- coding: utf-8 -*-
"""seed 가 «규격 밖 이름» 을 그대로 만들지 않는가 (체계 §4.7.4 · v8.170).

🔴 이 자리가 «비어 있었다» — 실패가 난 곳이 정확히 도구가 비어 있는 곳이다.
   `Deploy`·`Skills` 는 손으로 지은 이름이고, issue 256개는 형제가 있어 안 갈렸다.
   검사(`W10`)는 뒤늦게 잡지만, **신설 직후가 이름을 고치기 가장 싼 시점이다.**

🔴 꼴은 `check_docs.NAME_SHAPE` «하나» 를 쓴다 — 여기서 다시 적으면
   도구와 검사가 다른 답을 낸다(작업 원칙 WP-3.7).
"""
from __future__ import annotations

import io
import sys
import unittest
from contextlib import redirect_stdout
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))

import seed_docs as S  # noqa: E402
import check_docs as C  # noqa: E402


def _run(tmp: Path, spec: str) -> tuple[int, str]:
    buf = io.StringIO()
    with redirect_stdout(buf):
        rc = S.add_feature(tmp, spec, S.templates_by_type(), dry=True)
    return rc, buf.getvalue()


class TestSeedNameShape(unittest.TestCase):
    def setUp(self) -> None:
        import tempfile
        self._td = tempfile.TemporaryDirectory()
        self.tmp = Path(self._td.name)
        (self.tmp / "documents" / "Implementation" / "deploy").mkdir(parents=True)

    def tearDown(self) -> None:
        self._td.cleanup()

    def test_pascal_feature_name_is_refused(self) -> None:
        """본 시험 — 대문자 이름이면 만들지 않고 멈춘다."""
        rc, out = _run(self.tmp, "deploy/Bad_Name")
        self.assertEqual(rc, 2)
        self.assertIn("규격 밖", out)

    def test_refusal_names_the_escape_hatch(self) -> None:
        """막기만 하면 안 된다 — 어떻게 빠져나가는지 말한다(체계 §4.7.6)."""
        _rc, out = _run(self.tmp, "deploy/Bad_Name")
        self.assertIn("names.abbr", out)

    def test_lowercase_feature_name_passes(self) -> None:
        rc, out = _run(self.tmp, "deploy/good_name")
        self.assertEqual(rc, 0)
        self.assertIn("good_name", out)

    def test_shape_comes_from_the_checker(self) -> None:
        """🔴 이 시험이 «갈림» 을 막는다 — 상수를 베끼면 여기서 깨진다."""
        self.assertIs(S.NAME_SHAPE, C.NAME_SHAPE)


if __name__ == "__main__":
    unittest.main()
