"""DEVELOPMENT look, not a test: Ket with Russian (section 97: 23 of 54). Ket writes its l-sound with a letter the scorer files with z.
Does self-seeding (--more) learn that from the words found first?"""

import sys
import find_layer as FL
import pandas as pd
t='/home/claude/fresh/try/cond_tmp/'; w=pd.read_csv('/home/claude/fresh/try/cond_condition_words.csv'); k=w[(w.ranked=='Ket')&(w.donor=='Russian')]; C=set(k[k.C].id); N=set(k[~k.C].id)
for more in (False,True):
    r=FL.main(t+'Ket.csv',t+'WRussian.csv',[],t+'kd',quiet=True,more=more); D=r['data']; cand=set(D.iloc[r['candidates']].id); strict=set(D.iloc[r['borrowed']].id)
    print('--more' if more else 'plain','| candidates',len(cand),'| loans with the source on the list found',len(C&cand),'of',len(C),'| without',len(N&cand),'of',len(N),'| strict list',len(strict),flush=True)

d=pd.read_csv(t+'Ket.csv',dtype=str); d['form']=d.form.str.replace('ɮ','l'); d.to_csv(t+'Ket_l.csv',index=False)
for more in (False,True):
    r=FL.main(t+'Ket_l.csv',t+'WRussian.csv',[],t+'kd',quiet=True,more=more); D=r['data']; cand=set(D.iloc[r['candidates']].id)
    print('Ket with its lateral written l,','--more' if more else 'plain','| candidates',len(cand),'| with the source on the list found',len(C&cand),'of',len(C),'| without',len(N&cand),'of',len(N),flush=True)
