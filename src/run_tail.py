"""Related or not? The basic words OUTSIDE the candidate list. FROZEN and committed before running.
Section 149 could not tell an inherited set from a borrowed layer by the basic meanings among the candidates. Development (dev_tail.py, the 24
pairs of section 149): leave the candidates aside; among the remaining compared words take the share with chance value .10 or less, once over
basic meanings (Swadesh 207 and Leipzig-Jakarta, UraLex flags) and once over all meanings. RATIO = basic share / overall share. Unrelated
languages with a borrowed layer: .64 to 1.08 (12 pairs). Related languages: 1.14 to 1.56 in 10 of 12 (Avestan with Sanskrit .99, Finnish with
Hungarian 1.03). Rule fixed from that: RATIO above 1.10 = RELATED (a claim there may be inheritance), otherwise NOT SHOWN RELATED.
It needs no claim, so every pair is valid. Tested on 24 pairs not used in development or in section 138.
UNRELATED, with a known borrowed layer (ranked, witness): Lak, Dargwa, Ingush, Bezhta, Khanty, Erzya Mordvin with Russian; Aymara, Nahuatl
  (Sierra de Zacapoaxtla), Moseten, Mapudungun, Guarani, Wichi with Spanish.
  RESTART: the first start named Imbabura Quechua, Otomi and Yaqui, which are not in this series (they are WOLD lists); it stopped at the
  eighth pair on the missing name, before any ratio was read. Replaced, before any result, by Nahuatl, Moseten and Wichi.
RELATED: Old Irish, Latin; Old Irish, Sanskrit; Hittite, Sanskrit; Hittite, Latin; Tocharian B, Latin; Old English, Sanskrit; Old Church
  Slavonic, Sanskrit; Old Church Slavonic, Latin; Erzya Mordvin, Finnish; Khanty, Hungarian; Tongan, Hawaiian; Old English, Ancient Greek.
English is the known source, as in section 149.
CHECKS Q1 at least 20 of 24 called right. Q2 at least 9 of 12 right in each group. GOAL both.
Declared: the related pairs are old and distant on purpose (the hard case); two development pairs were already wrong; the rule says nothing
about WHICH words are inherited. A pass would give the tool a warning sign for related languages, not a separation of the words.
python run_tail.py <ids cldf folder> <out prefix> <uralex cldf folder> x"""
import sys,os; _ids,_out,_ur=sys.argv[1:4]
import find_layer as FL
import numpy as np,pandas as pd
if __name__=='__main__':
    I=pd.read_csv(_ids+'/forms.csv',dtype=str,usecols=['Language_ID','Parameter_ID','Form']); il=pd.read_csv(_ids+'/languages.csv',dtype=str); ipar=pd.read_csv(_ids+'/parameters.csv',dtype=str); ip=ipar.set_index('ID').Concepticon_ID
    up=pd.read_csv(_ur+'/parameters.csv',dtype=str); basic=set(up[(up.Swadesh207=='yes')|(up.Leipzig_Jakarta=='yes')].Concepticon_ID.dropna().astype(str))
    tmp=os.path.dirname(os.path.abspath(_out))+'/tail_tmp/'; os.makedirs(tmp,exist_ok=True); out=[]
    def lst(name):
        d=I[I.Language_ID==il[il.Name==name].ID.iloc[0]]; fn=tmp+name.replace(' ','_').replace('(','').replace(')','')+'.csv'; pd.DataFrame(dict(form=d.Form,meaning=d.Parameter_ID.map(ip))).dropna().to_csv(fn,index=False); return fn
    B=[(x,'Russian') for x in ('Lak','Dargwa','Ingush','Bezhta','Khanty','Erzya Mordvin')]+[(x,'Spanish') for x in ('Aymara','Nahuatl (Sierra de Zacapoaxtla variety)','Mosetén','Mapudungun','Guaraní','Wichí')]
    H=[('Old Irish','Latin'),('Old Irish','Sanskrit'),('Hittite','Sanskrit'),('Hittite','Latin'),('Tocharian B','Latin'),('Old English','Sanskrit'),('Old Church Slavonic','Sanskrit'),('Old Church Slavonic','Latin'),('Erzya Mordvin','Finnish'),('Khanty','Hungarian'),('Tongan','Hawaiian'),('Old English','Ancient Greek')]
    en=lst('English')
    for truth,pairs in (('unrelated',B),('related',H)):
        for a,b in pairs:
            r=FL.main(lst(a),lst(b),[en],tmp+'o',quiet=True); D=r['data'].reset_index(drop=True); E=D[D.chance_value.notna()]; R=E[~E.index.isin(set(r['candidates']))]; Rb=R[R.meaning.astype(str).isin(basic)]
            t=(R.chance_value<=.10).mean(); tb=(Rb.chance_value<=.10).mean(); ratio=tb/t; call='related' if ratio>1.10 else 'unrelated'
            out.append(dict(truth=truth,ranked=a,witness=b,claimed=r['claimed'],candidates=len(r['candidates']),rest=len(R),basic=len(Rb),share_all=round(t,3),share_basic=round(tb,3),ratio=round(ratio,2),call=call,right=call==truth)); print(out[-1],flush=True)
    o=pd.DataFrame(out); o.to_csv(_out+'_tail.csv',index=False); print(o.to_string(index=False)); q1=int(o.right.sum()); qa=int(o[o.truth=='unrelated'].right.sum()); qb=int(o[o.truth=='related'].right.sum())
    print(f"Q1 called right {q1} of {len(o)} (needed 20) | Q2 unrelated right {qa} of 12, related right {qb} of 12 (needed 9 each) | GOAL {'MET' if q1>=20 and qa>=9 and qb>=9 else 'MISSED'}"); print('DONE')
