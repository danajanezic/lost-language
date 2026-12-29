"""Word lists for South Asia and the lands it traded with, with meanings matched to the survey's (Concepticon) meanings and sounds in one notation.
Sources: NorthEuraLex (IPA), the Jambu database (moli-mandala/data; dictionaries of Dravidian, Munda, Burushaski, Nihali, Indo-Aryan), IDS (Sanskrit, Elamite),
ePSD2 (Sumerian), Oracc glossaries (Akkadian). Jambu gives no clear reuse license, so its words are read from a local copy and not redistributed."""
import csv,re,json,html,collections,unicodedata as U,pandas as pd
from paths import EXT
import run_confirm as C, realdata as D
SA=None; csv.field_size_limit(10**9)
FAMILY=dict(Tamil='Dravidian',Kannada='Dravidian',Telugu='Dravidian',Kota='Dravidian',Toda='Dravidian',Gondi='Dravidian',Kurux='Dravidian',Brahui='Dravidian',Santali='Munda',Mundari='Munda',Ho='Munda',Kharia='Munda',Gorum='Munda',Remo='Munda',Korku='Munda',Korwa='Munda',Burushaski='Burushaski',Nihali='Nihali',Sanskrit='Indo-European',Sumerian='Sumerian',Akkadian='Semitic',Elamite='Elamite')
JAMBU=dict(Kota='Kota',Toda='Toda',Gondi='Gondi',Kurux='Kurux',Brahui='Brahui',sa='Santali',mu='Mundari',ho='Ho',kh='Kharia',go='Gorum',re='Remo',ko='Korku',kw='Korwa',Bur='Burushaski',Ni='Nihali')
KNOWN=dict(Sk='Old Indo-Aryan',Pk='Old Indo-Aryan',Pa='Old Indo-Aryan',H='Indo-Aryan',M='Indo-Aryan',B='Indo-Aryan',Or='Indo-Aryan',P='Indo-Aryan',S='Indo-Aryan',G='Indo-Aryan',N='Indo-Aryan',K='Indo-Aryan',Sh='Indo-Aryan',Kho='Indo-Aryan',Mth='Indo-Aryan',hal='Indo-Aryan'); KNOWN['Indo-Aryan']='Old Indo-Aryan'
NEL={'Tamil':'Tamil','Kannada':'Kannada','Telugu':'Telugu','Burushaski':'Burushaski'}
IND={'c':'ʧ','j':'ʤ','y':'j','ś':'ʃ','ṣ':'ʃ','š':'ʃ','ž':'ʒ','ñ':'ɲ','ṅ':'ŋ','ṁ':'m','ṃ':'m','ḫ':'x','ḥ':'h','ṛ':'r','ṟ':'r','ʔ':'ʔ','ḻ':'l'}
def indological(w):
    """transliteration used by Indologists (and Assyriologists) to the notation of the scorer; an h after a stop marks breathiness and is dropped"""
    w=U.normalize('NFC',html.unescape(re.sub('<.*?>','',str(w)))).lower(); w=re.sub(r'\(.*?\)|\[.*?\]|\{.*?\}',' ',w); w=re.split(r'[,;/~=]| - ',w)[0].strip(' *?-:.†°'); w=re.split(r'\s',w)[0] if w.count(' ')>1 else w
    w=re.sub(r'(?<=[bpdtgkcjṭḍćɡʈɖʧʤʨɟq])[hʰʱ]','',w); return ''.join(IND.get(c,c) for c in w if c not in '-+·ˈˌ\'’.‘0123456789*')
def glosses():
    M=collections.defaultdict(set); g=lambda x: re.sub(r'\s+',' ',re.sub(r'\(.*?\)|^the |^to |^a |^an ','',html.unescape(re.sub('<.*?>','',x)).lower())).strip(' .!?')
    P=pd.read_csv(EXT+'wold/parameters.csv',dtype=str)
    for n,c in list(zip(P.Name,P.Concepticon_ID))+list(zip(C.P.Name,C.P.Concepticon_ID)):
        if isinstance(c,str) and isinstance(n,str):
            v='V:' if n.lower().startswith('to ') else ''
            for p in re.split(r'[,/;]| or ',n.lower()):
                if len(g(p))>1: M[g(p)].add((c,n))
    return M,g
