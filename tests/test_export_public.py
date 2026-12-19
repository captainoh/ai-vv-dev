# -*- coding: utf-8 -*-
"""공개본 내보내기의 계약 — 가짜 저장소를 정리해 «무엇이 남고 무엇이 빠지나» 를 잰다.

설계: documents/SDD/010_SDD_deploy.md — [DD-TM-07]<!--r284570143940--> ·
      [SDD_deploy §14.2]<!--r142470163266--> 정리 규칙 · [SDD_deploy §14.3]<!--r308453377920--> 대응표
요구: SR-134 · SR-135 · SR-136 · SR-147 · SR-148 · SR-184
경위: documents/Implementation/deploy/public_export/feature_task/phase_01.md

🔴 Phase 1(시험 먼저)에 썼다 — 도구가 사본만 뜨는 동안에는 정리 · 대응표 시험이 실패해야 한다.
🔴 값은 가짜다 — 실제 주소 · 경로를 시험에 적지 않는다(값 자체가 개인 정보다).
"""
from __future__ import annotations

import os
import re
import shutil
import stat
import subprocess
import sys
import tempfile
import unittest
import unittest.mock
from datetime import datetime
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))

import export_public as E  # noqa: E402
sys.path.insert(0, str(Path(__file__).resolve().parent))
import message_assert as MA  # noqa: E402
from doc_scope import iter_docs  # noqa: E402

NOREPLY = "1000+tester@users.noreply.github.com"
EMAIL_A = "real.person@example.com"
EMAIL_B = "Second@Example.org"            # 대소문자가 섞인 주소 — 메일 대응도 관문도 대소문자를 무시해야 한다
REPLACE = [
    (r"[a-z]:[\\/]+users[\\/]+fakeuser", "<user>"),   # 드라이브 소문자 · 역슬래시 둘(JSON) · 슬래시
    (r"[a-z]:[\\/]+fakews", "<workspace>"),
    (r"fakeuser", "<user>"),
]
NAME = "Maintainer"
RULES = E.Rules(noreply=NOREPLY, emails=[EMAIL_A, EMAIL_B], replace=REPLACE, name=NAME)

BIZ_SENTINEL = "BIZ-SENTINEL-4471"        # «안 냄» 등급(level_2)으로 옮겨진 문서 — 이력 어디에도 남으면 안 된다
ODD_SENTINEL = "ODD-SENTINEL-5520"        # 정책 표에 없는 등급 — «안 냄» 으로 읽는다(틀리면 덜 퍼지는 쪽)
OPEN_SENTINEL = "OPEN-SENTINEL-6630"      # «내보냄» 등급 — 남아야 한다

POLICY = """---
type: secret_policy
updated: 2026-10-27
status: draft
---

# 비밀 등급 정책

숫자가 작을수록 좁게 퍼진다.

| 등급 | 자기 저장소 | 다른 저장소 | 무엇을 두나 |
|---|---|---|---|
| `level_1` | 커밋 안 함 | 안 냄 | 이 장치에만 둘 수치 |
| `level_2` | 커밋 | 안 냄 | 사업 문서 |
| `level_3` | 커밋 | 내보냄 | 공개해도 되는 참고 |
"""

GUIDE = """---
type: guide
updated: 2026-10-27
status: draft
tag: t900000000201
---

# 안내

## 경로 [경로]<!--t900000000202-->

- 메모: C:\\Users\\fakeuser\\notes.txt
- 다른 꼴: c:/users/FakeUser/x.md
- 설정: {"path": "C:\\\\Users\\\\fakeuser\\\\y"}
- 작업공간: C:\\FakeWS\\proj
- 값은 [매출](secret/level_2/Analysis/biz.md)<!--r900000000101--> 를 본다.
"""

BIZ = f"""---
type: analysis
updated: 2026-10-27
status: draft
tag: t900000000101
---

# 매출

올해 매출 {BIZ_SENTINEL}
"""


def _git(cwd: Path, *args: str, env: dict | None = None) -> str:
    return subprocess.run(["git", *args], cwd=str(cwd), check=True, capture_output=True,
                          text=True, encoding="utf-8", env=env).stdout


def _commit(repo: Path, email: str, message: str, name: str = "Tester") -> str:
    env = dict(os.environ, GIT_AUTHOR_NAME=name, GIT_AUTHOR_EMAIL=email,
               GIT_COMMITTER_NAME=name, GIT_COMMITTER_EMAIL=email,
               GIT_AUTHOR_DATE="2026-10-27T10:00:00+09:00",
               GIT_COMMITTER_DATE="2026-10-27T10:00:00+09:00")
    _git(repo, "add", "-A")
    _git(repo, "commit", "-q", "--allow-empty", "-m", message, env=env)
    return _git(repo, "rev-parse", "HEAD").strip()


def _write(repo: Path, rel: str, body: str) -> None:
    p = repo / rel
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_bytes(body.encode("utf-8"))


def make_repo(repo: Path) -> dict[str, str]:
    """가짜 작업 저장소 — 커밋 넷. 둘째 커밋이 사업 문서를 «안 냄» 등급으로 옮긴다."""
    repo.mkdir(parents=True)
    _git(repo, "init", "-q", "-b", "main")
    _git(repo, "config", "core.autocrlf", "false")
    _git(repo, "config", "commit.gpgsign", "false")
    _write(repo, "documents/guide.md", GUIDE)
    _write(repo, "documents/Analysis/biz.md", BIZ)
    _write(repo, "documents/secret/policy.md", POLICY)
    c1 = _commit(repo, EMAIL_A, "안내와 매출 분석")
    (repo / "documents/secret/level_2/Analysis").mkdir(parents=True)   # git mv 는 옮길 곳의 폴더를 만들지 않는다
    _git(repo, "mv", "documents/Analysis/biz.md", "documents/secret/level_2/Analysis/biz.md")
    _write(repo, "documents/secret/level_9/odd.md", f"# 표에 없는 등급\n\n{ODD_SENTINEL}\n")
    _write(repo, "documents/secret/level_3/open.md", f"# 내보내는 등급\n\n{OPEN_SENTINEL}\n")
    c2 = _commit(repo, EMAIL_B, "사업 문서를 level_2 로 옮긴다")
    _write(repo, "documents/guide.md", GUIDE + "- 덧붙임\n")
    # 같은 주소 · 다른 이름 — 장치 사용자명이 이름 칸에 들어간 실물 꼴(2026-10-27 연습 정리)
    c3 = _commit(repo, EMAIL_A, f"follow-up to {c1[:8]} — C:\\Users\\fakeuser 에서 확인",
                 name="fakeuser_desktop")
    _write(repo, "documents/secret/level_2/Analysis/biz.md", BIZ + "\n고친 줄\n")
    c4 = _commit(repo, EMAIL_A, "사업 문서만 고친다 — 정리하면 빈 커밋이 된다")
    return {"c1": c1, "c2": c2, "c3": c3, "c4": c4}


def anchors(root: Path) -> set[str]:
    """비밀 등급 폴더 밖 문서의 닻 번호 — frontmatter `tag:` 와 본문 `<!--t번호-->`."""
    out: set[str] = set()
    for p in iter_docs(root / "documents", "*.md"):
        text = p.read_bytes().decode("utf-8", "replace")
        out |= set(re.findall(r"<!--t(\d{12,})-->", text))
        out |= set(re.findall(r"^tag:\s*t(\d{12,})\s*$", text, re.M))
    return out


def _repo_state(repo: Path) -> tuple[str, str, str]:
    return (_git(repo, "rev-parse", "HEAD"), _git(repo, "status", "--porcelain"),
            _git(repo, "for-each-ref"))


def _rmtree(path: Path) -> None:
    def onerror(func, p, _exc):              # git 이 읽기 전용으로 둔 객체 파일
        os.chmod(p, stat.S_IWRITE)
        func(p)
    shutil.rmtree(path, onerror=onerror)


def _has_filter_repo() -> bool:
    r = subprocess.run([sys.executable, "-m", "git_filter_repo", "--version"],
                       capture_output=True, stdin=subprocess.DEVNULL)
    return r.returncode == 0


