import unittest
import ast
from pathlib import Path


class StarterIntegrityTest(unittest.TestCase):
    def test_main_syntax_and_exports(self):
        src = Path(__file__).with_name("main.py").read_text(encoding="utf-8")
        tree = ast.parse(src)
        fns = {n.name for n in ast.walk(tree) if isinstance(n, ast.FunctionDef)}
        self.assertIn("build_converse_payload", fns)
        self.assertIn("health", fns)
        self.assertIn("chat", fns)
        self.assertIn("cachePoint", src)
        self.assertIn("guardrailConfig", src)


if __name__ == "__main__":
    unittest.main()
