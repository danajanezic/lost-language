# Data sources and licenses

The MIT license covers the code only. Files that contain words or glosses from the sources below carry those sources' terms. Check each source before reusing its data.

**Included in this repo**

| Files | Source | License |
|---|---|---|
| `data/wiktionary/*`, and the Estonian, Russian and Greek results | English Wiktionary origin categories, downloaded 27 and 28 December 2026. Words were filtered and grouped. | CC BY-SA 4.0 |
| `data/akkadian_pairs.json`, `data/akkadian_loans_used.csv`, `results/step3*`, `step5*`, `step6*` | ePSD2, the electronic Pennsylvania Sumerian Dictionary, and Oracc glossaries (cams/gkab, rinap4, saa01). Words were filtered, matched and scored. | CC BY-SA 3.0 (Oracc) |
| `results/step1_hungarian.csv`, `results/step2_minority.csv` | New Hungarian Etymological Dictionary (Gerstner ed.), CLDF edition by Viktor Martinović | CC BY 4.0 |
| `results/real_results.csv`, `results/step4*`, `results/shared*` | World Loanword Database (Haspelmath and Tadmor eds.), lexibank edition | CC BY 4.0 |
| `results/confirm*` | Intercontinental Dictionary Series (Key and Comrie eds., 2023), lexibank edition. Words were respelled, matched and judged. | CC BY 4.0 |
| `results/ancient_*` | Intercontinental Dictionary Series and World Loanword Database (both CC BY 4.0), and ePSD2 (CC BY-SA 3.0, Oracc). Words were respelled, matched and judged. | CC BY-SA 3.0 for the Sumerian words, otherwise CC BY 4.0 |
| `results/spanish_*.csv` | lexibank/sabor | CC BY 4.0 |
| `docs/encoding_test/*` | A passage from Shakespeare (public domain) and lines of a Sumerian text from the ETCSL edition in oracc/etcslatf | Oracc/ETCSL terms for the Sumerian lines |

**Downloaded by `fetch_data.sh`, not included**

lexibank/wold, lexibank/ids, lexibank/sabor, loanwordbank/gerstnerhungarian, ePSD2 data from uyumyuuy/hubur, Oracc glossaries from ckanchan/oraccjsonmirror, and WordNet 3.0 (Princeton University) from nltk/nltk_data. The script pins the GitHub sources to the exact versions used; WordNet is checked against a fingerprint instead.
