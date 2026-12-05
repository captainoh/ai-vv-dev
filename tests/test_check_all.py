# -*- coding: utf-8 -*-
"""검사 묶음 회귀 시험 — `scripts/check_all.py`.

🔴 **여기서 지키는 것은 «건너뛰기가 옳은 단계만 건너뛰는가»** 다.
   묶음은 조용히 덜 돌아도 요약이 초록이라, 빠진 것이 보이지 않는다.
"""

from __future__ import annotations

import contextlib
import io
import re
import subprocess
import sys
import unittest
from unittest import mock
from pathlib import Path

from helpers import REPO, TempRepo

import check_all as A

sys.path.insert(0, str(Path(__file__).resolve().parent))
import message_assert as MA  # noqa: E402 — 출력은 «이름» 으로 단언한다


def _skipped_row(step: str) -> str:
    """요약에서 그 단계가 «건너뜀» 으로 찍힌 줄의 꼴 — 이름으로 짓는다."""
    return re.escape(MA.rendered(step)) + r"\s+" + re.escape(MA.rendered("check_all.skipped"))



class TestSpecRepoRole(unittest.TestCase):
    """「없음」은 저장소 역할로 갈린다 (2026-09-07 · `SR-97` · `SDD` §14.3).

    🔴 같은 「없음」이 배포받는 저장소에서는 «정상» 이고 규격 저장소에서는 «개명» 이다.
       한쪽으로만 보면 전자는 매번 울고 후자는 통과와 구별되지 않는다.
    """

    def test_the_spec_repo_is_the_one_hosting_the_rules(self):
        with TempRepo() as r:
            self.assertFalse(A.is_spec_repo(Path(r.root)))
            (Path(r.root) / "documents" / "documentation_system").mkdir(parents=True)
            self.assertTrue(A.is_spec_repo(Path(r.root)))

    def test_this_repo_hosts_the_rules(self):
        self.assertTrue(A.is_spec_repo(REPO))

class TestSkipKeys(unittest.TestCase):
    """`SKIP_IF_MISSING` 의 열쇠는 «단계 이름» 이다 (2026-08-13)."""

    def test_keys_are_existing_step_labels(self):
        """🔴 열쇠가 라벨과 어긋나면 **건너뛰기가 조용히 사라진다.**

        종전에는 열쇠가 «스크립트» 였는데, 6단계가 `check_docs.py` 를 두 번째로 쓰면서
        그대로 두면 `skills/` 가 없는 저장소에서 **3단계까지 함께** 건너뛰었다.
        """
        labels = {label for label, _, _ in A.CHECKS}
        self.assertTrue(set(A.SKIP_IF_MISSING) <= labels,
                        f"단계 이름이 아닌 열쇠: {set(A.SKIP_IF_MISSING) - labels}")

    def test_format_step_is_never_skipped(self):
        """서식·규격(3)은 어느 저장소에서도 건너뛰지 않는다 — 그것이 이 묶음의 뼈대다."""
        self.assertNotIn("3) 서식·규격", A.SKIP_IF_MISSING)


class TestMigrationTablePath(unittest.TestCase):
    """15단계가 건너뛰기에 쓰는 이행표 경로는 «한 곳의 상수» 다 (2026-12-05 · `Q-564` · DD-RM-86 «어기면»).

    🔴 경로를 여기 문자열로 따로 두면 생성기가 경로를 바꿀 때 이쪽만 남아,
       규격 저장소에서는 «개명» 으로 울고 따르는 저장소에서는 조용히 건너뛴다 — 한쪽만 바뀐다.
    """

    LABEL = "15) 이행표 대조"

    def test_the_row_is_the_shared_constant(self):
        import migration_table_path as P
        self.assertIs(A.SKIP_IF_MISSING[self.LABEL], P.TABLE_REL)

    def test_importing_the_bundle_loads_no_generator(self):
        """들여오는 모듈은 표준 라이브러리만 쓴다 — 묶음이 시작할 때 생성기 · `gen_common` 을 싣지 않는다."""
        code = ("import sys; sys.path.insert(0, r'%s'); import check_all; "
                "print(sorted(m for m in sys.modules if m.startswith('gen_')))") % (REPO / "scripts")
        p = subprocess.run([sys.executable, "-c", code], capture_output=True, text=True,
                           encoding="utf-8", errors="replace")
        self.assertEqual(p.returncode, 0, p.stderr)
        self.assertEqual(p.stdout.strip(), "[]")

    def test_follower_root_still_skips_step_15(self):
        """따르는 저장소(규격 폴더 없음)에서는 이행표가 없어도 «건너뜀» 이다 — 바뀐 것은 경로의 자리뿐이다."""
        with TempRepo() as r:
            r.doc("documents/x.md", "# 제목\n\n본문이다.\n")
            p = subprocess.run([sys.executable, str(REPO / "scripts" / "check_all.py"),
                                "--root", str(r.root), "--quiet"],
                               capture_output=True, text=True, encoding="utf-8", errors="replace")
            self.assertRegex(p.stdout + p.stderr, _skipped_row("check_all.step_migration"))


