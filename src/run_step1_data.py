import wordlists as WL
def hungarian_sets():
    """same grouping of origin labels as run_step1.py"""
    H=WL.hungarian(); g=lambda *k: [x for q in k for x in H.get(q,[])]
    return {'native':g('Proto-Finno-Ugric','Proto-Uralic','Proto-Ugric','internal','derived word'),'Old Turkic':g('Turkic','Chuvash','Cuman'),'Slavic':g('Slavic'),'German':g('German'),'Latin':g('Latin')}
