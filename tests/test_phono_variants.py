"""Synthetic fixtures only. Run from the repository root:
python -m unittest tests.test_phono_variants -v"""
import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src"))
from phono_variants import confirmed_groups, etymon_ids_for_record, members_of_etymon, pending_record_ids  # noqa: E402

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



from phono_variants import record_state  # noqa: E402


class RecordState(unittest.TestCase):
    def test_the_six_worked_records_through_the_collector(self):
        expected = {R1: "resolved", R2: "resolved", R3: "resolved", R4: "resolved",
                    R5: "unassigned", R6: "conflicting"}
        for record_id, want in expected.items():
            with self.subTest(record=record_id):
                self.assertEqual(record_state(etymon_ids_for_record(record_id, EXAMPLE_LINKS)), want)

    def test_only_the_three_strings_are_returned(self):
        seen = {record_state(etymon_ids_for_record(r, EXAMPLE_LINKS)) for r in (R1, R2, R3, R4, R5, R6)}
        self.assertEqual(seen, {"unassigned", "resolved", "conflicting"})
        for value in seen:
            self.assertIs(type(value), str)

    def test_repeated_identical_links_do_not_make_a_conflict(self):
        links = [(R3, K), (R3, K), (R3, K), (R3, K)]
        self.assertEqual(record_state(etymon_ids_for_record(R3, links)), "resolved")
        self.assertEqual(record_state(etymon_ids_for_record(R1, EXAMPLE_LINKS)), "resolved")
        self.assertEqual(record_state(etymon_ids_for_record(R6, [(R6, K), (R6, M), (R6, K), (R6, M)])),
                         "conflicting")

    def test_three_or_more_distinct_ids_are_conflicting(self):
        for ids in (frozenset({K, M, "ety:Z900"}), frozenset({K, M, "ety:Z900", "ety:Q111"}),
                    frozenset("ety:%d" % n for n in range(25))):
            with self.subTest(count=len(ids)):
                self.assertEqual(record_state(ids), "conflicting")
        links = [(R6, K), (R6, M), (R6, "ety:Z900"), (R6, K)]
        self.assertEqual(record_state(etymon_ids_for_record(R6, links)), "conflicting")

    def test_sizes_zero_one_two(self):
        self.assertEqual(record_state(frozenset()), "unassigned")
        self.assertEqual(record_state(frozenset({K})), "resolved")
        self.assertEqual(record_state(frozenset({K, M})), "conflicting")

    def test_labels_are_opaque(self):
        # Whatever the one ID looks like, one ID is resolved; near-identical strings are two.
        for one in ("", " ", "unassigned", "conflicting", "resolved", "ety:k7q2", "ünï:cödé", R1,
                    "a,b", "ety:K7Q2|ety:M41X"):
            with self.subTest(etymon_id=repr(one)):
                self.assertEqual(record_state(frozenset({one})), "resolved")
        self.assertEqual(record_state(frozenset({"ety:K7Q2", "ety:k7q2"})), "conflicting")
        self.assertEqual(record_state(frozenset({"ety:K7Q2", "ety:K7Q2 "})), "conflicting")
        self.assertEqual(record_state(frozenset({"", " "})), "conflicting")

    def test_no_id_is_chosen_and_input_is_left_alone(self):
        ids = frozenset({K, M})
        self.assertNotIn(record_state(ids), ids)
        self.assertEqual(ids, frozenset({K, M}))
        self.assertEqual(record_state(frozenset({"resolved"})), "resolved")
        self.assertEqual(record_state(frozenset({"resolved", "unassigned"})), "conflicting")

    def test_the_collector_is_unchanged(self):
        self.assertEqual(etymon_ids_for_record(R6, EXAMPLE_LINKS), frozenset({K, M}))
        self.assertEqual(etymon_ids_for_record(R5, EXAMPLE_LINKS), frozenset())


# E(r) for the six records of the worked example, as a mapping (the input of step 4).
EXAMPLE_SETS = {
    R1: frozenset({K}), R2: frozenset({K}), R3: frozenset({K}),
    R4: frozenset({M}), R5: frozenset(), R6: frozenset({K, M}),
}


