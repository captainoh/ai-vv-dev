"""Tag Peek 편집기 plugin 을 회귀 한 입구에 들인다 — 설계 050 §16 (DD-TT-14).

plugin 은 빌드 없는 `main.js` 하나라 원본이 곧 보관함에 놓이는 파일이다.
원본에 딸린 검사 도구(`tools/logic_check.js`)가 해석기를 Obsidian 없이 돌린다 — 이 고리가 그것을 부르고 결과를 맞댄다.
🔴 시험 루트는 저장소의 추적 문서에서 시험 자료(`tests/`)를 뺀 사본이다 — 검사 도구의 고정 기준(그래프 크기 등)은
   작은 보관함으로 서지 않고, 저장소 전체는 `tests/` 가 일부러 베낀 닻이 «번호 충돌» 로, `documents/` 만은
   `profiles/` 의 닻을 못 찾는 것으로 깬다(2026-11-24 실측).
🔴 Node 가 없거나 22 보다 낮으면 까닭을 적고 건너뛴다 — 회귀를 깨지 않는다.
"""
import json
import os
import re
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
PLUGIN = REPO / "obsidian" / "tag-peek"
MAIN_JS = PLUGIN / "main.js"
LOGIC_CHECK = PLUGIN / "tools" / "logic_check.js"
DEPLOY = REPO / "install" / "deploy_obsidian_plugin.ps1"
NODE_MIN = (22, 0)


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
NODE_REASON = f"Node {NODE_MIN[0]} 이상이 없다(있는 것: {NODE}) — 해석기 시험을 건너뛴다"
KNOWN_DEAD_ENV = "TAG_PEEK_KNOWN_DEAD"   # 공개본 내보내기가 넘기는 뺀 닻 목록(tools/known_dead.js)


def copy_tracked_docs(root: Path) -> int:
    """저장소의 추적 문서에서 시험 자료(`tests/`)를 뺀 사본을 root 에 만든다 — 옮긴 파일 수."""
    files = subprocess.run(["git", "ls-files", "-z", "--", "*.md"], cwd=REPO,
                           capture_output=True, check=True, timeout=120).stdout.decode("utf-8").split("\0")
    n = 0
    for f in files:
        src = REPO / f
        if not f or f.startswith("tests/") or not src.is_file():
            continue
        dst = root / f
        dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(src, dst)
        n += 1
    return n


def run_logic_check(root: Path, env: dict) -> tuple[int, str]:
    r = subprocess.run(["node", str(LOGIC_CHECK), "--plugin", str(MAIN_JS), "--root", str(root)],
                       capture_output=True, timeout=600, cwd=str(root), env=env)
    return r.returncode, r.stdout.decode("utf-8", errors="replace") + r.stderr.decode("utf-8", errors="replace")


