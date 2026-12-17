# -*- coding: utf-8 -*-
"""표면 검사기 — 층·문서·절 판정과 증분·대조 (2026-08-25).

🔴 이 시험이 지키는 것 넷.

  층 판정   — «경로» 가 정한다. `type` 은 문서 종류이지 층이 아니다(SDD §3.11.1).
              실측(2026-08-19 스냅샷): `documents/SDD/` 20개 중 `type: sdd` 는 5개뿐이고 13개가 `rule_file`.
              `type` 으로 걸렀으면 감시 층 설계가 통째로 대상 밖이 된다.

  절 좌표   — 폴더가 된 문서의 조각은 머리글 「이 파일」 행이 절 좌표를 준다.
              판정 단위는 «바뀐 파일» 이다 — 진입점으로 올라가지 않는다(`Q-304`).
              그 불변식은 `test_surface_log_judged.py` 가 `run_one` 을 거쳐 잰다.

  증분      — 숨은 번호만 바뀐 줄은 다시 묻지 않는다. 닻을 심으면 전 파일이 «바뀐» 것이 된다.

  대조      — 후보 밖은 «표시» 이지 기각이 아니다(ADR-0021 §2.1).
              기각하면 정규식이 못 본 것이 전부 탈락해 부른 이유가 사라진다.
"""

from __future__ import annotations

import sys
import unittest
from pathlib import Path

import helpers  # noqa: F401 — `scripts/` 를 sys.path 에 넣는다
sys.path.insert(0, str(Path(__file__).resolve().parent))
import message_assert as MA  # noqa: E402

from check_surface import (chain_docs, item_digest, keep_answer, keep_failure, mark_seen,
                           new_lines, resolve_layer, run_external,
                           run_one, section_coord, verify)
from gen_surface_prompt import rules_root, skill_file

ROOT = Path(__file__).resolve().parent.parent


class TestPromptGoesThroughStdin(unittest.TestCase):
    """🔴 프롬프트를 «인자» 가 아니라 stdin 으로 준다 (Phase 23 · 2026-09-01).

    본문을 실으면서 인자로는 못 넘긴다 — Windows 명령줄 한계가 32,767자인데
    실측에서 프롬프트가 **42,599바이트** 였다. stdin 으로 그 크기가 통과하는 것을
    확인했다(줄 수 651 을 정확히 답했다).
    """

    def test_no_print_argument(self):
        import subprocess
        from unittest import mock
        seen = {}

        def fake(cmd, **kw):
            seen["cmd"], seen["input"] = cmd, kw.get("input")
            return subprocess.CompletedProcess(cmd, 0, "ok", "")

        with mock.patch("check_surface.subprocess.run", side_effect=fake):
            ok, out = run_external(["agy"], "PROMPT", 10)
        self.assertTrue(ok)
        self.assertEqual(seen["cmd"], ["agy"])          # 인자가 붙지 않는다
        self.assertEqual(seen["input"], "PROMPT")       # stdin 으로 간다
        self.assertFalse(any("--print" in c for c in seen["cmd"]))


class TestFailureIsLogged(unittest.TestCase):
    """🔴 «돌지 못한» 회차를 남긴다 ([SR-45] · Phase 23 · 2026-09-01).

    `keep_answer` 는 «지적 1 이상» 일 때만 남기는데 실패 회차는 지적이 «없어서»
    그 조건에 영영 안 걸린다. 실측(2026-09-01): 전수 8건에서 **실호출 4 중 2가 실패**
    했는데 로그는 **134줄 그대로**였다 — 실패율 50% 가 어디에도 안 남았다.
    """

    def test_failure_row_is_written(self):
        import json
        import tempfile
        with tempfile.TemporaryDirectory() as d:
            f = Path(d) / "log.jsonl"
            keep_failure(str(f), "documents/OCD/000_OCD_ai_agent_skills.md", "documents/OCD/000_OCD_ai_agent_skills.md",
                         "read_file 권한이 거부됐다", 3421, 32)
            rows = [json.loads(l) for l in f.read_text(encoding="utf-8").splitlines() if l.strip()]
        self.assertEqual(len(rows), 1)
        self.assertIn("failure", rows[0])
        self.assertNotIn("verdict", rows[0])   # 성공 행과 «키로» 갈린다
        self.assertEqual(rows[0]["prompt_bytes"], 3421)
        self.assertEqual(rows[0]["fresh"], 32)

    def test_no_path_is_silent(self):
        """🔴 남기지 못해도 막지 않는다 ([SR-27])."""
        keep_failure(None, "a", "a", "x", 0, 0)


