"""Synthetic fixtures only. Run from the repository root:
python -m unittest tests.test_phono_attestation -v"""
import copy
import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src"))
from phono_attestation import source_rows_valid as ok  # noqa: E402
from phono_attestation import scalar_text_valid as sv  # noqa: E402
from phono_attestation import record_id_valid as rv  # noqa: E402
from phono_attestation import record_number_valid  # noqa: E402
from phono_attestation import source_row_entry_valid as ev  # noqa: E402
from phono_attestation import source_rows_in_file_order as fo  # noqa: E402
from phono_attestation import parameter_join_consistent as pj  # noqa: E402
from phono_attestation import source_file_valid as sf  # noqa: E402
from phono_attestation import dataset_revision_valid as dr  # noqa: E402
from phono_attestation import language_id_valid as lv  # noqa: E402
from phono_attestation import form_text_fields_valid as ft  # noqa: E402
from phono_attestation import annotation_fields_valid as af  # noqa: E402
from phono_attestation import parameter_text_fields_valid as pt  # noqa: E402
from phono_attestation import source_row_collection_valid as sc  # noqa: E402
from phono_attestation import record_identity_location_valid as il  # noqa: E402
from phono_attestation import parameter_fields_and_join_valid as pfj  # noqa: E402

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


REV = "0" * 40


def ident(dataset="wold", revision=REV, row="Alphish-7-12-1", **extra):
    rec = {"record_id": dataset + ":" + revision + ":" + row, "dataset": dataset, "revision": revision, "form_row_id": row}
    rec.update(extra)
    return rec


class RecordIdAllowed(unittest.TestCase):
    def test_both_datasets(self):
        self.assertIs(rv(ident("wold")), True)
        self.assertIs(rv(ident("ids", row="123-456-1")), True)

    def test_row_id_is_opaque(self):
        for row in ("a:b:c", " padded ", "UPPER-lower", "x", "7", "\u00e9-1", "a b"):
            self.assertIs(rv(ident(row=row)), True, repr(row))

    def test_other_fields_are_ignored(self):
        self.assertIs(rv(ident(form=5, form_state="nonsense", source_rows="x", revision_checked=False)), True)


class RecordIdRejected(unittest.TestCase):
    def test_missing_keys(self):
        for key in ("record_id", "dataset", "revision", "form_row_id"):
            rec = ident()
            del rec[key]
            self.assertIs(rv(rec), False, key)
        self.assertIs(rv({}), False)

    def test_blank_or_wrong_type(self):
        for key in ("record_id", "dataset", "revision", "form_row_id"):
            for value in ("", " ", "   ", None, 7, True, b"wold", ["wold"], ("wold",)):
                rec = ident()
                rec[key] = value
                self.assertIs(rv(rec), False, (key, value))

    def test_unknown_dataset(self):
        for dataset in ("WOLD", "Wold", "wold ", " ids", "northeuralex", "jambu", "wold:ids"):
            self.assertIs(rv(ident(dataset)), False, dataset)

    def test_inconsistent_identity(self):
        good = ident()
        for rid in ("ids:" + REV + ":Alphish-7-12-1", "wold:" + "1" * 40 + ":Alphish-7-12-1", "wold:" + REV + ":Alphish-7-12-2",
                    "wold:" + REV + ":alphish-7-12-1", "wold:" + REV + ":Alphish-7-12-1 ", " wold:" + REV + ":Alphish-7-12-1",
                    "wold-" + REV + "-Alphish-7-12-1", "wold:" + REV, REV + ":wold:Alphish-7-12-1", "Alphish-7-12-1:" + REV + ":wold",
                    "wold::" + REV + ":Alphish-7-12-1", "wold:" + REV + ":Alphish-7-12-1:extra"):
            rec = dict(good, record_id=rid)
            self.assertIs(rv(rec), False, rid)

    def test_components_are_not_normalized(self):
        rec = ident(row=" Alphish-7-12-1")
        rec["record_id"] = "wold:" + REV + ":Alphish-7-12-1"
        self.assertIs(rv(rec), False)
        rec = ident(revision=REV.upper().replace("0", "A"))
        rec["record_id"] = "wold:" + "a" * 40 + ":Alphish-7-12-1"
        self.assertIs(rv(rec), False)

    def test_record_is_not_a_mapping(self):
        for rec in (None, [], "wold", 3, list(ident().items())):
            self.assertIs(rv(rec), False)


class RecordIdInputIsLeftAlone(unittest.TestCase):
    def test_nothing_is_changed(self):
        for rec in (ident(note=[1, 2]), dict(ident(), record_id="x"), dict(ident(), dataset=None), {"record_id": "a"}):
            before = copy.deepcopy(rec)
            rv(rec)
            self.assertEqual(rec, before)
            self.assertEqual(list(rec), list(before))


class RecordNumberAllowed(unittest.TestCase):
    def test_first_and_later_records(self):
        for n in (1, 2, 17, 10**6, 2**70):
            self.assertIs(record_number_valid(n), True, n)


class RecordNumberRejected(unittest.TestCase):
    def test_zero_and_negative(self):
        for n in (0, -1, -17):
            self.assertIs(record_number_valid(n), False, n)

    def test_booleans(self):
        self.assertIs(record_number_valid(True), False)
        self.assertIs(record_number_valid(False), False)

    def test_non_integers_are_not_coerced(self):
        for v in (1.0, 2.5, float("nan"), float("inf"), "1", " 1", b"1", None, [1], (1,), {"n": 1}, 1 + 0j):
            self.assertIs(record_number_valid(v), False, repr(v))

    def test_subclass_of_int(self):
        class Number(int):
            pass
        self.assertIs(record_number_valid(Number(3)), False)


_TEXT = ("relation", "certain", "languoid", "languoid_glottocode", "source_word",
         "source_meaning", "source_form_id", "row_comment")


def _entry(**over):
    e = {"source_row_id": "9001", "source_row_number": 15003,
         "relation": "immediate", "relation_state": "present",
         "certain": "no", "certain_state": "present",
         "languoid": "Donorish", "languoid_state": "present",
         "languoid_glottocode": None, "languoid_glottocode_state": "blank",
         "source_word": "tamu", "source_word_state": "present",
         "source_meaning": "salt", "source_meaning_state": "present",
         "source_form_id": None, "source_form_id_state": "blank",
         "row_comment": None, "row_comment_state": "blank"}
    e.update(over)
    return e


class SourceRowEntryAllowed(unittest.TestCase):
    def test_worked_example(self):
        self.assertIs(ev(_entry()), True)

    def test_every_text_field_may_be_missing_in_each_way(self):
        for name in _TEXT:
            for state in ("blank", "column_absent", "not_fetched", "join_failed"):
                self.assertIs(ev(_entry(**{name: None, name + "_state": state})), True, (name, state))

    def test_unfamiliar_relation_and_certainty_are_kept(self):
        self.assertIs(ev(_entry(relation="via trade jargon?", certain="perhaps")), True)

    def test_text_is_not_interpreted(self):
        self.assertIs(ev(_entry(source_word="*damu ~ dami", languoid=" Old Donorish ")), True)

    def test_extra_fields_are_ignored(self):
        self.assertIs(ev(_entry(note=3, source_rows_state="matched")), True)

    def test_first_record(self):
        self.assertIs(ev(_entry(source_row_number=1)), True)


class SourceRowEntryRejected(unittest.TestCase):
    def test_not_a_mapping(self):
        for v in (None, [], "entry", 3, list(_entry().items())):
            self.assertIs(ev(v), False, repr(v))

    def test_missing_fields(self):
        for key in list(_entry()):
            e = _entry()
            del e[key]
            self.assertIs(ev(e), False, key)

    def test_row_id(self):
        for v in ("", "   ", None, 9001, ["9001"]):
            self.assertIs(ev(_entry(source_row_id=v)), False, repr(v))

    def test_row_number(self):
        for v in (0, -1, True, 1.0, "15003", None):
            self.assertIs(ev(_entry(source_row_number=v)), False, repr(v))

    def test_inconsistent_states(self):
        for name in _TEXT:
            self.assertIs(ev(_entry(**{name: None, name + "_state": "present"})), False, name)
            self.assertIs(ev(_entry(**{name: "x", name + "_state": "blank"})), False, name)
            self.assertIs(ev(_entry(**{name: "", name + "_state": "present"})), False, name)
            self.assertIs(ev(_entry(**{name: "x", name + "_state": "matched"})), False, name)
            self.assertIs(ev(_entry(**{name: 5, name + "_state": "present"})), False, name)


class SourceRowEntryInputIsLeftAlone(unittest.TestCase):
    def test_nothing_is_changed(self):
        for e in (_entry(), _entry(source_row_id=""), _entry(extra=[1, 2])):
            before = copy.deepcopy(e)
            ev(e)
            self.assertEqual(e, before)
            self.assertEqual(list(e), list(before))


def _rows(*numbers):
    return [{"source_row_number": n} for n in numbers]


class SourceRowOrderAllowed(unittest.TestCase):
    def test_empty_and_single(self):
        self.assertIs(fo([]), True)
        self.assertIs(fo(_rows(1)), True)
        self.assertIs(fo(_rows(20411)), True)

    def test_rising_with_and_without_gaps(self):
        self.assertIs(fo(_rows(15003, 15004, 20411)), True)
        self.assertIs(fo(_rows(1, 2, 3)), True)
        self.assertIs(fo(_rows(1, 10**9)), True)

    def test_other_fields_are_ignored(self):
        rows = [{"source_row_number": 5, "source_row_id": "", "relation": 7}, {"source_row_number": 6, "x": None}]
        self.assertIs(fo(rows), True)


class SourceRowOrderRejected(unittest.TestCase):
    def test_ties_and_reversals(self):
        for numbers in ((3, 3), (4, 3), (1, 5, 5), (1, 5, 4), (2, 1, 3)):
            self.assertIs(fo(_rows(*numbers)), False, numbers)

    def test_invalid_containers(self):
        for v in (None, (), tuple(_rows(1, 2)), {"source_row_number": 1}, "rows", 3, iter(_rows(1))):
            self.assertIs(fo(v), False, repr(v))

    def test_entries_that_are_not_mappings(self):
        for v in ([1, 2], [None], [_rows(1)], ["source_row_number"]):
            self.assertIs(fo(v), False, repr(v))

    def test_missing_or_invalid_numbers(self):
        self.assertIs(fo([{}]), False)
        self.assertIs(fo([{"source_row_number": 1}, {"source_row_id": "9002"}]), False)
        for bad in (0, -1, True, 1.0, "2", None):
            self.assertIs(fo(_rows(1, bad)), False, repr(bad))
            self.assertIs(fo(_rows(bad)), False, repr(bad))