class TagPeekShapeTest(unittest.TestCase):
    """Node 없이도 도는 꼴 확인."""

    def test_manifest_id_and_desktop_flag(self):
        m = json.loads((PLUGIN / "manifest.json").read_text(encoding="utf-8"))
        self.assertEqual(m["id"], "tag-peek", "id 는 폴더 이름과 원본 코드의 캐시 경로가 쓰는 tag-peek 이어야 한다")
        self.assertIs(m["isDesktopOnly"], False, "manifest 값은 원본 그대로다")

    def test_versions_has_manifest_version(self):
        m = json.loads((PLUGIN / "manifest.json").read_text(encoding="utf-8"))
        v = json.loads((PLUGIN / "versions.json").read_text(encoding="utf-8"))
        self.assertIn(m["version"], v, "versions.json 이 manifest 의 판을 가져야 한다")

    def test_cache_path_matches_id(self):
        src = MAIN_JS.read_text(encoding="utf-8")
        self.assertIn('".obsidian/plugins/tag-peek/index-cache.json"', src, "캐시 경로가 id 와 맞아야 한다")

    def test_new_windows_get_the_same_listeners(self):
        # 설계 DD-TT-14 «새 창(pop-out)에서도 같다» — 창이 열릴 때 그 창 문서에도 위임 리스너를 걸고,
        # 팝업은 가리킨 참조가 든 창에 붙인다. 본 창의 리스너는 그대로다.
        src = MAIN_JS.read_text(encoding="utf-8")
        self.assertIn('this.app.workspace.on("window-open"', src)
        self.assertRegex(src, r"hookWindow\(win\)\s*\{[\s\S]*registerDomEvent\(doc, \"mouseover\"")
        self.assertIn("const document = node.ownerDocument || window.document;", src)
        self.assertIn('this.registerDomEvent(document, "mouseover", (ev) => this.onHover(ev), true);', src)

    def test_sibling_review_screen_entry_is_attach_with_num(self):
        # 설계 DD-TT-14 — 형제 검토 화면은 이름으로 찾아 attach(요소, {num}) 하나로 부른다(검토 화면 view.ts 와 맞댄다)
        src = MAIN_JS.read_text(encoding="utf-8")
        self.assertRegex(src, r"\n  attach\(node, ref\) \{\n    node\.classList\.add\(REF_CLASS\);\n    node\.dataset\.tagPeekNum = ref\.num;")
        view = (REPO / "obsidian" / "chain-review" / "src" / "view.ts").read_text(encoding="utf-8")
        self.assertIn('getPlugin?.("tag-peek")', view)
        self.assertIn("peek.attach!(el, { num });", view)

    def test_review_screen_labels_where_obsidian_does(self):
        # 설계 DD-SK-18 — 형태 3 은 링크 글자 · 형태 2 는 [별명] · 그 밖은 작은 표시 · 색인 전이면 처음 가리킬 때
        view = (REPO / "obsidian" / "chain-review" / "src" / "view.ts").read_text(encoding="utf-8")
        self.assertIn("this.labelForTagPeek(l, nextRef); // form 3", view)
        self.assertIn("this.labelForTagPeek(span, nextRef);", view)
        self.assertIn("if (labelled !== i) this.labelForTagPeek(a, refNum(x.text));", view)
        self.assertIn("if (peek.ready === false) return false;", view)
        self.assertIn('el.addEventListener("pointerenter", onEnter);', view)
        # 표지가 달린 링크도 테마의 링크 색이다 — 두 클래스 선택자가 Tag Peek 의 한 클래스(.tag-peek-ref)를 이긴다(2026-11-26 사람 요청)
        css = (REPO / "obsidian" / "chain-review" / "styles.css").read_text(encoding="utf-8")
        self.assertIn(":is(.cr-r, .cr-prog-cells) .cr-r-link { color: var(--internal-link-color, var(--link-color, var(--text-accent)));", css)
        self.assertIn(":is(.cr-r, .cr-prog-cells) .cr-r-link.cr-r-link-ext { color: var(--external-link-color,", css)
        self.assertNotRegex(css, r"\.cr-r-link[^{]*\{[^}]*cursor: help")

    def test_progress_cells_draw_the_rendered_way(self):
        # 설계 DD-SK-16 · SR-246 — 꾸민 꼴이 켜지면 진행 상태 머리 표 칸도 꾸민 꼴의 줄 안 그리기(링크 · Tag Peek 표지)로 · 링크 기준은 그 진행 문서
        view = (REPO / "obsidian" / "chain-review" / "src" / "view.ts").read_text(encoding="utf-8")
        body = view.split("  private textTable(", 1)[1].split("\n  }\n", 1)[0]
        self.assertIn('rendered ? "cr-prog-table cr-prog-cells" : "cr-prog-table"', body)
        self.assertIn("this.drawInline(cell, parseInline(c, 0, 0, true), NO_MARKS, \"add\");", body)
        self.assertIn("cell.setText(c);", body)  # 꾸민 꼴이 꺼지면 원문 글자
        self.assertIn("link: { worktree: wtPath, docRel: d.rel, inCommit: false }", view)
        self.assertIn('if (this.plugin.settings.rightTab === "progress") void this.renderProgress();', view)

    def test_elements_from_any_window_are_recognised(self):
        # 설계 DD-TT-14 — 새 창의 요소는 그 창의 HTMLElement 라 instanceof 로 거르면 빠진다(2026-11-26 손 확인)
        src = MAIN_JS.read_text(encoding="utf-8")
        self.assertNotIn("instanceof HTMLElement", src)
        self.assertIn("function isEl(x) {", src)
        for handler in ("onScroll(ev)", "onClick(ev)", "onHover(ev)", "onHoverOut(ev)"):
            body = src.split("  " + handler + " {", 1)[1].split("\n  }\n", 1)[0]
            self.assertIn("isEl(", body, handler)
        self.assertIn("isEl(ev.relatedTarget)", src)

    def test_deploy_script_places_both_plugins(self):
        src = DEPLOY.read_text(encoding="utf-8")
        self.assertRegex(src, r"Id\s*=\s*'aas-chain-review'.*Build\s*=\s*\$true")
        self.assertRegex(src, r"Id\s*=\s*'tag-peek'.*Build\s*=\s*\$false")


