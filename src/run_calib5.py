"""The planted layer recounted by exact row (review issue #74). FROZEN and committed before running.
Section 129 credited every listed row whose MEANING was planted. The witness word is made from the first ranked form of that meaning only, so a
synonym of it on the list was credited without being the planted word (the reviewer: three runs exceed 40 hits of 40; on nine runs counting
generating forms only moves the other share from 25 of 378 to 38 of 378). Same design, same pairs and seeds as run_calib4.py; counting changed:
a candidate is a GENERATING ROW only if its meaning is planted and its form is the form the witness word was made from. Everything else on
the list is "other", synonyms of planted meanings included. Reported apart: planted meanings found (each once), synonym rows, off-meaning rows.
CHECKS as in section 129 with the stricter count:
  Q1 with --more, candidates that are not generating rows are at most 10 percent of all candidates, pooled.
  Q2 with --more there are at most 1.5 times as many such candidates as plain, plus five.
GOAL both. Not blind: section 129's totals and the reviewer's nine-run recount (10.05 percent) are known; the full 60 by this count are not.
python run_calib5.py <ids cldf folder> <out prefix> x x     (run where bulk_same_source.csv is)"""
import sys,os; _or=sys.argv[2]; _av=list(sys.argv)
import find_layer as FL
sys.argv=list(_av)
import run_withheld as H
from run_withheld import *
if __name__=='__main__':
    P=pd.read_csv(EXT+'wold/parameters.csv',dtype=str).set_index('ID'); Wall=pd.read_csv(EXT+'wold/forms.csv',dtype=str); Ball=pd.read_csv(EXT+'wold/borrowings.csv',dtype=str)
    d=pd.read_csv('bulk_same_source.csv'); d=d[d.same_source>=20].drop_duplicates(['ranked','witness']).head(20); tmp=os.path.dirname(os.path.abspath(_or))+'/calib5_tmp/'; os.makedirs(tmp,exist_ok=True); done={}
    def csv(l):
        if l not in done:
            Wd,_,_=H.words(l,P,Wall,Ball); fn=tmp+l+'.csv'; pd.DataFrame(dict(form=Wd.Form,meaning=Wd.con)).to_csv(fn,index=False); done[l]=fn
        return done[l]
    en=csv('English'); out=[]; chg=lambda w: str(w).replace('p','b').replace('s','ʃ').replace('l','r')
    for a,b in zip(d.ranked,d.witness):
        fa,fb=csv(a),csv(b); A0=pd.read_csv(fa,dtype=str); B0=pd.read_csv(fb,dtype=str)
        for s in (1,2,3):
            rg=np.random.default_rng(s); x=B0.copy(); x['meaning']=B0.meaning.values[rg.permutation(len(B0))]; both=sorted(set(A0.meaning)&set(x.meaning)); pl=set(rg.choice(both,40,replace=False)); first=A0.drop_duplicates('meaning').set_index('meaning').form
            x=pd.concat([x[~x.meaning.isin(pl)],pd.DataFrame(dict(form=[chg(first[m]) for m in sorted(pl)],meaning=sorted(pl)))],ignore_index=True); fs=tmp+'planted.csv'; x.to_csv(fs,index=False); row=dict(ranked=a,witness=b,seed=s)
            for name,more in (('plain',False),('seeded',True)):
                r=FL.main(fa,fs,[en],tmp+'o',quiet=True,more=more); C=r['data'].iloc[r['candidates']]; isp=C.meaning.astype(str).isin(pl); gen=np.array([m in pl and f==first[m] for f,m in zip(C.form.astype(str),C.meaning.astype(str))],bool); row[name+'_listed']=len(C); row[name+'_credited_by_meaning']=int(isp.sum()); row[name+'_generating_rows']=int(gen.sum()); row[name+'_meanings_found']=int(C.meaning.astype(str)[gen].nunique()); row[name+'_synonym_rows']=int((isp&~gen).sum()); row[name+'_other']=int((~gen).sum())
                if more: row['started']=int(r['data'].chance_value_seeded.notna().any())
            out.append(row); print(row,flush=True)
    o=pd.DataFrame(out); o.to_csv(_or+'_calib5.csv',index=False); T=o.sum(numeric_only=True); q1=T.seeded_other/max(T.seeded_listed,1); lim=1.5*T.plain_other+5
    print(f"Q1 seeded candidates that are not a generating row {int(T.seeded_other)} of {int(T.seeded_listed)} = {q1:.3f} (at most .10) | Q2 the same count seeded {int(T.seeded_other)} against plain {int(T.plain_other)} (limit {lim:.0f}) | planted meanings found, plain {int(T.plain_meanings_found)}, seeded {int(T.seeded_meanings_found)} of {40*len(o)} | synonym rows of planted meanings on the list, plain {int(T.plain_synonym_rows)}, seeded {int(T.seeded_synonym_rows)} | off-meaning rows, plain {int(T.plain_listed-T.plain_credited_by_meaning)}, seeded {int(T.seeded_listed-T.seeded_credited_by_meaning)} | seeding started in {int(o.started.sum())} of {len(o)} runs |",'GOAL MET' if q1<=.10 and T.seeded_other<=lim else 'GOAL MISSED'); print('DONE')