class TestLogNamesItsRepo(unittest.TestCase):
    """🔴 로그 행이 «어느 저장소» 인지 밝힌다 (`Q-173` · 2026-09-01).

    로그 자리가 작업공간이라 저장소 둘의 회차가 한 파일에 섞이는데 `source` 는
    저장소 «상대» 경로다. 실물: 두 저장소가 `documents/SDD/000_SDD_ai_agent_skills.md` 를 같은 경로로
    갖고 있어 항목 집계에서 어느 쪽인지 못 갈랐다.
    """

    REL = "documents/SDD/000_SDD_ai_agent_skills.md"

    def _rows(self, f):
        import json
        return [json.loads(l) for l in f.read_text(encoding="utf-8").splitlines() if l.strip()]

    def test_failure_row_names_the_repo(self):
        import tempfile
        with tempfile.TemporaryDirectory() as d:
            f = Path(d) / "log.jsonl"
            keep_failure(str(f), self.REL, self.REL, "까닭", 10, 2, "md_to_video")
            self.assertEqual(self._rows(f)[0]["repo"], "md_to_video")

    def test_answer_row_names_the_repo(self):
        import tempfile
        with tempfile.TemporaryDirectory() as d:
            f = Path(d) / "log.jsonl"
            ans = "\n".join(["ITEM C1", "JUDGE Yes", "LINES L1", "WHY x"])
            keep_answer(str(f), self.REL, self.REL,
                        [("C1", "통과", "Yes")], ans, "본문", "ai_agent_skills")
            self.assertEqual(self._rows(f)[0]["repo"], "ai_agent_skills")

    def test_omitting_repo_keeps_the_old_shape(self):
        """🔴 되돌릴 길을 막지 않는다 — 안 주면 빈 값이다(옛 행과 같다)."""
        import tempfile
        with tempfile.TemporaryDirectory() as d:
            f = Path(d) / "log.jsonl"
            keep_failure(str(f), self.REL, self.REL, "까닭", 0, 0)
            self.assertEqual(self._rows(f)[0]["repo"], "")


class TestResolve(unittest.TestCase):
    def test_layer_from_path(self):
        self.assertEqual(resolve_layer("documents/OCD/000_OCD_ai_agent_skills.md"), "OCD")
        self.assertEqual(resolve_layer("documents/SyRS/000_SyRS_ai_agent_skills.md"), "SyRS")
        self.assertEqual(resolve_layer("documents/SDD/rule_monitoring/02_overview.md"), "SDD")

    def test_mrs_is_a_layer_and_tests_are_not(self):
        """표면 검토 대상은 넷이다 — `MRS` 는 받고 시험 문서는 받지 않는다 (체계 v8.264)."""
        self.assertEqual(resolve_layer("documents/MRS/000_MRS_triangle_game.md"), "MRS")
        self.assertIsNone(resolve_layer("documents/Integration_Test/Integration_Test.md"))

    def test_non_chain_is_none(self):
        """사슬이 아닌 것은 건너뛴다 — 체계 규칙서도 사슬이 아니다."""
        self.assertIsNone(resolve_layer("documents/Works/x/work_task.md"))
        self.assertIsNone(resolve_layer("documents/documentation_system/04_format.md"))
        self.assertIsNone(resolve_layer("scripts/check_docs.py"))

    def test_secret_grade_is_never_sent(self):
        """🔴 비밀 등급 폴더는 사슬 꼴로 놓여도 밖 모델에 보내지 않는다 ([SDD_RM §23]<!--r988001389307-->)."""
        self.assertIsNone(resolve_layer("documents/secret/level_2/SDD/x.md"))
        self.assertIsNone(resolve_layer("documents/secret/level_1/OCD/000_OCD_x.md"))

    def test_type_excludes_inside_chain_folder(self):
        """🔴 사슬 폴더 «안» 이라도 변경이력·용어집은 사슬 문서가 아니다.

        층은 경로가 정하고 `type` 이 제외를 정한다(SDD §3.11.1).
        변경이력의 날짜는 «그때의 사실» 이라 시점 서술로 물으면 전량 오탐이다.
        """
        self.assertIsNone(resolve_layer("documents/SyRS/CHANGELOG.md", ROOT))
        self.assertEqual(resolve_layer("documents/SyRS/000_SyRS_ai_agent_skills.md", ROOT), "SyRS")

    def test_chain_docs_excludes_changelog(self):
        docs = chain_docs(ROOT)
        self.assertTrue(docs)
        self.assertFalse([d for d in docs if d.endswith("CHANGELOG.md")])

    def test_section_coordinate(self):
        rel = "documents/SDD/020_SDD_rule_monitoring/020_overview.md"
        self.assertEqual(section_coord(ROOT, rel), "SDD §2")