class SourceRowOrderInputIsLeftAlone(unittest.TestCase):
    def test_nothing_is_sorted_or_changed(self):
        for rows in (_rows(3, 1, 2), _rows(1, 2, 3), [{"source_row_number": 2, "k": [1]}, {"source_row_number": 1}]):
            before = copy.deepcopy(rows)
            fo(rows)
            self.assertEqual(rows, before)


def _join(join, name_state, concept_state, **extra):
    r = {"parameter_join": join, "parameter_name_state": name_state, "concepticon_id_state": concept_state}
    r.update(extra)
    return r


class ParameterJoinAllowed(unittest.TestCase):
    def test_failed_joins(self):
        for join in ("no_row", "several_rows", "no_parameter_id"):
            self.assertIs(pj(_join(join, "join_failed", "join_failed")), True, join)

    def test_matched_with_every_other_scalar_state(self):
        ok_states = ("present", "blank", "column_absent", "not_fetched")
        for a in ok_states:
            for b in ok_states:
                self.assertIs(pj(_join("matched", a, b)), True, (a, b))

    def test_matched_with_an_empty_concept_cell(self):
        self.assertIs(pj(_join("matched", "present", "blank")), True)

    def test_values_and_other_fields_are_ignored(self):
        self.assertIs(pj(_join("matched", "present", "blank", parameter_name=None, concepticon_id=7, x=[1])), True)
        self.assertIs(pj(_join("no_row", "join_failed", "join_failed", parameter_name="the salt")), True)


class ParameterJoinRejected(unittest.TestCase):
    def test_failed_join_with_other_states(self):
        for join in ("no_row", "several_rows", "no_parameter_id"):
            for a, b in (("present", "join_failed"), ("join_failed", "blank"), ("blank", "blank"), ("present", "present")):
                self.assertIs(pj(_join(join, a, b)), False, (join, a, b))

    def test_matched_with_join_failed(self):
        for a, b in (("join_failed", "present"), ("present", "join_failed"), ("join_failed", "join_failed")):
            self.assertIs(pj(_join("matched", a, b)), False, (a, b))

    def test_unknown_labels(self):
        for join in ("", "Matched", "none", "lookup_empty", " matched"):
            self.assertIs(pj(_join(join, "present", "present")), False, join)
        for st in ("", "matched", "lookup_empty", "table_not_fetched", "Present"):
            self.assertIs(pj(_join("matched", st, "present")), False, st)
            self.assertIs(pj(_join("matched", "present", st)), False, st)

    def test_missing_keys(self):
        for key in ("parameter_join", "parameter_name_state", "concepticon_id_state"):
            r = _join("matched", "present", "present")
            del r[key]
            self.assertIs(pj(r), False, key)

    def test_invalid_types(self):
        for v in (None, 1, True, ["matched"], b"matched"):
            self.assertIs(pj(_join(v, "present", "present")), False, repr(v))
            self.assertIs(pj(_join("matched", v, "present")), False, repr(v))
            self.assertIs(pj(_join("matched", "present", v)), False, repr(v))

    def test_not_a_mapping(self):
        for v in (None, [], "matched", 3, [("parameter_join", "matched")]):
            self.assertIs(pj(v), False, repr(v))


class ParameterJoinInputIsLeftAlone(unittest.TestCase):
    def test_nothing_is_changed(self):
        for r in (_join("matched", "present", "blank", extra=[1]), _join("no_row", "present", "present"), _join(3, None, "x")):
            before = copy.deepcopy(r)
            pj(r)
            self.assertEqual(r, before)
            self.assertEqual(list(r), list(before))


class SourceFileValue(unittest.TestCase):
    def test_the_literal_is_accepted(self):
        self.assertIs(sf("cldf/forms.csv"), True)
        self.assertIs(sf("cldf/" + "forms" + ".csv"), True)

    def test_other_paths_are_rejected(self):
        for v in ("", "forms.csv", "cldf/borrowings.csv", "cldf/forms.tsv", "cldf/forms", "cldf",
                  "raw/forms.csv", "cldf/forms.csv.bak", "cldf/forms.csv/x", "cldf/sub/forms.csv"):
            with self.subTest(v=v):
                self.assertIs(sf(v), False)

    def test_normalization_variants_are_rejected(self):
        for v in ("./cldf/forms.csv", "/cldf/forms.csv", "cldf//forms.csv", "cldf\\forms.csv",
                  "cldf/./forms.csv", "x/../cldf/forms.csv", "cldf/forms.csv/", "CLDF/forms.csv",
                  "cldf/Forms.csv", "cldf/forms.CSV", " cldf/forms.csv", "cldf/forms.csv ",
                  "cldf/forms.csv\n", "\tcldf/forms.csv", "cldf/forms.csv\x00",
                  "cldf\u2215forms.csv", "\ufeffcldf/forms.csv", "file:cldf/forms.csv"):
            with self.subTest(v=v):
                self.assertIs(sf(v), False)

    def test_nonstrings_are_rejected_without_raising(self):
        import pathlib

        class Text(str):
            pass

        class Odd:
            def __eq__(self, other):
                raise RuntimeError("must not be compared")

            __hash__ = None

        for v in (None, True, False, 0, 1, 1.5, b"cldf/forms.csv", bytearray(b"cldf/forms.csv"),
                  pathlib.PurePosixPath("cldf/forms.csv"), ["cldf/forms.csv"], ("cldf/forms.csv",),
                  {"source_file": "cldf/forms.csv"}, {"cldf/forms.csv"}, Text("cldf/forms.csv"),
                  Odd(), object()):
            with self.subTest(v=repr(type(v))):
                self.assertIs(sf(v), False)


WOLD_REV = "1df62b9bdc7292b35982aea49b4d5bd1951f6f3e"
IDS_REV = "94d9982f2a2e3b2f8b4c352109a3e642c441d6e6"


class DatasetRevisionPair(unittest.TestCase):
    def test_the_two_pinned_pairs_are_accepted(self):
        self.assertIs(dr("wold", WOLD_REV), True)
        self.assertIs(dr("ids", IDS_REV), True)
        self.assertIs(dr("wo" + "ld", WOLD_REV[:20] + WOLD_REV[20:]), True)

    def test_swapped_revisions_are_rejected(self):
        self.assertIs(dr("wold", IDS_REV), False)
        self.assertIs(dr("ids", WOLD_REV), False)
        self.assertIs(dr(WOLD_REV, "wold"), False)
        self.assertIs(dr(IDS_REV, "ids"), False)

    def test_abbreviated_or_lengthened_revisions_are_rejected(self):
        for name, rev in (("wold", WOLD_REV), ("ids", IDS_REV)):
            for v in (rev[:7], rev[:12], rev[:39], rev[1:], rev + "0", rev + rev, ""):
                with self.subTest(name=name, v=v):
                    self.assertIs(dr(name, v), False)

    def test_altered_revisions_are_rejected(self):
        for name, rev in (("wold", WOLD_REV), ("ids", IDS_REV)):
            flipped = ("0" if rev[0] != "0" else "1") + rev[1:]
            for v in (flipped, rev[:-1] + ("0" if rev[-1] != "0" else "1"), rev.upper(),
                      " " + rev, rev + " ", rev + "\n", "\t" + rev, rev[:20] + " " + rev[20:],
                      "g" * 40, "0" * 40, name + ":" + rev, "commit " + rev):
                with self.subTest(name=name, v=v):
                    self.assertIs(dr(name, v), False)

    def test_other_dataset_names_are_rejected(self):
        for name in ("", "WOLD", "Wold", "IDS", "Ids", " wold", "wold ", "ids\n", "wold2", "wol",
                     "id", "lexibank/wold", "wold:ids", "jambu", "nel"):
            for rev in (WOLD_REV, IDS_REV):
                with self.subTest(name=name):
                    self.assertIs(dr(name, rev), False)

    def test_values_that_are_not_str_are_rejected_without_raising(self):
        class Text(str):
            pass

        class Odd:
            def __eq__(self, other):
                raise RuntimeError("must not be compared")

            def __hash__(self):
                raise RuntimeError("must not be hashed")

        bad = (None, True, 0, 1.5, b"wold", bytearray(b"ids"), ["wold"], ("ids",), {"wold": 1},
               {"ids"}, Text("wold"), Text(WOLD_REV), Odd(), object())
        for v in bad:
            with self.subTest(v=repr(type(v))):
                self.assertIs(dr(v, WOLD_REV), False)
                self.assertIs(dr(v, IDS_REV), False)
                self.assertIs(dr("wold", v), False)
                self.assertIs(dr("ids", v), False)
                self.assertIs(dr(v, v), False)
        self.assertIs(dr(b"wold", WOLD_REV.encode()), False)
        self.assertIs(dr("wold", int(WOLD_REV, 16)), False)

    def test_existing_helpers_are_untouched(self):
        self.assertIs(sf("cldf/forms.csv"), True)
        record = {"record_id": "wold:x:1", "dataset": "wold", "revision": "x", "form_row_id": "1"}
        self.assertIs(rv(record), True)