# 새 창 · 본 창 팝업의 열림 유지와 닫힘 — main.js 를 logic_check.js 와 같은 vm 상자에 싣고,
# 본 창 · 새 창 문서를 흉내 낸 최소 DOM 으로 «가리킴 사건 → 감시(400 ms) · 닫기 타이머 → 지우기» 를 실제로 돌린다.
# 새 창 문서는 `:hover` 가 늘 «아니오» 다(Obsidian 새 창에서 본 것) · 본 창 문서는 `:hover` 가 커서를 따른다.
NEW_WINDOW_CLOSE_JS = r"""
const fs = require("fs"), vm = require("vm");
const [, , mainJs] = process.argv;
class FakeDoc {
  constructor(name, hoverWorks) { this.name = name; this.els = []; this.hoverWorks = hoverWorks; this.under = null; }
  querySelectorAll(sel) { return this.els.filter((e) => "." + e.cls === sel); }
}
function el(doc, cls, parent = null) {
  const e = { nodeType: 1, cls, parent, ownerDocument: doc, dataset: {},
    get isConnected() { return doc.els.includes(e) || (!!parent && parent.isConnected); },
    contains(x) { for (let n = x; n; n = n.parent) if (n === e) return true; return false; },
    closest(sel) { for (let n = e; n; n = n.parent) if ("." + n.cls === sel) return n; return null; },
    matches(sel) { return sel === ":hover" && doc.hoverWorks && !!doc.under && e.contains(doc.under); },
    remove() { doc.els = doc.els.filter((x) => x !== e); } };
  if (!parent) doc.els.push(e);
  return e;
}
const fakeObsidian = { Plugin: class {}, Notice: class {}, TFile: class {}, Component: class {},
  ItemView: class {}, PluginSettingTab: class {}, Setting: class {}, MarkdownRenderer: {},
  debounce: (f) => f, setTooltip: () => {} };
const wait = (ms) => new Promise((r) => setTimeout(r, ms));

async function scenario(popOut) {
  const mainDoc = new FakeDoc("main", true);
  const popDoc = popOut ? new FakeDoc("pop-out", false) : mainDoc;
  const mainWin = { document: mainDoc, setTimeout, clearTimeout, setInterval, clearInterval };
  const box = { require: (n) => (n === "obsidian" ? fakeObsidian : require(n)), module: { exports: {} },
    console, setTimeout, clearTimeout, setInterval, clearInterval, Date, window: mainWin, document: mainDoc };
  box.globalThis = box;
  vm.createContext(box);
  vm.runInContext(fs.readFileSync(mainJs, "utf8"), box, { filename: mainJs });
  const plugin = new box.module.exports();
  plugin.hookedWindows = new Set(popOut ? [mainWin, { document: popDoc }] : [mainWin]);
  const ref = el(popDoc, "tag-peek-ref");
  const pop = el(popDoc, "tag-peek-popover");
  const inside = el(popDoc, "tag-peek-pop-body", pop);
  const away = el(popDoc, "cm-line");
  const move = (from, to) => {
    plugin.onHoverOut({ target: from, relatedTarget: to });
    popDoc.under = to;
    plugin.onHover({ target: to, stopPropagation() {} });
  };
  const left = () => popDoc.querySelectorAll(".tag-peek-popover").length;
  popDoc.under = ref;
  plugin.popEl = pop; plugin.popAnchor = ref; plugin.hoverNode = ref; plugin.popComponent = null;
  plugin.onHover({ target: ref, stopPropagation() {} });
  plugin.startPopWatch();
  move(ref, inside); // reference → into the popup
  await wait(1300); // three watch rounds and more than the close delay
  const stays = left();
  move(inside, away); // out of the popup
  await wait(900);
  const after = left();
  plugin.stopPopWatch();
  return { stays, after };
}
(async () => {
  console.log(JSON.stringify({ popOut: await scenario(true), main: await scenario(false) }));
})();
"""


