#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""변경 계약 검사 — "여기를 고치면 저기도 고쳐야 한다"를 바뀐 파일에 맞춰 알려준다.

문제: 체크리스트를 문서에 적어 두면 **읽고도 적용 범위를 오판**한다(실제로 두 번 발생).
      전체 목록을 매번 읽게 하면 신호가 묻혀 아무도 안 본다.
해법: git 으로 **무엇이 바뀌었는지** 보고 **해당되는 항목만** 띄운다.
      이미 함께 고친 곳은 ✅ 로 접고, **안 고친 곳만** 남긴다.

규칙은 코드가 아니라 YAML 에 있다 — 이 스크립트에는 프로젝트 지식이 없다.

🔴 **규칙은 두 층이다 (2026-07-31, 엔진 0.2.0).**

    공통  <ai_agent_skills>/documents/change_contract.common.yaml   문서 체계에서 유도된 것
    고유  <프로젝트>/documents/change_contract.yaml                 그 프로젝트 코드에서 유도된 것

  **모든 프로젝트가 같은 문서 관리 체계를 따르므로 그 체계에서 나온 규칙도 공통**이다.
  반대로 콘티 문법·GUI 카탈로그처럼 한 저장소의 구조에서 나온 규칙은 고유다.
  둘을 합쳐 돌리며, 같은 `id` 가 겹치면 **고유가 이긴다**(좁은 범위 우선).
  고유 파일은 **없어도 된다** — 그 경우 공통 규칙만 적용된다.

🔴 **이 파일은 사본이 아니다.** `check_docs.py` 와 같이 **하나를 공유**한다 —
  예전에는 프로젝트마다 복사했으나, 복사본은 반드시 갈라진다(이 저장소가 늘 경계하는 드리프트).

사용:
    python <ai_agent_skills>/scripts/check_change_contract.py --root .          # 커밋 안 한 변경
    python <ai_agent_skills>/scripts/check_change_contract.py --root . --base main
    python <ai_agent_skills>/scripts/check_change_contract.py --root . --all    # 규칙 전체(조건 무시)
    python <ai_agent_skills>/scripts/check_change_contract.py --root . --json   # 기계 판독
    python <ai_agent_skills>/scripts/check_change_contract.py --root . --contract <파일>
                                                     # 이 파일«만» 쓴다(공통 자동 로드 안 함)

