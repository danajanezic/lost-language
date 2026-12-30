"""The ancient Near East with the present tool: Akkadian words in Sumerian, Elamite and Hittite. FROZEN and committed before running.
The project's early sections tried this with a method since replaced (Akkadian as a hidden donor: 2 of 4 languages). The tool, the claim rule
and --more have not been run on it. Two questions.
A  SOURCE ON THE LIST. Sumerian, Elamite and Hittite, each against an Akkadian list. Handbooks: many Akkadian words in all three, and many
   Sumerian words in Akkadian (the tool does not tell direction, section 146). Reported, not counted: Ancient Aramaic against Akkadian (related).
B  SOURCE WITHHELD, reported and not counted: each of the three against the two others and Ancient Aramaic in one list (section 141's recipe).
CONTROLS Hawaiian, Maori, Tlingit, Seri, Guarani, Mapudungun against the Akkadian list (6), and two of them against each list of B (6).
Lists: Elamite, Hittite, Ancient Aramaic (the sign for ayin read as a glottal stop) and the controls from the series; Sumerian from ePSD2
(single words attested 5 times or more) and Akkadian from the three Oracc glossaries in data/external/oracc (single words), both keyed to the
series' meanings where the dictionary's guide word equals a meaning's name (the rule of run_ancient.py). No known source.
Every run with --more (recommended for old layers, section 147). Claim = detected and ten candidates or more.
CHECKS Q1 at least 2 of the 3 runs of A claimed. Q2 none of the 12 controls claimed. GOAL both.
A run with fewer than 300 ranked words that have a counterpart is void.
REPEAT with one slip corrected (section 153): the pattern that strips bracketed remarks from guide words and meaning names had a doubled
backslash and stripped nothing, so fewer words were keyed to meanings than intended. Rules and goals unchanged; both runs are reported.
python run_near_east.py <ids cldf folder> <out prefix> <data/external folder> x"""
import sys,os,json,re,collections; _ids,_out,_ext=sys.argv[1:4]
import find_layer as FL
import numpy as np,pandas as pd
if __name__=='__main__':
    I=pd.read_csv(_ids+'/forms.csv',dtype=str,usecols=['Language_ID','Parameter_ID','Form']); il=pd.read_csv(_ids+'/languages.csv',dtype=str); ipar=pd.read_csv(_ids+'/parameters.csv',dtype=str); ip=ipar.set_index('ID').Concepticon_ID; nm=ipar.drop_duplicates('Concepticon_ID').set_index('Concepticon_ID').Concepticon_Gloss
    tmp=os.path.dirname(os.path.abspath(_out))+'/ne_tmp/'; os.makedirs(tmp,exist_ok=True); out=[]; rows=[]
    g=lambda x: re.sub(r'\(.*?\)|^the |^to ','',str(x).lower()).strip(); M=collections.defaultdict(set)
    for r in ipar.dropna(subset=['Concepticon_ID']).itertuples():
        for p in re.split('[,/;]',str(r.Name).lower()):
            if g(p): M[g(p)].add(r.Concepticon_ID)
    def write(name,pairs):
        fn=tmp+name.replace(' ','_')+'.csv'; pd.DataFrame(sorted(set(pairs)),columns=['form','meaning']).to_csv(fn,index=False); return fn
    def lst(name):
        d=I[I.Language_ID==il[il.Name==name].ID.iloc[0]]; f=d.Form.str.replace('ʁ','ʔ') if name=='Ancient Aramaic' else d.Form; x=pd.DataFrame(dict(form=f,meaning=d.Parameter_ID.map(ip))).dropna(); return write(name,list(zip(x.form,x.meaning)))
    S=[(x['cf'],c) for x in json.load(open(_ext+'/epsd2_src.json')) if ' ' not in x['cf'] and int(x['freq'] or 0)>=5 for c in M.get(g(x['gw']),())]
    A=[(e['cf'],c) for fn in ('gloss-akk.json','gloss-akk-x-stdbab.json','gloss-akk-x-neoass.json') for e in json.load(open(_ext+'/oracc/'+fn)).get('entries',[]) if e.get('cf') and ' ' not in e['cf'] for c in M.get(g(e.get('gw','')),())]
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
    o=pd.DataFrame(out); o.to_csv(_out+'_near_east.csv',index=False); pd.DataFrame(rows).to_csv(_out+'_near_east_candidates.csv',index=False); print(o.to_string(index=False)); a=o[(o.kind=='A')&~o.void]; c=o[(o.kind=='control')&~o.void]
    print(f"Q1 runs of A claimed {int(a.claimed.sum())} of {len(a)} valid (needed 2) | Q2 controls claimed {int(c.claimed.sum())} of {len(c)} valid (needed 0) | void {int(o.void.sum())} |",'GOAL MET' if a.claimed.sum()>=2 and c.claimed.sum()==0 else 'GOAL MISSED'); print('DONE')
