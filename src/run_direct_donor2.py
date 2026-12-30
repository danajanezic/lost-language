"""Section 165 again with an explicit alias map and the eligible pairs listed before scoring (review issue #96). FROZEN before running.
Section 165 chose its pairs with unanchored patterns, and one pair came in through a substring collision. Here a source row counts for a
witness only if its source language name EQUALS one of the names listed for that witness:
  Indonesian: Malay, Indonesian          MandarinChinese: Chinese, Mandarin Chinese, Northern Chinese          Swahili: Swahili
  Hausa: Hausa          Kanuri: Kanuri          Dutch: Dutch          ImbaburaQuechua: Quechua          Malagasy: Malagasy          Japanese: Japanese
Left out on purpose, as other languages or other stages: Old Chinese, Middle Chinese, Hokkien, Cantonese, Min, Southern Chinese; Middle Dutch;
Cuzco Quechua; Pre-Malagasy; Proto-Malayo-Polynesian, Malayo-Polynesian and Malayalam. "Chinese" and "Quechua" are the database's own
undivided names and are taken as the witness for want of anything narrower; that is a weakness of the labels, declared.
RULE as section 165: ranked language neither Indo-European nor a creole; 30 words or more with such a source row, immediate or earlier.
STEP 1 (mode 'list') writes the inventory of ALL pairs with their counts, eligible or not, and scores nothing. It is committed first.
STEP 2 (mode 'run') scores the eligible pairs: English the one known source, plain and with --more, claim = detected and ten candidates.
CHECKS Q1 at least 85 percent of the eligible pairs claimed (plain or --more); Q2 at least 80 percent of plain candidates carry a loan label.
GOAL both. Reported: candidates whose own immediate label is one of the witness's listed names. Not blind: section 165 is known.
python run_direct_donor2.py <ids cldf folder> <out prefix> <list|run> x     (run where bulk_same_source.csv is)"""
import sys,os; _or=sys.argv[2]; _mode=sys.argv[3]; _av=list(sys.argv)
import find_layer as FL
sys.argv=list(_av)
import run_withheld as H
from run_withheld import *
ALIAS={'Indonesian':{'Malay','Indonesian'},'MandarinChinese':{'Chinese','Mandarin Chinese','Northern Chinese'},'Swahili':{'Swahili'},'Hausa':{'Hausa'},'Kanuri':{'Kanuri'},'Dutch':{'Dutch'},'ImbaburaQuechua':{'Quechua'},'Malagasy':{'Malagasy'},'Japanese':{'Japanese'}}
OUT={'Dutch','English','LowerSorbian','OldHighGerman','Romanian','SeliceRomani','Saramaccan','SeychellesCreole'}
if __name__=='__main__':
    P=pd.read_csv(EXT+'wold/parameters.csv',dtype=str).set_index('ID'); Wall=pd.read_csv(EXT+'wold/forms.csv',dtype=str); Ball=pd.read_csv(EXT+'wold/borrowings.csv',dtype=str)
    tmp=os.path.dirname(os.path.abspath(_or))+'/direct2_tmp/'; os.makedirs(tmp,exist_ok=True); done={}
    def csv(l):
        if l not in done:
            Wd,_,_=H.words(l,P,Wall,Ball); fn=tmp+l+'.csv'; pd.DataFrame(dict(form=Wd.Form,meaning=Wd.con)).to_csv(fn,index=False); done[l]=(fn,Wd)
        return done[l][0]
    inv=[]
    for a in sorted(set(Wall.Language_ID)-OUT):
        csv(a); Wd=done[a][1]; B=Ball[Ball.Target_Form_ID.isin(Wd.ID)]
        for w,names in ALIAS.items():
            if w==a: continue
            m=B[B.Source_languoid.fillna('').isin(names)]; n=int(m.Target_Form_ID.nunique())
            if n: inv.append(dict(ranked=a,witness=w,words=n,names='; '.join(f'{k} {v}' for k,v in m.drop_duplicates('Target_Form_ID').Source_languoid.value_counts().items()),eligible=n>=30))
    inv=pd.DataFrame(inv).sort_values(['eligible','words'],ascending=False); inv.to_csv(_or+'_direct_donor2_inventory.csv',index=False); print(inv.to_string(index=False)); print('eligible pairs',int(inv.eligible.sum()))
    if _mode=='list': print('DONE'); sys.exit()
    en=csv('English'); out=[]
    for a,b in zip(inv[inv.eligible].ranked,inv[inv.eligible].witness):
        fa=csv(a); Wd=done[a][1]; LAB={(str(f),str(m)):x for f,m,x in zip(Wd.Form,Wd.con,Wd.label)}; row=dict(ranked=a,witness=b,words=int(inv[(inv.ranked==a)&(inv.witness==b)].words.iloc[0]))
        for name,more in (('plain',False),('more',True)):
            r=FL.main(fa,csv(b),[en],tmp+'o',quiet=True,more=more); C=r['data'].iloc[r['candidates']]; lb=[LAB.get((str(f),str(m)),'') for f,m in zip(C.form,C.meaning)]; row.update({name+'_z':round(r['z'],1),name+'_candidates':len(C),name+'_labelled':sum(1 for x in lb if x),name+'_from_witness':sum(1 for x in lb if set(x.split('+'))&ALIAS[b]),name+'_claimed':bool(r['claimed'])})
        out.append(row); print(row,flush=True)
    o=pd.DataFrame(out); o.to_csv(_or+'_direct_donor2.csv',index=False); print(o.to_string(index=False)); c=(o.plain_claimed|o.more_claimed); q1=c.mean(); q2=o.plain_labelled.sum()/max(o.plain_candidates.sum(),1)
    print(f"Q1 claimed {int(c.sum())} of {len(o)} = {q1:.3f} (at least .85) | Q2 plain candidates with a loan label {int(o.plain_labelled.sum())} of {int(o.plain_candidates.sum())} = {q2:.3f} (at least .80); own label names the witness {int(o.plain_from_witness.sum())} |",'GOAL MET' if q1>=.85 and q2>=.8 else 'GOAL MISSED'); print('DONE')
