# Source inventory: WOLD and IDS

Ticket: [#4](https://github.com/danajanezic/lost-language/issues/4), parent [#3](https://github.com/danajanezic/lost-language/issues/3). Line numbers refer to this repo at `9bc1481`.

**Main finding, for the structured fields of the three files fetched from each dataset.** WOLD states a donor, a source word, a certainty and a direct or earlier step for many loans. Its `Source_Form_ID` column, which would link a loan to a source-form record, is empty. That is a link to a record, not an etymon identifier; separately, no etymon ID column was found. In IDS, the `Loan` and `Cognacy` columns are empty, and no donor or source-form column was found. Comments and unfetched files were not searched, so whether either dataset holds such information elsewhere is unverified. The loan labels that this repo puts on IDS words are our own estimates.

How each field is marked:

- **Observed**: read directly in the source file at the pinned commit.
- **Derived**: made by this repo's code from observed fields.
- **Unverified**: not established here. A field that a loader does not read is never taken as missing from the source.

## Datasets

| | WOLD | IDS |
|---|---|---|
| Name | World Loanword Database (Haspelmath and Tadmor eds.), lexibank edition | Intercontinental Dictionary Series (Key and Comrie eds., 2023), lexibank edition |
| Retrieval | `lexibank/wold` at `1df62b9bdc7292b35982aea49b4d5bd1951f6f3e`, folder `cldf` (`fetch_data.sh:7-8`) | `lexibank/ids` at `94d9982f2a2e3b2f8b4c352109a3e642c441d6e6`, folder `cldf` (`fetch_data.sh:9`) |
| Local paths | `data/external/wold/{forms,borrowings,parameters}.csv` | `data/external/ids/{forms,languages,parameters}.csv` |
| Files not fetched | Languages, contributions, contributors, media, metadata, sources | Metadata, sources, chapters |
| License | CC BY 4.0: `DATA_SOURCES.md:12`, and the dataset's own `cldf-metadata.json` | CC BY 4.0: `DATA_SOURCES.md:13`, and the dataset's own `cldf-metadata.json` |
| Loader | `load()`, `src/run_shared.py:14-19`. `src/run_shared2.py:6` imports it, and `lang()` at line 10 codes the words | Module level, `src/run_confirm.py:15`, with `clean()` at 17 and `lang()` at 19-24. `src/run_confirm4.py:23` reloads it for more languages |
| Dictionary use | `src/known.py:34` | `src/known.py:35`, called from `src/run_confirm2.py:9` and `src/run_confirm4.py:65` |
| Role | Learning and the first tests | Tests on a second database |

## Fields

### WOLD

| Field | Status | Evidence |
|---|---|---|
| Concept ID | **Observed**, incomplete | `Concepticon_ID` in `parameters.csv`, filled for 1,459 of 1,814 meanings. Joined through `Parameter_ID` at `run_shared.py:16`; words without it are dropped there |
| Borrowed status | **Observed** | `Borrowed` in `forms.csv`, five levels. The loader keeps level 1 with a named donor as loans and level 5 as native, and drops levels 2 to 4 (`run_shared.py:19`). "Native" is therefore **derived**: the source says "no evidence for borrowing" |
| Donor label | **Observed**, then **derived** | `Source_languoid` in `borrowings.csv`. The code merges some labels, such as Old French into French and Middle Chinese into Chinese (`realdata.py:4`, applied at `run_shared.py:16`) |
| Source form | **Observed**, incomplete | `Source_word` in `borrowings.csv`, filled in 20,625 of 21,624 rows. Read at `run_shared.py:16`; used only to score guessed source forms (`run_shared2.py:108-115`). Its spelling or transcription system is **unverified** |
| Source meaning | **Observed**, not used | `Source_meaning`, filled in 20,671 of 21,624 rows |
| Link to a source record | **Observed as empty** | `Source_Form_ID` exists but has no value in any of the 21,624 rows. It would point to a form record, not to an etymon |
| Etymon ID | **None found** | No column with this role in the three fetched files. The unfetched files were not searched, so this is **unverified** for the dataset as a whole |
| Direction | **Observed** as recipient to stated source | Each row points from `Target_Form_ID` (the recipient word) to a source word and languoid. It does not state individual sound changes |
| Direct or mediated | **Observed**, partly used | `Source_relation`: 17,677 `immediate` and 3,947 `earlier` rows. The loader drops `earlier` (`run_shared.py:15`) |
| Certainty of source | **Observed**, not used | `Source_certain`: 20,745 `yes`, 879 `no` |

### IDS

| Field | Status | Evidence |
|---|---|---|
| Concept ID | **Observed** | `Concepticon_ID` in `parameters.csv`, filled for all 1,310 meanings. Joined at `run_confirm.py:15` |
| Loan flag | **Observed as empty** | `Loan` exists in `forms.csv` but holds no value in any of the 437,900 rows |
| Cognate information | **Observed as empty** | `Cognacy` exists but holds no value in any row |
| Donor label, source form, etymon ID, direction | **None found** | No column with these roles in the three fetched files. The `Comment` field has text in 60,339 rows and was not searched, so mentions there are **unverified** |
| "Like Spanish" and similar marks | **Derived** | Likeness to a dictionary word of the same meaning (`run_confirm2.py:10-14`, `run_confirm4.py:59`). Not a loan label from the source |
| Loan judgments in `results/confirm*_judged.csv` | **Derived** | Made by Claude, not by a specialist |
| `kind='native'` | **Derived, and not a claim** | `run_confirm.py:23` sets it for every word so that shared code runs |

## From source to the shared-source tests

1. **Learning.** `train_table()` (`run_shared2.py:25-32`) pairs words from two recipient languages that have the same donor and the same concept ID. Nothing checks that both come from the same source word. These pairs are weak labels, not same-etymon pairs.
2. **First tests.** `run_shared.py` and `run_shared2.py` use WOLD words and donor labels.
3. **Second-database tests.** `run_confirm.py`, `run_confirm2.py` and `run_confirm3.py` use IDS words with a model learned from WOLD. `run_confirm4.py` does the same with one model for all tests.

**Known fault in step 3.** WOLD and IDS words share one cache keyed by language name (`run_confirm.py:20`). Hausa is in both, so the WOLD list was used for Hausa in `run_confirm.py`. `run_confirm4.py:64` empties the cache first.

## What supervision exists

| Needed for #3 | WOLD | IDS |
|---|---|---|
| Recipient word with stated donor | Yes, observed | Not found in the fetched structured fields |
| Donor form for a recipient word | Yes for many, observed, notation unverified | Not found in the fetched structured fields |
| Two recipient words confirmed to share an etymon | Not found in the fetched structured fields. Matching donor and source word could suggest candidates, but that would be derived and would need checking | Not found in the fetched structured fields (`Cognacy` is empty) |
| Mediated chains | Partly, through `earlier` rows that the loader now drops | Not found in the fetched structured fields |

## Unresolved questions

1. 654 recipient words have more than one `immediate` source row. The loader keeps the first (`run_shared.py:15`). Are these alternative proposals, compounds with several sources, or both?
2. Which notation does `Source_word` use for each donor: spelling, transliteration or IPA? `run_shared2.py:109` treats all of them as sounds.
3. Should rows with `Source_certain` = `no` count as disputed?
4. Can `earlier` rows be ordered into chains? No order field was found in the fetched file.
5. Which merged donor labels should be kept apart for a sound-change model, given that Old French and French have different sounds?
6. Do the unfetched WOLD files, or the IDS and WOLD comments, hold etymon information?

## How this was checked

Column names and filled values were read from existing copies at the pinned commits. Nothing was downloaded for this ticket. Counts are of non-empty cells. SHA-256 of the files read, first 16 digits:

| File | SHA-256 |
|---|---|
| wold/forms.csv | `2a7e5f5bd9810637` |
| wold/borrowings.csv | `66d1bdc8a5ae9259` |
| wold/parameters.csv | `c06348f803fc4d5a` |
| ids/forms.csv | `53e9cd4ac070d1f2` |
| ids/languages.csv | `bf447f0b9f875a50` |
| ids/parameters.csv | `7b9c36200ce86c80` |

The IDS copy came from a repository clone. Its line endings differ from the file that `fetch_data.sh` downloads, so its fingerprints may differ from a fresh download.

*Written with Claude, an AI model. Not independently reviewed.*
