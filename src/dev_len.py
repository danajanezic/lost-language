"""DEVELOPMENT look, no goal: a length-matched chance value. Section 156 showed that word length ties meanings together across languages and
inflates the detector. The same tie sits in every word's chance value: a two-sound word against a two-sound counterpart is compared with the
witness's words of all lengths, most of them longer and so less alike, and looks better than chance (the pairs mah with ma, ti with tu of
section 150). find_layer_len.py compares it only with witness words about as long as the counterpart. Here both versions on ten labelled pairs
with a shared layer (the first ten of the 79) and ten negative pairs of the loanword database, English known: candidates, how many carry a loan
label, deviations.
python dev_len.py <ids cldf folder> <out prefix> x x     (run where bulk_same_source.csv is)"""
import sys,os; _or=sys.argv[2]; _av=list(sys.argv)
import find_layer as FL
sys.argv=list(_av)
import find_layer_len as FN
sys.argv=list(_av)
import run_withheld as H
from run_withheld import *
if __name__=='__main__':
    P=pd.read_csv(EXT+'wold/parameters.csv',dtype=str).set_index('ID'); Wall=pd.read_csv(EXT+'wold/forms.csv',dtype=str); Ball=pd.read_csv(EXT+'wold/borrowings.csv',dtype=str)
    d=pd.read_csv('bulk_same_source.csv').drop_duplicates(['ranked','witness']); tmp=os.path.dirname(os.path.abspath(_or))+'/devlen_tmp/'; os.makedirs(tmp,exist_ok=True); done={}; LAB={}
    def csv(l):
        if l not in done:
            Wd,_,_=H.words(l,P,Wall,Ball); fn=tmp+l+'.csv'; pd.DataFrame(dict(form=Wd.Form,meaning=Wd.con)).to_csv(fn,index=False); done[l]=fn; LAB[l]={(str(f),str(m)):x for f,m,x in zip(Wd.Form,Wd.con,Wd.label)}
        return done[l]
    en=csv('English'); tot=collections.Counter()
    for kind,sel in (('layer',d[d.same_source>=20].head(10)),('negative',d[(d.kind=='negative')&(d.same_source==0)].iloc[::20].head(10))):
        for a,b in zip(sel.ranked,sel.witness):
            row=f'{kind:8s} {a:16s} {b:16s}'
            for name,M_ in (('plain',FL),('by length',FN)):
                r=M_.main(csv(a),csv(b),[en],tmp+'o',quiet=True); C=r['data'].iloc[r['candidates']]; lab=sum(1 for f,m in zip(C.form,C.meaning) if LAB[a].get((str(f),str(m)),'')); row+=f" | {name}: {r['z']:5.1f} sd, {len(C):3d} candidates, {lab:3d} labelled"; tot[(kind,name,'c')]+=len(C); tot[(kind,name,'l')]+=lab; tot[(kind,name,'d')]+=int(r['detected'])
            print(row,flush=True)
    for k in ('layer','negative'):
        for nme in ('plain','by length'): print(k,nme,'candidates',tot[(k,nme,'c')],'labelled',tot[(k,nme,'l')],'detected',tot[(k,nme,'d')])
    print('DONE')
