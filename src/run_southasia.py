"""The South Asian search. FROZEN before running. Model, pair score and stand-in rule are those of run_standins.py; nothing is tuned on these languages.
Nine languages of four unrelated families: Dravidian (Tamil, Kota, Kurux, Brahui), Munda (Santali, Kharia, Gorum), Burushaski, Nihali.
Lists: southasia.py. At most two clearly different words per meaning and language. Meanings of the modern world are left out.
A word is EXPLAINED if a known source has a word of the same meaning that is more alike than chance allows: with n source words for the meaning, the best likeness
must have p <= .05 against n random words of the same dictionaries. Variants of an explained word in the same language and meaning go with it.
Stand-ins (38 languages of the Americas and Oceania, few of which can share a source with South Asia) get exactly the same treatment.
 A  nothing removed. The known answer is Indo-Aryan (and Persian, Arabic, English through it).
 B  words explained by OLD Indo-Aryan removed (Sanskrit, Pali, Prakrit, headwords of Turner's dictionary). The known answer is what came later.
 C  words explained by any known source removed: old and modern Indo-Aryan, Iranian, Arabic, English, Portuguese. The open question: is anything left?
 D  the lists of C against the west end of the Indus trade: Sumerian, Akkadian, Elamite. Is there more likeness than for the stand-ins?
GOALS
 1 A: every one of the nine languages supported (p <= .05)
 2 A: at least half of the reported links have both words explained by a known source
 3 B: found (at least half of the nine supported)
 C and D are questions, not goals. If fewer than half are supported in C, the answer is: nothing found with these lists.
Known limits: the dictionaries of Indo-Aryan also hold words that Indo-Aryan itself took from older languages, so removing them can remove what we look for;
Dravidian, Munda and Nihali have been neighbours for long and borrow from each other, so a leftover shared by them alone does not point to a lost language.
A leftover that also reaches Burushaski or Brahui is the interesting kind.
python run_southasia.py <ids cldf folder> <out prefix> <south asia data folder>"""
import sys; _a=sys.argv[1:]; sys.argv=['x',_a[0],_a[1],'x','x']
import run_standins as T, run_confirm4 as Q, run_confirm as C, run_shared2 as R2, run_shared as R1, shared2 as S2, southasia as SA
import itertools,collections,json,numpy as np,pandas as pd,multiprocessing as mp
from paths import EXT
M='free'; G=['Tamil','Kota','Kurux','Brahui','Santali','Kharia','Gorum','Burushaski','Nihali']; WEST=['Sumerian','Akkadian','Elamite']; FA=T.FA; FA.update(SA.FAMILY); ST=[l for l in sorted(T.AREA) if T.AREA[l] in ('S America','N America','Oceania')]
OLD=['Old Indo-Aryan']; ALL=['Old Indo-Aryan','Indo-Aryan','Iranian','Arabic','English','Portuguese']; cd=lambda w:S2.code(list(C.clean(w)))
def mat(cs): P=np.zeros((len(cs),16),np.int64); [P.__setitem__((i,slice(0,len(c))),c) for i,c in enumerate(cs)]; return P,np.array([len(c) for c in cs])
def ok(c): return len(c)>=2 and any(not S2.ISV[t] for t in c)
def explain(W,K,srcs):
    """for every word: chance of a source word this alike, and which source; NaN if the sources have no word for the meaning"""
    D=collections.defaultdict(list); seen=set()
    for s in srcs:
        for c,fs in sorted(K[s].items()):          # sorted: the order of a set depends on Python's hash seed (issue #19)
            for f in sorted(fs):
                q=tuple(cd(f))
                if ok(q) and (c,q) not in seen: seen.add((c,q)); D[c].append((q,s,f))
    pool=[q for v in D.values() for q,_,_ in v]; r=np.random.default_rng(1); pool=[pool[i] for i in r.permutation(len(pool))[:4000]]; tab=R2.TAB[M]; PP,PL=mat(pool); p=np.full(len(W),np.nan); s=np.array(['']*len(W),object); f=s.copy()
    for c,ix in W.groupby('con').indices.items():
        if c not in D: continue
        X,XL=mat([W.c.values[i] for i in ix]); Y,YL=mat([q for q,_,_ in D[c]]); a=S2.simmat(X,XL,Y,YL,*tab,.6); b=S2.simmat(X,XL,PP,PL,*tab,.6); m=a.max(1); q=((b>=m[:,None]).sum(1)+.5)/(len(pool)+1); p[ix]=1-(1-q)**len(D[c]); j=a.argmax(1); s[ix]=[D[c][k][1] for k in j]; f[ix]=[D[c][k][2] for k in j]
    return p,s,f
