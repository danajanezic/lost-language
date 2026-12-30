# Donor-disjoint folds: the invariant for one split

Ticket: [#108](https://github.com/danajanezic/lost-language/issues/108), parent [#3](https://github.com/danajanezic/lost-language/issues/3) item 9. Written against main at `6e656d8`. It follows [attestation.md](attestation.md) (the record contract), [source_label_eligibility.md](source_label_eligibility.md) (what a source record may be used for) and [variant_groups.md](variant_groups.md) (confirmed links kept outside the records).

**One thing is defined here:** when a single evaluation split, already given, may be called donor-disjoint. Nothing else: no way of making folds, no code, no evaluation, no real data. Leakage through shared etyma is a separate invariant and is left to item 10.

## Why it matters

A test on "an unseen donor" means something only if no word of that donor was used on the other side of the split. If one donor's words sit on both sides, a model can learn that donor's sounds from one side and be rewarded for it on the other, and the result says nothing about a donor that was never seen.

## Inputs

1. **A split.** Two sets of attestation records, here called side A and side B (training and held-out, in either order). Each record is named by its `record_id`. No record is on both sides. Records that are on neither side are outside the split and are not judged.
2. **Confirmed donor links.** A separate list of rows, each `(record_id, donor_id)`, stored outside the records, as the etymon links of [variant_groups.md](variant_groups.md) are. A row is in the list only if the donor of that record was independently confirmed. `donor_id` is an opaque string: two donors are the same if and only if the strings are equal. Nothing is read from the string, and donor names are not merged or compared.

## Donor state of one record

After equal rows are counted once, let D(*r*) be the set of `donor_id` values linked to record *r*.

| D(*r*) holds | The record's donor is |
|---|---|
| exactly one donor ID | **resolved** |
| no donor ID | **unresolved** (missing) |
| two or more different donor IDs | **unresolved** (conflicting) |

For a side S, DONORS(S) is the set of the donor IDs of its resolved records.

## The invariant

A split is **donor-disjoint** if and only if both of these hold:

1. **Every record on side A and every record on side B is resolved.**
2. **DONORS(A) ∩ DONORS(B) is empty.**

If either fails, the split is **not certified donor-disjoint**. That verdict is about the split, not about the records: it does not say that a donor is shared, only that its absence has not been shown.

The etyma of the records play no part. Two records with different etyma and the same donor share a donor.

### Why an unresolved donor cannot certify disjointness

Condition 2 can only be checked for donors that are known. A record with no confirmed donor has some donor in fact, and it may be the donor of a record on the other side. A record with two confirmed donors has at most one of them right, and either may be on the other side. In both cases the intersection that matters cannot be computed, so the split cannot be certified, however clean the resolved records look. Such a record has to be left outside the split (on neither side) before the split can be called donor-disjoint. Leaving it out says nothing about what its donor is.

### Why a missing donor is not a distinct ID

It is tempting to give every record without a donor a label of its own (`unknown-1`, `unknown-2`) or one common label (`none`), and then to run condition 2 on the labels. Both are wrong.

- **A label of its own for each** asserts that every such record has a donor different from every other donor in the data. Nothing supports that. Two unlabelled words may well come from the same language, and one of them may come from a donor named on the other side. The intersection would come out empty by construction.
- **One common label** asserts the opposite, that all unlabelled words share one donor, and would force them all onto one side as if they were a known group.

A missing donor is the absence of a value, and the invariant treats it as that: the record is unresolved, and condition 1 fails while it is on either side. The same holds for the placeholder labels of the sources (`Unidentified`, a blank field), which [source_label_eligibility.md](source_label_eligibility.md) already excludes as donor labels.

## Worked examples

All record IDs, donor IDs and etymon IDs are made up. Short names stand for full record IDs of the form `wold:0000000000000000000000000000000000000000:<name>`. The etymon column is shown only to make the point of example 2; the invariant does not read it.

Confirmed donor links used in all examples:

| Record | `donor_id` | Etymon (not used) |
|---|---|---|
| r1 | `don:A3F1` | `ety:K7Q2` |
| r2 | `don:A3F1` | `ety:K7Q2` |
| r3 | `don:P9K2` | `ety:R2D6` |
| r4 | `don:T5M8` | `ety:M41X` |
| r5 | `don:T5M8` | `ety:B8W3` |
| r6 | `don:A3F1` | `ety:M41X` |
| r7 | (no row) | |
| r8 | `don:A3F1` and `don:P9K2` (two rows) | |

So r1 to r6 are resolved, r7 is unresolved (missing) and r8 is unresolved (conflicting).

### Example 1: a valid assignment

Side A = {r1, r2, r3}. Side B = {r4, r5}. Outside the split: r6, r7, r8.

- Condition 1: r1, r2, r3, r4, r5 are all resolved. Holds.
- DONORS(A) = {`don:A3F1`, `don:P9K2`}. DONORS(B) = {`don:T5M8`}.
- Intersection by hand: `don:A3F1` is not in DONORS(B); `don:P9K2` is not in DONORS(B). DONORS(A) ∩ DONORS(B) = { }. Condition 2 holds.

**Expected outcome: donor-disjoint.**

### Example 2: an invalid assignment, same donor on both sides with distinct etyma

Side A = {r1, r2, r3}. Side B = {r4, r5, r6}. Outside the split: r7, r8.

- Condition 1: all six records are resolved. Holds.
- DONORS(A) = {`don:A3F1`, `don:P9K2`}. DONORS(B) = {`don:T5M8`, `don:A3F1`}.
- Intersection by hand: `don:A3F1` is in DONORS(B) (through r6); `don:P9K2` is not. DONORS(A) ∩ DONORS(B) = {`don:A3F1`}. Condition 2 fails.

**Expected outcome: not donor-disjoint.** The shared donor is `don:A3F1`, on side A through r1 and r2 and on side B through r6.

The etyma do not rescue it. r1 and r2 carry `ety:K7Q2` and r6 carries `ety:M41X`, so no etymon of donor `don:A3F1` is on both sides, and the split is still invalid: the donor's sounds can be learned from r1 and r2 and met again in r6. (That r6 shares its etymon label with r4 is a matter for item 10 and changes nothing here.)

### Example 3: an unresolved donor on one side

Side A = {r1, r2, r3, r7}. Side B = {r4, r5}. Outside the split: r6, r8.

- Condition 1: r7 has no confirmed donor. Fails.
- For the record, the resolved donors: DONORS(A) = {`don:A3F1`, `don:P9K2`}, DONORS(B) = {`don:T5M8`}; intersection by hand = { }.

**Expected outcome: not certified donor-disjoint**, although the intersection of the known donors is empty. r7's donor may be `don:T5M8`, and nothing here shows that it is not. Giving r7 the label `unknown-1` would have made the split pass; that is the error the section above rules out.

### Example 4: a conflicting donor on one side

Side A = {r1, r2, r3}. Side B = {r4, r5, r8}. Outside the split: r6, r7.

- Condition 1: r8 has two confirmed donors. Fails.
- For the record, the resolved donors: DONORS(A) = {`don:A3F1`, `don:P9K2`}, DONORS(B) = {`don:T5M8`}; intersection by hand = { }. Both of r8's candidate donors, `don:A3F1` and `don:P9K2`, are on side A.

**Expected outcome: not certified donor-disjoint.** Neither of r8's donors is chosen, and r8 is not counted under either.

## Summary of expected outcomes

| Example | Side A | Side B | Condition 1 | DONORS(A) ∩ DONORS(B) | Outcome |
|---|---|---|---|---|---|
| 1 | r1, r2, r3 | r4, r5 | holds | { } | donor-disjoint |
| 2 | r1, r2, r3 | r4, r5, r6 | holds | {`don:A3F1`} | not donor-disjoint |
| 3 | r1, r2, r3, r7 | r4, r5 | fails (r7 missing) | { } among resolved | not certified |
| 4 | r1, r2, r3 | r4, r5, r8 | fails (r8 conflicting) | { } among resolved | not certified |

## What this document does not do

It does not say how to form folds, how many, or which donors to hold out. It does not define leakage through etyma, variants or intermediary chains (item 10). It does not say how a donor is confirmed; it takes the confirmed links as given. It adds no field to the record schema.
