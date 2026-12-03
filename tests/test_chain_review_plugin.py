"""검토 화면(Chain Review) 플러그인의 엔진 시험을 회귀 한 입구에 들인다 — 설계 030 §5.5.12 (DD-SK-13).

엔진 시험은 `node --test` 로 빌드 없이 돈다(npm 꾸러미가 필요 없다).
`check_all` 13단계는 pytest 만 부르므로 이 고리가 그것을 부르고 결과를 맞댄다.
🔴 Node 가 없거나 22.18 보다 낮으면 까닭을 적고 건너뛴다 — 회귀를 깨지 않는다.
🔴 «사슬 문서» 의 거르기 값은 문서 검사기의 `CHAIN_TYPES` 와 같아야 한다 — 두 언어라 두 벌을 여기서 맞댄다.
"""
import re
import shutil
import subprocess
import sys
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO / "scripts"))
import check_docs  # noqa: E402

PLUGIN = REPO / "obsidian" / "chain-review"
ENGINE_TEST = PLUGIN / "test" / "engine.test.ts"
COLLECT_TS = PLUGIN / "src" / "engine" / "collect.ts"
NODE_MIN = (22, 18)


def node_version():
    node = shutil.which("node")
    if not node:
        return None
    try:
        out = subprocess.run([node, "--version"], capture_output=True, text=True, timeout=30).stdout
    except (OSError, subprocess.SubprocessError):
        return None
    m = re.match(r"v(\d+)\.(\d+)", out.strip())
    return (int(m.group(1)), int(m.group(2))) if m else None


NODE = node_version()
HAS_NODE = NODE is not None and NODE >= NODE_MIN
HAS_GIT = shutil.which("git") is not None


class ChainTypesMatch(unittest.TestCase):
    def test_engine_chain_types_equal_check_docs(self):
        text = COLLECT_TS.read_text(encoding="utf-8")
        m = re.search(r"export const CHAIN_TYPES[^=]*=\s*new Set\(\[([^\]]*)\]\)", text)
        self.assertIsNotNone(m, "collect.ts 에서 CHAIN_TYPES 를 못 찾았다")
        engine = set(re.findall(r'"([^"]+)"', m.group(1)))
        self.assertEqual(engine, set(check_docs.CHAIN_TYPES))


VIEW_TS = PLUGIN / "src" / "view.ts"
MAIN_TS = PLUGIN / "src" / "main.ts"


