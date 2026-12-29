"""words.json must be exactly what scripts/export_words.py produces from the sources.

Run from the repo root:  python -m unittest discover -s tests -v
"""
import json
import re
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

sys.dont_write_bytecode = True  # leave no scripts/__pycache__ behind
import export_words  # noqa: E402


class WordsJsonTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.expected = export_words.render()
        cls.data = json.loads(cls.expected)

    def test_words_json_is_current(self):
        actual = export_words.read_output()
        self.assertIsNotNone(actual, "words.json is missing: run python scripts/export_words.py")
        self.assertEqual(
            actual,
            self.expected,
            "words.json is stale: run `python scripts/export_words.py` and commit the result",
        )

    def test_every_word_has_a_definition_source_that_names_it(self):
        for w in self.data["words"]:
            src = w["definition"]
            line = (ROOT / src["file"]).read_text(encoding="utf-8").splitlines()[src["line"] - 1]
            self.assertIn(w["label"], line.replace("`", ""), w["word"])

    def test_words_are_unique_kebab_case(self):
        names = [w["word"] for w in self.data["words"]]
        self.assertEqual(len(names), len(set(names)))
        for name in names:
            self.assertRegex(name, r"^[a-z0-9]+(-[a-z0-9]+)*$")

    def test_check_commands_exist_in_alife_core(self):
        """Every receipt names an alife-core subcommand that main.rs really dispatches."""
        main_rs = (ROOT / "alife-core" / "src" / "main.rs").read_text(encoding="utf-8")
        dispatched = set(re.findall(r'a == "([a-z0-9]+)"', main_rs))
        checked = [w for w in self.data["words"] if w["check"]]
        self.assertTrue(checked, "no word has a check at all")
        for w in checked:
            self.assertEqual(w["check"]["kind"], "command")
            self.assertIn(w["check"]["subcommand"], dispatched, w["word"])

    def test_determinism_anchor_is_the_golden_hash_test(self):
        anchor = self.data["determinism_anchor"]
        text = (ROOT / anchor["test"]).read_text(encoding="utf-8")
        self.assertIn("EXPECTED_STATE_HASH", text)
        self.assertIn("EXPECTED_POPULATION_HASH", text)


if __name__ == "__main__":
    unittest.main()
