# Source-label eligibility rules

Ticket: [#12](https://github.com/danajanezic/lost-language/issues/12), parent [#3](https://github.com/danajanezic/lost-language/issues/3). Field names are those in the pinned files described in [source_inventory.md](source_inventory.md).

These rules say what a source record may be used for. They use only what the record itself states. **Exclusion never means the opposite is true:** a word with no donor label has not been shown to be native, and two words that fail a rule have not been shown to be unrelated.

## Terms

- **Record:** one row of WOLD `forms.csv`, plus every row of `borrowings.csv` whose `Target_Form_ID` equals its `ID`, plus the row of `parameters.csv` whose `ID` equals its `Parameter_ID`. For IDS, one row of `forms.csv`, plus its `parameters.csv` row found the same way.
- **Concept join:** `Concepticon_ID` is not a column of `forms.csv`. It is read from the `parameters.csv` of the same dataset, by `forms.Parameter_ID` = `parameters.ID`. The join **fails** if `Parameter_ID` is blank, if no `parameters.csv` row has that `ID`, or if more than one does. A failed join is never repaired by matching concept names. A join that finds exactly one row whose `Concepticon_ID` is blank has not failed: the concept has no ID.
- **Immediate row, earlier row:** a `borrowings.csv` row whose `Source_relation` is `immediate` or `earlier`.
- **Blank:** empty, or only spaces.
- **Same:** equal after Unicode NFC normalization and trimming outer spaces. No other change is made. In particular, donor names are not merged, so `Old French` and `French` differ.

Every decision has one of three outcomes:

| Outcome | Meaning |
|---|---|
| **ELIGIBLE** | May be used for this purpose |
| **EXCLUDED** | The record does not supply the evidence that this use needs |
| **REVIEW** | The record supplies evidence that is uncertain or conflicting. Not used until a person decides |

## How to apply the tables

1. Decide each use separately. Eligibility for one use never carries over to a stronger one, except where a table says so.
2. Read the table from the top. **The first rule that matches gives the outcome and the reason.** Later rules are not consulted.
3. Store the outcome, the reason code and the IDs of every row that was read. Never keep only the first `borrowings.csv` row.
4. A judgment by a model, including Claude or ChatGPT, matches no rule. It may be stored as a note, and it cannot change an outcome.

## Use 1: documented donor label

Question: does the record name the direct donor language? Decided per record.

| Rule | Condition | Outcome | Reason code |
|---|---|---|---|
| 1.1 | The record is from IDS | EXCLUDED | `ids_no_donor_field` |
| 1.2 | No `borrowings.csv` row | EXCLUDED | `no_source_row` |
| 1.3 | `Source_relation`, `Source_certain` or `Borrowed` is blank or has a value not listed in this document | REVIEW | `unexpected_value` |
| 1.4 | Only earlier rows | REVIEW | `earlier_source_only` |
| 1.5 | Every immediate row has a blank `Source_languoid` or `Unidentified` | EXCLUDED | `donor_not_identified` |
| 1.6 | Immediate rows do not all have the same `Source_languoid` | REVIEW | `conflicting_donors` |
| 1.7 | Any immediate row has `Source_certain` = `no` | REVIEW | `uncertain_attribution` |
| 1.8 | `Borrowed` is not `1. clearly borrowed` | REVIEW | `borrowing_not_clear` |
| 1.9 | Anything else | ELIGIBLE | `donor_documented` |

Listed values are `immediate` and `earlier` for `Source_relation`, `yes` and `no` for `Source_certain`, and these for `Borrowed`: `1. clearly borrowed`, `2. probably borrowed`, `3. perhaps borrowed`, `4. very little evidence for borrowing`, `5. no evidence for borrowing`.

Several immediate rows with one donor can pass here, because the donor is not in doubt. Which source word is right is a separate question, settled in use 2.

## Use 2: directional source-form training

Question: may the pair (donor form, recipient form) be used to learn how sounds change on borrowing? Decided per record.

| Rule | Condition | Outcome | Reason code |
|---|---|---|---|
| 2.1 | Use 1 is EXCLUDED | EXCLUDED | the use 1 reason |
| 2.2 | Use 1 is REVIEW | REVIEW | the use 1 reason |
| 2.3 | Every immediate row has a blank `Source_word` | EXCLUDED | `source_form_missing` |
| 2.4 | `Segments` of the recipient form is blank | EXCLUDED | `recipient_sounds_missing` |
| 2.5 | More than one immediate row | REVIEW | `several_source_rows` |
| 2.6 | `calqued` is neither blank nor `0. No evidence for calquing` | REVIEW | `possible_calque` |
| 2.7 | `Source_word` is not a single form: it holds an alternative, a gloss, a note or a reconstruction mark, shown by any of `* ? ~ / , ; ( ) [ ]` | REVIEW | `source_form_not_plain` |
| 2.8 | The notation of `Source_word` is not documented for this vocabulary and donor | REVIEW | `notation_undocumented` |
| 2.9 | Anything else | ELIGIBLE | `direct_pair` |

**For now, rule 2.8 stops every record that reaches it.** The fetched files do not say whether a source word is a spelling, a transliteration or IPA. Rule 2.9 can apply only once a reviewed list of notations exists. That list is outside this ticket.

Earlier rows beside one good immediate row do not block a record. They are stored and never used as a direct pair.

## Use 3: weak correspondence evidence

Question: may two recipient words be paired as *possibly* going back to one source? Decided per pair of records.

| Rule | Condition | Outcome | Reason code |
|---|---|---|---|
| 3.1 | Both records have the same `Language_ID` in the same dataset | EXCLUDED | `same_recipient` |
| 3.2 | Use 1 is EXCLUDED for either record | EXCLUDED | `no_documented_donor` |
| 3.3 | Use 1 is REVIEW for either record | REVIEW | `donor_under_review` |
| 3.4 | The two donors are not the same | EXCLUDED | `different_donor_labels` |
| 3.5 | The concept join fails for either record | REVIEW | `concept_join_failed` |
| 3.6 | `Concepticon_ID` is blank for either record | EXCLUDED | `concept_id_missing` |
| 3.7 | The two `Concepticon_ID` values differ | EXCLUDED | `different_concepts` |
| 3.8 | `Segments` is blank for either record | EXCLUDED | `recipient_sounds_missing` |
| 3.9 | `calqued` is neither blank nor `0. No evidence for calquing` for either record | REVIEW | `possible_calque` |
| 3.10 | Anything else | ELIGIBLE, as weak evidence only | `same_donor_same_concept` |

**Rule 3.9 is needed because a loan translation copies a meaning, not sounds.** Two such words can share donor and concept and still say nothing about how sounds correspond. The condition is the same as in rule 2.6. It comes after the EXCLUDED rules, so a pair that lacks needed evidence is excluded and not sent to a person, and before rule 3.10, so no possible calque becomes weak evidence unreviewed. One flagged record is enough. A blank `calqued` passes, but blank means that nothing was recorded, not that calquing was ruled out. Such a pair carries the note `calque_not_recorded`.

In the pinned WOLD files, `calqued` is blank for 57,568 of 64,289 words. Ten words are `1. clearly borrowed` and also probably or clearly calqued. All ten have `Segments`, six are `4. Clearly calqued`, and three of those six have an immediate row with `Source_certain` = `yes`. Every `Parameter_ID` in the pinned WOLD `forms.csv` matches exactly one `parameters.csv` row, so rule 3.5 matches nothing there. 459 words belong to the 355 concepts without a `Concepticon_ID`.

A pair that passes must be stored with the label `weak`. Donors often have several words for one meaning, so a weak pair may join two different source words. It must also carry the note `recipient_relatedness_unchecked`, because the fetched WOLD files do not give language families, and related recipients may share an inherited word.

## Use 4: confirmed same etymon

Question: is it established that two recipient words come from the same source word? Decided per pair of records.

An **independent confirmation** is a published source that states that both words go back to one source word. It is stored with its citation and page, and with the name of the person who checked it.

| Rule | Condition | Outcome | Reason code |
|---|---|---|---|
| 4.1 | One published source confirms it and another denies it | REVIEW | `published_disagreement` |
| 4.2 | An independent confirmation exists | ELIGIBLE | `independently_confirmed` |
| 4.3 | Both records have an immediate row with the same nonblank `Source_Form_ID` | REVIEW | `same_source_record` |
| 4.4 | Both records have an immediate row with the same `Source_languoid`, neither blank nor `Unidentified`, and the same nonblank `Source_word` | REVIEW | `same_source_word` |
| 4.5 | Anything else, including same donor and same meaning | EXCLUDED | `no_etymon_evidence` |

**No pair can be ELIGIBLE from the fetched fields alone.** Rule 4.3 is only a candidate because `Source_Form_ID` points to a source record, not to an etymon. Rule 4.4 is only a candidate because two different words can be spelled alike.

## What may not be used as a negative example

None of these shows that a word is native or that two words are unrelated:

- any EXCLUDED or REVIEW outcome
- a missing `borrowings.csv` row, or `Borrowed` = `5. no evidence for borrowing`
- an empty IDS `Loan` or `Cognacy` cell
- different donor labels, because the labels may be variants or stages of one donor

A negative example needs its own rule and its own evidence, which this ticket does not define.

## Synthetic examples

All words and languages here are made up. "I" is an immediate row and "E" an earlier row, written as donor, source word, certainty. Unless stated otherwise, `Borrowed` is `1. clearly borrowed`, `calqued` is blank and `Segments` is filled.

### Single records

| # | Record | Use 1 | Use 2 |
|---|---|---|---|
| 1 | I: Donorish, *tamu*, yes. Notation documented | ELIGIBLE `donor_documented` | ELIGIBLE `direct_pair` |
| 2 | As 1, notation not documented | ELIGIBLE `donor_documented` | REVIEW `notation_undocumented` |
| 3 | I: Donorish, blank, yes | ELIGIBLE `donor_documented` | EXCLUDED `source_form_missing` |
| 4 | I: Donorish, *tamu*, no | REVIEW `uncertain_attribution` | REVIEW `uncertain_attribution` |
| 5 | I: Donorish, *tamu*, yes. I: Donorish, *tami*, yes | ELIGIBLE `donor_documented` | REVIEW `several_source_rows` |
| 6 | I: Donorish, *tamu*, yes. I: Otherish, *damu*, yes | REVIEW `conflicting_donors` | REVIEW `conflicting_donors` |
| 7 | E: Donorish, *tamu*, yes | REVIEW `earlier_source_only` | REVIEW `earlier_source_only` |
| 8 | I: Middlish, *tam*, yes. E: Donorish, *tamu*, yes. Notation documented | ELIGIBLE `donor_documented` (Middlish) | ELIGIBLE `direct_pair` (*tam* only) |
| 9 | I: Donorish, *\*tamu (old form)*, yes | ELIGIBLE `donor_documented` | REVIEW `source_form_not_plain` |
| 10 | I: Unidentified, *tamu*, yes | EXCLUDED `donor_not_identified` | EXCLUDED `donor_not_identified` |
| 11 | As 1, `Borrowed` is `3. perhaps borrowed` | REVIEW `borrowing_not_clear` | REVIEW `borrowing_not_clear` |
| 12 | As 1, `calqued` is `4. Clearly calqued` | ELIGIBLE `donor_documented` | REVIEW `possible_calque` |
| 13 | IDS record, `Loan` and `Cognacy` empty | EXCLUDED `ids_no_donor_field` | EXCLUDED `ids_no_donor_field` |
| 14 | No source row, `Borrowed` is `5. no evidence for borrowing` | EXCLUDED `no_source_row` | EXCLUDED `no_source_row` |

### Overlapping conditions

| # | Record | Outcome | Why |
|---|---|---|---|
| 15 | I: Donorish, *tamu*, no. I: Otherish, *damu*, yes | Use 1: REVIEW `conflicting_donors` | Rule 1.6 comes before 1.7 |
| 16 | I: Donorish, blank, yes. I: Donorish, blank, yes | Use 2: EXCLUDED `source_form_missing` | Rule 2.3 comes before 2.5 |
| 17 | I: Donorish, *tamu*, yes. I: Donorish, blank, yes | Use 2: REVIEW `several_source_rows` | Rule 2.3 needs every immediate row to be blank |
| 18 | I: Unidentified, *tamu*, yes. I: Donorish, *tamu*, yes | Use 1: REVIEW `conflicting_donors` | Rule 1.5 needs every immediate row to be unidentified |

### Pairs from two recipient languages

| # | Pair | Use 3 | Use 4 |
|---|---|---|---|
| 19 | Both I: Donorish, yes. Source words *tamu* and *keli*. Same concept | ELIGIBLE, weak `same_donor_same_concept` | EXCLUDED `no_etymon_evidence` |
| 20 | Both I: Donorish, *tamu*, yes. Same concept | ELIGIBLE, weak `same_donor_same_concept` | REVIEW `same_source_word` |
| 21 | As 20, different concepts | EXCLUDED `different_concepts` | REVIEW `same_source_word` |
| 22 | As 19, and a published dictionary, checked and cited, derives both from one word | ELIGIBLE, weak `same_donor_same_concept` | ELIGIBLE `independently_confirmed` |
| 23 | As 19, and a model says that they share an etymon | ELIGIBLE, weak `same_donor_same_concept` | EXCLUDED `no_etymon_evidence` |
| 24 | Donors Old Donorish and Donorish, same concept, different source words | EXCLUDED `different_donor_labels` | EXCLUDED `no_etymon_evidence` |
| 25 | One WOLD record as in 1 and one IDS record, same concept | EXCLUDED `no_documented_donor` | EXCLUDED `no_etymon_evidence` |
| 26 | As 19, one record has `calqued` = `4. Clearly calqued` | REVIEW `possible_calque` | EXCLUDED `no_etymon_evidence` |
| 27 | As 26, different concepts | EXCLUDED `different_concepts` | EXCLUDED `no_etymon_evidence` |
| 28 | As 26, the other record has blank `Segments` | EXCLUDED `recipient_sounds_missing` | EXCLUDED `no_etymon_evidence` |
| 29 | As 19, one record's `Parameter_ID` has no `parameters.csv` row | REVIEW `concept_join_failed` | EXCLUDED `no_etymon_evidence` |
| 30 | As 19, one record's `Parameter_ID` matches two `parameters.csv` rows | REVIEW `concept_join_failed` | EXCLUDED `no_etymon_evidence` |
| 31 | As 19, one record's concept has a blank `Concepticon_ID` | EXCLUDED `concept_id_missing` | EXCLUDED `no_etymon_evidence` |

Example 26 shows the precedence: every condition of weak evidence holds, and rule 3.9 still comes first. Examples 27 and 28 show that a missing requirement comes before the calque check.

## Evidence not available in the fetched fields

| Missing evidence | Affects |
|---|---|
| Notation of `Source_word` | Use 2: nothing can be ELIGIBLE yet |
| An etymon identifier | Use 4: needs outside confirmation |
| Values in `Source_Form_ID` | Use 4: rule 4.3 cannot apply to the pinned files |
| Order of earlier rows within a chain | Chains cannot be rebuilt, so earlier rows are only stored |
| Family of each WOLD recipient language | Use 3: relatedness stays unchecked |
| Any donor, source or cognate value in IDS structured fields | IDS cannot supply uses 1 to 3 |

Comment fields and unfetched files were not searched. They may hold some of this.

## Questions for review

1. Should `2. probably borrowed` be enough for use 1 with a separate label, instead of REVIEW?
2. Should donor names that are stages of one language be linked by a reviewed list, so that example 24 can become weak evidence?
3. Rule 2.7 treats a comma or a bracket as a sign that the form is not plain. Is that too strict for some vocabularies?

*Written with Claude, an AI model. Not independently reviewed.*