class PopoutSafe(unittest.TestCase):
    """새 창(pop-out)에서도 보기가 서는가 — 화면 코드라 엔진 시험 밖이므로 글자로 잰다(설계 DD-SK-13 7차 · Q-466).

    플러그인의 `window` 는 늘 본 창이다 — 새 창의 잎에서 본 창의 타이머 · 관찰자를 쓰지 않는다.
    열 때는 늦게 불러오는 잎을 불러와 앞에 세우고, 열지 못하면 그 잎에 까닭을 보인다.
    """

    def test_view_uses_leaf_window_not_global(self):
        text = VIEW_TS.read_text(encoding="utf-8")
        for bad in ("window.setInterval", "window.clearInterval", "new ResizeObserver("):
            self.assertNotIn(bad, text, f"view.ts 가 본 창 전역 `{bad}` 를 쓴다 — this.win(잎의 창)에서 만든다")
        self.assertIn("containerEl.win", text)

    def test_open_view_loads_and_focuses_the_leaf(self):
        text = MAIN_TS.read_text(encoding="utf-8")
        m = re.search(r"async openView\([^)]*\)[^{]*\{(.*?)\n  \}", text, re.S)
        self.assertIsNotNone(m, "main.ts 에서 openView 를 못 찾았다")
        body = m.group(1)
        for need in ("getLeavesOfType", "await ws.revealLeaf", "loadIfDeferred", "setActiveLeaf"):
            self.assertIn(need, body, f"openView 에 `{need}` 가 없다")

    def test_on_open_shows_failure_and_traces(self):
        text = VIEW_TS.read_text(encoding="utf-8")
        m = re.search(r"async onOpen\(\)[^{]*\{(.*?)\n  \}", text, re.S)
        self.assertIsNotNone(m, "view.ts 에서 onOpen 을 못 찾았다")
        body = m.group(1)
        self.assertIn("catch", body)
        self.assertIn("chain_review.view_open_failed", body)  # 이름을 단언한다 — 문장은 사전이 갖는다(DD-SK-15)
        self.assertIn('this.trace("onOpen")', body)
        self.assertRegex(text, r"console\.info\(`\[chain-review\] \$\{what\} · \$\{where\} · \$\{id\}`\)")

    def test_navigation_only_in_popout_judged_per_call(self):
        """새 창에서만 «지금 탭으로 쓸 수 있는 탭» 이다 — 창은 부를 때마다 잎이 든 창으로 가린다(Q-467).

        다른 플러그인이 `getLeaf(false)` 를 부르면 Obsidian 은 지금 탭이 쓸 수 없는 탭일 때
        같은 창(`getContainer()`)에서 찾고 없으면 빈 탭을 만든다 — 같은 자로 가린다.
        """
        text = VIEW_TS.read_text(encoding="utf-8")
        self.assertRegex(text, r'Object\.defineProperty\(this, "navigation", \{[^}]*get: \(\) => this\.inPopout\(\)')
        m = re.search(r"private inPopout\(\)[^{]*\{(.*?)\n  \}", text, re.S)
        self.assertIsNotNone(m, "view.ts 에 inPopout() 이 없다")
        body = m.group(1)
        self.assertIn("getContainer", body)
        self.assertIn("rootSplit", body)
        t = re.search(r"private trace\([^)]*\)[^{]*\{(.*?)\n  \}", text, re.S)
        self.assertIsNotNone(t, "view.ts 에서 trace 를 못 찾았다")
        self.assertIn("this.inPopout()", t.group(1), "흔적 줄도 같은 자로 창을 가린다")
        self.assertNotIn("containerEl.win === window", text)


@unittest.skipUnless(HAS_NODE, f"Node {NODE_MIN[0]}.{NODE_MIN[1]} 이상이 없다(있는 것: {NODE}) — 엔진 시험을 건너뛴다")
@unittest.skipUnless(HAS_GIT, "git 이 없다 — 엔진 시험은 진짜 git 저장소를 심는다")
class EngineTests(unittest.TestCase):
    def test_node_engine_tests_pass(self):
        proc = subprocess.run(
            ["node", "--test", "--test-reporter=tap", str(ENGINE_TEST.relative_to(REPO))],   # 🔴 Node 23 부터 파이프에서도 기본이 spec 꼴이다(2026-11-30 Mac 회차 · Node 24)
            cwd=REPO,
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
            timeout=600,
        )
        tail = "\n".join((proc.stdout + proc.stderr).splitlines()[-40:])
        self.assertEqual(proc.returncode, 0, tail)
        self.assertRegex(proc.stdout, r"# fail 0")
        passed = re.search(r"# pass (\d+)", proc.stdout)
        self.assertTrue(passed and int(passed.group(1)) > 0, tail)


class BordersAndTimers(unittest.TestCase):
    """2026-11-25 손 확인(286) 결함 둘 — 화면을 돌리지 못해 소스를 읽어 단언한다(Obsidian 이 시험에 없다)."""

    def test_every_border_takes_focus_on_press(self):
        """누른 경계에 초점이 가야 화살표 키가 듣는다 — preventDefault 만 두면 초점이 가지 않는다."""
        text = VIEW_TS.read_text(encoding="utf-8")
        borders = text.count('setAttr("role", "separator")')
        self.assertGreaterEqual(borders, 3, "경계 셋(나무 · 이력 · 좌우 두 칸)")
        self.assertEqual(text.count("handle.focus();"), borders, "경계마다 누를 때 초점을 준다")

    def test_sizes_follow_the_window_the_leaf_is_in(self):
        """창 폭이 바뀌면 두 칸 경계선이 따라온다(2026-11-25 결함) — 크기 감시를 몸통이 든 창의 것으로 · onResize 로도."""
        text = VIEW_TS.read_text(encoding="utf-8")
        m = re.search(r"\n  onResize\(\): void \{(.*?)\n  \}", text, re.S)
        self.assertIsNotNone(m, "Obsidian 이 잎의 크기가 바뀔 때 부르는 onResize 가 있다")
        self.assertIn("this.relayout()", m.group(1))
        self.assertIn("this.watchSize()", m.group(1))
        self.assertIn("body.ownerDocument.defaultView", text, "크기 감시는 몸통이 지금 든 창의 것으로 만든다")
        self.assertNotIn("new this.win.ResizeObserver", text)
        tree = re.search(r"private applyTreeWidth\(.*?\n  \}", text, re.S)
        self.assertIn("this.relayoutDiff()", tree.group(0), "나무 경계를 옮기면 diff 쪽 경계 · 색 표시도 다시 놓는다")

    def test_reading_timer_is_cleared_where_it_started(self):
        """진행 표시 타이머는 건 창에서 푼다 — 잎이 새 창으로 옮겨져도(«읽는 중 5/4 · …초» 가 멈추지 않던 결함)."""
        text = VIEW_TS.read_text(encoding="utf-8")
        self.assertIn("new OwnedInterval()", text)
        self.assertNotIn("this.win.setInterval", text)
        self.assertNotIn("this.win.clearInterval", text)


