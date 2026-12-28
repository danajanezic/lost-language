"""Russian again, with the softening of consonants before e and i left out (it is automatic there, so it only repeats the vowel)."""
import sys,runpy,wordlists as WL
_r=WL.russian
def plain(w):
    o=_r(w); return [c[:-1] if c.endswith('ʲ') and i+1<len(o) and o[i+1] in 'ei' else c for i,c in enumerate(o)]
WL.russian=plain; sys.argv=['run_step1.py','russian','0','8','step1_russian_plain.csv']; runpy.run_path(__file__.replace('run_russian_plain','run_step1'),run_name='__main__')
