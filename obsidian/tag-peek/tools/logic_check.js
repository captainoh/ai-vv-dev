#!/usr/bin/env node
"use strict";

/*
 * Tag Peek — 순수 로직 검사
 *
 * Obsidian 없이 `main.js` 를 그대로 실행해 «해석기» 부분만 실제 저장소로 검증한다.
 * DOM 이 필요한 부분(장식기·이동)은 여기서 못 본다 — 그건 Obsidian 에서 봐야 한다.
 *
 *   node tools/logic_check.js
 *   node tools/logic_check.js --root "D:/some/vault/documents"
 *   node tools/logic_check.js --plugin "D:/elsewhere/main.js"
 *
 * 기본값은 이 스크립트의 «자기 위치» 에서 유도한다(절대경로를 박지 않는다).
 *   --plugin  기본: ../main.js
 *   --root    기본: <볼트>/0.Project_Documents
 */

const fs = require("fs");
const path = require("path");
const vm = require("vm");
const { timingRecord } = require("./timing_gate.js");
const synth = require("./synth_graph.js");
const { loadKnownDead, countKnownDead } = require("./known_dead.js");
// 공개본 내보내기가 넘긴 뺀 닻 번호 — 없으면 빈 목록이라 셈도 출력도 그대로다([SDD_tag_tool §16]<!--r678006650716--> · known_dead.js)
const KNOWN_DEAD = loadKnownDead(process.env);

/* ---------------- 인자 ---------------- */

function arg(name, fallback) {
  const i = process.argv.indexOf("--" + name);
  return i !== -1 && process.argv[i + 1] ? process.argv[i + 1] : fallback;
}

const PLUGIN_DIR = path.resolve(__dirname, "..");
const VAULT = path.resolve(PLUGIN_DIR, "../../.."); // <볼트>/.obsidian/plugins/tag-peek → <볼트>
const PLUGIN = path.resolve(arg("plugin", path.join(PLUGIN_DIR, "main.js")));
const ROOT = path.resolve(arg("root", path.join(VAULT, "0.Project_Documents")));

if (!fs.existsSync(PLUGIN)) {
  console.error("main.js 를 못 찾았다: " + PLUGIN);
  process.exit(2);
}
if (!fs.existsSync(ROOT)) {
  console.error("검사할 자리를 못 찾았다: " + ROOT + "   (--root 로 지정한다)");
  process.exit(2);
}

console.log("plugin : " + PLUGIN);
console.log("root   : " + ROOT + "\n");

/* ---------------- main.js 적재 ---------------- */

const fakeObsidian = {
  Plugin: class {},
  Notice: class {},
  TFile: class {},
  Component: class {},
  ItemView: class {
    constructor(leaf) { this.leaf = leaf; }
    registerInterval() {}
    registerDomEvent() {}
  },
  PluginSettingTab: class { constructor(app, plugin) { this.app = app; this.plugin = plugin; } },
  Setting: class { constructor() {} },
  MarkdownRenderer: {},
  debounce: (fn) => fn,
  setTooltip: () => {},
};

// const 는 vm 전역 객체에 안 잡힌다 — 같은 스코프에서 밖으로 내보낸다.
// (function 선언은 저절로 잡히므로 maskCode·parseDoc·sliceFor 등은 여기 없어도 된다)
const src =
  fs.readFileSync(PLUGIN, "utf8") +
  "\n;globalThis.__X = { RE_REF, RE_NO_CHECK, RE_ANCHOR, DEFAULT_SETTINGS, LIMITS, clamp };\n";

const sandbox = {
  require: (n) => (n === "obsidian" ? fakeObsidian : require(n)),
  module: { exports: {} },
  console,
  setTimeout,
  Date,
};
sandbox.globalThis = sandbox;
vm.createContext(sandbox);

let ok = true;
function check(name, cond, detail) {
  console.log((cond ? "  PASS  " : "  FAIL  ") + name + (detail ? "   — " + detail : ""));
  if (!cond) ok = false;
}

console.log("=== 1. 구문 / 적재 ===");
try {
  vm.runInContext(src, sandbox, { filename: PLUGIN });
  check("main.js 파싱 및 실행", true);
} catch (e) {
  check("main.js 파싱 및 실행", false, e.message);
  process.exit(1);
}
check("module.exports 가 클래스", typeof sandbox.module.exports === "function");

