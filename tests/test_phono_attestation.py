"""Synthetic fixtures only. Run from the repository root:
python -m unittest tests.test_phono_attestation -v"""
import copy
import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src"))
from phono_attestation import source_rows_valid as ok  # noqa: E402
from phono_attestation import scalar_text_valid as sv  # noqa: E402

ROW_A = {"source_row_id": "9001", "relation": "immediate"}
ROW_B = {"source_row_id": "9002", "relation": "earlier"}


class AllowedCombinations(unittest.TestCase):
    def test_matched_with_one_row(self):
        self.assertIs(ok({"source_rows_state": "matched", "source_rows": [ROW_A]}), True)

    def test_matched_with_several_rows(self):
        self.assertIs(ok({"source_rows_state": "matched", "source_rows": [ROW_B, ROW_A, ROW_A]}), True)

    def test_lookup_empty_with_empty_list(self):
        self.assertIs(ok({"source_rows_state": "lookup_empty", "source_rows": []}), True)

    def test_table_not_fetched_with_none(self):
        self.assertIs(ok({"source_rows_state": "table_not_fetched", "source_rows": None}), True)

    def test_unrelated_fields_are_ignored(self):
        rec = {"source_rows_state": "lookup_empty", "source_rows": [], "form": 7, "borrowed_state": "nonsense", "extra": object()}
        self.assertIs(ok(rec), True)

    def test_entry_contents_are_not_checked(self):
        self.assertIs(ok({"source_rows_state": "matched", "source_rows": [{}, {"anything": None}]}), True)


class RejectedCombinations(unittest.TestCase):
    def test_missing_keys(self):
        self.assertIs(ok({}), False)
        self.assertIs(ok({"source_rows_state": "lookup_empty"}), False)
        self.assertIs(ok({"source_rows": []}), False)

    def test_record_is_not_a_mapping(self):
        for rec in (None, [], "matched", 3, [("source_rows_state", "lookup_empty"), ("source_rows", [])]):
            self.assertIs(ok(rec), False)

    def test_unknown_states(self):
        for state in ("present", "blank", "column_absent", "not_fetched", "join_failed", "Matched", "matched ", "", "empty"):
            for rows in (None, [], [ROW_A]):
                self.assertIs(ok({"source_rows_state": state, "source_rows": rows}), False, (state, rows))

    def test_state_is_not_a_string(self):
        for state in (None, 1, True, ["matched"], b"matched"):
            self.assertIs(ok({"source_rows_state": state, "source_rows": None}), False, state)

    def test_matched_needs_a_nonempty_list(self):
        for rows in ([], None, (ROW_A,), {"0": ROW_A}, "rows", ROW_A):
            self.assertIs(ok({"source_rows_state": "matched", "source_rows": rows}), False, rows)

    def test_matched_needs_mapping_entries(self):
        for rows in ([None], ["9001"], [ROW_A, 5], [[ROW_A]], [ROW_A, None]):
            self.assertIs(ok({"source_rows_state": "matched", "source_rows": rows}), False, rows)

    def test_lookup_empty_needs_an_empty_list(self):
        for rows in (None, [ROW_A], (), {}, "", 0, False):
            self.assertIs(ok({"source_rows_state": "lookup_empty", "source_rows": rows}), False, rows)

    def test_table_not_fetched_needs_none(self):
        for rows in ([], [ROW_A], (), {}, "", 0, False):
            self.assertIs(ok({"source_rows_state": "table_not_fetched", "source_rows": rows}), False, rows)


class InputIsLeftAlone(unittest.TestCase):
    def test_nothing_is_changed_and_order_is_kept(self):
        for rec in ({"source_rows_state": "matched", "source_rows": [dict(ROW_B), dict(ROW_A)], "note": "x"},
                    {"source_rows_state": "matched", "source_rows": [dict(ROW_A), 5]},
                    {"source_rows_state": "lookup_empty", "source_rows": []},
                    {"source_rows_state": "odd", "source_rows": None}):
            before = copy.deepcopy(rec)
            rows = rec["source_rows"]
            ok(rec)
            self.assertEqual(rec, before)
            self.assertIs(rec["source_rows"], rows)
            self.assertEqual(list(rec), list(before))