class TestIncremental(unittest.TestCase):
    def setUp(self):
        self.rel = "documents/OCD/000_OCD_ai_agent_skills.md"
        self.digest = item_digest(ROOT, "OCD")

    def test_everything_new_when_state_empty(self):
        self.assertTrue(new_lines(ROOT, self.rel, {}))

    def test_nothing_new_after_marking(self):
        state: dict = {}
        mark_seen(ROOT, self.rel, state, self.digest)
        self.assertEqual(new_lines(ROOT, self.rel, state, self.digest), [])

    def test_rule_change_makes_everything_new(self):
        """🔴 항목이 늘면 안 바뀐 문서도 다시 봐야 한다.

        `Stop` 은 «문서가 바뀔 때» 도는데, 규칙이 늘면 문서는 그대로다.
        지문이 없으면 기존 문서 전부가 그 항목으로 «미검토» 인 채 남는다.
        """
        state: dict = {}
        mark_seen(ROOT, self.rel, state, self.digest)
        self.assertTrue(new_lines(ROOT, self.rel, state, "다른-지문"))

    def test_old_state_format_is_accepted(self):
        """옛 형태(줄 목록)는 지문이 없으니 전부 새것이 된다."""
        state = {self.rel: ["deadbeef"]}
        self.assertTrue(new_lines(ROOT, self.rel, state, self.digest))

    def test_tag_only_change_is_not_new(self):
        """숨은 번호만 붙은 줄은 «내용» 이 그대로다 — 다시 묻지 않는다."""
        from check_surface import _key
        plain = "**전제**: 문서 체계가 이미 적용돼 있다."
        tagged = plain + "<!--r123456789012-->"
        self.assertEqual(_key(plain), _key(tagged))


class TestVerify(unittest.TestCase):
    # 🔴 «C1 후보가 있는» 실물 `OCD` 문서를 표본으로 쓴다 (2026-11-17 · `OCD` 나누기 · [DD-RM-87]<!--r448901216770-->).
    #    나눈 뒤 진입 파일에는 하위층 ID 를 든 줄이 없어 `C1` 이 비었다 — 그 줄은 조각으로 갔다.
    REL = "documents/OCD/000_OCD_ai_agent_skills/040_many_repos.md"

    def test_invented_line_is_error(self):
        ans = "ITEM C1\nJUDGE Yes\nLINES L99999\nWHY x"
        r = verify(ROOT, self.REL, "OCD", ["C1"], ans)
        self.assertEqual(r[0][1], "오류")

    def test_missing_answer_is_error(self):
        r = verify(ROOT, self.REL, "OCD", ["C1"], "")
        self.assertEqual(r[0][1], "오류")

    def test_yes_without_lines_is_error(self):
        ans = "ITEM C1\nJUDGE Yes\nLINES -\nWHY x"
        r = verify(ROOT, self.REL, "OCD", ["C1"], ans)
        self.assertEqual(r[0][1], "오류")

    def test_off_candidate_is_flag_not_reject(self):
        """🔴 후보 밖은 «표시» 다 — 버리면 부른 이유가 사라진다."""
        from surface_candidates import candidates, live_lines
        from check_surface import _norm
        text = (ROOT / self.REL).read_text(encoding="utf-8")
        cand = set(candidates(text, "OCD")["C1"])
        # 🔴 «물을 수 있는» 줄에서 고른다 (2026-08-26) — 종전에는 `live_lines` 전부에서
        #    골라 **빈 줄**이 뽑혔다. 좌표 실재가 집합 판정으로 조여지자 그 표본이
        #    「오류」로 떨어졌다. 이 시험이 지키는 것은 «후보 밖은 표시다» 이지
        #    «빈 줄도 받는다» 가 아니다 — 표본만 고친다.
        inside = {n for n, l in live_lines(text) if _norm(l)}
        off = next(n for n in sorted(inside) if n not in cand)
        ans = f"ITEM C1\nJUDGE Yes\nLINES L{off}\nWHY x"
        r = verify(ROOT, self.REL, "OCD", ["C1"], ans)
        self.assertEqual(r[0][1], "표시")

    def test_good_answer_passes(self):
        from surface_candidates import candidates
        text = (ROOT / self.REL).read_text(encoding="utf-8")
        good = candidates(text, "OCD")["C1"][0]
        ans = f"ITEM C1\nJUDGE Yes\nLINES L{good}\nWHY x"
        r = verify(ROOT, self.REL, "OCD", ["C1"], ans)
        self.assertEqual(r[0][1], "통과")


