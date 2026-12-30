"""Does the output show when the source is NOT among the lists given? FROZEN, committed and pushed before running.
Sections 214 and 215: among donor lists that include the true source it comes first in 49 of 53 claimed pairs, but if it is missing the
nearest list given comes first and nothing shows the error. For the lost-language question that is the point that matters. A possible
sign: the SHARE of a pair's candidate words that the best donor list also holds. From the saved tables of those sections, with the
true source among the donors: 0.23 to 1.00 (Spanish pairs, median .57), .56 to .84 and .58 to .97 (Russian pairs); 50 of 53 pairs
at .30 or more.
RULE a claimed pair's layer is EXPLAINED by the given lists if the best donor's share is .30 or more; otherwise UNEXPLAINED, which is
read as: the source of these shared words is not among the lists given.
TEST the same 54 pairs (25 Spanish and 10 Russian of section 214 in the series; 19 Russian of section 215 in NorthEuraLex), run again
with a donor set from which the true source AND ITS WHOLE FAMILY are withheld, and which holds no list known as a borrower of it:
  Spanish pairs: German, Russian, Polish, Persian, Finnish, Hungarian, Azerbaijani, Sanskrit.
  Russian pairs of the series: German, Latin, Spanish, Persian, Finnish, Sanskrit.
  Russian pairs of NorthEuraLex: German, Swedish, Latin, French, Turkish, Western Farsi, Standard Arabic, Mandarin Chinese, Hindi.
Known source English as before.
CHECKS Q1 with the family withheld, at least 85 percent of the claimed pairs come out UNEXPLAINED.
  Q2 (from the saved tables, in-sample, restated by the script) with the source given, at least 85 percent come out EXPLAINED.
  GOAL both.
Declared: the threshold was set on the with-source tables, so Q2 is not a test; Q1 is, since no pair has been run against these donor
sets. A donor list that is itself a borrower of the source would explain the words at one remove (Azerbaijani scored nearly as high
as Russian in section 214), which is why such lists are kept out here; in real use that cannot be known, and an EXPLAINED verdict
means only that some given list holds the words, not that it is their source. The Caucasus lists also share Persian words with the
Volga lists; Persian is among the donors and may explain part of those pairs truthfully.
python run_unexplained.py <ids cldf folder> <out prefix> <northeuralex cldf folder> <results folder>"""
import sys,os,itertools; _ids,_out,_nel,_res=sys.argv[1:5]
import find_layer as FL
import numpy as np,pandas as pd, realdata as D
if __name__=='__main__':
    I=pd.read_csv(_ids+'/forms.csv',dtype=str,usecols=['Language_ID','Parameter_ID','Form']); il=pd.read_csv(_ids+'/languages.csv',dtype=str); ip=pd.read_csv(_ids+'/parameters.csv',dtype=str).set_index('ID').Concepticon_ID
    F=pd.read_csv(_nel+'/forms.csv',dtype=str,low_memory=False); L=pd.read_csv(_nel+'/languages.csv',dtype=str); P=pd.read_csv(_nel+'/parameters.csv',dtype=str).set_index('ID').Concepticon_ID; idn=L.set_index('Name').ID.to_dict()
    tmp=os.path.dirname(os.path.abspath(_out))+'/unx_tmp/'; os.makedirs(tmp,exist_ok=True)
    def sl(name):
        assert (il.Name==name).sum()==1,name; fn=tmp+'i_'+name.replace(' ','_').replace('(','').replace(')','')+'.csv'
        if not os.path.exists(fn): d=I[I.Language_ID==il[il.Name==name].ID.iloc[0]]; pd.DataFrame(dict(form=d.Form,meaning=d.Parameter_ID.map(ip))).dropna().to_csv(fn,index=False)
        return fn
    def nl(name):
        assert name in idn,name; fn=tmp+'n_'+name.replace(' ','_').replace('(','').replace(')','')+'.csv'
        if not os.path.exists(fn):
            d=F[(F.Language_ID==idn[name])&F.Segments.notna()].copy(); d['meaning']=d.Parameter_ID.map(P); d=d.dropna(subset=['meaning']); d['form']=[''.join(D.segs(x)) for x in d.Segments]; d.drop_duplicates(['form','meaning'])[['form','meaning']].to_csv(fn,index=False)
        return fn
    a=pd.read_csv(_res+'/name_source.csv'); b=pd.read_csv(_res+'/name_source_nel.csv'); b['truth']='Russian'
    G=[('series, Spanish',sl,[(x,y) for x,y in zip(a[a.truth=='Spanish'].ranked,a[a.truth=='Spanish'].witness)],['German','Russian','Polish','Persian','Finnish','Hungarian','Azerbaijani','Sanskrit']),
       ('series, Russian',sl,[(x,y) for x,y in zip(a[a.truth=='Russian'].ranked,a[a.truth=='Russian'].witness)],['German','Latin','Spanish','Persian','Finnish','Sanskrit']),
       ('NorthEuraLex, Russian',nl,[(x,y) for x,y in zip(b.ranked,b.witness)],['German','Swedish','Latin','French','Turkish','Western Farsi','Standard Arabic','Mandarin Chinese','Hindi'])]
    out=[]
    for tag,lf,pairs,donors in G:
        EN=[lf('English')]; cache={}
        for x,y in pairs:
            r=FL.main(lf(x),lf(y),EN,tmp+'o',quiet=True); ms=list(r['data'].iloc[r['candidates']].meaning.astype(str)); row=dict(group=tag,ranked=x,witness=y,candidates=len(ms),claimed=bool(r['claimed']))
            if r['claimed']:
                sc={}
                for d in donors:
                    if (x,d) not in cache: q=FL.main(lf(x),lf(d),EN,tmp+'o',quiet=True); cache[(x,d)]=set(q['data'].iloc[q['candidates']].meaning.astype(str))
                    sc[d]=sum(m in cache[(x,d)] for m in ms)
                best=max(sc,key=sc.get); row['best_donor']=best; row['best_words']=sc[best]; row['share']=round(sc[best]/len(ms),2); row['unexplained']=bool(sc[best]/len(ms)<.30)
            out.append(row); print(row,flush=True)
    o=pd.DataFrame(out); o.to_csv(_out+'_unexplained.csv',index=False); pd.set_option('display.width',250); print(o.to_string(index=False)); c=o[o.claimed]; g=c.groupby('group',sort=False).unexplained.agg(['sum','count']); print(g.to_string())
    w=pd.concat([a[a.claimed],b[b.claimed]]); w['share']=w.scores.map(lambda s:int(s.split()[0].split(':')[1]))/w.candidates; q2=int((w.share>=.30).sum()); q1=int(c.unexplained.sum())
    print(f"Q1 family withheld: UNEXPLAINED {q1} of {len(c)} = {q1/len(c):.2f} (needed .85) | Q2 source given (saved tables): EXPLAINED {q2} of {len(w)} = {q2/len(w):.2f} (needed .85) | GOAL {'MET' if q1/len(c)>=.85 and q2/len(w)>=.85 else 'MISSED'} | shares with the family withheld: median {c.share.median()}, highest {c.share.max()}"); print('DONE')
