"""A much larger donor-side vocabulary with glosses as the witness. FROZEN and committed before running.
Section 106: old sources are mostly missing from two-thousand-word lists. The English Wiktionary's Old Norse vocabulary (4,974 words with English
glosses; github.com/loanwordbank/wiktionary_cldf, text CC BY-SA, not redistributed here) is three times the size of the Old Norse list used in
section 92, and its glosses give several meanings per word.
WITNESS LIST: an Old Norse word (as spelled; single words, no affixes) gets every UraLex meaning whose English name (the part before any
underscore, lower case) occurs as a whole word in its gloss.
RANKED: the eight Finnic languages of section 92, forms and meanings as there. find_layer.py unchanged, no known-source list.
CONTROLS: the same witness against Nganasan, Tundra Nenets and Selkup.
A loan of the group = a UraLex borrowing row whose donor name contains Germanic or Swedish, for a meaning the witness has.
CHECKS (those of run_pgmc.py) Q1 DETECTED in at least 4 of the 8 Finnic languages; Q2 in none of the 3 controls;
       Q3 pooled, at least 25 percent of the group's loans on the candidate list (section 92, Old Norse of 1,442 words: 1.3; section 102: 2.6);
       Q4 pooled, at least 70 percent of the candidates carry a loan label of any donor.
GOAL: all four. The layer has been looked at before with other witnesses; this witness is new and nothing was tuned on it.
python run_onw.py <ids cldf folder> <out prefix> <uralex cldf folder> <folder with old_norse.csv>"""
import sys,os; _ids,_out,_ur,_pg=sys.argv[1:5]
import find_layer as FL
import numpy as np,pandas as pd,re,collections
if __name__=='__main__':
    f=pd.read_csv(_ur+'/forms.csv',dtype=str); b=pd.read_csv(_ur+'/borrowings.csv',dtype=str); l=pd.read_csv(_ur+'/languages.csv',dtype=str).set_index('ID').Name; p=pd.read_csv(_ur+'/parameters.csv',dtype=str).set_index('ID').Concepticon_ID
    f['form']=f.item_IPA.fillna(f.item_UPA).fillna(f.Form).str.strip(); f['meaning']=f.Parameter_ID.map(p); f['id']=f.ID; f=f.dropna(subset=['form','meaning']); don=b.groupby('Target_Form_ID').SourceLanguoid.apply(lambda x:'|'.join(sorted(set(map(str,x))))).to_dict()
    pn=pd.read_csv(_ur+'/parameters.csv',dtype=str); key={re.sub(r'_.*$','',str(n).lower().strip()):c for n,c in zip(pn.Name,pn.Concepticon_ID)}; on=pd.read_csv(_pg+'/old_norse.csv',dtype=str).dropna(subset=['L2_orth','L2_gloss']); rows=[]
    for w,g in zip(on.L2_orth,on.L2_gloss):
        if w.startswith('-') or w.endswith('-') or ' ' in w.strip(): continue
        for t in set(re.findall(r"[a-z]+",g.lower())):
            if t in key: rows.append((w.strip().lower(),key[t]))
    tmp=os.path.dirname(os.path.abspath(_out))+'/onw_tmp/'; os.makedirs(tmp,exist_ok=True); wb=pd.DataFrame(rows,columns=['form','meaning']).drop_duplicates(); fb=tmp+'on.csv'; wb.to_csv(fb,index=False); wm=set(wb.meaning); print('witness rows',len(wb),'words',wb.form.nunique(),'meanings',len(wm),flush=True)
    def rank(a):
        fn=tmp+'U'+a+'.csv'; f[f.Language_ID==a][['form','meaning','id']].to_csv(fn,index=False); return fn
    ing=lambda s: ('Germanic' in s) or ('Swedish' in s); out=[]; listed=[]
    for kind,ls in (('Finnic',['203','204','207','208','209','210','211','212']),('control',['901','902','907'])):
        for a in ls:
            r=FL.main(rank(a),fb,[],tmp+'o',quiet=True); Da=r['data']; C=Da.iloc[r['candidates']]; lab=[don.get(x,'') for x in C.id]; own=Da[Da.id.map(lambda x: ing(don.get(x,''))) & Da.meaning.isin(wm)]
            out.append(dict(kind=kind,ranked=l[a],words=len(Da),detected=bool(r['detected']),z=round(r['z'],1),candidates=len(C),cand_loan=sum(1 for x in lab if x),cand_group=sum(1 for x in lab if ing(x)),group_loans=len(own),found=int(own.id.isin(set(C.id)).sum()))); print(out[-1],flush=True)
            for (_,c),lb in zip(C.iterrows(),lab): listed.append(dict(ranked=l[a],form=c.form,meaning=c.meaning,counterpart=c.counterpart,label=lb))
    o_=pd.DataFrame(out); o_.to_csv(_out+'_onw.csv',index=False); pd.DataFrame(listed).to_csv(_out+'_onw_candidates.csv',index=False); P=o_[o_.kind=='Finnic']; K=o_[o_.kind=='control']
    q3=P.found.sum()/max(P.group_loans.sum(),1); q4=P.cand_loan.sum()/max(P.candidates.sum(),1)
    print(f"Q1 detected {P.detected.sum()} of 8 (needed 4) | Q2 controls detected {K.detected.sum()} of 3 (needed 0), control candidates {K.candidates.sum()} | Q3 found {P.found.sum()} of {P.group_loans.sum()} = {q3:.3f} (needed .25) | Q4 loans among candidates {P.cand_loan.sum()} of {P.candidates.sum()} = {q4:.3f} (needed .70) |",'GOAL MET' if P.detected.sum()>=4 and K.detected.sum()==0 and q3>=.25 and q4>=.7 else 'GOAL MISSED'); print('DONE')
