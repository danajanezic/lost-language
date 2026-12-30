"""Random pairs again, with a check that allows for neighbours. FROZEN, committed and pushed before running.
Section 212 was void (7 claims in 200 pairs) and its check wrongly asked for a third list even where the witness itself is the donor.
Here the draw is larger and a claim can be supported in either of two ways, both fixed beforehand and neither using my judgment:
PAIRS 500 ordered pairs of lists of different families in NorthEuraLex, fixed seed, none of section 212's 200; English and Russian
  lists left out and given as known sources. One run each. The candidate words of every claimed pair are saved.
A CLAIM IS SUPPORTED if (a) NEAR: the two languages' coordinates in the collection's table lie within 1,500 km of each other, so that
  direct contact is possible; or (b) BACKED: half or more of its candidate words are also candidates of the ranked list against one of
  the 12 donor lists of section 212 (a donor of the ranked list's family, and the witness itself, are skipped).
CHECKS Q1 at least 10 pairs claimed. Q2 at least 85 percent of the claims SUPPORTED. Q3 of the pairs more than 3,000 km apart, at most
  1 percent are claimed without being BACKED. GOAL all three.
Declared: NEAR shows that contact is possible, not that the listed words are loans; it is the weakest acceptable support and is
reported separately from BACKED. Section 212's seven claims were all NEAR or BACKED by this rule as far as I can tell from the map,
which is what suggested it; that is the only development.
python run_random_pairs2.py <northeuralex cldf folder> <out prefix> <results folder> x"""
import sys,os; _nel,_out,_res=sys.argv[1:4]; sys.argv=['x','/root/claude-science-work/claude-042486f3/.cache/span/ids/cldf/',_out,'x','x']
import find_layer as FL
import numpy as np,pandas as pd, realdata as D
if __name__=='__main__':
    F=pd.read_csv(_nel+'/forms.csv',dtype=str,low_memory=False); L=pd.read_csv(_nel+'/languages.csv',dtype=str); P=pd.read_csv(_nel+'/parameters.csv',dtype=str).set_index('ID').Concepticon_ID
    tmp=os.path.dirname(os.path.abspath(_out))+'/rnd2_tmp/'; os.makedirs(tmp,exist_ok=True); idn=L.set_index('Name').ID.to_dict(); fam=L.set_index('Name').Family.to_dict()
    def lst(name):
        fn=tmp+name.replace(' ','_').replace('(','').replace(')','')+'.csv'
        if not os.path.exists(fn):
            d=F[(F.Language_ID==idn[name])&F.Segments.notna()].copy(); d['meaning']=d.Parameter_ID.map(P); d=d.dropna(subset=['meaning']); d['form']=[''.join(D.segs(x)) for x in d.Segments]; d.drop_duplicates(['form','meaning'])[['form','meaning']].to_csv(fn,index=False)
        return fn
    names=sorted(n for n in fam if n not in ('English','Russian')); K=[lst('English'),lst('Russian')]
    DON=['Standard Arabic','Western Farsi','Turkish','Tatar','German','Swedish','Latin','French','Mandarin Chinese','Hindi','Khalkha Mongolian','Finnish']
    old=pd.read_csv(_res+'/random_pairs.csv'); seen=set(zip(old.ranked,old.witness)); G=pd.read_csv(_nel+'/parameters.csv',dtype=str).drop_duplicates('Concepticon_ID').set_index('Concepticon_ID').Concepticon_Gloss
    LL=L.set_index('Name')[['Latitude','Longitude']].astype(float)
    def km(a,b):
        la,lo,lb,lob=np.radians([LL.Latitude[a],LL.Longitude[a],LL.Latitude[b],LL.Longitude[b]]); h=np.sin((lb-la)/2)**2+np.cos(la)*np.cos(lb)*np.sin((lob-lo)/2)**2; return float(2*6371*np.arcsin(np.sqrt(h)))
    rng=np.random.default_rng(20270108); pairs=[]; words=[]
    while len(pairs)<500:
        a,b=[str(x) for x in rng.choice(names,2,replace=False)]
        if fam[a]==fam[b] or (a,b) in seen: continue
        seen.add((a,b)); pairs.append((a,b))
    out=[]; cache={}
    def donor_meanings(a,d):
        if (a,d) not in cache:
            r=FL.main(lst(a),lst(d),K,tmp+'o',quiet=True); cache[(a,d)]=set(r['data'].iloc[r['candidates']].meaning.astype(str))
        return cache[(a,d)]
    for a,b in pairs:
        r=FL.main(lst(a),lst(b),K,tmp+'o',quiet=True); C=r['data'].iloc[r['candidates']]; row=dict(ranked=a,witness=b,family_ranked=fam[a],family_witness=fam[b],km=round(km(a,b)),z=round(r['z'],1),candidates=len(C),claimed=bool(r['claimed']))
        if r['claimed']:
            ms=list(C.meaning.astype(str)); by={}
            for d in DON:
                if fam[d]==fam[a] or d==b or d==a: continue
                dm=donor_meanings(a,d); by[d]=sum(m in dm for m in ms)
            anyb=sum(any(m in cache[(a,d)] for d in by) for m in ms); row['backed_words']=anyb; row['backed_share']=round(anyb/len(ms),2); row['backed']=bool(anyb/len(ms)>=.5); row['best_donor']=max(by,key=by.get) if by else ''; row['best_donor_words']=max(by.values()) if by else 0; row['near']=bool(row['km']<=1500); row['supported']=bool(row['near'] or row['backed']); words+=[dict(ranked=a,witness=b,form=f,counterpart=k,meaning=G.get(str(m),m),backed=any(str(m) in cache[(a,d)] for d in by)) for f,k,m in zip(C.form,C.counterpart,C.meaning)]
        out.append(row); print(row,flush=True)
    o=pd.DataFrame(out); o.to_csv(_out+'_random_pairs2.csv',index=False); pd.DataFrame(words).to_csv(_out+'_random_pairs2_words.csv',index=False); c=o[o.claimed]; pd.set_option('display.width',260); print(c.drop(columns=['claimed']).to_string(index=False))
    n=len(c); q2=int(c.supported.sum()) if n else 0; far=o[o.km>3000]; bad=int((far.claimed&~far.backed.fillna(False).astype(bool)).sum())
    print(f"pairs {len(o)} | Q1 claimed {n} (needed 10) | Q2 supported {q2} of {n} (needed 85 percent): near {int(c.near.sum()) if n else 0}, backed {int(c.backed.sum()) if n else 0}, both {int((c.near&c.backed).sum()) if n else 0} | Q3 pairs over 3,000 km apart {len(far)}, claimed without backing {bad} (at most 1 percent) | GOAL {'MET' if n>=10 and q2/n>=.85 and bad<=.01*len(far) else 'MISSED'} | unclaimed: most candidates {int(o[~o.claimed].candidates.max())}"); print('DONE')
