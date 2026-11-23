#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""frontmatter 정규화기 (마이그레이션 전용 · 공용).

규칙: ai_agent_skills/documents/documentation_system/050_format.md ([체계 §5.1]<!--r682374265893-->)
      ai_agent_skills/documents/documentation_system/053_frontmatter.md ([체계 §5.2]<!--r703342184161--> · [체계 §5.2.1]<!--r497268568364--> · [체계 §5.2.2]<!--r724679467044-->)
      ai_agent_skills/documents/documentation_system/110_adoption.md (체계 §11)
절차: ai_agent_skills/documents/Guide/doc_migration.md

무엇을 하나 — 옛 문서를 체계 규격으로 옮긴다. 🔴 **버리는 것이 없다.**

  1. 규격 밖(한글) 필드를 frontmatter 에서 **본문으로 옮긴다**
  2. `갱신:` YAML 목록 → 본문 `## 변경이력` 절 ([체계 §5.1]<!--r682374265893--> **Part 2** — 본문 «앞»)
  3. `문서:` → 본문 H1 이 없으면 **H1 으로 승격** (있으면 버린다)
  4. `상태:`(문장) → `status`(enum) + 문장은 본문 NOTE 로 보존
  5. `대상 파일:` → `source:` 로 병합
  6. `type` 이 없으면 **폴더에서 유도**한다 ([체계 §3]<!--r195714997360--> 문서 지도)

🔴 왜 «폴더에서 유도» 인가 — `Reference/`→`reference` · `Decisions/`→`decision` 처럼
   폴더가 곧 종류다. 그래서 **파일을 먼저 옮기고 이 스크립트를 나중에 돌린다.**
   순서를 뒤집으면 `type` 을 정할 근거가 없다(2026-07-30 md_to_video 실측).

🔴 «있는지» 와 «맞는지» 는 다른 질문이다 — `type: concept` · `status: 구현 완료` 처럼
   규격 «키» 에 규격 밖 «값» 이 든 경우가 실제로 8건 있었고, 키만 보는 검사는 통과시켰다.

쓰는 법
  python normalize_frontmatter.py --root <프로젝트>/documents            # DRY-RUN
  python normalize_frontmatter.py --root <프로젝트>/documents --apply    # 적용

  🔴 **먼저 사본에 돌려 눈으로 확인한다.** 74문서를 한 번에 고치는 도구다.
     cp -r documents /tmp/copy && python normalize_frontmatter.py --root /tmp/copy --apply
