"""Tests for src/phono/probe_wold.py. All data here is made up.   python -m unittest tests.test_probe_wold -v"""
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parent.parent / "src" / "phono" / "probe_wold.py"
GOOD = {"forms.csv": "ID,Form\n1,alpha\n2,beta\n", "borrowings.csv": "ID,Source_word\n1,gamma\n", "parameters.csv": "ID,Name\n1,stone\n"}


class ProbeTest(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.folder = Path(folder.name)

    def write(self, **changes):
        """Write the three files; pass forms=..., borrowings=... or parameters=... to replace one (None leaves it out)."""
        for name, text in GOOD.items():
            text = changes.get(name[:-4], text)
            if text is not None:
                (self.folder / name).write_bytes(text if isinstance(text, bytes) else text.encode("utf-8"))

    def run_probe(self, *arguments):
        return subprocess.run([sys.executable, str(SCRIPT), *(arguments or (str(self.folder),))], capture_output=True)

    def ok(self):
        result = self.run_probe()
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(result.stderr, b"")
        return json.loads(result.stdout)["files"]

    def fails(self, *expected):
        result = self.run_probe()
        self.assertEqual(result.returncode, 1)
        self.assertEqual(result.stdout, b"", "no partial JSON")
        for text in expected:
            self.assertIn(text, result.stderr.decode("utf-8"))
        self.assertNotIn(b"Traceback", result.stderr)

    def counts(self, table):
        return {c["column"]: c["count"] for c in table["nonempty"]}

    def test_counts_all_three_files(self):
        self.write()
        files = self.ok()
        self.assertEqual(sorted(files), ["borrowings.csv", "forms.csv", "parameters.csv"])
        self.assertEqual(files["forms.csv"], {"headers": ["ID", "Form"], "rows": 2, "nonempty": [{"column": "ID", "count": 2}, {"column": "Form", "count": 2}]})

    def test_headers_keep_file_order(self):
        self.write(forms="Form,Zeta,ID\nalpha,,1\n")
        table = self.ok()["forms.csv"]
        self.assertEqual(table["headers"], ["Form", "Zeta", "ID"])
        self.assertEqual([c["column"] for c in table["nonempty"]], ["Form", "Zeta", "ID"])
        self.assertEqual(self.counts(table), {"Form": 1, "Zeta": 0, "ID": 1})

    def test_quoted_commas_quotes_and_newlines(self):
        self.write(forms='ID,Form\n1,"a, b"\n2,"line one\nline two\r\nline three"\n3,"say ""x"""\n')
        table = self.ok()["forms.csv"]
        self.assertEqual((table["rows"], self.counts(table)), (3, {"ID": 3, "Form": 3}))

    def test_empty_cells_zero_and_space(self):
        self.write(forms='ID,Form\n1,\n2,""\n3,0\n4, \n')
        table = self.ok()["forms.csv"]
        self.assertEqual((table["rows"], self.counts(table)), (4, {"ID": 4, "Form": 2}))

    def test_repeated_rows_and_all_empty_rows_are_kept(self):
        self.write(forms="ID,Form\n1,a\n1,a\n,\n")
        table = self.ok()["forms.csv"]
        self.assertEqual((table["rows"], self.counts(table)), (3, {"ID": 2, "Form": 2}))

    def test_header_only_file(self):
        self.write(forms="ID,Form\n")
        table = self.ok()["forms.csv"]
        self.assertEqual((table["rows"], self.counts(table)), (0, {"ID": 0, "Form": 0}))

    def test_line_endings_byte_order_mark_and_missing_final_newline(self):
        self.write(forms=b"\xef\xbb\xbfID,Form\r\n1,\xc9\x99\r\n2,b")
        table = self.ok()["forms.csv"]
        self.assertEqual((table["headers"], table["rows"]), (["ID", "Form"], 2))

    def test_output_is_deterministic_and_inputs_unchanged(self):
        self.write()
        before = {p.name: p.read_bytes() for p in self.folder.iterdir()}
        self.assertEqual(self.run_probe().stdout, self.run_probe().stdout)
        self.assertEqual({p.name: p.read_bytes() for p in self.folder.iterdir()}, before)

    def test_duplicate_header(self):
        self.write(forms="ID,Form,Form\n1,a,b\n")
        self.fails("forms.csv", "duplicate header 'Form'")

    def test_empty_header(self):
        self.write(forms="ID,,Form\n1,a,b\n")
        self.fails("forms.csv", "empty header in column 2")

    def test_short_long_and_blank_rows(self):
        for body, found in (("1\n", "1 cells"), ("1,a,b\n", "3 cells"), ("1,a\n\n2,b\n", "0 cells")):
            with self.subTest(body=body):
                self.write(forms="ID,Form\n" + body)
                self.fails("forms.csv", found, "expected 2")

    def test_error_in_last_file_prints_no_json(self):
        self.write(parameters="ID,Name\n1\n")
        self.fails("parameters.csv", "expected 2")

    def test_each_missing_file(self):
        for name in GOOD:
            with self.subTest(name=name):
                self.write()
                (self.folder / name).unlink()
                self.fails(name, "cannot read file")

    def test_empty_file(self):
        self.write(forms="")
        self.fails("forms.csv", "no header row")

    def test_unclosed_quote(self):
        self.write(forms='ID,Form\n1,"never closed\n')
        self.fails("forms.csv", "malformed CSV")

    def test_not_utf8(self):
        self.write(forms=b"ID,Form\n1,\xff\n")
        self.fails("forms.csv", "not valid UTF-8")

    def test_missing_directory_and_wrong_usage(self):
        result = self.run_probe(str(self.folder / "absent"))
        self.assertEqual((result.returncode, result.stdout), (1, b""))
        self.assertIn(b"not a directory", result.stderr)
        result = self.run_probe("one", "two")
        self.assertEqual((result.returncode, result.stdout), (2, b""))
        self.assertIn(b"usage", result.stderr)


if __name__ == "__main__":
    unittest.main()
