"""Related or not, second try: a significance test in place of a ratio. FROZEN and committed before running.
Section 180: the ratio of basic-word matches outside the candidate list separates related from unrelated pairs on average, but its line sat
inside the noise. Recomputed after the fact from the two saved tables (48 pairs) as a two-proportion z (share of chance values .10 or less
among basic meanings against the share among the other meanings, pooled variance, candidates left aside): the 24 unrelated pairs -3.1 to 1.2;
the 24 related pairs -0.1 to 5.9, 14 of them at 2.0 or more. Rule fixed from that: Z of 2.0 or more = RELATED (warning: a claim may be
inheritance); below = NO SIGN (which does not show the languages unrelated). One-sided on purpose.
Tested on 24 pairs used in neither earlier set.
UNRELATED, with a known borrowed layer: Tsez (Mokok), Tabasaran (Southern), Lezgian, Avar, Nenets, Selkup with Russian; Toba, Shipibo-Conibo,
  Aguaruna, Tacana, Yagua, Pilaga with Spanish.
RELATED: Old High German, Sanskrit; Old Norse, Latin; Old Norse, Sanskrit; Gothic, Latin; Hittite, Ancient Greek; Old Irish, Ancient Greek;
  Avestan, Latin; Avestan, Ancient Greek; Lithuanian, Old Irish; Mansi, Hungarian; Maori, Tongan; Khanty, Finnish.
English is the known source, as before.
CHECKS Q1 no unrelated pair flagged (0 of 12). Q2 at least 6 of the 12 related pairs flagged. GOAL both.
Declared: the rule was chosen after seeing both earlier sets, so only this third set tests it; a pass gives a warning that fires for about
half of related pairs and stays silent otherwise, not a separation of inherited from borrowed words.
python run_tail2.py <ids cldf folder> <out prefix> <uralex cldf folder> x"""
import sys,os; _ids,_out,_ur=sys.argv[1:4]
import find_layer as FL
import numpy as np,pandas as pd
if __name__=='__main__':
    I=pd.read_csv(_ids+'/forms.csv',dtype=str,usecols=['Language_ID','Parameter_ID','Form']); il=pd.read_csv(_ids+'/languages.csv',dtype=str); ipar=pd.read_csv(_ids+'/parameters.csv',dtype=str); ip=ipar.set_index('ID').Concepticon_ID
    up=pd.read_csv(_ur+'/parameters.csv',dtype=str); basic=set(up[(up.Swadesh207=='yes')|(up.Leipzig_Jakarta=='yes')].Concepticon_ID.dropna().astype(str))
    tmp=os.path.dirname(os.path.abspath(_out))+'/tail_tmp/'; os.makedirs(tmp,exist_ok=True); out=[]
    def lst(name):
        d=I[I.Language_ID==il[il.Name==name].ID.iloc[0]]; fn=tmp+name.replace(' ','_').replace('(','').replace(')','')+'.csv'; pd.DataFrame(dict(form=d.Form,meaning=d.Parameter_ID.map(ip))).dropna().to_csv(fn,index=False); return fn
    B=[(x,'Russian') for x in ('Tsez (Mokok dialect)','Tabasaran (Southern dialect)','Lezgian','Avar','Nenets','Selkup')]+[(x,'Spanish') for x in ('Toba','Shipibo-Conibo','Aguaruna','Tacana','Yagua','Pilagá')]
    H=[('Old High German','Sanskrit'),('Old Norse','Latin'),('Old Norse','Sanskrit'),('Gothic','Latin'),('Hittite','Ancient Greek'),('Old Irish','Ancient Greek'),('Avestan','Latin'),('Avestan','Ancient Greek'),('Lithuanian','Old Irish'),('Mansi','Hungarian'),('Maori','Tongan'),('Khanty','Finnish')]
    for x in sorted({n for p in B+H for n in p}): assert (il.Name==x).sum()==1,x
    en=lst('English')
    for truth,pairs in (('unrelated',B),('related',H)):
        for a,b in pairs:
            r=FL.main(lst(a),lst(b),[en],tmp+'o',quiet=True); D=r['data'].reset_index(drop=True); E=D[D.chance_value.notna()]; R=E[~E.index.isin(set(r['candidates']))]; Rb=R[R.meaning.astype(str).isin(basic)]
            Rn=R[~R.meaning.astype(str).isin(basic)]; t=(R.chance_value<=.10).mean(); tb=(Rb.chance_value<=.10).mean(); tn=(Rn.chance_value<=.10).mean(); z=(tb-tn)/np.sqrt(t*(1-t)*(1/len(Rb)+1/len(Rn))); call='related' if z>=2.0 else 'no sign'
            out.append(dict(truth=truth,ranked=a,witness=b,claimed=r['claimed'],candidates=len(r['candidates']),rest=len(R),basic=len(Rb),share_all=round(t,3),share_basic=round(tb,3),z=round(z,2),call=call)); print(out[-1],flush=True)
    o=pd.DataFrame(out); o.to_csv(_out+'_tail2.csv',index=False); print(o.to_string(index=False)); qa=int((o[o.truth=='unrelated'].call=='related').sum()); qb=int((o[o.truth=='related'].call=='related').sum())
    print(f"Q1 unrelated flagged {qa} of 12 (needed 0) | Q2 related flagged {qb} of 12 (needed 6) | GOAL {'MET' if qa==0 and qb>=6 else 'MISSED'}"); print('DONE')