class TestExternal(unittest.TestCase):
    """🔴 «빈 출력» 은 성공이 아니다 (2026-08-25 실측).

    검토자가 `exit 0` 인데 아무 말도 안 하는 경우가 실제로 있었다 —
    저장소 읽기 권한이 없어 도구가 막혔고, 그 사실이 stderr 에만 있었다.
    성공으로 넘기면 항목마다 「답이 없다」로 흩어져 **원인이 사라진다**.
    """

    def test_empty_output_is_failure(self):
        ok, why = run_external([sys.executable, "-c", "pass"], "x", 30)
        self.assertFalse(ok)
        self.assertIn("아무것도 답하지 않았다", why)

    def test_nonzero_exit_is_failure(self):
        ok, why = run_external([sys.executable, "-c", "raise SystemExit(3)"], "x", 30)
        self.assertFalse(ok)
        self.assertIn("실패했다", why)

    def test_missing_binary_is_failure(self):
        ok, why = run_external(["definitely-not-a-real-binary-xyz"], "x", 30)
        self.assertFalse(ok)
        self.assertIn("부르지 못했다", why)


class TestPortableRules(unittest.TestCase):
    """🔴 판정 «규칙» 은 검사 «대상» 저장소에 없어도 된다 (Phase 20 · 2026-09-01).

    종전에는 `<대상>/skills/doc-*/SKILL.md` 를 읽어, `skills/` 가 없는 저장소에서
    **`FileNotFoundError` 로 죽었다**(`md_to_video` 예정 `Q-20`).
    막지 않는 장치가 예외를 내면 그 자리에서 작업이 선다([SR-27]).
    """

    CHAIN = "documents/SDD/000_SDD_ai_agent_skills.md"
    BODY = ("---\ntype: sdd\nupdated: 2026-09-01\nstatus: draft\n---\n"
            "\n# 설계\n\n지금 하나.\n")

    def _repo(self, d: str) -> Path:
        """`skills/` 가 «없는» 저장소 — 남의 저장소를 흉내 낸다."""
        root = Path(d)
        (root / "documents" / "SDD").mkdir(parents=True)
        (root / self.CHAIN).write_text(self.BODY, encoding="utf-8")
        return root

    def test_rules_come_from_engine(self):
        """규칙 자리는 «엔진 위치» 에서 유도된다 — 이 저장소가 그것이다."""
        self.assertEqual(rules_root(), ROOT)
        for layer in ("OCD", "SyRS", "SDD"):
            self.assertTrue(skill_file(ROOT, layer).is_file(), layer)

    def test_runs_where_target_has_no_skills(self):
        import io, tempfile
        from contextlib import redirect_stdout
        with tempfile.TemporaryDirectory() as d:
            root = self._repo(d)
            self.assertFalse((root / "skills").exists())
            buf = io.StringIO()
            with redirect_stdout(buf):
                rc = run_one(root, self.CHAIN, None, 30, True)
            self.assertEqual(rc, 0)
            self.assertIn("ITEM", buf.getvalue())      # 프롬프트가 나왔다

    def test_missing_rules_skip_loudly(self):
        """🔴 규칙이 없는 것은 «통과» 가 아니다 — 그 사실을 남긴다([SR-45])."""
        import io, tempfile
        from contextlib import redirect_stdout
        with tempfile.TemporaryDirectory() as d:
            root = self._repo(d)
            buf = io.StringIO()
            with redirect_stdout(buf):
                rc = run_one(root, self.CHAIN, None, 30, False, rules=root)
            self.assertEqual(rc, 0)                    # 막지 않는다([SR-27])
            self.assertTrue(MA.has_parts(buf.getvalue(), "check_surface.no_rules"), buf.getvalue())

    def test_요약이_지적보다_먼저_나온다(self):
        """`Q-210` — 지적의 절 좌표는 «깨운 파일» 기준이라 그 이름이 먼저 와야 한다."""
        import io, tempfile
        from contextlib import redirect_stdout
        from unittest import mock
        import check_surface as S
        answer = "ITEM C1 JUDGE Yes LINES L8"
        with tempfile.TemporaryDirectory() as d:
            root = self._repo(d)
            buf = io.StringIO()
            with mock.patch.object(S, "run_external",
                                   lambda *a, **k: (True, answer)):
                with redirect_stdout(buf):
                    S.run_one(root, self.CHAIN, "echo", 30, False)
            out = [l for l in buf.getvalue().splitlines() if l.strip()]
            self.assertTrue(out, buf.getvalue())
            # 🔴 첫 줄이 «어느 파일인가» 여야 한다
            self.assertIn("[check_surface:round doc=", out[0], out)
            self.assertTrue(MA.has_parts(out[0], "check_surface.round"), out)
            self.assertIn(self.CHAIN, out[0])
            # 지적은 그 «뒤» 에 온다 — 있으면
            for l in out[1:]:
                self.assertNotIn("[check_surface:round", l, out)

    def _once(self, ret: tuple[bool, str]) -> list[str]:
        import io, tempfile
        from contextlib import redirect_stdout
        from unittest import mock
        import check_surface as S
        with tempfile.TemporaryDirectory() as d:
            root = self._repo(d)
            buf = io.StringIO()
            with mock.patch.object(S, "run_external", lambda *a, **k: ret), \
                    mock.patch.object(S, "reviewing_now", lambda r: False), \
                    mock.patch.object(S, "quota_until", lambda c: 0), \
                    redirect_stdout(buf):
                S.run_one(root, self.CHAIN, "echo", 30, False)
        return [l for l in buf.getvalue().splitlines() if l.strip()]

    def test_물음_내용을_요약_줄_아래_한_줄로(self):
        """Q-492 — «물음 2» 만으로는 무엇을 물었는지 모른다. 물음 머리 구절을 한 줄로 찍는다."""
        out = self._once((True, "ITEM C1 JUDGE No LINES -\nITEM C2 JUDGE No LINES -"))
        self.assertRegex(out[0], r"\[check_surface:round doc=\S+ asked=\d+ findings=\d+\]")
        self.assertTrue(MA.has_parts(out[0], "check_surface.round"), out)
        self.assertTrue(out[1].startswith(MA.rendered("check_surface.asked", heads="C1 ")), out)
        self.assertIn(" · C2 ", out[1])
        self.assertNotIn("(줄 범위)", out[1], "머리 구절만 — 물음 줄의 꼴 표지는 싣지 않는다")
        self.assertNotRegex(out[1], r"지적 [1-9]", "hook 의 지적 판독(`FINDING`)에 걸리면 안 된다")

    def test_기록에도_물음_머리_구절(self):
        """Q-492 물음 가) — 지적 0 행은 답 글을 싣지 않으니 기록만으로 무엇을 물었는지 알게 한다."""
        import io, json, tempfile
        from contextlib import redirect_stdout
        from unittest import mock
        import check_surface as S
        with tempfile.TemporaryDirectory() as d:
            root = self._repo(d)
            log = Path(d) / "log.jsonl"
            with mock.patch.object(S, "run_external",
                                   lambda *a, **k: (True, "ITEM C1 JUDGE No LINES -\nITEM C2 JUDGE No LINES -")), \
                    mock.patch.object(S, "reviewing_now", lambda r: False), \
                    mock.patch.object(S, "quota_until", lambda c: 0), \
                    redirect_stdout(io.StringIO()):
                S.run_one(root, self.CHAIN, "echo", 30, False, log=str(log))
            row = json.loads(log.read_text(encoding="utf-8").splitlines()[-1])
        self.assertEqual(row["answer"], "", "지적 0 행은 답 글을 싣지 않는다 — 그래서 머리 구절이 필요하다")
        asks = {v["item"]: v.get("ask", "") for v in row["verdict"]}
        self.assertEqual(set(asks), {"C1", "C2"})
        self.assertTrue(all(asks.values()), asks)
        self.assertNotIn("(줄 범위)", " ".join(asks.values()))

    def test_시간_초과는_검토_없음을_밝힌다(self):
        """Q-486 — 끊긴 회차가 «지적 0» 으로 읽히지 않게 «검토 없음» 과 직접 회차 명령을 붙인다."""
        out = self._once((False, "시간 초과 — 30초에 끊었다"))
        text = "\n".join(out)
        self.assertTrue(MA.has_parts(text, "check_surface.rerun_hint"), text)
        self.assertIn("check_surface.py", text)
        self.assertIn(f"--file {self.CHAIN}", text)
        self.assertIn("--timeout", text)
        self.assertNotIn("[check_surface:round", text, "요약 줄을 찍지 않는다 — 검토가 돌지 않았다")
        self.assertFalse(MA.has_parts(text, "check_surface.round"), text)

    def test_다른_실패는_시간_초과_안내를_안_붙인다(self):
        """대조군 — 검토자 실패에는 다시 돌리라는 «시간» 안내를 붙이지 않는다."""
        out = self._once((False, "검토자가 실패했다 — exit 1"))
        self.assertNotIn("--timeout", "\n".join(out))