def concepts(M,g,gl):
    """meanings of the first two senses of a dictionary gloss that equal a survey meaning"""
    gl=re.split(r'\bDED|<i>Voc|\. ',str(gl))[0]; o=[]
    for s in re.split(r'[;,/]| or ',gl)[:3]:
        k=g(s)
        if k in M: o+=[x for x in sorted(M[k],key=str)][:2]
    return list(dict.fromkeys(o))[:3]
def load(folder,modern=()):
    """returns words of the recipients (l, con, mean, Form) and dictionaries of known sources {name: {concept: forms}}"""
    M,g=glosses(); rows=[]; K=collections.defaultdict(lambda: collections.defaultdict(set)); P={r['ID']:r for r in csv.DictReader(open(folder+'nel/parameters.csv',encoding='utf8'))}; L={r['ID']:r['Name'] for r in csv.DictReader(open(folder+'nel/languages.csv',encoding='utf8'))}
    for r in csv.DictReader(open(folder+'nel/forms.csv',encoding='utf8')):
        n=L[r['Language_ID']]; c=P[r['Parameter_ID']].get('Concepticon_ID'); f=''.join(D.segs(r['Segments']))
        if c and n in NEL: rows.append((NEL[n],c,P[r['Parameter_ID']].get('Concepticon_Gloss',''),f))
        if c and n in('Hindi','Bengali'): K['Indo-Aryan'][c].add(f)
        if c and n in('Northern Pashto','Western Farsi','Persian','Pashto','Northern Kurdish'): K['Iranian'][c].add(f)
        if c and n in('Standard Arabic','Arabic'): K['Arabic'][c].add(f)
    for r in csv.DictReader(open(folder+'jambu/forms_full.csv',encoding='utf8')):
        k=r['Language_ID']
        if k not in JAMBU and k not in KNOWN and k not in('Psht','Pers','Pahl','MPrs','Ar'): continue
        if not r['Gloss'] or r['Status']=='rejected': continue
        cs=concepts(M,g,r['Gloss'])
        if not cs: continue
        f=re.sub(r'\+.*','',r['Phonemic']) if r['Phonemic'] and k in JAMBU else indological(r['Form'])
        f=re.sub(r'(?<=[bpdtgkcjṭḍćɡʈɖʧʤʨɟʃʂɕ])[hʰʱ]','',f)
        if len(f)<2 or re.search('[ऀ-ॿঀ-৿଀-୿஀-௿]',f): continue
        for c,n in cs:
            if k in JAMBU: rows.append((JAMBU[k],c,n,f))
            else: K[KNOWN.get(k,'Arabic' if k=='Ar' else 'Iranian')][c].add(f)
    F=C.F; A=F[F.l.isin(['Sanskrit','Elamite','Sumerian'])]; rows+=[(a,b,c,indological(d)) for a,b,c,d in A[['l','con','mean','Form']].itertuples(index=False)]
    for n,s in (('Old Indo-Aryan','Sanskrit'),('Iranian','Persian'),('English','English'),('Arabic','Arabic'),('Portuguese','Portuguese')):
        for c,f in F[F.l==s][['con','Form']].itertuples(index=False): K[n][c].add(indological(f) if s=='Sanskrit' else C.clean(f))
    for x in ('gloss-akk-x-stdbab','gloss-akk','gloss-akk-x-neoass'):
        for e in json.load(open(f'{EXT}oracc/{x}.json'))['entries']:
            f=re.sub('(um|u|û|ū|am|im)$','',e['cf'])
            for c,n in concepts(M,g,e['gw']): rows.append(('Akkadian',c,n,indological(f)))
    W=pd.DataFrame(rows,columns=['l','con','mean','Form']).drop_duplicates(['l','con','Form']); return W[~W.con.isin(modern)&(W.Form.str.len()>1)].reset_index(drop=True),K
