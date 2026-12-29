"""Tests for src/phono/probe_ids.py. All data here is made up.   python -m unittest tests.test_probe_ids -v"""
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parent.parent / "src" / "phono" / "probe_ids.py"
GOOD = {"forms.csv": "ID,Form,Loan\n1,alpha,\n2,beta,\n", "languages.csv": "ID,Name\n26,Testish\n", "parameters.csv": "ID,Name\n1-100,stone\n"}


class ProbeIdsTest(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.folder = Path(folder.name) / "ids"
        self.folder.mkdir()
        self.elsewhere = Path(folder.name) / "elsewhere"
        self.elsewhere.mkdir()

    def write(self, **changes):
        """Write the three files; pass forms=..., languages=... or parameters=... to replace one."""
        for name, text in GOOD.items():
            (self.folder / name).write_bytes(changes.get(name[:-4], text).encode("utf-8"))

    def run_probe(self, *arguments):
        # always run from an unrelated folder, so that nothing depends on the working folder
        return subprocess.run([sys.executable, str(SCRIPT), *(arguments or (str(self.folder),))], capture_output=True, cwd=self.elsewhere)

    def ok(self):
        result = self.run_probe()
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(result.stderr, b"")
        return json.loads(result.stdout)["files"]

    def fails(self, *expected):
        result = self.run_probe()
        self.assertEqual(result.returncode, 1)
        self.assertEqual(result.stdout, b"", "no partial JSON")
        self.assertNotIn(b"Traceback", result.stderr)
        for text in expected:
            self.assertIn(text, result.stderr.decode("utf-8"))

    def test_three_files_without_borrowings(self):
        self.write()
        self.assertFalse((self.folder / "borrowings.csv").exists())
        files = self.ok()
        self.assertEqual(sorted(files), ["forms.csv", "languages.csv", "parameters.csv"])
        self.assertEqual(files["forms.csv"], {"headers": ["ID", "Form", "Loan"], "rows": 2, "nonempty": [{"column": "ID", "count": 2}, {"column": "Form", "count": 2}, {"column": "Loan", "count": 0}]})

    def test_other_files_are_ignored(self):
        self.write()
        before = self.run_probe().stdout
        (self.folder / "borrowings.csv").write_text("ID,ID\n1\n", encoding="utf-8")
        self.assertEqual(self.run_probe().stdout, before)

    def test_quoted_multiline_field(self):
        self.write(languages='ID,Name\n26,"line one\nline, two"\n27,0\n28, \n29,""\n')
        table = self.ok()["languages.csv"]
        self.assertEqual((table["rows"], [c["count"] for c in table["nonempty"]]), (4, [4, 3]))

    def test_reordered_headers(self):
        self.write(parameters="Name,Zeta,ID\nstone,,1-100\n")
        table = self.ok()["parameters.csv"]
        self.assertEqual(table["headers"], ["Name", "Zeta", "ID"])
        self.assertEqual([c["column"] for c in table["nonempty"]], ["Name", "Zeta", "ID"])

    def test_each_missing_file(self):
        for name in GOOD:
            with self.subTest(name=name):
                self.write()
                (self.folder / name).unlink()
                self.fails(name, "cannot read file")

    def test_invalid_final_file_prints_no_json(self):
        for text, expected in (("ID,Name\n1\n", "expected 2"), ("ID,ID\n1,2\n", "duplicate header"), ('ID,Name\n1,"open\n', "malformed CSV"), ("", "no header row")):
            with self.subTest(expected=expected):
                self.write(parameters=text)
                self.fails("parameters.csv", expected)

    def test_deterministic_and_inputs_unchanged(self):
        self.write()
        before = {p.name: p.read_bytes() for p in self.folder.iterdir()}
        self.assertEqual(self.run_probe().stdout, self.run_probe().stdout)
        self.assertEqual({p.name: p.read_bytes() for p in self.folder.iterdir()}, before)

    def test_same_contract_as_wold_probe(self):
        self.write()
        (self.folder / "borrowings.csv").write_text("ID\n1\n", encoding="utf-8")
        wold = subprocess.run([sys.executable, str(SCRIPT.with_name("probe_wold.py")), str(self.folder)], capture_output=True, check=True)
        ids = self.ok()
        for name in ("forms.csv", "parameters.csv"):
            self.assertEqual(ids[name], json.loads(wold.stdout)["files"][name])

    def test_missing_directory_and_wrong_usage(self):
        result = self.run_probe(str(self.folder / "absent"))
        self.assertEqual((result.returncode, result.stdout), (1, b""))
        self.assertIn(b"not a directory", result.stderr)
        result = self.run_probe("one", "two")
        self.assertEqual((result.returncode, result.stdout), (2, b""))
        self.assertIn(b"usage: probe_ids.py", result.stderr)


if __name__ == "__main__":
    unittest.main()