class TestFullRound(unittest.TestCase):
    """`--full` — 본 줄 기억을 무시하고 문서 전체를 묻는다 (Q-600 · [DD-RM-18] «본 줄 기억을 무시하고 …» · 2026-12-12).

    🔴 `--all` 은 문서를 다 넘겨도 문서마다 «안 본 줄» 만 묻는다 — 처음 정리의 기준선이 서지 않는다.
    🔴 상태는 평소처럼 쓴다 — 정리 뒤의 주기 검토가 «지난 검토 뒤 바뀐 줄» 을 세려면 정리가 본 줄이 기억돼야 한다.
    """

    CHAIN = "documents/SDD/000_SDD_ai_agent_skills.md"
    BODY = ("---\ntype: sdd\nupdated: 2026-12-12\nstatus: draft\n---\n"
            "\n# 설계\n\n지금 하나.\n둘째 줄.\n")

    def _round(self, full: bool):
        import io, json, tempfile
        from contextlib import redirect_stdout
        from unittest import mock
        import check_surface as S
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            (root / "documents" / "SDD").mkdir(parents=True)
            (root / self.CHAIN).write_text(self.BODY, encoding="utf-8")
            state: dict = {}
            S.mark_seen(root, self.CHAIN, state, S.item_digest(S.rules_root(), "SDD"))
            S.save_state(root, state)
            log = root / "log.jsonl"
            asked = []
            with mock.patch.object(S, "run_external",
                                   lambda *a, **k: asked.append(1) or (True, "ITEM C1 JUDGE No LINES -")), \
                    mock.patch.object(S, "reviewing_now", lambda r: False), \
                    mock.patch.object(S, "quota_until", lambda c: 0), \
                    mock.patch.object(S, "_FULL", full), \
                    redirect_stdout(io.StringIO()):
                S.run_one(root, self.CHAIN, "echo", 30, False, log=str(log))
            rows = [json.loads(x) for x in log.read_text(encoding="utf-8").splitlines()] if log.exists() else []
            after = S.load_state(root)
        return asked, rows, after

    def test_incremental_asks_nothing_when_all_seen(self):
        asked, rows, _ = self._round(False)
        self.assertEqual(asked, [], "본 줄만 있는 문서를 평소 회차가 물었다")

    def test_full_asks_whole_document(self):
        asked, rows, after = self._round(True)
        self.assertEqual(asked, [1], "`--full` 이 본 줄 기억을 따랐다")
        self.assertEqual([r.get("mode") for r in rows], ["full"])
        self.assertIn(self.CHAIN, after, "`--full` 회차가 상태를 쓰지 않았다")

    def test_fan_out_passes_full(self):
        """흩은 형제도 `--full` 을 받는다 — 빠뜨리면 여러 문서 회차만 증분이 된다."""
        import subprocess, types
        from unittest import mock
        import check_surface as S
        seen = []
        a = types.SimpleNamespace(timeout=30, cmd=None, rules_root=None, log_file_arg=None, via="direct",
                                  held=[], budget=None, jobs=2, log=None, reentry=False, full=True)

        def fake(cmd, timeout):
            seen.append(cmd)
            return subprocess.CompletedProcess(cmd, 0, "", "")
        with mock.patch.object(S, "run_tree", fake), mock.patch.object(S, "reviewing_now", lambda r: False), \
                mock.patch("sys.stdout"):
            S.fan_out(Path("."), ["documents/SDD/a.md", "documents/SDD/b.md"], a)
        self.assertTrue(seen and all("--full" in c for c in seen), seen)


