"""Deterministic formant fixtures. Every sample is generated here."""
import array, json, math, random, wave
from pathlib import Path
RATE=24000
ROOT=Path(__file__).resolve().parent/'client'
F={'w':(300,750,2250),'i':(290,2300,2950),'u':(300,850,2250),'n':(240,1250,2200),'a':(700,1400,2450),'m':(230,1000,2200),'e':(420,2000,2750),'j':(300,2000,2800)}
def voice(name,slots,duration):
    rng=random.Random(19)
    pcm=[0.] * round(duration*RATE)
    for start,length,phones,tag in slots:
        for i in range(round(length*RATE)):
            t=i/RATE;phase=t/length*len(phones);idx=min(len(phones)-1,int(phase))
            phon=phones[idx];f0=126+9*math.sin(math.pi*t/length)
            # Integrate glottal phase approximately over this single syllable.
            base=2*math.pi*(126*t+9*length/math.pi*(1-math.cos(math.pi*t/length)))
            if phon=='s':sample=rng.uniform(-.13,.13)
            else:
                cur=F[phon];nxt=F.get(phones[min(idx+1,len(phones)-1)],cur);mix=phase-idx
                forms=[a+(b-a)*mix for a,b in zip(cur,nxt)]
                sample=0
                for h in range(1,25):
                    hz=h*f0
                    weight=sum(math.exp(-.5*((hz-form)/bw)**2)*amp for form,bw,amp in zip(forms,(75,125,175),(.18,.13,.07)))
                    sample+=weight*math.sin(h*base)
            env=min(1,t/.012,(length-t)/.012)
            pcm[round(start*RATE)+i]=env*(.52*sample+.14*math.sin(2*math.pi*tag*t))
    with wave.open(str(ROOT/(name+'.wav')),'wb') as out:
        out.setparams((1,2,RATE,0,'NONE','not compressed'))
        out.writeframes(array.array('h',[round(max(-1,min(1,v))*32767) for v in pcm]).tobytes())
if __name__=='__main__':
    voice('agent',[(i*.45,.44,phones,tag) for i,(phones,tag) in enumerate(zip(['wi','si','ju','nau'],[720,1040,1440,1880]))],1.8)
    voice('user',[(.41,.055,'m',520),(1.01,.5,'we',520)],1.8)
