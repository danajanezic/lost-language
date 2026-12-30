# lost-language

Can a language that left no records be detected from the words other languages borrowed from it?

This project hides the origins of known loanwords and asks statistical methods to find them again from the sounds and meanings of words. No large language model is part of the methods.

**Where it stands (sections 58 to 175 of the report; every figure from a test whose rules were committed before it ran, unless marked).**

What it does:

- **Finds borrowed words from two vocabularies alone.** Given two unrelated languages and nothing else, about 88% of the words it lists are loans by the reference database (80% for languages never used while the method was built), and pairs that share nothing give no list: with meanings shuffled, a list appeared in 9 of 2,000 searches (sections 65, 73, 87).
- **Names about seven in ten words of a shared layer**, when "shared" means both words go back to the same source word and the two borrowers kept the word roughly sound for sound: 70% named and 86% of the listed words loans, with the list cut by shuffles of the data (sections 89, 91). That holds for recent Spanish and Russian layers and the centuries-old Arabic layer alike. A stricter cut gives 59% at 90% clean (section 83). By donor, word by word: Spanish 75%, Arabic 66%, Russian 63%, Chinese 12%; two thirds of all listed words are tied to a true same-source partner (section 117).
- **Tells that an unexplained shared layer exists**, with the donor withheld and known sources removed: all 52 pairs with over forty shared words, two times in three for 21 to 40, rarely below ten; alarms on under 5% of pairs with nothing shared (sections 68, 77, 82).
- **Extends a handful of known pairs.** With a dozen or so true pairs as seeds it finds 1.8 times as many of the remaining ones as without, over 20 random splits of six runs; the gain is strong in two runs and absent in one (sections 81, 90).
- **Holds up on data it was not built on.** Run unchanged on a Uralic dataset labelled by other researchers, it gave no alarm on 51 unrelated pairs, detected every recent layer, and 86% of the words it listed were loans (section 92).
- **Lists a layer of any age when the source words are on the other list, in sounds, under the same meaning.** With the donor's own list as the second language, 86% of the loans whose source is there are listed and 16% of the others, medieval Latin and French layers in English and Dutch included (section 97); with English pronounced instead of spelled, 73% against 3% (section 99); on a Turkic layer of Hungarian 1,200 to 1,500 years old, 71% against 2% with living Turkic languages (section 104, few words), and 56% of the whole layer when the reconstructed sources stand among two thousand other Turkic words (of the candidates matched to a source, 91% right) (section 111; 66% with `--more`, development figure, section 112).
- **Ranks a known donor's words to the top** when the donor's own vocabulary is given unmarked (section 58), and confirms whether two specialist-made lists fit each other (sections 46, 56).

What it does not do:

