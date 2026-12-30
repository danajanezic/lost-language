"""Which way did the words go? A first rule, tested on ten known cases. FROZEN and committed before running.
Section 145: the tool claims a shared layer but cannot say which list lent. Idea: a word that a language LENT is one of its own words, so its
relatives have it too; a word it BORROWED is a stranger among its relatives. For each side of a candidate pair, SUPPORT = the share of the
candidates whose word on that side has a like word of the same meaning (normalised score .7 or more, the bar of section 97) in at least one
relative of that side. Because some families are close-knit and others far apart, each side's support is taken against its base: the same share
over ALL words of that side's list. EXCESS = support of the candidates minus base. The side with the higher excess is called the lender, if the
two differ by .10 or more; otherwise no call.
Relatives are named before the run, from the series' lists, avoiding where possible relatives known to have taken the same layer.
CASES (ranked [its relatives] with witness [its relatives]; the lender by the handbooks is always the SECOND language named here)
  ranked is the borrower:
   1 Hungarian [Mansi, Khanty, Finnish]            Old Church Slavonic [Russian, Czech, Polish]
   2 Finnish [Hungarian, Mansi, Udmurt]            Swedish [German, Dutch, English]
   3 Komi [Finnish, Hungarian, Mansi]              Russian [Czech, Polish, Old Church Slavonic]
   4 Armenian [Ancient Greek, Latin, Lithuanian]   Persian [Ossetic, Avestan, Sanskrit]
   5 Lezgian [Chechen, Ingush, Avar]               Azerbaijani [Kumyk, Nogai]
  ranked is the lender (the same kind of pair turned round):
   6 Old Church Slavonic [Russian, Czech, Polish]  with Romanian [Italian, Spanish, Latin]
   7 Latvian [Lithuanian, Old Church Slavonic]     with Estonian [Hungarian, Mansi, Udmurt]
   8 Russian [Czech, Polish, Old Church Slavonic]  with Mari [Finnish, Hungarian, Mansi]
   9 Modern Greek [Ancient Greek]                  with Romani [Sanskrit]
  10 Latin [Italian, Spanish, French]              with Welsh [Old Irish, Irish]
The candidate list is the tool's, English as the only known source; a case with fewer than ten candidates is void.
CHECKS Q1 the lender is called correctly in at least 7 of the valid cases. Q2 at most 1 wrong call. GOAL both, with at least 8 valid cases.
Known weak spots, declared: Old Irish took Latin words too (case 10); Armenian's relatives are far (case 4).
python run_direction.py <ids cldf folder> <out prefix> x x"""
import sys,os; _ids,_out=sys.argv[1:3]
import find_layer as FL
import numpy as np,pandas as pd
if __name__=='__main__':
    I=pd.read_csv(_ids+'/forms.csv',dtype=str,usecols=['Language_ID','Parameter_ID','Form']); il=pd.read_csv(_ids+'/languages.csv',dtype=str); ipar=pd.read_csv(_ids+'/parameters.csv',dtype=str); ip=ipar.set_index('ID').Concepticon_ID
    tmp=os.path.dirname(os.path.abspath(_out))+'/dir_tmp/'; os.makedirs(tmp,exist_ok=True); A_='Armenian (Eastern variety)'; O='Old Church Slavonic'
    def lst(name):
        d=I[I.Language_ID==il[il.Name==name].ID.iloc[0]]; fn=tmp+name.replace(' ','_').replace('(','').replace(')','')+'.csv'; pd.DataFrame(dict(form=d.Form,meaning=d.Parameter_ID.map(ip))).dropna().to_csv(fn,index=False); return fn
    CASES=[('Hungarian',['Mansi','Khanty','Finnish'],O,['Russian','Czech','Polish'],'witness'),('Finnish',['Hungarian','Mansi','Udmurt'],'Swedish',['German','Dutch','English'],'witness'),('Komi',['Finnish','Hungarian','Mansi'],'Russian',['Czech','Polish',O],'witness'),
           (A_,['Ancient Greek','Latin','Lithuanian'],'Persian',['Ossetic','Avestan','Sanskrit'],'witness'),('Lezgian',['Chechen','Ingush','Avar'],'Azerbaijani',['Kumyk','Nogai'],'witness'),
           (O,['Russian','Czech','Polish'],'Romanian',['Italian','Spanish','Latin'],'ranked'),('Latvian',['Lithuanian',O],'Estonian',['Hungarian','Mansi','Udmurt'],'ranked'),('Russian',['Czech','Polish',O],'Mari',['Finnish','Hungarian','Mansi'],'ranked'),
           ('Modern Greek',['Ancient Greek'],'Romani',['Sanskrit'],'ranked'),('Latin',['Italian','Spanish','French'],'Welsh',['Old Irish','Irish'],'ranked')]
    en=lst('English'); FL.main(en,en,[],tmp+'o',quiet=True); P_,g_=FL.R2.TAB[FL.M][0],FL.R2.TAB[FL.M][1]; sc=lambda x,y: FL.S2.score(x,y,P_,g_,.6); cache={}
    def code(f):
        k=FL.cd(f)[:16]; return np.array(k,np.int64) if FL.okc(k) else None
    def rel(name):
        if name not in cache: cache[name]=FL.load(lst(name))
        return cache[name]
    def has(form,meaning,rels):
        k=code(form)
        if k is None: return None
        s=sc(k,k); any_m=False
        for r in rels:
            d,A,la,o=rel(r)
            for j in o.get(meaning,()):
                any_m=True; y=A[j,:la[j]]
                if sc(k,y)/max(min(s,sc(y,y)),1e-6)>=.7: return True
        return False if any_m else None
    def share(forms,meanings,rels):
        v=[has(f,m,rels) for f,m in zip(forms,meanings)]; v=[x for x in v if x is not None]; return (sum(v)/len(v) if v else float('nan')),len(v)
    out=[]
    for a,ra,b,rb,truth in CASES:
        r=FL.main(lst(a),lst(b),[en],tmp+'o',quiet=True); D=r['data']; C=D.iloc[r['candidates']]; Bd=pd.read_csv(lst(b),dtype=str)
        sa,na=share(C.form,C.meaning.astype(str),ra); sb,nb=share(C.counterpart,C.meaning.astype(str),rb); ba,_=share(D.form,D.meaning.astype(str),ra); bb,_=share(Bd.form,Bd.meaning.astype(str),rb)
        ea,eb=sa-ba,sb-bb; call='void' if len(C)<10 else ('no call' if not abs(ea-eb)>=.10 else ('ranked' if ea>eb else 'witness'))
        out.append(dict(ranked=a,witness=b,candidates=len(C),support_ranked=round(sa,3),base_ranked=round(ba,3),support_witness=round(sb,3),base_witness=round(bb,3),excess_ranked=round(ea,3),excess_witness=round(eb,3),lender_called=call,lender_true=truth,right=call==truth)); print(out[-1],flush=True)
    o=pd.DataFrame(out); o.to_csv(_out+'_direction.csv',index=False); v=o[o.lender_called!='void']; q1=int(v.right.sum()); wrong=int(((v.lender_called!='no call')&~v.right).sum())
    print(o.to_string(index=False)); print(f"Q1 lender called correctly {q1} of {len(v)} valid cases (needed 7) | Q2 wrong calls {wrong} (at most 1) | no call {int((v.lender_called=='no call').sum())} | void {len(o)-len(v)} |",'GOAL MET' if q1>=7 and wrong<=1 and len(v)>=8 else 'GOAL MISSED'); print('DONE')
