"""A reconstructed donor dictionary as the witness: does the old Germanic layer of Finnic appear? FROZEN and committed before running.
Sections 92 to 101: with living or attested Germanic languages as witness the layer is invisible (Old Norse: detected in 1 of 8 Finnic languages,
3 of 234 loans named); section 96 blamed the witness lists, which no longer hold the sources. Here the witness is a list of RECONSTRUCTED
Proto-Germanic words (github.com/PLanza/Proto-Germanic-Cognates, 4,736 lemmas taken from Wiktionary with their descendants, CC0).
WITNESS LIST: a lemma gets every meaning that one of its English, Dutch, German, Swedish or Danish descendants has in the Intercontinental
Dictionary Series (descendant spelled exactly as an entry there, lower case, infinitive particle dropped). Form = the reconstructed spelling with
þ written θ, hw written xw, nasal hooks and the star dropped. Lemmas beginning or ending with a hyphen (affixes) are left out.
RANKED: the eight Finnic languages of section 92, forms and meanings as there. find_layer.py unchanged, no known-source list.
CONTROLS: the same witness against Nganasan, Tundra Nenets and Selkup (Uralic languages of Siberia with no Germanic contact).
A loan of the group = a UraLex borrowing row whose donor name contains Germanic or Swedish, for a meaning the witness has.
CHECKS Q1 layer DETECTED in at least 4 of the 8 Finnic languages.
       Q2 DETECTED in none of the 3 controls.
       Q3 pooled, at least 25 percent of the group's loans are on the candidate list (Old Norse as witness: 1.3 percent).
       Q4 pooled, at least 70 percent of the candidates carry a loan label of any donor.
GOAL: all four. The Germanic layer of Finnic was looked at in sections 93, 95, 96, 100 and 101 (with other witnesses), so this is not a blind layer;
the witness and its meanings are new and nothing was tuned on them.
python run_pgmc.py <ids cldf folder> <out prefix> <uralex cldf folder> <folder with pgm_ortho_cognates.csv>"""
import sys,os; _ids,_out,_ur,_pg=sys.argv[1:5]
import find_layer as FL
import numpy as np,pandas as pd,re,collections
if __name__=='__main__':
    f=pd.read_csv(_ur+'/forms.csv',dtype=str); b=pd.read_csv(_ur+'/borrowings.csv',dtype=str); l=pd.read_csv(_ur+'/languages.csv',dtype=str).set_index('ID').Name; p=pd.read_csv(_ur+'/parameters.csv',dtype=str).set_index('ID').Concepticon_ID
    f['form']=f.item_IPA.fillna(f.item_UPA).fillna(f.Form).str.strip(); f['meaning']=f.Parameter_ID.map(p); f['id']=f.ID; f=f.dropna(subset=['form','meaning']); don=b.groupby('Target_Form_ID').SourceLanguoid.apply(lambda x:'|'.join(sorted(set(map(str,x))))).to_dict()
    F=pd.read_csv(_ids+'/forms.csv',dtype=str,usecols=['Language_ID','Parameter_ID','Form']); il=pd.read_csv(_ids+'/languages.csv',dtype=str); ip=pd.read_csv(_ids+'/parameters.csv',dtype=str).set_index('ID').Concepticon_ID; F['c']=F.Parameter_ID.map(ip); F=F.dropna()
    nrm=lambda s: re.sub(r'^(to|att|at|zu|te|sich) ','',str(s).lower().strip()); cov={}
    for name in ['English','Dutch','German','Swedish','Danish']:
        d=F[F.Language_ID==il[il.Name==name].ID.iloc[0]]; m=collections.defaultdict(set)
        for f_,c in zip(d.Form,d.c): m[nrm(f_)].add(c)
        cov[name]=m
    o=pd.read_csv(_pg+'/pgm_ortho_cognates.csv',dtype=str); rows=[]
    for _,r in o.iterrows():
        w=r['Proto-Germanic']
        if not isinstance(w,str) or w.startswith('-') or w.endswith('-'): continue
        fo=w.replace('*','').replace('þ','θ').replace('hw','xw').replace('ą','a').replace('į','i').replace('ǫ','o').replace('ǭ','ō').replace('ų','u')
        for c in set().union(*[cov[k].get(nrm(r[k]),set()) for k in cov if isinstance(r[k],str)]): rows.append((fo,c))
    tmp=os.path.dirname(os.path.abspath(_out))+'/pgmc_tmp/'; os.makedirs(tmp,exist_ok=True); wb=pd.DataFrame(rows,columns=['form','meaning']).drop_duplicates(); fb=tmp+'pgmc.csv'; wb.to_csv(fb,index=False); wm=set(wb.meaning); print('witness rows',len(wb),'meanings',len(wm),flush=True)
    def rank(a):
        fn=tmp+'U'+a+'.csv'; f[f.Language_ID==a][['form','meaning','id']].to_csv(fn,index=False); return fn
    ing=lambda s: ('Germanic' in s) or ('Swedish' in s); out=[]; listed=[]
    for kind,ls in (('Finnic',['203','204','207','208','209','210','211','212']),('control',['901','902','907'])):
        for a in ls:
            r=FL.main(rank(a),fb,[],tmp+'o',quiet=True); Da=r['data']; C=Da.iloc[r['candidates']]; lab=[don.get(x,'') for x in C.id]; own=Da[Da.id.map(lambda x: ing(don.get(x,''))) & Da.meaning.isin(wm)]
            out.append(dict(kind=kind,ranked=l[a],words=len(Da),detected=bool(r['detected']),z=round(r['z'],1),candidates=len(C),cand_loan=sum(1 for x in lab if x),cand_group=sum(1 for x in lab if ing(x)),group_loans=len(own),found=int(own.id.isin(set(C.id)).sum()))); print(out[-1],flush=True)
            for (_,c),lb in zip(C.iterrows(),lab): listed.append(dict(ranked=l[a],form=c.form,meaning=c.meaning,counterpart=c.counterpart,label=lb))
    o_=pd.DataFrame(out); o_.to_csv(_out+'_pgmc.csv',index=False); pd.DataFrame(listed).to_csv(_out+'_pgmc_candidates.csv',index=False); P=o_[o_.kind=='Finnic']; K=o_[o_.kind=='control']
    q3=P.found.sum()/max(P.group_loans.sum(),1); q4=P.cand_loan.sum()/max(P.candidates.sum(),1)
    print(f"Q1 detected {P.detected.sum()} of 8 (needed 4) | Q2 controls detected {K.detected.sum()} of 3 (needed 0), control candidates {K.candidates.sum()} | Q3 found {P.found.sum()} of {P.group_loans.sum()} = {q3:.3f} (needed .25) | Q4 loans among candidates {P.cand_loan.sum()} of {P.candidates.sum()} = {q4:.3f} (needed .70) |",'GOAL MET' if P.detected.sum()>=4 and K.detected.sum()==0 and q3>=.25 and q4>=.7 else 'GOAL MISSED'); print('DONE')
