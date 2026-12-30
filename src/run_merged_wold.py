"""Several borrowers in one witness list, checked BY RULE on the labelled database. FROZEN and committed before running.
Section 141 met its goal but its lists could only be read by eye. The world loanword database has loan labels. Here the same recipe on its
WEAK pairs: a ranked language and three witnesses each sharing only 5 to 19 same-source loanwords with it (in that band the detector fired on
23 percent of single pairs, section 82). The donor's own list is not given.
WEAK GROUPS every ranked language with three such witnesses or more in the saved table (22); its first three in table order. Run against each
  witness alone and against the three in one list.
NEGATIVE GROUPS every ranked language with three or more negative pairs sharing no same-source word (27); its first three, in one list.
English is the known source. Claim = detected and ten candidates or more.
CHECKS Q1 the merged list is claimed in at least 60 percent of the weak groups.
       Q2 it is claimed in at least as many weak groups as have ANY of their three single pairs claimed.
       Q3 of the merged candidates in the weak groups, pooled, at least 80 percent carry a loan label.
       Q4 at most 1 of the negative groups is claimed.
GOAL all four. Declared: a witness may itself be a donor of the ranked language where the database holds its list (Indonesian, Mandarin,
Thai, Japanese); the single-pair detector results of the saved table are known, merged runs are not.
python run_merged_wold.py <ids cldf folder> <out prefix> x x     (run where bulk_same_source.csv is)"""
import sys,os; _or=sys.argv[2]; _av=list(sys.argv)
import find_layer as FL
sys.argv=list(_av)
import run_withheld as H
from run_withheld import *
if __name__=='__main__':
    P=pd.read_csv(EXT+'wold/parameters.csv',dtype=str).set_index('ID'); Wall=pd.read_csv(EXT+'wold/forms.csv',dtype=str); Ball=pd.read_csv(EXT+'wold/borrowings.csv',dtype=str)
    d=pd.read_csv('bulk_same_source.csv').drop_duplicates(['ranked','witness']); tmp=os.path.dirname(os.path.abspath(_or))+'/mw_tmp/'; os.makedirs(tmp,exist_ok=True); done={}; LAB={}
    def csv(l):
        if l not in done:
            Wd,_,_=H.words(l,P,Wall,Ball); fn=tmp+l+'.csv'; pd.DataFrame(dict(form=Wd.Form,meaning=Wd.con)).to_csv(fn,index=False); done[l]=fn; LAB[l]={(str(f),str(m)):x for f,m,x in zip(Wd.Form,Wd.con,Wd.label)}
        return done[l]
    def merged(ws,tag):
        fn=tmp+tag+'.csv'; pd.concat([pd.read_csv(csv(x),dtype=str) for x in ws]).drop_duplicates().to_csv(fn,index=False); return fn
    en=csv('English'); out=[]
    def groups(sel):
        g=sel.groupby('ranked',sort=True).witness.apply(list); return [(a,ws[:3]) for a,ws in g.items() if len(ws)>=3]
    def run(a,fw):
        r=FL.main(csv(a),fw,[en],tmp+'o',quiet=True); C=r['data'].iloc[r['candidates']]; lab=[LAB[a].get((str(f),str(m)),'') for f,m in zip(C.form,C.meaning)]; return bool(r['claimed']),round(r['z'],1),len(C),sum(1 for x in lab if x)
    for kind,sel in (('weak',d[(d.same_source>=5)&(d.same_source<=19)]),('negative',d[(d.kind=='negative')&(d.same_source==0)])):
        for n,(a,ws) in enumerate(groups(sel)):
            row=dict(kind=kind,ranked=a,witnesses=' + '.join(ws)); c,z,k,l=run(a,merged(ws,f'{kind}{n}')); row.update(merged_claimed=c,merged_z=z,merged_candidates=k,merged_labelled=l)
            if kind=='weak':
                sg=[run(a,csv(w)) for w in ws]; row.update(single_claimed=sum(x[0] for x in sg),single_candidates='/'.join(str(x[2]) for x in sg),single_z='/'.join(str(x[1]) for x in sg))
            out.append(row); print(row,flush=True)
    o=pd.DataFrame(out); o.to_csv(_or+'_merged_wold.csv',index=False); w=o[o.kind=='weak']; ng=o[o.kind=='negative']; q1=w.merged_claimed.mean(); anys=int((w.single_claimed>0).sum()); q3=w.merged_labelled.sum()/max(w.merged_candidates.sum(),1); q4=int(ng.merged_claimed.sum())
    print(f"Q1 weak groups claimed with the merged list {int(w.merged_claimed.sum())} of {len(w)} = {q1:.3f} (at least .60) | Q2 against {anys} groups with any single pair claimed (single pairs claimed {int(w.single_claimed.sum())} of {3*len(w)}) | Q3 merged candidates with a loan label {int(w.merged_labelled.sum())} of {int(w.merged_candidates.sum())} = {q3:.3f} (at least .80) | Q4 negative groups claimed {q4} of {len(ng)} (at most 1; candidates in all {int(ng.merged_candidates.sum())}) |",'GOAL MET' if q1>=.6 and w.merged_claimed.sum()>=anys and q3>=.8 and q4<=1 else 'GOAL MISSED'); print('DONE')
