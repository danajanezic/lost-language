# Finding lost languages from loanwords: results so far

*Written with Claude, an AI model. Where the report describes a judgment or a sorting of words, Claude made it, not a specialist.*

**Bottom line.** The vowel problem is fixed for single donors. Known loans can often be ranked usefully when they make up about 20% or more of a list and a list of native words is available, though Greek needed 40% or more. The method can say that words look borrowed, but it cannot reliably separate one source language from another. The method is not ready to look for unknown words in Sumerian: at a 5% share it is close to guessing, and without a trusted native list it does no better than chance on real languages.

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

## Sources

Hungarian: New Hungarian Etymological Dictionary (Gerstner ed.), loanwordbank/gerstnerhungarian. Sumerian: ePSD2 data in uyumyuuy/hubur. Akkadian: Oracc glossaries in ckanchan/oraccjsonmirror. Other languages: World Loanword Database (lexibank/wold). Russian, Estonian and Greek: English Wiktionary categories. Meanings: WordNet, from nltk/nltk_data.