# 새 창 · 본 창의 크기 조절 — 손잡이를 누르면 끄는 사건(mousemove · mouseup)을 «팝업이 있는 창의 문서» 에서 받는지,
# 끌면 폭 · 높이가 바뀌고 손을 떼면 그 귀를 떼는지 main.js 를 vm 상자에 싣고 돌린다.
RESIZE_JS = r"""
const fs = require("fs"), vm = require("vm");
const [, , mainJs] = process.argv;
class FakeDoc {
  constructor(name, win) { this.name = name; this.ears = []; this.defaultView = win; }
  addEventListener(type, fn) { this.ears.push({ type, fn }); }
  removeEventListener(type, fn) { this.ears = this.ears.filter((e) => !(e.type === type && e.fn === fn)); }
  fire(type, ev) { for (const e of [...this.ears]) if (e.type === type) e.fn(ev); }
}
const fakeObsidian = { Plugin: class {}, Notice: class {}, TFile: class {}, Component: class {},
  ItemView: class {}, PluginSettingTab: class {}, Setting: class {}, MarkdownRenderer: {},
  debounce: (f) => f, setTooltip: () => {} };
function scenario(popOut) {
  const mainWin = { setTimeout, clearTimeout, setInterval, clearInterval };
  const mainDoc = new FakeDoc("main", mainWin);
  mainWin.document = mainDoc;
  const popWin = popOut ? { setTimeout, clearTimeout } : mainWin;
  const popDoc = popOut ? new FakeDoc("pop-out", popWin) : mainDoc;
  const box = { require: (n) => (n === "obsidian" ? fakeObsidian : require(n)), module: { exports: {} },
    console, setTimeout, clearTimeout, setInterval, clearInterval, Date, window: mainWin, document: mainDoc };
  box.globalThis = box;
  vm.createContext(box);
  vm.runInContext(fs.readFileSync(mainJs, "utf8"), box, { filename: mainJs });
  const plugin = new box.module.exports();
  plugin.settings = { width: 400, maxHeight: 300 };
  plugin.saveSettings = () => {};
  const classes = new Set();
  const pop = { ownerDocument: popDoc, style: {}, classList: { add: (c) => classes.add(c), remove: (c) => classes.delete(c) },
    getBoundingClientRect: () => ({ width: 400, height: 300 }) };
  plugin.startResize({ clientX: 100, clientY: 100, preventDefault() {}, stopPropagation() {} }, pop);
  const heard = { pop: popDoc.ears.length, main: popOut ? mainDoc.ears.length : 0 };
  popDoc.fire("mousemove", { clientX: 160, clientY: 140 });
  const width = pop.style.width;
  popDoc.fire("mouseup", {});
  return { heard, width, left: popDoc.ears.length, resizing: plugin.resizing };
}
console.log(JSON.stringify({ popOut: scenario(true), main: scenario(false) }));
"""


