"""Would retroflex consonants and vowel length help the scorer? (issue #39) FROZEN and committed before running.
The scorer reduces every word to 38 broad sounds, so Sanskrit daṇḍá and a word danda look the same. Before rebuilding the scorer, this run measures
whether the dropped distinctions carry any signal in loans whose source is known.
  pairs      Old Indo-Aryan words that Turner derives from Dravidian, linked by the present scorer (probability .5 or more, one meaning per word) to a
             Tamil word and, separately, to a Proto-Dravidian form. These are the nearest thing to known old loans with both spellings on hand.
  features   R: the word has a retroflex consonant (ṭ ḍ ṇ ḷ ḻ ṣ)        L: the first vowel of the word is long (ā ī ū ē ō, or Sanskrit e and o)
  agreement  share of linked pairs in which both words have the feature or both lack it
  chance     the same share when each Old Indo-Aryan word of the linked set is paired with every partner word of the linked set but its own
  log-odds   log of (agree / disagree) among linked pairs minus the same among chance pairs; 95 percent interval from 2,000 resamples of the links
RULE fixed now: a feature is worth building into the scorer if its log-odds is at least 0.5 and the interval lies above 0, with both partners.
Breathy consonants are not tested: Tamil and Proto-Dravidian have none, so these pairs cannot show whether they matter.
Known limit: the links were found by a scorer that cannot see these features, so they are not selected for agreeing in them; but they are selected for
being alike in everything else, and Turner chose the words partly for looking Dravidian.
python run_features.py <ids cldf folder> <out prefix> <south asia data folder> x"""
import sys,re,unicodedata
import run_turner as RT
from run_turner import RS,T,Q,C,R2,R1,S2,SA,M,FA,cd,ok,wide,EXT
import csv,collections,numpy as np,pandas as pd
nfc=lambda w: unicodedata.normalize('NFC',w)
def feats(w,sanskrit):
    w=nfc(w); R=bool(re.search('[ṭḍṇḷḻṣ]',w)); v=re.search('[aeiouāīūēōṛṝ]',w); L=bool(v and (v.group(0) in 'āīūēōṝ' or (sanskrit and v.group(0) in 'eo'))); return R,L
if __name__=='__main__':
    _a=RS._a; out=_a[1]; Q.TAB=M; R2.TAB[M]=R2.train_table(T.MODEL[M]); R2.rates(); R2.LM[M]=R2.train_links(M,T.MODEL[M]); R2.RAW.clear(); f=R1.F[~R1.F.kind.isin(T.DROP)]; R2.RATE=f.assign(l=(f.kind!='native')*1.).groupby(['con','Language_ID']).l.mean().unstack(); R2.LG.clear()
    P=pd.read_csv(EXT+'wold/parameters.csv',dtype=str); modern=set(P[P.Semantic_field.str.contains('Modern',na=False)].Concepticon_ID.dropna()); F=T.words(); C.F=F; Mg,g=SA.glosses(); rows=[]; csv.field_size_limit(10**9)
    for x in csv.DictReader(open(_a[2]+'jambu/forms_full.csv',encoding='utf8')):
        if not x['Gloss'] or x['Status']=='rejected': continue
        m=wide(Mg,g,x['Gloss'])[:1]
        if not m: continue
        fm=SA.indological(x['Form'])
        if x['Language_ID']=='Indo-Aryan':
            b_=re.search(r'\[(.*?)\]',re.sub('<.*?>','',x['Etymology']),flags=re.S); b_=b_.group(1) if b_ else ''
            if re.search(r'←\s*Drav|Dravid',b_): rows.append(('OIA-Drav',)+m[0]+(fm,))
        elif x['Language_ID']=='Tamil': rows.append(('Tamil',)+m[0]+(fm,))
        elif x['Language_ID']=='PDr': rows.append(('Proto-Dravidian',)+m[0]+(fm,))
    W=pd.DataFrame(rows,columns=['l','con','mean','Form']); W=W[~W.con.isin(modern)]; W['c']=[tuple(cd(x)) for x in W.Form]; W=W[[ok(c) for c in W.c]].drop_duplicates(['l','con','c']).reset_index(drop=True)
    FA.update({'OIA-Drav':'Indo-Aryan','Tamil':'Dravidian','Proto-Dravidian':'Dravidian2'}); rr=np.random.default_rng(2); base=W.iloc[rr.permutation(len(W))].groupby(['l','con']).head(6)[['l','con','mean','Form']]; C.F=base; R2.LG.clear(); back={}
    for l in ('OIA-Drav','Tamil','Proto-Dravidian'):
        C.lang(l)
        for fm in base.Form[base.l==l]: back.setdefault((l,C.clean(fm)),fm)
    print('retroflex or length marks kept in the list forms:',sum(bool(re.search('[ṭḍṇḷḻṣāīū]',nfc(x))) for x in base.Form),'of',len(base),flush=True); res=[]; r=np.random.default_rng(55)
    for partner in ('Tamil','Proto-Dravidian'):
        R2.LEAVE=[]; one=lambda l:np.ones(len(C.lang(l)['L']),bool); pr=[]
        for p,po in Q.post([R2.Pair(M,'OIA-Drav',partner,one('OIA-Drav'),one(partner),7,0)])[0]:
            for (i,j),v in zip(p.links,po):
                if v>=.5:
                    X,Y=C.lang(p.a),C.lang(p.b); x,y=X['Form'][p.ia[i]],Y['Form'][p.ib[j]]; s,d=(x,y) if p.a=='OIA-Drav' else (y,x); pr.append((back.get(('OIA-Drav',s),s),back.get((partner,d),d)))
        pr=sorted(set(pr)); fs=[feats(a,True) for a,b in pr]; fd=[feats(b,False) for a,b in pr]; print(partner,'linked pairs',len(pr),'| e.g.',' '.join(f'{a}~{b}' for a,b in pr[:12]),flush=True)
        for k,name in ((0,'retroflex'),(1,'long first vowel')):
            a=np.array([x[k] for x in fs]); b=np.array([x[k] for x in fd]); n=len(a)
            def lo(ix):
                ag=(a[ix]==b[ix]).mean(); M_=(a[ix][:,None]==b[ix][None,:]); ch=(M_.sum()-np.trace(M_))/(len(ix)*(len(ix)-1)); cl=lambda x:min(max(x,.5/len(ix)),1-.5/len(ix)); return np.log(cl(ag)/(1-cl(ag)))-np.log(cl(ch)/(1-cl(ch))),ag,ch
            v,ag,ch=lo(np.arange(n)); bs=np.array([lo(r.integers(0,n,n))[0] for _ in range(2000)]); res.append(dict(partner=partner,feature=name,pairs=n,share_sanskrit=round(float(a.mean()),3),share_partner=round(float(b.mean()),3),agree=round(float(ag),3),agree_by_chance=round(float(ch),3),log_odds=round(float(v),2),low=round(float(np.percentile(bs,2.5)),2),high=round(float(np.percentile(bs,97.5)),2)))
    R=pd.DataFrame(res); R['worth_building']=(R.log_odds>=.5)&(R.low>0); R.to_csv(out+'_features.csv',index=False); print(R.to_string())
