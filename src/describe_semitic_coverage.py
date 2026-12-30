"""DESCRIPTION, no goal (review issue #96): is section 161's miss against Akkadian a matter of coverage? The reviewer noted that the Akkadian
list is smaller and covers fewer meanings than the Aramaic one, so the miss cannot be put down to linguistic distance. Here the five borrowers
of section 161 against four witnesses: Ancient Aramaic as it is; Aramaic cut to the meanings the Akkadian list has; Aramaic cut further to no
more words per meaning than Akkadian has; and Akkadian. If Aramaic still shows the layers on Akkadian's own meanings, coverage is not the
reason; gloss quality (the Akkadian list is keyed to meanings by dictionary glosses) remains unmatched and is not tested here.
--more, no known source, claim = detected and ten candidates, as in sections 155 and 161.
python describe_semitic_coverage.py <ids cldf folder> <out prefix> <data/external folder> x"""
import sys,os,json,re,collections; _ids,_out,_ext=sys.argv[1:4]
import find_layer as FL
import numpy as np,pandas as pd
if __name__=='__main__':
    I=pd.read_csv(_ids+'/forms.csv',dtype=str,usecols=['Language_ID','Parameter_ID','Form']); il=pd.read_csv(_ids+'/languages.csv',dtype=str); ipar=pd.read_csv(_ids+'/parameters.csv',dtype=str); ip=ipar.set_index('ID').Concepticon_ID; nm=ipar.drop_duplicates('Concepticon_ID').set_index('Concepticon_ID').Concepticon_Gloss
    tmp=os.path.dirname(os.path.abspath(_out))+'/sem3_tmp/'; os.makedirs(tmp,exist_ok=True); out=[]; rows=[]
    g=lambda x: re.sub(r'\(.*?\)|^the |^to ','',str(x).lower()).strip(); M=collections.defaultdict(set)
    for r in ipar.dropna(subset=['Concepticon_ID']).itertuples():
        for p in re.split('[,/;]',str(r.Name).lower()):
            if g(p): M[g(p)].add(r.Concepticon_ID)
    def write(name,pairs):
        fn=tmp+name.replace(' ','_').replace('(','').replace(')','')+'.csv'; pd.DataFrame(sorted(set(pairs)),columns=['form','meaning']).to_csv(fn,index=False); return fn
    def lst(name):
        d=I[I.Language_ID==il[il.Name==name].ID.iloc[0]]; f=d.Form.str.replace('ʁ','ʔ') if name=='Ancient Aramaic' else d.Form; x=pd.DataFrame(dict(form=f,meaning=d.Parameter_ID.map(ip))).dropna(); return write(name,list(zip(x.form,x.meaning)))
    art=lambda x: re.sub(r'^(a|an|the|to|be|of) ','',g(x)).strip(); parts=lambda t: {art(p) for p in re.split(r'[,;/]| or ',str(t).lower()) if art(p)}
    def keys(*texts):
        k=set()
        for t in texts: k|=parts(re.sub(r'\(\d+x/\d+%\)','',str(t)))
        return {c for w in k for c in M.get(w,())}
    S=[(x['cf'],c) for x in json.load(open(_ext+'/epsd2_src.json')) if ' ' not in x['cf'] and int(x['freq'] or 0)>=5 for c in keys(x['gw'],x.get('meaning',''),*x.get('senses',[]))]
    A=[(e['cf'],c) for fn in ('gloss-akk.json','gloss-akk-x-stdbab.json','gloss-akk-x-neoass.json') for e in json.load(open(_ext+'/oracc/'+fn)).get('entries',[]) if e.get('cf') and ' ' not in e['cf'] for c in keys(e.get('gw',''),*[z.get('mng','') for z in e.get('senses',[]) if isinstance(z,dict)])]
    F={'Sumerian':write('Sumerian',S),'Akkadian':write('Akkadian',A)}; print('Sumerian rows',len(set(S)),'Akkadian rows',len(set(A)),flush=True)
    def get(n):
        if n not in F: F[n]=lst(n)
        return F[n]
    def merged(names):
        fn=tmp+'M_'+'_'.join(x[:3] for x in names)+'.csv'; pd.concat([pd.read_csv(get(x),dtype=str) for x in names]).drop_duplicates().to_csv(fn,index=False); return fn
    ak=pd.read_csv(get('Akkadian'),dtype=str); ar=pd.read_csv(get('Ancient Aramaic'),dtype=str); cov=set(ak.meaning); arm=ar[ar.meaning.isin(cov)]; per=ak.groupby('meaning').size().to_dict()
    arm2=arm.groupby('meaning',group_keys=False).apply(lambda g: g.head(per[g.name]))   # no more Aramaic words for a meaning than Akkadian has
    F['Aramaic on the meanings of Akkadian']=tmp+'Aramaic_matched.csv'; arm.to_csv(F['Aramaic on the meanings of Akkadian'],index=False); F['Aramaic, meanings and words per meaning matched']=tmp+'Aramaic_matched2.csv'; arm2.to_csv(F['Aramaic, meanings and words per meaning matched'],index=False)
    print('Akkadian: meanings',len(cov),'rows',len(ak),'| Aramaic: meanings',ar.meaning.nunique(),'rows',len(ar),'| Aramaic on Akkadian meanings: rows',len(arm),'| also capped per meaning: rows',len(arm2),flush=True)
    RUNS=[('case',a,w,F[w]) for a in ('Armenian (Eastern variety)','Persian','Azerbaijani','Avar','Hausa') for w in ('Ancient Aramaic','Aramaic on the meanings of Akkadian','Aramaic, meanings and words per meaning matched','Akkadian')]
    for kind,a,wn,fw in RUNS:
        r=FL.main(get(a),fw,[],tmp+'o',quiet=True,more=True); D=r['data']; C=D.iloc[r['candidates']]; nc=int(D.chance_value.notna().sum()); out.append(dict(kind=kind,ranked=a,witness=wn,with_counterpart=nc,z=round(r['z'],1),detected=bool(r['detected']),strict_list=len(r['borrowed']),candidates=len(C),claimed=bool(r['claimed']),void=nc<300)); print(out[-1],flush=True)
        for _,c in C.iterrows():
            sd=str(c.winning_pass).startswith('seed'); rows.append(dict(kind=kind,ranked=a,witness=wn,form=c.form,meaning=nm.get(str(c.meaning),c.meaning),counterpart=c.counterpart_seeded if sd else c.counterpart))
    o=pd.DataFrame(out); o.to_csv(_out+'_semitic3.csv',index=False); print(o[['ranked','witness','with_counterpart','z','candidates','claimed']].to_string(index=False)); print(o.groupby('witness',sort=False).agg(claimed=('claimed','sum'),candidates=('candidates','sum'),compared=('with_counterpart','sum')).to_string()); print('DONE')