@unittest.skipUnless(_has_filter_repo(), "정리 도구(git-filter-repo)가 없다 — `pip install git-filter-repo`")
class TestExportPublic(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        cls.tmp = Path(tempfile.mkdtemp(prefix="export_public_"))
        cls.repo = cls.tmp / "work"
        cls.commits = make_repo(cls.repo)
        cls.before = _repo_state(cls.repo)
        cls.r1 = E.export_copy(cls.repo, cls.tmp / "out1", RULES)
        cls.r2 = E.export_copy(cls.repo, cls.tmp / "out2", RULES)
        cls.copy = cls.r1.copy
        cls.log_all = _git(cls.copy, "log", "--all", "-p",
                           "--format=%H%n%an <%ae>%n%cn <%ce>%n%B")

    @classmethod
    def tearDownClass(cls):
        _rmtree(cls.tmp)

    # ── 작업 저장소 (SR-147) ─────────────────────────────────────────────
    def test_work_repo_untouched(self):
        self.assertEqual(_repo_state(self.repo), self.before)
        self.assertFalse((self.repo / ".git" / "filter-repo").exists())

    # ── 결정성 — 갱신이 fast-forward 로 이어지는 바탕 ─────────────────────────
    def test_deterministic(self):
        a = _git(self.r1.copy, "rev-parse", "main")
        b = _git(self.r2.copy, "rev-parse", "main")
        self.assertEqual(a, b)

    # ── 개인 정보 (SR-134) ──────────────────────────────────────────────
    def test_emails_mapped_to_noreply(self):
        mails = set(_git(self.copy, "log", "--format=%ae%n%ce", "main").split())
        self.assertEqual(mails, {NOREPLY})

    def test_names_collapsed(self):
        names = set(_git(self.copy, "log", "--format=%an%n%cn", "main").splitlines())
        self.assertEqual(names, {NAME})

    def test_personal_values_absent_from_history(self):
        low = self.log_all.lower()
        for mail in (EMAIL_A, EMAIL_B):
            self.assertNotIn(mail.lower(), low)
        for pattern, _ in REPLACE:
            self.assertIsNone(re.search(pattern, self.log_all, re.I), pattern)

    # ── «안 냄» 등급 (SR-148) ───────────────────────────────────────────
    def test_not_exported_grades_absent_with_past_paths(self):
        names = set(_git(self.copy, "log", "--all", "--name-only", "--format=").split())
        self.assertNotIn("documents/Analysis/biz.md", names)          # 옮기기 «전» 경로
        self.assertFalse([n for n in names if n.startswith("documents/secret/level_2/")])
        self.assertFalse([n for n in names if n.startswith("documents/secret/level_9/")])
        self.assertNotIn(BIZ_SENTINEL, self.log_all)
        self.assertNotIn(ODD_SENTINEL, self.log_all)

    def test_excluded_lists_past_path(self):
        self.assertIn("documents/Analysis/biz.md", self.r1.excluded)

    def test_exported_grade_and_policy_kept(self):
        self.assertTrue((self.copy / "documents/secret/level_3/open.md").is_file())
        self.assertTrue((self.copy / "documents/secret/policy.md").is_file())
        self.assertIn(OPEN_SENTINEL, self.log_all)

    # ── 닻 번호 (SR-135) ───────────────────────────────────────────────
    def test_anchors_unchanged(self):
        self.assertEqual(anchors(self.copy), anchors(self.repo))

    # ── 빈 커밋 · 메시지 속 커밋 표기 (SR-135) ────────────────────────────
    def test_empty_commits_kept(self):
        n_work = _git(self.repo, "rev-list", "--count", "main").strip()
        n_copy = _git(self.copy, "rev-list", "--count", "main").strip()
        self.assertEqual(n_copy, n_work)

    def test_message_commit_reference_rewritten(self):
        old = self.commits["c1"][:8]
        messages = _git(self.copy, "log", "--format=%B", "main")
        self.assertNotIn(old, messages)

    # ── 대응표 (SR-136) ────────────────────────────────────────────────
    def test_commit_map(self):
        self.assertTrue(self.r1.commit_map.is_file(), "대응표가 없다")
        rows = [ln.split("\t") for ln in
                self.r1.commit_map.read_text(encoding="utf-8").splitlines() if ln.strip()]
        old = [r[0] for r in rows]
        self.assertEqual(old, sorted(old), "옛 SHA 순 정렬이 아니다")
        self.assertEqual(set(old), set(_git(self.repo, "rev-list", "main").split()))
        self.assertEqual({r[1] for r in rows}, set(_git(self.copy, "rev-list", "main").split()))
        mapped = dict(rows)[self.commits["c1"]]
        self.assertIn(mapped[:8], _git(self.copy, "log", "--format=%B", "main"))


@unittest.skipUnless(_has_filter_repo(), "정리 도구(git-filter-repo)가 없다 — `pip install git-filter-repo`")
class TestExcludedAnchors(unittest.TestCase):
    """뺀 문서의 닻 번호 목록 ([SDD_deploy §14.3]<!--r308453377920--> · SR-184 · 2026-10-30 · public_export Phase 14).

    🔴 받는 쪽(사이트)이 «대상 없음» 참조를 의도된 부재와 끊긴 참조로 가르는 자리다 — 번호만 싣는다.
    """

    @classmethod
    def setUpClass(cls):
        cls.tmp = Path(tempfile.mkdtemp(prefix="export_anchors_"))
        repo = cls.tmp / "work"
        repo.mkdir()
        _git(repo, "init", "-q", "-b", "main")
        _git(repo, "config", "core.autocrlf", "false")
        _git(repo, "config", "commit.gpgsign", "false")
        _write(repo, "documents/guide.md", GUIDE)
        _write(repo, "documents/secret/policy.md", POLICY)
        _write(repo, "documents/secret/level_2/Analysis/biz.md",
               BIZ + "\n## 수치 [수치]<!--t900000000102-->\n")
        _write(repo, "documents/secret/level_2/raw.txt", "<!--t900000000999-->\n")       # .md 가 아니다
        _write(repo, "documents/secret/level_3/open.md",
               "---\ntype: analysis\nupdated: 2026-10-30\nstatus: draft\ntag: t900000000301\n---\n\n# 내보내는 등급\n")
        _commit(repo, EMAIL_A, "공개 안내 · 비밀 문서 · 내보내는 등급")
        cls.r = E.export_copy(repo, cls.tmp / "out", RULES)
        cls.body = cls.r.excluded_anchors.read_bytes().decode("utf-8")
        empty = cls.tmp / "empty"
        empty.mkdir()
        _git(empty, "init", "-q", "-b", "main")
        _git(empty, "config", "commit.gpgsign", "false")
        _write(empty, "documents/guide.md", GUIDE)
        _write(empty, "documents/secret/policy.md", POLICY)
        _commit(empty, EMAIL_A, "비밀 문서가 없다")
        cls.r_empty = E.export_copy(empty, cls.tmp / "out_empty", RULES)

    @classmethod
    def tearDownClass(cls):
        _rmtree(cls.tmp)

    def test_lists_anchor_numbers_of_left_out_documents(self):
        """파일 닻 · 절 닻 둘 다 — 한 줄에 하나 · 정렬 · 끝 줄바꿈."""
        self.assertEqual(self.body, "900000000101\n900000000102\n")

    def test_public_and_exported_grade_numbers_are_not_listed(self):
        for n in ("900000000201", "900000000202", "900000000301", "900000000999"):
            self.assertNotIn(n, self.body)

    def test_no_path_or_title(self):
        for word in ("documents", "secret", "biz", "Analysis", "매출", "수치", ".md"):
            self.assertNotIn(word, self.body)

    def test_empty_file_when_nothing_is_left_out(self):
        """«목록 없음»(이 파일 전 릴리스)과 «0개» 를 받는 쪽이 가른다."""
        self.assertTrue(self.r_empty.excluded_anchors.is_file())
        self.assertEqual(self.r_empty.excluded_anchors.read_bytes(), b"")


def _fake_token() -> str:
    """비밀값 검사기가 «GitHub 토큰» 으로 읽는 꼴 — 실행할 때 짓는다.

    🔴 소스에 글자 그대로 두지 않는다 — 이 저장소 이력을 검사기가 훑으면 그 자리에서 운다.
    """
    import random
    rnd = random.Random(20261027)
    return "gh" + "p_" + "".join(rnd.choice("abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789")
                                 for _ in range(36))


GITLEAKS = os.environ.get("GITLEAKS") or shutil.which("gitleaks")


@unittest.skipUnless(_has_filter_repo(), "정리 도구(git-filter-repo)가 없다 — `pip install git-filter-repo`")
class TestGatesAndPush(unittest.TestCase):
    """관문 넷 · 이어짐 · 보내기 ([SDD_deploy §14.5]<!--r278285981390--> · [SDD_deploy §14.6]<!--r639521885576-->)."""

    @classmethod
    def setUpClass(cls):
        cls.tmp = Path(tempfile.mkdtemp(prefix="export_gates_"))
        cls.repo = cls.tmp / "work"
        make_repo(cls.repo)
        cls.r = E.export_copy(cls.repo, cls.tmp / "out", RULES)

    @classmethod
    def tearDownClass(cls):
        _rmtree(cls.tmp)

    # ── 개인 정보 ───────────────────────────────────────────────────────
    def test_personal_passes(self):
        self.assertTrue(E.gate_personal(self.r.copy, RULES).ok)

    def test_personal_catches_value_cleaning_missed(self):
        stricter = E.Rules(noreply=NOREPLY, emails=RULES.emails, replace=REPLACE + [("덧붙임", "-")])
        g = E.gate_personal(self.r.copy, stricter)
        self.assertFalse(g.ok)
        self.assertIn("덧붙임", g.detail)

    # ── 닻 번호 ─────────────────────────────────────────────────────────
    def test_anchors_pass(self):
        self.assertTrue(E.gate_anchors(self.repo, self.r.copy).ok)

    def test_anchors_catch_a_rule_that_touches_a_number(self):
        bad = E.Rules(noreply=NOREPLY, emails=RULES.emails, replace=REPLACE + [("900000000202", "900000000299")])
        r = E.export_copy(self.repo, self.tmp / "out_bad", bad)
        g = E.gate_anchors(self.repo, r.copy)
        self.assertFalse(g.ok)
        self.assertIn("900000000202", g.detail)

    # ── 비밀값 ─────────────────────────────────────────────────────────
    def test_secrets_without_scanner_fails(self):
        g = E.gate_secrets(self.r.copy, E.Rules(noreply=NOREPLY), self.tmp)
        self.assertFalse(g.ok, "못 돈 검사를 통과로 치면 안 된다")
        self.assertEqual(MA.rendered("export.secrets_no_scanner", "ko"), g.detail)

    @unittest.skipUnless(GITLEAKS, "비밀값 검사기가 없다 — 환경변수 GITLEAKS 에 실행 파일 경로를 준다")
    def test_secrets_scanner_finds_planted_token(self):
        repo = self.tmp / "leaky"
        make_repo(repo)
        _write(repo, "documents/note.md", f"# 메모\n\ntoken = {_fake_token()}\n")
        _commit(repo, EMAIL_A, "토큰을 실수로 적었다")
        r = E.export_copy(repo, self.tmp / "out_leaky", RULES)
        rules = E.Rules(noreply=NOREPLY, gitleaks=GITLEAKS)
        self.assertTrue(E.gate_secrets(self.r.copy, rules, self.tmp / "out" / E.WORK_DIR).ok)
        g = E.gate_secrets(r.copy, rules, self.tmp / "out_leaky" / E.WORK_DIR)
        self.assertFalse(g.ok)
        self.assertNotIn(_fake_token(), g.detail, "보고에 값을 드러내면 안 된다")

    # ── 이어짐 · 보내기 — 공개용 원격 대신 로컬 bare 저장소 ────────────────────────
    def test_unreachable_remote_is_a_failed_gate_not_an_exit(self):
        g = E.check_continuity(self.r.copy, str(self.tmp / "no_such_remote.git"))
        self.assertFalse(g.ok)
        self.assertTrue(MA.has_parts(g.detail, "export.remote_unreachable", "ko"))

    def test_push_then_fast_forward_then_refuse_divergence(self):
        bare = self.tmp / "public.git"
        _git(self.tmp, "init", "-q", "--bare", "-b", "main", str(bare))
        rules = E.Rules(noreply=NOREPLY, emails=RULES.emails, replace=REPLACE, name=NAME, remote=str(bare))
        repo = self.tmp / "work2"
        make_repo(repo)
        r1 = E.export_copy(repo, self.tmp / "p1", rules)
        g = E.check_continuity(r1.copy, str(bare))
        self.assertTrue(g.ok)
        self.assertEqual(MA.rendered("export.first_publish", "ko"), g.detail)
        head1 = E.push_public(r1.copy, r1.commit_map, rules, r1.excluded_anchors)
        self.assertEqual(_git(bare, "rev-parse", "main").strip(), head1)
        self.assertEqual(_git(bare, "show", "history-map:commit_map.tsv"),
                         r1.commit_map.read_text(encoding="utf-8"))
        # 뺀 닻 목록이 대응표와 같은 커밋에 간다(SDD_deploy §14.3 · SR-184)
        self.assertEqual(_git(bare, "show", "history-map:excluded_anchors.txt"), "900000000101\n")
        self.assertEqual(_git(bare, "log", "-1", "--format=%s", "history-map").strip(),
                         f"commit map for main {head1[:8]}")
        # 작업 저장소에 커밋 하나 → 다시 정리하면 앞선 공개본 위에 이어진다(결정성)
        _write(repo, "documents/guide.md", GUIDE + "- 둘째 덧붙임\n")
        _commit(repo, EMAIL_A, "둘째 갱신")
        r2 = E.export_copy(repo, self.tmp / "p2", rules)
        self.assertTrue(E.check_continuity(r2.copy, str(bare)).ok)
        head2 = E.push_public(r2.copy, r2.commit_map, rules, r2.excluded_anchors)
        self.assertTrue(_git_ok(bare, "merge-base", "--is-ancestor", head1, head2))
        self.assertEqual(_git(bare, "rev-list", "--count", "history-map").strip(), "2")
        # 정리 규칙이 바뀌면 SHA 가 갈린다 → 보내지 않는다
        changed = E.Rules(noreply=NOREPLY, emails=RULES.emails, replace=REPLACE + [("안내", "소개")],
                          name=NAME, remote=str(bare))
        r3 = E.export_copy(repo, self.tmp / "p3", changed)
        g3 = E.check_continuity(r3.copy, str(bare))
        self.assertFalse(g3.ok)
        self.assertTrue(MA.has_parts(g3.detail, "export.not_ancestor", "ko"))


REVIEW_RULES = """\
words: [매출]
patterns:
  - {name: 금액, regex: '\\d[\\d,]*\\s*원(?![가-힣])'}
"""
PRICE_LINE = "- 단가는 3,000원 이다"


def _judge(report: Path, verdicts: list[str]) -> None:
    """보고서의 «판정:» 칸을 차례로 채운다 — 사람이 하는 일을 시험이 대신한다."""
    lines = report.read_text(encoding="utf-8").split("\n")
    it = iter(verdicts)
    out = [f"- 판정: {next(it)}" if ln.startswith("- 판정:") else ln for ln in lines]
    report.write_bytes("\n".join(out).encode("utf-8"))


@unittest.skipUnless(_has_filter_repo(), "정리 도구(git-filter-repo)가 없다 — `pip install git-filter-repo`")
class TestPublicReview(unittest.TestCase):
    """공개 전 검토 ([DD-TM-08]<!--r461320478885-->) — 후보 · 보고서 · 판정 쌓기 · 문."""

    @classmethod
    def setUpClass(cls):
        cls.tmp = Path(tempfile.mkdtemp(prefix="export_review_"))
        cls.repo = cls.tmp / "work"
        make_repo(cls.repo)
        cls.before_price = _git(cls.repo, "rev-parse", "main").strip()
        _write(cls.repo, "documents/guide.md", GUIDE + PRICE_LINE + "\n")
        _commit(cls.repo, EMAIL_A, "가격 한 줄")
        cls.r = E.export_copy(cls.repo, cls.tmp / "out", RULES)
        old_to_new = dict(ln.split("\t") for ln in
                          cls.r.commit_map.read_text(encoding="utf-8").splitlines() if ln)
        cls.since = old_to_new[cls.before_price]

    @classmethod
    def tearDownClass(cls):
        _rmtree(cls.tmp)

    def review_dir(self, name: str) -> Path:
        d = self.tmp / name
        _write(d, "rules.yaml", REVIEW_RULES)
        return d

    def test_candidates_come_from_cleaned_history_only(self):
        rules = E.load_review_rules(self.review_dir("rv_c") / "rules.yaml")
        cands = E.review_candidates(self.r.copy, rules)
        bodies = [c.body for c in cands]
        self.assertTrue(any("[매출](secret/level_2/Analysis/biz.md)" in b for b in bodies))
        self.assertIn(PRICE_LINE.strip(), bodies)
        self.assertFalse([b for b in bodies if BIZ_SENTINEL in b], "뺀 문서의 줄이 후보로 나오면 안 된다")
        for c in cands:
            self.assertRegex(c.where, r"^\S+:\d+ @[0-9a-f]{8}$")

    def test_since_limits_range(self):
        rules = E.load_review_rules(self.review_dir("rv_s") / "rules.yaml")
        bodies = [c.body for c in E.review_candidates(self.r.copy, rules, since=self.since)]
        self.assertEqual(bodies, [PRICE_LINE.strip()])

    def test_missing_rules_fails(self):
        d = self.tmp / "rv_none"
        d.mkdir()
        g = E.gate_review(self.r.copy, d)
        self.assertFalse(g.ok, "규칙이 없어 못 돈 검토를 통과로 치면 안 된다")

    def test_gate_until_judged_then_not_asked_again(self):
        d = self.review_dir("rv_g")
        g = E.gate_review(self.r.copy, d, today="2026-10-27")
        self.assertFalse(g.ok)
        reports = sorted(d.glob("*_report.md"))
        self.assertEqual(len(reports), 1)
        n = reports[0].read_text(encoding="utf-8").count("- 판정:")
        self.assertGreaterEqual(n, 2)
        _judge(reports[0], ["그대로 낸다"] * n)
        g2 = E.gate_review(self.r.copy, d, today="2026-10-27")
        self.assertTrue(g2.ok, g2.detail)
        rows = [ln for ln in (d / "verdicts.tsv").read_text(encoding="utf-8").splitlines()[1:] if ln]
        self.assertEqual(len(rows), n)
        # 판정한 글자는 다시 묻지 않는다 — 보고서가 새로 생기지 않는다
        self.assertTrue(E.gate_review(self.r.copy, d, today="2026-10-28").ok)
        self.assertEqual(len(list(d.glob("*_report.md"))), 1)

    def test_move_verdict_blocks_while_content_remains(self):
        d = self.review_dir("rv_m")
        E.gate_review(self.r.copy, d, today="2026-10-27")
        report = next(d.glob("*_report.md"))
        n = report.read_text(encoding="utf-8").count("- 판정:")
        _judge(report, ["옮긴다"] + ["그대로 낸다"] * (n - 1))
        g = E.gate_review(self.r.copy, d, today="2026-10-27")
        self.assertFalse(g.ok)
        self.assertIn("옮긴다", g.detail)

    def test_location_carries_source_commit(self):
        """자리에 원본 커밋을 함께 적는다 — 출력이 사라져도 작업 저장소에서 풀린다(SR-164)."""
        origins = E.origin_map(self.r.commit_map)
        rules = E.load_review_rules(self.review_dir("rv_o") / "rules.yaml")
        cands = E.review_candidates(self.r.copy, rules, origins=origins)
        self.assertTrue(cands)
        for c in cands:
            m = re.fullmatch(r"\S+:\d+ @([0-9a-f]{8}) \(원본 ([0-9a-f]{8})\)", c.where)
            self.assertTrue(m, c.where)
            self.assertTrue(_git_ok(self.repo, "cat-file", "-e", m.group(2) + "^{commit}"),
                            f"원본 커밋이 작업 저장소에 없다: {c.where}")
        d = self.review_dir("rv_og")
        E.gate_review(self.r.copy, d, today="2026-10-29", origins=origins)
        self.assertIn("(원본 ", next(d.glob("*_report.md")).read_text(encoding="utf-8"))


CONFIG = {"public_export": {"noreply": NOREPLY, "name": NAME, "emails": [EMAIL_A, EMAIL_B],
                            "replace": [list(p) for p in REPLACE]}}


class TestKeepNothingOnlyInOutput(unittest.TestCase):
    """출력에만 남기지 않는다 ([DD-TM-09]<!--r476096065390-->) — 보낸 기록 · 규칙 사본 · 지문 · 걷기.

    요구: SR-164 · SR-165 · SR-166 · SR-167
    """

    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp(prefix="export_records_"))

    def tearDown(self):
        _rmtree(self.tmp)

    def _main(self, repo: Path, out: Path, *extra: str) -> tuple[int, str]:
        import io
        from contextlib import redirect_stdout
        import yaml
        cfg = self.tmp / "local.config.yaml"
        cfg.write_bytes(yaml.safe_dump(CONFIG, allow_unicode=True).encode("utf-8"))
        argv = ["export_public.py", "--repo", str(repo), "--out", str(out), "--config", str(cfg),
                "--no-self", *extra]
        buf = io.StringIO()
        with unittest.mock.patch.object(sys, "argv", argv), redirect_stdout(buf):
            code = E.main()
        return code, buf.getvalue()

    # ── 규칙 지문 (SR-166) ─────────────────────────────────────────────
    def test_fingerprint_follows_cleaning_rules_only(self):
        fp = E.rules_fingerprint(RULES)
        self.assertRegex(fp, r"^[0-9a-f]{64}$")
        same = E.Rules(noreply=NOREPLY, emails=[EMAIL_A, EMAIL_B], replace=list(REPLACE), name=NAME)
        self.assertEqual(fp, E.rules_fingerprint(same))
        self.assertNotEqual(fp, E.rules_fingerprint(
            E.Rules(noreply=NOREPLY, emails=RULES.emails, replace=REPLACE + [("안내", "소개")], name=NAME)))
        self.assertNotEqual(fp, E.rules_fingerprint(
            E.Rules(noreply=NOREPLY, emails=RULES.emails, replace=REPLACE, name="Other")))
        # 원격 · 검사기 경로는 정리 결과를 바꾸지 않는다 — 지문에 들지 않는다
        self.assertEqual(fp, E.rules_fingerprint(
            E.Rules(noreply=NOREPLY, emails=RULES.emails, replace=REPLACE, name=NAME, remote="x", gitleaks="y")))

    def test_notice_only_when_rules_differ_from_last_push(self):
        repo = self.tmp / "ws" / "w"
        repo.mkdir(parents=True)
        fp = E.rules_fingerprint(RULES)
        self.assertIsNone(E.rules_notice(repo, fp), "보낸 적이 없으면 견줄 것이 없다")
        E.record_push(repo, "a" * 40, "b" * 40, fp, RULES, today="2026-10-29")
        self.assertIsNone(E.rules_notice(repo, fp))
        msg = E.rules_notice(repo, "0" * 64)
        self.assertIn("aaaaaaaa", msg)
        self.assertIn("2026-10-29", msg)

    # ── 보낸 기록 · 규칙 사본 (SR-164 · SR-165) ─────────────────────────────
    def test_record_push_adds_row_and_copies_rules_only_when_changed(self):
        repo = self.tmp / "ws" / "w"
        repo.mkdir(parents=True)
        fp = E.rules_fingerprint(RULES)
        d1 = E.record_push(repo, "a" * 40, "b" * 40, fp, RULES, today="2026-10-29")
        rows = (repo / E.PUSH_LOG).read_bytes().decode("utf-8").splitlines()
        self.assertEqual(rows, ["date\tpublic_main\tsource_main\trules_fp",
                                f"2026-10-29\t{'a' * 40}\t{'b' * 40}\t{fp}"])
        self.assertEqual(d1, repo / E.RULES_COPY_DIR / "2026-10-29_aaaaaaaa", "첫 보내기는 사본을 남긴다")
        self.assertEqual((d1 / "mailmap").read_bytes().decode("utf-8"), E._mailmap(RULES))
        self.assertEqual((d1 / "expressions").read_bytes().decode("utf-8"), E._expressions(RULES))
        # 같은 규칙 — 줄만 더하고 사본은 만들지 않는다
        self.assertIsNone(E.record_push(repo, "c" * 40, "d" * 40, fp, RULES, today="2026-10-30"))
        # 규칙이 바뀌면 판마다 새 폴더 — 앞 판은 덮지 않는다
        changed = E.Rules(noreply=NOREPLY, emails=RULES.emails, replace=REPLACE + [("안내", "소개")], name=NAME)
        d3 = E.record_push(repo, "e" * 40, "f" * 40, E.rules_fingerprint(changed), changed, today="2026-10-31")
        self.assertEqual(d3, repo / E.RULES_COPY_DIR / "2026-10-31_eeeeeeee")
        self.assertEqual((d1 / "expressions").read_bytes().decode("utf-8"), E._expressions(RULES))
        self.assertEqual(len((repo / E.PUSH_LOG).read_bytes().decode("utf-8").splitlines()), 4)

    def test_rule_copies_are_ignored_and_push_log_is_not(self):
        """규칙 사본은 이 저장소가 추적하지 않고(값이 개인 정보) · 보낸 기록 표는 추적한다(장치 사이로 잇는다)."""
        root = E.HERE.parent
        probe = f"{E.RULES_COPY_DIR}/2026-10-29_aaaaaaaa/mailmap"
        self.assertEqual(subprocess.run(["git", "check-ignore", "-q", probe], cwd=str(root)).returncode, 0)
        self.assertEqual(subprocess.run(["git", "check-ignore", "-q", E.PUSH_LOG], cwd=str(root)).returncode, 1)

    @unittest.skipUnless(_has_filter_repo(), "정리 도구(git-filter-repo)가 없다 — `pip install git-filter-repo`")
    def test_origin_map_resolves_the_pushed_head_in_the_work_repo(self):
        repo = self.tmp / "ws" / "w"          # 출력(self.tmp 바로 아래)이 작업공간(ws) 밖에 서게
        make_repo(repo)
        r = E.export_copy(repo, self.tmp / "out", RULES)
        head = _git(r.copy, "rev-parse", "main").strip()
        self.assertEqual(E.origin_map(r.commit_map)[head], _git(repo, "rev-parse", "main").strip())

    # ── 중간물 걷기 (SR-167) ───────────────────────────────────────────
    def test_sweep_removes_rule_files_and_baseline_only(self):
        out = self.tmp / "out"
        rels = ("work/mailmap", "work/expressions", "work/paths", "work/gitleaks.json", "work/self_check.txt",
                "copy/README.md", "commit_map.tsv", "baseline/repo/.git/objects/ab/cd")
        for rel in rels:
            _write(out, rel, "x")
        os.chmod(out / "baseline/repo/.git/objects/ab/cd", stat.S_IREAD)   # git 이 읽기 전용으로 둔 객체
        E.sweep(out)
        for gone in ("work/mailmap", "work/expressions", "baseline"):
            self.assertFalse((out / gone).exists(), gone)
        for kept in ("work/paths", "work/gitleaks.json", "work/self_check.txt", "copy/README.md", "commit_map.tsv"):
            self.assertTrue((out / kept).exists(), kept)

    @unittest.skipUnless(_has_filter_repo(), "정리 도구(git-filter-repo)가 없다 — `pip install git-filter-repo`")
    def test_stopped_export_leaves_no_rule_files_unless_kept(self):
        repo = self.tmp / "ws" / "w"          # 출력(self.tmp 바로 아래)이 작업공간(ws) 밖에 서게
        make_repo(repo)
        code, _ = self._main(repo, self.tmp / "o1")       # 검사기 경로가 없어 비밀값 관문에서 멈춘다
        self.assertEqual(code, 1)
        self.assertFalse((self.tmp / "o1" / E.WORK_DIR / "mailmap").exists())
        self.assertFalse((self.tmp / "o1" / E.WORK_DIR / "expressions").exists())
        self.assertTrue((self.tmp / "o1" / E.COPY_DIR).is_dir(), "정리한 사본은 진단에 쓴다 — 남긴다")
        code, text = self._main(repo, self.tmp / "o2", "--keep")
        self.assertEqual(code, 1)
        self.assertTrue((self.tmp / "o2" / E.WORK_DIR / "mailmap").is_file())
        self.assertIn(MA.rendered("export.kept", "ko", out=(self.tmp / "o2").resolve()), text)

    @unittest.skipUnless(_has_filter_repo(), "정리 도구(git-filter-repo)가 없다 — `pip install git-filter-repo`")
    def test_sweep_runs_even_when_a_step_raises(self):
        repo = self.tmp / "ws" / "w"          # 출력(self.tmp 바로 아래)이 작업공간(ws) 밖에 서게
        make_repo(repo)
        with unittest.mock.patch.object(E, "gate_anchors", side_effect=RuntimeError("boom")):
            with self.assertRaises(RuntimeError):
                self._main(repo, self.tmp / "o")
        self.assertFalse((self.tmp / "o" / E.WORK_DIR / "mailmap").exists())

    @unittest.skipUnless(_has_filter_repo(), "정리 도구(git-filter-repo)가 없다 — `pip install git-filter-repo`")
    def test_rule_change_is_reported_before_cleaning(self):
        repo = self.tmp / "ws" / "w"          # 출력(self.tmp 바로 아래)이 작업공간(ws) 밖에 서게
        make_repo(repo)
        E.record_push(repo, "a" * 40, "b" * 40, "0" * 64, RULES, today="2026-10-29")   # 작업 트리에서 읽는다
        _, text = self._main(repo, self.tmp / "o")
        notice, summary = MA.message_head("export.rules_changed", "ko"), MA.message_head("export.copy_summary", "ko")
        self.assertIn(notice, text)
        self.assertLess(text.index(notice), text.index(summary),
                        "정리 «전» 에 알려야 한다")


