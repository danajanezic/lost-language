"""The South Asia and Mesopotamia question with the shuffle corrected (review issue #58). FROZEN and committed before running.
The reviewer found a fault in the detector of find_layer.py, which sections 71 and 72 used: it shuffled the ranked language's meanings over ALL its
words, including meanings the witness lacks, so fewer words had a counterpart under the shuffle than for real (Telugu against Akkadian: 290 for real,
110 on average shuffled). Fewer comparisons mean fewer chance hits, a null that is too low, and detections that are too easy. With the same words
compared under the shuffle the reviewer's two Telugu detections of section 72 disappear (1.8 and 0.4 standard deviations).
(The detector of sections 68, 76 and 77 shuffles the witness's meanings and does not have this fault; the reviewer notes this too.)
FIX, now in find_layer.py: meanings are shuffled only among the ranked words that have a counterpart, so the number compared is the same for real and
shuffled. Bar: 5 standard deviations above the shuffled mean and above all 20 shuffles (the bar of section 77).
Everything else is run_indus_detector2.py: one word per meaning, no kinship or function-word meanings, three sounds or more, same known sources.
CONTROLS, which decide whether the question runs may be read:
  P Tamil, Telugu, Kannada, Kharia, Santali against Sanskrit, nothing removed: at least 4 of 5 detected.
  N each of the 11 ranked languages, known sources removed, against Mapudungun, Yaqui and Hawaiian: at most 2 of 33 detected.
QUESTION RUNS: the 11 languages against Akkadian and against Elamite.
python run_indus_detector3.py <ids cldf folder> <out folder/prefix> <southasia folder> x"""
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
    known=lambda l: [files[x] for x in (('Avestan','Ancient Greek','Latin','K Iranian') if l=='Sanskrit' else ('K Old Indo-Aryan','K Indo-Aryan','K Iranian','K Arabic'))]
    out=[]
    def go(kind,a,b,ks):
        r=F.main(files[a],files[b],ks,f'{_oi}_{kind[0]}_{a}_{b}',quiet=True); d=r['data']; c=d.iloc[r['candidates']][:10]
        print(f'{kind}: {a} against {b}: {"DETECTED" if r["detected"] else "not detected"} ({r["z"]:.1f} sd) | borrowed list {len(r["borrowed"])} | candidates {len(r["candidates"])}'+(' | best pairs: '+'; '.join(f'{x.form}~{x.counterpart} ({x.meaning})' for x in c.itertuples()) if (r['detected'] and kind=='question') else ''),flush=True)
        out.append(dict(kind=kind,ranked=a,witness=b,detected=r['detected'],z=round(r['z'],2),borrowed=len(r['borrowed']),candidates=len(r['candidates'])))
    for a in ('Tamil','Telugu','Kannada','Kharia','Santali'): go('positive control',a,'Sanskrit',[])
    for far in ('Mapudungun','Yaqui','Hawaiian'):
        for a in RANKED: go('negative control',a,far,known(a))
    D_=pd.DataFrame(out); p=int(D_[D_.kind=='positive control'].detected.sum()); n=int(D_[D_.kind=='negative control'].detected.sum()); hold=(p>=4 and n<=2); print(f'CONTROLS: positives detected {p} of 5 (need 4) | negatives detected {n} of 33 (at most 2) -> {"controls hold: the question runs may be read" if hold else "CONTROLS FAIL: the question runs below may not be read"}',flush=True)
    for b in ('Akkadian','Elamite'):
        for a in RANKED: go('question',a,b,known(a))
    D_=pd.DataFrame(out); D_.to_csv(_oi+'_indus3.csv',index=False); print('question runs detected:',int(D_[D_.kind=='question'].detected.sum()),'of 22')
