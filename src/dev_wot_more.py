"""DEVELOPMENT look, not a test: does self-seeding (--more) reach more of the West Old Turkic loans in Hungarian?"""
import sys; _a=sys.argv
import find_layer as FL
import pandas as pd
t='/home/claude/fresh/try/wot2_tmp/'; W=pd.read_csv('/home/claude/fresh/data/external/wot/repo/cldf/forms.csv',dtype=str); loans=set(W[W.Language_ID=='H'].Value.dropna().str.lower().str.strip())
for w in ['Azerbaijani','Kumyk','Nogai']:
    for more in (False,True):
        r=FL.main(t+'hu.csv',t+w+'.csv',[],t+'d',quiet=True,more=more); D=r['data']; L=D.iloc[r['borrowed']]; print(w,'more' if more else 'base','strict list',len(L),'dataset loans',int(L.id.isin(loans).sum()),flush=True)
        if more: print('  ',' '.join(f"{a}:{b}" for a,b in zip(L.id,L.counterpart) if a in loans)[:900])