@unittest.skipUnless(_has_filter_repo(), "정리 도구(git-filter-repo)가 없다 — `pip install git-filter-repo`")
class TestCleanAndPlacement(unittest.TestCase):
    """출력을 지우는 길과 출력의 자리 ([DD-TM-10]<!--r500991567046-->) — `--clean` · `--out`.

    요구: SR-168 · SR-169
    """

    @classmethod
    def setUpClass(cls):
        cls.tmp = Path(tempfile.mkdtemp(prefix="export_clean_"))
        cls.repo = cls.tmp / "ws" / "work"           # 출력은 self.tmp 바로 아래 — 작업공간(ws) 밖
        make_repo(cls.repo)
        cls.bare = cls.tmp / "public.git"
        _git(cls.tmp, "init", "-q", "--bare", "-b", "main", str(cls.bare))
        cls.rules = E.Rules(noreply=NOREPLY, emails=RULES.emails, replace=REPLACE, name=NAME, remote=str(cls.bare))
        r = E.export_copy(cls.repo, cls.tmp / "seed", cls.rules)          # 보낸 판 — history-map 에 실린다
        head = E.push_public(r.copy, r.commit_map, cls.rules, r.excluded_anchors)
        E.record_push(cls.repo, head, E.origin_map(r.commit_map)[head], E.rules_fingerprint(cls.rules),
                      cls.rules, today="2026-10-29")
        cls.changed = E.Rules(noreply=NOREPLY, emails=RULES.emails, replace=REPLACE + [("안내", "소개")],
                              name=NAME, remote=str(cls.bare))

    @classmethod
    def tearDownClass(cls):
        _rmtree(cls.tmp)

    def _out(self, name: str, rules: E.Rules) -> tuple[Path, str]:
        """옛 꼴 출력 — `export_copy` 만 돌아 규칙 파일이 `work/` 에 남아 있다(걷기는 main 이 한다)."""
        r = E.export_copy(self.repo, self.tmp / name, rules)
        return r.copy.parent, _git(r.copy, "rev-parse", "main").strip()

    # ── 지우는 길 (SR-168) ───────────────────────────────────────────────
    def test_pushed_output_is_deleted_with_nothing_to_move(self):
        out, head = self._out("o_pushed", self.rules)
        self.assertEqual(E.clean(self.repo, [out], self.rules, today="2026-10-30"), 0)
        self.assertFalse(out.exists())
        self.assertFalse(list((self.repo / E.COMMIT_MAPS_DIR).glob(f"*_{head[:8]}*.tsv")),
                         "공개 이력에 다 있으면 옮길 대응이 없다")
        self.assertFalse((self.repo / E.RULES_COPY_DIR / f"2026-10-30_{head[:8]}").exists(),
                         "보낸 판의 규칙 지문은 보낸 기록에 이미 있다")

    def test_unpushed_output_moves_rows_and_rules_then_deletes(self):
        out, head = self._out("o_unpushed", self.changed)
        self.assertEqual(E.clean(self.repo, [out], self.rules, today="2026-10-30"), 0)
        self.assertFalse(out.exists())
        saved = self.repo / E.COMMIT_MAPS_DIR / f"2026-10-30_{head[:8]}.tsv"
        new_to_old = {n: o for o, n in (ln.split("\t") for ln in
                                       saved.read_bytes().decode("utf-8").splitlines() if ln)}
        self.assertEqual(new_to_old[head], _git(self.repo, "rev-parse", "main").strip(),
                         "보내지 않은 판의 사본 커밋이 작업 저장소에 남은 것만으로 풀린다")
        kept = self.repo / E.RULES_COPY_DIR / f"2026-10-30_{head[:8]}"
        self.assertEqual((kept / "expressions").read_bytes().decode("utf-8"), E._expressions(self.changed))

    def test_rows_already_moved_are_not_moved_again(self):
        """이미 옮긴 대응은 다시 옮기지 않는다 — 처음엔 전부 · 커밋 하나 더한 출력은 그 행만 · 같은 상태는 없음(DD-TM-10 의 3)."""
        repo = self.tmp / "ws_dup" / "work"           # 이 시험만 쓰는 저장소 — 다른 시험의 옮긴 대응과 섞이지 않게
        make_repo(repo)
        other = E.Rules(noreply=NOREPLY, emails=RULES.emails, replace=REPLACE + [("메모", "노트")],
                        name=NAME, remote=str(self.bare))
        maps = repo / E.COMMIT_MAPS_DIR
        x = E.export_copy(repo, self.tmp / "dup_x", other)
        n_rows = len(x.commit_map.read_bytes().decode("utf-8").splitlines())
        self.assertEqual(E.clean(repo, [x.copy.parent], other, today="2026-10-31"), 0)
        self.assertEqual([len(f.read_bytes().decode("utf-8").splitlines()) for f in maps.glob("*.tsv")], [n_rows])
        _write(repo, "documents/guide.md", GUIDE + "- 셋째 덧붙임\n")
        _commit(repo, EMAIL_A, "셋째 갱신")
        y = E.export_copy(repo, self.tmp / "dup_y", other)
        y_head = _git(y.copy, "rev-parse", "main").strip()
        self.assertEqual(E.clean(repo, [y.copy.parent], other, today="2026-10-31"), 0)
        newest = maps / f"2026-10-31_{y_head[:8]}.tsv"
        self.assertEqual([ln.split("\t")[1] for ln in newest.read_bytes().decode("utf-8").splitlines()], [y_head],
                         "앞서 옮긴 행은 빼고 새 커밋 한 행만 옮긴다")
        z = E.export_copy(repo, self.tmp / "dup_z", other)
        self.assertEqual(E.clean(repo, [z.copy.parent], other, today="2026-10-31"), 0)
        self.assertEqual(len(list(maps.glob("*.tsv"))), 2, "같은 상태의 출력은 옮길 대응이 없다")

    def test_unreachable_remote_keeps_export_outputs_but_cleans_verify_outputs(self):
        out, _ = self._out("o_offline", self.changed)
        ver = self.tmp / "o_verify"
        _write(ver, "verify/home/x.txt", "x")
        offline = E.Rules(noreply=NOREPLY, remote=str(self.tmp / "no_such.git"))
        self.assertEqual(E.clean(self.repo, [out, ver], offline), 1)
        self.assertTrue(out.exists(), "원격에 못 닿으면 내보내기 출력은 지우지 않는다")
        self.assertFalse(ver.exists(), "검증 출력은 옮길 것이 없어 원격 없이 지운다")

    def test_no_remote_setting_keeps_export_outputs(self):
        out, _ = self._out("o_noremote", self.changed)
        self.assertEqual(E.clean(self.repo, [out], E.Rules(noreply=NOREPLY)), 1)
        self.assertTrue(out.exists())

    def test_refuses_non_outputs_the_repo_and_work_trees(self):
        plain = self.tmp / "plain"
        _write(plain, "a.txt", "x")
        other = self.tmp / "other_repo"
        other.mkdir()
        _git(other, "init", "-q")
        _write(other, "work/x", "x")                  # 표지가 있어도 저장소다 — 지우지 않는다
        targets = [plain, self.repo, self.repo / "documents", other, self.tmp / "missing"]
        self.assertEqual(E.clean(self.repo, targets, self.rules), 1)
        for t in targets[:4]:
            self.assertTrue(t.exists(), t)

    def test_published_set_tells_unreachable_from_empty(self):
        empty = self.tmp / "empty.git"
        _git(self.tmp, "init", "-q", "--bare", str(empty))
        self.assertEqual(E.published_set(str(empty)), set(), "가지가 없으면 빈 집합 — 못 닿은 것과 다르다")
        self.assertIsNone(E.published_set(str(self.tmp / "no_such.git")))
        self.assertIsNone(E.published_set(None))
        self.assertIn(_git(self.bare, "rev-parse", "main").strip(), E.published_set(str(self.bare)))

    def test_main_clean_needs_no_out(self):
        import io
        from contextlib import redirect_stdout
        import yaml
        out, _ = self._out("o_main", self.rules)
        cfg = self.tmp / "cfg.yaml"
        cfg.write_bytes(yaml.safe_dump({"public_export": {"noreply": NOREPLY, "remote": str(self.bare)}}).encode())
        argv = ["export_public.py", "--repo", str(self.repo), "--config", str(cfg), "--clean", str(out)]
        with unittest.mock.patch.object(sys, "argv", argv), redirect_stdout(io.StringIO()):
            self.assertEqual(E.main(), 0)
        self.assertFalse(out.exists())

    # ── 출력의 자리 (SR-169) ─────────────────────────────────────────────
    def test_out_place(self):
        other = self.tmp / "other_tree"
        other.mkdir()
        _git(other, "init", "-q")
        self.assertIsNotNone(E.check_out_place(self.repo, self.repo / "o"), "작업 저장소 안")
        self.assertIsNotNone(E.check_out_place(self.repo, self.repo.parent / "o"), "작업공간 안")
        self.assertIsNotNone(E.check_out_place(self.repo, other / "deep" / "o"), "다른 작업 트리 안")
        self.assertIsNone(E.check_out_place(self.repo, self.tmp / "elsewhere" / "o"))

    def test_out_place_messages_read_as_sentences(self):
        """거부 문장을 통째로 견준다 — 틀과 끼우는 말을 따로 보면 이은 문장이 어긋난 것을 놓친다(2026-12-19 · F2)."""
        why = {"ko": {"export.place_repo": "작업 저장소(/p) 안", "export.place_workspace": "작업공간(/p) 안",
                      "export.place_worktree": "git 작업 트리(/p) 안"},
               "en": {"export.place_repo": "inside the working repository (/p)",
                      "export.place_workspace": "inside the workspace (/p)",
                      "export.place_worktree": "inside a git working tree (/p)"}}
        frame = {"ko": {"export.out_inside": "[export_public] --out 이 {}이다 — 아무것도 만들지 않는다 · "
                                             "저장소 · 작업공간 · git 작업 트리 밖의 빈 폴더를 준다"
                                             "(기본 자리는 장치 설정 out_root)",
                        "export.out_root_inside": "[export_public] public_export.out_root 가 {}이다 — "
                                                  "저장소 · 작업공간 · git 작업 트리 밖으로 옮긴다"},
                 "en": {"export.out_inside": "[export_public] --out is {} — creating nothing · give an empty folder "
                                             "outside the repository and workspace "
                                             "(default place: out_root in the device setting)",
                        "export.out_root_inside": "[export_public] public_export.out_root is {} — "
                                                  "move it outside the repository and workspace"}}
        for lang in ("ko", "en"):
            for name, text in frame[lang].items():
                for place, words in why[lang].items():
                    with self.subTest(lang=lang, name=name, place=place):
                        got = MA.rendered(name, lang, why=MA.rendered(place, lang, path="/p"))
                        self.assertEqual(got, text.format(words))

    def test_main_refuses_out_inside_the_workspace_and_makes_nothing(self):
        out = self.repo.parent / "o_bad"
        argv = ["export_public.py", "--repo", str(self.repo), "--out", str(out), "--no-self"]
        with unittest.mock.patch.object(sys, "argv", argv):
            with self.assertRaises(SystemExit) as cm:
                E.main()
        self.assertTrue(MA.has_parts(str(cm.exception), "export.out_inside", "ko"))
        self.assertIn(MA.rendered("export.place_workspace", "ko", path=self.repo.parent.resolve()), str(cm.exception))
        self.assertFalse(out.exists())