const { maskCode, parseDoc, describe } = sandbox;
const { RE_REF, RE_NO_CHECK } = sandbox.__X;
check("내부 함수/상수 확보", !!maskCode && !!parseDoc && !!RE_REF && !!RE_NO_CHECK);

/* ---------------- 파일 수집 (junction 따라감) ---------------- */

const files = [];
const seenDirs = new Set();
(function walk(d) {
  let ents;
  try { ents = fs.readdirSync(d, { withFileTypes: true }); } catch (e) { return; }
  for (const e of ents) {
    if (e.name.startsWith(".")) continue;
    const p = path.join(d, e.name);
    let st;
    try { st = fs.statSync(p); } catch (x) { continue; } // statSync 는 링크를 «따라간다»
    if (st.isDirectory()) {
      let rp;
      try { rp = fs.realpathSync(p); } catch (x) { rp = p; }
      if (seenDirs.has(rp)) continue; // junction 이 겹쳐도 두 번 세지 않는다
      seenDirs.add(rp);
      walk(p);
    } else if (e.name.toLowerCase().endsWith(".md")) files.push(p);
  }
})(ROOT);

const raws = new Map();
for (const f of files) {
  try { raws.set(f, fs.readFileSync(f, "utf8")); } catch (e) {}
}

/* ---------------- 2. maskCode ---------------- */

console.log("\n=== 2. maskCode — 코드 자리를 지우는가 ===");
{
  const sample = [
    "본문 [체계 §5.6]<!--r111260224460--> 이다",
    "```markdown",
    "#### 3.7.3 구성 [구성]<!--t478213905566-->",
    "```",
    "백틱 `체계 §4.6` 은 그대로 보이니 죽는다 <!--r111260224460-->",
  ].join("\n");
  const m = maskCode(sample);
  check("줄 개수 보존", m.length === 5, m.length + " vs 5");
  check("펜스 세 줄 모두 비움", m[1] === "" && m[2] === "" && m[3] === "");
  check("본문은 그대로", m[0].includes("<!--r111260224460-->"));
  check("백틱 span 을 같은 길이 공백으로", m[4].length === sample.split("\n")[4].length);
  check("백틱 안 글자 제거", !m[4].includes("체계 §4.6"));
}

/* ---------------- 3. 독립 구현과 대조 ---------------- */

console.log("\n=== 3. 독립 구현과 대조 (같은 저장소, 다른 코드) ===");

/** 플러그인과 «따로» 짠 닻 추출 — 결과가 같아야 한다. */
function indieAnchors(raw) {
  const out = [];
  let fence = null;
  const lines = raw.split("\n");
  for (let i = 0; i < lines.length; i++) {
    const L = lines[i];
    const f = /^[ \t]*(```+|~~~+)/.exec(L);
    if (fence) {
      if (f && /^[ \t]*(```+|~~~+)[ \t]*$/.test(L) && L.trim()[0] === fence) fence = null;
      continue;
    }
    if (f) { fence = L.trim()[0]; continue; }
    const noTicks = L.split("`").filter((_, k) => k % 2 === 0).join("");
    const re = /\[([^\[\]]+)\]<!--t(\d{12,})-->/g;
    let m;
    while ((m = re.exec(noTicks))) out.push(m[2] + "@" + i);
  }
  return out;
}

let mismatch = [];
let anchorTotal = 0;
for (const f of files) {
  const raw = raws.get(f);
  const a = parseDoc(raw).anchors.map((x) => x.num + "@" + x.line).sort().join(",");
  const b = indieAnchors(raw).sort().join(",");
  anchorTotal += parseDoc(raw).anchors.length;
  if (a !== b) mismatch.push(path.relative(ROOT, f));
}
check("두 구현의 닻 목록이 완전히 일치", mismatch.length === 0, mismatch.slice(0, 3).join(" | "));
console.log("  닻 총계 " + anchorTotal);

/* ---------------- 4. 색인 ---------------- */

