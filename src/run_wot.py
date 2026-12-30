"""A blind old layer with recorded sources: West Old Turkic loans in Hungarian (about 1,200 to 1,500 years old). FROZEN and committed before running.
Sections 97 and 99 found that the tool lists a layer's words where the source word is on the witness list, on pairs seen before. This dataset
(Rona-Tas and Berta's West Old Turkic loans in Hungarian, github.com/loanwordbank/ronataswestoldturkic, CC BY 4.0) has never been opened here.
RANKED: Hungarian from the Intercontinental Dictionary Series, spelling turned into sounds by the fixed table below.
WITNESS: each of Azerbaijani, Kumyk and Nogai from the same series (living Turkic languages of another branch than the donor), column Form.
find_layer.py unchanged, no known-source list; found = on the candidate list.
LOAN: a ranked word whose spelling equals a modern Hungarian form of the dataset. Its source = the West Old Turkic form(s) of the same entry.
CONDITION C: some witness word of the same meaning fits a source form with a normalised score of .7 or more (as in section 97).
Loans counted: those whose meaning the witness has and whose source codes to two sounds or more.
CHECKS Q1 pooled over the three witnesses, loans with C: at least 70 percent found.
       Q2 loans without C: at most 20 percent found.
       Q3 the layer is DETECTED with each of the three witnesses.
GOAL: all three. Also reported, no bar: the share of candidates that are loans of the dataset (Hungarian has later Turkic loans the dataset leaves out).
python run_wot.py <ids cldf folder> <out prefix> <dataset cldf folder> x"""
import sys,os; _ids,_out,_wot=sys.argv[1:4]
import find_layer as FL
from find_layer import *
import numpy as np,pandas as pd,re
HU=[('dzs','dʒ'),('cs','tʃ'),('sz','\x01'),('zs','ʒ'),('gy','ɟ'),('ny','ɲ'),('ty','\x02'),('ly','j'),('s','ʃ'),('\x01','s'),('c','ts'),('\x02','c'),('á','\x03'),('a','ɒ'),('\x03','aː'),('é','eː'),('í','iː'),('ó','oː'),('ő','øː'),('ö','ø'),('ú','uː'),('ű','yː'),('ü','y')]
def hu(w):
    w=str(w).lower().strip()
    for x,y in HU: w=w.replace(x,y)
    return w
if __name__=='__main__':
    R2.TAB[M]=R2.train_table(T.MODEL[M]); P_,g_=R2.TAB[M][0],R2.TAB[M][1]; sc=lambda a,b: S2.score(np.array(a),np.array(b),P_,g_,.6)
    I=pd.read_csv(_ids+'/forms.csv',dtype=str,usecols=['Language_ID','Parameter_ID','Form']); il=pd.read_csv(_ids+'/languages.csv',dtype=str); ip=pd.read_csv(_ids+'/parameters.csv',dtype=str).set_index('ID').Concepticon_ID; I['c']=I.Parameter_ID.map(ip); I=I.dropna()
    W=pd.read_csv(_wot+'/forms.csv',dtype=str); src={}
    for par,g in W.groupby('Parameter_ID'):
        s=list(g[g.Language_ID=='WOT'].Form.dropna())
        for v in g[g.Language_ID=='H'].Value.dropna(): src.setdefault(v.lower().strip(),[]).extend(s)
    tmp=os.path.dirname(os.path.abspath(_out))+'/wot_tmp/'; os.makedirs(tmp,exist_ok=True); h=I[I.Language_ID==il[il.Name=='Hungarian'].ID.iloc[0]]; ra=pd.DataFrame(dict(form=h.Form.map(hu),meaning=h.c,id=h.Form.str.lower().str.strip())).dropna(); fa=tmp+'hu.csv'; ra.to_csv(fa,index=False); print('Hungarian words',len(ra),'loans of the dataset among them',int(ra.id.isin(src).sum()),flush=True); out=[]
    for w in ['Azerbaijani','Kumyk','Nogai']:
        x=I[I.Language_ID==il[il.Name==w].ID.iloc[0]]; fb=tmp+w+'.csv'; pd.DataFrame(dict(form=x.Form,meaning=x.c)).dropna().to_csv(fb,index=False); r=FL.main(fa,fb,[],tmp+'o',quiet=True); Da=r['data']; C=Da.iloc[r['candidates']]; cand=set(zip(C.id,C.meaning)); Db,A,la,ob=FL.load(fb); nC=fC=nN=fN=0
        for fid,m in zip(Da.id,Da.meaning):
            if fid not in src or m not in ob: continue
            ks=[k for k in (cd(v)[:16] for v in src[fid]) if okc(k)]
            if not ks: continue
            c=any(sc(k,A[j,:la[j]])/max(min(sc(k,k),sc(A[j,:la[j]],A[j,:la[j]])),1e-6)>=.7 for k in ks for j in ob[m]); f_=(fid,m) in cand
            if c: nC+=1; fC+=f_
            else: nN+=1; fN+=f_
        out.append(dict(witness=w,words=len(Da),detected=bool(r['detected']),z=round(r['z'],1),candidates=len(C),cand_dataset_loans=int(C.id.isin(src).sum()),with_C=nC,found_C=int(fC),without_C=nN,found_notC=int(fN),examples=' '.join(f"{a}:{b}" for a,b in zip(C.id[:12],C.counterpart[:12])))); print(out[-1],flush=True)
    o=pd.DataFrame(out); o.to_csv(_out+'_wot.csv',index=False); q1=o.found_C.sum()/max(o.with_C.sum(),1); q2=o.found_notC.sum()/max(o.without_C.sum(),1)
    print(f"Q1 with C {o.found_C.sum()} of {o.with_C.sum()} = {q1:.3f} (needed .70) | Q2 without C {o.found_notC.sum()} of {o.without_C.sum()} = {q2:.3f} (at most .20) | Q3 detected {o.detected.sum()} of 3 | candidates that are dataset loans {o.cand_dataset_loans.sum()} of {o.candidates.sum()} |",'GOAL MET' if q1>=.7 and q2<=.2 and o.detected.all() else 'GOAL MISSED'); print('DONE')