@unittest.skipUnless(HAS_NODE, NODE_REASON)
class TagPeekNodeTest(unittest.TestCase):
    def test_resize_drag_is_heard_in_the_popups_own_window(self):
        # 설계 DD-TT-14 «새 창에서도 같다» — 새 창의 끌기는 본 창 문서에 오지 않는다
        # (2026-11-26 손 확인 «popup 된 창에서 창의 크기 조절이 안됨.» · Phase 298)
        with tempfile.TemporaryDirectory(prefix="tag_peek_resize_") as tmp:
            harness = Path(tmp) / "resize.js"
            harness.write_text(RESIZE_JS, encoding="utf-8")
            r = subprocess.run(["node", str(harness), str(MAIN_JS)], capture_output=True, text=True,
                               timeout=120, encoding="utf-8")
        self.assertEqual(r.returncode, 0, r.stderr[-2000:])
        got = json.loads(r.stdout.strip().splitlines()[-1])
        self.assertEqual(got["popOut"]["heard"], {"pop": 2, "main": 0}, "새 창 팝업의 끌기 귀가 본 창 문서에 걸렸다")
        for where in ("popOut", "main"):
            self.assertEqual(got[where]["width"], "460px", f"{where}: 끌었는데 폭이 바뀌지 않았다")
            self.assertEqual(got[where]["left"], 0, f"{where}: 손을 뗐는데 끌기 귀가 남았다")
            self.assertFalse(got[where]["resizing"], f"{where}: 손을 뗐는데 크기 조절이 끝나지 않았다")

    def test_popup_stays_while_the_pointer_is_inside_and_closes_when_it_leaves(self):
        # 설계 DD-TT-14 — 새 창에서도 팝업 안에 커서가 있으면 남고, 밖으로 나가면 닫힌다 · 본 창은 그대로
        # (2026-11-26 손 확인 «pop up 된 창이 그대로 남아 있어 사라지지 않음.» · «팝업 뜨고 1~2초사이에 바로 사라짐.»)
        with tempfile.TemporaryDirectory(prefix="tag_peek_win_") as tmp:
            harness = Path(tmp) / "close.js"
            harness.write_text(NEW_WINDOW_CLOSE_JS, encoding="utf-8")
            r = subprocess.run(["node", str(harness), str(MAIN_JS)], capture_output=True, text=True,
                               timeout=120, encoding="utf-8")
        self.assertEqual(r.returncode, 0, r.stderr[-2000:])
        got = json.loads(r.stdout.strip().splitlines()[-1])
        for where in ("popOut", "main"):
            self.assertEqual(got[where]["stays"], 1, f"{where}: 커서가 팝업 안에 있는데 닫혔다")
            self.assertEqual(got[where]["after"], 0, f"{where}: 커서가 팝업 밖으로 나갔는데 남았다")

    def test_timing_is_recorded_alone_and_never_judged(self):
        # Q-539 (1) · Q-535 — 걸린 시간은 판정하지 않는다(설계 [DD-TT-14]<!--r678006650716-->).
        # 혼자 돌면(신호 없음 · 1 · 숫자 아님 · 빈 값) 기록하고, 조각이 나란히 돌면(≥ 2) 기록도 건너뛴다 — 값이 뜻이 없다.
        script = (
            "const g = require(process.argv[1]);"
            "const cases = [{}, {CHECK_ALL_TEST_SHARDS: '1'}, {CHECK_ALL_TEST_SHARDS: '8'},"
            " {CHECK_ALL_TEST_SHARDS: 'x'}, {CHECK_ALL_TEST_SHARDS: ''}];"
            "console.log(JSON.stringify(cases.map((env) => g.timingRecord(88.8, env))));"
            "console.log(JSON.stringify(Object.keys(g)));"
        )
        r = subprocess.run(["node", "-e", script, str(PLUGIN / "tools" / "timing_gate.js")],
                           capture_output=True, text=True, timeout=120, encoding="utf-8")
        self.assertEqual(r.returncode, 0, r.stderr[-2000:])
        lines = r.stdout.strip().splitlines()
        got, exported = json.loads(lines[-2]), json.loads(lines[-1])
        self.assertNotIn("timingVerdict", exported, "시간 «판정» 이 아직 남아 있다")
        self.assertEqual([v["record"] for v in got], [True, True, False, True, True])
        self.assertIn("88.8ms", got[0]["note"])
        self.assertIn("조각 8", got[2]["note"])
        src = LOGIC_CHECK.read_text(encoding="utf-8")
        self.assertNotIn("60ms 미만", src, "시간 판정 줄이 남아 있다")
        self.assertIn("timingRecord(ms / 60, process.env)", src, "logic_check 가 기록 모듈을 거치지 않는다")

    def _synth(self, body: str) -> list:
        """synth_graph.js 를 불러 body 를 돌리고 마지막 줄의 JSON 을 받는다 — main.js 를 vm 에 싣는다."""
        script = (
            "const fs = require('fs'), vm = require('vm');"
            "const S = require(process.argv[1]);"
            "const box = {require: (n) => n === 'obsidian' ? new Proxy({}, {get: () => function () {}}) : require(n),"
            " module: {exports: {}}, console, setTimeout, Date};"
            "box.globalThis = box; vm.createContext(box);"
            "vm.runInContext(fs.readFileSync(process.argv[2], 'utf8'), box);"
            + body
        )
        r = subprocess.run(["node", "-e", script, str(PLUGIN / "tools" / "synth_graph.js"), str(MAIN_JS)],
                           capture_output=True, text=True, timeout=300, encoding="utf-8")
        self.assertEqual(r.returncode, 0, r.stderr[-2000:])
        return json.loads(r.stdout.strip().splitlines()[-1])

    def test_synthetic_graph_is_fixed_by_seed_and_size(self):
        same, other, size = self._synth(
            "const a = JSON.stringify(S.makeGraph(7, 40)), b = JSON.stringify(S.makeGraph(7, 40));"
            "console.log(JSON.stringify([a === b, a === JSON.stringify(S.makeGraph(8, 40)),"
            " S.makeGraph(7, 40).nodes.length]));")
        self.assertTrue(same, "같은 seed · 크기인데 그래프가 다르다")
        self.assertFalse(other, "seed 가 달라도 같은 그래프다")
        self.assertEqual(size, 40)

    def test_layout_count_passes_now_and_fails_for_all_pairs(self):
        # 지금 배치(먼 것을 묶는다)는 통과하고, 모든 쌍을 세는 가짜 배치는 노드당 횟수와 두 배 비율 둘 다로 걸린다
        real, fake = self._synth(
            "const real = S.perfVerdict(S.measure(box));"
            "const api = {seedPositions: box.seedPositions, repulse: function () {},"
            " layoutStep(nodes) { for (const a of nodes) for (const b of nodes) if (a !== b) api.repulse(); }};"
            "const fake = S.perfVerdict(S.measure(api));"
            "console.log(JSON.stringify([real, fake]));")
        self.assertTrue(real["pass"], real["note"])
        self.assertFalse(fake["okNode"], fake["note"])
        self.assertFalse(fake["okRatio"], fake["note"])

    def test_counting_restores_the_original_function(self):
        restored = self._synth(
            "const before = box.repulse; S.measure(box); console.log(JSON.stringify([box.repulse === before]));")
        self.assertEqual(restored, [True], "센 뒤 원래 repulse 로 되돌리지 않았다")

    def test_main_js_parses(self):
        r = subprocess.run(["node", "--check", str(MAIN_JS)], capture_output=True, text=True, timeout=120)
        self.assertEqual(r.returncode, 0, r.stderr[-2000:])

    @unittest.skipUnless(HAS_GIT, "git 이 없다 — 추적 문서 목록을 git 에서 받는다")
    def test_logic_check_on_repo_documents_without_tests(self):
        with tempfile.TemporaryDirectory(prefix="tag_peek_root_") as tmp:
            root = Path(tmp)
            self.assertGreater(copy_tracked_docs(root), 100, "추적 문서가 너무 적다 — git 목록을 받지 못했다")
            # 환경은 물려받는다 — 공개본 자체 관문이 사본 검사에 뺀 닻 목록을 넘기면 여기까지 온다
            rc, out = run_logic_check(root, dict(os.environ))
        fails = [l for l in out.splitlines() if "FAIL" in l]
        self.assertEqual(rc, 0, "\n".join(fails[:20]) or out[-2000:])

    def test_known_dead_list_is_read_only_from_the_env_and_counts_only_listed_missing_numbers(self):
        # SDD_tag_tool §16 — 목록이 없으면 빈 목록 · 목록 밖 번호와 색인에 있는 번호는 빼지 않는다
        with tempfile.TemporaryDirectory(prefix="tag_peek_known_") as tmp:
            lst = Path(tmp) / "excluded_anchors.txt"
            lst.write_bytes(b"111111111111\n\nnot-a-number\r\n444444444444\n")
            script = (
                "const k = require(process.argv[1]);"
                "const recs = {a: {refs: [['111111111111'], ['333333333333'], ['444444444444'], ['111111111111']]},"
                " b: {refs: []}, c: {}};"
                "const index = new Map([['444444444444', {}]]);"
                "const known = k.loadKnownDead({" + KNOWN_DEAD_ENV + ": process.argv[2]});"
                "let threw = false;"
                "try { k.loadKnownDead({" + KNOWN_DEAD_ENV + ": process.argv[2] + '.none'}); } catch (e) { threw = true; }"
                "console.log(JSON.stringify({none: k.loadKnownDead({}).size, blank: k.loadKnownDead({"
                + KNOWN_DEAD_ENV + ": ''}).size, known: [...known].sort(), count: k.countKnownDead(recs, index, known),"
                " empty: k.countKnownDead(recs, index, new Set()), threw}));"
            )
            r = subprocess.run(["node", "-e", script, str(PLUGIN / "tools" / "known_dead.js"), str(lst)],
                               capture_output=True, text=True, timeout=120, encoding="utf-8")
        self.assertEqual(r.returncode, 0, r.stderr[-2000:])
        got = json.loads(r.stdout.strip().splitlines()[-1])
        self.assertEqual(got["none"], 0, "환경 변수가 없는데 목록이 생겼다")
        self.assertEqual(got["blank"], 0)
        self.assertEqual(got["known"], ["111111111111", "444444444444"], "번호가 아닌 줄을 걸러야 한다")
        self.assertEqual(got["count"], 2, "목록에 있고 색인에 없는 번호만 세야 한다(333 은 목록 밖 · 444 는 색인에 있다)")
        self.assertEqual(got["empty"], 0)
        self.assertTrue(got["threw"], "받은 경로를 못 읽으면 빈 목록으로 삼키지 않아야 한다")
        src = LOGIC_CHECK.read_text(encoding="utf-8")
        self.assertIn("loadKnownDead(process.env)", src, "logic_check 가 목록을 환경 변수에서 받지 않는다")
        self.assertIn("all.stats.dead - graphKnown <= 5", src, "그래프 셈이 목록을 거치지 않는다")


