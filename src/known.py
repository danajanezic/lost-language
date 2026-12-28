"""Known neighbours: which words look like a word of a KNOWN language with the same or a near meaning?
Words are reduced to broad sound classes so that dictionaries in different spellings can be compared."""
import re,unicodedata,collections,numpy as np,pandas as pd
import realdata as D
from paths import EXT
CYR=dict(zip('абвгдежзийклмнопрстуфхцчшщъыьэюяіӏґѓѕјљњћџђѫѧѣѳѵꙑєїꙗѥ','a b v g d e ʒ z i j k l m n o p r s t u f x c č š š _ i _ e u a i _ g g z j l n č ǯ ǯ o e e f i i e i a e'.split()))
GRK=dict(zip('αβγδεζηθικλμνξοπρστυφχψως','a b g d e z e t i k l m n k o p r s t u p k p o s'.split()))
CLS={}
for k,v in dict(P='p b ɓ ɸ β f v ʋ ⱱ',T='t d ɗ ʈ ɖ θ ð þ đ',S='s z ʃ ʒ ʂ ʐ ɕ ʑ c č ǯ š ž ʦ ʣ ʧ ʤ ʨ ʥ ç ś ź ć ß ɬ ɮ',K='k g ɡ q ɢ x ɣ χ ʁ ɠ ğ ʛ ɟ ʝ',H='h ħ ʕ ɦ ʔ ʜ ʢ',M='m ɱ',N='n ɲ ŋ ɳ ɴ ñ',L='l ʎ ɭ ʟ ɫ ł',R='r ɾ ɽ ʀ ɹ ɻ',W='w ɥ ʷ',J='j',I='i ɪ e ɛ y ø œ ɨ ʏ ɘ ı æ',U='u ʊ o ɔ ɯ ɤ ʉ ɵ',A='a ɑ ɐ ʌ ə ɜ ɒ').items():
    for c in v.split(): CLS[c]=k
def norm(w):
    w=unicodedata.normalize('NFC',str(w).lower()).replace('ts','ʦ').replace('dʒ','ʤ').replace('tʃ','ʧ').replace('dz','ʣ').replace('tš','ʧ').replace('dž','ʤ').replace('sch','ʃ').replace('sh','ʃ').replace('ch','ʧ').replace('th','t').replace('ph','f').replace('kh','x').replace('zh','ʒ')
    o=[]
    for c in w:
        if c in CLS: o.append(CLS[c]); continue
        b=unicodedata.normalize('NFD',c)[0]; b=CYR.get(b,GRK.get(b,b)); c=CLS.get(b)
        if c: o.append(c)
    return tuple(c for i,c in enumerate(o) if i==0 or c!=o[i-1])
V=set('IUA')
def sim(a,b):
    """alignment score 0..1: consonant classes weigh 1, vowels .4; gaps cost half; ends may hang over cheaply (endings)"""
    if not a or not b: return 0.
    wt=lambda c:.4 if c in V else 1.; n,m=len(a),len(b); S=np.zeros((n+1,m+1))
    for i in range(1,n+1): S[i,0]=S[i-1,0]-.35*wt(a[i-1])
    for j in range(1,m+1): S[0,j]=S[0,j-1]-.35*wt(b[j-1])
    for i in range(1,n+1):
        for j in range(1,m+1):
            x,y=a[i-1],b[j-1]; q=wt(x) if x==y else (.1 if x in V and y in V else -.6 if (x in V)!=(y in V) else (.2 if {x,y} in ({'K','H'},{'W','P'},{'J','I'},{'W','U'},{'S','T'},{'L','R'},{'M','N'},{'K','S'}) else -.6))
            S[i,j]=max(S[i-1,j-1]+q,S[i-1,j]-(.2 if j==m else .5)*wt(x),S[i,j-1]-(.2 if i==n else .5)*wt(y))
    t=(sum(map(wt,a))+sum(map(wt,b)))/2; return max(0.,S[n,m]/t)
W2I={'Slavic':['Old Church Slavonic','Bulgarian','Serbo-Croatian'],'Greek':['Modern Greek'],'Old Norse':['Old Norse'],'Chinese':['w:MandarinChinese'],'Kanuri':['w:Kanuri'],'Hausa':['w:Hausa','Hausa'],'Malay':['w:Indonesian'],'English':['w:English','English'],'Dutch':['w:Dutch','Dutch'],'Romanian':['w:Romanian'],'Turkish':['Azerbaijani','Nogai'],'Turkic':['Azerbaijani','Nogai','Kumyk'],'North Germanic':['Swedish','Old Norse'],'Swahili':['w:Swahili'],'Japanese':['w:Japanese'],'Slovak':['Czech'],'Karelian':['Finnish'],'Modern Khmer':['Surin Khmer'],'Lao':['Central Thai','w:Thai'],'Upper Sorbian':['Czech','Polish']}
class Dictionaries:
    def __init__(s,ids):
        s.F=pd.read_csv(EXT+'wold/forms.csv',dtype=str); P=pd.read_csv(EXT+'wold/parameters.csv',dtype=str).set_index('ID'); s.F['con']=s.F.Parameter_ID.map(P.Concepticon_ID); s.wp=P
        s.I=pd.read_csv(ids+'forms.csv',dtype=str,usecols=['Language_ID','Parameter_ID','Form']); L=pd.read_csv(ids+'languages.csv',dtype=str).set_index('ID').Name; IP=pd.read_csv(ids+'parameters.csv',dtype=str).set_index('ID'); s.I['lang']=s.I.Language_ID.map(L); s.I['con']=s.I.Parameter_ID.map(IP.Concepticon_ID); s.names=set(s.I.lang); s.c={}
    def sources(s,donor): return [q for q in W2I.get(donor,[donor]) if (q[2:] in set(s.F.Language_ID) if q.startswith('w:') else q in s.names)]
    def get(s,donor):
        """{concept: {broad-class words}} for a known language"""
        if donor in s.c: return s.c[donor]
        o=collections.defaultdict(set)
        for q in s.sources(donor):
            x=s.F[(s.F.Language_ID==q[2:])][['con','Segments','Form']] if q.startswith('w:') else s.I[s.I.lang==q][['con','Form']]
            for r in x.itertuples(index=False):
                if isinstance(r.con,str):
                    w=''.join(D.segs(r.Segments)) if q.startswith('w:') and isinstance(r.Segments,str) else r.Form
                    for part in re.split('[,;/~]| ',str(w)) if not q.startswith('w:') else [w]:
                        t=norm(part)
                        if len(t)>=2: o[r.con].add(t)
        s.c[donor]=dict(o); return s.c[donor]
def match(words,cons,dic,fields=None,seed=0,nrand=60):
    """for each word: similarity to the donor's word of the SAME meaning, its rank among similarities to words of random other meanings
    (how surprising the likeness is), and the best likeness to any word of the donor. Returns array (same, surprise, best_any)"""
    r=np.random.default_rng(seed); keys=list(dic); allw=sorted({w for k in keys for w in dic[k]}); idx=collections.defaultdict(list)
    for w in allw: idx[''.join(c for c in w if c not in V)[:2]].append(w)
    out=[]
    for w,c in zip(words,cons):
        a=norm(''.join(w)); same=max((sim(a,b) for b in dic.get(c,())),default=np.nan)
        rnd=[max(sim(a,b) for b in dic[keys[k]]) for k in r.integers(0,len(keys),nrand)]
        best=max((sim(a,b) for b in idx[''.join(x for x in a if x not in V)[:2]]),default=0.); out.append((same,np.mean(np.array(rnd)<same) if same==same else np.nan,best))
    return np.array(out)
