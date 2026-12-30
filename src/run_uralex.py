"""The published tool on a dataset it has never seen. FROZEN and committed before running.
Every count so far came from one loanword database (WOLD) and its transcriptions. UraLex 2.0 (Uralic basic vocabulary, 313 meanings, 43 languages,
loans labelled by other annotators, CC BY 4.0, github.com/lexibank/uralex) has never been opened in this project. find_layer.py is run on it unchanged.
RANKED language: a UraLex language. Form = item_IPA where given, else item_UPA, else Form. Meaning = Concepticon number.
WITNESS: a living or attested relative of the donor group from the Intercontinental Dictionary Series (column Form), by this table, fixed here:
  North Germanic -> Swedish; Germanic -> Old Norse; Baltic -> Lithuanian; Russian -> Russian.
PAIRS, by rule: every (UraLex language, donor group of the table) with 20 or more labelled loans of that group in UraLex. No known-source list.
CONTROLS: every ranked language of those pairs against Hawaiian, Aymara and Central Thai.
LABELS: a listed word is a loan if UraLex has any borrowing row for it (any donor, any likelihood); it is of the witness's group if the donor name
contains Germanic or Swedish (Swedish, Old Norse), Baltic, Latvian or Lithuanian (Lithuanian), Russian or Slavic (Russian).
CHECKS
 Q1 answer 2 says DETECTED in at least half of the pairs.
 Q2 answer 2 says DETECTED in at most 10 percent of the controls.
 Q3 pooled over the pairs, at least 80 percent of the candidates (answer 3) carry a loan label.
 Q4 pooled over the pairs, at least 50 percent of the ranked language's loans of the witness's group, among those whose meaning the witness has,
    are on the candidate list.
GOAL: all four. These are old loans in basic vocabulary (Germanic and Baltic words in Finnic are two thousand years old or more), the kind the
earlier sections say the tool is weak on; a miss on Q4 would confirm that on new data, a pass would contradict it.
RESTART: the first run stopped at the seventh pair on a counting line that failed for an empty candidate list; that line was fixed, nothing else.
python run_uralex.py <ids cldf folder> <out prefix> <uralex cldf folder> x"""
import sys,os; _ids,_out,_ur=sys.argv[1],sys.argv[2],sys.argv[3]
import find_layer as FL
import numpy as np,pandas as pd
MAP={'North Germanic':'Swedish','Germanic':'Old Norse','Baltic':'Lithuanian','Russian':'Russian'}
GRP={'Swedish':('Germanic','Swedish'),'Old Norse':('Germanic','Swedish'),'Lithuanian':('Baltic','Latvian','Lithuanian'),'Russian':('Russian','Slavic')}
if __name__=='__main__':
    f=pd.read_csv(_ur+'/forms.csv',dtype=str); b=pd.read_csv(_ur+'/borrowings.csv',dtype=str); l=pd.read_csv(_ur+'/languages.csv',dtype=str).set_index('ID').Name; p=pd.read_csv(_ur+'/parameters.csv',dtype=str).set_index('ID').Concepticon_ID
    f['form']=f.item_IPA.fillna(f.item_UPA).fillna(f.Form).str.strip(); f['meaning']=f.Parameter_ID.map(p); f['id']=f.ID; f=f.dropna(subset=['form','meaning'])
    don=b.groupby('Target_Form_ID').SourceLanguoid.apply(lambda x:'|'.join(sorted(set(map(str,x))))).to_dict()
    m=b.merge(f[['ID','Language_ID']],left_on='Target_Form_ID',right_on='ID'); t=m[m.SourceLanguoid.isin(MAP)].groupby(['Language_ID','SourceLanguoid']).size(); pairs=[(a,MAP[d]) for (a,d),n in t.items() if n>=20]
    I=pd.read_csv(_ids+'/forms.csv',dtype=str); il=pd.read_csv(_ids+'/languages.csv',dtype=str); ip=pd.read_csv(_ids+'/parameters.csv',dtype=str).set_index('ID').Concepticon_ID; tmp=os.path.dirname(os.path.abspath(_out))+'/uralex_tmp/'; os.makedirs(tmp,exist_ok=True)
    def wit(name):
        i=il[il.Name==name].ID.iloc[0]; d=I[I.Language_ID==i]; d=pd.DataFrame(dict(form=d.Form,meaning=d.Parameter_ID.map(ip))).dropna(); fn=tmp+name.replace(' ','_')+'.csv'; d.to_csv(fn,index=False); return fn,set(d.meaning)
    def rank(a):
        fn=tmp+'U'+a+'.csv'; f[f.Language_ID==a][['form','meaning','id']].to_csv(fn,index=False); return fn
    W={n:wit(n) for n in ['Swedish','Old Norse','Lithuanian','Russian','Hawaiian','Aymara','Central Thai']}; out=[]
    ctrl=[(a,c) for a in sorted({a for a,_ in pairs}) for c in ['Hawaiian','Aymara','Central Thai']]
    for kind,ps in (('pair',pairs),('control',ctrl)):
        for a,w in ps:
            r=FL.main(rank(a),W[w][0],[],tmp+'o',quiet=True); Da=r['data']; C=Da.iloc[r['candidates']]; lab=C.id.map(lambda x: don.get(x,'')); g=GRP.get(w,()); ing=lambda s: any(k in s for k in g)
            own=Da[Da.id.map(lambda x: ing(don.get(x,''))) & Da.meaning.isin(W[w][1])]; found=own.id.isin(set(C.id)).sum()
            out.append(dict(kind=kind,ranked=l[a],witness=w,words=len(Da),detected=bool(r['detected']),z=round(r['z'],1),candidates=len(C),cand_loan=sum(1 for x in lab if x),cand_group=sum(1 for x in lab if ing(x)),group_loans=len(own),found=int(found),strict_list=len(r['borrowed'])))
            print(out[-1],flush=True)
    o=pd.DataFrame(out); o.to_csv(_out+'_uralex.csv',index=False); P=o[o.kind=='pair']; K=o[o.kind=='control']
    q1=P.detected.mean(); q2=K.detected.mean(); q3=P.cand_loan.sum()/max(P.candidates.sum(),1); q4=P.found.sum()/max(P.group_loans.sum(),1)
    print(P.groupby('witness')[['detected','candidates','cand_loan','cand_group','group_loans','found']].agg({'detected':'mean','candidates':'sum','cand_loan':'sum','cand_group':'sum','group_loans':'sum','found':'sum'}))
    print(f"Q1 detected {P.detected.sum()} of {len(P)} = {q1:.2f} (needed .50) | Q2 controls {K.detected.sum()} of {len(K)} = {q2:.3f} (at most .10), control candidates {K.candidates.sum()} | Q3 loans among candidates {P.cand_loan.sum()} of {P.candidates.sum()} = {q3:.3f} (needed .80) | Q4 recall {P.found.sum()} of {P.group_loans.sum()} = {q4:.3f} (needed .50) |",'GOAL MET' if q1>=.5 and q2<=.10 and q3>=.8 and q4>=.5 else 'GOAL MISSED'); print('DONE')