console.log("\n=== 4. 색인 구축 ===");
const index = new Map();
const collisions = [];
for (const f of files) {
  const rel = path.relative(ROOT, f);
  const r = parseDoc(raws.get(f));
  if (r.fileTag) {
    if (index.has(r.fileTag)) collisions.push([r.fileTag, index.get(r.fileTag).rel, rel]);
    else index.set(r.fileTag, { rel, abs: f, line: 0, kind: "file" });
  }
  for (const a of r.anchors) {
    if (index.has(a.num)) { collisions.push([a.num, index.get(a.num).rel, rel]); continue; }
    index.set(a.num, { rel, abs: f, line: a.line, kind: a.kind, alias: a.alias });
  }
}
let sec = 0, fil = 0, heading = 0, row = 0, body = 0;
for (const d of index.values()) {
  if (d.kind === "file") fil++;
  else { sec++; if (d.kind === "heading") heading++; else if (d.kind === "row") row++; else body++; }
}
console.log(
  "  문서 " + files.length + " · 절 닻 " + sec +
  " (제목 " + heading + " / 표행 " + row + " / 본문 " + body + ") · 파일 닻 " + fil
);
check("번호 충돌 0건 (규격: 번호 하나 → 원문 한 곳)", collisions.length === 0, JSON.stringify(collisions.slice(0, 3)));

/* ---------------- 5. 줄번호 왕복 ---------------- */

console.log("\n=== 5. 줄번호 왕복 — 기록한 줄에 정말 그 닻이 있나 ===");
const bad = [];
for (const [num, d] of index) {
  if (d.kind === "file") {
    if (!/^---/.test(raws.get(d.abs) || "")) bad.push(num + " (frontmatter 없음) " + d.rel);
    continue;
  }
  const line = (raws.get(d.abs) || "").split("\n")[d.line];
  if (!line || line.indexOf("<!--t" + num + "-->") === -1) bad.push(num + " @ " + d.rel + ":" + (d.line + 1));
}
check("모든 절 닻이 기록된 줄에 실재 (" + sec + "건 전수)", bad.length === 0, bad.slice(0, 5).join(" | "));

/* ---------------- 6. 참조 추출 + 해석 ---------------- */

console.log("\n=== 6. 참조 추출 + 해석 (decorate 와 같은 경로) ===");
let linked = 0, bare = 0, skipped = 0, resolved = 0, dead = 0, knownGone = 0;
const deadNums = new Map();
for (const f of files) {
  for (const L of maskCode(raws.get(f))) {
    if (!L || L.indexOf("<!--r") === -1) continue;
    if (RE_NO_CHECK.test(L)) { skipped += (L.match(/<!--r\d{12,}-->/g) || []).length; continue; }
    RE_REF.lastIndex = 0;
    let m;
    while ((m = RE_REF.exec(L))) {
      if (m[2]) linked++; else bare++;
      if (index.has(m[3])) resolved++;
      else if (KNOWN_DEAD.has(m[3])) knownGone++;   // 뺀 닻 — 목록에 적힌 번호만
      else { dead++; deadNums.set(m[3], (deadNums.get(m[3]) || 0) + 1); }
    }
  }
}
console.log("  형태3(링크) " + linked + " · 형태2(글자) " + bare + " · 합계 " + (linked + bare));
console.log("  해석됨 " + resolved + " · 닻 없음 " + dead);
if (KNOWN_DEAD.size) console.log("  뺀 닻 목록 " + KNOWN_DEAD.size + "개 — 그 번호를 가리켜 셈에서 뺀 참조 " + knownGone);
check("장식 대상이 있다", linked + bare > 0, String(linked + bare));
check("닻 없는 참조 0건", dead === 0, JSON.stringify([...deadNums].slice(0, 5)));

// no_check 가드는 «예비선» 이다 — 예시가 백틱·펜스 안에 있으면 maskCode 가 먼저 지운다.
// 그래서 실측 발동 건수가 0 이어도 정상이다.
console.log("  (참고) no_check 가드 발동: " + skipped + "건");
{
  const synth = "본보기 [체계 §5.6]<!--r111260224460--> 이렇게 쓴다  <!--tag:no_check,fixed-->";
  check("no_check 가드가 합성 사례를 걸러낸다", RE_NO_CHECK.test(synth));
  const plain = "진짜 참조 [체계 §5.6]<!--r111260224460--> 다  <!--tag:fixed-->";
  check("fixed 만 붙은 줄은 «걸러내지 않는다»(진짜 참조다)", !RE_NO_CHECK.test(plain));
}

/* ---------------- 7~9. 표기 판별 ---------------- */

