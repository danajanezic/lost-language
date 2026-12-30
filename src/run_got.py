"""Gothic, the oldest attested Germanic language, with its own recorded meanings, as the witness. FROZEN and committed before running.
Sections 110 to 113: an old layer is listed when the donor's words stand under their own old meanings. For Germanic the nearest thing in the open
is Streitberg's Gothic dictionary of 1910 (github.com/loanwordbank/streitberggothic, CC BY 4.0): 3,646 headwords of the fourth century with German
glosses. Its forms are close to the reconstructed ones and its meanings are those of the time, not of living descendants.
WITNESS LIST: a headword (letters only; þ written θ, ƕ xw, ei ī, q kw, gg ŋg) gets every meaning that a German gloss of one of its senses
(split at commas and semicolons) has in the German list of the Intercontinental Dictionary Series (exact match, lower case, letters only).
RANKED: the eight Finnic languages of section 92. find_layer.py as now published, without --more, no known-source list.
CONTROLS: the same witness against Nganasan, Tundra Nenets and Selkup.
A loan of the group = a UraLex borrowing row whose donor name contains Germanic or Swedish, for a meaning the witness has.
CHECKS (those of sections 102 and 107) Q1 DETECTED in at least 4 of the 8; Q2 in none of the 3 controls;
       Q3 pooled, at least 25 percent of the group's loans on the candidate list (Old Norse 1.3, reconstructed lemmas 2.6, larger Old Norse 0.7);
       Q4 pooled, at least 70 percent of the candidates carry a loan label of any donor.
GOAL: all four. The layer has been looked at before with other witnesses; this witness is new and nothing was tuned on it.
python run_got.py <ids cldf folder> <out prefix> <uralex cldf folder> <gothic cldf folder>"""
import sys,os; _ids,_out,_ur,_pg=sys.argv[1:5]
import find_layer as FL
import numpy as np,pandas as pd,re,collections
if __name__=='__main__':
    f=pd.read_csv(_ur+'/forms.csv',dtype=str); b=pd.read_csv(_ur+'/borrowings.csv',dtype=str); l=pd.read_csv(_ur+'/languages.csv',dtype=str).set_index('ID').Name; p=pd.read_csv(_ur+'/parameters.csv',dtype=str).set_index('ID').Concepticon_ID
    f['form']=f.item_IPA.fillna(f.item_UPA).fillna(f.Form).str.strip(); f['meaning']=f.Parameter_ID.map(p); f['id']=f.ID; f=f.dropna(subset=['form','meaning']); don=b.groupby('Target_Form_ID').SourceLanguoid.apply(lambda x:'|'.join(sorted(set(map(str,x))))).to_dict()
    F=pd.read_csv(_ids+'/forms.csv',dtype=str,usecols=['Language_ID','Parameter_ID','Form']); il=pd.read_csv(_ids+'/languages.csv',dtype=str); ip=pd.read_csv(_ids+'/parameters.csv',dtype=str).set_index('ID').Concepticon_ID; F['c']=F.Parameter_ID.map(ip); F=F.dropna()
    nrm=lambda s: re.sub(r'^(sich|zu) ','',re.sub(r'[^a-zäöüß ]','',str(s).lower())).strip(); d=F[F.Language_ID==il[il.Name=='German'].ID.iloc[0]]; ger=collections.defaultdict(set)
    for f_,c in zip(d.Form,d.c): ger[nrm(f_)].add(c)
    en=pd.read_csv(_pg+'/entries.csv',dtype=str).set_index('ID').Headword; se=pd.read_csv(_pg+'/senses.csv',dtype=str).dropna(subset=['Description','Entry_ID']); rows=[]
    for de,eid in zip(se.Description,se.Entry_ID):
        w=str(en.get(eid,'')).lower(); w=re.sub(r'[^a-zþƕïëēōā]','',w.replace('-',''))
        if len(w)<2: continue
        fo=w.replace('þ','θ').replace('ƕ','xw').replace('ei','ī').replace('q','kw').replace('gg','ŋg').replace('ï','i')
        for part in re.split(r'[;,]',de):
            for c in ger.get(nrm(part),()): rows.append((fo,c))
    tmp=os.path.dirname(os.path.abspath(_out))+'/got_tmp/'; os.makedirs(tmp,exist_ok=True); wb=pd.DataFrame(rows,columns=['form','meaning']).drop_duplicates(); fb=tmp+'got.csv'; wb.to_csv(fb,index=False); wm=set(wb.meaning); print('witness rows',len(wb),'words',wb.form.nunique(),'meanings',len(wm),flush=True)
    def rank(a):
        fn=tmp+'U'+a+'.csv'; f[f.Language_ID==a][['form','meaning','id']].to_csv(fn,index=False); return fn
    ing=lambda s: ('Germanic' in s) or ('Swedish' in s); out=[]; listed=[]
    for kind,ls in (('Finnic',['203','204','207','208','209','210','211','212']),('control',['901','902','907'])):
        for a in ls:
            r=FL.main(rank(a),fb,[],tmp+'o',quiet=True); Da=r['data']; C=Da.iloc[r['candidates']]; lab=[don.get(x,'') for x in C.id]; own=Da[Da.id.map(lambda x: ing(don.get(x,''))) & Da.meaning.isin(wm)]
            out.append(dict(kind=kind,ranked=l[a],words=len(Da),detected=bool(r['detected']),z=round(r['z'],1),candidates=len(C),cand_loan=sum(1 for x in lab if x),cand_group=sum(1 for x in lab if ing(x)),group_loans=len(own),found=int(own.id.isin(set(C.id)).sum()))); print(out[-1],flush=True)
            for (_,c),lb in zip(C.iterrows(),lab): listed.append(dict(ranked=l[a],form=c.form,meaning=c.meaning,counterpart=c.counterpart,label=lb))
    o_=pd.DataFrame(out); o_.to_csv(_out+'_got.csv',index=False); pd.DataFrame(listed).to_csv(_out+'_got_candidates.csv',index=False); P=o_[o_.kind=='Finnic']; K=o_[o_.kind=='control']
    q3=P.found.sum()/max(P.group_loans.sum(),1); q4=P.cand_loan.sum()/max(P.candidates.sum(),1)
    print(f"Q1 detected {P.detected.sum()} of 8 (needed 4) | Q2 controls detected {K.detected.sum()} of 3 (needed 0), control candidates {K.candidates.sum()} | Q3 found {P.found.sum()} of {P.group_loans.sum()} = {q3:.3f} (needed .25) | Q4 loans among candidates {P.cand_loan.sum()} of {P.candidates.sum()} = {q4:.3f} (needed .70) |",'GOAL MET' if P.detected.sum()>=4 and K.detected.sum()==0 and q3>=.25 and q4>=.7 else 'GOAL MISSED'); print('DONE')
