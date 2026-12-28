"""Akkadian and Sumerian word lists. Rules below were fixed before any result was seen.
Akkadian nouns: Oracc glossaries (Standard Babylonian, Rinap 4, SAA 1; ckanchan/oraccjsonmirror). Sumerian: ePSD2 dictionary data (uyumyuuy/hubur).
Sumerian loans in Akkadian = Akkadian nouns that ePSD2 gives as the equivalent of a Sumerian noun with nearly the same consonants,
minus words I recognise as Semitic, as going the other way, or as doubtful (DROP). This is my own reading, not a published loan list."""
import json,re,unicodedata,numpy as np
from paths import DATA,EXT
DROP=set('''abru aklu aplu akītu amrû ardu argabu arhu armannu armatu awīlu ašnan ašāgu ašūhu barbaru batāqu baṣāṣu birtu būru dabdû dalû dalāpu dibbu dārû dēlu dūru ebûru
eṣēlu esēpu epēšu errēšu garabu halālu halāqu harāru hadādu haṭṭu hassu happu hesû hirītu hisu hulû humṣīru hurru hurdu imittu irītu išīnu išpatu kabtu kaṣāṣu kanāšu kalû kalītu kânu kīnu kāsu kīsu
kispu kūru kuššuru kumāṣu kušīru labāru lahmu lahru libbu luṭṭu mahrû makkuru makkūru makāṣu marāqu marrāqu masabbu maškanu mašṭaru meʾatu milku miserru mundu muškēnu māru mātu māšu mālalu mēdelu
nahru nakru nakāru nappilu naqidu našāqu nešmû nikiltu nimru nisqu pašāšu pašīšu paṣāṣu patāqu pattaru petû puglu puršumu puzru parṣu qablu qablu? qadu qaqqaru qardu qarāru qerītu qiršu qiššû qubūru qutru qēṣu
rākibu samānu sapāru simmu sumkīnu surrû tamhāru tamkāru tumru turāhu têrtu ubāru udduru uqūpu urpatu utrû uršānu warkatu yarahhu zabbīlu zabbilu zakû zanānu zikru zunnu zîbu zāʾibu zizānu ziqqu āšipu şuhāru
šaggāšu šagaru šahānu šalāmu šammāhu šamru šarāku šarûru šerku šahurru arānu? adamu balahhu binītu burāšu buṣinnu daprānu damšillu ebīhu gerrānu girīṣu garû hallatu halhallu harištu harûbu haṣbu? hazannu haṣṣinnu
hašhûru kamûnu karašu karmu kuruppu nagaru šulmu šulmānu šumēnu šupêlu šutābulu šâru šûšuru šāhiru šērtu šīmu šūhuzu šūkultu šūmū ṣarāru ṣehheru ṣimdu ṣuhhuru? ṣânu ṭehû ṭēmu šimtu šiqdu šukênu šummanu šerṭu
šuburru kāṣāṣu emu hibṣu haluppu? dunnu hallu harû isinnu? barīrātu buršanu abullu? kuksu kullānu'''.split())
def base(c): return unicodedata.normalize('NFD',c)[0]
AK={'š':'ʃ','ṣ':'ʂ','ṭ':'ʈ','ḫ':'x','h':'x','y':'j','ʾ':'ʔ','’':'ʔ','ŋ':'ŋ','g':'ɡ'}
def sounds(w):
    o=[]
    for c in w.lower():
        c=AK.get(c,c if c in'bdklmnpqrstvwz' else base(c) if base(c) in'aeiu' else None)
        if c is None: return None
        if not o or o[-1]!=c: o.append(c)
    return o or None
def akkadian():
    """all with the case ending (-u, -û, -um) removed: the ending is the same for native words and loans"""
    st=lambda a: re.sub('(um|u|û|ū)$','',a); J=json.load(open(EXT+'epsd2_src.json')); P=json.load(open(DATA+'akkadian_pairs.json')); N={(x['cf'],x['gw']) for x in J if x['pos']=='N'}; loan,other={},{}
    plain=lambda s: ''.join(base(c) for c in s)
    ok=lambda a,cf: not cf.endswith('um') and plain(a)!=plain(cf)            # Sumerian spelling that is itself Akkadian (-um, or identical) = going the other way
    for a,v in P.items():
        if a in DROP or ' ' in a: continue
        if any(ok(a,cf) and (cf,gw) in N for cf,gw,_,_ in v): loan[a]=1
    for f in ('gloss-akk-x-stdbab','gloss-akk','gloss-akk-x-neoass'):
        for x in json.load(open(f'{EXT}oracc/{f}.json'))['entries']:
            a=x['cf']; a=a[:-1] if a.endswith('um') else a
            if x['pos']=='N' and a not in P and a==a.lower() and re.search('(u|û)$',a) and ' ' not in a: other[a]=1
    mk=lambda q: [(a,s) for a in sorted(q) for s in [sounds(st(a))] if s and len(s)>=2]; seen=set(); L=mk(loan); O=mk(other); return {'Sumerian':L,'native':O}
def sumerian():
    """one-word nouns with a spelled-out reading. Words ending in -um (longer than 4 letters) carry an Akkadian ending: Akkadian words used in Sumerian; the ending is removed."""
    J=json.load(open(EXT+'epsd2_src.json')); A,O,M={},{},{}
    for x in J:
        w=x['cf']
        if x['pos']!='N' or not re.fullmatch('[a-zŋšʾ]{2,}',w): continue
        if w.endswith('um') and len(w)>4: A[w[:-2]]=x
        else: O[w]=x
    mk=lambda q: [(w,s) for w in sorted(q) for s in [sounds(w)] if s and len(s)>=2]; return {'Akkadian':mk(A),'native':mk({k:v for k,v in O.items() if k not in A})},O
