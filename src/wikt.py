import json,time,urllib.request,urllib.parse,urllib.error
UA={'User-Agent':'LostLanguageLoanwordStudy/0.1 (personal linguistics research; low volume)'}
def api(**p):
    p.update(format='json',formatversion=2,maxlag=5); r=urllib.request.Request('https://en.wiktionary.org/w/api.php?'+urllib.parse.urlencode(p),headers=UA)
    for t in range(6):
        try: d=json.loads(urllib.request.urlopen(r,timeout=30).read()); time.sleep(4); return d
        except urllib.error.HTTPError as e:
            if e.code not in (429,503): raise
            w=e.headers.get('Retry-After'); w=int(w) if w and w.isdigit() else 30*(t+1); time.sleep(min(w,180)+2)
    raise SystemExit('still limited, stopping')
def cat(name):
    o=[];q={}
    while True:
        d=api(action='query',list='categorymembers',cmtitle='Category:'+name,cmlimit=500,cmnamespace=0,**q); o+=[x['title'] for x in d['query']['categorymembers']]
        if 'continue' in d: q=d['continue']
        else: return sorted(set(o))