class InlineKindsDrawn(unittest.TestCase):
    """꾸민 꼴의 인라인 마디는 정해진 요소로만 그린다(설계 DD-SK-18) — 취소선 마디는 <del> 로(2026-12-03 Q-555).

    엔진 시험은 마디를 만드는 데까지만 본다 — 그리는 쪽은 Obsidian 이 시험에 없어 소스를 읽어 단언한다.
    """

    def test_every_wrapping_kind_is_drawn_as_its_fixed_element(self):
        text = VIEW_TS.read_text(encoding="utf-8")
        for kind, element in (("strong", "strong"), ("em", "em"), ("del", "del")):
            self.assertRegex(
                text,
                rf'x\.k === "{kind}"\) this\.drawInline\(parent\.createEl\("{element}"\), x\.children',
                f"«{kind}» 마디는 <{element}> 로 그리고 안쪽을 다시 그린다",
            )


DEPLOY =REPO / "install" / "deploy_obsidian_plugin.ps1"
PWSH = shutil.which("pwsh")


@unittest.skipUnless(PWSH, "pwsh 가 없다 — 배포 스크립트는 PowerShell 7 로 돈다")
class DeployNotices(unittest.TestCase):
    """배포 안내는 사전에서 이름으로 — 언어는 설치 안내와 같은 길(-Language · 없으면 영어 · DD-SK-13 · DD-TM-14)."""

    def _run(self, *extra: str) -> str:
        import tempfile
        with tempfile.TemporaryDirectory(prefix="cr_vault_") as tmp:
            (Path(tmp) / ".obsidian").mkdir()
            cmd = f"[Console]::OutputEncoding = [Text.Encoding]::UTF8; & '{DEPLOY}' -Vault '{tmp}' -SkipBuild -WhatIf {' '.join(extra)}"
            r = subprocess.run([PWSH, "-NoProfile", "-NonInteractive", "-Command", cmd],
                               capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=300)
            self.assertEqual(r.returncode, 0, r.stderr[-2000:])
            self.assertFalse(any((Path(tmp) / ".obsidian").iterdir()), "-WhatIf 는 보관함에 아무것도 놓지 않는다")
            return r.stdout

    def test_korean_and_english_come_from_the_catalog(self):
        import display_language as DL
        for lang in ("ko", "en"):
            out = self._run("-Language", lang)
            book = DL.catalog(lang)
            for name in ("deploy_obsidian.where", "deploy_obsidian.done"):
                self.assertIn(book[name], out, f"{lang}: {name}")

    def test_no_language_means_english(self):
        import display_language as DL
        self.assertIn(DL.catalog("en")["deploy_obsidian.done"], self._run())

    def test_no_korean_sentence_left_in_the_code(self):
        """주석 · 도움말 밖에 한글 문장이 남지 않았다 — 안내는 사전이 갖는다."""
        text = DEPLOY.read_text(encoding="utf-8")
        body = re.sub(r"<#.*?#>", "", text, flags=re.S)
        code = [l for l in body.splitlines() if not l.lstrip().startswith("#")]
        left = [l for l in code if re.search(r"[가-힣]", l.split(" #", 1)[0])]
        self.assertEqual(left, [], "\n".join(left))


