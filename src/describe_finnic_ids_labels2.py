"""DESCRIPTION, not a test (review issue #77): section 135's label count redone with the meaning required to agree, and its table written by
the script. A candidate is covered only if its spelling (brought to the ordinary one as in describe_finnic_ids_labels.py) equals a UraLex form
of the language AND the two lists give that word the same Concepticon concept. Homonyms are no longer pooled: the label is that of the UraLex
row with that form and concept. Also written: every candidate with whether and how it was covered, for audit.
python describe_finnic_ids_labels2.py <uralex cldf folder> <folder with the candidate files and finids_tmp> <out prefix>"""
import sys,pandas as pd
U,T,O=sys.argv[1:4]; f=pd.read_csv(U+'/forms.csv',dtype=str); b=pd.read_csv(U+'/borrowings.csv',dtype=str); up=pd.read_csv(U+'/parameters.csv',dtype=str).set_index('ID').Concepticon_Gloss
don=b.groupby('Target_Form_ID').SourceLanguoid.apply(lambda x:'|'.join(sorted(set(map(str,x))))).to_dict(); out=[]; rows=[]
nz=lambda w: str(w).lower().replace('r̃','r').replace('y','j').replace('ü','y').replace('w','v').replace('æ','ä').replace('ə','õ'); ger=lambda x: 'Germanic' in x or 'Swedish' in x
for lang,uid in (('Finnish','203'),('Estonian','210')):
    u=f[f.Language_ID==uid].copy(); u['k']=u.Form.str.lower().str.strip(); u['g']=u.Parameter_ID.map(up); u['don']=u.ID.map(don).fillna('')
    lab=u.groupby(['k','g']).don.apply(lambda s:'|'.join(sorted(set(x for x in s if x)))).to_dict(); forms=set(u.k)
    for fn,tag in ((T+'/ol2_old_layers_ids2_candidates.csv','known sources set aside (section 134)'),(T+'/fi_finnic_ids_candidates.csv','plain (section 132)')):
        c=pd.read_csv(fn); c=c[(c.ranked==lang)&((c.witness=='Proto-Germanic') if 'witness' in c else True)]; L=[]
        for fo,m in zip(c.form,c.meaning):
            k=(nz(fo),str(m)); cov=k in lab; L+= [lab[k]] if cov else []; rows.append(dict(language=lang,list=tag,form=fo,meaning=m,spelling_in_uralex=k[0] in forms,covered_with_same_concept=cov,label=lab.get(k,'')))
        out.append(dict(language=lang,list=tag,candidates=len(c),spelling_in_uralex=sum(nz(x) in forms for x in c.form),covered_with_same_concept=len(L),labelled_loan=sum(1 for x in L if x),germanic=sum(1 for x in L if ger(x))))
    base=[v for v in lab.values()]; out.append(dict(language=lang,list='all UraLex rows of the language (form and concept)',candidates=len(base),spelling_in_uralex=len(base),covered_with_same_concept=len(base),labelled_loan=sum(1 for x in base if x),germanic=sum(1 for x in base if ger(x))))
o=pd.DataFrame(out); o.to_csv(O+'_finnic_ids_labels2.csv',index=False); pd.DataFrame(rows).to_csv(O+'_finnic_ids_labels2_rows.csv',index=False); print(o.to_string(index=False))
