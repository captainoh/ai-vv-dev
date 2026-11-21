#!/usr/bin/env python
"""저장소마다 꾸러미(plugin)를 켜고 끄고, 켜졌는지 본다.

설계: [DD-TM-11]<!--r106299657131--> — `documents/SDD/010_SDD_deploy/130_applicator.md`
      [DD-RM-69]<!--r701609159687--> — `documents/SDD/020_SDD_rule_monitoring/031_hook_doc.md`
요구: [SR-192] · [SR-193] · [SR-195] · [SR-03] · [SR-04] · [SR-07]

    python scripts/repo_plugin.py enable  --repo <저장소> [--dry-run]
    python scripts/repo_plugin.py disable --repo <저장소> [--dry-run]
    python scripts/repo_plugin.py status  --root <저장소>        # check_all 19 단계 — 늘 종료 0

🔴 **쓰는 자리는 그 저장소의 `.claude/settings.local.json` 의 `enabledPlugins` 열쇠 하나다**(로컬 범위 · 커밋 밖).
   사용자 설정 · 설치 기록(`installed_plugins.json`)은 읽기만 한다 — 사람의 설정이다.
🔴 **도구 명령(`claude plugin …`)을 부르지 않는다** — 그 명령에는 미리보기가 없고 사용자 단위 기록을 바꿀 수 있다.
   로컬 경로로 더한 marketplace 의 상대 경로 꾸러미는 설치 명령 없이 세션 시작에 실린다(공식 문서 · 2026-11-11 확인).
🔴 **다른 열쇠의 바이트를 바꾸지 않는다**([SR-03]) — 그 파일이 Claude Code 가 쓰는 꼴(들여쓰기 2 · 비ASCII 그대로)이
   아니면 다시 쓰지 않고 멈춘다. 다시 쓰면 사람이 꾸민 꼴이 바뀐다.
🔴 **끄기는 «켜기 전으로 되돌리기» 다** — 넣은 열쇠를 지운다. `false` 를 남기지 않는다.
"""
from __future__ import annotations

import argparse
import json
import os
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import display_language as DL  # noqa: E402

ENGINE = Path(__file__).resolve().parent.parent       # 이 저장소 — 꾸러미의 원본이다
MARKER = ".doccheck.json"
LOCAL = Path(".claude") / "settings.local.json"
PROJECT = Path(".claude") / "settings.json"


def plugin_id(engine: Path = ENGINE) -> str:
    """`<꾸러미 이름>@<marketplace 이름>` — 원본의 선언에서 읽는다. 경로 · 이름을 여기 적지 않는다([SR-10])."""
    name = json.loads((engine / ".claude-plugin" / "plugin.json").read_text(encoding="utf-8"))["name"]
    market = json.loads((engine / ".claude-plugin" / "marketplace.json").read_text(encoding="utf-8"))["name"]
    return f"{name}@{market}"


def user_settings_path() -> Path:
    """사용자 설정 자리 — `CLAUDE_CONFIG_DIR` 이 있으면 그 아래다."""
    base = os.environ.get("CLAUDE_CONFIG_DIR")
    return (Path(base) if base else Path.home() / ".claude") / "settings.json"


