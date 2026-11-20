# -*- coding: utf-8 -*-
"""seed 가 «규격 밖 이름» 을 그대로 만들지 않는가 (체계 §5.7.4 · v8.170).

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
import message_assert as MA  # noqa: E402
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
        self.assertIn(MA.rendered("seed.feature_name_bad", "ko", feat="Bad_Name"), out)

    def test_refusal_names_the_escape_hatch(self) -> None:
        """막기만 하면 안 된다 — 어떻게 빠져나가는지 말한다(체계 §5.7.6)."""
        _rc, out = _run(self.tmp, "deploy/Bad_Name")
        self.assertIn(MA.rendered("seed.abbr_hint", "ko"), out)

    def test_lowercase_feature_name_passes(self) -> None:
        rc, out = _run(self.tmp, "deploy/good_name")
        self.assertEqual(rc, 0)
        self.assertIn("good_name", out)

    def test_shape_comes_from_the_checker(self) -> None:
        """🔴 이 시험이 «갈림» 을 막는다 — 상수를 베끼면 여기서 깨진다."""
        self.assertIs(S.NAME_SHAPE, C.NAME_SHAPE)


class TestSeedProjectName(unittest.TestCase):
    """진입점 이름에 들어갈 project 이름 — 폴더 이름을 그대로 쓰면 «파일명» 이 된다.

    🔴 2026-09-06 실측: `My-App 2026` 폴더에서 `000_OCD_My-App 2026.md` 가 나왔다.
       공백이 든 파일명은 링크가 깨지고, 대문자는 `검사 W10` 에 걸린다.
    """

    def setUp(self) -> None:
        import tempfile
        self._td = tempfile.TemporaryDirectory()
        self.tmp = Path(self._td.name)

    def tearDown(self) -> None:
        self._td.cleanup()

    def _seed(self, name: str, *extra: str) -> tuple[int, str]:
        d = self.tmp / name
        d.mkdir(parents=True, exist_ok=True)
        argv = sys.argv
        sys.argv = ["seed_docs", "--root", str(d), "--type", "tool",
                    "--dry-run", *extra]
        buf = io.StringIO()
        try:
            with redirect_stdout(buf):
                rc = S.main()
        finally:
            sys.argv = argv
        return rc, buf.getvalue()

    def test_규격_밖_폴더_이름을_거부한다(self) -> None:
        rc, out = self._seed("My-App 2026")
        self.assertEqual(rc, 2)
        self.assertIn(MA.rendered("seed.project_name_bad", "ko", proj="My-App 2026"), out)

    def test_거부는_탈출구를_알린다(self) -> None:
        _, out = self._seed("My-App 2026")
        self.assertIn(MA.rendered("seed.give_project_name", "ko"), out)

    def test_이름을_주면_그것을_쓴다(self) -> None:
        rc, out = self._seed("My-App 2026", "--project-name", "my_app")
        self.assertEqual(rc, 0)
        self.assertIn("000_OCD_my_app.md", out)

    def test_깨끗하면_폴더_이름을_쓴다(self) -> None:
        rc, out = self._seed("clean_tool")
        self.assertEqual(rc, 0)
        self.assertIn("000_OCD_clean_tool.md", out)

    def test_이_저장소_이름이_박혀_있지_않다(self) -> None:
        """🔴 2026-09-06 실사고 — 앞 작업의 일괄 치환이 seed 골격을 물었다."""
        for kind in S.TYPES:
            for rel, _ in S.TYPES[kind]["skeletons"]:
                self.assertNotIn("ai_agent_skills", rel)

    def test_회수된_type_값을_쓰지_않는다(self) -> None:
        """🔴 `sdd_top` 은 v8.184 에 회수됐다 — 회수 파급이 여기 안 왔었다."""
        for kind in S.TYPES:
            for _, t in S.TYPES[kind]["skeletons"]:
                self.assertIn(t, C.VALID_TYPE, f"{kind}: {t}")


if __name__ == "__main__":
    unittest.main()
