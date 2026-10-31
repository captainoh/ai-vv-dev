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


class TestDartTsPsWidened(unittest.TestCase):
    """Dart 선언 꼴과 Dart · TypeScript · PowerShell 의 «읽는 자리» (2026-10-30 · Phase 265).

    🔴 종전 dart 규칙은 `void|Future<…>|int|double|bool|String` 으로 시작하는 메서드만 읽어
       triangle_game 사본의 `R4` 409 중 358 이 소스에 글자로 있는 이름이었다.
    🔴 넓힌 것은 «선언 문법» 과 «읽는 자리» 뿐이다 — 호출 · 주석의 언급은 여전히 안 거둔다.
    """

    def _h(self, ext):
        return C.HARVEST_BY_EXT[ext]

    def test_dart_declarations(self):
        lines = ("  static double _minimax2({",
                 "  bool _isDialogShowing = false;",
                 "  NativeAd? _nativeAd;",
                 "  final List<StartupStep> _startupQueue = [];",
                 "  late final Foo _later;",
                 "  Widget _buildUndoMenu(BuildContext context) {",
                 "  @override Future<void> _load() async {",
                 "  bool get isDone => true;",
                 "  set level(int v) {}",
                 "  factory Cfg.fromJson(Map m) {",
                 "mixin Helper on Base {",
                 "enum Kind { a, b }",
                 "extension StrX on String {",
                 "typedef Cb = void Function(int);",
                 "({int diff, double v}) _serializeQuiz(int gi) {")
        got = self._h(".dart")(chr(10).join(lines))
        self.assertEqual(got, {"_minimax2", "_isDialogShowing", "_nativeAd", "_startupQueue", "_later",
                               "_buildUndoMenu", "_load", "isDone", "level", "fromJson", "Helper",
                               "Kind", "StrX", "Cb", "_serializeQuiz"})

    def test_dart_named_constructor_of_own_class(self):
        """그 파일이 선언한 클래스의 이름 붙은 생성자만 — 남의 클래스를 부르는 줄은 호출이다."""
        lines = ("class EntityMatch {",
                 "  EntityMatch.defaultEntityMatch4()",
                 "      : a = 1;",
                 "  void go() {",
                 "    Navigator.pop(context);")
        got = self._h(".dart")(chr(10).join(lines))
        self.assertIn("defaultEntityMatch4", got)
        self.assertNotIn("pop", got)

    def test_dart_does_not_harvest_calls_and_mentions(self):
        """대조군 — 예약어 뒤 · 호출 · 주석은 선언이 아니다."""
        lines = ("  return _ghost;",
                 "  await _ghostCall();",
                 "  _callOnly(context);",
                 "  const SizedBox(height: 8),",
                 "  // static double _commented() {",
                 "  /// bool.fromEnvironment('COMMENTED_ENV')",
                 "  setState(() {",
                 "  super.initState();",
                 "  child: Text('x'),")
        self.assertEqual(self._h(".dart")(chr(10).join(lines)), set())

    def test_dart_reads(self):
        """읽는 자리 — 인자가 다음 줄로 넘어가도 거둔다."""
        lines = ("const _ks = String.fromEnvironment('AISIM_MP_KS', defaultValue: '2,4');",
                 "  static const String _url = String.fromEnvironment(",
                 "      'CF_DB_URL', defaultValue: '');",
                 "  final home = Platform.environment['HOME_DIR'];")
        got = self._h(".dart")(chr(10).join(lines))
        self.assertTrue({"AISIM_MP_KS", "CF_DB_URL", "HOME_DIR"} <= got, got)

    def test_dart_config_key_constant(self):
        """설정 키 문자열 상수 — 값이 그 키의 이름이다. 전대문자 꼴의 값만 거둔다."""
        got = self._h(".dart")("  static const String keyDemoActive = 'DEMO_ACTIVE';" + chr(10)
                               + "  static const String label = 'Hello world';")
        self.assertIn("DEMO_ACTIVE", got)
        self.assertNotIn("Hello world", got)

    def test_typescript_reads(self):
        lines = ("const aud = [Deno.env.get('CF_A'), Deno.env.get(\"CF_B\")];",
                 "const k = process.env.NODE_KEY;",
                 "const j = process.env['JOB_ID'];",
                 "// Deno.env.get('IN_COMMENT')")
        got = self._h(".ts")(chr(10).join(lines))
        self.assertTrue({"CF_A", "CF_B", "NODE_KEY", "JOB_ID"} <= got, got)
        self.assertNotIn("IN_COMMENT", got)

    def test_powershell_reads(self):
        lines = ("$key = $env:MACOS_SIGN_IDENTITY",
                 "$v = [Environment]::GetEnvironmentVariable('APP_TOKEN')",
                 "# $env:IN_COMMENT 을 읽는다")
        got = self._h(".ps1")(chr(10).join(lines))
        self.assertTrue({"MACOS_SIGN_IDENTITY", "APP_TOKEN"} <= got, got)
        self.assertNotIn("IN_COMMENT", got)

    def test_sql_schema_qualified_name(self):
        """스키마를 붙인 이름은 스키마를 건너 이름을 거둔다."""
        got = self._h(".sql")("CREATE OR REPLACE FUNCTION public.get_my_peer_ids()")
        self.assertEqual(got, {"get_my_peer_ids"})


