"""Greek and Latin words with English meanings, from the Perseus editions of Liddell-Scott-Jones (Greek) and Lewis & Short (Latin).
Source: github.com/PerseusDL/lexica, CTS_XML_TEI/perseus/pdllex (CC BY-SA; not redistributed here, see DATA_SOURCES.md).
Sounds are written in the notation of the scorer; aspirated stops are written as plain stops, as in southasia.indological."""
import re,glob,unicodedata,html
BETA=dict(zip('abgdezhqiklmncoprstufxywv','αβγδεζηθικλμνξοπρστυφχψωϝ'))
strip=lambda x: re.sub(r'\s+',' ',html.unescape(re.sub('<.*?>','',x))).strip(' ,.;:')
def greek(folder,sounds):
    """rows (letters without accents, sounds, gloss) for every lower-case headword; gloss = the first four translations of the entry"""
    o=[]
    for f in sorted(glob.glob(folder+'grc/lsj/*.xml')):
        for e in re.findall(r'<entryFree.*?</entryFree>',open(f,encoding='utf8').read(),flags=re.S):
            m=re.search(r'<orth[^>]*>(.*?)</orth>',e,flags=re.S)
            if not m: continue
            b=strip(m.group(1)).split(' ')[0].lower()
            if '*' in b or not b: continue
            let=''.join(BETA.get(c,'') for c in b if c.isalpha())
            if len(let)<3: continue
            rough='(' in b[:4] and b[0]!='r'; w=let[0]+('\u0314' if rough else '')+let[1:]; s=sounds(w)
            tr=[strip(x) for x in re.findall(r'<tr[^>]*>(.*?)</tr>',e,flags=re.S)][:4]; tr=[x for x in tr if x]
            if s and tr: o.append((let,''.join(s).replace('ʰ',''),'; '.join(tr)))
    return sorted(set(o))
GRAM=set('gen fin init masc fem neutr neut plur sing dat abl acc nom voc med absol adj adv subst lit trop transf prop inf part perf pres fut comp sup dim sc ib id al etc esp poet class rare collat form act pass dep impers prep conj interj propr freq meton fig abs constr pregn concr abstr orig also esp usu'.split())
gram=lambda x: all(t.lower() in GRAM or len(t)<=2 for t in re.findall(r'[A-Za-z]+',x))
def latin_sounds(w):
    w=unicodedata.normalize('NFD',w.lower()); w=''.join(c for c in w if c.isalpha() and not unicodedata.combining(c))
    for e in ('us','um','is','es','a'):
        if w.endswith(e) and len(w)-len(e)>=2 and re.search('[aeiouy]',w[:-len(e)]): w=w[:-len(e)]; break
    for a,b in (('ph','p'),('th','t'),('ch','k'),('rh','r'),('qu','kw'),('x','ks'),('c','k'),('v','w'),('ae','ai'),('oe','oi'),('g','ɡ')): w=w.replace(a,b)
    return re.sub(r'(.)\1',r'\1',w)
def latin(folder):
    """rows (key without homograph number, type of entry as marked by the dictionary, is a noun, sounds, gloss); gloss = the first four italic translations"""
    o=[]
    for f in sorted(glob.glob(folder+'lat/ls/*.xml')):
        for e in re.findall(r'<entryFree.*?</entryFree>',open(f,encoding='utf8').read(),flags=re.S):
            h=re.match(r'<entryFree[^>]*?key="([^"]*)"[^>]*?type="([^"]*)"',e) or re.match(r'<entryFree[^>]*?type="([^"]*)"[^>]*?key="([^"]*)"',e)
            if not h: continue
            k,t=(h.group(1),h.group(2)) if 'key="'+h.group(1)+'"' in e[:300] else (h.group(2),h.group(1)); k0=re.sub(r'[^a-z]','',k.lower())
            if k[:1].isupper() or len(k0)<3: continue
            it=[strip(x) for x in re.findall(r'<hi rend="ital"[^>]*>(.*?)</hi>',e,flags=re.S)]; it=[x for x in it if re.search('[a-z]{3}',x) and not gram(x)][:4]
            if it: o.append((k0,t,'<gen' in e[:2500],latin_sounds(k0),'; '.join(it)))
    return sorted(set(o))
