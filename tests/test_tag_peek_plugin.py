"""Tag Peek 편집기 plugin 을 회귀 한 입구에 들인다 — 설계 050 §16 (DD-TT-14).

plugin 은 빌드 없는 `main.js` 하나라 원본이 곧 보관함에 놓이는 파일이다.
원본에 딸린 검사 도구(`tools/logic_check.js`)가 해석기를 Obsidian 없이 돌린다 — 이 고리가 그것을 부르고 결과를 맞댄다.
🔴 시험 루트는 저장소의 추적 문서에서 시험 자료(`tests/`)를 뺀 사본이다 — 검사 도구의 고정 기준(그래프 크기 등)은
   작은 보관함으로 서지 않고, 저장소 전체는 `tests/` 가 일부러 베낀 닻이 «번호 충돌» 로, `documents/` 만은
   `profiles/` 의 닻을 못 찾는 것으로 깬다(2026-11-24 실측).
🔴 Node 가 없거나 22 보다 낮으면 까닭을 적고 건너뛴다 — 회귀를 깨지 않는다.
"""
import json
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

    def test_timing_is_judged_alone_and_skipped_when_shards_run_side_by_side(self):
        # Q-529 — 회귀가 조각을 나란히 돌리면 부하가 CPU 자체를 늦춰 «한 회가 60ms 미만» 이 흔들렸다.
        # 그때(CHECK_ALL_TEST_SHARDS ≥ 2)만 시간 판정을 건너뛰고 측정값을 남긴다 · 혼자면 60ms 그대로 판정한다.
        script = (
            "const g = require(process.argv[1]);"
            "const cases = [{}, {CHECK_ALL_TEST_SHARDS: '1'}, {CHECK_ALL_TEST_SHARDS: '8'},"
            " {CHECK_ALL_TEST_SHARDS: 'x'}, {CHECK_ALL_TEST_SHARDS: ''}];"
            "const out = [];"
            "for (const env of cases) for (const ms of [42.5, 88.8]) out.push(g.timingVerdict(ms, 60, env));"
            "console.log(JSON.stringify(out));"
        )
        r = subprocess.run(["node", "-e", script, str(PLUGIN / "tools" / "timing_gate.js")],
                           capture_output=True, text=True, timeout=120, encoding="utf-8")
        self.assertEqual(r.returncode, 0, r.stderr[-2000:])
        got = json.loads(r.stdout.strip().splitlines()[-1])
        alone = [got[i] for i in (0, 1, 2, 3, 6, 7, 8, 9)]           # 신호 없음 · 1 · 숫자 아님 · 빈 값
        self.assertTrue(all(v["judge"] for v in alone), "혼자 돌 때 시간 판정이 빠졌다")
        self.assertEqual([v["pass"] for v in alone], [True, False] * 4, "60ms 기준이 그대로가 아니다")
        side = got[4:6]                                              # 조각 8
        self.assertTrue(all(not v["judge"] for v in side), "나란히 돌 때 시간 판정을 했다")
        self.assertIn("시간 판정 건너뜀(측정값 88.8ms)", side[1]["note"])
        src = LOGIC_CHECK.read_text(encoding="utf-8")
        self.assertIn("timingVerdict(ms / 60, 60, process.env)", src, "logic_check 가 판정 모듈을 거치지 않는다")

    def test_main_js_parses(self):
        r = subprocess.run(["node", "--check", str(MAIN_JS)], capture_output=True, text=True, timeout=120)
        self.assertEqual(r.returncode, 0, r.stderr[-2000:])

    @unittest.skipUnless(HAS_GIT, "git 이 없다 — 추적 문서 목록을 git 에서 받는다")
    def test_logic_check_on_repo_documents_without_tests(self):
        files = subprocess.run(["git", "ls-files", "-z", "--", "*.md"], cwd=REPO,
                               capture_output=True, check=True, timeout=120).stdout.decode("utf-8").split("\0")
        files = [f for f in files if f and not f.startswith("tests/")]
        self.assertGreater(len(files), 100, "추적 문서가 너무 적다 — git 목록을 받지 못했다")
        with tempfile.TemporaryDirectory(prefix="tag_peek_root_") as tmp:
            root = Path(tmp)
            for f in files:
                src = REPO / f
                if not src.is_file():
                    continue
                dst = root / f
                dst.parent.mkdir(parents=True, exist_ok=True)
                shutil.copyfile(src, dst)
            r = subprocess.run(["node", str(LOGIC_CHECK), "--plugin", str(MAIN_JS), "--root", str(root)],
                               capture_output=True, timeout=600, cwd=tmp)
        out = r.stdout.decode("utf-8", errors="replace")
        fails = [l for l in out.splitlines() if "FAIL" in l]
        self.assertEqual(r.returncode, 0, "\n".join(fails[:20]) or out[-2000:])


if __name__ == "__main__":
    unittest.main()
