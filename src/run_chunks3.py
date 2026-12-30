"""Recurring pieces behind a sound gate: is it now quiet where nothing is shared? FROZEN and committed before running.
Section 120: one control (Otomi with Mandarin) listed 55 words, pronoun sets and verb endings that line up without any borrowing. Third repair,
option "gate.02" of dev_chunks2.py: in the both-together list the pieces count only for words whose sound chance value is .02 or less, so they
strengthen a faint resemblance and cannot create a candidate from none. Developed on pairs already seen, Otomi with Mandarin among them
(55 to 7 words; Japanese with Mandarin 61 of 222 true pairs against 41 by sound alone; Japanese with Vietnamese 14 Chinese words against 5):
those are not test figures, and no fresh pair with a Chinese layer and a syllable-marking witness is left to test the gain on.
What can be tested is safety. TEN FRESH CONTROLS, languages with much word-building of their own, none with a Chinese layer:
Hup, Wichi, Qeqchi, Gurindji, Saramaccan with Mandarin; Ket, Mapudungun, Zinacantan Tzotzil, Iraqw, Takia with Vietnamese.
dev_chunks2.py is run unchanged with "min 2 stem excl gate.02".
CHECK over the ten controls, both together lists at most 10 words more than sound alone in all, and no single control more than 5 more.
python run_chunks3.py <ids cldf folder> <out prefix> x x"""
import sys,os,subprocess,re
if __name__=='__main__':
    ids,out=sys.argv[1],sys.argv[2]; here=os.path.dirname(os.path.abspath(__file__)); rows=[]
    for a,b in [(x,'MandarinChinese') for x in ['Hup','Wichi','Qeqchi','Gurindji','Saramaccan']]+[(x,'Vietnamese') for x in ['Ket','Mapudungun','ZinacantanTzotzil','Iraqw','Takia']]:
        r=subprocess.run([sys.executable,here+'/dev_chunks2.py',ids,out,'x','x',a,b,'min','2','stem','excl','gate.02'],capture_output=True,text=True); t=r.stdout
        g=lambda name: int(re.search(name+r" \| candidates (\d+)",t).group(1)); rows.append((a,b,g('sound alone'),g('recurring pieces alone'),g('both together'))); print(rows[-1],flush=True)
    import pandas as pd
    o=pd.DataFrame(rows,columns=['ranked','witness','sound','pieces','both']); o.to_csv(out+'_chunks3.csv',index=False); d=(o.both-o.sound); print(o.to_string(index=False))
    print(f"controls: both {int(o.both.sum())}, sound {int(o.sound.sum())}, difference {int(d.sum())} (at most 10), largest single {int(d.max())} (at most 5) |",'GOAL MET' if d.sum()<=10 and d.max()<=5 else 'GOAL MISSED'); print('DONE')