class LanguageIdValue(unittest.TestCase):
    def test_ordinary_ids_are_accepted(self):
        for v in ("Alphish", "alphish", "A", "x1", "lang-07", "lang_07", "Lang.Name"):
            with self.subTest(v=v):
                self.assertIs(lv(v), True)

    def test_ids_are_opaque_text(self):
        for v in ("12", "0", "007", "-", ":", "a:b:c", "a/b", "a b", " a", "a ", " a b ", "!?",
                  "Zinacant\u00e1nTzotzil", "\u0126up", "\u65e5\u672c\u8a9e", "\u0627\u0644\u0639",
                  "e\u0301", "\u00a0", "\t", "\n", "a\nb", "NULL", "None", "nan"):
            with self.subTest(v=repr(v)):
                self.assertIs(lv(v), True)

    def test_empty_and_space_only_are_rejected(self):
        for v in ("", " ", "  ", " " * 40):
            with self.subTest(v=repr(v)):
                self.assertIs(lv(v), False)

    def test_values_that_are_not_strings_are_rejected_without_raising(self):
        class Odd:
            def strip(self, *a):
                raise RuntimeError("must not be called")

            def __eq__(self, other):
                raise RuntimeError("must not be compared")

            __hash__ = None

        for v in (None, True, False, 0, 7, 1.5, b"Alphish", bytearray(b"Alphish"), ["Alphish"],
                  ("Alphish",), {"language_id": "Alphish"}, {"Alphish"}, Odd(), object()):
            with self.subTest(v=repr(type(v))):
                self.assertIs(lv(v), False)

    def test_nothing_is_normalized_or_changed(self):
        v = " Alphish "
        self.assertIs(lv(v), True)
        self.assertEqual(v, " Alphish ")

    def test_same_rule_as_the_identity_fields(self):
        for v in ("Alphish", " ", "", "a b", "\t"):
            record = {"record_id": "wold:r:" + v, "dataset": "wold", "revision": "r", "form_row_id": v}
            with self.subTest(v=repr(v)):
                self.assertIs(lv(v), rv(record))


def _forms(**changes):
    record = {"form": "tamo", "form_state": "present", "value": "tamo", "value_state": "present",
              "segments": "t a m o", "segments_state": "present",
              "original_script": None, "original_script_state": "blank"}
    for key, value in changes.items():
        if value is KeyError:
            record.pop(key)
        else:
            record[key] = value
    return record


class FormTextFieldsTogether(unittest.TestCase):
    FIELDS = ("form", "value", "segments", "original_script")

    def test_all_present(self):
        self.assertIs(ft(_forms(original_script="\u0442\u0430\u043c\u043e", original_script_state="present")), True)

    def test_mixed_valid_states(self):
        self.assertIs(ft(_forms()), True)
        self.assertIs(ft(_forms(segments=None, segments_state="column_absent")), True)
        self.assertIs(ft(_forms(value=None, value_state="not_fetched", original_script=None,
                                original_script_state="column_absent")), True)
        self.assertIs(ft(_forms(form=None, form_state="blank", value=None, value_state="blank",
                                segments=None, segments_state="blank")), True)
        self.assertIs(ft(_forms(segments=None, segments_state="join_failed")), True)

    def test_each_field_failing_alone(self):
        for name in self.FIELDS:
            bad = ({name: ""}, {name: "   "}, {name: None, name + "_state": "present"},
                   {name: "x", name + "_state": "blank"}, {name: 5, name + "_state": "present"},
                   {name + "_state": "unknown"}, {name + "_state": None}, {name + "_state": 1},
                   {name: KeyError}, {name + "_state": KeyError},
                   {name: ["x"], name + "_state": "present"})
            for change in bad:
                with self.subTest(name=name, change=repr(change)):
                    self.assertIs(ft(_forms(**change)), False)

    def test_unrelated_fields_are_ignored(self):
        record = _forms(language_id="", source_rows="nonsense", parameter_join=None, extra=object(),
                        form_row_number=-1)
        self.assertIs(ft(record), True)

    def test_not_a_mapping_or_empty(self):
        for v in (None, [], "form", 3, (("form", "tamo"),), {}, {"form": "tamo"}):
            with self.subTest(v=repr(v)):
                self.assertIs(ft(v), False)

    def test_nothing_is_changed(self):
        for record in (_forms(), _forms(form="", segments=None)):
            before = copy.deepcopy(record)
            ft(record)
            self.assertEqual(record, before)

    def test_agrees_with_the_single_field_helper(self):
        for change in ({}, {"value": ""}, {"segments_state": "blank"}, {"form": KeyError}):
            record = _forms(**change)
            self.assertIs(ft(record), all(sv(record, n) for n in self.FIELDS))


def _notes(**changes):
    record = {"borrowed": "2. probably borrowed", "borrowed_state": "present",
              "calqued": None, "calqued_state": "blank", "age": "Early Modern", "age_state": "present",
              "loan": None, "loan_state": "blank", "cognacy": None, "cognacy_state": "column_absent",
              "comment": None, "comment_state": "blank"}
    for key, value in changes.items():
        if value is KeyError:
            record.pop(key)
        else:
            record[key] = value
    return record


class AnnotationFieldsTogether(unittest.TestCase):
    FIELDS = ("borrowed", "calqued", "age", "loan", "cognacy", "comment")

    def test_all_present(self):
        self.assertIs(af(_notes(calqued="no", calqued_state="present", loan="true", loan_state="present",
                                cognacy="12", cognacy_state="present", comment="see note 3; unsure",
                                comment_state="present")), True)

    def test_mixed_valid_states(self):
        self.assertIs(af(_notes()), True)
        self.assertIs(af(_notes(borrowed=None, borrowed_state="column_absent", calqued_state="column_absent",
                                age=None, age_state="column_absent", cognacy_state="blank")), True)
        self.assertIs(af(_notes(age=None, age_state="not_fetched", comment=None, comment_state="not_fetched")), True)
        self.assertIs(af(_notes(borrowed=None, borrowed_state="blank", age=None, age_state="blank")), True)
        self.assertIs(af(_notes(cognacy=None, cognacy_state="join_failed")), True)

    def test_each_field_failing_alone(self):
        for name in self.FIELDS:
            bad = ({name: "", name + "_state": "present"}, {name: "   ", name + "_state": "present"},
                   {name: None, name + "_state": "present"}, {name: "x", name + "_state": "blank"},
                   {name: 5, name + "_state": "present"}, {name + "_state": "unknown"},
                   {name + "_state": None}, {name + "_state": 1}, {name: KeyError},
                   {name + "_state": KeyError}, {name: ["x"], name + "_state": "present"})
            for change in bad:
                with self.subTest(name=name, change=repr(change)):
                    self.assertIs(af(_notes(**change)), False)

    def test_text_is_not_parsed(self):
        for text in ("1. clearly borrowed", "0", "no", "???", "5. no evidence for borrowing", "x; y | z"):
            with self.subTest(text=text):
                self.assertIs(af(_notes(borrowed=text, comment=text, comment_state="present")), True)

    def test_unrelated_fields_are_ignored(self):
        record = _notes(form="", form_state="nonsense", language_id=None, source_rows="nonsense",
                        row_comment=5, extra=object())
        self.assertIs(af(record), True)

    def test_not_a_mapping_or_empty(self):
        for v in (None, [], "borrowed", 3, (("borrowed", "x"),), {}, {"borrowed": "x"}):
            with self.subTest(v=repr(v)):
                self.assertIs(af(v), False)

    def test_nothing_is_changed(self):
        for record in (_notes(), _notes(borrowed="", comment=KeyError)):
            before = copy.deepcopy(record)
            af(record)
            self.assertEqual(record, before)

    def test_agrees_with_the_single_field_helper(self):
        for change in ({}, {"age": ""}, {"loan_state": "present"}, {"cognacy": KeyError}):
            record = _notes(**change)
            self.assertIs(af(record), all(sv(record, n) for n in self.FIELDS))


def _params(**changes):
    record = {"parameter_id": "1-100", "parameter_id_state": "present",
              "parameter_name": "world", "parameter_name_state": "present",
              "concepticon_id": "965", "concepticon_id_state": "present"}
    for key, value in changes.items():
        if value is KeyError:
            record.pop(key)
        else:
            record[key] = value
    return record


class ParameterTextFieldsTogether(unittest.TestCase):
    FIELDS = ("parameter_id", "parameter_name", "concepticon_id")

    def test_all_present(self):
        self.assertIs(pt(_params()), True)

    def test_mixed_valid_states(self):
        self.assertIs(pt(_params(concepticon_id=None, concepticon_id_state="blank")), True)
        self.assertIs(pt(_params(parameter_name=None, parameter_name_state="join_failed",
                                 concepticon_id=None, concepticon_id_state="join_failed")), True)
        self.assertIs(pt(_params(parameter_name=None, parameter_name_state="not_fetched",
                                 concepticon_id=None, concepticon_id_state="column_absent")), True)
        self.assertIs(pt(_params(parameter_id=None, parameter_id_state="blank", parameter_name=None,
                                 parameter_name_state="blank", concepticon_id=None,
                                 concepticon_id_state="blank")), True)

    def test_each_field_failing_alone(self):
        for name in self.FIELDS:
            bad = ({name: ""}, {name: "   "}, {name: None}, {name: "x", name + "_state": "blank"},
                   {name: 5}, {name + "_state": "unknown"}, {name + "_state": None},
                   {name + "_state": 1}, {name: KeyError}, {name + "_state": KeyError}, {name: ["x"]})
            for change in bad:
                with self.subTest(name=name, change=repr(change)):
                    self.assertIs(pt(_params(**change)), False)

    def test_values_are_opaque_text(self):
        for value in ("965", "0", "not-a-number", "1-100", "S24.5", "the world"):
            with self.subTest(value=value):
                self.assertIs(pt(_params(parameter_id=value, parameter_name=value, concepticon_id=value)), True)

    def test_parameter_join_and_other_fields_are_ignored(self):
        for join in ("matched", "nonsense", None, 7, KeyError):
            with self.subTest(join=repr(join)):
                record = _params(parameter_join=join) if join is not KeyError else _params()
                self.assertIs(pt(record), True)
        self.assertIs(pt(_params(form="", form_state="nonsense", borrowed=5, extra=object())), True)

    def test_not_a_mapping_or_empty(self):
        for v in (None, [], "parameter_id", 3, (("parameter_id", "1-100"),), {}, {"parameter_id": "1-100"}):
            with self.subTest(v=repr(v)):
                self.assertIs(pt(v), False)

    def test_nothing_is_changed(self):
        for record in (_params(), _params(parameter_name="", concepticon_id=KeyError)):
            before = copy.deepcopy(record)
            pt(record)
            self.assertEqual(record, before)

    def test_agrees_with_the_single_field_helper(self):
        for change in ({}, {"parameter_name": ""}, {"concepticon_id_state": "blank"}, {"parameter_id": KeyError}):
            record = _params(**change)
            self.assertIs(pt(record), all(sv(record, n) for n in self.FIELDS))


