"""Section 97's four failures: is the witness's ordinary spelling the cause? FROZEN and committed before running.
Same rules, code and checks as run_condition.py, for the five pairs whose donor is English, with one change: each word of the English witness list is
replaced by its pronunciation from the CMU Pronouncing Dictionary (first pronunciation, stress marks dropped, symbols turned into IPA by the table
below; entries of several words are joined; an entry with a word the dictionary lacks is dropped).
With ordinary spelling (section 97) these pairs found 160 of 294 loans with the source on the list (54 percent): Hausa 23, Swahili 37, Hawaiian 55,
Japanese 68, Seychelles Creole 88 percent.
CHECKS Q1 pooled over the five pairs, loans with C found: at least 70 percent.
       Q2 loans without C found: at most 20 percent.
       Q3 each of the five pairs with 30 or more loans with C: at least 50 percent.
GOAL: all three. A pass says the failures were spelling; a miss says heavy reshaping by ear is a second limit beside the data condition.
python run_condition2.py <ids cldf folder> <out prefix> x x     (needs: pip install cmudict)"""
import sys,os; _ids,_out=sys.argv[1],sys.argv[2]
import find_layer as FL
from find_layer import *
from paths import EXT
import realdata as D, numpy as np, pandas as pd, cmudict, re
ARP={'AA':'ɑ','AE':'æ','AH':'ʌ','AO':'ɔ','AW':'aʊ','AY':'aɪ','B':'b','CH':'tʃ','D':'d','DH':'ð','EH':'ɛ','ER':'ər','EY':'eɪ','F':'f','G':'g','HH':'h','IH':'ɪ','IY':'i','JH':'dʒ','K':'k','L':'l','M':'m','N':'n','NG':'ŋ','OW':'oʊ','OY':'ɔɪ','P':'p','R':'r','S':'s','SH':'ʃ','T':'t','TH':'θ','UH':'ʊ','UW':'u','V':'v','W':'w','Y':'j','Z':'z','ZH':'ʒ'}; CMU=cmudict.dict()
def say(f):
    o=[]
    for w in re.findall(r"[a-z']+",str(f).lower()):
        if w=='to' and o==[]: continue
        if w not in CMU: return None
        o.append(''.join(ARP[re.sub(r'\d','',x)] for x in CMU[w][0]))
    return ''.join(o) or None
MAP={k:k for k in ['Avar','Bulgarian','Dutch','English','French','Hausa','Hungarian','Latin','Persian','Russian','Spanish']}; MAP['New High German']='German'
if __name__=='__main__':
    R2.TAB[M]=R2.train_table(T.MODEL[M]); P_,g_=R2.TAB[M][0],R2.TAB[M][1]; sc=lambda a,b: S2.score(np.array(a),np.array(b),P_,g_,.6)
    W=pd.read_csv(EXT+'wold/forms.csv',dtype=str); B=pd.read_csv(EXT+'wold/borrowings.csv',dtype=str); P=pd.read_csv(EXT+'wold/parameters.csv',dtype=str).set_index('ID'); B=B[B.Source_relation=='immediate']; B['L']=B.Target_Form_ID.map(W.set_index('ID').Language_ID)
    t=B[B.Source_languoid.isin(MAP)].groupby(['L','Source_languoid']).size(); pairs=[(a,d) for (a,d),n in t.items() if n>=80 and a!=MAP[d] and d=='English']
    I=pd.read_csv(_ids+'/forms.csv',dtype=str); il=pd.read_csv(_ids+'/languages.csv',dtype=str); ip=pd.read_csv(_ids+'/parameters.csv',dtype=str).set_index('ID').Concepticon_ID; tmp=os.path.dirname(os.path.abspath(_out))+'/cond2_tmp/'; os.makedirs(tmp,exist_ok=True); out=[]; rows=[]
    for a,d in pairs:
        w=W[(W.Language_ID==a)&W.Segments.notna()]; ra=pd.DataFrame(dict(form=[''.join(D.segs(s)) for s in w.Segments],meaning=w.Parameter_ID.map(P.Concepticon_ID).values,id=w.ID.values)).dropna(); fa=tmp+a+'.csv'; ra.to_csv(fa,index=False)
        i=il[il.Name==MAP[d]].ID.iloc[0]; x=I[I.Language_ID==i]; wb=pd.DataFrame(dict(form=x.Form.map(say),meaning=x.Parameter_ID.map(ip))).dropna(); fb=tmp+'Wsaid'+MAP[d]+'.csv'; wb.to_csv(fb,index=False)
        r=FL.main(fa,fb,[],tmp+'o',quiet=True); Da=r['data']; cand=set(Da.iloc[r['candidates']].id); Db,A,la,ob=FL.load(fb)
        src=B[(B.L==a)&(B.Source_languoid==d)].groupby('Target_Form_ID').Source_word.apply(lambda s:[v for v in s if isinstance(v,str)]).to_dict(); nC=fC=nN=fN=0
        for fid,m in zip(Da.id,Da.meaning):
            if fid not in src or m not in ob: continue
            ks=[k for k in (cd(v)[:16] for v in src[fid]) if okc(k)]
            if not ks: continue
            c=any(sc(k,A[j,:la[j]])/max(min(sc(k,k),sc(A[j,:la[j]],A[j,:la[j]])),1e-6)>=.7 for k in ks for j in ob[m]); f_=fid in cand; rows.append(dict(ranked=a,donor=d,id=fid,C=c,found=f_))
            if c: nC+=1; fC+=f_
            else: nN+=1; fN+=f_
        out.append(dict(ranked=a,donor=d,witness=MAP[d],detected=bool(r['detected']),candidates=len(cand),with_C=nC,found_C=int(fC),without_C=nN,found_notC=int(fN))); print(out[-1],flush=True)
    o=pd.DataFrame(out); o.to_csv(_out+'_condition2.csv',index=False); pd.DataFrame(rows).to_csv(_out+'_condition2_words.csv',index=False)
    q1=o.found_C.sum()/max(o.with_C.sum(),1); q2=o.found_notC.sum()/max(o.without_C.sum(),1); big=o[o.with_C>=30]; low=big[big.found_C/big.with_C<.5]
    print(f"Q1 with C {o.found_C.sum()} of {o.with_C.sum()} = {q1:.3f} (needed .70) | Q2 without C {o.found_notC.sum()} of {o.without_C.sum()} = {q2:.3f} (at most .20) | Q3 pairs under .50: {len(low)} of {len(big)} {list(zip(low.ranked,low.donor))} |",'GOAL MET' if q1>=.7 and q2<=.2 and len(low)==0 else 'GOAL MISSED'); print('DONE')