class TestDefaultOutPlace(unittest.TestCase):
    """출력의 기본 자리 ([DD-TM-10]<!--r500991567046--> «기본 자리») — `out_root` · 회차 이름 · 첫 줄."""

    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp(prefix="export_outroot_"))
        self.repo = self.tmp / "ws" / "work"
        self.repo.mkdir(parents=True)
        self.root = self.tmp / "outputs"              # 작업공간(ws) 밖 · git 밖
        self.root.mkdir()
        self.now = datetime(2026, 10, 29, 14, 5, 9)

    def tearDown(self):
        _rmtree(self.tmp)

    def rules(self, out_root: str | None) -> E.Rules:
        return E.Rules(noreply=NOREPLY, out_root=out_root)

    def test_round_folder_is_named_by_local_time_and_kind(self):
        out = E.default_out(self.repo, self.rules(str(self.root)), "export", now=self.now)
        self.assertEqual(out, self.root.resolve() / "20261029-140509_export")
        self.assertFalse(out.exists(), "자리만 정한다 — 짓는 것은 내보내기가 한다")
        for kind in ("push", "verify"):
            self.assertEqual(E.default_out(self.repo, self.rules(str(self.root)), kind, now=self.now).name,
                             f"20261029-140509_{kind}")

    def test_same_second_does_not_collide(self):
        (self.root / "20261029-140509_export").mkdir()
        out = E.default_out(self.repo, self.rules(str(self.root)), "export", now=self.now)
        self.assertEqual(out.name, "20261029-140509_export_2")

    def test_clock_is_the_device_local_time(self):
        self.assertIsNone(E._now().tzinfo)
        self.assertLess(abs((E._now() - datetime.now()).total_seconds()), 5, "UTC 가 아니라 로컬 시각이어야 한다")

    def test_stops_without_out_root(self):
        with self.assertRaises(SystemExit) as cm:
            E.default_out(self.repo, self.rules(None), "export", now=self.now)
        self.assertIn("out_root", str(cm.exception))

    def test_stops_on_relative_out_root_and_makes_nothing(self):
        cwd = os.getcwd()
        os.chdir(self.tmp)
        try:
            with self.assertRaises(SystemExit) as cm:
                E.default_out(self.repo, self.rules("rel_outputs"), "export", now=self.now)
        finally:
            os.chdir(cwd)
        self.assertEqual(MA.rendered("export.out_root_relative", "ko", path="rel_outputs"), str(cm.exception))
        self.assertFalse((self.tmp / "rel_outputs").exists())

    def test_stops_when_out_root_folder_is_missing(self):
        missing = self.tmp / "no_such_outputs"
        with self.assertRaises(SystemExit) as cm:
            E.default_out(self.repo, self.rules(str(missing)), "export", now=self.now)
        self.assertEqual(MA.rendered("export.out_root_missing", "ko", path=missing), str(cm.exception))
        self.assertFalse(missing.exists(), "도구는 out_root 자체를 만들지 않는다")

    def test_out_root_inside_the_workspace_is_refused(self):
        inside = self.repo.parent / "outputs"
        inside.mkdir()
        with self.assertRaises(SystemExit) as cm:
            E.default_out(self.repo, self.rules(str(inside)), "export", now=self.now)
        self.assertTrue(MA.has_parts(str(cm.exception), "export.out_root_inside", "ko"))
        self.assertIn(MA.rendered("export.place_workspace", "ko", path=self.repo.parent.resolve()), str(cm.exception))

    @unittest.skipUnless(_has_filter_repo(), "정리 도구(git-filter-repo)가 없다 — `pip install git-filter-repo`")
    def test_main_prints_the_place_first_and_out_wins(self):
        import io
        from contextlib import redirect_stdout
        import yaml
        repo = self.tmp / "ws2" / "work"
        make_repo(repo)
        cfg = self.tmp / "cfg.yaml"
        cfg.write_bytes(yaml.safe_dump({"public_export": {**CONFIG["public_export"], "out_root": str(self.root)}},
                                       allow_unicode=True).encode("utf-8"))

        def run(*extra: str) -> list[str]:
            buf = io.StringIO()
            argv = ["export_public.py", "--repo", str(repo), "--config", str(cfg), "--no-self", *extra]
            with unittest.mock.patch.object(sys, "argv", argv), redirect_stdout(buf), \
                    unittest.mock.patch.object(E, "_now", return_value=self.now):
                E.main()                              # 검사기 경로가 없어 비밀값 관문에서 멈춘다 — 자리만 본다
            return buf.getvalue().splitlines()

        made = self.root.resolve() / "20261029-140509_export"
        self.assertEqual(run()[0], MA.rendered("export.output", "ko", out=made), "지은 자리가 첫 줄이어야 한다")
        self.assertTrue((made / E.COPY_DIR).is_dir())
        explicit = (self.tmp / "explicit").resolve()
        self.assertEqual(run("--out", str(explicit))[0], MA.rendered("export.output", "ko", out=explicit))
        self.assertEqual([p.name for p in self.root.iterdir()], [made.name], "--out 을 주면 기본 자리를 쓰지 않는다")


