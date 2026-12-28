"""Ancient Greek nouns by origin (English Wiktionary categories). Rules fixed before any result was seen.
native   = inherited from Proto-Indo-European or Proto-Hellenic
PreGreek = derived or borrowed from 'a Pre-Greek substrate' (these tags largely follow Beekes 2010)
unknown  = 'unknown etymologies'; places = place names in Greece, rivers, islands, mountains; later = Latin and Semitic loans
A word tagged in two groups is dropped, except that place names keep their own group."""
import json,re,unicodedata
from paths import WIKT as U
S=json.load(open(U+'greek_lists.json')); T=json.load(open(U+'greek_extra.json')); P='Ancient Greek terms '
M=dict(zip('αβγδεζηθικλμνξοπρστυφχψωϝ','a b ɡ d e z ɛ tʰ i k l m n ks o p r s t y pʰ kʰ ps ɔ w'.split()))
def sounds(w,stem=True):
    """letters to classical sounds; accents, vowel length and iota subscript ignored; the commonest noun endings removed"""
    d=unicodedata.normalize('NFD',w.lower()); rough='\u0314' in d[:4] and d[0]!='ρ'; b=''.join(c for c in d if not unicodedata.combining(c)).replace('ς','σ')
    if re.search('[^'+''.join(M)+'σ]',b): return None
    if stem:
        for e in ('οσ','ον','οι','ησ','ασ','αι','η','α','σ'):
            if b.endswith(e) and len(b)-len(e)>=2 and re.search('[αεηιουω]',b[:-len(e)]): b=b[:-len(e)]; break
    o=['h'] if rough else []; i=0
    while i<len(b):
        if b[i:i+2]=='ου': o.append('u'); i+=2; continue
        if b[i]=='γ' and b[i+1:i+2] and b[i+1] in 'γκχξ': o.append('ŋ'); i+=1; continue
        c=M[b[i]]; o+= ['k','s'] if c=='ks' else ['p','s'] if c=='ps' else [c]; i+=1
    return [c for i,c in enumerate(o) if i==0 or c!=o[i-1]] or None
def lists(stem=True):
    N=set(S['Ancient Greek nouns']); g=lambda *k: set().union(*[set(S.get(P+x,[])) for x in k]); low=lambda s: {w for w in s if w==w.lower() and ' ' not in w and '-' not in w and len(w)>2}
    nat=g('inherited from Proto-Indo-European','inherited from Proto-Hellenic'); pg=g('derived from a Pre-Greek substrate','borrowed from a Pre-Greek substrate'); unk=g('with unknown etymologies'); comp=set(T['Ancient Greek compound terms'])|set(T['Ancient Greek onomatopoeias'])
    lat=g('borrowed from Latin'); sem=g('borrowed from Semitic languages','borrowed from Phoenician','borrowed from Hebrew','borrowed from Biblical Hebrew','borrowed from Aramaic','borrowed from Akkadian'); oth=set().union(*[set(v) for k,v in S.items() if 'borrowed' in k and 'substrate' not in k]); allp=set().union(*[set(v) for k,v in T.items() if k.startswith('grc:')])
    R=dict(native=low(nat&N)-pg-unk-oth-comp,PreGreek=low(pg&N)-nat-unk-oth-comp,unknown=low(unk&N)-nat-pg-oth-comp,Latin=low(lat&N)-nat-pg-unk-sem-comp,Semitic=low(sem&N)-nat-pg-unk-lat-comp,places={w for w in allp if ' ' not in w and '-' not in w and len(w)>2}-lat-oth)
    out={}
    for k,v in R.items():
        seen=set(); out[k]=[]
        for w in sorted(v):
            s=sounds(w,stem)
            if s and len(s)>=2 and tuple(s) not in seen: seen.add(tuple(s)); out[k].append((w,s))
    return out
TAG=lambda w: 'PreGreek' if w in set(S[P+'derived from a Pre-Greek substrate'])|set(S[P+'borrowed from a Pre-Greek substrate']) else ''
