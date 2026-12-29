# Can independent etyma be counted?

Ticket: [#15](https://github.com/danajanezic/lost-language/issues/15), parent [#3](https://github.com/danajanezic/lost-language/issues/3). Written against main at `7fc535a`. Field names are those of the pinned files in [source_inventory.md](source_inventory.md). Rules are those of [source_label_eligibility.md](source_label_eligibility.md).

**Answer.** From the pinned WOLD and IDS files alone, the number of independently confirmed etyma that can be used for evaluation is **zero**. The number of etyma that historically lie behind the records **cannot be identified** from these files. Neither statement says that the true number is small.

An **etymon** here is one source word in one donor language at one time. A count of etyma is a count of such source words, not of recipient words, records or pairs.

## Two numbers that must stay apart

| Number | Value from the pinned files | Why |
|---|---|---|
| Independently documented eligible units, available for evaluation | 0 | Use 4 gives ELIGIBLE only by rule 4.2, which needs a published confirmation stored with citation, page and checker. No such record exists in the repository, and the fetched fields cannot supply one |
| Historical total of distinct etyma behind the records | Not identifiable | No field names an etymon, so records cannot be grouped by source word without a proxy |

## Evidence trail

Each line can be checked against the pinned files (`fetch_data.sh` gives the commits).

| Claim | Where established | How to check |
|---|---|---|
| WOLD has no etymon identifier in the three fetched files | `source_inventory.md`, WOLD fields, "Etymon ID" | The header rows of `forms.csv`, `borrowings.csv`, `parameters.csv` hold no such column |
| `Source_Form_ID` is empty in all 21,624 rows of WOLD `borrowings.csv` | `source_inventory.md`, "Link to a source record"; Phono 02 probe | Count the non-blank values of that column: 0 |
| Even a filled `Source_Form_ID` would name a form record, not an etymon | `source_label_eligibility.md`, rule 4.3 and the note under use 4 | Rule text |
| IDS `Cognacy` and `Loan` are empty in all 437,900 rows of `forms.csv` | `source_inventory.md`, IDS fields; Phono 03 probe | Count the non-blank values of both columns: 0 |
| IDS has no donor, source form or etymon field | `source_inventory.md`, IDS fields | Header rows of the three fetched IDS files |
| No pair can be ELIGIBLE under use 4 from the fetched fields alone | `source_label_eligibility.md`, use 4 | Rules 4.3 and 4.4 give REVIEW, rule 4.5 gives EXCLUDED, and rules 4.1 and 4.2 need a published source |
| The repository stores no independent confirmation | This document | No file under `docs/`, `results/` or `data/` records a citation, page and checker for an etymon |

Comment fields and unfetched files were not searched. They may hold etymological notes. Until they are probed under a ticket of their own, that is unverified, not absent.

## What is missing

To count etyma, two things are needed that the pinned files do not give.

- **A grouping key.** Something that is the same for every record that goes back to one source word and different otherwise. `Source_Form_ID` would not be enough even if filled, because one etymon can have several form records.
- **Independent evidence for each group.** A published statement that the grouped words share a source word, stored as rule 4.2 requires.

## What may not stand in for a count

None of these is a count of etyma, and none may be reported as one or as a bound on one:

- records or pairs that share a gloss or a concept ID
- records whose `Source_word` is spelled the same (rule 4.4 makes these REVIEW, not confirmed)
- records that share a donor name
- weak pairs under use 3
- labels or judgments by a model, including Claude or ChatGPT
- the 400 pairs per donor drawn for learning, or any other number produced by this repository's code

## Synthetic example: records and pairs cannot inflate the count

All words and languages are made up.

One source word, Donorish *tamu* "salt", was borrowed by four recipient languages. One of them lists two spelling variants, and one record has two immediate source rows.

| Record | Recipient | Form | Immediate rows |
|---|---|---|---|
| r1 | Alpha | *tam* | Donorish, *tamu* |
| r2 | Beta | *tamo* | Donorish, *tamu* |
| r3 | Gamma | *dam* | Donorish, *tamu* |
| r4 | Delta | *tamu* | Donorish, *tamu* |
| r5 | Delta | *tammu* | Donorish, *tamu*; Donorish, *tami* |

| What is counted | Number |
|---|---|
| Records | 5 |
| Immediate source rows | 6 |
| Pairs of records from different recipients (use 3 or use 4) | 9 |
| Etyma | 1 |

If a published dictionary, checked and cited, derives all five from *tamu*, rule 4.2 makes every one of the nine pairs ELIGIBLE. The count of independently confirmed etyma is still 1. A count must therefore be taken over groups, after grouping, and never over records, rows or pairs. Adding a sixth recipient adds one record and five pairs, and no etymon.

The reverse also holds. If r5 really goes back to *tami*, a different source word, there are 2 etyma, and nothing in the five records shows it. Spelling cannot settle which case is true.

## Consequence for later tickets

A benchmark that needs confirmed etyma cannot be built from the pinned files. It needs a new, reviewed source of confirmations, or a probe of the unfetched files and comment fields. Until then, evaluation on WOLD rests on weak pairs, which must keep their label `weak`.

*Written with Claude, an AI model. Not independently reviewed.*