def _numbers(pattern: str, text: str) -> list[int]:
    return [int(x) for x in re.findall(pattern, text)]


@unittest.skipUnless(HAS_NODE, NODE_REASON)
@unittest.skipUnless(HAS_GIT, "git 이 없다 — 추적 문서 목록을 git 에서 받는다")
class TagPeekKnownDeadEndToEndTest(unittest.TestCase):
    """저장소 문서 사본에서 한 파일을 빼 «닻 없음» 을 일부러 만들고, 뺀 닻 목록이 셈을 어떻게 바꾸는지 맞댄다."""

    DEAD = r"해석됨 \d+ · 닻 없음 (\d+)"
    SECTION6 = r"(PASS|FAIL)  닻 없는 참조 0건(?:   — (.*))?"
    GRAPH = r"(?:PASS|FAIL)  닻 없는 참조가 거의 없다   — (\d+)"

    @classmethod
    def setUpClass(cls):
        cls._tmp = tempfile.TemporaryDirectory(prefix="tag_peek_known_root_")
        tmp = Path(cls._tmp.name)
        cls.root = tmp / "root"
        copy_tracked_docs(cls.root)
        docs = {p: p.read_text(encoding="utf-8", errors="replace") for p in cls.root.rglob("*.md")}
        refs, homes, owns = {}, {}, {}
        for p, text in docs.items():
            for n in re.findall(r"<!--r(\d{12,})-->", text):
                refs[n] = refs.get(n, 0) + 1
            owns[p] = set(re.findall(r"<!--t(\d{12,})-->", text)) | set(re.findall(r"(?m)^tag:\s*t(\d{12,})", text))
            for n in owns[p]:
                homes[n] = homes.get(n, 0) + 1
        # 뺄 파일 — 남은 문서가 가리키는 절 닻을 둘 이상 가진 파일 가운데 경로 순 첫째(고정된 이름에 기대지 않는다).
        # 🔴 닻이 «이 파일 하나에만» 있는 번호만 센다 — 분석 문서는 남의 닻을 인용해 두어, 빼도 원래 자리에 살아 있다.
        pick = None
        for p in sorted(docs, key=lambda q: q.as_posix()):
            own = {n for n in owns[p] if homes[n] == 1}
            hit = sorted((n for n in own if refs.get(n, 0) >= 3), key=lambda n: (-refs[n], n))
            if len(hit) >= 2:
                pick = (p, own, hit)
                break
        assert pick, "가리켜지는 닻을 둘 이상 가진 파일을 못 찾았다"
        path, own, hit = pick
        path.unlink()
        cls.unlisted = hit[0]                       # 목록 밖 — 그대로 «닻 없음» 으로 세야 한다
        listed = sorted(own - {cls.unlisted})
        base = dict(os.environ)
        inherited = base.pop(KNOWN_DEAD_ENV, None)  # 공개본 사본 안에서 돌 때 물려받은 목록은 «목록 있음» 쪽에만 더한다
        extra = Path(inherited).read_text(encoding="utf-8").split() if inherited else []
        cls.listed = listed
        lst, empty = tmp / "known.txt", tmp / "empty.txt"
        lst.write_bytes(("\n".join(listed + extra) + "\n").encode("utf-8"))
        empty.write_bytes(b"")
        cls.none = run_logic_check(cls.root, base)
        cls.empty = run_logic_check(cls.root, {**base, KNOWN_DEAD_ENV: str(empty)})
        cls.with_list = run_logic_check(cls.root, {**base, KNOWN_DEAD_ENV: str(lst)})
        cls.base_had_list = bool(inherited)

    @classmethod
    def tearDownClass(cls):
        cls._tmp.cleanup()

    def test_without_a_list_the_output_does_not_change(self):
        # 빈 목록과 목록 없음의 출력이 같다 — 한 회 ms 값만 돌 때마다 달라 가리고 견준다
        mask = lambda s: re.sub(r"\d+(?:\.\d+)?ms", "<ms>", s)
        self.assertEqual(mask(self.none[1]), mask(self.empty[1]))
        self.assertNotIn("뺀 닻", self.none[1], "목록이 없는데 뺀 닻 줄을 찍었다")

    def test_only_listed_numbers_leave_the_count_and_others_still_fail(self):
        out_none, out_list = self.none[1], self.with_list[1]
        n_none, n_list = _numbers(self.DEAD, out_none)[0], _numbers(self.DEAD, out_list)[0]
        gone = _numbers(r"그 번호를 가리켜 셈에서 뺀 참조 (\d+)", out_list)[0]
        self.assertGreater(gone, 0, "목록의 번호를 가리키는 참조를 하나도 빼지 않았다")
        self.assertEqual(n_none, n_list + gone, "뺀 수와 줄어든 «닻 없음» 이 맞지 않는다")
        self.assertGreater(n_list, 0, "목록 밖 번호까지 셈에서 빠졌다")
        status, detail = re.search(self.SECTION6, out_list).groups()
        self.assertEqual(status, "FAIL", "목록 밖 «닻 없음» 이 남았는데 통과했다")
        self.assertIn(self.unlisted, detail or "")
        for n in self.listed:
            self.assertNotIn(n, detail or "", f"목록의 번호 {n} 가 아직 «닻 없음» 이다")
        self.assertNotEqual(self.with_list[0], 0, "목록 밖 «닻 없음» 이 있는데 검사가 통과로 끝났다")
        g_none, g_list = _numbers(self.GRAPH, out_none)[0], _numbers(self.GRAPH, out_list)[0]
        g_gone = _numbers(r"«닻없음» 에서 뺀 참조 (\d+)", out_list)[0]
        self.assertGreater(g_gone, 0)
        self.assertEqual(g_none, g_list + g_gone, "그래프 셈이 목록의 번호만 빼지 않았다")


if __name__ == "__main__":
    unittest.main()