MISSING = ("blank", "column_absent", "not_fetched", "join_failed")


class ScalarAllowed(unittest.TestCase):
    def test_present_with_text(self):
        for value in ("tamo", "t a m o", " tamo ", "0", "\t", "\u00a0", "None"):
            self.assertIs(sv({"form": value, "form_state": "present"}, "form"), True, repr(value))

    def test_each_missing_state_with_none(self):
        for state in MISSING:
            self.assertIs(sv({"age": None, "age_state": state}, "age"), True, state)

    def test_other_fields_are_ignored(self):
        rec = {"form": "tamo", "form_state": "present", "age": 5, "age_state": "nonsense", "source_rows_state": "odd", "source_rows": 3}
        self.assertIs(sv(rec, "form"), True)


class ScalarRejected(unittest.TestCase):
    def test_present_needs_real_text(self):
        for value in (None, "", " ", "    ", 0, 5, 1.5, True, b"tamo", ["tamo"], ("tamo",), {"v": "tamo"}):
            self.assertIs(sv({"form": value, "form_state": "present"}, "form"), False, repr(value))

    def test_missing_states_need_none(self):
        for state in MISSING:
            for value in ("", " ", "tamo", 0, False, [], {}, "None", "null"):
                self.assertIs(sv({"age": value, "age_state": state}, "age"), False, (state, value))

    def test_unknown_states(self):
        for state in ("matched", "lookup_empty", "table_not_fetched", "Present", "present ", "", "missing", "none", "null"):
            for value in (None, "tamo"):
                self.assertIs(sv({"form": value, "form_state": state}, "form"), False, (state, value))

    def test_state_is_not_a_string(self):
        for state in (None, 1, True, ["present"], b"present"):
            for value in (None, "tamo"):
                self.assertIs(sv({"form": value, "form_state": state}, "form"), False, (state, value))

    def test_absent_keys(self):
        self.assertIs(sv({}, "form"), False)
        self.assertIs(sv({"form": "tamo"}, "form"), False)
        self.assertIs(sv({"form_state": "blank"}, "form"), False)
        self.assertIs(sv({"form": "tamo", "form_state": "present"}, "value"), False)
        self.assertIs(sv({"form": "tamo", "state": "present"}, "form"), False)

    def test_record_or_name_of_the_wrong_kind(self):
        good = {"form": "tamo", "form_state": "present"}
        for rec in (None, [], "form", 3, [("form", "tamo"), ("form_state", "present")]):
            self.assertIs(sv(rec, "form"), False)
        for name in (None, "", 0, b"form", ["form"], ("form",)):
            self.assertIs(sv(good, name), False, repr(name))

    def test_never_for_source_rows(self):
        for rec in ({"source_rows": None, "source_rows_state": "blank"},
                    {"source_rows": "x", "source_rows_state": "present"},
                    {"source_rows": [], "source_rows_state": "lookup_empty"},
                    {"source_rows": None, "source_rows_state": "table_not_fetched"}):
            self.assertIs(sv(rec, "source_rows"), False)


class ScalarInputIsLeftAlone(unittest.TestCase):
    def test_nothing_is_changed(self):
        for rec, name in (({"form": " tamo ", "form_state": "present", "note": [1, 2]}, "form"),
                          ({"age": None, "age_state": "blank"}, "age"),
                          ({"age": "", "age_state": "odd"}, "age"),
                          ({"form": ["tamo"], "form_state": "present"}, "form")):
            before = copy.deepcopy(rec)
            value = rec[name]
            sv(rec, name)
            self.assertEqual(rec, before)
            self.assertIs(rec[name], value)
            self.assertEqual(list(rec), list(before))


if __name__ == "__main__":
    unittest.main()