class TestChangelogStepShape(unittest.TestCase):
    """4단계(색인 대조)는 «경로» 가 아니라 «모양» 으로 가른다 (`Q-250` · `SDD` §3.11).

    🔴 부르는 쪽이 불리는 쪽보다 좁았다 — 생성기는 `Changelog/` + `CHANGELOG.md` 모양으로
       찾는데 이 묶음은 규격 저장소의 고정 경로로 건너뛰었다. 따르는 저장소에 그 모양을 두고
       색인을 어긋나게 하자 생성기는 잡았고 4단계는 «해당 없음» 이었다(2026-09-14 실측).
    """

    @staticmethod
    def _put(root: str, rel: str, text: str) -> None:
        f = Path(root) / rel
        f.parent.mkdir(parents=True, exist_ok=True)
        f.write_bytes(text.encode("utf-8"))

    def test_shape_outside_the_spec_folder_is_found(self):
        with TempRepo() as r:
            self._put(r.root, "documents/Guide/CHANGELOG.md", "# 색인" + chr(10))
            self._put(r.root, "documents/Guide/Changelog/change_log_2026-09-14_x.md", "# 로그" + chr(10))
            self.assertTrue(A.found_by_shape("4) 생성물 대조", Path(r.root)))

    def test_no_shape_is_not_found(self):
        with TempRepo() as r:
            self._put(r.root, "documents/Guide/CHANGELOG.md", "# 구역형만" + chr(10))
            self.assertFalse(A.found_by_shape("4) 생성물 대조", Path(r.root)))

    def test_other_steps_are_not_shape_gated(self):
        with TempRepo() as r:
            self.assertFalse(A.found_by_shape("11) Works 색인", Path(r.root)))


class TestConfigGapsInSummary(unittest.TestCase):
    """요약이 `검사 D35` 를 가리지 않는다 (`Q-250` · `SDD` §3.11).

    🔴 `D35` 는 경고라 종료 코드를 안 바꾸고 `--quiet` 는 본문을 숨긴다 — 빈 project 에서
       설정 셋이 빠진 채 요약이 «3) 서식·규격 통과» 로 끝났다(2026-09-14 실측: 3건이 0줄).
    """

    SAMPLE = chr(10).join([
        "[check_docs] X/documents — 문서 5개",
        "",
        "  [D15] Tag 표기가 규격 밖이거나 참조의 닻이 없다 — 1건 (경고)",
        "     documents/README.md:3",
        "       목적지가 `.md` 인데 열쇠가 없다",
        "",
        "  [D35] 갖춰야 할 것이 빠졌다 (설정 파일) — 2건 (경고)",
        "     .gitattributes",
        "       갖춰야 할 것이 없다 — 줄끝이 안 고정돼",
        "     .surface_check.json",
        "       갖춰야 할 것이 없다 — 표면 검토가 안 돈다",
        "",
        "  [D46] 규격버전이 밀렸다 — 1건 (경고)",
        "     .doccheck.json",
    ])

    def test_gaps_are_read_from_the_format_step(self):
        self.assertEqual(A.config_gaps(self.SAMPLE), [".gitattributes", ".surface_check.json"])

    def test_no_d35_means_no_gaps(self):
        self.assertEqual(A.config_gaps("  [D15] 무엇 — 1건 (경고)" + chr(10) + "     a.md:1"), [])

    def test_ratchet_line_is_not_a_finding_block(self):
        self.assertEqual(A.config_gaps("  🔴 [D35] 갖춰야 할 것이 빠졌다 — 0 → 2 (+2)"), [])