"""
import argparse
import pathlib
import re
import subprocess
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import display_language as DL  # noqa: E402
import struct_words as SW  # noqa: E402 — 쓰는 구조 낱말은 문서 언어 표의 첫째(DD-RM-91)

# ── [체계 §5.2]<!--r703342184161--> 규격 필드 — 이 순서로 출력한다 ──────────────────
SPEC_ORDER = [
    "type", "id", "updated", "status", "verdict",
    "source", "implements", "verifies", "supersedes", "relates",
    "generated_by",
]
# 🔴 `session` 은 회수됐다 ([체계 §2.4]<!--r531007037728--> · v8.169) — 규격 밖이라 정규화가 남기지 않는다(2026-09-14).
SPEC = set(SPEC_ORDER)

# ── [체계 §5.2.1]<!--r497268568364--> status 값의 전체 목록 ────────────────────────
VALID_STATUS = {
    "draft", "reviewed", "stale", "skeleton",
    "accepted", "proposed", "superseded",
    "closed", "corrected",       # `withdrawn` 은 v8.58 이 삭제했다
}

# ── [체계 §5.2]<!--r703342184161--> type 값의 전체 목록 — `concept`·`design` 은 없다(F4) ──
VALID_TYPE = {
    "mrs", "ocd", "syrs", "sdd", "plan", "test", "test_result",
    "decision", "analysis", "reference", "guide", "log", "report",
    "runbook", "moc", "stub",
}

# ── 한글 키 → 처리 방식 (이 작업공간의 옛 관행) ────────────────
TITLE_KEY = "문서"
RELATED_KEYS = ["연관 문서", "연관", "후속", "원본", "프로토타입", "기준 문서"]
NOTE_KEYS = ["작성자", "대상 독자", "대상 OS", "버전", "대상 파일"]
DATE_CREATED = "작성일"
DATE_UPDATED = "갱신일"
CHANGELOG_KEY = "갱신"
STATUS_KO = "상태"

DATE_RE = re.compile(r"20\d{2}-\d{2}-\d{2}")
ROOT = None      # main() 이 채운다 — type 유도가 상대경로를 쓴다
GIT_ROOT = None    # --git-root 또는 자동 탐지. git 최초 커밋일 폴백에 쓴다
GIT_PREFIX = ""    # 저장소 안에서 documents 가 놓인 위치 (사본에서 돌릴 때 필요)
_GIT_CACHE = {}


def git_created(path):
    """git 최초 커밋일(YYYY-MM-DD). 못 구하면 None.

    🔴 본문에 날짜가 없을 때의 유일한 «사실» 근거다 — 오늘 날짜를 찍으면 거짓이 된다
       (실측: triangle_game 279문서 중 89건이 본문에 날짜가 없었다).
    `--follow` 를 쓰는 이유 — 마이그레이션으로 파일이 옮겨졌으므로 개명 전까지 따라가야
    «최초» 가 나온다. 없으면 이동 시점이 최초로 잡혀 거짓이 된다.
    """
    if GIT_ROOT is None:
        return None
    try:
        # 제자리에서 돌리는 경우 — 그대로 상대화된다
        rel = path.resolve().relative_to(GIT_ROOT).as_posix()
    except ValueError:
        # 🔴 사본에서 돌리는 경우 — 사본 경로는 저장소 밖이다.
        #    ROOT 기준 상대경로에 «저장소 안에서의 documents 위치» 를 붙인다.
        try:
            inner = path.resolve().relative_to(pathlib.Path(ROOT).resolve()).as_posix()
        except ValueError:
            return None
        rel = f"{GIT_PREFIX}/{inner}" if GIT_PREFIX else inner
    if rel in _GIT_CACHE:
        return _GIT_CACHE[rel]
    out = None
    # 🔴 2단 폴백이다. `--diff-filter=A` 가 비는 경우가 실제로 있다 —
    #    그 커밋이 rename 으로 잡히면 «추가» 로 기록되지 않는다(실측 3건).
    #    그때는 follow 사슬의 가장 오래된 커밋이 최초일이다.
    for extra in (["--diff-filter=A"], []):
        try:
            r = subprocess.run(
                ["git", "-C", str(GIT_ROOT), "log", "--follow", *extra,
                 "--format=%ad", "--date=short", "--", rel],
                capture_output=True, text=True, timeout=20)
            lines = [x.strip() for x in r.stdout.split("\n") if x.strip()]
            if lines:
                out = lines[-1]      # 가장 오래된 것
                break
        except (OSError, subprocess.SubprocessError):
            break
    _GIT_CACHE[rel] = out
    return out


def find_git_root(start):
    p = pathlib.Path(start).resolve()
    for cand in [p, *p.parents]:
        if (cand / ".git").exists():
            return cand
    return None


BY_NAME = {
    "Project_Task.md": "project_task", "module_task.md": "module_task",
    "README.md": "moc", "glossary.md": "glossary", "metrics.md": "metrics",
    "feature_plan.md": "feature_plan", "work_plan.md": "work_plan",
    "feature_task.md": "feature_task", "work_task.md": "work_task",
    "walkthrough.md": "walkthrough",
    # 🔴 세 자리 접두가 지금 규격이다 — 옛 이름은 «안 옮긴» 저장소를 위해 남긴다
    "980_glossary.md": "glossary",
    "98_glossary.md": "glossary",   # 옛 이름 — 안 옮긴 저장소를 받는다
}
BY_TOP = {
    "Decisions": "decision", "Analysis": "analysis", "Reference": "reference",
    "Guide": "guide", "SDD": "sdd",
}


def type_from_path(rel):
    """🔴 type 은 «파일 이름» 이 정한다 — 폴더가 아니다 ([체계 §5.2.0]<!--r227778700382--> · v8.58).

    종전에는 폴더로 유도해 `plan`·`log`·`report` 를 내놓았다.
    그 넷은 2026-08-16 에 **회수됐다**(예정 51) — 고치지 않았다면 이 도구를 한 번
    돌리는 것으로 **방금 붙인 값이 통째로 옛 값으로 되돌아간다.**
    부착 작업이 코드 «한 곳» 만 보고 끝났으면 못 봤을 자리다.

    🔴 «모르면 None» 이다 — 3종 밖 산출물은 reference·analysis 로 갈리는데
       그 판정은 **내용을 읽어야** 한다(요구 SR-28). 기계가 고르지 않는다.
    """
    parts = rel.replace("\\", "/").split("/")
    name = parts[-1]
    top = parts[0] if len(parts) > 1 else ""
    if name in BY_NAME:
        return BY_NAME[name]
    if name == "CHANGELOG.md":
        return "changelog"
    if "Changelog" in parts:
        return "changelog_entry"
    if re.match(r"^phase_\d+", name) and "feature_task" in parts:
        return "phase"
    # 「폴더가 된 문서」의 규칙 파일 — `010_notation.md` 류(체계 §4.15).
    #   🔴 «두 자리와 세 자리» 를 다 받는다 (2026-09-07) — 종전 `\d\d` 는
    #      세 자리 접두를 못 물어 개명 뒤 이 갈래가 «조용히» 안 잡혔다.
    #   🔴 이름이 폴더를 이긴다. 안 그러면 `SDD/020_SDD_rule_monitoring/*` 10건이 `sdd` 로 되돌아간다.
    if re.match(r"^\d{2,3}[a-z]?_", name) and len(parts) > 2:
        return "rule_file"
    if top in BY_TOP:
        return BY_TOP[top]
    if top == "Integration_Test":
        return "test_result" if "results" in parts else "test"
    if top in ("MRS", "OCD", "SyRS"):
        return top.lower()
    return None


def split_frontmatter(text):
    """(frontmatter 원문 줄 목록, 본문). frontmatter 가 없으면 (None, text)."""
    lines = text.split("\n")
    if not lines or lines[0].strip() != "---":
        return None, text
    for i in range(1, len(lines)):
        if lines[i].strip() == "---":
            return lines[1:i], "\n".join(lines[i + 1:])
    return None, text


def parse_fields(fm_lines):
    """frontmatter 줄 목록 → [(key, [value 줄들])]. 순서 보존 · 여러 줄 값 유지."""
    out = []
    for line in fm_lines:
        m = re.match(r"^([^\s#][^:]*):\s?(.*)$", line)
        if m and not line.startswith((" ", "\t", "-")):
            out.append((m.group(1).strip(), [m.group(2)] if m.group(2) else []))
        elif out:
            out[-1][1].append(line)
    return out


def clean_scalar(vals):
    return " ".join(v.strip() for v in vals if v.strip()).strip()


def list_items(vals):
    """YAML 목록 값 → 항목 목록.

    🔴 스칼라 한 줄 형태(`source: - x.py`)도 목록으로 받는다 —
       2026-07-30 실측에서 이 형태가 `- ` 를 값 안에 넣은 채 통과했다.
    """
    items, cur = [], None
    for v in vals:
        s = v.rstrip()
        if not s.strip():
            if cur is not None:
                cur.append("")
            continue
        stripped = s.lstrip()
        if stripped.startswith("- "):
            if cur:
                items.append(cur)
            cur = [stripped[2:]]
        elif cur is not None:
            cur.append(stripped)
    if cur:
        items.append(cur)
    return ["\n  ".join(x for x in it if x != "") for it in items]


def as_items(vals):
    """값이 목록이든 스칼라든 «항목 목록» 으로 만든다. `- ` 접두는 벗긴다."""
    got = list_items(vals)
    if not got:
        sc = clean_scalar(vals)
        got = [sc] if sc else []
    # 🔴 `- ` 누출 방지 — 스칼라 `source: - x.py` 가 값에 `- ` 를 남겼다
    return [re.sub(r"^-\s+", "", g).strip() for g in got if g.strip()]


def _status_ok(raw):
    """`status` 값이 규격 안인가 — 🔴 «목록» 이면 원소마다 본다([체계 §5.2.1]<!--r497268568364--> 축 4).

    통째로 비교하면 규격이 허용한 `[closed, corrected]` 가 그 자리에서 걸리고,
    이 도구는 그것을 «규격 밖 값» 으로 보아 **본문으로 옮겨 버린다.**
    """
    raw = (raw or "").strip()
    if not raw:
        return False
    vals = [v.strip() for v in raw.strip("[]").split(",")] if raw.startswith("[") else [raw]
    return bool(vals) and all(v in VALID_STATUS for v in vals)


def latest_date(items):
    ds = []
    for it in items:
        ds += DATE_RE.findall(it)
    return max(ds) if ds else None


def process(path, apply):
    text = path.read_text(encoding="utf-8")
    fm_lines, body = split_frontmatter(text)
    changes = []

    fields = parse_fields(fm_lines) if fm_lines is not None else []
    fmap = {k: v for k, v in fields}

    ko_keys = [k for k, _ in fields if k not in SPEC]
    has_h1 = bool(re.search(r"^# ", body, re.M))

    # 규격 밖 type 값은 버린다 — 폴더에서 다시 유도한다
    raw_type = clean_scalar(fmap.get("type", []))
    if raw_type and raw_type not in VALID_TYPE:
        fields = [(k, v) for k, v in fields if k != "type"]
        fmap.pop("type", None)
        changes.append(DL.t("normalize.type_out_of_list", value=raw_type))

    # 🔴 `status` 가 «있는지» 와 «맞는지» 를 함께 본다.
    #    기본값으로 메우면 키가 없는 문서를 통과시킨다(실측 2건 — metrics.md 계열).
    already_ok = (fm_lines is not None and not ko_keys and "type" in fmap
                  and "status" in fmap
                  and _status_ok(clean_scalar(fmap["status"])))
    if already_ok:
        if "updated" not in fmap:
            d = latest_date([body])
            if not d:
                return [DL.t("normalize.manual_no_updated_basis", tag=DL.t("normalize.manual_tag"))]
            changes.append(DL.t("normalize.updated_added", date=d))
            fields.append(("updated", [d]))
        else:
            return []
    if fm_lines is None:
        changes.append(DL.t("normalize.no_frontmatter"))

    # ── 값 추출 ──────────────────────────────────────────
    title = clean_scalar(fmap.get(TITLE_KEY, []))
    created = clean_scalar(fmap.get(DATE_CREATED, []))
    ko_updated = clean_scalar(fmap.get(DATE_UPDATED, []))
    ko_status = clean_scalar(fmap.get(STATUS_KO, []))

    # 규격 «키» 에 규격 밖 «값» — status: 구현 완료
    raw_status = clean_scalar(fmap.get("status", []))
    if raw_status and not _status_ok(raw_status):
        ko_status = (ko_status + " / " + raw_status).strip(" /")
        fields = [(k, v) for k, v in fields if k != "status"]
        fmap.pop("status", None)
        changes.append(DL.t("normalize.status_out_of_list", value=raw_status[:26]))

    changelog = list_items(fmap.get(CHANGELOG_KEY, []))
    related = []
    for k in RELATED_KEYS:
        if k not in fmap:
            continue
        items = list_items(fmap[k])
        if items:
            related += [(k, i) for i in items]
        else:
            sc = clean_scalar(fmap[k])
            if sc:
                related += [(k, x.strip()) for x in sc.split(",") if x.strip()]
    notes = [(k, clean_scalar(fmap[k])) for k in NOTE_KEYS
             if k in fmap and clean_scalar(fmap[k])]

    # ── 새 frontmatter 구성 ───────────────────────────────
    new = {k: v for k, v in fields if k in SPEC}

    if "updated" not in new:
        d = ko_updated or latest_date(changelog) or latest_date([body]) or created
        why = DL.t("normalize.why_body")
        if not d:
            d = git_created(path)
            why = DL.t("normalize.why_git")
        if not d:
            return [DL.t("normalize.manual_no_updated", tag=DL.t("normalize.manual_tag"))]
        new["updated"] = [d]
        changes.append(DL.t("normalize.updated_set", date=d, why=why))

    if "type" not in new:
        t = type_from_path(str(path.relative_to(ROOT)))
        if not t:
            return [DL.t("normalize.manual_no_type", tag=DL.t("normalize.manual_tag"))]
        new["type"] = [t]
        changes.append(DL.t("normalize.type_set", type=t))

    if "status" not in new:
        # 🔴 기본은 reviewed 다 — 이 문서들은 «작성 중» 이 아니라 «쓰이는 중» 이다
        draft_signals = ("초안", "대기", "미완", "착수 전", "계획 수립")
        is_draft = any(s in ko_status for s in draft_signals)
        new["status"] = ["draft" if is_draft else "reviewed"]
        why = (DL.t("normalize.why_ko_status", status=ko_status[:22]) if ko_status
               else DL.t("normalize.why_no_signal"))
        changes.append(DL.t("normalize.status_set", status=new["status"][0], why=why))

    # source 정규화 + `대상 파일:` 병합
    #   🔴 source 경로는 «저장소 루트 기준» 이다 — 신선도 검사기가 그렇게 읽는다
    srcitems = as_items(new.get("source", []))
    for k, v in notes:
        if k == "대상 파일" and v not in srcitems:
            srcitems.append(v)
            changes.append(DL.t("normalize.target_merged"))
    notes = [(k, v) for k, v in notes if k != "대상 파일"]
    if srcitems:
        new["source"] = [""] + [f"  - {s}" for s in srcitems]

    fm_out = ["---"]
    for k in SPEC_ORDER:
        if k not in new:
            continue
        v = new[k]
        if len(v) == 1 and v[0].strip():
            fm_out.append(f"{k}: {v[0].strip()}")
        else:
            fm_out.append(f"{k}:")
            fm_out += [x for x in v if x.strip()]
    fm_out.append("---")

    # ── 본문 구성 ─────────────────────────────────────────
    body = body.lstrip("\n")
    head = []
    if not has_h1 and title:
        head += [f"# {title}", ""]
        changes.append(DL.t("normalize.h1_promoted", title=title[:34]))
    elif title:
        changes.append(DL.t("normalize.title_dropped"))

    note_lines = []
    if ko_status:
        note_lines.append(f"> **상태**: {ko_status}")
    note_lines += [f"> **{k}**: {v}" for k, v in notes]
    if note_lines:
        head += ["> [!NOTE]"] + note_lines + [""]
        changes.append(DL.t("normalize.note_kept", count=len(note_lines)))

    if related:
        head += ["**관련 문서**", ""]
        for k, v in related:
            label = "" if k == "연관 문서" else f"({k}) "
            head.append(f"- {label}{v}")
        head.append("")
        changes.append(DL.t("normalize.related_moved", count=len(related)))

    # 🔴 변경이력은 «말미» 다 — 본문 뒤, 용어 요약표 앞([체계 §5.1]<!--r682374265893--> · v7.20).
    #    앞에 두면 grep 결과를 «선점» 해 본문 매치가 안 보인다(작업 원칙 WP-14).
    #    실측 2026-08-01: 체계 문서에서 낱말 하나를 찾자 결과 40건이 전부 변경이력 구간이었다.
    tail = []
    if changelog or created:
        tail += ["---", "", SW.localize("## 변경이력"), ""]            # 쓰는 구조 낱말은 문서 언어로(DD-RM-91)
        for it in changelog:
            tail += [f"- {it}", ""]
        if created and not any(created in it for it in changelog):
            author = next((v for k, v in notes if k == "작성자"), "")
            suffix = f" 작성자: {author}." if author else ""
            tail += [f"- {created} 최초 작성.{suffix}", ""]
        changes.append(DL.t("normalize.changelog_moved", count=len(changelog)))

    # 본문에 용어 요약표가 있으면 그 «앞» 에 끼운다 — 작업 원칙 WP-17 이 용어표를 가장 마지막으로 둔다
    glo = re.search(r"^##\s*.*(?:용어|단어).*(?:요약표|정리).*$", body, re.M)
    if tail and glo:
        body = (body[:glo.start()].rstrip("\n") + "\n\n"
                + "\n".join(tail).strip("\n") + "\n\n"
                + "---\n\n" + body[glo.start():])
        tail = []

    out = "\n".join(fm_out) + "\n\n" + "\n".join(head + [body] + tail).strip("\n") + "\n"
    out = re.sub(r"\n{4,}", "\n\n\n", out)

    if apply:
        # 🔴 write_bytes 다 — write_text 는 Windows 에서 LF 를 CRLF 로 바꾼다.
        #    이 도구는 문서를 «대량으로» 고치므로 한 번에 전부 CRLF 가 된다.
        #    경위: documents/Works/crlf_write_fix/walkthrough.md
        path.write_bytes(out.encode("utf-8"))
    return changes


def main():
    DL.bind_from_argv()  # 도움말도 표시 언어로 — 만들기 «전» 에 묶는다(DD-RM-88)
    ap = argparse.ArgumentParser(
        description=DL.t("normalize.help.description"))
    ap.add_argument("--root", required=True, help=DL.t("normalize.help.root"))
    ap.add_argument("--apply", action="store_true",
                    help=DL.t("normalize.help.apply"))
    ap.add_argument("--git-root", default=None,
                    help=DL.t("normalize.help.git_root"))
    ap.add_argument("--git-prefix", default=None,
                    help=DL.t("normalize.help.git_prefix"))
    ap.add_argument("--no-git", action="store_true",
                    help=DL.t("normalize.help.no_git"))
    a = ap.parse_args()

    global ROOT, GIT_ROOT, GIT_PREFIX
    root = ROOT = pathlib.Path(a.root)
    DL.bind(root)
    SW.bind_root(root)                                  # 쓰는 구조 낱말의 문서 언어(DD-RM-91)
    if not root.is_dir():
        print(DL.t("normalize.not_dir", root=root))
        return 2
    if not a.no_git:
        GIT_ROOT = (pathlib.Path(a.git_root).resolve() if a.git_root
                    else find_git_root(root))
        if GIT_ROOT:
            if a.git_prefix is not None:
                GIT_PREFIX = a.git_prefix.strip("/")
            else:
                try:
                    GIT_PREFIX = root.resolve().relative_to(GIT_ROOT).as_posix()
                except ValueError:
                    GIT_PREFIX = "documents"
            print(DL.t("normalize.git_fallback", git_root=GIT_ROOT, prefix=GIT_PREFIX))
        else:
            print(DL.t("normalize.git_fallback_none"))

    total, touched, manual = 0, 0, 0
    for p in sorted(root.rglob("*.md")):
        total += 1
        ch = process(p, a.apply)
        if not ch:
            continue
        touched += 1
        if any(c.startswith(DL.t("normalize.manual_tag")) for c in ch):
            manual += 1
        print(f"\n{p.relative_to(root)}")
        for c in ch:
            print(f"    {c}")

    print(DL.t("normalize.total_applied" if a.apply else "normalize.total_dry", total=total, touched=touched))
    if manual:
        print(DL.t("normalize.manual_count", count=manual, tag=DL.t("normalize.manual_tag")))
    return 0


if __name__ == "__main__":
    sys.exit(main())
