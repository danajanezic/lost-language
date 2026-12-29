"""The lost languages of the ancient Mediterranean, seen from two sides. FROZEN before running. Pair score, model, meaning matching and rule of
run_turner.py (evidence against shuffled meanings above 8.1 in at least four of five draws of 80 percent of the meanings).
Why: this is the target problem with an answer to check against. Greek and Latin both took words from languages that were never written down. For each
side a specialist has marked which words those are, working one language at a time:
  GreekNon   Greek words that Wiktionary derives from a Pre-Greek or other substrate, or gives as of unknown origin (largely after Beekes 2010), and not
             as inherited or Semitic
  LatSub     the Latin words that Wigman (2023, Unde venisti? The Prehistory of Italic through its Loanword Lexicon, Leiden) accepts as taken from an
             unknown source, as far as his chapter 4 names them; LatSubGr = those for which he reports a Greek counterpart, LatSubNo = those without
Words and meanings come from the dictionaries of Liddell-Scott-Jones and Lewis & Short (Perseus). Spellings follow Lewis & Short (balaena, caepa, allium,
bajulus, supparum, sapinus, sulfur); every entry with that spelling is taken, so calx brings 'heel' along with 'limestone'.
Other lists: GreekInh (inherited, per Wiktionary), GreekSem (borrowed from a Semitic language, per Wiktionary), LatRand (as many Latin nouns as LatSub,
drawn at random from the entries that Lewis & Short does not mark as Greek), Akkadian, Sumerian, Hittite.
GOALS (known answers; the source languages are lost, the specialists' judgment is the answer)
  1 LatSub with GreekNon passes            2 LatSubGr with GreekNon passes
  3 none of these passes: LatSubNo with GreekNon, LatSub with GreekInh, LatRand with GreekNon, GreekInh with Akkadian, GreekInh with Sumerian
  4 GreekSem with Akkadian passes (Akkadian is a close relative of the Semitic languages Greek borrowed from)
QUESTIONS  does GreekNon pass with Akkadian, Sumerian or Hittite?  does LatSub pass with Akkadian or Sumerian?
Also reported, not a goal: of the Latin-Greek word pairs that Wigman's chapter gives (REF below), how many the method links.
python run_medit.py <ids cldf folder> <out prefix> <south asia data folder> <perseus pdllex folder>"""
import sys; _p=sys.argv[4]
import run_turner as RT
from run_turner import RS,T,Q,C,R2,R1,S2,SA,M,FA,cd,ok,wide,EXT
import classical as K, greek as G
import json,unicodedata,itertools,collections,numpy as np,pandas as pd,multiprocessing as mp
GR='adeps alaternus araneus balaena bolunda burrus buxus calx cantherius caupo caepa citrus cotoneum fascinus funda grumus hedera lacerna laurus menta orca tamarix vaccinium sirpe allium lens taeda cupressus laena malva simila napus ficus hirundo lilium baculum radix rapum tilia turdus plumbum bajulus caballus calpar lapis paelex ascia columba ervum filix fungus sabulum sorex aper ardea pannus viscum carbasus rosa cucumis mulus gramiae supparum frigo calix pirum racemus guberno'.split()
NO='caput corbis fulica hasta merula nux catulus caulae far raudus trabs ulmus badius sapinus baca alnus avena barba cucurbita excetra faba ferrum fraces raia sulfur asilus asinus casa faex farcio focus pampinus tabanus arbutus cerrus genesta labrusca lepus sambucus talpa faber carpinus'.split()
REF=dict(buxus='πυξοσ',grumus='κρωμαξ',taeda='δαισ',citrus='κεδροσ',menta='μινθα',lens='λαθυροσ',cantherius='κανθηλιοσ',orca='υρχη',calx='χαλιξ',adeps='αλειφαρ',sirpe='σιλφιον',balaena='φαλλαινα',carbasus='καρπασοσ',cupressus='κυπαρισσοσ',ficus='συκον',rosa='ροδον',cucumis='σικυα',mulus='μυκλοσ',gramiae='γλαμων',hirundo='χελιδων',supparum='σιφαροσ',frigo='φρυγω',calix='κυλιξ',pirum='απιον',racemus='ραξ',fascinus='βασκανοσ',funda='σφενδονη',laurus='δαφνη')
PR=[('LatSub','GreekNon'),('LatSubGr','GreekNon'),('LatSubNo','GreekNon'),('LatSub','GreekInh'),('LatRand','GreekNon'),('GreekInh','Akkadian'),('GreekInh','Sumerian'),('GreekSem','Akkadian'),('GreekNon','Akkadian'),('GreekNon','Sumerian'),('GreekNon','Hittite'),('LatSub','Akkadian'),('LatSub','Sumerian')]
LK=[('LatSub','GreekNon'),('GreekSem','Akkadian'),('GreekNon','Akkadian'),('GreekNon','Sumerian'),('GreekNon','Hittite'),('LatSub','Akkadian')]
key=lambda w:''.join(c for c in unicodedata.normalize('NFD',w.lower()) if not unicodedata.combining(c)).replace('ς','σ')
def tagged():
    S=G.S; P=G.P; g=lambda *ks:{key(w) for k in ks for w in S.get(P+k,[]) if w==w.lower() and ' ' not in w and '-' not in w and len(w)>2}
    pre=g('derived from a Pre-Greek substrate','borrowed from a Pre-Greek substrate','derived from substrate languages','borrowed from substrate languages','with unknown etymologies'); inh=g('inherited from Proto-Indo-European','inherited from Proto-Hellenic')
    sem=g(*[f'{a} from {b}' for a in ('borrowed','derived') for b in ('Semitic languages','Phoenician','Akkadian','Aramaic','Hebrew','Biblical Hebrew')]); return pre-inh-sem,inh-pre-sem,sem-inh
