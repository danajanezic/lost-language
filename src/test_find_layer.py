"""Self-test of find_layer.py: a software check that the tool gives, from plain CSV files, what the sections it rests on found. Not a new scientific
test: all three cases were seen before. Expectations fixed here before the first run of the tool:
  S7 the claim rule holds at its boundaries and the stricter rule is returned beside it (review #110)
  S1 Yaqui with Imbabura Quechua: borrowed list of 50 words or more, at least 80 percent labelled loans (section 61: 126 words, 90 percent Spanish)
  S2 Swahili with Hausa, English known: layer DETECTED (section 68)
  S3 Otomi with Ket, English known: not detected, borrowed list under 10 words (section 68)
  S4 Kanuri with Swahili: with --more the borrowed list is longer than without and contains it (section 85); added with the option
  S5 same two runs: evidence equals the stronger of the two exported chance values, sorting by evidence (ties in row order) gives exactly the
     emitted candidates, and winning_pass names the stronger score (review issue #70); added with the export
  S6 two lists of three words: every shuffle gives the same count, so zero_variance is set, z is empty and nothing is detected or claimed
     (review issue #74: a floored deviation used to turn such a case into billions of standard deviations); added with the guard
python test_find_layer.py <ids cldf folder> <out prefix> x x"""
import sys; _t=sys.argv[2]
import find_layer as F
import pandas as pd, realdata as D
from paths import EXT
if __name__=='__main__':
    P=pd.read_csv(EXT+'wold/parameters.csv',dtype=str).set_index('ID'); W=pd.read_csv(EXT+'wold/forms.csv',dtype=str); B=pd.read_csv(EXT+'wold/borrowings.csv',dtype=str); lo=set(B[B.Source_relation=='immediate'].Target_Form_ID)
    def export(l):
        d=W[(W.Language_ID==l)&W.Segments.notna()].copy(); d['meaning']=d.Parameter_ID.map(P.Concepticon_ID); d=d.dropna(subset=['meaning']); d['form']=[''.join(D.segs(x)) for x in d.Segments]; d['loan']=d.ID.isin(lo); d=d.drop_duplicates(['form','meaning']); d[['form','meaning','loan']].to_csv(f'{_t}_{l}.csv',index=False); return f'{_t}_{l}.csv'
    f={l:export(l) for l in ('Yaqui','ImbaburaQuechua','Swahili','Hausa','Otomi','Ket','English')}; ok=[]
    r=F.main(f['Yaqui'],f['ImbaburaQuechua'],[],_t+'_s1',quiet=True); loan=pd.read_csv(f['Yaqui']).set_index(['form','meaning']).loan; L=r['data'].iloc[r['borrowed']]; sh=sum(bool(loan.get((a,int(b)) if (a,int(b)) in loan.index else (a,b),False)) for a,b in zip(L.form,L.meaning))/max(len(L),1)
    ok.append(len(L)>=50 and sh>=.8); print(f'S1 Yaqui with Imbabura Quechua: {len(L)} words, {sh:.2f} labelled loans -> {"pass" if ok[-1] else "FAIL"}')
    r=F.main(f['Swahili'],f['Hausa'],[f['English']],_t+'_s2',quiet=True); ok.append(r['detected']); print(f'S2 Swahili with Hausa, English known: {"DETECTED" if r["detected"] else "not detected"} ({r["z"]:.1f} sd), candidates {len(r["candidates"])} -> {"pass" if ok[-1] else "FAIL"}')
    r=F.main(f['Otomi'],f['Ket'],[f['English']],_t+'_s3',quiet=True); ok.append((not r['detected']) and len(r['borrowed'])<10); print(f'S3 Otomi with Ket, English known: {"DETECTED" if r["detected"] else "not detected"} ({r["z"]:.1f} sd), borrowed list {len(r["borrowed"])} -> {"pass" if ok[-1] else "FAIL"}')
    f.update({l:export(l) for l in ('Kanuri',)}); r0=F.main(f['Kanuri'],f['Swahili'],[],_t+'_s4a',quiet=True); r1=F.main(f['Kanuri'],f['Swahili'],[],_t+'_s4b',quiet=True,more=True); ok.append(len(r1['borrowed'])>len(r0['borrowed'])>=10 and set(r0['borrowed'])<=set(r1['borrowed'])); print(f'S4 Kanuri with Swahili, --more: {len(r0["borrowed"])} words without, {len(r1["borrowed"])} with, first list contained in second -> {"pass" if ok[-1] else "FAIL"}')
    import numpy as np
    def audit(tag,r):
        """the exported columns must reproduce the emitted candidate list (review issue #70)"""
        c=pd.read_csv(_t+tag+'_candidates.csv'); d=r['data']; e=d.evidence.values; lg=lambda q: -np.log10(np.clip(q.astype(float),1e-300,1)); best=np.fmax(lg(d.chance_value.values),lg(d.chance_value_seeded.values) if d.chance_value_seeded.notna().any() else np.nan)
        has=~np.isnan(e); a1=bool(np.allclose(e[has],best[has])); order=d[has].sort_values(['evidence','row'],ascending=[False,True],kind='stable').row.values[:len(c)]
        a2=list(order)==list(c.row.values)==list(d.row.values[r['candidates']]); a3=bool(((d.winning_pass=='seeded').values==(d.chance_value_seeded.fillna(2.).values<d.chance_value.fillna(2.).values)).all())
        sw=int(((d.counterpart_seeded!=d.counterpart)&(d.winning_pass=='seeded')).iloc[r['candidates']].sum()); return a1 and a2 and a3,len(c),int((c.winning_pass=='seeded').sum()),sw
    g0=audit('_s4a',r0); g1=audit('_s4b',r1); ok.append(g0[0] and g1[0] and g0[2]==0 and g1[2]>0)
    print(f'S5 exported scores reproduce the candidate lists: plain {g0[1]} candidates; --more {g1[1]} candidates, {g1[2]} won by the seeded score, {g1[3]} of them with another partner -> {"pass" if ok[-1] else "FAIL"}')
    pd.DataFrame(dict(form=['pata','kilo','mesa'],meaning=['1','2','3'])).to_csv(_t+'_tinyA.csv',index=False); pd.DataFrame(dict(form=['pata','zzur','lomi'],meaning=['1','2','3'])).to_csv(_t+'_tinyB.csv',index=False)
    r6=F.main(_t+'_tinyA.csv',_t+'_tinyB.csv',[],_t+'_s6',quiet=True); ok.append(r6['zero_variance'] and np.isnan(r6['z']) and not r6['detected'] and not r6['claimed'] and not r0['zero_variance'])
    print(f'S6 three-word lists: zero_variance {r6["zero_variance"]}, z {r6["z"]}, detected {r6["detected"]}, claimed {r6["claimed"]} -> {"pass" if ok[-1] else "FAIL"}')
    c=F._claim; many=list(range(26)); b7=(c(4.01,list(range(7))),c(4.0,list(range(7))),c(4.01,list(range(6))),c(float('nan'),many),c(4.5,many),c(9.0,[]))
    ok.append(b7==(True,False,False,False,True,False) and F.CLAIM_Z==4. and F.CLAIM_N==7 and 'claimed_strict' in r0 and r0['claimed_strict']==bool(r0['detected'] and len(r0['candidates'])>=10) and r0['claimed']==c(r0['z'],r0['candidates']))
    print(f'S7 claim rule at its lines (more than 4 deviations, seven candidates; review #110): {b7}; both rules returned and consistent with their definitions -> {"pass" if ok[-1] else "FAIL"}')
    print('SELF-TEST',"PASSED" if all(ok) else "FAILED")