- **It does not say where a word came from.** Two languages can share a word through different routes; a neighbour that borrowed from the same unknown source will hide that source if it is given as "known" (sections 65, 75).
- **It cannot list an old layer whose sources have dropped out of the other list.** Old Germanic and Baltic words in the Finnic languages: one to three in a hundred named, with Old Norse, a larger Old Norse vocabulary, reconstructed Proto-Germanic or Gothic as the second list (sections 92, 102, 107, 114); pooling relatives, learning sound correspondences (even with the answers given), near meanings, any meaning, and searching without a donor all leave it there (sections 93 to 95, 100, 101, 108, 109, 113). By eye about one such loan in five still has its source under the same meaning in a Germanic list (section 96), and for the Turkic layer of Hungarian one in ten by rule (section 106). Age is not the obstacle (section 110); the missing source is. That verdict holds for a 313-meaning basic list. On Finnish and Estonian lists of 1,700 words against reconstructed Proto-Germanic the same tool detects the layer at 29 and 33 standard deviations and lists 197 candidates against 9 in four controls (section 132; the lists have no loan labels, so the candidates' purity and age are not counted). With Russian, French and Spanish set aside as known sources, the Finnish list is 42 words, nearly all Germanic loans of the handbooks by eye (*kuningas*, *saippua*, *neula*, *kaunis*, *airo*), Northern Saami gives 23, Finnish against Lithuanian 6 Baltic ones, and six controls list nothing, though one still passes the detector at 5.2 (section 134). Asking for ten candidates as well as a detection claims nothing on 28 further controls (section 136); the tool now applies that rule. On the world loanword database the same rule claims none of 201 unrelated pairs and 64 of the 79 pairs with a shared layer (section 137). Outside Uralic it claims 8 of 9 old layers (Armenian with Persian, Welsh and Breton with Latin, Romanian and Hungarian with Old Church Slavonic, and others) and none of 9 unrelated controls; it also claims Lithuanian with Sanskrit, which is inheritance: between related languages it cannot tell the two apart (section 138). The worn Iranian layer of the Volga and Permic languages stays out of reach even with four relatives of its source in one list (section 139, goal missed). With the source withheld altogether and two unrelated borrowers compared, a recent source is found (section 137) but an old one is not found reliably: 3 of 8, and only one of the three is the old source (section 140, goal missed). Ranking one borrower against three other borrowers of the same source, on a fresh panel, gave (the gain over single comparisons first claimed here is withdrawn: run one by one the witnesses give the same seven groups, section 160): 7 of 8 fresh configurations claimed and none of 8 controls, with the withheld source's words on the lists (Albanian's Ottoman words recovered from Lezgian, Armenian and Mari), though several sources of different age come out mixed (section 141). By rule on labelled weak pairs the same recipe claims 8 of 22 groups (goal of 60% missed), no negative group of 27, and its candidates are 83% labelled loans: it helps when the witnesses share the source and hurts when some do not (section 143). Screening the witnesses first and merging the better ones does no better (10 of 22, goal missed), though it stays safe (0 of 27 negative groups); a claimed layer can also run from the ranked language to a witness, which the tool cannot tell (section 145). A first rule for the direction (is the word at home among each side's relatives?) called 3 of 10 known cases right (section 146, goal missed). With `--more` the old layers gain: 13 of 18 claimed against 12 plain, the Latin words listed for Welsh, Breton and Albanian roughly double, and no control of 21 changes (section 147). Telling inheritance from borrowing by the share of basic meanings works one way only: every borrowed layer is poor in them (17 of 17), but inherited sets are often no richer (section 149, goal missed). Giving the ranked language's closest relative as known source removes much of the inheritance (Lithuanian with Sanskrit 46 words to 11) but not enough: 7 of 9 inherited pairs are still claimed (section 168, goal missed). On 19 pairs sharing no language it claims 7 of 8 layers and none of 8 unrelated controls, but also all 3 distantly related European controls, which turn out to share learned and trade words (section 150, goal missed). In the ancient Near East the present tool claims Sumerian with Akkadian on 48 words, nearly all textbook loans (merchant, table, potter, chair, gate), and no control of 12; Elamite and Hittite, with small lists, are not reached (section 152, goal missed at 1 of 3). With that Sumerian list the South Asia question was asked again: controls hold (5 of 5 and 0 of 33) and none of eleven South Asian languages shares a layer with Sumerian or with the three Mesopotamian lists together (section 153). A witness only distantly related to the source can still show a layer: Persian's Arabic words are found through ancient Aramaic (31 words), though three other Arabic layers give 10, 9 and 1 (section 155, goal met at 4 of 7). Against Akkadian none of the five is claimed (section 161, goal missed); part of that is the Akkadian list's smaller coverage, and the rest is not separated between its dictionary keying and its distance (section 172). On a benchmark whose 132 pairs follow from a rule, it claims 26 of 29 layers of 30 labelled words or more (17 of 17 at 100 or more) with 84% of candidates labelled loans; 3 of 72 pairs without labelled words of the witness's kind are claimed too, each on real loans that came through a third language (section 158, goal missed by one pair). With English, Spanish and Russian given as known sources none of the 72 is claimed, at a price: 20 of 29, the losses being mostly layers the witness shows only as a relative or go-between of the source (section 159 and its note, goal missed). Frozen beforehand as "one widely borrowed language as known source" and tested on five fresh witnesses, the policy claims none of 41 negative pairs and 6 of 11 positives: every layer of 83 words or more, none under 70 (section 173, goal missed). Much of that was the English witness list being in spelling: against an English list in sounds the same pairs give twice the candidates and 5 of 7 claimed, the two missed being layers of 46 and 34 words (section 174, goal missed by one). Stated beforehand for French and Portuguese turned into sounds by rule, the same effect held, narrowly: both layers claimed, no negative of ten (section 175). With the recorded source itself as witness, by rule inside the loanword database, 9 of 11 pairs are claimed once eligibility is fixed by an explicit list of names (sections 165, 170), among them Japanese and Vietnamese against Mandarin; White Hmong against Mandarin is not, and Indonesian's Dutch words are lost when English is the known source (goal missed both times).
- **Give it sounds, not a historical spelling.** With English spelled, 42% of its loans in five languages were listed; pronounced, 55% (section 98).
- **It fails on layers rebuilt syllable by syllable**, such as Chinese words in Vietnamese and Japanese (sections 63, 81, 83). A second kind of evidence, pieces that recur opposite each other in compounds, raises the true pairs listed for Japanese against Mandarin from 41 to 61 of 222 in development, adds a fifth more Chinese words in a blind test (33 against 27 for Vietnamese against Japanese; a third was asked for) and stays quiet on sixteen controls (sections 119 to 122); it is a separate script, `find_pieces.py`.
- **It is precise, not complete.** For most languages it lists a tenth to a fifth of their loans, since a word can only be found if the other language has it too (section 73).
- **Small layers often give nothing**, and chains of borrowing can pass for a shared source about one time in ten, a figure known only loosely (section 48).
- **Nothing was found for the Indus question.** With its controls passing, the detector sees no layer shared between eleven South Asian languages and Akkadian or Elamite; that excludes some forty recognisable everyday words, not a handful of trade terms (sections 72, 82, 86).

Earlier sections of the report say several times that the words of an old layer cannot be named. Section 80 found the count behind that was wrong (most "shared" pairs were different words), and sections 81 and 83 replace it.

The method that works compares several unrelated languages that borrowed from the same hidden source. Looking at one language alone does not work well enough. Applied to South Asia and Mesopotamia, the question that started the project, it finds nothing that survives its controls.

## Several languages at once

Tested with rules and goals fixed beforehand. The method was not told the hidden language or which words were loans. A source counts as found only if enough of the languages show support of their own.

| Question | Result |
|---|---|
| Does it find a source shared by eight languages with few loans each? | 19 of 20 sets |
| Does it find a source shared by all of three languages? | 20 of 20 qualifying sets, all with Russian contact. On an earlier, harder mix of sets: 45 of 60 |
| Does it raise false alarms? | 0 of 40 control sets of eight, 0 of 80 control sets of three |
| Does the list check hold on data it had never seen? | Yes, once so far. Romanian's old layer of words with Albanian counterparts (37 words, a disputed remnant of a lost Balkan language or of early Albanian) fits the unmarked Albanian vocabulary at 27.0 against a highest random list of 12.9. Hungarian loans in Romanian, which Albanian lacks, give 0.8; shared Turkish loans give 30.4. Rules were committed before the run (section 56). A blind search on the same pair, with no list given, narrowly missed both its bars (area under the curve .747 against .75; 7 of the top 20 words from the layer against 8), though seven in twenty is ten times the base rate (section 57) |
| Can it find such a layer without being given a list? | Yes where the layer is large and the words are still close: on two pairs never used before, with rules committed first, it set aside what known sources explain and ranked the rest. For Selice Romani and Hungarian 19 of the top 20 words are Hungarian loans (area under the curve .83); for Lower Sorbian and German 17 of 20 (.79). Not yet for a thin, old layer: the Latin and Greek blind runs failed, and Romanian and Albanian narrowly missed (sections 42 to 45, 53, 54, 57, 58) |
| And when the donor itself is gone, with only two borrowers as witnesses? | Partly. With the donor withheld, the top 20 words were mostly the donor's in all fifteen runs, but both goals fixed beforehand were missed (1 of 6 and 1 of 5): two borrowers share only part of the donor's words, the list also picks up other shared sources, and the chance value is too coarse to make a list when the overlap is small (section 59). A finer chance value fixed the last point; adding a third witness made the lists worse, and that goal was missed too, 6 of 11 (section 60). One witness with the finer chance value, as a frozen rule on unscored pairings: 10 of 14 against a goal of 11. Recent layers work (ten of twelve Spanish runs, lists about 90% right); old layers give almost nothing (section 61). A looser list rule gives old layers long candidate lists (Vietnamese against Japanese: 221 words, 115 of them Chinese loans, with Chinese withheld), but they are a third to a half right and the goal set for them was missed, 5 of 13 (section 63). A further test, 5 of 12 against a goal of 9, split by donor: Russian withheld 4 of 4, including a layer under 5% of the vocabulary; English through Hawaiian or Japanese 1 of 8, because those languages rebuild borrowed words (section 64) |
| With no donor and no source lists at all, can it at least find the borrowed words? | Yes. Given two unrelated languages and nothing else, on 841 pairings not scored before and with rules committed first, 88% of the 1,408 different words it listed are labelled loans in the reference database (80% for the seven languages never used while the method was being designed) (92.5% if each listing is counted, as first reported; loans are 24% of the vocabulary on average; with shuffled meanings it lists almost nothing), and 556 pairings that share nothing rightly gave no list. It does not say where the words came from, and it finds mostly recent, little-reshaped loans (sections 65, 73) |
| And can it single out the words from an UNKNOWN source, given lists of the known ones? | The lists come out clean but short. With known sources set aside first, 45 of the 49 words listed over ten runs were from the withheld donor, against 47 to 91% without that step. But the goal needed four lists of ten words or more and got two: the known-source word lists available here lack most of the meanings where loans cluster (section 66). With complete known-source vocabularies the lists stay clean (18 of 19, 20 of 23) but most vanish: the earlier lists were being carried by recent English words, and the older Arabic layer behind them is not certain word by word (section 67) |
| Can it at least tell that an old, unexplained layer is THERE? | Yes. With the donor withheld and English removed as a known source, it detected a shared layer in 8 of 10 old-layer pairs (Arabic in Swahili, Hausa, Kanuri and Archi; Chinese in Japanese and Vietnamese) and raised no alarm on 10 unrelated pairs; rules committed first. On pairs chosen by rule it found 91% of 76 layers of thirty shared words or more, and raised an alarm on 7% of 200 pairs with none by the labels (bar 5%, missed); most of those alarms are real sharing that reached the two languages under different labels (section 76). With the bar raised and tried on 300 further pairs the alarm rate is 4.7%, which meets the 5% bar (section 77). It still cannot say reliably WHICH words belong to such a layer: adding evidence over three or four witnesses gave lists of 35 to 75 words that are about two-thirds right, and that goal was missed, 0 of 7 (sections 68, 69). A later check (section 80) found that the pairs these tests counted as 'true' were mostly different words that merely share a donor: of the pairs that really go back to one source word, the strict list holds about four in ten for the Arabic layer, and a seed experiment built on the wrong pairs (section 78) is withdrawn. Rerun with pairs that share a source word, a dozen or so known pairs as seeds let the search name more of the remaining ones in 6 of 6 runs (29 of 124 against 13 without seeds; section 81). The Chinese layer in Vietnamese and Japanese stays out of reach |
| Is there a tool I can run on my own word lists? | `src/find_layer.py`: two vocabularies as CSV (columns form, meaning), optional known-source vocabularies. It lists borrowed words, says whether an unexplained shared layer is there, and gives a candidate list clearly marked as untested. `src/check_lists.py` checks two specialist-made lists against each other (sections 55, 70) |
| Does that detector say anything about the Indus question yet? | No. Applied to South Asian languages against Akkadian and Elamite, its own negative control failed (2 false alarms in 11 against a language of Chile), so its answers may not be read. The material has many dialect variants per meaning and very short words, which the detector was not built for (section 71). Repaired for such material (one word per meaning, no nursery or function words, no very short words), its controls hold, and it finds no layer shared between eleven South Asian languages and Akkadian or Elamite beyond what known sources explain; that rules out a layer of forty or more recognisable everyday words with confidence and one of twenty only at even odds, not a handful of trade words (sections 72, 82) |
| So how much of a shared layer does it actually name? | Counting a word as shared only when both languages' words go back to the same source word: on 79 pairs with such a layer, the strict list names 60% of it (median), and 90% of what it lists are loans; Spanish 62%, Russian 52%, Arabic 52%, Chinese in Vietnamese and Japanese about none. One check was missed: 72% of pairs gave a list of ten words or more, where 80% was asked (section 83) |
| Can it tell a shared source from a chain of borrowing (A with B, B with C, nothing common to all)? | Not with the rule used above: it called 70 of 214 chains (33%) a source shared by all three. Asking every pair of the three to pass cuts that to 20 of 214 (9%) and keeps 25 of 34 true sets; more than half of the chains that still pass have one language, Seychelles Creole, in the middle. Re-read under the stricter rule, the earlier known cases keep their results (Russian 39 of 40, Arabic 16 of 16, Spanish 11 of 54 against 14 before, controls 0 of 140). About one chain in ten would still pass (section 48) |
| Are the word links right? | 84% of a sample of 210 |
| Can it pick loans in a language it did not use? | 15.0 of its top 20 on average, against 4.7 from word meaning alone |
| Does it work on older contact with a known answer? | Yes under the strictest rule reached (stand-ins from near and far, random outsiders, five draws): Arabic before about 1900, 5 of 5 languages; old Chinese, 8 of 9; Sanskrit in Southeast Asia, 5 of 5; outsiders 0 of 16 (sections 20, 23). Akkadian, 2,500 to 4,500 years old: 2 of 4 languages with the usual model, 4 of 4 by a thin margin with a model learned from older loans (section 25) |
| Does it see known ancient contact in South Asia? | As a check of the scorer, yes; this is not a discovery, since the specialist marked the words partly for that resemblance (section 47). Given the Sanskrit words that Turner's dictionary derives from Dravidian, it links them to Tamil and Proto-Dravidian with strong evidence (29 and 32, level 8.1) and recovers textbook loans (section 27) |
| Does it find a lost language in South Asia? | No. Nothing between the South Asian lists and Sumerian, Akkadian or Elamite in any version (sections 12 to 26). Sanskrit's unexplained words are shared with Nihali beyond a matched baseline, but that disappears once words shared with modern Indo-Aryan are set aside. The same filter also removes words with a known older source, so it does not show how the words travelled. Rechecked without the filter and against random lists, the words Turner assigns to Munda are over-represented in Nihali and in its Munda neighbour Korku: contact, most simply Munda contact, not a lost source (sections 28 to 32, 47, 51) |
| Does it find a really lost language anywhere? | In one checkable case. Latin words that a specialist traces to an unknown source fit the Greek words of unknown source (evidence 13.6, level 8.1, 5 of 5 draws). The Latin words for which he found no Greek counterpart give -0.05, random Latin nouns 1.1. A second measure, learned from 3,540 known Greek loans in Latin, puts 23 of his 28 Latin-Greek pairs below the range where 95% of real loans lie, so most do not look like plain loans from Greek. It reproduces his judgment; it cannot rule out very old loans through Greek. The part of the Latin list that a dictionary does not mark as Greek loans scores above 39 of 40 random lists of the same size, one short of the rule set beforehand. Counting linked words instead, that part has 6 against at most 2 in 40 random lists, and the list without Greek counterparts has 0; this was the fourth look at the same list. A replication on a fresh list, Latin words of doubtful etymology per an 1879 dictionary, linked nothing; that list turned out to be mostly ordinary inherited words. A second fresh list, de Vaan's Latin words without an Indo-European source minus Wigman's, did no better than random lists. Two blind runs, where the method had to find the words itself from the full dictionaries, failed: the leftover was swamped by derived and compound words. A third blind run on simple words only at first met two of its three checks, but when a flaw a reviewer found was fixed (the inherited words must be split before the pattern is learned) both signals shrank to about p = .04 and only one check was met. A further check against de Vaan's dictionary, made afterwards, did not agree: three in ten of the leftover words have an accepted Indo-European source. A fourth blind run ranked the words instead: Wigman's words rank higher than others (area under the curve .65, p = .001, exactly at the bar), but the top of the ranking is crowded with numerals and unmarked Greek loans. With a specialist's list on the Greek side only, it failed too: it linked 4 of his 41 Latin words where it had linked 19 when given both lists. So the method can check whether two specialist-made lists fit each other; it cannot be pointed at a whole vocabulary (sections 35 to 45, 53, 54) |
| How many shared words does the search need? | Twenty planted meanings were the smallest tested number that was always found; ten were not. This does not bound what survives in the real lists (section 22) |
| And on a short list of 100 words, with loans that have aged? | Twenty shared meanings were found in every trial, even after six sound changes a side and with half lost on one side. Five to ten were found two to five times in five. So "nothing found" for a short list means "not twenty" (section 50) |
| What went wrong along the way? | A word-loader bug (section 11), a filter that depended on Python's hash order (section 21), stand-ins that were too easy to beat (sections 14, 20), and filters that removed the very loans being looked for (section 27). Each was found by a failed goal or by the independent reviews in the issues |

Claude judged the links and picks, not a specialist. Earlier versions of this page said the method found 57 of 60 sets of three. That rule could also count sets where only two languages shared a source.

Sections 9 to 83 of [REPORT.md]. [TESTS.md](TESTS.md) logs every run from section 34 on(REPORT.md) have the details and limits. Sections 12 to 18 were corrected by section 21 and should be read with it.

## One language at a time

| Question | Result |
|---|---|
| Does it invent a lost language where there is none? | Rarely with a clean list of native words: 0 of 20 runs in Estonian, 0 of 20 in Russian, 0 of 15 in Hungarian, 0 of 15 in Greek. The Akkadian test gave 5 of 10; its native list still contains words that look borrowed. |
| Does it notice borrowing? | Usually, when loans are 80% of the list. Small groups can be missed (27 Swedish words in Estonian: 0 of 20). |
| Does it count one vowel-harmony language as one? | Yes after a fix. Old Turkic loans in Hungarian went from 0 of 15 to 15 of 15. |
| Does it separate two real donors? | No. |
| Does it work when loans are 5% of the list? | No. Close to guessing. |
| Does it work without a list of native words? | No, not on real languages. |
| Can it find Pre-Greek? | From Greek alone it can tell the proposed Pre-Greek words were not inherited, but not that they share one source. With Latin as a second witness it does better: see section 35. |

Full results, with failures and limits, are in [REPORT.md](REPORT.md). The figure was corrected on 28 December 2026 after a reviewer found that tied scores had inflated some of its values ([issue #1](https://github.com/danajanezic/lost-language/issues/1)).

![Real loans among the top 20 picks](results/small_share_test.png)

## How it works

**Several languages.** Words with the same meaning are compared across unrelated languages. The likeness has to beat the same comparison with the meanings shuffled. Which sounds replace each other in borrowed words is learned from other, known donors.

**One language.** Each word is broken into its consonants, vowels, syllable count and closed syllables. A native sound pattern is learned from words known to be native. The method then looks for groups of words that fit some other shared pattern better, and compares the evidence for zero, one, two or more such groups. Before it reports anything, it runs the same search on native words it already knows, and the finding has to beat that.

## Checking two lists of your own

The one thing the method does reliably is to check whether two word lists fit each other beyond chance. `src/check_lists.py` does that for lists you supply.

```bash
python ../src/check_lists.py ../data/external/ids/ myrun A.csv B.csv POOL.csv
```

- `A.csv`: the short list under suspicion, for instance words of one language that a specialist thinks come from an unknown source.
- `B.csv`: the list to compare with, from another language.
- `POOL.csv`: ordinary words of A's language, at least three times as many as A. Random lists are drawn from it to set the chance level.
- Each file has the columns `form` (broad phonetic spelling or scholarly transliteration) and `gloss` (a short English meaning).

It prints the evidence, the same figure for 40 random lists, whether A is supported (above all 40), and the word pairs it links. Tried on the Latin and Greek lists of section 46 it gives 28.8 against a highest random list of 2.8, and 0.7 against 3.4 for the Latin words without Greek counterparts.

What a "supported" means and does not mean: the two lists fit each other. It does not show a lost language, or which way the words travelled, and the tool cannot find such words in a whole vocabulary (sections 42 to 54). It is reliable with about twenty shared words in a list of a hundred and misses about half the time with five to ten (section 50).

## Running it

Needs Python 3.12 or later (3.13 was used).

```bash
pip install -r requirements.txt
./fetch_data.sh                          # about 170 MB into data/external
mkdir -p try && cd try                   # scripts write to the current folder
python ../src/run_greek.py 2             # number of runs per test
python ../src/run_step1.py hungarian 0 2 out.csv
python ../src/run_shared2.py shared2                       # several languages, first database
python ../src/run_confirm.py ../data/external/ids/ confirm   # several languages, new database
python ../src/run_confirm3.py ../data/external/ids/ eight 8  # eight comparison languages
python ../src/run_confirm4.py ../data/external/ids/ third    # stricter test (about 45 minutes)
python ../src/run_confirm5.py ../data/external/ids/ fourth third_sets.csv   # follow-up (over an hour)
```

`run_step5.py` reads the two files made by `run_step4.py`, so run it inside `results/` or after:

```bash
python ../src/run_step4.py 5 step4_blind_dev.csv 2 dev
python ../src/run_step4.py 5 step4_blind_test.csv 2 test
```

A clean copy of this repo gave the same answers as the saved results in every run compared (steps 2, 3, 4 and Greek, and Hungarian in step 1).

### Compounds rebuilt sound by sound

For a layer that came in as compounds and has since lost its resemblance (Chinese words in Japanese or Vietnamese), `find_pieces.py` adds a second kind of evidence: pieces that recur opposite each other. One of the two languages must mark its syllables. It reads languages of the loanword database by name:

```
python src/find_pieces.py <ids cldf folder> <out prefix> x x Japanese MandarinChinese        # the second language marks syllables
python src/find_pieces.py <ids cldf folder> <out prefix> x x Vietnamese Japanese swap        # the first one does
```

It prints three lists (sound alone, pieces alone, both together). Tested as safe on sixteen pairs with nothing shared; its gain over sound alone was a fifth in the one blind test (sections 119 to 122).

## What's here

| Path | What it is |
|---|---|
| `src/lostlang.py`, `lostlang2.py`, `lostlang3.py` | The method, versions 1 to 3. Version 2 fixed false alarms; version 3 handles vowel harmony. |
| `src/shared2.py`, `run_shared2.py`, `run_confirm*.py` | The shared-source method and its tests (sections 9 and 10). `shared.py` and `run_shared.py` are version 1. |
| `src/run_ancient.py`, `run_standins.py`, `run_dated.py`, `run_premodern.py`, `links_chinese.py` | Tests on ancient contact (section 11) |
| `src/run_southasia.py`, `southasia.py`, `run_sanskrit.py`, `run_sanskrit2.py`, `run_power.py`, `run_eurasia.py`, `run_power2.py`, `run_indus.py` | South Asian search (sections 12 to 14, 21, 22, 26) |
| `src/run_robust.py`, `run_robust2.py`, `run_robust3.py`, `run_robust4.py`, `run_robust5.py` | Known cases under stricter rules (sections 15, 20, 23 and 25) |
| `src/run_trade.py`, `run_trade2.py`, `run_trade3.py`, `run_trade4.py` | South Asia and Mesopotamia with trade goods (sections 16 to 18) |
| `src/run_turner.py`, `run_neighbours.py`, `run_neighbours2.py`, `run_neighbours3.py`, `run_neighbours4.py`, `run_neighbours5.py` | Turner's foreign-marked Sanskrit words against Dravidian and the neighbours (sections 27 to 32) |
| `src/known.py`, `lostlang4.py` | Matching words to dictionaries of known languages; `lostlang4.py` is an unfinished attempt that was replaced by the shared-source method |
| `src/blind.py` | The attempt without a native word list (section 4 of the report) |
| `src/meaning.py` | How often each meaning is borrowed (section 6) |
| `src/greek.py`, `ancient.py`, `wordlists.py`, `realdata.py` | Word lists and spelling-to-sound rules |
| `src/run_*.py` | One script per test |
| `results/` | Saved output of the tests. The script and results of the version 2 false-alarm test are not included yet. |
| `data/` | Word lists. `akkadian_loans_used.csv` needs a specialist's check. |
| `docs/encoding_test/` | An early experiment: English and Sumerian passages rewritten in a made-up sound notation, to see if a language model could read them |

## How this was made

Dana Janezic directed the project. The code, analysis and report were written with Claude, an AI model made by Anthropic. The list of Sumerian loans in Akkadian, and the word lists in sections 9 to 11, were judged by Claude, not by a specialist. None of this has been peer reviewed.

## License

Code: [MIT](LICENSE). The word lists and the results that contain them keep their sources' licenses; see [DATA_SOURCES.md](DATA_SOURCES.md).
