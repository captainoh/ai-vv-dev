#!/usr/bin/env python
"""공개본 내보내기 — 작업 저장소의 사본을 떠서 정리하고 공개용 원격에 올린다.

설계: documents/SDD/010_SDD_deploy.md — [DD-TM-07]<!--r284570143940--> 내보내기 · [DD-TM-08]<!--r461320478885--> 공개 전 검토
경위: documents/Implementation/deploy/public_export/feature_plan.md

🔴 작업 저장소는 건드리지 않는다(SR-147) — 사본을 떠서 그 사본만 고친다.
🔴 정리 규칙의 값(주소 · 경로)은 장치 설정에만 둔다 — 값 자체가 개인 정보다.

지금 하는 것: [SDD_deploy §14.1]<!--r505962367531--> 의 1 ~ 3 — 사본 · 정리 · 대응표.
관문 · 이어짐 · 보내기(4 · 6 · 7)와 공개 전 검토(5)는 다음 Phase 가 채운다.

사용
  python scripts/export_public.py --out <저장소 밖 빈 폴더>
  python scripts/export_public.py --out <폴더> --repo <작업 저장소> --config <local.config.yaml>
"""
from __future__ import annotations

import argparse
import re
import subprocess
import sys
from dataclasses import dataclass, field
from pathlib import Path, PurePosixPath

sys.path.insert(0, str(Path(__file__).resolve().parent))
from doc_scope import SECRET_DIR, read_policy  # noqa: E402

HERE = Path(__file__).resolve().parent
DOCS = "documents"                 # 문서 루트 — 비밀 등급 폴더는 그 아래 `secret/<등급>/` 이다
COPY_DIR = "copy"                  # 출력 폴더 안의 사본 자리
WORK_DIR = "work"                  # 출력 폴더 안의 규칙 파일 자리 — 저장소에 들지 않는다
COMMIT_MAP = "commit_map.tsv"      # 대응표 — 열 둘(옛 SHA · 새 SHA)
REF = "main"                       # 내보내는 ref 는 하나다([SDD_deploy §14.1]<!--r505962367531--> 의 1)
ZERO = "0" * 40                    # 정리 도구가 «지운 커밋» 에 적는 값


@dataclass
class Rules:
    """정리 규칙 — 장치 설정 `public_export:` 구역에서 온다([SDD_deploy §14.2]<!--r142470163266-->)."""
    noreply: str                                    # 작성자 · 커미터 주소가 될 GitHub noreply
    emails: list[str] = field(default_factory=list)  # 실제 주소 — 메일 대응의 대상
    replace: list[tuple[str, str]] = field(default_factory=list)  # (정규식, 바꿀 글) — 대소문자 무시
    name: str | None = None                         # 작성자 · 커미터 이름 — 주면 하나로 모은다


@dataclass
class Export:
    """한 번 내보낸 결과."""
    copy: Path                                      # 정리한 사본(작업 트리 있음)
    commit_map: Path                                # 대응표 파일
    excluded: list[str] = field(default_factory=list)  # 이력에서 뺀 경로(지난 경로 포함)


def _write(path: Path, text: str) -> None:
    """LF 그대로 쓴다 — `write_text` 는 Windows 에서 CRLF 로 바꾼다(tests/test_eol_write.py)."""
    path.write_bytes(text.encode("utf-8"))


def _git(*args: str, cwd: Path) -> str:
    return subprocess.run(["git", "-c", "core.quotepath=false", *args], cwd=str(cwd), check=True,
                          capture_output=True, text=True, encoding="utf-8").stdout