STYLES_CSS = PLUGIN / "styles.css"


class ChoosingAndCopying(unittest.TestCase):
    """오른쪽 세 탭의 글을 고르고 복사한다 — 설계 DD-SK-13 · Phase 300(2026-11-26 사람 «… (선택, 복사, 붙여 넣기 안됨)»).

    Obsidian 은 `body` 의 고르기를 끄고 자기 보기만 다시 연다 — 화면을 돌리지 못해 소스를 읽어 단언한다.
    """

    def rule(self, css: str, selector_part: str) -> str:
        """`selector_part` 를 고르개에 품은 첫 규칙의 본문."""
        for m in re.finditer(r"([^{}]+)\{([^{}]*)\}", css):
            if selector_part in m.group(1):
                return m.group(2)
        self.fail(f"{selector_part} 를 고르는 규칙이 없다")

    def test_three_tab_bodies_take_a_choice(self):
        css = STYLES_CSS.read_text(encoding="utf-8")
        body = self.rule(css, ".cr-diff, .cr-progress, .cr-queue")
        self.assertRegex(body, r"(?<!-)user-select:\s*text")
        self.assertRegex(body, r"-webkit-user-select:\s*text")

    def test_shown_marks_stay_out_of_a_copy(self):
        """줄 번호 · 숨은번호 # · 덩어리 머리 · 목록 표지 · 알림 종류 · 머리 줄 · 안내 글 · 경계는 고를 수 없다."""
        css = STYLES_CSS.read_text(encoding="utf-8")
        m = re.search(r":is\(\.cr-diff, \.cr-progress, \.cr-queue\) :is\(([^)]*)\)\s*\{([^{}]*)\}", css)
        self.assertIsNotNone(m, "세 탭 안의 표시 요소를 고르는 규칙")
        marks = {x.strip() for x in m.group(1).split(",")}
        for cls in (".cr-no", ".cr-anchor", ".cr-hunk", ".cr-r-mark", ".cr-r-callout-kind", ".cr-diff-head", ".cr-note", ".cr-empty"):
            self.assertIn(cls, marks)
        self.assertRegex(m.group(2), r"(?<!-)user-select:\s*none")

    def test_side_by_side_chooses_in_the_started_column(self):
        """좌우 나란히는 시작한 칸 쪽만 — 누른 칸을 표시하고, 반대 칸을 고를 수 없게 한다(원문 보기 · 꾸민 꼴 둘 다)."""
        css = STYLES_CSS.read_text(encoding="utf-8")
        old = self.rule(css, ".cr-diff.cr-pick-old")
        self.assertRegex(old, r"(?<!-)user-select:\s*none")
        self.assertRegex(css, r"\.cr-pick-old :is\(\.cr-split > \.cr-cell:nth-child\(even\), \.cr-r-split > :nth-child\(2\)\)")
        self.assertRegex(css, r"\.cr-pick-new :is\(\.cr-split > \.cr-cell:nth-child\(odd\), \.cr-r-split > :nth-child\(1\)\)")
        text = VIEW_TS.read_text(encoding="utf-8")
        self.assertIn('this.diffEl.addEventListener("mousedown", (e) => this.pickColumn(e))', text)
        m = re.search(r"\n  private pickColumn\(e: MouseEvent\): void \{(.*?)\n  \}", text, re.S)
        self.assertIsNotNone(m)
        self.assertIn('toggleClass("cr-pick-old"', m.group(1))
        self.assertIn('toggleClass("cr-pick-new"', m.group(1))

    def test_the_view_writes_no_clipboard_and_takes_no_paste(self):
        """복사는 브라우저가 한다 — 화면은 클립보드에 쓰지 않고 복사 · 붙여 넣기 사건을 받지 않는다."""
        src = "\n".join(p.read_text(encoding="utf-8") for p in (PLUGIN / "src").rglob("*.ts"))
        for word in ("clipboardData", "navigator.clipboard", '"copy"', '"cut"', '"paste"', "contenteditable", "contentEditable"):
            self.assertNotIn(word, src)


if __name__ == "__main__":
    unittest.main()
