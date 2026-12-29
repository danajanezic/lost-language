"""Word links behind the Chinese sets of run_standins.py (same model and scores), to be judged by hand.   python links_chinese.py <ids folder> <out prefix> <sets of run_confirm4> <sets of run_ancient>"""
import sys; a=sys.argv[1:]; out=a[1]
import run_standins as T, run_ancient as A, run_confirm4 as Q, run_confirm as C, run_shared2 as R2, run_shared as R1, itertools, numpy as np, pandas as pd
R2.TAB['nochinese']=R2.train_table(T.MODEL['nochinese']); R2.rates(); R2.LM['nochinese']=R2.train_links('nochinese',T.MODEL['nochinese']); R2.RAW.clear(); f=R1.F[~R1.F.kind.isin(T.DROP)]; R2.RATE=f.assign(l=(f.kind!='native')*1.).groupby(['con','Language_ID']).l.mean().unstack(); R2.LG.clear(); C.F=T.words(); Q.TAB='nochinese'; rows=[]
for ls in [('Japanese','Vietnamese',t) for t in T.TK]+[('Japanese','WhiteHmong',t) for t in T.TK]+[('Vietnamese','WhiteHmong',t) for t in T.TK]+[('Japanese','Vietnamese','WhiteHmong')]:
    R2.LEAVE=list(ls)+['Thai']; one=lambda l:np.ones(len(C.lang(l)['L']),bool)
    for p,po in Q.post([R2.Pair('nochinese',x,y,one(x),one(y),7,0) for x,y in itertools.combinations(ls,2)])[0]:
        for (i,j),v in zip(p.links,po):
            if v>=.7: X,Y=C.lang(p.a),C.lang(p.b); rows.append(('+'.join(ls),p.a,X['Form'][p.ia[i]],p.b,Y['Form'][p.ib[j]],X['mean'][p.ia[i]],float(v)))
pd.DataFrame(rows,columns=['langs','a','word_a','b','word_b','meaning','prob']).to_csv(out+'_links.csv',index=False)