class TestAxisDirs(unittest.TestCase):
    """축 목록은 `CHECKS` 에서 «뽑는다» (2026-09-02 · Q-200 · ADR-0035).

    🔴 따로 적으면 축을 열고 닫을 때 두 벌이 갈라진다. 주 축이 자기가 판정할
       자리를 «두 번» 세지 않게 하는 것이 이 목록의 유일한 쓰임이다.
    """

    def test_it_is_derived_from_checks(self):
        """열린 축이 목록에 그대로 나온다 — 손으로 적은 값이 아니다."""
        got = A.axis_dirs()
        want = [opts[opts.index(chr(45) * 2 + chr(100) + chr(111) + chr(99) + chr(115)) + 1]
                for _l, _s, opts in A.CHECKS if "--docs" in opts]
        self.assertEqual(got, want)
        self.assertIn("profiles", got)

    def test_the_main_axis_is_not_in_it(self):
        """🔴 주 축(3단계)은 `--docs` 를 안 쓴다 — 들어가면 자기를 빼 버린다."""
        self.assertNotIn("documents", A.axis_dirs())

    def test_the_step_that_receives_it_is_the_main_axis(self):
        """받는 단계가 «주 축» 이어야 뜻이 있다 — 보조 축은 애초에 안 더한다."""
        labels = {label for label, _, _ in A.CHECKS}
        self.assertTrue(A.AXIS_STEPS <= labels,
                        f"단계 이름이 아닌 열쇠: {A.AXIS_STEPS - labels}")
        self.assertEqual(A.AXIS_STEPS, {"3) 서식·규격"})


class TestSkillsAxisSkip(unittest.TestCase):
    """`skills/` 가 없는 저장소에서 6만 건너뛰고 3은 돈다."""

    def _run(self, root: Path) -> str:
        p = subprocess.run([sys.executable, str(REPO / "scripts" / "check_all.py"),
                            "--root", str(root), "--quiet"],
                           capture_output=True, text=True, encoding="utf-8", errors="replace")
        return p.stdout + p.stderr

    def test_skills_step_skipped_but_format_runs(self):
        with TempRepo() as r:
            r.doc("documents/x.md", "# 제목\n\n본문이다.\n")
            out = self._run(r.root)
            self.assertRegex(out, _skipped_row("check_all.step_skills"))
            self.assertNotRegex(out, _skipped_row("check_all.step_format"))


