#!/usr/bin/env python
"""규격 저장소의 떼어 낸 작업 폴더(worktree)를 준비하고, 일을 마치면 그 폴더 하나만 지운다.

설계: [DD-TM-12]<!--r938986521241--> — `documents/SDD/010_SDD_deploy/130_applicator.md`
      [DD-SK-12]<!--r510474408079--> — `documents/SDD/030_SDD_skills.md` (그 폴더에서 일하는 규칙)
요구: [SR-197] · [SR-44] · [SR-45] · [SR-03] · [SR-04] · [SR-07] · [SR-199]

    python scripts/spec_worktree.py prepare --repo <원래 작업 폴더> --path <자리> [--branch <이름>] [--dry-run]
    python scripts/spec_worktree.py remove  --repo <원래 작업 폴더> --path <자리> [--dry-run]

🔴 **자리는 사람이 주거나, 사람이 정한 꼴의 기본값이다** — `<작업공간의 부모>/0.spec_worktrees/<가지 이름>`
   (작업공간 = 원래 작업 폴더의 부모 · 유도하고 절대 경로를 박지 않는다 · 2026-11-12 사용자 결정).
   원래 작업 폴더 «안» · 작업공간 «안» 의 경로 · worktree 가 아닌 이미 있는 폴더는 거부한다.
🔴 **git 밖 설정 둘을 바이트까지 같게 복사한다 · 고쳐 쓰지 않는다**([SR-03]) — 이미 있고 다르면 두고 알린다
   (그 폴더의 세션이 허락을 더해 두었을 수 있다). 밖 캐시(`documents/Tag_external.md`)는 있을 때만 복사한다 —
   없으면 알리고 실패로 끝내지 않는다(`Q-373` · 확인 걸음의 대상이 아니다).
🔴 **확인 걸음이 실패하면 0 이 아닌 종료다**([SR-45]) — 꾸러미가 꺼졌거나 검토자 설정이 없으면 그 폴더에서
   표면 검토가 소리 없이 건너뛴다.
🔴 **가지는 지우지 않는다** — 그때마다 사람에게 묻는다(작업 원칙 WP-3.11). `remove` 는 worktree 하나만 지우고,
   `--force` 를 쓰지 않는다 · 실패하면 git 이 낸 까닭을 그대로 보이고, 등록만 지워지고 폴더가 남았으면
   그 사실을 따로 알린다(`Q-407` — 다른 세션이 그 폴더를 쓰고 있을 수 있다).
🔴 **작업 원칙의 git 밖 사본 셋을 놓는다**([SR-199] · `Q-412`) — 작업공간 `CLAUDE.md` · `GEMINI.md` 는 떼어 낸 폴더의 부모에,
   원래 폴더의 `AGENTS.md` 는 떼어 낸 폴더 안에. 다르면 새로 쓰고 알린다 · 원본이 없으면 알리고 지나간다 · `remove` 는 부모 사본을 남긴다.
🔴 **원래 작업 폴더 · 사용자 설정은 바꾸지 않는다.** 원래 폴더로 넣는 들이기 단계의 fast-forward 는 작업자 AI 세션의 절차가 갖는다.
"""
from __future__ import annotations

import argparse
import datetime as dt
import re
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import repo_plugin as RP  # noqa: E402  꾸러미 켜짐 판정 — SSOT
import display_language as DL  # noqa: E402

ENGINE = Path(__file__).resolve().parent.parent
COPIED = (Path(".claude") / "settings.local.json", Path(".surface_check.json"))
SURFACE = Path(".surface_check.json")
OPTIONAL = (Path("documents") / "Tag_external.md",)   # 있을 때만 복사 — 없어도 실패가 아니다(`Q-373`)
WORKTREES_DIR = "0.spec_worktrees"                    # 기본 자리의 폴더 이름 — 2026-11-12 사용자 결정
# 작업 원칙의 git 밖 사본(`Q-412` · SR-199) — 원본과 다르면 새로 쓴다 · 원본이 없으면 알리고 지나간다
PRINCIPLES_TO_PARENT = (Path("CLAUDE.md"), Path("GEMINI.md"))   # 작업공간 → 떼어 낸 폴더의 «부모»
PRINCIPLES_INSIDE = (Path("AGENTS.md"),)                         # 원래 폴더 → 떼어 낸 폴더 «안»
NAMES = ENGINE / "skills" / "doc-coordinate" / "references" / "worker_names.md"
_NAME_ROW = re.compile(r"^\|\s*`([^`]+)`\s*\|\s*`([a-z0-9]+)`\s*\|\s*$")