class MembersOfEtymon(unittest.TestCase):
    def test_worked_example_groups(self):
        self.assertEqual(members_of_etymon(K, EXAMPLE_SETS), frozenset({R1, R2, R3}))
        self.assertEqual(members_of_etymon(M, EXAMPLE_SETS), frozenset({R4}))

    def test_agrees_with_sets_built_from_the_example_links(self):
        sets = {r: etymon_ids_for_record(r, EXAMPLE_LINKS) for r in (R1, R2, R3, R4, R5, R6)}
        self.assertEqual(sets, EXAMPLE_SETS)
        self.assertEqual(members_of_etymon(K, sets), frozenset({R1, R2, R3}))

    def test_singleton_group_is_kept(self):
        got = members_of_etymon(M, EXAMPLE_SETS)
        self.assertEqual(got, frozenset({R4}))
        self.assertEqual(len(got), 1)

    def test_absent_etymon_gives_empty_frozenset(self):
        got = members_of_etymon("ety:ZZZZ", EXAMPLE_SETS)
        self.assertEqual(got, frozenset())
        self.assertIsInstance(got, frozenset)
        self.assertEqual(members_of_etymon(K, {}), frozenset())

    def test_conflicting_record_containing_the_target_is_not_a_member(self):
        self.assertNotIn(R6, members_of_etymon(K, EXAMPLE_SETS))
        self.assertNotIn(R6, members_of_etymon(M, EXAMPLE_SETS))
        only_conflicts = {R1: frozenset({K, M}), R2: frozenset({M, K, "ety:Q"})}
        self.assertEqual(members_of_etymon(K, only_conflicts), frozenset())

    def test_unassigned_records_are_not_members(self):
        self.assertNotIn(R5, members_of_etymon(K, EXAMPLE_SETS))
        self.assertEqual(members_of_etymon(K, {R5: frozenset()}), frozenset())

    def test_labels_are_opaque(self):
        sets = {"r 1": frozenset({"ety:k7q2"}), "R 1": frozenset({"ety:K7Q2"}),
                "r2": frozenset({" ety:K7Q2"}), "r3": frozenset({"ety:K7Q2 "}),
                "r4": frozenset({"ety:K7Q"}), "": frozenset({"ety:K7Q2"})}
        self.assertEqual(members_of_etymon("ety:K7Q2", sets), frozenset({"R 1", ""}))
        self.assertEqual(members_of_etymon("ety:k7q2", sets), frozenset({"r 1"}))
        self.assertEqual(members_of_etymon("", {"a": frozenset({""}), "b": frozenset({"x"})}), frozenset({"a"}))

    def test_order_independent(self):
        items = list(EXAMPLE_SETS.items())
        want = members_of_etymon(K, EXAMPLE_SETS)
        for order in (items, items[::-1], items[3:] + items[:3]):
            with self.subTest(first=order[0][0]):
                self.assertEqual(members_of_etymon(K, dict(order)), want)

    def test_returns_frozenset_and_leaves_input_unchanged(self):
        sets = dict(EXAMPLE_SETS)
        before = dict(sets)
        got = members_of_etymon(K, sets)
        self.assertIsInstance(got, frozenset)
        self.assertEqual(sets, before)
        self.assertEqual(list(sets), list(before))


