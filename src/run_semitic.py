"""Semitic words far from home: a distant relative of the source as witness, on seven pairs never run. FROZEN and committed before running.
"The source or a close relative on the list" is the condition under which old layers were found (sections 132, 138). How far may the relative
be? Here the witness is an ancient Semitic list and the source of the layer is another Semitic language, mostly centuries or millennia later.
CASES (ranked, witness; the layer by the handbooks and its actual source)
  Ancient Greek, Akkadian and Ancient Greek, Ancient Aramaic: the Semitic trade words of Greek (source: Phoenician and its neighbours).
  Armenian, Ancient Aramaic: the Syriac words of Armenian (source: a later Aramaic).
  Persian, Azerbaijani, Avar, Hausa, each with Ancient Aramaic: their Arabic words (source: Arabic, a different branch of Semitic).
  Declared: Hausa and Aramaic are both Afro-Asiatic, at a distance far beyond any tested in section 138.
CONTROLS Hawaiian, Maori, Tlingit, Seri, Guarani, Mapudungun, Central Thai, Nenets against Ancient Aramaic.
Lists: the series' (the sign for ayin in Aramaic read as a glottal stop); Akkadian as in run_near_east2.py. No known source. Every run with
--more. Claim = detected and ten candidates or more. A run with fewer than 300 ranked words that have a counterpart is void.
CHECKS Q1 at least 4 of the 7 cases claimed. Q2 no control claimed. GOAL both.
python run_semitic.py <ids cldf folder> <out prefix> <data/external folder> x"""
import sys,os,json,re,collections; _ids,_out,_ext=sys.argv[1:4]
import find_layer as FL
import numpy as np,pandas as pd
if __name__=='__main__':
    I=pd.read_csv(_ids+'/forms.csv',dtype=str,usecols=['Language_ID','Parameter_ID','Form']); il=pd.read_csv(_ids+'/languages.csv',dtype=str); ipar=pd.read_csv(_ids+'/parameters.csv',dtype=str); ip=ipar.set_index('ID').Concepticon_ID; nm=ipar.drop_duplicates('Concepticon_ID').set_index('Concepticon_ID').Concepticon_Gloss
    tmp=os.path.dirname(os.path.abspath(_out))+'/sem_tmp/'; os.makedirs(tmp,exist_ok=True); out=[]; rows=[]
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
    AG='Ancient Greek'; AR='Ancient Aramaic'; far=['Hawaiian','Maori','Tlingit','Seri','Guaraní','Mapudungun','Central Thai','Nenets']
    RUNS=[('case',AG,'Akkadian',get('Akkadian'))]+[('case',a,AR,get(AR)) for a in (AG,'Armenian (Eastern variety)','Persian','Azerbaijani','Avar','Hausa')]+[('control',x,AR,get(AR)) for x in far]
    for kind,a,wn,fw in RUNS:
        r=FL.main(get(a),fw,[],tmp+'o',quiet=True,more=True); D=r['data']; C=D.iloc[r['candidates']]; nc=int(D.chance_value.notna().sum()); out.append(dict(kind=kind,ranked=a,witness=wn,with_counterpart=nc,z=round(r['z'],1),detected=bool(r['detected']),strict_list=len(r['borrowed']),candidates=len(C),claimed=bool(r['claimed']),void=nc<300)); print(out[-1],flush=True)
        for _,c in C.iterrows():
            sd=str(c.winning_pass).startswith('seed'); rows.append(dict(kind=kind,ranked=a,witness=wn,form=c.form,meaning=nm.get(str(c.meaning),c.meaning),counterpart=c.counterpart_seeded if sd else c.counterpart))
    o=pd.DataFrame(out); o.to_csv(_out+'_semitic.csv',index=False); pd.DataFrame(rows).to_csv(_out+'_semitic_candidates.csv',index=False); print(o.to_string(index=False)); a=o[(o.kind=='case')&~o.void]; c=o[(o.kind=='control')&~o.void]
    print(f"Q1 cases claimed {int(a.claimed.sum())} of {len(a)} valid (needed 4) | Q2 controls claimed {int(c.claimed.sum())} of {len(c)} valid (needed 0) | void {int(o.void.sum())} |",'GOAL MET' if a.claimed.sum()>=4 and c.claimed.sum()==0 else 'GOAL MISSED'); print('DONE')
