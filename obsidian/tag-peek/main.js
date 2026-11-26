"use strict";

/*
 * Tag Peek
 *
 * 문서 체계 §4.3 「가리킴 — SSOT · Tag」 의 표기를 화면에서 따라가 준다.
 * 올려놓으면 그 번호가 가리키는 «절» 이 뜨고, 누르면 그 자리로 간다.
 *
 *   [별명]<!--r번호-->            형태 2 — 링크가 아니라 «그냥 글자» 다
 *   [별명](경로)<!--r번호-->      형태 3 — 링크이나 «파일 맨 위» 만 연다
 *
 * 둘 다 숨은 번호가 목적지를 확정하고 있으므로, 그 번호로 닻을 찾아
 * 표시를 걸고 클릭 이동을 붙인다. 문서 원문은 한 글자도 고치지 않는다.
 *
 * 설계 원칙 (DESIGN.md §3)
 *   (1) 닻이 정본이다 — `Tag.md` 를 읽지 않는다. 사전은 생성물이라 낡으면 틀린 자리를 준다.
 *   (2) 틀린 자리에 붙이느니 안 붙인다 — 원문과 DOM 이 대응하지 않으면 그 참조만 «포기» 한다.
 *   (3) 섹션 컨테이너에는 요소를 넣지 않는다 — 읽기뷰 가상화 레이아웃이 죽는다.
 *   (4) 문서를 고치지 않는다.
 *
 * 범위 — 1단계: 해석기 · 읽기 뷰 장식 · 클릭 이동.
 *        2단계: 절 단위 팝업 미리보기.
 *        3단계(아직): 소스 모드 · 형태 4·5(평문·마커) · 설정 탭.
 */

const obsidian = require("obsidian");
const { Plugin, Notice, TFile, Component, debounce } = obsidian;

/**
 * 요소인가 — 어느 창의 요소든(설계 DD-TT-14 · 2026-11-26).
 * `instanceof` 로 «본 창» 의 HTMLElement 와 견주면 본 창의 요소만 알아본다. 새 창(pop-out)의 요소는 그 창의
 * HTMLElement 라 거기서 걸러져, 새 창에 리스너를 걸어도 첫 줄에서 돌아갔다.
 */
function isEl(x) {
  return !!x && x.nodeType === 1 && typeof x.closest === "function";
}

/** setTooltip 은 비교적 최근 API 다 — 없으면 브라우저 기본 툴팁으로 내려앉는다. */
const setTip =
  typeof obsidian.setTooltip === "function"
    ? obsidian.setTooltip
    : (el, text) => {
        el.title = text;
      };

const REF_CLASS = "tag-peek-ref";
const DEAD_CLASS = "tag-peek-dead";
const FILE_CLASS = "tag-peek-file";
const POP_CLASS = "tag-peek-popover";

const GRIP_CLASS = "tag-peek-pop-grip";

/* 팝업 손잡이 */
const HOVER_DELAY_MS = 260; // 올려놓고 이만큼 머물러야 뜬다
const CLOSE_DELAY_MS = 200; // 벗어나고 이만큼 지나야 닫힌다(팝업으로 옮겨갈 틈)

/**
 * 크기는 «사람이 정한다» — 설정 탭에서도, 팝업 모서리를 끌어서도.
 * 끈 크기는 설정에 되돌아가 저장되므로 둘이 갈라지지 않는다.
 */
const DEFAULT_SETTINGS = {
  width: 520, // 팝업 폭(px) — 폭은 고정이라야 글줄이 안정된다
  maxHeight: 440, // 최대 높이(px) — 내용이 짧으면 그만큼만 커진다
  maxLines: 80, // 미리보기에 담을 최대 줄
  fontScale: 100, // 글자 크기(%) — 줄이면 한 화면에 더 들어간다
  sourceMode: true, // 편집(소스) 화면에서도 표시할까
  emptyNoticeShown: false, // «닻이 하나도 없다» 안내를 이미 했나 — 설정이 아니라 «기억» 이다
};

/**
 * 닻이 하나도 없을 때 하는 말.
 *
 * 이 플러그인은 표기가 없는 볼트에서 **오류 없이 아무것도 안 한다** — 그것이 옳은 동작이다.
 * 그런데 처음 켠 사람에게는 그 «무반응» 이 고장과 구분되지 않는다.
 * 그래서 까닭을 한 번 말한다. 두 번은 안 한다 — 알고 나면 그때부터는 소음이다.
 *
 * 줄바꿈을 넣지 않는다. Notice 의 줄 처리는 테마가 정하므로 한 문단으로 흘려보낸다.
 */
const EMPTY_HINT =
  "Tag Peek — 닻을 하나도 못 찾았다. 이 볼트의 문서에 «Tag 표기»" +
  "(절 닻 <!--t번호--> · frontmatter 의 tag:)가 없다는 뜻이고, 고장이 아니다. " +
  "표기가 있는 볼트에서만 할 일이 생긴다.";

const LIMITS = {
  width: [240, 1200],
  maxHeight: [160, 1200],
  maxLines: [10, 400],
  fontScale: [60, 140],
};

const clamp = (v, [lo, hi]) => Math.min(hi, Math.max(lo, Math.round(Number(v) || 0)));

/**
 * 캐시 형태가 바뀌면 올린다 — 올리면 전량 다시 읽는다.
 *
 *   2 → 3 (v0.5.0)  `refs` 가 «개수» 에서 «[[번호, 줄], …]» 로 바뀌었다.
 */
const CACHE_VERSION = 3;

/**
 * 색인 캐시는 «따로» 둔다.
 *
 * `data.json` 은 Obsidian 이 설정을 담는 자리다. 400KB 짜리 색인을 거기 섞으면
 * 설정을 한 칸 고칠 때마다 그 덩치를 다시 쓰고, 두 쓰기가 서로를 덮는다.
 */
const CACHE_FILE = ".obsidian/plugins/tag-peek/index-cache.json";

/** 자가 진단 산출물 · 그리고 «다음 적재 때 한 번 돌려라» 는 신호 파일 */
const SELFCHECK_OUT = ".obsidian/plugins/tag-peek/selfcheck.md";
const SELFCHECK_FLAG = ".obsidian/plugins/tag-peek/.selfcheck";

/** 후처리기 순서. reading-line-numbers(기본 0) «뒤» 에 돌아 그쪽 셈을 흔들지 않는다. */
const POST_ORDER = 100;

/* ------------------------------------------------------------------ */
/* 표기 정규식                                                          */
/* ------------------------------------------------------------------ */

/** 절 닻 — `[별명]<!--t번호-->` */
const RE_ANCHOR = /\[([^\[\]]+)\]<!--t(\d{12,})-->/g;

/** 참조 — 형태 2·3 을 «한 번에» 훑는다. 2번 그룹이 있으면 형태 3(경로 있음)이다. */
const RE_REF = /\[([^\[\]]+)\](\([^)]*\))?<!--r(\d{12,})-->/g;

/** 기계 지시. `no_check` 는 «예시라 가리킴이 아니다» 는 뜻이므로 그 줄은 통째로 건너뛴다. */
const RE_NO_CHECK = /<!--tag:[^>]*no_check[^>]*-->/;

/** 참조의 «번호» 만 — 앞에 무엇이 붙었는지는 classifyRef 가 가른다. */
const RE_REF_NUM = /<!--r(\d{12,})-->/g;

/**
 * 형태 5(마커) — `Tag[r번호]`.
 *
 * 숨을 수 없는 자리(code fence 안)에 사는 참조다. `maskCode` 가 그 줄을 비우므로
 * 장식기는 못 보지만 **관계로는 살아 있다.** graph 는 그것도 edge 로 센다.
 */
const RE_MARKER = /Tag\[r(\d{12,})\]/g;

/**
 * 형태 4(평문)의 «앞 경계».
 *
 * 별명이 없으므로 어디까지가 표기인지 글자로 정해야 한다.
 * 실측(2026-08-23 · 151건)에서 이 구분자들로 끊으면 147건(97.4%)이 정확히 잘린다.
 * 나머지는 백틱이 섞인 자리이고, 그것은 아래에서 걸러 «포기» 한다.
 */