if __name__=='__main__':
    _a=RS._a; out=_a[1]; Q.TAB=M; R2.TAB[M]=R2.train_table(T.MODEL[M]); R2.rates(); R2.LM[M]=R2.train_links(M,T.MODEL[M]); R2.RAW.clear(); f=R1.F[~R1.F.kind.isin(T.DROP)]; R2.RATE=f.assign(l=(f.kind!='native')*1.).groupby(['con','Language_ID']).l.mean().unstack(); R2.LG.clear()
    P=pd.read_csv(EXT+'wold/parameters.csv',dtype=str); modern=set(P[P.Semantic_field.str.contains('Modern',na=False)].Concepticon_ID.dropna()); F=T.words(); C.F=F; SA.concepts=wide
    W,_=SA.load(_a[2],modern); W=W[W.l=='Akkadian']; Mg,g=SA.glosses(); rows=[]
    non,inh,sem=tagged(); Gk=K.greek(_p,lambda w:G.sounds(w,stem=True)); gs={}
    for let,s,gl in Gk:
        gs.setdefault(let,s)
        for name,st in (('GreekNon',non),('GreekInh',inh),('GreekSem',sem)):
            if let in st: rows+=[(name,c,n,s) for c,n in wide(Mg,g,gl)]
    La=K.latin(_p); found=set(); r0=np.random.default_rng(5)
    for k,t,noun,s,gl in La:
        for name,st in (('LatSubGr',GR),('LatSubNo',NO)):
            if k in st: found.add(k); rows+=[(x,c,n,s) for c,n in wide(Mg,g,gl) for x in (name,'LatSub')]
    pool=sorted({k for k,t,noun,s,gl in La if t=='main' and noun and k not in GR+NO}); pick=set(r0.choice(pool,len(found),replace=False))
    rows+=[('LatRand',c,n,s) for k,t,noun,s,gl in La if k in pick and t=='main' and noun for c,n in wide(Mg,g,gl)]
    print('Wigman words found in Lewis & Short:',len(found),'of',len(GR+NO),'| not found:',' '.join(sorted(set(GR+NO)-found)),flush=True)
    rows+=[('Sumerian',c,n,SA.indological(x['cf'])) for x in json.load(open(EXT+'epsd2_src.json')) if ' ' not in x['cf'] and int(x['freq'] or 0)>=2 for c,n in wide(Mg,g,x['gw'])]
    H=F[F.l=='Hittite'][['l','con','mean','Form']]
    W=pd.concat([W,H,pd.DataFrame(rows,columns=['l','con','mean','Form'])],ignore_index=True); W=W[~W.con.isin(modern)]; W['c']=[tuple(cd(x)) for x in W.Form]; W=W[[ok(c) for c in W.c]].drop_duplicates(['l','con','c']).reset_index(drop=True)
    LISTS=sorted(set(W.l)); FA.update({l:('Latin' if l.startswith('Lat') else 'Greek' if l.startswith('Greek') else l) for l in LISTS})
    rr=np.random.default_rng(2); base=W.iloc[rr.permutation(len(W))].groupby(['l','con']).head(6)[['l','con','mean','Form']]
    nf=base.assign(f=base.l.map(FA)).groupby('con').f.nunique(); base=base[base.con.isin(nf[nf>=2].index)]; print(base.groupby('l').agg(words=('Form','nunique'),rows=('con','size'),meanings=('con','nunique')).to_string(),flush=True)
    sh=lambda x,y:len(set(base.con[base.l==x])&set(base.con[base.l==y])); print('shared meanings',{f'{x}~{y}':sh(x,y) for x,y in PR},flush=True)
    r=np.random.default_rng(34); cons=sorted(set(base.con)); add=[base]; need=[]
    for d in range(5):
        keep=set(r.choice(cons,int(.8*len(cons)),replace=False)); x=base[base.con.isin(keep)]; add.append(x.assign(l=x.l+f'@{d}')); need+=[(M,)+tuple(sorted((a+f'@{d}',b+f'@{d}'))) for a,b in PR]
        for l in LISTS: FA[l+f'@{d}']=FA[l]
    C.F=pd.concat(add,ignore_index=True); R2.LG.clear()
    for l in sorted(set(C.F.l)): C.lang(l)
    def lk(pair):
        R2.LEAVE=[]; one=lambda l:np.ones(len(C.lang(l)['L']),bool); o=[]
        for p,po in Q.post([R2.Pair(M,pair[0],pair[1],one(pair[0]),one(pair[1]),7,0)])[0]:
            for (i,j),v in zip(p.links,po): X,Y=C.lang(p.a),C.lang(p.b); o.append((p.a,X['Form'][p.ia[i]],p.b,Y['Form'][p.ib[j]],X['mean'][p.ia[i]],float(v)))
        return o
    print(len(need),'pair scores',flush=True)
    with mp.get_context('fork').Pool(2) as q: Z=dict(zip(need,q.imap(T.pair,need,chunksize=2))); L=[x for v in q.map(lk,LK,chunksize=1) for x in v]
    rows=[]
    for a,b in PR: v=[Z[(M,)+tuple(sorted((a+f'@{d}',b+f'@{d}')))] for d in range(5)]; rows.append(dict(a=a,b=b,shared_meanings=sh(a,b),median=round(float(np.median(v)),2),draws_passed=int(sum(x>8.1 for x in v)),passed=sum(x>8.1 for x in v)>=4,each=' '.join(f'{x:.1f}' for x in v)))
    R=pd.DataFrame(rows); R.to_csv(out+'_pairs.csv',index=False); print(R.to_string()); d=pd.DataFrame(L,columns=['a','word_a','b','word_b','meaning','prob']).sort_values('prob',ascending=False); d.to_csv(out+'_links.csv',index=False)
    for (a,b),v in d.groupby(['a','b'],sort=False): print(a,b,'links at .5 or more:',int((v.prob>=.5).sum()),'at .7:',int((v.prob>=.7).sum()),'|','; '.join(f'{x.word_a}~{x.word_b}={x.meaning} {x.prob:.2f}' for x in v.head(40).itertuples()))
    cl=C.clean; v=d[(d.a.isin(['LatSub','GreekNon']))&(d.b.isin(['LatSub','GreekNon']))]; got={frozenset((x.word_a,x.word_b)) for x in v.itertuples() if x.prob>=.5}; bl=base[base.l=='LatSub']; bg=base[base.l=='GreekNon']; n1=n2=n3=0; miss=[]
    for k,gk in REF.items():
        ls=cl(K.latin_sounds(k)); s=cl(gs.get(gk,'')); inl=ls in set(bl.Form.map(cl)); ing=bool(s) and s in set(bg.Form.map(cl)); both=inl and ing and bool(set(bl.con[bl.Form.map(cl)==ls])&set(bg.con[bg.Form.map(cl)==s])); hit=frozenset((ls,s)) in got
        n1+=inl and ing; n2+=both; n3+=hit; miss.append(f'{k}~{gk}:'+('linked' if hit else 'same meaning, not linked' if both else 'both listed, meanings differ' if inl and ing else 'Greek word not in GreekNon' if inl else 'Latin word not listed'))
    print('reference pairs',len(REF),'| both words in the lists',n1,'| with a shared meaning',n2,'| linked at .5 or more',n3); print('; '.join(miss))