종료 코드: 0 = 남은 항목 없음 / 1 = 확인할 항목 있음(경고 — 렌더·빌드를 막지는 않는다)
"""
from __future__ import annotations

import argparse
import fnmatch
import glob
import json
import posixpath
import re
import subprocess
import sys
from pathlib import Path
from typing import Any

sys.path.insert(0, str(Path(__file__).resolve().parent))
import display_language as DL  # noqa: E402 — 화면 문장은 사전에서 꺼낸다
import struct_words as SW  # noqa: E402 — 구조 낱말은 표에서 고른다(DD-RM-91)

try:
    import yaml
except ImportError:  # pragma: no cover
    print(DL.t("contract.need_yaml"), file=sys.stderr)
    raise SystemExit(2)

ENGINE_VERSION = "0.4.0"          # 0.4.0 — then.from_trigger · then.has (트리거마다 대상 · «가리키나»)
#                                   0.3.0 — when.removed_re (사라진 것을 «집합 차이» 로 본다)
#                                   0.2.0 — 공유 배포 + 공통/고유 2층 병합
DEFAULT_CONTRACT = "documents/change_contract.yaml"

# 공통 규칙은 «엔진 위치» 에서 유도한다 — 절대경로를 적지 않는다(SyRS SR-10·SR-14).
#   <ai_agent_skills>/scripts/이 파일  →  <ai_agent_skills>/documents/change_contract.common.yaml
COMMON_CONTRACT = Path(__file__).resolve().parent.parent / "documents" / "change_contract.common.yaml"


def load_rules(paths: list[Path]) -> dict:
    """규칙 파일 여러 개를 하나로 합친다. 같은 id 는 **뒤에 온 것**이 이긴다.

    호출자가 [공통, 고유] 순으로 넘기므로 고유가 공통을 덮는다 — 좁은 범위 우선이다.
    🔴 순서는 유지한다. 겹치지 않는 규칙까지 뒤섞이면 출력이 매번 달라져 읽기 어렵다.
    """
    merged: dict[str, Any] = {}
    order: list[str] = []
    for p in paths:
        data = yaml.safe_load(p.read_text(encoding="utf-8")) or {}
        common = p.resolve() == COMMON_CONTRACT.resolve()
        for rule in data.get("rules") or []:
            rid = rule.get("id")
            if not rid:
                continue
            rule = {**rule, "_common": common}   # 알림 이름은 공통 규칙만 쓴다([DD-RM-05] «공통 규칙의 언어»)
            if rid not in merged:
                order.append(rid)
            merged[rid] = rule
    return {"rules": [merged[r] for r in order]}


# ─────────────────────────────────────────────────────────────────────────────
# 공통 규칙의 언어 — [DD-RM-05] «공통 규칙의 언어» (Q-509 3-3)
# ─────────────────────────────────────────────────────────────────────────────
#  🔴 알림 문장은 사전 이름으로 — 공통 규칙만. 이름은 규칙 id 에서 짓는다(`contract.rule.<id>.title` · `.then<n>`).
#     사전에 이름이 없거나 고유 규칙이면 규칙 파일의 글을 그대로 낸다(고유 규칙은 그 project 의 것).
#  🔴 구조 낱말은 규칙 파일이 `{@<중립 이름>}` 로 밝힌 자리만 펼친다 — 글자로 짐작하지 않는다.
#  🔴 본문 구절은 언어마다 목록(`content: {ko: [...], en: [...]}`) — 문서 언어 목록 + 한국어 목록을 함께 맞춘다.
#     한국어가 아닌 목록은 대소문자를 가리지 않는다 — 문장 첫머리의 대문자로 놓치지 않게.
def _rule_name(rule: dict, part: str) -> str:
    return f"contract.rule.{str(rule.get('id', '')).replace('-', '_')}.{part}"


def _rule_text(rule: dict, part: str, fallback: Any) -> Any:
    if not rule.get("_common"):
        return fallback
    name = _rule_name(rule, part)
    text = DL.t(name)
    return fallback if text == name else text


def _expand(words: list[str]) -> list[str]:
    """`{@<중립 이름>}` 자리표시를 그 루트가 받는 낱말(문서 언어 · 한국어) 전부로 펼친다."""
    out: list[str] = []
    for w in words:
        slots = DL.STRUCT_SLOT.findall(w)
        if not slots:
            out.append(w)
            continue
        variants = [w]
        for slot in dict.fromkeys(slots):
            try:
                choices = SW.words(slot)
            except KeyError:
                choices = []
            variants = [v.replace("{@" + slot + "}", c) for v in variants for c in choices]
        out += variants
    return list(dict.fromkeys(out))


def _content_hit(raw: Any, blob: str) -> bool:
    """`content` 의 낱말이 바뀐 글에 하나라도 들었나 — 목록이든 언어마다의 목록이든."""
    if isinstance(raw, dict):
        lang = SW.bound()
        exact = _expand([str(x) for x in raw.get(SW.BASE_LANGUAGE) or []])
        folded = _expand([str(x) for x in raw.get(lang) or []]) if lang != SW.BASE_LANGUAGE else []
        low = blob.casefold()
        return any(c in blob for c in exact) or any(c.casefold() in low for c in folded)
    return any(c in blob for c in _expand([str(x) for x in raw]))


# ─────────────────────────────────────────────────────────────────────────────
# 계약 자신의 건강 — «조용히 죽은» 규칙을 잡는다 (Q-215 · 2026-09-06)
# ─────────────────────────────────────────────────────────────────────────────
#  🔴 축이 «둘» 이고, 가르는 것은 «어느 파일에 있나» 다.
#     종전에 「죽은 자리」 하나로 묶어서 규칙을 세울 수 없었다 —
#     공통 계약의 정상적인 미발화와 진짜 결함이 같은 바구니에 들어갔다.
#
#     A. 고유 계약  트리거가 아무것도 안 물거나 `then` 경로가 없다  → 결함
#     B. 공통 계약  저장소마다 «다른 이름» 이 박혀 있다             → 결함
#
#     공통 계약에서 A 를 재지 «않는다» — 남의 저장소 것이 정상이다(`.claude/skills/**`).
#     고유 계약에서 B 를 재지 «않는다» — 그 저장소의 이름을 적는 것이 정상이다.

# `000_<종류>_<project>.md` 관행 — `<project>` 는 저장소마다 다르다 ([체계 §5.7.5]<!--r374691477882-->).
PINNED_NAME = re.compile(r"\d{3}_[A-Za-z]+_[a-z0-9_]+\.md")


def _rule_paths(rule: dict) -> list[tuple[str, str]]:
    """그 규칙이 거는 경로 — (어디, 경로). 판정에서 뺄 꼴은 여기서 거른다."""
    out = []
    for g in (rule.get("when") or {}).get("files") or []:
        out.append(("when.files", str(g).replace("\\", "/")))
    for t in rule.get("then") or []:
        pth = str(t.get("path") or "").replace("\\", "/")
        if pth and not pth.startswith("("):        # `(해당 문서)` 는 경로가 아니다
            out.append(("then.path", pth))
    return out


def _shape_notes(rules: list, root: Path, own: bool) -> list[str]:
    """규칙 파일 «모양» — 규칙을 «조용히» 무력하게 만드는 꼴만 잡는다 (`Q-256` · 2026-09-14).

    🔴 고르는 기준은 설계 DD-RM-05 의 «없으면» 칸이다 — 규칙이 안 돌거나, 짚어도 무엇을 할지 모르는 꼴.
       `title` · `then` 자체의 부재는 잡지 않는다 — 규칙을 죽이지 않는다.
    🔴 `id` 중복은 «한 파일 안» 만 본다 — 고유 계약이 공통 계약을 같은 id 로 덮는 것은 의도다(`load_rules`).
    🔴 `guard` 는 «고유 계약» 만 본다 — 공통 계약의 가드 경로는 저장소마다 달라 «없어도» 정상이다.
    🔴 이 검사가 여기 사는 까닭 — 사용 저장소가 엔진을 import 하는 시험으로 이것을 재다가
       엔진 사본이 걷히자 그 저장소의 시험 수집이 통째로 멈췄다(`md_to_video` · 2026-09-14).
    """
    out: list[str] = []
    seen: set[str] = set()
    for n, rule in enumerate(rules, 1):
        if not isinstance(rule, dict):
            out.append(DL.t("contract.shape_not_mapping", rule=DL.t("contract.rule_nth", n=n)))
            continue
        rid = rule.get("id")
        label = rid or DL.t("contract.rule_nth", n=n)
        if not rid:
            out.append(DL.t("contract.shape_no_id", rule=label))
        elif rid in seen:
            out.append(DL.t("contract.shape_dup_id", rule=rid))
        else:
            seen.add(rid)
        if not (rule.get("when") or {}).get("files"):
            out.append(DL.t("contract.shape_no_files", rule=label))
        for k, t in enumerate(rule.get("then") or [], 1):
            if not isinstance(t, dict):
                continue
            ft = t.get("from_trigger")
            if not t.get("path") and not ft:
                out.append(DL.t("contract.shape_no_path", rule=label, k=k))
            # 0.4.0 — 끌어낸 대상의 모양. 틀리면 «항상 todo» 이거나 «엉뚱한 파일» 을 본다.
            if ft and t.get("path"):
                out.append(DL.t("contract.shape_path_and_trigger", rule=label, k=k))
            fts = _templates(ft)
            for key, vals in (("from_trigger", fts), ("has", [str(t["has"])] if t.get("has") else [])):
                bad = [s for v in vals for s in _SLOT.findall(v) if s not in TRIGGER_SLOTS]
                if bad:
                    out.append(DL.t("contract.shape_unknown_slot", rule=label, k=k, key=key,
                                    bad=", ".join(bad), allowed=" · ".join(TRIGGER_SLOTS)))
            if any(c in v for v in fts for c in "*?["):
                out.append(DL.t("contract.shape_trigger_glob", rule=label, k=k))
            # 목록은 `has` 와 함께만 — «고쳤나» 를 어느 대상에 물을지 정해지지 않는다(설계 DD-RM-05 · 2026-11-20)
            if isinstance(ft, list) and not t.get("has"):
                out.append(DL.t("contract.shape_list_no_has", rule=label, k=k))
            if t.get("has") and not ft:
                out.append(DL.t("contract.shape_has_alone", rule=label, k=k))
            if not t.get("what"):
                out.append(DL.t("contract.shape_no_what", rule=label, k=k))
            g = t.get("guard")
            if own and g and not (root / str(g).split("::")[0]).exists():
                out.append(DL.t("contract.shape_guard_missing", rule=label, k=k, guard=g))
    return out


def contract_health(root: Path, own: Path | None, common: Path | None) -> list[str]:
    """계약이 «발동할 수 있는 상태인가». 지적 문자열 목록을 낸다."""
    out: list[str] = []
    if own is not None and own.is_file():
        rules = (yaml.safe_load(own.read_text(encoding="utf-8")) or {}).get("rules") or []
        out += _shape_notes(rules, root, own=True)
        for rule in rules:
            if not isinstance(rule, dict):
                continue
            for where, g in _rule_paths(rule):
                if g.startswith("."):              # 숨은 폴더 — 이 저장소에 없어도 정상이다
                    continue
                if "*" in g:
                    if not glob.glob(str(root / g), recursive=True):
                        out.append(DL.t("contract.health_glob_dead", rule=rule.get("id"), where=where, path=g))
                elif not (root / g).exists():
                    out.append(DL.t("contract.health_path_missing", rule=rule.get("id"), where=where, path=g))
    if common is not None and common.is_file():
        rules = (yaml.safe_load(common.read_text(encoding="utf-8")) or {}).get("rules") or []
        out += _shape_notes(rules, root, own=False)
        for rule in rules:
            if not isinstance(rule, dict):
                continue
            for where, g in _rule_paths(rule):
                if PINNED_NAME.search(g):
                    out.append(DL.t("contract.health_pinned", rule=rule.get("id"), where=where, path=g))
    return out


# ─────────────────────────────────────────────────────────────────────────────
# git
# ─────────────────────────────────────────────────────────────────────────────
def _git(root: Path, *args: str) -> str:
    r = subprocess.run(["git", *args], cwd=str(root), capture_output=True,
                       text=True, encoding="utf-8", errors="replace")
    return r.stdout if r.returncode == 0 else ""


def changed_files(root: Path, base: str | None) -> list[str]:
    """바뀐 파일 목록(저장소 상대경로, `/` 구분)."""
    if base:
        out = _git(root, "diff", "--name-only", f"{base}...HEAD")
    else:
        # 커밋 안 한 변경 + 스테이지 + 추적되지 않는 새 파일
        out = (_git(root, "diff", "--name-only", "HEAD")
               + _git(root, "ls-files", "--others", "--exclude-standard"))
    return sorted({ln.strip().replace("\\", "/") for ln in out.splitlines() if ln.strip()})


def changed_text(root: Path, path: str, base: str | None) -> str:
    """그 파일에서 **바뀐 줄 + 그 변경을 감싸는 함수 이름**을 이어 붙인다(심볼 판정용).

    ⚠ 바뀐 줄만 보면 안 된다. 함수 **안**의 한 줄을 고치면 함수 이름은 변경 줄에 안 나온다
      (설정 키 추가가 정확히 그 형태다 — merge_config_defaults 안에 한 줄 추가).
      git 은 `-U0` 의 hunk 헤더에 `@@ … @@ def foo(...)` 로 감싸는 함수를 적어 주므로 그것을 함께 본다.
    """
    rng = [f"{base}...HEAD"] if base else ["HEAD"]
    diff = _git(root, "diff", "-U0", *rng, "--", path)
    if not diff:                       # 새 파일(추적 안 됨) → 전체를 바뀐 것으로 본다
        p = root / path
        try:
            return p.read_text(encoding="utf-8", errors="replace")
        except OSError:
            return ""
    out = []
    for ln in diff.splitlines():
        if ln.startswith("@@"):
            out.append(ln.split("@@")[-1])                       # hunk 헤더의 함수 문맥
        elif ln[:1] in "+-" and not ln.startswith(("+++", "---")):
            out.append(ln[1:])
    return "\n".join(out)


def removed_captures(root: Path, path: str, base: str | None,
                     pats: list[re.Pattern]) -> set[str]:
    """그 파일에서 **정말 «사라진»** 것들을 돌려준다 — 삭제 쪽에만 있는 캡처.

    ⚠ `content_re` 로는 이것을 표현할 수 없다. git 은 «수정» 을 **「삭제 + 추가」** 로 적으므로
      같은 행이 `-` 와 `+` 양쪽에 다 나온다. 정규식은 그 대응을 볼 수 없어
      「닫았다」와 「내용만 고쳤다」가 구분되지 않는다.
      그래서 **집합 차이**(minus - plus)로 판정한다 (2026-08-27 · Phase 88).

    🔴 `changed_text()` 를 쓰지 «않는다» — 그쪽은 `+`/`-` 부호를 떼어 버린다.
    """
    rng = [f"{base}...HEAD"] if base else ["HEAD"]
    diff = _git(root, "diff", "-U0", *rng, "--", path)
    if not diff:                       # 새 파일 = 아무것도 사라지지 않았다
        return set()
    minus: set[str] = set()
    plus: set[str] = set()
    for ln in diff.splitlines():
        if ln[:1] not in "+-" or ln.startswith(("+++", "---")):
            continue
        side = minus if ln[0] == "-" else plus
        for p in pats:
            for m in p.finditer(ln[1:]):
                # 캡처가 있으면 그것이 «같은 것인가» 의 열쇠다. 없으면 매치 전체를 쓴다.
                side.add(m.group(1) if m.groups() else m.group(0))
    return minus - plus


# ─────────────────────────────────────────────────────────────────────────────
# 규칙 판정
# ─────────────────────────────────────────────────────────────────────────────
def _tracked(root: Path, path: str) -> bool:
    r = subprocess.run(["git", "ls-files", "--error-unmatch", path], cwd=str(root),
                       capture_output=True, text=True)
    return r.returncode == 0


def _mtime(root: Path, path: str) -> float:
    try:
        return (root / path).stat().st_mtime
    except OSError:
        return 0.0


def _matches(patterns: list[str], files: list[str]) -> list[str]:
    hit = []
    for pat in patterns or []:
        pat = pat.replace("\\", "/")
        for f in files:
            if f == pat or fnmatch.fnmatch(f, pat) or (pat.endswith("/**") and f.startswith(pat[:-3])):
                hit.append(f)
    return sorted(set(hit))


# ── then.from_trigger · then.has (0.4.0 · 2026-09-26 · 설계 DD-RM-05 「대상을 트리거에서 끌어낸다」)
#  🔴 then.path 는 고정 경로·글로브뿐이라 «그 트리거의 짝» 을 못 가리켰다.
#     phase-to-feature-plan 이 아무 계획서나 · frontmatter 만 고쳐도 접혀 Phase 4건이 샜다.
#  🔴 자리표시는 둘뿐이다 — 쓰는 규칙이 생기기 전에 늘리지 않는다.
TRIGGER_SLOTS = ("{dir}", "{name}")
_SLOT = re.compile(r"\{[^{}]*\}")
DONE_STATES = ("done", "done_guess", "done_has")


def _fill(template: str, trigger: str) -> str:
    """자리표시를 트리거로 채운다 — `{dir}` 은 트리거의 폴더, `{name}` 은 파일 이름."""
    d, _, n = trigger.rpartition("/")
    return template.replace("{dir}", d or ".").replace("{name}", n)


def _templates(ft: Any) -> list[str]:
    """`from_trigger` 값을 틀 목록으로 — 글자 하나면 하나, 목록이면 그대로(빈 값은 뺀다).

    🔴 목록은 `has` 와 함께만 쓴다 — 그중 하나라도 «가리키면» 접는다(설계 DD-RM-05 · 2026-11-20).
       Feature 계획서의 변경이력이 같은 폴더 `CHANGELOG.md` 로 옮겨 갈 수 있어서다(체계 §5.1<!--r682374265893-->).
    """
    if not ft:
        return []
    return [str(x) for x in ft if x] if isinstance(ft, list) else [str(ft)]


def _from_trigger(template: str, trigger: str) -> str:
    """트리거마다 대상 경로를 짓는다 — 채운 뒤 `..` 을 접는다."""
    return posixpath.normpath(_fill(template.replace("\\", "/"), trigger))


def _path_state(root: Path, p: str, files: list[str], since: float) -> str:
    """경로 하나의 완료 판정 — «네 갈래»(설계 DD-RM-05)."""
    if _matches([p], files):
        return "done"                      # git 이 '이번에 바뀜'을 확인해 줬다
    if p.startswith("(") or "*" in p:
        return "manual"                    # (해당 문서) 처럼 경로가 특정되지 않음
    if not (root / p).exists():
        return "todo"
    if _tracked(root, p):
        return "todo"                      # 추적 중인데 안 바뀌었다 → 진짜 미완료
    # gitignore 대상(예: layout B 의 wiki/) — git 으로는 알 수 없어 수정 시각으로 본다
    return "done_guess" if _mtime(root, p) >= since else "todo"


def _trigger_items(root: Path, t: dict, trig: list[str], files: list[str]) -> list[dict]:
    """`from_trigger` 항목을 트리거마다 하나로 편다.

    🔴 `has` 는 «이번에 고쳤나» 를 묻지 않는다 — 대상의 **지금 내용**에 그 글자가 있나만 본다.
       재고 싶은 것이 «가리키나» 이고 «고쳤나» 는 그 대리 지표였다. 그래서 이미 가리키는
       트리거를 고칠 때는 조용하고, 새 트리거는 아직 안 가리켜졌으니 반드시 운다.
    """
    tmpls = _templates(t.get("from_trigger"))
    if not trig:                                   # --all — 끌어낼 트리거가 없다
        return [{**t, "path": tmpls[0], "state": "manual", "done": False}]
    out = []
    for f in trig:
        p = _from_trigger(tmpls[0], f)
        extra: dict[str, Any] = {"trigger": f}
        if t.get("has"):
            needle = _fill(str(t["has"]), f)
            state = "todo"                         # 보고는 첫 대상으로 — 어느 것도 안 가리킬 때
            for cand in (_from_trigger(x, f) for x in tmpls):
                try:
                    body = (root / cand).read_text(encoding="utf-8", errors="replace")
                except OSError:
                    continue                       # 없는 대상은 건너뛴다 — 짝 파일은 문턱을 넘은 뒤에만 있다
                if needle in body:
                    p, state = cand, "done_has"
                    break
            extra["needle"] = needle
        else:
            state = _path_state(root, p, files, _mtime(root, f))
        out.append({**t, "path": p, **extra, "state": state, "done": state in DONE_STATES})
    return out


def evaluate(root: Path, contract: dict, files: list[str], base: str | None,
             force_all: bool = False) -> list[dict[str, Any]]:
    """조건에 걸린 규칙만 돌려준다. 각 then 항목에 '이미 고쳤는가'를 표시한다."""
    out = []
    for rule in contract.get("rules") or []:
        when = rule.get("when") or {}
        trig = _matches(when.get("files") or [], files)
        # exclude — 조건에 걸리지만 «항상 오탐»인 경로를 뺀다.
        # 🔴 규칙 파일 자신이 대표 사례다. 규칙에 적은 낱말("미구현"·"TODO")이 content 조건에
        #    그대로 걸려, 규칙을 고칠 때마다 자기 자신을 신고한다(2026-07-31 실측).
        if excl := when.get("exclude"):
            dropped = set(_matches(excl, trig))
            trig = [f for f in trig if f not in dropped]
        if not force_all:
            if not trig:
                continue
            symbols = when.get("symbols") or []
            content = when.get("content") or []
            # 🔴 `content_re` 를 더했다 (2026-08-14). `content` 는 «단순 포함» 이라
            #    「첫 칸이 숫자인 표 행이 지워졌다」 같은 형태를 못 가른다.
            #    실측: `-| ` 로 잡으면 40커밋 중 27(68%) — 노이즈다.
            #    행 형태를 정규식으로 좁히면 15(38%)이고, 그 15가 곧 «예정을 닫은 커밋» 이다.
            #    기존 `content` 는 손대지 않는다 — 키를 «더한다».
            content_re = [re.compile(p, re.M) for p in (when.get("content_re") or [])]
            # 🔴 `removed_re` 를 더했다 (2026-08-27 · Phase 88). `content_re` 는 «바뀐 줄» 을
            #    부호 없이 보므로 「지워졌다」와 「고쳤다」를 못 가른다 — git 이 수정을
            #    「삭제 + 추가」로 적기 때문이다. 실측(30커밋 · «한 커밋» 단위):
            #    표기를 맞춘 정규식 25(83%) · 집합 차이 19(63%) — 차이 6건이 「내용만 고침」이다.
            removed_re = [re.compile(p) for p in (when.get("removed_re") or [])]
            if removed_re and not any(
                    removed_captures(root, f, base, removed_re) for f in trig):
                continue
            if symbols or content or content_re:
                # 그 파일의 **바뀐 부분**에 단서가 있어야 한다 — 무관한 수정에 매번 뜨면 아무도 안 본다
                blob = "\n".join(changed_text(root, f, base) for f in trig)
                if symbols and not any(s in blob for s in symbols):
                    continue
                if content and not _content_hit(content, blob):
                    continue
                if content_re and not any(p.search(blob) for p in content_re):
                    continue
            # answered_by 를 더했다 (2026-09-10 · SR-110). 물음에 답하는 길이 «둘» 인데
            #    then 은 «모두» 충족이라 「둘 중 하나」를 못 쓴다. exclude 는 트리거를 빼고
            #    content_re 는 «트리거 파일» 만 보므로, 다른 파일에 적힌 답을 못 본다.
            #    판 올림 환기가 그 형태다 — 「안 올린다」로 정하면 고칠 문서가 «없어서»
            #    then 만으로는 영영 안 접힌다. 그 판정을 작업 문서에 한 줄 적으면 침묵한다.
            #    when 에 둔 근거는 뜻이다 — then 은 「아직 할 일」이고 이것은 「이미 답했다」다.
            if ans := when.get("answered_by"):
                pats = [re.compile(x, re.M) for x in (ans.get("content_re") or [])]
                hit = _matches(ans.get("files") or [], files)
                if pats and hit and any(
                        q.search(changed_text(root, f, base)) for f in hit for q in pats):
                    continue
        # 트리거 파일 중 가장 최근 수정 시각 — git 이 못 보는 경로의 판정 기준
        trig_mtime = max((_mtime(root, f) for f in trig), default=0.0)
        items = []
        for n, t in enumerate(rule.get("then") or [], 1):
            if t.get("what"):
                t = {**t, "what": _rule_text(rule, f"then{n}", t["what"])}
            if t.get("from_trigger"):              # 트리거마다 대상 — 항목이 트리거 수만큼 선다
                items += _trigger_items(root, t, trig, files)
                continue
            p = (t.get("path") or "").replace("\\", "/")
            state = _path_state(root, p, files, trig_mtime)
            items.append({**t, "path": p, "state": state, "done": state in DONE_STATES})
        out.append({"id": rule.get("id"), "title": _rule_text(rule, "title", rule.get("title")),
                    "triggered_by": trig, "items": items, "note": rule.get("note")})
    return out


# ─────────────────────────────────────────────────────────────────────────────
# 출력
# ─────────────────────────────────────────────────────────────────────────────
def report(results: list[dict], files: list[str], show_done: bool,
           sources: list[str] | None = None) -> int:
    if not files:
        print(DL.t("contract.no_changes"))
        return 0
    # 🔴 출처를 함께 낸다 — 공통 규칙이 적용됐는지 «보이지 않으면» 안 걸린 것과 구분되지 않는다.
    if sources:
        print(DL.t("contract.head_sources", files=len(files), rules=len(results), sources=" + ".join(sources)))
    else:
        print(DL.t("contract.head", files=len(files), rules=len(results)))
    print()
    if not results:
        print(DL.t("contract.no_rules"))
        return 0

    pending = 0
    for r in results:
        todo = [i for i in r["items"] if not i["done"]]
        done = [i for i in r["items"] if i["done"]]
        mark = "✔" if not todo else "⚠"
        print(f"  {mark} [{r['id']}] {r['title']}")
        first = ", ".join(r["triggered_by"][:3])
        more = len(r["triggered_by"]) - 3
        print(DL.t("contract.triggered_more", files=first, more=more) if more > 0
              else f"      ← {first}")
        for i in todo:
            pending += 1
            trig = ""
            if i.get("trigger"):                   # 0.4.0 — 어느 트리거의 짝인지 함께 낸다
                trig = f"  ← {i['trigger'].rpartition('/')[2]}"
            print(DL.t("contract.item_manual", path=i["path"], trigger=trig) if i["state"] == "manual"
                  else f"      ⬜ {i['path']}{trig}")
            if i.get("needle"):
                print(DL.t("contract.needle", needle=i["needle"]))
            for line in (i.get("what") or "").strip().splitlines():
                print(f"           {line}")
            if i.get("guard"):
                print(DL.t("contract.guard", guard=i["guard"]))
        if show_done:
            for i in done:
                why = {"done": DL.t("contract.done_in_change"),
                       "done_has": DL.t("contract.done_has", needle=i.get("needle"))}.get(
                           i["state"], DL.t("contract.done_guess"))
                print(f"      ✅ {i['path']}  ({why})")
        elif done:
            guessed = sum(1 for i in done if i["state"] == "done_guess")
            print(DL.t("contract.done_count_guessed", count=len(done), guessed=guessed) if guessed
                  else DL.t("contract.done_count", count=len(done)))
        if r.get("note"):
            for line in r["note"].strip().splitlines():
                print(f"      · {line}")
        print()

    if pending:
        print(DL.t("contract.pending", count=pending))
    else:
        print(DL.t("contract.none_left"))
    return 1 if pending else 0


def main() -> int:
    DL.bind_from_argv()  # 도움말도 표시 언어로 — 만들기 «전» 에 묶는다(DD-RM-88)
    ap = argparse.ArgumentParser(description=DL.t("contract.help.description"))
    ap.add_argument("--root", default=".", help=DL.t("contract.help.root"))
    ap.add_argument("--contract", action="append", default=None,
                    help=DL.t("contract.help.contract"))
    ap.add_argument("--base", default=None, help=DL.t("contract.help.base"))
    ap.add_argument("--all", action="store_true", help=DL.t("contract.help.all"))
    ap.add_argument("--show-done", action="store_true", help=DL.t("contract.help.show_done"))
    ap.add_argument("--json", action="store_true", help=DL.t("contract.help.json"))
    a = ap.parse_args()

    root = Path(a.root).resolve()
    DL.bind(root)
    SW.bind_root(root)   # 규칙의 구조 낱말 · 구절 목록은 그 루트의 문서 언어로 고른다([DD-RM-05])

    if a.contract:                                  # 명시하면 그것만 — 시험·특수 용도
        paths = [Path(p) for p in a.contract]
        missing = [str(p) for p in paths if not p.is_file()]
        if missing:
            print(DL.t("contract.missing_files", paths=", ".join(missing)), file=sys.stderr)
            return 2
    else:                                           # 기본 — 공통 + 고유 (고유는 없어도 된다)
        paths = [p for p in (COMMON_CONTRACT, root / DEFAULT_CONTRACT) if p.is_file()]
        if not paths:
            print(DL.t("contract.no_rule_files", common=COMMON_CONTRACT.name, own=DEFAULT_CONTRACT),
                  file=sys.stderr)
            return 2
    contract = load_rules(paths)

    # 🔴 «바뀐 파일이 없어도» 잰다 — 계약 자신의 건강은 변경과 무관하다(Q-215).
    #    여기서 안 재면 규칙이 조용히 죽은 채로 다음 개명까지 간다.
    own = root / DEFAULT_CONTRACT if not a.contract else None
    common = COMMON_CONTRACT if not a.contract else None
    health = contract_health(root, own, common)

    files = changed_files(root, a.base) if not a.all else []
    results = evaluate(root, contract, files, a.base, force_all=a.all)

    if a.json:
        print(json.dumps({"files": files, "rules": results}, ensure_ascii=False, indent=2))
        return 0
    if a.all:
        print(DL.t("contract.all_head", count=len(results), sources=" + ".join(p.name for p in paths)))
        print()
        for r in results:
            print(f"  [{r['id']}] {r['title']}")
            for i in r["items"]:
                g = DL.t("contract.all_guard", guard=i["guard"]) if i.get("guard") else DL.t("contract.all_no_guard")
                print(f"      - {i['path']}{g}")
            print()
        return 0
    rc = report(results, files, a.show_done, [p.name for p in paths])
    if health:
        print()
        print(DL.t("contract.health_head", count=len(health)))
        for h in health:
            print(f"     {h}")
        print(DL.t("contract.health_why"))
        print(DL.t("contract.health_spec"))
        rc = rc or 1
    return rc


if __name__ == "__main__":
    raise SystemExit(main())
