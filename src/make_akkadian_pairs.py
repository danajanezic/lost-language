"""Rebuild data/akkadian_pairs.json: Akkadian words that ePSD2 gives as the equivalent of a Sumerian word with nearly the same consonants."""
import json,re
from paths import DATA,EXT
J=json.load(open(EXT+'epsd2_src.json')); F=str.maketrans({'b':'P','p':'P','d':'T','t':'T','ṭ':'T','g':'K','k':'K','q':'K','z':'S','s':'S','ṣ':'S','š':'S','ŋ':'N','n':'N','m':'M','h':'H','ḫ':'H','r':'R','l':'L','ʾ':'','y':'','j':'','w':'M','ʿ':''})
def sk(s): s=re.sub('[aeiuāēīūâêîû\\-\\. ]','',s.lower()).translate(F); return ''.join(c for i,c in enumerate(s) if i==0 or c!=s[i-1])
strip=lambda a: re.sub('(um|u|û|ûm|ū)$','',a)
def lev(a,b):
    p=list(range(len(b)+1))
    for i,x in enumerate(a,1):
        q=[i]
        for j,y in enumerate(b,1): q.append(min(p[j]+1,q[-1]+1,p[j-1]+(x!=y)))
        p=q
    return p[-1]
P={}
for x in J:
    if x['pos'] not in('N','AJ','V/t','V/i'): continue
    for a in x['equivs']:
        a=a.strip(); a=a[:-1] if a.endswith('um') else a; s,t=sk(x['cf']),sk(strip(a))
        if len(s)>=2 and len(t)>=2 and lev(s,t)<=(0 if min(len(s),len(t))<=2 else 1): P.setdefault(a,[]).append((x['cf'],x['gw'],x['freq'],lev(s,t)))
json.dump(P,open(DATA+'akkadian_pairs.json','w'),ensure_ascii=False); print(len(P),'pairs')
