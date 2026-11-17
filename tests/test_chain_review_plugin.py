"""검토 화면(Chain Review) 플러그인의 엔진 시험을 회귀 한 입구에 들인다 — 설계 030 §5.5.12 (DD-SK-13).

엔진 시험은 `node --test` 로 빌드 없이 돈다(npm 꾸러미가 필요 없다).
`check_all` 13단계는 pytest 만 부르므로 이 고리가 그것을 부르고 결과를 맞댄다.
🔴 Node 가 없거나 22.18 보다 낮으면 까닭을 적고 건너뛴다 — 회귀를 깨지 않는다.
🔴 «사슬 문서» 의 거르기 값은 문서 검사기의 `CHAIN_TYPES` 와 같아야 한다 — 두 언어라 두 벌을 여기서 맞댄다.
"""
import re
import shutil
import subprocess
import sys
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO / "scripts"))
import check_docs  # noqa: E402

PLUGIN = REPO / "obsidian" / "chain-review"
ENGINE_TEST = PLUGIN / "test" / "engine.test.ts"
COLLECT_TS = PLUGIN / "src" / "engine" / "collect.ts"
NODE_MIN = (22, 18)


def node_version():
    node = shutil.which("node")
    if not node:
        return None
    try:
        out = subprocess.run([node, "--version"], capture_output=True, text=True, timeout=30).stdout
    except (OSError, subprocess.SubprocessError):
        return None
    m = re.match(r"v(\d+)\.(\d+)", out.strip())
    return (int(m.group(1)), int(m.group(2))) if m else None


NODE = node_version()
HAS_NODE = NODE is not None and NODE >= NODE_MIN
HAS_GIT = shutil.which("git") is not None


class ChainTypesMatch(unittest.TestCase):
    def test_engine_chain_types_equal_check_docs(self):
        text = COLLECT_TS.read_text(encoding="utf-8")
        m = re.search(r"export const CHAIN_TYPES[^=]*=\s*new Set\(\[([^\]]*)\]\)", text)
        self.assertIsNotNone(m, "collect.ts 에서 CHAIN_TYPES 를 못 찾았다")
        engine = set(re.findall(r'"([^"]+)"', m.group(1)))
        self.assertEqual(engine, set(check_docs.CHAIN_TYPES))


@unittest.skipUnless(HAS_NODE, f"Node {NODE_MIN[0]}.{NODE_MIN[1]} 이상이 없다(있는 것: {NODE}) — 엔진 시험을 건너뛴다")
@unittest.skipUnless(HAS_GIT, "git 이 없다 — 엔진 시험은 진짜 git 저장소를 심는다")
class EngineTests(unittest.TestCase):
    def test_node_engine_tests_pass(self):
        proc = subprocess.run(
            ["node", "--test", str(ENGINE_TEST.relative_to(REPO))],
            cwd=REPO,
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
            timeout=600,
        )
        tail = "\n".join((proc.stdout + proc.stderr).splitlines()[-40:])
        self.assertEqual(proc.returncode, 0, tail)
        self.assertRegex(proc.stdout, r"# fail 0")
        passed = re.search(r"# pass (\d+)", proc.stdout)
        self.assertTrue(passed and int(passed.group(1)) > 0, tail)


if __name__ == "__main__":
    unittest.main()