def _coll(state="matched", rows=KeyError, **extra):
    if rows is KeyError:
        rows = [_entry(source_row_id="9001", source_row_number=15003),
                _entry(source_row_id="9002", source_row_number=15010)]
    record = {"source_rows_state": state, "source_rows": rows}
    record.update(extra)
    return record


class SourceRowCollection(unittest.TestCase):
    def test_the_three_states(self):
        self.assertIs(sc(_coll("table_not_fetched", None)), True)
        self.assertIs(sc(_coll("lookup_empty", [])), True)
        self.assertIs(sc(_coll()), True)
        self.assertIs(sc(_coll(rows=[_entry()])), True)
        self.assertIs(sc(_coll(rows=[_entry(source_row_number=n) for n in (2, 3, 40, 41)])), True)

    def test_state_and_container_must_fit(self):
        one = [_entry()]
        for state, rows in (("table_not_fetched", []), ("table_not_fetched", one), ("lookup_empty", None),
                            ("lookup_empty", one), ("matched", None), ("matched", []),
                            ("matched", tuple(one)), ("matched", {"0": _entry()}), ("matched", "rows"),
                            ("lookup_empty", ()), ("table_not_fetched", False), ("table_not_fetched", 0)):
            with self.subTest(state=state, rows=repr(rows)[:30]):
                self.assertIs(sc(_coll(state, rows)), False)

    def test_invalid_states_and_records(self):
        for state in ("", "Matched", "present", "blank", "join_failed", None, 1, ["matched"]):
            with self.subTest(state=repr(state)):
                self.assertIs(sc(_coll(state)), False)
                self.assertIs(sc(_coll(state, None)), False)
        for record in (None, [], "matched", 3, {}, {"source_rows_state": "matched"}, {"source_rows": []},
                       (("source_rows_state", "lookup_empty"), ("source_rows", []))):
            with self.subTest(record=repr(record)[:40]):
                self.assertIs(sc(record), False)

    def test_order_failing_alone(self):
        good = lambda n: _entry(source_row_number=n)
        for numbers in ((5, 5), (7, 3), (2, 9, 9), (2, 9, 4), (10, 2, 30)):
            with self.subTest(numbers=numbers):
                rows = [good(n) for n in numbers]
                self.assertTrue(all(ev(e) for e in rows))
                self.assertIs(sc(_coll(rows=rows)), False)

    def test_entry_failing_alone(self):
        bad = ({"source_row_id": ""}, {"source_row_id": "   "}, {"source_row_id": 9001},
               {"relation": "", "relation_state": "present"}, {"source_word": None, "source_word_state": "present"},
               {"certain": "no", "certain_state": "blank"}, {"languoid_state": "unknown"},
               {"row_comment": 5, "row_comment_state": "present"})
        for change in bad:
            for position in (0, 1, 2):
                with self.subTest(change=repr(change), position=position):
                    rows = [_entry(source_row_number=n) for n in (11, 12, 13)]
                    rows[position] = _entry(source_row_number=11 + position, **change)
                    self.assertIs(fo(rows), True)
                    self.assertIs(sc(_coll(rows=rows)), False)
        for missing in ("source_row_id", "relation", "relation_state", "source_meaning_state"):
            with self.subTest(missing=missing):
                e = _entry(source_row_number=12)
                e.pop(missing)
                rows = [_entry(source_row_number=11), e]
                self.assertIs(fo(rows), True)
                self.assertIs(sc(_coll(rows=rows)), False)

    def test_entries_that_are_not_mappings_or_lack_a_number(self):
        for rows in ([_entry(), None], [_entry(), "row"], [[("source_row_number", 3)]],
                     [_entry(source_row_number=0)], [_entry(source_row_number=True)],
                     [_entry(source_row_number="15003")], [_entry(source_row_number=2.0)]):
            with self.subTest(rows=repr(rows)[:40]):
                self.assertIs(sc(_coll(rows=rows)), False)
        e = _entry()
        e.pop("source_row_number")
        self.assertIs(sc(_coll(rows=[e])), False)

    def test_unrelated_fields_are_ignored(self):
        self.assertIs(sc(_coll(form="", form_state="nonsense", parameter_join=None, extra=object())), True)
        self.assertIs(sc(_coll("lookup_empty", [], record_id=5)), True)
        self.assertIs(sc(_coll(rows=[_entry(note=3, extra=[1])])), True)

    def test_nothing_is_changed_or_sorted(self):
        for record in (_coll(), _coll(rows=[_entry(source_row_number=n) for n in (9, 2)]),
                       _coll("lookup_empty", []), _coll("matched", None)):
            before = copy.deepcopy(record)
            sc(record)
            self.assertEqual(record, before)

    def test_agrees_with_the_three_helpers(self):
        cases = (_coll(), _coll("lookup_empty", []), _coll("table_not_fetched", None), _coll("matched", []),
                 _coll(rows=[_entry(source_row_number=n) for n in (4, 4)]),
                 _coll(rows=[_entry(), _entry(source_row_number=20000, source_word="")]))
        for record in cases:
            rows = record["source_rows"]
            want = ok(record) and (record["source_rows_state"] != "matched"
                                   or (fo(rows) and all(ev(e) for e in rows)))
            self.assertIs(sc(record), want)


_WOLD_REV = "1df62b9bdc7292b35982aea49b4d5bd1951f6f3e"
_IDS_REV = "94d9982f2a2e3b2f8b4c352109a3e642c441d6e6"


def _ident(ds="wold", row="Swahili-1-1-1", **changes):
    revision = _WOLD_REV if ds == "wold" else _IDS_REV
    record = {"dataset": ds, "revision": revision, "form_row_id": row,
              "record_id": ds + ":" + revision + ":" + row, "language_id": "Swahili",
              "form_row_number": 12, "source_file": "cldf/forms.csv"}
    for key, value in changes.items():
        if value is KeyError:
            record.pop(key)
        else:
            record[key] = value
    return record


class RecordIdentityAndLocation(unittest.TestCase):
    KEYS = ("record_id", "dataset", "revision", "form_row_id", "language_id", "form_row_number",
            "source_file")

    def test_both_datasets(self):
        self.assertIs(il(_ident()), True)
        self.assertIs(il(_ident("ids", "26-1-100-1", language_id="26", form_row_number=1)), True)

    def test_opaque_row_id_with_colons_is_kept(self):
        for row in ("a:b:c", "wold:x", ":", " 7 ", "ids:" + _IDS_REV + ":1", "Otomi-12-3:1"):
            with self.subTest(row=row):
                self.assertIs(il(_ident(row=row)), True)
                self.assertIs(il(_ident("ids", row)), True)

    def test_each_missing_key(self):
        for key in self.KEYS:
            with self.subTest(key=key):
                self.assertIs(il(_ident(**{key: KeyError})), False)

    def test_consistent_identity_with_invalid_revision(self):
        for dataset, revision in (("wold", _IDS_REV), ("ids", _WOLD_REV), ("wold", _WOLD_REV[:12]),
                                  ("wold", _WOLD_REV.upper()), ("ids", "main"), ("wold", _WOLD_REV + "0")):
            with self.subTest(dataset=dataset, revision=revision):
                record = _ident(dataset, revision=revision,
                                record_id=dataset + ":" + revision + ":" + "Swahili-1-1-1")
                self.assertIs(rv(record), True)
                self.assertIs(il(record), False)

    def test_identity_failing_alone(self):
        for change in ({"record_id": "wold:" + _WOLD_REV + ":other"}, {"record_id": ""},
                       {"form_row_id": "Swahili-1-1-2"}, {"form_row_id": ""}, {"form_row_id": 5},
                       {"record_id": "wold:" + _WOLD_REV + ": Swahili-1-1-1"}, {"dataset": "WOLD"}):
            with self.subTest(change=repr(change)[:50]):
                self.assertIs(il(_ident(**change)), False)

    def test_language_id_failing_alone(self):
        for value in ("", "   ", None, 26, ["Swahili"], b"Swahili"):
            with self.subTest(value=repr(value)):
                self.assertIs(il(_ident(language_id=value)), False)

    def test_row_number_failing_alone(self):
        for value in (True, False, 0, -1, 1.0, "12", None, [12]):
            with self.subTest(value=repr(value)):
                self.assertIs(il(_ident(form_row_number=value)), False)
        self.assertIs(il(_ident(form_row_number=1)), True)

    def test_source_file_failing_alone(self):
        for value in ("forms.csv", "./cldf/forms.csv", "cldf/forms.csv ", "CLDF/forms.csv",
                      "cldf\\forms.csv", "cldf/borrowings.csv", None, b"cldf/forms.csv", 1):
            with self.subTest(value=repr(value)):
                self.assertIs(il(_ident(source_file=value)), False)

    def test_unrelated_fields_are_ignored(self):
        self.assertIs(il(_ident(form="", form_state="nonsense", source_rows="x", parameter_join=None,
                                extra=object())), True)

    def test_not_a_mapping(self):
        for v in (None, [], "record", 3, tuple(_ident().items()), {}):
            with self.subTest(v=repr(v)[:30]):
                self.assertIs(il(v), False)

    def test_nothing_is_changed(self):
        for record in (_ident(), _ident(row=" a:b "), _ident(form_row_number=True),
                       _ident(source_file=KeyError)):
            before = copy.deepcopy(record)
            il(record)
            self.assertEqual(record, before)


def _pfull(join="matched", **changes):
    record = _params(parameter_join=join)
    if join in ("no_row", "several_rows", "no_parameter_id"):
        record.update(parameter_name=None, parameter_name_state="join_failed",
                      concepticon_id=None, concepticon_id_state="join_failed")
    if join == "no_parameter_id":
        record.update(parameter_id=None, parameter_id_state="blank")
    for key, value in changes.items():
        if value is KeyError:
            record.pop(key)
        else:
            record[key] = value
    return record


