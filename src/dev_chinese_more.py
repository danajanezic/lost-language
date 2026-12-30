"""DEVELOPMENT look, not a test: the Chinese layer (Japanese, Vietnamese, White Hmong, Thai, Mandarin) with the tool plain and with --more."""

import sys,os; _av=list(sys.argv)
import find_layer as FL
sys.argv=list(_av)
import run_withheld as H
from run_withheld import *
import itertools
P=pd.read_csv(EXT+'wold/parameters.csv',dtype=str).set_index('ID'); Wall=pd.read_csv(EXT+'wold/forms.csv',dtype=str); Ball=pd.read_csv(EXT+'wold/borrowings.csv',dtype=str); tmp='/home/claude/fresh/try/cand4_tmp/'; done={}
def csv(l):
    if l not in done:
        Wd,_,_=H.words(l,P,Wall,Ball); fn=tmp+l+'.csv'; pd.DataFrame(dict(form=Wd.Form,meaning=Wd.con,id=Wd.ID,label=Wd.label)).to_csv(fn,index=False); done[l]=fn
    return done[l]
en=csv('English')
for a,b in itertools.permutations(['Japanese','Vietnamese','WhiteHmong','Thai','MandarinChinese'],2):
    o=[]
    for more in (False,True):
        r=FL.main(csv(a),csv(b),[en],tmp+'x',quiet=True,more=more); D=r['data']; C=D.iloc[r['candidates']]; L=D.iloc[r['borrowed']]; ch=lambda X: int(X.label.fillna('').str.contains('Chinese').sum()); o.append(f"strict {len(L)} ({ch(L)} Chinese) candidates {len(C)} ({ch(C)} Chinese)")
    tot=int(D.label.fillna('').str.contains('Chinese').sum()); print(a,'with',b,'| Chinese loans in',a,tot,'| plain:',o[0],'| --more:',o[1],flush=True)