if __name__ == "__main__":
    unittest.main()


# ── Q-604 · 검토자 몫 알림 ([DD-RM-51]<!--r518019415053--> 3 · 4 · 6) ─────────────
# 🔴 실제 검토자 · 실제 사용량 명령을 부르지 않는다 — 가짜 명령과 가짜 검토자 결과로만 잰다.
import json as _json            # noqa: E402
import tempfile as _tempfile    # noqa: E402
import textwrap as _textwrap    # noqa: E402
import time as _time            # noqa: E402
from unittest import mock as _mock   # noqa: E402

import check_surface as S       # noqa: E402

USAGE_OUT = ("Gemini Models\tWeekly Limit Remaining\t{weekly}%\t2026-12-16T23:03:08Z\n"
             "Gemini Models\tFive Hour Limit Remaining\t{five}%\t2026-12-12T15:52:22Z\n"
             "Claude and GPT models\tWeekly Limit Remaining\t100%\n"
             "Claude and GPT models\tFive Hour Limit Remaining\t100%\n")


class _QuotaBase(unittest.TestCase):
    """쉼 표지 자리를 임시 폴더로 돌린다 — 실제 기계의 표지를 건드리지 않는다."""

    def setUp(self):
        self._tmp = _tempfile.TemporaryDirectory()
        self.tmp = Path(self._tmp.name)
        self._p = _mock.patch.object(S, "GUARD_DIR", self.tmp / "guard")
        self._p.start()
        S._QUOTA_HITS.clear()

    def tearDown(self):
        self._p.stop()
        S._QUOTA_HITS.clear()
        self._tmp.cleanup()

    def usage_cmd(self, weekly: int, five: int, code: int = 0) -> str:
        p = self.tmp / "fake_usage.py"
        p.write_text(_textwrap.dedent(f"""
            import sys
            sys.stdout.write({USAGE_OUT.format(weekly=weekly, five=five)!r})
            sys.exit({code})
        """), encoding="utf-8")
        return f"{sys.executable} {p}"

    @staticmethod
    def hit(reset=None) -> "S.QuotaHit":
        h = S.QuotaHit("몫 소진 — 검토자가 거절했다")
        h.raw, h.reset = "... RESOURCE_EXHAUSTED (code 429) ...", reset
        return h