def alike(a,b): t=R2.TAB[M]; z=lambda x,y:S2.score(np.array(x),np.array(y),*t,.6); return z(a,b)/max(min(z(a,a),z(b,b)),1e-6)
def thin(W,gone,n=2):
    """drop the words in gone and their variants, then keep at most n clearly different words per meaning"""
    o=[]; r=np.random.default_rng(2)
    for _,ix in W.groupby(['l','con']).indices.items():
        bad=[W.c.values[i] for i in ix if gone[i]]; keep=[]
        for i in r.permutation(ix):
            c=W.c.values[i]
            if gone[i] or any(alike(c,b)>=.45 for b in bad) or any(alike(c,W.c.values[k])>=.45 for k in keep): continue
            keep.append(i)
            if len(keep)==n: break
        o+=keep
    return W.iloc[sorted(o)]
def links(ls):
    R2.LEAVE=[]; one=lambda l:np.ones(len(C.lang(l)['L']),bool); o=[]
    for p,po in Q.post([R2.Pair(M,x,y,one(x),one(y),7,0) for x,y in itertools.combinations(ls,2) if FA[x]!=FA[y]])[0]:
        for (i,j),v in zip(p.links,po):
            if v>=.5: X,Y=C.lang(p.a),C.lang(p.b); i,j=p.ia[i],p.ib[j]; o.append((p.a,X['Form'][i],p.b,Y['Form'][j],X['mean'][i],X['con'][i],float(v)))
    return o