class ConfirmedGroups(unittest.TestCase):
    def test_worked_example(self):
        got = confirmed_groups(EXAMPLE_SETS)
        self.assertEqual(got, {K: frozenset({R1, R2, R3}), M: frozenset({R4})})
        self.assertIsInstance(got, dict)
        for members in got.values():
            self.assertIsInstance(members, frozenset)

    def test_empty_input_gives_empty_dict(self):
        self.assertEqual(confirmed_groups({}), {})

    def test_conflict_only_and_unassigned_only_inputs_give_no_groups(self):
        self.assertEqual(confirmed_groups({R1: frozenset({K, M}), R2: frozenset({M, K})}), {})
        self.assertEqual(confirmed_groups({R5: frozenset()}), {})
        self.assertEqual(confirmed_groups({R5: frozenset(), R6: frozenset({K, M})}), {})

    def test_etymon_named_only_by_conflicts_gets_no_entry(self):
        sets = {R1: frozenset({K}), R6: frozenset({K, M})}
        got = confirmed_groups(sets)
        self.assertEqual(got, {K: frozenset({R1})})
        self.assertNotIn(M, got)

    def test_singleton_groups_are_kept(self):
        sets = {R1: frozenset({K}), R4: frozenset({M}), R2: frozenset({"ety:Q"})}
        got = confirmed_groups(sets)
        self.assertEqual(got, {K: frozenset({R1}), M: frozenset({R4}), "ety:Q": frozenset({R2})})

    def test_no_group_is_empty(self):
        for sets in (EXAMPLE_SETS, {}, {R6: frozenset({K, M})}, {R1: frozenset({K})}):
            with self.subTest(n=len(sets)):
                for members in confirmed_groups(sets).values():
                    self.assertTrue(members)

    def test_groups_are_disjoint_and_hold_exactly_the_resolved_records(self):
        got = confirmed_groups(EXAMPLE_SETS)
        seen = [r for members in got.values() for r in members]
        self.assertEqual(len(seen), len(set(seen)))
        self.assertEqual(set(seen), {R1, R2, R3, R4})
        self.assertNotIn(R5, seen)
        self.assertNotIn(R6, seen)

    def test_agrees_with_members_of_etymon(self):
        got = confirmed_groups(EXAMPLE_SETS)
        for etymon_id in (K, M, "ety:ZZZZ"):
            with self.subTest(etymon=etymon_id):
                members = members_of_etymon(etymon_id, EXAMPLE_SETS)
                if members:
                    self.assertEqual(got[etymon_id], members)
                else:
                    self.assertNotIn(etymon_id, got)

    def test_labels_are_opaque(self):
        sets = {"a": frozenset({"ety:K7Q2"}), "A": frozenset({"ety:k7q2"}),
                "b": frozenset({" ety:K7Q2"}), "c": frozenset({"ety:K7Q2"}), "": frozenset({""})}
        self.assertEqual(confirmed_groups(sets), {
            "ety:K7Q2": frozenset({"a", "c"}), "ety:k7q2": frozenset({"A"}),
            " ety:K7Q2": frozenset({"b"}), "": frozenset({""})})

    def test_order_independent(self):
        items = list(EXAMPLE_SETS.items())
        want = confirmed_groups(EXAMPLE_SETS)
        for order in (items[::-1], items[2:] + items[:2]):
            with self.subTest(first=order[0][0]):
                self.assertEqual(confirmed_groups(dict(order)), want)

    def test_input_unchanged_and_result_is_new(self):
        sets = dict(EXAMPLE_SETS)
        before = dict(sets)
        got = confirmed_groups(sets)
        self.assertEqual(sets, before)
        self.assertEqual(list(sets), list(before))
        self.assertIsNot(got, sets)
        got[K] = frozenset()
        self.assertEqual(confirmed_groups(sets)[K], frozenset({R1, R2, R3}))


