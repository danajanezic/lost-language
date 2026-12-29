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

## South Asian inputs (sections 12 to 18)

These files are read from local copies and are not redistributed here. SHA-256 of the copies used:

| File | SHA-256 |
|---|---|
| `nel/forms.csv` (NorthEuraLex, CLDF) | `30601828761662c5bf8a3f1e4d8f07aa7de485a48ce2e165dd5e8f4017f21565` |
| `nel/languages.csv` | `47f2b7190b3ebe5d978805474a65c7b63707190eb1a2ac400234a64cb7c20df0` |
| `nel/parameters.csv` | `b32bacf932a08b511e762d0fb14093314cb43d791626737a53a90f8a7213206b` |
| `jambu/forms_full.csv` (Jambu, moli-mandala/data) | `15191ed1fb6d43a53c877196a324f5bb60e54cc87d9a76cb7a3c32119dd0997d` |

The NorthEuraLex files are `cldf/` of `lexibank/northeuralex` at `e9a8119f25cf6078299132d8c4e7db338d46ff23` (tag v4.1); a fresh download at that commit gives the same three hashes. The Jambu word table is `cldf/forms.csv` of `moli-mandala/data` at `4e9cc2fec595946387a6e6e56691ba05ff15e159`, a Git LFS object whose identifier is the hash above. `SOUTHASIA=<folder> sh fetch_data.sh` fetches all four and prints their hashes. The Jambu download step in that script was written from the local clone and has not been run again from scratch.

## Greek and Latin dictionaries (sections 35 and 36)

Read from a local copy and not redistributed here. `PerseusDL/lexica` at commit `1c34cdf756c63cf37db61bd366d733431dbd7aa0`, folders `CTS_XML_TEI/perseus/pdllex/grc/lsj` (Liddell-Scott-Jones) and `CTS_XML_TEI/perseus/pdllex/lat/ls` (Lewis & Short). License: CC BY-SA, credit to the Perseus Digital Library, http://www.perseus.tufts.edu/.

| File | SHA-256 |
|---|---|
| `lat/ls/lat.ls.perseus-eng1.xml` | `421782f2b444f2705077745e7b0455314bb0ebaee3d66acf0110f88e4b5a121c` |
| `lat/ls/lat.ls.perseus-eng2.xml` | `933ba8fde0ef06823f69a130c95ba6f345ece3cb1603514b17972d1edd421d32` |
| `grc/lsj/*.xml`, the 27 files concatenated in the shell's sorted order (`cat grc/lsj/*.xml`) | `540b6f365eaab96a346ec2c595e8bdccd8a7aa603fb7a189700375eae107dfe5` |

The Latin word list of section 35 is typed into `src/run_medit.py`. It follows chapter 4 of A. M. Wigman, *Unde vēnistī? The Prehistory of Italic through its Loanword Lexicon* (Leiden 2023, hdl.handle.net/1887/3655644), as read from the online copy on 29 December 2026 through an automatic text summary. The summary called its own lists partial, and they have not been checked against the PDF by a person.

## de Vaan's dictionary as linked data (section 41)

`CIRCSE/EtymologicalDictionaryLatin` at commit `91fceb590f6b278609e41d3dc4da8350a2809b34`, file `data/BrillEDL.ttl`, passed as the fifth argument of `src/run_medit7.py`. License CC BY-NC-SA 4.0; the dictionary itself is copyrighted by Brill. Not redistributed here.

## Word Formation Latin (section 44)

`CIRCSE/WFL` at commit `4b860dd8b1ad0a28dff164eb96c74174ec4f9a3a`, file `derivational_db.sql`, passed as the sixth argument of `src/run_blind3.py`. Not redistributed here.
