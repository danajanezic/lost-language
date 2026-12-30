"""An absent source seen through FOUR other borrowers pooled into one witness list. FROZEN, committed and pushed before running.
Section 188: a pair shows only the words both lists hold under the same meaning, and single pairs often hold too few (3 of 8 claimed).
Pooling several unrelated borrowers into one witness list gives the ranked list more chances to find its loans' counterparts; the chance
values are computed against the pooled list, so the larger list also raises what chance gives. Section 141 pooled the other way with
different cases and found no gain over the best single run (section 160); here the cases are ones where singles are expected to fail.
CASES (ranked; absent source; pooled witness; known sources)
  Aymara, Shipibo-Conibo, Wichi, Aguaruna, Movima; Spanish; Mapudungun + Yagua + Toba + Guarani; English.
  Khanty, Nenets, Selkup; Russian; Chechen + Lak + Avar + Kumyk; English and Spanish.
  No witness is related to its ranked list. Each case is also run against each of its four witnesses alone.
CONTROLS the same eight ranked lists against the OTHER pool (the five of South America against the four of the Caucasus, the three of
  Siberia against the four of South America), known source English only.
Claim = the tool's rule (section 185).
CHECKS Q1 at least 6 of the 8 cases claimed with the pooled witness. Q2 no control claimed. GOAL both.
REPORTED, not part of the goal: how many cases any single witness claims, and how many the pool claims that no single one does.
Declared: three single pairs are known from section 188 (Khanty with Chechen 5 candidates, Nenets with Lak 0, Selkup with Avar 3); the
pooled runs are all new. A pooled claim says the ranked list shares a layer with the pool, not with any one member.
python run_pooled_witness.py <ids cldf folder> <out prefix> x x"""
import sys,os; _ids,_out=sys.argv[1:3]
import find_layer as FL
import numpy as np,pandas as pd
if __name__=='__main__':
    I=pd.read_csv(_ids+'/forms.csv',dtype=str,usecols=['Language_ID','Parameter_ID','Form']); il=pd.read_csv(_ids+'/languages.csv',dtype=str); ipar=pd.read_csv(_ids+'/parameters.csv',dtype=str); ip=ipar.set_index('ID').Concepticon_ID; nm=ipar.drop_duplicates('Concepticon_ID').set_index('Concepticon_ID').Concepticon_Gloss
    tmp=os.path.dirname(os.path.abspath(_out))+'/pool_tmp/'; os.makedirs(tmp,exist_ok=True); out=[]; rows=[]
    def frame(name):
        assert (il.Name==name).sum()==1,name; d=I[I.Language_ID==il[il.Name==name].ID.iloc[0]]; return pd.DataFrame(dict(form=d.Form,meaning=d.Parameter_ID.map(ip))).dropna()
    def lst(names,tag=None):
        names=[names] if isinstance(names,str) else list(names); fn=tmp+(tag or names[0]).replace(' ','_')+'.csv'; pd.concat([frame(n) for n in names]).to_csv(fn,index=False); return fn
    SA=['Mapudungun','Yagua','Toba','Guaraní']; CA=['Chechen','Lak','Avar','Kumyk']
    G1=['Aymara','Shipibo-Conibo','Wichí','Aguaruna','Movima']; G2=['Khanty','Nenets','Selkup']
    EN=[lst('English')]; ES=[lst('English'),lst('Spanish')]
    RUNS=[]
    for a in G1: RUNS+=[('case',a,'pool',SA,EN)]+[('single',a,w,[w],EN) for w in SA]
    for a in G2: RUNS+=[('case',a,'pool',CA,ES)]+[('single',a,w,[w],ES) for w in CA]
    for a in G1: RUNS+=[('control',a,'pool',CA,EN)]
    for a in G2: RUNS+=[('control',a,'pool',SA,EN)]
    for kind,a,wn,ws,KN in RUNS:
        r=FL.main(lst(a),lst(ws,tag=('pool_'+ws[0]) if wn=='pool' else None),KN,tmp+'o',quiet=True); D=r['data']; C=D.iloc[r['candidates']]
        out.append(dict(kind=kind,ranked=a,witness='+'.join(ws),z=round(r['z'],1),candidates=len(C),claimed=bool(r['claimed']),claimed_strict=bool(r['claimed_strict']))); print(out[-1],flush=True)
        if wn=='pool':
            for _,c in C.iterrows(): rows.append(dict(kind=kind,ranked=a,form=c.form,meaning=nm.get(str(c.meaning),c.meaning),counterpart=c.counterpart,chance_value=c.chance_value))
    o=pd.DataFrame(out); o.to_csv(_out+'_pooled_witness.csv',index=False); pd.DataFrame(rows).to_csv(_out+'_pooled_witness_candidates.csv',index=False)
    print(o[o.kind!='single'].to_string(index=False)); s=o[o.kind=='single'].groupby('ranked',sort=False).agg(singles_claimed=('claimed','sum'),most_candidates=('candidates','max')); print(s.to_string())
    c=o[o.kind=='case'].set_index('ranked').claimed; q1=int(c.sum()); q2=int(o[o.kind=='control'].claimed.sum()); anys=int((s.singles_claimed>0).sum()); only=int((c&(s.singles_claimed==0).reindex(c.index)).sum())
    print(f"Q1 pooled cases claimed {q1} of 8 (needed 6) | Q2 controls claimed {q2} of 8 (needed 0) | GOAL {'MET' if q1>=6 and q2==0 else 'MISSED'} | reported: claimed by any single witness {anys} of 8; claimed by the pool only {only}"); print('DONE')
