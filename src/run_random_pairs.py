"""Random pairs of unrelated lists: are the tool's claims backed by a donor list? FROZEN, committed and pushed before running.
Every test since section 178 chose its pairs by a source. This one draws pairs at random and asks what a claim is worth when nothing
is known beforehand, with an automatic check in place of my reading of the words.
PAIRS 200 ordered pairs (ranked, witness) drawn with a fixed seed among the 107 lists of NorthEuraLex, of different families.
  Known sources English and Russian (lists that are themselves English or Russian are left out of the draw). One run each.
CHECK OF A CLAIM for each claimed pair the ranked list is also run against each of 12 DONOR lists of the collection (Standard Arabic,
  Western Farsi, Turkish, Tatar, German, Swedish, Latin, French, Mandarin Chinese, Hindi, Khalkha Mongolian, Finnish; a donor of the
  ranked list's own family is skipped, and so is the witness itself), same known sources. A candidate word of the pair is BACKED if
  its meaning is also a candidate meaning of the ranked list against at least one donor list. A claimed pair is BACKED if half or
  more of its candidate words are backed.
CHECKS Q1 at least 10 pairs are claimed (otherwise void). Q2 at least 70 percent of the claimed pairs are BACKED. GOAL both.
REPORTED the share of pairs claimed, and for each claimed pair its families, candidates and backed share.
Declared: an unbacked claim is not shown to be false: two neighbours can share words of a language that has no list here (Chukchi with
Yupik, Tungusic with Mongolic), and those count against the goal all the same. A backed claim is not shown to have that donor as its
source, only that the shared words also stand in a third list. Nothing was run to choose the donors or the threshold.
python run_random_pairs.py <northeuralex cldf folder> <out prefix> x x"""
import sys,os; _nel,_out=sys.argv[1:3]; sys.argv=['x','/root/claude-science-work/claude-042486f3/.cache/span/ids/cldf/',_out,'x','x']
import find_layer as FL
import numpy as np,pandas as pd, realdata as D
if __name__=='__main__':
    F=pd.read_csv(_nel+'/forms.csv',dtype=str,low_memory=False); L=pd.read_csv(_nel+'/languages.csv',dtype=str); P=pd.read_csv(_nel+'/parameters.csv',dtype=str).set_index('ID').Concepticon_ID
    tmp=os.path.dirname(os.path.abspath(_out))+'/rnd_tmp/'; os.makedirs(tmp,exist_ok=True); idn=L.set_index('Name').ID.to_dict(); fam=L.set_index('Name').Family.to_dict()
    def lst(name):
        fn=tmp+name.replace(' ','_').replace('(','').replace(')','')+'.csv'
        if not os.path.exists(fn):
            d=F[(F.Language_ID==idn[name])&F.Segments.notna()].copy(); d['meaning']=d.Parameter_ID.map(P); d=d.dropna(subset=['meaning']); d['form']=[''.join(D.segs(x)) for x in d.Segments]; d.drop_duplicates(['form','meaning'])[['form','meaning']].to_csv(fn,index=False)
        return fn
    names=sorted(n for n in fam if n not in ('English','Russian')); K=[lst('English'),lst('Russian')]
    DON=['Standard Arabic','Western Farsi','Turkish','Tatar','German','Swedish','Latin','French','Mandarin Chinese','Hindi','Khalkha Mongolian','Finnish']
    rng=np.random.default_rng(20270107); pairs=[]; seen=set()
    while len(pairs)<200:
        a,b=[str(x) for x in rng.choice(names,2,replace=False)]
        if fam[a]==fam[b] or (a,b) in seen: continue
        seen.add((a,b)); pairs.append((a,b))
    out=[]; cache={}
    def donor_meanings(a,d):
        if (a,d) not in cache:
            r=FL.main(lst(a),lst(d),K,tmp+'o',quiet=True); cache[(a,d)]=set(r['data'].iloc[r['candidates']].meaning.astype(str))
        return cache[(a,d)]
    for a,b in pairs:
        r=FL.main(lst(a),lst(b),K,tmp+'o',quiet=True); C=r['data'].iloc[r['candidates']]; row=dict(ranked=a,witness=b,family_ranked=fam[a],family_witness=fam[b],z=round(r['z'],1),candidates=len(C),claimed=bool(r['claimed']))
        if r['claimed']:
            ms=list(C.meaning.astype(str)); by={}
            for d in DON:
                if fam[d]==fam[a] or d==b or d==a: continue
                dm=donor_meanings(a,d); by[d]=sum(m in dm for m in ms)
            anyb=sum(any(m in cache[(a,d)] for d in by) for m in ms); row['backed_words']=anyb; row['backed_share']=round(anyb/len(ms),2); row['backed']=bool(anyb/len(ms)>=.5); row['best_donor']=max(by,key=by.get) if by else ''; row['best_donor_words']=max(by.values()) if by else 0
        out.append(row); print(row,flush=True)
    o=pd.DataFrame(out); o.to_csv(_out+'_random_pairs.csv',index=False); c=o[o.claimed]; pd.set_option('display.width',250); print(c.drop(columns=['claimed']).to_string(index=False))
    n=len(c); q2=int(c.backed.sum()) if n else 0
    print(f"pairs {len(o)} | claimed {n} ({n/len(o):.2f}) (needed 10) | Q2 backed {q2} of {n} (needed 70 percent) | GOAL {'MET' if n>=10 and q2/n>=.7 else ('VOID' if n<10 else 'MISSED')} | unclaimed pairs: most candidates {int(o[~o.claimed].candidates.max())}"); print('DONE')