class TestSkipReason(unittest.TestCase):
    """건너뛴 단계마다 이유 한 줄 ([SR-68]<!--r932290108020--> · DD-DS-14) — «해당 없음» 과 «아직 안 갖췄다» 를 가른다.

    🔴 `main()` 을 프로세스 «안» 에서 부른다 — 요약 줄을 짓는 `skip_mark` 에 뮤테이션이 닿게(`tests/mutate.py`).
       단계들은 그대로 하위 프로세스로 돈다.
    """

    def _skips(self, root: Path) -> list[str]:
        buf = io.StringIO()
        with mock.patch.object(sys, "argv", ["check_all.py", "--root", str(root), "--quiet"]), \
                contextlib.redirect_stdout(buf):
            A.main()
        tail = buf.getvalue().split(MA.rendered("check_all.summary_head"), 1)[1]
        return [l for l in tail.splitlines() if MA.rendered("check_all.skipped") in l]

    def test_every_skip_carries_a_reason(self):
        """빈 저장소 — 건너뛴 단계마다 ` — <이유>` 가 붙고, 두 갈래가 함께 뜬다."""
        with TempRepo() as r:
            r.doc("documents/x.md", "# 제목\n\n본문이다.\n")
            skips = self._skips(r.root)
            self.assertTrue(skips, "빈 저장소인데 건너뛴 단계가 없다")
            for line in skips:
                self.assertRegex(line, re.escape(MA.message_head("check_all.skipped_why")) + r" \S",
                                 f"이유 없는 건너뜀: {line}")
            joined = chr(10).join(skips)
            self.assertTrue(MA.has_parts(joined, "check_all.missing_na"), joined)
            self.assertTrue(MA.has_parts(joined, "check_all.missing_seedable"), "«아직 안 갖췄다» 갈래가 안 뜬다")

    def test_equipped_repo_has_fewer_skip_lines(self):
        """갖추면 그 줄이 사라진다 — 이유 줄이 늘지 않는다."""
        with TempRepo() as r:
            r.doc("documents/x.md", "# 제목\n\n본문이다.\n")
            bare = self._skips(r.root)
            skill = r.root / "skills" / "doc-x" / "SKILL.md"
            skill.parent.mkdir(parents=True)
            skill.write_bytes("---\nname: doc-x\ndescription: x\n---\n\n# doc-x\n\n절차.\n".encode("utf-8"))
            equipped = self._skips(r.root)
            self.assertLess(len(equipped), len(bare))
            self.assertFalse(any(MA.rendered("check_all.step_skills") in l for l in equipped))


class TestWorkspaceDetection(unittest.TestCase):
    """작업공간은 «배포 쌍» 으로 찾는다 (v8.169 · ADR-DS-0023).

    🔴 종전 표지는 `session_handoff/` 였다 — 그 폴더가 저장소 «안» 으로
       들어가면서 작업공간 루트에서 사라졌다. 지금은 부트스트랩이 심는
       `CLAUDE.md` + `GEMINI.md` 쌍이 표지다.
    🔴 열쇠가 어긋나면 «저장소 루트를 작업공간으로 착각해» 배포본을
       엉뚱한 곳에서 찾는다(14단계 · SDD §13).
    """

    def _run(self, root: Path) -> str:
        p = subprocess.run([sys.executable, str(REPO / "scripts" / "check_all.py"),
                            "--root", str(root), "--quiet"],
                           capture_output=True, text=True, encoding="utf-8", errors="replace")
        return p.stdout + p.stderr

    def _mark(self, d: Path) -> None:
        for m in A.WORKSPACE_MARKS:
            (d / m).write_text("# x" + chr(10), encoding="utf-8")

    def test_find_workspace_walks_up(self):
        with TempRepo() as r:
            self._mark(r.root)
            deep = r.root / "documents" / "Works"
            deep.mkdir(parents=True)
            self.assertEqual(A.find_workspace(deep), r.root.resolve())

    def test_find_workspace_returns_none(self):
        """🔴 «없다» 를 «여기다» 로 대신하지 않는다 — 그러면 엉뚱한 곳을 본다."""
        with TempRepo() as r:
            self.assertIsNone(A.find_workspace(r.root / "documents"))

    def test_one_mark_is_not_a_workspace(self):
        """🔴 심은 결함 — 프로젝트는 `CLAUDE.md` 를 «홀로» 갖는다.

        하나만 보면 저장소 자신이 작업공간으로 잡힌다(실측: 이 작업공간의
        프로젝트 넷이 `CLAUDE.md` 를 갖고 `GEMINI.md` 는 루트에만 있다).
        """
        with TempRepo() as r:
            (r.root / "CLAUDE.md").write_text("# x" + chr(10), encoding="utf-8")
            self.assertIsNone(A.find_workspace(r.root))

    def test_workspace_axis_step_is_retired(self):
        """🔴 «없어진 것» 을 박제한다 — 7단계가 되살아나면 여기서 운다.

        재개 문서가 저장소 안으로 왔으므로 3단계(주 축)가 그 자리를 받는다.
        """
        labels = {label for label, _, _ in A.CHECKS}
        self.assertNotIn("7) 작업공간 축", labels)
        self.assertFalse(any("session_handoff" in a
                             for _, _, opts in A.CHECKS for a in opts))

    def test_step_numbers_are_not_renumbered(self):
        """🔴 7 을 빼고 8~14 를 «당기지» 않는다 — 인용한 문서가 어긋난다."""
        labels = {label for label, _, _ in A.CHECKS}
        for n in (6, 8, 14):
            self.assertTrue(any(label.startswith(f"{n})") for label in labels),
                            f"{n}단계가 사라졌다")


