"""DESCRIPTION, not a test: the Finnish and Estonian candidates of sections 132 and 134, checked by rule against UraLex's loan labels where the
two word lists overlap. The series' spelling is first brought to the ordinary one (r̃ to r, y to j, ü to y, w to v, æ to ä, ə to õ); a candidate
is covered if that spelling equals a UraLex form of the language; its label is the donor name(s) UraLex gives that form.
python describe_finnic_ids_labels.py <uralex cldf folder> <folder with the candidate files and finids_tmp>"""
import sys,pandas as pd
U,T=sys.argv[1],sys.argv[2]; f=pd.read_csv(U+'/forms.csv',dtype=str); b=pd.read_csv(U+'/borrowings.csv',dtype=str); don=b.groupby('Target_Form_ID').SourceLanguoid.apply(lambda x:'|'.join(sorted(set(map(str,x))))).to_dict(); out=[]
nz=lambda w: str(w).lower().replace('r̃','r').replace('y','j').replace('ü','y').replace('w','v').replace('æ','ä').replace('ə','õ'); ger=lambda x: 'Germanic' in x or 'Swedish' in x
for lang,uid in (('Finnish','203'),('Estonian','210')):
    u=f[f.Language_ID==uid].copy(); u['k']=u.Form.str.lower().str.strip(); u['don']=u.ID.map(don).fillna(''); lab=u.groupby('k').don.apply(lambda s:'|'.join(sorted(set(x for x in s if x)))).to_dict()
    allw=pd.read_csv(f'{T}/finids_tmp/{lang}.csv',dtype=str).form.map(nz); base=[lab[x] for x in set(allw) if x in lab]
    for fn,tag in ((T+'/ol2_old_layers_ids2_candidates.csv','known sources set aside (section 134)'),(T+'/fi_finnic_ids_candidates.csv','plain (section 132)')):
        c=pd.read_csv(fn); c=c[(c.ranked==lang)&((c.witness=='Proto-Germanic') if 'witness' in c else True)]; L=[lab[x] for x in c.form.map(nz) if x in lab]
        out.append(dict(language=lang,list=tag,candidates=len(c),in_uralex=len(L),labelled_loan=sum(1 for x in L if x),germanic=sum(1 for x in L if ger(x)),whole_list_in_uralex=len(base),whole_list_loans=sum(1 for x in base if x),whole_list_germanic=sum(1 for x in base if ger(x))))
print(pd.DataFrame(out).to_string(index=False))
