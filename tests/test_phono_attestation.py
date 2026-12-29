"""Synthetic fixtures only. Run from the repository root:
python -m unittest tests.test_phono_attestation -v"""
import copy
import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src"))
from phono_attestation import source_rows_valid as ok  # noqa: E402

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


if __name__ == "__main__":
    unittest.main()