class TestRegressionStep(unittest.TestCase):
    """13단계 — 회귀 시험은 «코드가 바뀐 때만» 돈다 (SR-73 · SDD §2.5 · DD-RM-21).

    🔴 이 단계가 지키는 것은 «돈다» 가 아니라 «안 돌 때 조용하지 않다» 다.
       무조건 돌리면 묶음이 17초에서 54초가 되어 사람이 안 부른다 — 그러면
       회귀를 넣은 값 자체가 사라진다.
    """

    def _git(self, root: Path, *args: str) -> None:
        subprocess.run(["git", *args], cwd=str(root), capture_output=True, check=False)

    def _repo(self, root: Path) -> None:
        self._git(root, "init", "-q")
        self._git(root, "config", "user.email", "t@t")
        self._git(root, "config", "user.name", "t")

    def test_단계가_CHECKS_밖이다(self) -> None:
        """🔴 pytest 는 스크립트가 아니라 CHECKS 루프에 넣을 수 없다."""
        self.assertNotIn(A.TEST_STEP, {label for label, _, _ in A.CHECKS})

    def test_코드가_바뀌면_잡는다(self) -> None:
        with TempRepo() as r:
            self._repo(r.root)
            (r.root / "scripts").mkdir()
            (r.root / "scripts" / "x.py").write_bytes(b"x = 1\n")
            self.assertEqual(A.code_changed(r.root), ["scripts/x.py"])

    def test_문서만_바뀌면_비어_있다(self) -> None:
        with TempRepo() as r:
            self._repo(r.root)
            (r.root / "documents" / "a.md").write_bytes("# 문서\n".encode("utf-8"))
            self.assertEqual(A.code_changed(r.root), [])

    def test_자리마다_확장자가_다르다(self) -> None:
        """🔴 `scripts/` 는 `.py` 가 입력이고 `skills/` 는 `.md` 가 입력이다.

        하나의 확장자 집합으로 두면 둘 중 하나가 반드시 샌다.
        """
        with TempRepo() as r:
            self._repo(r.root)
            (r.root / "scripts").mkdir()
            (r.root / "scripts" / "README.md").write_bytes(b"x\n")
            self.assertEqual(A.code_changed(r.root), [], "scripts/ 의 .md 를 셌다")

    def test_skill_신설을_잡는다(self) -> None:
        """🔴 본 시험 — 2026-08-29 오전 사고가 이 갈래다.

        skill 을 새로 만들면 `test_integration` 의 배포 매트릭스가 어긋난다.
        `skills/` 가 빠져 있으면 그 커밋에서 13단계가 조용하다.
        """
        with TempRepo() as r:
            self._repo(r.root)
            (r.root / "skills" / "doc-x").mkdir(parents=True)
            (r.root / "skills" / "doc-x" / "SKILL.md").write_bytes(b"# x\n")
            self.assertEqual(A.code_changed(r.root), ["skills/doc-x/SKILL.md"])

    def test_skill_안_스크립트를_잡는다(self) -> None:
        """🔴 본 시험 — `Q-462`. skill 안 `.py` · `.yaml` 만 고쳐도 13단계가 돈다.

        배포 해시 시험이 skill 폴더 안 파일을 다 읽는다 — 빠지면 배포를 빠뜨린 커밋이 조용하다.
        """
        with TempRepo() as r:
            self._repo(r.root)
            d = r.root / "skills" / "doc-x"
            (d / "scripts").mkdir(parents=True)
            (d / "templates").mkdir()
            (d / "scripts" / "x.py").write_bytes(b"x = 1\n")
            (d / "templates" / "t.yaml").write_bytes(b"a: 1\n")
            self.assertEqual(sorted(A.code_changed(r.root)),
                             ["skills/doc-x/scripts/x.py", "skills/doc-x/templates/t.yaml"])

    def test_skills_바로_아래_생성물은_안_잡는다(self) -> None:
        """짝 — `skills/.doc_warnings.json` 은 경고 기준선이다. 잡으면 문서 작업마다 회귀가 돈다."""
        with TempRepo() as r:
            self._repo(r.root)
            (r.root / "skills").mkdir()
            (r.root / "skills" / ".doc_warnings.json").write_bytes(b"{}\n")
            self.assertEqual(A.code_changed(r.root), [])

    def test_매트릭스_자신도_잡는다(self) -> None:
        """대조군 — `manifest.yaml` 은 폴더가 아니라 «파일» 이다."""
        with TempRepo() as r:
            self._repo(r.root)
            (r.root / "manifest.yaml").write_bytes(b"version: 1\n")
            self.assertEqual(A.code_changed(r.root), ["manifest.yaml"])

    def test_git_이_아니면_돈다(self) -> None:
        """🔴 실패는 «돈다» 쪽으로 기운다 — 안 도는 쪽으로 깨지면 침묵이 된다(SR-27)."""
        with TempRepo() as r:
            self.assertTrue(A.code_changed(r.root), "git 이 아닌데 조용히 건너뛴다")

    def test_커밋하면_사라진다(self) -> None:
        """미커밋만 본다 — 1단계(변경 계약)와 «같은 축» 이다."""
        with TempRepo() as r:
            self._repo(r.root)
            (r.root / "scripts").mkdir()
            (r.root / "scripts" / "x.py").write_bytes(b"x = 1\n")
            self._git(r.root, "add", "-A")
            self._git(r.root, "commit", "-qm", "x")
            self.assertEqual(A.code_changed(r.root), [])