class PendingRecordIds(unittest.TestCase):
    def _assert_partition(self, sets):
        pending = pending_record_ids(sets)
        grouped = [r for members in confirmed_groups(sets).values() for r in members]
        self.assertEqual(len(grouped), len(set(grouped)))
        self.assertEqual(pending & set(grouped), frozenset())
        self.assertEqual(pending | set(grouped), set(sets))
        self.assertEqual(len(pending) + len(grouped), len(sets))

    def test_worked_example(self):
        got = pending_record_ids(EXAMPLE_SETS)
        self.assertEqual(got, frozenset({R5, R6}))
        self.assertIsInstance(got, frozenset)

    def test_empty_input(self):
        got = pending_record_ids({})
        self.assertEqual(got, frozenset())
        self.assertIsInstance(got, frozenset)

    def test_fully_resolved_input_has_nothing_pending(self):
        sets = {R1: frozenset({K}), R2: frozenset({K}), R4: frozenset({M})}
        self.assertEqual(pending_record_ids(sets), frozenset())

    def test_all_pending(self):
        sets = {R5: frozenset(), R6: frozenset({K, M}), R1: frozenset({M, K, "ety:Q"}), R2: frozenset()}
        self.assertEqual(pending_record_ids(sets), frozenset({R5, R6, R1, R2}))
        self.assertEqual(confirmed_groups(sets), {})

    def test_unassigned_and_conflicting_are_both_pending(self):
        self.assertEqual(pending_record_ids({R5: frozenset()}), frozenset({R5}))
        self.assertEqual(pending_record_ids({R6: frozenset({K, M})}), frozenset({R6}))

    def test_labels_are_opaque(self):
        sets = {"a": frozenset(), "A": frozenset({"x"}), " a": frozenset({"x", "X"}),
                "": frozenset(), "b ": frozenset({"x ", "x"})}
        self.assertEqual(pending_record_ids(sets), frozenset({"a", " a", "", "b "}))

    def test_order_independent(self):
        items = list(EXAMPLE_SETS.items())
        want = pending_record_ids(EXAMPLE_SETS)
        for order in (items[::-1], items[4:] + items[:4]):
            with self.subTest(first=order[0][0]):
                self.assertEqual(pending_record_ids(dict(order)), want)

    def test_pending_and_groups_partition_the_input_exactly_once(self):
        cases = (EXAMPLE_SETS, {}, {R1: frozenset({K})}, {R5: frozenset()},
                 {R6: frozenset({K, M})}, {R1: frozenset({K}), R6: frozenset({K, M}), R5: frozenset()},
                 {R1: frozenset({K}), R2: frozenset({M}), R3: frozenset({K}), R4: frozenset({K, M})})
        for sets in cases:
            with self.subTest(n=len(sets)):
                self._assert_partition(sets)

    def test_input_unchanged(self):
        sets = dict(EXAMPLE_SETS)
        before = dict(sets)
        pending_record_ids(sets)
        self.assertEqual(sets, before)
        self.assertEqual(list(sets), list(before))


ALL_RECORDS = (R1, R2, R3, R4, R5, R6)


def _pipeline(record_ids, links):
    """Compose the helpers: links -> per-record sets -> confirmed groups and pending IDs."""
    links = list(links)
    sets = {r: etymon_ids_for_record(r, links) for r in record_ids}
    return sets, confirmed_groups(sets), pending_record_ids(sets)


