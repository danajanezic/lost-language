"""A source-balanced benchmark from the database's labels, with matched controls. FROZEN, committed and pushed before running.
Review #111 asks for controls under the same configuration as the cases, counts by distinct pairs, and performance balanced over sources.
Section 205 adds that sources sharing vocabulary (Spanish, French, English) yield claims between their borrowers. This benchmark is
built to those points. Everything is defined by the World Loanword Database's labels; the tool is not consulted in the definitions.
LISTS the 32 lists of the database that are not Indo-European, not creoles and not Mandarin (most sources are Indo-European, so their
  relatives are left out altogether).
SOURCE GROUPS by exact label: ROMANCE = Spanish, French, French (Anglo-Norman), Old French, Latin, Portuguese, Italian. ARABIC = Arabic
  and labels beginning "Arabic (". CHINESE = Chinese, Old Chinese, Middle Chinese. RUSSIAN = Russian. English is not a group: the
  database's English list is given as known source in every run, cases and controls alike.
POSITIVE PAIR two lists of different families, neither of the family of the group's languages (Afro-Asiatic for Arabic, Sino-Tibetan for
  Chinese), each with 40 or more words labelled as borrowed directly from a source of one group.
NEGATIVE PAIR two lists of different families with no label in common carried by 10 or more words in each, and no group in common
  with 10 or more in each (English labels not counted). 100 such pairs are drawn with a fixed seed.
RUN every pair in both directions; the pair is CLAIMED if either direction gives a claim (section 185's rule). Same for negatives.
CHECKS Q1 the share of positive pairs claimed, averaged over the groups with equal weight, is at least 70 percent.
  Q2 at most 2 of the 100 negative pairs are claimed. GOAL both.
REPORTED per group, and each claimed negative with its candidate words.
Declared: the pairs and lists are known from sections 202 to 205 (Chinese pairs are expected to fail; Arabic, Spanish and Russian ones
to pass), so this is a bookkeeping of the claim under one fixed, source-balanced definition, not a blind test; negatives defined by
labels can still share unlabelled or mediated vocabulary (sections 158, 198), which is why two are allowed.
python run_benchmark_labels.py <ids cldf folder> <out prefix> <wold cldf folder> x"""
import sys,os,itertools; _ids,_out,_wold=sys.argv[1:4]
import find_layer as FL
import numpy as np,pandas as pd, realdata as D
if __name__=='__main__':
    P=pd.read_csv(_wold+'/parameters.csv',dtype=str).set_index('ID'); W=pd.read_csv(_wold+'/forms.csv',dtype=str); B=pd.read_csv(_wold+'/borrowings.csv',dtype=str); G=P.drop_duplicates('Concepticon_ID').set_index('Concepticon_ID').Concepticon_Gloss
    tmp=os.path.dirname(os.path.abspath(_out))+'/bl_tmp/'; os.makedirs(tmp,exist_ok=True)
    def wl(l):
        d=W[(W.Language_ID==l)&W.Segments.notna()].copy(); d['meaning']=d.Parameter_ID.map(P.Concepticon_ID); d=d.dropna(subset=['meaning']); d['form']=[''.join(D.segs(x)) for x in d.Segments]; d=d.drop_duplicates(['form','meaning']); fn=tmp+'w_'+l+'.csv'; d[['form','meaning']].to_csv(fn,index=False); return fn
    fam={'Archi':'Nakh-Daghestanian','Bezhta':'Nakh-Daghestanian','CeqWong':'Austroasiatic','Vietnamese':'Austroasiatic','Gawwada':'Afro-Asiatic','Hausa':'Afro-Asiatic','Iraqw':'Afro-Asiatic','TarifiytBerber':'Afro-Asiatic','Gurindji':'Pama-Nyungan','Hawaiian':'Austronesian','Indonesian':'Austronesian','Malagasy':'Austronesian','Takia':'Austronesian','Hup':'Nadahup','ImbaburaQuechua':'Quechuan','Japanese':'Japonic','Kalina':'Cariban','Kanuri':'Saharan','Ket':'Yeniseian','KildinSaami':'Uralic','Manange':'Sino-Tibetan','Mapudungun':'Araucanian','Oroqen':'Tungusic','Otomi':'Otomanguean','Qeqchi':'Mayan','ZinacantanTzotzil':'Mayan','Sakha':'Turkic','Swahili':'Atlantic-Congo','Thai':'Tai-Kadai','WhiteHmong':'Hmong-Mien','Wichi':'Matacoan','Yaqui':'Uto-Aztecan'}
    LISTS=sorted(fam); assert len(LISTS)==32
    def group(lab):
        if lab in ('Spanish','French','French (Anglo-Norman)','Old French','Latin','Portuguese','Italian'): return 'ROMANCE'
        if lab=='Arabic' or lab.startswith('Arabic ('): return 'ARABIC'
        if lab in ('Chinese','Old Chinese','Middle Chinese'): return 'CHINESE'
        if lab=='Russian': return 'RUSSIAN'
        return None
    OWN={'ARABIC':'Afro-Asiatic','CHINESE':'Sino-Tibetan','ROMANCE':None,'RUSSIAN':None}
    Bi=B[(B.Source_relation=='immediate')&B.Source_languoid.notna()].merge(W[['ID','Language_ID']],left_on='Target_Form_ID',right_on='ID'); Bi=Bi[Bi.Language_ID.isin(LISTS)&(Bi.Source_languoid!='English')&(Bi.Source_languoid!='Unidentified')].copy(); Bi['grp']=Bi.Source_languoid.map(group)
    lab=Bi.groupby(['Language_ID','Source_languoid']).Target_Form_ID.nunique(); grp=Bi.dropna(subset=['grp']).groupby(['Language_ID','grp']).Target_Form_ID.nunique()
    L10={l:set(lab[l][lab[l]>=10].index) if l in lab.index.get_level_values(0) else set() for l in LISTS}; G10={l:set(grp[l][grp[l]>=10].index) if l in grp.index.get_level_values(0) else set() for l in LISTS}
    pos=[]; neg=[]
    for a,b in itertools.combinations(LISTS,2):
        if fam[a]==fam[b]: continue
        gs=[g for g in OWN if grp.get((a,g),0)>=40 and grp.get((b,g),0)>=40 and OWN[g] not in (fam[a],fam[b])]
        if gs: pos.append((a,b,gs[0] if len(gs)==1 else '+'.join(gs)))
        elif not (L10[a]&L10[b]) and not (G10[a]&G10[b]): neg.append((a,b))
    rng=np.random.default_rng(20270104); neg=[neg[i] for i in sorted(rng.choice(len(neg),min(100,len(neg)),replace=False))]
    print('positives',len(pos),'negatives drawn',len(neg),flush=True); EN=[wl('English')]; out=[]; rows=[]
    for kind,PP in (('positive',pos),('negative',[(a,b,'') for a,b in neg])):
        for a,b,g in PP:
            row=dict(kind=kind,group=g,a=a,b=b); cl=False
            for x,y,t in ((a,b,'ab'),(b,a,'ba')):
                r=FL.main(wl(x),wl(y),EN,tmp+'o',quiet=True); C=r['data'].iloc[r['candidates']]; row[t+'_z']=round(r['z'],1); row[t+'_candidates']=len(C); row[t+'_claimed']=bool(r['claimed']); cl|=bool(r['claimed'])
                if kind=='negative' and r['claimed']:
                    for f,k,m in zip(C.form,C.counterpart,C.meaning): rows.append(dict(ranked=x,witness=y,form=f,counterpart=k,meaning=G.get(str(m),m)))
            row['claimed']=cl; out.append(row); print(row,flush=True)
    o=pd.DataFrame(out); o.to_csv(_out+'_benchmark_labels.csv',index=False); pd.DataFrame(rows).to_csv(_out+'_benchmark_labels_negative_words.csv',index=False)
    p=o[o.kind=='positive']; n=o[o.kind=='negative']; g=p.groupby('group').claimed.agg(['sum','count']); g['share']=(g['sum']/g['count']).round(3); print(g.to_string()); bal=float(g.share.mean()); q2=int(n.claimed.sum())
    print(n[n.claimed].to_string(index=False) if q2 else 'no negative claimed')
    print(f"positives {len(p)} claimed {int(p.claimed.sum())} | Q1 share balanced over {len(g)} groups {bal:.3f} (needed .70) | Q2 negatives claimed {q2} of {len(n)} (at most 2) | GOAL {'MET' if bal>=.70 and q2<=2 else 'MISSED'}"); print('DONE')