def _git(repo: Path, *args: str) -> subprocess.CompletedProcess:
    return subprocess.run(["git", "-C", str(repo), *args], capture_output=True, text=True,
                          encoding="utf-8", errors="replace")


def _refuse(msg: str) -> int:
    print(DL.t("spec_worktree.refuse", msg=msg))
    return 1


def _same(a: Path, b: Path) -> bool:
    return a.resolve() == b.resolve()


def _inside(child: Path, parent: Path) -> bool:
    c, p = child.resolve(), parent.resolve()
    return c == p or p in c.parents


def worktrees(repo: Path) -> dict[Path, str]:
    """이 저장소의 worktree → 꺼낸 가지(없으면 빈 글자). 원래 작업 폴더도 든다."""
    r = _git(repo, "worktree", "list", "--porcelain")
    out: dict[Path, str] = {}
    cur: Path | None = None
    for line in r.stdout.splitlines():
        if line.startswith("worktree "):
            cur = Path(line[len("worktree "):]).resolve()
            out[cur] = ""
        elif line.startswith("branch ") and cur is not None:
            out[cur] = line[len("branch "):].removeprefix("refs/heads/")
    return out


def abbr_of(repo: Path, names: Path = NAMES) -> str:
    """저장소 약자 — 이름 꼴의 정본(`doc-coordinate` 곁 문서의 약자 표)에서 읽는다. 없으면 빈 글자."""
    try:
        text = names.read_text(encoding="utf-8")
    except OSError:
        return ""
    for line in text.splitlines():
        m = _NAME_ROW.match(line.strip())
        if m and m.group(1) == repo.resolve().name:
            return m.group(2)
    return ""


def default_branch(repo: Path, today: dt.date | None = None, names: Path = NAMES) -> str:
    """작업자 AI 세션의 짧은 이름 꼴 — `<약자>-worker-<YYYYMMDD>` · 이미 있으면 `-2` · `-3` …"""
    ab = abbr_of(repo, names)
    if not ab:
        return ""
    base = f"{ab}-worker-{(today or dt.date.today()):%Y%m%d}"
    name, n = base, 1
    while _git(repo, "rev-parse", "--verify", "--quiet", f"refs/heads/{name}").returncode == 0:
        n += 1
        name = f"{base}-{n}"
    return name


def check(path: Path, *, user: Path | None = None, engine: Path = ENGINE) -> list[str]:
    """확인 걸음 — 그 폴더에서 꾸러미가 켜지나 · 검토자 설정이 있나. 빈 목록이면 통과다."""
    user = user or RP.user_settings_path()
    bad: list[str] = []
    try:
        pid = RP.plugin_id(engine)
    except (OSError, ValueError, KeyError):
        bad.append(DL.t("spec_worktree.no_plugin_decl"))
    else:
        on, where = RP.layered(path, pid, user)
        if not on:
            bad.append(DL.t("spec_worktree.plugin_off_layer", layer=where) if where
                       else DL.t("spec_worktree.plugin_off_none"))
    cfg = RP._read_json(path / SURFACE)  # noqa: SLF001 — 같은 읽기 규칙을 쓴다
    if not cfg or not cfg.get("cmd"):
        bad.append(DL.t("spec_worktree.no_reviewer", file=SURFACE))
    return bad