class TestUsageParse(_QuotaBase):
    def test_reads_only_the_group(self):
        rows = S.parse_usage(USAGE_OUT.format(weekly=73, five=92), "Gemini Models")
        self.assertEqual([(k, p) for k, p, _ in rows],
                         [("Weekly Limit Remaining", 73.0), ("Five Hour Limit Remaining", 92.0)])
        self.assertIsNotNone(rows[0][2])

    def test_hundred_percent_has_no_reset(self):
        rows = S.parse_usage(USAGE_OUT.format(weekly=1, five=1), "Claude and GPT models")
        self.assertEqual([ts for _k, _p, ts in rows], [None, None])

    def test_spaces_instead_of_tabs(self):
        text = USAGE_OUT.format(weekly=5, five=0).replace("\t", "   ")
        self.assertEqual(len(S.parse_usage(text, "Gemini Models")), 2)

    def test_usage_text_has_no_spaces(self):
        rows = S.parse_usage(USAGE_OUT.format(weekly=73, five=92), "Gemini Models")
        self.assertEqual(S.usage_text(rows), "Weekly=73%,FiveHour=92%")


class TestClassify(_QuotaBase):
    def test_left_above_threshold_is_transient(self):
        v, rest, usage = S.classify_quota(self.usage_cmd(73, 92), "Gemini Models", self.hit())
        self.assertEqual((v, rest), ("transient", 0))
        self.assertIn("Weekly=73%", usage)

    def test_zero_left_is_exhausted_until_the_later_reset(self):
        # 실제 지금 시각을 쓰지 않는다 — 늦은 초기화보다 한 시간 앞에 고정한다(Q-626)
        later = S._parse_ts("2026-12-16T23:03:08Z")
        now = later - 3600
        v, rest, _ = S.classify_quota(self.usage_cmd(0, 0), "Gemini Models", self.hit(), now=now)
        self.assertEqual(v, "exhausted")
        self.assertEqual(rest, 3600)

    def test_no_config_cannot_tell_and_keeps_the_old_path(self):
        """🔴 설정이 없으면 종전 길 — «Resets in», 없으면 기본 쉼 시간(설정 전 장치의 동작이 안 바뀐다)."""
        self.assertEqual(S.classify_quota(None, None, self.hit(reset=600)), ("unknown", 600, ""))
        self.assertEqual(S.classify_quota(None, None, self.hit()), ("unknown", S.QUOTA_DEFAULT, ""))

    def test_failing_or_missing_group_cannot_tell(self):
        self.assertEqual(S.classify_quota(self.usage_cmd(0, 0, code=1), "Gemini Models", self.hit())[0], "unknown")
        self.assertEqual(S.classify_quota(self.usage_cmd(0, 0), "No Such Group", self.hit())[0], "unknown")
        self.assertEqual(S.classify_quota("definitely-not-a-real-binary-xyz", "G", self.hit())[0], "unknown")


class TestBackoff(_QuotaBase):
    """일시 거절은 물러섰다 다시 부르고, 다 쓰면 짧은 쉼 표지 — 물러서는 동안은 표지를 두지 않는다."""

    def _call(self, answers, judged, timeout=10_000):
        calls, slept, marks_seen = [], [], []

        def fake_ext(cmd, prompt, left, cwd=None, log_arg=None):
            calls.append(left)
            marks_seen.append(S.quota_until("fake"))
            return answers[len(calls) - 1]

        with _mock.patch.object(S, "run_external", fake_ext), \
             _mock.patch.object(S, "classify_quota", return_value=judged) as cl, \
             _mock.patch.object(S, "reviewing_now", return_value=False), \
             _mock.patch("builtins.print"):
            got = S.call_reviewer(self.tmp, "fake", "p", timeout, "--log-file", "u", "g",
                                  sleep=slept.append)
        return got, calls, slept, marks_seen, cl.call_count

    def test_transient_then_success(self):
        (ok, out, quota), calls, slept, marks, judged = self._call(
            [(False, self.hit()), (True, "answer")], ("transient", 0, "Weekly=73%"))
        self.assertTrue(ok)
        self.assertIsNone(quota)
        self.assertEqual(slept, [S.BACKOFF[0]])
        self.assertEqual(marks, [None, None], "물러서는 동안 쉼 표지를 두었다 — 형제가 멈춘다")

    def test_transient_used_up_rests_briefly(self):
        answers = [(False, self.hit())] * (len(S.BACKOFF) + 1)
        (ok, _out, quota), calls, slept, _m, judged = self._call(answers, ("transient", 0, "Weekly=73%"))
        self.assertFalse(ok)
        self.assertEqual(len(calls), len(S.BACKOFF) + 1)
        self.assertEqual(slept, list(S.BACKOFF))
        self.assertEqual(judged, 1, "판별을 회차에서 한 번만 불러야 한다")
        verdict, until, usage, tries, raw = quota
        self.assertEqual((verdict, tries), ("transient", len(S.BACKOFF) + 1))
        self.assertAlmostEqual(until - _time.time(), S.TRANSIENT_REST, delta=5)
        self.assertIn("RESOURCE_EXHAUSTED", raw)
        self.assertEqual(S.quota_mark("fake").get("verdict"), "transient")

    def test_backoff_stays_inside_the_doc_limit(self):
        (ok, _out, quota), calls, slept, _m, _j = self._call(
            [(False, self.hit())], ("transient", 0, ""), timeout=S.BACKOFF[0] - 1)
        self.assertEqual(slept, [], "문서별 제한을 넘는 물러섬")
        self.assertEqual(quota[0], "transient")

    def test_exhausted_does_not_back_off(self):
        (ok, _out, quota), calls, slept, _m, _j = self._call([(False, self.hit())], ("exhausted", 3600, "Weekly=0%"))
        self.assertEqual((len(calls), slept), (1, []))
        self.assertEqual(S.quota_mark("fake").get("usage"), "Weekly=0%")


