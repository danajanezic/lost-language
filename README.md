# lost-language

Can a language that left no records be detected from the words other languages borrowed from it?

This project hides the origins of known loanwords and asks a statistical method three things: was anything borrowed, from how many languages, and which words came from which? It uses only the sounds of words, plus word meanings in one test. No large language model is part of the method.

**Short answer so far: partly.** The method often notices that a large group of words was borrowed. It cannot reliably separate one source language from another, and it is not ready to look for unknown words in Sumerian.

## What works and what doesn't

| Question | Result |
|---|---|
| Does it invent a lost language where there is none? | Rarely with a clean list of native words: 0 of 20 runs in Estonian, 0 of 20 in Russian, 0 of 15 in Hungarian, 0 of 15 in Greek. The Akkadian test gave 5 of 10; its native list still contains words that look borrowed. |
| Does it notice borrowing? | Usually, when loans are 80% of the list. Small groups can be missed (27 Swedish words in Estonian: 0 of 20). |
| Does it count one vowel-harmony language as one? | Yes after a fix. Old Turkic loans in Hungarian went from 0 of 15 to 15 of 15. |
| Does it separate two real donors? | No. |
| Does it work when loans are 5% of the list? | No. Close to guessing. |
| Does it work without a list of native words? | No, not on real languages. |
| Can it find Pre-Greek? | It can tell the proposed Pre-Greek words were not inherited, but not that they share one source. |

Full results, with failures and limits, are in [REPORT.md](REPORT.md).

![Real loans among the top 20 picks](results/small_share_test.png)

## How it works

Each word is broken into its consonants, vowels, syllable count and closed syllables. A native sound pattern is learned from words known to be native. The method then looks for groups of words that fit some other shared pattern better, and compares the evidence for zero, one, two or more such groups. Before it reports anything, it runs the same search on native words it already knows, and the finding has to beat that.

## Running it

Needs Python 3.12 or later (3.13 was used).

```bash
pip install -r requirements.txt
./fetch_data.sh                          # about 130 MB into data/external
mkdir -p try && cd try                   # scripts write to the current folder
python ../src/run_greek.py 2             # number of runs per test
python ../src/run_step1.py hungarian 0 2 out.csv
```

`run_step5.py` reads the two files made by `run_step4.py`, so run it inside `results/` or after:

```bash
python ../src/run_step4.py 5 step4_blind_dev.csv 2 dev
python ../src/run_step4.py 5 step4_blind_test.csv 2 test
```

A clean copy of this repo gave the same answers as the saved results in every run compared (steps 2, 3, 4 and Greek, and Hungarian in step 1).

## What's here

| Path | What it is |
|---|---|
| `src/lostlang.py`, `lostlang2.py`, `lostlang3.py` | The method, versions 1 to 3. Version 2 fixed false alarms; version 3 handles vowel harmony. |
| `src/blind.py` | The attempt without a native word list (section 4 of the report) |
| `src/meaning.py` | How often each meaning is borrowed (section 6) |
| `src/greek.py`, `ancient.py`, `wordlists.py`, `realdata.py` | Word lists and spelling-to-sound rules |
| `src/run_*.py` | One script per test |
| `results/` | Saved output of the tests. The script and results of the version 2 false-alarm test are not included yet. |
| `data/` | Word lists. `akkadian_loans_used.csv` needs a specialist's check. |
| `docs/encoding_test/` | An early experiment: English and Sumerian passages rewritten in a made-up sound notation, to see if a language model could read them |

## How this was made

Dana Janezic directed the project. The code, analysis and report were written with Claude, an AI model made by Anthropic. The list of Sumerian loans in Akkadian was sorted by Claude, not by a specialist. None of this has been peer reviewed.

## License

Code: [MIT](LICENSE). The word lists and the results that contain them keep their sources' licenses; see [DATA_SOURCES.md](DATA_SOURCES.md).
