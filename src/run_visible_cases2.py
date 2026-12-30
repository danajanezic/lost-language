"""Single-witness claims alone, cases chosen by the lists, another source and region. FROZEN, committed and pushed before running.
Section 193: with cases defined by a first stage against the source itself, single-witness claims found 11 of 14 with no control among
23 lists, but that count was after the fact (the declared rule also had a two-witness part, which flagged two controls). Here the
single-witness rule is tested alone, on another source and other lists.
POOL 22 Nakh-Daghestanian lists, one per language, none used before as a ranked list with these witnesses: Andi, Akhvakh (Northern
  dialect), Bagvalal, Botlikh, Godoberi, Karata, Tindi, Chamalal, Hunzib, Khwarshi (Khwarshi dialect), Bezhta, Tsez (Mokok dialect),
  Archi (variety 1), Budukh, Rutul, Khinalug, Tsakhur, Kryz, Udi, Ingush, Tabasaran (Southern dialect), Dargwa.
STAGE 1 each pool list against Russian itself, known source English. A list is a CASE if the tool claims a layer.
STAGE 2 each case against Komi, Mari, Khanty and Erzya Mordvin one by one (Uralic; unrelated to the pool), known source English, no
  Russian or other Slavic list given. SAID = at least one witness gives a claim. Nothing else.
CONTROLS every pool list against Mapudungun, Yagua, Toba and Guarani one by one, known source English; SAID by the same rule.
CHECKS Q1 at least 8 cases. Q2 at least three quarters of the cases SAID. Q3 no control list SAID. GOAL all three.
Declared: the pool is one family in one region, so its lists share their Russian words and are far from independent cases; a pass
shows the rule on this source and region, added to section 193's, not on 22 separate cases. Mari also holds Turkic and, through Tatar,
Arabic and Persian words, which the pool holds too: a claim with Mari may rest on those and is still a shared layer whose source is
not given. The two-witness count is printed for the record and plays no part.
python run_visible2_cases2.py <ids cldf folder> <out prefix> x x"""
import sys,os; _ids,_out=sys.argv[1:3]
import find_layer as FL
import numpy as np,pandas as pd
if __name__=='__main__':
    I=pd.read_csv(_ids+'/forms.csv',dtype=str,usecols=['Language_ID','Parameter_ID','Form']); il=pd.read_csv(_ids+'/languages.csv',dtype=str); ipar=pd.read_csv(_ids+'/parameters.csv',dtype=str); ip=ipar.set_index('ID').Concepticon_ID; nm=ipar.drop_duplicates('Concepticon_ID').set_index('Concepticon_ID').Concepticon_Gloss
    tmp=os.path.dirname(os.path.abspath(_out))+'/vis2_tmp/'; os.makedirs(tmp,exist_ok=True)
    def lst(name):
        assert (il.Name==name).sum()==1,name; d=I[I.Language_ID==il[il.Name==name].ID.iloc[0]]; fn=tmp+name.replace(' ','_').replace('(','').replace(')','')+'.csv'; pd.DataFrame(dict(form=d.Form,meaning=d.Parameter_ID.map(ip))).dropna().to_csv(fn,index=False); return fn
    POOL=['Andi','Akhvakh (Northern dialect)','Bagvalal','Botlikh','Godoberi','Karata','Tindi','Chamalal','Hunzib','Khwarshi (Khwarshi dialect)','Bezhta','Tsez (Mokok dialect)','Archi (variety 1)','Budukh','Rutul','Khinalug','Tsakhur','Kryz','Udi','Ingush','Tabasaran (Southern dialect)','Dargwa']
    SA=['Komi','Mari','Khanty','Erzya Mordvin']; CA=['Mapudungun','Yagua','Toba','Guaraní']; EN=[lst('English')]; SRC='Russian'
    for x in POOL+SA+CA+[SRC]: lst(x)
    st1=[]
    for a in POOL:
        r=FL.main(lst(a),lst(SRC),EN,tmp+'o',quiet=True); st1.append(dict(ranked=a,z=round(r['z'],1),candidates_against_source=len(r['candidates']),case=bool(r['claimed']))); print('stage1',st1[-1],flush=True)
    s1=pd.DataFrame(st1); s1.to_csv(_out+'_visible2_stage1.csv',index=False); CASES=list(s1[s1.case].ranked)
    def four(a,ws,kind):
        P=[]; single=0; best=0
        for w in ws:
            r=FL.main(lst(a),lst(w),EN,tmp+'o',quiet=True); P.append(r['data'].chance_value.values.astype(float)); single+=int(r['claimed']); best=max(best,len(r['candidates']))
        n=int(((np.array(P)<=.01).sum(0)>=2).sum()); row=dict(kind=kind,ranked=a,single_claims=single,most_candidates=best,confirmed_by_two=n,said=bool(single>0)); print(row,flush=True); return row
    res=[four(a,SA,'case') for a in CASES]+[four(a,CA,'control') for a in POOL]
    o=pd.DataFrame(res); o.to_csv(_out+'_visible2_cases.csv',index=False); print(s1.to_string(index=False)); print(o.to_string(index=False)); c=o[o.kind=='case']; k=o[o.kind=='control']; n=len(c); q2=int(c.said.sum()); q3=int(k.said.sum())
    print(f"Q1 cases {n} (needed 8) | Q2 cases said {q2} of {n} = {q2/max(n,1):.2f} (needed .75) | Q3 controls said {q3} of {len(k)} (needed 0) | GOAL {'MET' if n>=8 and q2/max(n,1)>=.75 and q3==0 else 'MISSED'} | for the record: cases with ten words confirmed by two witnesses {int((c.confirmed_by_two>=10).sum())}, controls {int((k.confirmed_by_two>=10).sum())}, controls most candidates {int(k.most_candidates.max())}"); print('DONE')
