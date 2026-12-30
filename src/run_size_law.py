"""A prediction from the size of the smaller layer, tested on the English pairs. FROZEN, committed and pushed before running.
Recount of section 206's positive pairs by the smaller of the two lists' labelled layers (results/benchmark_labels_by_size.csv, no new
run), Chinese left aside as a reshaped layer: 40 to 99 labelled loans, 4 of 22 pairs claimed (18 percent); 100 to 199, 8 of 13
(62 percent); 200 and more, 21 of 21. That is a description after the fact. If it is a property of the method and not of those pairs,
it predicts other pairs from their label counts alone.
PAIRS the lists of the database (the 32 of section 206) with 40 or more words labelled as borrowed directly from English, in pairs of
  different families. English is the source, so it cannot be given as known; the series' Spanish list is given instead, to set aside
  the Latin-derived words that English shares with Spanish (section 205) on the ranked side.
  Each pair is run in both directions and is CLAIMED if either direction claims (section 185's rule), as in section 206.
PREDICTION from the three shares above: the expected number of claimed pairs is the sum over pairs of .18, .62 or 1.0 by the band of
  the smaller layer. The script computes it and the pair counts per band before any run and prints them.
CHECKS Q1 the number of claimed pairs lies within 3 of the expected number. Q2 the shares are ordered: the share claimed in the lowest
  band is below that in the bands above it taken together. GOAL both.
Declared: no controls here; the object is the prediction. The English pairs were run in section 203 with no known source and as "one
of four witnesses", where all five lists were found; pair by pair with Spanish known they have not been run. With Spanish known,
English words that resemble their Spanish cognates are removed from the ranked list, which may lower the counts below the prediction;
that would be a miss of Q1.
python run_size_law.py <ids cldf folder> <out prefix> <wold cldf folder> x"""
import sys,os,itertools; _ids,_out,_wold=sys.argv[1:4]
import find_layer as FL
import numpy as np,pandas as pd, realdata as D
if __name__=='__main__':
    P=pd.read_csv(_wold+'/parameters.csv',dtype=str).set_index('ID'); W=pd.read_csv(_wold+'/forms.csv',dtype=str); B=pd.read_csv(_wold+'/borrowings.csv',dtype=str)
    I=pd.read_csv(_ids+'/forms.csv',dtype=str,usecols=['Language_ID','Parameter_ID','Form']); il=pd.read_csv(_ids+'/languages.csv',dtype=str); ip=pd.read_csv(_ids+'/parameters.csv',dtype=str).set_index('ID').Concepticon_ID
    tmp=os.path.dirname(os.path.abspath(_out))+'/law_tmp/'; os.makedirs(tmp,exist_ok=True)
    def wl(l):
        d=W[(W.Language_ID==l)&W.Segments.notna()].copy(); d['meaning']=d.Parameter_ID.map(P.Concepticon_ID); d=d.dropna(subset=['meaning']); d['form']=[''.join(D.segs(x)) for x in d.Segments]; d=d.drop_duplicates(['form','meaning']); fn=tmp+'w_'+l+'.csv'; d[['form','meaning']].to_csv(fn,index=False); return fn
    d=I[I.Language_ID==il[il.Name=='Spanish'].ID.iloc[0]]; sp=tmp+'i_Spanish.csv'; pd.DataFrame(dict(form=d.Form,meaning=d.Parameter_ID.map(ip))).dropna().to_csv(sp,index=False)
    fam={'Archi':'Nakh-Daghestanian','Bezhta':'Nakh-Daghestanian','CeqWong':'Austroasiatic','Vietnamese':'Austroasiatic','Gawwada':'Afro-Asiatic','Hausa':'Afro-Asiatic','Iraqw':'Afro-Asiatic','TarifiytBerber':'Afro-Asiatic','Gurindji':'Pama-Nyungan','Hawaiian':'Austronesian','Indonesian':'Austronesian','Malagasy':'Austronesian','Takia':'Austronesian','Hup':'Nadahup','ImbaburaQuechua':'Quechuan','Japanese':'Japonic','Kalina':'Cariban','Kanuri':'Saharan','Ket':'Yeniseian','KildinSaami':'Uralic','Manange':'Sino-Tibetan','Mapudungun':'Araucanian','Oroqen':'Tungusic','Otomi':'Otomanguean','Qeqchi':'Mayan','ZinacantanTzotzil':'Mayan','Sakha':'Turkic','Swahili':'Atlantic-Congo','Thai':'Tai-Kadai','WhiteHmong':'Hmong-Mien','Wichi':'Matacoan','Yaqui':'Uto-Aztecan'}
    Bi=B[(B.Source_relation=='immediate')&(B.Source_languoid=='English')].merge(W[['ID','Language_ID']],left_on='Target_Form_ID',right_on='ID'); n=Bi[Bi.Language_ID.isin(fam)].groupby('Language_ID').Target_Form_ID.nunique(); n=n[n>=40]
    pairs=[(a,b,int(min(n[a],n[b]))) for a,b in itertools.combinations(sorted(n.index),2) if fam[a]!=fam[b]]
    band=lambda x: '40 to 99' if x<100 else ('100 to 199' if x<200 else '200 and more'); rate={'40 to 99':.18,'100 to 199':.62,'200 and more':1.0}
    exp=sum(rate[band(x)] for _,_,x in pairs); print('lists',dict(n),'| pairs',len(pairs),'| per band',pd.Series([band(x) for _,_,x in pairs]).value_counts().to_dict(),f'| expected claimed {exp:.1f}',flush=True)
    out=[]
    for a,b,lo in pairs:
        row=dict(a=a,b=b,smaller=lo,band=band(lo)); cl=False
        for x,y,t in ((a,b,'ab'),(b,a,'ba')):
            r=FL.main(wl(x),wl(y),[sp],tmp+'o',quiet=True); row[t+'_z']=round(r['z'],1); row[t+'_candidates']=len(r['candidates']); cl|=bool(r['claimed'])
        row['claimed']=cl; out.append(row); print(row,flush=True)
    o=pd.DataFrame(out); o.to_csv(_out+'_size_law.csv',index=False); g=o.groupby('band').claimed.agg(['sum','count']); print(g.to_string()); got=int(o.claimed.sum()); lo=o[o.band=='40 to 99']; hi=o[o.band!='40 to 99']
    q2=len(lo)>0 and len(hi)>0 and lo.claimed.mean()<hi.claimed.mean()
    print(f"claimed {got} of {len(o)}; expected {exp:.1f} | Q1 within 3: {abs(got-exp)<=3} | Q2 lowest band below the others ({lo.claimed.mean():.2f} against {hi.claimed.mean() if len(hi) else float('nan'):.2f}): {q2} | GOAL {'MET' if abs(got-exp)<=3 and q2 else 'MISSED'}"); print('DONE')