class FullContractOnSyntheticLinks(unittest.TestCase):
    # Expected values are written out here by hand from docs/phono/variant_groups.md.
    GROUPS = {K: frozenset({R1, R2, R3}), M: frozenset({R4})}
    PENDING = frozenset({R5, R6})
    GROUPS_AFTER = {K: frozenset({R1, R2, R3}), M: frozenset({R4, R6})}
    PENDING_AFTER = frozenset({R5})

    def _assert_partition(self, record_ids, groups, pending, n_grouped, n_pending):
        grouped = [r for members in groups.values() for r in members]
        self.assertEqual(len(grouped), n_grouped)
        self.assertEqual(len(set(grouped)), n_grouped)
        self.assertEqual(len(pending), n_pending)
        self.assertEqual(set(grouped) & pending, set())
        self.assertEqual(set(grouped) | pending, set(record_ids))
        self.assertEqual(n_grouped + n_pending, len(record_ids))
        for members in groups.values():
            self.assertTrue(members)

    def test_worked_example_end_to_end(self):
        sets, groups, pending = _pipeline(ALL_RECORDS, EXAMPLE_LINKS)
        self.assertEqual(sets, {R1: frozenset({K}), R2: frozenset({K}), R3: frozenset({K}),
                                R4: frozenset({M}), R5: frozenset(), R6: frozenset({K, M})})
        self.assertEqual(groups, self.GROUPS)
        self.assertEqual(pending, self.PENDING)
        self._assert_partition(ALL_RECORDS, groups, pending, 4, 2)
        self.assertEqual(len(groups), 2)

    def test_repeated_links_change_nothing(self):
        for links in (EXAMPLE_LINKS * 3, EXAMPLE_LINKS + [(R1, K), (R4, M), (R6, M), (R6, K)]):
            with self.subTest(rows=len(links)):
                _, groups, pending = _pipeline(ALL_RECORDS, links)
                self.assertEqual(groups, self.GROUPS)
                self.assertEqual(pending, self.PENDING)
                self._assert_partition(ALL_RECORDS, groups, pending, 4, 2)
                self.assertEqual(len(groups), 2)

    def test_reordered_links_and_records_change_nothing(self):
        orders = (EXAMPLE_LINKS[::-1], EXAMPLE_LINKS[3:] + EXAMPLE_LINKS[:3], sorted(EXAMPLE_LINKS))
        for links in orders:
            for records in (ALL_RECORDS, ALL_RECORDS[::-1]):
                with self.subTest(first_link=links[0], first_record=records[0]):
                    _, groups, pending = _pipeline(records, links)
                    self.assertEqual(groups, self.GROUPS)
                    self.assertEqual(pending, self.PENDING)
                    self._assert_partition(records, groups, pending, 4, 2)

    def test_links_given_as_a_one_pass_iterator(self):
        sets = {r: etymon_ids_for_record(r, iter(EXAMPLE_LINKS)) for r in ALL_RECORDS}
        self.assertEqual(confirmed_groups(sets), self.GROUPS)
        self.assertEqual(pending_record_ids(sets), self.PENDING)

    def test_withdrawing_the_conflicting_link_of_r6(self):
        # The contract: a reviewer settles r6 for ety:M41X by withdrawing its other link.
        before_links = list(EXAMPLE_LINKS)
        after_links = [link for link in EXAMPLE_LINKS if link != (R6, K)]
        self.assertEqual(len(before_links) - len(after_links), 1)

        _, groups, pending = _pipeline(ALL_RECORDS, before_links)
        self.assertEqual(groups, self.GROUPS)
        self.assertEqual(pending, self.PENDING)
        self._assert_partition(ALL_RECORDS, groups, pending, 4, 2)
        self.assertEqual(len(groups), 2)

        sets, groups, pending = _pipeline(ALL_RECORDS, after_links)
        self.assertEqual(sets[R6], frozenset({M}))
        self.assertEqual(groups, self.GROUPS_AFTER)
        self.assertEqual(groups[K], frozenset({R1, R2, R3}))
        self.assertEqual(pending, self.PENDING_AFTER)
        self._assert_partition(ALL_RECORDS, groups, pending, 5, 1)
        self.assertEqual(len(groups), 2)
        self.assertEqual(before_links, EXAMPLE_LINKS)

    def test_withdrawal_result_is_the_same_with_repeats_and_reordering(self):
        after = [link for link in EXAMPLE_LINKS if link != (R6, K)]
        for links in (after[::-1], after * 2, sorted(after)):
            with self.subTest(rows=len(links), first=links[0]):
                _, groups, pending = _pipeline(ALL_RECORDS[::-1], links)
                self.assertEqual(groups, self.GROUPS_AFTER)
                self.assertEqual(pending, self.PENDING_AFTER)
                self._assert_partition(ALL_RECORDS, groups, pending, 5, 1)

    def test_link_to_a_record_outside_the_records_creates_nothing(self):
        stray = "wold:" + _REV + ":Epsilonic-7-12-1"
        _, groups, pending = _pipeline(ALL_RECORDS, EXAMPLE_LINKS + [(stray, K), (stray, "ety:NEW")])
        self.assertEqual(groups, self.GROUPS)
        self.assertEqual(pending, self.PENDING)
        self.assertNotIn("ety:NEW", groups)
        self._assert_partition(ALL_RECORDS, groups, pending, 4, 2)


if __name__ == "__main__":
    unittest.main()