class ParameterFieldsAndJoin(unittest.TestCase):
    def test_matched(self):
        self.assertIs(pfj(_pfull()), True)
        self.assertIs(pfj(_pfull(concepticon_id=None, concepticon_id_state="blank")), True)
        self.assertIs(pfj(_pfull(parameter_name=None, parameter_name_state="blank",
                                 concepticon_id=None, concepticon_id_state="blank")), True)
        self.assertIs(pfj(_pfull(concepticon_id=None, concepticon_id_state="column_absent")), True)
        self.assertIs(pfj(_pfull(parameter_name=None, parameter_name_state="not_fetched",
                                 concepticon_id=None, concepticon_id_state="not_fetched")), True)

    def test_the_three_failed_joins(self):
        for join in ("no_row", "several_rows", "no_parameter_id"):
            with self.subTest(join=join):
                self.assertIs(pfj(_pfull(join)), True)
        self.assertIs(pfj(_pfull("no_row", parameter_id="9-999")), True)

    def test_inconsistent_states_with_valid_text_pairs(self):
        cases = (_pfull("no_row", parameter_name="world", parameter_name_state="present"),
                 _pfull("several_rows", concepticon_id=None, concepticon_id_state="blank"),
                 _pfull("no_parameter_id", parameter_name=None, parameter_name_state="column_absent"),
                 _pfull("matched", parameter_name=None, parameter_name_state="join_failed"),
                 _pfull("matched", concepticon_id=None, concepticon_id_state="join_failed"),
                 _pfull("matched", parameter_name=None, parameter_name_state="join_failed",
                        concepticon_id=None, concepticon_id_state="join_failed"))
        for record in cases:
            with self.subTest(join=record["parameter_join"], name=record["parameter_name_state"]):
                self.assertIs(pt(record), True)
                self.assertIs(pj(record), False)
                self.assertIs(pfj(record), False)

    def test_invalid_text_with_consistent_join_states(self):
        cases = (_pfull(parameter_name=""), _pfull(parameter_name="   "), _pfull(concepticon_id=965),
                 _pfull(parameter_id=None), _pfull(parameter_id_state="unknown"),
                 _pfull(concepticon_id=None), _pfull("no_row", parameter_name="world"),
                 _pfull("several_rows", concepticon_id="965"), _pfull("no_row", parameter_id=""),
                 _pfull("no_parameter_id", parameter_id="1-100"))
        for record in cases:
            with self.subTest(record=repr(sorted(record.items()))[:70]):
                self.assertIs(pj(record), True)
                self.assertIs(pt(record), False)
                self.assertIs(pfj(record), False)

    def test_unknown_or_malformed_join_label(self):
        for join in ("", "Matched", "joined", "join_failed", None, 1, ["matched"]):
            with self.subTest(join=repr(join)):
                self.assertIs(pfj(_pfull(parameter_join=join)), False)

    def test_missing_fields(self):
        for key in ("parameter_join", "parameter_id", "parameter_id_state", "parameter_name",
                    "parameter_name_state", "concepticon_id", "concepticon_id_state"):
            with self.subTest(key=key):
                self.assertIs(pfj(_pfull(**{key: KeyError})), False)

    def test_not_a_mapping(self):
        for v in (None, [], "matched", 3, tuple(_pfull().items()), {}):
            with self.subTest(v=repr(v)[:30]):
                self.assertIs(pfj(v), False)

    def test_unrelated_fields_are_ignored(self):
        self.assertIs(pfj(_pfull(form="", form_state="nonsense", source_rows="x", extra=object(),
                                 record_id=None)), True)

    def test_nothing_is_changed(self):
        for record in (_pfull(), _pfull("no_row"), _pfull(parameter_name=""), _pfull(parameter_join=None)):
            before = copy.deepcopy(record)
            pfj(record)
            self.assertEqual(record, before)

    def test_is_exactly_both_helpers(self):
        for record in (_pfull(), _pfull("several_rows"), _pfull("matched", parameter_name_state="join_failed"),
                       _pfull(concepticon_id=""), _pfull(parameter_join="other"), {}):
            self.assertIs(pfj(record), pt(record) and pj(record))



from phono_attestation import required_top_level_keys_present  # noqa: E402

# Written out here on its own, from the contract's tables, not taken from the module.
_ALL_TOP_LEVEL = {
    "record_id": "wold:0000000000000000000000000000000000000000:Alphish-7-12-1",
    "dataset": "wold",
    "revision": "0000000000000000000000000000000000000000",
    "source_file": "cldf/forms.csv",
    "form_row_id": "Alphish-7-12-1",
    "form_row_number": 4021,
    "language_id": "Alphish",
    "form": "tamo", "form_state": "present",
    "value": "tamo, tammo", "value_state": "present",
    "segments": "t a m o", "segments_state": "present",
    "original_script": None, "original_script_state": "blank",
    "parameter_id": "7-12", "parameter_id_state": "present",
    "parameter_join": "matched",
    "parameter_name": "the salt", "parameter_name_state": "present",
    "concepticon_id": None, "concepticon_id_state": "blank",
    "borrowed": "2. probably borrowed", "borrowed_state": "present",
    "calqued": None, "calqued_state": "blank",
    "age": None, "age_state": "blank",
    "loan": None, "loan_state": "blank",
    "cognacy": None, "cognacy_state": "column_absent",
    "comment": None, "comment_state": "blank",
    "source_rows": [], "source_rows_state": "lookup_empty",
}


class RequiredTopLevelKeys(unittest.TestCase):
    def test_fixture_has_the_36_keys_of_the_contract(self):
        self.assertEqual(len(_ALL_TOP_LEVEL), 36)

    def test_complete_record_passes(self):
        self.assertTrue(required_top_level_keys_present(_ALL_TOP_LEVEL))

    def test_each_required_key_dropped_alone_fails(self):
        for key in _ALL_TOP_LEVEL:
            with self.subTest(dropped=key):
                record = {k: v for k, v in _ALL_TOP_LEVEL.items() if k != key}
                self.assertFalse(required_top_level_keys_present(record))

    def test_paired_state_keys_and_source_rows_are_required(self):
        for key in ("form_state", "comment_state", "concepticon_id_state", "source_rows",
                    "source_rows_state", "parameter_join"):
            with self.subTest(dropped=key):
                record = dict(_ALL_TOP_LEVEL)
                del record[key]
                self.assertFalse(required_top_level_keys_present(record))

    def test_extra_keys_are_ignored(self):
        record = dict(_ALL_TOP_LEVEL, note="x", etymon_id=7, source_rows_extra=None)
        self.assertTrue(required_top_level_keys_present(record))

    def test_null_values_count_as_present(self):
        self.assertTrue(required_top_level_keys_present(dict.fromkeys(_ALL_TOP_LEVEL)))

    def test_values_are_not_inspected(self):
        record = dict(_ALL_TOP_LEVEL, dataset="nowhere", form_state="no such state",
                      form_row_number="four", source_rows="not a list", parameter_join=0)
        self.assertTrue(required_top_level_keys_present(record))

    def test_nested_entries_are_not_inspected(self):
        record = dict(_ALL_TOP_LEVEL, source_rows=[{"unexpected": 1}, None], source_rows_state="matched")
        self.assertTrue(required_top_level_keys_present(record))

    def test_non_mappings_fail(self):
        for value in (None, "", "record_id", 0, 3.5, True, [], list(_ALL_TOP_LEVEL),
                      tuple(_ALL_TOP_LEVEL), set(_ALL_TOP_LEVEL), list(_ALL_TOP_LEVEL.items())):
            with self.subTest(value=type(value).__name__):
                self.assertFalse(required_top_level_keys_present(value))

    def test_empty_mapping_fails(self):
        self.assertFalse(required_top_level_keys_present({}))

    def test_input_is_left_alone(self):
        record = copy.deepcopy(_ALL_TOP_LEVEL)
        before = copy.deepcopy(record)
        required_top_level_keys_present(record)
        self.assertEqual(record, before)


from phono_attestation import attestation_structure_valid  # noqa: E402
import phono_attestation as _module  # noqa: E402

_W = "1df62b9bdc7292b35982aea49b4d5bd1951f6f3e"
_I = "94d9982f2a2e3b2f8b4c352109a3e642c441d6e6"


def _row(row_id, number, relation, languoid, word):
    return {"source_row_id": row_id, "source_row_number": number,
            "relation": relation, "relation_state": "present",
            "certain": "yes", "certain_state": "present",
            "languoid": languoid, "languoid_state": "present",
            "languoid_glottocode": None, "languoid_glottocode_state": "blank",
            "source_word": word, "source_word_state": "present",
            "source_meaning": None, "source_meaning_state": "blank",
            "source_form_id": None, "source_form_id_state": "blank",
            "row_comment": None, "row_comment_state": "blank"}


def _wold_record():
    """A complete made-up WOLD record with two source rows, written out in full."""
    return {
        "record_id": "wold:" + _W + ":Alphish-7-12-1", "dataset": "wold", "revision": _W,
        "source_file": "cldf/forms.csv", "form_row_id": "Alphish-7-12-1", "form_row_number": 4021,
        "language_id": "Alphish",
        "form": "tamo", "form_state": "present",
        "value": "tamo, tammo", "value_state": "present",
        "segments": "t a m o", "segments_state": "present",
        "original_script": None, "original_script_state": "blank",
        "parameter_id": "7-12", "parameter_id_state": "present",
        "parameter_join": "matched",
        "parameter_name": "the salt", "parameter_name_state": "present",
        "concepticon_id": None, "concepticon_id_state": "blank",
        "borrowed": "2. probably borrowed", "borrowed_state": "present",
        "calqued": None, "calqued_state": "blank",
        "age": None, "age_state": "blank",
        "loan": None, "loan_state": "blank",
        "cognacy": None, "cognacy_state": "column_absent",
        "comment": None, "comment_state": "blank",
        "source_rows_state": "matched",
        "source_rows": [_row("9001", 15003, "immediate", "Donorish", "tamu"),
                        _row("9003", 20411, "earlier", "Old Donorish", "tamuz")],
    }


def _ids_record():
    """A complete made-up IDS record: no source table fetched, WOLD-only columns absent."""
    return {
        "record_id": "ids:" + _I + ":555-1-100-1", "dataset": "ids", "revision": _I,
        "source_file": "cldf/forms.csv", "form_row_id": "555-1-100-1", "form_row_number": 7,
        "language_id": "555",
        "form": "kela", "form_state": "present",
        "value": "kela", "value_state": "present",
        "segments": None, "segments_state": "blank",
        "original_script": None, "original_script_state": "column_absent",
        "parameter_id": "1-100", "parameter_id_state": "present",
        "parameter_join": "no_row",
        "parameter_name": None, "parameter_name_state": "join_failed",
        "concepticon_id": None, "concepticon_id_state": "join_failed",
        "borrowed": None, "borrowed_state": "column_absent",
        "calqued": None, "calqued_state": "column_absent",
        "age": None, "age_state": "column_absent",
        "loan": None, "loan_state": "blank",
        "cognacy": None, "cognacy_state": "blank",
        "comment": "made up", "comment_state": "present",
        "source_rows_state": "table_not_fetched", "source_rows": None,
    }


