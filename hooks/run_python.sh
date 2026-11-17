#!/bin/sh
# hook 실행기 — 그 장치에서 python 을 골라 hook 스크립트를 넘긴다.
#
# 설계: [DD-RM-85]<!--r679743071955--> · 요구 [SR-218]<!--r449119878828--> · 대기열 Q-325.
# 부르는 꼴: sh "${CLAUDE_PLUGIN_ROOT}/hooks/run_python.sh" <스크립트.py> [인자…]
#
# 규범(설계가 정본이다 — 여기 옮겨 적은 것은 읽는 사람을 위한 요지다)
#   - 차례는 python 먼저, 그다음 python3 — 이미 돌던 장치는 같은 python 으로 돈다.
#   - 이름이 «있다» 가 아니라 «돈다» 로 고른다 — 판 하한 3.9 확인을 표준 입력 없이 한 번 돌린다.
#     표준 입력은 hook 의 payload 다 — 확인이 먹으면 hook 이 빈 입력을 받는다.
#   - 고른 이름은 임시 폴더에 PATH 와 함께 남기고, PATH 가 같고 그 이름이 아직 있으면 다시 고르지 않는다.
#     판 확인은 python 을 한 번 더 띄운다 — hook 마다 하면 도구 호출마다 늘어난다(2026-11-17 이 PC 실측).
#   - 남긴 것은 이름(python · python3)만 믿는다 — 다른 값이면 버리고 다시 고른다(공유 임시 폴더에 남이 둔 값).
#   - 하나도 못 찾으면 한 줄을 내고 exit 0 — exit 2 는 도구를 막거나 턴을 붙잡는다.
#
# 🔴 POSIX sh 만 쓴다 — macOS 의 /bin/sh · Linux 의 sh -c · Windows 의 Git Bash 가 함께 읽는다.
#    밖 명령(cat · which 등)을 부르지 않는다 — 셸 내장(command · exec · echo · printf · read)만.

cache="${TMPDIR:-/tmp}/aas_hook_python.cache"

if [ -r "$cache" ]; then
  { IFS= read -r saved_path; IFS= read -r saved_name; } < "$cache"
  if [ "$saved_path" = "$PATH" ]; then
    case "$saved_name" in
      python|python3)
        if command -v "$saved_name" >/dev/null 2>&1; then
          exec "$saved_name" "$@"
        fi
        ;;
    esac
  fi
fi

tried=""
for name in python python3; do
  if ! command -v "$name" >/dev/null 2>&1; then
    tried="$tried $name(없음)"
    continue
  fi
  if "$name" -c 'import sys; sys.exit(0 if sys.version_info >= (3, 9) else 1)' </dev/null >/dev/null 2>&1; then
    printf '%s\n%s\n' "$PATH" "$name" > "$cache" 2>/dev/null
    exec "$name" "$@"
  fi
  tried="$tried $name(돌지 않거나 3.9 미만)"
done

echo "[hook] python 을 찾지 못했다 — 이 hook 은 돌지 않았다 ·$tried" >&2
exit 0
