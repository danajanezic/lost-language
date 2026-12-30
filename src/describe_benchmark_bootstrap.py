"""DESCRIPTION, no goal (review issue #90): the benchmark's three rates resampled by recipient language. The 132 pairs come from 33 ranked
languages, four pairs each, so pairs are not independent; here whole ranked languages are drawn with replacement (4,000 draws, seed 0) and the
2.5th and 97.5th percentiles of each rate are reported, for the run without known sources and the run with three.
python describe_benchmark_bootstrap.py <results folder> <out csv>"""
import sys,pandas as pd,numpy as np
R,O=sys.argv[1:3]; rg=np.random.default_rng(0); out=[]
for name,fn in (('no known source (section 158)',R+'/benchmark.csv'),('English, Spanish, Russian known (section 159)',R+'/benchmark2.csv')):
    o=pd.read_csv(fn); langs=sorted(o.ranked.unique()); by={l:o[o.ranked==l] for l in langs}
    def stat(d):
        p=d[d.labelled>=30]; n=d[d.labelled==0]; return p.claimed.mean(), n.claimed.mean(), p.cand_labelled.sum()/max(p.candidates.sum(),1)
    s0=stat(o); B=np.array([stat(pd.concat([by[l] for l in rg.choice(langs,len(langs))])) for _ in range(4000)]); lo,hi=np.nanpercentile(B,2.5,axis=0),np.nanpercentile(B,97.5,axis=0)
    for k,lab in enumerate(('positives claimed','negatives claimed','candidates labelled')): out.append(dict(setting=name,measure=lab,value=round(s0[k],3),low=round(lo[k],3),high=round(hi[k],3)))
r=pd.DataFrame(out); r.to_csv(O,index=False); print(r.to_string(index=False))