def _changed(make, **changes):
    record = make()
    for key, value in changes.items():
        if value is KeyError:
            del record[key]
        else:
            record[key] = value
    return record


class AttestationStructure(unittest.TestCase):
    def test_complete_wold_record_passes(self):
        self.assertTrue(attestation_structure_valid(_wold_record()))

    def test_complete_ids_record_passes(self):
        self.assertTrue(attestation_structure_valid(_ids_record()))

    def test_wold_record_with_empty_lookup_passes(self):
        self.assertTrue(attestation_structure_valid(
            _changed(_wold_record, source_rows_state="lookup_empty", source_rows=[])))

    def test_each_component_failing_alone_gives_false(self):
        # One change per component; the five other checks still pass on the changed record.
        cases = {
            "identity": dict(record_id="wold:" + _W + ":Other-1"),
            "form_text": dict(form=None),
            "parameter": dict(parameter_join="no_row"),
            "annotation": dict(comment="x"),
            "source_rows": dict(source_rows=[]),
        }
        checks = {"identity": _module.record_identity_location_valid,
                  "form_text": _module.form_text_fields_valid,
                  "parameter": _module.parameter_fields_and_join_valid,
                  "annotation": _module.annotation_fields_valid,
                  "source_rows": _module.source_row_collection_valid}
        for name, change in cases.items():
            with self.subTest(component=name):
                record = _changed(_wold_record, **change)
                self.assertTrue(_module.required_top_level_keys_present(record))
                for other, check in checks.items():
                    self.assertIs(check(record), other != name)
                self.assertFalse(attestation_structure_valid(record))

    def test_component_failures_on_the_ids_record(self):
        for change in (dict(revision=_W), dict(language_id=""), dict(form_row_number=0),
                       dict(source_file="forms.csv"), dict(value_state="present", value=None),
                       dict(parameter_name_state="blank"), dict(loan_state="join_failed", loan="x"),
                       dict(source_rows=[]), dict(source_rows_state="blank")):
            with self.subTest(change=change):
                self.assertFalse(attestation_structure_valid(_changed(_ids_record, **change)))

    def test_bad_entry_or_order_in_source_rows_gives_false(self):
        rows = _wold_record()["source_rows"]
        self.assertFalse(attestation_structure_valid(_changed(_wold_record, source_rows=rows[::-1])))
        broken = [dict(rows[0], source_row_id=" "), rows[1]]
        self.assertFalse(attestation_structure_valid(_changed(_wold_record, source_rows=broken)))

    def test_each_missing_key_gives_false(self):
        for make in (_wold_record, _ids_record):
            for key in make():
                with self.subTest(dataset=make()["dataset"], dropped=key):
                    self.assertFalse(attestation_structure_valid(_changed(make, **{key: KeyError})))

    def test_key_only_the_presence_check_needs(self):
        # `comment` with its state is used by annotation_fields_valid; `source_file` by identity.
        # A record with every key but null junk values still fails: presence is not enough.
        self.assertFalse(attestation_structure_valid(dict.fromkeys(_wold_record())))

    def test_extra_keys_are_ignored(self):
        for make in (_wold_record, _ids_record):
            record = _changed(make, note="x", etymon_id=3, eligibility=None)
            self.assertTrue(attestation_structure_valid(record))

    def test_no_dataset_specific_rule_is_added(self):
        # The contract's prose says what each dataset's files hold; this check does not enforce it.
        rows = _wold_record()["source_rows"]
        self.assertTrue(attestation_structure_valid(
            _changed(_ids_record, source_rows_state="matched", source_rows=rows)))
        self.assertTrue(attestation_structure_valid(
            _changed(_wold_record, source_rows_state="table_not_fetched", source_rows=None)))

    def test_non_mappings_give_false(self):
        for value in (None, "", 0, 1.5, True, [], [_wold_record()], tuple(_wold_record()),
                      set(_wold_record()), list(_wold_record().items())):
            with self.subTest(value=type(value).__name__):
                self.assertFalse(attestation_structure_valid(value))
        self.assertFalse(attestation_structure_valid({}))

    def test_is_exactly_the_six_checks(self):
        six = (_module.required_top_level_keys_present, _module.record_identity_location_valid,
               _module.form_text_fields_valid, _module.parameter_fields_and_join_valid,
               _module.annotation_fields_valid, _module.source_row_collection_valid)
        for record in (_wold_record(), _ids_record(), _changed(_wold_record, form=None),
                       _changed(_ids_record, dataset="wold"), _changed(_wold_record, age=KeyError), {}):
            self.assertIs(attestation_structure_valid(record), all(check(record) for check in six))

    def test_input_is_left_alone(self):
        for make in (_wold_record, _ids_record):
            record = make()
            before = copy.deepcopy(record)
            attestation_structure_valid(record)
            self.assertEqual(record, before)



from phono_attestation import dataset_lookup_state_compatible  # noqa: E402


class DatasetLookupState(unittest.TestCase):
    def test_all_six_combinations(self):
        expected = {("wold", "matched"): True, ("wold", "lookup_empty"): True,
                    ("wold", "table_not_fetched"): False,
                    ("ids", "matched"): False, ("ids", "lookup_empty"): False,
                    ("ids", "table_not_fetched"): True}
        self.assertEqual(len(expected), 6)
        for (dataset, state), want in expected.items():
            with self.subTest(dataset=dataset, state=state):
                record = {"dataset": dataset, "source_rows_state": state}
                self.assertIs(dataset_lookup_state_compatible(record), want)

    def test_missing_keys_fail(self):
        for record in ({}, {"dataset": "wold"}, {"source_rows_state": "matched"},
                       {"dataset": "ids"}, {"source_rows_state": "table_not_fetched"},
                       {"Dataset": "wold", "source_rows_state": "matched"}):
            with self.subTest(record=record):
                self.assertFalse(dataset_lookup_state_compatible(record))

    def test_values_that_are_not_strings_fail(self):
        class Label(str):
            pass
        for bad in (None, 0, 1, True, b"wold", ["wold"], ("wold",), {"wold": 1}, Label("wold")):
            with self.subTest(dataset=repr(bad)):
                self.assertFalse(dataset_lookup_state_compatible(
                    {"dataset": bad, "source_rows_state": "matched"}))
        for bad in (None, 0, True, b"matched", ["matched"], ("matched",), Label("matched")):
            with self.subTest(state=repr(bad)):
                self.assertFalse(dataset_lookup_state_compatible(
                    {"dataset": "wold", "source_rows_state": bad}))

    def test_unknown_labels_fail(self):
        for dataset in ("", "WOLD", "Wold", " wold", "wold ", "uralex", "ids2", "wold,ids"):
            for state in ("matched", "lookup_empty", "table_not_fetched"):
                with self.subTest(dataset=dataset, state=state):
                    self.assertFalse(dataset_lookup_state_compatible(
                        {"dataset": dataset, "source_rows_state": state}))
        for state in ("", "Matched", "matched ", "present", "blank", "column_absent",
                      "not_fetched", "join_failed", "lookup-empty", "table not fetched"):
            for dataset in ("wold", "ids"):
                with self.subTest(dataset=dataset, state=state):
                    self.assertFalse(dataset_lookup_state_compatible(
                        {"dataset": dataset, "source_rows_state": state}))

    def test_non_mappings_fail(self):
        for value in (None, "", "wold", 0, 2.5, True, [], ["dataset", "source_rows_state"],
                      ("wold", "matched"), {"dataset", "source_rows_state"},
                      [("dataset", "wold"), ("source_rows_state", "matched")]):
            with self.subTest(value=type(value).__name__):
                self.assertFalse(dataset_lookup_state_compatible(value))

    def test_row_values_and_other_fields_are_ignored(self):
        # The container need not fit the state here, the revision need not be the pinned one,
        # and unrelated keys change nothing: only the two labels are compared.
        self.assertTrue(dataset_lookup_state_compatible(
            {"dataset": "wold", "source_rows_state": "matched", "source_rows": None,
             "revision": "not a revision", "record_id": 5, "note": object()}))
        self.assertTrue(dataset_lookup_state_compatible(
            {"dataset": "ids", "source_rows_state": "table_not_fetched",
             "source_rows": [{"anything": 1}], "revision": None}))
        self.assertFalse(dataset_lookup_state_compatible(
            {"dataset": "ids", "source_rows_state": "matched", "source_rows": [],
             "revision": "94d9982f2a2e3b2f8b4c352109a3e642c441d6e6"}))
        self.assertFalse(dataset_lookup_state_compatible(
            {"dataset": "wold", "source_rows_state": "table_not_fetched", "source_rows": None,
             "revision": "1df62b9bdc7292b35982aea49b4d5bd1951f6f3e"}))

    def test_complete_fixture_records(self):
        self.assertTrue(dataset_lookup_state_compatible(_wold_record()))
        self.assertTrue(dataset_lookup_state_compatible(_ids_record()))

    def test_is_not_part_of_the_structural_check(self):
        # attestation_structure_valid adds no dataset rule (ticket #78) and still does not.
        rows = _wold_record()["source_rows"]
        mixed = _changed(_ids_record, source_rows_state="matched", source_rows=rows)
        self.assertTrue(attestation_structure_valid(mixed))
        self.assertFalse(dataset_lookup_state_compatible(mixed))

    def test_input_is_left_alone(self):
        record = _wold_record()
        before = copy.deepcopy(record)
        dataset_lookup_state_compatible(record)
        self.assertEqual(record, before)



from phono_attestation import dataset_annotation_states_compatible  # noqa: E402

_FIVE = ("borrowed_state", "calqued_state", "age_state", "loan_state", "cognacy_state")


def _ann(ds, borrowed, calqued, age, loan, cognacy, /, **extra):
    record = {"dataset": ds, "borrowed_state": borrowed, "calqued_state": calqued,
              "age_state": age, "loan_state": loan, "cognacy_state": cognacy}
    for key, value in extra.items():
        if value is KeyError:
            del record[key]
        else:
            record[key] = value
    return record