class TestSubtreeAxis(unittest.TestCase):
    """8단계 — 흡수된 하위 저장소가 «없으면» 건너뛴다 (2026-08-15).

    🔴 침묵 쪽이 판정선이다. 루트가 하나뿐인 저장소에서 8이 돌면
       3단계와 **같은 것을 두 번** 보게 되어 보고가 두 배가 된다.
    🔴 그러면서 3단계는 **여전히 돌아야** 한다 — 6단계가 2026-08-13 에 겪은
       「열쇠를 잘못 잡아 3까지 함께 건너뛴」 실패를 되풀이하지 않는다.
    """

    def _run(self, root: Path) -> str:
        p = subprocess.run([sys.executable, str(REPO / "scripts" / "check_all.py"),
                            "--root", str(root)], capture_output=True, text=True)
        return p.stdout

    def test_key_is_an_existing_step_label(self):
        labels = {label for label, _, _ in A.CHECKS}
        self.assertTrue(A.SUBTREE_STEPS <= labels,
                        f"단계 이름이 아닌 열쇠: {A.SUBTREE_STEPS - labels}")

    def test_skipped_without_subtree(self):
        with TempRepo() as r:
            r.doc("documents/x.md", "# 제목\n\n본문이다.\n")
            out = self._run(r.root)
            self.assertRegex(out, _skipped_row("check_all.step_multi_root"))
            self.assertNotRegex(out, _skipped_row("check_all.step_format"))

    def test_has_subtree_is_false_on_plain_repo(self):
        """🔴 판정 함수 자체를 굳힌다 — 트레일러가 없으면 False 다."""
        with TempRepo() as r:
            self.assertFalse(A.has_subtree(r.root))

    def test_step_3_keeps_the_baseline(self):
        """🔴 8 을 더하면서 3 의 «기준선 대조» 를 잃지 않았다.

        `--all-roots` 는 루트마다 기준선이 갈려 check_docs 가 대조를 끈다.
        그래서 3 을 그것으로 «바꾸지» 않았다 — 이 시험이 그 결정을 고정한다.
        """
        step3 = next(o for label, _, o in A.CHECKS if label.startswith("3)"))
        self.assertNotIn("--all-roots", step3,
                         "3단계가 --all-roots 로 바뀌면 「경고가 늘었나」를 통째로 잃는다")


if __name__ == "__main__":
    unittest.main()
