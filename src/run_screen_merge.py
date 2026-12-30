"""Screen the witnesses, then merge those that show something. FROZEN and committed before running.
Section 143: three weak witnesses in one list were claimed in 8 of 22 groups; a witness that does not carry the source hides what another
shows. Remedy tried here, in two steps a user can follow without knowing the source:
  1 run the ranked language against each available witness alone;
  2 keep the witnesses whose run reaches 3 deviations (well under the detector's bar of 5), put those into one list and run once more. With one
    witness kept, its own run stands; with none, nothing is claimed.
Claim = detected and ten candidates or more on that final run.
WEAK GROUPS as in section 143, but with up to eight weak witnesses (5 to 19 same-source words each) per ranked language, in table order.
NEGATIVE GROUPS the 27 ranked languages with three or more negative pairs sharing nothing; up to eight witnesses each. This is the safety check
  that matters: choosing witnesses by their own score and testing on the same words could manufacture a layer from chance.
CHECKS Q1 at least 60 percent of the weak groups claimed. Q2 at most 1 negative group claimed. Q3 pooled candidates of the weak groups at
least 80 percent labelled loans. GOAL all three.
Not blind in part: the single-pair scores of the first three witnesses of each weak group were seen in section 143 (by them, roughly half the
groups would keep two witnesses or more). The procedure, the further witnesses and every negative run are new.
python run_screen_merge.py <ids cldf folder> <out prefix> x x     (run where bulk_same_source.csv is)"""
import sys,os; _or=sys.argv[2]; _av=list(sys.argv)
import find_layer as FL
sys.argv=list(_av)
import run_withheld as H
from run_withheld import *
if __name__=='__main__':
    P=pd.read_csv(EXT+'wold/parameters.csv',dtype=str).set_index('ID'); Wall=pd.read_csv(EXT+'wold/forms.csv',dtype=str); Ball=pd.read_csv(EXT+'wold/borrowings.csv',dtype=str)
    d=pd.read_csv('bulk_same_source.csv').drop_duplicates(['ranked','witness']); tmp=os.path.dirname(os.path.abspath(_or))+'/sm_tmp/'; os.makedirs(tmp,exist_ok=True); done={}; LAB={}
    def csv(l):
        if l not in done:
            Wd,_,_=H.words(l,P,Wall,Ball); fn=tmp+l+'.csv'; pd.DataFrame(dict(form=Wd.Form,meaning=Wd.con)).to_csv(fn,index=False); done[l]=fn; LAB[l]={(str(f),str(m)):x for f,m,x in zip(Wd.Form,Wd.con,Wd.label)}
        return done[l]
    def merged(ws,tag):
        fn=tmp+tag+'.csv'; pd.concat([pd.read_csv(csv(x),dtype=str) for x in ws]).drop_duplicates().to_csv(fn,index=False); return fn
    en=csv('English'); out=[]
    def groups(sel):
        g=sel.groupby('ranked',sort=True).witness.apply(list); return [(a,ws[:8]) for a,ws in g.items() if len(ws)>=3]
    def run(a,fw):
        r=FL.main(csv(a),fw,[en],tmp+'o',quiet=True); C=r['data'].iloc[r['candidates']]; lab=[LAB[a].get((str(f),str(m)),'') for f,m in zip(C.form,C.meaning)]; return bool(r['claimed']),round(r['z'],1),len(C),sum(1 for x in lab if x)
    for kind,sel in (('weak',d[(d.same_source>=5)&(d.same_source<=19)]),('negative',d[(d.kind=='negative')&(d.same_source==0)])):
        for n,(a,ws) in enumerate(groups(sel)):
            sg=[run(a,csv(w)) for w in ws]; kept=[w for w,x in zip(ws,sg) if x[1]>=3]; row=dict(kind=kind,ranked=a,witnesses=len(ws),kept=' + '.join(kept),single_claimed=sum(x[0] for x in sg),single_z='/'.join(str(x[1]) for x in sg))
            if len(kept)>=2: c,z,k,l=run(a,merged(kept,f'{kind}{n}'))
            elif len(kept)==1: c,z,k,l=sg[ws.index(kept[0])]
            else: c,z,k,l=False,float('nan'),0,0
            row.update(claimed=c,z=z,candidates=k,labelled=l); out.append(row); print(row,flush=True)
    o=pd.DataFrame(out); o.to_csv(_or+'_screen_merge.csv',index=False); w=o[o.kind=='weak']; ng=o[o.kind=='negative']; q1=w.claimed.mean(); q3=w.labelled.sum()/max(w.candidates.sum(),1); q4=int(ng.claimed.sum())
    print(f"Q1 weak groups claimed {int(w.claimed.sum())} of {len(w)} = {q1:.3f} (at least .60; groups with any single pair claimed {int((w.single_claimed>0).sum())}) | Q2 negative groups claimed {q4} of {len(ng)} (at most 1; groups with a witness kept {int((ng.kept!='').sum())}, candidates in all {int(ng.candidates.sum())}) | Q3 candidates with a loan label {int(w.labelled.sum())} of {int(w.candidates.sum())} = {q3:.3f} (at least .80) |",'GOAL MET' if q1>=.6 and q4<=1 and q3>=.8 else 'GOAL MISSED'); print('DONE')
