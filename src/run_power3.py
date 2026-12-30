"""How much ageing can a planted layer of loans take before a short list no longer shows it? (issue #40) FROZEN and committed before running.
Section 22 planted fresh Arabic loans into long lists. The single-pair tests from section 27 on use a short marked list against a long one, and real
old loans have changed since they were borrowed. This run measures detection for that case.
  short list A  100 Basque words drawn at random; long list B  the Japanese list. No contact between them is known.
  planted       k meanings get an Arabic loan: in A the word as Swahili has it, in B the word as Hausa has it (two real, separate adaptations)
  ageing        s sound changes, drawn separately for A and for B from twelve common ones (p>f, k>h, s>h, ti>si, b>w, final vowel lost, e>i, o>u, d>r,
                g>k, l>r, h lost), applied to the planted words; and a share q of the planted meanings is lost on the B side (word gone or its meaning
                moved, which for this test is the same thing)
  rule          as in sections 46 and 49: A's evidence against B (median of three draws of 80 percent of the meanings) must be above that of all 40
                random 100-word Basque lists. The 40 random lists are scored once per trial against B without planted words.
  grid          k = 5, 10, 20; s = 0, 2, 4, 6; q = 0, 0.5; and k = 0; five trials each
GOAL nothing planted: detected in at most 1 of 5 trials.  REPORTED: detections out of 5 for every cell of the grid.
python run_power3.py <ids cldf folder> <out prefix> x x"""
import sys; _o=sys.argv[2]
import run_standins as T
from run_standins import Q,C,R2,R1,A as _A
import re,itertools,numpy as np,pandas as pd,multiprocessing as mp, realdata as D
from paths import EXT
M='free'; RULES=[('p','f'),('k','h'),('s','h'),('ti','si'),('b','w'),('$V',''),('e','i'),('o','u'),('d','r'),('ɡ','k'),('l','r'),('h','')]
def age(w,rules):
    for a,b in rules: w=re.sub('[aeiou]$','',w) if a=='$V' and len(w)>3 else w if a=='$V' else w.replace(a,b)
    return w
if __name__=='__main__':
    R2.TAB[M]=R2.train_table(T.MODEL[M]); R2.rates(); R2.LM[M]=R2.train_links(M,T.MODEL[M]); R2.RAW.clear(); f=R1.F[~R1.F.kind.isin(T.DROP)]; R2.RATE=f.assign(l=(f.kind!='native')*1.).groupby(['con','Language_ID']).l.mean().unstack(); R2.LG.clear()
    F=T.words()[['l','con','mean','Form']]; P=pd.read_csv(EXT+'wold/parameters.csv',dtype=str); La=F[F.l=='Basque']; Lb=F[F.l=='Japanese']; assert len(La)>500 and len(Lb)>500
    Wd=pd.read_csv(EXT+'wold/forms.csv',dtype=str); B=pd.read_csv(EXT+'wold/borrowings.csv',dtype=str); B=B[(B.Source_relation=='immediate')&B.Source_languoid.fillna('').str.contains('Arabic')]; Wd=Wd[Wd.ID.isin(B.Target_Form_ID)&Wd.Segments.notna()&Wd.Language_ID.isin(['Swahili','Hausa'])]; Wd['con']=Wd.Parameter_ID.map(P.set_index('ID').Concepticon_ID); Wd=Wd.dropna(subset=['con']); Wd['w']=[''.join(D.segs(s)) for s in Wd.Segments]
    S=Wd[Wd.Language_ID=='Swahili'].drop_duplicates('con').set_index('con').w.to_dict(); H=Wd[Wd.Language_ID=='Hausa'].drop_duplicates('con').set_index('con').w.to_dict(); pool=sorted(set(S)&set(H)&set(Lb.con)); print('meanings with an Arabic loan in both Swahili and Hausa and a Japanese word:',len(pool),flush=True)
    r=np.random.default_rng(52); words=sorted(set(La.Form)); cons=sorted(set(La.con)|set(Lb.con)); add=[]; need=[]; J=[]; GRID=[(0,0,0.)]+[(k,s,q) for k in (5,10,20) for s in (0,2,4,6) for q in (0.,.5)]
    for t in range(5):
        keeps=[set(r.choice(cons,int(.8*len(cons)),replace=False)) for d in range(3)]; base=La[La.Form.isin(set(r.choice(words,100,replace=False)))]; ch20=[str(x) for x in r.choice(pool,20,replace=False)]; ra=[RULES[i] for i in r.permutation(12)[:6]]; rb=[RULES[i] for i in r.permutation(12)[:6]]; lost=set(r.choice(ch20,10,replace=False)); nulls=[La[La.Form.isin(set(r.choice(words,100,replace=False)))] for i in range(40)]
        for d,keep in enumerate(keeps):
            add.append(Lb[Lb.con.isin(keep)].assign(l=f'B{t}.base@{d}'))
            for i,x in enumerate(nulls): add.append(x[x.con.isin(keep)].assign(l=f'N{t}.{i}@{d}')); need.append(tuple(sorted((f'N{t}.{i}@{d}',f'B{t}.base@{d}'))))
            for k,s,q in GRID:
                ch=ch20[:k]; inb=[c for c in ch if not (q and c in lost)]; tag=f'{t}.{k}.{s}.{q}@{d}'
                a=pd.concat([base[~base.con.isin(ch)],pd.DataFrame(dict(l='x',con=ch,mean='planted',Form=[age(S[c],ra[:s]) for c in ch]))]) if k else base; b=pd.concat([Lb[~Lb.con.isin(inb)],pd.DataFrame(dict(l='x',con=inb,mean='planted',Form=[age(H[c],rb[:s]) for c in inb]))]) if k else Lb
                add.append(a[a.con.isin(keep)].assign(l='A'+tag)); add.append(b[b.con.isin(keep)].assign(l='B'+tag)); need.append(tuple(sorted(('A'+tag,'B'+tag))))
        J+=[(t,k,s,q) for k,s,q in GRID]
    C.F=pd.concat(add,ignore_index=True)[['l','con','mean','Form']]; R2.LG.clear()
    for l in sorted(set(C.F.l)): T.FA[l]='x'+l[0]; C.lang(l)
    print(len(need),'pair scores',flush=True)
    with mp.get_context('fork').Pool(2) as q_: Z=dict(zip(need,q_.imap(T.pair,[(M,)+n for n in need],chunksize=8)))
    z=lambda x,y:Z[tuple(sorted((x,y)))]; rows=[]
    for t,k,s,q in J:
        e=float(np.median([z(f'A{t}.{k}.{s}.{q}@{d}',f'B{t}.{k}.{s}.{q}@{d}') for d in range(3)])); nl=np.array([np.median([z(f'N{t}.{i}@{d}',f'B{t}.base@{d}') for d in range(3)]) for i in range(40)]); rows.append(dict(trial=t,planted=k,sound_changes=s,lost_share=q,evidence=round(e,2),random_max=round(float(nl.max()),2),detected=bool(e>nl.max())))
    R=pd.DataFrame(rows); R.to_csv(_o+'_trials.csv',index=False); print(R.groupby(['planted','lost_share','sound_changes']).agg(detected=('detected','sum'),evidence=('evidence','median')).unstack().to_string()); print('random_max per trial',R.groupby('trial').random_max.first().to_dict())
