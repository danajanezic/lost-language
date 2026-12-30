"""The tested detector applied to the question the project began with. FROZEN and committed before running.
Section 68's detector answers: do two languages share a layer of words that the known sources do not explain? Applied here to South Asia and
Mesopotamia: if the Indus people's language left words both in later South Asian languages and, through the trade attested in Mesopotamian records, in
Akkadian or Elamite, such a pair should share a layer that Indo-Aryan, Iranian and Arabic do not explain. Earlier sections looked for this with other
statistics and found nothing; the detector is new and passed its own test, so the question is put to it once, with controls.
DATA as in earlier sections: South Asian languages from the Jambu and NEL collections (meanings by matching glosses), Akkadian from the Oracc
glossaries, Sanskrit and Elamite from the survey. Modern meanings are left out.
RANKED: Tamil, Telugu, Kannada, Kurux, Brahui (Dravidian); Kharia, Santali, Mundari (Munda); Burushaski; Nihali; Sanskrit.
KNOWN SOURCES removed first: for Sanskrit, Avestan, Ancient Greek and Latin (its relatives) and Iranian; for all others, Old Indo-Aryan (Sanskrit),
  later Indo-Aryan, Iranian and Arabic. (Arabic matters: it is related to Akkadian and gave words to every South Asian language.)
DETECTION exactly as in section 68: count of remaining words with chance value at most .01, against 20 shuffles; detected if above all 20 and more than
  4 standard deviations over their mean.
CONTROLS, which decide whether the answers may be read at all:
  P (the detector sees a real layer in this kind of data): each of Tamil, Telugu, Kannada, Kharia, Santali against Sanskrit with NO sources removed.
    These languages are full of Indo-Aryan words. At least 4 of 5 must be detected.
  N (it does not see one where none is): each of the 11 ranked languages, with its known sources removed, against Mapudungun (Chile). At most 1 of 11
    may be detected.
QUESTION RUNS: each of the 11 ranked languages against Akkadian and against Elamite, known sources removed: 22 runs. With 22 runs and a bar of 4
  standard deviations, one detection by chance is unlikely but not impossible; any detection is printed with its ten best word pairs for inspection
  and is a lead to check, not a finding.
python run_indus_detector.py <ids cldf folder> <out folder/prefix> <southasia folder> x"""
import sys; _a=sys.argv[1:]; _oi=_a[1]; _sa=_a[2]; _ids=_a[0]
import find_layer as F
from find_layer import *
import southasia as SA, run_withheld as H, realdata as D
from paths import EXT
RANKED=['Tamil','Telugu','Kannada','Kurux','Brahui','Kharia','Santali','Mundari','Burushaski','Nihali','Sanskrit']
if __name__=='__main__':
    P=pd.read_csv(EXT+'wold/parameters.csv',dtype=str); modern=set(P[P.Semantic_field.str.contains('Modern',na=False)].Concepticon_ID.dropna()); W,K=SA.load(_sa,modern)[:2]
    I=pd.read_csv(_ids+'forms.csv',dtype=str,usecols=['Language_ID','Parameter_ID','Form']); Lg=pd.read_csv(_ids+'languages.csv',dtype=str).set_index('ID').Name; Pi=pd.read_csv(_ids+'parameters.csv',dtype=str).set_index('ID'); I['l']=I.Language_ID.map(Lg); I['con']=I.Parameter_ID.map(Pi.Concepticon_ID); I=I.dropna(subset=['con']); I=I[~I.con.isin(modern)]
    files={}
    def put(name,rows):
        d=pd.DataFrame(rows,columns=['meaning','form']).drop_duplicates(); d=d[d.form.str.len()>=2]; files[name]=f'{_oi}_{name.replace(" ","")}.csv'; d.to_csv(files[name],index=False); return len(d)
    for l in RANKED[:-1]+['Akkadian']: put(l,[(c,f) for c,f in zip(W[W.l==l].con,W[W.l==l].Form) if c not in modern])
    for l in ('Sanskrit','Elamite','Avestan','Ancient Greek','Latin'): put(l,[(c,SA.indological(f)) for c,f in zip(I[I.l==l].con,I[I.l==l].Form)])
    for k in ('Old Indo-Aryan','Indo-Aryan','Iranian','Arabic'): put('K '+k,[(c,f) for c,fs in K[k].items() for f in fs if c not in modern])
    Pw=P.set_index('ID'); Wall=pd.read_csv(EXT+'wold/forms.csv',dtype=str); m=Wall[(Wall.Language_ID=='Mapudungun')&Wall.Segments.notna()]; put('Mapudungun',[(c,''.join(D.segs(s))) for c,s in zip(m.Parameter_ID.map(Pw.Concepticon_ID),m.Segments) if isinstance(c,str) and c not in modern])
    known=lambda l: [files[x] for x in (('Avestan','Ancient Greek','Latin','K Iranian') if l=='Sanskrit' else ('K Old Indo-Aryan','K Indo-Aryan','K Iranian','K Arabic'))]
    out=[]
    def go(kind,a,b,ks):
        r=F.main(files[a],files[b],ks,f'{_oi}_{kind[0]}_{a}_{b}',quiet=True); d=r['data']; c=d.iloc[r['candidates']][:10]
        print(f'{kind}: {a} against {b}: {"DETECTED" if r["detected"] else "not detected"} ({r["z"]:.1f} sd) | borrowed list {len(r["borrowed"])} | candidates {len(r["candidates"])}'+(' | best pairs: '+'; '.join(f'{x.form}~{x.counterpart} ({x.meaning})' for x in c.itertuples()) if (r['detected'] and kind=='question') else ''),flush=True)
        out.append(dict(kind=kind,ranked=a,witness=b,detected=r['detected'],z=round(r['z'],2),borrowed=len(r['borrowed']),candidates=len(r['candidates'])))
    for a in ('Tamil','Telugu','Kannada','Kharia','Santali'): go('positive control',a,'Sanskrit',[])
    for a in RANKED: go('negative control',a,'Mapudungun',known(a))
    D_=pd.DataFrame(out); p=int(D_[D_.kind=='positive control'].detected.sum()); n=int(D_[D_.kind=='negative control'].detected.sum()); print(f'CONTROLS: positives detected {p} of 5 (need 4) | negatives detected {n} of 11 (at most 1) -> {"controls hold" if (p>=4 and n<=1) else "CONTROLS FAIL: the answers below may not be read"}',flush=True)
    for b in ('Akkadian','Elamite'):
        for a in RANKED: go('question',a,b,known(a))
    D_=pd.DataFrame(out); D_.to_csv(_oi+'_indus.csv',index=False); print('question runs detected:',int(D_[D_.kind=='question'].detected.sum()),'of 22')