def principle_copies(repo: Path, path: Path) -> list[tuple[Path, Path]]:
    """작업 원칙의 git 밖 사본 — 쓸 (원본, 자리) 목록을 돌려주고 판정을 한 줄씩 알린다.

    떼어 낸 폴더는 작업공간 밖이라 CLI 가 지침을 찾는 자리(세션을 연 폴더와 그 조상 · 저장소 루트)에
    작업 원칙이 없다(`Q-412`). 사본은 적용기가 주입한 파일의 거울이라 다르면 새로 쓴다 — 사람의 설정을
    담은 `COPIED` 와 다르다. 원본이 없으면 알리고 지나간다 — 확인 걸음의 대상이 아니다.
    🔴 준비할 때만 맞춘다 — 그 사이 작업공간 파일이 바뀌면 다음 준비 전까지는 알지 못한다.
    """
    pairs = [(repo.parent / rel, path.parent / rel) for rel in PRINCIPLES_TO_PARENT]
    pairs += [(repo / rel, path / rel) for rel in PRINCIPLES_INSIDE]
    out: list[tuple[Path, Path]] = []
    for src, dst in pairs:
        if not src.is_file():
            print(DL.t("spec_worktree.principle_no_source", principle=src.name, folder=src.parent))
        elif not dst.is_file():
            print(DL.t("spec_worktree.principle_place", principle=src.name, dst=dst))
            out.append((src, dst))
        elif dst.read_bytes() == src.read_bytes():
            print(DL.t("spec_worktree.principle_same", principle=src.name))
        else:
            print(DL.t("spec_worktree.principle_rewrite", principle=src.name, dst=dst))
            out.append((src, dst))
    return out


def default_path(repo: Path, branch: str) -> Path:
    """기본 자리 — `<작업공간의 부모>/0.spec_worktrees/<가지 이름>` (작업공간 = 원래 폴더의 부모)."""
    return repo.resolve().parent.parent / WORKTREES_DIR / branch


def prepare(repo: Path, path: Path | None = None, *, branch: str = "", dry_run: bool = False,
            user: Path | None = None, engine: Path = ENGINE, names: Path = NAMES) -> int:
    repo = repo.resolve()
    top = _git(repo, "rev-parse", "--show-toplevel")
    if top.returncode != 0 or not _same(Path(top.stdout.strip()), repo):
        return _refuse(DL.t("spec_worktree.not_toplevel", repo=repo))
    if path is None:
        branch = branch or default_branch(repo, names=names)
        if not branch:
            return _refuse(DL.t("spec_worktree.no_abbr_path"))
        path = default_path(repo, branch)
        print(DL.t("spec_worktree.default_place", path=path))
    path = path.resolve()
    if _inside(path, repo):
        return _refuse(DL.t("spec_worktree.inside_repo", path=path))
    if _inside(path, repo.parent):
        return _refuse(DL.t("spec_worktree.inside_workspace", workspace=repo.parent,
                            default=default_path(repo, DL.t("spec_worktree.branch_placeholder")), path=path))
    wts = worktrees(repo)
    for src in COPIED:
        if not (repo / src).is_file():
            return _refuse(DL.t("spec_worktree.missing_copied", file=src.as_posix()))

    exists = path in wts
    if exists:
        branch = wts[path]
        print(DL.t("spec_worktree.already_worktree", branch=branch or DL.t("spec_worktree.detached_head")))
    elif path.exists():
        return _refuse(DL.t("spec_worktree.folder_exists", path=path))
    else:
        branch = branch or default_branch(repo, names=names)
        if not branch:
            return _refuse(DL.t("spec_worktree.no_abbr_branch"))
        if _git(repo, "rev-parse", "--verify", "--quiet", f"refs/heads/{branch}").returncode == 0:
            return _refuse(DL.t("spec_worktree.branch_exists", branch=branch))
        print(DL.t("spec_worktree.creating", path=path, branch=branch))

    plans: list[tuple[Path, Path]] = []
    for rel in COPIED:
        src, dst = repo / rel, path / rel
        if dst.is_file():
            if dst.read_bytes() == src.read_bytes():
                print(DL.t("spec_worktree.copy_same", file=rel.as_posix()))
            else:
                print(DL.t("spec_worktree.copy_differs_sr03", file=rel.as_posix()))
        else:
            print(DL.t("spec_worktree.copy_bytes", file=rel.as_posix()))
            plans.append((src, dst))
    for rel in OPTIONAL:
        src, dst = repo / rel, path / rel
        if not src.is_file():
            print(DL.t("spec_worktree.optional_missing", file=rel.as_posix()))
        elif dst.is_file():
            same = dst.read_bytes() == src.read_bytes()
            print(DL.t("spec_worktree.copy_same" if same else "spec_worktree.copy_differs", file=rel.as_posix()))
        else:
            print(DL.t("spec_worktree.copy_bytes", file=rel.as_posix()))
            plans.append((src, dst))

    principles = principle_copies(repo, path)

    if dry_run:
        print(DL.t("spec_worktree.preview_wrote_nothing"))
        return 0

    if not exists:
        r = _git(repo, "worktree", "add", "-b", branch, str(path), "HEAD")
        if r.returncode != 0:
            return _refuse(DL.t("spec_worktree.add_failed", error=r.stderr.strip()))
    for src, dst in plans + principles:
        dst.parent.mkdir(parents=True, exist_ok=True)
        dst.write_bytes(src.read_bytes())

    bad = check(path, user=user, engine=engine)
    if bad:
        for b in bad:
            print(DL.t("spec_worktree.check_failed", problem=b))
        print(DL.t("spec_worktree.do_not_start"))
        return 1
    print(DL.t("spec_worktree.ready", path=path))
    return 0


