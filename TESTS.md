# Log of test runs

One line per run, as issue #38 asks. This log starts at section 34. Earlier runs (sections 10 to 33) are described in REPORT.md as "fixed before the run"; that was not recorded in separate commits and has to be taken on trust.

"Rules commit" is the commit that first held the script with its goals. Where it is the same commit as the results, the order cannot be checked from the history.

| Date (UTC) | Section | Script | Rules commit | Question | Outcome | Prompted by |
|---|---|---|---|---|---|---|
| 2026-12-29 | 34 | run_pregreek.py | aadb1a1 (with results) | Pre-Greek words with Hittite, Sumerian, Akkadian, Elamite | fail; own check failed too | change of target |
| 2026-12-29 | 34 | run_pregreek.py | same | first start crashed on argument handling, no output; rerun unchanged | restarted | bug |
| 2026-12-29 | 35 | run_medit.py | aadb1a1 (with results) | Wigman's Latin list with Greek words of unknown source; 4 goals | 3 of 4 goals met | section 34 |
| 2026-12-29 | 36 | run_medit2.py | aadb1a1 (with results) | does it survive a split by dictionary loan marks | no | section 35 |
| 2026-12-29 | 37 | run_medit3.py | 70cb923 (with results) | do Wigman's pairs fit the Greek loan pattern | 2 of 2 goals met | section 36 |
| 2026-12-29 | 37 | (cell, not a script) | none | same measure on the 19 pairs linked in section 35 | 17 of 19 below the line | added after the run |
| 2026-12-29 | 38 | run_medit4.py | 81705ed (with results) | size-matched random lists; 5 goals | 3 of 5 met; main goal missed | section 36 |
| 2026-12-29 | 39 | run_medit5.py | 5c3d6d3 (with results) | count of linked words that are not plain loans | 2 of 2 met; fourth look at the same list | section 38 |
| 2026-12-29 | 40 | run_medit6.py | 2405b72 (with results) | same rule on Lewis & Short's doubtful etymologies | fail | need for fresh data |
| 2026-12-29 | 41 | run_medit7.py | 91d42e9 (with results) | same rule on de Vaan's words without Indo-European source | fail (control met) | section 40 |
| 2026-12-29 | 42 | run_blind.py | 2d159de (with results) | blind: method lists residue first, marks checked after; 3 checks | 1 of 3 met; residue is noise | sections 40, 41, issue #33 |
| 2026-12-29 | 43 | run_blind2.py | f588090 (before results) | blind, with the project's own model for "related" | starts 1 and 2 killed for lack of memory, no output | section 42 |
| 2026-12-29 | 43 | run_blind2.py | f588090; meanings dealt into 16 groups afterwards to fit memory | same checks | 1 of 3 met; residue is mostly derived words | memory |
| 2026-12-29 | 44 | run_blind3.py | 9cc2b91 (pushed before the run) | blind, simple Latin words and Greek words with any etymology entry; same 3 checks | 2 of 3 met; E1 missed narrowly (odds ratio 4.6, p = .016) | section 43 |
| 2026-12-29 | 44 | (cell, not a script) | none; thought of after the run | are leftover words more often without an Indo-European source in de Vaan | no (2 of 25 against 2 of 34) | section 44 |
| 2026-12-30 | 45 | run_blind4.py | 625b942 (pushed before the run) | blind ranking of simple Latin words; 3 checks | 2 of 3 met: E1 at the edge (area .6502 against .65), E3 failed in the wrong direction | section 44 |
| 2026-12-30 | 46 | run_recheck_medit.py | e37ad9d (pushed before the run) | section 35 with one meaning per word and size-matched random lists (issue #34) | 4 of 4 goals met | issue #34 |
| 2026-12-30 | 48 | run_chain.py | f026a2a, fixed in fbd4a4c before any run | chain-of-borrowing controls, 60 chains (issue #36) | first start crashed while saving, nothing read; fixed in 2f030f0 and rerun | issue #36 |
| 2026-12-30 | 48 | run_chain.py | same | same | goal 1 failed (13 of 60 chains called shared by all three); goal 2 met (4 of 60) | issue #36 |
| 2026-12-30 | 48 | run_chain2.py | 7dab629 (pushed before the run) | every-pair rule on 154 fresh chains and 12 fresh true sets | goal 1 missed (17 of 154, 11%); goal 2 met (10 of 12) | first chain run |
| 2026-12-30 | 48 | (cell, not a script) | none | earlier sets of three re-read under the every-pair rule from saved scores | known cases keep their results | section 48 |
| 2026-12-30 | 49 | run_recheck_turner.py | a324a4f (pushed before the run) | section 27 with one meaning per word, split lists, size-matched random lists (issues #34, #37) | both goals met; 1 of 7 questions positive (Munda-named words with Tamil) | issues #34, #37 |
| 2026-12-30 | 50 | run_power3.py | ef4e984 | aged planted loans on a short list (issue #40) | first start stopped at a check: Basque not loaded; changed to Yagua in 70cd604 before anything was scored | issue #40 |
| 2026-12-30 | 50 | run_power3.py | 70cd604 (pushed before the run) | same | goal met (1 of 5 with nothing planted); 20 planted always found, 5 to 10 found 2 to 5 times of 5 depending on ageing | issue #40 |
| 2026-12-30 | 45 | run_blind4.py with LOANSEED 1 to 10 | this commit, before the runs | how often do checks E1 to E3 of section 45 hold when the split of known loans is drawn anew (issue #45); stated beforehand: the section 45 pass counts as stable only if E1 holds in at least 8 of 10 | first ten runs crashed on a line my edit broke, nothing produced; fixed in 199564f; rerun: E1 in 8 of 10 (area .6496 to .6508), E2 in 10, E3 in 0 | issue #45 |
| 2026-12-30 | 51 | run_recheck_neighbours.py | 9fe28bd (pushed before the run) | Turner's Munda and non-Aryan words with Nihali, Korku, Mundari, Kharia; ten questions (issue #34) | 3 of 10 supported: Munda-named with Nihali and Korku, both lists together with Nihali | issue #34 |
| 2026-12-30 | 52 | run_features.py | 2619ac2 (pushed before the run) | do retroflex and length agree in known Dravidian loans (issue #39) | retroflex yes (log-odds 1.26 and 1.12), length no | issue #39 |
| 2026-12-30 | 52 | run_features2.py | f4278f8 (pushed before the run) | does a retroflex term improve detection of Dravidian loans on a held-out half | no: best weight on the training half was 0 | first feature run |
| 2026-12-30 | 44 | run_blind3b.py | 7cdd844 (pushed before the run) | section 44 with the inherited words split before the pattern is learned (issue #45); the reading stands if E2 and E3 are met again | E3 not met (p = .041), E1 not met (p = .045), E2 met: the reading does not stand | issue #45 |
| 2026-12-30 | 52 | run_features3.py | c7afbaa (pushed before the run) | retroflex consonants as sounds of their own in the alignment; same task and halves | +.008 on the test half, interval -.002 to +.019: does not pass the rule | step 2 |
| 2026-12-30 | 48 | (cell, not a script) | none | recount of the first chain run under the every-pair rule, and counts by middle language (issue #49) | 15 of 22 true sets, not 14; Seychelles Creole gives 11 of 20 errors | issue #49 |
| 2026-12-30 | 53 | run_half.py | 14f8f64, unused inherited-pair model removed in 1f42655, both before the first run | half-blind: specialist's list on the Greek side only; checks E1, E2, E4 | E1 and E4 not met, E2 met | sections 42 to 46 |
| 2026-12-30 | 54 | run_half2.py | fc670e5 (pushed before the run) | half-blind ranking; checks E1, E2, E4 | E1 not met (area .637, p = .002), E2 met, E4 not met | section 53 |
| 2026-12-30 | 55 | check_lists.py | this commit (with results) | does the packaged tool give section 46's verdicts on the same lists | yes: supported 28.8 against 2.8; not supported 0.7 against 3.4 | packaging |
| 2026-12-30 | 56 | run_romanian.py | 4abc5e8 (pushed before the run; no restart) | fresh pair: Romanian words labelled Albanian, Hungarian, Turkish, Unidentified against the Albanian vocabulary | 3 of 3 goals met; unidentified words: nothing | need for fresh data |
| 2026-12-30 | 57 | run_romanian2.py | 7e516ee; import fixed in 0a62eb4 after a first start that failed before computing anything | blind search for Romanian's Albanian-linked layer; checks E1 to E3 | E1 missed (area .747 against .75), E2 missed (7 of 20 against 8), E3 not testable | section 56 |
| 2026-12-30 | 58 | run_blindpair.py | fbf71df (pushed before the run; no restart) | repaired blind search on two fresh pairs; E1 and E2 for each | both pairs pass both checks; Romanian as a declared second look: area .737, 8 of 20 | section 57 |
| 2026-12-30 | 59 | run_withheld.py | 5af9cc1 (pushed before the run; no restart) | donor withheld, two borrowers; 5 of 6 fresh runs to meet E1 and E2 | MISSED: 1 of 6 (top-20 check 6 of 6, area check 1 of 6) | none; harder set reported apart |
| 2026-12-30 | 59 | run_withheld2.py | 9a5692c (pushed before the run; no restart) | list by Benjamini-Hochberg 10%; 4 of 5 fresh runs with a list of 10 or more, 80% from the donor | MISSED: 1 of 5 (two empty lists, 78% and 66%) | second look at the ten earlier runs, labelled |
| 2026-12-30 | 60 | run_withheld3.py | fe7d4cd (pushed before the run; no restart) | finer chance value + two witnesses; 9 of 11 runs with list of 10 or more, 80% from donor, shuffled list at most 5 | MISSED: 6 of 11; calibration 13 of 13; two-witness lists less pure than single-witness ones | languages reused from section 59 in new pairings, declared |
| 2026-12-30 | 61 | run_withheld4.py | 9f6320e (pushed before the run; no restart) | single witness, finer chance value; 11 of 14 unscored runs with list of 10 or more, 80% from donor, shuffled list at most 5 | MISSED by one: 10 of 14 (Spanish 10 of 12, Malay 0 of 2); shuffled check 18 of 18 | harder set reported apart |
| 2026-12-30 | 62 | run_adapt_dev.py | committed with its results (development, no goal) | pair-adapted sound table, three settings, six pairs already seen | no gain on old layers; not taken to a test | development only |
| 2026-12-30 | 63 | run_candidates.py | d7b6d72 (pushed before the run; no restart) | list at Benjamini-Hochberg 50%; 9 of 13 old-layer runs with 20 or more words, 40% from donor, shuffled list under 10 | MISSED: 5 of 13 (lists exist in 12; share from donor 9% to 58%; shuffled check failed once) | chance values of true pairs in three runs seen beforehand, declared |
| 2026-12-30 | 64 | run_class.py | cc6ffbb (pushed before the run; no restart) | chance value within word class; 9 of 12 unscored runs with list of 10 or more, 80% from donor, shuffled list at most 5 | MISSED: 5 of 12 (Russian 4 of 4, English 1 of 8); repair changes little and is not kept | none |
| 2026-12-30 | 65 | run_reliable.py | 2383aea (pushed before the run; no restart) | 36 runs by rule; of lists of 10 or more, 80% to be 80% right (shared-donor label); a third of runs to give a list; shuffled check | MISSED: 7 of 14 lists right; other two checks passed | after-the-fact count of any-loan labels (286 of 299), labelled as such |
| 2026-12-30 | 65 | run_loanfinder.py | 7fdaf27 (pushed before the run; no restart) | 841 unscored runs by rule; listed words 90% labelled loans; 80% of lists of 10 or more at 80%; at least 20 such lists | MET: 92.5%; 77 of 82; 82 | shuffled check not repeated, declared |

Count of looks at Wigman's Latin list so far: sections 35, 36, 37, 38, 39, 46 and 55 as the tested list; 42 to 45, 53 and 54 as an after-check only.
