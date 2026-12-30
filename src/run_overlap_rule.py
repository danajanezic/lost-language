"""What a claim rests on: overlap of same-source loans under the same meaning, predicted for unseen pairs. FROZEN, committed, pushed first.
Section 207: the size of the layers does not predict a claim. A measure of what two lists actually share does, on the pairs already run:
OVERLAP of a pair = the number of meanings under which both lists have a word that the database labels as borrowed from the same source
  (same exact label; immediate or earlier source; English and "Unidentified" not counted, English being the known source of every run).
On section 206's 162 pairs (no new run) "claimed if and only if OVERLAP is 30 or more" is right for 151 (93 percent): of 42 pairs at 30
or more, 34 are claimed (the other 8: three Chinese pairs, three pairs with Tarifiyt Berber, Archi with Kanuri, Bezhta with Hausa); of 120 below, 3 are.
That count is in-sample. Here the rule, with the threshold fixed at 30, is put to pairs that have not been run:
PAIRS among the 32 lists of section 206, different families, not among its 162 pairs: every such pair with OVERLAP of 15 or more, and
  60 drawn with a fixed seed from those below 15. English known; both directions; CLAIMED if either direction claims.
CHECKS Q1 at least 85 percent of the pairs agree with the rule. Q2 of the pairs with OVERLAP 30 or more at least 60 percent are claimed.
  Q3 of the pairs with OVERLAP under 15 at most 5 percent are claimed. GOAL all three.
Declared: the threshold was chosen on section 206's pairs; the lists are all known, the pairs are not; a claimed pair with low OVERLAP
may still be a real layer that the labels miss (unlabelled or differently labelled loans), and is counted against the rule all the same.
python run_overlap_rule.py <ids cldf folder> <out prefix> <wold cldf folder> <results folder>
UNIT (review #113): the overlap counts distinct (meaning, source) pairs, not meanings. Counted once per meaning, 5 of the 73 counts differ and none crosses 30 (the reviewer's recount, not rerun here).
"""
import sys,os,itertools; _ids,_out,_wold,_res=sys.argv[1:5]
import find_layer as FL
import numpy as np,pandas as pd, realdata as D
if __name__=='__main__':
    P=pd.read_csv(_wold+'/parameters.csv',dtype=str).set_index('ID'); W=pd.read_csv(_wold+'/forms.csv',dtype=str); B=pd.read_csv(_wold+'/borrowings.csv',dtype=str); G=P.drop_duplicates('Concepticon_ID').set_index('Concepticon_ID').Concepticon_Gloss
    tmp=os.path.dirname(os.path.abspath(_out))+'/ov_tmp/'; os.makedirs(tmp,exist_ok=True)
    def wl(l):
        d=W[(W.Language_ID==l)&W.Segments.notna()].copy(); d['meaning']=d.Parameter_ID.map(P.Concepticon_ID); d=d.dropna(subset=['meaning']); d['form']=[''.join(D.segs(x)) for x in d.Segments]; d=d.drop_duplicates(['form','meaning']); fn=tmp+'w_'+l+'.csv'; d[['form','meaning']].to_csv(fn,index=False); return fn
    fam={'Archi':'Nakh-Daghestanian','Bezhta':'Nakh-Daghestanian','CeqWong':'Austroasiatic','Vietnamese':'Austroasiatic','Gawwada':'Afro-Asiatic','Hausa':'Afro-Asiatic','Iraqw':'Afro-Asiatic','TarifiytBerber':'Afro-Asiatic','Gurindji':'Pama-Nyungan','Hawaiian':'Austronesian','Indonesian':'Austronesian','Malagasy':'Austronesian','Takia':'Austronesian','Hup':'Nadahup','ImbaburaQuechua':'Quechuan','Japanese':'Japonic','Kalina':'Cariban','Kanuri':'Saharan','Ket':'Yeniseian','KildinSaami':'Uralic','Manange':'Sino-Tibetan','Mapudungun':'Araucanian','Oroqen':'Tungusic','Otomi':'Otomanguean','Qeqchi':'Mayan','ZinacantanTzotzil':'Mayan','Sakha':'Turkic','Swahili':'Atlantic-Congo','Thai':'Tai-Kadai','WhiteHmong':'Hmong-Mien','Wichi':'Matacoan','Yaqui':'Uto-Aztecan'}
    LISTS=sorted(fam); assert len(LISTS)==32
    Ba=B[B.Source_languoid.notna()&~B.Source_languoid.isin(['Unidentified','English'])].merge(W[['ID','Language_ID','Parameter_ID']],left_on='Target_Form_ID',right_on='ID'); Ba['m']=Ba.Parameter_ID.map(P.Concepticon_ID); Ba=Ba.dropna(subset=['m'])
    S={l:set(zip(g.m,g.Source_languoid)) for l,g in Ba[Ba.Language_ID.isin(LISTS)].groupby('Language_ID')}; ov=lambda a,b: len(S.get(a,set())&S.get(b,set()))
    old=pd.read_csv(_res+'/benchmark_labels.csv'); seen={frozenset(x) for x in zip(old.a,old.b)}
    new=[(a,b,ov(a,b)) for a,b in itertools.combinations(LISTS,2) if fam[a]!=fam[b] and frozenset((a,b)) not in seen]
    hi=[x for x in new if x[2]>=15]; lo=[x for x in new if x[2]<15]; rng=np.random.default_rng(20270105); lo=[lo[i] for i in sorted(rng.choice(len(lo),min(60,len(lo)),replace=False))]
    print('unseen pairs',len(new),'| with overlap 15 or more',len(hi),'| drawn below 15',len(lo),flush=True); EN=[wl('English')]; out=[]; rows=[]
    for a,b,v in hi+lo:
        row=dict(a=a,b=b,overlap=v); cl=False
        for x,y,t in ((a,b,'ab'),(b,a,'ba')):
            r=FL.main(wl(x),wl(y),EN,tmp+'o',quiet=True); C=r['data'].iloc[r['candidates']]; row[t+'_z']=round(r['z'],1); row[t+'_candidates']=len(C); cl|=bool(r['claimed'])
            if r['claimed'] and v<30:
                for f,k,m in zip(C.form,C.counterpart,C.meaning): rows.append(dict(ranked=x,witness=y,overlap=v,form=f,counterpart=k,meaning=G.get(str(m),m)))
        row['claimed']=cl; row['rule']=v>=30; out.append(row); print(row,flush=True)
    o=pd.DataFrame(out); o.to_csv(_out+'_overlap_rule.csv',index=False); pd.DataFrame(rows).to_csv(_out+'_overlap_rule_low_words.csv',index=False)
    acc=(o.rule==o.claimed).mean(); h=o[o.overlap>=30]; l=o[o.overlap<15]; m=o[(o.overlap>=15)&(o.overlap<30)]
    print(o.sort_values('overlap',ascending=False).head(45).to_string(index=False)); print(l[l.claimed].to_string(index=False))
    q2=h.claimed.mean() if len(h) else float('nan'); q3=l.claimed.mean() if len(l) else float('nan')
    print(f"pairs {len(o)} | Q1 agree with the rule {int((o.rule==o.claimed).sum())} = {acc:.3f} (needed .85) | Q2 overlap 30 or more: {int(h.claimed.sum())} of {len(h)} claimed = {q2:.2f} (needed .60) | Q3 overlap under 15: {int(l.claimed.sum())} of {len(l)} claimed = {q3:.3f} (at most .05) | between: {int(m.claimed.sum())} of {len(m)} | GOAL {'MET' if acc>=.85 and q2>=.60 and q3<=.05 else 'MISSED'}"); print('DONE')