def remove(repo: Path, path: Path, *, dry_run: bool = False) -> int:
    repo, path = repo.resolve(), path.resolve()
    if _same(path, repo):
        return _refuse(DL.t("spec_worktree.keep_original"))
    wts = worktrees(repo)
    if path not in wts:
        return _refuse(DL.t("spec_worktree.not_listed", path=path))
    branch = wts[path]
    print(DL.t("spec_worktree.removing", path=path, branch=branch or DL.t("spec_worktree.detached_head")))
    if dry_run:
        print(DL.t("spec_worktree.preview_removed_nothing"))
        return 0
    r = _git(repo, "worktree", "remove", str(path))
    if r.returncode != 0:
        why = r.stderr.strip() or DL.t("spec_worktree.no_reason")
        if path not in worktrees(repo) and path.exists():
            # 🔴 `Q-407` — 등록은 지워졌는데 폴더가 남았다. «미커밋» 이 까닭이 아니다(2026-11-12 실측).
            return _refuse(DL.t("spec_worktree.folder_left", why=why))
        return _refuse(DL.t("spec_worktree.remove_failed", why=why))
    print(DL.t("spec_worktree.removed"))
    return 0


def main(argv: list[str] | None = None) -> int:
    DL.bind_from_argv(argv, flags=("--repo",))  # 도움말도 표시 언어로 — 만들기 «전» 에 묶는다(DD-RM-88)
    ap = argparse.ArgumentParser(description=DL.t("spec_worktree.help.description"))
    ap.add_argument("action", choices=("prepare", "remove"))
    ap.add_argument("--repo", required=True, help=DL.t("spec_worktree.help.repo"))
    ap.add_argument("--path", help=DL.t("spec_worktree.help.path"))
    ap.add_argument("--branch", default="", help=DL.t("spec_worktree.help.branch"))
    ap.add_argument("--dry-run", action="store_true", help=DL.t("spec_worktree.help.dry_run"))
    ap.add_argument("--user-settings", help=DL.t("spec_worktree.help.user_settings"))
    a = ap.parse_args(argv)
    DL.bind(Path(a.repo))
    if a.action == "remove":
        if not a.path:
            return _refuse(DL.t("spec_worktree.remove_needs_path"))
        return remove(Path(a.repo), Path(a.path), dry_run=a.dry_run)
    user = Path(a.user_settings) if a.user_settings else None
    return prepare(Path(a.repo), Path(a.path) if a.path else None, branch=a.branch,
                   dry_run=a.dry_run, user=user)


if __name__ == "__main__":
    sys.exit(main())
