"""Word lists of real languages with tagged origins, turned into sounds. Each list: {origin: [(word, [sounds])]}"""
import os,re,sys,collections,numpy as np,pandas as pd
from paths import WIKT as U, EXT as DL
def once(o): return [c for i,c in enumerate(o) if i==0 or c!=o[i-1]]            # length is dropped, as in all earlier tests
def estonian(w):
    m={'õ':'ɤ','ä':'æ','ö':'ø','ü':'y','š':'ʃ','ž':'ʒ'}; return once([m.get(c,c) for c in w])
def russian(w):          # simple spelling-to-sound rules, stress and vowel reduction ignored
    J={'я':'a','ё':'o','ю':'u','е':'e'}; m=dict(zip('абвгдежзийклмнопрстуфхцчшщъыьэ','a b v g d e ʐ z i j k l m n o p r s t u f x ʦ ʨ ʂ ɕ - ɨ - e'.split())); o=[]
    for i,c in enumerate(w):
        if c in J:
            if i==0 or w[i-1] in 'аеёиоуыэюяъь': o.append('j')
            elif w[i-1] in 'бвгдзклмнпрстфх': o[-1]+='ʲ' if not o[-1].endswith('ʲ') else ''
            o.append(J[c])
        elif c=='и':
            if i and w[i-1] in 'бвгдзклмнпрстфх': o[-1]+='ʲ'
            o.append('i')
        elif c=='ь':
            if i and w[i-1] in 'бвгдзклмнпрстфх': o[-1]+='ʲ'
        elif c!='ъ': o.append(m[c])
    return once(o)
VOW=set('aeiouyæøœɐɑɒɔəɛɤɨɪʊ')
def csvlist(name,g2p):
    X=pd.read_csv(U+name+'_words.csv',keep_default_na=False).drop_duplicates('word'); return {k:[(w,g2p(w)) for w in g.word] for k,g in X.groupby('origin')}
def hungarian():
    """New Hungarian Etymological Dictionary (Gerstner ed.), CLDF edition: headwords, sounds and origin labels as given there"""
    e=pd.read_csv(DL+'gerstner_entries.csv',keep_default_na=False); e['w']=e.Headword.str.replace('[×¹²³⁴⁵⁶⁷⁸⁹~*?†0-9]','',regex=True).str.strip(); e=e[~e.w.str.contains('[ \\-–,()/]')&(e.w.str.len()>1)].drop_duplicates('w')
    out=collections.defaultdict(list)
    for w,s,o in zip(e.w,e.Segments,e.Etymology):
        g=once([x.replace('ː','') for x in s.split() if x not in('-','+')])
        if g: out[o].append((w,g))
    return dict(out)
isv=lambda x: x[0] in VOW
def ints(*lists):
    inv=sorted({s for l in lists for w in l for s in w}); c=[s for s in inv if not isv(s)]; v=[s for s in inv if isv(s)]; ix={s:i for i,s in enumerate(c+v)}; return [[[ix[s] for s in w] for w in l] for l in lists],len(c),len(v)
def build(X,donors,seed,share=.8,native='native',total=None,ntrain=1000,maxloans=400,holdout=None):
    """Hide the donors. share: part of the test list that is loans (rest: native words held out from training). total: list length, else set by the loans."""
    import lostlang2 as L
    r=np.random.default_rng([seed,12]); lo=[(w,s,i) for i,d in enumerate(donors,1) for w,s in X[d]]
    if total: lo=[lo[i] for i in r.permutation(len(lo))[:int(round(share*total))]] if donors else []
    elif len(lo)>maxloans: lo=[lo[i] for i in sorted(r.permutation(len(lo))[:maxloans])]
    nb=(total-len(lo)) if total else (200 if not donors else max(10,round(len(lo)*(1-share)/share))); N=X[native]; o=r.permutation(len(N)); te=[N[i] for i in o[:nb]]; tr=[N[i] for i in o[nb:nb+ntrain]]
    W=lo+[(w,s,0) for w,s in te]; (a,b),nc,nv=ints([s for _,s in tr],[s for _,s,_ in W]); k=[not L.doubled(q) for q in b]
    return [q for q in a if not L.doubled(q)],[q for q,x in zip(b,k) if x],np.array([y for (_,_,y),x in zip(W,k) if x]),[w for (w,_,_),x in zip(W,k) if x],nc,nv