def _ann_wold(**extra):
    return _ann("wold", "present", "blank", "blank", "blank", "column_absent", **extra)


def _ann_ids(**extra):
    return _ann("ids", "column_absent", "column_absent", "column_absent", "blank", "blank", **extra)


class DatasetAnnotationStates(unittest.TestCase):
    def test_valid_examples(self):
        self.assertTrue(dataset_annotation_states_compatible(_ann_wold()))
        self.assertTrue(dataset_annotation_states_compatible(_ann_ids()))

    def test_wold_takes_present_or_blank_in_each_available_column(self):
        for key in _FIVE[:4]:
            for state in ("present", "blank"):
                with self.subTest(key=key, state=state):
                    self.assertTrue(dataset_annotation_states_compatible(_ann_wold(**{key: state})))
        all_present = _ann("wold", "present", "present", "present", "present", "column_absent")
        all_blank = _ann("wold", "blank", "blank", "blank", "blank", "column_absent")
        self.assertTrue(dataset_annotation_states_compatible(all_present))
        self.assertTrue(dataset_annotation_states_compatible(all_blank))

    def test_wold_single_mismatches(self):
        for key in _FIVE[:4]:
            for state in ("column_absent", "not_fetched", "join_failed"):
                with self.subTest(key=key, state=state):
                    self.assertFalse(dataset_annotation_states_compatible(_ann_wold(**{key: state})))
        for state in ("present", "blank", "not_fetched", "join_failed"):
            with self.subTest(key="cognacy_state", state=state):
                self.assertFalse(dataset_annotation_states_compatible(_ann_wold(cognacy_state=state)))

    def test_ids_single_mismatches(self):
        for key in _FIVE[:3]:
            for state in ("present", "blank", "not_fetched", "join_failed"):
                with self.subTest(key=key, state=state):
                    self.assertFalse(dataset_annotation_states_compatible(_ann_ids(**{key: state})))
        for key in _FIVE[3:]:
            for state in ("present", "column_absent", "not_fetched", "join_failed"):
                with self.subTest(key=key, state=state):
                    self.assertFalse(dataset_annotation_states_compatible(_ann_ids(**{key: state})))

    def test_the_two_patterns_do_not_cross(self):
        wold_pattern = _ann_wold()
        ids_pattern = _ann_ids()
        self.assertFalse(dataset_annotation_states_compatible(dict(wold_pattern, dataset="ids")))
        self.assertFalse(dataset_annotation_states_compatible(dict(ids_pattern, dataset="wold")))

    def test_each_missing_key_fails(self):
        for make in (_ann_wold, _ann_ids):
            for key in ("dataset",) + _FIVE:
                with self.subTest(dataset=make()["dataset"], dropped=key):
                    self.assertFalse(dataset_annotation_states_compatible(make(**{key: KeyError})))
        self.assertFalse(dataset_annotation_states_compatible({}))

    def test_malformed_labels_fail(self):
        class Label(str):
            pass
        for bad in (None, 0, True, b"blank", ["blank"], ("blank",), Label("blank"), "", "Blank",
                    "blank ", " present", "present|blank", "matched", "lookup_empty", "absent"):
            for key in _FIVE[:4]:
                with self.subTest(key=key, value=repr(bad)):
                    self.assertFalse(dataset_annotation_states_compatible(_ann_wold(**{key: bad})))
            with self.subTest(key="loan_state", dataset="ids", value=repr(bad)):
                self.assertFalse(dataset_annotation_states_compatible(_ann_ids(loan_state=bad)))
        for bad in (None, 3, b"column_absent", Label("column_absent"), "Column_absent", "column absent"):
            with self.subTest(key="cognacy_state", value=repr(bad)):
                self.assertFalse(dataset_annotation_states_compatible(_ann_wold(cognacy_state=bad)))

    def test_unknown_or_malformed_datasets_fail(self):
        class Name(str):
            pass
        for dataset in ("", "WOLD", "Ids", " wold", "ids ", "uralex", None, 0, b"wold", ["ids"],
                        Name("wold")):
            for make in (_ann_wold, _ann_ids):
                with self.subTest(dataset=repr(dataset)):
                    self.assertFalse(dataset_annotation_states_compatible(make(dataset=dataset)))

    def test_non_mappings_fail(self):
        for value in (None, "", "wold", 0, 1.5, True, [], list(_ann_wold()), tuple(_ann_ids()),
                      set(_FIVE), list(_ann_wold().items())):
            with self.subTest(value=type(value).__name__):
                self.assertFalse(dataset_annotation_states_compatible(value))

    def test_values_and_unrelated_keys_are_ignored(self):
        # The texts need not fit their states here, comment_state is not one of the five, and
        # nothing else of the record is read.
        wold = _ann_wold(borrowed=None, calqued="x", age=5, loan=["y"], cognacy="z",
                         comment_state="join_failed", comment=None, revision="nope",
                         source_rows_state="table_not_fetched", note=object())
        ids = _ann_ids(borrowed="1. clearly borrowed", loan="yes", cognacy="12",
                       comment_state="not a state", source_rows_state="matched")
        self.assertTrue(dataset_annotation_states_compatible(wold))
        self.assertTrue(dataset_annotation_states_compatible(ids))

    def test_complete_fixture_records(self):
        self.assertTrue(dataset_annotation_states_compatible(_wold_record()))
        # The complete IDS fixture of ticket #78 predates this rule only in spirit: it already
        # has the pinned pattern.
        self.assertTrue(dataset_annotation_states_compatible(_ids_record()))

    def test_is_not_part_of_other_checks(self):
        crossed = _changed(_ids_record, borrowed_state="blank")
        self.assertTrue(attestation_structure_valid(crossed))
        self.assertTrue(dataset_lookup_state_compatible(crossed))
        self.assertFalse(dataset_annotation_states_compatible(crossed))

    def test_input_is_left_alone(self):
        for make in (_ann_wold, _ann_ids):
            record = make()
            before = copy.deepcopy(record)
            dataset_annotation_states_compatible(record)
            self.assertEqual(record, before)



from phono_attestation import dataset_original_script_state_compatible  # noqa: E402

_SCALAR_STATES = ("present", "blank", "column_absent", "not_fetched", "join_failed")


class DatasetOriginalScriptState(unittest.TestCase):
    def test_every_scalar_state_for_both_datasets(self):
        expected = {"wold": {"present", "blank"}, "ids": {"column_absent"}}
        for dataset, good in expected.items():
            for state in _SCALAR_STATES:
                with self.subTest(dataset=dataset, state=state):
                    record = {"dataset": dataset, "original_script_state": state}
                    self.assertIs(dataset_original_script_state_compatible(record), state in good)

    def test_missing_keys_fail(self):
        for record in ({}, {"dataset": "wold"}, {"dataset": "ids"},
                       {"original_script_state": "blank"},
                       {"original_script_state": "column_absent"},
                       {"dataset": "wold", "original_script": "x"},
                       {"dataset": "wold", "Original_script_state": "blank"}):
            with self.subTest(record=record):
                self.assertFalse(dataset_original_script_state_compatible(record))

    def test_malformed_labels_fail(self):
        class Label(str):
            pass
        for bad in (None, 0, True, b"blank", ["blank"], ("blank",), Label("blank"), "", "Blank",
                    "blank ", " present", "matched", "lookup_empty", "table_not_fetched",
                    "column absent", "absent"):
            for dataset in ("wold", "ids"):
                with self.subTest(dataset=dataset, state=repr(bad)):
                    self.assertFalse(dataset_original_script_state_compatible(
                        {"dataset": dataset, "original_script_state": bad}))
        self.assertFalse(dataset_original_script_state_compatible(
            {"dataset": "ids", "original_script_state": Label("column_absent")}))

    def test_unknown_or_malformed_datasets_fail(self):
        class Name(str):
            pass
        for dataset in ("", "WOLD", "Ids", " wold", "ids ", "uralex", None, 0, b"wold", ["ids"],
                        Name("wold"), Name("ids")):
            for state in _SCALAR_STATES:
                with self.subTest(dataset=repr(dataset), state=state):
                    self.assertFalse(dataset_original_script_state_compatible(
                        {"dataset": dataset, "original_script_state": state}))

    def test_non_mappings_fail(self):
        for value in (None, "", "wold", 0, 1.5, True, [], ["dataset", "original_script_state"],
                      ("wold", "blank"), {"dataset", "original_script_state"},
                      [("dataset", "wold"), ("original_script_state", "blank")]):
            with self.subTest(value=type(value).__name__):
                self.assertFalse(dataset_original_script_state_compatible(value))

    def test_values_and_unrelated_fields_are_ignored(self):
        # The text need not fit its state here, and no other state or field is read.
        self.assertTrue(dataset_original_script_state_compatible(
            {"dataset": "wold", "original_script_state": "present", "original_script": None,
             "form_state": "join_failed", "cognacy_state": "present", "revision": 3,
             "note": object()}))
        self.assertTrue(dataset_original_script_state_compatible(
            {"dataset": "ids", "original_script_state": "column_absent",
             "original_script": "ถ้วย", "borrowed_state": "present",
             "source_rows_state": "matched"}))
        self.assertFalse(dataset_original_script_state_compatible(
            {"dataset": "ids", "original_script_state": "blank", "original_script": None}))
        self.assertFalse(dataset_original_script_state_compatible(
            {"dataset": "wold", "original_script_state": "column_absent", "original_script": None}))

    def test_complete_fixture_records(self):
        self.assertTrue(dataset_original_script_state_compatible(_wold_record()))
        self.assertTrue(dataset_original_script_state_compatible(_ids_record()))

    def test_is_not_part_of_other_checks(self):
        crossed = _changed(_ids_record, original_script_state="blank")
        self.assertTrue(attestation_structure_valid(crossed))
        self.assertTrue(dataset_lookup_state_compatible(crossed))
        self.assertTrue(dataset_annotation_states_compatible(crossed))
        self.assertFalse(dataset_original_script_state_compatible(crossed))

    def test_input_is_left_alone(self):
        for make in (_wold_record, _ids_record):
            record = make()
            before = copy.deepcopy(record)
            dataset_original_script_state_compatible(record)
            self.assertEqual(record, before)



from phono_attestation import dataset_states_compatible  # noqa: E402

