"""Is the better of two scores still calibrated? End-to-end refits under permutation (review issue #70). FROZEN and committed before running.
With --more the tool ranks candidates by the stronger of two chance values (general table, seeded table). Its internal shuffles re-score under
both tables but do not learn the seeded table again. Here the whole procedure is repeated from scratch on shuffled data: for the first 20 of the 79
pairs of section 89 (file order), the witness's meanings are shuffled (seeds 1 to 10; section 112 used seed 0 once on all 79 pairs) and
find_layer.py is run with --more and English as known source, so that the strict list, the seeding and the candidate cut are all redone.
CHECKS Q1 at most 15 percent of the 200 shuffled runs give any candidate (plain tool, section 88: 8 percent).
       Q2 mean candidates per shuffled run at most 0.3 (section 88: 0.09).
GOAL: both. Also reported: how many shuffled runs seeded at all (a strict list of ten or more), and the real runs' candidate counts for the same pairs.
python run_calib3.py <ids cldf folder> <out prefix> x x     (run where bulk_same_source.csv is)"""
import sys,os; _or=sys.argv[2]; _av=list(sys.argv)
import find_layer as FL
sys.argv=list(_av)
import run_withheld as H
from run_withheld import *
if __name__=='__main__':
    P=pd.read_csv(EXT+'wold/parameters.csv',dtype=str).set_index('ID'); Wall=pd.read_csv(EXT+'wold/forms.csv',dtype=str); Ball=pd.read_csv(EXT+'wold/borrowings.csv',dtype=str)
    d=pd.read_csv('bulk_same_source.csv'); d=d[d.same_source>=20].drop_duplicates(['ranked','witness']).head(20); tmp=os.path.dirname(os.path.abspath(_or))+'/calib3_tmp/'; os.makedirs(tmp,exist_ok=True); done={}
    def csv(l):
        if l not in done:
            Wd,_,_=H.words(l,P,Wall,Ball); fn=tmp+l+'.csv'; pd.DataFrame(dict(form=Wd.Form,meaning=Wd.con)).to_csv(fn,index=False); done[l]=fn
        return done[l]
    en=csv('English'); out=[]
    for a,b in zip(d.ranked,d.witness):
        fa,fb=csv(a),csv(b); r=FL.main(fa,fb,[en],tmp+'o',quiet=True,more=True); row=dict(ranked=a,witness=b,real=len(r['candidates'])); x0=pd.read_csv(fb,dtype=str)
        for s in range(1,11):
            x=x0.copy(); x['meaning']=x0.meaning.values[np.random.default_rng(s).permutation(len(x0))]; fs=tmp+'shuf.csv'; x.to_csv(fs,index=False); rs=FL.main(fa,fs,[en],tmp+'o',quiet=True,more=True); row[f's{s}']=len(rs['candidates']); row[f'seeded{s}']=int(rs['data'].chance_value_seeded.notna().any())
        out.append(row); print(row,flush=True)
    o=pd.DataFrame(out); o.to_csv(_or+'_calib3.csv',index=False); S=o[[f's{s}' for s in range(1,11)]].values; q1=(S>0).mean(); q2=S.mean(); sd=o[[f'seeded{s}' for s in range(1,11)]].values.sum()
    print(f"Q1 shuffled runs with any candidate {int((S>0).sum())} of {S.size} = {q1:.3f} (at most .15) | Q2 mean candidates per shuffled run {q2:.3f} (at most .3; highest {int(S.max())}) | shuffled runs that seeded {int(sd)} | real candidates, mean {o.real.mean():.1f} |",'GOAL MET' if q1<=.15 and q2<=.3 else 'GOAL MISSED'); print('DONE')
