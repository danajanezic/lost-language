"""The South Asia and Mesopotamia question with what has been learned since section 86. FROZEN and committed before running.
Section 86 ran eleven South Asian languages against Akkadian and against Elamite, one witness at a time, and found nothing. New since then:
a SUMERIAN list (ePSD2; Sumer was the trading partner of the Indus cities, and section 152 shows the tool finds real loans in it), the
recipe of several witnesses in one list (sections 141, 143), the claim rule (section 136) and --more (section 147).
QUESTION RUNS each of the 11 languages (Tamil, Telugu, Kannada, Kurux, Brahui, Kharia, Santali, Mundari, Burushaski, Nihali, Sanskrit), known
  sources removed as in section 86, against (1) Sumerian and (2) Sumerian, Akkadian and Elamite in one list; each plain and with --more.
CONTROLS, which decide whether the question runs may be read (claim = detected and ten candidates or more):
  P Tamil, Telugu, Kannada, Kharia, Santali against Sanskrit, nothing removed: at least 4 of 5 claimed.
  N each of the 11 languages against Mapudungun, Yaqui and Hawaiian: at most 1 of 33 claimed.
No goal is set for the question runs: any claim is reported with its words and read against the handbooks; no claim is reported as such, with
the bound of section 82 on what that can exclude (some forty recognisable everyday words, not a handful of trade terms).
Lists and filters as in run_indus_detector3.py. python run_indus4.py <ids cldf folder> <out folder/prefix> <southasia folder> x"""
import sys; _a=sys.argv[1:]; _oi=_a[1]; _sa=_a[2]; _ids=_a[0]
import find_layer as F
from find_layer import *
import southasia as SA, realdata as D
from paths import EXT
RANKED=['Tamil','Telugu','Kannada','Kurux','Brahui','Kharia','Santali','Mundari','Burushaski','Nihali','Sanskrit']
if __name__=='__main__':
    P=pd.read_csv(EXT+'wold/parameters.csv',dtype=str); modern=set(P[P.Semantic_field.str.contains('Modern',na=False)].Concepticon_ID.dropna()); W,K=SA.load(_sa,modern)[:2]
    I=pd.read_csv(_ids+'forms.csv',dtype=str,usecols=['Language_ID','Parameter_ID','Form']); Lg=pd.read_csv(_ids+'languages.csv',dtype=str).set_index('ID').Name; Pi=pd.read_csv(_ids+'parameters.csv',dtype=str).set_index('ID'); I['l']=I.Language_ID.map(Lg); I['con']=I.Parameter_ID.map(Pi.Concepticon_ID); I=I.dropna(subset=['con']); I=I[~I.con.isin(modern)]
    files={}
    bad=set(P[P.Semantic_field.isin(['Kinship','Miscellaneous function words'])|(P.Semantic_category=='Function word')].Concepticon_ID.dropna())
    def put(name,rows,one=True):
        d=pd.DataFrame(rows,columns=['meaning','form']); d=d[d.form.astype(str).str.len()>=2]
        if one:
            d=d[~d.meaning.isin(bad)]; d=d[[len(cd(f))>=3 for f in d.form]]; d=d.groupby(['meaning','form']).size().reset_index(name='n').sort_values(['meaning','n','form'],ascending=[True,False,True]).drop_duplicates('meaning')[['meaning','form']]
        else: d=d.drop_duplicates()
        files[name]=f'{_oi}_{name.replace(" ","")}.csv'; d.to_csv(files[name],index=False); return len(d)
    for l in RANKED[:-1]+['Akkadian']: put(l,[(c,f) for c,f in zip(W[W.l==l].con,W[W.l==l].Form) if c not in modern])
    for l in ('Sanskrit','Elamite'): put(l,[(c,SA.indological(f)) for c,f in zip(I[I.l==l].con,I[I.l==l].Form)])
    for l in ('Avestan','Ancient Greek','Latin'): put(l,[(c,SA.indological(f)) for c,f in zip(I[I.l==l].con,I[I.l==l].Form)],one=False)
    for k in ('Old Indo-Aryan','Indo-Aryan','Iranian','Arabic'): put('K '+k,[(c,f) for c,fs in K[k].items() for f in fs if c not in modern],one=False)
    Pw=P.set_index('ID'); Wall=pd.read_csv(EXT+'wold/forms.csv',dtype=str)
    for far in ('Mapudungun','Yaqui','Hawaiian'): m=Wall[(Wall.Language_ID==far)&Wall.Segments.notna()]; put(far,[(c,''.join(D.segs(x))) for c,x in zip(m.Parameter_ID.map(Pw.Concepticon_ID),m.Segments) if isinstance(c,str) and c not in modern])
    import json,re,collections as _c
    g_=lambda x: re.sub(r'\\(.*?\\)|^the |^to ','',str(x).lower()).strip(); M_=_c.defaultdict(set)
    for r_ in Pi.dropna(subset=['Concepticon_ID']).itertuples():
        for p_ in re.split('[,/;]',str(r_.Name).lower()):
            if g_(p_): M_[g_(p_)].add(r_.Concepticon_ID)
    put('Sumerian',[(c,x['cf']) for x in json.load(open(EXT+'epsd2_src.json')) if ' ' not in x['cf'] and int(x['freq'] or 0)>=5 for c in M_.get(g_(x['gw']),()) if c not in modern],one=False)
    files['Mesopotamia']=f'{_oi}_Mesopotamia.csv'; pd.concat([pd.read_csv(files[x],dtype=str) for x in ('Sumerian','Akkadian','Elamite')]).drop_duplicates().to_csv(files['Mesopotamia'],index=False)
    known=lambda l: [files[x] for x in (('Avestan','Ancient Greek','Latin','K Iranian') if l=='Sanskrit' else ('K Old Indo-Aryan','K Indo-Aryan','K Iranian','K Arabic'))]
    out=[]
    def go(kind,a,b,ks,more=False):
        r=F.main(files[a],files[b],ks,f'{_oi}_{kind[0]}_{a}_{b}',quiet=True,more=more); d=r['data']; c=d.iloc[r['candidates']][:12]
        print(f'{kind}{" --more" if more else ""}: {a} against {b}: {"DETECTED" if r["detected"] else "not detected"} ({r["z"]:.1f} sd) | candidates {len(r["candidates"])} | {"CLAIMED" if r["claimed"] else "no claim"}'+(' | best pairs: '+'; '.join(f'{x.form}~{x.counterpart} ({x.meaning})' for x in c.itertuples()) if len(c)>=3 and kind=='question' else ''),flush=True)
        out.append(dict(kind=kind,more=more,ranked=a,witness=b,detected=r['detected'],z=round(r['z'],2),candidates=len(r['candidates']),claimed=r['claimed']))
    for a in ('Tamil','Telugu','Kannada','Kharia','Santali'): go('positive control',a,'Sanskrit',[])
    for far in ('Mapudungun','Yaqui','Hawaiian'):
        for a in RANKED: go('negative control',a,far,known(a))
    D_=pd.DataFrame(out); p=int(D_[D_.kind=='positive control'].claimed.sum()); n=int(D_[D_.kind=='negative control'].claimed.sum()); hold=(p>=4 and n<=1); print(f'CONTROLS: positives claimed {p} of 5 (need 4) | negatives claimed {n} of 33 (at most 1; detector alone {int(D_[D_.kind=="negative control"].detected.sum())}) -> {"controls hold: the question runs may be read" if hold else "CONTROLS FAIL: the question runs below may not be read"}',flush=True)
    for b in ('Sumerian','Mesopotamia'):
        for a in RANKED:
            go('question',a,b,known(a)); go('question',a,b,known(a),more=True)
    D_=pd.DataFrame(out); D_.to_csv(_oi+'_indus4.csv',index=False); q=D_[D_.kind=='question']; print('question runs claimed: plain',int(q[~q.more].claimed.sum()),'of 22; with --more',int(q[q.more].claimed.sum()),'of 22; detected plain',int(q[~q.more].detected.sum())); print('DONE')
