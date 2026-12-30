"""Is age itself a limit when the sources are on the list? FROZEN and committed before running.
Sections 97, 99 and 104 found loans where a LIVING witness still has the source. For the West Old Turkic loans of Hungarian the dataset also gives
the reconstructed source of every loan, with its meaning. Using those as the witness puts every source on the list by construction, so what is left
between loan and source is 1,200 to 1,500 years of Hungarian sound change (source reconstructed as "aγači", Hungarian "ács").
RANKED: the enlarged Hungarian list of section 104 (series list in sounds, plus the dataset's modern Hungarian words with their meaning numbers).
WITNESS: the dataset's West Old Turkic forms (column Form) with the Concepticon number of their entry; entries without a number are left out.
find_layer.py unchanged, no known-source list.
LOAN COUNTED: a ranked word whose spelling is a modern Hungarian form of the dataset and whose meaning the witness has.
CHECKS Q1 at least 70 percent of those loans are on the candidate list (the bar of sections 97, 99, 104).
       Q2 at least 80 percent of the candidates are loans of the dataset.
       Q3 the layer is DETECTED.
GOAL: all three. A pass says that with the donor's words and meanings in hand a layer this old is listed, so the limit of sections 92 to 107 is the
witness data; a miss on Q1 says the borrower's own sound change is a second limit, and by how much.
Caveat fixed in advance: the witness holds only words that were borrowed, which no real donor dictionary would; that favours Q2, not Q1.
python run_wot3.py <ids cldf folder> <out prefix> <dataset cldf folder> x"""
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
    W=pd.read_csv(_wot+'/forms.csv',dtype=str); pc=pd.read_csv(_wot+'/parameters.csv',dtype=str).set_index('ID').Concepticon_ID; loans=set(W[W.Language_ID=='H'].Value.dropna().str.lower().str.strip())
    tmp=os.path.dirname(os.path.abspath(_out))+'/wot3_tmp/'; os.makedirs(tmp,exist_ok=True); h=I[I.Language_ID==il[il.Name=='Hungarian'].ID.iloc[0]]; ra=pd.DataFrame(dict(form=h.Form.map(hu),meaning=h.c,id=h.Form.str.lower().str.strip())).dropna()
    hd=W[(W.Language_ID=='H')&W.Segments.notna()]; add=pd.DataFrame(dict(form=hd.Segments.str.replace(' ','',regex=False),meaning=hd.Parameter_ID.map(pc),id=hd.Value.str.lower().str.strip())).dropna(); have=set(zip(ra.id,ra.meaning)); add=add[[k not in have for k in zip(add.id,add.meaning)]].drop_duplicates(['id','meaning']); ra=pd.concat([ra,add],ignore_index=True); fa=tmp+'hu.csv'; ra.to_csv(fa,index=False)
    s=W[W.Language_ID=='WOT']; wb=pd.DataFrame(dict(form=s.Form,meaning=s.Parameter_ID.map(pc))).dropna().drop_duplicates(); fb=tmp+'wot.csv'; wb.to_csv(fb,index=False); wm=set(wb.meaning)
    r=FL.main(fa,fb,[],tmp+'o',quiet=True); Da=r['data']; C=Da.iloc[r['candidates']]; cs=set(zip(C.id,C.meaning)); own=Da[Da.id.isin(loans)&Da.meaning.isin(wm)]; found=sum(1 for k in zip(own.id,own.meaning) if k in cs); cl=int(C.id.isin(loans).sum())
    pd.DataFrame(dict(form=C.id,counterpart=C.counterpart,loan=C.id.isin(loans))).to_csv(_out+'_wot3_candidates.csv',index=False); miss=own[[k not in cs for k in zip(own.id,own.meaning)]]; print('ranked words',len(Da),'witness words',len(wb),'detected',r['detected'],'z',round(r['z'],1),'candidates',len(C))
    print('found examples:',' '.join(f"{a}:{b}" for a,b in zip(C.id[:25],C.counterpart[:25]))); print('missed examples:',' '.join(f"{a}:{b}" for a,b in zip(miss.id[:25],miss.counterpart[:25])))
    q1=found/max(len(own),1); q2=cl/max(len(C),1); print(f"Q1 loans found {found} of {len(own)} = {q1:.3f} (needed .70) | Q2 candidates that are loans {cl} of {len(C)} = {q2:.3f} (needed .80) | Q3 detected {r['detected']} |",'GOAL MET' if q1>=.7 and q2>=.8 and r['detected'] else 'GOAL MISSED'); print('DONE')