console.log("\n=== 7. 형태 2/3 판별 ===");
{
  const L =
    "클릭 [체계 §5.6](04a_checks.md)<!--r111260224460--> 과 비클릭 [체계 §5.3]<!--r578290112078--> 이 한 줄에";
  RE_REF.lastIndex = 0;
  const got = [];
  let m;
  while ((m = RE_REF.exec(L))) got.push({ alias: m[1], linked: !!m[2], num: m[3] });
  check("두 건 모두 잡힘", got.length === 2, JSON.stringify(got));
  check("첫째 = 형태 3", !!got[0] && got[0].linked === true && got[0].num === "111260224460");
  check("둘째 = 형태 2", !!got[1] && got[1].linked === false && got[1].num === "578290112078");
}

console.log("\n=== 8. 중첩형(규격 밖)에 걸려 넘어지지 않는가 ===");
{
  const L = "[[체계 §4.15]<!--r684398677296-->](03b_non_chain.md)";
  RE_REF.lastIndex = 0;
  let n = 0, guard = 0;
  while (RE_REF.exec(L) && ++guard < 50) n++;
  check("무한루프 없이 처리", guard < 50, n + "건 인식");
}

console.log("\n=== 9. 미리보기 잘라내기 (닻 자리별) ===");
{
  const { sliceFor, buildPreview } = sandbox;
  const { DEFAULT_SETTINGS, LIMITS, clamp } = sandbox.__X;

  // 제목 닻 — 같거나 상위 레벨 제목 앞에서 끊긴다(펜스 안의 `#` 은 제목이 아니다)
  const headed = [...index.entries()].find(([, d]) => d.kind === "heading" && d.alias);
  if (headed) {
    const [num, d] = headed;
    const raw = raws.get(d.abs);
    const lvl = (raw.split("\n")[d.line].match(/^(#+)/) || ["", ""])[1].length;
    const s = sliceFor({ ...d, level: lvl }, raw, 400);
    const innerLevels = maskCode(s.join("\n"))
      .slice(1)
      .filter((l) => /^#{1,6}\s/.test(l))
      .map((l) => l.match(/^#+/)[0].length);
    check("제목 닻: 자기 제목으로 시작", s[0].indexOf("<!--t" + num + "-->") !== -1);
    check("제목 닻: 상위·동급 제목이 안 들어 있다", innerLevels.every((x) => x > lvl), JSON.stringify(innerLevels.slice(0, 5)));
  } else check("제목 닻 표본을 찾음", false);

  // 표 행 닻 — 머리글 + 구분선 + 그 행, 딱 3줄
  const rowed = [...index.entries()].find(([, d]) => d.kind === "row");
  if (rowed) {
    const [num, d] = rowed;
    const raw = raws.get(d.abs);
    const s = sliceFor(d, raw, 400);
    check("표 행 닻: 3줄", s.length === 3, "길이 " + s.length);
    check("표 행 닻: 가운데가 구분선", /^\s*\|?[\s:]*-{2,}/.test(s[1] || ""));
    check("표 행 닻: 마지막이 그 행", (s[2] || "").indexOf("<!--t" + num + "-->") !== -1);
  } else check("표 행 닻 표본을 찾음", false);

  // 파일 닻 — frontmatter 를 건너뛴다
  const filed = [...index.entries()].find(([, d]) => d.kind === "file");
  if (filed) {
    const s = sliceFor(filed[1], raws.get(filed[1].abs), 400);
    check("파일 닻: frontmatter 를 건너뛴다", s[0] !== "---" && !/^tag:\s*t\d/.test(s[0]), JSON.stringify((s[0] || "").slice(0, 40)));
  } else check("파일 닻 표본을 찾음", false);

  // 상한 · 열린 펜스 닫기
  const long = buildPreview({ kind: "heading", line: 0, level: 1 }, "# 큰 절\n\n" + "본문\n".repeat(300), 40);
  check("상한: 설정한 줄 수로 자른다", long.md.split("\n").length <= 41, "줄 " + long.md.split("\n").length);
  check("상한: 잘렸음을 알린다", long.more === true);
  const fenced = buildPreview({ kind: "heading", line: 0, level: 1 }, "# 절\n\n```js\nlet a=1;\n", 80);
  check("열린 펜스를 닫아 준다", (fenced.md.match(/```/g) || []).length % 2 === 0);

  // 설정값 범위
  check("clamp 이 아래로 막는다", clamp(-999, LIMITS.width) === LIMITS.width[0]);
  check("clamp 이 위로 막는다", clamp(999999, LIMITS.maxHeight) === LIMITS.maxHeight[1]);
  check("clamp 이 쓰레기 값을 기본 하한으로", clamp("abc", LIMITS.fontScale) === LIMITS.fontScale[0]);
  check(
    "기본값이 전부 범위 안",
    Object.keys(LIMITS).every((k) => clamp(DEFAULT_SETTINGS[k], LIMITS[k]) === DEFAULT_SETTINGS[k]),
    JSON.stringify(DEFAULT_SETTINGS)
  );
}

console.log("\n=== 10. 형태 분류 (classifyRef) ===");
{
  const { classifyRef } = sandbox;
  check("classifyRef 확보", typeof classifyRef === "function");

  // 합성 사례 — 세 형태를 정확히 가르나
  check("형태 3", (classifyRef("클릭 [체계 §4.6](04a_checks.md)") || {}).form === 3);
  check("형태 2", (classifyRef("비클릭 [체계 §4.3]") || {}).form === 2);
  const f4 = classifyRef("| **대상** | 체계 §4.1");
  check("형태 4", f4 && f4.form === 4, JSON.stringify(f4));
  check("형태 4 의 조각이 정확히 잘린다", f4 && f4.needle === "체계 §4.1", f4 && JSON.stringify(f4.needle));
  const f4b = classifyRef("| **대상** | 규칙 파일 **13개** 말미 · 체계 §5.2");
  check("형태 4 — 가운뎃점에서 끊는다", f4b && f4b.needle === "체계 §5.2", f4b && JSON.stringify(f4b.needle));
  check("서식이 섞이면 포기한다", classifyRef("본문 `체계 §4.6") === null);
  check("앞이 비면 포기한다", classifyRef("| ") === null);
  check("너무 길면 포기한다", classifyRef("| " + "가".repeat(80)) === null);

  // 실제 저장소 — 세 형태의 분포와 «포기» 비율
  const RE_NUM = /<!--r(\d{12,})-->/g;
  let n2 = 0, n3 = 0, n4 = 0, give = 0;
  const giveSamples = [];
  for (const f of files) {
    for (const L of maskCode(raws.get(f))) {
      if (!L || L.indexOf("<!--r") === -1) continue;
      if (RE_NO_CHECK.test(L)) continue;
      RE_NUM.lastIndex = 0;
      let m;
      while ((m = RE_NUM.exec(L))) {
        const k = classifyRef(L.slice(0, m.index));
        if (!k) {
          give++;
          if (giveSamples.length < 4) giveSamples.push(L.slice(0, m.index).slice(-46));
          continue;
        }
        if (k.form === 3) n3++;
        else if (k.form === 2) n2++;
        else n4++;
      }
    }
  }
  console.log("  형태 2 " + n2 + " · 형태 3 " + n3 + " · 형태 4 " + n4 + " · 포기 " + give);
  check("형태 4 를 실제로 잡는다", n4 > 100, String(n4));
  check("포기가 전체의 1% 미만", give / (n2 + n3 + n4 + give) < 0.01, give + "건");
  if (give) console.log("  포기 표본: " + JSON.stringify(giveSamples));
}

console.log("\n=== 11. 소스 모드 정규식 ===");
{
  // buildEditorExtension 안의 것과 «같은» 모양이어야 한다
  const RE_SRC = /(?:\[[^\[\]\n]+\](?:\([^)\n]*\))?)?<!--r(\d{12,})-->|Tag\[r(\d{12,})\]/g;
  const src = [
    "클릭 [체계 §5.6](04a_checks.md)<!--r111260224460--> 과",
    "비클릭 [체계 §5.3]<!--r578290112078--> 과",
    "| **대상** | 체계 §5.3.1<!--r813540782699--> |",
    "    «생성물» 이다 Tag[r183608548257]",
  ].join("\n");
  RE_SRC.lastIndex = 0;
  const got = [];
  let m;
  while ((m = RE_SRC.exec(src))) got.push({ num: m[1] || m[2], text: m[0] });
  check("네 형태를 모두 잡는다", got.length === 4, JSON.stringify(got.map((g) => g.num)));
  check("형태 3 은 «표기 전체» 를 덮는다", (got[0] || {}).text === "[체계 §5.6](04a_checks.md)<!--r111260224460-->");
  check("형태 4 는 주석만 덮는다", (got[2] || {}).text === "<!--r813540782699-->");
  check("형태 5(마커)를 잡는다", (got[3] || {}).num === "183608548257");
  // 겹치거나 뒤로 가는 범위가 없어야 한다(RangeSetBuilder 는 순서대로만 받는다)
  RE_SRC.lastIndex = 0;
  let prev = -1, ordered = true;
  while ((m = RE_SRC.exec(src))) {
    if (m.index < prev) ordered = false;
    prev = m.index + m[0].length;
  }
  check("범위가 «순서대로» 나온다 (RangeSetBuilder 요구)", ordered);
}

console.log("\n=== 12. 표시 문구 ===");
check("절", describe({ path: "a/b/04_format.md", line: 320, kind: "heading" }) === "04_format.md:321  (절)");
check("표 행", describe({ path: "a/SyRS.md", line: 9, kind: "row" }) === "SyRS.md:10  (표 행)");
check("파일", describe({ path: "a/Tag.md", line: 0, kind: "file" }) === "Tag.md — 파일 전체");


/* ---------------- 13. Tag Graph — 조립 ---------------- */

console.log("\n=== 13. Tag Graph — 조립 ===");
{
  const { buildGraph, tagCatalog, seriesInclude, seedPositions, layoutStep } = sandbox;
  check("graph 함수 확보", !!buildGraph && !!tagCatalog && !!seriesInclude && !!layoutStep);

  // 플러그인이 만드는 것과 «같은 모양» 의 recs / index 를 세운다
  const recs = Object.create(null);
  for (const [f, raw] of raws) {
    const rel = path.relative(ROOT, f).split(path.sep).join("/");
    const p = parseDoc(raw);
    recs[rel] = { stamp: "x", anchors: p.anchors, fileTag: p.fileTag, refs: p.refs };
  }

  const index = new Map();
  for (const rel in recs) {
    const rec = recs[rel];
    if (rec.fileTag && !index.has(rec.fileTag)) {
      index.set(rec.fileTag, { path: rel, line: 0, kind: "file", alias: null, level: 0 });
    }
    for (const a of rec.anchors) {
      if (!index.has(a.num)) {
        index.set(a.num, { path: rel, line: a.line, kind: a.kind, alias: a.alias, level: a.level });
      }
    }
  }

  let secs = 0, files = 0;
  for (const d of index.values()) d.kind === "file" ? files++ : secs++;
  console.log("  닻 — 파일 " + files + " · 절 " + secs + " · 합 " + index.size);

  const all = buildGraph(recs, index, {});
  console.log(
    "  전체 — node " + all.nodes.length + " · edge " + all.edges.length +
      " · 참조 " + all.stats.total + " · 닻없음 " + all.stats.dead + " · 자기참조 " + all.stats.self
  );

  check("edge 가 선다", all.edges.length > 1000, String(all.edges.length));
  const graphKnown = countKnownDead(recs, index, KNOWN_DEAD);   // 목록이 없으면 0
  if (KNOWN_DEAD.size) console.log("  뺀 닻을 가리켜 «닻없음» 에서 뺀 참조 " + graphKnown);
  check("닻 없는 참조가 거의 없다", all.stats.dead - graphKnown <= 5, String(all.stats.dead - graphKnown));
  check("고립 node 를 안 만든다", all.nodes.every((n) => n.deg >= 1));
  check("node 는 파일 단위 — 중복 없음", new Set(all.nodes.map((n) => n.id)).size === all.nodes.length);

  const cat = tagCatalog(recs, index);
  check("tag 목록이 선다", cat.length > 500, cat.length + "개");
  check("목록이 참조 많은 순", cat.length < 2 || cat[0].refs >= cat[1].refs);
  console.log("  가장 많이 인용된 tag — " + cat[0].label + " (" + cat[0].series + " · " + cat[0].refs + ")");

  console.log("  계열별 (그 계열만 남겼을 때) —");
  const per = {};
  for (const s of ["파일", "절", "SR", "DD", "WP", "IT", "OC"]) {
    const inc = seriesInclude(cat, s);
    const g = buildGraph(recs, index, { include: inc });
    per[s] = g;
    console.log(
      "    " + (s + "    ").slice(0, 4) + " tag " + String(inc.size).padStart(5) +
        " · edge " + String(g.edges.length).padStart(5) + " · node " + String(g.nodes.length).padStart(5)
    );
  }

  /* --- filter 의미론 (design.md §3.3) --- */
  check("포함은 «줄이기만» 한다", per.SR.edges.length < all.edges.length);
  check("계열이 갈린다 — SR ≠ DD", per.SR.edges.length !== per.DD.edges.length);

  const top = cat[0];
  const ex = buildGraph(recs, index, { exclude: new Set([top.num]) });
  check("배제가 edge 를 줄인다", ex.edges.length < all.edges.length, "-" + (all.edges.length - ex.edges.length));

  const both = buildGraph(recs, index, {
    include: seriesInclude(cat, "IT"),
    exclude: seriesInclude(cat, "IT"),
  });
  check("포함=배제 면 빈 graph (포함 먼저, 배제 나중)", both.edges.length === 0, String(both.edges.length));

  const selfOn = buildGraph(recs, index, { selfLoops: true });
  check("자기참조 토글이 듣는다", selfOn.edges.length > all.edges.length,
    "+" + (selfOn.edges.length - all.edges.length));

  const d10 = buildGraph(recs, index, { minDegree: 10 });
  check("최소 차수가 듣는다", d10.nodes.length < all.nodes.length, "node " + d10.nodes.length + " · edge " + d10.edges.length);

  /* --- 배치가 도는가 · 얼마나 걸리나 --- */
  console.log("\n=== 14. 배치 (Barnes-Hut) ===");
  const sr = per.SR;
  seedPositions(sr.nodes);
  let t0 = Date.now();
  let moved = 0;
  for (let i = 0; i < 120; i++) moved = layoutStep(sr.nodes, sr.edges, 30, 20 * (1 - i / 120), null);
  console.log("  SR — node " + sr.nodes.length + " · 120회 " + (Date.now() - t0) + "ms · 마지막 이동 " + moved.toFixed(3));
  check("SR 배치가 유한하다", sr.nodes.every((n) => isFinite(n.x) && isFinite(n.y)));

  seedPositions(all.nodes);
  t0 = Date.now();
  for (let i = 0; i < 60; i++) layoutStep(all.nodes, all.edges, 30, 20, null);
  const ms = Date.now() - t0;
  console.log("  전체 — node " + all.nodes.length + " · 60회 " + ms + "ms  (" + (ms / 60).toFixed(1) + "ms/회)");
  check("전체 배치가 유한하다", all.nodes.every((n) => isFinite(n.x) && isFinite(n.y)));
  // 걸린 시간은 판정하지 않는다 — 기록만 한다(설계 [DD-TT-14]<!--r678006650716--> · Q-539 (1) · timing_gate.js)
  console.log("  NOTE  걸린 시간   — " + timingRecord(ms / 60, process.env).note);

  // 성능은 «고정 합성 입력» 의 힘 계산 횟수와 두 배 비율로 판정한다 — 문서 양 · 장치 · 부하와 무관하다(synth_graph.js)
  const pv = synth.perfVerdict(synth.measure(sandbox));
  check("배치 셈 — 고정 합성 입력(노드당 횟수 · 두 배 비율)", pv.pass, pv.note);

  // 같은 입력이 같은 그림을 준다 — 난수를 안 쓰기 때문이다
  const a1 = buildGraph(recs, index, { include: seriesInclude(cat, "OC") });
  const a2 = buildGraph(recs, index, { include: seriesInclude(cat, "OC") });
  seedPositions(a1.nodes);
  seedPositions(a2.nodes);
  for (let i = 0; i < 30; i++) {
    layoutStep(a1.nodes, a1.edges, 30, 10, null);
    layoutStep(a2.nodes, a2.edges, 30, 10, null);
  }
  check("두 번 돌려도 같은 자리", a1.nodes.every((n, i) => n.x === a2.nodes[i].x && n.y === a2.nodes[i].y));
}

console.log("\n" + (ok ? "== 전부 통과 ==" : "== 실패 있음 =="));
process.exit(ok ? 0 : 1);
