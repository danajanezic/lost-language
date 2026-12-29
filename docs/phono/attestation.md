# One attestation record

Ticket: [#18](https://github.com/danajanezic/lost-language/issues/18), parent [#3](https://github.com/danajanezic/lost-language/issues/3). Written against main at `e2ba593`. Field names of the sources are those in [source_inventory.md](source_inventory.md). Outcomes that depend on a record are defined in [source_label_eligibility.md](source_label_eligibility.md).

An **attestation record** describes one recipient form as its source dataset states it. It holds evidence only. It holds no judgment about what the form is, where it came from, or which other forms belong with it.

## Principles

1. **Copy, do not change.** Every value is the source's value, character for character. No trimming beyond what "blank" below needs, no Unicode normalization, no lower-casing, no re-segmentation.
2. **Keep every source row.** A form with three rows in `borrowings.csv` has three source-row entries, in file order.
3. **Unknown stays unknown.** A value the source does not give is recorded with an explicit missing state, never with a default, a guess or a value from another record.
4. **Evidence and interpretation are separate.** Anything decided by rules, people or models lives outside the record and points to it by `record_id`.

## Missing states

Every field that can lack a value has a companion field `<name>_state` with exactly one of:

| State | Meaning |
|---|---|
| `present` | The source cell holds a non-blank value, copied into the field |
| `blank` | The column exists in the fetched file and the cell is empty or only spaces. The field is null |
| `column_absent` | The fetched file of this dataset has no such column. The field is null |
| `not_fetched` | The value could exist only in a file that was not fetched. The field is null |
| `join_failed` | The value comes through a join that found no row or more than one. The field is null |

These five states are for fields that hold one value. The list of source rows is the one exception and has three states of its own, defined under "Source rows".

`blank` means that nothing was recorded. It never means "no", "none" or "native". A column that is empty in every row of a dataset, such as IDS `Loan`, is still `blank`, row by row.

## Fields of the record

Types: *string* is Unicode text as in the source; *integer* counts from 1; *list* keeps file order.

### Identity

| Field | Type | Required | Source |
|---|---|---|---|
| `record_id` | string | yes | `<dataset>:<revision>:<form_row_id>`, built from the three fields below |
| `dataset` | string, `wold` or `ids` | yes | Fixed per dataset |
| `revision` | string | yes | Full commit hash of the pinned dataset (`fetch_data.sh`) |
| `source_file` | string | yes | `cldf/forms.csv` |
| `form_row_id` | string | yes | `forms.csv` `ID` |
| `form_row_number` | integer | yes | Number of the logical CSV record among the data records of `forms.csv` at that revision, header not counted. A record whose quoted field runs over several lines counts once |

`form_row_id` must be unique within a dataset and revision. If it is not, no record is built for the rows that share it, and the clash is reported.

### Language and form

| Field | Type | Required | Source |
|---|---|---|---|
| `language_id` | string | yes | `forms.csv` `Language_ID` |
| `form`, `form_state` | string | state required | `forms.csv` `Form` |
| `value`, `value_state` | string | state required | `forms.csv` `Value`, the entry as first given |
| `segments`, `segments_state` | string | state required | `forms.csv` `Segments`, exactly as supplied, spaces included |
| `original_script`, `original_script_state` | string | state required | WOLD `original_script`. IDS: `column_absent` unless the fetched file has it |

The language name and family are not in the record. WOLD's language file was not fetched (`not_fetched`); IDS names come from `languages.csv` and can be looked up by `language_id`.

### Meaning

| Field | Type | Required | Source |
|---|---|---|---|
| `parameter_id`, `parameter_id_state` | string | state required | `forms.csv` `Parameter_ID` |
| `parameter_join` | string | yes | `matched`, `no_row`, `several_rows` or `no_parameter_id`: the result of joining `Parameter_ID` to `parameters.csv` `ID` of the same dataset and revision |
| `parameter_name`, `parameter_name_state` | string | state required | `parameters.csv` `Name` |
| `concepticon_id`, `concepticon_id_state` | string | state required | `parameters.csv` `Concepticon_ID` |

When `parameter_join` is not `matched`, the two joined fields have state `join_failed`. When it is `matched` and the cell is empty, the state is `blank`. These are the two cases that the eligibility rules treat differently (rules 3.5 and 3.6).

### Statements of the source about borrowing

| Field | Type | Required | Source |
|---|---|---|---|
| `borrowed`, `borrowed_state` | string | state required | WOLD `Borrowed`, full text such as `1. clearly borrowed`. IDS: `column_absent` |
| `calqued`, `calqued_state` | string | state required | WOLD `calqued`. IDS: `column_absent` |
| `age`, `age_state` | string | state required | WOLD `Age`. IDS: `column_absent` |
| `loan`, `loan_state` | string | state required | IDS `Loan`. WOLD: `forms.csv` `Loan` |
| `cognacy`, `cognacy_state` | string | state required | IDS `Cognacy`. WOLD: `column_absent` unless the fetched file has it |
| `comment`, `comment_state` | string | state required | `forms.csv` `Comment`, kept whole and not parsed |

### Source rows

`source_rows` does not follow the scalar rule that a missing value is null. It is a list, and it comes from looking up `form_row_id` in the `Target_Form_ID` column of the dataset's source table (WOLD `borrowings.csv`). It has its own state field with exactly three values, and each goes with exactly one kind of value:

| `source_rows_state` | `source_rows` | Meaning |
|---|---|---|
| `matched` | a list with one entry or more, in file order | The source table was fetched and the lookup found these rows. Every matching row is an entry; none is dropped or merged |
| `lookup_empty` | an empty list, `[]` | The source table was fetched, the lookup was completed, and no row has this `Target_Form_ID` |
| `table_not_fetched` | null | No source table of this dataset is among the fetched files, so no lookup took place |

No other combination is valid: `matched` with an empty list, `lookup_empty` with null, or `table_not_fetched` with a list must be rejected. The scalar states `present`, `blank`, `column_absent`, `not_fetched` and `join_failed` are never used for `source_rows_state`.

**Both `lookup_empty` and `table_not_fetched` leave borrowing unknown.** `lookup_empty` says only that the fetched table has no row for this form. It does not say that the word is native, that it has no donor, or that anyone examined it. `table_not_fetched` says that nothing was looked up. Neither may be used as a negative example. Every record of the pinned IDS files has `table_not_fetched`. A WOLD record has `matched` or `lookup_empty`.

| Field of an entry | Type | Required | Source |
|---|---|---|---|
| `source_row_id` | string | yes | `borrowings.csv` `ID` |
| `source_row_number` | integer | yes | Number of the logical CSV record among the data records of `borrowings.csv`, counted the same way |
| `relation`, `relation_state` | string | state required | `Source_relation` (`immediate`, `earlier`, or whatever the cell holds) |
| `certain`, `certain_state` | string | state required | `Source_certain` (`yes`, `no`, or whatever the cell holds) |
| `languoid`, `languoid_state` | string | state required | `Source_languoid`, not merged with any other name |
| `languoid_glottocode`, `languoid_glottocode_state` | string | state required | `Source_languoid_glottocode` |
| `source_word`, `source_word_state` | string | state required | `Source_word`, whole, with any marks, alternatives or brackets |
| `source_meaning`, `source_meaning_state` | string | state required | `Source_meaning` |
| `source_form_id`, `source_form_id_state` | string | state required | `Source_Form_ID` |
| `row_comment`, `row_comment_state` | string | state required | `Comment` |

A value outside the lists known for `relation` or `certain` is copied as it is. Deciding what to do with it belongs to the eligibility rules (rule 1.3), not here.

## What the record must not hold

- an etymon identifier, or any key that groups records
- a donor label other than the copied `languoid` of each source row
- "native", "loan" or any other class made by this repository
- a pair, a link to another record, or a likeness score
- a normalized, cleaned or re-segmented form
- an eligibility outcome or reason code
- anything from a model

These live in separate tables keyed by `record_id`, each with its own provenance.

## Synthetic example

All words, languages and IDs are made up. The form has three source rows: two immediate ones that disagree on the donor, and one earlier one.

```
record_id            wold:0000000000000000000000000000000000000000:Alphish-7-12-1
dataset              wold
revision             0000000000000000000000000000000000000000
source_file          cldf/forms.csv
form_row_id          Alphish-7-12-1
form_row_number      4021
language_id          Alphish
form                 tamo                  form_state            present
value                tamo, tammo           value_state           present
segments             t a m o               segments_state        present
original_script      (null)                original_script_state blank
parameter_id         7-12                  parameter_id_state    present
parameter_join       matched
parameter_name       the salt              parameter_name_state  present
concepticon_id       (null)                concepticon_id_state  blank
borrowed             2. probably borrowed  borrowed_state        present
calqued              (null)                calqued_state         blank
age                  (null)                age_state             blank
loan                 (null)                loan_state            blank
cognacy              (null)                cognacy_state         column_absent
comment              (null)                comment_state         blank
source_rows_state    matched
source_rows
  1  source_row_id 9001  source_row_number 15003
     relation immediate (present)   certain no (present)
     languoid Donorish (present)    languoid_glottocode (null, blank)
     source_word tamu (present)     source_meaning salt (present)
     source_form_id (null, blank)   row_comment (null, blank)
  2  source_row_id 9002  source_row_number 15004
     relation immediate (present)   certain yes (present)
     languoid Otherish (present)    languoid_glottocode othe1234 (present)
     source_word *damu ~ dami (present)   source_meaning (null, blank)
     source_form_id (null, blank)   row_comment (null, blank)
  3  source_row_id 9003  source_row_number 20411
     relation earlier (present)     certain yes (present)
     languoid Old Donorish (present)  languoid_glottocode (null, blank)
     source_word tamuz (present)    source_meaning salt (present)
     source_form_id (null, blank)   row_comment (null, blank)
```

What the example shows:

- **All three rows are kept, in file order.** Nothing chooses between Donorish and Otherish. The eligibility rules later give REVIEW `conflicting_donors` (rule 1.6), and they can do so only because both rows are still there.
- **Uncertainty is kept as stated.** `certain no` on row 1 and `2. probably borrowed` on the form are copied, not turned into a number or a class.
- **The meaning join worked and found no concept ID.** `parameter_join` is `matched` and `concepticon_id_state` is `blank`. That differs from a failed join.
- **Blank is not "no".** `calqued_state` is `blank`: the source recorded nothing about calquing. The record does not say that the word is not a calque.
- **Absent columns are named as such.** `cognacy_state` is `column_absent` for this WOLD record.
- **The source word is kept whole.** `*damu ~ dami` is not split or stripped. Rule 2.7 later reads the marks.

An IDS record has the same shape. Its `borrowed`, `calqued` and `age` have state `column_absent`, its `loan` and `cognacy` have state `blank` in every row of the pinned file, and its `source_rows` is null with state `table_not_fetched`.

## How unavailable annotations stay unknown

- No field has a default value. A null field always has a state that says why it is null.
- A consumer may not read `blank`, `column_absent`, `not_fetched` or `join_failed` as a negative. The same holds for the list states `lookup_empty` and `table_not_fetched`. In particular, an empty `source_rows` list does not show that a word is native (see "What may not be used as a negative example" in the eligibility rules).
- When a later ticket fetches more files, a `not_fetched` state can change to `present` or `blank`. That makes a new record under the new revision. The old record is not edited.

## Questions for review

1. Should `form_row_number` be kept? It ties a record to a line of the pinned file, but repeats what `form_row_id` and `revision` already fix.
2. WOLD `forms.csv` has further columns that this record leaves out (frequency, register, salience and others). Should they be copied as an open list of extra fields with states?
3. Should `comment` fields be stored at all before the ticket that probes them, given that they may hold text under other terms of use?

*Written with Claude, an AI model. Not independently reviewed.*
