"""The conditional claim on other families: Russian seen from the other side. FROZEN, committed and pushed before running.
Section 200 states the claim; sections 194 and 200 met it in two regions, each with ranked lists that share one history. In section 194
the ranked lists were 22 lists of one family (Nakh-Daghestanian) and the witnesses Uralic. Here the sides are turned and the ranked
lists come from other families, to see whether the result belongs to the claim or to that one set of lists.
WITNESSES fixed beforehand, the four Nakh-Daghestanian lists with the largest layer against Russian itself in section 194's first stage:
  Archi (variety 1) 53, Bezhta 50, Andi 40, Hunzib 40.
POOL 16 lists unrelated to the witnesses: Uralic Komi, Udmurt, Mari, Erzya Mordvin, Khanty, Mansi, Nenets, Selkup, Finnish, Estonian,
  Hungarian, Northern Saami; Indo-European Ossetic, Judeo-Tat, Armenian (Eastern variety), Armenian (Western variety).
  (Turkic lists are left out: Kumyk and Azerbaijani are themselves donors to the witnesses, which would make the source present.)
STAGE 1 each pool list against Russian itself, known source English. CASE = the tool claims a layer AND lists 15 candidates or more.
STAGE 2 each case against the four witnesses one by one, Russian withheld, known source English. SAID = at least one claim.
CONTROLS every pool list against Cayapa, Moseten, Paez and Sanapana (Enlhet dialect) one by one, known source English; same rule.
CHECKS Q1 at least 6 cases. Q2 at least 80 percent of the cases SAID. Q3 no control list SAID. GOAL all three.
Declared: Khanty, Mansi, Nenets, Selkup, Komi and Erzya Mordvin were ranked lists in sections 189 to 191 against other lists of the
Caucasus (smaller ones; several were not found there). Ossetic, Judeo-Tat and Armenian share Persian, Arabic and Turkic words with the
witnesses besides Russian ones, so a claim for them may rest on those: still a shared layer whose source is not given, but not only
the one defined in stage 1. Finnish, Estonian, Hungarian and Saami are expected not to be cases; they are in the pool as lists and
controls. The Uralic lists are related to each other.
python run_conditional2.py <ids cldf folder> <out prefix> x x"""
import sys,os; _ids,_out=sys.argv[1:3]
import find_layer as FL
import numpy as np,pandas as pd
if __name__=='__main__':
    I=pd.read_csv(_ids+'/forms.csv',dtype=str,usecols=['Language_ID','Parameter_ID','Form']); il=pd.read_csv(_ids+'/languages.csv',dtype=str); ipar=pd.read_csv(_ids+'/parameters.csv',dtype=str); ip=ipar.set_index('ID').Concepticon_ID; nm=ipar.drop_duplicates('Concepticon_ID').set_index('Concepticon_ID').Concepticon_Gloss
    tmp=os.path.dirname(os.path.abspath(_out))+'/cond2_tmp/'; os.makedirs(tmp,exist_ok=True)
    def lst(name):
        assert (il.Name==name).sum()==1,name; d=I[I.Language_ID==il[il.Name==name].ID.iloc[0]]; fn=tmp+name.replace(' ','_').replace('(','').replace(')','')+'.csv'; pd.DataFrame(dict(form=d.Form,meaning=d.Parameter_ID.map(ip))).dropna().to_csv(fn,index=False); return fn
    POOL=['Komi','Udmurt','Mari','Erzya Mordvin','Khanty','Mansi','Nenets','Selkup','Finnish','Estonian','Hungarian','Northern Saami','Ossetic','Judeo-Tat','Armenian (Eastern variety)','Armenian (Western variety)']
    SA=['Archi (variety 1)','Bezhta','Andi','Hunzib']; CA=['Cayapa','Mosetén','Páez','Sanapaná (Enlhet dialect)']; EN=[lst('English')]; SRC='Russian'
    for x in POOL+SA+CA+[SRC]: lst(x)
    st1=[]
    for a in POOL:
        r=FL.main(lst(a),lst(SRC),EN,tmp+'o',quiet=True); st1.append(dict(ranked=a,z=round(r['z'],1),candidates_against_source=len(r['candidates']),case=bool(r['claimed'] and len(r['candidates'])>=15))); print('stage1',st1[-1],flush=True)
    s1=pd.DataFrame(st1); s1.to_csv(_out+'_conditional2_stage1.csv',index=False); CASES=list(s1[s1.case].ranked)
    def four(a,ws,kind):
        P=[]; single=0; best=0
        for w in ws:
            r=FL.main(lst(a),lst(w),EN,tmp+'o',quiet=True); P.append(r['data'].chance_value.values.astype(float)); single+=int(r['claimed']); best=max(best,len(r['candidates']))
        n=int(((np.array(P)<=.01).sum(0)>=2).sum()); row=dict(kind=kind,ranked=a,single_claims=single,most_candidates=best,confirmed_by_two=n,said=bool(single>0)); print(row,flush=True); return row
    res=[four(a,SA,'case') for a in CASES]+[four(a,CA,'control') for a in POOL]
    o=pd.DataFrame(res); o.to_csv(_out+'_conditional2.csv',index=False); print(s1.to_string(index=False)); print(o.to_string(index=False)); c=o[o.kind=='case']; k=o[o.kind=='control']; n=len(c); q2=int(c.said.sum()); q3=int(k.said.sum())
    print(f"Q1 cases {n} (needed 6) | Q2 cases said {q2} of {n} = {q2/max(n,1):.2f} (needed .80) | Q3 controls said {q3} of {len(k)} (needed 0) | GOAL {'MET' if n>=6 and q2/max(n,1)/1>=.80 and q3==0 else 'MISSED'} | for the record: cases with ten words confirmed by two witnesses {int((c.confirmed_by_two>=10).sum())}, controls {int((k.confirmed_by_two>=10).sum())}, controls most candidates {int(k.most_candidates.max())}"); print('DONE')
