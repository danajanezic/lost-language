# Finding lost languages from loanwords: results so far

*Written with Claude, an AI model. Where the report describes a judgment or a sorting of words, Claude made it, not a specialist.*

**Bottom line.** Comparing several unrelated languages works on modern loans; studying one language alone does not. In the strictest tests, every language in a set of three, and at least half in a set of eight, had to show support of its own. On new sets of languages, the method found the hidden source in 19 of 20 sets of eight languages with few loans each, and in 20 of 20 qualifying sets of three, all from the Russian sphere. It raised no false alarms in 40 control sets of eight and 80 of three. It was not told the hidden language or which words were loans. On ancient contact it works only partly (section 11), so it is not yet ready for the Indus Valley or for the words older than Sumerian.

Sections 1 to 7 cover the earlier approach, one language at a time. Section 8 explains why that approach has a ceiling. Section 9 covers the shared-source method, section 10 the stricter tests of it, and section 11 ancient contact.

**One language at a time.** The vowel problem is fixed for single donors. Known loans can often be ranked usefully when they make up about 20% or more of a list and a list of native words is available, though Greek needed 40% or more. The method can say that words look borrowed, but it cannot reliably separate one source language from another. The method is not ready to look for unknown words in Sumerian: at a 5% share it is close to guessing, and without a trusted native list it does no better than chance on real languages.

"Ranking score" below means: take one real loan and one native word at random; how often does the method rank the loan as more foreign? 50% is guessing, 100% is perfect.

## 1. Vowel fix

One donor language may now have two vowel classes that share the same consonants. Development used other seeds plus the Russian and Estonian lists. The tests below were run once, after the method was frozen.

| Hidden donors | Right number before | Right number now |
|---|---|---|
| Invented: none (two kinds) | 60 of 60 | 60 of 60 |
| Invented: 1 with vowel harmony (two kinds) | 8 of 60 | 59 of 60 |
| Invented: 1 without harmony | 30 of 30 | 29 of 30 |
| Invented: 2 without harmony | 20 of 30 | 21 of 30 |
| Invented: 1 with, 1 without | 13 of 30 | 25 of 30 |
| Invented: 2 with harmony | 6 of 30 | 23 of 30 |
| Hungarian: none | 15 of 15 | 15 of 15 |
| Hungarian: Old Turkic | 0 of 15 | 15 of 15 |
| Hungarian: Slavic | 0 of 15 | 15 of 15 |
| Hungarian: Latin | 15 of 15 | 15 of 15 |
| Hungarian: German | 15 of 15 | 9 of 15 (worse) |
| Hungarian: Old Turkic + Slavic | 7 of 15 | 0 of 15 |
| Hungarian: Old Turkic + Latin | 0 of 15 | 1 of 15 |
| Hungarian: Slavic + Latin | 1 of 15 | 1 of 15 |
| Hungarian: all three | 0 of 15 | 0 of 15 |

The 7 earlier "right" answers for Old Turkic + Slavic are doubtful, because the old method also split Old Turkic alone and Slavic alone into two. Real donors in the same list are still merged. When the automatic softening of Russian consonants was left out, Turkic + French fell from 4 of 4 to 1 of 8, and Turkic + German from 4 of 4 to 5 of 8. The earlier perfect scores for those pairs were an accident.

## 2. Loans as a small share of the list

Lists of 600 words; separate native words were available for training; 10 runs each.

![Real loans among the top 20 picks](results/small_share_test.png)

Dots are averages, bars run from the lowest to the highest run, and the dashed line is random picking. The runs reuse the same loans, so they are not independent.

**Correction, 28 December 2026.** The first version of this figure was too favorable in places. The test lists put the loans first, so when the method gave many words the same score, loans filled the top places by position alone. A reviewer found this ([issue #1](https://github.com/danajanezic/lost-language/issues/1)). Tied words now share the remaining places at random. Average real loans in the top 20, before and after:

| Test | Share | Published | Corrected |
|---|---|---|---|
| Estonian: Low German | 5% | 6.8 | 1.1 |
| Estonian: Low German | 10% | 9.6 | 2.4 |
| Estonian: Low German | 20% | 8.7 | 7.1 |
| Hungarian: Slavic | 10% | 4.4 | 2.6 |
| Russian: German | 5% | 3.1 | 1.2 |
| Invented languages | 5% | 7.8 | 4.0 |
| Sumerian: Akkadian loans | 5% | 5.5 | 1.7 |
| Sumerian: Akkadian loans | 10% | 7.0 | 5.2 |

All other averages changed by 0.1 or less. Ranking scores and donor counts were not affected. The column `top20_simple` in the result files comes from a simpler comparison method and could not be recomputed, so it may still carry the same error. The `top20` column in `results/greek_hidden.csv`, which this report does not use, was also made before the fix.

When loans were 5% of the list, only 4 to 11% of the words flagged were real loans, depending on the language. The method seldom declares a donor at shares of 5 or 10%.

## 3. Known answers: Sumerian and Akkadian

| Test | Loans 5% | 10% | 20% | 40% | 80% |
|---|---|---|---|---|---|
| Sumerian loans in Akkadian (ranking score) | 55% | 59% | 63% | 70% | 77% |
| Akkadian words in Sumerian (ranking score) | 57% | 65% | 78% | 84% | 89% |

With loans at 80%, both tests found exactly one donor in 10 of 10 runs. With no hidden loans, Sumerian gave 1 false alarm in 10 and Akkadian gave 5 in 10. Part of the Akkadian figure is a labeling problem: the "native" list still contains words that look Sumerian, such as *šakkanakkūtu* and *namerimburrudû*. This counts as a partial pass.

The 441 Sumerian loans in Akkadian are Akkadian nouns that the ePSD2 dictionary gives for a Sumerian noun with nearly the same consonants, minus words Claude judged Semitic, borrowed the other way or doubtful. It is not a published list. It is in `data/akkadian_loans_used.csv` and needs a specialist's check. The 448 Akkadian words in Sumerian are nouns that carry the Akkadian ending *-um*, which was removed. That rule is rough too, and very short leftovers may be easy to spot.

## 4. No trusted native list

**From sounds alone it fails.** With invented languages the ranking score reached 92% at a 20% loan share. On 21 real languages held back for the test it was 51 to 52%, whether loans were 5, 10 or 20% of the list. Natural sound patterns inside real languages swamp the traces of borrowing.

**Meaning helps.** Some meanings are rarely borrowed anywhere (body parts, for example) and others often. This was counted in the other languages and tested on 20 held-back languages:

| What was used | Ranking score |
|---|---|
| Sounds, with rarely borrowed meanings standing in for native words | 64% |
| Meaning alone | 77% |
| Both | 76% |
| Both, with truly native words for training | 83% |

This setup still reported a donor in 70% of tests where every loan had been taken out, so it can rank words but cannot say whether a lost language existed.

## 5. Sumerian: exploratory only

- The no-native-list method failed its own check. When Akkadian words were planted in the Sumerian list, the ranking score was 41 to 44%, below guessing. It saw no sign of a second group in Sumerian, but given that failure this means nothing either way.
- The test covered 15 words that scholars have proposed as pre-Sumerian, such as *simug* "smith", *nagar* "carpenter" and *apin* "plow". By sound they were no odder than other Sumerian nouns of similar length (average percentile 48, where 50 is ordinary). The list was written from general knowledge, and six more, including *engar* "farmer", could not be tested. The same measure separates Akkadian words from Sumerian ones at 71%, so it does pick up some foreignness.

This is not evidence for or against an earlier language.

## 6. Follow-up: ranking by meaning

A model of how often noun meanings are borrowed was built from 903 noun meanings in the World Loanword Database, and carried over to any English gloss through WordNet. Its settings were chosen on modern data only.

| Test | Ranking score, meaning alone |
|---|---|
| 40 modern languages, meanings in the survey | 79% |
| Same languages, meanings estimated because they were kept out of the survey | 70% |
| Akkadian: 171 known Sumerian loans among 2,750 nouns | 60% (95% range 56 to 64) |
| Sumerian: 199 Akkadian words among 2,684 nouns | 59% (95% range 55 to 62) |

This is better than guessing but too weak for a shortlist. Among the top 50 by meaning, 6% were real loans in Akkadian and 10% in Sumerian, against 6.2% and 7.4% in the lists as a whole.

Among the words actually searched, adding sounds did not raise the score usefully: Akkadian 52% by meaning, 58% by sound, 57% together; Sumerian 52%, 39% and 44%.

Using only glosses that match the survey exactly raised the scores only to 62% (Akkadian) and 61% (Sumerian), so estimating missing meanings is not the main cause. A likely reason is that modern borrowing habits (vehicles, containers, manufactured goods) differ from ancient ones, but this was not shown. One retry limited to old loans did not help. It was not a clean test, because the survey's age scores still let in words such as "motor" and "coffee".

The proposed pre-Sumerian words that could be tested (13) ranked exactly average by meaning (50th percentile). No list of Sumerian candidates was produced, because the method did not pass its own checks.

## 7. Ancient Greek and Pre-Greek

Nouns from English Wiktionary origin categories, common endings removed: 503 inherited, 921 tagged as Pre-Greek, 338 of unknown origin, 163 Latin or Semitic loans, 438 place names. Method unchanged; 15 runs per test. "Same length" compares only words with the same number of vowels, because Pre-Greek words are longer on average.

**Can the proposed Pre-Greek words be found among inherited ones?**

| Pre-Greek share of the list | Reported a donor | Ranking score | Same length |
|---|---|---|---|
| none | 0 of 15 | | |
| 5% | 1 of 15 | 51% | 49% |
| 10% | 0 of 15 | 54% | 50% |
| 20% | 2 of 15 | 54% | 52% |
| 40% | 7 of 15 | 65% | 62% |
| 80% | 15 of 15 (one donor in 13) | 76% | 73% |

Low shares used small lists (240 words, so only 12 to 48 Pre-Greek words). Words of unknown origin at 80% were also reported as foreign in 15 of 15 runs (one donor in 12). With Latin loans mixed in, the method still counted one donor in 14 of 15 runs.

**Do other words point to the same lost language?** A foreign pattern was learned from other words, without the Pre-Greek tags, and used to separate proposed Pre-Greek words from inherited words it had not seen (same length; 50% is guessing).

| Pattern learned from | Score |
|---|---|
| Words of unknown origin | 60% |
| Latin and Semitic loans | 58% |
| Greek place names | 58% |
| Other inherited words (control) | 50% |

Known Latin and Semitic loans do as well as the other two sources. So the proposed Pre-Greek words look "not inherited", but nothing here shows that they share one particular source. An exploratory comparison of overall sound profiles, made fair by using equal group sizes, also found no clear difference (place names against Latin: +0.09, 95% range -0.21 to 0.36; against Semitic: -0.01, -0.32 to 0.28).

The cluster -nth- (as in *Korinthos*) appears in 2.6% of the proposed Pre-Greek nouns, 2.7% of place names and 0.4% of inherited nouns, and in none of the 163 Latin and Semitic loans. This pattern was already well known to scholars and is one reason such words are tagged Pre-Greek, so it is not independent support.

**Limits.** The tags probably follow Beekes's dictionary to a large extent, which used sound patterns as evidence; that favors success in the first table. Sounds are read from spelling. Runs reuse the same words.

## 8. Why one language is not enough

To see how much the sounds of a single language can tell, a standard classifier was given the right answers and asked to separate the loans of two donors in the same language. Even so it reached only 73%, where 50% is guessing (semantic field alone: 55%; both together: 73%). A method without the answers cannot be expected to do better. Goals set for this approach, such as counting two donors correctly in 70% of tests, were therefore dropped as out of reach, not met. This check was run interactively and its script is not in the repo.

## 9. Shared source: several languages at once

This follows the original idea behind the project, and the advice in [issue #1](https://github.com/danajanezic/lost-language/issues/1). Take words with the same meaning from unrelated languages. If they resemble each other more than words with shuffled meanings do, the languages probably borrowed from a common source.

The method learns from *other* known donors which sounds tend to replace each other when words are borrowed, how strong a likeness must be, and which meanings are often borrowed. The donor being searched for is always left out of that learning. It is not told the hidden donor, which words are native, or which are loans.

### Goals and results

The goals were written down before the first test. Version 1 was tested once with its rules frozen. Version 2 was redesigned after seeing that data, so its score there is not proof. It was then frozen and run on a different database, the Intercontinental Dictionary Series, on languages it had not used.

| Goal | Version 1, frozen test | Version 2, same data | Version 2, frozen, new languages |
|---|---|---|---|
| Finds the shared source in 80% of sets | 21 of 35 (60%) | 49 of 54 (91%) | **57 of 60 (95%)** |
| False alarms in 10% of sets or fewer | 3 of 70 (4%) | 5 of 93 (5%) | **4 of 60 (7%)** |
| Word links that are right: 75% | 76% | 85% | **88%** (185 of 210 checked) |
| Real loans from the hidden donor in the top 20 for a language not used: 15 | 9.6 | 16.2 | **12.9** with three languages, **14.9** with eight |
| Guessed source form closer to the right donor word than to its other words: 75% | 97% | 99% | **99.8%** |

New languages: 24 sets from Spanish America (21 found), 20 from the Russian sphere (20 found), 16 from the Arabic and Persian sphere (16 found), and 60 sets of far-apart languages as controls.

**The fourth goal is only partly met.** With eight comparison languages instead of three, and nothing else changed, the average over all 42 languages was 14.9, just short of 15. Some of these languages have almost no Spanish loans, so 15 cannot be reached (Tehuelche 2, Goajiro 5, Trumai 0). For the 32 languages that a dictionary count made before the test had shown to have at least 10 Spanish-like words, or that belong to the Russian sphere, the average was 16.7, and 25 of 32 reached 15. That cut-off, and the change to eight languages, were chosen after seeing the three-language result.

### Correction, 28 December 2026: what "found" means, and Hausa

[Issue #2](https://github.com/danajanezic/lost-language/issues/2) asked whether every language in a set supports the shared source, or whether one strong pair can carry the rest. One strong pair can.

- **"Found" means that at least two of the three languages share a source.** In a check on the first database, two languages kept their loans and the third kept only native words. The rule still reported a shared source in 68% of those sets. So 57 of 60 does not show that all three languages borrowed from one source. In 4 of the 57 found sets, one language had fewer than 3 links. In Cofán + Tehuelche + Yagua, Tehuelche had none. In 7 found sets, no word group spans all three languages.
- **Hausa was not new to the method.** In 12 of the 16 Arabic-sphere sets, the script used the Hausa word list of the first database, which the method had learned from, instead of the list in the new database. The claim that all languages were unseen is wrong for those sets.
- **Meaning alone does better than this report implied.** On the first database, ranking an unused language's words only by how often their meaning is borrowed puts 11.9 real loans in the top 20 on average. Scores for goal 4 should be read against that, not against zero.

Section 10 reports stricter tests in which every language must have support, with the right Hausa list, one model that leaves out all target donors, and languages not used before.

### What the numbers do not show

- **Who judged.** The new database does not mark loans. Claude judged the word lists and links by hand, not a specialist. In the three-language round the picks were mixed with random words from the same languages, of which 3% were judged loans from the hidden donor. The eight-language picks reuse those judgments where possible (366 of 840); the rest were judged knowing they were picks. An automatic comparison with Spanish and Russian dictionaries finds fewer: on average 5.4 and 9.4 of the top 20 with three languages. The last goal was scored only on word groups that the dictionaries confirmed as loans. The comparison misses clear loans such as *kawayo* "horse" and *hapõ* "soap".
- **"Same source" is broader than one language.** In the Russian and Arabic spheres many shared words are Persian, Turkic or Arabic. The method says that languages share a source; it does not separate several shared sources from each other. In Spanish America some links are Quechua.
- **The false alarms are not random likenesses.** All four contain real international words, such as Karok *háma* and Rotuman *hamā* "hammer", or Avar *delfin* and Tongan *tolofini* "dolphin". They still count as false alarms, because the sets were chosen beforehand as not sharing a source.
- **False alarms in version 2 depend on the control.** Some "different donors" control sets proved faulty: they did share a source, or had related donors such as Latin and Sranan English. The table leaves those 15 sets out and sets the decision level again (`src/rescore_shared2.py`). At that same level with the faulty sets kept in, it is 14 of 108 (13%). With the faulty sets also used to set the level, it is 9 of 108, but then only 43 of 54 shared sources are found, and 7 and 16 of 54 with 20 and 40 loans. Version 1's figure uses the original controls. The level frozen for the new languages (8.1) is the highest of the reset levels.
- **Few loans.** On the first database, with only 20 loans kept in each language, a shared source was found in 15 of 54 sets; with 40, in 36 of 54. Chinese as the source was found in only 1 of 4 sets even with all loans.
- **Modern words help.** In version 1, leaving out modern-world meanings lowered the top-20 score from 9.6 to 7.2, but detection hardly changed (20 of 33). Ancient contact would have none of these words.

## 10. Stricter tests: does every language support the source?

**All five goals are met, with limits.** The first goal was tested for Russian contact only. The fourth sits exactly on its line, and its words were judged by Claude. The fifth was missed at first and met on new sets after a rule change.

These tests answer [issue #2](https://github.com/danajanezic/lost-language/issues/2). Rules and goals were fixed in the scripts before each run. An independent rerun reported in [issue #6](https://github.com/danajanezic/lost-language/issues/6) reproduced all 120 decisions of section 9 and the development figures below.

### What changed

- **A stricter meaning of "found".** A set of three now counts only if every language has enough evidence of its own (level 14.7), as well as enough evidence in total. On the first database, when only two of three languages shared a source, the old rule said "found" in 111 of 162 sets and the new rule in 8 of 162. The price: with all three sharing, it finds 37 of 54 instead of 49 of 54.
- **One model for everything**, learned only from English, French and Chinese loans. Spanish, Russian and Arabic are all left out at once.
- **Evidence from all comparison languages is added up** when ranking the words of an unused language, instead of taking the single best match.
- **New languages**: 34 from the Americas and 23 from the Russian sphere that section 9 did not use. Two of the Russian-sphere lists are dialects of languages that were used, and most of the others are close relatives of used languages.
- **Hausa** now comes from the right database.

### First stricter test (`run_confirm4.py`)

| Goal, set beforehand | Result | Met? |
|---|---|---|
| 1. Every language supported in 80% of eligible new sets of three | 20 of 20, all from the Russian sphere. No Spanish set qualified, because every draw held a language with fewer than 10 Spanish-like words | Yes, for one sphere only |
| 2. "Shared by all three" reported wrongly in 10% of sets or fewer | 0 of 40 far-apart sets; 0 of 40 sets of two sharing languages plus an outsider | Yes |
| 3. Links right: 75% | 176 of 210 (84%) | Yes |
| 4. Top 20 for unused eligible languages: 15 real loans, and more than meaning alone | 15.1 against 5.6 for meaning alone, 31 languages | Yes, narrowly |
| 5. Eight languages with few loans: found in 80%, with 10% false alarms or fewer | Found 12 of 12, but 2 of 12 far-apart sets passed too (17%) | **No** |

**The sets of section 9, scored again with the stricter rule:** Spanish 10 of 24, Russian 19 of 20, Arabic 16 of 16 (with the right Hausa list), far-apart 0 of 60. So 45 of 60 sets show support from every language, against 57 of 60 under the old rule.

**The 30 new Spanish-contact sets, none of them eligible:** 4 had support from every language, and 18 passed the old rule. Many of these languages have only a handful of Spanish loans in the list.

### Follow-up test (`run_confirm5.py`)

Two problems remained, so two things changed. Both were fixed before the run.

- **Eight languages:** a source is now reported only if at least half of the languages have enough evidence of their own.
- **Meaning scores:** they no longer count Spanish, Russian or Arabic loans. Issue #6 pointed out that they still did, even though the sound learning left those donors out.

| Goal, set beforehand | Result | Met? |
|---|---|---|
| Eight languages with few loans: found in 80% | 19 of 20 new sets | Yes |
| Eight far-apart languages: 10% false alarms or fewer | 0 of 40 new sets | Yes |
| Every language supported in 80% of eligible sets of three | 20 of 20, Russian sphere only (same sets as above) | Yes, for one sphere only |
| "Shared by all three" reported wrongly in 10% or fewer | 0 of 80 (same sets as above) | Yes |
| Top 20 for unused eligible languages: 15 | 15.0, against 4.7 for meaning alone; 21 of 31 languages reach 15 | Yes, with no margin |

- **The old rule for eight languages was poor.** On the 40 new far-apart sets it would have reported a source in 18. The "14.9 with eight languages" figure in section 9 concerns ranking and is not affected.
- **The leak in the meaning scores hardly mattered.** With the earlier scores the figures are 20 of 20 found, 0 of 40 false alarms and a top 20 of 15.1. With no meaning scores at all, 18 of 20 are found and 0 of 40 are false alarms.

### Limits

- **Judging.** Claude judged the words and links. In the first stricter test the method's picks and the meaning-only picks were shuffled together without labels. In the follow-up only nine of the method's picks were new. One changed judgment would put goal 4 below its line.
- **Northern Saami scores 0 of 20** in goal 4. Its international words came through Scandinavian and Finnish, not Russian, so none count. Without it the average is 15.5.
- **Repeated languages.** The sets reuse the same languages, so they are not independent, and a specific percentage should not be read as precise.
- **"Few loans" means 5 to 25 words that closely resemble the Spanish word** for the same meaning. The dictionary check misses many real loans, so the true number is higher.
- **Shared source is still broader than one language**, as in section 9. In the Russian sphere most languages also share Persian, Arabic and Turkic words.
- **Eight-language sets show support from a subset.** Only 2 of the 20 found sets have support from all eight languages, and 26 languages fill the 160 places ([issue #10](https://github.com/danajanezic/lost-language/issues/10)).
- **All of this is modern contact.** Section 11 covers ancient contact.

## 11. Ancient contact with a known answer

**Partly works.** The method finds old contact when each language keeps enough old words. It missed its goal on the first case it had not seen (Chinese) and met it on the second (Arabic).

Rules and goals were fixed in the scripts before each run. Words for things of the modern world were left out.

> **Correction, 28 December 2026.** The first published numbers in this section came from a loader that cut words short. The survey writes some sounds as pairs ("ú/u"), and the loader stopped at the slash. This hit nearly all Hausa and Kanuri words, 29% of White Hmong and 7% of Indonesian. All tests were rerun with rules and goals unchanged. The changes: Chinese sets 14 to 15 of 19, dated Chinese sets 7 to 8 of 19, and the Arabic test below, which had not been published. The files from before the fix are not kept in this repository.

### First attempt: failed (`run_ancient.py`)

The method of section 10 was used unchanged.

| Hidden donor | Languages | Found |
|---|---|---|
| Sanskrit and Pali | A Tai language, Khmer or Nyakur, and Indonesian | 0 of 14 sets |
| Akkadian | Sumerian, Elamite, Hittite, Ancient Aramaic | not found |
| Akkadian, wider set | The same four with Ancient Greek, Armenian and Avestan | not found |
| Controls for both | Languages without that contact | 0 of 80 false alarms |

**The cause was the cut-off, not a lack of evidence.** The level each language must reach (14.7) was set on modern languages with many loans. Every one of the four Near Eastern languages scored between 4.3 and 11.9. In the 40 control sets, the weakest language never passed 1.7.

The 17 word links in the Akkadian set include well-known words of ancient trade:

| Meaning | Forms linked |
|---|---|
| carpenter | Sumerian *nagar*, Aramaic *naggārā* |
| table | Sumerian *banšur*, Aramaic *paššūrā* |
| ax | Sumerian *hazin*, Aramaic *ḥaṣṣīnā* |
| basket | Sumerian *gabil*, Aramaic *zabbīlā* |
| nail | Elamite *sikti*, Aramaic *sekktā* |

These words were widely shared through Akkadian. Some started in Sumerian and others elsewhere, so they show contact through Akkadian rather than one original source.

### A rule that calibrates itself (`run_standins.py`)

Instead of a fixed level, each language is compared with 25 to 39 unrelated, far-away stand-ins. It counts as supported if at most one in twenty stand-ins fits the rest of the set as well as it does.

| Test | Goal | Found |
|---|---|---|
| The two cases above (already seen, so not proof) | none | 15 of 16 sets |
| Chinese loans in Japanese, Vietnamese, White Hmong and Tai-Kadai languages (new) | 80% | 15 of 19 (79%), **just missed** |
| Two of those languages plus an outsider | 10% or fewer | 1 of 40 |
| Modern far-apart sets | 10% or fewer | 1 of 40 |
| Modern sets of two sharing languages plus an outsider | 10% or fewer | 0 of 40 |

The learning left Chinese out. Before the loader fix, Claude judged a sample of 90 of the Chinese-case links: 61 were Chinese and 14 came from another shared source. Many are modern words built from Chinese parts, such as "divorce" and "army", so this was not a clean test of old contact.

### Old words only (`run_dated.py`)

The World Loanword Database dates its words. This test kept Japanese words from before about 1600, Vietnamese words from before the modern era, and White Hmong words from before the move to Southeast Asia.

| Test | Goal | Found |
|---|---|---|
| All 19 sets of three | 80% | 8 (42%), **missed** |
| ... of these, the 6 without White Hmong | none | 6 |
| ... the 13 with White Hmong | none | 2 |
| Six sets of four languages, at least three supported | none | 6 |
| ... the same six, all four supported | none | 0 |
| Two languages plus an outsider | 10% or fewer | 2 of 40 |
| Dated words in the links that specialists label Chinese or Old Chinese | 75% | 115 of 155 (74%), **just missed** |

White Hmong has only 608 words that are old enough, against about 1,450 each for Japanese and Vietnamese. In every set of four, White Hmong is the one language without support, so adding a fourth language did not help it (issue #14). Counting each word once instead of each end of a link gives 75 of 104 (72%), and only 4 of those words are White Hmong.

### A second dated case: Arabic before 1800 (`run_premodern.py`)

Hausa, Kanuri, Swahili, Tarifiyt Berber and Archi each have at least 30 words that specialists label as Arabic loans from before the modern period. Words dated to the modern period were dropped. Arabic was left out of the learning.

| Test | Goal | Found |
|---|---|---|
| The 7 sets of three from three families | 80% | 7, **met** |
| Two of these languages plus an outsider | 10% or fewer | 1 of 40, **met** |
| All five as one group, each against the others | all supported | 5 of 5, **met** |
| 20 far-apart groups of five | 10% or fewer of 100 languages | 2, **met** |
| Labelled words in the links that are Arabic loans | 75% | 459 of 830 (55%), **missed** |

**The method found the contact but mixed in other sharing.** Of the 415 links, 156 are between Hausa and Kanuri, which are neighbours and trade words directly. Links include "market" (Swahili *soko*, Berber *suq*), "poor", "religion", "pen" and "soul". These languages were used in earlier tests of this project, so they are not new. The rule and the dating are.

As an extra check that was not a goal, the nine languages of the Chinese case were tested as one group with the scores of the dated run. Eight were supported and White Hmong was not (p = .057).

### Limits

- **A found set shows contact, not one source.** In the Southeast Asian sets, Indonesian does share Sanskrit words with Thai and Khmer. But most Thai and Khmer links are words those two exchanged. The Arabic case shows the same thing in numbers.
- **The Akkadian case is small.** By Claude's judgment 9 of its 17 links are real trade words. No specialist has checked them.
- **Tai-Kadai lists have no dates,** so newer loans there can match old words elsewhere.
- **Rules changed after failures.** The self-calibrating rule was written after the first attempt failed, and the dated tests after the Chinese links had been seen.
- **The pass mark moves with the number of stand-ins.** With 39 stand-ins one of them may tie; with fewer, none may (issue #14).

## 12. South Asia: a first search (`run_southasia.py`, `southasia.py`)

**Nothing that points to a lost language yet.** The method found the known sources. What is left after taking them out is mostly words that neighbours traded, plus known loans that the removal step missed. No link to Sumerian, Akkadian or Elamite rose above chance.

Nine languages of four unrelated families were used: Dravidian (Tamil, Kota, Kurux, Brahui), Munda (Santali, Kharia, Gorum), Burushaski and Nihali. Word lists come from NorthEuraLex and the Jambu database. The stand-ins are 38 languages of the Americas and Oceania. Rules and goals were fixed before the run.

A word counts as explained if a known source has a word of the same meaning that is more alike than chance allows (p of .05 or less).

| Stage | What was removed | Languages supported, of 9 | Links | Both words explained by a known source |
|---|---|---|---|---|
| A | nothing | 6 | 547 | 72% |
| B | words explained by old Indo-Aryan | 6 | 237 | 67% |
| C | words explained by any known source | 7 | 52 | 0% by design |

| Goal | Result |
|---|---|
| A: all nine supported | 6, **missed**. Tamil, Kota and Brahui were not |
| A: at least half of the links explained by a known source | 72%, **met** |
| B: at least half of the nine supported | 6, **met** |

Kota and Brahui each had exactly one stand-in that fit as well (p = .051), which fails the rule as written. The Brahui list has only 381 words.

**What is left in stage C is local.** Of its 52 links, 12 join Kurux and Kharia, 7 Kurux and Santali, and 8 Santali and Nihali. Kurux speakers live among Munda speakers, and Nihali is known to have taken many words from the Munda language Korku. Examples are "hunt" (Kurux *sendrā*, Santali *sɛndra*) and "star" (Santali *ipiːl*, Nihali *ipil*). Other leftovers are known loans that slipped through because the dictionaries gloss them differently: "custom" (*dastur*, Persian), "penalty" (*jurmana*, Persian), "church" (*girja*, Portuguese) and "dust" (Indo-Aryan). Tamil and Brahui share almost nothing with the other families at this stage.

**Stage D, the west end of the Indus trade.** The stage C lists were compared with Sumerian, Akkadian and Elamite.

| Language | Chance that a stand-in fits as well |
|---|---|
| Sumerian | .077 |
| Akkadian | .205 |
| Elamite | .769 |

None passes. The strongest single pair is Akkadian and Burushaski, which is most likely Arabic loans in Burushaski that look like their Akkadian relatives.

### Limits and next step

- **The removal step is leaky.** It matches meanings exactly, so a known loan with a slightly different gloss stays in. It explained only 29% of Nihali words, where specialists put the borrowed share much higher.
- **Removing Indo-Aryan can remove the target.** Sanskrit itself took words from older languages of the region. A word from a lost language that survives in Sanskrit is thrown out here as "explained".
- **Modern lists are a long way from 2000 BCE.** Only old layers (Vedic, Proto-Dravidian) are close to the right age.
- **Next:** treat early Sanskrit as a borrower, not as a known source. Take out its words that have relatives in Avestan, Greek, Latin or Hittite, and test the rest against Proto-Dravidian, Munda, Burushaski and Sumerian.

The Jambu database gives no clear reuse license, so its words are not copied here. Only scripts, scores and a few example words are published.

## 13. Early Sanskrit as a borrower (`run_sanskrit.py`)

**No lead to a lost language.** This run follows the next step named in section 12. Rules and goals were fixed before it.

Sanskrit words with a likely relative in eleven other old Indo-European languages were taken out. The 1,493 words left, the "Sanskrit rest", were compared with Proto-Dravidian, Burushaski, Santali, Sumerian, Akkadian and Elamite, against 38 stand-ins.

| Goal or question | Result |
|---|---|
| Goal: the filter explains at least 25% of Sanskrit words | 24.5%, **just missed** |
| Goal: it explains at most 8% of stand-in words | 6.0%, **met** |
| Goal: the Sanskrit rest and Proto-Dravidian fit each other (p of .052 or less) | p = .051 both ways, **met, barely** |
| Question: does Sumerian fit the Sanskrit rest and Proto-Dravidian? | no, p = .385 |
| Question: does Akkadian? | no, p = .128 |
| Question: does Elamite? | no, p = .795 |

- **Sanskrit and Dravidian.** Their contact is well known, yet the evidence here is thin (1.8, where the best stand-in reached 3.9 against Sanskrit and 2.7 against Proto-Dravidian). No link between them passed the level for reporting.
- **Sumerian and Akkadian.** The run did find this known ancient contact, with strong evidence (129) and 15 links, among them "merchant" (*damgar*, *tamkāru*), "plow" (*apin*, *epinnu*), "table" (*banšur*, *paššūru*) and "boat" (*magid*, *makkītu*). The two were in direct contact, so this is not a hidden source.
- **One link from India to the west:** Sanskrit *dīpa* and Akkadian *dipāru*, both "lamp, torch". One link among this many tries is what chance gives.

**Why this is weak.** The lists share few meanings, because the Proto-Dravidian and Sanskrit glosses were matched to survey meanings by exact wording. The Sanskrit list is the classical language, not the oldest layer. And the filter leaves in many inherited words whose relatives changed shape too much to be seen.

### Second version: the Vedic layer (`run_sanskrit2.py`)

Written after the first run was seen. Two changes: Sanskrit is now the 1,645 words that Turner's dictionary marks as Vedic, and dictionary glosses are matched over eight senses instead of three. Goals and questions are the same.

| Goal or question | First run | Second run |
|---|---|---|
| Goal: filter explains at least 25% of Sanskrit words | 24.5% | 18.0%, **missed** |
| Goal: Sanskrit rest fits Proto-Dravidian (p of .052 or less) | .051 | .077, **missed** |
| Goal: Proto-Dravidian fits the Sanskrit rest | .051 | .026, **met** |
| Question: Sanskrit rest supported in the whole group | no (.282) | yes (.026) |
| Question: Burushaski fits the Sanskrit rest and Proto-Dravidian | no (.154) | yes (.026) |
| Question: Akkadian fits them | no (.128) | no (.051, one stand-in as good) |
| Question: Sumerian, Elamite | no | no (.744, .487) |

**One link is a known proposal.** The run linked Vedic *síndhu* and Burushaski *sínda*, both "river". Scholars have long discussed whether the name of the Indus came into Sanskrit from a local language of the northwest. The method did not know this. But Burushaski may also have taken the word from a neighbouring Indo-Aryan language, and one word is far too little to count as a find. The *dīpa* and *dipāru* link came up again.

**Status of the Indus question:** the method can now run on the right kind of data and it produced one candidate worth a specialist's look. It has not shown a lost language. Scores for Burushaski changed from no to yes between two versions, which is a warning that these small effects are not stable.

## 14. How few shared words can the method see? (`run_power.py`)

**Very few: about ten.** Real loans were planted in the lists of section 13 to measure how sensitive the search is. Rules and goals were fixed before the run.

The planted words are Arabic loans in the shapes that Swahili, Hausa, Kanuri and Tarifiyt Berber gave them, so the sound changes are those of real borrowing. They went into the Sanskrit rest, Proto-Dravidian, Burushaski and Sumerian. A draw counts as found if at least three of the four lists are supported.

| Meanings planted | Draws found | Lists supported, average of 4 |
|---|---|---|
| 0 | 1 of 1 | 3 |
| 10 | 10 of 10 | 3.9 |
| 20 | 10 of 10 | 4 |
| 40 | 10 of 10 | 4 |
| 80 | 10 of 10 | 4 |

| Goal | Result |
|---|---|
| With nothing planted: not found | found, **missed** |
| With 80 meanings planted: found in at least 8 of 10 draws | 10 of 10, **met** |

**What this means for the Indus question.**

- **The search is sensitive enough.** Ten planted meanings were enough for Sumerian to gain support in 9 of 10 draws. Unplanted, Sumerian has none (p = .872). So these lists hold fewer than about ten such shared words between Sumerian and the South Asian side, or the words changed more than recent loans do, or changed meaning.
- **The three South Asian lists already fit each other.** With nothing planted, the Sanskrit rest, Proto-Dravidian and Burushaski each beat all 38 stand-ins. The pair scores are small (1.6 to 1.8) but consistent. The only links are *síndhu* and *sínda* "river", Sanskrit *tuṇḍa* and Proto-Dravidian *\*toṇḍ-* "beak", and two weaker ones.
- **That signal did not survive a check (`run_eurasia.py`).** The same lists were tested against 35 stand-ins from the Caucasus, Siberia and Southeast Asia. None of the four was supported (Sanskrit rest p = .639, Proto-Dravidian .806, Burushaski .444, Sumerian .972). The pair scores themselves also moved, from 1.7 to -0.4 for Sanskrit and Proto-Dravidian, only because a different random choice was made among variant words of one meaning. So the three-way fit, and the "yes" for Burushaski in section 13, were noise. The goal "nothing planted: not found" is met with Eurasian stand-ins.
- **Two lessons for the rule.** Stand-ins must come from the same broad part of the world as the languages tested. And a score has to hold up across different draws of variant words before it counts.

**Limits.** The planted loans are a few centuries old and keep their meaning. Words from four thousand years ago would be harder to see, so "about ten" is the best case.

## 15. The dated cases under stricter rules (`run_robust.py`)

**All three goals met.** After section 14, the two dated cases of section 11 were run again under two stricter rules, fixed before the run.

- **Stand-ins from the same continent,** outside the contact area: the Caucasus and Siberia for the Chinese case (20 languages), Siberia and Southeast Asia for the Arabic case (19).
- **Five draws,** each keeping a random 80% of the meanings. A language is supported in a draw only if no stand-in fits the rest of the group as well. It counts overall if that holds in at least four draws.

Each group also got three outsiders as extra members (Zuni, Yagua, Maori), which must not be supported.

| Goal | Result |
|---|---|
| Arabic before 1800: all five languages supported | 5 of 5, each in all five draws, **met** |
| Old Chinese loans: at least seven of nine supported | 8 of 9, **met** |
| Outsiders: none of six supported | 0 of 6, **met** |

| Case | Language | Draws supported, of 5 | Evidence (median) | Best stand-in (median) |
|---|---|---|---|---|
| Arabic | Hausa | 5 | 491 | 9.7 |
| Arabic | Kanuri | 5 | 481 | 10.7 |
| Arabic | Swahili | 5 | 312 | 9.2 |
| Arabic | Tarifiyt Berber | 5 | 151 | 9.7 |
| Arabic | Archi | 5 | 49 | 7.8 |
| Chinese | Japanese | 5 | 66 | 6.2 |
| Chinese | Vietnamese | 5 | 197 | 6.6 |
| Chinese | White Hmong | 0 | 4.7 | 6.5 |
| Chinese | six Tai-Kadai languages | 5 each | 8.5 to 71 | 2.7 |

**Limits.**

- **One outsider came close.** Yagua beat every stand-in in three of five Arabic draws, one short of counting. Its evidence (12) is tiny beside the real members (49 to 491), so a minimum size of evidence may be needed as well.
- **White Hmong is still not found,** as in section 11.
- **Much of the Arabic evidence is direct sharing** between Hausa and Kanuri (section 11), not Arabic.
- **These languages were seen before.** The rules are new; the cases are not. And "ancient" here means a few centuries to about 1,500 years, not the 4,000 of the Indus.

**Where this leaves the Indus question.** The detector passes on dated contact with real answers, and section 14 shows it can see about ten shared words in the South Asian lists. Run on those lists, it finds nothing. The honest reading is that the lists on hand do not hold enough surviving shared words, not that the method cannot work.

## 16. Trade goods included (`run_trade.py`)

**Still nothing between South Asia and Mesopotamia.** Earlier runs could only compare the 1,300 meanings of the survey, which has no "sesame" or "carnelian". Here any short dictionary gloss became a meaning of its own, so lists grew to between 3,000 and 8,100 words and each pair shares 720 to 1,240 meanings. Rules and goals were fixed before the run.

A pair passes if its evidence against shuffled meanings is above 8.1 in at least four of five draws of 80% of the meanings.

| Goal or question | Median evidence | Result |
|---|---|---|
| Goal: Sumerian with Akkadian | 248 | passed in 5 of 5, **met** |
| Goal: Vedic rest with Proto-Dravidian | 2.5 | passed in 0 of 5, **missed** |
| Question: the six pairs across the two sides | -0.9 to 2.5 | none passed in any draw |

**The candidate list is not convincing.** The most likely links across the two sides are Sanskrit *dīpa* and Akkadian *dipāru* "lamp" again, then pairs such as Burushaski *dimāg* and Sumerian *dimma* "thought", where the Burushaski word is a late loan from Arabic that the filter missed.

**Goods that scholars have discussed.** No link came up for sesame, elephant, peacock, cotton, carnelian or lapis lazuli. One reason is visible in the lists: Akkadian *ellu* "sesame" is there, but the Dravidian word often compared with it is filed under a botanical gloss and was not matched to "sesame". Gloss matching is still the weak point.

**Limits.** The filter for inherited Sanskrit words only works on survey meanings, so it removed just 5% here. The known Sanskrit and Dravidian contact was not seen, which means this set-up can miss real contact of that size.

## 17. Trade goods, matched by sense (`run_trade2.py`, `run_trade3.py`)

**Same answer, and one known proposal could not be recovered.** Two more versions followed section 16, each fixed before its run and written after the one before was seen.

- **Second version:** glosses outside the survey are matched through WordNet, so "sesame" and "Sesamum indicum" are one meaning. Tamil was added beside Proto-Dravidian. Pairs now share 880 to 2,760 meanings.
- **Third version:** up to six words per meaning are kept instead of two.

| Goal or question | Second | Third |
|---|---|---|
| Goal: Sumerian with Akkadian passes | yes (193) | yes (223) |
| Goal: Vedic rest with Proto-Dravidian or Tamil passes | no (2.1, -0.6) | no (1.7, -0.5) |
| Goal: Akkadian *ellu* and Tamil *eḷ* "sesame" among the 20 most likely links | no | no |
| Question: any pair between Mesopotamia and South Asia passes | none of 8 | none of 8 |

**Why the sesame check failed.** The two words never met. Tamil *eḷ* was dropped as a variant of *eṇ*, which the dictionary lists beside it. Akkadian *ellu* is glossed as sesame oil, and its main noun is "oil", so it was filed under a different meaning from the plant. Even if they had met, both words are two sounds long, and the method gives little weight to matches that short.

**What the candidate lists show.** Sanskrit *dīpa* and Akkadian *dipāru* "lamp" stayed first in all three versions. Tamil *uraikal* and Akkadian *urigallu* "touchstone" came second in the last two, but the Tamil word is a plain compound of "rub" and "stone", so it is most likely chance. No specialist has looked at either.

**Where this leaves the method.** Three things now limit it, in this order: words that shifted meaning between languages (oil and plant), very short words, and filters that cannot tell inherited Sanskrit words from borrowed ones outside the survey meanings. Sound comparison is not the bottleneck.

## 18. Related meanings (`run_trade4.py`)

**The sesame words now meet, and the pair ranks in the top 1.5%, far from the top 20.** Fixed before the run and written after section 17: a short gloss now gives a meaning for every noun in it, so "sesame oil" is filed under oil and under sesame, and spelling variants are kept.

The first start was stopped before any score was seen, because it would have run for hours. For speed only, pairs inside South Asia were not scored and each list kept only words whose meaning occurs on the other side.

| Goal or question | Result |
|---|---|
| Goal: Sumerian with Akkadian passes | yes (212), **met** |
| Goal: Akkadian *ellu* and Tamil *eḷ* or *eṇ* among the 20 most likely links | rank 1,324 of 90,952, **missed** |
| Question: any pair between Mesopotamia and South Asia passes | none of 8 (medians -1.2 to 2.8) |

**Reading.** The pair that scholars have discussed lands in the top 1.5% of all links across the two sides, with a probability of about 1%. Words of two sounds cannot do better here: too many unrelated short words match as well. A specialist who reads a list of 1,300 candidates is not helped much. So for short trade words the method narrows the field and cannot pick the winner.

Section 17's limit on Sanskrit and Dravidian stands: five runs did not see that known contact, and the goal was dropped from this run for that reason.

## 19. Does support rest on one partner? (issue #16)

A check from saved pair scores, with the rule written before it was computed. A language keeps support only if it still beats all but one stand-in after any single partner is removed from its sum and from the stand-ins' sums. The scores are those of sections 11 and 12, with far-away stand-ins and one draw.

**Arabic case, five languages.**

| Version | Result |
|---|---|
| As run | all five keep support under every removal (p = .017), **goal met** |
| Hausa and Kanuri, and Hausa and Swahili, not counted (neighbours that trade words directly) | Kanuri, Swahili, Berber and Archi keep support. Hausa cannot be tested: its only partner left is Archi, so a removal leaves nothing |

So the Arabic finding does not hang on the neighbour pairs for four of the five languages. For Hausa it hangs on Archi alone (pair score 15.5).

**South Asia, stage C (what is left after known sources).**

| Language | Full group | Worst single removal | Keeps support |
|---|---|---|---|
| Kurux, Santali, Kharia, Gorum, Nihali | .026 | .026 | yes |
| Kota | .026 | .051 without Nihali | yes, at the limit |
| Burushaski | .026 | .077 without Kharia | **no** |
| Tamil, Brahui | .231, .692 | | not supported to begin with |

This agrees with the reviewer's check. Burushaski's place in the leftover group rests on Kharia alone, and section 12 already traced that pair to Persian words the filter missed. What holds up is the cluster of Kurux, the Munda languages and Nihali, which are neighbours.

## 20. The oldest known cases, and a mixed stand-in rule (`run_robust2.py`, `run_robust3.py`)

**The rule now holds on three of four known cases and half of the fourth.** Both runs were fixed before they ran.

### Same-continent stand-ins on the two oldest cases: one goal missed

| Goal | Result |
|---|---|
| Akkadian (Sumerian, Elamite, Hittite, Aramaic): all four supported | 4 of 4, **met** |
| Sanskrit and Pali in Southeast Asia: Indonesian, and at least four of five | 5 of 5, **met** |
| Outsiders: none of six supported | Maori counted as supported in the Akkadian group, **missed** |

Maori beat every stand-in in all five draws (evidence 7.3, best stand-in 4.2), which is as much as Hittite (5.5) and close to Elamite (9.1). So with stand-ins from one continent only, a language of a very different sound type can pass. Section 14 showed the opposite failure for far-away stand-ins.

### Mixed stand-ins on all four cases

New rule: 30 stand-ins, 15 from the same continent outside the contact area and 15 from the Americas and Oceania, drawn at random. Four more, drawn the same way, join each group as outsiders. Five draws, as before.

| Goal | Result |
|---|---|
| Arabic before 1800: all five | 5 of 5, **met** |
| Old Chinese: at least seven of nine | 8 of 9 (White Hmong 2 of 5 draws), **met** |
| Akkadian: all four | Sumerian and Aramaic 5 of 5 draws; Elamite and Hittite 3 of 5, **missed** |
| Sanskrit and Pali: Indonesian, and at least four of five | 5 of 5, **met** |
| Outsiders: at most 1 of 16 | 0 of 16, **met** |

| Case | Weakest real member (evidence) | Best stand-in | Strongest outsider |
|---|---|---|---|
| Arabic | Archi 56 | 12 | 6.4 |
| Chinese | Central Thai 6.4, supported; White Hmong 4.8, not | 5 to 6 | 4.1 |
| Akkadian | Hittite 5.8, Elamite 7.3, not supported | 5 to 8 | 3.7 |
| Sanskrit | Indonesian 19 | 8.8 | 55 (Andi), not supported |

**Reading.** For contact up to about 1,500 years old the mixed rule finds the members and rejects every outsider. For the 2,500 to 4,500 year old case it finds the two languages with the most shared words and cannot tell the other two from chance. That is the age of the Indus question, so on such data the method should be expected to see only the strongest links, if any.

The Andi outsider in the Sanskrit group has high evidence (55) because its stand-ins of the same area reach 67. It is rejected, correctly, only because those stand-ins are in the pool.

## 21. Correction: sections 12 to 14 depended on Python's hash order (issue #19)

**The reviewer was right, and the fixed code removes the only positive readings.** The filter that marks words as explained by a known source walked through Python sets before drawing random comparison words. The order of a set changes with Python's hash seed, which was not fixed. The reviewer showed that another seed flips 1,546 filter decisions. The published numbers of sections 12 to 14 therefore cannot be reproduced exactly.

The loops are now sorted (`run_southasia.py`, `run_power.py`, `run_eurasia.py`). Rerun under hash seeds 0 and 1, the word table, the support table and every number below are identical.

| Section | Published | With the fixed code |
|---|---|---|
| 12, stages A, B, C: languages supported of 9 | 6, 6, 7 | 6, 6, 7 |
| 12, links in A, B, C | 547, 237, 52 | 547, 237, 51 |
| 12, both words explained in A and B | 72%, 67% | 72%, 63% |
| 12, Sumerian, Akkadian, Elamite | .077, .205, .769 | .103, .308, .744 |
| 13, second run: Sanskrit rest and Proto-Dravidian, both ways | .077, .026 | .077, .026 |
| 13, second run: Sanskrit rest in the whole group | .026, yes | .128, **no** |
| 13, second run: Burushaski with the Sanskrit rest and Proto-Dravidian | .026, yes | .103, **no** |
| 14, nothing planted | found, 3 of 4 lists | **not found**, 1 of 4 |
| 14, ten meanings planted | 10 of 10 | 10 of 10 |
| 14, Eurasian stand-ins, nothing planted | 0 of 4 | 0 of 4 |

**What changes.** The two "yes" answers in section 13 and the false alarm in section 14 are gone. With the fixed code the goal "nothing planted: not found" is met even with far-away stand-ins. Section 14 explained that false alarm by geography; the cleaner explanation is the unstable filter, and the reviewer notes that a changed pair score cannot isolate the effect of geography. The mixed rule of section 20 does not depend on that argument.

**What does not change.** No test shows a lost donor. The search still detects ten planted meanings.

**Still open from the same review.** The planted runs reuse stand-in scores from the unplanted lists, and only 14 of the 133 planted meanings were already in all four lists, so planting also adds overlap. Both can make the search look more sensitive than it is. "About ten" in section 14 is not a bound on surviving ancient words. Sections 16 to 18 use the same filter and have not been rerun; their conclusions were all negative.

## 22. Sensitivity, measured properly (`run_power2.py`)

**Twenty planted meanings were the smallest tested number that was always found.** This redoes section 14 the way issue #19 asked, with rules and goals fixed before the run: mixed stand-ins scored again against every planted list, five draws of 80% of the meanings, and a control for every planted draw. In the control, the same meanings get the same number of inserted words, but each is the donor-language word of a different meaning. So the lists gain shared meanings without gaining related words.

A list is supported if no stand-in fits the other three as well. A draw is found if at least three of the four lists are supported.

| Meanings | Really related words: found | Control insertions: found |
|---|---|---|
| 0 | 0 of 5 | |
| 3 | 0 of 5 | 0 of 5 |
| 6 | 1 of 5 | 0 of 5 |
| 10 | 1 of 5 | 0 of 5 |
| 20 | 5 of 5 | 0 of 5 |

| Goal | Result |
|---|---|
| Nothing planted: found in 0 of 5 | 0, **met** |
| Control insertions: found in at most 1 of 20 | 0, **met** |

**Reading.**

- **No false alarms.** Neither the unplanted lists nor extra overlap in meanings produced a single detection. Section 14's "ten" came from reused stand-in scores and from the unstable filter.
- **Twenty related meanings are enough, ten are not.** With 20, the Sanskrit rest, Proto-Dravidian and Burushaski were supported in every draw, and Sumerian in two of five.
- **This is the best case.** The planted words are loans a few centuries old that kept their meaning. Section 20 shows that after 2,500 years or more only the strongest links stay visible.

**What this does not show (issue #25).** It does not bound how many shared words survive in the real lists, and the earlier wording that fewer than twenty survive is withdrawn.

- A "meaning" here is not one shared word in all four lists. Of the 133 meanings, 82 have a loan in only three of the four source languages. In the five draws with 20 meanings, only 4, 12, 3, 9 and 8 had a word for all four lists, and a few fell outside the 80% of meanings kept.
- Five of five is a small sample. The true detection rate at 20 could be as low as about one half.
- Several things changed at once from section 14, so the drop from "ten" cannot be put down to one of them.

The honest statement is: 20 was the smallest tested dose that met the criterion in this simulation, and the search on the real lists finds nothing.

## 23. The Arabic case with dated words only (`run_robust4.py`, issue #16)

**Both goals met.** Section 11 said "before 1800", which claimed more than the filters did: Archi kept 926 words with no date, and Tarifiyt Berber only dropped words dated after 1900. This run keeps only words that the World Loanword Database dates and drops the periods it marks as modern. The claim tested is "words dated before about 1900". Rule of section 20: mixed stand-ins, four random outsiders, five draws. Fixed before the run.

| Language | Dated words kept | Draws supported, of 5 | Evidence (median) | Best stand-in |
|---|---|---|---|---|
| Hausa | 1,506 | 5 | 540 | 4.3 |
| Kanuri | 1,452 | 5 | 548 | 8.5 |
| Swahili | 1,311 | 5 | 307 | 5.4 |
| Tarifiyt Berber | 1,347 | 5 | 145 | 4.3 |
| Archi | 287 | 5 | 32 | 8.3 |
| Four outsiders (Sui, Wa, Bella Coola, Aché) | | 0 each | 0.5 to 1.7 | 8.3 |

| Goal | Result |
|---|---|
| At least four of the five languages supported | 5 of 5, **met** |
| At most one of four outsiders supported | 0 of 4, **met** |

Archi keeps its support with only 287 dated words. The limits of section 11 still apply: much of the evidence between Hausa and Kanuri is direct sharing, and only 187 of 415 links in the earlier run had Arabic labels on both sides.

## 24. Sections 16 to 18 rerun with the fixed filter

Section 21 left the four trade-goods runs unchecked. They were run again with the hash-order fix (hash seed 0). No conclusion changes.

| Run | Sumerian with Akkadian | Pairs across the two sides that pass | Sanskrit with Proto-Dravidian, with Tamil | Sesame pair, rank |
|---|---|---|---|---|
| Section 16 | 248, now 245 | 0 of 6, now 0 of 6 | 2.5, now 2.6 | |
| Section 17, second version | 193, now 203 | 0 of 8, now 0 of 8 | 2.1 and -0.6, now 2.8 and 0.1 | words did not meet |
| Section 17, third version | 223, now 209 | 0 of 8, now 0 of 8 | 1.7 and -0.5, now 2.3 and -0.4 | words did not meet |
| Section 18 | 212, now 223 | 0 of 8, now 0 of 8 | not scored | 1,324 of 90,952, now 1,302 of 90,808 |

Sanskrit *dīpa* and Akkadian *dipāru* "lamp" is still the first candidate in all four. The files in `results/` for these runs are now the rerun ones.

## 25. A model learned from older loans (`run_robust5.py`)

**All three goals met, by a thin margin.** Every earlier test scored words with a sound table and link model learned from English, French and Chinese loans, most of them recent. Here a second model was learned only from Arabic and Chinese loans, the two older-contact donors with labels. Both models scored the same draws, stand-ins and outsiders on the two cases that neither was trained on. Rule of section 20; fixed before the run.

| Goal for the older-loan model | Result |
|---|---|
| Akkadian: all four supported | 4 of 4, **met** |
| Sanskrit and Pali: Indonesian, and at least four of five | 5 of 5, **met** |
| Outsiders: at most 1 of 8 | 0 of 8, **met** |

| Akkadian case | Usual model: draws, evidence | Older-loan model: draws, evidence |
|---|---|---|
| Sumerian | 5, 17 | 5, 24 |
| Ancient Aramaic | 5, 15 | 5, 22 |
| Elamite | 4, 8.7 | 4, 9.8 |
| Hittite | 3, 6.0 | 4, 7.6 |
| Best stand-in | 5 to 8 | 6 to 9 |

**Reading.** The older-loan model gives more evidence to every real member of the Akkadian group and none to the outsiders. Hittite passes in four draws instead of three, which is what turns the goal from missed to met. That is one draw. On these same draws the usual model also did better than in section 20 (Elamite 4 instead of 3), so part of the difference between runs is the luck of the draw. The case was seen before; only the model is new. It is a reason to use the older-loan model for old contact, not proof that it sees 4,000 years back.

## 26. South Asia and Mesopotamia with the older-loan model (`run_indus.py`)

**The clearest "nothing" so far.** This is the Indus question put to the best set-up reached: the older-loan model of section 25, the mixed stand-ins of section 20, four random outsiders and five draws. Lists are those of section 13 with the fixed filter. Fixed before the run.

Each language is scored twice: against the languages of the other side only (across), which is the Indus question, and against its own side only (within), as a check.

| Check | Result |
|---|---|
| Within: Sumerian and Akkadian both supported | 5 of 5 draws each (evidence 66 and 68, best stand-in 4 to 5), **met** |
| Outsiders: at most 1 of 4 supported | 0 of 4, **met** |

| Across the two sides | Draws supported, of 5 | Evidence (median) | Best stand-in |
|---|---|---|---|
| Vedic Sanskrit rest | 0 | 1.0 | 6.8 |
| Proto-Dravidian | 0 | 0.7 | 6.8 |
| Burushaski | 0 | -1.1 | 6.8 |
| Santali | 0 | -0.1 | 6.8 |
| Sumerian | 0 | 1.5 | 10.5 |
| Akkadian | 0 | 1.3 | 10.5 |
| Elamite | 0 | -2.0 | 10.5 |
| Outsiders (Qau Kelao, Godoberi, Muisca, Selknam), against either side | 0 | -0.5 to 4.1 | 6.8 to 10.5 |

**Reading.** No language comes near its stand-ins, in any draw, with either model. The real languages score no higher across the two sides than the unrelated outsiders do: Godoberi, a language of the Caucasus, reaches 4.1 against the South Asian side, above every real Mesopotamian list. Inside South Asia nothing is supported either; Proto-Dravidian is closest (5.8 against a best stand-in of 8.4).

**What this does and does not say.** With these word lists and this method there is no detectable shared source between the South Asian languages and Sumerian, Akkadian or Elamite. The method does find old contact where it is known and dense enough (sections 20, 23, 25). It cannot say that no words were shared: a handful of trade words, short words, or words whose meaning moved would not show (sections 17, 18, 22). The lists are also the wrong ones in part. They cover everyday meanings from general dictionaries, not the goods that moved between the Indus and Mesopotamia, and the South Asian side is filtered against known sources by a rule that also removes real survivors.

## 27. Words that Turner's dictionary marks as foreign (`run_turner.py`)

*(Corrected by section 47: this is a check of the scorer, not a discovery. Turner marked these words partly because they resemble Dravidian ones.)* **The first clear positive in South Asia, on a known answer.** Every earlier Sanskrit list came from a filter of my own. Turner's comparative dictionary gives a specialist's judgment in the bracket of each entry. Two lists were taken from it, from all periods of Old Indo-Aryan: 353 words that Turner derives from Dravidian, and 249 that he calls Munda, non-Aryan, foreign or of unknown origin. Rule of section 18; fixed before the run.

One more change: Tamil was no longer filtered against Indo-Aryan. That filter removed any Tamil word like a Sanskrit word of the same meaning, which is exactly what a Dravidian loan in Sanskrit looks like.

| Goal or question | Evidence (median) | Draws passed, of 5 | |
|---|---|---|---|
| Goal: Turner's Dravidian words with Proto-Dravidian | 31.6 | 5 | **met** |
| Goal: the same with Tamil | 28.9 | 5 | **met** |
| Turner's other foreign words with Tamil | 5.9 | 0 | below the level of 8.1 |
| ... with Proto-Dravidian | 2.9 | 0 | no |
| ... with Burushaski | -0.3 | 0 | no |
| Either list with Sumerian | -0.1, -0.2 | 0 | no |
| Either list with Akkadian | 0.3, -0.2 | 0 | no |

**What the method recovered.** Given only the Sanskrit words and the Dravidian lists, and not told which belong together, it linked 114 pairs with Tamil and 64 with Proto-Dravidian at a probability of one half or more. Among them are textbook cases: *mīna* "fish", *kuṭī* "hut", *kuṭhāra* "axe", *śṛṅgavera* "ginger", *pravāḍa* "coral", *vallī* "creeper", *gōṇī* "sack". These loans are two thousand years old or more.

**Why five earlier runs missed this contact.** The lists were wrong, not the scoring. My filters threw out Sanskrit words with any Indo-European look-alike and Dravidian words with any Sanskrit look-alike, and kept at most two words per meaning. Section 17 drew the wrong lesson when it listed this as a limit of the method.

**Candidates among the words of unknown origin.** Turner's other foreign words do not pass with Dravidian, but seven pairs with Tamil reach one half or more: *tuṇḍa* "beak, trunk", *ḍaṇṭa* "stem", *ciñcā* "tamarind", *kōlika* "weaver". Whether these are Dravidian loans that Turner left unmarked, or words that both took from a third language, is a question for a specialist. This is the kind of list the method can produce for further work.

**Mesopotamia.** Neither of Turner's lists shares anything with Sumerian or Akkadian (evidence at most 0.3, no link above one third).

**Limits.** There are no stand-ins in this test, only the comparison with shuffled meanings, because no far-away list has glosses for these meanings. The two Turner lists were picked by patterns in the bracket text and not checked entry by entry. Tamil has borrowed back from Sanskrit, so some links may run the other way.

## 28. Do Sanskrit words of unknown origin live on in the neighbours? (`run_neighbours.py`)

**A lead, with an explanation that needs no lost language.** Turner's words of unknown, Munda or non-Aryan origin were compared with the unfiltered lists of six neighbours and of Tamil. As a baseline, a fixed sample of 706 inherited words (entries where Turner gives a Sanskrit root) was scored the same way. Every neighbour has taken many words from Indo-Aryan, so the baseline shows how much arrives by that road alone. Rule of section 18; fixed before the run.

| Neighbour | Unknown-origin words | Inherited words (baseline) | Turner's Dravidian words | Unknown-origin passes and beats the baseline |
|---|---|---|---|---|
| Nihali | 12.3 | 1.6 | 2.4 | **yes** (4 of 5 draws pass) |
| Kharia | 10.6 | 4.9 | 10.1 | **yes** (4 of 5) |
| Korku | 6.2 | 0.5 | 4.5 | no (0 of 5) |
| Burushaski | 5.9 | 1.1 | 10.0 | no (2 of 5) |
| Mundari | 5.9 | -0.1 | -0.1 | no (1 of 5) |
| Santali | 4.3 | -0.4 | -0.2 | no (0 of 5) |
| Tamil, for comparison | 3.0 | 1.9 | 26.6 | no |

The check passed: Turner's Dravidian words with Tamil, 26.6, in 5 of 5 draws.

**What was linked.** With Nihali: "rice" (*taṇḍulá*, *tāndur*), "plough" (*lā́ṅgala*, *nāngar*), "rhinoceros" (*gaṇḍá*, *genḍa*), "boat" (*ḍōṅga*, *ḍong*), "tamarind", "stick", "white". With Kharia: "tail", "club", "crooked", "cap". Several of these, such as the words for rice and plough, are among those that scholars have long suspected of coming from a lost language of northern India.

**Why this is not a detection.** In every neighbour the unknown-origin words score above the inherited ones. But the two lists are different kinds of words. The unknown-origin list is full of nouns for plants, animals and tools, which pass easily from Hindi or Marathi into a neighbour. The inherited list has many verbs and abstract words, which do not. The baseline is therefore too easy to beat. Nihali and Kharia are also the two lists with the most Indo-Aryan loans. And at least one word in the list, *hastín* "elephant", is there by a mistake of my pattern: it is an inherited word.

**What would settle it.** A baseline of inherited nouns from the same fields (plants, animals, tools), and a check of whether the neighbour's form goes back to the Sanskrit shape or to an older one. *nāngar* against Sanskrit *lā́ṅgala* is the kind of pair a specialist would look at: the n- is also found in Munda and Dravidian words for the plough.

## 29. The same question with a matched baseline (`run_neighbours2.py`)

**The lead holds for Nihali and Kharia under the stricter comparison, with one remaining doubt.** Section 28's baseline was too easy to beat. Here, for every draw, a fresh sample of inherited words was drawn with the same number of words in each field of meaning as the unknown-origin list (plants, animals, artifacts, food, body parts, people and so on, from WordNet). An entry that gives a Sanskrit root no longer counts as of unknown origin. Fixed before the run, which needed two restarts for coding slips before any score was produced.

A lead needs all three: the unknown-origin list passes (above 8.1 in at least four of five draws), it beats the matched baseline in at least four draws, and the baseline itself does not pass.

| Neighbour | Unknown-origin words | Matched inherited words | Draws where unknown passes | Draws where it beats the baseline | Baseline passes | Lead |
|---|---|---|---|---|---|---|
| Nihali | 13.4 | 0.1 | 4 | 5 | never | **yes** |
| Kharia | 8.5 | -0.2 | 4 | 5 | never | **yes** |
| Korku | 6.6 | 0.0 | 1 | 5 | never | no |
| Mundari | 6.3 | -0.2 | 2 | 5 | never | no |
| Santali | 6.3 | -0.2 | 0 | 5 | never | no |
| Burushaski | 5.1 | 0.5 | 2 | 4 | never | no |
| Tamil | 3.6 | 0.2 | 0 | 5 | never | no |

The check passed: Turner's Dravidian words with Tamil, 24.7.

**What this shows.** Inherited Sanskrit words of the same kinds leave no trace in these neighbours that the method can see (evidence about zero everywhere). The words Turner could not explain do, in every neighbour, and clearly so in Nihali and Kharia. With Nihali there are 23 links at one half or more, led by "rice", "stick", "boat", "rhinoceros", "bark", "deer", "plough" and "white".

**The remaining doubt.** The two lists may differ in age of form, not only in origin. An inherited word reached Hindi or Marathi through two thousand years of sound change, so what a neighbour borrowed no longer looks like the Sanskrit entry: *hasta* "hand" became *hāth*. Many of Turner's unexplained entries are first attested late and are written in a shape close to the modern one, such as *ḍōṅga* "boat" or *ṭōppa* "cap". A neighbour that borrowed those from Hindi would match the entry well. So the result could mean "late words survive in recognisable form" and not "these languages share an older source". *hastín* "elephant" is still in the list, because its bracket names no root.

**What would separate the two.** Restrict both lists to words attested in the Vedic period, where the forms are old on both sides, or compare the neighbour's word with the modern Indo-Aryan form directly and keep only the cases where it is closer to the old one.

## 30. Vedic-period words only (`run_neighbours3.py`)

**Nihali passes again, more strongly; Kharia does not. The likeliest reading is still borrowing through Marathi.** Both the unknown-origin list and the matched inherited baseline were cut down to entries that Turner marks as attested in the Vedic period, which leaves 81 unknown-origin words. Everything else as in section 29. Fixed before the run.

| Neighbour | Vedic unknown-origin words | Matched Vedic inherited words | Draws passed, of 5 | Draws beating the baseline | Lead |
|---|---|---|---|---|---|
| Nihali | 16.7 | 1.5 | 5 | 5 | **yes** |
| Kharia | 6.9 | -0.1 | 0 | 5 | no |
| Mundari | 2.8 | 0.0 | 0 | 5 | no |
| Korku | 1.5 | 0.0 | 0 | 5 | no |
| Burushaski | 1.5 | -0.1 | 0 | 4 | no |
| Santali | 0.7 | -0.1 | 0 | 4 | no |
| Tamil | 1.0 | -0.1 | 0 | 5 | no |

The baseline never passed. The check passed: Turner's Dravidian words with Tamil, 32.9.

**The Nihali links.** Twelve at one half or more: "rice" (*taṇḍulá*, *tāndur*), "stick" (*daṇḍá*, *dānḍo*), "deer" (*hariṇá*, *haran*), "plough" (*lā́ṅgala*, *nāngar*), "white" (*pāṇḍú*, *pānder*), "snake" (*dunduba*, *ḍeːnḍu*), and again "elephant", which does not belong in the list.

**So the doubt of section 29 is answered, and a nearer one takes its place.** These are old words on the Sanskrit side, so "late spelling" does not explain the result. But the Nihali forms look like the Marathi forms of the same words, as far as I know them: Marathi has close equivalents for rice, plough, deer and white. Nihali is spoken among Marathi and Korku speakers and has borrowed heavily from both. The simplest account is that Nihali took these words from Marathi, and that they score above inherited words because they kept their shape in Indo-Aryan: words with clusters like *ṇḍ* change little over two thousand years, while inherited clusters such as *st* wear down (*hasta* to *hāt*). I have not checked the Marathi forms against a dictionary.

**What the method can and cannot do here.** It can show that a set of words is shared more than chance and more than a matched baseline. It cannot tell which way a word travelled, or whether it went through a third language that is still spoken. For a lost source that left words in Sanskrit, every later Indo-Aryan language is such a third language. Telling these apart needs the sound history of each word, which is specialist work.

**Where the Indus question stands after thirty sections.**

- The method finds known contact up to about 2,000 years old reliably, and the Akkadian case in part (sections 20, 23, 25, 27).
- Between South Asia and Mesopotamia it finds nothing (sections 12 to 26).
- Inside South Asia it recovers the Dravidian loans in Sanskrit (section 27) and shows that Sanskrit's unexplained words are shared with Nihali beyond a matched baseline (sections 29, 30). That is the pattern a lost language would leave, and also the pattern of ordinary borrowing through Marathi.

## 31. Modern Indo-Aryan is the go-between (`run_neighbours4.py`)

**The Nihali lead of sections 29 and 30 is explained, and withdrawn.** Section 30 suspected that Nihali took the shared words from Marathi. This run tests that. Every neighbour's word that is explained by a modern Indo-Aryan word of the same meaning (Hindi, Marathi, Bengali and the others on hand) was removed before scoring. Old Indo-Aryan was not used for the removal, so a neighbour's word that is like the Sanskrit entry but unlike any modern form would stay in. Everything else as in section 30. Fixed before the run.

| Neighbour | Share of its words removed | Vedic unknown-origin words: before, after | Matched baseline after | Still passes |
|---|---|---|---|---|
| Nihali | 25% | 16.7, 0.7 | -0.1 | **no** (0 of 5 draws) |
| Kharia | 20% | 6.9, 2.9 | -0.1 | no |
| Korku | 22% | 1.5, -0.1 | 0.0 | no |
| Mundari | 17% | 2.8, 0.3 | -0.1 | no |
| Santali | 13% | 0.7, -0.2 | 0.0 | no |
| Burushaski | 11% | 1.5, -0.1 | -0.2 | no |

The check passed: Turner's Dravidian words with Tamil (not filtered), 32.8.

*(Corrected by section 47: the filter also wipes out words with a known older source, so it cannot show which way these words travelled.)* **Reading.** Once the words that Nihali shares with modern Indo-Aryan are set aside, nothing is left: one link above one half ("stick"), against twelve before. "Rice", "plough", "deer" and "white" all went, which means a modern Indo-Aryan word of the same meaning and shape was found for each. These words came into Nihali through its Indo-Aryan neighbours.

**What this does not rule out.** A word from a lost language that survives in Sanskrit and in Marathi is removed here together with the ordinary loans. The test shows that the route through modern Indo-Aryan is enough to explain the Nihali result. It cannot show that no older route existed.

**The general lesson for the method.** Shared words beyond chance, even beyond a matched baseline, are not yet evidence of a lost source when a living language connects the two lists. A filter for the go-between has to be part of the test from the start, and the price is that true survivors carried by the go-between are lost with it. This is the same trade-off that hid the Dravidian loans in sections 13 to 18, seen from the other side.

## 32. A finer filter for the go-between (`run_neighbours5.py`)

**Still nothing: no neighbour passes.** Section 31's filter removed every neighbour's word that looks like a modern Indo-Aryan word, and with it any old word that Marathi or Hindi also kept. Here a word is removed only if it is at least as like the modern word as it is like any Old Indo-Aryan word of the same meaning. A word closer to the old form than to every modern form is kept, since it may have come in earlier or by another road. Fixed before the run.

| Neighbour | Words kept by the finer rule | Vedic unknown-origin words | Matched baseline | Draws passed, of 5 |
|---|---|---|---|---|
| Kharia | 42 | 5.3 | -0.1 | 1 |
| Nihali | 42 | 4.1 | -0.1 | 0 |
| Mundari | 36 | 0.6 | -0.1 | 0 |
| Burushaski | 65 | -0.1 | 0.0 | 0 |
| Korku | 29 | 0.0 | 0.0 | 0 |
| Santali | 25 | -0.1 | -0.1 | 0 |

The check passed: Turner's Dravidian words with Tamil, 24.1.

Kharia and Nihali keep some evidence, above their baseline in all five draws, but well under the level of 8.1. What is left is a few words: "stick" and "tail" in Kharia, "stick" and a tree name in Nihali. That is too little to call shared beyond chance.

*(Corrected by section 47: the filtered data cannot tell modern borrowing from an older source.)* So three versions of the same question agree. Sanskrit's unexplained words reach the neighbours mostly as modern Indo-Aryan loans (section 31); the few that look older do not add up (this section); and the first, unfiltered signal (sections 29, 30) was that borrowing.

## 33. The goods of the Meluhha trade, one by one (exploratory)

**Nothing beyond chance, and section 18's reading of the sesame pair was too kind.** Twelve goods were fixed before computing: sesame, elephant, ivory, peacock, carnelian, lapis lazuli, monkey, ebony, tin, cotton, cat and asafoetida. For each, all word links between the two sides in the rerun of section 18 were collected, and the best one was compared with what the best of that many random links would reach. This is a look at saved results, not a new frozen test, and the goods were chosen knowing the literature.

| Good | Links | Best link | Rank of the best, as a share of all 90,808 links | Chance of a rank that good among so many links |
|---|---|---|---|---|
| Sesame | 20 | Tamil *eṇ*, Akkadian *ellu* | 1.4% | .25 |
| Elephant | 33 | Sanskrit *dantín*, Sumerian *amsi* | 1.5% | .40 |
| Cat | 48 | Tamil *puṟuku*, Akkadian *murašû* | 1.5% | .52 |
| Ivory | 12 | none of note | 7.9% | .63 |
| Monkey | 11 | none of note | 10% | .70 |
| Lapis lazuli | 4 | none of note | 37% | .85 |
| Ebony | 5 | none of note | 34% | .88 |
| Peacock | 15 | none of note | 27% | .99 |
| Carnelian, tin, cotton, asafoetida | 0 | the lists share no word for them | | |

Taken together the eight goods with links give a combined chance value of .95: no sign of anything.

**Correction to section 18.** That section said the sesame pair "lands in the top 1.5%" and that the method "narrows the field". With 20 pairs of words for sesame across the two sides, the best of them would rank that high one time in four by chance alone. The rank says nothing in favour of the pair.

**Four of the twelve goods could not be compared at all,** because the dictionaries on hand gloss them differently or lack them on one side. For the trade that this project started from, the word lists are simply too thin.

## 34. A new target: Pre-Greek, with the survey lists (`run_pregreek.py`)

After section 33 the target was changed. The Indus question cannot be answered with the word lists that exist, so the method was aimed at a lost language that left far more words behind: the language, or languages, spoken in Greece before Greek. Section 7 looked at Greek alone. This section asks the project's own question: do the Pre-Greek words in Greek share a source with words of other old languages of the region?

The first try used only the survey lists already on hand. 148 Ancient Greek words of the survey carry Wiktionary's Pre-Greek tag and no other (136 meanings). They were compared with Hittite, Sumerian, Akkadian and Elamite under the mixed stand-in rule of section 20.

| Greek list | Partners | Draws supported (of 5) | Evidence (median) | Best stand-in (median) |
|---|---|---|---|---|
| Pre-Greek words | Sumerian, Akkadian, Elamite | 0 | -0.04 | 1.25 |
| Pre-Greek words | Hittite | 0 | 0.07 | 1.36 |
| Inherited words (check) | Hittite | 2 | 0.13 | 0.30 |
| Inherited words | Sumerian, Akkadian, Elamite | 1 | 0.16 | 1.02 |

**Nothing, and the check failed too.** Greek and Hittite are related, so the inherited Greek words should have fitted Hittite. They did in only two draws of five, with evidence near zero. The method is built for borrowed words and does not see a family tie that old in lists this short. So this run cannot say that Pre-Greek words have no relatives in those languages. It can only say that the survey lists are too thin to ask.

## 35. The lost languages of the Mediterranean, seen from two sides (`run_medit.py`)

**This is the first test in the project where the source language is really lost and the answer can still be checked.**

Greek and Latin both took words from languages that were never written down. For each language a specialist has marked which words those are, working on that language alone:

- **Greek side.** Words that Wiktionary derives from a Pre-Greek or other substrate, or gives as of unknown origin (largely after Beekes 2010), and not as inherited or Semitic. 1,365 words with meanings.
- **Latin side.** The Latin words that Wigman (2023) accepts as taken from an unknown source, as far as chapter 4 of his dissertation names them: 110 words, of which 105 were found in the dictionary. He reports a Greek counterpart for 68 of them and none for 42.

Words and English meanings come from two dictionaries in the Perseus Digital Library: Liddell-Scott-Jones for Greek and Lewis & Short for Latin. Meanings were matched as in section 27. The rule is that of section 27 as well: evidence against shuffled meanings above 8.1 in at least four of five draws.

The goals were written into the script before it ran.

| Latin or Greek list | Compared with | Shared meanings | Evidence (median) | Draws passed (of 5) | Expected | Met |
|---|---|---|---|---|---|---|
| Latin words from an unknown source, all | Greek non-inherited | 209 | 13.6 | 5 | pass | yes |
| ... those with a Greek counterpart per Wigman | Greek non-inherited | 128 | 12.4 | 5 | pass | yes |
| ... those without | Greek non-inherited | 98 | -0.05 | 0 | fail | yes |
| Latin words from an unknown source, all | Greek inherited | 119 | -0.44 | 0 | fail | yes |
| Random Latin nouns, same number | Greek non-inherited | 124 | 1.1 | 0 | fail | yes |
| Greek inherited | Akkadian | 1,057 | 1.2 | 0 | fail | yes |
| Greek inherited | Sumerian | 813 | 1.8 | 0 | fail | yes |
| Greek words borrowed from Semitic | Akkadian | 104 | 2.8 | 0 | pass | **no** |

**The method finds the shared lost source, and only where the specialist says there is one.** The Latin words he traces to an unknown source fit the Greek words of unknown source strongly. The Latin words for which he found no Greek counterpart do not fit at all, and neither do random Latin nouns. Against inherited Greek words the same Latin list gives nothing.

Word pairs it linked with a probability of .7 or more include *balaena* and φάλλαινα (whale), *calix* and κύλιξ (cup), *cupressus* and κυπάρισσος (cypress), *calx* and χάλιξ (pebble, limestone), *buxus* and πύξος (box tree), *lilium* and λείριον (lily), *hirundo* and χελιδών (swallow). At .5 or more it also has *malva* and μαλάχη (mallow), *ardea* and ἐρῳδιός (heron), *baculum* and βακτηρία (staff). 19 pairs reached .5. A few are wrong on their face, such as *ferrum* with a Greek word for "age".

Wigman's chapter gives a Greek counterpart by name for 28 of his words. Of those 28 pairs, 15 have both words in the two lists and 11 also share a matched meaning. The method linked 6 of the 11: *buxus*, *calx*, *balaena*, *cupressus*, *hirundo*, *calix*. It missed *ficus* and σῦκον, *pirum* and ἄπιον, *funda* and σφενδόνη, *laurus* and δάφνη, *cucumis* and σικύα. Those pairs differ too much in sound for a method that learned its sound replacements from modern loans.

**The Semitic check failed.** Greek has 64 listed loans from Semitic languages, many of them late and biblical. Against Akkadian the evidence was 2.8, with three good links (κύμινον and *kamūnu* for cumin among them). That is below the level. So the Akkadian, Sumerian and Hittite questions below were asked with a test that has not shown it could see such a tie.

| Question | Evidence (median) | Draws passed |
|---|---|---|
| Greek non-inherited with Akkadian | -0.25 | 0 |
| Greek non-inherited with Sumerian | 2.1 | 0 |
| Greek non-inherited with Hittite | 2.4 | 0 |
| Latin unknown-source words with Akkadian | -0.27 | 0 |
| Latin unknown-source words with Sumerian | -0.01 | 0 |

Single links of interest: κάνναβις with Akkadian *qunnabu* (hemp), ῥητίνη with *ladinnu* (resin), ἴασπις with *jašpû* (jasper), and Greek κρώπιον with Hittite *kullupi-* (sickle). These are known wandering words or loans, not a pattern.

**Limits.**

- The run cannot tell a word that Latin and Greek each took from a lost language from a word that Latin took from Greek. Section 36 looks at this and the result is weaker there.
- The Latin list is the part of Wigman's list that one chapter names, read from the online copy. His full list is in his chapter 2.
- Wigman chose his words partly because they have odd-looking counterparts elsewhere, Greek included. The two lists are independent of this method but not fully of each other.
- Every dictionary entry with the listed spelling was taken, so *calx* "heel" came along with *calx* "limestone".
- The level of 8.1 was set on long lists. For lists of a hundred words the controls here stayed below 1.5.

## 36. Follow-up: are these just Greek loans in Latin? (`run_medit2.py`)

Written after section 35 was seen. Rule and lists unchanged.

Lewis & Short marks the Latin words it regards as Greek loans. Of Wigman's words with a Greek counterpart, it marks 11 (*balaena, buxus, caballus, calix, carbasus, citrus, cupressus, ervum, guberno, menta, sirpe*) and leaves 57 unmarked.

| Latin list | Words with meanings | Evidence with Greek non-inherited (median, each draw) | Draws passed |
|---|---|---|---|
| Marked as a Greek loan | 11 | 5.8 (5.8, 9.8, 4.4, 4.4, 8.4) | 2 |
| Not marked | 47 | 4.1 (1.7, 4.1, 5.0, 3.6, 6.9) | 0 |

**Neither half passes alone.** The pass in section 35 needed both. For the words that the dictionary does not treat as Greek loans the evidence is above zero in every draw and above every small-list control of section 35, but it stays under the level. The honest reading: the method shows that Latin's unknown-source words and Greek's unknown-source words belong together. It does not show that Latin got them from the lost language and not by way of Greek. Wigman argues word by word that many could not have come through Greek (*cupressus*, for one). That argument rests on details of sound that this method does not model.

**To identify more.** The same comparison was run for every other Latin noun that Lewis & Short does not mark as Greek (5,304 words after matching). It passes easily (evidence 49, 5 of 5), and 97 word pairs link at .7 or more. Most are plain Greek loans or their derivatives that the dictionary does not mark at that entry: *purpuro, nectareus, gubernator, sandaliarius, narcissus, cerasus*. Among the rest are pairs that a specialist might want to look at: *scintilla* and σπινθήρ (spark), *resina* and ῥητίνη (resin), *cera* and κηρός (wax), *specus* and σπέος (cave), *laridum* and λαρινός (fat), *silex* and χάλιξ (pebble), *ilex* and σμῖλαξ (oak), *belua* and πέλωρ (monster). These are candidates, not findings. Nobody has judged them, and some are surely chance.

**Where this leaves the project.** With two recipient languages, a specialist's marking on each side, and dictionaries with meanings, the method picks out the words that go back to a shared lost source and stays silent on the controls. That is the Indus design with the data the Indus case lacks. What it cannot do yet is rule out that one recipient passed the words to the other.

## 37. Plain Greek loan, or not? (`run_medit3.py`)

Section 36 could not tell a word that Latin took from Greek from a word that both took from a lost language. This section adds a way to ask.

Greek loans in Latin follow a regular pattern: each Greek sound has its usual Latin replacement. Lewis & Short gives the Greek original for 4,426 Latin loans. The pattern was learned from 3,540 of them by aligning the two words sound by sound. The other 886 were held out. Any Latin-Greek pair then gets a fit: how well it follows the loan pattern, per sound.

Goals were written before the run.

| Goal | Result | Met |
|---|---|---|
| 1. The fit separates held-out loans from the same loans with the Greek words shuffled (area under the curve at least .95) | .998 | yes |
| 2. Wigman's 28 Latin-Greek pairs fit the loan pattern worse than real loans (area at least .80, rank test p below .01) | .953, p = 2e-16 | yes |

The median fit is 2.58 for held-out loans, 0.81 for Wigman's pairs and -0.81 for shuffled pairs. By construction 95% of real loans lie above 2.03. **23 of Wigman's 28 pairs lie below it.** *ficus* and σῦκον (-1.66), *laurus* and δάφνη (-2.20), *citrus* and κέδρος (-0.01), *hirundo* and χελιδών (0.14) are far below. *calx* (2.47), *menta* (2.63), *supparum*, *frigo* and *calix* look like ordinary loans to this measure.

The same measure on the 19 pairs that the method itself linked in section 35 (an addition made after the run, with the same model): 17 lie below 2.03, area .968. Three of those are only just below (*cupressus* 2.02, *ardea* 1.97, *balaena* 1.95), so the count depends on where the line is drawn; the shift of the whole group does not.

**Taken together with section 35:** the method finds that the Latin and Greek words of unknown source belong together, and a second, independent measure says most of those pairs do not look like words Latin simply took from Greek. That is the specialist's conclusion, reached here from word lists, dictionaries and known loans.

**Limits.**

- Wigman picked his words partly because they are irregular against Greek. Goal 2 shows the measure reproduces his judgment. It does not show the judgment is right.
- A very old loan from Greek, taken before the regular pattern settled, would also look irregular. The measure cannot tell that from a separate borrowing.
- The loan pattern comes from one dictionary's marks, and that dictionary dates from 1879.

**The candidates of section 36, sorted by this measure.** Of the 90 pairs read back from that run, 55 lie below the line and 35 above. Those above look like plain Greek loans (*narcissus, cerasus, lepra, topazos*; also *cera* and κηρός). Many of those below are only Latin derivatives with long endings, which lowers the fit (*purpurarius, sandaliarius, gubernator*). Leaving those aside, the irregular pairs are *scintilla* and σπινθήρ, *belua* and πέλωρ, *macellum* and μάγειρος, *ilex* and σμῖλαξ, *silex* and χάλιξ, *specus* and σπέος, *ensis* and ἔγχος, *laridum* and λαρινός, *resina* and ῥητίνη, *pulpitum*, *cumulus*. They remain unjudged candidates.

## 38. A level that fits short lists (`run_medit4.py`)

The level of 8.1 was set on lists of a thousand words. A list of fifty can hardly reach it, and it says nothing about chance for a list that short. New rule, fixed before the run: draw 40 random lists with as many dictionary words as the list under test, score each the same way, and call the list supported only if its evidence is above all 40. A list of chance words passes 1 time in 41.

| List | Compared with | Evidence | Random lists: median | Random lists: highest | Random lists at or above | Supported | Expected | Met |
|---|---|---|---|---|---|---|---|---|
| Latin unknown-source words with a Greek counterpart, not marked as Greek loans (53) | Greek non-inherited | 4.66 | 0.05 | 9.08 | 1 | no | yes | **no** |
| Latin unknown-source words without a Greek counterpart (41) | Greek non-inherited | 0.15 | 0.02 | 4.77 | 14 | no | no | yes |
| Latin unknown-source words, all (105) | Greek inherited | -0.39 | 0.98 | 14.37 | 40 | no | no | yes |
| Greek loans from Semitic (82) | Ancient Aramaic | -0.10 | 0.00 | 4.94 | 38 | no | yes | **no** |
| Greek loans from Semitic (82) | Akkadian | 1.89 | -0.04 | 0.43 | 0 | yes | yes | yes |

**Three of five goals met.**

- **The Semitic check of section 35 is repaired for Akkadian.** Greek's Semitic loans fit Akkadian better than every one of 40 random Greek lists. The evidence is small (1.89) but chance lists stay near zero there.
- **With Aramaic it fails outright.** The Aramaic list is a survey list of everyday meanings. Greek's Semitic loans are mostly trade goods and biblical terms, and the two hardly meet.
- **The main goal misses by one list.** The Latin words that the dictionary does not treat as Greek loans score 4.66, above 39 of the 40 random lists. One random list scored 9.08. The rule asked for all 40, so this is a miss. Random Latin nouns are not pure chance against Greek: some are Greek loans the dictionary does not mark, as section 36 showed. That makes the comparison stricter than intended, but the rule was fixed beforehand and stands.

**State of the Mediterranean case after sections 35 to 38.** The whole Latin list passes the long-list level against Greek (section 35) and its pairs do not look like plain Greek loans (section 37). The part of the list that an old dictionary leaves unmarked is clearly above its controls in every run but has not passed a rule set in advance (sections 36 and 38). The case is strong evidence that the approach can work on a lost language. It is not yet a clean pass.

## 39. Counting linked words that are not plain loans (`run_medit5.py`)

**This is the fourth look at the same Latin list, and it should be weighed as such.** The rule was fixed before the run, but it was chosen knowing how sections 35, 36 and 38 came out.

Rule: for a Latin list, count its words that link at .5 or more to a Greek word of unknown source, where the pair's fit to the Greek loan pattern (section 37) is below the range of 95% of real loans. The list is supported if its count is above the counts of all 40 random lists of the same size.

| Latin list | Words linked | Of them not plain loans | Random lists: highest count | Random lists at or above | Supported | Expected | Met |
|---|---|---|---|---|---|---|---|
| Unknown source, Greek counterpart per Wigman, not marked as Greek loans | 6 | 6 | 2 | 0 | yes | yes | yes |
| Unknown source, no Greek counterpart per Wigman | 0 | 0 | 2 | 40 | no | no | yes |

**Both goals met.** The six words are *lilium* (λείριον), *hirundo* (χελιδών), *malva* (μαλάχη), *cantherius* (κάνθων), *ardea* (ἐρῳδιός) and *supparum*. The typical random list has none; the highest has two.

Three things keep this modest:

- The loan-pattern filter made no difference in this run. All six linked words were already irregular, and so were the few links of the random lists. The pass comes from counting linked words in place of the evidence score of section 38, which a single strong chance pair can inflate.
- *supparum* was linked to σπολάς, not to the σίφαρος that Wigman names, so one of the six is probably a wrong pair. *ardea* lies just under the line (1.97 against 2.03).
- Six words is a small number, and this is one case.

**Where the Mediterranean case stands.** Sections 35, 37 and 39 pass rules fixed before each run; sections 36 and 38 do not. Every control stayed silent in every run. The words that carry the result are ones a specialist had already picked out.

**Added after an independent rerun (issue #42).** The reviewer counted the fresh links and found six distinct Latin forms before the loan screen and six after it: the screen removes none of them, so the pass comes from the count alone and the screen adds nothing here. Four of five dictionary-marked loans in the same list also fall below the fit line. A low fit score therefore does not separate these words from ordinary loans, and this section shows retrieval on a list a specialist selected, nothing about a separate source. The numbers in this note are the reviewer's, not recomputed here.

## 40. The same rule on a fresh Latin list: no replication (`run_medit6.py`)

Sections 35 to 39 all leaned on Wigman's list. This run took a list that had not been looked at: the 104 Latin words whose etymology Lewis & Short itself calls doubtful, unknown, uncertain or obscure, without Wigman's words and without marked Greek loans. The rule of section 39 was applied unchanged. Goal, written beforehand: the list is supported.

| Latin list | Words linked | Random lists: highest count | Random lists at or above | Supported | Expected | Met |
|---|---|---|---|---|---|---|
| Etymology doubtful per Lewis & Short (104) | 0 | 3 | 40 | no | yes | **no** |

**Not one word linked.** The goal failed.

The list explains why. It holds *habeo, mitto, omnis, tempus, mons, piscis, sanguis, uxor*: everyday Latin words whose inner history puzzled a dictionary of 1879. Most are not candidates for a loan from a lost Mediterranean language at all, and several have accepted inherited etymologies today. The prediction that this list would share words with Greek's unknown layer was mine and was wrong.

What the run does and does not show:

- The rule did not raise a false alarm on 104 Latin words of murky origin. That is worth something as a control.
- It is not a second confirmation. The Mediterranean result still rests on one specialist's list.
- A fair replication needs a list made by someone who judged the words to be loans from an unknown source: Wiktionary's Latin substrate categories, de Vaan's dictionary, or a list for a third language such as Armenian or Albanian. None of these could be reached from here.

## 41. A second fresh list, made by a specialist: no replication either (`run_medit7.py`)

Section 40 failed on a list that was the wrong kind. This run used a proper one. de Vaan's *Etymological Dictionary of Latin* (2008) is available as linked data from the LiLa project. It records, for each of 1,443 Latin words, the Proto-Italic and Proto-Indo-European forms the word goes back to. For 211 words he gives no Indo-European form. Without Wigman's words and marked Greek loans, 158 of them could be matched to the Latin dictionary. As a control, 158 words for which he does give an Indo-European form were drawn at random. Rule of section 39, unchanged. Goals written beforehand: the first list is supported, the second is not.

| Latin list | Words linked | Of them not plain loans | Random lists: median | Random lists: highest | Random lists at or above | Supported | Expected | Met |
|---|---|---|---|---|---|---|---|---|
| No Indo-European source per de Vaan (158) | 5 | 4 | 1 | 8 | 3 | no | yes | **no** |
| Indo-European source per de Vaan (158) | 4 | 4 | 1 | 6 | 4 | no | no | yes |

**The goal failed.** The words without an Indo-European source link to Greek's unknown layer no more than random Latin nouns do, and no more than plainly inherited words do. The links themselves look like chance: *ergo* with a Greek verb, *careo* with κολούω, *lustrum* with λοῖσθος. Two are worth a glance, *fascis* with φάσκωλος and *catinus* with κώθων.

**What this means for sections 35 to 39.** Two fresh lists have now failed, one of the wrong kind and one of the right kind. The likely reason for the second is plain: Wigman worked through de Vaan's dictionary and took the words that have a believable Greek counterpart. What is left is what he judged unconvincing, and the method agrees with him there too. So the picture is consistent, but it is also narrow:

- On the words a specialist had already paired with Greek, the method finds the pairing and keeps quiet on his other words and on every control.
- On words nobody had paired, it finds nothing beyond chance.
- It has therefore confirmed a specialist's judgment three ways and discovered nothing of its own. Whether it could find a lost-language layer that no specialist has marked is still not shown.

At 158 words the random lists reached counts of 6 and 8, against 2 at 50 words. The count rule gets noisier as lists grow, which any later use should allow for.

## 42. The method goes first: a blind test that failed (`run_blind.py`)

Sections 35 to 41 started from a specialist's list. Here no list of lost-language words was used on either side. The method had only what a worker on a real case would have: words known to be inherited, and loans known to come from a written language. It had to find the rest itself, and the specialists' marks were looked at only afterwards.

- **Tested:** 26,520 Latin headwords not marked as Greek loans, against 76,884 Greek headwords.
- **Step 1:** find Latin words with a Greek word of the same meaning that fits better than 40 draws of random Greek words.
- **Step 2:** set aside pairs that fit the pattern of plain Greek loans, and pairs that fit the pattern of inherited words (learned from 232 pairs such as *pater* and πατήρ, *duo* and δύο).
- **What is left is the residue:** the method's own candidates for a lost common source.

| Class | Latin words |
|---|---|
| Plain loan | 790 |
| Inherited | 588 |
| Residue | 107 |

Checks fixed beforehand:

| Check | Result | Met |
|---|---|---|
| E1. Wigman's words with a Greek counterpart are over-represented in the residue | 0 of 52 | **no** |
| E2. His words without one are not | 0 of 40 | yes |
| E3. Residue pairs have Greek words of unknown origin more often than inherited pairs do | 6 of 6 against 13 of 23, p = .06 | **no** |

**It failed plainly.** Not one of Wigman's words reached the residue. The residue is rubbish: long derived and compound words that happen to share a stretch of sounds, such as *sesquiobolus* with ἡμιωβέλιον. The fault is in step 1. My quick test for "related" took the best of up to 200 Greek candidates by alignment fit, and long words win that contest by accident.

**Added after an independent rerun (issue #45).** Step 1 drew its random Greek words with a seed taken from Python's hash of the Latin word, so the result depends on the `PYTHONHASHSEED` setting. The run above used 0. With 1 the reviewer got 807, 583 and 95 words in the three classes, E3 at p = .03 instead of .06, and only 53 of the leftover words in common with this run. Neither setting put any of Wigman's words in the leftover, so the verdict does not change, but the leftover itself is not stable. An earlier version of this section also said 234 inherited pairs; the run printed 232. Later scripts (`run_blind3.py`, `run_blind4.py`) do not use the hash.

A second design replaces step 1 with the project's own shared-source model and keeps the three checks as they are (`run_blind2.py`). Its rules were committed before its results were known, as issue #38 asks.

## 43. The blind test with the project's own model: failed as well (`run_blind2.py`)

Same plan as section 42, with step 1 done by the shared-source model: a Latin word counts as related to a Greek word of the same meaning if the model links them with probability .5 or more. The three checks were kept word for word, and the script with its rules was committed (f588090) before any result was read.

Two starts were killed for lack of memory and produced no output. For the third, the meanings were dealt into 16 groups scored one after another. That is a change in how the work is cut up, not in the checks, but it was made after the rules commit and is recorded here for that reason.

- **Tested:** 23,945 Latin headwords against 64,617 Greek ones.
- **Related:** 4,913 Latin words.

| Class | Latin words |
|---|---|
| Residue | 2,306 |
| Inherited | 2,025 |
| Plain loan | 582 |

| Check | Result | Met |
|---|---|---|
| E1. Wigman's words with a Greek counterpart are over-represented in the residue | 3 of 52, against 2,303 of 23,893 other words; odds ratio 0.6 | **no** |
| E2. His words without one are not | 0 of 39 | yes |
| E3. Residue pairs have Greek words of unknown origin more often than inherited pairs do | 68 of 113 against 64 of 128; odds ratio 1.5, p = .07 | **no** |

**It failed again, for a reason that is now clear.** The residue holds 2,306 words, a tenth of the dictionary. Almost all are derived and compound words: *gubernator*, *bibliothecarius*, *octosyllabus*, *praenosco*. Their stems are Greek loans or shared prefixes, and their endings make them fit neither the loan pattern nor the inherited pattern, both of which were learned from simple words. A few dozen real lost-language words cannot be seen among two thousand of these.

The run also shows a second weakness. With every Greek word as a candidate, the model pairs Wigman's words with the wrong partner as often as the right one: *malva* with μαλακός "soft" instead of μαλάχη, *columba* with λέμβος. In section 35 the Greek side was already narrowed to words of unknown source, and that narrowing was doing part of the work.

**What sections 34 to 43 add up to.**

- Given a specialist's list on both sides, the method finds the pairs he found and is silent on his other words and on the controls (35, 37, 39).
- It does not pass once the list is split (36), under a size-matched level (38), on two fresh lists (40, 41), or when it has to find the words itself (42, 43).
- So for a lost language the method, as it stands, can check a specialist's proposal. It cannot yet make one. That is the honest answer to the question this project began with.

What would have to change for a blind search to have a chance: strip Latin and Greek words to their stems before comparing, so that derivatives collapse onto the word they come from; and learn the loan and inherited patterns well enough that "fits neither" is rare for ordinary words.

## 44. Third blind test, simple words only: two of three checks met (`run_blind3.py`)

Section 43 drowned in derived words. Two changes were made, neither of which tells the method which words belong to a lost language:

- **Latin:** only simple words, meaning headwords that the Word Formation Latin database lists and does not derive from another word. 3,440 words.
- **Greek:** only headwords with an etymology category of any kind in Wiktionary, inherited or not. This keeps common, mostly simple words. 2,510 words.

The three checks are those of section 42, word for word. The script was committed and pushed (9cc2b91) before it ran.

| Class | Latin words |
|---|---|
| Inherited | 100 |
| Plain loan | 77 |
| Residue | 77 |

| Check | Result | Needed | Met |
|---|---|---|---|
| E1. Wigman's words with a Greek counterpart are over-represented in the residue | 4 of 44, against 73 of 3,396 other words; odds ratio 4.6, p = .016 | odds ratio 5, p below .01 | **no, narrowly** |
| E2. His words without one are not | 1 of 34, p = .54 | p above .05 | yes |
| E3. Residue pairs have Greek words of unknown origin more often than inherited pairs do | 49 of 75 against 44 of 98; odds ratio 2.3, p = .006 | p below .01 | yes |

**This is the first blind run with a real signal.** Without being told which words are which, the method's leftover holds Greek words of unknown or substrate origin about twice as often as its "inherited" class does. Wigman's words are four to five times as common in the leftover as other Latin words, which falls just short of the bar set beforehand.

It is still a weak instrument:

- Of the four Wigman words in the leftover, two are paired correctly (*hirundo* with χελιδών, *lilium* with λείριον). *calpar* and *orca* are paired with the wrong Greek word.
- The leftover holds plain inherited pairs that the cognate pattern failed to recognise: *stella* and ἀστήρ, *brevis* and βραχύς, *nosco* and γιγνώσκω, *imber* and ὄμβρος. A better model of inherited sound correspondences would remove them.
- Pairs in the leftover that are neither of these and may deserve a look: *scintilla* and σπινθήρ, *pulpitum* and βαλβίς, *canaba* and καλύβη, *ensis* and ἔγχος, *soccus* and συγχίς, *bacillum* and βακτηρία, *cribrum* and γρῖπος.
- 77 words is a list a specialist could read in an afternoon. That is the practical use: a short list to judge, not a finding.

**Reading across sections 42 to 44:** the blind search went from nothing, to noise, to a leftover that is measurably enriched for what it is looking for. The step that made the difference was removing derived words, not a change to the scoring.

**Added after the run: a further check, which does not support the result.** de Vaan's dictionary was not used in this run's classes, so it can serve as a third, independent mark. Among the related Latin words that his dictionary covers:

| Class | Indo-European source per de Vaan | No Indo-European source | Not in de Vaan |
|---|---|---|---|
| Inherited | 32 | 2 | 66 |
| Plain loan | 25 | 1 | 51 |
| Residue | 23 | 2 | 52 |

The leftover is no richer in words without an Indo-European source than the inherited class is (2 of 25 against 2 of 34, p = .57). And 23 of its 77 words, three in ten, have an accepted Indo-European source, so they are in the leftover by mistake. Of the two words without one, *careo* and *saxum*, neither is paired with a convincing Greek word. This check was thought of after the run and is small, but it cuts against the reading above: by de Vaan's marks the leftover looks no different from the rest. The signal in E3 rests on Wiktionary's Greek tags alone.

**Added: the same run with the inherited words split first (`run_blind3b.py`, issue #45).** A reviewer pointed out that the run above picked its inherited pairs before setting some aside, so the pairs used to draw the "inherited" line had helped choose the pattern. Here the Latin words with an Indo-European source are split first; the pattern is learned from four fifths and the line is set on the held-out fifth. The script was committed (7cdd844) before it ran, with this stated: the reading above stands if E2 and E3 are met again.

| Check | Section 44 as first run | With the split done first |
|---|---|---|
| Leftover | 77 words | 106 words |
| E1 (odds ratio at least 5, p below .01) | 4.6, p = .016: not met | 3.2, p = .045: not met |
| E2 | met | met |
| E3 (p below .01) | odds ratio 2.3, p = .006: met | odds ratio 1.8, p = .041: **not met** |

**E3 no longer passes, so by the rule set beforehand the reading above does not stand.** The stricter line calls fewer pairs inherited, more inherited words spill into the leftover (the numerals *triginta*, *sexaginta*, *octoginta* among them), and both signals shrink to about p = .04. What is left is a tendency in the expected direction, not a result. Section 44's sentence "this is the first blind run with a real signal" was too strong.

**Added after an independent rerun (issue #47).** Several Latin words in the residue share one Greek counterpart. Counting each Greek headword once per class, the reviewer gets 44 of 69 against 43 of 92 for check E3 (p = .023), and leaving out the six headwords that occur in both classes 42 of 63 against 41 of 86 (p = .016). The direction stays; the pass at .01 does not. E3 here should be read as not met once repeated counterparts are allowed for. The numbers in this note are the reviewer's, not recomputed here.

## 45. Fourth blind test: ranking instead of sorting (`run_blind4.py`)

The boxes of sections 42 to 44 leaked, so this design has no boxes for the words it tests. Each simple Latin word gets one number: how unlikely it is that its best Greek word of the same meaning is that close by chance. Two kinds of words are taken out first as known: those with an Indo-European source in de Vaan (844) and those whose best pair fits the Greek loan pattern (67). 2,607 words remain and are ranked. The script was committed and pushed (625b942) before it ran.

| Check | Result | Needed | Met |
|---|---|---|---|
| E1. Wigman's words with a Greek counterpart rank higher than other words | 36 words; area under the curve .6502, p = .001; 4 in the top 100 | area .65, p below .01 | yes, by a hair |
| E2. His words without one do not | 33 words; area .518, p = .36 | p above .05 | yes |
| E3. The 100 top-ranked words have Greek partners of unknown origin more often than the rest | 43 of 100 against 1,500 of 2,448 | more often, p below .01 | **no: less often** |

**Two of three again, and not the same two as in section 44.**

- **E1 passes at the very edge.** The area under the curve is .6502 against a bar of .65. Half of Wigman's words rank in the top fifth; the half-dozen best are *ardea* (29th), *cantherius*, *tamarix*, *caupo*, *malva*, *lilium*. But a result that clears its bar in the fourth decimal should not be leaned on.
- **E3 fails in the wrong direction.** The top of the ranking is not where Greek's unknown layer sits. It is full of numerals (*quinquaginta* with πεντήκοντα, *triginta* with τριάκοντα), which are inherited but are not headwords in de Vaan, and of Greek loans the dictionary does not mark (*physica*, *sittace*, *iambicinus*). Their Greek partners are inherited words.
- Between them sit a few pairs of the kind looked for: *laridum* and λαρινός (20th), *resina* and ῥητίνη (26th), *ardea* and ἐρῳδιός (29th), *pulpitum* and βαλβίς.

**Added: ten other splits of the known loans (issue #45).** The only random choice in this run is which fifth of the known Greek loans is held out to set the plain-loan line. Stated before the runs: the pass on E1 counts as stable only if it holds in at least 8 of 10 new splits.

| | Published split | Ten new splits |
|---|---|---|
| E1 area under the curve | .6502 | .6496 to .6508 |
| E1 met (area at least .65, p below .01) | yes | 8 of 10 |
| E2 met | yes | 10 of 10 |
| E3 met | no | 0 of 10 |

The split hardly matters: the area moves in the fourth decimal and p stays at .001. By the rule set beforehand the pass is stable. In plain terms the number is .65 and the bar was .65; two of the ten splits fall a hair under it. What is firm is that Wigman's words rank higher than other words (p = .001 every time) and that the top of the ranking is not where Greek's unknown layer sits (E3 fails every time).

**Added after an independent rerun (issue #47).** The reviewer left out each of the 36 Wigman words in turn: the area then ranges from .640 to .664 and is below .65 in 21 of the 36 cases. So E1's pass depends on which single words are in the list, as well as on the split. For section 44 the reviewer found that counting each Greek word once, where several Latin words share it, moves E3 from p = .006 to p = .02; that section's E3 has since been withdrawn for another reason.

**Reading across the four blind runs.** Wigman's words do stand out from ordinary Latin words, about as much in a ranking (section 45) as in a sorted leftover (section 44). What does not work is everything around them: the lists of what is already known are incomplete, so known inherited words and known loans crowd the top. The limit is the knowledge fed in, more than the scoring.

## 46. Section 35 again with one meaning per word (`run_recheck_medit.py`, issue #34)

A reviewer pointed out two faults (issue #34). One dictionary word was filed under up to six meanings, so the same pair of words could count several times and inflate the score. And the level of 8.1 was never set for single pairs of short lists.

Both are removed here. Each word is filed under one meaning only, the first the matcher finds. A list is judged against 40 random lists of the same size from the same dictionary. The script was committed (e37ad9d) before it ran.

| Latin list | Compared with | Evidence | Random lists: median | Random lists: highest | At or above | Supported | Expected | Met |
|---|---|---|---|---|---|---|---|---|
| Unknown source, all (105 words, 64 with a usable meaning) | Greek non-inherited | 22.8 | -0.02 | 5.5 | 0 | yes | yes | yes |
| ... with a Greek counterpart per Wigman | Greek non-inherited | 19.9 | -0.01 | 3.4 | 0 | yes | yes | yes |
| ... without | Greek non-inherited | 0.8 | -0.01 | 3.2 | 1 | no | no | yes |
| Unknown source, all | Greek inherited | -0.1 | 0.00 | 4.6 | 40 | no | no | yes |

**All four goals met, and more clearly than before.** With repeated counting removed, the evidence for the full list is four times the highest random list. So the result of section 35 did not come from counting pairs twice.

This does not touch the other objections to section 35, which stand (issue #33): the split into "with" and "without" a Greek counterpart is the specialist's, so finding it again is a check and not a discovery; and the sections after it show the method cannot yet find such words unaided.

The same recheck is still owed for sections 16 to 18 and 27 to 32, which also used the 8.1 level on single pairs.

## 47. Corrections after review (issues #35 and #40)

**The go-between filter of sections 31 and 32.** Those sections removed each neighbour's words that look like modern Indo-Aryan words, saw the Nihali signal vanish, and concluded that the words "came into Nihali through its Indo-Aryan neighbours". The check offered was Turner's Dravidian words with Tamil, but Tamil was exempt from the filter, so the check could not show what the filter does. The saved results held a better check all along: Sanskrit words that Turner derives from Dravidian, a known older source, scored against each neighbour.

| Neighbour | No filter (section 30) | Section 31 filter | Section 32 filter |
|---|---|---|---|
| Kharia | 15.3 | 0.7 | 1.2 |
| Burushaski | 12.3 | 7.7 | 5.1 |
| Korku | 5.9 | 0.7 | 2.5 |
| Nihali | 4.1 | 0.7 | 0.6 |

The filter wipes out this known older signal just as it wipes out the Nihali one. A drop to zero therefore does not show that the words came through modern Indo-Aryan. **Corrected conclusion: the filtered data cannot tell modern borrowing from an older source.** Withdrawing the Nihali lead stays right, because nothing supports it once the filter is applied; but the claim about the route is withdrawn too.

**The Dravidian test of section 27.** It was called "the first clear positive in South Asia, on a known answer". Turner marked those words partly because they resemble Dravidian words. The test shows that the scorer sees the resemblance a specialist saw. It does not show that the method can discover a source nobody has marked. Sections 40 to 45 have since shown the same limit in the Mediterranean case. **Section 27 is a check of the scorer, not a discovery.**

Still open from the reviews: ageing the planted loans and reporting detection by list size (#40), controls for chains of borrowing (#36), splitting Turner's list and recounting it on the real input (#37), and keeping retroflex, breathy and long sounds apart (#39).

## 48. Chains of borrowing: the rule for three languages is fooled too often (`run_chain.py`, `run_chain2.py`, issue #36)

The rival to "these three languages share a source" is a chain: A and B share words from one donor, B and C share words from another, and nothing is common to all three. The project had no control for this. A reviewer asked for one (issue #36).

Chains were built from the labelled loans of the World Loanword Database. A keeps its native words and its loans from donor X; B keeps native words and loans from both X and Y; C keeps native words and loans from Y. The three are from different families and X and Y from unrelated groups. 214 such chains exist; 60 were drawn at random for the first run and the other 154 kept back. Each is scored exactly like a set of three in section 9.

**First run (60 chains, 22 true sets).** Goals written beforehand: the rule "all three" (pooled evidence above 8.1 and every language above 14.7) calls a chain a shared source in 10% of cases or fewer; the two end languages A and C pass as a pair in 10% or fewer.

| | Sets | "Found" (pooled above 8.1) | "All three" | The end pair passes |
|---|---|---|---|---|
| Chains | 60 | 51 | **13 (22%)** | 4 (7%) |
| True shared sets | 22 | 22 | 17 | 19 |

**The first goal failed.** The rule that the README's claims about three languages rest on calls more than one chain in five a source shared by all three. "Found" fires on 85% of chains, as expected, since two of the three pairs do share words.

**A stricter rule, tested on the sets kept back.** In a chain the end languages share nothing, so a rule that asks every one of the three pairs to pass should reject chains. That was seen after the first run (3 of 60 chains, 15 of 22 true sets; an earlier version of this section and the header of `run_chain2.py` say 14, which was a miscount by eye that a reviewer caught in issue #49), so it was written down and committed, and then run on the 154 unused chains and 12 unused true sets. Goals: 10% of chains or fewer; 60% of true sets or more.

| | Sets | "Every pair" | "All three" (old rule) |
|---|---|---|---|
| Fresh chains | 154 | **17 (11%)** | 57 (37%) |
| Fresh true sets | 12 | 10 (83%) | 11 |

**One goal met, one missed by a little.** "Every pair" keeps most true sets and lets through 11% of chains against a bar of 10%. The old rule lets through 37%. Over all 214 chains: 70 (33%) for "all three", 20 (9%) for "every pair".

The chains that fool even the stricter rule are not clean. Most have Seychelles Creole, Iraqw, Malagasy or Ceq Wong in them, and their donors carry each other's words: Swahili is full of Arabic and English, Malay of Arabic, and the "native" words of a French creole are French. So some end languages do share words by a third route. That is a fault of the controls, and it is also what real cases look like.

**By middle language (added after issue #49).** The same nine languages serve as the middle of the chain in both runs, so the second run tests new combinations and not new bridges. The errors of the "every pair" rule cluster:

| Middle language | First run: passed / chains | Second run: passed / chains |
|---|---|---|
| Seychelles Creole | 3 / 5 | 8 / 11 |
| Archi | 0 / 3 | 3 / 9 |
| Malagasy | 0 / 5 | 3 / 10 |
| Japanese | 0 / 9 | 1 / 24 |
| Kanuri | 0 / 4 | 1 / 14 |
| Swahili | 0 / 4 | 1 / 14 |
| Hausa | 0 / 12 | 0 / 18 |
| Tarifiyt Berber | 0 / 10 | 0 / 38 |
| Vietnamese | 0 / 8 | 0 / 16 |

Seychelles Creole alone gives 11 of the 20 errors: 11 of its 16 chains pass. Without it the rule passes 9 of 198 chains (4.5%). That fits the explanation offered above, since a French creole's own vocabulary is French and reaches the French loans of the end languages by a route the chain was meant to exclude; but it is an explanation after the fact, and how the rule does with bridges it has never seen is untested. The cut at 8.1 was applied to scores as saved at one decimal; one true set shown at 8.1 is 8.06 in full and fails.

**What changes.**

- Where this report or the README says that a source is "shared by all three" under the old rule, read "these three languages are in contact, directly or through a shared source". The old rule cannot tell the two apart often enough.
- "Every pair above the level" is the better rule for a shared source. The earlier results for sets of three (sections 9 and 10) have not been re-read under it; the saved pair scores allow that and it is owed.
- For two languages, as in sections 27 and 35, there is no chain to rule out by this means at all. A go-between has to be excluded some other way, which is the problem sections 36 and 37 ran into.

Only Spanish had true sets left for the second run, and English and French, which the sound table was learned from, are among the donors of the chains.

**The earlier sets of three, re-read under "every pair".** The saved pair scores of the last confirmation run (sections 9 and 10) allow this without a new run.

| Sets of three | Sets | "All three" (old rule) | "Every pair" |
|---|---|---|---|
| Russian contact, new sets | 20 | 20 | 20 |
| Russian contact, old sets | 20 | 19 | 19 |
| Arabic contact | 16 | 16 | 16 |
| Spanish contact, old sets | 24 | 10 | 8 |
| Spanish contact, new sets | 30 | 4 | 3 |
| Far apart (controls) | 100 | 0 | 0 |
| Two sharing languages plus an outsider (controls) | 40 | 0 | 0 |

The known cases keep their results almost unchanged: four Spanish sets drop out, nothing else moves. So the three-language findings in the README stand under the stricter rule. What section 48 adds is a number that was missing: about one chain in ten would pass it too.

**Added after an independent rerun (issue #49): errors by middle language, and what the 11 percent can bear.** The reviewer asked for the held-out result per middle language with an interval that respects the clustering. From `results/chain2_sets.csv` (table in `results/chain2_per_middle.csv`):

| Middle language | Chains | Pass the "every pair" rule (errors) | Pass the old rule |
|---|---|---|---|
| Seychelles Creole | 11 | 8 | 8 |
| Archi | 9 | 3 | 3 |
| Malagasy | 10 | 3 | 5 |
| Kanuri | 14 | 1 | 3 |
| Japanese | 24 | 1 | 7 |
| Swahili | 14 | 1 | 6 |
| Hausa | 18 | 0 | 3 |
| Tarifiyt Berber | 38 | 0 | 22 |
| Vietnamese | 16 | 0 | 0 |
| All | 154 | 17 (11.0%) | 57 |

Only nine languages serve as the middle of every chain, and the errors are far from evenly spread: one of them gives 8 of the 17. Resampling the nine middle languages (5,000 times) gives a 95 percent interval of 3 to 27 percent for the error rate. So "11 percent" is known very loosely: the effective number of independent cases is nearer nine than 154. Without Seychelles Creole the rate is 9 of 143 (6.3 percent), but that is a figure computed after seeing where the errors lie and proves nothing. The goal of 10 percent stays missed, and whether the rule carries to a middle language outside these nine is untested and cannot be tested with this database, which has no others.

## 49. Section 27 again: one meaning per word, lists split (`run_recheck_turner.py`, issues #34 and #37)

Section 27 had the two faults of issue #34 (a word pair could count several times; the 8.1 level was not made for single pairs) and a third from issue #37: its "OIA-other" list lumped together words that Turner assigns to Munda, words he calls non-Aryan, and stray hits on the word "foreign".

Here each word is filed under one meaning. Each list is judged against 40 random lists of as many Old Indo-Aryan entries from the same dictionary. And the lists are split by what Turner's bracket says. The script was committed (a324a4f) before it ran.

Counts on the real input: 202 entries derived from Dravidian, 63 that name Munda and not Dravidian, 71 called non-Aryan with no source named, and 2 brackets saying "unknown origin". The old "OIA-other" was called "unknown origin" in this report; that name was wrong for nearly all of it.

| Turner's list | Compared with | Evidence | Random lists: median | Random lists: highest | At or above | Supported | Expected |
|---|---|---|---|---|---|---|---|
| From Dravidian (202) | Tamil | 35.5 | 0.4 | 10.6 | 0 | yes | yes |
| From Dravidian | Proto-Dravidian | 34.3 | 0.0 | 1.2 | 0 | yes | yes |
| Munda named (63) | Kharia | 2.3 | 0.0 | 4.7 | 3 | no | question |
| Munda named | Santali | -0.1 | 0.0 | 2.9 | 40 | no | question |
| Munda named | Tamil | 2.7 | 0.0 | 1.9 | 0 | yes | question |
| Non-Aryan (71) | Tamil | -0.2 | 0.0 | 4.4 | 40 | no | question |
| Non-Aryan | Kharia | 4.0 | 0.2 | 5.5 | 3 | no | question |
| Non-Aryan | Santali | 0.0 | 0.0 | 4.8 | 13 | no | question |
| Non-Aryan | Burushaski | -0.1 | 0.0 | 2.0 | 37 | no | question |

- **The Dravidian check holds** with repeated counting removed and against a level made for the purpose. It remains a check of the scorer (section 47).
- **The words Turner assigns to Munda do not fit the two Munda languages.** Kharia gives 2.3, below three random lists; Santali gives nothing. Either the scorer cannot see these loans, or Turner's Munda notes are as doubtful as he often says they are. The run cannot tell which.
- **One small positive among seven questions:** the Munda-named words with Tamil, 2.7 against a highest random list of 1.9. With seven questions asked, one such result is expected about one time in six by chance, and it is not followed up here.
- **Nothing for the non-Aryan words** with any of the four languages.

One random list of Old Indo-Aryan words reached 10.6 against Tamil, above the old level of 8.1. That confirms the reviewer's point that 8.1 was not safe for single pairs.

The same recheck is still owed for sections 16 to 18 and 28 to 32.

## 50. How much ageing a planted layer can take, on a short list (`run_power3.py`, issue #40)

Section 22 planted fresh loans into long lists. The single-pair tests from section 27 on compare a short marked list with a long one, and real old loans have changed since they were borrowed. A reviewer asked for detection rates in that setting (issue #40).

- **Short list:** 100 Yagua words drawn at random. **Long list:** Japanese, about 2,000 words. No contact between the two is known.
- **Planted:** k meanings get an Arabic loan, in the short list as Swahili has it and in the long list as Hausa has it. These are two real, separate adaptations of the same words.
- **Ageing:** a number of sound changes, drawn separately for each side from twelve common ones and applied to the planted words; and in half the runs, half of the planted meanings are lost on one side.
- **Rule:** that of sections 46 and 49. The short list must beat all 40 random 100-word lists.

Five trials for each cell. The script was committed before it ran; the first start stopped because the language first chosen for the short list (Basque) was not among the loaded lists, and Yagua was put in its place before anything was scored.

Detected, out of 5 trials:

| Planted meanings | Share lost on one side | No sound change | 2 changes | 4 changes | 6 changes |
|---|---|---|---|---|---|
| 0 | | 1 | | | |
| 5 | none | 5 | 3 | 3 | 3 |
| 5 | half | 2 | 2 | 2 | 2 |
| 10 | none | 5 | 4 | 3 | 3 |
| 10 | half | 3 | 3 | 2 | 2 |
| 20 | none | 5 | 5 | 5 | 5 |
| 20 | half | 5 | 5 | 5 | 5 |

- **Twenty shared meanings in a list of 100 are always found,** even after six sound changes on each side and with half of them lost on one side.
- **Five or ten are found reliably only while they are fresh.** With ageing they are found about three times in five; with half of them lost, about two times in five.
- **With nothing planted, 1 of 5 trials was "detected".** The goal allowed one. A rule that passes chance lists 1 time in 41 should rarely do that, so five trials are too few to say more than "about right"; the cells at 2 of 5 are barely above this.

**What this means for the short-list results.**

- Section 35's Latin list has 64 usable words and linked about 19 of them to Greek; that is in the range this test always detects.
- The "nothing found" results for short lists are weaker than they read. Section 49's non-Aryan and Munda lists (71 and 63 words) would be missed about half the time if only five to ten of their words survived in the partner language in recognisable form. So "nothing found" there means "not twenty; perhaps fewer".
- The ageing here is mild next to three or four thousand years. Regular sound changes were applied to the planted words only, and meanings stayed exact except where dropped.

**Added after review (issues #40 and #52): the false-alarm rate here needs no more trials, it is fixed by the design.** The reviewer notes that 1 detection in 5 trials with nothing planted says little about the rate. That is right, and running more trials is not the way to settle it. With nothing planted, list A is a random 100-word Yagua list drawn the same way as the 40 random lists it is compared with. The 41 lists are exchangeable, so the chance that A scores above all 40 others is exactly 1 in 41 (2.4 percent), whatever the scorer does. One detection in five trials has an 11.6 percent chance of happening at that rate (1 - (40/41)^5). The goal written for this run, "at most 1 of 5", was looser than it needed to be: the design itself guarantees a rate of 2.4 percent per list tested.

## 51. The Nihali lead again, with the corrected method (`run_recheck_neighbours.py`, issue #34)

Sections 28 to 30 found that Sanskrit's "unknown origin" words fit Nihali, and sections 31 and 32 withdrew that after a filter against modern Indo-Aryan. Section 47 then showed that the filter proves nothing about the route. This run goes back to the unfiltered question with the corrected method: one meaning per word, and each list judged against 40 random lists of as many Old Indo-Aryan entries. The script was committed (9fe28bd) before it ran.

| Turner's list | Compared with | Evidence | Random lists: median | Random lists: highest | At or above | Supported |
|---|---|---|---|---|---|---|
| Munda named (63) | Nihali | 9.4 | 0.0 | 7.2 | 0 | yes |
| Munda named | Korku | 4.6 | 0.0 | 3.9 | 0 | yes |
| Munda named | Mundari | 0.7 | 0.0 | 3.2 | 5 | no |
| Non-Aryan (71) | Nihali | 5.9 | 0.0 | 6.2 | 1 | no |
| Non-Aryan | Korku | -0.2 | 0.0 | 3.0 | 38 | no |
| Non-Aryan | Mundari | 0.4 | 0.0 | 5.5 | 7 | no |
| Both together (134) | Nihali | 17.8 | 0.3 | 7.9 | 0 | yes |
| Both together | Korku | 4.3 | 0.2 | 4.5 | 1 | no |
| Both together | Mundari | 2.4 | 0.0 | 15.6 | 2 | no |
| Both together | Kharia | 1.8 | 0.8 | 7.5 | 12 | no |

**Three of ten questions pass, all on the same axis.** Chance would give one pass about one time in five; three, two of them with Nihali, is more than chance.

- **The Nihali result is real as a statistic.** The random lists matter here: they are ordinary Sanskrit words, and they measure how much Nihali shares with Sanskrit vocabulary in general, which is a good deal (up to 7.9). The marked words go well beyond that. So these particular words are in Nihali more often than Sanskrit words at large.
- **The plainest reading is Munda, not a lost language.** The words that pass are the ones Turner assigns to Munda; they also fit Korku, a Munda language that is Nihali's neighbour and a known source of much Nihali vocabulary. The non-Aryan words with no source named do not pass with anything, though Nihali comes close (5.9 against 6.2).
- **It supports Turner's Munda notes only in part.** His Munda words fit Korku and, through whatever route, Nihali; they do not fit Mundari here, or Kharia and Santali in section 49.

**Where the Nihali question stands after sections 28 to 32, 47 and 51.** Sanskrit words that a specialist marked as Munda or non-Aryan are over-represented in Nihali. That is contact, and most simply Munda contact. Nothing here shows a lost source behind it, and nothing shows the route. The earlier withdrawal went too far in one direction (the signal is not an artefact) and the original claim too far in the other.

One random list reached 15.6 against Mundari, again far above the old level of 8.1.

The recheck owed under issue #34 is now done for sections 27 to 30 and 35. Sections 16 to 18 (trade words against Mesopotamia) remain; they found nothing under the old, too generous level, so a recheck could only confirm that.

## 52. Would retroflex consonants and vowel length help? (`run_features.py`, `run_features2.py`, issue #39)

The scorer reduces every word to 38 broad sounds, so Sanskrit *daṇḍá* and a word *danda* look the same to it. A reviewer asked for retroflex, breathy and long sounds to be kept apart (issue #39). Before rebuilding the scorer, two runs measured whether that would pay. Both scripts were committed before they ran.

**Step 1: do the dropped distinctions agree in known loans?** Pairs: Sanskrit words that Turner derives from Dravidian, linked by the present scorer to a Tamil word or a Proto-Dravidian form. Rule fixed beforehand: a feature is worth building in if its log-odds of agreeing, against chance pairings of the same words, is at least 0.5 with a 95% interval above zero, for both partners.

| Partner | Feature | Linked pairs | Agree | Agree by chance | Log-odds (95% interval) | Worth building |
|---|---|---|---|---|---|---|
| Tamil | Retroflex consonant present | 83 | 78% | 51% | 1.26 (0.75 to 1.85) | yes |
| Proto-Dravidian | Retroflex consonant present | 42 | 76% | 51% | 1.12 (0.46 to 2.01) | yes |
| Tamil | First vowel long | 83 | 54% | 54% | 0.01 (-0.37 to 0.40) | no |
| Proto-Dravidian | First vowel long | 42 | 67% | 60% | 0.28 (-0.21 to 0.91) | no |

Retroflexion is kept in these loans far more often than chance. Vowel length is not. Breathy consonants could not be tested, since Dravidian has none.

**Step 2: does using it make the scorer better at a task with a known answer?** Task: tell Turner's Dravidian words from 2,000 other Sanskrit words by how well each one's best Tamil match of the same meaning fits. A term was added to the fit: plus *w* if the two words agree in having a retroflex consonant, minus *w* if not. *w* was chosen on a random half of the words and tested on the other half. Rule: the term helps if the test half improves, with its interval above zero.

| | Area under the curve |
|---|---|
| Base scorer, test half (89 Dravidian words, 780 others) | .692 |
| With the retroflex term | .692 (the best *w* on the training half was 0) |

**It did not help.** On the training half every positive weight made things slightly worse (.680 at 0, falling to .661 at the largest), so the weight chosen was zero. The likely reason: about four in ten Sanskrit words and nearly half of Tamil words have a retroflex consonant, so a bare "both have one" also rewards chance matches of ordinary words, and with several Tamil candidates per word one of them usually agrees.

**Step 3: retroflex consonants inside the alignment (`run_features3.py`).** The crude term of step 2 ignored where in the word the consonant sits. Here ṭ, ḍ, ṇ and ḷ become sounds of their own in the alignment. Each starts as a copy of its plain partner in the learned table, with a bonus when retroflex meets retroflex and a cost when retroflex meets plain. Bonus and cost were chosen on the training half from a grid fixed beforehand; the same words and halves as in step 2. Committed (c7afbaa) before it ran.

| | Area under the curve, test half |
|---|---|
| Base scorer | .691 |
| Retroflex in the alignment (bonus 2, cost 0) | .699 |
| Difference (95% interval) | +.008 (-.002 to +.019) |

**A small gain in the right direction, not enough to pass the rule.** The interval includes zero. The training half chose the largest bonus on the grid and no cost, so a wider grid might do a little better, but the grid was fixed beforehand and a gain of under one point would not change any result in this report.

**What this settles and what it does not.** Retroflexion carries real information in known loans, but a crude yes-or-no term added on top of the present scorer does not turn it into better detection. Aligning retroflex consonants with each other position by position (step 3) gains under one point. If the feature-based sound model planned under issue #3 is to pay off, it will have to be through more than this one feature. Length looks not worth the trouble for these loans. Every South Asian section in this report used the broad coding without these distinctions.

## 53. Half-blind: a specialist's list on one side only (`run_half.py`)

The runs with a specialist's list on both sides passed (sections 35, 46). The runs with none failed or nearly so (42 to 45). This is the case in between, and the one a real problem is most likely to offer: one language has been worked through by a specialist, the other has not.

- **Greek:** only the 1,540 words marked as of substrate or unknown origin, as in section 35.
- **Latin:** all 3,103 simple words not marked as Greek loans. Nothing is said about which of them are of unknown origin.
- **Leftover:** Latin words that the model links to one of those Greek words at .5 or more, by a pair that does not fit the plain Greek loan pattern.

The script was committed before it ran; an unused piece that could not work in this design was taken out before the first run (1f42655). Three checks, fixed beforehand, use marks that play no part in making the leftover.

| Check | Result | Needed | Met |
|---|---|---|---|
| E1. Wigman's words with a Greek counterpart are over-represented in the leftover | 1 of 41, against 58 of 3,062 others; odds ratio 1.3, p = .55 | odds ratio 5, p below .01 | **no** |
| E2. His words without one are not | 1 of 34, p = .48 | p above .05 | yes |
| E4. Leftover words lack an Indo-European source in de Vaan more often than other tested words | 3 of 24 against 119 of 863; odds ratio 0.9, p = .66 | p below .01 | **no** |

**It failed.** Of Wigman's 41 testable words, the model linked only four to any of the Greek words: *calx* and *lapis* (both then sorted as plain loans), *lilium* (in the leftover) and *merula* (with a wrong partner). In section 35, with the same Greek list, it linked 19.

**Why the difference, and what it says about sections 35 and 46.** The model sets how readily it accepts a link from the two lists it is given. When both are a specialist's short lists, a large share of the possible pairs are real, the model learns that, and accepts pairs like *cupressus* and κυπάρισσος. When the Latin side is three thousand ordinary words, real pairs are rare, the model becomes strict, and the same pairs fall below one half. So the strong evidence in sections 35 and 46 came from giving the model two lists that a specialist had already narrowed to the right words. It measures that his two lists fit each other; it is not a detector that can be pointed at a whole vocabulary.

The leftover of 59 words again holds a few pairs of the kind looked for (*scintilla* and σπινθήρ, *resina* and ῥητίνη, *silex* and χάλιξ, *ilex* and σμῖλαξ, *belua* and πέλωρ, *laridum* and λαρινός) among many that are chance or misfiled.

**On the recheck still owed for sections 16 to 18 (issue #34).** Those sections compared long South Asian lists with Sumerian and Akkadian and found no pair above 1.5, against a level of 8.1 that the reviews have shown was too easy to reach. Filing each word under one meaning removes repeated counting, which can only lower such scores, and a stricter level can only confirm "nothing". No rerun is planned.

## 54. Half-blind ranking (`run_half2.py`)

Section 53 failed because the model turns strict when one list is a whole vocabulary. A ranking has no yes-or-no threshold, so the same half-blind case was run as a ranking: the method of section 45, with the Greek side limited to words of substrate or unknown origin, and without removing Latin words of known Indo-European source, so that de Vaan's dictionary could serve as a check. Committed (fc670e5) before it ran.

3,161 simple Latin words were ranked.

| Check | Result | Needed | Met |
|---|---|---|---|
| E1. Wigman's words with a Greek counterpart rank higher than other words | 39 words; area under the curve .637, p = .002; 4 in the top 100 | area .65, p below .01 | **no** |
| E2. His words without one do not | 34 words; area .562, p = .11 | p above .05 | yes |
| E4. Words without an Indo-European source in de Vaan rank higher than words with one | 120 against 770; area .493, p = .59 | p below .01 | **no** |

**Not met.** Wigman's words again rank somewhat higher than others (p = .002), by about the same margin as in section 45 and again short of the bar. Narrowing the Greek side to the right layer did not sharpen the ranking.

The list of ranks shows why there is a ceiling. For about ten of Wigman's 39 words the method finds the Greek word he names, and those rank in the top few hundred: *ardea* (12th), *caupo*, *cantherius*, *tamarix*, *malva*, *lilium*, *pirum*, *hirundo*, *funda*. For the rest it settles on some other Greek word of the same meaning, because the true counterpart is too unlike in sound (*ficus* and σῦκον, *plumbum* and μόλυβδος, *laurus* and δάφνη), is filed under a different meaning, or is not in the Greek list at all (*rosa* and ῥόδον, which Wiktionary gives as a loan from Iranian). A method that compares sounds under one fixed table cannot recover pairs that specialists accept on other grounds.

E4 gives the same answer as every earlier check against de Vaan: words that merely lack an Indo-European etymology do not behave differently from the rest.

**Sum of the half-blind and blind runs (sections 42 to 45, 53, 54).** In six designs, Wigman's words stood out from ordinary Latin words in the four that could measure it, each time at about p = .001 to .05 and each time too weakly to give a usable list. No design found anything in the words nobody had marked.

## 55. The working part as a tool (`check_lists.py`)

After sections 34 to 54 the line between what works and what does not is clear enough to package the working side. `src/check_lists.py` takes a short list A, a list B from another language and a pool of ordinary words of A's language, all as plain tables of word and English meaning. It files each word under one meaning, scores A against B, scores 40 random lists of A's size from the pool the same way, and calls A supported only if it is above all 40. It also lists the linked word pairs.

As a check that the tool does what the earlier scripts did, the lists of section 46 were written out as plain tables and run through it:

| List A | List B | Evidence | Highest of 40 random lists | Supported | Word pairs linked |
|---|---|---|---|---|---|
| Wigman's Latin words (105 with a usable meaning) | Greek words of unknown origin (1,613) | 28.8 | 2.8 | yes | 22 |
| His words without a Greek counterpart (41) | same | 0.7 | 3.4 | no | 1 |

The verdicts match section 46. The figures differ somewhat (22.8 there) because the random lists are drawn anew and the tool takes verbs as well as nouns from the Latin dictionary entries of those words.

This is a check that the tool runs, not a new test: the lists are the ones the method has been tried on six times. The tables themselves are not in the repository, since their meanings are taken from the two dictionaries.

## 56. A fresh language pair: the old layer of Romanian, and Albanian (`run_romanian.py`)

Everything on lost languages so far rested on one pair of lists, Latin and Greek, looked at many times. This run uses a pair the project had never touched.

Romanian has a well-known layer of words with no Latin or Slavic source that have counterparts in Albanian. Whether Romanian took them from an early form of Albanian or both languages took them from a lost Balkan language is an old dispute. The World Loanword Database labels such Romanian words "Albanian" or "Unidentified".

- **Lists under test:** Romanian words by the database's label: Albanian (37 words), Unidentified (15), and as checks Hungarian (36) and Turkish (41).
- **Compared with:** the whole Albanian word list of the survey, 1,977 words, with no marks.
- **Chance level:** 40 random lists of the same size from Romanian words with no sign of borrowing.

The script, goals and rule were committed (4abc5e8) before it ran, and nothing was restarted.

| Romanian list | Evidence | Random lists: median | Random lists: highest | At or above | Supported | Expected | Met |
|---|---|---|---|---|---|---|---|
| Labelled Albanian (37) | 27.0 | 2.2 | 12.9 | 0 | yes | yes | yes |
| Hungarian loans (36) | 0.8 | 3.0 | 13.6 | 30 | no | no | yes |
| Turkish loans (41) | 30.4 | 1.5 | 14.6 | 0 | yes | yes | yes |
| Unidentified source (15) | 0.0 | 1.3 | 8.8 | 38 | no | question | |

**All three goals met, on data seen for the first time.**

- **The old layer is found.** From the two vocabularies alone the method links *măgar* and *magar* (donkey), *brad* and *bredh* (fir), *gard* and *gardh* (fence), *cătun* and *katund* (village), *buză* and *buzë* (lip), *vatră* and *vatër* (hearth), *mânz* and *mëz* (foal), *țap* and *cjap* (he-goat), *brâu* and *brez* (belt), *broască*, *fluture*, *cursă*.
- **The controls behave.** Hungarian loans, which Albanian does not share, give nothing. Turkish loans, which both languages took from Ottoman Turkish, pass.
- **The random lists are not near zero here.** Ordinary Romanian words reach up to 13 against Albanian, because both languages are full of Latin. The marked lists clear that by a factor of two. Under the old fixed level of 8.1 random lists would have "passed".
- **The fifteen words of unidentified source show nothing**, with no linked pair. Fifteen is below what section 50 found reliable, so this says little either way.

**What this adds, and what it does not.**

- It is a second language pair in which a specialist's short list, set against an unmarked whole vocabulary, is confirmed, with a negative control made of real loans. Until now that had been shown once for a known source (Turner's Dravidian words, section 49) and never on fresh data for a disputed one.
- Like Turner's list, these words were labelled partly because they resemble Albanian words. The run shows the method sees what the specialist saw.
- It does not decide the old dispute. A word that Romanian took from early Albanian and a word that both took from a lost language look the same to this method, as section 36 found for Latin and Greek.
- The shared Turkish layer passing is a reminder of the other reading of any "supported": a common donor that is perfectly well known.

## 57. Blind search on the fresh pair: two near misses (`run_romanian2.py`)

Section 56 checked a specialist's list. Here no list is given. The method gets the whole Romanian vocabulary (2,260 words), the whole Albanian list, and survey lists of twelve languages Romanian is known to have taken words from (Latin, Italian, French, four Slavic languages, a Turkic one, two stages of Greek, Hungarian, German). The database's source labels are used only afterwards.

- **Step 1:** set aside every Romanian word that some known source explains (a word of the same meaning that is closer than chance allows, p at most .05). 1,545 words go.
- **Step 2:** rank the rest by how unlikely their best Albanian match is by chance. 452 words have an Albanian word of the same meaning and are ranked.

Committed (7e516ee) before it ran; the first start failed on an import before anything was computed, which was fixed in 0a62eb4.

| Check | Result | Needed | Met |
|---|---|---|---|
| E1. Words labelled Albanian rank higher than the others | 16 words; area under the curve .747, p = .0004 | area .75, p below .01 | **no, by .003** |
| E2. Albanian or Unidentified labels among the 20 top-ranked | 7 | 8 | **no, by one** |
| E3. Hungarian-labelled words do not rank high | only 2 remain | at least 10 to test | not testable |

**By the bars set beforehand this is a miss on both counts, each by the smallest margin.** It is reported as a miss.

What the ranking looks like all the same: seven of the top twenty words are from the layer being looked for (*mânz*, *vatră*, *buză*, *brad*, *cătun*, *cioară*, *cursă*, with *ceafă* at 23rd), where one in thirty of the ranked words is. That is by far the best outcome of any blind run in this project. It is also what one would hope to see if the approach is sound: here the unmarked partner, Albanian, really holds the counterparts, and they are close in sound.

**The step that loses most is the first one.** Of the 42 words labelled Albanian, 22 were set aside as "explained" before ranking, by ten different sources. With twelve source lists and a cut at .05 for each, a word has a fair chance of being "explained" by accident. Some of these may be right (a few of the words are also found in Slavic languages), but losing half the target is too much.

**What would be a fair next test.** A stricter cut for "explained" that allows for the number of sources is the obvious repair, but trying it on these same words would be a second look at them. It should be fixed first and tried on a pair not yet used.

## 58. The repaired blind search on two pairs never used before: both pass (`run_blindpair.py`)

Section 57 narrowly missed, and lost half its target because a word could be "explained" by any of twelve sources at a cut of .05 each. The repair was fixed before anything else was run: a word counts as explained only if its chance value is at most .05 divided by the number of source lists. To avoid a second look at the same words, the repaired search was tried on two pairs the project had not used.

| | Recipient (labels used only afterwards) | Unmarked partner | Known sources given |
|---|---|---|---|
| 1 | Selice Romani | Hungarian | 10: four Slavic languages, two stages of Greek, Persian, German, Romanian |
| 2 | Lower Sorbian | German | 8: six Slavic languages (Sorbian's relatives), Latin, French |

The method is told nothing about which words belong to which layer. It sets aside the words a known source explains, ranks the rest by their fit to the partner, and only then are the database's labels laid over the ranking. Script and checks were committed (fbf71df) before the run; nothing was restarted.

| Pair | Words | Set aside as explained | Ranked | Target among the ranked | E1: area under the curve (needed .75, p below .01) | E2: target in the top 20 (needed: above its share, p below .01) | Met |
|---|---|---|---|---|---|---|---|
| Selice Romani, Hungarian | 1,618 | 279 | 1,156 | 49% | .834, p below 1e-80 | 19 of 20, p = .00001 | both |
| Lower Sorbian, German | 1,760 | 948 | 582 | 21% | .794, p below 1e-20 | 17 of 20, p below 1e-8 | both |

**Both pairs pass both checks.** This is the first blind search in the project to pass rules fixed beforehand, and it does so twice on data seen for the first time.

For Lower Sorbian the first step does real work: more than half the vocabulary is set aside because a related Slavic language explains it, and what rises to the top of the remainder is the German layer (*festunga*, *grosfoter*, *hengist*, *štunda*, *towzynt*, *lunga*, *klejd*). Three of the top twenty carry no German label in the database (*enkelsyn*, *štifsyn*, *štifmać*) and look German all the same, which suggests the labels are incomplete and not that the ranking erred.

**Romanian and Albanian again, as a second look that does not count.** With the repaired cut only 4 of the 42 Albanian-labelled words are set aside (22 before). The area is .737, still under .75; 8 of the top 20 are from the layer, against a share of 3% (p below 1e-6).

**What this shows, and its limits.**

- The blind recipe works: set aside what known sources explain, then rank what is left against the other language. It works where the other language really holds the counterparts and they are close in sound.
- In both pairs the partner is a living, well-known donor, and the layer is large (a fifth to a half of the ranked words). That is why the answer could be checked, and it is also the easy case.
- A lost language is harder in two ways that sections 42 to 54 ran into. The "partner" is then another recipient, so both sides have reshaped the words; and the layer is a few dozen words in thousands. Romanian and Albanian (3% of the ranked words, area .74) sit between the two.
- So the line can now be drawn more exactly than "it can only check a specialist's list". Unaided, the method finds a layer shared with another language when that layer is a good share of the vocabulary and the words are still close. It has not yet done so for a thin, old layer.

## 59. The lost-donor case built from known material: the top of the list is right, but both goals were missed (`run_withheld.py`, `run_withheld2.py`)

In section 58 the partner was the donor itself. With a lost language the donor is gone and the only witnesses are other languages that borrowed from it. That case can be built with a known answer: take two unrelated languages that both borrowed from the same donor, withhold the donor and all its relatives, and give the search nothing but the two vocabularies. It ranks one language's words by their fit to the other's word for the same meaning. The labels are laid over the ranking afterwards. Both scripts were committed with their goals before running (5af9cc1, 9a5692c); nothing was restarted.

**First test: the checks of section 58, six fresh runs with Spanish withheld. Goal (5 of 6 meet both checks): missed, 1 of 6.**

| Ranked language, against | Spanish share of ranked words | Area under the curve (needed .75) | Spanish in the top 20 | Both met |
|---|---|---|---|---|
| Yaqui, Otomi | 26% | .619 | 20 | no |
| Otomi, Yaqui | 10% | .723 | 19 | no |
| Wichí, Mapudungun | 12% | .754 | 20 | yes |
| Mapudungun, Wichí | 17% | .636 | 19 | no |
| Imbabura Quechua, Q'eqchi' | 29% | .601 | 19 | no |
| Q'eqchi', Imbabura Quechua | 9% | .744 | 18 | no |

The top-20 check passed in all six runs, and in the four harder runs reported apart (Swahili and Hausa with Arabic withheld: 16 and 15 of 20; Vietnamese and Japanese with Chinese withheld: 14 and 12). The area check failed in five of six. The reason is visible in the counts: the two languages borrowed different words. Of Yaqui's 410 Spanish words only 141 have a Spanish word for the same meaning in Otomi, and the rest cannot rank high whatever the method does. The area check asks for all of the donor's words; two witnesses only share part of them. That is a real limit of the design, and the rule fixed beforehand counts it as a miss.

**Second test: is the list the search hands over reliable? Goal (4 of 5 fresh runs): missed, 1 of 5.** The list rule was fixed before running: the words whose chance value passes the Benjamini-Hochberg rule at 10 percent. Checks: at least 10 words, at least 80 percent of them from the withheld donor.

| Ranked language, against (withheld) | List | From the donor | Other loan label | No label | Met |
|---|---|---|---|---|---|
| Sakha, Ket (Russian) | 22 | 19 (86%) | 0 | 3 | yes |
| Ket, Sakha (Russian) | 0 | | | | no |
| Kildin Saami, Bezhta (Russian) | 65 | 51 (78%) | 4 | 10 | no |
| Bezhta, Kildin Saami (Russian) | 71 | 47 (66%) | 10 | 14 | no |
| Zinacantán Tzotzil, Kalina (Spanish) | 0 | | | | no |

Three kinds of failure, each different:

- **Empty lists (Ket, Tzotzil).** The chance value is a rank among the partner's words, so it cannot go below about one in a thousand, and the list rule then needs several words tied at that floor. Where the two languages share few borrowed meanings the rule lists nothing, though 100 and 191 donor words were there to find. This is a fault in the chance value, not in the data.
- **Other shared sources (Bezhta).** Ten listed words carry Georgian or Avar labels (*pʼaltʼo*, *tammako*, *markʼa*). The search finds words the two languages share; it cannot say that they come from one donor. Swahili and Hausa show the same more strongly in the second look: half their list is English.
- **Near miss (Kildin Saami, 78%).** Several unlabelled words on the list are Russian compounds the database did not label (*mašɨnanomʲer*).

**Second look, not counted:** the same list rule on the six Spanish runs of the first test gives lists of 56 to 108 words, 85 to 92 percent Spanish, in all six. On the harder runs: Swahili 45%, Hausa 42%, Vietnamese 72% (18 words), Japanese no list.

**Reading.** With the donor withheld and only two borrowers as witnesses, the method does produce words of the withheld donor at the top of its ranking in every one of fifteen runs. It does not yet meet a rule fixed beforehand, for two repairable reasons and one that is not: the chance value has a floor (repairable: a finer null), the list mixes every shared source (repairable only with a third witness or knowledge of the other sources, which section 58's first step supplies), and two witnesses never share more than part of the donor's words (not repairable; more witnesses help).

## 60. Two repairs to the lost-donor search: the finer chance value helps, the third witness does not; goal missed again (`run_withheld3.py`)

Section 59 named two repairs. Both were fixed and committed (fe7d4cd) before running. Repair 1 replaces the rank-based chance value, which could not go below about one in a thousand, with an exponential tail fitted to the top tenth of each word's scores against other meanings. Repair 2 judges each word against two other borrowers at once and requires it to fit both (combined value: the larger of the two, squared). The list rule and the 80 percent bar are those of section 59, plus a calibration check: with the witnesses' meanings shuffled the list must hold at most 5 words. The languages are those of section 59, in pairings not scored before.

**Goal (9 of 11 runs meet all checks): missed, 6 of 11.**

| Ranked language, against two witnesses (withheld) | List | From the donor | Shuffled list | Met | Single-witness lists, not counted |
|---|---|---|---|---|---|
| Yaqui, Wichí + Q'eqchi' (Spanish) | 82 | 82% | 0 | yes | 114 at 89%, 103 at 92% |
| Otomi, Mapudungun + Imbabura Quechua | 66 | 62% | 0 | no | 33 at 97%, 81 at 88% |
| Wichí, Otomi + Tzotzil | 39 | 85% | 0 | yes | 48 at 92%, 59 at 88% |
| Mapudungun, Yaqui + Q'eqchi' | 68 | 88% | 0 | yes | 85 at 95%, 52 at 94% |
| Imbabura Quechua, Tzotzil + Wichí | 51 | 82% | 0 | yes | 69 at 96%, 72 at 90% |
| Q'eqchi', Mapudungun + Yaqui | 77 | 77% | 0 | no | 48 at 98%, 106 at 88% |
| Tzotzil, Otomi + Imbabura Quechua | 58 | 84% | 0 | yes | 58 at 86%, 73 at 90% |
| Sakha, Kildin Saami + Bezhta (Russian) | 60 | 93% | 0 | yes | 75 at 96%, 76 at 88% |
| Ket, Kildin Saami + Bezhta | 11 | 64% | 0 | no | none, none |
| Kildin Saami, Sakha + Ket | 27 | 67% | 0 | no | 87 at 77%, 6 at 100% |
| Bezhta, Sakha + Ket | 20 | 55% | 0 | no | 71 at 77%, 4 at 50% |

Harder set, apart (Arabic withheld): Swahili 82 words at 57%, Tarifiyt Berber 55 at 75%. The words that are not Arabic are mostly English, French and Spanish loans: a second shared source, as expected.

**What the run shows.**

- **The calibration check passed in all thirteen runs** (no word listed with shuffled meanings). The new chance value does not invent matches.
- **Repair 1 did what it was for.** The single-witness lists, which section 59 could not always make, now exist in 20 of 22 cases, and in all fourteen Spanish cases they are 86 to 98 percent from the donor. These were printed alongside and do not count; they have been seen now and cannot serve as a test.
- **Repair 2 made the lists worse, not better.** In every Spanish run the two-witness list is less pure than either single-witness list. The words it adds carry no loan label and are short native words (*ha*, *ka*, *tʼo*, *misi*). Requiring a moderate fit to both witnesses and squaring the value lets in words that resemble their counterparts weakly in two places; the squaring assumes the two values are independent, and for real meanings they are evidently not (nursery words and sound-imitating words resemble each other across unrelated languages). The shuffled check cannot catch this because shuffling removes the meaning link.
- **Ket remains out of reach:** 95 Russian words, almost none recovered with any witness.
- **A second shared source is not removed by a third witness** when that source is as widespread as the first (Georgian and Avar in Bezhta drop out with distant witnesses only partly; English in Africa not at all).

So the state of the lost-donor case is: one witness with the finer chance value gives lists that looked 86 to 98 percent right on Spanish, but that was not the counted check; the counted checks of sections 59 and 60 were all missed. The single-witness rule has to be tested as its own frozen rule on pairings not yet scored, of which few are left in this database.

## 61. The single-witness lost-donor search as its own frozen rule: 10 of 14, one short of the goal (`run_withheld4.py`)

Section 60 saw, beside its counted check, that one other borrower with the finer chance value gave mostly correct lists. Here that is the counted check, with nothing changed, on pairings of unrelated borrowers that no earlier section had scored. Rules committed first (9f6320e); no restart. Checks per run: a list of at least 10 words, at least 80 percent from the withheld donor, and at most 5 words listed when the witness's meanings are shuffled.

**Goal (11 of 14 runs): missed, 10 of 14.**

| Pairing (withheld donor) | One direction: list, from the donor | Other direction | Met |
|---|---|---|---|
| Yaqui, Imbabura Quechua (Spanish) | 126, 90% | 115, 94% | both |
| Yaqui, Zinacantán Tzotzil | 88, 92% | 90, 87% | both |
| Otomi, Q'eqchi' | 55, 98% | 63, 90% | both |
| Wichí, Q'eqchi' | 47, 100% | 53, 91% | both |
| Mapudungun, Zinacantán Tzotzil | 44, 98% | 50, 94% | both |
| Mapudungun, Imbabura Quechua | 118, 75% | 109, 78% | neither |
| Ceq Wong, Malagasy (Malay) | 5, 80% | 8, 25% | neither |

The shuffled check passed in all eighteen runs (no word listed).

- **Ten of twelve Spanish runs pass**, with lists of 44 to 126 words that are 87 to 100 percent Spanish loans, found with Spanish and every Romance language withheld.
- **Mapudungun and Quechua fail for a reason that is not an error of matching.** Mapudungun borrowed from Quechua directly; 13 of its listed words carry Quechua or Aymara labels (*mɨski*, *ɲaɲa*, *antɨ*), and their counterparts on the Quechua side are native words with no label. The search found a real second contact. It cannot tell that contact from the withheld donor, as section 59 already said.
- **Malay fails outright**: 5 and 8 words listed out of 355 and 84. The Malay words in Malagasy are a thousand years old and reshaped; in Ceq Wong they are recent. The harder set, reported apart, is the same: Archi and Swahili (Arabic) 1 and 4 words, White Hmong and Vietnamese (Chinese) none.

**Where the lost-donor case now stands.** Four frozen tests (sections 59 to 61), four goals missed, the last by one run. What they agree on:

1. For a recent, dense layer the search works with the donor gone: two unrelated borrowers are enough to list dozens of the donor's words at about nine in ten correct, and it does not invent matches.
2. It lists every shared source together and cannot separate them.
3. For old layers, where each borrower has reshaped the words for centuries, it lists almost nothing. That is the case of a truly lost language, and it is the same wall the Latin and Greek runs met in sections 42 to 54: the scorer needs words that are still close in sound, and it has no means of learning the regular sound changes that separate old loans.

## 62. Development, not a test: learning the pair's own sound correspondences does not open up old layers (`adapt.py`, `run_adapt_dev.py`)

Section 61 ended at a wall: old loans are too far apart in sound for a general table. The obvious repair is to learn the regular correspondences of the two languages from the data. `adapt.py` does this with cross-fitting: words of half the meanings whose match already beats chance are aligned, the table is moved towards the aligned sound pairs, and the adjusted table scores only the other half. This was tried openly on pairs already looked at, with three strengths of adjustment, as development. No goal was set and nothing here counts as a test.

| Ranked against (withheld) | General table: list, from donor | Adapted (middle setting) | Shuffled list |
|---|---|---|---|
| Vietnamese, Japanese (Chinese) | 3, 1 | 5, 3 | 0 |
| Japanese, Vietnamese (Chinese) | 3, 1 | 0 | 0 |
| Swahili, Hausa (Arabic) | 41, 22 | 14, 10 | 0 |
| Hausa, Swahili (Arabic) | 62, 31 | 49, 28 | 0 |
| Ket, Sakha (Russian) | 0 | 0 | 0 |
| Yaqui, Otomi (Spanish; recent layer, for comparison) | 97, 90 | 105, 98 | 0 |

No setting lengthened the lists for the old layers; two got shorter. The recent layer gained a little. The reason is in the training counts: about 100 pairs per half pass the entry bar, and at that bar roughly half of them are chance matches, so the table is pulled towards noise as much as towards the real correspondences. Vietnamese and Japanese share 240 meanings with a Chinese word on both sides, and the search lists three: the two readings of the same Chinese word are simply not recognisably alike sound by sound (and tone, which the 38 broad sounds do not carry, does much of the work in Vietnamese).

This idea is set down as not working in this form. It is not taken to a frozen test.

## 63. Old layers: longer lists at stated odds. Lists now exist, but the stated odds do not hold; goal missed, 5 of 13 (`run_candidates.py`)

**A development look first (not a test).** For three failed runs the chance values of the known true pairs were printed. Ket *mora* against Sakha *muora*, both from Russian, gets .0045; *koska* against *kuoska* .0013. A third of Ket's true pairs lie under .01, against 1 in 100 by chance, so the layer is plainly there in bulk. But a nine-in-ten-right list of single words out of 1,200 needs values near 1 in 10,000, and a word of four sounds finds an equally good chance partner among 1,300 words too often for that. This is a limit of information in short words and no table can lift it.

**The frozen test.** If single words cannot be near-certain, the honest product for an old layer is a longer list at lower, stated odds. Rule, committed before running (d7b6d72): the same search, list cut by the Benjamini-Hochberg rule at 50 percent, which claims the list is at least half right. Checks per run: at least 20 words; at least 40 percent from the withheld donor (the claim, with ten points of slack); fewer than 10 words listed when meanings are shuffled. Runs: the thirteen old-layer and thin-witness runs that gave no usable list before.

**Goal (9 of 13): missed, 5 of 13.**

| Ranked against (withheld) | List | From the donor | Any loan label | Shuffled list | Met |
|---|---|---|---|---|---|
| Ket, Sakha (Russian) | 92 | 35% | 38% | 0 | no |
| Sakha, Ket | 77 | 47% | 65% | 0 | yes |
| Vietnamese, Japanese (Chinese) | 221 | 52% | 59% | 0 | yes |
| Japanese, Vietnamese | 209 | 54% | 66% | 0 | yes |
| Malagasy, Ceq Wong (Malay) | 110 | 14% | 35% | 0 | no |
| Ceq Wong, Malagasy | 103 | 58% | 59% | 0 | yes |
| Archi, Swahili (Arabic) | 93 | 9% | 37% | 0 | no |
| Swahili, Archi | 75 | 36% | 63% | 0 | no |
| White Hmong, Vietnamese (Chinese) | 95 | 24% | 37% | 0 | no |
| Vietnamese, White Hmong | 10 | 40% | 70% | 0 | no |
| Kanuri, Tarifiyt Berber (Arabic) | 159 | 22% | 45% | 0 | no |
| Tarifiyt Berber, Kanuri | 178 | 53% | 65% | 0 | yes |
| Zinacantán Tzotzil, Kalina (Spanish) | 92 | 36% | 38% | 12 | no |

- **Lists now exist where there were none.** Vietnamese against Japanese went from 3 words to 221, of which 115 are Chinese loans, with Chinese and every Chinese language withheld. Twelve of thirteen runs give 75 words or more.
- **The claim "at least half right" holds in only five runs** if "right" means the withheld donor, and in six if any labelled loan counts. Where it fails, the list holds other shared sources (Russian and English words in Archi and Swahili) and many unlabelled short words.
- **The shuffled check failed once** (Tzotzil against Kalina, 12 words). At this loose level the chance value is no longer safely calibrated for every pair.
- The pattern across directions is consistent: the run passes when the ranked language has the larger share of donor words (Sakha, Ceq Wong, Tarifiyt, both Chinese borrowers) and fails when the donor's words are few among many (Archi 60 of 1,216, Malagasy 84 of 1,032, Ket 100 of 1,177).

So the old-layer case moves from "nothing" to "a long candidate list that is a third to a half right, with odds the method cannot yet state reliably". That is material a specialist could sift, and it is not a result the method can vouch for by itself.

## 64. Comparing like with like (word class): little changes; goal missed, 5 of 12, split cleanly by donor (`run_class.py`)

Section 63's lists held many unlabelled native words although shuffling meanings listed nothing. One explanation was that a verb is compared with a verb for the same meaning while its chance value is taken against all words, mostly nouns, so shared verb shapes inflate the match. The repair, committed before running (cc6ffbb): take each word's chance value against the witness's words of the same word class, and shuffle inside the class. It was tried with the strict list rule of section 61 on twelve runs of pairings never scored.

**Goal (9 of 12): missed, 5 of 12.**

| Ranked against (withheld) | Donor words among ranked | List | From the donor | Met | Old chance value, not counted |
|---|---|---|---|---|---|
| Archi, Sakha (Russian) | 54 of 1,170 | 32 | 84% | yes | 29, 86% |
| Sakha, Archi | 241 | 32 | 88% | yes | 31, 94% |
| Archi, Kildin Saami (Russian) | 59 of 1,207 | 33 | 85% | yes | 31, 84% |
| Kildin Saami, Archi | 184 | 29 | 93% | yes | 31, 87% |
| Swahili, Japanese (English) | 77 | 15 | 87% | yes | 8, 100% |
| Japanese, Swahili | 115 | 0 | | no | 0 |
| Hawaiian, Japanese (English) | 176 | 1 | | no | 1 |
| Japanese, Hawaiian | 116 | 0 | | no | 0 |
| Hawaiian, Hausa (English) | 157 | 0 | | no | 3 |
| Hausa, Hawaiian | 91 | 0 | | no | 0 |
| Hawaiian, Swahili (English) | 163 | 0 | | no | 0 |
| Swahili, Hawaiian | 74 | 0 | | no | 1 |

- **The word-class repair is not the answer.** New and old lists are nearly the same in every run. The explanation it rested on is not supported as the main cause, and the repair is not kept.
- **All four Russian runs pass, including a thin layer.** Archi has 54 to 59 Russian words among about 1,200, under 5 percent, and with Russian withheld the search lists about 30 words at 84 to 85 percent right. This is the first counted pass on a layer that thin.
- **Hawaiian defeats the search.** English words in Hawaiian are rebuilt to fit eight consonants and open syllables; no list of any use comes out in six runs. Japanese behaves alike. This is the reshaping problem of old layers appearing in a recent one: what matters is how far the borrower has rebuilt the word, not how long ago.

**The lost-donor case after six frozen tests (sections 59 to 64).** No goal was met. Counting runs of the single-witness search with the strict list rule by donor: Spanish 10 of 12, Russian 4 of 4 in this section (1 of 4 in section 59 with the coarser chance value), Malay 0 of 2, English through Hawaiian or Japanese 1 of 8. The method lists a withheld donor's words reliably when the borrowers kept them close to their source, down to a layer of 5 percent, and fails when either borrower rebuilds words heavily.

## 65. What the lost-donor search reliably is: a finder of borrowed words. One goal missed, then one met on 841 runs (`run_reliable.py`, `run_loanfinder.py`)

**First a miss.** `run_reliable.py` (rules committed first, 2383aea) asked whether the search is at least right when it speaks: over the 36 pairings left that share a donor, of the runs that list 10 words or more, are 80 percent of them 80 percent right, where "right" meant a donor the witness is also labelled with? **No: 7 of 14.** The other two checks passed (14 of 36 runs gave a list; no run listed more than 5 words with shuffled meanings). In 14 of the 22 remaining runs the list was empty; the search stayed silent on Hawaiian, Japanese, Oroqen and White Hmong pairings.

**What the "wrong" words were.** Looking at them afterwards: Tarifiyt Berber *plastik* and *tiliβizyun*, labelled French, matched against Spanish loans in American languages; Archi *radio* and *bank*, labelled Russian, matched against Tarifiyt. Of the 299 words listed in those 14 runs, 286 carry a loan label of some kind. The lists were lists of borrowed words; what failed was naming one source for them. That count was made after the fact and proves nothing by itself.

**The same claim as a frozen test.** `run_loanfinder.py` (committed first, 7fdaf27; no restart): the unchanged search on every ordered pairing of the database not yet scored, 841 runs, with no shared donor required. Indo-European languages and creoles are left out, the two languages are in different families, and the ranked language is not a donor of the witness. Most of these pairs share nothing, and there the right answer is an empty list.

| Check | Needed | Result |
|---|---|---|
| W1 listed words, pooled, that carry a loan label | 90% | **92.5%** (2,317 of 2,504) |
| (recount by unique word, section 73) | | 87.9% (1,237 of 1,408) |
| W2 runs with 10 words or more whose list is 80% or more labelled loans | 80% | **94%** (77 of 82) |
| W3 runs with 10 words or more | 20 | **82** |

**Goal met.** For comparison, labelled loans are 24 percent of the ranked words on average. 556 of the 841 runs listed nothing. 22 of the 31 ranked languages gave a list of 10 or more against some witness.

Two of the five lists that fell under 80 percent are Hup against Otomi and against Wichí. The "unlabelled" Hup words are *cerveca*, *kwadru*, *tedevicãw*, *podicija*, *ʔacuka*: plainly Portuguese (cerveja, quadro, televisão, polícia, açúcar), which the database had not labelled. There the search found borrowed words the reference list lacks, and the check counted them against it, as the rule fixed beforehand said it would.

**What this is and is not.**

- Given two unrelated languages and nothing else, the search lists words of the first that are borrowed, at better than nine in ten, and lists nothing where there is nothing shared. It needs no donor, no source lists and no labels.
- It does not say where the words came from. Two languages on different continents share *radio* and *bank* without sharing a donor in any useful sense. Section 58's first step (setting aside what known sources explain) is what turns "borrowed" into "borrowed from something unknown".
- The words it finds are those both languages kept close to the source: mostly recent layers. Sections 61 to 64 stand: old, reshaped layers yield only long uncertain candidate lists.
- "Carries a loan label" is the database's judgement, and unlabelled words counted as errors.

## 66. Joining the two steps, "borrowed" and "not from a known source": the lists become clean but short; two goals missed (`run_unknown.py`, `run_unknown2.py`)

Section 65 finds borrowed words without saying from where; section 58 sets aside what known sources explain. Joined, they are the search a lost-language study needs: the ranked language's vocabulary, one other borrower as witness, and word lists of the sources already known. The donor to be found is withheld everywhere. Languages that themselves borrowed heavily from the withheld donor (Persian, Avar and others) were not given as known sources; that was decided before running.

**First run (rules committed first, 6a7ee6b). Goal 7 of 10 runs with 10 words or more at 80 percent from the withheld donor: missed, 3 of 10.** The set-aside step barely changed the lists. Swahili against Hausa stayed at 56 percent Arabic, and the words spoiling it were *reɗio*, *ɓenki*, *televišeni*: English, with English given as a known source.

**Why, checked afterwards.** The survey lists used for known sources hold none of the database's 58 "Modern world" meanings and only 40 to 60 percent of several other fields. Those words were never compared with English at all. "Not explained" was being read where the truth was "not checked".

**Second run, with that repaired (committed first, db099d0):** a word is searched only if its meaning is present in at least one known-source list. Same ranked languages and known sources, each against a witness not used with it before. The goal was put in the form section 65 argued for: of the runs that list 10 words or more, 80 percent are 80 percent from the withheld donor (J1), and at least 4 of the 10 runs give such a list (J2).

| Ranked against (withheld; known sources given) | List | From the withheld donor | Without the set-aside step, not counted |
|---|---|---|---|
| Swahili, Kanuri (Arabic; English, Portuguese) | 15 | 14 | 35 at 66% |
| Tarifiyt Berber, Archi (Arabic; Spanish, French, Latin) | 13 | 13 | 22 at 91% |
| Kanuri, Swahili (Arabic; English, French, Hausa) | 9 | 7 | 49 at 47% |
| Kildin Saami, Archi (Russian; Finnish, Estonian, Swedish, Danish) | 8 | 7 | 31 at 87% |
| Kildin Saami, Ket | 3 | 3 | 6 |
| Hausa, Tarifiyt Berber (Arabic; English, French) | 1 | 1 | 20 at 50% |
| four further runs | 0 | | 1 to 4 words |

**J1 met (2 of 2), J2 missed (2 lists of 10 or more, 4 needed). Goal missed.**

- **The joined search does what it was built for.** Pooled over the ten runs it lists 49 words, and 45 are from the withheld donor (92 percent); only 2 carry another source's label. Without the set-aside step the same runs gave lists that were 47 to 91 percent from the donor. Swahili against Kanuri went from 66 to 93 percent, Kanuri against Swahili from 47 to 78.
- **The price is length.** Borrowed words cluster in exactly the meanings the known-source lists lack (recent loans name recent things), so requiring a check removes most of what could be listed. Kildin Saami against Archi fell from 31 words to 8.
- The limit here is the reference lists, not the scoring: with known-source vocabularies that cover the same meanings as the ranked language, the check would not cost these words. No such lists are available in this environment for Spanish, French, Russian or Portuguese.

## 67. The joined search with known-source vocabularies that cover the same meanings: goal missed, and the reason is the old-layer limit again (`run_unknown3.py`)

Section 66 blamed thin reference lists. The loanword database holds full vocabularies, on the same meaning list and in sounds, for English and Hausa, which are known sources of several of its other languages. With those as the known sources nearly every word can be checked (1,746 of 1,805 Swahili words, against 1,600 before). Rules committed first (38df6c6); same checks as the second run of section 66.

| Ranked against (withheld; known) | Set aside | List | From the withheld donor | Without the set-aside step, not counted |
|---|---|---|---|---|
| Hausa, Swahili (Arabic; English) | 178 | 19 | 18 | 62 at 50% |
| Swahili, Kanuri (Arabic; English) | 209 | 23 | 20 | 35 at 66% |
| Hausa, Tarifiyt Berber (Arabic; English) | 178 | 13 | 7 | 20 at 50% |
| Swahili, Hausa (Arabic; English) | 209 | 3 | 3 | 41 at 54% |
| Vietnamese, Japanese (Chinese; English) | 104 | 1 | 1 | 3 |
| Kanuri, Swahili; Kanuri, Tarifiyt Berber (Arabic; English, Hausa) | 352 | 0 | | 49 at 47%; 0 |
| Japanese, Vietnamese (Chinese; English) | 226 | 0 | | 3 |

**J1 missed (2 of 3 lists of 10 or more are 80 percent right), J2 missed (3 such lists, 4 needed). Goal missed.**

- Where a list comes out it is clean when the known sources are complete: 18 of 19 and 20 of 23. Hausa against Tarifiyt fails because French, a known source of both, could not be given (no French vocabulary on this meaning list); its wrong words are *kuršet*, *farmii*, *turnabis*.
- **The surprise is how many lists vanished.** Swahili against Hausa falls from 41 words to 3, although only 2 more Arabic words were set aside than before. The cause is in how the list rule works: it admits words in proportion to how many strong matches there are. The English words, near-identical in both languages, were the strong matches; the Arabic words rode in behind them with chance values near .002, which by themselves are not enough among 1,500 words. Take the English words away and the Arabic words no longer clear the bar.
- So the earlier Swahili and Hausa lists were being carried by their recent English layer. The Arabic layer, several centuries old and reshaped in both languages, is the old-layer case of sections 61 to 63: visible in bulk, not word by word.
- Kanuri shows the other cost: with Hausa as a known source, 82 of its Arabic words are set aside, because Hausa carries the same Arabic words. A known source that itself borrowed from the unknown one hides it. That was foreseen for Persian and Avar in section 66 and happened here with Hausa.

**The joined search, summed up over sections 66 and 67.** Counting the 18 runs in which every listed word had been checked against a known source (the second run of section 66 and this section): 108 words listed, 94 from the withheld donor (87 percent); leaving out the one run where a known source could not be given, 87 of 95 (92 percent). It lists few, because what remains after the known sources are removed is the older layer, and older layers are beyond single-word certainty.

## 68. Old layers in bulk: the search can tell that an unexplained shared layer is there. Goal met, 8 of 10 detected and 0 of 10 false alarms (`run_bulk.py`)

Sections 61 to 67 kept arriving at the same place: for an old layer no single word is certain, but the layer shows in bulk. Whether a layer from an unknown source exists at all is the first question about a lost language, and it can be put with known answers. Rules committed first (ca42339); no restart.

**Procedure.** The ranked language, one witness, and English as the known source in every run. Words English explains are removed. The statistic is the number of remaining words whose chance value against the witness is at most .01. It is compared with the same count under 20 shuffles of the witness's meanings. A layer is detected if the real count exceeds all 20 and lies more than 4 of their standard deviations above their mean.

**Positives:** old shared layers from a withheld donor, the very runs where no usable list could be made.

| Ranked against (withheld) | Real count | Shuffled: mean, highest | Detected | Excess at .05 | True shared words kept |
|---|---|---|---|---|---|
| Swahili, Hausa (Arabic) | 60 | 11.9, 17 | yes | 82 | 108 |
| Hausa, Swahili | 59 | 13.8, 22 | yes | 86 | 103 |
| Kanuri, Swahili | 62 | 12.3, 18 | yes | 81 | 107 |
| Swahili, Kanuri | 63 | 13.4, 20 | yes | 83 | 104 |
| Archi, Swahili | 29 | 10.5, 18 | yes | 28 | 29 |
| Swahili, Archi | 35 | 12.8, 21 | yes | 46 | 34 |
| Japanese, Vietnamese (Chinese) | 52 | 15.9, 23 | yes | 74 | 260 |
| Vietnamese, Japanese | 46 | 13.6, 20 | yes | 72 | 230 |
| White Hmong, Vietnamese | 14 | 11.3, 20 | no | 35 | 133 |
| Vietnamese, White Hmong | 14 | 10.0, 16 | no | 34 | 137 |

**Negatives:** unrelated pairs with nothing shared but English and its like: Hawaiian with Hausa and with Swahili, Japanese with Swahili, Takia with Hausa, Gurindji with Swahili, Ket with Hausa, Otomi with Ket, Wichí with Sakha, Mapudungun with Oroqen, Yaqui with Thai. **None detected.** The closest were Gurindji with Swahili and Hawaiian with Hausa, at 2.9 and 2.8 standard deviations against a bar of 4.

**D1 met (8 of 10), D0 met (0 of 10). Goal met.**

- **Swahili and Hausa is the case to look at.** Section 67 could list three Arabic words there. The same data say without doubt that an unexplained shared layer exists: 60 words under .01 where shuffling gives 12, with Arabic and every relative of it withheld and English removed.
- **Archi and Swahili share about thirty Arabic words**, in the Caucasus and in East Africa, out of 1,100 and 1,500. That is detected in both directions.
- **The size can be read off roughly for the Arabic layer** (excess 28 to 86 against 29 to 108 true), and is badly underestimated for Chinese (74 against 260). This was reported, not tested, and should not be relied on.
- **White Hmong and Vietnamese are missed**: about 135 shared Chinese words and no bulk signal. The two borrowed at different periods and both lost most of the syllable; with tone not coded, too little is left to compare.
- Limits. Twenty runs. The positives are pairs that earlier sections had shown to carry some signal in looser lists, which was declared; the negatives were chosen by hand as pairs with nothing shared. "Unexplained" means unexplained by the known source that was given, here English only.

**What the search now amounts to, with the counted results:**

| Question | Answer | Section |
|---|---|---|
| Given two vocabularies and nothing else, which words are borrowed? | Lists at better than nine in ten, silent where nothing is shared | 65 (met, 841 runs) |
| Given the donor's own vocabulary, unmarked: which words came from it? | Ranks them to the top after known sources are set aside | 58 (met, two fresh pairs) |
| Is there a shared layer that no known source explains? | Detected for old layers, no false alarms | 68 (met, 20 runs) |
| Which words belong to that old layer? | Not reliably: clean but very short lists, or long lists a third to a half right | 61, 63, 66, 67 (missed) |

## 69. Which words belong to an old layer: adding evidence over several witnesses. Goal missed, 0 of 7 (`run_many.py`)

The one honest way to get more evidence per word is more witnesses. Each word's chance values against every witness that has its meaning were combined by Fisher's method. So as not to assume the witnesses independent (the fault of section 60), the list was cut by repeating the whole search 20 times with the ranked language's meanings shuffled: the list is the longest top of the real ranking for which shuffled words scoring as high average at most 10 percent of its length. English was removed first as the known source. Rules committed before running (1c77631). Checks: at least 20 words, at least 80 percent from the withheld donor; goal 5 of 7 runs.

| Ranked against (withheld) | List | From the withheld donor | Best single witness, same rule, not counted |
|---|---|---|---|
| Swahili, four witnesses (Arabic) | 75 | 73% | Kanuri 36 at 83%; Tarifiyt 71 at 79% |
| Hausa, three (Arabic) | 40 | 70% | Swahili 40 at 70% |
| Kanuri, three (Arabic) | 35 | 63% | Swahili 39 at 69% |
| Archi, four (Arabic) | 18 | 50% | Tarifiyt 15 at 40% |
| Japanese, two (Chinese) | 1 | | 1 |
| Vietnamese, two (Chinese) | 5 | 80% | Japanese 25 at 88% |
| White Hmong, two (Chinese) | 1 | | 1 |

**No run met both checks.**

- **More witnesses did not buy certainty.** For the three African languages the combined list is about as long and about as pure as the best single witness. The words that are not Arabic are partly other loans (Hausa words in Kanuri, French in Hausa, Avar and Persian in Archi) and partly native words with no label.
- **A witness with nothing to say does harm.** Vietnamese against Japanese alone gives 25 words at 88 percent; adding White Hmong, which shares no recoverable signal with either, cuts that to 5. Adding evidence only helps when every witness carries some.
- **The shuffle-based cut gives longer lists than the formula used before** (Swahili against Hausa: 44 words here, 3 in section 67). Its promise of nine in ten is not kept on the labels (55 to 83 percent for the Arabic lists). Part of that gap is other shared sources, which shuffling cannot see; part is unlabelled words that may or may not be loans.

After this run the question "which words belong to the old layer" has been tried six ways (sections 61, 62, 63, 66, 67, 69) and no frozen goal for it has been met. The best that can be handed over for an old layer remains: a firm statement that the layer exists (section 68), and a candidate list of some dozens of words of which roughly two in three are right.

## 70. The parts that passed, as one tool (`find_layer.py`, `test_find_layer.py`)

After section 69 the tested state of the method is stable enough to be put in one place. `find_layer.py` takes two vocabularies as plain CSV files (columns `form` and `meaning`), optionally the vocabularies of known sources, and gives three answers, each labelled with what stands behind it:

1. **Borrowed words** of the first language (tested, section 65).
2. **Whether a shared layer exists that the known sources do not explain** (tested, section 68).
3. **A candidate list** of the unexplained words (not a tested result; between one-half and four-fifths right for old layers in sections 63 to 69, and marked so in the output).

The file's header also says what the tool cannot do: name the source, list the words of an old reshaped layer with certainty, or see a layer when a "known" source itself borrowed from the unknown one.

`test_find_layer.py` is a software check, not a new scientific test: it writes three known cases out as CSV files and checks that the tool, reading only those files, gives what the earlier sections found. Expectations were written into the test before the tool was first run.

| Case | Expected | Got |
|---|---|---|
| Yaqui with Imbabura Quechua | 50 words or more, 80 percent labelled loans | 126 words, 90 percent |
| Swahili with Hausa, English known | layer detected | detected, 12.4 standard deviations; 44 candidates |
| Otomi with Ket, English known | not detected, fewer than 10 borrowed words | not detected (2.0); 2 words |

All three pass.

## 71. The detector applied to South Asia and Mesopotamia: its controls fail on this material, so no answer may be read (`run_indus_detector.py`)

The question the project began with, put once to the detector that passed in section 68: do South Asian languages share with Akkadian or Elamite a layer of words that Indo-Aryan, Iranian and Arabic do not explain? Eleven ranked languages (five Dravidian, three Munda, Burushaski, Nihali, Sanskrit), known sources removed first, detection as in section 68. Rules and controls committed before running (5ff21a2, renamed in f9a3888; an unused import that stopped the script before it computed anything was removed in 777e3e8).

**Controls, fixed beforehand to decide whether the answers may be read:**

| Control | Needed | Result |
|---|---|---|
| Positive: Tamil, Telugu, Kannada, Kharia, Santali against Sanskrit, nothing removed (they are full of Indo-Aryan words) | 4 of 5 detected | 5 of 5 (18 to 61 standard deviations) |
| Negative: each of the 11 languages against Mapudungun of Chile, known sources removed | at most 1 of 11 detected | **2 of 11** (Kurux 7.3, Telugu 4.1) |

**The negative control fails.** By the rule set beforehand the question runs may not be read as answers.

For the record, what they printed: against Akkadian, 0 of 11 detected; against Elamite, 8 of 11 "detected". The Elamite pairs behind those detections show what is going wrong: *amma* "mother" against Burushaski *mama*, Brahui *ammā*, Kannada *əma*; Elamite *ni* and *nu* (pronouns) against Brahui *nī*, Kannada *n̪in̪u*; *pat* "foot" against Brahui *pād*, which is the Iranian word. These are nursery words, pronouns of two or three sounds, and one known loan that slipped past the known-source lists. They are not a layer.

**Why the detector, sound on the loanword database, is not sound here.** That database gives one or two carefully chosen words per meaning in a uniform transcription. This material has many dialect variants per meaning (so one chance resemblance is counted several times), a witness of under 800 very short words, and meanings assigned by matching glosses. The shuffle keeps none of the first effect: variants of one word stay together under the real meanings and are scattered by the shuffle.

**What can and cannot be said.**
- Nothing new about the Indus question. Earlier sections found no shared layer between South Asia and Mesopotamia with other statistics; this run neither supports nor overturns that.
- A detector that errs towards false alarms found nothing against Akkadian in eleven tries. That is weak agreement with the earlier negative result, not a test of it.
- Before the detector is used on material like this it needs one word per meaning per language (or a shuffle that moves variants together) and a rule for nursery words and pronouns, and then its negative control must pass on this kind of data. That is the next step.

## 72. The detector repaired for dictionary material: controls now hold, and South Asia shows no layer shared with Akkadian or Elamite (`run_indus_detector2.py`)

Section 71's false layers were nursery words, two-sound pronouns and dialect variants counted as separate matches. Three repairs, fixed and committed before running (ea12929), applied to every language alike: one word per meaning (the form most often given), no kinship or function-word meanings, no word under three sounds. Same languages, same known sources, same detection rule. The controls were made stricter, and they, not the question runs, decide whether anything may be read. The repairs were chosen after seeing section 71's Elamite pairs; that is declared.

| Control | Needed | Result |
|---|---|---|
| Positive: Tamil, Telugu, Kannada, Kharia, Santali against Sanskrit, nothing removed | 4 of 5 detected | 5 of 5 (10 to 29 standard deviations) |
| Negative: each of the 11 languages against Mapudungun, Yaqui and Hawaiian, known sources removed | at most 2 of 33 detected | 2 of 33 (Telugu with Mapudungun 4.3; Sanskrit with Yaqui 5.4) |

**Controls hold**, the negative one at its limit. The question runs may be read.

**Question runs: 2 of 22 detected**, both Telugu (against Akkadian 5.6, against Elamite 5.0). The other twenty lie between -0.7 and 3.4 standard deviations.

**Reading.**

- Two detections in 22 is the rate at which the negative control gave false alarms (2 in 33). Telugu is also one of the two false alarms against a language of Chile, here and in section 71. The pairs behind its detections are not convincing by eye (Telugu *bʰudʑʌmu* against Akkadian *būd*, both "shoulder"; Telugu *tɕeʋi* against Elamite *siri*, "ear"). The Telugu detections are best taken as the detector's false-alarm rate showing on one word list, and the shoulder pair noted for anyone who wants to look.
- **No South Asian language tested shows a layer shared with Akkadian or Elamite beyond what Indo-Aryan, Iranian and Arabic explain.** This agrees with the earlier sections, now from a detector whose controls passed on this very material and which saw the Indo-Aryan layer in all five positive controls.
- What that does and does not rule out. The detector found old layers of about thirty shared words or more (section 68). It rules out a layer of that size (by section 82's recount: surely only at forty or more same-source words; at twenty, about an even chance) among the roughly 700 to 950 meanings compared, in words the two sides kept recognisably alike. It does not rule out a handful of trade words, or words reshaped beyond recognition, or words in languages and meanings not in these lists. The Akkadian list is a general dictionary sample; the Mesopotamian words that specialists actually connect with Meluhha are few and mostly names of goods, which a meaning list of everyday vocabulary hardly contains.

## 73. Section 65 recounted as review issue #52 asks: by unique word, by language, and against matched shuffles. Goal met (`run_loanfinder2.py`)

The reviewer reproduced section 65 exactly and raised four points: one word of a ranked language can be listed against many witnesses and was counted each time; an equal-weight average over languages comes out lower (86.5 percent by the reviewer's count); the exponential tail of the chance value had not been checked against matched shuffles; and the rule that keeps a donor from being ranked against its own borrower matches names by five letters. This run repeats the same 841 pairings with the same search and adds what was missing. Counts and bars committed first (dda5135).

| Check | Needed | Result |
|---|---|---|
| U1 unique words (each form once, however many witnesses list it) with a loan label | 85% | **87.9%** (1,237 of 1,408) |
| U2 the same share per ranked language, equal weight, over the 24 languages with 10 or more unique words | 80% | **88.4%**, 95% interval 81.6 to 92.7 (2,000 resamples of the languages) |
| U3 words listed with each witness's meanings shuffled, against words listed for real | at most 10% | **0.3%** (7 against 2,504) |

**Goal met.** The reviewer's first point stands and changes the headline: the 2,504 listings of section 65 are 1,408 different words, and by unique word the figure is 88 percent, not 92.5.

- **Per language** the share runs from 83 to 100 percent for 23 of the 24 languages with ten or more words. The exception is Hup, 6 of 25. Its unlabelled words were shown in section 65 to be Portuguese (*cerveca*, *tedevicãw*); the database had not labelled them, and they still count against the figure here.
- **Coverage is low**, and that was not stated before: the unique listed loans are 1 to 18 percent of a language's labelled loans for most languages (Ceq Wong 50, Iraqw 71, Takia 29, where a witness is the donor's own close kin or shares one dominant source). The finder is precise, not complete.
- **Calibration**: under matched shuffles the search lists 7 words where it listed 2,504 for real. The tail fit is conservative here, not liberal. The list rule's "10 percent" is therefore not the error rate; the observed share of unlabelled words (12 percent of unique words) is made of real resemblances the labels do not cover, some of them unlabelled loans.
- **The name rule**: all 65 exclusions are printed in `results/loanfinder2_audit.csv`. Sixty are the two fixed ones (Mandarin and Indonesian never ranked). The five by name are Hausa and Kanuri in both directions, Swahili against Iraqw, Japanese against Mandarin and Malagasy against Swahili; each matches the language's real name in the witness's labels. No false match.
- **Not done**: a holdout by language family. Nothing in the search is fitted to these languages, so there is no training set to hold out from; what the reviewer's point does bear on is the choice of design after sections 59 to 64, made on languages that are also among these 31. That stays a limit.
- Two ranked languages list nothing against any witness (Gurindji, White Hmong); Thai and Oroqen list 1 and 3 words, none labelled.

**Added: the holdout the reviewer asked for, in the one form the data allow.** Nothing in the search is fitted, but its design (the list rule, the tail fit) was chosen in sections 59 to 64 while looking at particular languages. Seven ranked languages had never been used in any pairing before section 65: Gawwada, Gurindji, Hup, Iraqw, Manange, Takia, Thai. Splitting section 73's unique words by that line (a split made after the results were in, from saved files):

| Ranked languages | Unique words listed | With a loan label | Equal weight over languages with 10 or more |
|---|---|---|---|
| 7 never used before section 65 | 312 | 80.1% | 70.9% (4 languages) |
| 24 used before | 1,096 | 90.1% | 91.8% (20 languages) |

The never-used group is lower. Hup accounts for most of the gap (6 of 25; without it 85.0 percent of 287), and its unlabelled words are the Portuguese ones discussed above; Iraqw, Manange and Takia are at 84 to 90 percent. With four languages carrying the equal-weight figure this cannot separate "the design was tuned to the languages it was built on" from "one database entry lacks labels", and both may be true. The honest summary for a language the method has not seen is eight in ten, not nine in ten.

**Added: what the unlabelled listed words of the never-used languages are** (`results/loanfinder2_unlabelled.csv`, each with the witness word it matched). An absent label is not proof of a native word, as the reviewer says; the list lets a reader judge.

- **Hup, 19 unlabelled words.** For 15 the matched witness word is a labelled Spanish loan, and 13 of them are transparent: *cerveca* "beer", *podicija* "police", *capatu* "shoe", *widriu* "glass", *kwadru* "square", *ʔarocu* "rice", *tedevicãw* "television", *copa* "soup", *camana* "week", *cudada* "soldier", *pinta* "to paint", *ʔacuka* "sugar", *koku* "coconut". These are Portuguese words that the database's Hup entry does not label. The rest (*deh* "water" against Otomi *dehe*, *ʔam* "you" against Wichí *am*) are short chance matches. If the thirteen are loans, Hup's figure is 19 of 25, not 6 of 25, and the never-used group is at 84 percent; that reading is mine, not the database's, and the counted figure stays as it is.
- **Iraqw, 20 unlabelled words**, nearly all against Swahili. Some look like Swahili loans the database did not label (*puʕpuʕi* "motorcycle" against *pikipiki*, *dama* "calf" against *ndama*, *xoɾotɬ* "to snore" against *koroma*, *inkiħim* "wise" against *hekima*); others do not (*wah* "to drink" against *ɲwa*).
- **Takia, 16 unlabelled words**: mostly short words matched by chance against various witnesses (*da* "with" against Hausa *da*, *asaw* "far" against Iraqw *saw*), with one or two possible loans (*mslani* "to curse" against Swahili *lani*).

So the errors are of two kinds that the label count cannot tell apart: unlabelled loans, concentrated where a language has one dominant donor, and chance matches of short words.

**A minimum word length would help only a little** (second look at the same saved words, not a test). Share of unique listed words with a loan label, by length in sounds:

| Sounds | 2 | 3 | 4 | 5 | 6 | 7 or more |
|---|---|---|---|---|---|---|
| Words | 15 | 98 | 270 | 349 | 310 | 366 |
| Labelled | 27% | 71% | 86% | 92% | 92% | 88% |

Two-sound words are right about one time in four, but there are only fifteen of them: dropping them moves the overall figure from 87.9 to 88.5 percent, and requiring four sounds to 89.8 while losing 113 words. An earlier sentence in this note said a three-sound minimum would remove the chance matches; the table shows it would not.

## 74. The open review issues: what has been taken up and what has not

Independent reviews of this project are filed as issues in the repository. This section lists the ones still open, what each found, what was changed in response, and what was asked for and has not been done. "Done" means a section of this report answers it; it does not mean the reviewer has accepted the answer.

| Issue | Main finding | Taken up | Not done |
|---|---|---|---|
| #1, #2 | The early shared-source results need a test of whether every recipient supports the source | Sections 9 and 10; the "every pair" rule of section 48 | A donor-form reconstruction (#3, being built ticket by ticket in `src/phono_attestation.py`) |
| #6 | Section 9 reproduces (Spanish 21 of 24, Russian 20 of 20, Arabic 16 of 16, controls 4 of 60); four detected triples have fewer than three links for one recipient; twelve triples rest on a Hausa cache error | Section 10 rescored the same sets with the stricter rule and the right Hausa list (Spanish 10 of 24, Russian 19 of 20, Arabic 16 of 16, far-apart 0 of 60) | |
| #10 | In section 10 only 2 of 20 sets are supported by all eight recipients; 26 languages fill 160 places | Stated in section 10; README does not claim support by all recipients | Disjoint draws; removing the most reused recipients |
| #14 | In the ancient benchmark all six four-language sets pass with exactly three supported members (0 of 6 with all four) | Section 11 reports both counts | A matched outsider for each added recipient; downsampling to equal coverage |
| #16 | Only 187 of 415 links in the dated benchmarks are labelled on both sides | Sections 19 and 23 (support without single partners; dated words only) | A full audit of the South Asian labels |
| #19, #23 | Hash order changed filter decisions; one control did not replicate | Sections 21 and 24 (correction and reruns with sorted loops); mixed stand-in rule in section 20 | |
| #25 | Twenty planted concepts do not bound the number of shared words | Section 22 measures detection per number of planted meanings; aged planting in section 50 | The reviewer's point stands that a planted count does not bound the number of shared words (in the five draws only 3 to 12 of 20 meanings had forms for all four lists) |
| #30 | Donor choice and loan age are confounded in section 25 | Stated as a limit in section 25; the reviewer found the gain real for that panel but fragile (one Hittite draw changed) | Matched training size, dated loans split within donors, repeated held-out panels |
| #33, #42 | The Mediterranean result does not show a lost source; the loan screen removes none of the six forms | README softened; note added to section 39 today | A new list chosen without knowledge of Greek counterparts; matched irregular known loans |
| #34 | One pair can count several times; the 8.1 level was not set for single lists | One meaning per word and size-matched random lists from section 38 on; rechecks in sections 46, 49, 51 | Sections 16 to 18 were not rerun, and need not be: every reading there is negative (no pair across South Asia and Mesopotamia passed even the generous 8.1 level, medians -1.2 to 2.8), and the only passes are Sumerian with Akkadian at 190 to 250, far above any random list. A stricter rule cannot turn either around |
| #35, #41 | The go-between filter also removes old contact; it cannot show a route | Section 47 withdraws the route claim | Dated known loans under the same removal; equal-size random removals. The route claim these would test is withdrawn, so they are left unless the go-between filter is used again |
| #36, #49 | Chains of borrowing fool the three-language rule; the stricter rule misses its 10% bar on held-out chains (17 of 154); the same nine middle languages recur | Section 48; pilot count corrected to 15 of 22; errors by middle language and a cluster interval (3 to 27%) added to section 48 | A test with middle languages held out: the database has no further bridge languages |
| #37 | Turner's "unknown origin" list was mostly Munda and non-Aryan notes | List split; recheck in section 49 | A blind audit of overlapping labels |
| #38 | Rules should be committed before running | Done from section 42 on; every run logged in `TESTS.md` | |
| #39 | Retroflex, breathy and long sounds are dropped | Section 52: retroflex agreement is real, but adding it did not improve matching beyond chance variation | Tone was tried in the recurring-pieces evidence and made it worse (section 123) |
| #40 | Planted loans should be aged; two controls were misdescribed | Section 50; wording fixed in section 47; note in section 50 that the false-alarm rate is 1 in 41 by design, so more null trials are not needed | |
| #45 | The first blind test depends on the hash seed; only 53 residual words recur | Note in section 42; later scripts use no hash | A stable per-word seed and a seed panel for that script (the test failed either way) |
| #47 | Repeated Greek counterparts weaken check E3 of section 44; section 45's result falls below its bar in 21 of 36 leave-one-out runs | Section 44's reading withdrawn earlier; note added to section 44 today; section 45 reported as "met by a hair" with the leave-one-out result | A permutation that keeps repeated counterparts together; splitting word families before partner selection. Both would refine tests whose readings are already withdrawn (sections 42 to 45 are reported as failed or as met by a hair and fragile), so they are left unless that line of work is taken up again |
| #52 | Section 65 counted one word once per witness; equal-weight figure lower; tail not calibrated | Section 73: recount by unique word (88%), per language, shuffle calibration; section 75: Hausa as a known source does remove Kanuri's Arabic words | A split by whether a language was used during design is added to section 73 (80% against 90%); a holdout by family proper is not possible with seven unused languages |

| #58 | The tool's detector shuffled over words without a counterpart, so its null was too low; both Telugu detections of section 72 vanish when the compared words are held fixed | Section 86: shuffle fixed in `find_layer.py`; South Asia run again with clean controls (0 of 33) and no detection (0 of 22) | (Many shuffles per pair for the strict list: section 87, 9 lists in 2,000 shuffled searches. Calibration of the candidate list: section 88, 0.09 false candidates per case) |

| #61 | Section 81 reproduces (29 against 13 of 124) but rests on one split, a loose same-source match and no check of the partner; the cell code of sections 80 and 82 was not published; "always detected above forty" overstates 52 of 52 with reused languages | Section 90: row-wise sources, partner check, 20 splits (409 against 230; precision check missed at 80.3%); `check_truth.py` and `recount_same_source.py` published; wording changed to "52 of 52" | Unseen language pairs; blind judgments by a person; seeds split by etymon. (Section 89 repeated under the row-wise count with the partner check: section 91, unchanged) |

| #64 | Fresh reruns reproduce sections 77 to 111; section 91's 69.9% is 74.9% for Spanish-led pairs and 56.9% for the rest; the 86% label rate left out two pairs and does not show a common donor; section 111's 90.6% is a subset of the candidates and section 110 is not comparable | Section 117: every shared word filed under its own donor on all 79 pairs (Spanish 75%, Arabic 66%, Russian 63%, Chinese 12%; 66.5% of candidates tied to a true partner); section 111's heading and text corrected; README carries the by-donor figures | A donor dictionary for the Hungarian case assembled independently of the known loans: none at hand |

| #70 | Sections 112 to 125 reproduce; with `--more` the tool exported the first chance value and partner while ranking by the stronger of two; internal shuffles do not refit the seeded table; several readings need narrowing (Chinese figures rest on one pair; control totals hide losses and additions; Malagasy denominators differ) | Section 128: both scores, both partners, the winning pass and the ranking statistic exported, with a self-test that they reproduce the list; end-to-end refits under permutation (16% of runs give a short list; the seeding never starts under permutation); the narrowed readings stated | (A planted layer in shuffled data: section 129, met: 155 chance candidates seeded against 178 plain.) (Leave-one-meaning-out and the Malagasy transition table: section 130; the Malagasy repair is withdrawn.) Fresh positive pairs for the recurring pieces |

| #74 | Sections 126 to 131 reproduce. Section 129 credited every listed row of a planted meaning, synonyms included (three runs over 40 of 40; on nine runs the other share moves from 25 to 38 of 378). Plain permutation tests only the first screen. The family statistic of section 131 reaches absurd values when all 20 shuffles give zero (deviation floored); the removal test holds the normalisation fixed | Section 142: all 60 runs recounted by exact generating row: other share 7.8% (184 of 2,371; limit 10%), 184 against 194 plain, planted meanings found 2,187 of 2,400, synonym rows 29. Goal still met by the stricter count. Section 151: the tool no longer floors a zero deviation; it reports zero variance and detects nothing (self-test S6). **Not done:** a larger null for the family statistic; recomputing the normalisation after removal; a fixture with a partner switch for self-test S5 (six further pairs searched, none has a switch) |

| #77 | Sections 132 to 140 reproduce field for field. The ten-candidate rule improves specificity; evidence for a common historical donor stays limited. The 79 positives and 201 negatives of section 137 share languages (dependent observations). In section 140 two of three hits share one ranked language, and the gap to section 137 cannot be put down to age alone. Section 135 joins spellings without meanings, pools homonyms, covers 6 of 119 candidates, and its checked-in table was not made by its script. Sensitivity of the minimum list length (8, 10, 12, 13) changes the Indo-Iranian and old-source counts | Section 144: label count redone with concept agreement and written by its script (5 of 5 Germanic with modern sources set aside, 14 of 14 loans plain; one earlier match dropped); wording of sections 137 and 140 narrowed as asked. Sections 141 and 143 were run after the review and partly answer the call for a count by rule. Section 150: 19 language-disjoint pairs with related controls; the relative minimum reported beside the standing rule (goal missed on the related controls). **Not done:** a blind audit of the unmatched candidates |

| #84 | Sections 141 to 155 reproduce (South Asia, section 153, could not be rerun: the Jambu forms file is a large-file pointer). Section 141's 7 of 8 is reached equally by running each witness alone and taking any claim, so no gain from merging is shown, and the tool's "7 of 8 against 3 of 8" compares two different panels. Any-of-three has three chances and needs its own calibration. Direct contact or relatedness may contribute. All four successes of section 155 use one witness (Aramaic). Related-language claims are ambiguous | Section 160: the single runs repeated here (11 of 24 pairs, 7 of 8 groups by any-of-three, controls 0 of 24), the claim of a gain from merging withdrawn in the report, the README and the tool's header. Section 163: the whole selection procedure under permutation (0 of 32 for any-of-three and for merged). **Not done:** a prespecified single witness per group; blind check of each candidate's source (section 161 takes up the second witness for section 155: 0 of 5); making the Jambu file obtainable (its licence is unclear, section 71) |

| #90 | Sections 156 to 159 reproduce (342 rows). The cost of known sources depends on how a positive is defined: regrouped by words whose source name equals the witness exactly, pairs with 30 or more keep 17 of 18 claims under known sources, pairs below lose 5 of 8 (Hup's 83 labels are all Portuguese, Hausa's and Kanuri's all Arabic); 2 of 17 pairs with 100 broad labels or more are also lost, against the tool's "under about a hundred words". The label rate does not show the witness as donor. The second setting was chosen after the first. Length correction: do not apply a blanket correction; median ratio of matched to plain deviations is 0.79, four of 19 rise | Accepted. The tool's header and section 159 are reworded (see the note under section 159). Section 164: each known source alone, positives split by whether the witness is the recorded source (a description). Section 167: the rates resampled by recipient. **Not done:** frozen evaluations with curated language identities and source-word matches; separate calibration of detector and list on untouched cases |

| #96 | Sections 160 to 167 reproduce (seven tables). Japanese with Indonesian entered section 165 through a substring collision: its 40 labels are all "Proto-Malayo-Polynesian", matched by the unanchored pattern `Malay`; without it the count is 9 of 12, still short. Label counts do not verify a proposed word pair. Indonesian with Dutch: only English as known source removes the claim (106 candidates with none, 68 and 71 with Hawaiian or Swahili known, 13 with English). The 0-to-0 bootstrap range cannot show zero risk; paired by recipient, known sources change positives claimed by -37 to -7.5 points. Section 161's miss against Akkadian may be coverage and gloss quality, not distance | Accepted; notes added under sections 161 and 165 (below). Section 170: explicit alias map, inventory published before scoring, rerun (9 of 11, goal missed). **Not done:** a review of the alias map by someone else; (section 172 gives the matched-coverage comparison of the Akkadian and Aramaic witnesses); (section 171 gives the length-preserving permutation for section 163: 0 and 0 of 32); fresh recipients for the known-source policy (none with labels are left; section 173 tests the frozen policy on fresh witnesses: 6 of 11 positives, 0 of 41 negatives) |
| #103 | Sections 168 to 178 reproduce (14 tables, missed goals included). Paired test added by the reviewer for section 174: with the English vocabulary held fixed, spelling of the series 3 of 7, WOLD spelling 4 of 7, WOLD sounds 5 of 7, so only Hausa changes under the paired contrast; the gain is exploratory. Sister-known still claims 7 of 9 inherited: use inherited pairs as a separate mandatory gate. Direct-donor inventory omits zero rows. Symbol repair: 1 of 4 to 0 of 4; test mappings one by one; the Cyrillic step could delete a genuine capital І; ablate the two repairs before assigning the cause of section 178's change. | Section 187: the ablation is done (the Cyrillic repair alone moves Armenian with Azerbaijani from 4.5 to 8.7 deviations and 15 to 18 candidates; the symbol repair changes nothing there), and the capital І is counted (it occurs in 84 lists, all of the Caucasus or beside it; 2,019 times not after a consonant, all in Nakh-Daghestanian lists, where it marks a pharyngealised vowel and is no sound; no Slavic list of the series uses it as a vowel). Sections 180 and 181 tried a gate for related languages and missed. **Not done:** a frozen matched spelling-against-sounds test on unseen languages with per-concept gains and blinded review; the symbol mappings one by one; zero rows and a coverage assertion in `run_direct_donor2.py`; earlier against immediate donors; inherited pairs as a mandatory gate (no rule passes it). |
| #110 | Sections 179 to 198 reproduce in part (ten tables exactly; several long runs interrupted and matched only as far as they got). Section 186's gain from 5 to 6 of 8 rests on Ossetic with Tsakhur alone; the four Hausa lists' 62 candidate rows are 30 distinct words, 20 of them in several witnesses, so results share languages and words: hold out ranked languages and count distinct etyma before inferring generality. `run_claim_loose.py` reads `claimed` for its old-rule column, which since section 185 is the new rule, so a replay compares the new rule with itself; the tool's header still described the old rule. | Fixed: `run_claim_loose.py` now reads `claimed_strict` for the old rule, with a dated note in its header; the tool's header states both rules and where they differ; self-test S7 checks the claim rule at its lines and that both rules are returned and consistent (passes). **Not done:** holding out ranked languages across sections; counting distinct etyma (no etymon labels for the series' lists); completing the reviewer's interrupted reproductions. |
| #112 | Sections 204 and 205 reproduce (264 rows). Cross-fitting removes the two control claims of loose training on the same controls, which proves no general false-alarm rate; the development gain is one ordered case (one of six unordered pairs); nine English-control claims without a known source repeat #111's concern. Asks: keep the option off by default, repeat with several meaning partitions, block likely variants together, note that activation and frequencies still use the full lists, parameterize the path in `dev_seed_cross.py`. | Done: the path is now an argument or `IDS_CLDF`; the option is and stays off by default. Not done: several partitions, blocking variants, cross-fitting the activation and frequencies, new donor families. |
| #113 | Sections 206 to 209 reproduce (291 rows). The overlap rule predicts decisions of the tool, not history: 68 of 73 against 61 of 73 for always saying no, and 8 of 12 claims captured. The count is of distinct (meaning, source) pairs although the text said meanings; per meaning, 5 of 73 counts change, none across 30. The unlabelled proxy shares languages and scorer with its target. | Done: the unit is stated in the script and here; wherever section 208 says "meanings" read "(meaning, source) pairs". The 61 of 73 baseline and 8 of 12 capture are accepted as the fairer summary. Not done: both counts in the table, a language-disjoint panel, independently annotated shared etyma, clustered uncertainty. |
| #114 | Sections 210 to 213 reproduce (1,517 rows). The 7 of 7 and 10 of 10 are selected cases, not rates for random pairs. Section 213's 28 of 34 turns on the distance cutoff (27 at 1,000 km, 32 at 2,000 km) and nearness cannot confirm borrowing; pooled donors back 22 claims against 17 for any single donor, and support is checked by meaning, so a different synonym can supply it; 13 unordered pairs occur both ways. | Accepted as stated: the frozen cutoff stands and section 213 stays a miss; the counts of sections 220 to 222 are over ordered pairs and few ranked lists, which those sections say. Not done: the distance curve in the table, support checked by (form, meaning), a decoy donor panel matched for frequency, uncertainty clustered by unordered pair and language. |
| #115 | Sections 215 and 217 reproduce (two 20-row tables); sections 214 and 216 not yet verified by the reviewer. 18 of 19 Russian directions are 10 unordered pairs. For Arabic, at least seven directions ranked Arabic first yet missed the .30 line, so missing that line is weak evidence that a donor is absent when collections differ. Asks: equalize concept coverage, compare the same pairs within and across collections, report rank, abstention and threshold separately. | Agreed, and sections 219 to 222 reached the same point: the fixed line is withdrawn (219), and the share is now counted only over meanings the donor list contains, with "no reading" as an abstention (222). Not done: the same pairs scored within and across collections side by side, matched contemporary and historical donor lists, unordered pairs held out. |
| #111 | Section 203 reproduces (34 rows; label counts rejoined independently). Pooled 14 of 17 hides Chinese at 1 of 4; weighted equally by source the figure is 81.25 per cent. The zero-control check fails; three lists repeat one control panel, so the claimed control is 1 of 14 distinct panels; the English cases had no known source while their controls had English known: pair them; adjudicate the Seychelles overlaps blindly before calling them shared vocabulary; hold out whole donor families. Sections 199 to 202 and development work were only recounted from saved tables. | Section 205: the Seychelles control's words are now saved and printed (`results/seychelles_control_words.csv`): *mil* with *mil* "thousand", *avjɔ̃* with *abion* "airplane", *tas* with *tasa* "cup", *semɛ̃n* with *semana* "week", *legliz* with *iglizja* "church", *pãtalɔ̃* with *pantalon*: French words against Spanish loans, with a few chance pairs. That is my reading, not a blind adjudication. The English cases' controls were rerun with no known source, as their cases had (9 of 16 pairs claimed, in 4 of 4 lists): see section 205 for what that means. The source-balanced figure and the count by distinct panels are taken over as stated. **Not done:** blind adjudication by someone else; holding out donor families; independent confirmation of sections 199 to 202. |

Tickets of the phonology model (#3 and its parts) are handled one pull request at a time; the latest, #97, is answered by pull request #98 (open).

## 75. A known source that borrowed from the unknown one hides it: the reviewer's hypothesis holds (`run_hides.py`, issue #52)

Section 67 saw Kanuri's list vanish once Hausa was given as a known source, and guessed why. The reviewer asked for the comparison with coverage held fixed and only the exclusion step varied. Rules committed first (450c516). Kanuri, Arabic withheld, Swahili as witness; only the 1,531 Kanuri words whose meaning both English and Hausa cover are used in both arms.

| | Arm 1: exclude what English explains | Arm 2: exclude what English or Hausa explains |
|---|---|---|
| Words kept | 1,375 | 1,187 |
| Arabic-labelled words kept | 175 | 105 |
| List against Swahili | 27 words, 19 Arabic | 0 words |

Adding Hausa sets aside 42 percent of Kanuri's Arabic-labelled words (73 of 175), 7 percent of its words with no loan label (73 of 1,071), and 73 percent of its words labelled as loans from Hausa (59 of 81), which is what the step is for. For 54 of the 73 Arabic words removed, Hausa itself has an Arabic loan for the same meaning.

**Both checks met:** Arabic words are removed at 6.1 times the rate of unlabelled words (3 needed), and the list loses all its Arabic words.

So the mechanism is confirmed with coverage fixed: Hausa "explains" Kanuri's Arabic words because Hausa carries the same Arabic words. For a lost language this is a practical rule about the method's use: a neighbour that may have borrowed from the same unknown source must not be given as a known source; it belongs among the witnesses.

## 76. The layer detector on pairs chosen by rule: sensitivity holds (91 percent), the false-alarm bar is missed (7 percent against 5) (`run_bulk2.py`)

Section 68's limit was that its ten positive pairs were known to carry signal and its ten negative pairs were picked by hand. Here the detector is unchanged and the pairs come from a rule, committed before running (89c2dce). For each of the 1,024 ordered pairs of unrelated languages the true shared layer was counted from the database's labels: words of the ranked language, not explained by English, whose label names a donor that also labels the witness's word for the same meaning. Positive pairs have 30 such words or more (all 76 run); negative pairs 2 or fewer (200 drawn at random from 866).

| Check | Needed | Result |
|---|---|---|
| B1 positive pairs detected | 80% | **91%** (69 of 76) |
| B0 negative pairs detected | at most 5% | **7%** (14 of 200) |

**B1 met, B0 missed. Goal missed.**

Detection by size of the true shared layer (pairs between the two classes were run as a sample and are not counted):

| True shared words | 3 to 5 | 6 to 10 | 11 to 20 | 21 to 29 | 30 to 50 | 51 to 100 | over 100 |
|---|---|---|---|---|---|---|---|
| Pairs | 15 | 14 | 34 | 19 | 18 | 34 | 24 |
| Detected | 20% | 21% | 47% | 63% | 83% | 100% | 83% |

- **The seven positives missed** are White Hmong with Vietnamese and with Japanese (four runs), Japanese with Oroqen (both directions) and Tarifiyt Berber against Yaqui. The Hmong failure was known from section 68; it is why the largest class is not at 100 percent.
- **The fourteen "false alarms" are mostly not false, and that is a fault of the truth count, which was fixed beforehand and stands.** Read afterwards:
  - two are a donor against its own borrower, which the rule should have excluded as earlier scripts did: Vietnamese against Mandarin, and Indonesian (which is Malay) against Ceq Wong. The witness's or ranked language's own native words are the layer, and they carry no loan label.
  - several are one donor's words arriving under two labels. Bezhta's Arabic words are labelled Avar, Ceq Wong's are labelled Malay, Iraqw's are labelled Swahili; against Hausa or Kanuri, where the same words are labelled Arabic, the count sees no shared donor and the detector sees the words. Kalina against Hup is Spanish against Portuguese.
  - a few have no such reading (Kanuri against Sakha, Imbabura Quechua against Vietnamese, both just over the bar at 4.5 and 4.1).
- Leaving out only the two donor-against-borrower pairs, which is the one exclusion that could have been written down beforehand, gives 12 of 198 (6.1 percent), still over the bar.

**Reading.** On pairs chosen by rule the detector finds nine in ten layers of thirty shared words or more and about half of those between eleven and twenty. Its alarms on "empty" pairs run at 7 percent by the labels, and most of those alarms point at layers that are real but reach the two languages under different labels. For a lost-language question that is the right behaviour (the detector reports sharing whatever the route), but it also means a detection says "these two share words no given source explains", never "from one lost donor". Section 68's 0 in 10 was a small hand-picked sample and understated the alarm rate.

## 77. The detector at a stricter bar on negative pairs not yet run: 4.7 percent alarms, goal met (`run_bulk3.py`)

A second look at section 76's saved results showed that with the bar at 5 standard deviations instead of 4 the alarms there would have been 9 of 200 and the positives 68 of 76. A bar chosen on those results had to be tried on pairs they did not include. Committed before running (843846d): bar 5; Mandarin and Indonesian not used on either side; no pair in which one language is named in five or more of the other's labels; 300 negative pairs drawn at random from the 585 that section 76 had not run.

**Check: at most 5 percent detected. Result: 14 of 300, 4.7 percent. Goal met**, narrowly.

The fourteen, read afterwards:

- Hup against Mapudungun, Wichí, Yaqui and Tzotzil (four runs): Hup's Portuguese words against the others' Spanish words. Real sharing under two labels.
- Bezhta against Swahili, Tarifiyt Berber and Kanuri (three runs): Arabic words that Bezhta has through Avar. Likewise Swahili against Ceq Wong (Arabic through Malay) and against Gawwada (Arabic through Amharic or Oromo is likely).
- Vietnamese against Thai: both hold old Chinese loans, labelled in one and mostly not in the other.
- Four with no such reading: Hawaiian against Mapudungun and against White Hmong, Yaqui against Kanuri, Ceq Wong against Tzotzil (5.5 to 6.8 standard deviations).

So about four alarms in 300 (1.3 percent) have no shared material behind them that can be named; the other ten are layers the labels file under different donors.

**Sensitivity at this bar cannot be tested afresh**, since section 76 used every positive pair. Its second-look figure is 68 of 76 (89 percent) for layers of thirty shared words or more.

The tool `find_layer.py` now uses this bar; its self-test still passes (12.4 and 2.0 standard deviations in its two detection cases).

**The detector's tested state, sections 68, 76, 77:** on pairs chosen by rule it raises an alarm on under 5 percent of pairs with no shared layer by the labels, and most of those alarms are real sharing by another route; it finds about nine in ten layers of thirty or more shared words, about half of those between eleven and twenty, and it fails on Hmong.

## 78. Forty known pairs as seeds, and an upper bound with all the answers: the old layer still cannot be named (`run_seeds.py`)

**Withdrawn, see section 80:** the "true pairs" used here as seeds and as answers were mostly pairs of different words. The numbers below are what was run; the conclusions drawn from them do not hold.

A lost-language study rarely starts from nothing; a specialist has some pairs believed to belong together. If the obstacle to naming an old layer's words were only that the general table does not know the pair's sound changes, then seeds should fix it. Rules committed first (cf1e814): 40 true pairs drawn at random as seeds, the table adjusted from them, the seed words removed, the rest searched with the strict list rule. Goal: 20 words or more at 80 percent from the withheld donor in 5 of 8 runs.

| Ranked against (withheld) | True pairs left to find | With 40 seeds: list, from donor | No seeds | Upper bound: every true pair used as a seed |
|---|---|---|---|---|
| Swahili, Hausa (Arabic) | 68 | 0 | 2 | 14 words, 86% |
| Hausa, Swahili | 63 | 0 | 1 | 3 |
| Kanuri, Swahili | 67 | 0 | 16 at 56% | 40 at 72% |
| Swahili, Kanuri | 64 | 11, 9 | 7 | 16 at 88% |
| Vietnamese, Japanese (Chinese) | 190 | 3, 3 | 1 | 1 |
| Japanese, Vietnamese | 220 | 0 | 0 | 0 |
| White Hmong, Vietnamese | 93 | 0 | 0 | 0 |
| Vietnamese, White Hmong | 97 | 0 | 0 | 0 |

**No run met the goal.** Seeds do not help, and in three runs the seeded list is shorter than the unseeded one.

**The upper bound is the result that matters.** In the last column the table was adjusted on every true pair, including the ones it is then asked to find, so it has seen the answers. It still lists 14 of Swahili's 108 Arabic words shared with Hausa, 1 of 230 for Vietnamese and Japanese, none for Hmong. A table that says which sound may stand for which, however well informed, does not carry enough to lift one word of four or five sounds clear of 1,500 competitors at the certainty the list rule asks.

This closes a question the project has circled since section 61. The failure to name the words of an old layer is not for want of the right correspondences, and not for want of seeds. It lies in three things the method does not have and that historical linguists use: sound changes that depend on their surroundings (a table of single sounds cannot say "k becomes h between vowels"), tone and length, and knowledge of each language's own history that says which part of a word is the root. Within the present design, a table over 38 broad sounds compared word by word, the ceiling has been reached. Sections 65 and 68 say what is on the reachable side of it.

**The freer fit was tried, as development (`run_seeds_dev.py`, no goal, not a test).** The upper bound above was held close to the general table. Fitted to all the true pairs with 5 pseudo-counts and with 1, over six rounds, the table lists no more: Swahili against Hausa 0 and 0 (14 before), Kanuri against Swahili 49 and 31 (40 before), Vietnamese against Japanese 1 and 1, the others 0 to 11. Fitted on a random half of the true pairs and asked for the other half, it finds 7 of 54 for Kanuri against Swahili and none in the other seven runs. So the ceiling does not come from holding the table back.

Limit that remains: the seeds and the halves were drawn once.

## 79. Does an old loan still look foreign in its own language? No: goal missed, 0 of 8 (`run_foreign.py`)

Section 78 left one kind of evidence untried: borrowed words often keep sound sequences that are rare in the borrowing language, which is independent of any witness. Rule committed first (272950f): score each word by how rare its neighbouring sound pairs are among the language's other words; keep the most foreign-looking fifth as candidates; search only those against the witness and apply the list rule among them. Goal: 20 words or more at 80 percent from the withheld donor in 4 of the 8 old-layer runs.

| Ranked against (withheld) | Donor's share of all kept words | Donor's share of the candidates | List among candidates, from donor | Without narrowing |
|---|---|---|---|---|
| Swahili, Hausa (Arabic) | 22.1% | 21.8% | 8, 6 | 3 |
| Hausa, Swahili | 11.5% | 10.8% | 10, 8 | 19 |
| Kanuri, Swahili | 12.7% | 15.9% | 14, 11 | 27 |
| Swahili, Kanuri | 22.1% | 21.8% | 5, 5 | 23 |
| Vietnamese, Japanese (Chinese) | 28.8% | 29.0% | 10, 9 | 1 |
| Japanese, Vietnamese | 33.4% | 46.6% | 1 | 0 |
| White Hmong, Vietnamese | 25.7% | 19.1% | 0 | 0 |
| Vietnamese, White Hmong | 28.8% | 29.0% | 0 | 0 |

**No run met the goal.** The second and third columns say why: in six of eight runs the donor's words are no commoner among the foreign-looking fifth than in the vocabulary at large. Arabic words in Swahili and Chinese words in Vietnamese have been reshaped to the sound patterns of the language that took them; that is what an old loan is. Only Japanese shows an effect (47 against 33 percent), and it gives no list. Narrowing to a set that is not enriched only throws words away.

With this, the attempts to name the words of an old layer stand at eight (sections 61, 62, 63, 66, 67, 69, 78, 79), none meeting a goal fixed beforehand.

## 80. Correction: most of the "true pairs" of the old-layer tests were not the same word (`results/truthcheck.csv`)

Sections 59 to 79 counted a pair as a true shared word when the ranked language's word and the witness's word for the same meaning both carry the withheld donor's label. That does not make them the same word: Swahili *kitabu* and Hausa *littafi* both mean "book" and both come from Arabic, from two different Arabic words. The database also records the source word of each loan. Checking the old-layer pairs against it (two source words count as the same if their spellings, stripped of marks, agree at 75 percent or more; a descriptive check made after the fact, not a test):

| Ranked against (withheld) | Pairs counted as true | Same source word | Different source word | Same-source pairs: on the strict list | at chance value .01 or less | median chance value |
|---|---|---|---|---|---|---|
| Swahili, Hausa (Arabic) | 108 | 28 | 80 | 2 | 19 | .003 |
| Hausa, Swahili | 103 | 29 | 74 | 12 | 23 | .003 |
| Kanuri, Swahili | 107 | 32 | 74 | 14 | 20 | .004 |
| Swahili, Kanuri | 104 | 32 | 71 | 13 | 20 | .003 |
| Vietnamese, Japanese (Chinese) | 230 | 63 | 157 | 1 | 31 | .010 |
| Japanese, Vietnamese | 260 | 62 | 180 | 0 | 28 | .012 |
| White Hmong, Vietnamese | 133 | 5 | 128 | 0 | 0 | .15 |
| Vietnamese, White Hmong | 137 | 5 | 132 | 0 | 0 | .23 |

The pairs with different source words have median chance values of .29 to .39: they are noise, as they should be, since they are different words.

**What this changes.**

- **Only about a quarter of the counted "true pairs" are the same word.** Every statement of the form "x of some hundred shared words were found" in sections 63 to 79 used a denominator three to four times too large.
- **White Hmong and Vietnamese was never a failure of the method.** They share five Chinese source words, not 135. There is almost nothing to find, and sections 68 and 76 were wrong to count these runs as missed layers.
- **For the Arabic layer the strict list holds 12 to 14 of about 30 same-source pairs** in three of four runs, and 20 to 23 of them lie at .01 or less. That is far from "cannot be named": it is roughly four in ten named at the strict level. Swahili against Hausa (2 of 28) is the exception.
- **Vietnamese and Japanese remains the hard case**: 63 same-source pairs, half of them at .01 or less, one on the strict list.
- **Section 78 is withdrawn.** Its seeds were drawn from the "true pairs", so about three in four seeds were pairs of different words, and its "upper bound with all the answers" was trained mostly on wrong answers. Its conclusion that seeds and even the answers do not help does not follow. It has to be run again with same-source pairs.
- **Section 76's table of detection by size of the shared layer** used the same inflated count. A "layer of thirty" there is nearer ten same-source words. Whether the detector is more sensitive than that table says was then measured in section 82: it is not.
- The goals of sections 59 to 67 and 69 were stated on the lists (share of listed words carrying the donor's label), not on these pair counts, so their outcomes stand; so do sections 65, 68's detections, 73, 75 and 77.

## 81. The seed experiment with pairs that are the same word: seeds help in 6 of 6 runs. Goal met (`run_seeds2.py`)

Section 78 is withdrawn because its seeds were mostly pairs of different words. Here a true pair must share its recorded source word (section 80). Rules committed first (d36bb0e): half of the true pairs, drawn at random, are seeds; the table is adjusted from them exactly as before; the seed words are removed; the search is run with and without the adjusted table on the same remaining words. Goal: the seeded list holds more of the held-out true pairs in at least 4 of 6 runs, and every seeded list of ten words or more is at least 80 percent donor-labelled.

| Ranked against (withheld) | Seeds | Held-out true pairs | On the unseeded list | On the seeded list | Seeded list, donor-labelled | Upper bound: table adjusted on all true pairs |
|---|---|---|---|---|---|---|
| Swahili, Hausa (Arabic) | 14 | 14 | 2 | **4** | 8 words, 100% | 18 of 28 |
| Hausa, Swahili | 14 | 15 | 6 | **11** | 19 words, 100% | 19 of 29 |
| Kanuri, Swahili | 16 | 16 | 3 | **4** | 9 words, 67% | 19 of 32 |
| Swahili, Kanuri | 16 | 16 | 1 | **6** | 9 words, 100% | 21 of 32 |
| Vietnamese, Japanese (Chinese) | 31 | 32 | 1 | **2** | 2 words | 4 of 63 |
| Japanese, Vietnamese | 31 | 31 | 0 | **2** | 2 words | 16 of 62 |

**More held-out true pairs with seeds in 6 of 6 runs; the one seeded list of ten or more is 100 percent donor-labelled. Goal met.**

- **This reverses section 78, and the reversal is the correction of section 80 at work.** With seeds that really are the same word in both languages, the table learns something that carries to words it has not seen. For the Arabic layer, fourteen to sixteen seeds roughly double what is found (25 of 61 held-out pairs against 12 without seeds, over the four runs).
- **The gain is modest and in two runs it is a single word.** The goal asked only for "more", and that is what was shown. Over six runs: 29 of 124 held-out pairs with seeds, 13 without.
- **The upper bound is no longer near zero.** A table adjusted on all the true pairs puts about 60 percent of the Arabic pairs on the strict list (18 to 21 of about 30). For Vietnamese and Japanese it stays low (4 and 16 of about 62): there the sound table is the limit, as section 78 claimed for everything and wrongly.
- So the statement at the end of section 78, that the present design has reached its ceiling for old layers, holds for the Chinese layer in Vietnamese and Japanese and does not hold for the Arabic layer.

**Where the old-layer question now stands.** For an old layer of the Arabic kind (some thirty words shared by two borrowers, centuries old, reshaped but segment by segment): the layer is detected (section 68); without any help the strict list names about four in ten of the words that are really shared (section 80); with fifteen known pairs as seeds it names more of the rest (this section). For a layer of the Chinese kind in Vietnamese and Japanese, where syllables were rebuilt and tone carries the difference, it is detected and almost none of it can be named.

Limits: one random split per run; the Arabic runs share Swahili; "same source word" rests on the database's source forms and a spelling comparison.

## 82. The detector's sensitivity recounted by words that share a source word (`results/bulk_same_source.csv`)

Section 80 said the detection-by-size table of section 76 used an inflated count and guessed the detector was more sensitive than it showed. Recounted here for the 658 pairs of sections 76 and 77, with the shared layer of a pair now defined as words of the ranked language whose recorded source word agrees with that of a witness word of the same meaning (spelling similarity .75 or more), words labelled English or Tok Pisin left out, and detection at the bar of 5 standard deviations. A descriptive recount of saved results, not a test.

| Same-source shared words | 0 | 1 to 2 | 3 to 5 | 6 to 10 | 11 to 20 | 21 to 40 | over 40 |
|---|---|---|---|---|---|---|---|
| Pairs | 215 | 133 | 114 | 69 | 53 | 22 | 52 |
| Detected | 2% | 5% | 4% | 13% | 38% | 68% | 100% |

- **The guess in section 80 was wrong.** Counted properly, the detector is about as sensitive as section 76 said, not more: it needs some twenty or more shared words to detect a layer more often than not; above forty it detected all 52 pairs, which are ordered pairs with languages reused and so are not 52 independent cases. Layers of six to ten are caught one time in eight.
- **With no same-source word at all it raises an alarm on 4 of 215 pairs (2 percent).** Two of the four are Sakha with Oroqen in both directions, which share Mongolic and Tungusic material under differing source spellings; the other two are Hawaiian against Mapudungun and against White Hmong.
- **This count is cleaner than the label count but not clean.** It joins words through any shared source word, so it sees Russian and Spanish forms of one international word as shared (Kildin Saami with Otomi: 12), which the detector mostly does not pick up at this bar.

For the Indus question the table gives the size of what section 72 could exclude: a layer of forty or more same-source words between a South Asian language and Akkadian or Elamite would have been detected; one of twenty would have been missed about as often as found; one of ten would almost certainly have been missed.

## 83. How much of a properly counted shared layer the strict list names: 60 percent, at 90 percent clean; one of three checks missed (`run_recall.py`)

With shared words counted by source word (sections 80 and 82), this run measures what the strict list does on every pair that has a layer worth the name: the 79 pairs of sections 76 and 77 with 20 or more same-source shared words. English removed, finer chance value, Benjamini-Hochberg at 10 percent, nothing else. Committed first (52409ca).

| Check | Needed | Result |
|---|---|---|
| N1 recall: median over pairs of shared words that are on the list | 40% | **60%** |
| N2 precision: listed words, pooled, with a loan label | 85% | **90.4%** (2,320 of 2,565) |
| N3 pairs that list 10 words or more | 80% | **72%** (57 of 79) |

**N1 and N2 met, N3 missed. Goal missed.** Pooled over the pairs, 1,883 of 3,193 shared words (59 percent) are on a list.

By the donor the pair shares most:

| Shared donor | Pairs | Median recall | Median shared words | Median list |
|---|---|---|---|---|
| Spanish | 52 | 62% | 42 | 31 |
| Russian | 14 | 52% | 25 | 11 |
| Arabic | 10 | 52% | 32 | 25 |
| Chinese (Vietnamese and Japanese) | 2 | 1% | 62 | 0 or 1 |

- **For the Arabic layer the strict list names about half of what is really shared.** Kanuri with Swahili 15 of 33, Swahili with Kanuri 13 of 32, Hausa with Swahili 12 of 29, Tarifiyt Berber with Swahili 27 of 36, with Bezhta 11 of 15. Two of the ten Arabic pairs include Hausa with Kanuri, which borrowed from each other directly (67 of 87 and 65 of 89). The exceptions are Swahili against Hausa (2 of 28) and Kanuri against Tarifiyt Berber (0 of 15).
- **The 22 pairs that list fewer than ten words** are 12 Spanish, 6 Russian, 2 Arabic and the 2 Chinese. They are pairs whose layer, once English-explained words are removed, is small (often ten to twenty words), where the list rule finds too few strong matches to start from.
- **Vietnamese and Japanese: nothing**, as before.

**What sections 61 to 79 got wrong, and what stands.** Those sections concluded that the words of an old layer cannot be named. That rested on two things: goals that asked for lists of twenty words or more at 80 percent, and a count of "shared words" that was mostly not shared words. Counted properly, for layers that two borrowers kept segment by segment (Spanish, Russian, Arabic) the strict list names about half to three-fifths of the shared words and nine in ten of what it lists are loans. That holds across recent and centuries-old layers alike. What stands from the earlier sections: a layer rebuilt syllable by syllable (Chinese in Vietnamese and Japanese) is not named at all; small layers often give no list; and the list does not say which donor a word is from.

## 84. A chance value taken from both sides: cleaner lists, fewer words; goal missed (`run_sym.py`)

In section 83 the same pair could do well in one direction and badly in the other. The chance value had been taken from one side only. Here each pair is judged from both sides and given twice the smaller of the two chance values, which is valid whatever the dependence between them. Same 79 pairs, nothing else changed; committed first (0eb1bdf).

| Check | Needed | Result | Section 83, one-sided |
|---|---|---|---|
| Y1 pooled recall | 62% | **53.8%** (1,718 of 3,193) | 59.0% |
| Y2 listed words with a loan label | 88% | **94.0%** (2,094 of 2,228) | 90.4% |
| Y3 listed with shuffled meanings, 20 pairs | at most 1% of real | **0** against 927 | |

**Y1 missed; goal missed.** The doubling costs more than the second look gains: the list gets shorter and cleaner (94 percent), and the pairs it was meant to rescue are not rescued (Swahili against Hausa 1 of 28, Kanuri against Tarifiyt Berber 0 of 15). Pairs listing ten words or more fall from 72 to 68 percent. The one-sided value of section 83 stays the method's rule; the two-sided one is an option for a user who wants a shorter list with fewer errors.

## 85. The strict list as its own seeds: recall rises from 59 to 69 percent, precision falls just under its bar; goal missed (`run_selfseed.py`)

Section 81 showed that true pairs given as seeds help. Section 62 had failed to learn a pair's correspondences from the data, using a noisy set of pairs. The strict list is a clean set, so here the search seeds itself: step 1 is section 83's search; if it lists ten pairs or more, the table is adjusted from them as seeds were in section 81 and the search is run again; the final list is everything listed in either step. Same 79 pairs; committed first (f5cfbfc).

| Check | Needed | Self-seeded | Section 83 |
|---|---|---|---|
| Z1 pooled recall | 62% | **69.2%** (2,209 of 3,193) | 59.0% |
| Z2 listed words with a loan label | 88% | **87.4%** (2,730 of 3,123) | 90.4% |
| Z3 listed with shuffled meanings, 20 pairs | at most 1% of real | **0** against 1,236 | |

**Z1 and Z3 met, Z2 missed by 0.6 of a point. Goal missed.**

| Shared donor | Median recall, self-seeded | Section 83 |
|---|---|---|
| Spanish (52 pairs) | 77% | 62% |
| Russian (14) | 60% | 52% |
| Arabic (10) | 65% | 52% |
| Chinese (2) | 1% | 1% |

- **Self-seeding finds a sixth more of the shared words**: 326 more than section 83 across the pairs. For the Arabic layer: Kanuri with Swahili 20 of 33 (15 before), Swahili with Kanuri 18 of 32 (13), Hausa with Swahili 17 of 29 (12).
- **The words it adds are less clean than the words it starts from.** The second step adds 558 listings, of which 410 carry a loan label (73 percent), against 90 percent for step 1. That pulls the whole list to 87.4.
- **It cannot start where step 1 lists nothing**: Swahili against Hausa stays at 3 words, Vietnamese and Japanese at 0 and 1. The share of pairs listing ten words or more is unchanged at 72 percent.
- With shuffled meanings the whole procedure lists nothing, so the second step does not invent matches.

The gain in recall is real and the loss in precision is small, but the bar for precision was set beforehand and was not met. Self-seeding is recorded as an option that trades three points of precision for ten of recall, not as the method's rule.

**In the tool.** `find_layer.py` takes `--more` as a last argument to switch self-seeding on; it is off by default. The self-test has a fourth case for it (Kanuri with Swahili: 49 words without, 65 with, the first list contained in the second) and all four cases pass.

## 86. A fault in the tool's detector, found by a reviewer, and the South Asia question run again: controls clean, nothing detected (`run_indus_detector3.py`, issue #58)

**The fault.** The detector inside `find_layer.py`, which sections 71 and 72 used, shuffled the ranked language's meanings over all its words, including meanings the witness lacks. Under the shuffle fewer words had a counterpart than for real (the reviewer counted, for Telugu against Akkadian, 290 for real and 110 on average shuffled). Fewer comparisons give fewer chance hits, a null count that is too low, and detections that come too easily. Holding the compared words fixed, the reviewer found that both Telugu detections of section 72 disappear (1.8 and 0.4 standard deviations). The detector of sections 68, 76 and 77 shuffles the witness's meanings instead and does not have this fault.

**The fix.** `find_layer.py` now shuffles meanings only among the words that have a counterpart, so the same number is compared for real and shuffled. Its self-test still passes.

**The run again**, with the fix, the bar of section 77 (5 standard deviations), and everything else as in section 72. Committed first (5267a28).

| | Needed | Result |
|---|---|---|
| Positive controls: five languages against Sanskrit, nothing removed | 4 of 5 detected | 5 of 5 (6.4 to 25.1 standard deviations) |
| Negative controls: 11 languages against Mapudungun, Yaqui, Hawaiian | at most 2 of 33 detected | **0 of 33** |
| Question runs: 11 languages against Akkadian and Elamite | | **0 of 22 detected** |

The controls hold cleanly this time, where section 72's negative control sat at its limit, and no question run is detected. The two Telugu detections of section 72 were products of the fault, as the reviewer showed. Section 72's reading (no layer shared between these South Asian languages and Akkadian or Elamite beyond what known sources explain) stands, now without the two exceptions that had to be argued away, and with the bound of section 82 on what "no layer" can exclude.

Still open from the reviewer's note: the candidate list of the tool is cut by the same shuffles and its calibration has not been checked on its own; and one shuffle per pair (section 73) does not establish the error rate of the strict list in general.

## 87. The strict list under many shuffles: it almost never lists anything when nothing is shared. Goal met (`run_calib.py`, issue #58)

Section 73 shuffled each pair once. The reviewer noted that one draw per pair cannot establish the list rule's error rate. Here 100 pairs drawn at random from the 841 are each shuffled 20 times (the witness's meanings permuted among themselves, so the same ranked words have a counterpart as for real). With meanings shuffled every pair is a pair with nothing shared, and the list rule promises a list in at most one such case in ten. Committed first (d80909f).

| Check | Needed | Result |
|---|---|---|
| C1 shuffled searches in which any word is listed | at most 10% | **0.45%** (9 of 2,000) |
| C2 words listed per shuffled search, against words listed per real pair | at most 10% | **0.15%** (0.005 against 3.25) |
| C3 the worst single pair | at most 6 of its 20 shuffles | **3 of 20** (Hawaiian against Oroqen, one word each time) |

**Goal met.** The rule is far on the safe side: a list appears in one shuffled search in two hundred where it is allowed one in ten, and the largest shuffled list has two words. So the tail fit of the chance value, which the reviewer rightly asked to have checked, errs towards caution; the price is paid in recall (section 83), not in false listings.

What this does not show: shuffling destroys every link between meaning and sound. Resemblances that are real but are not loans (sound-imitating words, nursery words) survive in the real data and are not counted here; they are part of the one listed word in ten that carries no loan label.

## 88. The tool's candidate list when nothing is shared: short and rare. Goal met (`run_calib2.py`, issue #58)

The last open point of issue #58. The candidate list of `find_layer.py` is cut where shuffled words scoring as high average a tenth of the list. To see what it lists when nothing is shared, a 21st shuffle was put in the place of the real data for each of the 100 pairs of section 87 and the rule applied to it against the usual 20 shuffles. Whatever it lists is false by construction. Committed first (fb8329e).

| Check | Needed | Result |
|---|---|---|
| K1 cases with any false candidate | at most 25% | **8%** (7 cases with one word, 1 with two) |
| K2 mean number of false candidates per case | at most 1 | **0.09** |
| K3 largest false list | at most 10 | **2** |

**Goal met.** On the same pairs the real candidate lists hold 8.2 words on average (median 4). So the candidate list does not fill up by chance: about one word in ten cases. What it holds beyond that is real resemblance. Whether a resembling word is a loan, and from where, is what sections 63 to 69 found the candidate list cannot say for old layers, and the tool's note that its odds are untested stays for that reason.

With this, all three points of issue #58 are answered (sections 86, 87, 88).

## 89. The odds of the candidate list, measured: 70 percent of a shared layer named, 86 percent of candidates are loans. Goal met (`run_candidates2.py`)

The tool's candidate list had been called untested. Section 88 showed it stays empty when nothing is shared. Here its content is measured where something is shared, on the 79 pairs of section 83 with shared words counted by source word. The list is made exactly as the tool makes it. Committed first (d037f0b).

| Check | Needed | Candidate list | Strict list (section 83) | Self-seeded (section 85) |
|---|---|---|---|---|
| Q1 pooled recall | 65% | **70.1%** (2,237 of 3,193) | 59.0% | 69.2% |
| Q2 listed words with a loan label | 80% | **86.1%** (2,773 of 3,221) | 90.4% | 87.4% |
| pairs with 10 words or more (not a check here) | | 88.6% | 72% | 72% |

**Goal met.**

| Shared donor | Median recall | Candidates | With a loan label |
|---|---|---|---|
| Spanish (52 pairs) | 74% | 2,032 | 88% |
| Russian (14) | 69% | 339 | 86% |
| Arabic (10) | 68% | 733 | 81% |
| Chinese (2) | 12% | 17 | 16 of 17 |

- **The candidate list is the better list.** It names more of the shared layer than the strict list, it gives ten words or more in 89 percent of the pairs (the check the strict list missed in section 83 at 72 percent against 80), and it loses four points of cleanness. Its cut comes from shuffles of the data in hand, where the strict list's comes from a formula that section 87 showed to be far more cautious than it claims.
- **The pair the strict list could not do, it does**: Swahili against Hausa, 18 of the 28 same-source Arabic words on a list of 47 (the strict list: 2). Kanuri against Tarifiyt Berber stays poor (2 of 15).
- **Vietnamese and Japanese move for the first time**: 11 of 63 and 4 of 62, with 12 of 13 and 4 of 4 candidates being loans. Still a small part.
- For the Arabic layer one candidate in five carries no loan label or another donor's; for Spanish and Russian about one in eight.

**Consequence for the earlier sections.** Sections 63 and 69 judged lists made in this way to be "a third to a half right" or "two-thirds right" for old layers. Those figures counted a listed word as right only if it carried the withheld donor's label, on runs where English had not always been removed, and compared against counts of shared words that section 80 showed to be inflated. Measured as here, the candidate list is 81 to 88 percent loans and names about seven in ten of the words two languages really share. The tool's note is changed accordingly: the candidate list is now a tested output for layers that both languages kept roughly sound for sound, and remains weak for layers rebuilt syllable by syllable.

## 90. The seed experiment with a reviewer's corrections: the gain holds over 20 splits; the precision check is missed (`run_seeds3.py`, issue #61)

The reviewer reproduced section 81 exactly and asked for four things, all taken up here and committed before running (0ddae47): a true pair must share a source word in rows that both name the withheld donor; a held-out pair counts as found only if the search also picked the right partner; 20 random splits per run instead of one; and the precision of the short lists reported. The code of the descriptive checks of sections 80 and 82 is now in the repository as `check_truth.py` and `recount_same_source.py`, as asked.

| Ranked against (withheld) | Held-out pairs over 20 splits | Found unseeded | Found seeded | Splits with seeded ahead / behind | Seeded lists: words, donor-labelled |
|---|---|---|---|---|---|
| Swahili, Hausa (Arabic) | 280 | 23 | 29 | 6 / 6 | 71, 63 |
| Hausa, Swahili | 300 | 42 | 107 | 16 / 2 | 213, 212 |
| Kanuri, Swahili | 320 | 113 | 127 | 14 / 6 | 389, 235 |
| Swahili, Kanuri | 320 | 44 | 123 | 20 / 0 | 225, 207 |
| Vietnamese, Japanese (Chinese) | 640 | 8 | 16 | 7 / 0 | 16, 16 |
| Japanese, Vietnamese | 620 | 0 | 7 | 5 / 0 | 7, 7 |

| Check | Needed | Result |
|---|---|---|
| R1 runs where the seeded search finds more, summed over splits | 5 of 6 | **6 of 6** |
| R2 seeded against unseeded, all runs and splits | 1.5 times | **1.78 times** (409 against 230, of 2,480) |
| R3 words on the seeded lists that carry the withheld donor's label | 85% | **80.3%** (740 of 921) |

**R1 and R2 met, R3 missed. Goal missed.**

- **The gain from seeds is real and survives the corrections**: with the right partner required and 20 splits, seeds find 1.78 times as many held-out pairs. It is strong in two runs (Hausa against Swahili, Swahili against Kanuri: ahead in 36 of 40 splits), modest in Kanuri against Swahili, and absent in Swahili against Hausa (ahead in 6 splits, behind in 6). Section 81's "6 of 6" from one split overstated how uniform it is.
- **The precision check fails on one run.** Kanuri's seeded lists hold 389 words of which 235 are labelled Arabic; the others are largely the words Kanuri has from Hausa, which Swahili also has from Arabic. They are the same words by another route (section 75), and the donor label counts them as wrong. Without that run the share is 505 of 532 (95 percent); that is a figure after the fact.
- For Vietnamese and Japanese the seeds lift recovery from 8 to 23 of 1,260. Everything listed is Chinese, and almost nothing is listed.

Two of the reviewer's points are not met by this run: the pairs are still three language pairs in two directions with Swahili in four of six runs, and no judgments were made blind by a person. "Found" remains a match against the database's source words.

## 91. Section 89 under the stricter count of issue #61: unchanged. Goal met (`run_candidates3.py`)

Issue #61's criticisms of the same-source count (source words pooled over rows naming different donors; no check that the search picked the right partner) apply to section 89 as much as to section 81. Section 89's measurement was therefore repeated with a shared word defined row by row (a source row of the ranked word and one of the witness word name the same donor and their source words agree) and a shared word counted as found only if it is on the candidate list and the search's best partner for it is a true partner. Same 79 pairs, same bars; committed first (d23bf03).

| Check | Needed | Stricter count | Section 89 |
|---|---|---|---|
| Q1 pooled recall | 65% | **69.9%** (2,141 of 3,064) | 70.1% |
| Q2 candidates with a loan label | 80% | **86.0%** (2,664 of 3,098) | 86.1% |

**Goal met**, with figures that barely move: Spanish 74 percent (median over pairs), Russian 71, Arabic 64, Chinese 12. The stricter count drops two pairs whose shared words reach the two languages under different donor names (Tarifiyt Berber with Bezhta, where Bezhta's Arabic words are labelled Avar; and the pair whose main shared donor was Swahili), and 129 shared words in all.

So the candidate list's odds do not depend on the looser count: where two languages kept a shared layer roughly sound for sound, the list names about seven in ten of the shared words with the right partner, and about six in seven of what it lists are loans.

## 92. The published tool on a dataset it had never seen (UraLex): recent layers yes, two-thousand-year-old layers no. Goal missed (`run_uralex.py`)

Every earlier count came from one loanword database and its transcriptions. UraLex 2.0 (Uralic basic vocabulary, 313 meanings, 43 languages, loans labelled by other annotators, CC BY 4.0) had never been opened here. `find_layer.py` was run on it unchanged: each Uralic language with 20 or more labelled loans from a donor group, against a relative of that donor from the Intercontinental Dictionary Series (Swedish for North Germanic, Old Norse for Germanic, Lithuanian for Baltic, Russian for Russian), 24 pairs by rule, and the same languages against Hawaiian, Aymara and Central Thai as controls. Rules committed first (ee3022d); one restart for a counting line that failed on an empty list (25b0ff9).

| Check | Needed | Result |
|---|---|---|
| Q1 layer detected | half of the pairs | 12 of 24, met |
| Q2 alarms on controls | at most 10% | **0 of 51**, met (7 candidate words in all) |
| Q3 candidates with a loan label | 80% | **86.1%** (142 of 165), met |
| Q4 the donor group's loans named | 50% | **16.1%** (114 of 710), missed |

**Goal missed** on Q4. The split by layer is sharp:

| Witness (layer) | Pairs | Detected | Candidates | Loans among them | Of the witness's group | Group's loans named |
|---|---|---|---|---|---|---|
| Swedish (Scandinavian words in Saami) | 6 | 6 | 90 | 82 | 73 | 73 of 262 |
| Russian (in Erzya, Komi, Votic) | 4 | 4 | 63 | 52 | 38 | 38 of 80 |
| Old Norse (Germanic words in Finnic, about two thousand years old) | 8 | 1 | 10 | 8 | 3 | 3 of 234 |
| Lithuanian (Baltic words in Finnic, older still) | 6 | 1 | 2 | 0 | 0 | 0 of 134 |

What this adds. On a new dataset, new languages and other people's labels, the tool behaved as the earlier sections said it would: no alarms on unrelated languages, a clean list (86 percent loans, the figure of sections 89 and 91), every recent layer detected, and the old Germanic and Baltic layers of Finnic almost invisible. So the claims of the tool's header carry over to data it was not built on, and so does its limit. Recall on the recent layers (28 percent for Swedish, 48 for Russian) is below section 89's 70; part of that is the count itself, which takes every loan UraLex ties to any Germanic or Slavic stage, including old Germanic words in Saami that Swedish no longer resembles, and part is the witness spelling (Swedish and Old Norse are in ordinary spelling, not sounds).

## 93. Development looks at the old Germanic layer of Finnic: nothing tried recovers it (`dev_uralex_old.py`, `dev_uralex_family.py`)

Not tests: no goal was set, and only the Germanic layer was looked at (the Baltic and Indo-Iranian layers of UraLex are untouched and can still serve as tests). Three ideas were tried on the eight Finnic languages of section 92.

| Idea | Outcome over the 8 languages |
|---|---|
| Another witness in place of Old Norse | detected: Old Norse 1, Gothic 1, German 1, Swedish 3, Old High German 3; candidates labelled Germanic: 2, 0, 14 of 44, 10 of 13, 11 of 35 |
| Set aside words that distant relatives explain (Hungarian, Mansi, Nenets, Khanty as known sources) | no gain: detections 1, 1, 0, 2, 2 for the same witnesses |
| Pool by meaning over all 8 Finnic languages and 6 Germanic ones | of 198 meanings, 40 have a Germanic loan; the 20 best-scoring meanings hold 6 of them (chance: 4); ranking quality .57 where .50 is chance |

Two things are worth keeping. First, old loans cannot be reached by adding witnesses or pooling relatives: the words no longer resemble their sources sound for sound, and thirty to forty of them in two hundred meanings are too few to learn the sound correspondences from. Second, the pooled ranking's top is not noise: 16 of its 20 best meanings carry some loan label (base rate 108 of 198), among them *sea*, *salt*, *sister*, which UraLex ascribes to Baltic or older Indo-European sources. A Germanic witness sees an Indo-European layer without being able to say which branch gave the word; whether that holds beyond this look would need a test on the untouched layers.

## 94. Pooling by meaning over two families on untouched old layers: no excess of loan meanings. Goal missed (`run_uralex_family.py`)

Section 93's look suggested that pooling over a family on each side shows an old Indo-European layer as an excess of loan meanings at the top of the ranking. Tested on the layers left untouched, rules committed first (2b5cba4).

| Case | Meanings | Labelled Indo-European loan | In the top 20 | Expected by chance | p |
|---|---|---|---|---|---|
| T1 Finnic (8) with Lithuanian, Latvian | 264 | 126 | 12 | 9.5 | .18 |
| T2 Volga and Permic (5) with Sanskrit, Avestan, Persian, Ossetic | 266 | 100 | 8 | 7.5 | .50 |
| Controls (four: each group with Hawaiian and Maori, with Aymara and Thai) | | | 9, 11, 9, 7 | 9.4, 9.5, 7.5, 7.5 | .31 to .68 |

**Goal missed**: neither case reaches p of .01, and neither differs from its controls. Section 93's pattern was a chance impression from one look and is withdrawn. The tops are instructive all the same: with Indo-Iranian witnesses the best-scoring meanings are *who, thou, we, I, where, how, when* and *name*, the short pronoun-like words whose resemblance between Uralic and Indo-European is an old and unsettled question in its own right, not loans the method can list.

Together with sections 92 and 93 this closes the simple routes to old layers on this dataset: one witness, a better witness, several witnesses, setting inherited words aside, and pooling over families all fail for layers about two thousand years old or more.

## 95. Learning sound correspondences without seeds, and an upper bound with the answers given: neither moves the old layer (`dev_uralex_corr.py`, `dev_uralex_oracle.py`)

Development looks on the Germanic layer of Finnic (the layer already looked at in section 93); no goal set. The remaining idea for old layers was that their words still correspond to the source regularly even where they no longer resemble it, so a table of sound correspondences learned for the two families should find them. Two versions, both cross-fitted over five folds of meanings (a meaning is ranked with a table that never saw it), pooled over 8 Finnic and 6 Germanic languages; 50 of 264 meanings have a Germanic loan.

| Table used for ranking | Ranking quality (.50 chance, 1 perfect) | Germanic-loan meanings in the top 20 / top 40 |
|---|---|---|
| General table (as in the tool) | .599 | 8 / 11 |
| Learned from all same-meaning pairs against shuffled ones, two rounds | .617 | 8 / 11 |
| **Upper bound**: learned only from meanings the labels say are loans | .612 | 8 / 11 |

The upper bound is the telling line. Given the answers for four fifths of the meanings, the scorer ranks the remaining fifth no better than without them. So the failure on old layers is not a lack of seeds or of a cleverer search; with a table of 38 broad sounds compared one for one, the regularity of a two-thousand-year-old layer in two hundred basic meanings is not there to be learned. What could still carry it is a different kind of model (sounds in their context, whole-syllable changes, finer sound classes) trained on far more than two hundred meanings, which is a new method, not an iteration of this one.

Limits of this look: one layer; labels by meaning, so a labelled meaning's other words dilute the training; witnesses in ordinary spelling.

## 96. Why the old layer is missed: the source words are mostly not in the witness lists at all (a look by eye)

Section 95 showed that better sound matching cannot help. Listing the 46 Finnish words that UraLex labels as Germanic loans beside the Old Norse, Gothic and Old High German words for the same meaning shows why. This is a reading by eye, not a count by rule, and the etymologies behind it are from general knowledge, not checked against a dictionary.

| What the witness lists hold for the loan's meaning | Finnish words (of 46) | Examples |
|---|---|---|
| A word that is recognisably the source | about 9 | *äiti* : Gothic *aiþei* (mother); *leikkiä* : *leika* (play); *lainata* : *lāna* (lend); *kana* : *hœna* (hen); *kampa* : *kambr* (comb); *napa* : *nafli* (navel); *suuri* : *stōrr* (big); *ruoho* : *gras* (grass); *vääntää* : Gothic *inwandjan* (twist) |
| Another word altogether, or nothing | about 37 | *maha* (belly), source means "stomach"; *leipoa* (bake), source means "loaf"; *makea* (sweet), source means "taste"; *varjo* (shadow), source means "protection"; *musta* (black) beside *svartr*; *tuhka* (ashes) beside *aska*; *pieni* (small) beside *lītill* |

The pooled ranking of section 95 has 8 Germanic-loan meanings in its top 20. So the method already finds about as many as can be found by comparing words of the same meaning; the other four fifths fail because in two thousand years either the borrowed word changed its meaning or the donor's descendants replaced theirs. No scorer recovers a source that is not on the other list.

What follows for the method:

- Its stated condition, "provided there is enough data", has a precise form for old layers: the witness must still hold the source word under the same meaning. For recent layers that is true of most words (sections 89, 91, 92: 70 percent named); for a layer two thousand years old it is true of about one word in five.
- Searching the witness's words of other meanings would reach some of the rest (*maha* : "stomach"), but the price is large. A word compared with a hundred candidates instead of one or two must fit a hundred times better to stand out, and most of the missing sources (words for "taste", "protection", "loaf") are outside any narrow neighbourhood of the loan's meaning. A fuller donor-side dictionary with meanings attached, and a measured notion of nearby meanings, would be the data this needs.

## 97. The data condition, checked by rule: where the source word is on the other list the tool finds 86 percent of the loans, old layers included; goal missed on four pairs (`run_condition.py`)

Section 96 argued by eye that old loans are missed because the witness no longer has their source word under the same meaning. The loanword database records each loan's source word, so this can be checked by rule. For every language and donor with 80 or more loans whose donor has a word list in the Intercontinental Dictionary Series (31 pairs), the tool was run unchanged with the donor's list as witness, and each loan was sorted by condition C: some witness word of the same meaning fits the recorded source word (normalised score .7 or more). Rules committed first (ad87e76).

| Check | Needed | Result |
|---|---|---|
| Q1 loans with C found | 70% | **85.8%** (2,772 of 3,231), met |
| Q2 loans without C found | at most 20% | **16.3%** (288 of 1,767), met |
| Q3 every pair with 30 or more such loans reaches 50% | all | 25 of 29; **missed** on Hausa–English 23%, Swahili–English 37%, Ket–Russian 43%, Malagasy–French 48% |

**Goal missed** on Q3. Selected pairs (all 31 in `results/condition.csv`):

| Ranked | Donor | Found, source on the list | Found, source not on the list |
|---|---|---|---|
| Dutch | French | 45 of 59 (76%) | 1 of 27 (4%) |
| Dutch | Latin | 31 of 49 (63%) | 4 of 50 (8%) |
| English | French | 94 of 112 (84%) | 7 of 56 (12%) |
| English | Latin | 42 of 51 (82%) | 6 of 45 (13%) |
| Hausa | English | 11 of 48 (23%) | 0 of 13 (0%) |
| ImbaburaQuechua | Spanish | 226 of 256 (88%) | 5 of 63 (8%) |
| Ket | Russian | 23 of 54 (43%) | 1 of 36 (3%) |
| KildinSaami | Russian | 108 of 114 (95%) | 11 of 52 (21%) |
| Malagasy | French | 22 of 46 (48%) | 0 of 18 (0%) |
| SeliceRomani | Hungarian | 398 of 423 (94%) | 61 of 288 (21%) |
| Swahili | English | 14 of 38 (37%) | 0 of 8 (0%) |

What it shows.

- The condition is what matters. With the source word on the other list, six loans in seven are named; without it, one in six. The split is fivefold and holds pair by pair.
- **Age is not the obstacle where the condition holds.** Latin words in English (82 percent), French words in English (84), Latin words in Dutch (63) and French words in Dutch (76) are medieval or older layers and are found like recent ones. This is the first counted result of this project in which an old layer's words are listed, and it supports section 96: the Germanic layer of Finnic fails because its sources are gone from the witness lists, not because it is old.
- The four pairs under the bar share a cause that is neither: three have English or French as witness in ordinary spelling, against borrowers that took the words by ear and reshaped them heavily (Hausa, Swahili, Malagasy); Ket–Russian was not examined. Sound-based witness lists would be the first thing to try.
- Limits: the condition uses the same scorer as the tool, so a source word spelled unlike the witness's entry counts as absent; Romanian with Latin and French is a related pair, which the tool's instructions exclude, and its high figures should not be leaned on; Avar's loans without C are found often (Bezhta 54 percent), probably because the recorded source and the witness entry are the same word in two spellings.

## 98. English as witness by pronunciation instead of spelling: more loans found, but the check itself was flawed. Goal missed (`run_condition2.py`)

Section 97's failing pairs mostly had English or French in ordinary spelling as witness. The five English pairs were rerun with each English word replaced by its pronunciation (CMU Pronouncing Dictionary). Rules committed first (b1a6aa2).

| Check | Needed | Result |
|---|---|---|
| Q1 loans with the source on the list found | 70% | 70.5% (122 of 173), met |
| Q2 loans without it found | at most 20% | **43.4%** (98 of 226), missed |
| Q3 each pair with 30 or more such loans at 50% | all | 2 of 2 (the other three pairs fell under 30) |

**Goal missed**, and by a fault of the design, not of the tool: the database gives source words in English spelling, the witness was now in sounds, so the rule that decides whether the source is on the list misfiled many loans as "source absent" (173 with the condition against 294 before). The split by condition is not readable in this run. What can be read is the plain count of the donor's loans found, with or without the condition:

| Ranked | Loans from English found, witness spelled | Witness pronounced |
|---|---|---|
| Hausa | 11 of 61 (18%) | 27 of 61 (44%) |
| Swahili | 14 of 46 (30%) | 28 of 46 (61%) |
| Hawaiian | 54 of 132 (41%) | 67 of 132 (51%) |
| Japanese | 56 of 92 (61%) | 68 of 91 (75%) |
| Seychelles Creole | 33 of 70 (47%) | 30 of 69 (43%) |
| All five | 168 of 401 (42%) | 220 of 399 (55%) |

So spelling was a real part of those failures (Hausa and Swahili more than double) but not all of it: even by sound, half of Hausa's and Hawaiian's English loans stay unlisted, which is reshaping by ear into a very different sound system. This table was not a pre-set check and should be read as description. Practical consequence, added to the tool's notes: give word lists in sounds, not in a spelling like English or French.

## 99. Section 98 with its fault repaired: with sounds on both sides the condition holds for all five English pairs. Goal met (`run_condition3.py`)

The rule that sorts loans by whether their source word is on the witness list now pronounces the source word with the same dictionary as the list. Candidate lists are those of section 98; only the sorting is new. Rules committed first (3a3e685).

| Ranked | Found, source on the list | Found, source not on the list |
|---|---|---|
| Hausa | 27 of 48 (56%) | 0 of 13 |
| Swahili | 28 of 38 (74%) | 0 of 7 |
| Hawaiian | 65 of 95 (68%) | 1 of 30 |
| Japanese | 67 of 79 (85%) | 0 of 9 |
| Seychelles Creole | 25 of 30 (83%) | 2 of 34 |
| **All five** | **212 of 290 (73.1%)**, needed 70 | **3 of 93 (3.2%)**, at most 20 |

**Goal met**: Q1, Q2, and every pair at 50 percent or more (Q3). Hausa and Swahili, at 23 and 37 percent with English spelled (section 97), are at 56 and 74 with English pronounced. With sounds on both sides the split by condition is nearly total: three loans in four found where the source word is on the other list, almost none where it is not.

Caveats: the candidate lists had been seen in section 98 (220 of 399 found), so only the sorting was blind; five pairs, one donor; Ket with Russian and Malagasy with French from section 97 remain under the bar and unexamined.

## 100. Searching the donor side's whole word lists, whatever the meaning: it picks word shape, not loans (`dev_anymeaning.py`)

A development look, no goal set, on the Germanic layer of Finnic. Sections 96 to 99 say the source word has to be on the other list; the same-meaning rule hides sources that changed meaning. So the rule was dropped: each word of eight Finnic languages was compared with every word of six Germanic lists, and its best fit was ranked against its best fit in each of 60 lexicons from South America and the Pacific.

| | Result |
|---|---|
| Words, of which labelled Germanic loans | 2,838, 320 (11 percent) |
| Ranking quality (.50 chance) | .527 |
| Germanic loans in the top 20 / 50 / 100 | 1 / 4 / 12 (chance: 2 / 6 / 11) |
| Any labelled loan in the top 100 | 37 (chance: 30) |

Nothing. The top of the ranking is Estonian, Veps and Livonian words ending in consonant groups (*harv*, *lind*, *jalg*, *järv*): words shaped like Germanic words, which South American and Pacific words are not. Without the meaning to pin the comparison, the search measures how alike two languages' word shapes are, and that swamps the few real sources. So the same-meaning rule cannot simply be dropped; reaching sources that changed meaning would need meanings on the donor side and a measured notion of which meanings are near each other, with controls whose word shapes resemble the donor's.

## 101. Allowing donor words of near meanings, nearness measured from the data: no gain (`dev_nearmeaning.py`)

A development look, no goal set, on the Germanic layer of Finnic; the middle road between the same-meaning rule and section 100's free search. Two meanings count as near if one word covers both in languages of several families of the Intercontinental Dictionary Series (Indo-European and Uralic left out), so the comparison stays pinned to meaning and the chance level stays that of the donor's own lists. A meaning's evidence is its best fit among the donor words of its own and near meanings, corrected for their number.

| Rule | Near meanings per meaning | Ranking quality (.50 chance) | Germanic-loan meanings in the top 20 / 40 (of 50 in 264) |
|---|---|---|---|
| Same meaning only | 0 | .588 | 8 / 11 |
| Near if shared in 8 families or more | 0.8 | .581 | 8 / 10 |
| Near if shared in 3 families or more | 2.8 | .551 | 7 / 12 |

No gain; the wider the net, the worse. The matches it adds are the expected ones (*hen* with *rooster*, *borrow* with *lend*, *man* with *person*), all of them loans the same-meaning rule already finds, while the sources named in section 96 ("taste" for *sweet*, "protection" for *shadow*, "loaf" for *bake*) are not near meanings by this measure, or are not in the lists at all.

This was the last route that the available data offers for this layer. Sections 92 to 101 together: an old layer's words can be listed where their sources still stand under the same meaning in a list given in sounds (sections 97, 99), and not otherwise; for the Germanic and Baltic layers of Finnic that is about one word in five. Going further needs data of another kind: a reconstructed or etymological dictionary of the donor side.

## 102. A reconstructed donor dictionary as witness: cleaner, slightly stronger, still far from listing the layer. Goal missed (`run_pgmc.py`)

Section 101 ended on the need for a reconstructed dictionary of the donor side. One exists in the open: 4,736 Proto-Germanic lemmas with their descendants, drawn from Wiktionary (github.com/PLanza/Proto-Germanic-Cognates, CC0). A lemma was given every meaning that one of its English, Dutch, German, Swedish or Danish descendants has in the Intercontinental Dictionary Series (2,114 word-meaning rows, 978 meanings), and the tool was run unchanged on the eight Finnic languages. Rules committed first (f857753).

| Check | Needed | Result | Old Norse as witness (section 92) |
|---|---|---|---|
| Q1 layer detected | 4 of 8 | 2 of 8, missed | 1 of 8 |
| Q2 detected in controls (Nganasan, Nenets, Selkup) | 0 | 0 of 3, met | |
| Q3 Germanic loans named | 25% | **2.6%** (7 of 269), missed | 1.3% |
| Q4 candidates with a loan label | 70% | 96% (27 of 28), met | 8 of 10 |

**Goal missed.** The reconstructed witness lifts the detection score in every language (mean 3.7 against 2.3) and the short list it gives is almost wholly loans, but it is short: 28 words over eight languages. Most are not labelled Germanic at all: *meri* "sea" with \*mari, *siemen* "seed" with \*sēmô, *sisar* "sister" with \*swestēr (labelled Baltic), *nimi* "name" with \*namô (labelled Indo-European), beside *kampa*, *napa*, *lainata*. A Germanic witness finds old Indo-European loans whichever branch gave them, because the branches' words are still alike; that matches the tops seen in section 93, now as a counted list (27 of 28 loans).

Why the reconstruction did not do more: it mends the sound side (\*kambaz is closer to *kampa* than Old Norse *kambr*) but not the meaning side. A lemma only gets the meanings its living descendants still have in a 1,300-meaning list, and section 96's missing sources (\*magô, \*hlaibaz, \*skadwaz with their old meanings) are attached to "maw", "loaf" and "shadow" or to nothing, not to *belly*, *bake* and *shade*. A donor dictionary with the reconstructed meanings themselves, which this file lacks, is the piece still missing.

## 103. A blind old layer with recorded sources, West Old Turkic loans in Hungarian: same direction, too few words to count. Goal missed (`run_wot.py`)

A dataset never opened here records about 500 Hungarian words borrowed from West Old Turkic some 1,200 to 1,500 years ago, with their reconstructed sources (Róna-Tas and Berta; github.com/loanwordbank/ronataswestoldturkic, CC BY 4.0). Hungarian from the Intercontinental Dictionary Series (spelling turned into sounds) was ranked against Azerbaijani, Kumyk and Nogai, living Turkic languages of another branch than the donor. Rules committed first (9846d93).

| Check | Needed | Result |
|---|---|---|
| Q1 loans whose source is on the witness list, found | 70% | 63.6% (7 of 11), missed |
| Q2 loans whose source is not, found | at most 20% | 1.0% (1 of 97), met |
| Q3 layer detected with each witness | 3 of 3 | 3 of 3, met |

**Goal missed** on Q1, on eleven words. The test turned out too small to decide anything: only 36 of the dataset's loans are in the 1,700-word Hungarian list at all, and for nine in ten of those the living Turkic languages' word of the same meaning does not match the reconstructed source by the rule. The direction is the one of sections 97 and 99 (7 of 11 against 1 of 97), no more can be said.

Two side observations. The layer the tool detects here is not the old Turkic one: its candidates are mostly modern international words shared through Russian (*krokodil*, *delfin*, *bambusz*), with a few old Turkic words among them (*árpa* "barley", *balta* "axe", *szakáll* "beard", *oroszlán* "lion"); only 8 of 102 candidates are loans of the dataset. And the condition rule compares a reconstructed notation with Cyrillic spelling, so some sources counted as absent may be present.

## 104. Section 103 with enough words: on a 1,200-year-old layer the condition again decides. Goal met, narrowly (`run_wot2.py`)

The dataset's own modern Hungarian words (250 not already in the list) were added to the Hungarian list of section 103, giving 286 West Old Turkic loans among 1,961 words. Witnesses, tool, condition and checks unchanged; rules committed first (c7dada0).

| Witness | Found, source on the witness list | Found, source not on it | Layer detected |
|---|---|---|---|
| Azerbaijani | 5 of 9 | 2 of 154 | yes |
| Kumyk | 12 of 18 | 4 of 146 | yes |
| Nogai | 17 of 21 | 3 of 143 | yes |
| **Pooled** | **34 of 48 (70.8%)**, needed 70 | **9 of 443 (2.0%)**, at most 20 | 3 of 3 |

**Goal met**, by a hair on Q1 and on few words; the three rows share the same Hungarian words, so 48 is not 48 independent trials. Read with sections 97 and 99 it is the same picture on a new dataset and a layer more than a thousand years old: where the living witness still has the source word under the same meaning, about seven loans in ten are listed; where it has not, about one in fifty.

The second number matters as much as the first. The condition holds for only 48 of 491 loan-and-witness cases, one in ten. So against living Turkic languages of another branch, nine tenths of this old layer are out of reach before any scoring begins, which is the Finnic case of sections 92 to 102 again, now counted by rule. (As in section 103, the rule compares reconstructed notation with Cyrillic spelling and may undercount sources that are present; and the enlarged list favours detection.)

## 105. Self-seeding on the old Turkic layer of Hungarian: one or two more words (`dev_wot_more.py`)

A development look, no goal set, on the enlarged list of section 104. The old Turkic words of Hungarian differ from their living relatives by regular changes (Hungarian *r* where the witnesses have *z*, as in *ökör* "ox" beside *öküz*), which is the case self-seeding (the tool's `--more`, section 85) was built for: learn the pair's own correspondences from the words already found and search again.

| Witness | Strict list, loans of the dataset in it | With self-seeding |
|---|---|---|
| Azerbaijani | 22, 4 | 30, 6 |
| Kumyk | 34, 12 | 37, 13 |
| Nogai | 45, 15 | 50, 17 |

One or two more loans per witness, of 286 in the list. The words found first are the ones that still look alike, so they teach the scorer nothing about the changes that hide the others; and a dozen seeds are too few to learn a correspondence from. Same outcome as the seedless learning of section 95, on a second old layer.

## 106. Where the old sources went: same meaning, another meaning, or out of the lists (`describe_wot_sources.py`)

A description, no goal set. The Hungarian dataset gives 455 reconstructed West Old Turkic source words. For each, the best-fitting word of a living Turkic list was looked up under the same meaning and under any meaning; four unrelated lists give the chance level of a fit under any meaning (the lists differ in length, which moves that level).

| List (words) | Sources with a fitting word of the same meaning (fit .7 or more) | Fitting word under any meaning, fit .85 or more |
|---|---|---|
| Azerbaijani (1,718) | 5% | 16% |
| Kumyk (1,796) | 9% | 25% |
| Nogai (2,021) | 11% | 24% |
| Hawaiian (2,555) | 0% | 5% |
| Aymara (1,022) | 0% | 10% |
| Basque (1,522) | 1% | 15% |
| Hausa (1,680) | 0% | 13% |

Reading: about one source in ten still stands in a living Turkic list under the same meaning; at most another one in ten shows up under a different meaning (24 or 25 percent against 5 to 15 by chance); the remaining three quarters or more are not recognisably in a list of two thousand everyday words at all. So for this layer the missing data is chiefly vocabulary, not meaning: the sources are words for things a two-thousand-word list does not cover, or words the living languages have replaced or changed past this scorer's reach. Allowing other meanings (sections 100, 101) could at best have reached the second tenth.

## 107. A larger glossed donor vocabulary as witness: worse, not better. Goal missed (`run_onw.py`)

Section 106 pointed at vocabulary size. The English Wiktionary's Old Norse vocabulary (4,974 glossed words, github.com/loanwordbank/wiktionary_cldf) was used as witness: a word got every UraLex meaning named in its gloss, which gave 1,482 words in 2,057 word-meaning rows over 272 meanings, about seven or eight candidate words per meaning instead of one or two. Tool unchanged, eight Finnic languages, rules committed first (cdd3426).

| Check | Needed | Result | Section 92 (Old Norse, 1,442 words) | Section 102 (reconstructed) |
|---|---|---|---|---|
| Q1 detected | 4 of 8 | **0 of 8**, missed | 1 of 8 | 2 of 8 |
| Q2 controls | 0 of 3 | 0 of 3, met | | 0 of 3 |
| Q3 Germanic loans named | 25% | **0.7%** (2 of 292), missed | 1.3% | 2.6% |
| Q4 candidates that are loans | 70% | 2 of 2 | 8 of 10 | 27 of 28 |

**Goal missed**, and the result is the weakest of the three witnesses. More candidate words per meaning make a real match have to beat more chance matches, and the old loans do not fit well enough to pay that price. So "more donor vocabulary" is not by itself the answer either: the extra words have to be the right ones (the sources), in a form close to the borrowed one (section 102 did best because reconstruction brings the forms closer), and tied to the right meaning.

The three attempts at this layer with new witness data (sections 92, 102, 107) agree: it stays at one to three percent of its words.

## 108. Finding a layer with no donor list at all, from what the relatives lack: a weak signal (`dev_noninherited.py`)

A development look, no goal set. For a truly lost donor there is no witness list. What remains is the family: a word with no counterpart in distant relatives is new to its branch, an innovation or a loan. Each word of the eight Finnic languages was scored for a same-meaning match in eleven distant Uralic languages (Erzya, Mari, Komi, Udmurt, Hungarian, Mansi, Khanty, Nganasan, Nenets, Selkup) and the words ranked from least to most inherited-looking. UraLex's own expert cognate sets give the same ranking with the answers on inheritance supplied.

| Ranking by | Quality for old Germanic or Baltic loans (.50 chance) | For any loan |
|---|---|---|
| The scorer's matches with relatives | .613 | .541 |
| Expert cognate sets (upper bound) | .677 | .626 |

Among the tenth of words that look least inherited, 20 percent are old Germanic or Baltic loans against 17 percent overall. The signal is real but weak, and the upper bound shows why: 64 percent of these basic words have no cognate in the distant relatives even by expert judgment, and only 37 percent of those are labelled loans. "Not inherited" mostly means "coined within the branch". Without a donor-side list the method cannot separate a lost language's words from a family's own innovations; it can only shorten the list of suspects a little.

## 109. Two borrowers inside one family, relatives set aside: the shared words are not the loans (`dev_twoborrowers.py`)

A development look, no goal set. The project's first idea, two languages that both borrowed from a lost donor, tried where the two are related: a Finnic language and a Saami language both took Germanic and Baltic words. The tool was run on each of the eight Finnic languages with North or South Saami as the second language, once plainly and once with seven distant Uralic relatives given as known sources, which should remove what the two inherited.

| Second language | Mode | Candidates (8 pairs) | Labelled loans among them | Old Germanic or Baltic |
|---|---|---|---|---|
| North Saami | plain | 439 | 33% | 16% |
| North Saami | relatives set aside | 228 | 29% | 14% |
| South Saami | plain | 308 | 24% | 13% |
| South Saami | relatives set aside | 123 | 24% | 21% |

Twenty-nine percent of all the Finnic words are labelled loans. The candidates are no richer in loans than the vocabulary at large, with or without the set-aside. Finnic and Saami share far more words through common descent than through common borrowing, and the distant relatives do not have those words either, so setting them aside removes little. The tool's instruction that the two languages be unrelated stands; inside a family the two-borrowers design finds kinship, not contact.

## 110. With the donor's words and meanings in hand, a layer 1,200 to 1,500 years old is listed: 89 percent of it. Goal missed on a labelling rule (`run_wot3.py`)

The decisive question after sections 92 to 109: when the sources are on the list, is age itself a limit? For the West Old Turkic loans of Hungarian the dataset gives each loan's reconstructed source and meaning. Those 275 source words were used as the witness, against the enlarged Hungarian list of section 104 (1,955 words). What separates loan and source is then only the borrower's own sound change over twelve to fifteen centuries. Tool unchanged; rules committed first (2f4c008).

| Check | Needed | Result |
|---|---|---|
| Q1 loans on the candidate list | 70% | **88.8%** (239 of 269), met |
| Q2 candidates that are loans of the dataset | 80% | 78.6% (239 of 304), **missed** |
| Q3 layer detected | yes | yes (123 standard deviations over the shuffles) |

**Goal missed** on Q2, by the rule as written. The rule counted a candidate as a loan only if its spelling equals a Hungarian form of the dataset, and the series list spells differently (*keczke* for *kecske*, *boryú* for *borjú*, *gyapyú* for *gyapjú*). Read by eye after the run, which is not a count by rule, nearly all of the 65 candidates not counted are the dataset's loans in that other spelling or in another entry form (*ökör* with ökür, *sátor* with čatur, *tükör* with tükär, *búza* with buγδay, *gyűrű* with ǰürüγ, *tyúk* with tiγuk). The miss is the labelling rule's, and it is recorded as a miss.

Q1 is the finding. Nine in ten words of a layer older than a millennium are listed, including pairs that no longer look alike at first sight (*kárókatona* with karakotan, *komló* with kumlaγ, *boszorkány* with basarkan). The missed tenth are the heavily worn ones (*ács* from aγaččï, *dió* from ǰïγaγ, *gyöngy* from ǰinǰü). So age is not what stops the method. Sections 92 to 107 failed on the Finnic layers because the witness lists lacked the sources; here, where a dictionary of the donor's words with their meanings exists, the same unchanged tool lists the layer.

Caveats: the witness holds only words that were in fact borrowed, which no real donor dictionary would, and 250 of the loans were added to the Hungarian list from the dataset (section 104); both make the task easier than a natural one. The reconstructions were made by scholars who knew the Hungarian words, so they are not independent of them.

## 111. Section 110 without its crutches: 56 percent of the old layer listed; of the candidates matched to a source entry, 91 percent right (of all candidates, 54 percent are loans of the dataset). Goal missed on recall (`run_wot4.py`)

Three things made section 110 easier than a real case; all three were removed. The Hungarian list is the plain series list, nothing added (1,710 words, 123 of them West Old Turkic loans by the dataset). The witness is the 275 reconstructed sources plus the whole Nogai list (2,031 other Turkic words), so a source is one donor-side entry in eight. Loans are recognised after bringing the series spelling to the modern one. Rules committed first (ea16155); one restart (80b706c): the first run compared accented letters stored in two Unicode forms, recognised only 41 loans, and is void. The same fault explains most of section 110's uncounted candidates.

| Check | Needed | Result | Section 110 (easier) | Living witness alone (section 104, Nogai) |
|---|---|---|---|---|
| Q1 loans on the candidate list | 70% | **56.2%** (50 of 89), missed | 88.8% | 20 of 164 (12%) |
| Q2 candidates matched to a source entry that are loans | 80% | **90.6%** (48 of 53), met | | |
| Q3 layer detected | yes | yes | yes | yes |

**Goal missed** on Q1. The honest size of section 110's result is therefore this: on a natural word list, against a donor-side dictionary in which the true sources are a minority, the unchanged tool lists somewhat more than half of a layer 1,200 to 1,500 years old and nine in ten of what it attributes to that layer are right. That is four to five times what a living relative of the donor gives (12 percent), and far from the one to three percent of the Finnic layers. The loss against section 110 (89 to 56) is the price of the longer witness: with eight candidate words per meaning instead of one, the worn pairs (*borjú* with buraγu, *gyűrű* with ǰürüγ, *tyúk* with tiγuk, *szőlő* with čeleγ) no longer stand out from chance.

Added after review (issue #64): the 90.6 percent is 48 of the 53 candidates whose counterpart is one of the reconstructed sources. The list has 94 candidates in all; 51 of them (54.3 percent) are loans of the dataset by the spelling rule, the others being matched to Nogai words, among them the modern international words of section 103. And the 88.8 percent of section 110 rests on a different word list and denominator and is not comparable with the 56.2 here.

So for old layers the method's reach is set by two things that can now be put in numbers on one dataset: whether the donor's word is on the other list with its meaning (12 percent of the layer reachable through a living relative, all of it through the reconstruction), and how much the borrower has worn the word down (about half the layer survives that against a realistic list, nine tenths against a list of sources only).

## 112. Self-seeding works on an old layer once the donor's words are on the list, and now reaches the candidate list. Goal met (`run_candidates4.py`)

Development first (`dev_wot4_more.py`, `dev_wot4_more3.py`; the Hungarian setup of section 111, already seen, so these are not test figures). Self-seeding had added one or two words against a living witness (section 105). Against the reconstructed sources it has enough to learn from:

| Version | Strict list: loans found | Candidate list: loans found | Candidates matched to a source that are loans |
|---|---|---|---|
| Tool as it was | 27 of 89 | 50 of 89 (56%) | 48 of 53 |
| `--more` (strict list only, as published) | 52 of 89 | 50 of 89 | 48 of 53 |
| `--more` with the candidates also scored by the learned table | 52 of 89 | **59 of 89 (66%)** | 57 of 63 |
| The same, four rounds of seeding | 58 of 89 | 61 of 89 | 59 of 65 |

The learned table picks up the layer's own regularities from the fifty words found first and brings in worn ones (two thirds of the layer instead of somewhat over half). Further rounds add little; one round was kept.

The change was then checked where it had not been developed, on the 79 pairs of section 89, rules committed first (9bf97c5; two failed starts on import order before anything ran, 705f8ab and 30e46ee):

| Check | Needed | Result |
|---|---|---|
| Q1 seeded candidates with a loan label | 80% | 84.5% (3,008 of 3,559), met (plain: 85.7%) |
| Q2 loan-labelled candidates, seeded over plain | 1.05 | 1.094 (3,008 against 2,750), met |
| Q3 candidates when the witness's meanings are shuffled | at most 2% of real | 0.28% (10 words over 79 pairs), met |

**Goal met.** `find_layer.py` now scores the candidates with the learned table as well when `--more` is given; its self-test passes unchanged (S1 to S4). Nine percent more loans listed for one point of cleanliness on recent layers, and on the one old layer with a donor list, 66 percent instead of 56.

## 113. The Finnic loans against all 4,590 reconstructed Germanic lemmas, whatever the meaning: chance swamps short words (`dev_pgmc_anymeaning.py`)

A development look, no goal set. The Hungarian layer was listed once its reconstructed sources stood under the loans' own meanings (sections 110 to 112); the Finnic layer was not, with reconstructed lemmas that carry only their descendants' meanings (section 102). If the trouble is the meaning and not the form, the Finnic loans should fit some lemma of the reconstructed list well, wherever it stands.

| Word length (sounds) | Finnic words | Germanic loans | Ranking quality of best fit (.50 chance) | Share with a lemma fitting at .8 or better: loans / other Finnic words / Samoyedic words |
|---|---|---|---|---|
| 3 to 4 | 1,122 | 131 | .506 | 42% / 47% / 50% |
| 5 | 649 | 59 | .475 | 22% / 12% / 22% |
| 6 or more | 1,067 | 130 | .607 | 3% / 2% / 4% |

They do not stand out. In a list of 4,590 lemmas almost half of all short words find a close fit by chance, loans or not, in Finnic or in Samoyedic languages that never met Germanic; and basic vocabulary is short words. (The example column of this script's output pairs words with the wrong lemmas through an indexing slip and should be ignored; the counts do not use it.) So the meaning cannot be dispensed with: it is what cuts 4,590 candidates down to the handful among which a real source can be seen, and the difference between the Hungarian success and the Finnic failure is that the Hungarian sources came with the loans' meanings attached.

## 114. Gothic with its own recorded meanings as witness: the same one in thirty. Goal missed (`run_got.py`)

The nearest open thing to a Germanic donor dictionary with meanings of the time is Streitberg's Gothic dictionary of 1910 (3,646 headwords, fourth century, German glosses; github.com/loanwordbank/streitberggothic, CC BY 4.0). A headword got every meaning its German glosses have in the series' German list (788 words, 960 word-meaning rows, 585 meanings). Tool as published, eight Finnic languages, rules committed first (46eee2c).

| Check | Needed | Gothic | Old Norse (92) | Reconstructed lemmas (102) | Larger Old Norse (107) |
|---|---|---|---|---|---|
| Q1 detected | 4 of 8 | 2 of 8, missed | 1 | 2 | 0 |
| Q2 controls detected | 0 of 3 | 0, met | | 0 | 0 |
| Q3 Germanic loans named | 25% | **3.3%** (6 of 182), missed | 1.3% | 2.6% | 0.7% |
| Q4 candidates that are loans | 70% | 93% (26 of 28), met | 8 of 10 | 27 of 28 | 2 of 2 |

**Goal missed.** Four witnesses of four kinds now give the same answer for this layer: a short list that is nearly all loans, and one to three in a hundred of the Germanic loans on it. Gothic's meanings are of the right age, but only 788 of its words could be tied to a meaning through German glosses, and the bulk of the Finnic loans' sources are not among them or not under the loan's meaning.

What separates this from the Hungarian case (56 to 66 percent, sections 111 and 112) is therefore not the method and not the age but that scholars have already worked out, for Hungarian, which Turkic word each loan comes from and reconstructed it under the loan's meaning. Where that work exists the tool lists the layer; it cannot do that work itself.

## 115. A family-level list for the Germanic layer of Finnic with the best donor-side lists: the layer shows, four meanings can be named (`dev_family_list.py`)

A development look, no goal set. The eight Finnic languages were pooled by meaning (as in section 93) against the two best donor-side lists, reconstructed Proto-Germanic (section 102) and Gothic with its own meanings (section 114), and the list of meanings cut the tool's way: the longest top of the ranking in which meanings paired at random, scoring as high, are a tenth.

| Donor-side lists | Meanings | Scoring 2.5 or more: real / shuffled mean (highest) | Standard deviations over the shuffles | List |
|---|---|---|---|---|
| Reconstructed Proto-Germanic | 241 | 4 / 0.5 (1) | 6.8 | *sea, name, navel, seed* |
| The same and Gothic | 244 | 3 / 0.25 (1) | 6.2 | *sea, name, navel* |
| Those two, Old Norse, Old High German | 260 | 4 / 0.4 (2) | 5.3 | *sea, navel, name, and* |

Pooled over the family the layer is visible: more well-fitting meanings than any of twenty shuffles, five to seven standard deviations over them, where single Finnic languages mostly stayed under the tool's bar (sections 102, 114). All listed meanings carry a loan label (*navel* and *and* Germanic; *sea*, *seed* Baltic by UraLex; *name* Indo-European). But the list that survives an honest cut is three or four meanings out of some fifty with a Germanic loan. Detection of an old layer, yes, with a family on one side and a reconstruction on the other; a list of its words, no.

## 116. Family-level detection on other old layers: two of three seen, but one control alarms. Goal missed (`run_family_detect.py`)

Section 115's look, as a test on other cases. Statistic and bar fixed beforehand (6b18529): meanings scoring 2.5 or more against the same count for meanings paired at random; detected if above all twenty shuffles and more than five standard deviations over their mean.

| Case | Meanings | Real | Shuffled mean (highest) | Standard deviations | Detected | Best meanings |
|---|---|---|---|---|---|---|
| P1 Finnic with Lithuanian, Latvian | 264 | 4 | 0.6 (3) | 3.6 | no | navel, forest, fox, neck |
| P2 Saami with Proto-Germanic, Gothic | 246 | 10 | 0.65 (2) | 12.5 | **yes** | salt, name, grass, salty, sea, moon, grind |
| P3 Volga and Permic with four Indo-Iranian lists | 266 | 5 | 0.45 (2) | 6.6 | **yes** | dry, name, ten, who, thou |
| Controls: Finnic, Saami with Hawaiian and Maori, with Aymara and Thai (4) | | 0 or 1 | | −0.4 to 1.5 | no | |
| Control: Volga and Permic with Hawaiian, Maori | 259 | 2 | 0.35 (3) | 2.2 | no | mother, drink |
| Control: Volga and Permic with Aymara, Thai | 266 | 2 | 0.15 (1) | 5.0 | **yes** | mother, fat |
| Control: Samoyedic with Proto-Germanic, Gothic | 244 | 3 | 0.5 (3) | 3.0 | no | back, name, and |

**Goal missed**: two of three cases detected (met), but one of seven controls as well (needed none). The false alarm rests on two meanings, one of them *mother*, the nursery word that resembles itself across the world; with shuffled counts this near zero the five-deviation bar can be passed by two words, so the bar that serves the tool on hundreds of words is too weak at family level. The cases that passed do so on five and ten meanings, and P3's are the pronouns and numerals of section 94 again, which are not loans.

Family-level pooling is therefore not a detector as it stands. The honest content of sections 115 and 116: a reconstruction on the donor side shows the Germanic layers of Finnic and Saami clearly above chance (6.8 and 12.5 deviations on 4 and 10 meanings), and nothing else here is safely told from a chance resemblance or two.

## 117. Review issue #64: the candidate list by donor, word by word, on all 79 pairs. Goal missed on Chinese, as expected (`run_candidates5.py`)

The reviewer's reruns reproduce sections 77 to 111 and raise two points of reading. The second (section 111's 90.6 percent is a subset; section 110 is not comparable) is corrected in section 111's heading and text above. The first: section 91's 69.9 percent falls to 56.9 outside Spanish-led pairs, the 86 percent label rate left out two pairs with nothing shared by the strict count, and a loan label does not show a common donor. The evaluation asked for was frozen (392524f) and run: every shared word filed under its own donor, candidates counted over all 79 pairs.

| Donor of the shared word | Shared words | Found with a true partner | |
|---|---|---|---|
| Spanish | 2,202 | 1,650 | 74.9% |
| Russian | 378 | 238 | 63.0% |
| Arabic | 337 | 222 | 65.9% |
| Chinese | 125 | 15 | 12.0% |
| French, Portuguese | 22 | 16 | |
| **All but Spanish** | 862 | 491 | **57.0%** |

| Check | Needed | Result |
|---|---|---|
| Q1 shared words not from Spanish found | 55% | 57.0%, met |
| Q2 no donor with 100 words or more under 50% | none | Chinese at 12%, **missed** |
| Q3 candidates with a true same-source partner, all 79 pairs | 50% | **66.5%** (2,141 of 3,221), met |
| Q4 candidates with any loan label, all 79 pairs | 80% | 86.1%, met |

**Goal missed** on Q2, the Chinese layer of sections 83 and 89. The reviewer's reading stands and is now in numbers by word: the "seven in ten" of sections 89 and 91 is a Spanish figure (75 percent); for Russian and Arabic layers it is 63 and 66; for Chinese words in Vietnamese and Japanese 12. Two thirds of all candidates are tied to a true same-source partner, which is the share for which a common donor is shown; another fifth carry a loan label without that; the two pairs with nothing shared by this count give 123 candidates, 109 of them labelled loans (Tarifiyt Berber with Bezhta: Arabic words that Bezhta's source rows file under Avar).

Not done from the reviewer's list: a donor dictionary assembled independently of the known loans for the Hungarian case. None is at hand; the nearest, living Turkic lists, is sections 103 and 104.

## 118. The Chinese layer with self-seeding: a fifth more words, still under a tenth of the layer (`dev_chinese_more.py`, `dev_seed_from_candidates.py`)

Development looks, no goal set, on the layer section 117 leaves at 12 percent. Japanese has 670 words labelled as Chinese loans, Vietnamese 419, White Hmong 371.

- With `--more` as published nothing changes: for these pairs the strict list holds at most three words, and the tool seeds only from a strict list of ten or more.
- Seeding from the candidate list instead, where the strict list is too short:

| Ranked, witness | Candidates (Chinese-labelled), plain | Seeded from the candidates | Same with the witness's meanings shuffled |
|---|---|---|---|
| Japanese, Mandarin | 46 (39) | 56 (48) | 1 |
| Vietnamese, Mandarin | 35 (28) | 42 (35); 45 (38) after three rounds | 0 |
| Vietnamese, Japanese | 13 (12) | 14 (13) | 0 |
| Japanese, Vietnamese | 4 (4) | 4 (4) | 0 |
| White Hmong, Mandarin | 4 (2) | 4 (2) | 0 |

Seeding from candidates is safe here (nothing listed under shuffled meanings) and adds about a fifth where there are forty seeds, but the layer stays far out of reach: 48 of Japanese's 670 Chinese words even with Mandarin itself as the second list. These words were taken from Middle Chinese a thousand years and more ago and both sides have since rebuilt every syllable (Japanese *koku* beside Mandarin *guó*); what is left in common is thinner than a table of sound-for-sound correspondences learned from forty pairs can recover. Not adopted into the tool: too little gain to justify a second way of seeding without a test of its own.

## 119. A second kind of evidence, recurring pieces instead of sound: it reaches the Chinese layer but also fires where there is none. Goal missed (`run_chunks.py`)

**Why sound cannot do it** (`dev_chinese_oracle.py`, a look). True pairs by rule: 221 Japanese words whose recorded Chinese source is the Mandarin word of the same meaning. The tool lists 30 of them. A table of sound correspondences learned from the true pairs themselves (other folds) lists none for Japanese and 32 of 134 for Vietnamese (general table: 21). So here, unlike in sections 97 to 112, the source is on the list and the word is still not found: Japanese *sekai* and Mandarin *shìjiè* are the same word and share almost no sound.

**The idea** (`dev_chunks.py`, `dev_chunks2.py`, looks). Such words were borrowed as compounds of the same pieces, and the pieces recur: where Mandarin has the syllable *jiè*, Japanese words of the same meaning tend to hold *kai*. A ranked word fits a witness word if it can be cut into one stretch of sounds per witness syllable so that every stretch-syllable pair recurs in other word pairs more often than chance (the weakest piece counts). No sound similarity is used. On the two development pairs, added to the sound evidence:

| Ranked, witness | True pairs listed, sound alone | Pieces alone | Both together | Candidates (Chinese-labelled), both |
|---|---|---|---|---|
| Japanese, Mandarin | 41 of 222 | 24 | **78** | 137 (100) |
| Vietnamese, Mandarin | 19 of 134 | 7 | **36** | 82 (49) |

Words listed only with the pieces include *meirei* with mìnglìng, *shinzō* with xīnzàng, *sensō* with zhànzhēng, *kaihō* with jiěfàng, and Vietnamese *quốc gia* with guójiā, *tôn giáo* with zōngjiào.

**The test**, on pairs not used in development, rules committed first (4ff4e45):

| Kind | Ranked, witness | Sound alone: candidates (Chinese-labelled) | Both together |
|---|---|---|---|
| test | Japanese, Vietnamese | 10 (5) | 61 (**41**) |
| test | White Hmong, Mandarin | 5 (2) | 36 (9) |
| test | White Hmong, Vietnamese | 1 (0) | 47 (8) |
| test | Thai, Vietnamese | 14 (0) | 110 (0) |
| control | Swahili, Mandarin | 0 | 2 |
| control | Hausa, Vietnamese | 5 | 19 |
| control | Imbabura Quechua, Mandarin | 0 | 4 |

| Check | Needed | Result |
|---|---|---|
| Q1 Chinese-labelled words listed, both over sound | 1.5 times | 8.3 times (58 against 7), met |
| Q2 Chinese-labelled share of the candidates | 60% | **22.8%** (58 of 254), missed |
| Q3 candidates in the three controls | at most 10 | **25**, missed |

**Goal missed.** For Japanese with Vietnamese, the pair where sound finds five Chinese words, the pieces bring the list to 61 words of which 41 are Chinese loans (two thirds): the first time this project lists a layer rebuilt syllable by syllable with the donor absent. But the same evidence lists 19 words for Hausa with Vietnamese, which share nothing, and 110 for Thai with Vietnamese with no Chinese-labelled word among them. What recurs is not only borrowed pieces. Any two languages build many words from the same parts in the same order (*twelve* from *ten* and *two*, *granddaughter* from *grandchild* and *girl*), and the pieces of such words recur opposite each other without any borrowing; Thai and Vietnamese also share calqued compounds. As it stands the evidence tells "built alike", which includes borrowed compounds but is wider. It needs a way to set aside pieces that are simply each other's translations before it can serve; not added to the tool.

## 120. Recurring pieces, repaired and tested again: the kinship false alarms are gone, one control still breaks it. Goal missed (`run_chunks2.py`)

Two repairs to section 119's evidence, developed on pairs already seen. *Different stems only*: a recurrence counts only when it comes from another word of the ranked language that shares with the word in hand no longer run of sounds than the stretch itself, so words built on one stem stop supporting each other. *Translations set aside*: a stretch that is a whole word translated by that one witness syllable counts for nothing. In development this took Hausa with Vietnamese from 19 listed words to none and Thai with Vietnamese from 110 to 19, and kept Japanese with Mandarin at 63 of 222 true pairs (sound alone 41) with 78 percent of candidates Chinese-labelled.

Test, rules committed first (d2ed3ea): six test pairs (two fresh), nine controls (six fresh).

| Kind | Ranked, witness | Sound alone: candidates (Chinese-labelled) | Pieces alone | Both together |
|---|---|---|---|---|
| test | Japanese, Vietnamese | 10 (5) | 17 (15) | 28 (**23**) |
| test | Japanese, White Hmong (fresh) | 0 | 9 (2) | 6 (3) |
| test | Vietnamese, White Hmong (fresh) | 4 (1) | 7 (1) | 7 (0) |
| test | White Hmong, Mandarin | 5 (2) | 0 | 4 (2) |
| test | White Hmong, Vietnamese | 1 (0) | 2 (0) | 2 (0) |
| test | Thai, Vietnamese | 14 (0) | 12 (0) | 19 (0) |
| control | Otomi, Mandarin (fresh) | 2 | **60** | 55 |
| control | eight others | 14 in all | 12 in all | 12 in all |

| Check | Needed | Result |
|---|---|---|
| Q1 Chinese-labelled listed, both over sound | 1.5 times | 3.5 times (28 against 8), met |
| Q2 Chinese-labelled share of candidates | 60% | 42% (28 of 66), missed |
| Q3 controls, both together minus sound alone | at most 10 words | **51**, missed |

**Goal missed.** Eight of nine controls are now quiet (12 words where sound alone gives 14), and Japanese with Vietnamese holds: 23 Chinese words listed where sound finds 5, and 82 percent of that list Chinese. But Otomi with Mandarin lists 55 words where nothing is shared. Otomi words carry recurring prefixes, and the stems-only repair, written for words that share a long run, does not see through that kind of building. And the gain is confined to Japanese: White Hmong and Thai, whose Chinese words are single syllables, have no pieces to recur.

Where this stands: recurring pieces are real evidence for one kind of layer, compounds borrowed whole into a language that then wore the sounds down, and they find such words with no sound resemblance and no donor list. They are not yet safe against languages with rich word-building of their own, and they say nothing about single-syllable loans. Kept as a script, not added to the tool.

## 121. Recurring pieces behind a sound gate: quiet on ten fresh controls. Goal met, for safety only (`run_chunks3.py`)

What Otomi with Mandarin listed in section 120 were pronoun sets (several Otomi words for "we" opposite *wǒmen*, *zánmen*) and verb endings that line up, with no resemblance of sound at all. Third repair: the pieces count only for words whose sound chance value is .02 or less. They can then strengthen a faint resemblance but cannot make a candidate out of none. On pairs already seen (not test figures):

| Ranked, witness | Sound alone | Both together, gated |
|---|---|---|
| Otomi, Mandarin (control) | 2 candidates | 7 (was 55) |
| Japanese, Mandarin | 41 of 222 true pairs | **61** of 222; 94 candidates, 75 Chinese-labelled |
| Japanese, Vietnamese | 10 candidates, 5 Chinese-labelled | 23 candidates, 14 Chinese-labelled |

No fresh pair with a Chinese layer and a syllable-marking witness is left, so the gain cannot be tested blind. Safety can: ten fresh controls, languages with much word-building of their own and no Chinese layer, rules committed first (232d47b).

| Check | Needed | Result |
|---|---|---|
| Both together minus sound alone, ten controls in all | at most 10 words | **−3** (23 against 26), met |
| Largest single control | at most 5 more | 2 (Qeqchi and Saramaccan with Mandarin), met |

**Goal met.** With the three repairs (different stems only, translations set aside, sound gate) the recurring-pieces evidence adds nothing where nothing is shared, in ten of ten fresh controls, and in development raises the true pairs listed for Japanese against Mandarin by half (41 to 61). It applies where the witness marks its syllables and the layer came in as compounds; it is kept as `dev_chunks2.py` with the options `min 2 stem excl gate.02`, not yet part of `find_layer.py`, and its gain rests on development pairs only.

## 122. Recurring pieces with the roles swapped, a blind test of the gain: a fifth more Chinese words, not the third asked for. Goal missed (`find_pieces.py`, `run_pieces_swap.py`)

The method of sections 119 to 121 was written out as one script, `find_pieces.py`, with every repair fixed in, and given a second way of working: with `swap` the ranked language is the one that marks its syllables and the witness's words are cut. That opens pairs on which the pieces had never been run, Vietnamese and White Hmong against Japanese. The script reproduces section 121's figure (94 candidates, 75 Chinese-labelled for Japanese with Mandarin). Rules committed first (9ddd970).

| Kind | Ranked, witness | Sound alone: candidates (Chinese-labelled) | Pieces alone | Both together |
|---|---|---|---|---|
| test | Vietnamese, Japanese | 37 (27) | 15 (13) | 43 (**33**) |
| test, no bar | White Hmong, Japanese | 1 (0) | 3 (0) | 0 |
| control | six pairs | 7 in all | 4 in all | 9 in all |

| Check | Needed | Result |
|---|---|---|
| Q1 Chinese-labelled words, both over sound alone | 1.3 times | **1.22** (33 against 27), missed |
| Q2 Chinese-labelled share of both-together candidates | 60% | 76.7% (33 of 43), met |
| Q3 controls: both minus sound, in all; largest single | at most 10; at most 5 | 2; 2, met |

**Goal missed** on Q1. Blind, the gain is a fifth, not the half seen in development on Japanese with Mandarin. What the test does confirm: the pieces by themselves, using no sound resemblance and no donor list, name 15 Vietnamese words of which 13 are Chinese loans; added to the sound evidence they bring 6 more Chinese words at no cost in cleanliness (77 percent against 73); and sixteen controls in two tests (sections 121 and this one) stay quiet.

So the standing of this second kind of evidence is: safe, real, and small. It moves the Chinese layer from about an eighth of its words to somewhat more, where one side marks syllables and the words came in as compounds; it does not turn that layer into one the method lists.

## 123. Telling syllables apart by tone as well: worse on every pair (`dev_pieces_tone.py`)

A development look, no goal set, on pairs already seen. Review issue #39 left tone open; the scorer drops it, and section 74 noted that it might matter for Chinese loans. The recurring-pieces evidence is the natural place to try it, since a Mandarin syllable with its tone is a narrower thing than the syllable alone.

| Ranked, witness | Both together, candidates (Chinese-labelled): without tone | With tone |
|---|---|---|
| Japanese, Mandarin | 94 (75) | 85 (67) |
| Vietnamese, Mandarin | 57 (43) | 49 (38) |
| Japanese, Vietnamese | 23 (14) | 16 (9) |
| Vietnamese, Japanese (swapped) | 43 (33) | 40 (30) |
| Otomi, Mandarin (control) | 7 (0) | 9 (0) |

Fewer loans on all four pairs and no gain in safety. Keeping the tone splits each syllable's occurrences over four or five tonal variants, and with two thousand words there are too few recurrences to afford that; the tone a borrowed syllable had in the source is in any case not kept by a borrower without tones. Tone stays out. This closes the open item under #39 for the one place it was thought likely to help.

## 124. French as witness by pronunciation: Malagasy is repaired, the pooled check fails on the two languages that are themselves French or Romance. Goal missed (`run_condition4.py`)

Section 97 left Malagasy with French under its bar (22 of 46, 48 percent) with French in ordinary spelling. As sections 98 and 99 did for English, the French list and the recorded French source words were turned into sounds (the rule-based converter of the epitran package). Rules committed first (1391df6); one failed start on a line lost in copying (4dcbfb3).

| Ranked | Found, source on the list | Found, source not on the list |
|---|---|---|
| Malagasy | 23 of 37 (**62%**; spelled: 48%) | 1 of 27 |
| English | 87 of 111 (78%) | 11 of 57 |
| Dutch | 46 of 57 (81%) | 5 of 29 |
| Romanian | 137 of 140 (98%) | 44 of 128 |
| Seychelles Creole | 78 of 84 (93%) | 11 of 27 |
| **All five** | **371 of 429 (86.5%)**, needed 70 | **72 of 268 (26.9%)**, at most 20 |

**Goal missed** on the second check; the first is met and so is the third (every pair at 50 percent or more, Malagasy now among them). The words found although their recorded source is not on the list come mostly from Romanian (44) and Seychelles Creole (11): a Romance language and a French-based creole, whose inherited words fit French without being the loan the database records. The tool's instructions exclude related languages for that reason, and these two should not have been in the rule that chose the pairs (it took every borrower of French). Read after the run, and so not a check: without them the second figure is 17 of 113 (15 percent).

What stands: pronouncing the witness repairs the Malagasy pair as it repaired the English ones, so three of the four pairs that failed in section 97 failed on spelling. Ket with Russian is the one left unexamined. *(Withdrawn in section 130: word by word the gain is five words against three lost, and the percentage rose mostly because nine words left the denominator.)*

## 125. The last pair under the bar in section 97, Ket with Russian: one sound written another way (`dev_ket_more.py`)

A development look, no goal set. Of the 31 Ket words missed although their Russian source is on the list, most hold the sound that Ket's transcription writes ɮ where Russian has *l*: *ɮampa* for lámpa, *ʃkoɮa* for škóla, *iɮi* for íli, *ɮes* for les. The scorer files ɮ, a lateral with friction, among the z-sounds, so each such word carries a mismatch that is no difference at all.

| Ket's forms | Loans with the source on the list found (of 54) | With `--more` | Found without the source on the list (of 36) |
|---|---|---|---|
| As transcribed | 23 (43%) | 27 | 1 |
| With ɮ written l | **33 (61%)** | 34 | 1 |

Written as the *l* it answers to, the pair is over section 97's bar of 50 percent. Self-seeding recovers only a little of this by itself (23 to 27): the words it learns from are the ones without the sound.

With this, each of the four pairs that failed in section 97 is traced to how one side was written, not to the method: English and French in historical spelling (sections 99 and 124, by test) and Ket's lateral (here, by a look). *(Corrected in section 130: the two English pairs by test, Ket by a look; the Malagasy pair is not shown to be repaired.)* The scorer's sound classes are left as they are, since changing them would move every earlier figure; the advice goes into the tool's notes: give both lists in the same kind of transcription, and write a lateral as *l* whatever its friction.

## 126. Soft seeding: it repairs the hard pairs and costs too much on the easy ones. Goal missed (`find_layer_soft.py`, `run_candidates6.py`)

Self-seeding as it stands learns a pair's table from the words already listed. For Ket (section 125) those are the words without the troublesome sound. Soft seeding learns from every near-fit instead: each word with a chance value of .2 or less, weighted by how far below .2 it is. Development, on pairs already seen (`dev_soft.py`, `dev_soft_wot.py`; not test figures):

| Case | Plain | Hard seeding (the tool's `--more`) | Soft seeding |
|---|---|---|---|
| Ket with Russian, loans with the source on the list (of 54) | 23 | 27 | **34** (37 with a tighter setting and three rounds) |
| Turkic layer of Hungarian, section 111's setup (of 89) | 50 | 59 | **68** (70); 66 of 73 source-matched candidates loans |

On Ket it does by itself what rewriting the lateral did by hand (33), and it takes the old Hungarian layer from 56 to 76 percent on the natural word list. Then the check where it was not developed, the 79 pairs of section 89, rules committed first (b781659):

| Check | Needed | Result |
|---|---|---|
| Q1 soft-seeded candidates with a loan label | 80% | **78.8%** (3,091 of 3,921), missed (hard seeding: 84.5%) |
| Q2 loan-labelled candidates, soft over hard | 1.05 | **1.028** (3,091 against 3,008), missed |
| Q3 candidates under shuffled meanings | at most 2% of real | 0.26% (10 words), met |

**Goal missed**, so soft seeding does not replace hard seeding in the tool. On pairs whose layer is already well found it adds 362 candidates of which 83 are labelled loans: learning from near-fits loosens the table as much as it sharpens it when there is nothing systematic left to learn. It stays safe under shuffling. The gain is specific to pairs where a regular difference hides part of the layer (a transcription mismatch, an old sound change with the sources on the list), and nothing here tells such a pair from the others in advance. It is kept as a separate file for that use, with its development figures marked as such.

## 127. Soft seeding on the Germanic layer of Finnic: it needs something to start from, and without that it trains on noise (`dev_soft_finnic.py`)

A development look, no goal set. Soft seeding lifted the old Turkic layer of Hungarian from 56 to 76 percent (section 126). The Germanic words of Finnic also differ from their sources by regular substitutions, so it was tried there, against reconstructed Proto-Germanic (section 102) and Gothic (section 114), eight Finnic languages pooled, with three Samoyedic languages as controls.

| Witness | Seeding | Candidates | Labelled loans among them | Germanic loans found | Candidates in the 3 controls |
|---|---|---|---|---|---|
| Proto-Germanic | none, or soft with the tool's rule that ten words must be listed first | 28 | 27 | 7 of 269 | 3 |
| Proto-Germanic | soft, allowed to start without a list, one round | 84 | 51 | 10 | 6 |
| Proto-Germanic | the same, three rounds | 117 | 67 | 15 | 31 |
| Gothic | none | 28 | 26 | 6 of 182 | 0 |
| Gothic | soft, allowed to start without a list, three rounds | 131 | 89 | 19 | 27 |

Under the tool's rule the seeding never starts here: no Finnic language has ten listed words to learn from. Let loose without that rule it does find a few more Germanic loans (7 to 15, 6 to 19), but the lists fill with other words and the controls, which share nothing with Germanic, get lists of their own (3 to 31, 0 to 27). With no solid core, the table learns from chance resemblances and then finds more of them. The rule that seeding needs a list to start from is what keeps it honest, and the Finnic layer does not supply one.

This is the difference from Hungarian once more: there the reconstructed sources gave fifty sure words to learn from, here the witness lists give three or four.

## 128. Review issue #70: the seeded scores are now exported and audited; end-to-end refits under permutation give a list in 16 percent of runs. Goal missed by one run (`run_calib3.py`)

The reviewer reproduced ten tables of sections 112 to 125 and found one implementation fault and one gap in calibration.

**The fault.** With `--more`, `find_layer.py` ranked candidates by the stronger of two chance values but wrote out only the first one and its partner, so a listed word's file entry did not show why it was listed (285 of 362 listings in three directions had a lower seeded value than the one exported). No count changes, but single decisions could not be audited. Fixed: both files now carry `row`, both chance values, both partners, `winning_pass` and `evidence` (the ranking statistic), and the header states the rule. A fifth self-test checks, on a plain and a seeded run, that `evidence` is the stronger of the two exported values, that sorting by it with ties in row order gives exactly the emitted list, and that `winning_pass` names the stronger score. It passes: Kanuri with Swahili, 66 candidates with `--more`, 57 won by the seeded score, none with a changed partner.

**The gap.** The internal shuffles re-score under the seeded table but do not learn it again. The whole procedure was therefore repeated from scratch on shuffled data: the first 20 of the 79 pairs, witness meanings shuffled with ten seeds each, `--more` on, rules committed first (3e6648f).

| Check | Needed | Result |
|---|---|---|
| Q1 shuffled runs with any candidate | at most 15% | **16.0%** (32 of 200), missed |
| Q2 mean candidates per shuffled run | at most 0.3 | 0.23 (highest 6), met |

**Goal missed**, by one run in two hundred. Two readings. First, the lists that appear under permutation are short (0.23 words a run against 66 for the same pairs unshuffled), so the 10 percent cut holds in the sense it was built for; but a list of one or two candidates is no evidence, and the tool's notes now say so. Second, and more to the reviewer's point: **in none of the 200 shuffled runs did the seeding start**, since a shuffled pair never yields the ten listed words it needs. So refitting end to end under permutation never exercises the seeded score at all. What these runs calibrate is the plain candidate cut (16 percent here against 8 percent on other pairs in section 88); the better-of-two score is covered only by the internal shuffles, which use the table learned from the real data. Whether that table gives shuffled words an advantage could be tested only by planting a layer in shuffled data, which has not been done.

Other points of the review, taken as read: the Chinese figures of section 117 rest on two directions of one pair (Japanese and Vietnamese), so they describe that pair, not the donor; a loan label or a same-source match is not an independent etymology; section 121's control total (23 against 26) hides seven losses and four additions; section 124's Malagasy figures have different denominators (46 spelled, 37 pronounced), so the two percentages are not a paired comparison.

## 129. The seeded score against a null in which the seeding does start: chance words gain nothing. Goal met (`run_calib4.py`)

Section 128 left one question open: under plain permutation the seeding never starts, so the stronger-of-two score had not been tested against a null. A null was built in which it does start. For 20 pairs and three seeds each, the witness's meanings were shuffled, and then 40 meanings were given a planted entry: the ranked language's own word with three regular changes (p to b, s to ʃ, l to r). The planted words are a true layer with regularities of its own to learn; every other word is chance. Rules committed first (70a99c2).

| | Plain | With `--more` |
|---|---|---|
| Runs in which the seeding started | | 60 of 60 |
| Planted words on the candidate list (of 2,400) | 2,194 | 2,216 |
| Candidates that are not planted | 178 | **155** |

| Check | Needed | Result |
|---|---|---|
| Q1 not-planted share of seeded candidates | at most 10% | 6.5% (155 of 2,371), met |
| Q2 not-planted candidates, seeded against plain | at most 1.5 times plus five (272) | 155 against 178, met |

**Goal met.** With a table learned from a real layer in the data, chance words are listed no more often than without it, a little less in fact, and they stay under the tenth the cut is built to allow. The better of two scores is calibrated in the case that matters, a pair where seeding has something to learn. (The planted changes were made on written forms and are few; a layer with heavier regular change was not tried.)

This closes the first open item of review issue #70 in the ledger.

## 130. Two more items of review issue #70: the family-level statistic with each meaning left out, and the Malagasy words one by one (`describe_family_loo.py`)

Descriptions, no goal set.

**Family-level detection (section 116), unrounded, with each well-fitting meaning left out in turn and the shuffles redone.**

| Case | Real | Shuffled mean, sd | Deviations | Lowest when one meaning is left out | Still detected in |
|---|---|---|---|---|---|
| P1 Finnic with Lithuanian, Latvian | 4 | 0.60, 0.940 | 3.616 | 3.261 | 1 of 4 |
| P2 Saami with Proto-Germanic, Gothic | 10 | 0.65, 0.745 | 12.548 | 7.837 | **10 of 10** |
| P3 Volga and Permic with four Indo-Iranian lists | 5 | 0.45, 0.686 | 6.629 | 4.775 | 4 of 5 |
| Control: Volga and Permic with Aymara, Thai (the false alarm) | 2 | 0.15, 0.366 | 5.050 | 0.824 | **0 of 2** |
| Control: Samoyedic with Proto-Germanic, Gothic | 3 | 0.50, 0.827 | 3.022 | 1.706 | 0 of 3 |
| Other four controls | 0 to 2 | | −0.4 to 2.2 | | none |

The false alarm of section 116 falls to 0.8 deviations when either of its two meanings is removed; the Saami case stays above 7.8 whichever is removed; P3 drops under the bar once in five. A rule "detected only if still detected with any one meaning left out" would have given one case of three and no control. That rule is stated here after seeing these figures, so it is a proposal for a later test, not a result.

**Malagasy with French, word by word (sections 97 and 124).** The two percentages there, 22 of 46 spelled and 23 of 37 pronounced, have different denominators. The same 46 words:

| Spelled (section 97) | Pronounced: source on list, found | Source on list, missed | Source no longer on list |
|---|---|---|---|
| Source on list, found (22) | 18 | 3 | 1 |
| Source on list, missed (24) | 5 | 11 | 8 |

Pronouncing French gained five words and lost three among those whose source stays on the list; nine words left the "source on list" group because the pronounced source no longer matches a pronounced entry by the rule. The rise from 48 to 62 percent is therefore mostly a change of denominator. **Section 124's statement that pronunciation repairs the Malagasy pair is withdrawn**, and with it section 125's count of three pairs traced to spelling by test: the two English pairs are (section 99), Malagasy is not shown, Ket is traced by a look (section 125).

## 131. The leave-one-meaning-out rule for family-level detection, tested: safe on ten controls, and the Finnic layer does not survive it. Goal missed (`run_family_loo.py`)

The rule proposed in section 130: a family-level layer is detected only if section 116's statistic detects it and still does with any one of its well-fitting meanings left out. Rules committed first (709b00b).

| Kind | Group, donor-side lists | Meanings at 2.5 or more | Deviations | Lowest with one left out | Detected by the rule |
|---|---|---|---|---|---|
| case | Saami with Swedish, Old Norse | 9 | 11.1 | 8.0 | **yes** (9 of 9) |
| case | Finnic with Proto-Germanic, Gothic | 3 | 6.2 | 2.5 | no (0 of 3) |
| control | Volga and Permic with Basque, Hausa | 2 | not defined (every shuffle gave 0) | 1.9 | no (plain rule: yes) |
| control | nine others | 0 to 2 | −0.6 to 4.4 | | no |

| Check | Needed | Result |
|---|---|---|
| Q1 both cases detected by the rule | 2 | 1 of 2, missed |
| Q2 controls detected by the rule | 0 of 10 | 0 of 10, met (the plain rule alarms on one) |

**Goal missed** on Q1. The rule does what it was proposed for: ten fresh controls are quiet under it, where the plain rule alarms again on a pair of meanings (and its deviations are not even defined when every shuffle gives zero). And it gives the honest verdict on the layer this part of the report has circled since section 92: the old Germanic layer of Finnic rests, at family level, on three meanings, and falls under the bar when any one of them is removed. The Scandinavian layer of Saami, recent and large, passes with room to spare.

Family-level detection with this rule is safe (0 of 10 here; it would also have cleared section 116's seven) and sees the layers the tool already sees. It does not reach the old one.

## 132. The Germanic layer of Finnic on fuller word lists: detected at 29 and 33 standard deviations, 197 candidates against 9 in the controls. Goal met (`run_finnic_ids.py`)

Sections 92 to 131 looked for this layer in UraLex's 313 basic meanings and found one to three words in a hundred. Basic vocabulary is where loans are fewest and most worn, and the words every handbook cites for this layer (king, gold, rye, needle, kettle) are not in it. The Intercontinental Dictionary Series has Finnish and Estonian lists of some 1,700 words, never used here. They were run, with the tool as published, against the reconstructed Proto-Germanic list of section 102 (entries for 978 meanings), with four Uralic languages of Siberia as controls. Rules committed first (8396d9f).

| Kind | Ranked | Words with a counterpart | Deviations over the shuffles | Detected | Strict list | Candidates |
|---|---|---|---|---|---|---|
| case | Finnish | 1,306 | **29.3** | yes | 47 | **71** |
| case | Estonian | 1,262 | **33.3** | yes | 90 | **126** |
| control | Nenets | 1,028 | 1.2 | no | 0 | 0 |
| control | Selkup | 977 | 0.7 | no | 0 | 2 |
| control | Khanty | 1,105 | 4.8 | no | 0 | 6 |
| control | Mansi | 1,155 | 3.5 | no | 0 | 1 |

**Goal met**: both detected, no control detected, 197 candidates against 9.

What is on the lists (`results/finnic_ids_candidates.csv`). The lists carry no loan labels, so this is a reading by eye and no count is offered. The Finnish list opens *kuningas* with \*kuningaz, *kattila* with \*katilaz, *tasku*, *ankkuri*, *sakset* with \*sahsa, *saippua* with \*saipō, and goes on through *ruis* with \*rugiz, *kaunis* with \*skauniz, *viikko* with \*wikō, *neula* with \*nēθlō, *viisas* with \*wīsaz, *kulta* with \*gulθa, *airo* with \*airō, *mitata* with \*metana, *juusto* with \*justaz, *lukko*, *luvata*, *suru*, and *maha* with \*magô, the "belly" from "stomach" that section 96 named as out of reach. The Estonian list adds *rõngas*'s relative *ring* with \*hringaz, *rikas* with \*rīkijaz, *taigen* with \*daigaz, *laenama*, *ike* with \*juka. Old loans of the kind the handbooks date to Proto-Germanic or early Norse times stand beside later ones from Swedish and Low German (*tuoli*, *lasi*, *piippu*, *viini*; Estonian *haamer*, *klaas*, *kleit*), which a reconstructed Germanic list fits just as well; the tool does not tell the two ages apart. The few control candidates are the old pan-Eurasian look-alikes (*nimi* and its kin with \*namô) and chance.

What this changes. The verdict of sections 92 to 131, that this layer cannot be listed, was a verdict on a 313-meaning basic list. Given a word list of ordinary size and a reconstruction of the donor with meanings attached through its descendants, the unchanged tool detects the layer far beyond any doubt and lists it by the hundred, with controls nearly empty. The condition stated in section 97 holds here too: the words listed are those whose source stands on the other list under the same meaning; there were simply too few of them among 313 basic meanings to see. What remains unmeasured is the share of the candidates that are loans, and of the old ones among them, for want of labels on these lists.

## 133. Other old layers on fuller word lists: seven of seven detected, one control too, and most of what is listed is modern. Goal missed (`run_old_layers_ids.py`)

Section 132's design on other old layers of Uralic languages, with living witnesses, rules committed first (aadcedf).

| Kind | Ranked, witness | Deviations | Detected | Candidates |
|---|---|---|---|---|
| case | Finnish, Lithuanian | 17.7 | yes | 63 |
| case | Estonian, Latvian | 47.0 | yes | 134 |
| case | Erzya Mordvin, Lithuanian | 14.6 | yes | 43 |
| case | Northern Saami, Proto-Germanic | 17.3 | yes | 70 |
| case | Udmurt, Ossetic | 19.7 | yes | 56 |
| case | Komi, Ossetic | 8.4 | yes | 52 |
| case | Hungarian, Ossetic | 12.6 | yes | 47 |
| control | Khanty, Lithuanian | 8.1 | **yes** | 2 |
| control | five others | 0.9 to 4.6 | no | 21 in all |

**Goal missed**: seven of seven cases (needed four), but one of six controls detected (needed none).

Reading the lists (by eye; no labels) explains both halves. What is shared is in the first place modern: *krokodil*, *laguuni*, *bambu*, *armeija* in Finnish and Lithuanian; *okean*, *skulʸptor*, *soldat*, *kolbasa* in Udmurt and Ossetic, both of which took them from Russian. Khanty and Lithuanian share Russian words too (*tarakan*, *lampa*), which is the false alarm: a shared layer is there, only not the one the test was built for. These runs gave no known source, and two languages of the same modern world always share one.

Under the modern words the old layers are there to see. Finnish with Lithuanian lists *kirves* with kir̃vis (axe), *seinä* with síena (wall), *olut* with alùs (beer), *laiva* with laĩvas, *porsas* with par̃šas, *villa* with vìlna, *silta* with tìltas (bridge), *ratas* with rãtas (wheel), *papu* with pupà, textbook Baltic loans. Hungarian with Ossetic lists *híd* with хид (bridge), *méreg* with марг (poison), *ezüst* with æвзист (silver), *kard* with кард (sword), *üveg* with авг (glass), *gazdag* with хъæздыг (rich), *részeg* with расыг (drunk), the Alanic loans of Hungarian.

This also qualifies section 132: its lists mix old Germanic loans with later ones, and here the later, shared-modern part is the larger. The proper run sets the modern sources aside first, which is what the tool's known-source option is for; that is the next section.

## 134. Old layers on fuller lists with the modern sources set aside: the Germanic and Baltic layers of Finnic and Saami stand, the controls list nothing, one control still passes the detector. Goal missed (`run_old_layers_ids2.py`)

Sections 132 and 133 again with Russian, French and Spanish given as known sources, so that words the two languages share through the modern world are set aside before anything is counted. Rules committed first (227ed68).

| Kind | Ranked, witness | Deviations | Detected | Candidates |
|---|---|---|---|---|
| case | Finnish, Proto-Germanic | 18.3 | yes | 42 |
| case | Estonian, Proto-Germanic | 26.0 | yes | 77 |
| case | Northern Saami, Proto-Germanic | 11.1 | yes | 23 |
| case | Estonian, Latvian | 19.7 | yes | 43 |
| case | Finnish, Lithuanian | 5.7 | yes | 6 |
| case | Erzya Mordvin, Lithuanian | 0.6 | no | 0 |
| case | Udmurt, Komi, Hungarian with Ossetic | 2.0, 0.2, 3.7 | no | 2, 2, 0 |
| control | Khanty, Lithuanian | 5.2 | **yes** | 0 |
| control | five others | −1.0 to 1.5 | no | 0 |

| Check | Needed | Result |
|---|---|---|
| Q1 cases detected | 5 of 9 | 5 of 9, met |
| Q2 controls detected | 0 of 6 | 1 of 6, missed (5.2 against a bar of 5, with no candidate) |

**Goal missed** on Q2, by a control that passes the detector at 5.2 deviations and lists nothing. Across the six controls the candidate lists are empty; across the nine cases they hold 195 words.

What is now on the lists, modern words gone (by eye; `results/old_layers_ids2_candidates.csv`):

- **Finnish with Proto-Germanic, 42 words**: *kuningas* (king), *sakset* (scissors), *saippua* (soap), *kampa* (comb), *hunaja* (honey), *airo* (oar), *kaunis* (beautiful), *viikko* (week), *neula* (needle), *viisas* (wise), *ainoa* (only), *mitata* (measure), *juusto* (cheese), *napa*, *sukka*, *hattu*, *olut*, *leikkiä*, *vati*, *hovi*, *valas* (whale), *saha* (saw), *helvetti* (hell), *maha*, *pukki*, *haikara*, *akseli*, *lasi*, *kannu*, *pannu*, *tasku*, *vahti*, each beside its Germanic counterpart. Nearly every one is a Germanic loan of the handbooks, older and younger together; a handful are not (*tytär* and *villa*, which the handbooks give to Baltic; *nyt*, *vai*).
- **Northern Saami with Proto-Germanic, 23 words**: *gonagas* with \*kuningaz, *airu*, *nállu* (needle), *dáigi* (dough), *diggi* with \*θinga, *mánnu* (moon), *stuoris* (big), *ullu* (wool), *duopmu* with \*dōmaz, *láse*, *bievdi* with \*burda.
- **Finnish with Lithuanian, 6 words**: *kirves* (axe), *olut* (beer), *purje* (sail), *laiva* (ship), *sielu*, *luola*: short, and mostly Baltic loans.
- The Iranian cases and Erzya fall away: what section 133 detected there was the shared modern layer, and the old one is too small or too changed against a living witness.

So the layer this report could not reach from section 92 on is listed after all: forty-two words of Finnish, nearly all right, with nothing listed in six controls. Three things made the difference, none of them a change to the method: a word list of ordinary size instead of 313 basic meanings; a reconstruction on the donor side; and the tool's own known-source option to clear away the modern layer. The share of right words is a reading by eye and stays uncounted until these lists have labels.

## 135. The Finnish and Estonian lists against the labels there are: every covered candidate is a labelled loan (`describe_finnic_ids_labels.py`)

A description, no goal set. Sections 132 and 134 could only read their lists by eye. A small part of them can be checked by rule: where a candidate, brought to ordinary spelling, is also a word of UraLex, UraLex's loan label applies.

| Language, list | Candidates | Also in UraLex | Labelled loan | Labelled Germanic |
|---|---|---|---|---|
| Finnish, known sources set aside (section 134) | 42 | 4 | 4 | 4 |
| Estonian, the same | 77 | 2 | 2 | 2 |
| Finnish, plain (section 132) | 71 | 9 | 9 | 4 (the other five Baltic or older Indo-European) |
| Estonian, plain | 126 | 6 | 6 | 2 |
| For comparison: all words of the Finnish list that are in UraLex | | 258 | 78 (30%) | 36 (14%) |
| All words of the Estonian list that are in UraLex | | 176 | 61 (35%) | 26 (15%) |

The overlap is small, because the candidates are mostly outside basic vocabulary (which is the point of section 132). Where it exists it is unanimous: 15 of 15 covered candidates of the plain lists are labelled loans against a base rate of about a third, and all 6 covered candidates of the lists with modern sources set aside are labelled Germanic against a base rate of about one in seven. Six of six at one in seven is not chance, and it is the only part of the by-eye reading of section 134 that a rule can confirm with the data at hand.

## 136. A layer counts only with a list: no claim on 28 fresh controls. Goal met (`run_old_layers_ids3.py`)

Section 134's one false alarm passed the detector at 5.2 deviations with an empty candidate list. The rule drawn from it: a layer is claimed only if the detector fires and the candidate list holds ten words or more. Tested on 28 runs never made before: Nenets, Selkup, Khanty and Mansi, each against Latvian, Sanskrit, Avestan, Persian, reconstructed Proto-Germanic, Old Norse and Gothic, with Russian, French and Spanish as known sources. Rules committed first (93842aa).

| | Result |
|---|---|
| Controls claimed by the rule | **0 of 28** (needed 0) |
| Controls passing the detector alone | 1 (Mansi with Persian, 5.6 deviations, no candidate) |
| Candidates over all 28 runs | 10 (the longest list 6 words) |

**Goal met.** The detector alone fires once more on a pair that lists nothing; the rule claims nothing in 28 runs. Applied to section 134 it keeps four of the five detections (Finnish, Estonian and Northern Saami with Proto-Germanic at 42, 77 and 23 words; Estonian with Latvian at 43) and drops Finnish with Lithuanian (6 words) together with the false alarm. `find_layer.py` now states the claim on its last line and returns it as `claimed`; the self-test is unaffected.

Where the Finnic question stands after sections 132 to 136: with a word list of ordinary size, a reconstructed donor list and the modern sources set aside, the tool claims the Germanic layer for Finnish, Estonian and Northern Saami and lists 142 words; it claims nothing for 34 control runs (6 in section 134, 28 here); the six listed words that labels can check are all Germanic loans (section 135).

## 137. The claim rule on another kind of data: 0 of 201 unrelated pairs claimed, 64 of 79 pairs with a shared layer claimed. Goal met (`run_claim_wold.py`)

Section 136 tested the rule (a layer is claimed only if the detector fires and the candidate list holds ten words or more) on one kind of negative. Here it goes through the tool, as a user would run it, on the world loanword database: the 201 pairs of unrelated languages with no recorded common layer and no same-source loanword by rule, and the 79 pairs with 20 same-source shared words or more. English is the known source. Rules committed first (c4fa618).

| | Result | Needed |
|---|---|---|
| Unrelated pairs claimed | **0 of 201** | at most 2% |
| the detector alone on them | 1 (Hawaiian with White Hmong, 5.5 deviations, no candidate) | |
| candidates over the 201 pairs | 78 in all; the longest list 4 words; 156 pairs list nothing | |
| Pairs with a shared layer claimed | **64 of 79 = 81%** | at least 70% |
| the detector alone on them | 69 | |

**Goal met.** Not blind in part, as declared: an earlier detector had been run on all these pairs, and section 83 had found that 72% of the 79 listed ten words or more. The candidate lists of the negatives and the rule's outcome were new.

The rule costs five true pairs that the detector alone has (lists of 0 to 8 words: Kanuri with Tarifiyt Berber, Ket with Kildin Saami, Ket with Sakha, Kalina with Yaqui, Japanese with Vietnamese) and removes the detector's one false alarm. Of the 15 pairs not claimed, eight involve Tarifiyt Berber or Yaqui against a distant language sharing Spanish or Arabic words, and two are the Japanese and Ket pairs already known as weak (sections 117, 125).

Taken with section 136, the rule has now claimed nothing in 235 negative runs of two kinds (201 here, 28 there, 6 in section 134), where the detector alone fired three times. The summing step was started once with a wrong folder argument and stopped before reading any result; the runs themselves were not repeated.

## 138. Old layers outside Uralic: 8 of 9 claimed, none of 9 unrelated controls, 1 of 6 related controls. Goal met (`run_old_layers_ids4.py`)

Every counted success with an old layer so far was Uralic. This run takes 24 pairs never run before, from the series' word lists, with English and Spanish as known sources and the claim rule of section 136. Rules committed first (eab8aba).

| Case | Deviations | Candidates | Claimed |
|---|---|---|---|
| Armenian with Persian | 16.2 | 29 | yes |
| Albanian with Latin | 9.6 | 3 | **no** |
| Welsh with Latin | 11.0 | 17 | yes |
| Breton with Latin | 17.1 | 21 | yes |
| Romanian with Old Church Slavonic | 25.2 | 72 | yes |
| Hungarian with Old Church Slavonic | 15.7 | 36 | yes |
| Lezgian with Azerbaijani | 82.7 | 313 | yes |
| Avar with Persian | 16.9 | 52 | yes |
| Romani with Modern Greek | 9.7 | 26 | yes |

| Check | Result | Needed |
|---|---|---|
| Q1 cases claimed | **8 of 9** | two thirds |
| Q2 unrelated controls claimed (Hawaiian, Maori, Tongan, Mapudungun, Seri, Tlingit, Central Thai, Guarani, Shipibo-Conibo against the same witnesses) | **0 of 9** (no detection; longest list 4 words) | 0 |
| Q3 distantly related controls claimed | **1 of 6**: Lithuanian with Sanskrit (16.6 deviations, 22 words) | at most 1 |

**Goal met.** What the lists hold, read by eye (there are no labels for these lists, so this is no count): Hungarian's 36 are the textbook Slavic loans (*barázda, medve, lapát, szomszéd, király, péntek, széna, szolga, patak, tiszta*); Armenian's 29 are Iranian loans and words that travelled with Persian (*panir, hazar, žamanak, dašt, nav, axor̃*); Romani's 26 are its Greek layer (*luludži, kokalo, drom, efta, paraštuyi*); Welsh's 17 are mostly Latin loans (*ffenestr, llusern, diawl, poen, llafur, disgybl, torf*) with two or three inherited words among them (*ieuanc* with *iuvenis*, *heddiw* with *hodie*). Albanian with Latin is detected but lists three words (*argjend, rrotë, shigjetë*): the Latin layer of Albanian is large but worn down too far in sound for the general table.

The one claimed control shows the limit that Q3 was there to find. Lithuanian with Sanskrit lists *naktìs* with *nakta-*, *vil̃kas* with *vṛka-*, *ugnìs* with *agni-*, *aštuonì* with *aṣṭan-*: inherited words, not loans. **Between related languages the tool cannot tell a borrowed layer from common inheritance; a claim there means "shared vocabulary beyond chance", and the five Indo-European cases above are safe only because their lists can be read.** The other five related pairs, more worn apart, claim nothing (Latvian with Ancient Greek passes the detector at 6.5 with an empty list, the pattern the claim rule exists for).

Where old layers stand: with the source or a close relative on the list, the tool has now claimed 12 of 18 old or middle-aged layers in two families' worth of settings (4 of 9 Uralic cases in section 134 under the rule, 8 of 9 here) and none of 244 unrelated controls (sections 134, 136, 137 and here). Not reached: layers whose source has no relative on any list (sections 93 to 109), layers worn down in sound (Albanian, the Iranian words of Permic), and layers too small for the list (Erzya with Baltic).

## 139. The worn Iranian layer against four relatives at once: 1 of 5 claimed. Goal missed (`run_old_layers_ids5.py`)

The Iranian words of the Volga and Permic languages and of Hungarian come from no single attested language. This run puts four relatives of the source (Sanskrit, Avestan, Persian, Ossetic) into one witness list. Known sources Russian, English, Spanish; rules committed first (a298e1e).

| Ranked | Deviations | Candidates | Claimed |
|---|---|---|---|
| Udmurt | 8.2 | 11 | yes |
| Komi | 2.7 | 1 | no |
| Mari | 6.0 | 9 | no |
| Hungarian | 5.2 | 0 | no |
| Erzya Mordvin | 4.4 | 7 | no |
| 8 controls | at most 6.9 | at most 2 | none |

**Goal missed** on Q1 (1 of 5; needed 3). Q2 met (0 of 8).

Three things the lists show. (1) The one claim is not the old layer. Udmurt's eleven are recent words of Persian or Arabic origin that came through Tatar (*kagaz* paper, *adʸami* person, *vakɩt* time, *dunʸnʸe* world) and two Russian words that Ossetic borrowed as well; only *gadʸ* and *kuaka* could be older, and *mon* with *mæn* ("I") is chance. So the old Indo-Iranian words of these languages are found in none of the five. (2) Setting Russian aside leaks when the witness itself borrowed from Russian: *krolik* is listed for Komi and Mari because Ossetic has it. (3) One control was badly chosen: Central Thai has a real Sanskrit layer, and the detector (6.9) and its two candidates (*hima*, *anujñā*) are right. It is not claimed, so Q2 stands, but it was no clean control.

Merging relatives of the source into one list does not reach a worn layer. That closes the cheap routes to it: a single relative (sections 133, 134), reconstructed forms where a reconstruction exists (that one worked for Germanic, section 132), several relatives pooled (sections 93, 94, here).

## 140. An old source on no list, two unrelated borrowers compared: 3 of 8 claimed. Goal missed (`run_two_borrowers_old.py`)

The lost-language case proper: the source and all its relatives are withheld, and two unrelated languages that both borrowed from it are compared with each other. Section 137 showed this works for recent sources (64 of 79). Here the common source is old. Known sources English and Spanish only; rules committed first (ca02813).

| Ranked, witness (common source) | Deviations | Candidates | Claimed |
|---|---|---|---|
| Hungarian, Romanian (Slavic) | 6.0 | 12 | yes |
| Hungarian, Albanian (Slavic) | 5.6 | 11 | yes |
| Armenian, Avar (Persian) | 4.0 | 3 | no |
| Armenian, Lezgian (Persian) | 2.5 | 7 | no |
| Armenian, Azerbaijani (Persian) | 4.5 | 15 | no (not detected) |
| Basque, Welsh (Latin) | 4.1 | 0 | no |
| Basque, Breton (Latin) | 9.1 | 25 | yes |
| Basque, Albanian (Latin) | 3.4 | 6 | no |
| 10 controls | at most 3.8 | at most 2 | none |

**Goal missed** on Q1 (3 of 8; needed 5). Q2 met (0 of 10).

What the three claims are, read by eye. Hungarian with Albanian is the intended thing in part: *kovács, széna, barázda, lapát, rab* are Slavic in both, beside Turkish words in both (*csizma, dohány, teve*) and one chance pair. Hungarian with Romanian mixes Slavic words in both (*barázda, lapát, pap, gereblye*) with Hungarian words borrowed by Romanian (*hotar, tăgădui, făgădui*): direct contact, not a third source. Basque with Breton is neither: its 25 are French words in both (*papillon, serviette, allumette, casquette*), recent, and listed because French was not among the known sources. So one claim of eight shows an old absent source, and thinly.

Where the candidates of the unclaimed pairs are right (Armenian with Azerbaijani: *žamanak, darman, taxtak, panir, bampak, mex, kuyr*; Basque with Albanian: *errota* with *rrotë*, *sekale* with *thekër*), the words are there but too few rise above chance: two borrowers each wear the word down their own way, and the comparison pays for both.

**The lost-language case stands so: a recent absent source with a large layer in both borrowers is found (section 137); an old absent source is not found reliably, and what is found needs reading to tell a third source from direct contact or a recent common donor.** Safety held again: no control claimed.

## 141. An absent source and three borrowers in one witness list: 7 of 8 claimed, no control. Goal met (`run_merged_borrowers.py`)

Section 140 compared two borrowers one to one and reached an old absent source in 3 of 8 cases. A development look on those same pairs (`dev_merged_borrowers.py`) showed that putting three borrowers into ONE witness list helps: Armenian went from 4.0, 2.5 and 4.5 deviations to 9.0 and a claim, Hungarian from 6.0 to 12.6 (Basque did not move). This run tests that on eight configurations never run, each with a far language against the same witness list as control. The source and its whole family are withheld; known sources English and Spanish. Rules committed first (fe55efb).

| Ranked | Witness list | Deviations | Candidates | Claimed | Control on the same list |
|---|---|---|---|---|---|
| Chechen | Armenian, Albanian, Udmurt | 7.5 | 29 | yes | Hawaiian: 0.5, 2 words |
| Lak | Armenian, Albanian, Mari | 16.2 | 28 | yes | Maori: 1.2, none |
| Mari | Armenian, Albanian, Avar | 9.9 | 26 | yes | Tongan: 3.8, none |
| Albanian | Armenian, Lezgian, Mari | 14.1 | 32 | yes | Tlingit: 0.3, none |
| Dargwa | Armenian, Romanian, Udmurt | 9.5 | 34 | yes | Seri: -0.9, none |
| Komi | Hungarian, Romanian, Albanian | 11.9 | 39 | yes | Mapudungun: -1.1, none |
| Romanian | Hungarian, Komi, Estonian | 14.2 | 34 | yes | Guarani: 0.5, none |
| Welsh | Basque, Albanian, Hungarian | 5.6 | 0 | **no** | Central Thai: 0.7, none |

**Goal met**: Q1 7 of 8 claimed (needed 5); Q2 0 of 8 controls.

What the lists hold, read by eye (no labels exist for these lists; a reading, not a count). They do hold the absent sources, and more than one of them at a time:

- **Albanian** (32): almost wholly the Ottoman layer, shared with Lezgian, Armenian and Mari, none of which is Turkish, Arabic or Persian: *adet, jetim, akrep, mejit, deve, pazar, pambuk, jastëk, shahin, xhenet, dynja, hendek, top, hasër, penxhere, hallë, shahit*. This is the cleanest case: a source on no list, recovered from three unrelated borrowers.
- **Lak, Dargwa, Chechen**: the same Islamic-world words (*dushman, darman, taxta, adat, bazar, tuxum, dunya, adam, xalq, sihir, chirag*) mixed with recent Russian words shared with Udmurt and Mari (*yubka, nalog, ruchka, palto, rul, akula, nol*). Two absent sources of different age in one list.
- **Mari**: mostly Russian words shared with Avar, some Islamic-world words (*tushman, namus, kagaz, sagat, pazar*).
- **Romanian** and **Komi**: Slavic words on both sides, one side's old and the other's Russian (*nicovală* with *nakövalnya*, *sticlă* with *steklö*, *nădejde* with *nadeya*, *iad* with *ad*, *jertfă* with *žertva*, *popă* with *pop*, *coasă* with *kosa*), beside Hungarian words in Romanian (direct contact, declared) and a few chance pairs of short words (*ti* with *ti*, *mamă* with *mam*).
- **Welsh** against Basque, Albanian and Hungarian is detected (5.6) and lists nothing: the Latin layer is not reached this way, as in section 140.

**For the lost-language case this is the working recipe so far: not two borrowers compared, but one borrower ranked against a list holding several others.** It finds that an absent source exists and lists words of it. It does not say how many sources there are or which word belongs to which; in these lists a recent one (Russian) and an older one (the Islamic world's words) lie side by side and are told apart only by reading. The Latin cases fail both ways of asking.

## 142. The planted layer recounted by exact row: 7.8% other, goal still met (`run_calib5.py`, review issue #74)

The reviewer of issue #74 found a counting fault in section 129. The planted witness word is made from the first ranked form of a meaning, but section 129 credited every listed row of that meaning, so a synonym on the list counted as planted (three runs showed more than 40 hits of 40). The same 60 runs are recounted here with a row credited only if it is the very form the planted word was made from; everything else, synonyms included, is "other". Rules committed first (d26218b); not blind, as declared.

| | Section 129's count | By exact row |
|---|---|---|
| Seeded candidates that are not planted | 155 of 2,371 = 6.5% | **184 of 2,371 = 7.8%** (limit 10%) |
| The same, plain | 178 | 194 |
| Limit for seeded (1.5 times plain, plus five) | 272 | 296 |
| Planted meanings found, each once, of 2,400 | (2,216 rows credited) | plain 2,178, seeded 2,187 |
| Synonym rows of planted meanings on the list | counted as planted | plain 16, seeded 29 |
| Rows of other meanings on the list | plain 178, seeded 155 | the same |

**Goal met by the stricter count**, with less room: 7.8% against a limit of 10%. Section 129's 2,216 of 2,400 "recovered" should read 2,187 of 2,400 planted meanings found (91.1%). The seeded table lists 13 more synonym rows than the plain one and 23 fewer rows of other meanings; a synonym of a planted word is a word of the same meaning that resembles the planted one, so some of these are the ranked language's own variants of the same word, but they are not what was planted and are counted against the method here.

## 143. Several borrowers in one list, by rule on labelled weak pairs: 8 of 22 groups claimed. Goal missed (`run_merged_wold.py`)

Section 141's lists were read by eye. This run puts the same recipe to a count on the labelled loanword database, and on its hard band: a ranked language with three witnesses that each share only 5 to 19 same-source loanwords with it. English is the known source; rules committed first (b23d40a).

| Check | Result | Needed |
|---|---|---|
| Q1 weak groups claimed with the three witnesses in one list | **8 of 22 = 36%** | 60% |
| Q2 against groups in which any of the three single pairs is claimed | 6 of 22 (single pairs claimed: 8 of 66 = 12%) | merged at least as many: met |
| Q3 merged candidates with a loan label | 164 of 198 = 82.8% | 80%: met |
| Q4 negative groups claimed (three witnesses sharing nothing, in one list) | 0 of 27 (11 candidates in all) | at most 1: met |

**Goal missed on Q1.** Three of four checks hold: the merged list is safe (no claim in 27 negative groups), its candidates are loans by label at the usual rate, and it claims more than the single pairs do (36% of groups against 12% of single pairs, and 8 groups against 6 with any single claim). But it does not turn weak pairs into a claim most of the time.

The table shows why. Merging gains where the three witnesses share the SAME source with the ranked language: Tarifiyt Berber against Archi, Kanuri and Ceq Wong goes from lists of 18, 8 and 3 to 28 at 11.9 deviations (Arabic in all); Swahili, Hausa, Bezhta likewise. It loses where they do not: Qeqchi with Kalina alone lists 9 words at 6.6 deviations, and with Sakha and Iraqw added, which share nothing with Qeqchi, it lists none at 3.2. Every added witness that does not carry the source adds chance partners and raises the bar for the one that does. In section 141 all three witnesses were chosen as borrowers of one source, which is why it did better; that choice is knowledge a user of a truly lost language may not have.

So the recipe needs its condition stated: **several borrowers in one list help when they borrowed from the same absent source, and hurt when some of them did not.** The tool's note is corrected accordingly.

## 144. Corrections after review issue #77 (`describe_finnic_ids_labels2.py`)

A description and four corrections; no new test.

**Section 135 redone with the meaning required to agree.** The reviewer found that section 135 matched candidates to UraLex by spelling alone, pooled homonyms, and that its checked-in table had columns its script does not write (it came from an earlier interactive count). The count now needs the same spelling and the same concept, takes the label of that one row, and the script writes both the table and a row for every candidate.

| Language, list | Candidates | Same spelling in UraLex | Same concept too | Labelled loan | Labelled Germanic |
|---|---|---|---|---|---|
| Finnish, known sources set aside | 42 | 4 | 3 | 3 | 3 |
| Estonian, the same | 77 | 2 | 2 | 2 | 2 |
| Finnish, plain | 71 | 9 | 8 | 8 | 3 |
| Estonian, plain | 126 | 6 | 6 | 6 | 2 (a third, *tipp*, is labelled Low German) |
| All UraLex rows, Finnish / Estonian | | | 359 / 368 | 104 (29%) / 109 (30%) | 49 (14%) / 50 (14%) |

One match of section 135 falls away (*maha*: the two lists file it under different concepts). What stands is 5 of 5 Germanic with modern sources set aside and 14 of 14 loans on the plain lists. Section 135's sentence "six of six at one in seven is not chance" should read five of five, and it covers 5 of 119 candidates: it says the few checkable words are right, not that the lists are.

**Section 137 is a benchmark with dependent observations.** Its 79 positive and 201 negative pairs come from one cohort and reuse the same languages many times over. "0 of 201" and "64 of 79" are counts of pairs, not of independent trials; the running total of "235 negative runs" in sections 137 and 138 is to be read the same way.

**Section 140's gap is not shown to be age.** Its eight cases differ from section 137's pairs in how they were chosen, in the lists' spelling and in documentation, as well as in the age of the source. Two of its three hits share one ranked language (Hungarian). The sentence "a recent absent source is found, an old one is not found reliably" describes the two results; it does not establish age as the cause.

**The ten-word minimum is not tuned to these results, and is fragile for small layers.** The reviewer's sensitivity table (minimum 8, 10, 12, 13) gives 2, 1, 0, 0 of the Indo-Iranian cases and 3, 3, 2, 1 of section 140's. The rule was fixed in section 136 before those runs and is kept; but claims resting on lists of 10 to 13 words (Udmurt 11, Hungarian with Albanian 11, Hungarian with Romanian 12) are at its edge and should be read as such.

## 145. Screen the witnesses, then merge those that show something: 10 of 22. Goal missed (`run_screen_merge.py`)

Section 143 found that a witness which does not carry the source hides what another shows. The remedy tried: run each available witness alone (up to eight), keep those reaching 3 deviations, merge the kept ones and run once more. Rules committed first (2f71057).

| Check | Result | Needed |
|---|---|---|
| Q1 weak groups claimed | **10 of 22 = 45%** (any single pair claimed: 9 groups) | 60% |
| Q2 negative groups claimed | **0 of 27** (12 groups kept a witness or two by chance; 6 candidates in all) | at most 1: met |
| Q3 candidates with a loan label | **243 of 465 = 52%** | 80% |

**Goal missed on Q1 and Q3.**

Q2 is the result worth keeping: choosing witnesses by their own score and then testing on the same words did not manufacture a layer. In 12 of the 27 negative groups one or two of eight witnesses reached 3 deviations by chance; merged, none came near a claim (Kanuri with Sakha and Oroqen reached 5.7 deviations and listed nothing, the claim rule's case again).

Q1: the screen gains two groups over section 143's blind merge (10 against 8) and one over simply running every witness alone and taking any claim (9). That is not a different method; it is the same reach.

Q3 fails on one group. Indonesian lists 211 words at 54.8 deviations, 36 of them labelled loans. One kept witness is Ceq Wong, a language of the Malay Peninsula full of Malay words: the list is Indonesian's own vocabulary matching Malay loans in Ceq Wong. The shared layer is real and the tool is right to claim it, but the borrowing runs the other way, so the ranked words carry no loan label. Without that group the label rate is 207 of 254 = 81.5%; the declared weakness (a witness may stand in a donor relation to the ranked language) is what happened. **The tool says that two lists share a layer; it never says which way the words went.** That now stands in its header.

For weak layers, then: neither merging three witnesses (section 143) nor screening eight and merging the better ones (here) lifts the claim rate much above what the single pairs give. With 5 to 19 shared words per witness the method claims a layer in a little under half of the cases, safely.

## 146. Which way did the words go? A first rule: 3 of 10. Goal missed (`run_direction.py`)

The tool claims a shared layer without saying which list lent (section 145). The rule tried: a lent word is the lender's own, so the lender's relatives have it; a borrowed word is a stranger among the borrower's relatives. For each side, the share of candidate words with a like word of the same meaning in a relative, minus the same share over the side's whole list (families differ in how close-knit they are); the side with the higher excess is called the lender if the two differ by .10. Ten known cases, relatives named beforehand; rules committed first (4ab4a86).

| Ranked, witness (lender in bold) | Candidates | Ranked: candidates / base | Witness: candidates / base | Call |
|---|---|---|---|---|
| Hungarian, **Old Church Slavonic** | 38 | .03 / .03 | .82 / .56 | witness: right |
| Finnish, **Swedish** | 47 | .02 / .03 | .38 / .31 | no call |
| Komi, **Russian** | 175 | .07 / .04 | .42 / .45 | no call |
| Armenian, **Persian** | 27 | .04 / .01 | .15 / .05 | no call |
| Lezgian, **Azerbaijani** | 318 | .15 / .06 | .31 / .18 | no call |
| **Old Church Slavonic**, Romanian | 84 | .70 / .56 | .18 / .27 | ranked: right |
| **Latvian**, Estonian | 43 | .21 / .22 | .05 / .03 | no call |
| **Russian**, Mari | 97 | .42 / .45 | .11 / .04 | witness: **wrong** |
| **Modern Greek**, Romani | 37 | .36 / .31 | .00 / .02 | no call |
| **Latin**, Welsh | 77 | .49 / .27 | .14 / .07 | ranked: right |

**Goal missed**: 3 right of 10 (needed 7), 1 wrong, 6 without a call.

Two things to read from the table. First, a trap that the base was there to avoid: the raw support alone points to the lender in all ten cases, but in all ten the lender's family is also the closer-knit one (base .18 to .56 against .01 to .27), so the raw figure would name the closer-knit family whichever way the words went. It is not evidence. Second, with the base taken off, little is left, for a plain reason: the borrower's relatives took the same words. Mari's Russian words are in Finnish, Hungarian and Mansi too as later Russian or Slavic loans, so they look at home in Uralic (.11 against a base of .04), and the rule calls Mari the lender. The same lifts Komi, Lezgian and Armenian. Where the borrower's relatives stayed clear of the layer (Hungarian's Slavic words, Welsh's Latin ones measured against the far-off base), the call is right.

The direction of a layer is therefore not something the tool or this rule can give. It stays a matter for outside knowledge, and the header's warning stands.

## 147. The tool's own learning of a pair's sound correspondences on the old layers: 13 of 18 claimed, one more than plain. Goal met (`run_old_layers_more.py`)

With `--more` the tool learns a pair's own correspondences from its strict list and scores again. Sections 112 and 129 tested that on recent layers and on planted ones. Here it is run on the 39 old-layer pairs of sections 134 and 138, plain and with `--more`, known sources as there. Rules committed first (d634879); the plain results were known.

| Check | Result | Needed |
|---|---|---|
| Q1 cases claimed with `--more` | **13 of 18** (plain 12); none lost | 13, none lost |
| Q2 unrelated controls claimed | **0 of 15**; the learning never started in any of them; longest list 4 words | 0 |
| Q3 related controls claimed | 1 of 6 (Lithuanian with Sanskrit, as plain; no learning started) | at most 1 |

**Goal met.** The case gained is the one section 138 lost to wear: Albanian with Latin goes from 3 candidates to 11. Elsewhere the lists grow without a change of verdict:

| Pair | Candidates plain | with `--more` |
|---|---|---|
| Albanian, Latin | 3 | 11 |
| Welsh, Latin | 17 | 36 |
| Breton, Latin | 21 | 40 |
| Finnish, Proto-Germanic | 42 | 54 |
| Northern Saami, Proto-Germanic | 23 | 33 |
| Estonian, Latvian | 43 | 53 |
| Lezgian, Azerbaijani | 313 | 348 |
| Hungarian, Old Church Slavonic | 36 | 42 |
| Finnish, Lithuanian | 6 | 8 (still under ten) |
| Udmurt, Komi, Hungarian with Ossetic; Erzya with Lithuanian | 0 to 2 | 0 to 3 (not detected either way) |

The gain is largest where the layer is old and regular (the Latin words of Welsh, Breton and Albanian roughly double), which is what learned correspondences should do. It does nothing where the plain run detects nothing: the Iranian cases and Erzya stay out. Albanian's claim rests on 11 words, at the edge of the rule (section 144). The added words have not been checked by label (none exist for these lists) or read one by one; that they are loans is so far shown only for recent layers (section 112: 84.5%).

`find_layer.py`'s header now recommends `--more` for old layers.

## 148. What `--more` adds on three Latin layers, read word by word (`describe_more_added.py`)

A description, no goal. Section 147 left the added words unread. Here they are, for Welsh, Breton and Albanian against Latin; nothing listed plain was dropped in any of the three. My reading follows the standard etymological handbooks from memory, with no labelled source behind it, so the counts are a reading and not a measurement.

| Ranked | Plain | With `--more` | Added | Of the added, by my reading |
|---|---|---|---|---|
| Albanian | 3 | 11 | 8 | all 8 Latin loans or generally so taken: *heshtë* (hasta), *mashkull* (masculus), *shtrëngoj* (stringere), *ngjalë* (anguilla), *zgavroj* (cavare), *sipër* (super), *lodroj* (ludere), *nip* (nepos; some take it as inherited) |
| Welsh | 17 | 36 | 19 | about 11 loans (*dysgu, olew, saeth, llogell, padell, sŵn, maneg, cymysgu*, the day names *dydd Sul, dydd Mercher, dydd Gwener*); about 6 inherited words that Welsh and Latin both keep (*deuddeg* with *duodecim*, *canu* with *canere*, *Duw* with *deus*, *crau* with *cruor*, *cariad* with *caritas*, and likely *cofleidio*); 1 chance pair (*meingorff* with *cingulum*); *caca* is a nursery word |
| Breton | 21 | 40 | 19 | about 13 loans, from Latin or later through French (*fornigell, segal, fourchell, porhell, preiz, skeul, prenest, soñjal, restajoù, brenkoù*, the day names); about 4 inherited (*c'hoar* with *soror*, *breur* with *frater*, *dehou* with *dexter*, *karantez*); 1 chance pair; *bragoù* with *bracae* is a Celtic word that Latin borrowed |

Two readings. For Albanian the learning does what was hoped: it recovers a worn Latin layer the general table could not see, and all eight additions are of that layer. For Welsh and Breton about two thirds of the additions are loans and about a quarter are inherited cognates, more than in the plain lists: Welsh and Latin are related, the learned correspondences are those of the loans AND of the common inheritance, and so the learning step makes section 138's warning about related languages weigh heavier, not lighter. Between unrelated languages that cost does not arise.

## 149. Inherited or borrowed? The share of basic meanings: 12 of 18. Goal missed (`run_inherited_or_borrowed.py`)

Between related languages the tool cannot tell a borrowed layer from common inheritance (section 138). The rule tried: languages keep their basic words and borrow the rest, so compare the share of basic meanings (Swadesh 207 and Leipzig-Jakarta, 226 concepts) among the candidates with their share among all compared words. Development on section 138's nine claimed pairs gave eight borrowed layers at ratios 0.00 to 0.80 and Lithuanian with Sanskrit at 2.21; rule fixed from that (1.0 or less borrowed, 1.5 or more inherited). Tested on 24 other pairs; rules committed first (58ce702).

| Truth | Valid pairs | Called right | No call | Wrong |
|---|---|---|---|---|
| Borrowed layers | 9 | **9** (ratios 0.14 to 0.92) | 0 | 0 |
| Inherited sets | 9 | **3** (Hawaiian with Maori 1.52, Tongan with Rapa Nui 1.69, Finnish with Mansi 1.65) | 3 (Latin with Sanskrit 1.43, Avestan with Sanskrit 1.07, Finnish with Hungarian 1.10) | 3 (Ancient Greek with Sanskrit 0.60, Old Norse with Gothic 0.97, Gothic with Ancient Greek 0.00) |

**Goal missed**: 12 of 18 right (needed 80%), 3 wrong (at most 2).

The rule holds on one side only. Every borrowed layer has a ratio under 1, as in development (17 of 17 over both). But an inherited set does not reliably sit above 1:

- **Close relatives share everything**, basic or not: Old Norse with Gothic lists 184 words at a ratio of 0.97, Avestan with Sanskrit 254 at 1.07.
- **Distant relatives keep cognates outside the basic lists too.** Ancient Greek with Sanskrit lists *naus* with *nau-* (ship), *zugon* with *yuga-* (yoke), *arktos* with *ṛkṣa-* (bear), *tektōn* with *takṣan-* (carpenter), *osteon* with *asthi-* (bone): inherited beyond doubt, and mostly not "basic" by the lists.
- **One case was mislabelled by me in part**: Gothic with Ancient Greek lists ten words of which two are Greek loans in the Gothic Bible (*paraskaiwe, sabbato*) beside inherited ones; with ten words the ratio means little.

What can be said: **a ratio of 1.5 or more has so far always been inheritance (4 of 4), and a ratio under 1 is what a borrowed layer looks like but does not exclude inheritance.** That is a one-sided hint, not a test, and it is not put into the tool.

## 150. The claim rule on language-disjoint pairs: 7 of 8 cases, 0 of 8 unrelated controls, but all 3 related controls claimed. Goal missed (`run_disjoint.py`, review issue #77)

The reviewer of issue #77 asked for a test in which no language is used twice, with matched related-language controls and an effect measured against the eligible vocabulary. Nineteen pairs, no language twice, no known source given. Rules committed first (e655405).

| Kind | Ranked, witness | Deviations | Candidates | Share of eligible words | Standing rule | Relative rule (1%) |
|---|---|---|---|---|---|---|
| case | Middle English, French | 68.0 | 435 | 21.9% | claimed | claimed |
| case | Yiddish, Ancient Aramaic | 10.5 | 11 | 0.7% | claimed | no |
| case | Rutul, Kumyk | 46.6 | 202 | 13.3% | claimed | claimed |
| case | Nahuatl, Catalan | 5.5 | 12 | 0.9% | claimed | no |
| case | Irish, Old English | 23.4 | 65 | 2.8% | claimed | claimed |
| case | Western Armenian, Nogai | 5.2 | 7 | 0.4% | **no** | no |
| case | Polish, Middle High German | 32.6 | 129 | 6.4% | claimed | claimed |
| case | Serbo-Croatian, Italian | 35.1 | 111 | 5.2% | claimed | claimed |
| unrelated | eight pairs | at most 4.2 | at most 1 | under 0.1% | none | none |
| related | Czech, Portuguese | 18.2 | 60 | 3.3% | **claimed** | claimed |
| related | Bulgarian, Old Irish | 10.6 | 21 | 1.3% | **claimed** | claimed |
| related | Danish, Judeo-Tat | 10.8 | 31 | 2.0% | **claimed** | claimed |

**Goal missed on Q3**: all three related controls are claimed (at most one allowed). Q1 met (7 of 8), Q2 met (0 of 8).

The three "controls" were wrongly chosen, and the weakness had been declared: they do share a layer. Czech with Portuguese lists *oceán, laguna, delfín, bambus, kanoe, démon, škorpion, papír, škola, tabák, bronz, maniok*; Danish with Judeo-Tat lists *statue, lampe, krokodille, soldat, ocean, tobak, sukker, skole, nul, kartoffel*; Bulgarian with Old Irish lists *démon, škóla, ídol, pipér, oltár, kamíla*. These are the learned and trade words of Europe, borrowed on both sides from Greek, Latin and later carriers. A minority are inherited (*nóšt* with *nocht*, *bror* with *biror*, *désen* with *dess*). So the tool is right that the lists share vocabulary beyond chance, and the test does not show a false alarm of the kind it was built to catch; but neither does it show what was asked, that related languages WITHOUT a layer are left alone. For modern or learned word lists of Europe such pairs may not exist. Counted as missed.

Two cases sit at the edge and are honest to call weak. Yiddish with Aramaic: 11 words, of which *talmed, xoxem, ganef, šed, dajen, xazerte* are the Hebrew-Aramaic component and *krokodil, delfin, poet* are Greek words on both sides. Nahuatl with Catalan: 12 words, of which *anima, hora, burro, kantaro-, šapoh, pʷebloh* are Spanish loans and four are chance pairs of two-sound words (*mah* with *mà* three times, *ti-* with *tu*). The relative rule (one percent of eligible words) drops both, and with them leaves 5 of 8 cases; it does not drop any related control.

What this run adds: on fresh languages the standing rule again claims the layers that are there and none between unrelated lists (now 0 of 260 unrelated control runs, dependent in part), and its edge is where section 144 put it. What it does not settle is the related-language question, and a relative minimum does not help with it.

## 151. A software correction: zero variance is reported, not floored (review issue #74)

No test of the method; a fault in the tool and the family scripts found by the reviewer of issue #74. The detector's deviation was computed as (real count minus shuffled mean) over the shuffles' standard deviation, floored at a billionth. When all 20 shuffles give the same count the floor turns any difference into billions of deviations: the reviewer saw 2 billion in section 131's family statistic, and in `find_layer.py` two tiny lists with one chance hit would have been called DETECTED.

`find_layer.py` now states the case: when the 20 shuffles all give the same count, the deviation is left empty, `zero_variance` is returned and printed, and nothing is detected. Self-test S6 (two lists of three words) checks it; S1 to S5 pass unchanged. A search of every results file of this repository for a deviation above 100,000 in the tool's own outputs finds none, so no published tool verdict rested on the fault; with full word lists the shuffles always vary. The family statistic of sections 130 and 131 keeps its fault in the published scripts (the reviewer's figure stands as the record of it); its verdicts there were "not robust" for every control, which the fault did not change.

Still open from that review: a larger null for the family statistic, recomputing the normalisation after a meaning is removed, and a self-test fixture in which the seeded score wins with a different partner (six further pairs were searched for one; none has it).

## 152. The ancient Near East with the present tool: Sumerian with Akkadian claimed, Elamite and Hittite not. Goal missed (`run_near_east.py`)

The project began with Akkadian and Sumerian and left them when its first method was replaced. The present tool, the claim rule and `--more` had never been run there. Lists: Sumerian from ePSD2 (1,643 word-meaning rows), Akkadian from three Oracc glossaries (1,038 rows), Elamite, Hittite and Ancient Aramaic from the series. No known source; every run with `--more`. Rules committed first (e4d88dd).

| Run | Words compared | Deviations | Candidates | Claimed |
|---|---|---|---|---|
| A Sumerian, Akkadian | 1,360 | 11.6 | 48 | **yes** |
| A Elamite, Akkadian | 529 | 3.1 | 4 | no |
| A Hittite, Akkadian | 705 | 0.0 | 0 | no |
| reported: Ancient Aramaic, Akkadian (related) | 958 | 57.9 | 200 | yes |
| B reported: Sumerian against Elamite, Hittite, Aramaic in one list (Akkadian withheld) | 1,603 | 7.5 | 7 | no |
| B reported: Elamite, and Hittite, likewise | 764; 1,076 | 3.0; 1.7 | 0; 0 | no |
| 12 controls (six far languages against Akkadian; six against the lists of B) | | at most 3.4 | at most 2 | none |

**Goal missed** on Q1 (1 of 3 claimed; needed 2). Q2 met (0 of 12).

**Sumerian with Akkadian is the clearest ancient result of the project.** The 48 candidates, read by eye, are nearly all the textbook loans between the two, in both directions (the tool does not tell which, section 146): *damgar* with *tamkāru* (merchant), *banšur* with *paššuru* (table), *bahar* with *pahāru* (potter), *guza* with *kussû* (chair), *abula* with *abullu* (gate), *mar* with *marru* (shovel), *egar* with *igāru* (wall), *niŋkas* with *nikkassu* (account), *saŋa* with *šangû* (priest), *muhaldim* with *nuhatimmu* (cook), *kimah* with *kimahhu* (grave), *hursaŋ* with *huršānu* (mountain), *sudin* with *šuttinnu* (bat), *kalab* with *kalbu* (dog), *garnum* with *qarnu* (horn), *limum* with *līmu* (thousand). Four thousand years old, from dictionaries with no loan labels, with no tuning to this pair. A few look like chance (*mun* with *nūnu*).

Elamite and Hittite are not reached. Their lists are small (529 and 705 words with a counterpart), the Akkadian list covers only meanings whose dictionary guide word happens to equal a meaning name of the series, and Elamite's four candidates include real ones (*a-na-ku* with *annaku*, tin). Too little overlap to say more; this is "not enough data", not evidence of absence.

With Akkadian withheld (B), Sumerian against the three others is detected (7.5 deviations) and lists seven words, six of them Mesopotamian culture words that reached Aramaic through Akkadian (*nagar* with *naggārā* carpenter, *banšur* with *paššūrā* table, *bahar* with *paḥḥārā* potter, *darlugal* with *tarnāglā* rooster). Under ten, so no claim; the right words, too few, the pattern of section 140.

Ancient Aramaic with Akkadian is claimed on 200 words, mostly common Semitic inheritance (*kalbā* with *kalbu*, *leššānā* with *lišānu*, *dmā* with *dāmu*) with the Akkadian loans among them (*paššūrā, paḥḥārā, tarnāgūltā*): the related-language case again.

## 153. The South Asia question again, now against Sumerian and a merged Mesopotamian list: controls hold, nothing claimed; and section 152 repeated with a slip corrected (`run_indus4.py`, `run_near_east.py`)

**The question.** Section 86 ran eleven South Asian languages against Akkadian and Elamite one at a time and found nothing. Since then the project has a Sumerian list in which the tool demonstrably finds real ancient loans (section 152), the claim rule, `--more`, and the practice of putting several witnesses into one list. Sumer is where the Indus cities traded. Rules committed first (c67eefd; a pattern slip corrected in 5839c53 before the first run).

| | Needed | Result |
|---|---|---|
| Positive controls: Tamil, Telugu, Kannada, Kharia, Santali against Sanskrit | 4 of 5 claimed | **5 of 5** |
| Negative controls: the 11 languages against Mapudungun, Yaqui, Hawaiian | at most 1 of 33 claimed | **0 of 33** (the detector alone: 0) |
| Question: the 11 languages against Sumerian, plain and with `--more` | | **0 of 22 claimed, 0 detected**; highest Nihali at 3.3 deviations with one candidate |
| Question: the 11 against Sumerian, Akkadian and Elamite in one list, plain and with `--more` | | **0 of 22 claimed, 0 detected**; highest Kurux at 4.2 deviations with no candidate |

The controls hold, so the question runs may be read: **no layer is shared between these eleven South Asian word lists and Sumerian, or the three Mesopotamian lists together, beyond what the known sources explain.** In 44 question runs the tool lists four words in all. The reading of sections 72 and 86 stands and now includes Sumerian. Its limit is the one stated in section 82 and seen again in section 152's withheld-source run: the tool needs some tens of recognisable words under the same meaning, so this excludes a broad everyday layer and says nothing about a handful of trade terms, about words whose meanings drifted, or about a source that left its words in languages not on these lists.

**Section 152 repeated with a slip corrected.** While writing the script above I found that `run_near_east.py`, as run for section 152, had a doubled backslash in the pattern that strips bracketed remarks from dictionary guide words and meaning names; it stripped nothing, so fewer words were keyed to meanings than intended (Sumerian 1,643 rows instead of 1,943, Akkadian 1,038 instead of 1,318). The repeat, with rules and goals unchanged (3a7d559):

| Run | Section 152 as run | Repeat |
|---|---|---|
| Sumerian, Akkadian | 11.6 deviations, 48 candidates, claimed | **17.6 deviations, 71 candidates, claimed** |
| Elamite, Akkadian | 3.1, 4, no | 3.2, 7, no |
| Hittite, Akkadian | 0.0, 0, no | -0.2, 0, no |
| Sumerian against Elamite, Hittite, Aramaic (Akkadian withheld; reported) | 7.5, 7, no | 11.1, 9, no |
| Elamite against Sumerian, Hittite, Aramaic (reported) | 3.0, 0, no | 6.5, 0, no |
| Controls claimed | 0 of 12 | 0 of 12 (at most 2 candidates) |

The verdict is the same: goal missed at 1 of 3, controls clean. Sumerian with Akkadian is stronger with the fuller lists. Sumerian with Akkadian withheld now stands at nine words, one short of a claim.

## 154. The Near East with every dictionary gloss keyed to meanings: still 1 of 3. Goal missed (`run_near_east2.py`)

Sections 152 and 153 keyed a dictionary word to a meaning only by its one guide word. Here every gloss of an entry is used (guide word, meaning line, sense glosses, split at commas, semicolons, slashes and "or"), which nearly doubles the lists: Sumerian 3,039 word-meaning rows (from 1,943), Akkadian 2,299 (from 1,318). Nothing else changes. Rules committed first (f7155dc); not blind.

| Run | Words compared | Deviations | Candidates | Claimed |
|---|---|---|---|---|
| Sumerian, Akkadian | 2,742 | **28.2** | **78** | yes |
| Elamite, Akkadian | 675 | 5.6 (detected) | 3 | no |
| Hittite, Akkadian | 919 | 0.6 | 1 | no |
| Sumerian against Elamite, Hittite, Aramaic (Akkadian withheld; reported) | 2,911 | 4.8 | 5 | no |
| 12 controls | | at most 3.4 | at most 2 | none |

**Goal missed** on Q1 (1 of 3). Q2 met (0 of 12): the looser keying costs nothing in the controls.

Sumerian with Akkadian keeps growing with the lists (11.6, 17.6, now 28.2 deviations; 48, 71, 78 candidates). Elamite with Akkadian is now detected (5.6) but lists three words, all right as far as I can judge (*šu-kur-ru-um* with *šukurru* spear, *a-na-ku* with *annaku* tin, *ma-an-za-at* with *manziat* rainbow): the series' Elamite list has 787 forms, of which 675 find any Akkadian counterpart, and a layer cannot show ten words in that. Hittite shows nothing; its Akkadian words are largely written as Akkadograms and are not in a list of Hittite word forms. For both the answer is "not enough data of the right kind", which is one of the conditions the user set for the method ("provided there is enough data").

The withheld-source run for Sumerian goes down with the looser keying (11.1 to 4.8 deviations): more Sumerian words per meaning are more chances for chance, and the handful of words that reached Aramaic stays a handful.

## 155. A distant relative of the source as witness: 4 of 7 claimed, no control. Goal met (`run_semitic.py`)

Old layers were found with "the source or a close relative on the list". How far may the relative be? Seven pairs never run, in which the witness is an ancient Semitic list and the layer's real source is another Semitic language, mostly much later. No known source; every run with `--more`. Rules committed first (fb6ac3f).

| Ranked, witness (real source of the layer) | Deviations | Candidates | Claimed |
|---|---|---|---|
| Ancient Greek, Akkadian (Phoenician trade words) | 0.2 | 0 | no |
| Ancient Greek, Ancient Aramaic | 12.3 | 35 | yes |
| Armenian, Ancient Aramaic (Syriac) | 7.7 | 11 | yes |
| Persian, Ancient Aramaic (Arabic) | 10.9 | 31 | yes |
| Azerbaijani, Ancient Aramaic (Arabic) | 9.9 | 1 | no |
| Avar, Ancient Aramaic (Arabic) | 1.8 | 9 | no |
| Hausa, Ancient Aramaic (Arabic) | 9.8 | 10 | yes |
| 8 controls against Ancient Aramaic | Hawaiian 9.4, the rest at most 4.0 | at most 2 | none |

**Goal met**: 4 of 7 claimed (needed 4), 0 of 8 controls. At the least margin on both counts, so the reading matters more than the count.

- **Persian** (31) is what was asked: Arabic words found through their Aramaic cousins, a different branch of Semitic and a thousand years apart: *qatl* with *qeṭlā* (murder), *nafs* with *napšā* (soul), *qabr* with *qabrā* (grave), *xayyāt* with *ḥayyāṭā* (tailor), *zeytun* with *zaytā* (olive), *din* with *dīnā*, *šāhed* with *sāhdā* (witness), *meskin* with *meskēnā* (poor), *esm* with *šmā* (name), *asir* with *assīrā* (prisoner).
- **Hausa** (10, the minimum): *zaituni, Allah, ruhi, addini, murabba'i, attajiri*, Arabic again through Aramaic; two chance pairs among the ten.
- **Armenian** (11): the Syriac layer is there (*kahana* priest, *xanut* shop, *šuka* market, *mašk* skin, *metaks* silk) beside two Greek words both languages took.
- **Ancient Greek with Aramaic** (35) is claimed for the opposite reason to the one intended: the list is mostly Greek words IN Aramaic (*krokodilos, poiētēs, nomos, limēn, ankura, prosōpon, zeugos, okhlos*), with *sabbaton* going the other way. A real layer, the wrong direction, which the tool cannot tell (section 146). Greek's old Semitic trade words are not found against Akkadian at all.
- **Avar** stops at 9 and **Azerbaijani** at 1, though their Arabic layers are as large as Persian's: the words are there in Avar (*zaytun, sapun, miskinab, asir, adat, din*) but one short of the minimum.
- **A control passes the detector**: Hawaiian against Aramaic at 9.4 deviations with no candidate at all. The claim rule is what keeps it out, for the fourth time (sections 134, 136, 137).

So a witness one branch away from the source, and a millennium older, still shows a large layer (Persian) and does so unevenly: three other Arabic layers of similar size give 10, 9 and 1 words. "A relative on the list" works; how distant a relative, and for which borrower, is not predictable from these seven.

## 156. Why the detector fires on pairs that list nothing, and a length-matched shuffle: 17 of 19 cases kept. Goal missed (`dev_strat.py`, `run_strat.py`)

Five times the detector fired on a pair that listed no words (sections 134, 136, 138, 145, 155); only the ten-word rule kept those out. The likely cause: in every language frequent meanings have short words. Under the real pairing a short word therefore meets short counterparts more often than under a shuffle that ignores length, and short against short scores high by chance. The tool's null does not hold that tie between meaning and length, so it is too low.

**Development** (`dev_strat.py`, no goal): with meanings shuffled only among ranked words of the same length, every deviation fell, real layers and false detections alike, by a fifth to a half (Hungarian with Old Church Slavonic 15.7 to 10.7; Welsh with Latin 11.0 to 10.1; Mansi with Persian 5.6 to 3.1; Khanty with Lithuanian 5.2 to 4.1). Three of four false detections went, and one borderline real one (Finnish with Lithuanian, 5.7 to 4.6). Candidate lists hardly moved.

**Test** on every single-witness unrelated control run from the series' lists so far (59) and every case the plain tool claimed there (19). Rules committed first (5a08cc3); not blind.

| Check | Length-matched shuffle | Plain tool, on record | Needed |
|---|---|---|---|
| Q1 controls on which the detector fires | **1 of 59** (Seri with Aramaic, 5.6, two candidates) | 3 of 59 | at most 1: met |
| controls claimed | 0 | 0 | |
| Q2 cases still claimed | **17 of 19** | 19 | at least 18: missed |

**Goal missed** by one case. The two lost are the two that section 150 already called weak: Yiddish with Aramaic falls from 11 candidates to 9, and Nahuatl with Catalan (twelve candidates, four of them chance pairs of two-sound words) is no longer detected (5.5 to 4.7). All 17 others stay, with deviations a fifth to a third lower.

The change is not adopted: it fails its own test, it trades three false detections for one new one, and the claim rule already keeps all of them out. But the finding stands and is stated in the tool: **the deviations printed by the detector are too high by roughly a fifth to a half, because its shuffle ignores that short words go with frequent meanings in both lists. A deviation near the bar of 5 is weak evidence by itself; the candidate list is what carries a claim.**

## 157. A length-matched chance value changes nothing (`dev_len.py`, development)

A development look, no goal, recorded so that it is not tried again. Section 156 found that word length ties meanings together across languages. The same tie could sit in each word's chance value, where a short word and its short counterpart are compared with witness words of every length. `find_layer_len.py` compares them only with witness words about as long as the counterpart.

On ten labelled pairs with a shared layer and ten negative pairs of the loanword database:

| | Plain | Length-matched |
|---|---|---|
| Candidates in the ten pairs with a layer | 669, of them 568 labelled loans (84.9%) | 676, of them 572 labelled (84.6%) |
| Detected, of those ten | 10 | 10 |
| Candidates in the ten negative pairs | 4 | 3 |
| Detected, of those ten | 0 | 0 |

No difference worth a test. The score is already divided by the shorter word's score against itself, which takes out most of the effect of length at the level of the single word; what section 156 found lives in the count over the whole list, not in the single chance values. Not pursued.

## 158. A benchmark set by rule: 26 of 29 positives claimed, candidates 84% labelled, but 3 of 72 negatives claimed. Goal missed by one pair (`run_benchmark.py`)

Since section 132 every test of the tool across families used pairs I chose. Here the pairs follow from a rule: each of the 33 languages of the loanword database that is neither Indo-European nor a creole, against the series' lists of Spanish, Russian, Sanskrit and Persian (132 pairs), with the database's own labels deciding what each pair is: 30 or more words with a source of the witness's kind make a positive, none a negative. Words of the "Modern world" field are left out; no known source is given. Rules committed first (bad2984).

| Check | Result | Needed |
|---|---|---|
| Q1 positives claimed | **26 of 29 = 90%** | 80%: met |
| Q2 negatives claimed | **3 of 72 = 4.2%** (the detector alone: 7) | at most 3%: **missed by one pair** |
| Q3 candidates in the positives with a loan label | **1,847 of 2,209 = 84%** | 80%: met |

**Goal missed on Q2.**

By the number of labelled words:

| Labelled words of the witness's kind | Pairs | Claimed | Detector alone |
|---|---|---|---|
| 0 | 72 | 3 (4%) | 7 |
| 1 to 9 | 23 | 4 (17%) | 4 |
| 10 to 29 | 8 | 1 (12%) | 2 |
| 30 to 99 | 12 | 9 (75%) | 10 |
| 100 or more | 17 | 17 (100%) | 17 |

The three positives missed: Swahili and Manange against Sanskrit (their Indic words are Hindi and Nepali, far from Sanskrit in sound) and Malagasy against Spanish (French words; 8 candidates, all labelled).

**The three "negatives" claimed are not chance layers.** Their candidates are real loanwords, labelled as such in the database (14 of 19, 16 of 19, 11 of 12), which reached the ranked language through a language the keyword rule did not count, the weak spot declared beforehand:

- Iraqw with Persian: *kitabu* with *ketāb*, *sabuni* with *sābun*, *kalamu* with *qalam*, *dini* with *din*, *sukari* with *šekar*: Arabic words that Iraqw took from Swahili, and Persian has too.
- Yaqui with Russian: *pantaronim* with *pantalony*, *lampa* with *lampa*, *altar* with *altar'*, *bino* with *vino*, *ejtatua* with *statuja*: Yaqui's Spanish words against the Latin and French words of Russian.
- Indonesian with Russian: *bambu* with *bambuk*, *lampu* with *lampa*, *sekolah* with *škola*, *serdadu* with *soldat*, *sop* with *sup*: Indonesian's Dutch and Portuguese words against the same stock in Russian.

The same holds for the claims in the band of 1 to 9 labelled words (Hawaiian, Takia and Kildin Saami with Spanish: English and Russian loans of Latin stock). So the tool did what its header says, "the two lists share a layer", every time; what failed is my rule for what counts as no layer, because Europe's learned words have travelled into the lists on both sides. Counted as missed all the same: the rule was fixed before the run.

What this benchmark shows that the hand-picked tests could not: with pairs set by rule, a layer of 30 labelled words or more is claimed nine times in ten, 100 or more always (17 of 17), and five candidates in six are labelled loans. And it shows the limit of "negative": between lists that both carry international vocabulary, a shared layer of 10 to 30 words is the normal state, not a false alarm, and the tool cannot say that it came through a third language.

## 159. The benchmark with the colonial languages as known sources: no negative claimed, but 20 of 29 positives. Goal missed (`run_benchmark2.py`)

Section 158's three claimed "negatives" were loans that came through a third language. The tool's provision for that is the known source. The same 132 pairs again, with the series' lists of English, Spanish and Russian given as known sources (the witness left out when it is one of them). Rules committed first (e6aee0e); not blind, the rule was made after section 158.

| Check | With known sources | Section 158, none | Needed |
|---|---|---|---|
| Q1 positives claimed | **20 of 29 = 69%** | 26 of 29 = 90% | 80%: **missed** |
| Q2 negatives claimed | **0 of 72**; the detector alone 0 of 72 | 3 of 72; detector alone 7 | at most 3%: met |
| Q3 candidates in the positives with a loan label | 1,242 of 1,496 = 83% | 84% | 80%: met |
| pairs with 1 to 29 labelled words claimed | 0 of 31 | 5 of 31 | |
| pairs with 100 labelled words or more claimed | 15 of 17 | 17 of 17 | |

**Goal missed on Q1.** The two runs are the two ends of one trade. Without known sources the tool claims nine layers in ten and also the international vocabulary that lists share through third languages. With the three colonial languages set aside it claims nothing at all where the labels say nothing is there (0 of 72, and the detector alone is silent too), and loses the smaller and the mediated layers: Hup, Kalina, Indonesian, Japanese and Malagasy against Spanish (their Romance words are Portuguese or French and largely the same words English has), and Hausa and Kanuri against Persian (9 and 8 candidates, where 13 and 14 stood: part of their Arabic words are also in Spanish).

Neither setting meets both goals; which one a user wants depends on the question. To ask "is there ANY shared layer" run without known sources and read the list. To ask "is there a layer BEYOND the languages everyone borrowed from" give those languages as known sources and accept that layers under about a hundred words may be lost. That choice is now stated in the tool's header.

*Note after review issue #90.* The losses are better described by what kind of positive a pair is than by its size. Regrouped by the reviewer, pairs with 30 words or more whose recorded source IS the witness keep 17 of 18 claims with known sources; the pairs lost are mostly those where the witness is only a relative or a fellow carrier of the source (Portuguese words against Spanish, Arabic words against Persian), and two of the 17 pairs with 100 broad labels or more are lost as well. "Layers under about a hundred words may be lost" is therefore too simple and is withdrawn; the header now says that known sources cost mainly the layers the witness shows only as a relative or go-between. The second setting was chosen after seeing the first, as stated.

## 160. Correction after review issue #84: merging witnesses is not shown to beat running them one by one (`run_merged_vs_single.py`)

Section 141 reported that a ranked language against three other borrowers in ONE list was claimed in 7 of 8 groups, and I set that beside section 140's 3 of 8 for single pairs and wrote, in the report, the README and the tool's header, that merging "reaches an absent source far better than one borrower alone". The reviewer of issue #84 ran section 141's own 24 ranked-witness pairs one by one. I repeated that here.

| On section 141's eight groups | Result |
|---|---|
| Single case pairs claimed | 11 of 24 |
| Groups in which any of the three single pairs is claimed | **7 of 8**, the same seven as the merged list; Welsh missed by both |
| Single control pairs claimed | 0 of 24 (the detector alone: 0) |
| Groups claimed by the third-listed witness alone | 4 of 8 |

**The claim of a gain from merging is withdrawn.** Sections 140 and 141 used different panels; on the same panel the merged list and "any of three" agree group for group. What section 141 shows is that its eight panels carry a shared signal that single comparisons also find. Section 143 had already shown, by rule, that merging adds little (8 groups against 6) and can hide a witness's signal.

Three further cautions from the same review, all accepted. Taking the best of three single runs has three chances at a claim and has not been calibrated (the 24 single controls here are clean, which is some evidence and not a calibration). In two groups a witness is related to the ranked language (Komi with Hungarian, both Uralic: 20 candidates at 14.8 deviations, where inheritance and the common Slavic words cannot be told apart), and Romanian with Hungarian is direct contact. And section 155's four successes all rest on one witness list.

The tool's header now says: compare the ranked language with other borrowers of the source, in one list or one by one; the two gave the same verdicts where both were tried.

## 161. Section 155 with a second Semitic witness: 0 of 5. Goal missed (`run_semitic2.py`, review issue #84)

All four successes of section 155 used one witness, Ancient Aramaic. The reviewer of issue #84 asked for an independent one. The only other Semitic list at hand is Akkadian, a further branch away. The five borrowers of Arabic or Syriac words from section 155 against it, with the same eight controls; `--more`, no known source. Rules committed first (36e809e).

| Ranked, against Akkadian | Deviations | Candidates | Claimed | The same against Aramaic (section 155) |
|---|---|---|---|---|
| Persian | 8.6 | 8 | no | 10.9, 31, claimed |
| Armenian | 2.9 | 0 | no | 7.7, 11, claimed |
| Hausa | 3.5 | 0 | no | 9.8, 10, claimed |
| Avar | 3.0 | 0 | no | 1.8, 9, no |
| Azerbaijani | 2.2 | 0 | no | 9.9, 1, no |
| 8 controls | at most 1.5 | at most 1 | none | none |

**Goal missed**: 0 of 5 (needed 3); controls 0 of 8.

Section 155's result depends on its witness. Against Akkadian only Persian is detected, and its eight candidates are right as far as I can judge (*tanur* with *tinūru* oven, *barq* with *berqu* lightning, *qabr* with *qabru* grave, *pil* with *pīru* elephant) but too few. Aramaic and Arabic are both West Semitic and their shared words are still close in sound; Akkadian stands a branch further off, lost several consonants, and its list is keyed to meanings by dictionary glosses. So "a relative of the source on the list" holds for a relative about as near as Aramaic is to Arabic, and not one step further. *Note after review issue #96:* that sentence puts the miss down to linguistic distance, which this run cannot show: the Akkadian list is also smaller, keyed to meanings by dictionary glosses, and covers fewer of the meanings; a comparison at matched coverage is needed before distance can be named as the cause. Section 155's heading claim (a distant relative can still show a layer) is to be read with that bound.

## 162. How often does "the best of several witnesses" claim a layer where none is recorded? A recount of published runs

A description from results already in the repository, no new run. The reviewer of issue #84 pointed out that taking any claim among several single-witness runs gives several chances and has no error rate of its own. The published control runs can be grouped by ranked language to give one.

| Runs (source) | Ranked languages | Witnesses each | Ranked languages with ANY witness claimed |
|---|---|---|---|
| Unrelated pairs of the loanword database (section 137, `results/claim_wold.csv`) | 32 | 1 to 20, median 4.5 | **0** (27 of the 32 have three witnesses or more: 0 of 27; the detector alone fires for 1) |
| Four Siberian languages against seven witnesses (section 136) | 4 | 7 | **0** |
| Section 141's controls run singly (section 160) | 8 | 3 | **0** |
| Benchmark negatives, colonial languages known (section 159) | 33 | 1 to 4 | **0** |
| Benchmark negatives, no known source (section 158) | 33 | 1 to 4 | **3** (Indonesian, Iraqw, Yaqui: real loans through a third language) |

Where the lists share nothing recorded and either lie far from the international vocabulary or have it set aside, the best of several witnesses claimed a layer for none of 77 ranked languages (dependent in part: the same languages recur across the rows). The only any-of-several claims are section 158's three, which are shared loanwords and not chance. This is a recount, not a permutation of the whole selection procedure, which the reviewer asked for and which remains to be done; but it bounds the worry: with the ten-word rule, several chances have not yet produced a single chance claim.

## 163. The whole selection procedure under permutation: nothing claimed in 32 runs. Goal met (`run_selection_null.py`, review issue #84)

Both ways of using several witnesses give a ranked language several chances. The reviewer of issue #84 asked for the null of the whole procedure. For each of section 141's eight ranked languages and four seeds, the ranked list's meanings were shuffled over its words, so that it shares no layer with anything by construction, and the entire procedure was run on it: three single-witness runs and the merged run, with the same witnesses, known sources and claim rule. Rules committed first (9f7fd6d).

| Over 32 permuted group-runs | Result | Needed |
|---|---|---|
| Any of the three single runs claimed | **0** | at most 1 |
| The merged list claimed | **0** | at most 1 |
| Single runs claimed, of 96 | 0; the detector alone fired in 0 | |
| Merged runs in which the detector alone fired | 0 | |
| Longest candidate list in any of the 128 runs | 2 words | |

**Goal met.** With the meanings shuffled, neither procedure claims anything, the detector never fires, and no run lists more than two words. Against that null, the 7 of 8 groups claimed on the real lists (sections 141, 160) are not a product of having several chances. What they are a product of (the absent source, direct contact, or common descent in the groups where a witness is related) the permutation cannot say; that still rests on reading the lists.

A shuffle of this kind destroys every tie between the lists, including the tie of word length to meaning that section 156 found, so it is a lenient null for the detector's deviations; it is the right null for "does several chances manufacture a claim", which is what was asked.

## 164. Each known source alone on the benchmark, and the positives split by what the witness is (`run_benchmark3.py`, review issue #90)

A description, no goal. The reviewer of issue #90 asked which of section 159's three known sources removes what. The 29 positives and 72 negatives of the benchmark, run with ONE known source at a time (never the witness itself). Positives are split by rule: the witness IS the recorded source when 30 words or more carry its very name as source; otherwise it is a relative or fellow carrier.

| Kind of pair | Known source given | Pairs | Claimed with no known source | Claimed with this one |
|---|---|---|---|---|
| Negative | English | 72 | 3 | **0** |
| Negative | Spanish | 64 | 3 | **0** |
| Negative | Russian | 46 | 1 | 1 (Iraqw with Persian) |
| Positive, witness is the recorded source | English | 18 | 18 | 17 (Kalina with Spanish, at 5.0 deviations, just under the bar) |
| the same | Spanish | 9 | 9 | 9 |
| the same | Russian | 13 | 13 | 13 |
| Positive, witness a relative or carrier | English | 11 | 8 | 5 |
| the same | Spanish | 7 | 5 | 3 |
| the same | Russian | 11 | 8 | 6 |

What it shows. **One known source is enough for the false layers and costs the true ones almost nothing where the witness is the source**: English alone, or Spanish alone, removes all three claims among the negatives, and of the 40 pair-settings in which the witness is the recorded source, 39 stay claimed. The cost falls on the other kind of positive, where the witness only resembles the source: Indonesian's and Japanese's Portuguese words against Spanish go with English or with Russian known, Hausa's and Kanuri's Arabic words against Persian go with English or Spanish known (9 candidates each, one short). Russian as a known source does little either way.

So the practical rule is narrower than section 159's: give ONE widely borrowed language as known source, not several. It is a description of one benchmark, made after seeing sections 158 and 159, and is recorded as such; the tool's header gives it as a suggestion with that caveat.

## 165. The recorded source itself as witness, pairs by rule: 9 of 13 claimed. Goal missed (`run_direct_donor.py`)

Section 164 found that where the witness is the recorded source the tool keeps nearly every claim; those witnesses were European. The loanword database also holds lists of languages that are recorded sources of others. By rule, every pair in which 30 words or more of a ranked language (not Indo-European, not a creole) name the witness as their source: 13 pairs. English is the one known source; each pair plain and with `--more`. Rules committed first (4d14e2c).

| Ranked, witness | Labelled from the witness | Deviations | Candidates plain / with `--more` | Of the plain candidates: any loan label / from the witness | Claimed |
|---|---|---|---|---|---|
| Ceq Wong, Indonesian | 361 | 54.0 | 191 / 219 | 169 / 168 | yes |
| Iraqw, Swahili | 146 | 35.6 | 100 / 108 | 86 / 82 | yes |
| Hausa, Kanuri | 73 | 62.5 | 211 / 220 | 175 / 39 | yes |
| Kanuri, Hausa | 108 | 47.9 | 200 / 214 | 140 / 56 | yes |
| Mapudungun, Imbabura Quechua | 47 | 24.3 | 82 / 93 | 70 / 10 | yes |
| Malagasy, Indonesian | 129 | 35.7 | 108 / 153 | 39 / 26 | yes |
| Japanese, Mandarin | 670 | 22.9 | 46 / 46 | 41 / 39 | yes |
| Vietnamese, Mandarin | 419 | 25.4 | 35 / 35 | 28 / 28 | yes |
| Oroqen, Mandarin | 64 | 7.0 | 11 / 11 | 10 / 10 | yes |
| White Hmong, Mandarin | 372 | 8.8 | 4 / 4 | 3 / 2 | **no** |
| Thai, Mandarin | 56 | 4.3 | 0 / 0 | | **no** |
| Indonesian, Dutch | 143 | 3.7 | 13 / 21 | 12 / 12 | **no** (not detected) |
| Japanese, Indonesian | 40 | 0.7 | 4 / 4 | 1 / 0 | **no** |

**Goal missed**: Q1 9 of 13 claimed (needed 11); Q2 774 of 1,005 plain candidates labelled = 77% (needed 80%).

Reading the misses and the label rate:

- **Chinese did better than I declared it would**: Japanese and Vietnamese are claimed with 46 and 35 candidates, nine in ten of them labelled Chinese; White Hmong and Thai, with one-syllable words and tones the scorer does not see, are not. Out of 670 and 419 labelled Chinese words, 46 and 35 is a small part: claimed, and mostly not listed.
- **Indonesian with Dutch is lost to the known source.** Twelve of its thirteen candidates are Dutch loans, yet the detector stays at 3.7: Dutch words that also resemble English are set aside, the cost that section 164 found for witnesses that only resemble the source, here hitting a witness that IS the source but is a close relative of the known one. One known source is not free when it is kin to the witness.
- **Japanese with Indonesian** should not have been in the set. *Correction after review issue #96:* its 40 labels all read "Proto-Malayo-Polynesian", which my unanchored pattern `Malay` matched; none says Malay or Indonesian, and my sentence that the labels "say Malay for a route of the words" was wrong. By the stated rule there are 12 eligible pairs, and 9 of 12 claimed is still under the goal's eleven of thirteen in proportion. The other patterns have not been audited for the same fault; an explicit alias map and a published list of eligible pairs before scoring are owed.
- **The label rate falls short through two declared causes.** Malagasy with Indonesian (39 of 108 labelled) are related languages and most of the list is inheritance. Hausa with Kanuri and Mapudungun with Quechua list words labelled as loans from a third source both sides took (Arabic, Spanish): 175 and 140 and 70 labelled, of which only 39, 56 and 10 from the witness. Without Malagasy the rate is 735 of 897 = 82%.

So with pairs set by rule and the recorded source as witness: 9 of 13 overall, and 9 of 10 once the tone languages against Mandarin and the mislabelled pair are set apart, which is a reading after the fact and not a result. The miss stands.

## 166. Do the benchmark's candidates come from the witness's kind of source? Three in four do (`describe_benchmark_donor.py`, review issues #84, #90)

A description, no goal. Section 158 reported that 84% of the candidates in the benchmark's positives carry a loan label. Two reviews pointed out that a loan label of any source does not show the witness as donor. Each candidate's own label, read three ways, over the 29 positive pairs (plain run, immediate sources):

| Of the 2,209 candidates | Count | Share | Share among all 45,344 ranked words of these pairs |
|---|---|---|---|
| carry any loan label | 1,847 | 83.6% | 24.1% |
| carry a label of the witness's kind (its keyword list) | 1,675 | **75.8%** | 9.6% |
| carry a label naming the witness itself | 1,489 | 67.4% | |

Three candidates in four are recorded as loans from the witness's kind of source, against about one ranked word in ten at large; two in three name the witness itself. So for most of the benchmark the tool's candidates are donor-specific, not just loans.

The pairs where they are not are the ones already marked in sections 158 to 164, and the table (`results/benchmark_donor.csv`) shows them one by one. Bezhta against Persian: 52 candidates, 49 labelled loans, none labelled Persian or Arabic (the database records Avar as their immediate source: an Arabic and Persian layer that came through Avar). Indonesian against Sanskrit and against Spanish: 41 and 32 candidates of which 0 and 3 are of the witness's kind (Indonesian's Sanskrit words are recorded with other names and its European words are Dutch and Portuguese). Thai against Sanskrit: 9 of 49. Hup against Spanish: 11 of 33, with none naming Spanish (Portuguese). In these the claim "the lists share a layer" is true and the layer is not the one the benchmark's label rule had in mind.

## 167. The benchmark's rates resampled by recipient language (`describe_benchmark_bootstrap.py`, review issue #90)

A description, no new run. The benchmark's 132 pairs come from 33 ranked languages, four each, so its pairs are not independent trials. Whole ranked languages are drawn with replacement (4,000 draws) and each rate recomputed; the range is the middle 95% of the draws.

| Rate | No known source (section 158) | English, Spanish, Russian known (section 159) |
|---|---|---|
| Positives claimed (29 pairs from 23 languages) | 90%, range 77% to 100% | 69%, range 52% to 84% |
| Negatives claimed (72 pairs from 33 languages) | 4.2%, range 0% to 9.2% | 0%, range 0% to 0% (no claim occurs, so the resampling cannot move) |
| Candidates of the positives with a loan label | 84%, range 75% to 89% | 83%, range 73% to 89% |

Read with these ranges, section 158's "90%" does not clear its bar of 80% with certainty (the range starts at 77%), and its miss on the negatives (4.2% against 3%) is within what a different draw of languages could reverse either way. The difference between the two settings in positives claimed (90% against 69%) is larger than either range's half-width but the ranges overlap; it is the same 29 pairs under both, so the paired count of section 164 (losses only, no gains) is the firmer evidence for it. A range of 0% to 0% is not a claim that the rate is zero: with 72 pairs and none claimed, a true rate of up to about 4% would still give that result one time in twenty.

## 168. A close relative of the ranked language as known source, to set inheritance aside: 7 of 9 inherited pairs still claimed. Goal missed (`run_sister_known.py`)

Between related languages the tool claims inheritance as readily as borrowing. The tool's own provision might answer it: an inherited word is shared with the ranked language's closest relatives, a borrowed one is not; so give a close relative (sister, ancestor or descendant, closer than the witness) as known source and see what is left. Nine inherited pairs and eight borrowed layers between related languages; no `--more`; no known source for comparison. Rules committed first (e7329bc).

| Kind | Ranked, witness | Known source | Plain: deviations / candidates | With it: deviations / candidates | Candidates kept | Claimed with it |
|---|---|---|---|---|---|---|
| inherited | Lithuanian, Sanskrit | Latvian | 26.8 / 46 | 7.8 / 11 | 24% | yes |
| inherited | Old Norse, Gothic | Old English | 98.5 / 406 | 20.8 / 42 | 10% | yes |
| inherited | Avestan, Sanskrit | Persian | 89.2 / 323 | 65.8 / 221 | 68% | yes |
| inherited | Latin, Sanskrit | Italian | 22.1 / 46 | 7.5 / 14 | 30% | yes |
| inherited | Ancient Greek, Sanskrit | Modern Greek | 14.8 / 40 | 9.9 / 14 | 35% | yes |
| inherited | Hawaiian, Maori | Marquesan | 76.3 / 600 | 64.2 / 367 | 61% | yes |
| inherited | Maori, Rapa Nui | Tuamotuan | 68.4 / 375 | 49.1 / 229 | 61% | yes |
| inherited | Finnish, Hungarian | Estonian | 19.2 / 77 | 4.0 / 10 | 13% | no |
| inherited | Finnish, Mansi | Estonian | 8.8 / 23 | 3.9 / 8 | 35% | no |
| borrowed | Middle English, French | Old English | 68.0 / 435 | 74.8 / 295 | 68% | yes |
| borrowed | Irish, Old English | Old Irish | 23.4 / 65 | 8.6 / 32 | 49% | yes |
| borrowed | Polish, Middle High German | Old Church Slavonic | 32.6 / 129 | 34.1 / 91 | 71% | yes |
| borrowed | Serbo-Croatian, Italian | Old Church Slavonic | 35.1 / 111 | 26.9 / 77 | 69% | yes |
| borrowed | Romanian, Old Church Slavonic | Latin | 32.6 / 114 | 22.0 / 74 | 65% | yes |
| borrowed | Romani, Modern Greek | Sanskrit | 15.5 / 58 | 13.0 / 43 | 74% | yes |
| borrowed | Welsh, Latin | Old Irish | 45.9 / 190 | 27.4 / 108 | 57% | yes |
| borrowed | Breton, Latin | Old Irish | 50.0 / 226 | 33.3 / 135 | 60% | yes |

**Goal missed** on Q1: 7 of the 9 inherited pairs are still claimed (at most 1 allowed). Q2 met: all 8 borrowed layers stay claimed.

The relative does take inheritance away, but not enough of it. A word is set aside only when it clearly matches the known list, and a sister's cognate is often too changed, or filed under a neighbouring meaning, or missing from a list of some 1,300 meanings. So Lithuanian loses three quarters of its words shared with Sanskrit when Latvian is known (46 to 11) and Old Norse nine tenths of those shared with Gothic (406 to 42), and what is left still passes ten words. Where the relative is not close (Persian for Avestan) or the family's lists agree poorly in which meanings they fill (the Polynesian lists), a third is taken at most.

The borrowed layers keep 49% to 74% of their candidates, the inherited sets 10% to 68%: the two kinds differ on average and overlap (Avestan with Sanskrit and the Polynesian pairs keep as much as a borrowed layer does). No threshold on "kept" separates them here, and none is proposed.

So this provision does not solve the related-language problem either. It is useful one way: with the ranked language's closest relative known, the list that remains is much richer in borrowed words where the layer is borrowed (Romanian against Old Church Slavonic with Latin known keeps 74 of 114), and that is how the header now suggests using it, as a filter for reading, not as a verdict.

## 169. Setting the relative's words aside more freely does not separate inheritance from borrowing either (`dev_known_level.py`, `dev_known_level2.py`, development)

A development look on section 168's seventeen pairs, no goal, recorded so that it is not tried again. Section 168's relative took out too little inheritance because the tool sets a word aside only at a chance value of .05 against the known list. Two things were loosened: the level (.2, .5, and 1.0, which sets aside every word the relative's list has a counterpart for), and, in a second look, words whose meaning the relative's list lacks were set aside as well.

| Setting | Inherited pairs still claimed, of 9 | Borrowed layers still claimed, of 8 |
|---|---|---|
| level .05 (the tool's; section 168) | 7 | 8 |
| level .2 | 6 | 8 |
| level .5 | 4 | 8 |
| level 1.0 | 2 | 6 |
| level .2, uncovered meanings set aside | 6 | 8 |
| level .5, uncovered meanings set aside | 4 | 7 |

No setting takes the inherited claims away while keeping the borrowed ones. Three inherited pairs resist every reasonable level: Avestan with Sanskrit (Persian is two thousand years younger than Avestan and too changed to vouch for its words: 115 candidates left at level .5), and the two Polynesian pairs (62 and 42 left even with uncovered meanings removed: the sister lists spell the same words differently enough, in vowel length and glottal stops, that the sister does not vouch for them). At the level that removes nearly all inheritance (1.0), Romanian's Slavic layer goes too (74 words to 1), because Latin's list has some word for almost every meaning.

The tool keeps its level of .05. The two settings exist in `find_layer.py` as named constants with their defaults unchanged (the self-test passes), so that a reader can repeat this.

**Where the related-language question stands after sections 138, 149, 150, 168 and this one:** the tool cannot separate inheritance from borrowing by the share of basic meanings, by a relative as known source at any strictness, or by a minimum list size. Between related languages its claim means shared vocabulary, and a human reading of the list, helped by the relative filter, has to do the rest.

## 170. The direct-donor test again with an explicit alias map: 9 of 11 claimed. Goal missed (`run_direct_donor2.py`, review issue #96)

Section 165 picked its pairs with loose patterns and one pair came in wrongly. Here a source row counts for a witness only if its source language name equals one of a short list written down for that witness (Indonesian: Malay, Indonesian; Mandarin: Chinese, Mandarin Chinese, Northern Chinese; and the witness's own name for the rest), other stages and varieties left out by name. The inventory of every pair with its count was written and committed (96305df, `results/direct_donor2_inventory.csv`) before anything was scored. Rules: 192367e.

Eleven pairs are eligible. Against section 165: Japanese with Indonesian is gone (its labels are Proto-Malayo-Polynesian), and so is Thai with Mandarin (its Chinese labels are Old and Middle Chinese, a different stage; 2 words say Chinese).

| Check | Result | Needed |
|---|---|---|
| Q1 eligible pairs claimed | **9 of 11 = 82%** | 85%: missed |
| Q2 plain candidates with a loan label | **773 of 1,001 = 77%** | 80%: missed |
| candidates whose own label is one of the witness's listed names | 462 of 1,001 = 46% | |

**Goal missed.** Not claimed: White Hmong with Mandarin (158 labelled words; 4 candidates) and Indonesian with Dutch (143 labelled words; 13 candidates, 12 of them Dutch, not detected with English as known source). The reviewer's own runs of that last pair show it is English that does it: 106 candidates with no known source, 68 and 71 with Hawaiian or Swahili known, 13 with English.

The label rates are section 165's with the same causes: Malagasy with Indonesian is related languages (39 of 108 labelled), and Hausa with Kanuri, Kanuri with Hausa and Mapudungun with Quechua list many words that both sides took from a third source, so that fewer than half of all candidates name the witness itself. With the recorded source as witness the tool claims the layer four times in five and lists it together with whatever else the two lists share.

## 171. The selection procedure under a permutation that keeps word length: nothing claimed in 32 runs. Goal met (`run_selection_null2.py`, review issue #96)

Section 163's shuffle moved meanings over all words of the ranked list and so also broke the tie between a meaning and the length of its word, which section 156 found to inflate the detector; it was a lenient null. Here meanings are moved only among words of the same length. Otherwise as section 163: eight ranked languages, four seeds, three single runs and the merged run each. Rules committed first (076588a).

| Over 32 permuted group-runs | Length kept (here) | Section 163 | Needed |
|---|---|---|---|
| Any of the three single runs claimed | **0** | 0 | at most 1 |
| The merged list claimed | **0** | 0 | at most 1 |
| Single runs in which the detector alone fired, of 96 | 0 | 0 | |
| Merged runs in which the detector alone fired, of 32 | 0 | 0 | |
| Longest candidate list in any of the 128 runs | 4 words | 2 words | |

**Goal met.** With short words kept on meanings that short words had, the procedure with several chances still claims nothing. The reviewer's other caution stands: 32 runs exclude neither rare errors nor a claim that rests on inherited vocabulary, which no shuffle of meanings can imitate.

## 172. Akkadian against Aramaic as witness at matched coverage: coverage explains part of section 161's miss, not all (`describe_semitic_coverage.py`, review issue #96)

A description, no goal. Section 161 put the miss against Akkadian down to its greater distance from Arabic; the reviewer of issue #96 noted that the Akkadian list also covers fewer meanings. The Akkadian list has 843 meanings (2,299 rows), the Aramaic one 1,191 (1,923 rows). The five borrowers of section 161 against Aramaic as it is, Aramaic cut to Akkadian's 843 meanings, Aramaic cut further to no more words per meaning than Akkadian has, and Akkadian; `--more`, no known source. (The script failed twice before its first result on slips of mine, a quoting error and a dropped column; nothing had been computed.)

| Ranked | Aramaic, whole | Aramaic on Akkadian's meanings | the same, words per meaning capped | Akkadian |
|---|---|---|---|---|
| Persian | 10.9 deviations, 31 candidates, claimed | 9.6, 27, claimed | 8.4, 24, claimed | 8.6, 8, no |
| Armenian | 7.7, 11, claimed | 4.0, 2, no | 5.0, 3, no | 2.9, 0, no |
| Hausa | 9.8, 10, claimed | 7.3, 3, no | 7.8, 3, no | 3.5, 0, no |
| Avar | 1.8, 9, no | 0.7, 6, no | 0.1, 5, no | 3.0, 0, no |
| Azerbaijani | 9.9, 1, no | 7.4, 0, no | 8.6, 0, no | 2.2, 0, no |
| Claimed, of 5 | 3 | 1 | 1 | 0 |
| Candidates in all | 62 | 38 | 35 | 8 |

The reviewer was right that coverage matters: on Akkadian's meanings Aramaic loses two of its three claims, both of which had stood at the ten-word edge (Armenian 11, Hausa 10). It is not the whole story: at the same meanings and the same number of words per meaning, Aramaic still lists 35 candidates where Akkadian lists 8, and still claims Persian with 24. What makes up that remaining gap, the Akkadian list's keying by dictionary glosses or Akkadian's distance from Arabic, this comparison cannot separate. Section 161's sentence about distance is withdrawn in favour of this: **against Akkadian the layers are not found; about a third of the shortfall is the list's coverage, and the rest is unexplained between gloss quality and distance.**

## 173. The one-known-source policy, frozen, on fresh witnesses: no negative claimed, but 6 of 11 positives. Goal missed (`run_policy_fresh.py`, review issues #90, #96)

Sections 158 to 164 arrived after the fact at a policy: give one widely borrowed language as known source. Here it is fixed beforehand (English known; Spanish when English is the witness) and tested where it has not been: the series' lists of English, French, Portuguese, Avar and Latin as witnesses against the 33 recipients. Positives need 30 words or more whose source name equals the witness's; negatives need no source row of the witness's kin or carriers at all (a loose exclusion list, so that doubtful pairs are not called negative). The inventory of all 165 pairs was committed before scoring (4b1fc9f): 11 positives, 41 negatives, 113 in between. Rules: 1173f90.

| Check | Result | Needed |
|---|---|---|
| Q1 positives claimed | **6 of 11 = 55%** | 85%: missed |
| Q2 negatives claimed | **0 of 41**; the detector alone fired on none | at most 3%: met |

| Positive (ranked, witness) | Words naming the witness | Deviations | Candidates | Claimed |
|---|---|---|---|---|
| Bezhta, Avar | 261 | 83.1 | 301 | yes |
| Archi, Avar | 80 | 40.4 | 146 | yes |
| Takia, English | 198 | 19.9 | 79 | yes |
| Hawaiian, English | 152 | 13.8 | 12 | yes |
| Japanese, English | 113 | 9.5 | 38 | yes |
| Hup, Portuguese | 83 | 10.8 | 18 | yes |
| Hausa, English | 68 | 5.3 | 7 | no |
| Malagasy, French | 67 | 6.6 | 9 | no |
| Swahili, English | 53 | 5.6 | 6 | no |
| Kanuri, English | 46 | 6.5 | 3 | no |
| Gurindji, English | 34 | 2.5 | 0 | no |

**Goal missed on Q1.** The safety half holds on fresh witnesses: 41 pairs, no claim, no detection. The sensitivity half does not: every positive of 83 words or more is claimed, none under 70. Four of the five misses are detected and stop short of ten candidates.

Two things are confounded in the misses, and this run does not separate them. The layers are small (34 to 68 words). And four of the five have English as witness, whose list in the series is in ordinary English spelling, not in sounds: a borrower's *naif* or *buk* is compared with the letters of "knife" and "book". The tool's header has warned since section 91 that it compares sounds and that a list in spelling costs it; Hawaiian, with 152 English words, lists only 12. French is in spelling too (Malagasy, 9 candidates).

So, for the policy: with one known source the tool has now claimed nothing in 41 fresh negative pairs, and it finds layers of about 80 words and up when the witness is the source. Below that, and against lists in conventional spelling, it mostly detects and does not list ten words.

## 174. Was it the spelling? English in sounds as witness: 5 of 7 claimed against 3 in spelling. Goal missed by one (`run_english_sounds.py`)

Section 173 could not say whether its missed English layers were lost to their size or to the English list being in spelling. The loanword database has an English list in sounds. The same seven positives and eleven negatives for the witness English, the same policy and claim rule, each pair against both lists. Rules committed first (1d3ee39).

| Ranked | Words naming English | Spelling: deviations, candidates, claimed | Sounds: deviations, candidates, claimed |
|---|---|---|---|
| Takia | 198 | 19.9, 79, yes | 31.7, 112, yes |
| Hawaiian | 152 | 13.8, 12, yes | 15.1, 58, yes |
| Japanese | 113 | 9.5, 38, yes | 16.3, 70, yes |
| Hausa | 68 | 5.3, 7, no | **9.4, 30, yes** |
| Swahili | 53 | 5.6, 6, no | **7.5, 23, yes** |
| Kanuri | 46 | 6.5, 3, no | 7.1, 9, no |
| Gurindji | 34 | 2.5, 0, no | 2.5, 1, no |
| 11 negatives | | none claimed (at most 3 candidates) | none claimed (at most 6 candidates; Iraqw at 5.0 deviations) |

**Goal missed**: 5 of 7 against the list in sounds (needed 6); 0 of 11 negatives.

Spelling was a large part of section 173's misses and not all of it. In sounds the same pairs list twice as many candidates (303 against 145), of which 171 carry a label naming English against 60 (Takia's are labelled Tok Pisin, an English-based language, and are not counted in that), and two more layers are claimed. Hawaiian goes from 12 words to 58. What is left is size: Kanuri's 46 English words give 9 candidates, one short, and Gurindji's 34 give 1.

This settles what section 173 left open, and gives the user's condition "provided there is enough data" two concrete parts, on this evidence: the lists must be in sounds, and the layer needs to be of about fifty words in a list of some 1,300 meanings to be claimed with the witness as source. With both, the English layers are claimed in 5 of 5; the two below fifty are not.

## 175. The spelling finding as a prediction: French and Portuguese turned into sounds. Goal met, narrowly (`run_romance_sounds.py`)

Section 174's conclusion was drawn after the fact. Here it is stated before the run for the two other witnesses of section 173 whose lists are in a spelling far from their pronunciation: French and Portuguese, converted to sounds by rule (the epitran package), English the one known source. Prediction: both positives of section 173's inventory are claimed against the list in sounds, each with more candidates than against the list in spelling, and no negative is claimed. Rules committed first (460bd12).

| Pair | Words naming the witness | Spelling: deviations, candidates, claimed | Sounds: deviations, candidates, claimed |
|---|---|---|---|
| Malagasy, French | 67 | 6.6, 9, no | **9.1, 11, yes** |
| Hup, Portuguese | 83 | 10.8, 18, yes | **11.9, 29, yes** |
| 10 negatives (Archi, Iraqw, Ket, Oroqen, Sakha against each) | 0 | none claimed | none claimed (at most 3 candidates) |
| reported, 10 to 29 words: Kalina, French | 22 | 7.2, 21, yes | 6.9, 22, yes |
| Hausa, Kanuri, Indonesian, Tarifiyt Berber with French; Indonesian, Swahili with Portuguese | 13 to 28 | none claimed | none claimed |

**Goal met**: both positives claimed in sounds with more candidates than in spelling; 0 of 10 negatives.

The prediction held, and narrowly for French: Malagasy goes from 9 candidates to 11, one above the minimum, where English had gone from 12 to 58 for Hawaiian. A rule-based converter is a rough stand-in for a transcription, and Malagasy's French words are fitted to a sound system far from French. Portuguese gains more (18 to 29, with 13 instead of 7 candidates naming Portuguese). Two positives are a thin test; what it adds to section 174 is that the direction was called beforehand and came out, on two other languages and with no negative claimed.

The tool's header already says to give lists in sounds; it now adds the size of the cost seen here (a half to nearly all of the candidates).

## 176. A fault in how Cyrillic lists were read, and its repair: 5 of 6 cases claimed, no control. Goal met (`run_cyr_fix.py`)

**The fault.** Asking why Azerbaijani against Aramaic listed one word in section 155, I looked at how its words were being read. The cleaning step shared by every script since the early sections (a) drops seven letters of Azerbaijani Cyrillic, ә ү ҹ һ ғ ө ҝ, 1,869 letters in a list of 1,761 words, so that *ҹәннәт* "paradise" was compared as "nt" and *гәләм* "pen" as "glm"; and (b) reads the palochka of the Daghestanian and Chechen orthographies, which marks the consonant before it and is typed in the series as the Cyrillic letter І, a Latin capital I or the palochka proper (52,028 times in 93 lists), mostly as the vowel *i*, so that *гІадат* "custom" was compared as "giadat". Every earlier run with such a list compared damaged words. Between two Cyrillic lists the damage is alike on both sides; against any other witness it only hurts.

**The repair** is in `find_layer.py` (`CYR_FIX`, on by default; the self-test passes): in a word written in Cyrillic the palochka is no sound of its own, and the seven letters get their sounds. The shared cleaning step of the older scripts is left as it was, so that they still reproduce their published results.

**The test**, each pair with the repair off and on, `--more`, no known source. Rules and repair committed first (466f51f).

| Kind | Ranked, witness | Off: deviations, candidates, claimed | On: deviations, candidates, claimed |
|---|---|---|---|
| not claimed before | Azerbaijani, Ancient Aramaic | 8.8, 1, no | **12.5, 20, yes** |
| not claimed before | Avar, Ancient Aramaic | 2.5, 10, no | 2.4, 8, no |
| never run | Azerbaijani, Persian | 45.4, 255, yes | 39.6, 290, yes |
| never run | Lak, Persian | 34.4, 99, yes | 28.2, 90, yes |
| never run | Lezgian, Persian | 43.4, 178, yes | 44.9, 179, yes |
| never run | Chechen, Persian | 7.3, 14, yes | 8.0, 15, yes |
| claimed before | Lezgian, Azerbaijani | 80.0, 393, yes | 103.9, 445, yes |
| claimed before | Avar, Persian | 18.0, 71, yes | 17.5, 73, yes |
| 8 controls | | none claimed (at most 2 candidates) | none claimed (at most 2 candidates) |

**Goal met**: with the repair 5 of the 6 first cases are claimed (4 without it), both earlier claims stay, no control is claimed.

What the repair does and does not do. The Azerbaijani letters matter: against Aramaic the list goes from 1 candidate to 20 and a claim, against Persian from 255 to 290, against Lezgian from 393 to 445. The palochka matters little, and not always upward (Avar against Aramaic 10 to 8, Lak against Persian 99 to 90): read as a vowel it added a sound to both sides of many comparisons and cost less than I expected.

**What this changes in earlier sections.** Runs with the Azerbaijani list as ranked language or witness understated it: section 138 (Lezgian with Azerbaijani: claimed anyway), section 140 (Armenian with Azerbaijani: not detected at 4.5 deviations with 15 candidates; not rerun here), section 155 (Azerbaijani with Aramaic: 1 candidate, now 20, which would have made that section 5 of 7), and the Mapudungun and Shipibo-Conibo controls (still nothing). Runs with Daghestanian and Chechen lists (sections 141, 150, 155, 160, 163) read the palochka as *i*; by this test the effect on their verdicts should be small, and they have not been rerun. None of the claims that were made is known to depend on the fault. The older sections stand as run, with this note.

## 177. More dropped letters repaired; they do not explain the Permic failures. Goal missed (`run_sym_fix.py`)

After section 176 every list of the series with 800 forms or more (289 lists) was searched for letters that the shared cleaning step drops. Marks of aspiration, glottalisation, palatalisation and length are dropped by design. But some dropped letters are sounds: the vowel written ɩ (1,227 times in the Udmurt list, 1,055 in Komi, 746 in Jamaican Creole), the Greek letters φ δ ϑ ι and the thorn þ in several old lists (some 1,700 letters), ß, λ, and prenasalisation marks. Udmurt *vakɩt* "time" had been compared as "vakt". `find_layer.py` now gives each of them a sound (`SYM_FIX`, on by default; the self-test passes).

Udmurt and Komi are the languages whose old Iranian words the tool never found (sections 134, 139), so the repair was put to that question, with the outcome left open beforehand. Each pair with the repair off and on, `--more`. Rules and repair committed first (71458ea).

| Kind | Ranked, witness | Off: deviations, candidates | On: deviations, candidates, claimed |
|---|---|---|---|
| Iranian | Udmurt, Ossetic | 2.0, 3 | 3.4, 4, no |
| Iranian | Komi, Ossetic | 0.2, 3 | 1.1, 2, no |
| Iranian | Udmurt, Persian | 5.3, 10 (claimed) | 5.7, 7, no |
| Iranian | Komi, Persian | 4.0, 0 | 4.6, 0, no |
| kept | Udmurt, Russian | 67.8, 201 | 48.6, 205, yes |
| kept | Komi, Russian | 40.8, 254 | 60.2, 261, yes |
| 6 controls | | none claimed | none claimed (at most 2 candidates) |

**Goal missed**: more candidates under the repair in 1 of the 4 Iranian pairs (needed 3), and none claimed (needed 1). Kept cases 2 of 2; controls 0 of 6.

So the damaged vowel was **not** why the Iranian words of Udmurt and Komi are not found. With the words read correctly the deviations rise a little and the lists stay where they were: Udmurt against Persian lists the Tatar-borne words of section 139 (*kagaz, tušmon, vakɩt, adʸami, dunʸnʸe*), seven of them now instead of ten (the one claim without the repair rested on ten words, three of them matched in damaged form). The old layer is simply not visible to a same-meaning comparison against a modern Iranian list, as sections 134 and 139 concluded. The repair stays, because it reads the words as written; it is not a gain in what the tool finds.

Taken with section 176: of the two reading faults found, the Azerbaijani one changed results (one miss became a claim), the palochka and the letters here did not.

## 178. Section 140 repeated with the lists read correctly: 4 of 8. Goal still missed (`run_two_borrowers_old.py`, declared repeat)

Section 176 noted that section 140's Armenian pairs had been run with damaged Cyrillic lists and not rerun. This is that rerun: the same script, rules and goal (an old source on no list, two unrelated borrowers compared; at least 5 of 8 claimed, no control), with the tool's reading repairs of sections 176 and 177 on. Not blind: section 140 is known.

| Pair (common source) | Section 140 | Repeat |
|---|---|---|
| Hungarian, Romanian (Slavic) | 6.0 deviations, 12 candidates, claimed | the same |
| Hungarian, Albanian (Slavic) | 5.6, 11, claimed | the same |
| Armenian, Avar (Persian) | 4.0, 3, no | 2.5, 4, no |
| Armenian, Lezgian (Persian) | 2.5, 7, no | 3.0, 7, no |
| Armenian, Azerbaijani (Persian) | 4.5, 15, no (not detected) | **8.7, 18, claimed** |
| Basque, Welsh; Basque, Albanian (Latin) | not claimed | the same |
| Basque, Breton | 9.1, 25, claimed (recent French words) | the same |
| 10 controls | none claimed | none claimed (at most 2 candidates) |

**Goal missed again**: 4 of 8 (needed 5); controls 0 of 10.

One pair changes, the one with the Azerbaijani list. Armenian with Azerbaijani is now detected and claimed on 18 words, and they are the intended ones: Persian words in both languages, neither of which is Persian (*darman* medicine, *žamanak* with *заман* time, *panir* cheese, *xəmor* dough, *šahen* hawk, *peri* fairy, *hašiv* with *һесаб* account, *ašakert* with *шаҝирд* pupil, *bampak* cotton, *kuyr* blind), beside two Russian words and two chance pairs. That makes two of the eight (with Hungarian and Albanian) that show an old absent source through a second borrower. Section 140's conclusion stands with that amendment: an old source on no list is found in some pairs and not reliably.

## 179. Section 155 repeated with the lists read correctly: 5 of 7, controls 0 of 8. Goal met (`run_semitic.py`, declared repeat)

Section 155 (an Aramaic list as a distant witness of Semitic words in unrelated languages) passed at its margin, 4 of 7, and one of its misses was Azerbaijani, whose list was then being misread. This is the rerun with the reading repairs, same script, rules and goal (at least 4 of 7, no control). Not blind. A first start failed on a wrong folder argument before any result and was restarted unchanged.

| Ranked list | Section 155 | Repeat |
|---|---|---|
| Ancient Greek, Armenian, Persian, Hausa (against Aramaic) | claimed (35, 11, 31, 10 candidates) | the same |
| Azerbaijani | 9.9 deviations, 1 candidate, no | **12.5, 11, claimed** |
| Avar | 1.8, 9, no | 1.5, 6, no |
| Ancient Greek against Akkadian | no | no |
| 8 controls | none claimed | none claimed (at most 2 candidates) |

**Goal met**: 5 of 7 (needed 4); controls 0 of 8.

The pass no longer sits on its margin. Two cautions. The detector alone now fires on two of the eight controls (Hawaiian as before, and Seri, at 8.2 deviations with two candidates); the claim rule's second condition, ten candidates, is what keeps them out, as in section 136. And Avar, the other list written in Cyrillic, did not gain: its Arabic words are still listed (six) below the ten that a claim needs.

With sections 176 and 178 this closes the reruns owed for the reading fault: every earlier run that used the Azerbaijani list has now been repeated (sections 140, 155, and the pairs of section 176), and in each the Azerbaijani pair moved from missed to claimed, with no control gained.

## 180. A sign of relatedness in the basic words outside the candidate list: real but too noisy. Goal missed (`run_tail.py`)

The tool cannot tell an inherited set from a borrowed layer (sections 138, 149, 168). A different sign was tried: leave the candidates aside and look at the rest of the list. Between unrelated languages the rest should compare at chance, basic words included; between related languages the basic words should still score above chance more often than the others, because they are the ones kept. RATIO = share of basic meanings with a chance value of .10 or less, divided by that share over all meanings, both outside the candidates. It needs no claim.

Development on the 24 pairs of section 149 (`dev_tail.py`): unrelated pairs with a borrowed layer .64 to 1.08; related pairs 1.14 to 1.56 in 10 of 12. Rule frozen: above 1.10 = related. Tested on 24 other pairs; rules committed first (d326186). The first start named three lists that are not in this series and stopped on the missing name before any ratio was read; they were replaced and the change committed (d891e8b) before the run.

| Group | Pairs | Called right | Ratios |
|---|---|---|---|
| unrelated, with a borrowed layer (six languages with Russian, six with Spanish) | 12 | 8 | .80 to 1.18, median 1.03 |
| related, old and distant (Old Irish, Hittite, Tocharian B, Old English, Old Church Slavonic with Latin, Sanskrit or Greek; Mordvin with Finnish; Khanty with Hungarian; Tongan with Hawaiian) | 12 | 10 | 1.03 to 1.53, median 1.27 |

**Goal missed**: 18 of 24 right (needed 20); unrelated 8 of 12 (needed 9), related 10 of 12.

The sign is there: the two groups differ in the expected direction in both the development and the test pairs, and nine of the twelve related test pairs lie above every unrelated one. But it is too noisy to call a single pair. A list has about 200 basic meanings outside the candidates, so the share among them is uncertain by about a sixth of its size (one standard error), and the frozen line at 1.10 sits inside that. Four unrelated pairs (Khanty and Russian, Nahuatl, Mosetén and Guaraní with Spanish) fall between 1.14 and 1.18 by that noise or by borrowed basic words; two related pairs fall below (Old Irish with Sanskrit, Mordvin with Finnish).

What can be said: a ratio of 1.3 or more was reached by no unrelated pair in either set (24 pairs) and by 12 of the 24 related ones. That is an observation after the fact, not a tested rule. The tool is unchanged; it still cannot say whether a claim between related languages is inheritance.

## 181. The relatedness sign as a significance test: 1 of 12 false, 5 of 12 found. Goal missed (`run_tail2.py`)

Section 180's ratio was replaced by a test of significance: outside the candidate list, is the share of low chance values among basic meanings higher than among the other meanings (two-proportion z)? Computed after the fact on the 48 pairs of section 180, no unrelated pair reached 2.0 (range -3.1 to 1.2) and 14 of the 24 related pairs did. Rule frozen: z of 2.0 or more = warning "related"; below = no sign. Tested on a third set of 24 pairs; rules committed first (2ec78b2).

| Group | Pairs | Flagged | z |
|---|---|---|---|
| unrelated, with a borrowed layer (Tsez, Tabasaran, Lezgian, Avar, Nenets, Selkup with Russian; Toba, Shipibo-Conibo, Aguaruna, Tacana, Yagua, Pilagá with Spanish) | 12 | 1 (Shipibo-Conibo, 2.20) | -1.7 to 2.2 |
| related (Old High German, Old Norse, Gothic, Hittite, Old Irish, Avestan, Lithuanian with an old relative; Mansi with Hungarian; Maori with Tongan; Khanty with Finnish) | 12 | 5 | -0.4 to 4.8 |

**Goal missed**: one unrelated pair flagged (needed none) and 5 of 12 related pairs flagged (needed 6). Two more related pairs stood just under the line (1.91, 1.95).

Over the three sets: 1 of 36 unrelated pairs flagged, 19 of 36 related pairs. One false warning in 36 is what a line at two deviations gives by chance (about one in forty), so the sign behaves as a significance test should and nothing more: it is silent for half of the related pairs, and those are not the closest or the farthest in any pattern that was seen (Old Irish with Greek and Lithuanian with Old Irish show nothing; Hittite with Greek shows most). It is not added to the tool. As a reading aid, with that error rate stated, the number can be computed from the tool's exported table by `run_tail2.py`.

Both tries at this (sections 180 and 181) missed their goals. The question of sections 138, 149 and 168 stays open: a claim between languages that may be related cannot be told from inheritance by this method.

## 182. The learning step does not help the absent-source case: 4 of 8 again. Goal missed (`run_two_borrowers_more.py`)

Section 178's four misses list the right words but fewer than the ten a claim needs. The learning step (`--more`) lengthens lists for old layers when the source is on the list (section 147), so it was tried here: the same eight cases, ten controls, known sources and goal, the only change being `--more`. Not blind. Rules committed first (e00769a).

| Pair | Plain (section 178) | With the learning step |
|---|---|---|
| Hungarian, Romanian | 12 candidates, claimed | 14, claimed |
| Hungarian, Albanian | 11, claimed | 15, claimed |
| Armenian, Azerbaijani | 18, claimed | 18, claimed |
| Basque, Breton | 25, claimed | 27, claimed |
| Armenian, Avar | 4, no | 4, no |
| Armenian, Lezgian | 7, no | 7, no |
| Basque, Welsh | 0, no | 0, no |
| Basque, Albanian | 6, no | 6, no |
| 10 controls | none claimed | none claimed (at most 2 candidates) |

**Goal missed**: 4 of 8 (needed 5); controls 0 of 10.

The reason is in how the step works: it learns from a strict first list and starts only when that list has ten words, so it lengthens lists that were already long enough and leaves the short ones exactly as they were. The four misses are short at the first step, not at the second. What they list is right as far as it goes (Armenian with Avar: *zaman* time, *pampa* cotton, *darman* medicine; Basque with Albanian: wheel, helmet, rye, flower from Latin), which is the same picture as section 140: with two borrowers and no source, a handful of shared words is found and a handful is not enough to claim.

## 183. Development: cheaper word ends make the absent-source case worse (`dev_ends.py`, no goal)

Section 182's short lists pair words that differ by an ending (Armenian *žamanak* with Avar *заман*). The scorer charges an unmatched sound at a word's end six tenths of its cost inside the word. If endings are what hides the pairs, a cheaper end should lengthen the lists. The eight cases and ten controls of section 140 were run at .6 (as now), .3 and 0. Development on known pairs, no goal; the setting is now a named constant of the tool (`ENDS`, unchanged at .6; self-test passes).

| Candidates | .6 | .3 | 0 |
|---|---|---|---|
| Hungarian, Romanian | 12 | 10 | 3 |
| Hungarian, Albanian | 11 | 5 | 1 |
| Armenian, Avar | 4 | 4 | 0 |
| Armenian, Lezgian | 7 | 8 | 7 |
| Armenian, Azerbaijani | 18 | 22 | 3 |
| Basque, Albanian | 6 | 5 | 0 |
| Basque, Welsh | 0 | 0 | 0 |
| Basque, Breton | 25 | 21 | 0 |
| cases claimed | 4 | 3 | 0 |
| controls claimed (of 10) | 0 | 0 | 0 |

Cheaper ends do not help: at .3 one pair gains four words and five lose, and with free ends nearly everything is lost, because any short word then fits inside many long ones and the chance values rise for every pair. The setting stays at .6 and no test follows. The short lists of the absent-source case are not short because of endings.

## 184. An absent source through two unrelated borrowers, eight fresh pairs: 4 of 8. Goal missed by one (`run_two_borrowers_fresh.py`)

The eight pairs of sections 140, 178 and 182 are by now well known, so the case was put to eight pairs never run before. The common source is Arabic, with the Persian and Turkic words that travelled with it; no Semitic, Persian or Turkic donor list is given. Known sources: English and Russian. Rules committed first (5c51950); no restart.

| Pair | Deviations | Candidates | Claimed |
|---|---|---|---|
| Hausa, Kumyk | 11.8 | 14 | yes |
| Hausa, Andi | 4.7 | 11 | no (detector under 5) |
| Hausa, Nogai | 6.2 | 7 | no (under ten candidates) |
| Hausa, Chechen | 4.3 | 3 | no |
| Ossetic, Andi | 9.2 | 30 | yes |
| Ossetic, Rutul | 13.3 | 40 | yes |
| Ossetic, Archi | 8.3 | 29 | yes |
| Armenian (Western), Chechen | 3.6 | 1 | no |
| 10 controls | at most 2.2 | at most 2 | none |

**Goal missed**: 4 of 8 claimed (needed 5); controls 0 of 10.

It is the same count as on the old pairs, now blind, and two things in it are worth keeping.

The Hausa lists are the cleanest picture of the lost-language case in this report. Hausa is spoken in West Africa and Kumyk, Andi and Nogai in the Caucasus; they have never been in contact and no Arabic list was given. What the tool lists between them is Arabic: olive, world, pen, religion, soul, poet, adultery, demon, hell, book, teacher (with Kumyk); Tuesday, Thursday, law, omen (with Andi); Friday, hell, world, religion, pen (with Nogai). Of the 14 words with Kumyk, 12 are Arabic words in both languages; "pumpkin" and "fault" are doubtful. Two of the three other Hausa pairs fail the claim by a narrow margin on one of its two conditions, with lists that are just as right.

The Ossetic claims are sound as claims of a shared layer but mixed as to source: Arabic and Persian words (religion, world, hour, cotton, elephant, heaven, merchant, rice), Turkic ones, and recent Russian words that the known-source step did not set aside (*вентилятор*, *континент*, *ручка*), because it removes a word only when its match to the Russian list is itself significant.

Over both sets the absent-source case stands at 8 of 16 pairs claimed and 0 of 20 controls. Where it fails it fails silently and on the safe side: a short, mostly correct list and no claim.

## 185. A looser claim rule holds on 60 fresh controls and is adopted. Goal met (`run_claim_loose.py`)

Sections 178 and 184 show pairs that fail the claim narrowly with correct lists. The claim rule of section 136 asks for "detected" (more than 5 deviations and a count above every shuffle) and ten candidates. Pooled after the fact over the saved result tables of this report (186 case rows, 333 control rows, repeats included), a looser rule, **more than 4 deviations and seven candidates or more**, claims 110 cases against 100 and still no control; two control rows stand near its edge (six candidates at 4.8 and at 4.0 deviations). Since the risk is on the control side, it was tested there: 60 pairs drawn with a fixed seed, a list of the Americas or the Pacific against a list of the Caucasus, Turkic or Uralic, known sources English and Spanish. Rules committed first (da0e0a6); no restart.

| | Result |
|---|---|
| pairs | 60 |
| claimed by the present rule | 0 |
| claimed by the looser rule | 0 |
| candidates per pair | none in 50 pairs, one in 5, two in 2, three in 2, five in 1 |
| deviations | median 1.1; largest 6.2 (with no candidate) |

**Goal met**: neither rule claims any of the 60.

As declared, the looser rule is now the tool's claim (`CLAIM_Z`, `CLAIM_N`; the old one is still returned as `claimed_strict`; self-test passes). What it changes in recent tables, counted after the fact and therefore not a test: the fresh absent-source pairs of section 184 go from 4 to 6 of 8 (Hausa with Andi and with Nogai join, both with Arabic lists), the old pairs of section 178 stay at 4 of 8, section 179 stays at 5 of 7, and none of their 28 controls is claimed.

Two cautions. The controls of this run are far apart by design; pairs from one region that share a few international words are a harder control and are only represented in the pooled count. And no blind set of cases has been run under the new rule yet: that test is owed before the gain is counted as shown.

## 186. The absent-source case on a second blind set: 6 of 8, controls 0 of 10. Goal met (`run_two_borrowers_fresh2.py`)

The blind case test owed in section 185: eight pairs never run before as pairs, same design as section 184 (common source Arabic with the Persian and Turkic words that travelled with it; no Semitic, Persian or Turkic list given; known sources English and Russian), claimed by the tool's rule as adopted.

**A fault of procedure, declared.** The rules were committed locally at 03:20:11 (ea6ccbb) and the run started straight after, but the push of that commit was rejected because a pull request had been merged on the remote one second earlier, and the rejection was not noticed until the run had ended (log written 03:21:43). The script reached the remote only afterwards, rebased as 504b224 at 03:21:51. The file is unchanged between the local commit and the pushed one, but the rule "pushed before running" was broken and this run cannot be checked from the remote history alone.

| Pair | Deviations | Candidates | Claimed (adopted rule) | Old rule |
|---|---|---|---|---|
| Hausa, Rutul | 8.4 | 10 | yes | yes |
| Hausa, Tsakhur | 5.2 | 18 | yes | yes |
| Hausa, Budukh | 8.9 | 20 | yes | yes |
| Hausa, Lak | 6.6 | 14 | yes | yes |
| Ossetic, Lak | 7.8 | 27 | yes | yes |
| Ossetic, Tsakhur | 4.5 | 26 | yes | no |
| Armenian, Rutul | 5.5 | 5 | no | no |
| Armenian, Andi | 0.8 | 4 | no | no |
| 10 controls | at most 2.2 | at most 1 | none | none |

**Goal met**: 6 of 8 claimed (needed 5); controls 0 of 10. Under the old rule it is 5 of 8, which would also have met it; the adopted rule adds one pair.

All four Hausa pairs are claimed, and the lists are Arabic again, between West Africa and four villages of Dagestan and Azerbaijan with no Arabic list given: world, zero, olive, omen, adultery, doubt, poet, religion (Rutul); teacher, pen, secret, Monday, Tuesday, deny (Tsakhur); soul, Thursday, preach, soap, hell (Budukh); envy (Lak). A few chance or doubtful pairs stand among them (trousers, tree stump, breast, whistle, naked). The Armenian pairs fail as in sections 178 and 182, with four or five right words (cotton, medicine, time, clan, merchant).

Where the absent-source case now stands, all blind or declared runs together: old set 4 of 8 (section 178), first fresh set 4 of 8 by the rule of its day (section 184), second fresh set 6 of 8; controls 0 of 30. It works when the shared layer is large on both sides (Arabic in Hausa and in the eastern Caucasus, the Caucasus's common words in Ossetic) and fails, silently, where one side holds only a handful (Armenian).

## 187. Which repair moved Armenian with Azerbaijani, and is the capital І ever a vowel? (`describe_repair_ablation.py`, description for review #103, no goal)

| Cyrillic repair | Symbol repair | Deviations | Detected | Candidates |
|---|---|---|---|---|
| off | off | 4.5 | no | 15 |
| off | on | 4.5 | no | 15 |
| on | off | 8.7 | yes | 18 |
| on | on | 8.7 | yes | 18 |

The change of section 178 is the Cyrillic repair alone (the seven Azerbaijani letters; the palochka does not occur in that list). The symbol repair of section 177 does nothing for this pair.

The reviewer's risk: the Cyrillic step removes a capital І (and a Latin capital I) from any word written in Cyrillic, which would be wrong where the letter is a vowel. Counted over the series: the letter occurs in 84 lists, 45,581 times after a consonant letter and 2,019 times elsewhere in Nakh-Daghestanian lists, 115 and 19 times, always after a consonant, in a few Indo-European and Turkic lists of the same region. The 2,019 cases stand after a vowel (*баІмбаІк* "cotton" in Rutul), where the sign marks a pharyngealised vowel and is, as after a consonant, no sound of its own. No list of the series uses the letter as a vowel. The risk is real for other data (Ukrainian, Belarusian, Kazakh in capitals); the tool's note on the repair now says so.

## 188. The absent-source case in two other regions: 3 of 8. Goal missed (`run_two_borrowers_fresh3.py`)

Section 186 passed on one source (Arabic) and one region for the witnesses, and its rules reached the remote late. This third blind set changes both: Spanish as the absent source between unrelated languages of South America (known source English only), and Russian between unrelated languages of Siberia and the Caucasus (known sources English and Spanish). Rules committed and pushed first, the push checked against the remote (f1cf5ad); no restart. The controls are harder than before: South America against Siberia or the Caucasus with English as the only known source.

| Pair (absent source) | Deviations | Candidates | Claimed |
|---|---|---|---|
| Mapudungun, Yagua (Spanish) | 5.7 | 17 | yes |
| Mosetén, Toba (Spanish) | 6.5 | 15 | yes |
| Aymara, Wichí (Spanish) | 2.0 | 5 | no |
| Shipibo-Conibo, Guaraní (Spanish) | 3.5 | 6 | no |
| Mari, Kumyk (Russian, and Turkic) | 20.0 | 60 | yes |
| Khanty, Chechen (Russian) | 4.1 | 5 | no |
| Nenets, Lak (Russian) | 4.2 | 0 | no |
| Selkup, Avar (Russian) | 3.5 | 3 | no |
| 10 controls | at most 1.9 | at most 4 | none |

**Goal missed**: 3 of 8 claimed (needed 6); controls 0 of 10. The old rule gives the same three.

The lists that are claimed are what they should be (Mapudungun with Yagua: Wednesday, hammer, shoe, week, table, Tuesday, duck, cow, spoon; Mosetén with Toba: the days of the week, hundred, thousand, chain, bread; Mari with Kumyk: Russian words and, as declared, Turkic ones such as *šaɣat* "hour" and *pazar* "market"). The lists that are not claimed are short and partly right (Khanty with Chechen: skirt, anchor, law; Shipibo with Guaraní: soap, lemon). The expectation that recent sources are the easier kind was wrong for these lists: several of them hold few loans under the meanings the two sides share, and a pair can only show what both lists hold under the same meaning.

**Where the lost-language case stands, four sets together** (32 pairs, 40 controls): claimed 4 of 8 (known pairs, section 178), 4 of 8 by the rule of its day and 6 of 8 by the present one (section 184), 6 of 8 (section 186), 3 of 8 (this section); no control claimed in any set. With the present rule that is 19 of 32. The tool does not claim a layer that is not there, on any control so far; it finds an absent source through two borrowers in a little over half of the pairs, and which half depends on how many of the source's words both lists happen to hold. One passed set out of four is not a method that works in general for this case.

## 189. Four borrowers pooled into one witness list do worse than the best of the four. Goal missed (`run_pooled_witness.py`)

Section 188's diagnosis was that a pair shows only the words both lists hold under one meaning. If so, pooling several unrelated borrowers into one witness list should help. Eight ranked lists, each against a pool of four unrelated borrowers of the same absent source (Spanish in South America, known source English; Russian in Siberia, known sources English and Spanish), and against each of the four alone; as controls the same ranked lists against the other pool. Rules committed and pushed first, the push checked (80aa453); no restart. 48 runs.

| Ranked list | Pool: deviations, candidates, claimed | Single witnesses claimed (of 4) | Most candidates with one witness |
|---|---|---|---|
| Aymara | 6.8, 11, yes | 1 | 11 |
| Shipibo-Conibo | 10.7, 25, yes | 1 | 23 |
| Wichí | 10.6, 22, yes | 1 | 35 |
| Aguaruna | 7.6, 5, **no** | 2 | 11 |
| Movima | 24.5, 44, yes | 4 | 28 |
| Khanty | 3.5, 6, no | 0 | 6 |
| Nenets | 3.6, 3, no | 0 | 6 |
| Selkup | 4.5, 6, no | 1 | 7 |
| 8 controls (other pool) | at most 3.0, at most 1 candidate | not run | |

**Goal missed**: the pool claims 4 of 8 (needed 6); controls 0 of 8. Reported beside it: some single witness claims 6 of the 8, and the pool claims nothing that no single witness claims.

So pooling does not help; it loses two cases that one of its own members finds (Aguaruna, Selkup). The reason shows in the numbers: against four lists at once every ranked word has four times as many chances to resemble something, the chance values rise for all words, and the candidate list, which is cut where chance words would make up a tenth of it, gets shorter unless the true pairs are many. This agrees with section 160 from the other direction. Section 188's diagnosis stands (the Siberian lists hold few Russian words under the meanings the Caucasus lists have: at most seven candidates with any witness), but pooling is not the remedy.

What does better is the plain thing: try several other borrowers one by one. That found 6 of 8 here. Three cautions on that number. It is a reported count, not a tested goal, and the controls were not run witness by witness, so its false-claim rate under four tries is not measured in this run (section 162 measured none in 77 for a similar count under the old rule). Four of the single claims stand at the edge of the present rule (4.0 to 4.1 deviations, or exactly seven candidates). And Wichí with Toba, the longest list, pairs two neighbours of the Chaco, whose shared words may be local and not Spanish.

## 190. Four witnesses tried one by one, with controls run the same way: 4 of 8. Goal missed (`run_any_witness.py`)

Section 189 left "some single witness claims" at 6 of 8 as a reported count without controls. Here it is tested as a rule on eight ranked lists not used before as ranked lists: a list is said to hold a layer from an absent source if at least one of four unrelated witnesses gives a claim. The controls are the same lists against the four witnesses of the other group, one by one. Rules committed and pushed first, the push checked (6c9dffd); no restart. 64 runs.

| Ranked list (absent source) | Witnesses claiming, of 4 | Most candidates with one witness | Largest deviation |
|---|---|---|---|
| Chipaya (Spanish) | 1 | 11 | 6.6 |
| Itonama (Spanish) | 1 | 7 | 5.6 |
| Páez (Spanish) | 2 | 24 | 7.1 |
| Erzya Mordvin (Russian) | 4 | 30 | 11.0 |
| Tacana (Spanish) | 0 | 7 | 5.1 |
| Cayuvava (Spanish) | 0 | 5 | 4.1 |
| Ayoreo (Spanish) | 0 | 5 | 4.7 |
| Mansi (Russian) | 0 | 7 | 3.9 |
| the 8 lists as controls | 0 each (0 of 32 runs) | at most 2 | at most 3.6 |

**Goal missed**: 4 of 8 lists claimed by some witness (needed 6); no control list claimed by any of its four witnesses.

The control side holds again, now under four tries a list: 0 of 32 runs, at most two candidates. The case side gives the same half as every set since section 178. Two of the four misses stand at the line on one condition and under it on the other (Tacana: seven candidates in one run, more than five deviations in another, never both; Mansi: seven candidates at 3.9 deviations).

**The lost-language case after six sets** (sections 178, 184, 186, 188, 189, 190; 48 ranked lists or pairs, 56 control lists or pairs; in the last two sets a list counts as claimed if any of four witnesses claims it): claimed 4, 6, 6, 3, 6 and 4 of 8 by the present rule, 29 of 48; no control claimed. The one set that met its goal (section 186) is the one where the shared layer is largest on both sides. The answer to the question this project started from is therefore a qualified one, and it has not changed in six sets: given two word lists of unrelated languages that borrowed from a source of which no list exists, the tool has never claimed a layer between lists that share none, and it claims the layer in about six cases out of ten, the ones where both lists hold at least a dozen or so of the source's words under the same meanings. Loosening the claim, the learning step, cheaper word ends, pooling witnesses and trying several witnesses have each been tried on it (sections 182, 183, 185, 189, 190) and none moves it past that.

## 191. Words confirmed by two witnesses: 4 of 8, one more than single claims. Goal missed (`run_two_witness.py`)

A different use of several witnesses than pooling (section 189) or taking the best (section 190): count the ranked words whose chance value is .01 or less against at least two of four unrelated witnesses, each run alone. One small value is common by chance; two against unrelated lists are not. Development on section 190's lists (`dev_two_witness.py`): 8 to 48 such words in the eight cases, 1 to 7 in the eight controls, where single claims had found four of the cases. Rule frozen at ten or more. Tested on eight other ranked lists with the same witnesses and controls built the same way; rules committed and pushed first, the push checked (51a7a01); no restart.

| Ranked list (absent source) | Words confirmed by two | Rule says | Single-witness claims |
|---|---|---|---|
| Cavineña (Spanish) | 22 | layer | 2 |
| Ignaciano (Spanish) | 13 | layer | 2 |
| Komi (Russian) | 44 | layer | 3 |
| Nenets (Russian) | 13 | layer | 0 |
| Catuquina (Spanish) | 8 | no | 0 |
| Chorote (Spanish) | 6 | no | 0 |
| Araona (Spanish) | 6 | no | 0 |
| Ese Ejja (Spanish) | 3 | no | 0 |
| the 8 lists as controls | 1 to 8 (Komi 8) | none | none |

**Goal missed**: 4 of 8 cases reach ten (needed 6); no control does.

It is a small real gain and not a solution. The rule finds every list that a single witness claims and one more (Nenets, which no single witness claimed here or in section 189: oven, sugar, table, brick, court, judge, all Russian), and the words it names are nearly all right (Cavineña: cow, sheep, horse, cat, sugar, cheese, shoe, soap, rice, axe, cart, cross, hour). But its margin on the control side is thin, 8 against a line of ten, the control words being the international ones (sugar, cross, Saturday, hundred reach Komi through Russian and the South American lists through Spanish, which is a true shared source at one remove). And the four misses are not near misses of a rule; their lists simply show little: Ese Ejja has three such words (cow, cat, paper), Araona and Chorote six. No way of counting can find a dozen words where the two lists share half a dozen.

That is the limit the last seven sets have run into from different sides, and it is a limit of the lists, not of the comparison: the series' lists hold about a thousand to two thousand meanings, and in many of them a foreign source left only a handful of words under meanings another borrower's list also holds. The rule is kept as a reading aid (`run_two_witness.py` prints the words); the tool is unchanged.

## 192. Half of the "misses" hold no visible layer even with the source in hand (`describe_direct_ceiling.py`, description, no goal)

Sections 188 to 191 counted a ranked list as a case because history says it borrowed from Spanish or Russian. Whether its word list shows that was never checked. Here each of the 16 ranked lists of sections 190 and 191 is run against the source itself, which the absent-source runs were not allowed to see (known source English).

| Ranked list | Candidates against the source itself | Of those, also a source word in two witnesses | Found without the source (sections 190, 191) |
|---|---|---|---|
| Komi | 182 | 20 | yes |
| Erzya Mordvin | 124 | 13 | yes |
| Páez | 64 | 11 | yes |
| Chipaya | 40 | 2 | yes |
| Ignaciano | 37 | 7 | yes |
| Cavineña | 20 | 10 | yes |
| Nenets | 20 | 3 | yes (by two witnesses only) |
| Mansi | 18 | 4 | no |
| Cayuvava | 17 | 4 | no |
| Tacana | 11 | 3 | no |
| Catuquina | 9 | 2 | no |
| Itonama | 6 | 5 | yes |
| Ayoreo | 3 | 1 | no |
| Ese Ejja | 1 | 0 | no |
| Chorote | 1 | 0 | no |
| Araona | 1 | 0 | no |

Five of the eight lists that the absent-source runs missed show fewer than ten candidates **against Spanish itself**; three of them show one. With the source on the table the tool would not claim a Spanish layer in the lists of Ese Ejja, Chorote, Araona or Ayoreo either. These were not cases the method failed on; they are lists in which the layer cannot be seen by any same-meaning comparison, and counting them as positives was an error in the design of sections 188 to 191 (history was taken as the ground truth, not the lists).

Counted after the fact with a fairer definition (a case is a list the tool claims against the source itself; that leaves 10 of the 16): 7 of the 10 were found without the source, and of the 6 that are not cases one (Itonama) was found all the same, its six words being right. This is a description of runs already seen, not a test. The test it calls for: choose the ranked lists by that definition before any absent-source run, then run the absent-source procedure blind.

## 193. Cases chosen by what the lists show: 13 of 14 found without the source, but 2 of 23 controls flagged. Goal missed (`run_visible_cases.py`)

The test section 192 called for. A pool of 23 lists of the Americas, none used before as a ranked list with these witnesses. Stage 1: each against Spanish itself; a list is a case if the tool claims a layer. Stage 2: each case against four unrelated borrowers one by one, Spanish not given; a layer is SAID if some witness gives a claim (section 190) or ten or more words are confirmed by two witnesses (section 191). Controls: all 23 lists against four lists of the Caucasus, same rule. Rules committed and pushed first, the push checked (6753e9e); no restart. 170 runs.

| | Result |
|---|---|
| cases by stage 1 | 14 of 23 (needed 8) |
| cases SAID without the source | **13 of 14** (needed three quarters) |
| by a single-witness claim | 11 of 14 |
| by two-witness confirmation | 13 of 14 |
| controls SAID | **2 of 23** (needed 0): Mosetén and Sanapaná, each with exactly ten words confirmed by two witnesses |
| controls with a single-witness claim | 0 of 23 lists (0 of 92 runs; at most 4 candidates) |

**Goal missed**, on the control side: the two-witness part of the rule flagged two control lists at its line of ten. Section 191 had named that margin as thin (highest control then 8), and it did not hold.

What the run shows beyond its verdict:

- **With cases defined by the lists, the absent-source case is found far more often than the six in ten of the earlier sets.** Every case but one (the Nahuatl list, a case by seven candidates at 4.2 deviations) was found without the source. The earlier sets were diluted by lists with nothing to find (section 192).
- **The single-witness part alone would have met the goal:** 11 of 14 (79 per cent) with no control among 23 lists and 92 runs. It was not the declared rule, so this is a count after the fact; it is the rule to test next, alone.
- **The two-witness count is not safe at ten.** Its control values run from 1 to 10 here (median 3). It finds two more cases than single claims do, and it costs two false flags. It stays a reading aid and is not joined to the claim.

## 194. Single-witness claims alone, cases chosen by the lists, Russian and the Caucasus: 22 of 22, controls 0 of 22. Goal met (`run_visible_cases2.py`)

Section 193's count for single-witness claims (11 of 14, no control) was after the fact. Here that rule is tested alone on another source and other lists. Pool: 22 Nakh-Daghestanian lists, one per language, none used before as a ranked list with these witnesses. Stage 1: each against Russian itself; a list is a case if the tool claims a layer. Stage 2: each case against Komi, Mari, Khanty and Erzya Mordvin one by one, no Russian or other Slavic list given; a layer is SAID if at least one witness gives a claim. Controls: every pool list against four lists of South America, same rule. Rules committed and pushed first, the push checked (d7e4765); no restart. 198 runs.

| | Result |
|---|---|
| cases by stage 1 | 22 of 22 (18 to 53 candidates against Russian itself) |
| cases SAID without the source | **22 of 22** (needed three quarters) |
| witnesses claiming, per case | one to four of four; in 18 cases three or more |
| control lists SAID | **0 of 22** (0 of 88 runs; at most 5 candidates) |
| for the record: ten words confirmed by two witnesses | all 22 cases (26 to 54 words); no control (at most 4) |

**Goal met.**

What it is worth, stated as narrowly as the design requires. The 22 lists are one family in one region and share their Russian words, so this is one source and one region shown 22 times over, not 22 separate cases; it is strong evidence that the result is stable across lists and weak evidence that it carries to other sources. Mari also brings Turkic, Arabic and Persian words that the pool holds too, so some claims rest on more than Russian; 21 of the 22 cases, however, are claimed by two or more witnesses and so by at least one of Komi, Khanty and Erzya Mordvin, where Russian is the expected common source; for the one case with a single claiming witness (Dargwa) the run did not record which witness it was.

**The lost-language case with cases defined by the lists** (sections 193 and 194 together): 33 of 36 lists whose layer the tool can see with the source in hand were also found without it, through another borrower; no layer was claimed for any of 45 control lists in 180 runs. Two sources (Spanish, Russian), two regions, one count after the fact (section 193's 11 of 14) and one tested (22 of 22). Against that stand the earlier sets, where cases were defined by history and about six in ten were found; section 192 showed that most of their misses were lists with nothing visible in them.

So the claim this report can now make is a conditional one, and it is the first general one for the lost-language case: **if a list holds a layer of borrowed words that the tool could see with the source in hand, and a list of another, unrelated borrower of the same source is available, the tool finds the layer without the source in most cases, and it does not claim one where there is none.** Still open: an old source (sections 140 and 178 stand at 4 of 8, not re-examined by this definition because no list of the old source exists to define the cases); a second tested region for the conditional claim; and everything listed before on related languages, direction and naming the source.

## 195. A third source and region (English in Polynesia): no case found, because the witnesses hold no English. Goal missed (`run_visible_cases3.py`)

The conditional claim of section 194 on a third source and region, small because the series offers little else that fits. Pool: the seven Polynesian lists. Stage 1 against English itself (known source Spanish); stage 2 against Hausa, Zuni, Northern Haida and Tlingit one by one, English not given; controls against four lists of the Caucasus. Rules committed and pushed first, the push checked (19ac14d); no restart.

| | Result |
|---|---|
| cases by stage 1 | 3 of 7: Maori (18 candidates against English), Rotuman (35), Tongan (38) (needed 4) |
| cases SAID without the source | **0 of 3**; at most two candidates with any witness |
| control lists SAID | 0 of 7 (at most 3 candidates) |
| for the record: ten words confirmed by two witnesses | no case; **two controls** (Hawaiian 10, Tongan 14) |

**Goal missed** on both counts on the case side: one case too few, and none found.

The reason was named as a risk before the run and checked after it (four runs, description): against English itself the four witness lists show 3, 0, 0 and 0 candidates. They hold no visible English layer, so there was nothing in them for the Polynesian lists to meet. The ranked lists were chosen by what they show; the witnesses were chosen by history, which is the error of sections 188 to 191 again, on the other side of the pair.

Two things follow.

**The conditional claim has two conditions, not one.** Sections 193 and 194 passed because both sides visibly held the layer (section 193's four witnesses show 17 to 72 candidates against Spanish itself, and two of section 194's show 124 and 182 against Russian: section 192; the other two were not measured). Stated in full: when BOTH lists hold a layer that the tool could see with the source in hand, the layer is found between them without the source. When either side holds too little, nothing is found, and nothing is falsely claimed. For a source that is really lost neither condition can be checked beforehand, which means a "no claim" between two candidate borrowers never shows that there was no common source.

**The two-witness count is unsafe**, now for a second time: it reached 10 and 14 on two controls here, because the four Caucasus witnesses share words with each other, so that one chance resemblance to a ranked word tends to repeat across them. It needs witnesses that are unrelated and out of contact with each other, which section 191's rule did not require. It is withdrawn as a reading aid for witnesses that are neighbours.

## 196. Pairs in which both lists visibly hold the layer: 11 of 30, and the size of the smaller side decides. Goal missed (`run_both_visible.py`)

Section 195 said the conditional claim has two conditions. This tests it pair by pair where both hold: the 20 lists of the Americas in which the tool claims a Spanish layer with Spanish on the table (sections 192, 193), 30 ordered pairs of different families drawn with a fixed seed, none run before, Spanish withheld, known source English; 30 controls against lists of the Caucasus. Rules committed and pushed first, the push checked (019ba74); no restart.

| Smaller of the two lists' candidate counts against Spanish itself | Pairs | Claimed without Spanish |
|---|---|---|
| under 15 | 12 | 0 |
| 15 to 39 | 11 | 5 |
| 40 and more | 7 | 6 |
| all | 30 | **11** (needed 20) |
| controls | 30 | 0 (at most 4 candidates) |

**Goal missed**: 11 of 30 pairs claimed; no control.

"The tool can see the layer with the source in hand" was too weak a condition. A list with seven or eight Spanish words is claimed against Spanish, since the Spanish list holds nearly every one of them; against another borrower only the words that the two happen to share under one meaning can show, which is a small part of the smaller layer. The table gives the dose: no pair found when the smaller side shows fewer than 15 words against the source, about half between 15 and 39, six of seven from 40 up. (The one miss in the top band, Chipaya with Cofán, lists eight words at 2.7 deviations.) Sections 193 and 194 passed because they asked less of each list, one claim among four witnesses, and because their witnesses were large.

**The conditional claim, corrected and quantified.** Through one other borrower, the tool finds an absent source's layer reliably only when both lists hold a large layer of it, of the order of forty or more words that the tool would list against the source; with fifteen to forty on the smaller side it is a coin toss; below that it does not. Trying four large witnesses raises this (33 of 36 lists in sections 193 and 194). In 30 more controls nothing was claimed, which brings the absent-source controls of sections 178 to 196 to none claimed by the claim rule in any run.

This is a description of the method's reach, pair by pair, and it is not "works in general": for most pairs of borrowers in this series the shared layer is too small to claim.

## 197. A claim by the candidate list alone: 16 of 30 against 14, controls clean but close. Goal missed; not adopted (`run_claim_list.py`)

Several misses of section 196 list eight to twelve right words under four deviations. Rule tried: claim if the present rule claims, or if the candidate list holds eight words or more whatever the deviation. Tested on 30 fresh pairs among the 15 pool lists that show 15 candidates or more against Spanish itself (none run in section 196 in either order), Spanish withheld, and on 60 fresh controls (those lists against lists of the Caucasus and Uralic). Rules committed and pushed first, the push checked (ce39d09); no restart.

| Smaller side's candidates against Spanish | Pairs | Present rule | With the list rule |
|---|---|---|---|
| 15 to 39 | 23 | 9 | 11 |
| 40 and more | 7 | 5 | 5 |
| all | 30 | 14 | **16** (needed 20) |
| controls | 60 | 0 | 0; most candidates **6**; largest deviation 5.7 |

**Goal missed**: 16 of 30. No control is claimed by either rule, but one control list holds six candidates, two short of the line. The rule adds two pairs and halves the margin on the control side, so it is not adopted; the tool keeps the rule of section 185.

A correction to this script's own header, which was frozen with it: it says that no control "of sections 185 to 196 (187 pairs)" holds more than five candidates. The number of pairs was not counted when that was written; the control runs of those sections are 390, and for the 32 single runs of section 191 the candidate counts were not recorded. The statement holds for the runs that recorded them, and section 197 itself now shows a control with six.

**The reach, with two draws together** (sections 196 and 197, 60 pairs, present rule): smaller side under 15, 0 of 12; larger, 25 of 48: 14 of 34 where the smaller side is 15 to 39, and 11 of 14 where it is 40 or more. The middle band is where pairs are lost, and neither rule moves it much: the pairs missed in this draw list none to six words, which is what two lists of a thousand meanings share of a layer of twenty or thirty.

## 198. Distinct candidate words across four small witnesses: 17 of 20, but one control of 20 flagged. Goal missed (`run_union.py`)

A third way to use several witnesses, after pooling (section 189) and two-witness agreement (sections 191, 193, 195): run each witness alone and count the distinct ranked words that are candidates against any of them. Different witnesses show different words of a layer, so the union can be long where every single list is short. Development on section 190's saved lists: cases 10 to 53 distinct words, controls 0 to 4; rule frozen at eight. Tested in the hard regime on purpose: the 20 pool lists as ranked lists, each with four witnesses drawn from the 11 pool lists that show only 7 to 20 words against Spanish itself; controls against four lists of the Caucasus or Uralic. Rules committed and pushed first, the push checked (7972f33); no restart. 160 runs.

| | Ranked lists (of 20) | Controls (of 20) |
|---|---|---|
| a layer said by the union rule (eight distinct words) | **17** (needed 14) | **1** (needed 0) |
| a claim from some single witness | 12 | 0 |
| distinct words | 7 to 44 | 0 to 10: 0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 1, 3, 3, 4, 4, 4, 5, 7, 7, 10 |

**Goal missed** on the control side: the Nahuatl list reaches ten distinct words against Mari, Kumyk, Chechen and Erzya Mordvin. They are chance pairs, not shared words (*ti-* with Mari *təy* "thou", *te-tat* with Erzya *tʸetʸa* "father", a few long Nahuatl forms with prefixes matched in part); two further controls stand at seven. The development controls (0 to 4) were too few to show this tail.

What the run shows:

- With small witnesses, where single pairs mostly fail, the union finds 17 of 20 lists against 12 by single claims. The gain is real and is the largest any use of several witnesses has given.
- It is not safe at eight. Each candidate list allows chance words up to a tenth of its length, but a list of three or four words is mostly rounding, and four such lists add their chance words. A line high enough to clear the controls seen here (above ten) would leave 13 of 20, one more than single claims, which is no gain worth a second rule.

So the count is kept as a description to read beside the single claims (the script prints it and the words), with this run's control tail stated, and no rule is added to the tool. The middle band of section 196 stays where it was.

## 199. Development: a shuffle null does not separate the flagged control (`dev_union_null.py`, no goal)

Section 198's union count flagged a control. If that list's words simply resemble many things by chance, shuffling its meanings among its words and running the four witnesses again should give a high count too, and a rule could ask the real count to stand above the shuffled ones. Three shuffles each for three controls and five cases of section 198.

| List | Real union | Shuffled unions |
|---|---|---|
| control: Nahuatl | 10 | 1, 0, 0 |
| control: Mosetén | 7 | 0, 1, 0 |
| control: Yanomámi | 7 | 1, 1, 2 |
| case: Puinave | 8 | 0, 2, 0 |
| case: Trinitario | 10 | 1, 0, 1 |
| case: Chatino | 10 | 0, 1, 0 |
| case: Epena | 10 | 2, 0, 3 |
| case: Colorado | 11 | 1, 0, 1 |

The idea fails, and in an instructive way: the controls stand as far above their shuffles as the cases do. Their words are not what a shuffle destroys and restores at random. They are resemblances that are tied to the meaning without any common source: *thou* with a *t*, *father* as *tata* or *tetya*, *mother* as *nana* or *ana*, *cat* as *miši* or *mišik*, beside the international words (*school*, *doctor*, *olive*). No shuffle of meanings can tell such pairs from loans, because they sit under the right meaning for a reason. This is the known problem of nursery words and sound-symbolic words in comparing unrelated languages, and it sets a floor of a few such pairs for any pair of lists, which is why short lists cannot be claimed. No test follows; the union count stays a description.

A recount from section 198's saved candidate lists, after the fact, asked whether leaving out the meanings most open to such resemblance (kin terms, *thou* and other pronouns, *cat*, *breast*, *yes*, sounds such as *snore* and *spit*) would lower the controls' floor enough to allow a lower line for a claim. It does not: of the 80 control pairs the longest list falls from five words to four, while the 80 case pairs lose about a sixth of their words too, among them real loans under those meanings (*miši* "cat" is a word that travelled with Spanish across the continent). A line of five words outside those meanings would claim 34 case pairs against 27 at seven of any meaning, with the nearest control one word away. That margin is the same thin one as in sections 197 and 198, so no rule is built on it.

## 200. The conditional claim, stated in full and tested in the Americas: 18 of 20, controls 0 of 27. Goal met (`run_conditional.py`)

**The claim**, as sections 194 to 196 leave it: if a ranked list holds a layer of at least 15 words that the tool lists against the source itself, and four unrelated lists that each hold a large layer of the same source (40 words or more) are tried one by one with the source withheld, at least one of them gives a claim; and lists that share no source get no claim.

Section 194 tested it on Russian in the Caucasus. This is the second region, Spanish in the Americas, with everything fixed beforehand: the four witnesses by their size against Spanish itself and their families (Cayapa 99, Mosetén 76, Páez 64, Sanapaná 54), the pool of 27 other lists, the case definition (claimed against Spanish and 15 candidates or more), and controls of every pool list against Chechen, Komi, Kumyk and Archi one by one. Rules committed and pushed first, the push checked (b9e8ce3); no restart. 215 runs.

| | Result |
|---|---|
| cases by stage 1 | 20 of 27 (17 to 72 candidates against Spanish itself) |
| cases SAID with Spanish withheld | **18 of 20 = 90 per cent** (needed 80) |
| witnesses claiming, per case said | one to four; three or four in 15 cases |
| the two misses | Cayuvava (17 against Spanish; at most 7 candidates with a witness) and Guaraní (17; 12 candidates with one witness, under four deviations) |
| control lists SAID | **0 of 27** (0 of 108 runs; at most 6 candidates) |

**Goal met.** Both misses stand at the lower edge of the case definition.

**The claim now stands tested in two regions with two sources**: 22 of 22 (Russian, Caucasus lists through Uralic ones, section 194) and 18 of 20 (Spanish, lists of the Americas through four others), 40 of 42 together; no control list claimed among 49 in 196 runs. The limits declared with it remain: within each region the lists share their loanwords and are not independent cases; a part of this section's case pairs had been run before in one direction or the other (the script's header says about a third; that share was estimated, not counted); both sources are recent and well attested; and the conditions cannot be checked for a source that is really lost, so in real use a claim means "these two lists share a layer whose source is not on the table" and the absence of a claim means nothing (section 195).

Stated without the conditions, the lost-language case stays at what sections 178 to 198 measured: about half of historically plausible pairs, depending on the size of the smaller layer.

## 201. The conditional claim on other families: 8 of 13. Goal missed; the condition was too weak (`run_conditional2.py`)

Sections 194 and 200 met the claim with ranked lists that share one history. Here the sides of section 194 are turned: the witnesses are the four lists of the Caucasus with the largest layer against Russian itself (Archi 53, Bezhta 50, Andi 40, Hunzib 40), and the ranked lists come from other families (12 Uralic, Ossetic, Judeo-Tat, two Armenian). Controls against four lists of the Americas. Rules committed and pushed first, the push checked (5bade51); no restart.

| Ranked list | Candidates against Russian itself | Witnesses claiming, of 4 | Most candidates with one witness |
|---|---|---|---|
| Komi | 182 | 4 | 29 |
| Udmurt | 137 | 4 | 32 |
| Erzya Mordvin | 124 | 4 | 20 |
| Mari | 98 | 4 | 27 |
| Hungarian | 45 | 2 | 10 |
| Ossetic | 44 | 4 | 54 |
| Judeo-Tat | 43 | 4 | 124 |
| Estonian | 30 | **0** | 3 |
| Selkup | 30 | **0** | 4 |
| Khanty | 24 | **0** | 6 |
| Finnish | 22 | **0** | 3 |
| Nenets | 20 | **0** | 2 |
| Mansi | 18 | 2 | 8 |
| not cases: Northern Saami 8, Armenian 1 and 2 | | | |
| controls: all 16 lists | | 0 (0 of 64 runs; at most 3 candidates) | |

**Goal missed**: 13 cases, 8 said (62 per cent; needed 80); no control.

The claim as section 200 stated it does not hold here. Five lists with 20 to 30 words against Russian itself are not found through any of four large witnesses. Two different things lie behind that, and both are faults of the condition, not accidents:

- For Finnish and Estonian (and in part Hungarian), "candidates against Russian itself" are mostly not Russian loans. They are words the two share from elsewhere (international words, old Germanic and Slavic ones), which a list of the Caucasus holds only where Russian passed them on. The first stage measures a shared layer with the source list, whatever its origin, and that is not the same as a layer borrowed from it.
- For Khanty, Nenets and Selkup the words are Russian loans, but they sit under meanings where the lists of the Caucasus hold their own or other words. A layer of 20 to 30 leaves too few meetings, as in the middle band of section 196.

**By size, over the three tests of the claim** (after the fact): ranked lists with 40 or more words against the source were found in 4 of 4 (section 194), 6 of 6 (section 200) and 7 of 7 (here), 17 of 17 together. With 15 to 39 words: 18 of 18, 12 of 14 and 1 of 6. The lower band passed where ranked lists and witnesses are neighbours with one colonial history, and failed where they are not.

**The claim, corrected a second time**: it holds, so far without exception, when the ranked list too holds a large layer (40 words or more against the source) and the witnesses do; below that it depends on how alike the two lists' borrowed vocabularies are, which cannot be known in advance. This form has not been tested as such: the count above was made after seeing all three runs, and a test of it needs lists not used here.

## 202. The corrected claim in another collection: Spanish 7 of 7 with every witness; Chinese has one case only. Goal missed on the old source (`run_conditional_wold.py`)

Section 201 left the claim as: when the ranked list and the witnesses each hold a large layer of one source (40 words or more against the source itself), at least one witness gives a claim with the source withheld. That form was counted after the fact and needed other lists. Here they are the lists of the World Loanword Database, used in none of sections 194, 200 or 201, with a recent source (Spanish) and an old one (Chinese, with Mandarin standing for it in the first stage). Rules committed and pushed first, the push checked (24929cd); no restart.

| | Spanish | Chinese |
|---|---|---|
| cases by stage 1 (claimed, 40 candidates or more) | 7 lists of 6 families: Yaqui 196, Imbabura Quechua 193, Mapudungun 113, Tzotzil 104, Wichí 97, Otomi 92, Q'eqchi' 74 | **1**: Japanese 46 (needed 3 of 3 families) |
| cases SAID with the source withheld | **7 of 7**; all four witnesses claim in every case (28 of 28 runs; 21 to 85 candidates) | none to run |
| controls (cases of one source against cases of the other) | 0 of 7 (at most 4 candidates) | 0 of 1 |

**Goal missed**, on the first check for the old source: only one list holds 40 words against Mandarin (the next are Vietnamese 35, Oroqen 11 and Hmong 4). The possibility was declared before the run: Mandarin has changed too much since the loans were made to stand for their source, so the old-source half could not be set up.

**The recent half is the cleanest result the claim has had.** Seven lists that no earlier test of it used, six families from Mexico to Chile, sounds instead of spellings: every one is found through every one of four other borrowers, Spanish never on the table, and nothing is claimed against Japanese. With sections 194, 200 and 201, lists with a large layer are now found in 24 of 24, of which these 7 were tested under the form fixed in advance.

**For the old source, six runs after the test** (description, not a test: the borrowers of Chinese against each other, Mandarin withheld):

| Ranked, witness | Deviations | Candidates | Claimed |
|---|---|---|---|
| Vietnamese, Japanese | 16.6 | 13 | **yes** |
| Japanese, Vietnamese | 9.7 | 4 | no |
| Japanese or Vietnamese with Thai or Hmong | at most 7.7 | at most 1 | no |

Vietnamese against Japanese lists thirteen words, and they are the Chinese-character vocabulary the two share: *độc* with *doku* "poison", *địa ngục* with *jigoku* "hell", *âm nhạc* with *ongaku* "music", *nông dân* with *nōmin* "farmer", *đồng* with *dō* "copper", *vũ khí* with *buki* "weapons", *bộ phận* with *bubun* "part", *phá hoại* with *hakai* "destroy" (the run printed the database's transcriptions; the usual spellings given here are my rendering of them and were not checked against a dictionary). No Chinese list was given. Part of these are modern compounds coined in Japan from Chinese elements and taken into Vietnamese through Chinese, so the layer is old in its material and partly recent in its words. The other direction lists four and claims nothing, which shows again that a claim depends on which list is ranked. One pair, seen after the test: it is an example that an old layer can be found without its source, not a measurement.

## 203. Four other sources, cases defined by the database's loan labels: 14 of 17, and one "control" that is a true claim. Goal missed by its rule (`run_labelled_sources.py`)

Section 202 could not define cases for an old source. The World Loanword Database labels each loan with its source, so here a case is a list with 40 or more words labelled as borrowed directly from the source, with no source list and no use of the tool. Four sources not tested before in this form: Arabic and Chinese (old; no Arabic list exists in the data at all), English and Russian. Each case is run against the other cases of the same source from other families, one by one, the source never given; controls against four lists with large Spanish layers. Rules committed and pushed first, the push checked (b0c4d9b); no restart.

| Source | Cases (labelled loans) | SAID without the source | Witnesses claiming |
|---|---|---|---|
| Arabic | Swahili 386, Kanuri 188, Archi 62 | **3 of 3** | Swahili and Kanuri find each other (36, 37 candidates); Archi is claimed with Swahili (10) |
| English | Hawaiian 201, Japanese 123, Hausa 95, Seychelles Creole 94, Swahili 80 | **5 of 5** | three or four of four each |
| Russian | Sakha 284, Kildin Saami 241, Ket 108, Bezhta 100, Archi 60 | **5 of 5** | Ket by one witness (8 candidates), the others by two to four |
| Chinese | Japanese 674, Vietnamese 302, White Hmong 158, Oroqen 63 | **1 of 4** | only Vietnamese, through Japanese (13) |
| all | 17 | **14 of 17 = 82 per cent** (needed 80) | |
| controls | 17 | **1 SAID** (needed 0) | Seychelles Creole against Yaqui, Imbabura Quechua and Tzotzil (10, 7, 8 candidates) |

**Goal missed by its own rule**: the share of cases is met; one control is claimed.

That control is a fault of the design, mine, and by every sign not a false claim. Seychelles Creole is a French creole; its everyday words are French, and Spanish loans in Yaqui, Quechua and Tzotzil would be the cognates of those French words. (The run did not save the candidate words of control pairs, so this reading rests on what the lists are, not on the words themselves.) The two sides do share a source at one remove (Latin, through French on one side and Spanish on the other), and the tool says so. The list should not have been set against Spanish borrowers as a control. The other 16 controls hold (at most 4 candidates). The rule was frozen with that control in it, so the verdict stands as missed.

What the run adds:

- **Arabic, an old source of which no list exists here: 3 of 3.** Swahili in East Africa, Kanuri by Lake Chad and Archi in Dagestan are found to share a layer pairwise, and the claim is made without any Semitic list. With sections 184 and 186 (Hausa against the Caucasus) this is the lost-language case in the plain sense, and it has now worked in three separate sets of lists.
- **English and Russian: 10 of 10**, added to Spanish (sections 200, 202) and Russian in the other collection (section 194).
- **Chinese: 1 of 4, although it has by far the largest labelled layers** (674 in Japanese). Size by labels is not enough. The Chinese words reached Japanese, Vietnamese, Hmong and Oroqen at different times, from different Chinese varieties, and were reshaped by four very different sound systems; under one meaning the lists hold different Chinese words, or the same word in forms the general sound table does not connect (Mandarin *xué*, Japanese *gaku*, Vietnamese *học*). This is the "old, reshaped layer" that the tool's own header has listed as out of reach since section 69, now measured: the limit is not age as such (Arabic is found) but how far the copies have drifted apart.

**Where the conditional claim stands.** Lists with a large layer of a common source, source withheld, one of up to four other borrowers claiming: Russian 4 of 4 and 7 of 7 (sections 194, 201) and Spanish 6 of 6 (section 200), those three counted after the fact in section 201; Spanish 7 of 7 tested (section 202); and here, with cases by labels, Arabic 3 of 3, English 5 of 5, Russian 5 of 5, Chinese 1 of 4. Five sources, two collections; every source but Chinese without a miss among lists with large layers. No list pair without a common source has been claimed in any of these tests.

## 204. A looser start for the learning step finds the Chinese layer but is unsafe. Goal missed; not offered (`dev_seed_loose.py`, `run_seed_loose.py`)

Section 203 left Chinese at 1 of 4: the copies in Japanese, Vietnamese, Hmong and Oroqen have drifted too far for the general sound table. The learning step (`--more`) exists for this, learning a pair's own correspondences, but it starts from a strict list of ten words, and these pairs give three at most.

**Development.** A switch lets it start from all words with a chance value of .01 or less when the strict list is short. On the twelve ordered pairs among the four lists: Japanese against Vietnamese goes from 4 candidates to 18 and is claimed; Vietnamese against Japanese from 13 to 25; White Hmong against Oroqen from 0 to 7 and is claimed. Three of the four lists found instead of one. In twelve controls nothing was claimed, but their candidate lists grew to as many as seven words, held back only by the deviation, which the switch does not change.

**The safety test.** Controls only, at scale, every pair with `--more`, switch off and on: 60 pairs of the series drawn as in section 185 with a new seed, and the 13 case lists of section 203 other than Seychelles Creole against four lists with large Spanish layers, 52 pairs. (The script's header says 16 lists and 64 pairs; it counted lists that stand in two groups twice. The run and this table have 13 and 52.) Rules committed and pushed first, the push checked (c7ae248); no restart.

| | Switch off | Switch on |
|---|---|---|
| pairs claimed, of 112 | 0 | **2** (needed 0): Aymara with an Avar dialect (6.2 deviations, 11 candidates), Hawaiian with Mapudungun (4.4, 9) |
| longest candidate list | 4 | 14 |
| pairs with seven candidates or more | 0 | 13 |

**Goal missed.** The risk named in development is real: started from chance pairs, the learning step learns their accidents and finds more of the same, and the candidate list, which is the tool's cleaner mark (section 197), fills with them. Wherever the deviation happens to pass four, as it does by chance in a few pairs per hundred, a layer is claimed between lists that share nothing. The switch is not offered; it stays in the code marked unsafe, so that the runs can be repeated.

So the Chinese result stands as it was in section 203, 1 of 4, and the gain seen in development is not usable. What it shows is only that the words are there to be found by a method that could learn a pair's correspondences safely; this one cannot start without a seed of sure pairs, and reshaped layers do not give it one.

## 205. The looser start with the circle cut is safe and is offered as an option; and what the review's paired controls show (`dev_seed_cross.py`, `run_seed_cross.py`; reviews #110, #111)

**The switch.** Section 204's looser start failed because the learning step scored the same words it had learned from. `SEED_CROSS` splits the meanings in two halves by a fixed hash and scores each half with a table learned from the seed words of the other half only: an accident learned in one half has no reason to recur in the other, a real correspondence does.

Development on the four borrowers of Chinese and twelve controls: Japanese against Vietnamese from 4 candidates to 9, claimed; Vietnamese against Japanese from 13 to 18; no other pair changes; no control list grows. Two of the four lists found, against one without the switch and three with the unsafe one.

Safety test, the 112 control pairs of section 204, every pair with `--more`, switch off and on. Rules committed and pushed first, the push checked (95e33ea); no restart.

| | Switch off | Switch on |
|---|---|---|
| pairs claimed, of 112 | 0 | **0** (needed 0) |
| longest candidate list | 4 | **4** (needed six or less) |
| pairs whose list changed at all | | 13, by a word or two |

**Goal met.** As declared, the switch is offered as an option of the tool (`--cross` with `--more`; off by default; self-test passes). What it is worth is small and stated in its comment: it is safe on these controls, and its gain is shown on one pair of lists of one source, in development. Chinese stands at 2 of 4 with it; White Hmong and Oroqen stay unfound.

**Review #110.** `run_claim_loose.py` took the old rule from the field `claimed`, which since section 185 holds the new rule; a replay would have compared the new rule with itself. It now reads `claimed_strict`. The tool's header states both rules, and self-test S7 checks the claim rule at its lines (4.0 deviations is not a claim, 4.01 with seven candidates is, six candidates are not, an empty deviation is not). The original run of section 185 was made before the change and is not affected.

**Review #111, and a correction to section 203.** The reviewer asked that controls carry the same known sources as their cases. In section 203 the English cases were run with no known source (English itself being the source) and their controls with English known. Rerun with no known source, the four English case lists against the four Spanish borrowers:

| Ranked list | Claimed against Yaqui, Imbabura Quechua, Mapudungun, Tzotzil (no known source) |
|---|---|
| Swahili | 4 of 4 |
| Hausa | 3 of 4 |
| Hawaiian | 1 of 4 |
| Japanese | 1 of 4 |

9 of 16 pairs are claimed. These are not false claims either, and they change what section 203's English row means. English loans in Swahili or Hausa and Spanish loans in Yaqui or Quechua are to a large part the same international and Latin-derived words (the saved words of the Seychelles control show the pattern: *avion*, *mil*, *tasse*, *semaine*, *église* against their Spanish cognates). With English given as a known source those words are set aside and nothing is claimed; without it they stand as a shared layer. So:

- Section 203's English result (5 of 5) is a result about lists sharing English **or vocabulary that English shares with other European sources**; the run cannot tell these apart, and its control column, run under another configuration, did not test it. The honest count of that section's controls under matched configuration is: Arabic, Chinese and Russian cases 0 of 12 lists claimed (English known on both sides); English cases 4 of 4 lists claimed by at least one Spanish borrower.
- More generally: **a claim says that two lists share a layer of words beyond chance. It does not say that the layer has one source.** Sources that share vocabulary with each other (Spanish, French, English; Russian through its international words) yield claims between their borrowers. Section 198 met this as "international words" among controls; here it is large enough to claim. Giving the widely borrowed languages as known sources is what keeps it out, and for English as the source that cannot be done.

Taken over from the review as stated: section 203's 14 of 17 is 81.25 per cent when the four sources are weighted equally, with Chinese at 25; and its claimed control is 1 of 14 distinct control panels.

## 206. A source-balanced benchmark from the database's labels, pair by pair: 54 per cent, and three "negatives" that are real layers. Goal missed (`run_benchmark_labels.py`)

Built to review #111's points: cases and controls under one configuration (English known in every run), distinct pairs, sources weighted equally, everything defined by the database's labels. Positive pair: two lists of different families, each with 40 or more words labelled as borrowed directly from one source group. Negative pair: no label and no group in common with ten words on each side; 100 drawn. Each pair is run in both directions and counts as claimed if either claims. This is the pair-by-pair measure (as in section 196), stricter than "one of four witnesses". Rules committed and pushed first, the push checked (832a99e); no restart. 324 runs.

| Source group | Positive pairs | Claimed | Share |
|---|---|---|---|
| Russian | 9 | 7 | 78% |
| Arabic | 3 | 2 | 67% |
| Romance (Spanish, French, Latin, Portuguese, Italian taken together) | 44 | 24 | 55% |
| Chinese | 6 | 1 | 17% |
| balanced over the four | | | **54%** (needed 70) |
| negatives | 100 | **3** (at most 2) | |

**Goal missed** on both checks.

The three claimed negatives are not false claims. Their words were saved:

- Bezhta with Indonesian, both directions (12 and 18 words): *miskin* "poor", *kamis* / *xamiz* "Thursday", *korban* / *qurban* "sacrifice", *adat* "custom", *sunat* "circumcision", *setan* / *šajtʼan* "demon", *dʒenazah* "corpse", *hawa* "air", *alat* "tool", *roh* "soul", *dunia* "world", *axir* "end".
- Indonesian with Kanuri (13): *fadʒar* "dawn", *dʒumʔat* "Friday", *setan*, *zaitun* "olive", *roh*, *adat*, *laskar* / *askɨr* "soldier".
- Bezhta with Iraqw (9): *din* "religion", *saʔat* "clock", *čaj* "tea", *gazit* "newspaper", with three chance pairs.

These are Arabic words, in Dagestan, Indonesia, Lake Chad and Tanzania. Checked against the labels for a sample of these meanings: the database gives Bezhta's words Avar as their immediate source and Arabic as an earlier one, Iraqw's words Swahili as immediate source, and Indonesian's words Arabic only as an earlier source; Kanuri's are labelled Arabic directly. The benchmark counted immediate sources only, so by its definition the pairs share nothing. The tool found a common layer that the benchmark's own definition could not see; it is the "mediated loans" of section 158 again, and the lost-language case in its plainest form, three more times and unasked. As a count against the goal they stand; as evidence they point the other way.

The positives, by what lies behind the shares:

- **Romance is two things.** Pairs in which both lists took their words from Spanish itself: 20 of 20. Pairs that bring in a list with a small or a different Romance layer (Kali'na 44 words, Malagasy with French, Tarifiyt Berber): 4 of 24. French and Spanish borrowers do not find each other with English known, and grouping them was my choice after section 205; it mostly does not hold as a "common source".
- **Russian** loses the two pairs with Ket and a list of the Caucasus; **Arabic** loses Archi with Kanuri (five candidates), which section 203 had counted as found because Archi met Swahili.
- **Chinese** is found once in six pairs (Japanese with Vietnamese), as in sections 203 to 205.

**Read with sections 196 and 203**: pair by pair, and counting every labelled layer of 40 words whatever its overlap, the method finds a common source in about half of the pairs, clearly more for a single recent source and large layers on both sides (Spanish with Spanish: 20 of 20), clearly less for reshaped ones (Chinese). The 82 per cent of section 203 was a count per list with up to four witnesses; this is the count per pair, and it is the lower and stricter of the two.

## 207. A rule of size drawn from section 206 fails its prediction on the English pairs. Goal missed (`run_size_law.py`)

Recounted from section 206's positive pairs by the smaller of the two labelled layers (`results/benchmark_labels_by_size.csv`, no new run), Chinese aside: 40 to 99 labelled loans, 4 of 22 pairs claimed; 100 to 199, 8 of 13; 200 and more, 21 of 21. That looked like a rule: how often a common source is found follows from the size of the smaller layer. If so it should predict other pairs from their label counts alone. Tested on the pairs of lists with 40 or more words labelled as borrowed directly from English (four lists, six pairs), the series' Spanish list given as known source, both directions. Rules and prediction committed and pushed first, the push checked (5b072a7); no restart.

| Pair | Smaller layer (labelled English loans) | Candidates, each direction | Claimed |
|---|---|---|---|
| Hausa, Swahili | 80 | 75, 67 | yes |
| Japanese, Swahili | 80 | 16, 18 | yes |
| Hausa, Japanese | 95 | 13, 11 | yes |
| Hausa, Hawaiian | 95 | 13, 4 | yes |
| Hawaiian, Japanese | 123 | 16, 15 | yes |
| Hawaiian, Swahili | 80 | 6, 5 | no |
| predicted from the shares above | | | 1.5 of 6 |
| found | | | **5 of 6** (needed within 3 of the prediction) |

**Goal missed**: the prediction was wrong, on the low side. Five pairs lie in the band where section 206 found 18 per cent, and four of them are claimed.

So there is no rule of size by label counts. Three things differ here from section 206's low band. They are offered as likely reasons; only the second can be read off the table, and none was tested:

- English loans in these lists are recent and are probably much the same words everywhere (the words of schools, offices and machines), so two lists with 80 each overlap far more than two lists with 80 Spanish or Russian words of different trades and centuries.
- Hausa with Swahili (75 candidates) is not an English pair at all in the main: the two share a large Arabic layer, which the label count for English does not see. A pair's claim adds up every layer the two share (section 205).
- The first-stage counts of sections 196 and 200, "words the tool lists against the source", measured overlap under shared meanings directly; label counts measure the size of a layer under any meaning. The first predicted outcomes in its own region; the second does not carry across sources.

What stays true and has not been contradicted: both layers large in overlap means found (Spanish with Spanish 20 of 20; lists with 40 or more words against the source itself 24 of 24); below that, the outcome depends on how much of the two layers falls under the same meanings, which the size of the layers alone does not tell.

## 208. What a claim rests on: overlap of same-source loans under one meaning predicts unseen pairs. Goal met (`run_overlap_rule.py`)

Section 207 showed that the size of two layers does not predict a claim. A measure of what the two lists share does. OVERLAP of a pair: the number of meanings under which both lists have a word that the database labels as borrowed from the same source (same exact label, immediate or earlier source; English and "Unidentified" not counted, English being the known source in every run). On the 162 pairs of section 206, with no new run, "claimed if and only if OVERLAP is 30 or more" was right for 151. That was in-sample. With the threshold fixed, the rule was put to pairs that had not been run: among the same 32 lists, all 13 unseen pairs of different families with OVERLAP of 15 or more, and 60 drawn from the 306 below. English known, both directions. Rules committed and pushed first, the push checked (e7caca8); no restart.

| OVERLAP | Pairs | Claimed | Needed |
|---|---|---|---|
| 30 or more | 9 | **8** (89%) | at least 60% |
| 15 to 29 | 4 | 2 | |
| under 15 | 60 | **2** (3%) | at most 5% |
| agreement with the rule, all 73 | | **68 = 93%** | at least 85% |

**Goal met**, out of sample, at the same 93 per cent as in the sample.

The pairs at 30 or more are mostly ones no earlier section ran, and most are Arabic through unrelated borrowers across Africa and Asia: Hausa with Kanuri (211 and 200 candidates), Hausa with Swahili, Indonesian with Swahili (46, 38), Bezhta with Swahili, Archi with Hausa, Hausa with Indonesian; also Indonesian with Thai (Sanskrit) and Ceq Wong with Malagasy (Malay). The one miss is Bezhta with Kanuri (five candidates).

The two claims under 15 are instructive, and both are shared layers that the exact labels hide:

- **Swahili with Tarifiyt Berber** (OVERLAP 1; 62 and 83 candidates): *dunia* "world", *lugha* "language", *jahanamu* "hell", *talaka* "divorce", *mahakama* "court", *kitabu* "book", *dini* "religion", *mwalimu* "teacher". Arabic throughout. The database labels Swahili's words "Arabic" and Tarifiyt's "Arabic (Moroccan)", which my rule, comparing exact labels, treated as different sources.
- **Yaqui with Hup** (OVERLAP 0; 13 candidates): *ora* "hour", *serbesa* / *cerveca* "beer", *semana* "week", *dies* / *dec* "ten", *kinse* "fifteen", *pato* "duck". Spanish words in Yaqui against their Portuguese cognates in Hup: two sources that share vocabulary, as in section 205.

**What this establishes.** The tool's claim between two unrelated lists is, to within about one pair in fourteen on 235 pairs, the statement that the two lists hold some thirty or more words of a common source under the same meanings; where that is so the layer is found (42 of 51 pairs at 30 or more over both sets, the misses being Chinese and Tarifiyt pairs and two near the line), and where it is not, almost nothing is claimed (7 of 184; their saved words show shared layers that the labels file under another name or relation, with a few chance pairs among them). That is a general statement about what the method does, checked on pairs it had not seen, for one collection whose loans are labelled. It is also the statement of its limit: the tool finds what two lists share word for word under one meaning, and a lost source leaves that only when both borrowers kept enough of the same words for the same things, in forms that have not drifted apart (Chinese).

## 209. The overlap rule in the other collection, with a label-free stand-in: right at the ends, not in the middle. Goal missed (`dev_overlap_series.py`, `run_overlap_series.py`)

Section 208's rule rests on loan labels, which only one collection has. For the series a stand-in was tried: OVERLAP-S of a pair is the number of meanings under which each list's word is a candidate against Spanish itself. Development on the 60 pairs of sections 196 and 197: "claimed if and only if OVERLAP-S is 6 or more" agreed with 51; at 10 or more, 16 of 17 claimed; at 2 or less, none of 12. Tested on 50 pairs of the same 20 lists that had not been run, Spanish withheld; rules committed and pushed first, the push checked (b14ae57); no restart.

| OVERLAP-S | Pairs | Claimed |
|---|---|---|
| 10 or more | 8 | **7** (needed 80 per cent: met) |
| 6 to 9 | 9 | 4 |
| 3 to 5 | 18 | 8 |
| 2 or less | 15 | **1** (needed at most 5 per cent: 6.7) |
| agreement with the rule | 50 | **35 = 70 per cent** (needed 80) |

**Goal missed.** The ends behave as in section 208 (a large overlap is found, almost none is not); between 3 and 9 the stand-in says little, and that is where 27 of the 50 pairs lie.

The stand-in is the weaker measure, for a reason that can be named: it counts a meaning only if each list's word is strong enough alone to be a candidate against Spanish, while two reshaped copies of one Spanish word can match each other better than either matches Spanish (Colorado with Mosetén: OVERLAP-S 5, eleven candidates at 11 deviations). The labelled count of section 208 has no such filter. So the general statement of section 208 stands as tested there, for the labelled collection; for the series it is supported at the ends only, and the series has no labels to test it properly.

## 210. The conditional claim in a third collection never used before: 7 of 7, controls 0 of 7, but Arabic has only two families. Goal missed on that count (`run_northeuralex.py`)

NorthEuraLex (107 lists of northern Eurasia in one phonetic transcription; lexibank/northeuralex at commit e9a8119, CC BY 4.0) had been used in no section and no development was done on it. It holds lists of Standard Arabic, Russian and Mandarin themselves. First stage: every list outside the source's family against the source list; a list qualifies with a claim and 40 candidates or more; the case of a family is its largest qualifying list, so the cases of one source are unrelated to each other. Second stage: each case against the other cases of its source, up to four, the source withheld. Controls: each case against four lists that share no source with it. Rules committed and pushed first, the push checked (370630f); no restart. About 300 runs.

| Source | Cases (one per family; candidates against the source itself) | SAID with the source withheld | Controls SAID |
|---|---|---|---|
| Russian | Komi-Permyak 137, Itelmen 99, Sakha 79, Evenki 55, Ket 42 | **5 of 5**; four claim through every other case, Ket through three of four | 0 of 5 |
| Arabic | Western Farsi 127, North Azerbaijani 84 | **2 of 2** (131 and 138 candidates with each other) | 0 of 2 |
| Mandarin | none: the largest are Japanese 10; Korean 7; German 5 | | |
| all | 7 | **7 of 7** (needed 80 per cent) | **0 of 7** (needed 0; at most 3 candidates in 28 runs) |

**Goal missed** on its first check: Arabic needed cases from three families and has two. Qualifying lists for Arabic: Western Farsi (Indo-European) 127; North Azerbaijani (Turkic) 84; Northern Pashto (Indo-European) 77; Turkish (Turkic) 66; Northern Uzbek (Turkic) 61; they fall in two families.

Read for what it shows:

- **Russian, five unrelated families of Siberia** (Uralic, Chukotko-Kamchatkan, Turkic, Tungusic, Yeniseian), in a collection, a transcription and a set of lists that nothing in this report had touched: every case is found through the others with no Russian list given, 19 of 20 single runs, and nothing against Greenlandic, Basque, Tamil or Welsh. This is the cleanest out-of-sample pass of the claim so far, since nothing here was seen before the rules were fixed.
- **Arabic** is found, but the pair is Persian with Azerbaijani, neighbours of which one is a donor to the other, as declared: their 130 common candidates are a shared layer, and how much of it is Arabic and how much Persian the run cannot say.
- **Mandarin** yields no case: no list of another family shows 40 words against it. That agrees with sections 202 to 205 on old, reshaped layers and adds nothing new.

**Where the claim stands after three collections.** Lists with a large layer of a common recent or medieval source, the source withheld, found through another such list: Russian in the series (sections 194, 201), Spanish in the series (200) and in the loanword database (202), Arabic, English and Russian by labels there (203), and now Russian in NorthEuraLex, without a miss among lists with large layers outside Chinese. Controls with no common source: none claimed in any of these tests under matched known sources. The failures are equally stable: Chinese (reshaped copies), middle-sized layers (about half), and no way to tell one source from several that share vocabulary.

## 211. Six more sources in NorthEuraLex by one procedure: three testable, 10 of 10, controls 0 of 10. Goal met, with a large caveat (`run_northeuralex2.py`)

Section 210's procedure applied to six other possible donor lists, chosen without running anything: Tatar, Turkish, Western Farsi, German, Swedish, Khalkha Mongolian. The procedure decides which can be tested: a source needs cases (a claim and 40 candidates or more against the source list, the largest list of each family) from three families. Known sources English and Russian; controls against Central Siberian Yupik, Tamil, Korean and Ainu. Rules committed and pushed first, the push checked (59c88fb); no restart. About 560 runs.

| Source list | Cases (family; candidates against the source list) | SAID with the source withheld |
|---|---|---|
| Tatar | Meadow Mari (Uralic) 72, Lezgian (Nakh-Daghestanian) 63, Western Farsi (Indo-European) 58 | 3 of 3 |
| Turkish | Western Farsi 114, Lezgian 89, Standard Arabic (Afro-Asiatic) 65 | 3 of 3 |
| Western Farsi | North Azerbaijani (Turkic) 138, Standard Arabic 110, Lezgian 79, Burushaski (isolate) 51 | 4 of 4 |
| German, Khalkha Mongolian | no qualifying list outside the family | not testable |
| Swedish | two qualifying lists, one family | not testable |
| all testable | 10 | **10 of 10** (needed 80 per cent) |
| controls | 10 cases, 40 runs | **0** (at most 3 candidates) |

**Goal met**: three testable sources, every case found, no control.

**The caveat, which decides what this is worth.** The three "sources" are not three sources. Tatar, Turkish and Persian are themselves full of Arabic and of each other's words, and the first stage cannot tell direction: Standard Arabic qualifies as a "case" of Turkish and of Persian because it is their donor, and Persian qualifies as a case of Tatar and Turkish for words that went the other way or came to both from Arabic. What the ten cases have in common is one interlocked vocabulary, Arabic with Persian and Turkic, spread over the Islamic world, and the second stage shows that any two holders of a large share of it are found to share it. That was declared as a risk before the run and it is the whole of the result: one layer seen from three sides, not three independent confirmations. As evidence about distinct sources it counts once.

Within that, two runs are worth keeping as examples of the lost-language case:

- **Burushaski**, an isolate of the Karakoram, is claimed against North Azerbaijani, Standard Arabic and Lezgian (15, 13 and 12 candidates), with no Persian, Urdu or Hindi list given. The words reached it through its neighbours; the lists it is found through lie in the Caucasus and Arabia.
- **Meadow Mari** on the Volga and **Lezgian** in Dagestan are claimed against each other (8 and 19 candidates) with no Turkic list given.

German, Swedish and Mongolian yield nothing to test, because in this collection their loans sit in one family each (Uralic, or their own).

**After three collections** the conditional claim has been met for Russian (three collections), Spanish (two), Arabic (two, and as an unlabelled layer in a third), English (one, qualified by section 205), and the Arabic-Persian-Turkic layer here; it has failed for Chinese in each collection that offers it. No pair without a common source has been claimed under matched known sources in any of these tests.

## 212. Two hundred random pairs of unrelated lists: seven claims, all between neighbours; the automatic check was badly designed. Void (`run_random_pairs.py`)

Every test since section 178 chose its pairs by a source. This one drew 200 ordered pairs at random among the lists of NorthEuraLex, of different families, known sources English and Russian, and checked each claim automatically: a claimed pair counts as backed if half of its candidate words are also candidates of the ranked list against one of twelve donor lists of the collection. Rules committed and pushed first, the push checked (03b307b); no restart.

| | Result |
|---|---|
| pairs | 200 |
| claimed | **7** (3.5 per cent; needed 10 for the test to count) |
| backed by the automatic check | 3 of 7 (needed 70 per cent) |
| pairs not claimed | at most 6 candidates; none in 139 of them |

**Void** by its own rule: too few claims to judge the share.

The seven claims, with what the check said:

| Ranked, witness | Candidates | Backed share | |
|---|---|---|---|
| North Azerbaijani, Standard Arabic | 84 | .62 | backed (Persian list: 50 of the words) |
| Lule Sami, German | 18 | .67 | backed (Swedish: 12) |
| Lak, Bashkir | 13 | .69 | backed (Tatar: 9) |
| Livonian, Latvian | 54 | .17 | not backed |
| Chuvash, Udmurt | 28 | .07 | not backed |
| Evenki, Buryat | 15 | .13 | not backed |
| Kalmyk, Nanai | 9 | .00 | not backed |

The check was badly designed, and the fault is mine: it looks for a third list that holds the shared words and skips the witness itself. But when two neighbours borrowed from each other directly, the witness is the donor and no third list should hold the words. Livonian took its words from Latvian, Udmurt and Chuvash are neighbours on the Volga, Evenki and Buryat around Lake Baikal, and Mongolic and Tungusic languages have exchanged words for centuries. All four "unbacked" pairs are neighbours of that kind. That is my reading from where the languages are spoken; the run saved no words for these pairs, and no one else has judged them.

What the run does show, without the check:

- **Among random unrelated pairs the tool claims little: 7 of 200.** No claim joins two lists that lie far apart and have no known contact; the 193 unclaimed pairs hold at most six candidates.
- All seven claims are between languages in contact or with a plain common donor. On a random draw that is the nearest thing to a precision figure this report has, and it is seven pairs, judged by me.

## 213. Five hundred random pairs: 34 claims, 28 supported by the fixed rule (82 per cent, needed 85). Goal missed; the six others are real layers by their words (`run_random_pairs2.py`)

Section 212 again, larger and with a check that allows for neighbours: a claim is supported if the two languages lie within 1,500 km of each other by the collection's coordinates (NEAR), or if half of its candidate words also stand in one of twelve donor lists (BACKED). 500 ordered pairs of different families in NorthEuraLex, none of section 212's; the words of every claim saved. Rules committed and pushed first, the push checked (99de05e); no restart.

| | Result |
|---|---|
| pairs claimed | **34 of 500** (6.8 per cent; needed 10) |
| supported by the rule | **28 of 34 = 82 per cent** (needed 85): 22 backed by a donor list, 13 near, 7 both |
| pairs more than 3,000 km apart | 313; claimed without backing: **1** (at most 1 per cent: met) |
| pairs not claimed | at most 7 candidates |

**Goal missed** by one pair on the second check.

The six claims the rule does not support, with their saved words:

| Ranked, witness | km | Candidates | What the words are |
|---|---|---|---|
| Kannada, Hindi | 1,526 | 124 | Sanskrit vocabulary in both: *pustaka* "book", *rātri* "night", *bhūmi* "earth", *atithi* "guest", the days of the week |
| Turkish, Western Farsi | 2,388 | 111 | the Arabic and Persian vocabulary of section 211: *dünya* "world", *kitap* "book", *düşman* "enemy", *hediye* "gift" |
| Icelandic, Lule Sami | 1,729 | 43 | Scandinavian loans in Sami met in a relative of their donor: "shirt", "king", "boot", "mirror", "trousers", "knife" |
| Northern Sami, Icelandic | 1,901 | 26 | the same from the other side: "needle", "church", "clay", "sin", "box" |
| Kazakh, Udmurt | 1,535 | 13 | Turkic words in Udmurt: "benefit", "person", "people", "guest", "rooster" |
| Buryat, Bashkir | 3,369 | 12 | the vocabulary Mongolic and Turkic share: "iron", "blind", "dark", "wave", "onion", "rich", "gift" |

None of the six is a chance claim, by their words; that is my reading, made after the run, and not the fixed rule's. The rule fails them for reasons of its own: two pairs lie a few dozen kilometres past its line of 1,500, two meet their donor's relative and not a donor list, and for Sanskrit and for the Turkic and Mongolic vocabulary the collection has no donor list. So by the rule fixed in advance the figure is 82 per cent and the goal is missed; by the words, I find no claim among the 34 that does not rest on a real shared layer.

Sections 212 and 213 together: 700 random pairs of unrelated lists, 41 claimed. The tool claims a layer in about one random pair in seventeen of this collection, where contact is dense, and each claim that I have read rests on words the two lists do share for a historical reason: direct contact, a common donor, or a donor's relative. It never says which.

## 214. Naming the source among candidate donor lists: Spanish 24 of 25, Russian 7 of 9. Goal missed by one pair (`run_name_source.py`)

The tool's header has said since section 69 that it cannot name the source of a layer. A narrower thing was tested: when a pair of borrowers is claimed with the source withheld, and a list of the true source stands among nine or ten candidate donor lists that include its close relatives, does the true one come out on top? A donor's score is the number of the pair's candidate meanings under which the ranked list's word is also a candidate against that donor; the highest score names it; a tie names nothing. Rules committed and pushed first, the push checked (62a7bcb); no restart.

| Group | Pairs claimed | Candidate donors | True source named |
|---|---|---|---|
| Spanish (the 25 claimed pairs of sections 196 and 197, lists of the Americas) | 25 | Spanish, Portuguese, Catalan, Italian, French, Latin, Romanian, German, Russian | **24** (96%); one tie with Portuguese |
| Russian (ten lists of the Caucasus against Komi or Erzya Mordvin) | 9 (one pair not claimed) | Russian, Polish, Czech, Bulgarian, Serbo-Croatian, Old Church Slavonic, German, Latin, Persian, Azerbaijani | **7** (78%); one tie with Azerbaijani, one where Azerbaijani wins by a word |
| needed | | | 80 per cent in each |

**Goal missed**, by one Russian pair. Together 31 of 34, where picking a donor at random would be right about one time in ten.

Read as a capability, not a verdict:

- Among close relatives the true source is separated cleanly where the layer is large. Spanish beats Portuguese and Catalan in 24 of 25 pairs (the runner-up scores between 25% and 86% of Spanish's count, 42% at the median); Russian beats every other Slavic list in all nine pairs (Bulgarian, the nearest, scores from about a third of Russian's count up to 11 against 14 in one pair).
- The two Russian failures are not confusion with a relative. Azerbaijani ties or wins by one word in two pairs of ten to twelve candidates. The lists of the Caucasus share Turkic, Persian and Arabic words with the Volga lists as well as Russian ones (declared, section 194), and when a pair's list is short that second layer can weigh as much as the first. The naming answers "which given list fits these shared words best", and the shared words here have two sources.
- It names a source only among the lists given. Had no Spanish list been given, Portuguese would have been named and nothing in the output would show the error. That limit is the old one; this section moves it only from "cannot name" to "can rank the donor lists it is given, and is right in nine cases of ten when the true one is among them and the layer is large".

The procedure is not added to the tool; `run_name_source.py` can be run for any claimed pair and set of donor lists.

## 215. Naming Russian among its closest relatives, third collection: 18 of 19. Goal met (`run_name_source_nel.py`)

Section 214's procedure in NorthEuraLex, in sounds, on the Russian layer of section 210: the 20 ordered pairs among Komi-Permyak, Itelmen, Sakha, Evenki and Ket, five unrelated families; English the only known source; twelve candidate donor lists, among them Ukrainian and Belarusian, which stand closer to Russian than Portuguese does to Spanish. Rules committed and pushed first, the push checked (f4e21ad); no restart.

| | Result |
|---|---|
| pairs claimed (Russian not given as known or as witness) | 19 of 20 |
| Russian named | **18 of 19** (needed 80 per cent) |
| the one failure | Ket with Sakha, seven candidates: Russian and Bulgarian tie at six |
| the runner-up | Bulgarian, Belarusian or Ukrainian, at 53 to 87 per cent of Russian's count, 63 at the median |

**Goal met.**

With section 214: the true source came first among nine to twelve given donor lists, close relatives included, in 49 of 53 claimed pairs (Spanish 24 of 25, Russian 7 of 9 and 18 of 19), in two collections and in spelling and in sounds. The four failures are three ties and one loss by a word; three of them are in pairs with twelve candidates or fewer, the fourth (Ignaciano with Chipaya, 17 candidates) is a tie of Spanish with Portuguese at five words each.

So the header's old line, "the tool cannot name the source", needs its correction stated exactly: it cannot name a source that is not among the lists it is given, and it does not say so when that is the case; among lists it is given, the count of shared words ranks the true source first, and separates it from sister languages, when the pair's layer holds more than a dozen words. The tool's header now says this, and points to the scripts.

## 216. When the source is not among the lists given, the output shows it: 53 of 53. Goal met (`run_unexplained.py`)

Sections 214 and 215 left the weak point of naming: if the true source is not among the donor lists, the nearest one given comes first and nothing shows the error. For the question this project began with, that is the point that matters: can the tool say "these two lists share a layer, and no language I was given accounts for it"?

A sign was taken from the saved tables of those sections: the share of a pair's candidate words that the best donor list also holds. With the true source among the donors it was .30 or more in 50 of 53 pairs. Rule frozen: at .30 or more the layer is EXPLAINED by the given lists; below, UNEXPLAINED. The test: the same pairs run against donor sets from which the true source and its whole family are withheld, and which hold no list known as a borrower of it (six to nine lists of other families each). No pair had been run against those sets. Rules committed and pushed first, the push checked (9906281); no restart.

| Pairs (claimed) | Source given (saved tables): best donor's share | Family withheld: best donor's share | UNEXPLAINED when withheld |
|---|---|---|---|
| Spanish, the series (25) | .23 to 1.00, median .57 | 0 to .12, median .02 | 25 of 25 |
| Russian, the series (9) | .56 to .84 | .05 to .12 | 9 of 9 |
| Russian, NorthEuraLex (19) | .58 to .97 | 0 to .22, median .07 | 19 of 19 |
| all | 50 of 53 EXPLAINED (in-sample; needed 85 per cent) | | **53 of 53** (needed 85 per cent) |

**Goal met.** With the family withheld no donor explains more than 22 per cent of any pair's shared words; with the source given the lowest pair stands at 23 and all but three at 30 or more. The two distributions barely touch.

What this adds to the method, said with its limits:

- For a claimed pair, the tool's output together with this count now gives a three-way reading: a layer explained by a given list (and which one fits best: sections 214, 215); a layer that **no given list explains**; or no claim. The second is the lost-language signal: two unrelated lists share a body of words under the same meanings, and none of the candidate languages offered holds them.
- It is a statement about the lists given and no more. "Unexplained" turns into "explained" as soon as any list holding the words is added, whether the source, a sister of it (the best other Slavic list holds 53 to 87 per cent as many of a Russian layer's words as Russian does, section 215), or another borrower of it (Azerbaijani nearly as much as Russian, section 214). So an unexplained layer says the source is absent from what was offered, and an explained one says only that some offered list holds the words.
- The threshold was set on the with-source tables; the withheld side is the tested one. Two sources were used: Spanish in one collection and Russian in two. Whether the gap stays as wide for old or reshaped layers is not known.

`run_unexplained.py` and `run_name_source.py` together are the procedure; the tool's header points to them.

## 217. The three-way reading on Arabic, across two collections: "unexplained" holds, "explained" does not. Goal missed (`run_three_way_arabic.py`)

Sections 214 to 216 used recent sources and donor lists from the pair's own collection. Here the layer is Arabic, in lists of the World Loanword Database, which has no Arabic list; the donor lists that could explain it (Standard Arabic, Hebrew, Persian, Turkish, Hindi) come from NorthEuraLex. Twenty ordered pairs that earlier sections found to share Arabic words; 17 are claimed here. Rules committed and pushed first, the push checked (c7fb514); no restart.

| Check | Result | Needed |
|---|---|---|
| donor set without any Semitic list or borrower of Arabic: pairs UNEXPLAINED | **17 of 17** (best share 0 to .11) | 85 per cent: met |
| donor set with Standard Arabic and its borrowers: pairs EXPLAINED (best share .30 or more) | **2 of 17** (shares .04 to .37) | 85 per cent: missed |
| Standard Arabic NAMED | **9 of 17**; a tie or no clear first in 7; Hindi once | 70 per cent: missed |

**Goal missed** on the second and third checks.

What failed is the side that sections 214 and 216 had passed only in-sample or within one collection: with the true source given, the shares stay low. Three reasons can be read from the table, none tested further:

- **Hausa with Kanuri** shares 211 words, of which the Arabic list accounts for eight. The two are neighbours and their common vocabulary is mostly their own; Arabic is a small part of it. "Unexplained by Arabic" is the right answer for that pair, and my choice of it as an "Arabic pair" was wrong.
- For the pairs that are Arabic in the main (Swahili with Kanuri, with Indonesian, with Bezhta) Standard Arabic does come first, ahead of Persian, Turkish and Hindi, but with a quarter to a third of the words, not the half and more that Spanish and Russian reached. The Arabic list is a modern standard list of about a thousand meanings in another collection's transcription, and the loans were made from spoken and classical forms over a thousand years and reshaped on the way; fewer of them meet the list under the same meaning.
- In the short lists (eight to fourteen words) one or two words decide, and ties are the rule.

So the reading of section 216 has to be cut back to what was tested: the line at .30 separates "source given" from "family withheld" for recent sources with donor lists of the pair's own collection. For an older source met through a list of another collection the same line calls nearly everything unexplained, source given or not, and so tells nothing. What does carry over is the ordering: where any list comes clearly first, it is Arabic (9 of 10 clear cases), and Persian, Turkish and Hindi, which hold the same words, do not overtake it.

## 218. The same reading on the older layer within one collection: 18 of 18 both ways. Goal met (`run_three_way_nel.py`)

Section 217 changed two things at once against section 216: the age of the layer and the collection the donor list came from. Here only the age differs. Pairs and donors are all from NorthEuraLex: six lists of the Caucasus (Lezgian, Avar, Dargwa, Lak, Chechen, Tsez) against Hindi, Burushaski, Northern Uzbek and Northern Pashto, lists far away and unrelated, whose common words can only be the Arabic and Persian vocabulary of the Islamic world (with Turkic for Uzbek). Known sources English and Russian. None of the pairs had been run. Rules committed and pushed first, the push checked (59add08); no restart.

| | Result | Needed |
|---|---|---|
| pairs claimed | 18 of 24 | |
| donors without any holder of the layer (German, Swedish, Latin, Mandarin, Finnish, Mongolian, Korean, Tamil): UNEXPLAINED | **18 of 18**; highest share .04 | 85 per cent |
| donors with Standard Arabic, Persian, Turkish, Tatar: EXPLAINED | **18 of 18**; lowest share .37, median .61 | 85 per cent |
| which list comes first | Persian 11, Turkish 3, Tatar 2, a tie 2; Standard Arabic never | reported only |

**Goal met.** The gap is wider than in section 216: nothing above .04 without a holder of the words, nothing below .37 with one.

Read with section 217, this settles which of the two differences mattered. The age of the layer does not break the reading; a donor list from another collection does (or did there). Within one collection and one transcription, a medieval layer that two unrelated lists share is called unexplained when no holder of its words is offered and explained when one is, without exception in 18 pairs.

The naming column carries its own lesson. Standard Arabic is never first, although much of this vocabulary is Arabic in origin: Persian comes first in most pairs and a Turkic list where the witness is Uzbek. That is not an error of the count. The lists of the Caucasus and of India took these words in their Persian and Turkic forms, and the list that best fits the shared words is the carrier, not the origin. So "named" means the given list whose forms are nearest to the shared words, which for a layer that travelled is the last language it passed through on the way. Sections 214 and 215 named Spanish and Russian because there origin and carrier are the same language.

Burushaski against Lezgian (12 words) and Tsez (7) are claimed here too, and explained by Persian at three quarters and more of the words.

## 219. Donor lists from another collection, Spanish: named 14 of 14, unexplained 14 of 14, but only 8 of 14 over the line. Goal missed (`run_three_way_cross.py`)

Section 217 failed with Arabic and a donor list from another collection; section 218 cleared the age of the layer. This isolates the crossing itself with a recent source: the seven lists of the loanword database with large Spanish layers, 14 ordered pairs, against donor lists that all come from NorthEuraLex. Rules committed and pushed first, the push checked (3be017c); no restart.

| Check | Result | Needed |
|---|---|---|
| pairs claimed | 14 of 14 | |
| Spanish NAMED among Spanish, Portuguese, Catalan, Italian, French, Latin, German, Russian | **14 of 14** | 80 per cent: met |
| donors without Romance: UNEXPLAINED | **14 of 14**; highest share .04 | 85 per cent: met |
| donors with Spanish: EXPLAINED (share .30 or more) | **8 of 14**; shares .18 to .44, median .33 | 85 per cent: **missed** |

**Goal missed** on the third check.

The crossing costs about half of the share. Within one collection Spanish held .57 of a pair's shared words at the median (section 216); met through another collection's Spanish list it holds .33, and six pairs fall under the line although the source is given and is named first every time. The two conditions still do not touch in this run (.04 at most without, .18 at least with), but the fixed line of .30 sits in the wrong place for it, and no single line fits all runs: section 216's highest share with the family withheld was .22, above this run's lowest with the source given.

So, corrected once more:

- **Naming** carries across collections for a recent source (14 of 14, with 49 of 53 before).
- **Unexplained when no holder of the words is offered** has held in every run: 53 of 53, 17 of 17, 18 of 18, 14 of 14, never above .22.
- **Explained when the source is offered** cannot be read off a fixed line. It held within one collection (50 of 53, 18 of 18) and not across (8 of 14 here, 2 of 17 for Arabic). What separates the two conditions in every run but section 217's is the comparison itself: the best list's share against what unrelated control lists reach on the same pair. The tool's header is changed to say that, and to drop the fixed line.
- Section 217's failure had two parts, now separated: half of it is this cost of crossing collections; the rest is Arabic met through a modern standard list, and one pair (Hausa with Kanuri) that was not an Arabic pair.

## 220. Explained or not, by comparison with control lists (goal missed by two pairs)

Script `src/run_margin.py`, table `results/margin.csv`. Rules committed and pushed before the run (commit e2f1d66, checked against the remote).

Section 219 ended with no fixed line on the best donor's share. This test replaced the line with a comparison: the best candidate donor's share of a pair's shared words, minus the best share among four control lists that cannot be the source. A margin of .10 or more reads "explained by the candidates". The .10 was read off the saved tables of sections 216 to 219. Each claimed pair was read twice: with candidates that include the source (A) and with candidates that do not (B).

| Group | Pairs claimed | A: explained | B: not explained |
|---|---|---|---|
| 1. The 25 Spanish pairs of the series (spelling), donors from NorthEuraLex (sounds) | 25 of 25 | 25 of 25 | 21 of 25 |
| 2. Seven Siberian lists of seven families in NorthEuraLex, never run before, Russian withheld | 6 of 14 | 6 of 6 | 4 of 6 |
| Together | 31 of 39 | 31 of 31 (needed 85%) | 25 of 31 = 81% (needed 85%) |

Goal missed: the "not explained" side fell two pairs short.

What the table shows. With the source offered, the margin was at least .15 on every pair (Spanish pairs .15 to .71, Russian pairs .28 to .90), and the source itself was the best candidate on 29 of 31 (Portuguese once, Italian once). The control lists held nothing on 30 of 31 pairs (highest .06). The six misses are all on the other side: a list that is not the source (among Turkish, Hindi, Finnish, Standard Arabic, Korean) reached a share of .10 to .14. Five of the six are pairs with 7 to 10 shared words, where one word is a share of .10 to .14; the sixth has 17 words and a share of .12, which is two words. I have not looked at which words these are, so I cannot say whether they are chance or real (Spanish holds Arabic loans, and Russian holds Turkic ones, so a real word or two is possible).

After the fact, not a test: a rule of "margin of .15 or more" or "at least two words beyond the controls" would have given 31 of 31 and 31 of 31 on this table. Both were found on this table and count for nothing until run on pairs not yet seen.

Second finding, outside the goal: only 6 of the 14 new Siberian pairs were claimed at all (the others showed 0 to 11 shared words; one with 11 failed on z). This is the known middle-sized-layer failure again, on pairs chosen without looking.

## 221. The two-word margin rule on unseen pairs: goal missed; the donor list must contain the meanings (title corrected)

Script `src/run_margin2.py`, table `results/margin2.csv`. Rules committed and pushed before the run (commit c7757cc, checked against the remote).

Rule, found after the fact on section 220's table and frozen here: a claimed pair is "explained" by the candidate donor lists if the best candidate holds at least two more of the pair's shared words than the best control list, and its share is higher by .15 or more.

| Group | Pairs claimed | Source offered: explained | Source not offered: not explained |
|---|---|---|---|
| 1. Nine Russian pairs of the series (Cyrillic spelling), donors from NorthEuraLex (sounds) | 9 of 9 | 1 of 9 | 9 of 9 |
| 2. Seven NorthEuraLex lists never ranked before, 38 ordered pairs | 6 of 38 | 5 of 6 | 4 of 6 |
| Together | 15 of 47 | 6 of 15 (needed 85%) | 13 of 15 (87%) |

Goal missed, on the side that passed last time.

Group 1 is the failure. The Russian list of NorthEuraLex held 0 to 1 of the shared words on eight of nine pairs, although section 216 found the same pairs explained by the series' own Russian list. Description after the test (`src/describe_script_crossing.py`, three lists, not a test): read against the series' Russian list, Andi shows 40 candidate words, Botlikh 26, Bezhta 50; read against NorthEuraLex's Russian list, 3, 3 and 10. These Daghestanian lists are written in Cyrillic, as the series' Russian list is; NorthEuraLex is in phonetic symbols. I first read this as the tool not bridging Cyrillic spelling to phonetic symbols. That reading was wrong; see the correction at the end of this section. Sections 219 and 220 crossed the same two collections for Spanish and held, where spelling and phonetic symbols mostly share letters. I have not tested whether the cause is the script alone or also Russian's spelling being far from its sounds (unstressed vowels, soft consonants).

Group 2: the four claimed pairs among Tundra Nenets, Kalmyk and Central Siberian Yupik were explained by Russian with shares of .85 to 1.0 and nothing in the lists without the source. The two Georgian and Kazakh pairs went wrong both ways: Russian held 3 and 1 of the shared words and Hindi held 2. I chose Hindi as a list "without the source", but Georgian, Kazakh and Hindi all hold Persian and Arabic words, so Hindi may be a true carrier here; that is a fault of my design, and I have not checked the words. Only 6 of 38 new pairs were claimed (the rest showed 0 to 7 shared words).

Standing: within one collection, or across collections that share an alphabet, the comparison with control lists has separated "source offered" from "not offered" (sections 216, 218, 219, 220 and group 2 here apart from the Georgian and Kazakh pairs). Across the two collections for Russian it failed outright.

Correction, from a second description after the test (`src/describe_donor_coverage.py`, four pairs, not a test). The script is not the cause: the same Cyrillic lists read well against the series' Russian list, which is in Latin letters. The cause is coverage. NorthEuraLex's Russian list has 975 entries against the series' 1,698, and most of the shared words of these pairs have meanings it does not contain at all: 6 of 25 present for Andi and Komi, 1 of 12 for Botlikh and Komi, 6 of 19 for Bezhta and Erzya, 2 of 17 for Chamalal and Erzya. A donor list cannot hold a word under a meaning it lacks, so the share was bounded near zero before any comparison. The title's "Cyrillic spelling against sounds" and the sentence "across scripts it failed outright" are withdrawn. The share should be counted over the shared words whose meaning the donor list contains, and withheld when those are too few; that rule is not yet frozen or tested. The same look showed that, among the few meanings present, several shared words are not Russian words at all (Andi "egg" and "Saturday", for example), so "the source is Russian" is not true of every shared word of these pairs.

## 222. Explained or not, counted over the meanings the donor list contains: goal met across collections

Script `src/run_margin3.py`, table `results/margin3.csv`. Rules committed and pushed before the run (commit 5d3ce58, checked against the remote).

Section 221 failed because the donor list lacked most of the meanings. Rule frozen here: a donor's share is counted only over the shared words whose meaning its list contains (under 5 such words: no reading); a pair is "explained" by a set of donor lists if the best share in the set is at least .15 above the best control list's share and worth at least two words more. The crossing was turned round: ranked pairs from NorthEuraLex (sounds), donor lists from the series (spelling), which are the longer lists.

| Group | Claimed pairs with a reading | Source offered: explained | Source not offered: not explained |
|---|---|---|---|
| 1. Russian layers (29 pairs) | 29 | 29 of 29 | 29 of 29 |
| 2. The older layer of section 218 (18 pairs) | 17 | 17 of 17 | 15 of 17 |
| Together | 46 | 46 of 46 (needed 85%) | 44 of 46 = 96% (needed 85%) |

Goal met. The shares barely touch: with the source offered .20 to 1.0 in group 1 (median .85) and .31 to .77 in group 2; without it at most .06 in group 1 and at most .18 in group 2; control lists at most .12. The best candidate was Russian itself on 28 of 29 pairs of group 1 (Bulgarian once). In group 2 it was Azerbaijani on 10 and Persian on 7, which again names a carrier of the layer, not its origin.

The two misses are both Tsez pairs where Hausa held 2 and 3 words (shares .17 and .18). I declared beforehand that Hausa holds Arabic words and might truly hold part of this layer; I have not checked the words. One pair (Tsez and Burushaski, 8 shared words) gave no reading because no donor list contained 5 of the meanings.

Limits, plainly:
- The pairs are not new. All 47 were claimed before within NorthEuraLex; only the donor lists, the crossing and the rule are new. The rule itself came from failures on other pairs (sections 219 to 221).
- The 47 pairs rest on about 25 ranked lists and two layers, so they are far from 47 independent cases.
- The count leaves out the shared words whose meaning the donor list lacks: 2 to 35 words per pair, 8 or 9 at the median. The reading is about the rest only.
- Section 221's failed group (series pairs, NorthEuraLex donors) has not been rerun under this rule. With 1 to 6 meanings present per pair on the four pairs I looked at, most would give no reading.

Where the reading of a claimed layer now stands: named (sections 214, 215, 219), not explained by lists that do not hold it (every run since section 216, apart from single words and lists that turned out to be carriers), and explained by a list that holds it when counted over the meanings that list contains (this section; sections 216, 218 within one collection).

## 223. The same rule on the loanword database's pairs: Spanish met, Arabic missed by one pair

Script `src/run_margin4.py`, table `results/margin4.csv`. Rules committed and pushed before the run (commit 86f8216, checked against the remote). The rule is section 222's, unchanged.

| Group | Claimed pairs | With a reading | Source offered: explained | Source not offered: not explained | |
|---|---|---|---|---|---|
| 1. Spanish layers, donor lists from the series (a crossing not tried before) | 14 | 14 | 14 of 14 | 14 of 14 | met |
| 2. Arabic layers, donor lists from NorthEuraLex (section 217's pairs) | 15 | 13 | 11 of 13 = 84.6% | 12 of 13 | missed (needed 85%) |

Goal missed, because both groups had to pass.

Group 1. Spanish was the best candidate on all 14 pairs, holding .66 to 1.0 of the shared words whose meaning its list contains; lists without the source held at most .05 and control lists at most .10. Section 219 read the same pairs through NorthEuraLex's shorter Spanish list and found shares of .18 to .44.

Group 2. Under section 217's fixed .30 line these pairs were explained on 2 of 17; under this rule on 11 of 13. So most of that failure was the way of counting, as review #115 suspected, and not Arabic being unreachable. What still fails:
- Two pairs gave no reading (Hausa with Archi, Bezhta with Indonesian): no candidate list contained 5 of the meanings.
- Two pairs were not explained (Indonesian with Bezhta, Indonesian with Kanuri): 6 meanings present each, 1 held.
- One pair was wrongly explained by a list without the source: Russian held 2 of 12 words of Swahili with Bezhta. Bezhta holds Russian loans, but Swahili should not; I have not looked at the words.
- The readings rest on little: 5 to 19 meanings present per pair, out of 9 to 47 shared words. NorthEuraLex's lists contain under half of the meanings of these pairs' shared words.
- The best candidate was Standard Arabic on 9 of the 13, Turkish on 2 and Western Farsi on 2: for the pairs with Indonesian and Archi the nearest list given is a carrier.

After the fact: taken together the two groups give 25 of 27 and 26 of 27, but the goal was set per group and that is what counts.

## Sources

Hungarian: New Hungarian Etymological Dictionary (Gerstner ed.), loanwordbank/gerstnerhungarian. Sumerian: ePSD2 data in uyumyuuy/hubur. Akkadian: Oracc glossaries in ckanchan/oraccjsonmirror. Other languages: World Loanword Database (lexibank/wold) and, in section 9, the Intercontinental Dictionary Series (lexibank/ids). Russian, Estonian and Greek: English Wiktionary categories. Meanings: WordNet, from nltk/nltk_data. Section 11 uses Sumerian from ePSD2 and the other ancient lists from the Intercontinental Dictionary Series. Sections 35 and 36 use Liddell-Scott-Jones and Lewis & Short from the Perseus Digital Library (PerseusDL/lexica, CC BY-SA) and the word list of A. M. Wigman, Unde vēnistī? The Prehistory of Italic through its Loanword Lexicon, dissertation, Leiden 2023 (hdl.handle.net/1887/3655644). Section 44 uses Word Formation Latin (CIRCSE/WFL, commit 4b860dd, file derivational_db.sql), not redistributed here. Section 41 uses the LiLa linked-data version of M. de Vaan, Etymological Dictionary of Latin and the other Italic Languages (Brill 2008): CIRCSE/EtymologicalDictionaryLatin, commit 91fceb5, CC BY-NC-SA, not redistributed here. Section 12 uses NorthEuraLex and the Jambu database (moli-mandala/data), read from local copies.
