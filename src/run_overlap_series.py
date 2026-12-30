"""The overlap rule in the other collection, on unseen pairs. FROZEN, committed and pushed before running.
Section 208: in the labelled database a claim follows from the number of meanings under which both lists hold a same-source loan. The
series' lists carry no labels. Stand-in: OVERLAP-S of a pair = the number of meanings under which each list's word is a candidate
against Spanish itself (results/dev_overlap_series_meanings.csv, from dev_overlap_series.py; Spanish as the other list, English known).
Development on the 60 pairs of sections 196 and 197 (Spanish withheld; one direction each): "claimed if and only if OVERLAP-S is 6 or
more" agrees with 51 of 60; at 10 or more 16 of 17 are claimed; at 2 or less none of 12.
TEST 50 ordered pairs drawn with a fixed seed among the 20 lists of that pool, different families, not among those 60 in either
  direction; Spanish withheld, known source English, one run each. OVERLAP-S is read from the saved file, fixed before the run.
CHECKS Q1 at least 80 percent of the pairs agree with "claimed if and only if OVERLAP-S is 6 or more".
  Q2 of the pairs at 10 or more at least 80 percent are claimed. Q3 of the pairs at 2 or less at most 5 percent are claimed. GOAL all.
Declared: the lists are the same 20; the pairs are new; the threshold was fitted on 60 pairs and is smaller than section 208's 30
because the stand-in counts only words strong enough to be candidates, not every labelled loan.
python run_overlap_series.py <ids cldf folder> <out prefix> <results folder> x"""
import sys,os,itertools; _ids,_out,_res=sys.argv[1:4]
import find_layer as FL
import numpy as np,pandas as pd
if __name__=='__main__':
    I=pd.read_csv(_ids+'/forms.csv',dtype=str,usecols=['Language_ID','Parameter_ID','Form']); il=pd.read_csv(_ids+'/languages.csv',dtype=str); ip=pd.read_csv(_ids+'/parameters.csv',dtype=str).set_index('ID').Concepticon_ID
    tmp=os.path.dirname(os.path.abspath(_out))+'/ovs2_tmp/'; os.makedirs(tmp,exist_ok=True)
    def lst(name):
        assert (il.Name==name).sum()==1,name; d=I[I.Language_ID==il[il.Name==name].ID.iloc[0]]; fn=tmp+name.replace(' ','_').replace('(','').replace(')','')+'.csv'; pd.DataFrame(dict(form=d.Form,meaning=d.Parameter_ID.map(ip))).dropna().to_csv(fn,index=False); return fn
    mm=pd.read_csv(_res+'/dev_overlap_series_meanings.csv',dtype=str); M={n:set(g.meaning) for n,g in mm.groupby('list')}; old=pd.read_csv(_res+'/dev_overlap_series.csv'); seen={frozenset(x) for x in zip(old.ranked,old.witness)}
    names=sorted(set(old.ranked)|set(old.witness)); fam=il.set_index('Name').Family.to_dict()
    cand=[(a,b) for a,b in itertools.permutations(names,2) if fam[a]!=fam[b] and frozenset((a,b)) not in seen]
    rng=np.random.default_rng(20270106); pick=[]; got=set()
    for i in rng.permutation(len(cand)):
        a,b=cand[i]
        if frozenset((a,b)) in got: continue
        pick.append((a,b)); got.add(frozenset((a,b)))
        if len(pick)==50: break
    print('unseen unordered pairs',len({frozenset(x) for x in cand}),'| drawn',len(pick),flush=True); EN=[lst('English')]; out=[]
    for a,b in pick:
        v=len(M.get(a,set())&M.get(b,set())); r=FL.main(lst(a),lst(b),EN,tmp+'o',quiet=True); out.append(dict(ranked=a,witness=b,overlap_s=v,z=round(r['z'],1),candidates=len(r['candidates']),claimed=bool(r['claimed']),rule=v>=6)); print(out[-1],flush=True)
    o=pd.DataFrame(out); o.to_csv(_out+'_overlap_series.csv',index=False); print(o.sort_values('overlap_s').to_string(index=False)); h=o[o.overlap_s>=10]; l=o[o.overlap_s<=2]; acc=(o.rule==o.claimed).mean()
    q2=h.claimed.mean() if len(h) else float('nan'); q3=l.claimed.mean() if len(l) else float('nan')
    print(f"Q1 agree {int((o.rule==o.claimed).sum())} of {len(o)} = {acc:.2f} (needed .80) | Q2 at 10 or more: {int(h.claimed.sum())} of {len(h)} (needed .80) | Q3 at 2 or less: {int(l.claimed.sum())} of {len(l)} (at most .05) | GOAL {'MET' if acc>=.8 and (len(h)==0 or q2>=.8) and (len(l)==0 or q3<=.05) and len(h)>0 and len(l)>0 else 'MISSED'}"); print('DONE')