class TestCompareSelfChecks(unittest.TestCase):
    """공개본 자체 관문의 «상대 비교» — 정리가 늘린 줄만 센다(설계 [SDD_deploy §14.5]<!--r278285981390-->)."""

    BASE = Path("C:/tmp/out/baseline")
    COPY = Path("C:/tmp/out/copy")

    def extra(self, base: str, copy: str) -> list[str]:
        return E.compare_self_checks(base, copy, self.BASE, self.COPY, RULES)

    def test_same_findings_in_both_are_not_a_regression(self):
        out = "  [E3] 깨진 상대 링크 — 1건 (오류)\n     a.md:3 깨진 링크: ../../../sibling/x.md\n"
        self.assertEqual(self.extra(out, out), [])

    def test_line_only_in_copy_is_a_regression(self):
        base = "  2) 신선도        통과\n"
        copy = "  2) 신선도        지적 있음 (exit 1)\n  ⚠ STALE     documents/x.md\n"
        self.assertEqual(len(self.extra(base, copy)), 2)

    def test_root_paths_and_cleaned_text_do_not_count(self):
        base = f"[check_docs] {self.BASE}/documents — 문서 3개\n  메모: C:\\Users\\fakeuser\\notes.txt\n"
        copy = f"[check_docs] {self.COPY}/documents — 문서 3개\n  메모: <user>\\notes.txt\n"
        self.assertEqual(self.extra(base, copy), [])

    def test_root_in_another_case_and_separator_does_not_count(self):
        base = "[check_docs] c:\\TMP\\out\\BASELINE/documents — 문서 3개\n"
        copy = "[check_docs] C:\\tmp\\Out\\copy/documents — 문서 3개\n"
        self.assertEqual(self.extra(base, copy), [])

    def test_timing_lines_do_not_count(self):
        self.assertEqual(self.extra("12 passed in 3.10s\n", "12 passed in 4.85s\n"), [])

    def test_counted_by_multiplicity(self):
        line = "FAILED tests/test_x.py::test_a - AssertionError\n"
        self.assertEqual(self.extra(line, line * 2), [line.strip()])

    # ── 정리가 만드는 알려진 차이 — 설계 [SDD_deploy §14.5]<!--r278285981390--> (2026-11-30 · Q-375 · Phase 16) ──
    def test_code_map_keep_notice_does_not_count(self):
        # 다시 쓴 이력에서는 기준 커밋을 몰라 적힌 수를 둔다 — 설계가 정한 동작의 알림이지 지적이 아니다
        for lang in ("ko", "en"):
            notice = E.DL.message("gen_code_map.keep_count", lang, file="020_rule_monitoring/hooks_2026-11-11.md")
            self.assertEqual(self.extra("", notice + "\n"), [], lang)

    def test_ms_timing_values_do_not_count(self):
        base = "E         FAIL  한 회가 60ms 미만   — 63.7ms\n"
        copy = "E         FAIL  한 회가 60ms 미만   — 70.0ms\n"
        self.assertEqual(self.extra(base, copy), [])

    def test_a_timing_failure_only_in_copy_still_counts(self):
        # 걸러지는 것은 «값» 이다 — 통과/실패가 갈린 것은 세다(셋에 그친다)
        self.assertEqual(len(self.extra("", "E         FAIL  한 회가 60ms 미만   — 70.0ms\n")), 1)

    # ── 걸린 시간은 «값만» 지운다 — 줄을 통째로 버리지 않는다(설계 [SDD_deploy §14.5]<!--r278285981390--> · 2026-12-01 · Q-539 (5)) ──
    def test_failure_line_with_seconds_like_name_still_counts(self):
        line = "FAILED tests/test_x.py::test_5s - AssertionError\n"
        self.assertEqual(self.extra("", line), [line.strip()])

    def test_failure_line_with_passed_in_message_still_counts(self):
        line = "FAILED pt/test_s.py::test_a - AssertionError: 3 passed\n"
        self.assertEqual(self.extra("", line), [line.strip()])

    def test_time_value_inside_a_line_is_masked_not_dropped(self):
        base = "  [check] 3개 문서 — 1.20s 걸림 · 지적 있음\n"
        copy = "  [check] 3개 문서 — 2.75s 걸림 · 지적 있음\n"
        self.assertEqual(self.extra(base, copy), [])
        self.assertEqual(len(self.extra("", copy)), 1, "값을 지운 줄도 세어야 한다")

    def test_tally_lines_do_not_count(self):
        # 1 분이 넘으면 pytest 가 `(0:23:24)` 꼴을 덧붙인다 — 2026-12-01 측정에서 그 꼬리로 집계 줄이 남아 거짓 «늘어남» 이 됐다
        for line in ("1 failed, 12 passed in 4.85s", "== 1 failed, 12 passed, 2 warnings in 4.85s ==",
                     "3239 passed, 8 skipped, 1 xfailed in 1404.58s (0:23:24)",
                     "== 3 failed, 9 passed in 64.10s (0:01:04) ==",
                     "=========================== short test summary info ===========================",
                     E.DL.message("check_all.shards", "ko", count=8, tally="1 failed · 12 passed"),
                     E.DL.message("check_all.shards", "en", count=8, tally="1 failed · 12 passed")):
            self.assertEqual(self.extra("", line + "\n"), [], line)

    def test_line_sharing_only_the_tally_head_still_counts(self):
        # 조각 집계 줄의 머리(«조각») 하나만 같은 줄은 집계 줄이 아니다
        line = "조각 3 에서 FAILED tests/test_x.py::test_a\n"
        self.assertEqual(self.extra("", line), [line.strip()])

    def test_other_new_findings_still_count(self):
        copy = "  (keep) 이 저장소가 기준 커밋을 모른다 — 세지 못해 적힌 수를 둔다: a.md\n  ⚠ STALE     documents/x.md\n"
        self.assertEqual(self.extra("", copy), ["  ⚠ STALE     documents/x.md"])

    def test_excluded_anchor_list_goes_only_to_the_copy_checks(self):
        # 알려진 차이 (3) — 뺀 닻은 줄로 못 가른다. 목록 파일을 사본 검사에만 환경 변수로 넘긴다([SDD_tag_tool §16]<!--r678006650716-->)
        with tempfile.TemporaryDirectory(prefix="gate_self_env_") as tmp:
            tmp = Path(tmp)
            work, copy, known = tmp / "out" / "work", tmp / "copy", tmp / "excluded_anchors.txt"
            for d in (work, copy, work.parent / E.BASELINE_DIR / "repo"):   # 기준 사본이 있으면 clone 을 건너뛴다
                d.mkdir(parents=True)
            known.write_bytes(b"900000000101\n")
            # 🔴 probe 줄에 경로를 싣지 않는다 — 관문이 «걸린 시간» 꼴(숫자 뒤 s)의 줄을 버리던 때, 임시 폴더 이름이
            #    그렇게 끝나면(`…6s`) 사본 쪽 줄이 사라져 이 시험이 흔들렸다(2026-12-01 · 이름 5만 개에 0.76%).
            #    같은 날 Q-539 (5) 가 «값만 지우게» 좁혔다 — 경로를 안 싣는 것은 그대로 둔다
            probe = [sys.executable, "-c",
                     f"import os, sys; print('KD=' + ('given' if os.environ.get('{E.KNOWN_DEAD_ENV}') == sys.argv[1] else 'other'))",
                     str(known)]
            with unittest.mock.patch.object(E, "SELF_CHECKS", {"probe": probe}):
                given = E.gate_self(tmp, copy, work, RULES, known)
                report = (work / "self_check.txt").read_text(encoding="utf-8")
                without = E.gate_self(tmp, copy, work, RULES)
        self.assertFalse(given.ok, "사본만 목록을 받았다면 사본에만 있는 줄이 하나 생겨야 한다")
        self.assertEqual(report.count("KD="), 1, report)
        self.assertIn("KD=given", report, "사본 검사가 목록 경로를 받지 못했다")
        self.assertTrue(without.ok, "목록을 주지 않았는데 두 쪽의 환경이 갈렸다")


