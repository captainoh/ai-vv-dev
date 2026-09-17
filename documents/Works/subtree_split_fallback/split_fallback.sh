#!/usr/bin/env bash
# `git subtree split` 이 SIGSEGV 로 죽을 때 같은 결과를 plumbing 으로 짓는다.
#
#   경위·판정: subtree-absorb 함정 11
#   2026-09-17 에 triangle_game 의 hosting 에서 실제로 돌려 성공했다.
#
# 🔴 subtree split 이 하는 일과 «같다» — prefix 아래 트리를 root 로 올려 커밋을 잇는다.
# 🔴 작성자·시각·메시지를 원 커밋에서 그대로 옮긴다 — 안 옮기면 이력이 이 스크립트의 것이 된다.
# 🔴 결과를 «트리 해시» 로 검증한다 — SHA 는 달라도 트리는 같아야 한다.
#
# 쓰는 법:
#   ./split_fallback.sh <저장소> <prefix> <BASE> <FROM>
#     BASE  원격 끝 — 이어 붙일 시작점 (git rev-parse <remote>/<branch>)
#     FROM  그 BASE 에 대응하는 «품은 쪽» 커밋 = 마지막 rejoin 커밋
set -euo pipefail

if [ $# -ne 4 ]; then
    sed -n '2,15p' "$0"
    exit 2
fi

REPO=$1; PREFIX=$2; BASE=$3; FROM=$4
cd "$REPO"

parent="$BASE"
n=0
for c in $(git rev-list --reverse "$FROM"..HEAD -- "$PREFIX/"); do
    tree=$(git rev-parse "$c:$PREFIX")
    msg=$(git log -1 --format=%B "$c")
    new=$(
        GIT_AUTHOR_NAME=$(git log -1 --format=%an "$c") \
        GIT_AUTHOR_EMAIL=$(git log -1 --format=%ae "$c") \
        GIT_AUTHOR_DATE=$(git log -1 --format=%aI "$c") \
        GIT_COMMITTER_NAME=$(git log -1 --format=%cn "$c") \
        GIT_COMMITTER_EMAIL=$(git log -1 --format=%ce "$c") \
        GIT_COMMITTER_DATE=$(git log -1 --format=%cI "$c") \
        git commit-tree "$tree" -p "$parent" -m "$msg"
    )
    echo "  $(git log -1 --format=%h "$c") -> ${new:0:9}"
    parent="$new"
    n=$((n + 1))
done

echo
echo "지은 커밋 $n 개 · split 끝 = $parent"

# 🔴 검증 — 트리가 같아야 «같은 split» 이다. 다르면 보내지 않는다.
want=$(git rev-parse "HEAD:$PREFIX")
got=$(git rev-parse "$parent^{tree}")
if [ "$want" != "$got" ]; then
    echo "🔴 트리가 다르다 — 보내지 마라"
    echo "   HEAD:$PREFIX = $want"
    echo "   지은 것       = $got"
    exit 1
fi
echo "트리 대조 통과 — $want"
echo
echo "다음 둘 — 함정 11 이 정본이다"
echo "  1) git push <remote> $parent:refs/heads/<branch>"
echo "  2) rejoin 도 «손으로» 짓는다 — --rejoin 은 split 을 다시 돌려 같은 자리에서 죽는다:"
echo "       git merge -s ours --no-commit $parent"
echo "       git commit -m \"Split '<prefix>/' into commit '\$parent'\""
echo "     검증: git merge-base HEAD <remote>/<branch> 가 $parent 여야 한다"
