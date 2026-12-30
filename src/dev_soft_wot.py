"""DEVELOPMENT look, not a test: self-seeding (--more) on the setup of section 111 (natural Hungarian list against reconstructed sources plus Nogai)."""

import sys
import find_layer_soft as FL
import pandas as pd,re,unicodedata as UD
t='/home/claude/fresh/try/wot4_tmp/'; W=pd.read_csv('/home/claude/fresh/data/external/wot/repo/cldf/forms.csv',dtype=str); pc=pd.read_csv('/home/claude/fresh/data/external/wot/repo/cldf/parameters.csv',dtype=str).set_index('ID').Concepticon_ID
clean=lambda v: re.sub(r'[^a-záéíóöőúüű]','',UD.normalize('NFC',str(v)).lower().split()[0]) if str(v).strip() else ''; loans={clean(v) for v in W[W.Language_ID=='H'].Value.dropna()}-{''}; s=W[W.Language_ID=='WOT']; wm=set(s.Parameter_ID.map(pc).dropna()); src=set(s.Form)
for more,FL.SOFT,FL.ROUNDS in ((False,0,1),(True,0,1),(True,.2,1),(True,.05,3)):
    r=FL.main(t+'hu.csv',t+'wit.csv',[],t+'d',quiet=True,more=more); D=r['data']; own=D[D.id.isin(loans)&D.meaning.isin(wm)]; L=D.iloc[r['borrowed']]; Ls=L[L.counterpart.isin(src)]; ks=set(zip(L.id,L.meaning))
    C=D.iloc[r['candidates']]; Cs=C[C.counterpart.isin(src)]; kc=set(zip(C.id,C.meaning)); print('   candidates',len(C),'matched to a source entry',len(Cs),'of which loans',int(Cs.id.isin(loans).sum()),'| loans found',sum(1 for k in zip(own.id,own.meaning) if k in kc),'of',len(own))
    print('more soft',FL.SOFT,'rounds',FL.ROUNDS,'|' if more else 'base','| strict list',len(L),'matched to a source entry',len(Ls),'of which loans',int(Ls.id.isin(loans).sum()),'| loans found on the strict list',sum(1 for k in zip(own.id,own.meaning) if k in ks),'of',len(own),flush=True)