def _git_ok(cwd: Path, *args: str) -> bool:
    return subprocess.run(["git", *args], cwd=str(cwd), capture_output=True).returncode == 0


class TestVerify(unittest.TestCase):
    """1겹 검증 `--verify` — 받은 그대로 이 장치에서 돈다([SDD_deploy §14.7]<!--r153899241775--> · Phase 6).

    🔴 실제 배포기 · 적용기는 여기서 돌리지 않는다 — 시험이 이 저장소나 실제 홈에 무엇을 쓰면 안 된다.
       여기서 굳히는 것은 «격리» 의 부품이다. 실제 스테이징으로 한 번 도는 것은 public_release 차례 19 의 3 이 잰다.
    """

    def test_home_is_redirected_for_both_platforms(self):
        with tempfile.TemporaryDirectory() as d:
            env = E.verify_env(Path(d))
            self.assertEqual(env["USERPROFILE"], d)   # Windows 의 배포기 · 적용기가 읽는다
            self.assertEqual(env["HOME"], d)          # macOS · Linux 의 pwsh 가 읽는다
            self.assertIn("PATH", env)

    def test_real_user_modules_stay_visible(self):
        """🔴 macOS · Linux 의 pwsh 사용자 모듈은 홈 아래다 — 가짜 홈에서도 실제 홈의 모듈을 찾는다(2026-10-28 Mac 회차)."""
        with tempfile.TemporaryDirectory() as d:
            real, fake = Path(d) / "real", Path(d) / "fake"
            mods = real / ".local" / "share" / "powershell" / "Modules"
            mods.mkdir(parents=True)
            fake.mkdir()
            with unittest.mock.patch.dict(os.environ, {"PSModulePath": "/opt/shared"}, clear=False):
                os.environ.pop("XDG_DATA_HOME", None)
                env = E.verify_env(fake, real)
            keys = [k for k in env if k.upper() == "PSMODULEPATH"]
            self.assertEqual(len(keys), 1)                # 대소문자만 다른 키를 하나 더 만들지 않는다
            parts = env[keys[0]].split(os.pathsep)
            self.assertEqual(parts[0], str(mods))          # 실제 홈의 모듈이 먼저
            self.assertIn("/opt/shared", parts)           # 원래 값은 그대로 남는다
            self.assertEqual(env["HOME"], str(fake))      # 홈은 여전히 가짜

    def test_no_user_module_dir_leaves_module_path_alone(self):
        """그 폴더가 없으면(Windows 등) 아무것도 더하지 않는다."""
        with tempfile.TemporaryDirectory() as d:
            real, fake = Path(d) / "real", Path(d) / "fake"
            real.mkdir()
            fake.mkdir()
            with unittest.mock.patch.dict(os.environ, {"PSModulePath": "/opt/shared"}, clear=False):
                os.environ.pop("XDG_DATA_HOME", None)
                env = E.verify_env(fake, real)
            vals = [v for k, v in env.items() if k.upper() == "PSMODULEPATH"]
            self.assertEqual(vals, ["/opt/shared"])

    def test_cli_skeleton_mirrors_only_what_exists_and_copies_no_files(self):
        with tempfile.TemporaryDirectory() as d:
            real, fake = Path(d) / "real", Path(d) / "fake"
            (real / ".codex").mkdir(parents=True)
            (real / ".codex" / "AGENTS.md").write_text("개인 지침", encoding="utf-8")
            fake.mkdir()
            made = E.mirror_cli_homes(real, fake)
            self.assertIn(".codex", made)
            self.assertTrue((fake / ".codex").is_dir())
            self.assertEqual(list((fake / ".codex").iterdir()), [])          # 뼈대만 — 내용은 옮기지 않는다
            self.assertFalse((fake / ".gemini" / "config" / "plugins").exists())   # 실제 홈에 없으면 안 만든다

    def test_real_home_fingerprint_moves_only_when_touched(self):
        with tempfile.TemporaryDirectory() as d:
            home = Path(d)
            (home / ".claude").mkdir()
            (home / ".claude" / "settings.json").write_text("{}", encoding="utf-8")
            before = E.home_snapshot(home)
            self.assertEqual(before, E.home_snapshot(home))                  # 손대지 않으면 같다
            (home / ".claude" / "settings.json").write_text('{"x": 1}', encoding="utf-8")
            self.assertNotEqual(before, E.home_snapshot(home))               # 배포기 · 적용기가 쓰는 자리가 바뀌면 다르다

    def test_required_packages_are_in_the_install_guide(self):
        """도구가 빈 가상환경에 까는 것과 설치 안내가 적은 것이 갈리지 않는다 — 갈리면 받은 사람이 못 깐다."""
        guide = (Path(__file__).resolve().parent.parent / "documents" / "Guide" / "install.md").read_text(
            encoding="utf-8").lower()
        for pkg in E.REQUIRED_PY:
            self.assertIn(pkg.lower(), guide, pkg)

    # ── 1겹도 뺀 닻 목록을 넘긴다 — 설계 [SDD_deploy §14.7]<!--r153899241775--> (2026-11-30 · Q-375 · Phase 17) ──
    def test_known_dead_list_from_an_exported_copy(self):
        with tempfile.TemporaryDirectory() as d:
            run = Path(d) / "20261130-000000_export"
            (run / "copy").mkdir(parents=True)
            (run / E.EXCLUDED_ANCHORS).write_bytes(b"900000000101\n")
            got, note = E._verify_known_dead(Path(d) / "clone", str(run / "copy"), Path(d) / "dest.txt")
            self.assertEqual(got, run / E.EXCLUDED_ANCHORS, note)

    def test_known_dead_list_from_history_map_of_the_remote(self):
        with tempfile.TemporaryDirectory() as d:
            d = Path(d)
            src, bare, clone = d / "src", d / "remote.git", d / "clone"
            src.mkdir()
            _git(src, "init", "-q", "-b", "main")
            (src / "a.md").write_text("a\n", encoding="utf-8")
            _git(src, "add", "-A")
            _git(src, "-c", "user.name=t", "-c", "user.email=t@example.invalid", "commit", "-qm", "a")
            _git(src, "checkout", "-q", "--orphan", E.HISTORY_MAP)
            _git(src, "rm", "-rqf", ".")
            (src / E.EXCLUDED_ANCHORS).write_bytes(b"900000000101\n900000000102\n")
            _git(src, "add", "-A")
            _git(src, "-c", "user.name=t", "-c", "user.email=t@example.invalid", "commit", "-qm", "map")
            subprocess.run(["git", "clone", "-q", "--bare", str(src), str(bare)], check=True, capture_output=True)
            subprocess.run(["git", "clone", "-q", str(bare), str(clone)], check=True, capture_output=True)
            got, note = E._verify_known_dead(clone, str(bare), d / "dest.txt")
            self.assertEqual(got, d / "dest.txt", note)
            self.assertEqual(got.read_bytes(), b"900000000101\n900000000102\n")

    def test_known_dead_list_missing_says_why(self):
        # 못 구하면 조용히 건너뛰지 않는다 — «넘겼다» 와 «못 넘겼다» 가 같은 얼굴이 되지 않게 까닭을 돌려준다
        with tempfile.TemporaryDirectory() as d:
            d = Path(d)
            src = d / "src"
            src.mkdir()
            _git(src, "init", "-q", "-b", "main")
            (src / "a.md").write_text("a\n", encoding="utf-8")
            _git(src, "add", "-A")
            _git(src, "-c", "user.name=t", "-c", "user.email=t@example.invalid", "commit", "-qm", "a")
            clone = d / "clone"
            subprocess.run(["git", "clone", "-q", str(src), str(clone)], check=True, capture_output=True)
            got, note = E._verify_known_dead(clone, str(src), d / "dest.txt")
            self.assertIsNone(got)
            self.assertIn(E.HISTORY_MAP, note)

    def test_verify_hands_the_list_only_to_the_tests_step(self):
        calls = []

        def fake_run(cmd, *a, **kw):
            calls.append((cmd, kw.get("env")))
            return subprocess.CompletedProcess(cmd, 0, "", "")

        with tempfile.TemporaryDirectory() as d:
            known = Path(d) / "known.txt"
            known.write_bytes(b"900000000101\n")
            rules = E.Rules(noreply=NOREPLY, emails=[], replace=[], remote="https://example.invalid/r.git")
            with unittest.mock.patch.object(E.subprocess, "run", side_effect=fake_run), \
                    unittest.mock.patch.object(E, "prepare_clone", return_value=False), \
                    unittest.mock.patch.object(E, "_verify_known_dead", return_value=(known, "note-from")):
                E.verify(rules, Path(d) / "out")
            tests_log = next((Path(d) / "out" / E.VERIFY_DIR / "logs").glob("*_tests.txt")).read_text(encoding="utf-8")
        envs = {("pytest" if "pytest" in cmd else "check_all" if any("check_all" in c for c in cmd) else ""): env
                for cmd, env in calls}
        self.assertEqual(envs["pytest"].get(E.KNOWN_DEAD_ENV), str(known), "시험 단계가 목록을 받지 못했다")
        self.assertNotEqual(envs["check_all"].get(E.KNOWN_DEAD_ENV), str(known), "검사 단계까지 목록을 받았다")
        self.assertIn("note-from", tests_log, "목록을 어디서 구했는지 시험 로그에 남지 않았다")

    def test_verify_needs_a_source(self):
        with tempfile.TemporaryDirectory() as d:
            rules = E.Rules(noreply=NOREPLY, emails=[], replace=[])        # 공개용 원격도 --source 도 없다
            with self.assertRaises(SystemExit):
                E.verify(rules, Path(d) / "out")

    def test_clone_follows_the_install_guides_first_step(self):
        """설치 안내가 «최초 1회» 시키는 견본 복사를 밟는다 — 안 밟으면 Codex 가 기본값(꺼짐)으로 빠져 그쪽 배포를 못 잰다."""
        with tempfile.TemporaryDirectory() as d:
            clone = Path(d)
            (clone / "local.config.example.yaml").write_text("clis:\n  codex:\n    enabled: true\n", encoding="utf-8")
            self.assertTrue(E.prepare_clone(clone))
            self.assertIn("enabled: true", (clone / "local.config.yaml").read_text(encoding="utf-8"))
            (clone / "local.config.yaml").write_text("# 사람이 고친 것\n", encoding="utf-8")
            self.assertFalse(E.prepare_clone(clone))                                   # 이미 있으면 덮지 않는다
            self.assertEqual((clone / "local.config.yaml").read_text(encoding="utf-8"), "# 사람이 고친 것\n")

    def test_pwsh_steps_log_in_utf8(self):
        """🔴 한국어 Windows 의 콘솔 기본(cp949)으로 찍히면 로그의 한글이 깨진다(2026-10-27 첫 실행)."""
        cmd = E.pwsh_cmd(Path("C:/x/it's/install.ps1"), "-Validate")
        self.assertEqual(cmd[:3], ["pwsh", "-NoProfile", "-Command"])
        self.assertIn("[Console]::OutputEncoding", cmd[3])
        self.assertIn("'C:/x/it''s/install.ps1' -Validate", cmd[3].replace("\\", "/"))   # 작은따옴표는 겹쳐 쓴다

    def test_clone_is_named_after_the_public_repo(self):
        """🔴 공개 뒤에는 원격이 아니라 «보내기 전 사본»(`<out>/copy`)을 잰다 — 그래도 폴더 이름은 공개 저장소 이름이다."""
        rules = E.Rules(noreply=NOREPLY, emails=[], replace=[], remote="https://example.com/o/ai-vv-dev.git")
        self.assertEqual(E.clone_name(rules, "C:/tmp/out/copy"), "ai-vv-dev")
        self.assertEqual(E.clone_name(E.Rules(noreply=NOREPLY, emails=[], replace=[]), "C:/tmp/x/my-repo.git"),
                         "my-repo")