const RE_PLAIN_STOP = /[|·:：(\[,;—]/;

/** 렌더되면 «글자가 달라지는» 서식 — 이게 섞이면 화면에서 못 찾으므로 포기한다. */
const RE_MARKUP = /[*`~<>]/;

const PLAIN_MAX = 60;

/* ------------------------------------------------------------------ */
/* 원문 다듬기                                                          */
/* ------------------------------------------------------------------ */

/**
 * 코드가 «그대로 보이는» 자리를 지운다 — 규격이 그 자리를 이미 대상에서 뺐다.
 *
 *   - 펜스(``` · ~~~) 안: 줄을 통째로 비운다
 *   - 인라인 백틱 span: «같은 길이의 공백» 으로 덮는다
 *
 * 줄 «개수» 는 반드시 보존한다 — 줄번호가 이 배열의 인덱스에서 나오기 때문이다.
 */
function maskCode(raw) {
  const lines = raw.split("\n");
  let fence = null;

  for (let i = 0; i < lines.length; i++) {
    const L = lines[i];

    if (fence === null) {
      const open = L.match(/^\s*(`{3,}|~{3,})/);
      if (open) {
        fence = open[1][0];
        lines[i] = "";
        continue;
      }
      // 인라인 백틱 안은 글자가 그대로 보이므로 표기가 살지 않는다
      lines[i] = L.replace(/`[^`]*`/g, (s) => " ".repeat(s.length));
      continue;
    }

    const close = L.match(/^\s*(`{3,}|~{3,})\s*$/);
    lines[i] = "";
    if (close && close[1][0] === fence) fence = null;
  }

  return lines;
}

/** frontmatter 의 파일 닻 — `tag: t번호` */
function readFileTag(raw) {
  const fm = raw.match(/^---\r?\n([\s\S]*?)\r?\n---/);
  if (!fm) return null;
  const m = fm[1].match(/^tag:\s*t(\d{12,})\s*$/m);
  return m ? m[1] : null;
}

/**
 * 한 문서에서 닻을 모은다.
 *
 * 닻의 «자리» 가 미리보기 범위를 정한다(규격: "판정 열쇠는 «닻의 자리» 다").
 * 여기서는 자리만 기록해 두고, 실제 잘라내기는 2단계가 쓴다.
 */
function parseDoc(raw) {
  const anchors = [];
  const lines = maskCode(raw);

  /**
   * 참조를 «개수» 가 아니라 «번호» 로 모은다 — `[[번호, 줄], …]`.
   *
   * v0.4.x 는 수만 셌다. 그것은 자가 진단이 «가장 빽빽한 문서» 를 고르는 데는
   * 충분했지만, graph 는 «누가 누구를 가리키나» 를 묻는다. 정체가 있어야 edge 가 선다.
   * 줄 번호를 함께 담는 것은 나중에 «인용한 자리» 로 갈 수 있게 하기 위해서다.
   */
  const refs = [];

  for (let i = 0; i < lines.length; i++) {
    const L = lines[i];
    if (!L) continue;

    if (L.indexOf("<!--r") !== -1 && !RE_NO_CHECK.test(L)) {
      // 형태 2·3 만이 아니라 4(평문)까지 담는다 — 관계는 별명 유무와 무관하다
      RE_REF_NUM.lastIndex = 0;
      let r;
      while ((r = RE_REF_NUM.exec(L))) refs.push([r[1], i]);
    }

    if (L.indexOf("<!--t") === -1) continue;

    const h = L.match(/^(#{1,6})\s/);
    const kind = h ? "heading" : /^\s*\|/.test(L) ? "row" : "body";

    RE_ANCHOR.lastIndex = 0;
    let m;
    while ((m = RE_ANCHOR.exec(L))) {
      anchors.push({ num: m[2], alias: m[1], line: i, kind, level: h ? h[1].length : 0 });
    }
  }

  /*
   * 형태 5(마커)는 code fence «안» 에 산다. `maskCode` 가 그 줄을 통째로 비웠으므로
   * 위 순회에서는 보이지 않는다. 원문을 따로 훑되 줄 번호는 같은 색인을 쓴다
   * — `maskCode` 가 줄 «개수» 를 보존하기 때문이다.
   */
  if (raw.indexOf("Tag[r") !== -1) {
    const rawLines = raw.split("\n");
    for (let i = 0; i < rawLines.length; i++) {
      const L = rawLines[i];
      if (L.indexOf("Tag[r") === -1) continue;
      RE_MARKER.lastIndex = 0;
      let m;
      while ((m = RE_MARKER.exec(L))) refs.push([m[1], i]);
    }
  }

  return { anchors, fileTag: readFileTag(raw), refs };
}

/**
 * 참조 앞에 무엇이 붙었나로 «형태» 를 가른다.
 *
 *   [별명](경로)<!--r-->  → 3 · 화면에서는 <a> 다
 *   [별명]<!--r-->        → 2 · 화면에서는 그냥 글자다
 *   평문<!--r-->          → 4 · 별명이 없다. 앞 경계를 글자로 정해야 한다
 *
 * 못 가르거나 못 믿겠으면 `null` 을 준다 — 붙이지 않는 쪽이 낫다(설계 원칙 2).
 */
function classifyRef(before) {
  const m3 = before.match(/\[([^\[\]]+)\]\(([^)]*)\)$/);
  if (m3) return { form: 3, alias: m3[1] };

  const m2 = before.match(/\[([^\[\]]+)\]$/);
  if (m2) return { form: 2, alias: m2[1], needle: "[" + m2[1] + "]" };

  let i = before.length;
  while (i > 0 && !RE_PLAIN_STOP.test(before[i - 1])) i--;
  const frag = before.slice(i).trim();

  if (!frag || frag.length > PLAIN_MAX || RE_MARKUP.test(frag)) return null;
  return { form: 4, alias: frag, needle: frag };
}

/* ------------------------------------------------------------------ */
/* DOM 헬퍼                                                             */
/* ------------------------------------------------------------------ */

/**
 * 장식 후보 텍스트 노드를 문서 순서로 모은다.
 *
 * 거르는 것 — 코드 자리(글자가 그대로 보인다) · 이미 감싼 자리 ·
 * 그리고 «섹션 컨테이너의 직속 텍스트»(설계 원칙 3).
 */
function textNodesOf(root) {
  const isContainer = root.tagName === "DIV";
  const walker = document.createTreeWalker(root, NodeFilter.SHOW_TEXT, {
    acceptNode(n) {
      // 형태 4 의 표기에는 대괄호가 없다 — «[ 가 있는 노드만» 으로 좁히면 그것을 놓친다
      if (!n.data || !n.data.trim()) return NodeFilter.FILTER_REJECT;
      const p = n.parentElement;
      if (!p) return NodeFilter.FILTER_REJECT;
      if (p.closest("code, pre, ." + REF_CLASS)) return NodeFilter.FILTER_REJECT;
      if (isContainer && p === root) return NodeFilter.FILTER_REJECT;
      return NodeFilter.FILTER_ACCEPT;
    },
  });

  const out = [];
  let n;
  while ((n = walker.nextNode())) out.push(n);
  return out;
}

/**
 * 텍스트 노드의 [start, start+len) 을 span 으로 감싼다.
 * 감싼 span 과 «남은 꼬리 노드» 를 함께 돌려준다 — 다음 탐색이 꼬리에서 이어져야 한다.
 */
function wrapRange(node, start, len) {
  const mid = node.splitText(start);
  const tail = mid.splitText(len);
  const span = document.createElement("span");
  mid.parentNode.insertBefore(span, mid);
  span.appendChild(mid);
  return { span, tail };
}

/* ------------------------------------------------------------------ */
/* 표시 문구                                                            */
/* ------------------------------------------------------------------ */

function baseName(path) {
  const i = path.lastIndexOf("/");
  return i === -1 ? path : path.slice(i + 1);
}

/* ------------------------------------------------------------------ */
/* 미리보기 — 닻의 «자리» 가 범위를 정한다                                */
/* ------------------------------------------------------------------ */

/**
 * 규격의 *"판정 열쇠는 «닻의 자리» 다"* 를 그대로 쓴다.
 * 제목 줄이면 그 절, 표 행이면 머리글 + 그 행, frontmatter 면 파일 앞부분이다.
 */
function sliceFor(dest, raw, lineCap) {
  const cap = lineCap || DEFAULT_SETTINGS.maxLines;
  const lines = raw.split("\n");
  const masked = maskCode(raw); // 줄 수가 같다 — 펜스 안의 `#` 을 제목으로 오인하지 않으려고 쓴다

  if (dest.kind === "file") {
    let start = 0;
    if (/^---\r?\n/.test(raw)) {
      for (let i = 1; i < lines.length; i++) {
        if (/^---\s*$/.test(lines[i])) {
          start = i + 1;
          break;
        }
      }
    }
    while (start < lines.length && !lines[start].trim()) start++;
    return lines.slice(start, start + cap);
  }

  if (dest.kind === "heading") {
    const level = dest.level || 6;
    let end = lines.length;
    for (let i = dest.line + 1; i < lines.length; i++) {
      const m = masked[i].match(/^(#{1,6})\s/);
      if (m && m[1].length <= level) {
        end = i;
        break;
      }
    }
    return lines.slice(dest.line, end);
  }

  if (dest.kind === "row") {
    // 표 머리글을 함께 보인다 — 행만 떼면 «무슨 열인지» 를 잃는다.
    // 중간 행들은 넣지 않는다. 궁금한 것은 그 행이다.
    for (let i = dest.line - 1; i >= 0 && i > dest.line - 200; i--) {
      const L = lines[i];
      if (!L.trim() || L.indexOf("|") === -1) break; // 표가 여기서 끊긴다
      if (/^\s*\|?[\s:]*-{2,}/.test(L) && i > 0) return [lines[i - 1], L, lines[dest.line]];
    }
    return [lines[dest.line]];
  }

  // 본문 — 빈 줄로 둘러싸인 덩이 하나
  let s = dest.line;
  let e = dest.line;
  while (s > 0 && lines[s - 1].trim()) s--;
  while (e + 1 < lines.length && lines[e + 1].trim()) e++;
  return lines.slice(s, e + 1);
}

function buildPreview(dest, raw, maxLines) {
  const lineCap = maxLines || DEFAULT_SETTINGS.maxLines;
  const charCap = lineCap * 80;

  let out = sliceFor(dest, raw, lineCap);
  let more = false;

  if (out.length > lineCap) {
    out = out.slice(0, lineCap);
    more = true;
  }

  let md = out.join("\n");
  if (md.length > charCap) {
    md = md.slice(0, charCap);
    more = true;
  }

  // 자르다 펜스가 열린 채 끝나면 닫아 준다 — 안 닫으면 나머지가 통째로 코드가 된다
  if ((md.match(/^\s*(```|~~~)/gm) || []).length % 2 === 1) md += "\n```";

  return { md, more };
}

/** MarkdownRenderer.render 는 비교적 최근 API 다 — 옛 이름으로 내려앉는다. */
async function renderMarkdown(app, md, el, sourcePath, component) {
  const MR = obsidian.MarkdownRenderer;
  if (MR && typeof MR.render === "function") return MR.render(app, md, el, sourcePath, component);
  if (MR && typeof MR.renderMarkdown === "function")
    return MR.renderMarkdown(md, el, sourcePath, component);
  el.textContent = md; // 그래도 안 되면 «글자» 라도 보인다
}

function titleFor(dest) {
  const name = baseName(dest.path);
  if (dest.kind === "file") return name;
  return name + (dest.alias ? "  ·  " + dest.alias : ":" + (dest.line + 1));
}

function describe(dest) {
  const name = baseName(dest.path);
  if (dest.kind === "file") return name + " — 파일 전체";
  const where = dest.kind === "row" ? "표 행" : dest.kind === "heading" ? "절" : "본문";
  return name + ":" + (dest.line + 1) + "  (" + where + ")";
}

const sleep = () => new Promise((r) => setTimeout(r, 0));

/* ------------------------------------------------------------------ */
/* 소스 모드 — CodeMirror 6                                             */
/* ------------------------------------------------------------------ */

/**
 * 이 볼트는 `livePreview: false` 라 편집이 «소스 모드» 다.
 * 거기서는 숨은 번호가 글자로 보이므로 «찾기» 문제가 없다 —
 * 정규식이 짚은 자리에 표시를 걸면 그만이다.
 *
 * 표시는 읽기 뷰와 «같은 클래스·같은 data-*» 를 쓴다.
 * 그래서 호버·팝업·이동을 다시 짜지 않는다 — 위임 리스너가 그대로 받는다.
 *
 * 형태 4·5 는 여기서 «온전히» 산다. 읽기 뷰에서는 평문의 경계를 글자로 추측해야 하고
 * 마커는 코드 블록 안이라 손댈 수 없지만, 소스에서는 둘 다 그냥 글자다.
 */
function buildEditorExtension(plugin) {
  let cmView, cmState;
  try {
    cmView = require("@codemirror/view");
    cmState = require("@codemirror/state");
  } catch (e) {
    console.log("[tag-peek] CodeMirror 를 못 불러왔다 — 소스 모드 표시는 건너뛴다", e);
    return null;
  }
  if (!cmView || !cmView.ViewPlugin || !cmState || !cmState.RangeSetBuilder) return null;

  const { ViewPlugin, Decoration } = cmView;
  const { RangeSetBuilder } = cmState;

  /** 표기 하나 → 꾸밈 하나. 번호를 못 찾으면 «닻 없음» 으로 보인다. */
  const markFor = (num) => {
    const dest = plugin.index.get(num);
    const cls =
      "tag-peek-ref tag-peek-src" +
      (dest ? (dest.kind === "file" ? " " + FILE_CLASS : "") : " " + DEAD_CLASS);
    const attributes = { "data-tag-peek-num": num };
    if (dest) {
      attributes["data-tag-peek-path"] = dest.path;
      attributes["data-tag-peek-line"] = String(dest.line);
      attributes["aria-label"] = describe(dest);
    } else {
      attributes["aria-label"] = "닻을 못 찾음 — 번호 " + num;
    }
    return Decoration.mark({ class: cls, attributes });
  };

  const build = (view) => {
    const b = new RangeSetBuilder();
    try {
      if (!plugin.ready || !plugin.settings || !plugin.settings.sourceMode) return b.finish();

      for (const { from, to } of view.visibleRanges) {
        const text = view.state.doc.sliceString(from, to);

        // 형태 2·3·4 와 형태 5 를 «한 번에» 훑는다 — RangeSetBuilder 는 순서대로만 받는다
        const re = /(?:\[[^\[\]\n]+\](?:\([^)\n]*\))?)?<!--r(\d{12,})-->|Tag\[r(\d{12,})\]/g;
        let m;
        while ((m = re.exec(text))) {
          const num = m[1] || m[2];
          b.add(from + m.index, from + m.index + m[0].length, markFor(num));
        }
      }
    } catch (e) {
      // 여기서 던지면 «편집기가» 깨진다 — 표시를 잃는 편이 낫다
      console.log("[tag-peek] 소스 모드 표시를 만들다 실패", e);
      return new RangeSetBuilder().finish();
    }
    return b.finish();
  };

  return ViewPlugin.fromClass(
    class {
      constructor(view) {
        this.decorations = build(view);
      }
      update(u) {
        if (u.docChanged || u.viewportChanged || u.selectionSet) this.decorations = build(u.view);
      }
    },
    { decorations: (v) => v.decorations }
  );
}

/* ------------------------------------------------------------------ */
/* 플러그인                                                             */
/* ------------------------------------------------------------------ */

module.exports = class TagPeekPlugin extends Plugin {
  async onload() {
    /** path -> { stamp, anchors, fileTag } */
    this.recs = Object.create(null);
    /** 번호 -> { path, line, kind, alias, level } */
    this.index = new Map();
    /** 번호 하나가 두 자리를 주는 경우 — 규격 위반이라 세어서 알린다 */
    this.collisions = [];
    this.ready = false;
    /** 자가 진단이 «장식 없는 화면» 을 재려고 잠시 올리는 깃발 */
    this.suspended = false;
    /** 색인 작업이 겹치지 않게 하는 깃발 */
    this.busy = false;
    /** getSectionInfo 가 주는 «파일 전체» 를 쪼갠 결과 — 한 칸짜리 기억 */
    this.lineCache = { key: null, lines: null };

    /* 팝업 상태 — 한 번에 하나만 뜬다 */
    this.popEl = null;
    this.popComponent = null;
    this.popDest = null;
    this.hoverNode = null;
    this.openTimer = 0;
    this.closeTimer = 0;
    this.popWatch = 0;
    this.pendingHide = false;
    this.hoverLock = null;

    this.resizing = false;

    await this.loadSettings();
    this.applyStyle();
    this.addSettingTab(new TagPeekSettingTab(this.app, this));

    this.saveSoon = debounce(() => this.saveData(this.settings), 400, true);
    this.reindex = debounce(() => this.rebuildIndexMap(), 250, true);
    this.revalidateSoon = debounce(() => this.revalidate("창 활성화"), 1500, true);

    this.registerMarkdownPostProcessor((el, ctx) => this.decorate(el, ctx), POST_ORDER);

    const ext = buildEditorExtension(this);
    if (ext) this.registerEditorExtension(ext);

    // 클릭은 «위임» 한다 — 후처리기는 스크롤마다 수천 번 도는데
    // 그때마다 리스너를 달면 그대로 샌다.
    this.registerDomEvent(document, "click", (ev) => this.onClick(ev), true);

    // 호버도 같은 이유로 위임한다 — 후처리기는 스크롤마다 수천 번 돈다
    this.registerDomEvent(document, "mouseover", (ev) => this.onHover(ev), true);
    this.registerDomEvent(document, "mouseout", (ev) => this.onHoverOut(ev), true);

    this.registerDomEvent(document, "keydown", (ev) => {
      if (ev.key === "Escape") this.hidePopover();
    });

    /* --- 팝업이 «남지 않게» 하는 안전장치들 ------------------------------
     * 호버로 여는 것은 «닫는 신호를 놓치기 쉽다». 창 밖에서 손을 떼거나,
     * 다른 탭으로 가거나, 창이 비활성이 되면 mouseout 이 아예 오지 않는다.
     * ------------------------------------------------------------------ */
    this.registerDomEvent(document, "mouseup", () => this.endResizeSafety(), true);
    this.registerDomEvent(window, "blur", () => {
      this.endResizeSafety();
      this.hidePopover();
    });
    this.registerEvent(this.app.workspace.on("active-leaf-change", () => this.hidePopover()));
    this.registerEvent(this.app.workspace.on("layout-change", () => this.hidePopover()));

    // 팝업 «밖» 이 스크롤되면 자리가 어긋난다 — 안에서 읽는 중이면 그대로 둔다
    this.registerDomEvent(document, "scroll", (ev) => this.onScroll(ev), true);

    /* --- 새 창(pop-out)에서도 같다(설계 DD-TT-14 · 2026-11-25) ----------------
     * 위의 위임 리스너는 «본 창» 의 document 에만 걸린다. 새 창은 문서가 따로라
     * 그 창의 참조를 가리켜도 아무 일이 없었다 — 창이 열릴 때 그 창에도 건다.
     * 본 창의 동작은 그대로다.
     * ------------------------------------------------------------------ */
    this.hookedWindows = new Set([window]);
    this.registerEvent(this.app.workspace.on("window-open", (_ww, win) => this.hookWindow(win)));
    this.app.workspace.onLayoutReady(() => {
      // 보관함을 열 때 이미 떠 있던 새 창(복원된 배치)도 건다
      this.app.workspace.iterateAllLeaves((leaf) => {
        const win = leaf.view && leaf.view.containerEl && leaf.view.containerEl.win;
        if (win) this.hookWindow(win);
      });
    });

    this.addCommand({
      id: "rebuild-index",
      name: "색인 다시 만들기",
      callback: () => this.buildIndex(true),
    });

    this.addCommand({
      id: "index-status",
      name: "색인 현황",
      callback: () => this.reportStatus(),
    });

    this.addCommand({
      id: "revalidate",
      name: "바깥에서 바뀐 것 다시 확인",
      callback: () => this.revalidate("명령"),
    });

    this.addCommand({
      id: "find-dead-refs",
      name: "닻 없는 참조 찾기",
      callback: () => this.findDeadRefs(),
    });

    this.addCommand({
      id: "self-check",
      name: "자가 진단 (결과를 selfcheck.md 로 쓴다)",
      callback: () => this.selfCheck(),
    });

    /* --- Tag 그래프 (v0.5.0) --------------------------------------
     * 링크가 아닌 «숨은 번호» 로 이어진 관계는 Obsidian 의 graph 화면에
     * 나오지 않는다. 실측(2026-08-24)에서 file 단위 edge 6,305 중 2,909(46%)가
     * 그렇게 보이지 않았다. 그 절반을 여기서 그린다.
     * ------------------------------------------------------------ */
    this.registerView(GRAPH_VIEW, (leaf) => new TagGraphView(leaf, this));

    this.addCommand({
      id: "open-graph",
      name: "Tag 그래프 열기",
      callback: () => this.openGraph(),
    });

    this.addRibbonIcon("git-fork", "Tag 그래프", () => this.openGraph());

    // 창이 다시 활성화되면 바깥 편집을 확인한다 — junction 뒤는 이벤트가 오지 않는다
    this.registerDomEvent(window, "focus", () => this.revalidateSoon());

    // 신호 파일을 놓아 두면 «다시 적재하지 않고» 진단을 시킬 수 있다
    this.registerInterval(
      window.setInterval(() => {
        this.consumeSelfCheckFlag().catch(() => {});
      }, 10000)
    );

    this.app.workspace.onLayoutReady(async () => {
      await this.buildIndex(false);
      await this.consumeSelfCheckFlag();
    });

    this.registerEvent(this.app.vault.on("modify", (f) => this.onChanged(f)));
    this.registerEvent(this.app.vault.on("create", (f) => this.onChanged(f)));
    this.registerEvent(this.app.vault.on("delete", (f) => this.onRemoved(f.path)));
    this.registerEvent(
      this.app.vault.on("rename", (f, oldPath) => {
        this.onRemoved(oldPath);
        this.onChanged(f);
      })
    );
  }

  onunload() {
    this.resizing = false;
    this.hoverLock = null;
    this.hidePopover();
    document.querySelectorAll("." + REF_CLASS).forEach((el) => {
      el.classList.remove(REF_CLASS, DEAD_CLASS, FILE_CLASS);
      delete el.dataset.tagPeekNum;
      delete el.dataset.tagPeekPath;
      delete el.dataset.tagPeekLine;
    });
  }

  /* ---------------- 설정 ---------------- */

  async loadSettings() {
    const saved = (await this.loadData()) || {};

    // 설정 키만 골라 온다 — 옛 판은 색인(400KB)까지 data.json 에 넣었다.
    const picked = {};
    for (const k of Object.keys(DEFAULT_SETTINGS)) if (k in saved) picked[k] = saved[k];

    this.settings = Object.assign({}, DEFAULT_SETTINGS, picked);
    for (const k of Object.keys(LIMITS)) this.settings[k] = clamp(this.settings[k], LIMITS[k]);

    // 낡은 덩치가 섞여 있었으면 그 자리에서 걷어낸다
    if (saved.recs) await this.saveData(this.settings);
  }

  async saveSettings() {
    for (const k of Object.keys(LIMITS)) this.settings[k] = clamp(this.settings[k], LIMITS[k]);
    await this.saveData(this.settings);
    this.applyStyle();
  }

  /**
   * 크기를 CSS 변수로 내보낸다 — 스타일시트가 그 변수만 읽으므로
   * 설정이 바뀌면 «다음 팝업» 이 아니라 지금 떠 있는 것까지 곧바로 따라온다.
   */
  applyStyle() {
    // 본 창과 건 새 창 모두 — 새 창의 팝업도 같은 크기를 읽는다(설계 DD-TT-14)
    for (const win of this.hookedWindows || [window]) {
      if (!win.document || !win.document.body) continue;
      const s = win.document.body.style;
      s.setProperty("--tag-peek-w", this.settings.width + "px");
      s.setProperty("--tag-peek-h", this.settings.maxHeight + "px");
      s.setProperty("--tag-peek-font", this.settings.fontScale / 100 + "em");
    }
  }

  /**
   * 새 창 하나에 본 창과 같은 위임 리스너를 건다(설계 DD-TT-14) — 한 창에 한 번만.
   * registerDomEvent 로 걸어 plugin 을 끄면 함께 풀린다.
   */
  hookWindow(win) {
    if (!win || !win.document || this.hookedWindows.has(win)) return;
    this.hookedWindows.add(win);
    const doc = win.document;
    this.registerDomEvent(doc, "click", (ev) => this.onClick(ev), true);
    this.registerDomEvent(doc, "mouseover", (ev) => this.onHover(ev), true);
    this.registerDomEvent(doc, "mouseout", (ev) => this.onHoverOut(ev), true);
    this.registerDomEvent(doc, "keydown", (ev) => {
      if (ev.key === "Escape") this.hidePopover();
    });
    this.registerDomEvent(doc, "mouseup", () => this.endResizeSafety(), true);
    this.registerDomEvent(win, "blur", () => {
      this.endResizeSafety();
      this.hidePopover();
    });
    this.registerDomEvent(doc, "scroll", (ev) => this.onScroll(ev), true);
    this.registerDomEvent(win, "unload", () => this.hookedWindows.delete(win));
    this.applyStyle();
  }

  /** 팝업 «밖» 이 스크롤되면 자리가 어긋난다 — 안에서 읽는 중이면 그대로 둔다 */
  onScroll(ev) {
    if (!this.popEl) return;
    const t = isEl(ev.target) ? ev.target : null;
    if (t && t.closest && t.closest("." + POP_CLASS)) return;
    this.hidePopover();
  }

  /** 색인 캐시 — `data.json`(설정)과 «다른 파일» 이다. */
  async loadCache() {
    try {
      if (!(await this.app.vault.adapter.exists(CACHE_FILE))) return null;
      return JSON.parse(await this.app.vault.adapter.read(CACHE_FILE));
    } catch (e) {
      return null;
    }
  }

  async saveCache(recs) {
    try {
      await this.app.vault.adapter.write(
        CACHE_FILE,
        JSON.stringify({ version: CACHE_VERSION, plugin: this.manifest.version, recs })
      );
    } catch (e) {
      console.log("[tag-peek] 색인 캐시를 못 썼다", e);
    }
  }

  /* ---------------- 해석기 ---------------- */

  /**
   * 파일의 «지금» 도장 — `TFile.stat` 이 아니라 파일시스템을 직접 본다.
   *
   * 이 볼트의 문서는 전부 **junction 뒤**에 있고, 바깥의 CLI 가 그 실물을 고친다.
   * Windows 의 디렉터리 변경 알림은 junction 을 넘어오지 않으므로
   * **Obsidian 의 파일 캐시가 조용히 낡는다**(2026-08-23 실측: 87개 문서가 낡아
   * 파일 닻 60개가 색인에서 빠졌고, 참조 110건이 «닻 없음» 으로 보였다).
   * 전량 stat 은 54ms 다 — 진실을 보는 값으로 싸다.
   */
  async stampOf(path) {
    try {
      const st = await this.app.vault.adapter.stat(path);
      return st ? st.mtime + ":" + st.size : "?";
    } catch (e) {
      return "?";
    }
  }

  /** 같은 이유로 `cachedRead` 가 아니라 어댑터로 직접 읽는다. */
  async parsePath(path, stamp) {
    const parsed = parseDoc(await this.app.vault.adapter.read(path));
    return { stamp, anchors: parsed.anchors, fileTag: parsed.fileTag, refs: parsed.refs };
  }

  /**
   * 볼트 전량을 훑어 닻을 모은다.
   *
   * `mtime:size` 도장이 같으면 다시 읽지 않는다 — 두 번째 실행부터는 «바뀐 파일만» 이다.
   * 50개마다 양보해 시작을 막지 않는다.
   */
  async buildIndex(force) {
    const t0 = Date.now();
    const files = this.app.vault.getMarkdownFiles();

    let cached = Object.create(null);
    if (!force) {
      const saved = await this.loadCache();
      if (saved && saved.version === CACHE_VERSION && saved.recs) cached = saved.recs;
    }

    const next = Object.create(null);
    let read = 0;

    for (let i = 0; i < files.length; i++) {
      const path = files[i].path;
      const stamp = await this.stampOf(path);
      let rec = cached[path];

      if (!rec || rec.stamp !== stamp) {
        rec = await this.parsePath(path, stamp);
        read++;
      }

      next[path] = rec;
      if (i % 50 === 49) await sleep();
    }

    this.recs = next;
    this.rebuildIndexMap();
    this.ready = true;

    await this.saveCache(next);

    this.rerenderOpenViews();
    this.refreshEditors();

    const ms = Date.now() - t0;

    /* 문서는 있는데 닻이 없다 — «표기를 안 쓰는 볼트» 다. 고장이 아니다. */
    const empty = this.index.size === 0 && files.length > 0;

    if (force) {
      // 사람이 부른 것이니 결과가 무엇이든 답한다
      new Notice(
        empty
          ? EMPTY_HINT
          : "Tag Peek — 색인 " + this.index.size + "개 (" + files.length + "개 문서 · " + ms + "ms)"
      );
    } else if (empty && !this.settings.emptyNoticeShown) {
      new Notice(EMPTY_HINT, 12000);
      this.settings.emptyNoticeShown = true;
      this.saveSoon();
    }

    // 닻이 생기면 «했다» 를 되돌린다 — 나중에 다시 비면 그때는 다시 말해야 한다
    if (!empty && this.settings.emptyNoticeShown) {
      this.settings.emptyNoticeShown = false;
      this.saveSoon();
    }
    console.log(
      "[tag-peek] 색인 " +
        this.index.size +
        "개 · 문서 " +
        files.length +
        "개 중 " +
        read +
        "개 읽음 · " +
        ms +
        "ms" +
        (this.collisions.length ? " · 번호 충돌 " + this.collisions.length + "건" : "")
    );
  }

  /** recs 에서 «번호 -> 목적지» 지도를 다시 만든다. 1천여 항목이라 통째로 다시 만드는 편이 안전하다. */
  rebuildIndexMap() {
    const index = new Map();
    const collisions = [];

    for (const path of Object.keys(this.recs)) {
      const rec = this.recs[path];

      if (rec.fileTag) {
        if (index.has(rec.fileTag)) collisions.push([rec.fileTag, index.get(rec.fileTag).path, path]);
        else index.set(rec.fileTag, { path, line: 0, kind: "file", alias: null, level: 0 });
      }

      for (const a of rec.anchors) {
        if (index.has(a.num)) {
          collisions.push([a.num, index.get(a.num).path, path]);
          continue;
        }
        index.set(a.num, { path, line: a.line, kind: a.kind, alias: a.alias, level: a.level });
      }
    }

    this.index = index;
    this.collisions = collisions;
  }

  async onChanged(file) {
    if (!(file instanceof TFile) || file.extension !== "md") return;
    this.recs[file.path] = await this.parsePath(file.path, await this.stampOf(file.path));
    this.reindex();
  }

  /**
   * 재확인 스윕 — 도장만 전량 대조하고 «바뀐 것만» 다시 읽는다.
   *
   * `vault.on("modify")` 는 **볼트 안에서 고친 것만** 알린다.
   * junction 뒤를 바깥 CLI 가 고치면 그 이벤트가 오지 않으므로,
   * 창이 다시 활성화될 때 스스로 확인한다(전량 stat 54ms).
   */
  async revalidate(reason) {
    if (this.busy || !this.ready) return;
    this.busy = true;
    try {
      const t0 = Date.now();
      const files = this.app.vault.getMarkdownFiles();
      const next = Object.create(null);
      let changed = 0;

      for (let i = 0; i < files.length; i++) {
        const path = files[i].path;
        const stamp = await this.stampOf(path);
        let rec = this.recs[path];
        if (!rec || rec.stamp !== stamp) {
          rec = await this.parsePath(path, stamp);
          changed++;
        }
        next[path] = rec;
        if (i % 100 === 99) await sleep();
      }

      const dropped = Object.keys(this.recs).length - Object.keys(next).length;
      this.recs = next;

      if (changed || dropped) {
        this.rebuildIndexMap();
        await this.saveCache(next);
        this.rerenderOpenViews();
        console.log(
          "[tag-peek] 재확인(" + reason + ") — " + changed + "개 다시 읽음 · " +
          (Date.now() - t0) + "ms · 색인 " + this.index.size
        );
      }
    } catch (e) {
      console.log("[tag-peek] 재확인 실패", e);
    } finally {
      this.busy = false;
    }
  }

  onRemoved(path) {
    if (!(path in this.recs)) return;
    delete this.recs[path];
    this.reindex();
  }

  /* ---------------- 장식기 ---------------- */

  decorate(el, ctx) {
    if (!this.ready || this.suspended) return; // suspended — 자가 진단의 대조 실험용

    const info = ctx.getSectionInfo(el);
    if (!info || typeof info.lineStart !== "number") return; // PDF 내보내기 · 임베드 등

    // info.text 는 «파일 전체» 다. 한 파일의 섹션들은 잇달아 그려지므로
    // 쪼갠 결과를 한 칸만 기억해도 스크롤 중 같은 파일을 수백 번 다시 쪼개는 일이 없어진다.
    const key = ctx.sourcePath + ":" + info.text.length;
    if (this.lineCache.key !== key) this.lineCache = { key, lines: info.text.split("\n") };
    const all = this.lineCache.lines;

    // 혹시 섹션 본문만 오는 경우에도 죽지 않게 방어한다.
    const seg = all.length > info.lineEnd ? all.slice(info.lineStart, info.lineEnd + 1) : all;

    const linked = []; // 형태 3 — <a> 로 그려져 있다
    const bare = []; // 형태 2·4 — 그냥 글자다. «한 목록» 이라야 순서가 맞는다

    for (const L of maskCode(seg.join("\n"))) {
      if (!L || L.indexOf("<!--r") === -1) continue;
      if (RE_NO_CHECK.test(L)) continue; // 규격을 «가르치는» 예시 — 가리킴이 아니다

      RE_REF_NUM.lastIndex = 0;
      let m;
      while ((m = RE_REF_NUM.exec(L))) {
        const kind = classifyRef(L.slice(0, m.index));
        if (!kind) continue; // 못 믿을 자리 — 그 참조만 포기한다
        if (kind.form === 3) linked.push({ alias: kind.alias, num: m[1] });
        else bare.push({ needle: kind.needle, num: m[1], form: kind.form });
      }
    }

    if (linked.length) this.decorateLinks(el, linked, ctx);
    if (bare.length) this.decorateText(el, bare, ctx);
  }

  /** 형태 3 — 이미 <a> 로 그려져 있다. 감싸지 않고 그 요소에 표시만 건다. */
  decorateLinks(el, refs, ctx) {
    const anchors = Array.from(el.querySelectorAll("a"));
    let i = 0;

    for (const ref of refs) {
      const want = ref.alias.trim();
      while (i < anchors.length && anchors[i].textContent.trim() !== want) i++;
      if (i >= anchors.length) return; // 원칙 2 — 대응이 끊기면 나머지는 포기한다
      this.attach(anchors[i], ref);
      i++;
    }
  }

  /**
   * 형태 2 — 읽기 뷰에서 `[별명]` 은 «그냥 글자» 라 감쌀 span 을 우리가 만든다.
   *
   * 원문의 참조 순서대로 «앞에서부터» 찾는다. 별명은 겹칠 수 있으므로(규격이 허용한다)
   * 글자만으로는 못 가른다 — 가르는 것은 순서와 번호다.
   */
  decorateText(el, refs, ctx) {
    const nodes = textNodesOf(el);
    if (!nodes.length) return;

    let ni = 0;

    for (const ref of refs) {
      const needle = ref.needle;
      let hit = -1;

      while (ni < nodes.length) {
        const idx = nodes[ni].data.indexOf(needle);
        if (idx !== -1) {
          hit = idx;
          break;
        }
        ni++;
      }

      if (hit === -1) return; // 못 찾으면 그 뒤도 믿을 수 없다 — 포기한다

      const { span, tail } = wrapRange(nodes[ni], hit, needle.length);
      this.attach(span, ref);

      // 다음 탐색은 «꼬리» 에서 이어간다 — 그래서 시작 오프셋은 늘 0 이다
      nodes[ni] = tail;
    }
  }

  /** 표시를 걸고 목적지를 data-* 로 남긴다. 클릭은 위임 리스너가 받는다. */
  /**
   * 참조 요소 하나에 표지를 단다 — 이 plugin 의 후처리기가 쓰고, 형제 plugin 검토 화면(Chain Review)도
   * 이 plugin 을 이름(`tag-peek`)으로 찾아 이 함수 하나로 부른다(설계 DD-TT-14 · 2026-11-25).
   * `ref` 는 `{ num }` 만 있으면 된다 — 서명을 바꾸면 검토 화면의 참조 번호 표지가 조용히 빠진다.
   */
  attach(node, ref) {
    node.classList.add(REF_CLASS);
    node.dataset.tagPeekNum = ref.num;

    const dest = this.index.get(ref.num);
    if (!dest) {
      // 닻이 없어도 «막다른 길» 로 두지 않는다 — 번호를 보여 검색으로 넘어갈 창구를 만든다
      node.classList.add(DEAD_CLASS);
      delete node.dataset.tagPeekPath;
      setTip(node, "닻을 못 찾음 — 번호 " + ref.num);
      return;
    }

    if (dest.kind === "file") node.classList.add(FILE_CLASS);
    node.dataset.tagPeekPath = dest.path;
    node.dataset.tagPeekLine = String(dest.line);
    setTip(node, describe(dest));
  }

  /* ---------------- 이동 ---------------- */

  onClick(ev) {
    const target = ev.target;
    if (!isEl(target)) return;

    // 팝업 안을 누르면 그 문서로 간다 — 다만 «진짜 링크» 는 제 갈 길을 가게 둔다
    if (target.closest("." + POP_CLASS)) {
      if (target.closest("a")) return;
      if (target.closest("." + GRIP_CLASS)) return; // 손잡이는 크기 조절용이다
      if (this.justResized) {
        ev.preventDefault();
        ev.stopPropagation();
        return;
      }
      const dest = this.popDest;
      if (!dest) return;
      ev.preventDefault();
      ev.stopPropagation();
      this.hidePopover();
      this.navigate(dest.path, dest.line, ev);
      return;
    }

    const node = target.closest("." + REF_CLASS);
    if (!node) {
      if (this.popEl) this.hidePopover();
      return;
    }

    // 편집기 «안» 에서는 맨 클릭을 가로채지 않는다 — 그것은 «커서를 놓는» 동작이다.
    // 따라갈 때는 Obsidian 관례대로 Ctrl/Cmd 를 누른다.
    if (node.closest(".cm-editor") && !(ev.ctrlKey || ev.metaKey)) return;

    const path = node.dataset.tagPeekPath;
    if (!path) {
      // 닻 없는 참조 — 번호를 알려 주고 끝낸다(형태 3 이면 원래 링크가 살아 있게 둔다)
      if (node.tagName !== "A") new Notice("Tag Peek — 닻 없음 · 번호 " + node.dataset.tagPeekNum);
      return;
    }

    // 형태 3 의 <a> 는 파일 «맨 위» 를 연다. 우리가 먼저 잡아 그 절로 보낸다.
    ev.preventDefault();
    ev.stopPropagation();

    const line = Number(node.dataset.tagPeekLine);
    this.hidePopover();
    this.navigate(path, line, ev);
  }

  async navigate(path, line, ev) {
    const file = this.app.vault.getAbstractFileByPath(path);
    if (!(file instanceof TFile)) {
      new Notice("Tag Peek — 파일을 찾지 못했다: " + path);
      return;
    }

    const where = ev.ctrlKey || ev.metaKey ? "tab" : ev.shiftKey ? "split" : false;
    const leaf = this.app.workspace.getLeaf(where);
    await leaf.openFile(file, { eState: { line: line } });
  }

  /* ---------------- 팝업 ---------------- */

  /**
   * 왜 자작인가 — 네이티브 `hover-link` 은 «파일» 단위다.
   * 참조의 절반 이상이 절을 가리키고 대상 문서는 70KB 급이라,
   * 파일 맨 위를 띄우는 것은 질문에 답을 안 하는 것이다(DESIGN.md §4.3).
   */
  onHover(ev) {
    const t = isEl(ev.target) ? ev.target : null;
    if (!t) return;
    this.overEl = t; // 커서가 마지막으로 들어온 자리 — 새 창에서 감시의 둘째 증인(startPopWatch)

    // 팝업 «안» 으로 들어오면 닫기를 멈춘다 — 안에서 읽을 수 있어야 한다
    if (this.popEl && t.closest("." + POP_CLASS)) {
      this.cancelClose();
      return;
    }

    const node = t.closest("." + REF_CLASS);
    if (!node) return;

    // 자가 진단이 «이 참조만» 재겠다고 걸어 둔 자물쇠.
    // 진단이 스크롤하는 동안 커서 «아래로» 내용이 지나가며 진짜 호버가 발생하는데,
    // 그것이 합성 호버와 싸워 엉뚱한 팝업을 재게 만든다(2026-08-23 실측).
    if (this.hoverLock && node !== this.hoverLock) return;

    // 형태 3 은 «네이티브 미리보기» 도 뜬다 — 두 개가 겹치므로 그쪽을 막는다.
    // 포착 단계에서 끊어야 컨테이너에 걸린 위임 리스너가 못 본다.
    if (node.tagName === "A") ev.stopPropagation();

    if (!node.dataset.tagPeekPath) return;
    if (this.hoverNode === node) {
      this.cancelClose();
      return;
    }

    this.cancelClose();
    window.clearTimeout(this.openTimer);
    this.hoverNode = node;
    this.openTimer = window.setTimeout(() => {
      const dest = this.index.get(node.dataset.tagPeekNum);
      if (dest) this.showPopover(node, dest);
    }, HOVER_DELAY_MS);
  }

  onHoverOut(ev) {
    if (!ev.relatedTarget) this.overEl = null; // 창 밖으로 나갔다 — 이 창에는 커서 아래가 없다
    const t = isEl(ev.target) ? ev.target : null;
    if (!t) return;
    if (!t.closest("." + REF_CLASS) && !t.closest("." + POP_CLASS)) return;

    // 참조 → 팝업, 팝업 → 팝업 안쪽 이동은 «나간 것» 이 아니다
    const to = isEl(ev.relatedTarget) ? ev.relatedTarget : null;
    if (to && (to.closest("." + POP_CLASS) || to.closest("." + REF_CLASS) === this.hoverNode)) return;

    this.scheduleClose();
  }

  scheduleClose() {
    this.cancelClose();
    this.closeTimer = window.setTimeout(() => this.hidePopover(), CLOSE_DELAY_MS);
  }

  cancelClose() {
    window.clearTimeout(this.closeTimer);
    this.closeTimer = 0;
  }

  async showPopover(node, dest) {
    this.hidePopover();
    // hidePopover 가 hoverNode 를 비운다 — 지금 띄우려는 것은 «이» 참조이므로 되돌려 놓는다.
    // 안 되돌리면 아래 «옮겨갔나» 검사에 자기 자신이 걸려 팝업이 영영 안 뜬다.
    this.hoverNode = node;

    let raw;
    try {
      raw = await this.app.vault.adapter.read(dest.path);
    } catch (e) {
      return;
    }

    // 읽는 사이에 다른 참조로 옮겨갔으면 버린다
    if (this.hoverNode !== node || !node.isConnected) return;

    const { md, more } = buildPreview(dest, raw, this.settings.maxLines);

    // 팝업은 가리킨 참조가 든 창의 문서에 붙인다 — 새 창이면 그 창이다(설계 DD-TT-14)
    const document = node.ownerDocument || window.document;
    const pop = document.createElement("div");
    pop.className = POP_CLASS;

    const head = document.createElement("div");
    head.className = "tag-peek-pop-head";
    head.textContent = titleFor(dest);
    pop.appendChild(head);

    const body = document.createElement("div");
    body.className = "tag-peek-pop-body markdown-rendered";
    pop.appendChild(body);

    if (more) {
      const foot = document.createElement("div");
      foot.className = "tag-peek-pop-more";
      foot.textContent = "… 잘렸다 — 눌러서 문서로";
      pop.appendChild(foot);
    }

    // 모서리 손잡이 — 끌어서 크기를 바꾼다. 놓으면 설정에 저장된다.
    const grip = document.createElement("div");
    grip.className = GRIP_CLASS;
    setTip(grip, "끌어서 크기 조절 · 두 번 눌러 기본값");
    grip.addEventListener("mousedown", (ev) => this.startResize(ev, pop));
    grip.addEventListener("dblclick", (ev) => {
      ev.preventDefault();
      ev.stopPropagation();
      this.settings.width = DEFAULT_SETTINGS.width;
      this.settings.maxHeight = DEFAULT_SETTINGS.maxHeight;
      pop.style.width = "";
      pop.style.maxHeight = "";
      this.saveSettings();
      new Notice("Tag Peek — 팝업 크기를 기본값으로");
    });
    pop.appendChild(grip);

    document.body.appendChild(pop);

    const comp = new Component();
    comp.load();
    this.popComponent = comp;
    this.popEl = pop;
    this.popDest = dest;
    this.popAnchor = node;

    try {
      await renderMarkdown(this.app, md, body, dest.path, comp);
    } catch (e) {
      body.textContent = md;
    }

    if (this.popEl === pop) {
      this.positionPopover(pop, node);
      this.startPopWatch();
    }
  }

  /** 화면 밖으로 나가면 뒤집는다 — 아래가 좁으면 위로, 오른쪽이 좁으면 왼쪽으로. */
  positionPopover(pop, node) {
    // 창의 크기는 그 참조가 든 창의 것이다 — 새 창이면 그 창(설계 DD-TT-14)
    const window = (node.ownerDocument && node.ownerDocument.defaultView) || globalThis.window;
    const r = node.getBoundingClientRect();
    const p = pop.getBoundingClientRect();
    const gap = 6;
    const pad = 8;

    let top = r.bottom + gap;
    if (top + p.height > window.innerHeight - pad) {
      const above = r.top - gap - p.height;
      top = above > pad ? above : Math.max(pad, window.innerHeight - p.height - pad);
    }

    let left = r.left;
    if (left + p.width > window.innerWidth - pad) left = window.innerWidth - p.width - pad;
    if (left < pad) left = pad;

    pop.style.top = Math.round(top) + "px";
    pop.style.left = Math.round(left) + "px";
    pop.classList.add("is-placed");
  }

  /**
   * 모서리를 끌어 크기를 바꾼다.
   *
   * 끄는 동안에는 «닫지 않는다» — 손이 팝업 밖으로 나가도 마찬가지다.
   * 다 끌고 나서야 그 크기를 설정에 되돌려 저장하므로, 설정 탭과 갈라지지 않는다.
   *
   * 끄는 사건은 팝업이 있는 창의 문서에서 받는다 — 새 창(pop-out)의 끌기는 본 창 문서에 오지 않는다
   * (설계 DD-TT-14 «새 창에서도 같다» · 2026-11-26 손 확인 «popup 된 창에서 창의 크기 조절이 안됨.»).
   */
  startResize(ev, pop) {
    ev.preventDefault();
    ev.stopPropagation();
    const doc = pop.ownerDocument || window.document;
    const win = doc.defaultView || window;

    this.resizing = true;
    this.cancelClose();
    pop.classList.add("is-resizing");

    const startX = ev.clientX;
    const startY = ev.clientY;
    const rect = pop.getBoundingClientRect();
    const startW = rect.width;
    const startH = rect.height;

    const onMove = (e) => {
      const w = clamp(startW + (e.clientX - startX), LIMITS.width);
      const h = clamp(startH + (e.clientY - startY), LIMITS.maxHeight);
      pop.style.width = w + "px";
      pop.style.maxHeight = h + "px";
      this.settings.width = w;
      this.settings.maxHeight = h;
    };

    const onUp = () => {
      doc.removeEventListener("mousemove", onMove, true);
      doc.removeEventListener("mouseup", onUp, true);
      pop.classList.remove("is-resizing");
      this.resizing = false;
      // 끌고 난 «직후의 click» 은 이동 명령이 아니다 — 삼킨다
      this.justResized = true;
      win.setTimeout(() => (this.justResized = false), 250);
      // 커진 팝업이 화면 밖으로 나갔을 수 있다
      if (this.popEl === pop && this.popAnchor) this.positionPopover(pop, this.popAnchor);
      this.saveSettings();
    };

    doc.addEventListener("mousemove", onMove, true);
    doc.addEventListener("mouseup", onUp, true);
  }

  hidePopover() {
    // 끄는 «도중» 에만 미룬다. 미룬 것은 반드시 나중에 실행된다(endResizeSafety).
    if (this.resizing) {
      this.pendingHide = true;
      return;
    }

    window.clearTimeout(this.openTimer);
    this.cancelClose();
    this.stopPopWatch();
    this.hoverNode = null;
    this.popDest = null;
    this.popAnchor = null;
    this.pendingHide = false;

    if (this.popComponent) {
      try { this.popComponent.unload(); } catch (e) {}
      this.popComponent = null;
    }
    const pop = this.popEl;
    this.popEl = null;

    // «전부» 지운다 — this.popEl 하나만 지우면, 어떤 이유로든 손에서 놓친 팝업이
    // 화면에 그대로 남는다. 실제로 그랬다(2026-08-23 사용자 보고).
    // 모든 창에서 지운다 — 팝업은 가리킨 참조의 창에 붙으므로 본 창 문서만 훑으면
    // 새 창의 팝업이 남는다(설계 DD-TT-14 · 2026-11-26 손 확인).
    for (const doc of this.popDocuments(pop)) {
      doc.querySelectorAll("." + POP_CLASS).forEach((el) => {
        try { el.remove(); } catch (e) {}
      });
    }
  }

  /** 팝업이 있을 수 있는 문서 — 본 창 · 리스너를 건 새 창들 · 지금 팝업이 든 문서. */
  popDocuments(pop) {
    const docs = new Set([document]);
    for (const win of this.hookedWindows || []) {
      try { if (win.document) docs.add(win.document); } catch (e) {}
    }
    if (pop && pop.ownerDocument) docs.add(pop.ownerDocument);
    return docs;
  }

  /**
   * 팝업 감시 — «닫는 신호를 놓쳤을 때» 를 위한 바닥이다.
   *
   * mouseout 에만 기대면 놓치는 경우가 많다:
   *   - 가상화가 참조 노드를 통째로 걷어가면 그 노드에서는 이벤트가 아예 안 온다
   *   - 창 밖으로 커서가 나가거나, 다른 창이 앞에 오면 마찬가지다
   *
   * 그래서 «커서가 지금 어디 있나» 를 CSS `:hover` 로 직접 묻는다.
   * 참조 위도 팝업 위도 아니면 닫는다 — 이벤트가 왔든 안 왔든.
   */
  startPopWatch() {
    this.stopPopWatch();
    this.popWatch = window.setInterval(() => {
      if (!this.popEl) return this.stopPopWatch();
      if (this.resizing) return; // 끄는 중에는 커서가 어디든 상관없다
      if (this.hoverLock) return; // 자가 진단의 «합성» 호버는 :hover 가 잡지 못한다

      let overPop = false;
      let overRef = false;
      try {
        overPop = this.popEl.matches(":hover");
        overRef = !!this.popAnchor && this.popAnchor.isConnected && this.popAnchor.matches(":hover");
      } catch (e) {
        return;
      }
      // 새 창(pop-out)에서는 `:hover` 가 커서를 못 본다 — 팝업 안에 있어도 «아니오» 라 1초 남짓에 닫혔다
      // (2026-11-26 손 확인 «팝업 뜨고 1~2초사이에 바로 사라짐»). 그 창에서는 가리킴 사건이 남긴 자리를
      // 둘째 증인으로 함께 본다 — 창 밖으로 나가면 onHoverOut 이 그 자리를 비운다. 본 창은 그대로 `:hover` 만.
      const pop = this.popEl;
      const last = this.overEl;
      if (pop.ownerDocument !== document && last && last.isConnected) {
        if (pop.contains(last)) overPop = true;
        else if (this.popAnchor && this.popAnchor.contains(last)) overRef = true;
      }
      if (!overPop && !overRef) this.hidePopover();
    }, 400);
  }

  stopPopWatch() {
    if (this.popWatch) {
      window.clearInterval(this.popWatch);
      this.popWatch = 0;
    }
  }

  /**
   * 크기 조절이 «끝나지 않은 채» 남으면 팝업이 영영 안 닫힌다.
   *
   * 창 «밖» 에서 손을 떼면 grip 이 건 mouseup 이 오지 않는다.
   * 그래서 문서 전체의 mouseup 과 창 비활성에서도 반드시 푼다.
   */
  endResizeSafety() {
    if (!this.resizing) return;
    this.resizing = false;
    if (this.popEl) this.popEl.classList.remove("is-resizing");
    if (this.pendingHide) this.hidePopover();
  }

  /* ---------------- 그 밖 ---------------- */

  /**
   * 색인이 끝나기 «전» 에 그려진 화면은 표시가 없다 — 그 화면만 다시 그린다.
   * previewMode.rerender 는 공개 문서에 없는 자리라 있는지 확인하고 부른다.
   */
  /**
   * 편집기 확장을 다시 걸게 한다.
   *
   * 소스 모드의 표시는 «색인» 을 읽는데, 색인은 시작 뒤에 선다.
   * 그 사이에 열려 있던 편집기는 빈 색인으로 그려졌으므로 한 번 흔들어 준다.
   */
  refreshEditors() {
    try {
      if (typeof this.app.workspace.updateOptions === "function") this.app.workspace.updateOptions();
    } catch (e) {}
  }

  rerenderOpenViews() {
    for (const leaf of this.app.workspace.getLeavesOfType("markdown")) {
      const pm = leaf.view && leaf.view.previewMode;
      if (pm && typeof pm.rerender === "function") pm.rerender(true);
    }
  }

  /**
   * 자가 진단 — «살아 있는 화면» 을 재는 유일한 길이다.
   *
   * 밖(터미널)에서는 Obsidian 의 DOM 을 볼 수 없다. 그래서 플러그인이 스스로
   * 참조가 가장 빽빽한 문서를 새 탭에 «읽기 모드» 로 열어 세고, 탭을 닫는다.
   *
   * reading-line-numbers 와의 충돌은 «대조 실험» 으로 잰다 —
   * 장식을 끄고 한 번, 켜고 한 번 그려서 그쪽 산출물 수가 달라지는지 본다.
   * 스크롤 스윕은 «가상화» 를 건드린다 — 섹션을 뗐다 붙일 때 표시가 살아남는지 본다.
   */
  async selfCheck() {
    const out = [];
    const say = (s) => out.push(s === undefined ? "" : s);
    const wait = async (fn, ms) => {
      const t0 = Date.now();
      for (;;) {
        if (fn()) return true;
        if (Date.now() - t0 > ms) return false;
        await new Promise((r) => setTimeout(r, 100));
      }
    };

    let leaf = null;
    try {
      // 참조가 가장 빽빽한 문서를 고른다 — 없으면 진단할 것이 없다
      let target = null;
      let best = 0;
      for (const path of Object.keys(this.recs)) {
        const n = (this.recs[path].refs || []).length;
        if (n > best) { best = n; target = path; }
      }

      say("# Tag Peek 자가 진단");
      say();
      say("| 항목 | 값 |");
      say("|---|---|");
      say("| 시각 | " + new Date().toISOString() + " |");
      say("| Obsidian API | " + (obsidian.apiVersion || "?") + " |");
      say("| 색인 | 절 닻·파일 닻 합 " + this.index.size + " · 문서 " + Object.keys(this.recs).length + " |");
      say("| 번호 충돌 | " + this.collisions.length + "건 |");
      say("| 검사 대상 | `" + (target || "(없음)") + "` — 참조 " + best + "건 |");
      say();

      if (!target) {
        say("> 참조가 있는 문서를 못 찾았다. 색인이 비었을 수 있다.");
        return await this.writeSelfCheck(out.join("\n"));
      }

      const file = this.app.vault.getAbstractFileByPath(target);
      if (!(file instanceof TFile)) {
        say("> 대상 파일을 열 수 없었다: " + target);
        return await this.writeSelfCheck(out.join("\n"));
      }

      leaf = this.app.workspace.getLeaf("tab");
      await leaf.setViewState({ type: "markdown", state: { file: target, mode: "preview" } });

      // 탭을 «실제로 앞에» 세운다. 가려진 탭은 가상화가 레이아웃을 미루므로
      // 아무것도 안 그려진 화면을 재게 된다(2026-08-23 실측: 장식 62 → 6, 스윕 27단계 → 0).
      try {
        if (typeof this.app.workspace.revealLeaf === "function")
          await this.app.workspace.revealLeaf(leaf);
        if (typeof this.app.workspace.setActiveLeaf === "function")
          this.app.workspace.setActiveLeaf(leaf, { focus: true });
      } catch (e) {}

      // contentEl 을 «한 번» 잡아 두면 안 된다 — 뷰가 다시 만들어지는 순간 죽은 참조가 되고,
      // 그러면 이어지는 검사가 통째로 «0» 을 보고한다(2026-08-23 v0.4.0 실측).
      // 매번 잎에서 다시 물어본다.
      const box = () => {
        const ce = leaf && leaf.view && leaf.view.contentEl;
        if (!ce) return null;
        return ce.querySelector(".markdown-preview-view") || ce;
      };

      const ok = await wait(() => box() && box().querySelectorAll("p, table, h1, h2, h3, h4").length > 3, 8000);
      if (!ok) {
        say("> 읽기 뷰가 8초 안에 그려지지 않았다.");
        return await this.writeSelfCheck(out.join("\n"));
      }

      const count = (sel) => (box() ? box().querySelectorAll(sel).length : 0);

      /**
       * «스크롤할 수 있을 만큼» 레이아웃이 섰는지 본다.
       *
       * 블록 수만 보고 넘어가면 안 된다 — 25개쯤 그려진 채로도 «멎은» 것처럼 보이는데,
       * 그때 scrollHeight 는 아직 clientHeight 와 같아서 스윕이 0단계로 끝난다.
       */
      const waitLayout = async (maxMs) => {
        const t0 = Date.now();
        for (;;) {
          const s = box();
          if (s && s.scrollHeight > s.clientHeight + 50) return true;
          if (Date.now() - t0 > maxMs) return false;
          await new Promise((r) => setTimeout(r, 250));
        }
      };

      /**
       * 렌더가 «멎을» 때까지 기다린다.
       * 고정 대기는 빈 화면을 재게 만든다 — 첫 판(2026-08-23)이 그래서 0 을 보고했다.
       */
      const settle = async (maxMs) => {
        let prev = -1;
        const t0 = Date.now();
        for (;;) {
          const n = count("p, table, li, h1, h2, h3, h4, h5, h6");
          if (n === prev && n > 0) return n;
          prev = n;
          if (Date.now() - t0 > maxMs) return n;
          await new Promise((r) => setTimeout(r, 250));
        }
      };

      /** 내용이 «있는» 자리로 내려가서 잰다 — 문서 머리에는 표기가 드물다. */
      const goToContent = async () => {
        const s = box();
        if (s && s.scrollHeight > s.clientHeight) {
          s.scrollTop = Math.floor(s.scrollHeight * 0.35);
          await new Promise((r) => setTimeout(r, 300));
        }
        return await settle(6000);
      };

      /**
       * 조건에 맞는 참조를 «찾아서» 돌려준다 — 없으면 스크롤해 가며 찾는다.
       *
       * 한 화면만 보고 고르면 형태 3(링크)이 계속 표본에서 빠진다.
       * 전체의 37%인데 그 화면에 없었을 뿐인 것을 «없다» 로 읽으면 안 된다(2026-08-23 실측).
       */
      const findRef = async (pred) => {
        const s = box();
        if (!s) return null;
        const back = s.scrollTop;
        const step = Math.max(300, s.clientHeight - 100);
        for (let y = 0; y <= s.scrollHeight; y += step) {
          s.scrollTop = y;
          await new Promise((r) => setTimeout(r, 220));
          const cur = box();
          if (!cur) break;
          const hit = Array.from(cur.querySelectorAll("." + REF_CLASS)).find(pred);
          if (hit) return hit; // 찾은 «즉시» 준다 — 더 스크롤하면 떨어져 나간다
        }
        s.scrollTop = back;
        await new Promise((r) => setTimeout(r, 220));
        return null;
      };

      const rerender = async () => {
        const pm = leaf.view && leaf.view.previewMode;
        if (pm && typeof pm.rerender === "function") pm.rerender(true);
        await new Promise((r) => setTimeout(r, 300));
        await settle(6000);
        await waitLayout(6000);
        return await goToContent();
      };

      await settle(8000);
      const laidOut = await waitLayout(10000);
      await goToContent();
      const readyRefs = count("." + REF_CLASS);

      say("## 0. 화면이 잴 만한가");
      say();
      say("| 무엇 | 값 |");
      say("|---|---|");
      say("| 그려진 블록 | " + count("p, table, li, h1, h2, h3, h4, h5, h6") + " |");
      say("| 스크롤 가능 | " + (laidOut ? "예 ✅" : "**아니오 ⚠**") + " |");
      say("| 장식된 참조 | " + readyRefs + (readyRefs > 0 ? " ✅" : " **⚠**") + " |");
      say();
      if (!laidOut || readyRefs === 0) {
        say("> **아래 결과를 믿지 말 것.** 화면이 충분히 서지 않았다 —");
        say("> 0 은 «기능이 없다» 가 아니라 «잴 것이 없었다» 는 뜻이다.");
        say("> 탭이 가려졌거나 창이 활성이 아닐 때 가상화가 레이아웃을 미룬다.");
        say();
      }

      /* --- 대조 실험: reading-line-numbers 와 부딪히나 --- */
      this.suspended = true;
      await rerender();
      const baseRlnLine = count(".rln-line");
      const baseRlnNum = count(".rln-num");
      const baseBlocks = count("p, table, li");

      this.suspended = false;
      await rerender();
      const withRlnLine = count(".rln-line");
      const withRlnNum = count(".rln-num");
      const withBlocks = count("p, table, li");

      say("## 1. reading-line-numbers 와의 대조 실험");
      say();
      say("문서의 35% 지점까지 내려가 «렌더가 멎은 뒤» 잰 값이다.");
      say();
      say("| 무엇 | 장식 끄고 | 장식 켜고 | 판정 |");
      say("|---|--:|--:|---|");
      // 두 판에서 그려진 블록 수가 다르면 수를 나란히 놓을 수 없다 — 그때는 판정하지 않는다
      const verdict = (a, b) =>
        baseBlocks !== withBlocks ? "블록 수가 달라 보류" : a === b ? "같음 ✅" : "**달라짐 ⚠**";
      say("| `.rln-line` (줄 span) | " + baseRlnLine + " | " + withRlnLine + " | " + verdict(baseRlnLine, withRlnLine) + " |");
      say("| `.rln-num` (번호) | " + baseRlnNum + " | " + withRlnNum + " | " + verdict(baseRlnNum, withRlnNum) + " |");
      say("| 블록 수 (p/table/li) | " + baseBlocks + " | " + withBlocks + " | " + verdict(baseBlocks, withBlocks) + " |");
      say();
      if (baseRlnLine === 0 && baseRlnNum === 0) {
        say("> reading-line-numbers 산출물이 0 이다 — 그 플러그인이 꺼져 있거나 이 문서에 번호를 안 붙인다.");
        say("> 이 실험만으로는 «충돌 없음» 을 말할 수 없다.");
      }
      say();

      /* --- 장식 결과 --- */
      const total = count("." + REF_CLASS);
      const dead = count("." + DEAD_CLASS);
      const asFile = count("." + FILE_CLASS);
      const asLink = count("a." + REF_CLASS);
      const inCode = count("code ." + REF_CLASS + ", pre ." + REF_CLASS);

      say("## 2. 첫 화면의 장식 결과");
      say();
      say("| 무엇 | 수 |");
      say("|---|--:|");
      say("| 장식된 참조 | " + total + " |");
      say("| 그중 형태 3 (`<a>`) | " + asLink + " |");
      say("| 그중 파일 닻 | " + asFile + " |");
      say("| 닻 없음 | " + dead + " |");
      say("| **코드 자리 안에 잘못 붙은 것** | " + inCode + (inCode === 0 ? " ✅" : " ⚠") + " |");
      say();

      /* --- 호버 팝업 --- */
      const hovers = [];
      try {
        // 형태 2·3 을 각각 «찾자마자 바로» 검사한다.
        // 둘을 먼저 모아 두면, 두 번째를 찾느라 스크롤하는 사이 첫 번째가 떨어져 나간다.
        for (const wantLink of [false, true]) {
          const node = await findRef(
            (n) => (n.tagName === "A") === wantLink && !!n.dataset.tagPeekPath
          );
          if (!node) {
            hovers.push({ missing: wantLink ? "3 (링크)" : "2 (글자)" });
            continue;
          }

          this.hidePopover();
          await new Promise((r) => setTimeout(r, 150));

          // «이 참조만» 잰다 — 커서 아래로 내용이 지나가며 생기는 진짜 호버를 막고,
          // 합성 호버를 :hover 감시가 곧바로 닫아 버리는 것도 막는다
          this.hoverLock = node;

          node.dispatchEvent(new MouseEvent("mouseover", { bubbles: true, cancelable: true }));
          await new Promise((r) => setTimeout(r, HOVER_DELAY_MS + 1200));

          const pop = document.querySelector("." + POP_CLASS);
          const headEl = pop ? pop.querySelector(".tag-peek-pop-head") : null;
          const bodyEl = pop ? pop.querySelector(".tag-peek-pop-body") : null;
          const rec = {
            form: node.tagName === "A" ? "3 (링크)" : "2 (글자)",
            text: (node.textContent || "").slice(0, 26),
            want: (node.dataset.tagPeekPath || "").split("/").pop(),
            // 떨어져 나간 노드는 이벤트가 document 까지 못 간다 — «안 뜸» 의 흔한 원인이다
            connected: node.isConnected,
            shown: !!pop,
            head: headEl ? (headEl.textContent || "").slice(0, 46) : "",
            chars: bodyEl ? (bodyEl.textContent || "").length : 0,
            // 네이티브 미리보기가 «같이» 떠 있으면 두 개가 겹친다
            native: document.querySelectorAll(".hover-popover").length,
          };

          node.dispatchEvent(
            new MouseEvent("mouseout", { bubbles: true, cancelable: true, relatedTarget: box() })
          );
          await new Promise((r) => setTimeout(r, CLOSE_DELAY_MS + 600));
          rec.closed = !document.querySelector("." + POP_CLASS);
          this.hoverLock = null;
          hovers.push(rec);
        }
      } catch (e) {
        hovers.push({ error: String((e && e.message) || e) });
      }
      this.hoverLock = null;
      this.hidePopover();

      say("## 3. 호버 팝업 — 절이 뜨는가");
      say();
      if (!hovers.length) {
        say("> 이 화면에 올려놓을 참조가 없었다.");
      } else {
        say("| 형태 | 올린 글자 | 붙어 있나 | 떴나 | 머리글 | 본문 글자수 | 네이티브 겹침 | 벗어나면 닫히나 |");
        say("|---|---|---|---|---|--:|---|---|");
        for (const h of hovers) {
          if (h.error) {
            say("| — | — | — | — | — | — | — | **실패: " + h.error + "** |");
            continue;
          }
          if (h.missing) {
            say("| " + h.missing + " | — | — | **이 문서에서 못 찾음** | — | — | — | — |");
            continue;
          }
          const headOk = h.head && h.head.indexOf(h.want) !== -1;
          say(
            "| " + h.form +
            " | `" + h.text.replace(/\|/g, "\\|") + "`" +
            " | " + (h.connected ? "✅" : "**떨어짐 ⚠**") +
            " | " + (h.shown ? "✅" : "**아니오 ⚠**") +
            " | " + (h.head ? "`" + h.head.replace(/\|/g, "\\|") + "`" + (headOk ? " ✅" : " **⚠**") : "—") +
            " | " + h.chars + (h.chars > 0 ? " ✅" : " **⚠**") +
            " | " + (h.native === 0 ? "없음 ✅" : "**" + h.native + "개 ⚠**") +
            " | " + (h.closed ? "✅" : "**안 닫힘 ⚠**") + " |"
          );
        }
      }
      say();

      /* --- 가상화 스윕 --- */
      const seen = new Set();
      const samples = []; // 표본은 «살아 있을 때» 잡는다 — 스크롤을 되돌리면 그 노드는 사라진다
      const sweep = () => {
        if (!box()) return;
        box().querySelectorAll("." + REF_CLASS).forEach((n) => {
          const num = n.dataset.tagPeekNum;
          if (!num || seen.has(num)) return;
          seen.add(num);
          // 형태별로 «칸을 나눠» 담는다 — 안 나누면 앞쪽 형태가 자리를 다 먹어
          // 형태 3(전체의 37%)이 표본에 한 건도 안 들어온다(2026-08-23 실측).
          const isLink = n.tagName === "A";
          const have = samples.filter((s) => s.isLink === isLink).length;
          if (have < 6) {
            samples.push({
              num,
              path: n.dataset.tagPeekPath || "",
              line: Number(n.dataset.tagPeekLine),
              text: (n.textContent || "").slice(0, 40),
              isLink,
            });
          }
        });
      };
      sweep();
      const scroller = box();
      let steps = 0;
      if (scroller && scroller.scrollHeight > scroller.clientHeight) {
        const h = scroller.scrollHeight;
        for (let y = 0; y <= h; y += Math.max(300, scroller.clientHeight - 100)) {
          scroller.scrollTop = y;
          await new Promise((r) => setTimeout(r, 220));
          sweep();
          steps++;
          if (steps > 40) break;
        }
        scroller.scrollTop = 0;
        await new Promise((r) => setTimeout(r, 200));
        sweep();
      }

      say("## 4. 스크롤 스윕 (가상화 내성)");
      say();
      say("- 스크롤 " + steps + "단계 훑는 동안 만난 «서로 다른» 참조 번호: **" + seen.size + "개**");
      say("- 문서 전체 참조: " + best + "건 (같은 번호가 여러 번 나오므로 고유 수는 이보다 적다)");
      say("- 섹션을 뗐다 붙여도 표시가 다시 붙으면 이 수가 첫 화면보다 커진다 — 첫 화면 " + total + " → 스윕 " + seen.size);
      say();

      /* --- 표본 왕복 --- */
      say("## 5. 표본 왕복 — 가리키는 줄에 정말 그 닻이 있나");
      say();
      if (!samples.length) {
        say("> 장식된 참조를 하나도 못 잡았다.");
      } else {
        let pass = 0;
        say("| 화면 글자 | 형태 | 목적지 | 그 줄에 닻이 있나 |");
        say("|---|---|---|---|");
        for (const s of samples) {
          let ver = "— (닻 없음 표시)";
          if (s.path) {
            try {
              const raw = await this.app.vault.adapter.read(s.path);
              const dest = this.index.get(s.num);
              if (dest && dest.kind === "file") {
                ver = /^---/.test(raw) ? "파일 닻 ✅" : "**frontmatter 없음 ⚠**";
              } else {
                const line = raw.split("\n")[s.line];
                ver = line && line.indexOf("<!--t" + s.num + "-->") !== -1 ? "✅" : "**어긋남 ⚠**";
              }
            } catch (e) {
              ver = "**읽기 실패 ⚠**";
            }
          }
          if (ver.indexOf("✅") !== -1) pass++;
          const txt = s.text.replace(/\|/g, "\\|");
          say(
            "| `" + txt + "` | " + (s.isLink ? "3 (링크)" : "2 (글자)") + " | " +
            (s.path ? s.path.split("/").pop() + ":" + (s.line + 1) : "—") + " | " + ver + " |"
          );
        }
        say();
        say("**표본 " + samples.length + "건 중 " + pass + "건이 가리키는 줄에 닻이 실재한다.**");
      }
      say();

      /* --- 클릭 왕복 — «맨 뒤» 에 둔다 --------------------------------
       *
       * 이 검사는 탭을 열고 닫으므로 «화면을 흔든다».
       * 앞에 두었더니(2026-08-23 실측) 첫 클릭 뒤 임시 탭의 DOM 이 떨어져 나가
       * 그 뒤의 스윕·표본이 통째로 0 이 됐다. 파괴적인 검사는 마지막이다.
       * ---------------------------------------------------------------- */
      const clicks = [];
      try {
        // 스윕이 스크롤을 맨 위로 되돌려 놓았다 — 문서 «머리» 에는 표기가 드물다.
        // 내용이 있는 자리로 다시 내려가지 않으면 「누를 참조가 없다」로 끝난다(2026-08-23 실측).
        await goToContent();
        await settle(4000);
        // 호버 검사와 같은 이유로 «찾자마자 바로» 누른다
        for (const wantLink of [false, true]) {
          const node = await findRef(
            (n) => (n.tagName === "A") === wantLink && !!n.dataset.tagPeekPath
          );
          if (!node) {
            clicks.push({ missing: wantLink ? "3 (링크)" : "2 (글자)" });
            continue;
          }

          const want = {
            form: node.tagName === "A" ? "3 (링크)" : "2 (글자)",
            text: (node.textContent || "").slice(0, 26),
            path: node.dataset.tagPeekPath,
            line: Number(node.dataset.tagPeekLine),
            attached: node.isConnected, // 떨어져 나간 노드는 이벤트가 document 까지 못 간다
          };

          const before = new Set(this.app.workspace.getLeavesOfType("markdown"));
          // Ctrl+클릭 = 새 탭. 사용자의 열린 탭을 건드리지 않고 «열었다 닫는다».
          node.dispatchEvent(
            new MouseEvent("click", { bubbles: true, cancelable: true, ctrlKey: true })
          );

          // 고정 대기 대신 «열릴 때까지» 기다린다 — 큰 파일은 1초로 모자란다
          let got = null;
          for (let k = 0; k < 30; k++) {
            await new Promise((r) => setTimeout(r, 100));
            const opened = this.app.workspace
              .getLeavesOfType("markdown")
              .filter((l) => !before.has(l));
            const cand = opened.length ? opened[opened.length - 1] : null;
            if (cand && cand.view && cand.view.file) {
              got = cand;
              break;
            }
          }

          want.gotPath = got && got.view && got.view.file ? got.view.file.path : null;
          want.ok = want.gotPath === want.path;

          const opened = this.app.workspace
            .getLeavesOfType("markdown")
            .filter((l) => !before.has(l));
          want.opened = opened.length;
          for (const l of opened) {
            try { l.detach(); } catch (e) {}
          }
          await new Promise((r) => setTimeout(r, 300));
          want.viewAlive = !!box(); // 이 검사가 임시 탭을 죽였나
          clicks.push(want);
        }
      } catch (e) {
        clicks.push({ error: String((e && e.message) || e) });
      }

      say("## 6. 클릭 왕복 — 눌러서 그 자리로 가는가");
      say();
      if (!clicks.length) {
        say("> 이 화면에 누를 참조가 없었다.");
      } else {
        say("| 형태 | 누른 글자 | 붙어 있나 | 가야 할 곳 | 새 탭 | 실제로 열린 곳 | 판정 | 검사 뒤 화면 |");
        say("|---|---|---|---|--:|---|---|---|");
        for (const c of clicks) {
          if (c.error) {
            say("| — | — | — | — | — | — | **실패: " + c.error + "** | — |");
            continue;
          }
          if (c.missing) {
            say("| " + c.missing + " | — | — | — | — | — | **이 문서에서 못 찾음** | — |");
            continue;
          }
          say(
            "| " + c.form +
            " | `" + c.text.replace(/\|/g, "\\|") + "`" +
            " | " + (c.attached ? "✅" : "**떨어짐 ⚠**") +
            " | " + c.path.split("/").pop() + ":" + (c.line + 1) +
            " | " + c.opened +
            " | " + (c.gotPath ? c.gotPath.split("/").pop() : "(안 열림)") +
            " | " + (c.ok ? "✅" : "**어긋남 ⚠**") +
            " | " + (c.viewAlive ? "살아 있음" : "**죽음 ⚠**") + " |"
          );
        }
      }
      /* --- Tag Graph (v0.5.0) --------------------------------------
       * 조립은 `tools/logic_check.js` 가 Obsidian 없이도 재지만,
       * «창이 열리고 실제로 그려지는가» 는 살아 있는 앱에서만 볼 수 있다.
       * ------------------------------------------------------------ */
      say();
      say("## Tag Graph");
      say();

      let gleaf = null;
      try {
        const cat = tagCatalog(this.recs, this.index);
        const all = buildGraph(this.recs, this.index, {});

        say("| 항목 | 값 |");
        say("|---|---|");
        say("| 전체 | node " + all.nodes.length + " · edge " + all.edges.length + " |");
        say("| 참조 | " + all.stats.total + " · 닻 없음 " + all.stats.dead + " · 자기참조 " + all.stats.self + " |");
        say("| tag 목록 | " + cat.length + "개 |");
        say("| 가장 많이 인용된 tag | " + cat[0].label + " (" + cat[0].series + " · " + cat[0].refs + "회) |");
        say();

        say("| 계열 | tag | edge | node |");
        say("|---|--:|--:|--:|");
        for (const s of ["파일", "절", "SR", "DD", "WP", "IT", "OC"]) {
          const inc = seriesInclude(cat, s);
          const g = buildGraph(this.recs, this.index, { include: inc });
          say("| " + s + " | " + inc.size + " | " + g.edges.length + " | " + g.nodes.length + " |");
        }
        say();

        /*
         * «새 탭» 이 아니라 «이미 화면에 서 있는 잎» 을 쓴다.
         *
         * 새로 만든 탭은 Obsidian 1.7 의 미뤄진 뷰 규칙에 걸려 onOpen 이 돌지 않았다
         * (2026-08-24 실측 3회 · revealLeaf · loadIfDeferred · 창 활성화 모두 소용없었다).
         * 위 장식 검사가 쓰던 잎은 «실제로 레이아웃을 받은 것이 이미 증명된» 자리다.
         */
        /*
         * 사람이 여는 길을 «그대로» 탄다 — ribbon 과 명령이 부르는 것과 같은 함수다.
         * 진단만의 지름길을 쓰면 정작 사람이 쓰는 길이 검사되지 않는다.
         */
        const beforeOpens = this.graphOpens || 0;
        await Promise.race([
          this.openGraph().catch((e) => say("- openGraph 실패 — " + (e && e.message))),
          new Promise((r) => setTimeout(r, 4000)),
        ]);
        await new Promise((r) => setTimeout(r, 900));
        gleaf = this.app.workspace.getLeavesOfType(GRAPH_VIEW).slice(-1)[0] || null;
        say("- `openGraph()` 뒤 onOpen 호출 " + ((this.graphOpens || 0) - beforeOpens) + "회 (안전망 포함)");

        /*
         * Obsidian 1.7 부터 «미뤄진 뷰» 가 기본이다 — 잎을 만들어도 화면에 서기 전에는
         * onOpen 이 돌지 않는다. 그래서 2026-08-24 첫 실측이 canvas 를 «없음» 으로 봤다.
         * 진단은 그것을 «깨워» 놓고 재야 한다.
         */
        try {
          if (typeof this.app.workspace.revealLeaf === "function")
            await this.app.workspace.revealLeaf(gleaf);
          if (typeof gleaf.loadIfDeferred === "function") await gleaf.loadIfDeferred();
          if (typeof this.app.workspace.setActiveLeaf === "function")
            this.app.workspace.setActiveLeaf(gleaf, { focus: true });
        } catch (e) {}
        await new Promise((r) => setTimeout(r, 400));

        /*
         * «이미 화면에 있던» graph 창을 먼저 잰다.
         *
         * 진단이 만든 창은 미뤄져서 크기를 못 받는다. 그런데 지난 판에 남겨 둔 창은
         * Obsidian 이 스스로 되살리므로, 그것이 «사람이 여는 길» 의 증거가 된다.
         * 이 계수기는 이번 판에서 0부터 센다 — 손으로 부른 것과 섞이지 않는다.
         */
        {
          const live = this.app.workspace.getLeavesOfType(GRAPH_VIEW);
          say("- 되살아난 graph 창 " + live.length + "개 · onOpen 호출 " + (this.graphOpens || 0) + "회");
          for (let i = 0; i < live.length && i < 3; i++) {
            const v = live[i].view;
            const c = v && v.canvas;
            say("  - " + (i + 1) + ") canvas " + (c ? c.width + " × " + c.height : "(없음)") +
                " · node " + (v && v.graph ? v.graph.nodes.length : "?") +
                " · edge " + (v && v.graph ? v.graph.edges.length : "?") +
                " · 배치 " + (v ? v.iter + "/" + v.maxIter : "?"));
          }
        }

        // 뷰 객체를 «잡아 두지» 않는다 — 미뤄진 잎은 나중에 다른 객체로 바뀔 수 있다
        const now = () => gleaf.view;
        let gv = now();
        const okView = !!(gv && gv.getViewType && gv.getViewType() === GRAPH_VIEW);
        say("- 창이 열리나: " + (okView ? "✅" : "**실패 ⚠**"));
        say("- 뷰 객체: `" + (gv && gv.constructor ? gv.constructor.name : "?") +
            "` · onOpen 호출 " + (this.graphOpens || 0) + "회 · 같은 종류의 잎 " +
            this.app.workspace.getLeavesOfType(GRAPH_VIEW).length + "개");

        if (okView) {
          await wait(() => (gv = now()) && gv.canvas && gv.canvas.width > 1, 5000);

          // 그래도 안 깼으면 «직접» 깨워 본다 — 뷰 코드 자체가 성한지는 그래야 안다
          if (!(gv && gv.canvas)) {
            say("- 미뤄진 채라 `onOpen()` 을 직접 부른다");
            try {
              await gv.onOpen();
              await wait(() => gv.canvas && gv.canvas.width > 1, 3000);
            } catch (e) {
              say("  - 실패 — " + String((e && e.message) || e));
            }
          }
          const laid = await wait(() => gv.raf === 0 && gv.iter >= gv.maxIter, 25000);

          say("- canvas: " + (gv.canvas ? gv.canvas.width + " × " + gv.canvas.height : "(없음)"));
          say("- 기본 preset `" + gv.preset + "`: node " + gv.graph.nodes.length + " · edge " + gv.graph.edges.length);
          say("- 배치: " + (laid ? "✅ " + gv.iter + "회 만에 정지" : "**미완 " + gv.iter + "/" + gv.maxIter + " ⚠**"));

          /*
           * 창이 «앞에» 없으면 Electron 이 레이아웃을 미뤄 canvas 가 1×1 로 남는다.
           * 그때는 크기를 손으로 주고 그려 본다 — 재려는 것은 창 관리가 아니라
           * «그리는 코드가 성한가» 이기 때문이다.
           */
          if (gv.canvas && gv.canvas.width <= 2) {
            say("- 창이 앞에 없어 canvas 가 1×1 이다 — 크기를 손으로 주고 그린다");
            gv.canvas.width = 900;
            gv.canvas.height = 600;
            gv.dpr = 1;
            gv.fit();
            gv.draw();
            say("- 강제 canvas: " + gv.canvas.width + " × " + gv.canvas.height);
          }

          // 정말 «그려졌나» — 알파 채널을 성기게 훑는다
          let ink = 0;
          try {
            const d = gv.canvas.getContext("2d").getImageData(0, 0, gv.canvas.width, gv.canvas.height).data;
            for (let i = 3; i < d.length; i += 4 * 37) if (d[i] > 8) ink++;
          } catch (e) {
            ink = -1;
          }
          say("- 화소가 찍혔나: " + (ink > 0 ? "✅ 표본 " + ink + "칸" : ink === 0 ? "**빈 화면 ⚠**" : "(못 읽음)"));

          // filter 가 화면에서도 듣나 — 계열을 바꿔 본다
          const before = gv.graph.edges.length;
          gv.preset = "OC";
          gv.include = seriesInclude(gv.catalog, "OC");
          gv.reload(true);
          await wait(() => gv.raf === 0, 15000);
          say("- filter 전환(SR → OC): edge " + before + " → " + gv.graph.edges.length +
              (gv.graph.edges.length !== before ? "  ✅" : "  **안 바뀜 ⚠**"));

          // 점을 눌렀을 때 갈 곳이 있나 (실제로 열지는 않는다)
          const n0 = gv.graph.nodes[0];
          say("- 첫 node: " + (n0 ? "`" + n0.id + "` · 차수 " + n0.deg : "(없음)"));
        }
      } catch (e) {
        say("- **실패** — " + String((e && e.stack) || e));
      }
      /*
       * graph 잎은 «닫지 않는다».
       *
       * 사람이 실제로 여는 길이 도는지 보려면 그 창이 화면에 남아 있어야 한다.
       * 다음 진단이 `onOpen 호출 n회` 로 그것을 보고한다 — 남겨 두는 것 자체가 검사다.
       */

      say();
      say("---");
      say();
      say("> 이 파일은 `자가 진단` 명령이 다시 쓴다. 손으로 고치지 않는다.");

      await this.writeSelfCheck(out.join("\n"));
      new Notice("Tag Peek — 자가 진단 완료 · 장식 " + total + "건 · selfcheck.md 참고", 6000);
    } catch (e) {
      say();
      say("## 실패");
      say();
      say("```");
      say(String((e && e.stack) || e));
      say("```");
      await this.writeSelfCheck(out.join("\n"));
      new Notice("Tag Peek — 자가 진단 실패: " + (e && e.message), 8000);
    } finally {
      this.suspended = false;
      if (leaf) {
        try { leaf.detach(); } catch (e) {}
      }
    }
  }

  /**
   * 닻 없는 참조를 «전량» 찾는다.
   *
   * 색인은 «닻» 만 담는다(참조 번호는 안 담는다 — 1만 건을 캐시에 이고 다닐 이유가 없다).
   * 그래서 이 명령은 그때그때 훑는다. 전량 읽기가 0.2초대라 그래도 된다.
   */
  async findDeadRefs() {
    if (this.busy) {
      new Notice("Tag Peek — 색인 작업 중이다. 잠시 뒤 다시.");
      return;
    }
    this.busy = true;
    try {
      const t0 = Date.now();
      const files = this.app.vault.getMarkdownFiles();
      const dead = new Map();
      let scanned = 0;

      for (let i = 0; i < files.length; i++) {
        let raw;
        try {
          raw = await this.app.vault.adapter.read(files[i].path);
        } catch (e) {
          continue;
        }
        scanned++;

        for (const L of maskCode(raw)) {
          if (!L || L.indexOf("<!--r") === -1) continue;
          if (RE_NO_CHECK.test(L)) continue;

          RE_REF_NUM.lastIndex = 0;
          let m;
          while ((m = RE_REF_NUM.exec(L))) {
            if (this.index.has(m[1])) continue;
            const rec = dead.get(m[1]) || { n: 0, where: [] };
            rec.n++;
            if (rec.where.length < 5 && rec.where.indexOf(files[i].path) === -1)
              rec.where.push(files[i].path);
            dead.set(m[1], rec);
          }
        }
        if (i % 100 === 99) await sleep();
      }

      const rows = [...dead.entries()].sort((a, b) => b[1].n - a[1].n);
      const total = rows.reduce((s, [, r]) => s + r.n, 0);

      if (!rows.length) {
        new Notice("Tag Peek — 닻 없는 참조 없음 (문서 " + scanned + "개 · " + (Date.now() - t0) + "ms)");
      } else {
        const head = rows
          .slice(0, 5)
          .map(([num, r]) => "  " + num + " — " + r.n + "건")
          .join("\n");
        new Notice(
          "Tag Peek — 닻 없는 참조 " + total + "건 (고유 " + rows.length + ")\n" +
            head +
            (rows.length > 5 ? "\n  … 나머지는 개발자 콘솔" : ""),
          10000
        );
      }

      console.log("[tag-peek] 닻 없는 참조 " + total + "건 · 고유 " + rows.length);
      for (const [num, r] of rows) {
        console.log("  " + num + " — " + r.n + "건\n    " + r.where.join("\n    "));
      }
    } finally {
      this.busy = false;
    }
  }

  /** 신호 파일이 있으면 «한 번» 소비하고 진단을 돌린다 — 밖에서 진단을 시킬 창구다. */
  async consumeSelfCheckFlag() {
    if (this.busy || this.checking) return;
    let has = false;
    try {
      has = await this.app.vault.adapter.exists(SELFCHECK_FLAG);
    } catch (e) {
      return;
    }
    if (!has) return;
    try {
      await this.app.vault.adapter.remove(SELFCHECK_FLAG);
    } catch (e) {}
    this.checking = true;
    try {
      // 색인이 막 서면서 화면을 다시 그리게 했다(rerenderOpenViews · updateOptions).
      // 그 파장이 가라앉기 전에 재면 «빈 화면» 을 재게 된다.
      await new Promise((r) => setTimeout(r, 1200));
      await this.selfCheck();
    } finally {
      this.checking = false;
    }
  }

  async writeSelfCheck(text) {
    try {
      await this.app.vault.adapter.write(SELFCHECK_OUT, text + "\n");
    } catch (e) {
      console.log("[tag-peek] 자가 진단 결과를 못 썼다", e);
    }
  }

  /**
   * 설정 탭의 슬라이더가 부른다.
   *
   * 화면에는 «즉시» 먹이고 디스크 쓰기는 «미룬다» — 슬라이더는 끄는 동안
   * onChange 를 수십 번 쏘므로, 그때마다 저장하면 그 수만큼 파일을 쓴다.
   */
  setSize(key, value) {
    this.settings[key] = clamp(value, LIMITS[key]);
    if (this.popEl) {
      // 끌어서 인라인으로 박아 둔 값이 CSS 변수를 가리므로 지운다
      this.popEl.style.width = "";
      this.popEl.style.maxHeight = "";
    }
    this.applyStyle();
    this.saveSoon();
  }

  /** graph 창을 연다 — 이미 열려 있으면 그 탭을 보여 준다. */
  async openGraph() {
    /*
     * `revealLeaf` 를 «기다리지» 않는다.
     *
     * 창을 보여 주는 것은 부수 효과이지 우리가 기다릴 값이 아니다. 기다리면
     * 그 promise 가 늦거나 안 풀릴 때 «창을 여는 일 전체» 가 그 뒤에 묶인다.
     * 실제로 멈춘 것을 본 적은 없다 — 묶을 이유가 없어서 푼 것이다.
     */
    const show = (lf) => {
      try {
        Promise.resolve(this.app.workspace.revealLeaf(lf)).catch(() => {});
      } catch (e) {}
      this.wakeGraph(lf);
    };

    const open = this.app.workspace.getLeavesOfType(GRAPH_VIEW);
    if (open.length) {
      show(open[0]);
      return;
    }
    const leaf = this.app.workspace.getLeaf("tab");
    await leaf.setViewState({ type: GRAPH_VIEW, active: true });
    show(leaf);
  }

  /**
   * 미뤄진 뷰 대비 안전망.
   *
   * Obsidian 1.7 부터 잎이 화면에 서기 전에는 `onOpen` 이 돌지 않는다.
   * 사람이 탭을 누르면 그때 돌므로 보통은 쓸 일이 없다.
   *
   * 🔴 «활성 탭인데도 안 돈다» 던 2026-08-24 의 관찰은 이 규칙 탓이 아니었다.
   * 원인은 `TagGraphView` 가 `open` 이라는 이름을 써서 `View.prototype.open` 을
   * 덮은 것이었고, 그래서 mount 자체가 조용히 무산됐다(→ `openNode`).
   * 고친 뒤로는 이 안전망이 한 번도 필요하지 않았다 — 남겨 두되 «없는 원인» 을
   * 여기 적어 두지 않는다.
   *
   * `onOpen` 은 맨 앞에서 `contentEl` 을 비우므로 두 번 불려도 탈이 없다.
   */
  wakeGraph(leaf) {
    window.setTimeout(() => {
      try {
        const v = leaf && leaf.view;
        if (!v || !v.getViewType || v.getViewType() !== GRAPH_VIEW) return;
        if (v.canvas) return; // 이미 깨어 있다
        // 아직 안 붙었으면 깨우지 않는다 — 떨어진 DOM 에 그려 봐야 아무도 못 본다
        if (!v.containerEl || !document.body.contains(v.containerEl)) return;
        Promise.resolve(v.onOpen()).catch(() => {});
      } catch (e) {}
    }, 350);
  }

  reportStatus() {
    const docs = Object.keys(this.recs).length;
    let sections = 0;
    let filesTagged = 0;
    for (const d of this.index.values()) {
      if (d.kind === "file") filesTagged++;
      else sections++;
    }

    const lines = [
      "문서 " + docs + "개",
      "절 닻 " + sections + " · 파일 닻 " + filesTagged,
      "번호 충돌 " + this.collisions.length + "건",
    ];
    new Notice("Tag Peek 색인\n" + lines.join("\n"), 8000);

    if (this.collisions.length) {
      console.log("[tag-peek] 번호 충돌 — 번호 하나가 두 자리를 준다(규격 위반):");
      for (const [num, a, b] of this.collisions.slice(0, 30)) {
        console.log("  " + num + "\n    " + a + "\n    " + b);
      }
    }
  }
};

/* ------------------------------------------------------------------ */
/* 설정 탭                                                              */
/* ------------------------------------------------------------------ */

class TagPeekSettingTab extends obsidian.PluginSettingTab {
  constructor(app, plugin) {
    super(app, plugin);
    this.plugin = plugin;
  }

  display() {
    const { containerEl } = this;
    containerEl.empty();

    containerEl.createEl("h3", { text: "팝업 크기" });
    containerEl.createEl("p", {
      text: "팝업 오른쪽 아래 모서리를 «끌어서» 바꿀 수도 있다. 끈 크기는 여기에 저장된다(두 번 누르면 기본값).",
      cls: "setting-item-description",
    });

    const num = (name, desc, key, unit) =>
      new obsidian.Setting(containerEl)
        .setName(name)
        .setDesc(desc + "  (" + LIMITS[key][0] + "~" + LIMITS[key][1] + unit + ")")
        .addSlider((sl) =>
          sl
            .setLimits(LIMITS[key][0], LIMITS[key][1], key === "maxLines" ? 5 : key === "fontScale" ? 5 : 20)
            .setValue(this.plugin.settings[key])
            .setDynamicTooltip()
            .onChange(async (v) => {
              this.plugin.setSize(key, v);
            })
        )
        .addExtraButton((b) =>
          b
            .setIcon("rotate-ccw")
            .setTooltip("기본값 " + DEFAULT_SETTINGS[key] + unit)
            .onClick(async () => {
              this.plugin.setSize(key, DEFAULT_SETTINGS[key]);
              this.display();
            })
        );

    num("폭", "팝업의 가로 크기. 폭은 고정이라야 글줄이 안정된다.", "width", "px");
    num("최대 높이", "내용이 짧으면 그만큼만 커진다. 넘치면 팝업 «안» 에서 스크롤한다.", "maxHeight", "px");
    num("글자 크기", "줄이면 같은 크기에 더 많이 들어간다.", "fontScale", "%");

    containerEl.createEl("h3", { text: "미리보기 분량" });
    num("최대 줄 수", "이보다 긴 절은 잘라내고 «잘렸다» 를 알린다. 크기가 아니라 «담는 양» 이다.", "maxLines", "줄");

    containerEl.createEl("h3", { text: "편집 화면" });
    new obsidian.Setting(containerEl)
      .setName("소스 모드에서도 표시")
      .setDesc(
        "편집하는 동안에도 표기에 밑줄을 걸고 올려놓으면 절을 띄운다. " +
          "맨 클릭은 «커서를 놓는» 동작이라 가로채지 않는다 — 따라가려면 Ctrl(⌘)+클릭."
      )
      .addToggle((t) =>
        t.setValue(this.plugin.settings.sourceMode).onChange(async (v) => {
          this.plugin.settings.sourceMode = v;
          await this.plugin.saveSettings();
          this.plugin.refreshEditors();
        })
      );

    containerEl.createEl("h3", { text: "색인" });
    new obsidian.Setting(containerEl)
      .setName("바깥에서 바뀐 것 다시 확인")
      .setDesc("junction 뒤의 편집은 Obsidian 이 모른다. 창을 다시 활성화할 때 자동으로 돌지만, 여기서 바로 부를 수도 있다.")
      .addButton((b) =>
        b.setButtonText("지금 확인").onClick(async () => {
          await this.plugin.revalidate("설정 탭");
          new obsidian.Notice("Tag Peek — 색인 " + this.plugin.index.size + "개");
        })
      );

    new obsidian.Setting(containerEl)
      .setName("닻 없는 참조 찾기")
      .setDesc("전량을 훑어 «가리키는 닻이 없는» 참조를 센다. 결과는 알림과 개발자 콘솔에.")
      .addButton((b) => b.setButtonText("찾기").onClick(() => this.plugin.findDeadRefs()));

    new obsidian.Setting(containerEl)
      .setName("색인 다시 만들기")
      .setDesc("캐시를 버리고 전량 다시 읽는다.")
      .addButton((b) => b.setButtonText("다시 만들기").onClick(() => this.plugin.buildIndex(true)));
  }
}

/* ================================================================== */
/* Tag Graph — 조립 (순수 함수)                                         */
/*                                                                     */
/* 여기의 함수는 Obsidian 객체를 받지 않는다. 입력은 `recs` 와 `index`  */
/* 뿐이라 `tools/logic_check.js` 가 실제 저장소로 그대로 검증한다.      */
/* 화면 안에 넣으면 그 수치를 잴 방법이 없어진다.                        */
/* ================================================================== */

/** 추적 ID 의 계열 — 별명 앞머리에서 유도한다. */
const RE_SERIES = /^([A-Z]{2,})-/;

/**
 * 닻 하나의 «계열» 을 정한다.
 *
 * 파일 닻은 별명을 갖지 않는다(체계 §4.3.1: "별명 — 갖지 않는다").
 * 그래서 별명으로 계열을 유도할 수 없고, 자리로 «파일» 이라 부른다.
 */
function seriesOf(dest) {
  if (!dest) return null;
  if (dest.kind === "file") return "파일";
  const m = dest.alias && dest.alias.match(RE_SERIES);
  return m ? m[1] : "절";
}

/** 경로에서 사람이 읽을 이름 — 확장자를 뗀 파일명. */
function nodeLabel(path) {
  const base = path.slice(path.lastIndexOf("/") + 1);
  return base.endsWith(".md") ? base.slice(0, -3) : base;
}

/**
 * 색의 축 — 경로의 «둘째 칸».
 *
 * 첫 칸은 거의 전부 한 저장소라(실측 1,068/1,069) 갈리지 않는다.
 * 둘째 칸이 SyRS·SDD·Works·Analysis 처럼 문서의 갈래를 준다.
 */
function nodeGroup(path) {
  const p = path.split("/");
  if (p.length >= 3) return p[1] + "/" + p[2].replace(/\.md$/, "");
  return p.length >= 2 ? p[1].replace(/\.md$/, "") : p[0];
}

/**
 * filter 가 고를 수 있는 tag 목록.
 *
 * 아무도 안 가리키는 닻은 넣지 않는다 — 고를 수는 있으나 고르면 빈 화면이 된다.
 */
function tagCatalog(recs, index) {
  const hits = new Map();
  for (const path in recs) {
    const list = recs[path].refs;
    if (!list) continue;
    for (let i = 0; i < list.length; i++) {
      const n = list[i][0];
      hits.set(n, (hits.get(n) || 0) + 1);
    }
  }

  const out = [];
  for (const [num, refs] of hits) {
    const dest = index.get(num);
    if (!dest) continue;
    out.push({
      num: num,
      refs: refs,
      series: seriesOf(dest),
      label: dest.kind === "file" ? nodeLabel(dest.path) : dest.alias || "(별명 없음)",
      path: dest.path,
    });
  }
  out.sort((a, b) => b.refs - a.refs);
  return out;
}

/**
 * graph 를 조립한다.
 *
 * node 는 «파일» 이다(2026-08-24 사용자 결정). edge 는 «가리킴» 이고,
 * 같은 (출발, 목적) 쌍을 만든 참조는 한 선으로 뭉치되 그 선이
 * «어떤 번호로 만들어졌는지» 를 함께 담는다 — filter 가 그것으로 판정한다.
 *
 * filter 의미론 (design.md §3.3)
 *   1) include 가 비었으면 전부, 아니면 include 에 든 번호만
 *   2) 거기서 exclude 에 든 번호를 뺀다
 *   3) 남은 번호가 없으면 그 edge 는 없다
 *   4) node 는 살아남은 edge 의 양 끝만 남긴다 — 고립 점을 그리지 않는다
 */
function buildGraph(recs, index, opts) {
  opts = opts || {};
  const include = opts.include && opts.include.size ? opts.include : null;
  const exclude = opts.exclude && opts.exclude.size ? opts.exclude : null;
  const selfLoops = !!opts.selfLoops;
  const minDegree = opts.minDegree > 0 ? opts.minDegree : 0;

  const pairs = new Map(); // "src\u0000dst" -> {src, dst, tags:Map(num->n), w}
  let total = 0;
  let dead = 0;
  let self = 0;
  let filtered = 0;

  for (const src in recs) {
    const list = recs[src].refs;
    if (!list || !list.length) continue;

    for (let i = 0; i < list.length; i++) {
      const num = list[i][0];
      total++;

      const dest = index.get(num);
      if (!dest) {
        dead++;
        continue;
      }

      const dst = dest.path;
      if (dst === src) {
        self++;
        if (!selfLoops) continue;
      }

      if (include && !include.has(num)) {
        filtered++;
        continue;
      }
      if (exclude && exclude.has(num)) {
        filtered++;
        continue;
      }

      const key = src + "\u0000" + dst;
      let e = pairs.get(key);
      if (!e) {
        e = { src: src, dst: dst, tags: new Map(), w: 0 };
        pairs.set(key, e);
      }
      e.tags.set(num, (e.tags.get(num) || 0) + 1);
      e.w++;
    }
  }

  /* 차수를 세고, 낮은 점을 걷어낸다. 한 번만 판정한다 —
     되풀이하면 사슬 끝이 줄줄이 지워져 사람이 예측하지 못한다. */
  const deg = new Map();
  for (const e of pairs.values()) {
    deg.set(e.src, (deg.get(e.src) || 0) + 1);
    deg.set(e.dst, (deg.get(e.dst) || 0) + 1);
  }

  const keep = new Set();
  for (const [path, d] of deg) if (d >= minDegree) keep.add(path);

  const idx = new Map();
  const nodes = [];
  const edges = [];

  for (const e of pairs.values()) {
    if (!keep.has(e.src) || !keep.has(e.dst)) continue;

    let s = idx.get(e.src);
    if (s === undefined) {
      s = nodes.length;
      idx.set(e.src, s);
      nodes.push({ id: e.src, label: nodeLabel(e.src), group: nodeGroup(e.src), deg: 0, w: 0 });
    }
    let t = idx.get(e.dst);
    if (t === undefined) {
      t = nodes.length;
      idx.set(e.dst, t);
      nodes.push({ id: e.dst, label: nodeLabel(e.dst), group: nodeGroup(e.dst), deg: 0, w: 0 });
    }

    nodes[s].deg++;
    nodes[t].deg++;
    nodes[s].w += e.w;
    nodes[t].w += e.w;

    edges.push({ s: s, t: t, w: e.w, tags: Array.from(e.tags.keys()) });
  }

  return {
    nodes: nodes,
    edges: edges,
    stats: { total: total, dead: dead, self: self, filtered: filtered, pairs: pairs.size },
  };
}

/** 계열 하나만 남기는 preset 의 «포함 집합» 을 만든다. */
function seriesInclude(catalog, series) {
  const s = new Set();
  for (const t of catalog) if (t.series === series) s.add(t.num);
  return s;
}

/* ================================================================== */
/* Tag Graph — 배치 (Fruchterman-Reingold + Barnes-Hut)                 */
/*                                                                     */
/* 「전체」 preset 은 node 가 1,070 개다. 반발력을 모든 쌍에 계산하면    */
/* 한 번에 114만 번이라 화면이 선다. quadtree 로 «먼 것은 뭉쳐서» 본다. */
/* 그리고 식으면 «멈춘다» — 상시 시뮬레이션은 배터리만 태운다.          */
/* ================================================================== */

/** quadtree 한 칸. 잎이면 `node`, 가지면 `kids` 를 갖는다. */
function QuadCell(x, y, s) {
  this.x = x;
  this.y = y;
  this.s = s;
  this.cx = 0;
  this.cy = 0;
  this.m = 0;
  this.kids = null;
  this.node = null;
}

/** 같은 자리에 점이 겹치면 무한히 쪼개진다 — 이 크기 아래로는 안 쪼갠다. */
const QUAD_MIN = 0.5;

QuadCell.prototype.insert = function (n) {
  this.m++;
  this.cx += n.x;
  this.cy += n.y;

  if (this.s <= QUAD_MIN) return; // 더 못 쪼갠다 — 질량만 받는다

  if (this.kids === null) {
    if (this.node === null) {
      this.node = n;
      return;
    }
    const old = this.node;
    this.node = null;
    this.kids = [null, null, null, null];
    this.place(old);
  }
  this.place(n);
};

QuadCell.prototype.place = function (n) {
  const h = this.s / 2;
  const i = (n.x >= this.x + h ? 1 : 0) + (n.y >= this.y + h ? 2 : 0);
  if (this.kids[i] === null) {
    this.kids[i] = new QuadCell(this.x + (i & 1 ? h : 0), this.y + (i & 2 ? h : 0), h);
  }
  this.kids[i].insert(n);
};

function buildQuad(nodes) {
  let minX = Infinity, minY = Infinity, maxX = -Infinity, maxY = -Infinity;
  for (let i = 0; i < nodes.length; i++) {
    const n = nodes[i];
    if (n.x < minX) minX = n.x;
    if (n.y < minY) minY = n.y;
    if (n.x > maxX) maxX = n.x;
    if (n.y > maxY) maxY = n.y;
  }
  const s = Math.max(maxX - minX, maxY - minY, 1) * 1.02;
  const root = new QuadCell(minX, minY, s);
  for (let i = 0; i < nodes.length; i++) root.insert(nodes[i]);
  return root;
}

/** Barnes-Hut 판정값. 크면 거칠고 빠르다. */
const THETA2 = 0.81; // 0.9^2

/**
 * 반발력을 누적한다.
 *
 * 겹친 점은 나눗셈이 폭발하므로 «번호로 정해진» 아주 작은 흔들림을 준다 —
 * 난수를 쓰면 같은 입력이 매번 다른 그림을 준다.
 */
function repulse(cell, n, k2, acc) {
  if (cell === null || cell.m === 0) return;
  if (cell.node === n && cell.m === 1) return;

  let dx = cell.cx / cell.m - n.x;
  let dy = cell.cy / cell.m - n.y;
  let d2 = dx * dx + dy * dy;

  if (d2 < 1e-6) {
    dx = ((n.i % 7) - 3) * 0.01 + 0.001;
    dy = ((n.i % 5) - 2) * 0.01 + 0.001;
    d2 = dx * dx + dy * dy;
  }

  if (cell.kids === null || (cell.s * cell.s) / d2 < THETA2) {
    const f = (k2 * cell.m) / d2;
    acc.x -= dx * f;
    acc.y -= dy * f;
    return;
  }

  for (let i = 0; i < 4; i++) repulse(cell.kids[i], n, k2, acc);
}

/**
 * 배치를 한 번 전진시킨다. 온도 `t` 가 한 번에 움직일 수 있는 거리를 막는다.
 * 되돌아온 값이 «이번에 실제로 움직인 최대 거리» 이며, 그것으로 식었는지 본다.
 */
function layoutStep(nodes, edges, k, t, pinned) {
  const k2 = k * k;
  const root = buildQuad(nodes);
  let moved = 0;

  for (let i = 0; i < nodes.length; i++) {
    const n = nodes[i];
    n.fx = 0;
    n.fy = 0;
    const acc = { x: 0, y: 0 };
    repulse(root, n, k2, acc);
    n.fx = acc.x;
    n.fy = acc.y;
  }

  for (let e = 0; e < edges.length; e++) {
    const a = nodes[edges[e].s];
    const b = nodes[edges[e].t];
    let dx = b.x - a.x;
    let dy = b.y - a.y;
    let d = Math.sqrt(dx * dx + dy * dy);
    if (d < 1e-3) d = 1e-3;
    const f = (d * d) / k / d; // fa(d)=d²/k 를 단위 벡터로 나눈 값
    const ux = dx * f;
    const uy = dy * f;
    a.fx += ux;
    a.fy += uy;
    b.fx -= ux;
    b.fy -= uy;
  }

  // 가운데로 아주 약하게 당긴다 — 안 그러면 조각난 덩어리가 서로 밀려 날아간다
  for (let i = 0; i < nodes.length; i++) {
    const n = nodes[i];
    n.fx -= n.x * 0.012;
    n.fy -= n.y * 0.012;
  }

  for (let i = 0; i < nodes.length; i++) {
    const n = nodes[i];
    if (pinned && pinned.has(i)) continue;
    const d = Math.sqrt(n.fx * n.fx + n.fy * n.fy) || 1;
    const lim = Math.min(d, t) / d;
    const mx = n.fx * lim;
    const my = n.fy * lim;
    n.x += mx;
    n.y += my;
    const m = Math.abs(mx) + Math.abs(my);
    if (m > moved) moved = m;
  }

  return moved;
}

/**
 * 시작 자리는 «황금각 나선» 이다.
 *
 * 난수를 쓰지 않는 이유는 같은 filter 가 언제나 같은 그림을 주게 하려는 것이다.
 * 그래야 사람이 «아까 그 덩어리» 를 다시 찾는다.
 */
function seedPositions(nodes) {
  const R = 12 * Math.sqrt(nodes.length + 1);
  for (let i = 0; i < nodes.length; i++) {
    const a = i * 2.39996323; // 황금각(rad)
    const r = R * Math.sqrt((i + 0.5) / nodes.length);
    nodes[i].i = i;
    nodes[i].x = r * Math.cos(a);
    nodes[i].y = r * Math.sin(a);
    nodes[i].fx = 0;
    nodes[i].fy = 0;
  }
}

/* ================================================================== */
/* Tag Graph — 화면                                                    */
/* ================================================================== */

const GRAPH_VIEW = "tag-peek-graph";

/** preset — 계열 하나만 남긴다. 「전체」 는 포함 집합을 비운다. */
const PRESETS = [
  { key: "SR", label: "SR 요구" },
  { key: "DD", label: "DD 설계" },
  { key: "IT", label: "IT 시험" },
  { key: "OC", label: "OC 운용" },
  { key: "WP", label: "WP 원칙" },
  { key: "절", label: "절 전체" },
  { key: "파일", label: "파일 전체" },
  { key: "*", label: "전체" },
];

/** 무리마다 색을 준다 — 이름에서 유도하므로 다시 열어도 같은 색이다. */
function groupColor(name, dark) {
  let h = 0;
  for (let i = 0; i < name.length; i++) h = (h * 31 + name.charCodeAt(i)) >>> 0;
  const hue = h % 360;
  return dark ? "hsl(" + hue + ",62%,62%)" : "hsl(" + hue + ",58%,42%)";
}

class TagGraphView extends obsidian.ItemView {
  constructor(leaf, plugin) {
    super(leaf);
    this.plugin = plugin;

    this.include = new Set();
    this.exclude = new Set();
    this.preset = "SR";
    this.selfLoops = false;
    this.minDegree = 1;

    this.graph = { nodes: [], edges: [], stats: {} };
    this.catalog = [];

    this.scale = 1;
    this.ox = 0;
    this.oy = 0;

    this.raf = 0;
    this.iter = 0;
    this.maxIter = 320;
    this.temp = 0;
    this.k = 30;
    this.pinned = new Set();

    this.hover = -1;
    this.dragNode = -1;
    this.panning = false;
    this.moved = false;
    this.first = true;
  }

  getViewType() {
    return GRAPH_VIEW;
  }
  getDisplayText() {
    return "Tag 그래프";
  }
  getIcon() {
    return "git-fork";
  }

  async onOpen() {
    // 진단이 «정말 열렸나» 를 밖에서 셀 수 있게 표시를 남긴다
    this.plugin.graphOpens = (this.plugin.graphOpens || 0) + 1;

    const root = this.contentEl;
    root.empty();
    root.addClass("tag-graph-root");

    this.bar = root.createDiv({ cls: "tag-graph-bar" });
    this.filterRow = root.createDiv({ cls: "tag-graph-filters" });
    this.wrap = root.createDiv({ cls: "tag-graph-canvas" });
    this.canvas = this.wrap.createEl("canvas");
    this.info = root.createDiv({ cls: "tag-graph-info" });

    this.buildBar();
    this.buildFilters();
    this.bindCanvas();

    this.ro = new ResizeObserver(() => this.resize());
    this.ro.observe(this.wrap);

    // 색인이 아직 안 섰으면 기다렸다 그린다 — 빈 화면을 주지 않는다
    if (!this.plugin.ready) {
      this.info.setText("색인을 만드는 중이다…");
      const wait = window.setInterval(() => {
        if (!this.plugin.ready) return;
        window.clearInterval(wait);
        this.reload();
      }, 300);
      this.registerInterval(wait);
      return;
    }
    this.reload();
  }

  async onClose() {
    if (this.raf) cancelAnimationFrame(this.raf);
    if (this.ro) this.ro.disconnect();
  }

  /* ---------------- 조작판 ---------------- */

  buildBar() {
    const b = this.bar;
    b.empty();

    const presets = b.createDiv({ cls: "tag-graph-presets" });
    for (const p of PRESETS) {
      const el = presets.createEl("button", { text: p.label });
      if (p.key === this.preset) el.addClass("is-on");
      el.onclick = () => {
        this.preset = p.key;
        this.include = p.key === "*" ? new Set() : seriesInclude(this.catalog, p.key);
        this.exclude = new Set();
        this.after();
      };
    }

    const opts = b.createDiv({ cls: "tag-graph-opts" });

    const self = opts.createEl("label");
    const cb = self.createEl("input", { type: "checkbox" });
    cb.checked = this.selfLoops;
    cb.onchange = () => {
      this.selfLoops = cb.checked;
      this.reload(true);
    };
    self.createSpan({ text: "자기참조" });

    const dl = opts.createEl("label");
    dl.createSpan({ text: "최소 차수 " });
    const deg = dl.createEl("input", { type: "number" });
    deg.value = String(this.minDegree);
    deg.min = "1";
    deg.max = "50";
    deg.onchange = () => {
      this.minDegree = Math.max(1, Number(deg.value) || 1);
      this.reload(true);
    };

    this.stat = b.createDiv({ cls: "tag-graph-stat" });
  }

  buildFilters() {
    const r = this.filterRow;
    r.empty();

    this.chipBox(r, "포함", this.include);
    this.chipBox(r, "배제", this.exclude);

    const search = r.createDiv({ cls: "tag-graph-search" });
    const inp = search.createEl("input", { type: "text" });
    inp.placeholder = "tag 검색 — 별명·파일명";
    const list = search.createDiv({ cls: "tag-graph-hits" });
    list.hide();

    const render = () => {
      const q = inp.value.trim().toLowerCase();
      list.empty();
      if (!q) {
        list.hide();
        return;
      }
      const hits = this.catalog.filter((t) => t.label.toLowerCase().indexOf(q) !== -1).slice(0, 24);
      if (!hits.length) {
        list.hide();
        return;
      }
      list.show();
      for (const t of hits) {
        const row = list.createDiv({ cls: "tag-graph-hit" });
        row.createSpan({ cls: "s", text: t.series });
        row.createSpan({ cls: "l", text: t.label });
        row.createSpan({ cls: "n", text: String(t.refs) });
        const add = row.createSpan({ cls: "b", text: "포함" });
        const sub = row.createSpan({ cls: "b", text: "배제" });
        add.onclick = () => {
          this.include.add(t.num);
          this.preset = "";
          this.after();
        };
        sub.onclick = () => {
          this.exclude.add(t.num);
          this.after();
        };
      }
    };
    inp.oninput = render;
  }

  after() {
    this.buildBar();
    this.buildFilters();
    this.reload(true);
  }

  chipBox(parent, title, set) {
    const box = parent.createDiv({ cls: "tag-graph-chips" });
    box.createSpan({ cls: "t", text: title });

    if (!set.size) {
      box.createSpan({ cls: "empty", text: title === "포함" ? "전부" : "없음" });
      return;
    }

    // 계열 preset 을 누르면 번호가 수십 개다 — 그때는 뭉쳐서 하나로 보인다
    if (set.size > 6) {
      const c = box.createSpan({ cls: "chip", text: set.size + "개  ×" });
      c.onclick = () => {
        set.clear();
        this.preset = "";
        this.after();
      };
      return;
    }

    for (const num of Array.from(set)) {
      const t = this.catalog.find((x) => x.num === num);
      const c = box.createSpan({ cls: "chip", text: (t ? t.label : num) + "  ×" });
      c.onclick = () => {
        set.delete(num);
        this.preset = "";
        this.after();
      };
    }
  }

  /* ---------------- 조립 · 배치 ---------------- */

  reload() {
    if (!this.catalog.length) this.catalog = tagCatalog(this.plugin.recs, this.plugin.index);
    if (this.preset && this.preset !== "*" && !this.include.size) {
      this.include = seriesInclude(this.catalog, this.preset);
    }

    this.graph = buildGraph(this.plugin.recs, this.plugin.index, {
      include: this.include,
      exclude: this.exclude,
      selfLoops: this.selfLoops,
      minDegree: this.minDegree,
    });

    const n = this.graph.nodes;
    seedPositions(n);
    this.pinned.clear();
    this.hover = -1;

    this.k = Math.max(16, 2.2 * (260 / Math.sqrt(n.length + 1)));
    this.temp = 12 * Math.sqrt(n.length + 1);
    this.iter = 0;
    this.maxIter = n.length > 700 ? 260 : 340;
    /*
     * 언제나 다시 «맞춘다».
     *
     * filter 를 바꾸면 남는 점의 범위가 통째로 달라진다. 보던 자리를 지키면
     * 아무것도 없는 허공을 보게 되는 쪽이 흔하다 — 새 그림에는 새 화면이 맞다.
     */
    this.first = true;
    this.fitted = false;
    this.showStat();
    this.run();
  }

  showStat(extra) {
    if (!this.stat) return;
    const g = this.graph;
    this.stat.setText("node " + g.nodes.length + " · edge " + g.edges.length + (extra ? "  ·  " + extra : ""));
  }

  run() {
    if (this.raf) cancelAnimationFrame(this.raf);
    if (!this.graph.nodes.length) {
      this.draw();
      return;
    }

    const tick = () => {
      const t0 = Date.now();
      // 한 frame 에 12ms 만 쓴다 — 나머지는 화면이 응답하는 데 남긴다
      while (this.iter < this.maxIter && Date.now() - t0 < 12) {
        const t = this.temp * (1 - this.iter / this.maxIter);
        const moved = layoutStep(this.graph.nodes, this.graph.edges, this.k, t, this.pinned);
        this.iter++;
        if (moved < 0.06 && this.iter > 40) {
          this.iter = this.maxIter;
          break;
        }
      }

      if (this.first) this.fit();
      this.draw();

      if (this.iter < this.maxIter) {
        this.showStat("배치 " + Math.round((this.iter / this.maxIter) * 100) + "%");
        this.raf = requestAnimationFrame(tick);
      } else {
        this.raf = 0;
        this.first = false;
        this.showStat();
      }
    };
    this.raf = requestAnimationFrame(tick);
  }

  /* ---------------- 화면 · 좌표 ---------------- */

  resize() {
    if (!this.canvas || !this.wrap) return;
    const r = this.wrap.getBoundingClientRect();
    const dpr = window.devicePixelRatio || 1;
    this.canvas.width = Math.max(1, Math.round(r.width * dpr));
    this.canvas.height = Math.max(1, Math.round(r.height * dpr));
    this.canvas.style.width = r.width + "px";
    this.canvas.style.height = r.height + "px";
    this.dpr = dpr;

    /*
     * 크기가 «나중에» 오는 경우가 있다.
     *
     * 배경 탭에서 배치가 끝나면 canvas 는 1×1 이고, 나중에 사람이 그 탭을 누를 때
     * 비로소 진짜 크기가 온다. 그때 다시 맞추지 않으면 그림이 화면 밖에 선다.
     */
    if (!this.fitted && this.canvas.width > 2 && this.graph.nodes.length) this.fit();
    this.draw();
  }

  /** 배치가 끝난 그림을 창에 맞춘다. */
  fit() {
    const n = this.graph.nodes;
    if (!n.length || !this.canvas) return;

    let minX = Infinity, minY = Infinity, maxX = -Infinity, maxY = -Infinity;
    for (let i = 0; i < n.length; i++) {
      if (n[i].x < minX) minX = n[i].x;
      if (n[i].y < minY) minY = n[i].y;
      if (n[i].x > maxX) maxX = n[i].x;
      if (n[i].y > maxY) maxY = n[i].y;
    }

    const dpr = this.dpr || 1;
    const W = this.canvas.width / dpr;
    const H = this.canvas.height / dpr;
    const pad = 40;
    const sx = (W - pad * 2) / Math.max(1, maxX - minX);
    const sy = (H - pad * 2) / Math.max(1, maxY - minY);

    this.scale = Math.min(4, Math.max(0.05, Math.min(sx, sy)));
    this.ox = W / 2 - ((minX + maxX) / 2) * this.scale;
    this.oy = H / 2 - ((minY + maxY) / 2) * this.scale;

    if (this.canvas.width > 2) this.fitted = true;
  }

  sx(x) {
    return x * this.scale + this.ox;
  }
  sy(y) {
    return y * this.scale + this.oy;
  }

  /** 화면 좌표에서 가장 가까운 node — 반경 밖이면 -1 이다. */
  hitTest(px, py) {
    const n = this.graph.nodes;
    let best = -1;
    let bd = 18 * 18;
    for (let i = 0; i < n.length; i++) {
      const dx = this.sx(n[i].x) - px;
      const dy = this.sy(n[i].y) - py;
      const d = dx * dx + dy * dy;
      if (d < bd) {
        bd = d;
        best = i;
      }
    }
    return best;
  }

  radius(node) {
    return 2.4 + Math.sqrt(node.deg) * 1.3;
  }

  /* ---------------- 조작 ---------------- */

  bindCanvas() {
    const c = this.canvas;

    this.registerDomEvent(c, "wheel", (ev) => {
      ev.preventDefault();
      const r = c.getBoundingClientRect();
      const px = ev.clientX - r.left;
      const py = ev.clientY - r.top;
      const f = ev.deltaY < 0 ? 1.12 : 1 / 1.12;
      const ns = Math.min(12, Math.max(0.03, this.scale * f));
      // 커서 아래 점이 제자리에 있도록 원점을 옮긴다
      this.ox = px - ((px - this.ox) * ns) / this.scale;
      this.oy = py - ((py - this.oy) * ns) / this.scale;
      this.scale = ns;
      this.draw();
    });

    this.registerDomEvent(c, "mousedown", (ev) => {
      const r = c.getBoundingClientRect();
      const px = ev.clientX - r.left;
      const py = ev.clientY - r.top;
      this.moved = false;
      this.lastX = px;
      this.lastY = py;

      const hit = this.hitTest(px, py);
      if (hit >= 0) {
        this.dragNode = hit;
        this.pinned.add(hit);
      } else {
        this.panning = true;
      }
    });

    this.registerDomEvent(c, "mousemove", (ev) => {
      const r = c.getBoundingClientRect();
      const px = ev.clientX - r.left;
      const py = ev.clientY - r.top;

      if (this.dragNode >= 0) {
        const n = this.graph.nodes[this.dragNode];
        n.x = (px - this.ox) / this.scale;
        n.y = (py - this.oy) / this.scale;
        this.moved = true;
        this.draw();
        return;
      }

      if (this.panning) {
        this.ox += px - this.lastX;
        this.oy += py - this.lastY;
        this.lastX = px;
        this.lastY = py;
        this.moved = true;
        this.draw();
        return;
      }

      const hit = this.hitTest(px, py);
      if (hit !== this.hover) {
        this.hover = hit;
        this.showInfo();
        this.draw();
      }
    });

    const release = (ev) => {
      if (this.dragNode >= 0 && !this.moved) this.openNode(this.dragNode, ev);
      this.dragNode = -1;
      this.panning = false;
    };
    this.registerDomEvent(c, "mouseup", release);
    this.registerDomEvent(c, "mouseleave", () => {
      this.dragNode = -1;
      this.panning = false;
      this.hover = -1;
      this.showInfo();
      this.draw();
    });

    this.registerDomEvent(c, "dblclick", () => {
      this.fit();
      this.draw();
    });
  }

  /*
   * 힘ᅳᆯ `open` 이라 부르지 않는다.
   *
   * `View.prototype.open(containerEl)` 은 Obsidian 이 뛷을 잎에 «붙일 때» 부르는
   * 내부 메서드다. 같은 이름을 쓰면 그것을 덮어, 오류 없이 «조용히»
   * mount 가 무산된다 — 탭은 생기는데 안이 통째로 비어 검은 화면만 남는다.
   * 2026-08-24 실측: `leaf.containerEl` 에 `workspace-leaf-content` 가 없고
   * `view._loaded === false` 였다. 이름만 바꾸자 그 자리에서 그려졌다.
   */
  openNode(i, ev) {
    const n = this.graph.nodes[i];
    if (!n) return;
    this.plugin.navigate(n.id, 0, ev || {});
  }

  showInfo() {
    if (!this.info) return;
    const n = this.graph.nodes[this.hover];
    if (!n) {
      const s = this.graph.stats || {};
      this.info.setText(
        "참조 " + (s.total || 0) + " · 닻 없음 " + (s.dead || 0) + " · 자기참조 " + (s.self || 0) +
          "      (점을 누르면 그 문서로 간다 · 두 번 누르면 화면에 맞춘다)"
      );
      return;
    }
    this.info.setText(n.label + "   —   차수 " + n.deg + " · 참조 " + n.w + "   ·   " + n.id);
  }

  /* ---------------- 그리기 ---------------- */

  draw() {
    const c = this.canvas;
    if (!c) return;
    const ctx = c.getContext("2d");
    const dpr = this.dpr || 1;
    const dark = document.body.classList.contains("theme-dark");

    ctx.save();
    ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
    ctx.clearRect(0, 0, c.width / dpr, c.height / dpr);

    const nodes = this.graph.nodes;
    const edges = this.graph.edges;

    if (!nodes.length) {
      ctx.fillStyle = dark ? "#888" : "#777";
      ctx.font = "14px sans-serif";
      ctx.fillText("이 filter 로는 남는 관계가 없다 — 포함을 넓히거나 배제를 줄인다", 24, 40);
      ctx.restore();
      return;
    }

    /* 이웃 강조 — 올려놓은 점에 걸린 선만 진하게 */
    const near = new Set();
    if (this.hover >= 0) {
      for (let i = 0; i < edges.length; i++) {
        if (edges[i].s === this.hover) near.add(edges[i].t);
        else if (edges[i].t === this.hover) near.add(edges[i].s);
      }
    }

    ctx.lineWidth = Math.max(0.4, 0.7 * Math.min(1.6, this.scale));
    for (let i = 0; i < edges.length; i++) {
      const e = edges[i];
      const a = nodes[e.s];
      const b = nodes[e.t];
      const on = this.hover >= 0 && (e.s === this.hover || e.t === this.hover);
      if (this.hover >= 0 && !on) ctx.strokeStyle = dark ? "rgba(255,255,255,0.05)" : "rgba(0,0,0,0.05)";
      else if (on) ctx.strokeStyle = dark ? "rgba(255,190,90,0.85)" : "rgba(190,90,0,0.75)";
      else ctx.strokeStyle = dark ? "rgba(255,255,255,0.13)" : "rgba(0,0,0,0.13)";

      ctx.beginPath();
      ctx.moveTo(this.sx(a.x), this.sy(a.y));
      ctx.lineTo(this.sx(b.x), this.sy(b.y));
      ctx.stroke();
    }

    for (let i = 0; i < nodes.length; i++) {
      const n = nodes[i];
      const x = this.sx(n.x);
      const y = this.sy(n.y);
      const r = this.radius(n) * Math.min(1.8, Math.max(0.55, this.scale));
      const dim = this.hover >= 0 && i !== this.hover && !near.has(i);

      ctx.globalAlpha = dim ? 0.22 : 1;
      ctx.fillStyle = groupColor(n.group, dark);
      ctx.beginPath();
      ctx.arc(x, y, r, 0, 6.2832);
      ctx.fill();

      if (i === this.hover) {
        ctx.globalAlpha = 1;
        ctx.strokeStyle = dark ? "#fff" : "#000";
        ctx.lineWidth = 1.6;
        ctx.stroke();
      }
    }
    ctx.globalAlpha = 1;

    /* 이름은 «읽힐 때만» 그린다 — 다 그리면 글자끼리 겹쳐 아무것도 안 읽힌다 */
    const showAll = this.scale > 0.9;
    ctx.font = "11px sans-serif";
    ctx.fillStyle = dark ? "rgba(230,230,230,0.9)" : "rgba(20,20,20,0.85)";
    ctx.textBaseline = "middle";
    for (let i = 0; i < nodes.length; i++) {
      const n = nodes[i];
      const big = n.deg >= 12;
      if (!(showAll || big || i === this.hover || near.has(i))) continue;
      if (this.hover >= 0 && i !== this.hover && !near.has(i)) continue;
      const x = this.sx(n.x);
      const y = this.sy(n.y);
      if (x < -80 || y < -20 || x > c.width / dpr + 80 || y > c.height / dpr + 20) continue;
      ctx.fillText(n.label, x + this.radius(n) + 3, y);
    }

    ctx.restore();
  }
}
