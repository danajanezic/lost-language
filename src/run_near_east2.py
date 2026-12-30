"""The ancient Near East with fuller dictionary keying. FROZEN and committed before running.
Sections 152, 153: Sumerian with Akkadian is claimed; Elamite and Hittite are not, with few words compared (595 and 797), because a dictionary
word was keyed to a meaning only when its ONE guide word equals a meaning name of the series. Here every gloss of the entry is used: the guide
word, the Sumerian dictionary's meaning line and sense lines, the Akkadian glossaries' sense glosses, each split at commas, semicolons, slashes
and "or", articles and "to" dropped. More words per meaning and more meanings covered, at the price of looser meanings. Nothing else changes:
same runs, same controls, --more, claim = detected and ten candidates or more.
CHECKS Q1 at least 2 of the 3 runs (Sumerian, Elamite, Hittite against Akkadian) claimed. Q2 none of the 12 controls claimed. GOAL both.
Not blind: sections 152 and 153 are known. The looser keying is the one change, and the controls are what say whether it costs anything.
python run_near_east2.py <ids cldf folder> <out prefix> <data/external folder> x"""
import sys,os,json,re,collections; _ids,_out,_ext=sys.argv[1:4]
import find_layer as FL
import numpy as np,pandas as pd
if __name__=='__main__':
    I=pd.read_csv(_ids+'/forms.csv',dtype=str,usecols=['Language_ID','Parameter_ID','Form']); il=pd.read_csv(_ids+'/languages.csv',dtype=str); ipar=pd.read_csv(_ids+'/parameters.csv',dtype=str); ip=ipar.set_index('ID').Concepticon_ID; nm=ipar.drop_duplicates('Concepticon_ID').set_index('Concepticon_ID').Concepticon_Gloss
    tmp=os.path.dirname(os.path.abspath(_out))+'/ne3_tmp/'; os.makedirs(tmp,exist_ok=True); out=[]; rows=[]
    g=lambda x: re.sub(r'\(.*?\)|^the |^to ','',str(x).lower()).strip(); M=collections.defaultdict(set)
    for r in ipar.dropna(subset=['Concepticon_ID']).itertuples():
        for p in re.split('[,/;]',str(r.Name).lower()):
            if g(p): M[g(p)].add(r.Concepticon_ID)
    def write(name,pairs):
        fn=tmp+name.replace(' ','_')+'.csv'; pd.DataFrame(sorted(set(pairs)),columns=['form','meaning']).to_csv(fn,index=False); return fn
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
    three=['Sumerian','Elamite','Hittite']; B={a:[x for x in three if x!=a]+['Ancient Aramaic'] for a in three}; far=['Hawaiian','Maori','Tlingit','Seri','Guaraní','Mapudungun']
    RUNS=[('A',a,'Akkadian',get('Akkadian')) for a in three]+[('A reported','Ancient Aramaic','Akkadian',get('Akkadian'))]+[('B reported',a,' + '.join(B[a]),merged(B[a])) for a in three]+[('control',x,'Akkadian',get('Akkadian')) for x in far]+[('control',x,' + '.join(B[a]),merged(B[a])) for n,a in enumerate(three) for x in far[2*n:2*n+2]]
    for kind,a,wn,fw in RUNS:
        r=FL.main(get(a),fw,[],tmp+'o',quiet=True,more=True); D=r['data']; C=D.iloc[r['candidates']]; nc=int(D.chance_value.notna().sum()); out.append(dict(kind=kind,ranked=a,witness=wn,with_counterpart=nc,z=round(r['z'],1),detected=bool(r['detected']),strict_list=len(r['borrowed']),candidates=len(C),claimed=bool(r['claimed']),void=nc<300)); print(out[-1],flush=True)
        for _,c in C.iterrows():
            sd=str(c.winning_pass).startswith('seed'); rows.append(dict(kind=kind,ranked=a,witness=wn,form=c.form,meaning=nm.get(str(c.meaning),c.meaning),counterpart=c.counterpart_seeded if sd else c.counterpart))
    o=pd.DataFrame(out); o.to_csv(_out+'_near_east2.csv',index=False); pd.DataFrame(rows).to_csv(_out+'_near_east2_candidates.csv',index=False); print(o.to_string(index=False)); a=o[(o.kind=='A')&~o.void]; c=o[(o.kind=='control')&~o.void]
    print(f"Q1 runs of A claimed {int(a.claimed.sum())} of {len(a)} valid (needed 2) | Q2 controls claimed {int(c.claimed.sum())} of {len(c)} valid (needed 0) | void {int(o.void.sum())} |",'GOAL MET' if a.claimed.sum()>=2 and c.claimed.sum()==0 else 'GOAL MISSED'); print('DONE')