class TestBaselineReuseAndRetry(unittest.TestCase):
    """공개본 자체 관문의 기준 결과 다시 쓰기 · 흔들린 관문만 다시 돌기(Q-539 (2) · (4) · [SDD_deploy §14.5]<!--r278285981390-->)."""

    def setUp(self):
        self._td = tempfile.TemporaryDirectory(prefix="gate_reuse_")
        self.tmp = Path(self._td.name)
        self.work, self.copy = self.tmp / "out" / "work", self.tmp / "out" / "copy"
        for d in (self.work, self.copy, self.work.parent / E.BASELINE_DIR / "repo"):
            d.mkdir(parents=True)
        self.cache = self.tmp / "cache"
        self.probe = [sys.executable, "-c", "print('같은 줄')"]

    def tearDown(self):
        self._td.cleanup()

    def _gate(self, reuse: bool):
        cwds = []
        real = E.subprocess.run

        def spy(cmd, **kw):
            if cmd == self.probe:
                cwds.append(Path(kw["cwd"]).name)
            return real(cmd, **kw)

        with unittest.mock.patch.object(E, "SELF_CHECKS", {"probe": self.probe}), \
                unittest.mock.patch.object(E, "baseline_cache_dir", return_value=self.cache), \
                unittest.mock.patch.object(E.subprocess, "run", side_effect=spy):
            g = E.gate_self(self.tmp, self.copy, self.work, RULES, reuse=reuse)
        return g, cwds

    def test_no_out_root_means_no_reuse(self):
        self.assertIsNone(E.baseline_cache_dir(self.tmp, RULES))

    def test_first_run_writes_the_raw_baseline_then_reuses_it(self):
        g, cwds = self._gate(reuse=True)
        self.assertTrue(g.ok)
        self.assertEqual(sorted(cwds), ["copy", "repo"], "처음에는 두 쪽 다 돈다")
        self.assertTrue((self.cache / "probe.txt").is_file(), "기준 쪽 날 출력을 남기지 않았다")
        g, cwds = self._gate(reuse=True)
        self.assertTrue(g.ok)
        self.assertEqual(cwds, ["copy"], "같은 열쇠인데 기준 쪽을 다시 돌았다")
        self.assertIn("probe", (self.work / "self_check.txt").read_text(encoding="utf-8"))

    def test_push_does_not_reuse(self):
        self._gate(reuse=True)
        _, cwds = self._gate(reuse=False)
        self.assertEqual(sorted(cwds), ["copy", "repo"], "--push 인데 기준 결과를 다시 썼다")

    def test_environment_fingerprint_leaves_rules_out(self):
        """규칙은 열쇠 밖이다 — 날 출력을 두고 견줄 때 건다(계획 물음 3)."""
        src = Path(E.__file__).read_text(encoding="utf-8")
        body = src[src.index("def env_fingerprint"):src.index("def baseline_cache_dir")]
        self.assertNotIn("rules", body.split('"""', 2)[2])

    # ── --retry ──
    def _record(self, source: str, fp: str, gates: dict) -> None:
        import json
        (self.work / E.GATES_RECORD).write_text(json.dumps({"source": source, "fingerprint": fp, "gates": gates}),
                                                encoding="utf-8")

    def _retry(self, source_now: str, fp_now: str):
        import argparse
        import io
        from contextlib import redirect_stdout
        called = []

        def gate(key, ok=True):
            def f(*a, **k):
                called.append(key)
                return E.Gate(key, ok)
            return f

        a = argparse.Namespace(no_self=False, push=False)
        buf = io.StringIO()
        with unittest.mock.patch.object(E, "_git", return_value=source_now + "\n"), \
                unittest.mock.patch.object(E, "gate_secrets", gate("secrets")), \
                unittest.mock.patch.object(E, "gate_personal", gate("personal")), \
                unittest.mock.patch.object(E, "gate_anchors", gate("anchors")), \
                unittest.mock.patch.object(E, "gate_self", gate("self")), \
                unittest.mock.patch.object(E, "gate_review", gate("review")), \
                unittest.mock.patch.object(E, "origin_map", return_value={}), redirect_stdout(buf):
            rc = E.retry(a, self.tmp, self.tmp / "out", RULES, fp_now)
        return rc, called, buf.getvalue()

    def test_retry_reruns_only_the_failed_gate(self):
        self._record("a" * 40, "fp", {"secrets": True, "personal": True, "anchors": True, "self": False, "review": True})
        rc, called, out = self._retry("a" * 40, "fp")
        self.assertEqual(rc, 0)
        self.assertEqual(called, ["self"], "통과한 관문까지 다시 돌았다")
        self.assertIn(MA.rendered("export.retry_kept"), out)

    def test_retry_refuses_another_source_or_rules(self):
        self._record("a" * 40, "fp", {"self": False})
        for src, fp in (("b" * 40, "fp"), ("a" * 40, "other")):
            rc, called, _ = self._retry(src, fp)
            self.assertEqual((rc, called), (1, []), (src, fp))

    def test_retry_cannot_be_combined_with_push(self):
        argv = ["export_public.py", "--repo", str(self.tmp), "--retry", str(self.tmp / "out"), "--push"]
        with unittest.mock.patch.object(sys, "argv", argv), self.assertRaises(SystemExit) as cm:
            E.main()
        self.assertEqual(str(cm.exception), MA.rendered("export.retry_push_refused"))


if __name__ == "__main__":
    unittest.main()
