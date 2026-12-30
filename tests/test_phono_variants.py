"""Synthetic fixtures only. Run from the repository root:
python -m unittest tests.test_phono_variants -v"""
import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src"))
from phono_variants import etymon_ids_for_record  # noqa: E402

_REV = "0000000000000000000000000000000000000000"
R1 = "wold:" + _REV + ":Alphish-7-12-1"
R2 = "wold:" + _REV + ":Alphish-7-12-2"
R3 = "wold:" + _REV + ":Betan-7-12-1"
R4 = "wold:" + _REV + ":Gammic-7-12-1"
R5 = "wold:" + _REV + ":Deltan-7-12-1"
R6 = "wold:" + _REV + ":Deltan-7-12-2"
K = "ety:K7Q2"
M = "ety:M41X"

# The eight link rows of the worked example in docs/phono/variant_groups.md, in its order.
EXAMPLE_LINKS = [(R1, K), (R2, K), (R3, K), (R3, K), (R4, M), (R6, K), (R6, M), (R1, K)]


class EtymonIdsForRecord(unittest.TestCase):
    def test_all_six_example_records(self):
        expected = {R1: {K}, R2: {K}, R3: {K}, R4: {M}, R5: set(), R6: {K, M}}
        for record_id, want in expected.items():
            with self.subTest(record=record_id):
                got = etymon_ids_for_record(record_id, EXAMPLE_LINKS)
                self.assertEqual(got, frozenset(want))
                self.assertIsInstance(got, frozenset)

    def test_duplicates_count_once(self):
        self.assertEqual(etymon_ids_for_record(R3, [(R3, K), (R3, K), (R3, K)]), frozenset({K}))
        self.assertEqual(len(etymon_ids_for_record(R1, EXAMPLE_LINKS)), 1)
        self.assertEqual(etymon_ids_for_record(R6, [(R6, K), (R6, M), (R6, K), (R6, M)]),
                         frozenset({K, M}))

    def test_conflicting_ids_are_all_kept(self):
        links = [(R6, K), (R6, M), (R6, "ety:Z900")]
        self.assertEqual(etymon_ids_for_record(R6, links), frozenset({K, M, "ety:Z900"}))

    def test_order_does_not_matter(self):
        reversed_links = list(reversed(EXAMPLE_LINKS))
        shuffled = [EXAMPLE_LINKS[i] for i in (6, 2, 7, 0, 5, 3, 1, 4)]
        for record_id in (R1, R2, R3, R4, R5, R6):
            with self.subTest(record=record_id):
                want = etymon_ids_for_record(record_id, EXAMPLE_LINKS)
                self.assertEqual(etymon_ids_for_record(record_id, reversed_links), want)
                self.assertEqual(etymon_ids_for_record(record_id, shuffled), want)

    def test_ids_are_opaque(self):
        # No trimming, case folding or parsing: near-identical strings are different IDs.
        links = [("rec-A", "ety:k7q2"), ("rec-A", "ety:K7Q2"), ("rec-A", " ety:K7Q2"),
                 ("rec-A", "ety:K7Q2 "), ("rec-a", "ety:LOWER"), (" rec-A", "ety:SPACE"),
                 ("rec-A:1", "ety:SUFFIX"), ("rec-", "ety:PREFIX"), ("", "ety:EMPTY"),
                 ("rec-A", ""), ("rec-A", "ünï:cödé"), ("rec-A", "wold:x:y")]
        self.assertEqual(etymon_ids_for_record("rec-A", links),
                         frozenset({"ety:k7q2", "ety:K7Q2", " ety:K7Q2", "ety:K7Q2 ", "",
                                    "ünï:cödé", "wold:x:y"}))
        self.assertEqual(etymon_ids_for_record("rec-a", links), frozenset({"ety:LOWER"}))
        self.assertEqual(etymon_ids_for_record(" rec-A", links), frozenset({"ety:SPACE"}))
        self.assertEqual(etymon_ids_for_record("", links), frozenset({"ety:EMPTY"}))
        self.assertEqual(etymon_ids_for_record("rec", links), frozenset())

    def test_an_etymon_id_equal_to_a_record_id_is_still_an_etymon_id(self):
        self.assertEqual(etymon_ids_for_record(R1, [(R1, R2), (R2, R1)]), frozenset({R2}))

    def test_unrelated_links_are_ignored(self):
        links = [(R2, K), (R3, K), (R4, M), ("ids:" + _REV + ":555-1-100-1", "ety:Q000")]
        self.assertEqual(etymon_ids_for_record(R1, links), frozenset())
        self.assertEqual(etymon_ids_for_record(R5, EXAMPLE_LINKS), frozenset())
        self.assertEqual(etymon_ids_for_record(R4, EXAMPLE_LINKS + [(R1, "ety:OTHER")]),
                         frozenset({M}))

    def test_empty_input(self):
        for empty in ([], (), set(), frozenset(), iter(()), {}.items()):
            with self.subTest(kind=type(empty).__name__):
                self.assertEqual(etymon_ids_for_record(R1, empty), frozenset())

    def test_one_pass_iterable(self):
        def rows():
            for row in EXAMPLE_LINKS:
                yield row
        self.assertEqual(etymon_ids_for_record(R6, rows()), frozenset({K, M}))
        self.assertEqual(etymon_ids_for_record(R3, iter(EXAMPLE_LINKS)), frozenset({K}))
        self.assertEqual(etymon_ids_for_record(R5, (row for row in EXAMPLE_LINKS)), frozenset())
        once = iter(EXAMPLE_LINKS)
        self.assertEqual(etymon_ids_for_record(R1, once), frozenset({K}))
        self.assertEqual(list(once), [])  # read to the end, and only once

    def test_other_iterables_of_pairs(self):
        as_tuple = tuple(EXAMPLE_LINKS)
        as_set = set(EXAMPLE_LINKS)
        as_lists = [list(row) for row in EXAMPLE_LINKS]
        for links in (as_tuple, as_set, as_lists):
            with self.subTest(kind=type(links).__name__):
                self.assertEqual(etymon_ids_for_record(R6, links), frozenset({K, M}))

    def test_input_is_left_alone(self):
        links = list(EXAMPLE_LINKS)
        before = list(links)
        etymon_ids_for_record(R6, links)
        self.assertEqual(links, before)

    def test_results_for_different_records_are_independent(self):
        first = etymon_ids_for_record(R1, EXAMPLE_LINKS)
        second = etymon_ids_for_record(R4, EXAMPLE_LINKS)
        self.assertEqual(first, frozenset({K}))
        self.assertEqual(second, frozenset({M}))


if __name__ == "__main__":
    unittest.main()