if __name__=='__main__':
    out=_a[1]; Q.TAB=M; R2.TAB[M]=R2.train_table(T.MODEL[M]); R2.rates(); R2.LM[M]=R2.train_links(M,T.MODEL[M]); R2.RAW.clear(); f=R1.F[~R1.F.kind.isin(T.DROP)]; R2.RATE=f.assign(l=(f.kind!='native')*1.).groupby(['con','Language_ID']).l.mean().unstack(); R2.LG.clear()
    P=pd.read_csv(EXT+'wold/parameters.csv',dtype=str); modern=set(P[P.Semantic_field.str.contains('Modern',na=False)].Concepticon_ID.dropna()); FA.update({l:'Indo-European' for l in ('Sanskrit','Persian','English','Portuguese')}); FA['Arabic']='Afroasiatic'; F=T.words(); C.F=F; keep=F[F.l.isin(ST)]; assert {'Sanskrit','Persian','English','Portuguese','Elamite','Sumerian'}<=set(F.l)
    W,K=SA.load(_a[2],modern); W=W[W.l.isin(G+WEST)]; W=pd.concat([W,keep],ignore_index=True)[['l','con','mean','Form']]; W['c']=[tuple(cd(x)) for x in W.Form]; W=W[[ok(c) for c in W.c]].drop_duplicates(['l','con','c']).reset_index(drop=True)
    pb,sb,fb=explain(W,K,OLD); pc,sc,fc=explain(W,K,ALL); W['p_old'],W['p_all'],W['source'],W['source_word']=pb,pc,sc,fc; W.drop(columns='c').to_csv(out+'_words.csv',index=False)
    W['side']=np.where(W.l.isin(ST),'stand-ins',W.l); print(W.groupby('side').agg(words=('l','size'),explained_old=('p_old',lambda v:(v<=.05).mean()),explained_all=('p_all',lambda v:(v<=.05).mean())).round(3).to_string(),flush=True)
    L=[]; none=np.zeros(len(W),bool); lab={}
    for s,g in (('A',none),('B',pb<=.05),('C',pc<=.05)): x=thin(W[~W.l.isin(WEST)].reset_index(drop=True),g[~W.l.isin(WEST).values]); L.append(x.assign(l=x.l+'|'+s))
    x=thin(W[W.l.isin(WEST)].reset_index(drop=True),none[W.l.isin(WEST).values]); L.append(x.assign(l=x.l+'|D')); C.F=pd.concat(L,ignore_index=True)[['l','con','mean','Form']]; R2.LG.clear(); FA.update({f'{l}|{s}':FA[l] for l in G+ST+WEST for s in 'ABCD'})
    for l in sorted(set(C.F.l)): C.lang(l)
    print({l:len(C.lang(l)['L']) for l in sorted(set(C.F.l)) if l.split('|')[0] in G+WEST},'stand-ins',len(ST),flush=True)
    for r in W.itertuples(): lab[r.l,C.clean(r.Form),r.con]=(r.source if r.p_all<=.05 else '')
    need=[]
    for s in 'ABC': g=[f'{l}|{s}' for l in G]; need+=[tuple(sorted(p)) for p in itertools.combinations(g,2) if FA[p[0]]!=FA[p[1]]]+[tuple(sorted((f'{x}|{s}',y))) for x in ST for y in g]
    need+=[tuple(sorted((w+'|D',y+'|C'))) for w in WEST for y in G+ST]; need=sorted(set(need)); print(len(need),'pairs',flush=True); Z={}
    with mp.get_context('fork').Pool(2) as q:
        L=q.map(links,[[f'{l}|{s}' for l in G] for s in 'ABC'],chunksize=1)
        for s,o in zip('ABC',L):
            d=pd.DataFrame(o,columns=['a','word_a','b','word_b','meaning','con','prob'])
            for e in 'ab': d['known_'+e]=[lab.get((x.split('|')[0],w,c),'') for x,w,c in zip(d[e],d['word_'+e],d.con)]
            d.to_csv(f'{out}_links_{s}.csv',index=False); d=d[d.prob>=.7]; print(s,'links',len(d),'both explained',round(((d.known_a!='')&(d.known_b!='')).mean(),3),'one or both',round(((d.known_a!='')|(d.known_b!='')).mean(),3),flush=True)
        for i,(k,z) in enumerate(zip(need,q.imap(T.pair,[(M,)+n for n in need],chunksize=8))):
            Z[k]=z
            if i%200==199: print(i+1,flush=True)
    pd.DataFrame([k+(z,) for k,z in Z.items()],columns=['a','b','z']).to_csv(out+'_pairs.csv',index=False); z=lambda x,y:Z.get(tuple(sorted((x,y))),0.); rows=[]
    def pv(x,sx,oth,s): me=sum(z(x+sx,y+s) for y in oth); st=np.array([sum(z(v+'|C' if s=='|D' else v+s,y+s) for y in oth) for v in ST]); return me,(1+(st>=me).sum())/(1+len(st)),st.mean(),st.max()
    for s in 'ABC':
        for x in G: rows.append((s,x)+pv(x,'|'+s,[y for y in G if FA[y]!=FA[x]],'|'+s))
    for w in WEST: rows.append(('D',w)+pv(w,'|D',G,'|C'))
    for x in G: rows.append(('D',x)+pv(x,'|C',WEST,'|D'))
    R=pd.DataFrame(rows,columns=['stage','language','evidence','p','standins_mean','standins_max']); R.to_csv(out+'_support.csv',index=False); print(R.round(3).to_string())
    for s in 'ABC': print(s,' '.join(f'{x}~{y}:{z(x+"|"+s,y+"|"+s):.1f}' for x,y in itertools.combinations(G,2) if FA[x]!=FA[y]))
    print('D',' '.join(f'{x}~{y}:{z(x+"|D",y+"|C"):.1f}' for x in WEST for y in G))
