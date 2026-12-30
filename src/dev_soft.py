"""DEVELOPMENT look, not a test (soft seeding: every word with a chance value up to SOFT seeds the table, weighted): Ket with Russian (section 97: 23 of 54). Ket writes its l-sound with a letter the scorer files with z.
Does self-seeding (--more) learn that from the words found first?"""

import sys
import find_layer_soft as FL
import pandas as pd
t='/home/claude/fresh/try/cond_tmp/'; w=pd.read_csv('/home/claude/fresh/try/cond_condition_words.csv'); k=w[(w.ranked=='Ket')&(w.donor=='Russian')]; C=set(k[k.C].id); N=set(k[~k.C].id)
for more,FL.SOFT,FL.ROUNDS in ((False,0,1),(True,0,1),(True,.2,1),(True,.2,3),(True,.05,3),(True,.5,3)):
    r=FL.main(t+'Ket.csv',t+'WRussian.csv',[],t+'kd',quiet=True,more=more); D=r['data']; cand=set(D.iloc[r['candidates']].id); strict=set(D.iloc[r['borrowed']].id)
    print('--more' if more else 'plain','soft',FL.SOFT,'rounds',FL.ROUNDS,'| candidates',len(cand),'| loans with the source on the list found',len(C&cand),'of',len(C),'| without',len(N&cand),'of',len(N),'| strict list',len(strict),flush=True)