_COMPAT_KEYS = ("dataset", "source_rows_state", "borrowed_state", "calqued_state", "age_state",
                "loan_state", "cognacy_state", "original_script_state")


def _compat(ds, /, **changes):
    """Only the eight labels the three checks read, written out for each dataset."""
    if ds == "wold":
        record = {"dataset": "wold", "source_rows_state": "matched",
                  "borrowed_state": "present", "calqued_state": "blank", "age_state": "blank",
                  "loan_state": "blank", "cognacy_state": "column_absent",
                  "original_script_state": "blank"}
    else:
        record = {"dataset": "ids", "source_rows_state": "table_not_fetched",
                  "borrowed_state": "column_absent", "calqued_state": "column_absent",
                  "age_state": "column_absent", "loan_state": "blank",
                  "cognacy_state": "blank", "original_script_state": "column_absent"}
    for key, value in changes.items():
        if value is KeyError:
            del record[key]
        else:
            record[key] = value
    return record


class DatasetStatesTogether(unittest.TestCase):
    def test_valid_examples_for_both_datasets(self):
        self.assertTrue(dataset_states_compatible(_compat("wold")))
        self.assertTrue(dataset_states_compatible(_compat("ids")))
        self.assertTrue(dataset_states_compatible(_compat(
            "wold", source_rows_state="lookup_empty", borrowed_state="blank",
            loan_state="present", original_script_state="present")))
        self.assertTrue(dataset_states_compatible(_wold_record()))
        self.assertTrue(dataset_states_compatible(_ids_record()))

    def test_each_helper_failing_alone_gives_false(self):
        helpers = {"lookup": dataset_lookup_state_compatible,
                   "annotation": dataset_annotation_states_compatible,
                   "script": dataset_original_script_state_compatible}
        cases = {
            "wold": {"lookup": dict(source_rows_state="table_not_fetched"),
                     "annotation": dict(cognacy_state="blank"),
                     "script": dict(original_script_state="column_absent")},
            "ids": {"lookup": dict(source_rows_state="lookup_empty"),
                    "annotation": dict(loan_state="present"),
                    "script": dict(original_script_state="blank")},
        }
        for ds, changes in cases.items():
            for name, change in changes.items():
                with self.subTest(dataset=ds, failing=name):
                    record = _compat(ds, **change)
                    for other, helper in helpers.items():
                        self.assertIs(helper(record), other != name)
                    self.assertFalse(dataset_states_compatible(record))

    def test_each_missing_key_gives_false(self):
        for ds in ("wold", "ids"):
            for key in _COMPAT_KEYS:
                with self.subTest(dataset=ds, dropped=key):
                    self.assertFalse(dataset_states_compatible(_compat(ds, **{key: KeyError})))
        self.assertFalse(dataset_states_compatible({}))

    def test_malformed_inputs_give_false(self):
        class Label(str):
            pass
        for ds in ("wold", "ids"):
            for key in _COMPAT_KEYS:
                for bad in (None, 0, True, b"blank", ["blank"], Label(_compat(ds)[key]), "",
                            "Blank", "blank ", "no such label"):
                    with self.subTest(dataset=ds, key=key, value=repr(bad)):
                        self.assertFalse(dataset_states_compatible(_compat(ds, **{key: bad})))
        for dataset in ("uralex", "WOLD", " ids"):
            for ds in ("wold", "ids"):
                self.assertFalse(dataset_states_compatible(_compat(ds, dataset=dataset)))
        for value in (None, "", "wold", 0, 2.5, True, [], list(_COMPAT_KEYS), tuple(_COMPAT_KEYS),
                      set(_COMPAT_KEYS), list(_compat("wold").items())):
            with self.subTest(value=type(value).__name__):
                self.assertFalse(dataset_states_compatible(value))

    def test_the_two_patterns_do_not_cross(self):
        self.assertFalse(dataset_states_compatible(_compat("wold", dataset="ids")))
        self.assertFalse(dataset_states_compatible(_compat("ids", dataset="wold")))

    def test_unrelated_keys_and_values_are_ignored(self):
        # No structural validation: the containers, texts, revision and the states the three
        # checks do not read may be anything.
        wold = _compat("wold", source_rows=None, borrowed=None, original_script=7,
                       comment_state="not a state", form_state="join_failed",
                       revision="nope", record_id=None, note=object())
        ids = _compat("ids", source_rows=[{"x": 1}], loan="yes", parameter_join="other",
                      value_state=3, etymon_id=1)
        self.assertTrue(dataset_states_compatible(wold))
        self.assertTrue(dataset_states_compatible(ids))
        self.assertFalse(attestation_structure_valid(wold))
        self.assertFalse(attestation_structure_valid(ids))

    def test_structure_and_compatibility_are_separate(self):
        crossed = _changed(_ids_record, borrowed_state="blank")
        self.assertTrue(attestation_structure_valid(crossed))
        self.assertFalse(dataset_states_compatible(crossed))

    def test_is_exactly_the_three_helpers(self):
        three = (dataset_lookup_state_compatible, dataset_annotation_states_compatible,
                 dataset_original_script_state_compatible)
        for record in (_compat("wold"), _compat("ids"), _compat("wold", age_state="column_absent"),
                       _compat("ids", source_rows_state="matched"),
                       _compat("ids", original_script_state=KeyError),
                       _compat("wold", dataset="ids"), _wold_record(), _ids_record(), {}):
            self.assertIs(dataset_states_compatible(record), all(check(record) for check in three))

    def test_input_is_left_alone(self):
        for ds in ("wold", "ids"):
            record = _compat(ds)
            before = copy.deepcopy(record)
            dataset_states_compatible(record)
            self.assertEqual(record, before)



from phono_attestation import attestation_record_valid  # noqa: E402


class AttestationRecord(unittest.TestCase):
    def test_complete_records_of_both_datasets_pass(self):
        self.assertTrue(attestation_record_valid(_wold_record()))
        self.assertTrue(attestation_record_valid(_ids_record()))
        self.assertTrue(attestation_record_valid(
            _changed(_wold_record, source_rows_state="lookup_empty", source_rows=[])))

    def test_structure_failing_alone_gives_false(self):
        # The eight dataset labels stay as pinned; one structural part is broken.
        for make, change in ((_wold_record, dict(form=None)),
                             (_wold_record, dict(record_id="wold:" + _W + ":Other-1")),
                             (_wold_record, dict(source_rows=[])),
                             (_wold_record, dict(parameter_join="no_row")),
                             (_ids_record, dict(comment=None)),
                             (_ids_record, dict(form_row_number=0)),
                             (_ids_record, dict(source_rows=[])),
                             (_ids_record, dict(language_id=" "))):
            with self.subTest(dataset=make()["dataset"], change=change):
                record = _changed(make, **change)
                self.assertFalse(attestation_structure_valid(record))
                self.assertTrue(dataset_states_compatible(record))
                self.assertFalse(attestation_record_valid(record))

    def test_dataset_compatibility_failing_alone_gives_false(self):
        # Structurally sound records whose labels do not go with their dataset.
        rows = _wold_record()["source_rows"]
        for make, change in ((_ids_record, dict(source_rows_state="matched", source_rows=rows)),
                             (_ids_record, dict(source_rows_state="lookup_empty", source_rows=[])),
                             (_ids_record, dict(borrowed_state="blank")),
                             (_ids_record, dict(loan_state="present", loan="x")),
                             (_ids_record, dict(original_script_state="blank")),
                             (_wold_record, dict(source_rows_state="table_not_fetched", source_rows=None)),
                             (_wold_record, dict(cognacy_state="blank")),
                             (_wold_record, dict(age_state="column_absent")),
                             (_wold_record, dict(original_script_state="column_absent"))):
            with self.subTest(dataset=make()["dataset"], change=change):
                record = _changed(make, **change)
                self.assertTrue(attestation_structure_valid(record))
                self.assertFalse(dataset_states_compatible(record))
                self.assertFalse(attestation_record_valid(record))

    def test_each_missing_key_gives_false(self):
        for make in (_wold_record, _ids_record):
            for key in make():
                with self.subTest(dataset=make()["dataset"], dropped=key):
                    self.assertFalse(attestation_record_valid(_changed(make, **{key: KeyError})))
        self.assertFalse(attestation_record_valid({}))

    def test_malformed_inputs_give_false(self):
        for value in (None, "", "wold", 0, 2.5, True, [], [_wold_record()], tuple(_ids_record()),
                      set(_wold_record()), list(_wold_record().items())):
            with self.subTest(value=type(value).__name__):
                self.assertFalse(attestation_record_valid(value))
        self.assertFalse(attestation_record_valid(dict.fromkeys(_wold_record())))
        for make in (_wold_record, _ids_record):
            for key, bad in (("dataset", "uralex"), ("dataset", None), ("revision", "abc"),
                             ("source_rows_state", 3), ("cognacy_state", ["blank"]),
                             ("original_script_state", b"blank"), ("form_state", "maybe")):
                with self.subTest(dataset=make()["dataset"], key=key, value=repr(bad)):
                    self.assertFalse(attestation_record_valid(_changed(make, **{key: bad})))

    def test_extra_keys_are_ignored(self):
        for make in (_wold_record, _ids_record):
            record = _changed(make, note="x", etymon_id=3, eligibility=None, other_state="present")
            self.assertTrue(attestation_record_valid(record))

    def test_is_exactly_both_helpers(self):
        for record in (_wold_record(), _ids_record(), _changed(_wold_record, form=None),
                       _changed(_ids_record, borrowed_state="blank"),
                       _changed(_ids_record, dataset="wold"), _changed(_wold_record, age=KeyError),
                       _compat("wold"), _compat("ids"), {}):
            self.assertIs(attestation_record_valid(record),
                          attestation_structure_valid(record) and dataset_states_compatible(record))

    def test_helpers_are_unchanged_by_it(self):
        crossed = _changed(_ids_record, borrowed_state="blank")
        self.assertTrue(attestation_structure_valid(crossed))
        self.assertTrue(dataset_states_compatible(_compat("ids")))
        self.assertFalse(attestation_structure_valid(_compat("ids")))

    def test_input_is_left_alone(self):
        for make in (_wold_record, _ids_record):
            record = make()
            before = copy.deepcopy(record)
            attestation_record_valid(record)
            self.assertEqual(record, before)


if __name__ == "__main__":
    unittest.main()
