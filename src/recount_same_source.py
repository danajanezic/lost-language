"""Section 82's recount, published as a script at a reviewer's request (issue #61). It was first run as a notebook cell; this is that code.
For the pairs of run_bulk2.py and run_bulk3.py (their two result files in the working folder): the number of ranked words, not labelled English or
Tok Pisin, whose recorded source word agrees (difflib ratio .75 on spellings stripped of marks) with that of a witness word of the same meaning that
is not labelled English or Tok Pisin; and detection at the bar of 5 standard deviations tabulated by that number.
python recount_same_source.py <ids cldf folder> <out prefix> x x     (run where bulk2_bulk2.csv and bulk3_bulk3.csv are)"""
import sys; _os2=sys.argv[2]
import run_withheld as H
from run_withheld import *
import unicodedata as U, difflib
norm=lambda w: ''.join(c for c in U.normalize('NFD',str(w).lower()) if c.isalpha() and not U.combining(c))
if __name__=='__main__':
    P=pd.read_csv(EXT+'wold/parameters.csv',dtype=str).set_index('ID'); Wall=pd.read_csv(EXT+'wold/forms.csv',dtype=str); Ball=pd.read_csv(EXT+'wold/borrowings.csv',dtype=str)
    Bi=Ball[Ball.Source_relation=='immediate']; sw=Bi.groupby('Target_Form_ID').Source_word.apply(lambda x:[v for v in set(x) if isinstance(v,str)]).to_dict()
    d=pd.concat([pd.read_csv('bulk2_bulk2.csv'),pd.read_csv('bulk3_bulk3.csv')],ignore_index=True); langs=sorted(set(d.ranked)|set(d.witness)); cache={l:H.words(l,P,Wall,Ball)[0] for l in langs}
    eng=lambda x: ('English' in x) or ('Tok Pisin' in x)
    src={l:{c:[norm(x) for i,lb in zip(g.ID,g.label) if not eng(lb) for x in sw.get(i,[]) if norm(x)] for c,g in cache[l].groupby('con')} for l in langs}
    own={l:[([] if eng(lb) else [norm(x) for x in sw.get(i,[]) if norm(x)]) for i,lb in zip(cache[l].ID,cache[l].label)] for l in langs}
    S=[]
    for a,b in zip(d.ranked,d.witness):
        n=0
        for c,xs in zip(cache[a].con.values,own[a]):
            ys=src[b].get(c,[])
            if xs and ys and any(difflib.SequenceMatcher(None,x,y).ratio()>=.75 for x in xs for y in ys): n+=1
        S.append(n)
    d['same_source']=S; d['det5']=d.detected&(d.z>5); d.to_csv(_os2+'.csv',index=False)
    d['size']=pd.cut(d.same_source,[-1,0,2,5,10,20,40,10000],labels=['0','1-2','3-5','6-10','11-20','21-40','over 40'])
    print(d.groupby('size',observed=True).agg(pairs=('det5','size'),detected_bar5=('det5','sum'),rate=('det5','mean')).round(2).to_string())
