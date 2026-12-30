"""Self-test of find_layer.py: a software check that the tool gives, from plain CSV files, what the sections it rests on found. Not a new scientific
test: all three cases were seen before. Expectations fixed here before the first run of the tool:
  S1 Yaqui with Imbabura Quechua: borrowed list of 50 words or more, at least 80 percent labelled loans (section 61: 126 words, 90 percent Spanish)
  S2 Swahili with Hausa, English known: layer DETECTED (section 68)
  S3 Otomi with Ket, English known: not detected, borrowed list under 10 words (section 68)
  S4 Kanuri with Swahili: with --more the borrowed list is longer than without and contains it (section 85); added with the option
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
    print('SELF-TEST',"PASSED" if all(ok) else "FAILED")
