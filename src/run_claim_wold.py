"""The claim rule (detected AND ten candidates or more, section 136) on another kind of data: the world loanword database's pairs, through the
tool itself. FROZEN and committed before running.
Section 136 tested the rule on one kind of negative (Siberian Uralic lists). Here: the saved table of 658 pairs (bulk_same_source.csv).
NEGATIVES the 201 pairs filed as negative (unrelated languages, no recorded common layer) that also share no same-source loanword by rule.
POSITIVES the 79 pairs with 20 same-source shared words or more.
Each pair goes through find_layer.main as a user would run it, English as the known source, no --more.
CHECKS Q1 negatives claimed: at most 2 percent (4 of 201).
       Q2 positives claimed: at least 70 percent.
GOAL both. NOT BLIND IN PART: an earlier detector was run on all these pairs (it fired on 3 of the 201 and on 73 of the 79), and section 83
found that 72 percent of the 79 listed ten words or more under the list of that time. Never seen: the candidate lists of the negatives, and the
rule's outcome on either group.
python run_claim_wold.py <ids cldf folder> <out prefix> <shard 0 or 1, or 'sum'> x     (run where bulk_same_source.csv is)"""
import sys,os; _or=sys.argv[2]; _sh=sys.argv[3]; _av=list(sys.argv)
import find_layer as FL
sys.argv=list(_av)
import run_withheld as H
from run_withheld import *
if __name__=='__main__':
    if _sh=='sum':
        o=pd.concat([pd.read_csv(f'{_or}_claim_wold_{k}.csv') for k in (0,1)]); o.to_csv(_or+'_claim_wold.csv',index=False); n=o[o.group=='negative']; p=o[o.group=='positive']; q1=n.claimed.mean(); q2=p.claimed.mean()
        print(f"Q1 negatives claimed {int(n.claimed.sum())} of {len(n)} = {q1:.3f} (at most .02; detector alone {int(n.detected.sum())}) | Q2 positives claimed {int(p.claimed.sum())} of {len(p)} = {q2:.3f} (at least .70; detector alone {int(p.detected.sum())}) |",'GOAL MET' if q1<=.02 and q2>=.70 else 'GOAL MISSED'); print(n[n.detected|(n.candidates>=10)].to_string(index=False)); print('DONE'); sys.exit()
    P=pd.read_csv(EXT+'wold/parameters.csv',dtype=str).set_index('ID'); Wall=pd.read_csv(EXT+'wold/forms.csv',dtype=str); Ball=pd.read_csv(EXT+'wold/borrowings.csv',dtype=str)
    d=pd.read_csv('bulk_same_source.csv').drop_duplicates(['ranked','witness']); d['group']=np.where(d.same_source>=20,'positive',np.where((d.kind=='negative')&(d.same_source==0),'negative','')); d=d[d.group!=''].reset_index(drop=True); d=d.iloc[int(_sh)::2]
    tmp=os.path.dirname(os.path.abspath(_or))+f'/claim_tmp{_sh}/'; os.makedirs(tmp,exist_ok=True); done={}
    def csv(l):
        if l not in done:
            Wd,_,_=H.words(l,P,Wall,Ball); fn=tmp+l+'.csv'; pd.DataFrame(dict(form=Wd.Form,meaning=Wd.con)).to_csv(fn,index=False); done[l]=fn
        return done[l]
    en=csv('English'); out=[]
    for g,a,b in zip(d.group,d.ranked,d.witness):
        r=FL.main(csv(a),csv(b),[en],tmp+'o',quiet=True); out.append(dict(group=g,ranked=a,witness=b,z=round(r['z'],1),detected=bool(r['detected']),candidates=len(r['candidates']),claimed=bool(r['claimed']))); print(out[-1],flush=True); pd.DataFrame(out).to_csv(f'{_or}_claim_wold_{_sh}.csv',index=False)
    print('DONE')