class TestKotlin(unittest.TestCase):
    """Kotlin(`.kt` · `.kts`)을 아는 언어로 넣었다 (2026-10-31 · doc_checker Phase 266 · 대기열 Q-345 A3).

    🔴 넣지 않으면 `android/` 를 소스 폴더에 넣는 순간 `R5`(아는 언어 없음)가 울어 검사 범위를 못 넓힌다.
    🔴 Gradle(Groovy `.gradle`)은 넣지 않는다(판정 (나)) — 앱의 빌드 설정은 `.kts` 라 이 규칙이 받는다.
    """

    def _h(self, ext=".kt"):
        return C.HARVEST_BY_EXT[ext]

    def test_kotlin_declarations(self):
        lines = ("class MainActivity : FlutterActivity() {",
                 "data class Ad(val id: String)",
                 "object Keys {",
                 "sealed interface Factory {",
                 "private const val _TAG = \"x\"",
                 "    override fun configureFlutterEngine(engine: FlutterEngine) {",
                 "    private suspend fun _bind() {",
                 "    fun <T> List<T>.second(): T = this[1]",
                 "    lateinit var nativeAd: NativeAd",
                 "typealias Cb = (Int) -> Unit",
                 "    @JvmStatic fun create(): Keys {",
                 "enum class Kind { A, B }")
        got = self._h()(chr(10).join(lines))
        self.assertEqual(got, {"MainActivity", "Ad", "Keys", "Factory", "_TAG", "configureFlutterEngine",
                               "_bind", "second", "nativeAd", "Cb", "create", "Kind"})

    def test_kotlin_script_reads(self):
        """빌드 설정(`build.gradle.kts`)의 읽는 자리 — triangle_game 의 `R4` 넷이 이것이었다."""
        lines = ('        manifestPlaceholders["admobAppId"] = System.getenv("ADMOB_APP_ID_ANDROID") ?: ""',
                 '        buildConfigField("String", "SDK", "\\"${System.getenv("APPLOVIN_SDK_KEY")}\\"")')
        got = self._h(".kts")(chr(10).join(lines))
        self.assertTrue({"ADMOB_APP_ID_ANDROID", "APPLOVIN_SDK_KEY"} <= got, got)

    def test_kotlin_does_not_harvest_calls_and_mentions(self):
        """대조군 — 호출 · 주석 · 이름 없는 동반 객체는 선언이 아니다."""
        lines = ("    return _ghost",
                 "    _callOnly(context)",
                 "    super.onCreate(savedInstanceState)",
                 "    // fun _commented() {",
                 "    // System.getenv(\"COMMENTED_ENV\")",
                 "    companion object {",
                 "    if (x) foo()")
        self.assertEqual(self._h()(chr(10).join(lines)), set())

    def test_kotlin_comments_are_split_for_d52(self):
        """`D52` 가 «붙일 자리» 를 고르려면 주석 가르기가 있어야 한다 — 칸이 비면 그 언어에서 조용하다."""
        self.assertIsNotNone(C.NOTES_BY_EXT.get(".kt"))
        self.assertIsNotNone(C.NOTES_BY_EXT.get(".kts"))

    def test_groovy_gradle_is_not_a_known_language(self):
        self.assertNotIn(".gradle", C.LANG_EXTS)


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