def load_rules(config: Path) -> Rules:
    """장치 설정(`local.config.yaml` · git 밖)의 `public_export:` 구역을 읽는다.

    replace 는 `[정규식, 바꿀 글]` 쌍의 목록이다 — 대소문자 무시 · 구분자는 `[\\\\/]+` 로 쓴다.
    """
    import yaml
    data = yaml.safe_load(config.read_text(encoding="utf-8")) or {}
    sec = data.get("public_export") or {}
    if not sec.get("noreply"):
        raise SystemExit(f"[export_public] {config} 에 public_export.noreply 가 없다")
    return Rules(noreply=sec["noreply"], emails=list(sec.get("emails") or []),
                 replace=[(str(a), str(b)) for a, b in (sec.get("replace") or [])],
                 name=sec.get("name") or None)


# ── 뺄 경로 — «안 냄» 등급과 그 파일들의 지난 경로 ([SDD_deploy §14.2]<!--r142470163266-->) ──────────
def _grade_of(path: str) -> str | None:
    """`documents/secret/<등급>/…` 이면 등급, 아니면 None — 정책 문서(`secret/` 바로 아래 파일)는 None."""
    parts = PurePosixPath(path).parts
    if len(parts) >= 4 and parts[0] == DOCS and parts[1] == SECRET_DIR:
        return parts[2]
    return None


def excluded_paths(copy: Path) -> list[str]:
    """이력 전체에서 뺄 경로 — «안 냄» 등급 폴더 · 그 아래 파일 · 그 파일들이 거쳐 온 경로.

    🔴 정책은 «사본 끝» 의 것을 읽는다 — 공개본이 그 판으로 나간다.
    🔴 표에 없는 등급은 «안 냄» 이다 — 틀리면 덜 퍼지는 쪽(DD-DS-31).
    🔴 끝에서 지운 파일도 센다 — 이력 «전체» 의 경로를 훑으므로 옛 커밋에만 있는 비밀 문서도 빠진다.
    """
    policy = read_policy(copy / DOCS)
    names = _git("log", REF, "--name-only", "--format=", cwd=copy).split("\n")
    hidden = sorted({n for n in names if n and (g := _grade_of(n)) is not None
                     and not (policy.get(g) and policy[g].export)})
    out = {f"{DOCS}/{SECRET_DIR}/{_grade_of(n)}/" for n in hidden}
    for n in hidden:
        # 등급 폴더로 옮기기 «전» 의 판은 옛 커밋에 옛 경로로 남는다 — 그 경로까지 뺀다.
        out |= {p for p in _git("log", REF, "--follow", "--name-only", "--format=", "--", n,
                                cwd=copy).split("\n") if p}
    return sorted(out)


# ── 정리 도구에 줄 파일 셋 ───────────────────────────────────────────────────
def _mailmap(rules: Rules) -> str:
    """실제 주소 → noreply. 대소문자가 섞인 주소는 소문자 꼴도 함께 적는다.

    🔴 이름도 모은다 — 주소만 바꾸면 이름 칸의 개인 이름(장치 사용자명 등)이 남는다
       (2026-10-27 연습 정리: 이름 넷 중 셋이 장치 사용자명 · 메일 앞머리였다).
    """
    proper = f"{rules.name} <{rules.noreply}>" if rules.name else f"<{rules.noreply}>"
    lines = []
    for mail in rules.emails:
        for m in dict.fromkeys((mail, mail.lower())):
            lines.append(f"{proper} <{m}>")
    return "\n".join(lines) + "\n"


def _expressions(rules: Rules) -> str:
    """문자열 치환 — 파일 내용과 커밋 메시지에 같은 규칙을 건다.

    🔴 주소도 치환한다 — 관문은 «규칙의 값 전부» 를 이력 전수에서 찾으므로, 문서 본문의 주소도 남으면 멈춘다.
    🔴 대소문자 무시 — 2026-10-24 사전 실험에서 소문자 드라이브(`c:/…`)를 놓쳤다.
    """
    lines = [f"regex:(?i){re.escape(m)}==>{rules.noreply}" for m in rules.emails]
    lines += [f"regex:(?i){pattern}==>{repl}" for pattern, repl in rules.replace]
    return "\n".join(lines) + "\n"


