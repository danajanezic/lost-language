"""Section 110 without its three crutches. FROZEN and committed before running.
Section 110 listed 89 percent of the West Old Turkic layer of Hungarian with the reconstructed sources as witness, but (a) 250 loans had been added
to the Hungarian list from the dataset, (b) the witness held only words that were borrowed, (c) loans were recognised by exact spelling, which the
series list does not share. Here:
RANKED: only the Hungarian list of the Intercontinental Dictionary Series, nothing added. Its spelling is first brought to the modern one
(cz -> cs; y -> j except in gy, ny, ty, ly), then turned into sounds by the table of section 103.
WITNESS: the dataset's West Old Turkic source words with their meaning numbers, PLUS the whole Nogai list of the series as other Turkic words,
so that the sources are about one entry in eight of the donor-side list.
LOAN: a ranked word whose modern spelling equals the first word of a modern Hungarian entry of the dataset (letters only).
CHECKS Q1 at least 70 percent of the loans whose meaning has a source entry are on the candidate list.
       Q2 of the candidates whose counterpart is a source entry, at least 80 percent are loans.
       Q3 the layer is DETECTED.
GOAL: all three. Seen before: section 110's outcome and its list of uncounted candidates, which showed the spelling difference this run corrects.
RESTART: the first run compared accented letters stored in two different Unicode forms, so most loans went unrecognised (41 found in the list;
its figures, 23 of 34 and 22 of 55, are void). Both spellings are now brought to one form (NFC) first; nothing else changed.
python run_wot4.py <ids cldf folder> <out prefix> <dataset cldf folder> x"""
import sys,os; _ids,_out,_wot=sys.argv[1:4]
import find_layer as FL
import numpy as np,pandas as pd
HU=[('dzs','dʒ'),('cs','tʃ'),('sz','\x01'),('zs','ʒ'),('gy','ɟ'),('ny','ɲ'),('ty','\x02'),('ly','j'),('s','ʃ'),('\x01','s'),('c','ts'),('\x02','c'),('á','\x03'),('a','ɒ'),('\x03','aː'),('é','eː'),('í','iː'),('ó','oː'),('ő','øː'),('ö','ø'),('ú','uː'),('ű','yː'),('ü','y')]
def hu(w):
    w=str(w).lower().strip()
    for x,y in HU: w=w.replace(x,y)
    return w
if __name__=='__main__':
    I=pd.read_csv(_ids+'/forms.csv',dtype=str,usecols=['Language_ID','Parameter_ID','Form']); il=pd.read_csv(_ids+'/languages.csv',dtype=str); ip=pd.read_csv(_ids+'/parameters.csv',dtype=str).set_index('ID').Concepticon_ID; I['c']=I.Parameter_ID.map(ip); I=I.dropna()
    W=pd.read_csv(_wot+'/forms.csv',dtype=str); pc=pd.read_csv(_wot+'/parameters.csv',dtype=str).set_index('ID').Concepticon_ID
    import re
    import unicodedata as UD; nz=lambda w: re.sub(r'(?<![gntl])y','j',UD.normalize('NFC',str(w)).lower().strip().replace('cz','cs')); clean=lambda v: re.sub(r'[^a-záéíóöőúüű]','',UD.normalize('NFC',str(v)).lower().split()[0]) if str(v).strip() else ''
    loans={clean(v) for v in W[W.Language_ID=='H'].Value.dropna()}-{''}
    tmp=os.path.dirname(os.path.abspath(_out))+'/wot4_tmp/'; os.makedirs(tmp,exist_ok=True); h=I[I.Language_ID==il[il.Name=='Hungarian'].ID.iloc[0]]; ra=pd.DataFrame(dict(form=h.Form.map(nz).map(hu),meaning=h.c,id=h.Form.map(nz))).dropna(); fa=tmp+'hu.csv'; ra.to_csv(fa,index=False)
    s=W[W.Language_ID=='WOT']; ws=pd.DataFrame(dict(form=s.Form,meaning=s.Parameter_ID.map(pc))).dropna().drop_duplicates(); x=I[I.Language_ID==il[il.Name=='Nogai'].ID.iloc[0]]; wd=pd.DataFrame(dict(form=x.Form,meaning=x.c)).dropna(); wb=pd.concat([ws,wd],ignore_index=True); fb=tmp+'wit.csv'; wb.to_csv(fb,index=False); wm=set(ws.meaning); srcforms=set(ws.form)
    r=FL.main(fa,fb,[],tmp+'o',quiet=True); Da=r['data']; C=Da.iloc[r['candidates']]; cs=set(zip(C.id,C.meaning)); own=Da[Da.id.isin(loans)&Da.meaning.isin(wm)]; found=sum(1 for k in zip(own.id,own.meaning) if k in cs); CS=C[C.counterpart.isin(srcforms)]; cl=int(CS.id.isin(loans).sum())
    pd.DataFrame(dict(form=C.id,counterpart=C.counterpart,loan=C.id.isin(loans),source_entry=C.counterpart.isin(srcforms))).to_csv(_out+'_wot4_candidates.csv',index=False); miss=own[[k not in cs for k in zip(own.id,own.meaning)]]; print('ranked words',len(Da),'loans among them',int(Da.id.isin(loans).sum()),'witness: sources',len(ws),'other Turkic words',len(wd),'detected',r['detected'],'z',round(r['z'],1),'candidates',len(C),'of which matched to a source entry',len(CS))
    print('not loans by the rule:',' '.join(f"{a}:{b}" for a,b in zip(CS[~CS.id.isin(loans)].id,CS[~CS.id.isin(loans)].counterpart))); print('missed examples:',' '.join(f"{a}:{b}" for a,b in zip(miss.id[:25],miss.counterpart[:25])))
    q1=found/max(len(own),1); q2=cl/max(len(CS),1); print(f"Q1 loans found {found} of {len(own)} = {q1:.3f} (needed .70) | Q2 source-matched candidates that are loans {cl} of {len(CS)} = {q2:.3f} (needed .80) | Q3 detected {r['detected']} |",'GOAL MET' if q1>=.7 and q2>=.8 and r['detected'] else 'GOAL MISSED'); print('DONE')
