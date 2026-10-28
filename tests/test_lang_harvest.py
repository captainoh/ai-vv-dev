# -*- coding: utf-8 -*-
"""심볼은 «그 파일의 언어» 규칙으로만 거둔다 (Phase 100 · 2026-09-01).

🔴 이 시험이 지키는 것 셋.

  언어별로 갈린다 — 종전에는 모든 언어의 정규식을 «모든 파일에» 적용했다.
                    지금 두 언어는 서로 배타적이라 결과가 같지만(실측 차이 0),
                    언어가 늘면 서로의 문법을 잡기 시작한다.

  모르는 확장자는 건너뛴다 — 거두는 것이 없으면 그 파일은 안 읽는다.
                             그 사실은 `check_lang_coverage` 가 잰다.

  🔴 «수» 를 박지 않는다 — 코드가 늘 때마다 낡는다([WP-21]).
                            「전후가 같다」와 「언어가 갈린다」를 잰다.
"""

from __future__ import annotations

import tempfile
import unittest
from pathlib import Path

import helpers  # noqa: F401 — `scripts/` 를 sys.path 에 넣는다

import check_docs as C


class TestHarvestIsPerLanguage(unittest.TestCase):
    def _repo(self, d, files):
        root = Path(d)
        (root / "documents").mkdir(parents=True, exist_ok=True)
        (root / "scripts").mkdir(parents=True, exist_ok=True)
        for name, body in files.items():
            (root / "scripts" / name).write_bytes(body.encode("utf-8"))
        return root

    def test_python_rules_apply_to_python(self):
        with tempfile.TemporaryDirectory() as d:
            root = self._repo(d, {"a.py": "def alpha():" + chr(10) + "beta = 1" + chr(10)})
            got = C._declared_symbols(root)
        self.assertIn("alpha", got)
        self.assertIn("beta", got)

    def test_other_language_rules_do_not_leak(self):
        """🔴 이 변경의 요지 — ps1 파일에 파이썬 문법이 있어도 파이썬 규칙은 안 쓴다."""
        with tempfile.TemporaryDirectory() as d:
            root = self._repo(d, {"a.ps1": "def gamma():" + chr(10) + "$delta = 1" + chr(10)})
            got = C._declared_symbols(root)
        self.assertNotIn("gamma", got)      # 파이썬 `def` 는 ps1 에서 안 잡힌다
        self.assertIn("delta", got)         # powershell `$x =` 는 잡힌다

    def test_unknown_extension_is_skipped(self):
        with tempfile.TemporaryDirectory() as d:
            root = self._repo(d, {"a.rb": "def epsilon" + chr(10)})
            self.assertEqual(C._declared_symbols(root), set())


class TestRegisteredLanguages(unittest.TestCase):
    """dart · sql · js · html 을 더했다 (Phase 185 · 2026-09-01 · `Q-182`).

    🔴 «좁게» 시작한다 — 넓히면 죽은 이름이 「있다」로 통과해 **놓침** 이 는다.
    """

    def _h(self, ext):
        return C.HARVEST_BY_EXT[ext]

    def test_dart(self):
        got = self._h(".dart")("class Foo {" + chr(10) + "final bar = 1;" + chr(10) + "void baz() {")
        self.assertEqual(got, {"Foo", "bar", "baz"})

    def test_sql_is_case_insensitive(self):
        """SQL 은 대소문자를 안 가린다 — `CREATE` 와 `create` 가 같다."""
        got = self._h(".sql")("CREATE TABLE users (" + chr(10) + "create or replace function fn_x()")
        self.assertEqual(got, {"users", "fn_x"})

    def test_javascript(self):
        got = self._h(".js")("export function alpha() {" + chr(10)
                             + "const beta = 1;" + chr(10) + "class Gamma {")
        self.assertEqual(got, {"alpha", "beta", "Gamma"})

    def test_typescript_declarations(self):
        """형을 붙인 선언 · `declare` · `interface` · `type` · `enum` 도 선언이다 (2026-10-28 · Q-320).

        🔴 종전에는 `const 이름 =` 만 읽어 `cloudflare_proj` 의 `declare const EMAIL_LOGIN: boolean;`
           (`.d.ts`)이 «없는 심볼» 로 울었고, 그 저장소는 맞는 이름의 백틱을 벗겨 피했다.
        """
        lines = ("export const LIMIT: number = 3;",
                 "declare const EMAIL_LOGIN: boolean;",
                 "let handler: (e: Event) => void = noop;",
                 "export interface Opinion {",
                 "export type Status<T> = 'open' | T;",
                 "export const enum Kind { A }",
                 "export default async function boot() {",
                 "export abstract class Store {")
        got = self._h(".ts")(chr(10).join(lines))
        self.assertEqual(got, {"LIMIT", "EMAIL_LOGIN", "handler", "Opinion", "Status",
                               "Kind", "boot", "Store"})

    def test_typescript_does_not_harvest_mentions(self):
        """대조군 — 넓힌 것은 «선언 문법» 뿐이다. 비교식 · 주석 · 호출은 안 거둔다."""
        lines = ("if (count == limit) {",
                 "// const GHOST: number = 1;",
                 "consume(FLAG);",
                 "  return typeOf(value);")
        self.assertEqual(self._h(".ts")(chr(10).join(lines)), set())

    def test_html_reads_script_blocks(self):
        """🔴 `html` 은 선언이 없다 — `<script>` 를 뽑아 js 규칙으로 읽는다."""
        got = self._h(".html")("<div id=x></div><script>function applyI18n(){}" + chr(10)
                               + "const T = 1;</script>")
        self.assertEqual(got, {"applyI18n", "T"})

    def test_html_ignores_markup(self):
        """속성·태그는 심볼이 아니다 — 스크립트 «밖» 은 안 본다."""
        self.assertEqual(self._h(".html")('<div id="alpha" class="beta">gamma</div>'), set())

    def test_html_borrows_js_rules(self):
        """🔴 패턴을 두 벌 두지 않는다 — 한쪽이 낡는다."""
        src = Path(C.__file__).read_text(encoding="utf-8")
        body = src[src.index("def _html_harvest"):]
        body = body[:body.index(chr(10) + chr(10) + chr(10))]
        self.assertIn('HARVEST_BY_EXT.get(".js")', body)


class TestStructure(unittest.TestCase):
    """🔴 «평평하게 모은» 목록이 남아 있으면 되돌아간 것이다."""

    def test_flat_pattern_list_is_gone(self):
        src = Path(C.__file__).read_text(encoding="utf-8")
        self.assertNotIn("LANG_DECL", src)
        self.assertIn("HARVEST_BY_EXT", src)

    def test_every_known_ext_has_a_harvester(self):
        for e in C.LANG_EXTS:
            self.assertIn(e, C.HARVEST_BY_EXT, e)


if __name__ == "__main__":
    unittest.main()
