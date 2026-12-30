"""Inherited or borrowed? The share of basic meanings among the candidates. FROZEN and committed before running.
Section 138: between related languages a claim may be common inheritance (Lithuanian with Sanskrit). Languages keep their basic words and
borrow the rest, so inherited sets should be rich in basic meanings and borrowed layers poor. BASIC = the 226 concepts of the Swadesh 207 and
Leipzig-Jakarta lists (flags in UraLex's parameter table; 188 of them occur in the series' lists). RATIO = share of basic meanings among the
candidates, divided by their share among all ranked words that have a counterpart. Development on the nine claimed pairs of section 138: eight
borrowed layers 0.00 to 0.80, Lithuanian with Sanskrit 2.21. Rule fixed from that: ratio 1.0 or less = BORROWED, 1.5 or more = INHERITED,
between = no call. Tested here on 24 pairs not among those nine.
BORROWED (ranked, witness) Finnish, Swedish; Estonian, Latvian; Komi, Russian; Mari, Russian; Udmurt, Russian; Chechen, Russian; Hungarian,
  German; Northern Saami, Swedish; Basque, Spanish; Basque, Latin; Central Thai, Sanskrit; Hungarian, Latin.
INHERITED Latin, Sanskrit; Ancient Greek, Sanskrit; Gothic, Sanskrit; Avestan, Sanskrit; Old Norse, Gothic; Hawaiian, Maori; Tongan, Rapa Nui;
  Finnish, Hungarian; Finnish, Mansi; Lithuanian, Latin; Gothic, Ancient Greek; Lithuanian, Ancient Greek.
English is the known source. A pair the tool does not claim (detected and ten candidates) is void.
CHECKS Q1 at least 80 percent of the valid pairs called right. Q2 at most 2 wrong calls. Q3 at least 8 valid pairs in each group. GOAL all.
Declared: several inherited pairs also hold some loans (Avestan and Sanskrit, Old Norse and Gothic share little; Polynesian languages share
English words, set aside), and some borrowed pairs are distantly related (Basque is not; Komi and Russian are not).
python run_inherited_or_borrowed.py <ids cldf folder> <out prefix> <uralex cldf folder> x"""
import sys,os; _ids,_out,_ur=sys.argv[1:4]
import find_layer as FL
import numpy as np,pandas as pd
if __name__=='__main__':
    I=pd.read_csv(_ids+'/forms.csv',dtype=str,usecols=['Language_ID','Parameter_ID','Form']); il=pd.read_csv(_ids+'/languages.csv',dtype=str); ipar=pd.read_csv(_ids+'/parameters.csv',dtype=str); ip=ipar.set_index('ID').Concepticon_ID
    up=pd.read_csv(_ur+'/parameters.csv',dtype=str); basic=set(up[(up.Swadesh207=='yes')|(up.Leipzig_Jakarta=='yes')].Concepticon_ID.dropna().astype(str))
    tmp=os.path.dirname(os.path.abspath(_out))+'/iob_tmp/'; os.makedirs(tmp,exist_ok=True); out=[]
    def lst(name):
        d=I[I.Language_ID==il[il.Name==name].ID.iloc[0]]; fn=tmp+name.replace(' ','_').replace('(','').replace(')','')+'.csv'; pd.DataFrame(dict(form=d.Form,meaning=d.Parameter_ID.map(ip))).dropna().to_csv(fn,index=False); return fn
    B=[('Finnish','Swedish'),('Estonian','Latvian'),('Komi','Russian'),('Mari','Russian'),('Udmurt','Russian'),('Chechen','Russian'),('Hungarian','German'),('Northern Saami','Swedish'),('Basque','Spanish'),('Basque','Latin'),('Central Thai','Sanskrit'),('Hungarian','Latin')]
    H=[('Latin','Sanskrit'),('Ancient Greek','Sanskrit'),('Gothic','Sanskrit'),('Avestan','Sanskrit'),('Old Norse','Gothic'),('Hawaiian','Maori'),('Tongan','Rapa Nui'),('Finnish','Hungarian'),('Finnish','Mansi'),('Lithuanian','Latin'),('Gothic','Ancient Greek'),('Lithuanian','Ancient Greek')]
    en=lst('English')
    for truth,pairs in (('borrowed',B),('inherited',H)):
        for a,b in pairs:
            r=FL.main(lst(a),lst(b),[en],tmp+'o',quiet=True); D=r['data']; C=D.iloc[r['candidates']]; E=D[D.chance_value.notna()]; sc=C.meaning.astype(str).isin(basic).mean() if len(C) else float('nan'); sb=E.meaning.astype(str).isin(basic).mean(); ratio=sc/sb if sb>0 else float('nan')
            call='void' if not r['claimed'] else ('borrowed' if ratio<=1.0 else ('inherited' if ratio>=1.5 else 'no call')); out.append(dict(truth=truth,ranked=a,witness=b,z=round(r['z'],1),candidates=len(C),basic_share_candidates=round(sc,3),basic_share_all=round(sb,3),ratio=round(ratio,2),call=call,right=call==truth)); print(out[-1],flush=True)
    o=pd.DataFrame(out); o.to_csv(_out+'_inherited_or_borrowed.csv',index=False); v=o[o.call!='void']; q1=v.right.mean(); wrong=int(((v.call!='no call')&~v.right).sum()); nb=int((v.truth=='borrowed').sum()); nh=int((v.truth=='inherited').sum())
    print(o.to_string(index=False)); print(f"Q1 called right {int(v.right.sum())} of {len(v)} valid = {q1:.3f} (at least .80) | Q2 wrong calls {wrong} (at most 2) | Q3 valid pairs: borrowed {nb}, inherited {nh} (at least 8 each) | no call {int((v.call=='no call').sum())} |",'GOAL MET' if q1>=.8 and wrong<=2 and nb>=8 and nh>=8 else 'GOAL MISSED'); print('DONE')
