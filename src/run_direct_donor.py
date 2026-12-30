"""The recorded source itself as witness, inside the loanword database, by rule. FROZEN and committed before running.
Section 164: where the witness IS the recorded source the tool kept 39 of 40 claims. Those witnesses were European. The database also holds
lists of languages that are themselves recorded sources of others. RULE: every pair (ranked, witness) of database languages, the ranked one
neither Indo-European nor a creole, in which 30 words or more of the ranked language have a source row naming the witness (Indonesian also as
Malay, Mandarin Chinese also as Chinese, Imbabura Quechua as Quechua). Old High German is left out as a witness (the rows say "German").
That gives 13 pairs: Japanese, Vietnamese, White Hmong, Oroqen, Thai with Mandarin Chinese; Ceq Wong, Malagasy, Japanese with Indonesian;
Iraqw with Swahili; Indonesian with Dutch; Kanuri with Hausa; Hausa with Kanuri; Mapudungun with Imbabura Quechua.
English is the one known source (section 164). Each pair plain and with --more. Claim = detected and ten candidates or more.
CHECKS Q1 at least 11 of the 13 claimed (plain or with --more). Q2 of the candidates, pooled over the plain runs, at least 80 percent carry a
loan label. GOAL both.
Declared beforehand: the Chinese pairs are expected to be the hard ones. Their layers are old, the borrowers' words are single syllables,
and sections 83, 89 and 117 found Chinese layers poorly (12 percent of shared words). "Chinese" in the labels covers Old and Middle Chinese
and other Sinitic languages, of which Mandarin is a much-changed descendant or cousin. Malagasy and Indonesian are related (Austronesian), so a
claim there cannot be told from inheritance.
python run_direct_donor.py <ids cldf folder> <out prefix> x x     (run where bulk_same_source.csv is)"""
import sys,os; _or=sys.argv[2]; _av=list(sys.argv)
import find_layer as FL
sys.argv=list(_av)
import run_withheld as H
from run_withheld import *
PAIRS=[('Japanese','MandarinChinese','Chinese|Mandarin'),('Vietnamese','MandarinChinese','Chinese|Mandarin'),('WhiteHmong','MandarinChinese','Chinese|Mandarin'),('Oroqen','MandarinChinese','Chinese|Mandarin'),('Thai','MandarinChinese','Chinese|Mandarin'),('CeqWong','Indonesian','Malay|Indonesian'),('Malagasy','Indonesian','Malay|Indonesian'),('Japanese','Indonesian','Malay|Indonesian'),('Iraqw','Swahili','Swahili'),('Indonesian','Dutch','Dutch'),('Kanuri','Hausa','Hausa'),('Hausa','Kanuri','Kanuri'),('Mapudungun','ImbaburaQuechua','Quechua')]
if __name__=='__main__':
    P=pd.read_csv(EXT+'wold/parameters.csv',dtype=str).set_index('ID'); Wall=pd.read_csv(EXT+'wold/forms.csv',dtype=str); Ball=pd.read_csv(EXT+'wold/borrowings.csv',dtype=str)
    tmp=os.path.dirname(os.path.abspath(_or))+'/direct_tmp/'; os.makedirs(tmp,exist_ok=True); done={}; out=[]
    def csv(l):
        if l not in done:
            Wd,_,_=H.words(l,P,Wall,Ball); fn=tmp+l+'.csv'; pd.DataFrame(dict(form=Wd.Form,meaning=Wd.con)).to_csv(fn,index=False); done[l]=(fn,Wd)
        return done[l][0]
    en=csv('English')
    for a,b,k in PAIRS:
        fa=csv(a); Wd=done[a][1]; B=Ball[Ball.Target_Form_ID.isin(Wd.ID)]; lab=int(B[B.Source_languoid.fillna('').str.contains(k)].Target_Form_ID.nunique()); LAB={(str(f),str(m)):x for f,m,x in zip(Wd.Form,Wd.con,Wd.label)}; row=dict(ranked=a,witness=b,labelled=lab)
        for name,more in (('plain',False),('more',True)):
            r=FL.main(fa,csv(b),[en],tmp+'o',quiet=True,more=more); C=r['data'].iloc[r['candidates']]; lb=[LAB.get((str(f),str(m)),'') for f,m in zip(C.form,C.meaning)]; row.update({name+'_z':round(r['z'],1),name+'_candidates':len(C),name+'_labelled':sum(1 for x in lb if x),name+'_from_witness':sum(1 for x in lb if re.search(k,x)),name+'_claimed':bool(r['claimed'])})
        out.append(row); print(row,flush=True)
    o=pd.DataFrame(out); o.to_csv(_or+'_direct_donor.csv',index=False); print(o.to_string(index=False)); q1=int((o.plain_claimed|o.more_claimed).sum()); q2=o.plain_labelled.sum()/max(o.plain_candidates.sum(),1)
    print(f"Q1 claimed plain or with --more {q1} of {len(o)} (needed 11; plain {int(o.plain_claimed.sum())}, --more {int(o.more_claimed.sum())}) | Q2 plain candidates with a loan label {int(o.plain_labelled.sum())} of {int(o.plain_candidates.sum())} = {q2:.3f} (at least .80); labelled as from the witness {int(o.plain_from_witness.sum())} |",'GOAL MET' if q1>=11 and q2>=.8 else 'GOAL MISSED'); print('DONE')