def _write_commit_map(copy: Path, dest: Path) -> None:
    """정리 도구가 남긴 `.git/filter-repo/commit-map` → 대응표(옛 SHA 순 · 탭 둘)."""
    src = copy / ".git" / "filter-repo" / "commit-map"
    rows = []
    for line in src.read_text(encoding="utf-8").splitlines()[1:]:   # 첫 줄은 머리(old new)
        old, new = line.split()
        if new != ZERO:
            rows.append((old, new))
    _write(dest, "".join(f"{o}\t{n}\n" for o, n in sorted(rows)))


def export_copy(repo: Path, out: Path, rules: Rules) -> Export:
    """[SDD_deploy §14.1]<!--r505962367531--> 의 1 ~ 3 — 사본을 뜨고 정리하고 대응표를 짓는다."""
    copy, work = out / COPY_DIR, out / WORK_DIR
    work.mkdir(parents=True, exist_ok=True)
    # 1) 사본 — 커밋된 main 만 온다. 태그 · 다른 가지는 내보내지 않는다.
    subprocess.run(["git", "clone", "--no-local", "--quiet", "--single-branch", "--no-tags",
                    "--branch", REF, str(repo), str(copy)], check=True, capture_output=True)
    # 2) 정리 — 한 번 돈다. 빈 커밋 · 어긋난 합류 커밋을 지우지 않는다(SR-135).
    excluded = excluded_paths(copy)
    _write(work / "mailmap", _mailmap(rules))
    _write(work / "expressions", _expressions(rules))
    cmd = [sys.executable, "-m", "git_filter_repo", "--quiet",
           "--mailmap", str(work / "mailmap"),
           "--replace-text", str(work / "expressions"),
           "--replace-message", str(work / "expressions"),
           "--prune-empty", "never", "--prune-degenerate", "never"]
    if excluded:            # 🔴 빈 목록으로 --invert-paths 를 주지 않는다 — 뺄 것이 없다는 뜻이 흐려진다
        _write(work / "paths", "\n".join(excluded) + "\n")
        cmd += ["--invert-paths", "--paths-from-file", str(work / "paths")]
    subprocess.run(cmd, cwd=str(copy), check=True, capture_output=True, stdin=subprocess.DEVNULL)
    # 3) 대응표
    commit_map = out / COMMIT_MAP
    _write_commit_map(copy, commit_map)
    return Export(copy=copy, commit_map=commit_map, excluded=excluded)


def main() -> int:
    ap = argparse.ArgumentParser(description="공개본 내보내기 — 사본 · 정리 · 대응표")
    ap.add_argument("--repo", type=Path, default=HERE.parent, help="작업 저장소(기본: 이 도구의 저장소)")
    ap.add_argument("--out", type=Path, required=True, help="저장소 밖의 빈 폴더")
    ap.add_argument("--config", type=Path, default=None, help="장치 설정(기본: <repo>/local.config.yaml)")
    a = ap.parse_args()
    repo = a.repo.resolve()
    out = a.out.resolve()
    if out == repo or repo in out.parents:
        raise SystemExit("[export_public] --out 은 저장소 «밖» 이어야 한다 — 사본이 작업 트리에 섞인다")
    if out.exists() and any(out.iterdir()):
        raise SystemExit(f"[export_public] {out} 가 비어 있지 않다 — 빈 폴더를 준다")
    dirty = _git("status", "--porcelain", cwd=repo)
    if dirty.strip():
        print("[export_public] 작업 트리의 미커밋 변경은 사본에 담기지 않는다 — 커밋된 main 만 나간다")
    rules = load_rules(a.config or repo / "local.config.yaml")
    r = export_copy(repo, out, rules)
    n = _git("rev-list", "--count", REF, cwd=r.copy).strip()
    print(f"[export_public] 사본 {r.copy} · 커밋 {n} · 뺀 경로 {len(r.excluded)} · 대응표 {r.commit_map}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