def _read_json(p: Path) -> dict | None:
    try:
        d = json.loads(p.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return None
    return d if isinstance(d, dict) else None


def _canonical(obj: dict) -> str:
    """Claude Code 가 설정을 쓰는 꼴 — 들여쓰기 2 · 비ASCII 그대로 · 끝 개행 없음."""
    return json.dumps(obj, ensure_ascii=False, indent=2)


def layered(repo: Path, pid: str, user: Path) -> tuple[bool | None, str]:
    """켜짐 값과 그 값을 낸 층 — 로컬 > 프로젝트 > 사용자 차례로, 그 id 를 말한 가장 높은 층이 이긴다."""
    for label, p in ((DL.t("repo_plugin.layer_local"), repo / LOCAL), (DL.t("repo_plugin.layer_project"), repo / PROJECT),
                     (DL.t("repo_plugin.layer_user"), user)):
        d = _read_json(p) or {}
        ep = d.get("enabledPlugins")
        if isinstance(ep, dict) and pid in ep:
            return bool(ep[pid]), label
    return None, ""


def _refuse(msg: str) -> int:
    print(DL.t("repo_plugin.refuse", msg=msg))
    return 2


def change(repo: Path, *, disable: bool, dry_run: bool, user: Path | None = None,
           engine: Path = ENGINE) -> int:
    """켜거나 끈다 — 0 은 바꿨거나 바꿀 것이 없다 · 2 는 쓰지 않고 멈췄다."""
    user = user or user_settings_path()
    repo = repo.resolve()
    if not (repo / ".git").exists():
        return _refuse(DL.t("repo_plugin.not_git_root", repo=repo))
    if not (repo / MARKER).is_file():
        return _refuse(DL.t("repo_plugin.no_marker", repo=repo, marker=MARKER))
    pid = plugin_id(engine)
    market = pid.split("@", 1)[1]
    us = _read_json(user) or {}
    if market not in (us.get("extraKnownMarketplaces") or {}):
        return _refuse(DL.t("repo_plugin.no_marketplace", market=market))

    f = repo / LOCAL
    if f.is_file():
        text = f.read_text(encoding="utf-8")
        body = text[:-1] if text.endswith("\n") else text
        try:
            obj = json.loads(body)
        except ValueError:
            return _refuse(DL.t("repo_plugin.bad_json", file=f))
        if not isinstance(obj, dict):
            return _refuse(DL.t("repo_plugin.not_object", file=f))
        if _canonical(obj) != body:
            return _refuse(DL.t("repo_plugin.not_canonical", file=f, pid=pid))
        tail = "\n" if text.endswith("\n") else ""
    else:
        obj, tail = None, "\n"

    current = ((obj or {}).get("enabledPlugins") or {}).get(pid) if isinstance((obj or {}).get("enabledPlugins"), dict) else None
    if disable:
        if obj is None or current is None:
            print(DL.t("repo_plugin.nothing_absent", file=f, pid=pid))
            return 0
        new = dict(obj)
        ep = dict(new["enabledPlugins"])
        del ep[pid]
        if ep:
            new["enabledPlugins"] = ep
        else:
            del new["enabledPlugins"]
        plan = DL.t("repo_plugin.plan_remove" if new else "repo_plugin.plan_remove_file", file=f, pid=pid)
    else:
        if current is True:
            print(DL.t("repo_plugin.nothing_already_on", file=f, pid=pid))
            return 0
        new = dict(obj or {})
        ep = dict(new.get("enabledPlugins") or {}) if isinstance(new.get("enabledPlugins"), dict) else {}
        ep[pid] = True
        new["enabledPlugins"] = ep
        plan = DL.t("repo_plugin.plan_add" if f.is_file() else "repo_plugin.plan_create", file=f, pid=pid)

    if dry_run:
        print(DL.t("repo_plugin.preview", plan=plan))
        return 0
    if not new:
        f.unlink()
    else:
        f.parent.mkdir(parents=True, exist_ok=True)
        f.write_bytes((_canonical(new) + tail).encode("utf-8"))   # 줄끝을 바꾸지 않는다(SR-18)
    print(DL.t("repo_plugin.done", plan=plan))
    return 0


def status(root: Path, *, user: Path | None = None, engine: Path = ENGINE) -> int:
    """check_all 19 단계 — 표지가 있는 저장소에서 꾸러미가 켜지는지 본다. 늘 종료 0 이다(막지 않는다)."""
    user = user or user_settings_path()
    root = root.resolve()
    if not (root / MARKER).is_file():
        print(DL.t("repo_plugin.no_marker_status"))
        return 0
    if not user.is_file():
        print(DL.t("repo_plugin.no_user_settings"))
        return 0
    try:
        pid = plugin_id(engine)
    except (OSError, ValueError, KeyError):
        print(DL.t("repo_plugin.no_decl"))
        return 0
    value, where = layered(root, pid, user)
    if value:
        print(DL.t("repo_plugin.on", layer=where))
    else:
        print(DL.t("repo_plugin.off_layer", layer=where) if where else DL.t("repo_plugin.off_none"))
    return 0


def main(argv: list[str] | None = None) -> int:
    DL.bind_from_argv(argv, flags=("--repo", "--root"))  # 도움말도 표시 언어로 — 만들기 «전» 에 묶는다(DD-RM-88)
    ap = argparse.ArgumentParser(description=DL.t("repo_plugin.help.description"))
    ap.add_argument("action", choices=("enable", "disable", "status"))
    ap.add_argument("--repo", "--root", dest="repo", required=True, help=DL.t("repo_plugin.help.repo"))
    ap.add_argument("--dry-run", action="store_true", help=DL.t("repo_plugin.help.dry_run"))
    ap.add_argument("--user-settings", help=DL.t("repo_plugin.help.user_settings"))
    a = ap.parse_args(argv)
    DL.bind(Path(a.repo))
    user = Path(a.user_settings) if a.user_settings else None
    if a.action == "status":
        return status(Path(a.repo), user=user)
    return change(Path(a.repo), disable=a.action == "disable", dry_run=a.dry_run, user=user)


if __name__ == "__main__":
    sys.exit(main())
