"""Unit tests for the writing-voice text linter. Run: python -m unittest discover -s tests"""
import contextlib
import io
import os
import sys
import tempfile
import unittest

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
sys.path.insert(0, os.path.join(ROOT, "skills", "writing-voice", "scripts"))
sys.path.insert(0, os.path.join(ROOT, "tools"))
import lint_text  # noqa: E402
import validate_plugin  # noqa: E402


def run(args):
    out = io.StringIO()
    with contextlib.redirect_stdout(out):
        code = lint_text.main(args)
    return code, out.getvalue()


class LintTextTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.dir = self.tmp.name

    def tearDown(self):
        self.tmp.cleanup()

    def write(self, name, text):
        path = os.path.join(self.dir, name)
        with open(path, "w", encoding="utf-8") as f:
            f.write(text)
        return path

    def test_flags_llm_word(self):
        path = self.write("quest.txt", "Delve into the bustling market.\n")
        code, out = run([path])
        self.assertEqual(code, 1)
        self.assertIn("[delve]", out)
        self.assertIn("quest.txt:1:", out)

    def test_clean_text_passes(self):
        path = self.write("quest.txt", "Grab the crowbar. The door's stuck again.\n")
        code, out = run([path])
        self.assertEqual(code, 0)
        self.assertIn("0 hit(s)", out)

    def test_em_dash_glued_flags_but_spanish_dialogue_passes(self):
        path = self.write("en.txt", "The market—alive with color.\n")
        code, out = run([path])
        self.assertEqual(code, 1, out)
        path = self.write("es.txt", "—Hola —dijo Ana—. Ven ya.\n—Ya voy—dijo.\n\"text\": \"—Ya voy—dijo.\"\n")
        code, out = run([path])
        self.assertEqual(code, 0, out)

    def test_word_boundaries(self):
        path = self.write("quest.txt", "The delver's map.\n")
        code, _ = run([path])
        self.assertEqual(code, 0)

    def test_allow_file_in_folder(self):
        self.write("quest.txt", "Delve deeper.\n")
        self.write(".handcrafted-allow", "# dungeon game\ndelve\n")
        code, out = run([self.dir])
        self.assertEqual(code, 0, out)

    def test_allow_flag(self):
        path = self.write("quest.txt", "Delve deeper.\n")
        allow = self.write("words.txt", "delve\n")
        code, _ = run([path, "--allow", allow])
        self.assertEqual(code, 0)

    def test_warn_exits_zero(self):
        path = self.write("quest.txt", "A rich tapestry of lore.\n")
        code, out = run([path, "--warn"])
        self.assertEqual(code, 0)
        self.assertIn("tapestry", out)

    def test_code_files_only_check_strings(self):
        path = self.write("npc.gd", '# delve into this function\nvar line = "Welcome, traveler"\n'
                                    'var other = "A testament to courage"\n')
        code, out = run([path])
        self.assertEqual(code, 1)
        self.assertNotIn("npc.gd:1:", out)
        self.assertIn("npc.gd:3:", out)

    def test_skips_build_folders(self):
        os.makedirs(os.path.join(self.dir, "Intermediate"))
        self.write(os.path.join("Intermediate", "gen.txt"), "delve\n")
        code, _ = run([self.dir])
        self.assertEqual(code, 0)

    def test_intro_text_is_not_a_term(self):
        terms = self.write("terms.md", "# Title\nIntro line with words.\n## words\nfoo\n")
        names = [t for t, _ in lint_text.load_terms(terms)]
        self.assertEqual(names, ["foo"])

    def test_spanish_phrases(self):
        path = self.write("tienda.txt", "Embárcate en una experiencia única.\nNo es solo un juego, es un mundo vivo.\n"
                                        "Coge la palanca, la puerta se atasca otra vez.\n")
        code, out = run([path])
        self.assertEqual(code, 1)
        self.assertIn("tienda.txt:1:", out)
        self.assertIn("tienda.txt:2:", out)
        self.assertNotIn("tienda.txt:3:", out)

    def test_no_args_prints_usage(self):
        code, out = run([])
        self.assertEqual(code, 2)
        self.assertIn("Usage", out)


class ValidatePluginTest(unittest.TestCase):
    def test_repo_is_valid(self):
        self.assertEqual(validate_plugin.validate(ROOT), [])


if __name__ == "__main__":
    unittest.main()
