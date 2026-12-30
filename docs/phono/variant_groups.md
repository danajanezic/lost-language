# Which variants belong together

Ticket: [#92](https://github.com/danajanezic/lost-language/issues/92), parent [#3](https://github.com/danajanezic/lost-language/issues/3). Written against main at `0a71a89`. It follows [etymon_count.md](etymon_count.md) (the audit) and [attestation.md](attestation.md) (the record contract), and changes neither. It is a definition on paper. No code, data or schema comes with it.

**One behaviour is defined here:** given a set of attestation records and a separate set of independently confirmed links from records to etyma, exactly which records belong together. Nothing else: no splitting of groups, no scoring, no use of the groups.

## Inputs

1. **Records.** A set of attestation records, each with its `record_id` as [attestation.md](attestation.md) defines it. The IDs are distinct. Nothing in a record is read except its `record_id`.
2. **Confirmed links.** A separate list of rows, each `(record_id, etymon_id)`, stored outside the records (principle 4 of the contract). A row is in the list only if the link was independently confirmed as rule 4.2 of [source_label_eligibility.md](source_label_eligibility.md) requires, with its citation, page and checker kept beside it. An `etymon_id` is an opaque string, unique across the whole collection: the same ID always means the same source word in the same donor language at the same time (the audit's definition of an etymon), and two different IDs always mean two different etyma. The ID carries no information in its spelling.

The record schema has no etymon field and gets none. The links live in their own table and point to records by `record_id`.

## The rule

**Step 1. Reduce the link list to a set.** Two rows with the same `record_id` and the same `etymon_id` are one link, however many times the pair is listed and however many citations support it. Only the distinct pairs go on.

**Step 2. Give every record its set of etyma.** For a record *r*, E(*r*) is the set of `etymon_id` values linked to *r* after step 1.

**Step 3. Sort every record into exactly one of three places.**

| E(*r*) holds | The record is | Where it goes |
|---|---|---|
| exactly one etymon ID, *e* | **resolved** | the confirmed group of *e* |
| no etymon ID | **unassigned** | the pending list, reason `unassigned` |
| two or more different etymon IDs | **conflicting** | the pending list, reason `conflicting`, with all its etymon IDs |

**Step 4. The confirmed group of an etymon *e*** is the set of all resolved records whose one etymon ID is *e*. Two records belong together if and only if both are resolved and carry the same etymon ID. That is the whole membership rule.

## What follows from the rule

- **Every record is kept, once, under its own `record_id`.** Each record of the input appears in exactly one confirmed group or once on the pending list. None is dropped, merged, renamed or copied. A group is a set of record IDs; the records themselves are untouched.
- **A group of one is a group.** A resolved record whose etymon has no other resolved record forms a confirmed group by itself.
- **Variants inside one recipient and reflexes across recipients are treated alike.** Two spellings in one language and a word in another language are in one group when, and only when, their confirmed etymon ID is the same. The rule does not look at which language a record belongs to.
- **Nothing is inferred.** Spelling, segments, donor name, `Source_word`, meaning, concept ID, comments, the absence of a label, and the absence of a link are never used to put a record into a group, to move it between groups, or to join two groups. Two records with the same donor and the same meaning and different confirmed etymon IDs are in different groups. Two records that look identical and have no link are both unassigned.
- **A conflicting record joins nothing.** It is in no confirmed group, and it does not connect the groups of the etyma it is linked to: those groups stay separate, each with its resolved records only. Which link is right is for a reviewer to decide; when the link list is corrected, the rule is applied again from step 1.
- **An unassigned record says nothing.** It is not evidence that the word has no etymon, is native, or stands alone.
- **An etymon with no resolved record has no confirmed group.** If all records linked to an etymon are conflicting, the etymon appears only on the pending list.
- **A link whose `record_id` is not among the records** matches nothing and is reported as such. It creates no record and no group.

### Why repeated identical links cannot double count

Step 1 turns the list into a set before anything is counted or grouped, so a link listed twice (two dictionaries, two checkers, a duplicated row) is one link. Membership is a set of record IDs, so a record is in its group once. And the audit's requirement stands: a count of etyma is the number of confirmed groups, taken after grouping, and never the number of records, links, source rows or pairs. Adding a second citation for an existing link changes no group and no count. A repeated link is also never a conflict: a conflict needs two *different* etymon IDs on one record.

## Worked example

All languages, words and IDs are made up. Short names stand for full record IDs:

| Short name | `record_id` | Recipient | Form | Meaning | Donor named in its source row |
|---|---|---|---|---|---|
| r1 | `wold:0000000000000000000000000000000000000000:Alphish-7-12-1` | Alphish | *tam* | salt | Donorish |
| r2 | `wold:0000000000000000000000000000000000000000:Alphish-7-12-2` | Alphish | *tamm* | salt | Donorish |
| r3 | `wold:0000000000000000000000000000000000000000:Betan-7-12-1` | Betan | *tamo* | salt | Donorish |
| r4 | `wold:0000000000000000000000000000000000000000:Gammic-7-12-1` | Gammic | *tamu* | salt | Donorish |
| r5 | `wold:0000000000000000000000000000000000000000:Deltan-7-12-1` | Deltan | *dam* | salt | Donorish |
| r6 | `wold:0000000000000000000000000000000000000000:Deltan-7-12-2` | Deltan | *tammu* | salt | Donorish |

The columns after `record_id` are shown only so that the example can be read. The rule does not use them.

Confirmed links, as listed (eight rows):

| Row | `record_id` | `etymon_id` |
|---|---|---|
| 1 | r1 | `ety:K7Q2` |
| 2 | r2 | `ety:K7Q2` |
| 3 | r3 | `ety:K7Q2` |
| 4 | r3 | `ety:K7Q2` |
| 5 | r4 | `ety:M41X` |
| 6 | r6 | `ety:K7Q2` |
| 7 | r6 | `ety:M41X` |
| 8 | r1 | `ety:K7Q2` |

Rows 3 and 4 are the same link from two citations; rows 1 and 8 are the same link entered twice. No row names r5.

**Step 1.** Six distinct links remain: (r1, K7Q2), (r2, K7Q2), (r3, K7Q2), (r4, M41X), (r6, K7Q2), (r6, M41X).

**Step 2.** E(r1) = {K7Q2}; E(r2) = {K7Q2}; E(r3) = {K7Q2}; E(r4) = {M41X}; E(r5) = {}; E(r6) = {K7Q2, M41X}.

**Steps 3 and 4. Expected membership, exactly:**

| Confirmed group | Members |
|---|---|
| `ety:K7Q2` | r1, r2, r3 |
| `ety:M41X` | r4 |

| Pending review | Reason | Etymon IDs linked |
|---|---|---|
| r5 | `unassigned` | none |
| r6 | `conflicting` | `ety:K7Q2`, `ety:M41X` |

What the example shows:

- **Within-recipient variants.** r1 and r2 are two forms of one language. They are together because both are confirmed for `ety:K7Q2`, not because they look alike.
- **A cross-recipient reflex.** r3, from another language, is in the same group for the same reason.
- **A different confirmed etymon despite matching donor and meaning.** r4 has the same donor name and the same meaning as r1 to r3, and a form close to theirs. Its confirmed etymon is `ety:M41X`, so it is in a different group. Donor and meaning did not pull it in.
- **An unassigned record.** r5 has the same donor and meaning as the others and is in no group, because no confirmed link names it. It stays on the pending list.
- **A conflicting assignment.** r6 is confirmed for two different etyma. It is in neither group, and the two groups are not joined through it.
- **Repeated identical links.** Row 4 repeats row 3 and row 8 repeats row 1. r3 and r1 are each in their group once.

| What is counted | Number |
|---|---|
| Records | 6 |
| Link rows as listed | 8 |
| Distinct links | 6 |
| Confirmed groups (confirmed etyma) | 2 |
| Records in confirmed groups | 4 |
| Records pending review | 2 |

4 + 2 = 6: every record is accounted for once. The count of confirmed etyma is 2, whatever the number of rows or citations. If a reviewer later settles r6 for `ety:M41X` by withdrawing its other link, the group of `ety:M41X` becomes {r4, r6}, the group of `ety:K7Q2` is unchanged, and the count of confirmed etyma is still 2.

## What this document does not do

It does not say where confirmed links come from; the audit found none in the pinned files, and none is added here. It defines no rule for splitting or merging etyma, no handling of earlier and immediate source words as different etyma beyond what the etymon IDs already state, no score, and no use of the groups in evaluation. Those need tickets of their own.

*Written with Claude, an AI model. Not independently reviewed.*
