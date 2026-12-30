"""A looser claim rule, tested on 60 fresh controls. FROZEN and committed before running.
The claim rule (section 136) is: detected (more than 5 deviations, count above every shuffle) and ten candidates or more. Sections 178 and
184 show absent-source pairs that fail it narrowly with correct lists (Hausa with Andi: 4.7 deviations, 11 candidates; Hausa with Nogai:
6.2, 7). Pooled after the fact over the saved result tables of this report (186 case rows and 333 control rows, repeats included), the rule
LOOSE = more than 4 deviations and seven candidates or more claims 110 cases against 100 and still no control; but two controls stand at
its edge (six candidates at 4.8 and at 4.0 deviations). So it is tested on controls only, where the risk is.
CONTROLS 60 pairs drawn with a fixed seed: ranked = a list of the Americas or the Pacific (macroarea South America, North America or
Papunesia), witness = a list of the families Nakh-Daghestanian, Turkic or Uralic; lists of 1,000 forms or more; each ranked list used at
most twice and each witness at most twice. They share no source by history; known sources English and Spanish, so what could still be
shared is the international vocabulary that reached one side through Spanish or English and the other through Russian.
CHECKS Q1 the present rule claims none of the 60. Q2 the loose rule claims none of the 60. GOAL both; only then is the loose rule adopted.
Declared: a pass on controls does not show a gain on cases (that count is after the fact); the loose rule was chosen on seen tables.
NOTE added after the run (review #110): the column "claimed" is the rule of section 136. When this script ran, the tool's "claimed" was that
rule; since section 185 the tool's "claimed" is the looser rule and the old one is "claimed_strict", which this script now reads, so
that a replay compares the two rules as the original run did.
python run_claim_loose.py <ids cldf folder> <out prefix> x x"""
import sys,os; _ids,_out=sys.argv[1:3]
import find_layer as FL
import numpy as np,pandas as pd
if __name__=='__main__':
    I=pd.read_csv(_ids+'/forms.csv',dtype=str,usecols=['Language_ID','Parameter_ID','Form']); il=pd.read_csv(_ids+'/languages.csv',dtype=str); ip=pd.read_csv(_ids+'/parameters.csv',dtype=str).set_index('ID').Concepticon_ID
    n=I.Language_ID.value_counts(); il['n']=il.ID.map(n).fillna(0).astype(int); big=il[il.n>=1000]
    A=sorted(big[big.Macroarea.isin(['South America','North America','Papunesia'])].ID); B=sorted(big[big.Family.isin(['Nakh-Daghestanian','Turkic','Uralic'])].ID)
    rng=np.random.default_rng(20261230); pa=list(rng.permutation(A))*2; pb=list(rng.permutation(B))*2; pairs=list(zip(pa[:60],pb[:60])); assert len(set(pairs))==60
    tmp=os.path.dirname(os.path.abspath(_out))+'/loose_tmp/'; os.makedirs(tmp,exist_ok=True); out=[]; nm=il.set_index('ID').Name
    def lst(i):
        d=I[I.Language_ID==i]; fn=tmp+str(i)+'.csv'; pd.DataFrame(dict(form=d.Form,meaning=d.Parameter_ID.map(ip))).dropna().to_csv(fn,index=False); return fn
    KN=[lst(il[il.Name==x].ID.iloc[0]) for x in ('English','Spanish')]
    for a,b in pairs:
        r=FL.main(lst(a),lst(b),KN,tmp+'o',quiet=True); c=len(r['candidates']); z=r['z']; out.append(dict(kind='control',ranked=nm[a],witness=nm[b],z=round(z,1),detected=bool(r['detected']),candidates=c,claimed=bool(r.get('claimed_strict',r['claimed'])),loose=bool(z>4 and c>=7))); print(out[-1],flush=True)
    o=pd.DataFrame(out); o.to_csv(_out+'_claim_loose.csv',index=False); print(o.sort_values('candidates',ascending=False).head(12).to_string(index=False)); q1=int(o.claimed.sum()); q2=int(o.loose.sum())
    print(f"pairs {len(o)} | largest z {o.z.max()} | most candidates {o.candidates.max()} | Q1 present rule claims {q1} (needed 0) | Q2 loose rule claims {q2} (needed 0) | GOAL {'MET' if q1==0 and q2==0 else 'MISSED'}"); print('DONE')