class TestQuotaRowAndNotice(_QuotaBase):
    def test_failure_row_carries_the_fields(self):
        log = self.tmp / "log.jsonl"
        keep_failure(str(log), "x.md", "x.md", "why", 1, 1, "r",
                     extra={"verdict": "exhausted", "usage": "Weekly=0%", "tries": 1, "raw": "429 …"})
        row = _json.loads(log.read_text(encoding="utf-8").splitlines()[0])
        self.assertEqual((row["verdict"], row["usage"], row["tries"], row["raw"]),
                         ("exhausted", "Weekly=0%", 1, "429 …"))

    def test_notice_tag_is_language_neutral(self):
        line = S.quota_notice([("transient", 0.0, ""), ("exhausted", _time.time() + 60, "Weekly=0%")])
        self.assertIn(f"{S.QUOTA_TAG} verdict=exhausted docs=2 until=", line)
        self.assertIn("usage=Weekly=0%]", line)

    def _speak(self, via, quota_mark=False):
        a = _mock.Mock(quota_mark=quota_mark, via=via, cmd="fake")
        with _mock.patch("builtins.print") as pr:
            S._speak_quota(a)
        return [c.args[0] for c in pr.call_args_list]

    def test_direct_speaks_every_round(self):
        S.mark_quota("fake", 600, verdict="unknown")
        S.note_quota("unknown", _time.time() + 600, "")
        self.assertEqual(len(self._speak("direct")), 1)
        self.assertEqual(len(self._speak("direct")), 1)

    def test_hook_speaks_once_per_rest_mark(self):
        S.mark_quota("fake", 600, verdict="exhausted")
        S.note_quota("exhausted", _time.time() + 600, "")
        self.assertEqual(len(self._speak("hook")), 1)
        self.assertEqual(self._speak("hook"), [], "같은 쉼 표지를 hook 이 다시 말했다")
        S.mark_quota("fake", 600, verdict="exhausted")      # 새 쉼 표지 — 다시 한 번
        self.assertEqual(len(self._speak("hook")), 1)

    def test_siblings_hand_marks_to_the_parent(self):
        S.note_quota("transient", 123.0, "u")
        lines = self._speak("hook", quota_mark=True)
        self.assertEqual(lines, [f"{S.QUOTA_MARK}\ttransient\t123.0\tu"])

    def test_silent_without_hits(self):
        self.assertEqual(self._speak("direct"), [])


class TestFullJobsDefault(unittest.TestCase):
    """처음 정리(`--full`)는 평소보다 적게 흩는다 — `--jobs` 가 이긴다 (Q-604 · 결정 4)."""

    def _jobs(self, *extra) -> int:
        got = {}
        argv = ["check_surface.py", "--root", str(ROOT), "--cmd", "fake", "--file", "x.md", "--no-log", *extra]
        with _mock.patch.object(sys, "argv", argv), \
             _mock.patch.object(S, "_dispatch", lambda root, a: got.setdefault("jobs", a.jobs) and 0):
            S.main()
        return got["jobs"]

    def test_defaults(self):
        self.assertLess(S.FULL_JOBS, S.SWEEP_JOBS)
        self.assertEqual(self._jobs(), S.SWEEP_JOBS)
        self.assertEqual(self._jobs("--full"), S.FULL_JOBS)
        self.assertEqual(self._jobs("--full", "--jobs", "5"), 5)
