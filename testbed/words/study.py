"""Controlled word stimuli and an offline speech-band scorer independent of receipt pilots."""
import hashlib
import json
import wave
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
RATE = 48000
LABELS = ["2_nicolas_0","7_nicolas_0","2_theo_0","7_theo_0"]
CONDITIONS = ["pass","before","mid","hole","fence-loss","pilots-only"]

def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def wav(path):
    with wave.open(str(path)) as fp:
        if fp.getnchannels()!=1 or fp.getsampwidth()!=2:
            raise ValueError("expected mono PCM16")
        return fp.getframerate(), np.frombuffer(fp.readframes(fp.getnframes()), "<i2")/32768

def write_wav(path, samples):
    with wave.open(str(path),"wb") as fp:
        fp.setparams((1,2,RATE,0,"NONE",""))
        fp.writeframes((np.clip(samples,-1,1)*32767).astype("<i2").tobytes())

def band(x,rate,hz):
    spectrum=np.fft.rfft(x)
    spectrum[np.fft.rfftfreq(len(x),1/rate)>hz]=0
    return np.fft.irfft(spectrum,n=len(x))

def stimulus(label):
    rate,x=wav(ROOT/"datasets/fsdd"/(label+".wav"))
    active=np.flatnonzero(abs(x)>.035*np.max(abs(x)))
    if not active.size: raise ValueError("empty source")
    x=x[active[0]:active[-1]+1]
    speech=np.interp(np.linspace(0,len(x)-1,23040),np.arange(len(x)),x)
    speech=band(speech,RATE,2400)
    speech*=.65/np.max(abs(speech))
    t=np.arange(4800)/RATE
    chirp=.48*np.sin(2*np.pi*(700*t+6500*t*t))*np.hanning(len(t))
    voice=np.zeros(RATE*13//10)
    voice[16320:39360]=speech
    base=np.zeros_like(voice)
    base[5760:10560]=chirp
    for i,f in enumerate([4100,4550,5000,5450,5900]):
        n=5760 if i<4 else 3840
        start=16320+5760*i
        base[start:start+n]+=.14*np.sin(2*np.pi*f*np.arange(n)/RATE)
    return voice,base,chirp

def classify(capture,label):
    rate,y=wav(capture)
    if rate!=RATE: raise ValueError("unexpected recorder rate")
    voice,_,chirp=stimulus(label)
    down=6
    y=band(y,rate,2400)[::down]
    sync=chirp[::down]
    if len(y)<len(sync)+8000: return {"reference":"indeterminate","reason":"short capture"}
    # Bound the alignment search to complete candidate stimulus starts.
    cross=np.correlate(y,sync,"valid")
    j=int(np.argmax(cross))
    segment=y[j:j+len(sync)]
    quality=float(cross[j]/max(1e-9,np.linalg.norm(segment)*np.linalg.norm(sync)))
    if quality<.35: return {"reference":"indeterminate","sync":quality}
    speech=voice[16320:39360:down].reshape(12,320)
    rms=np.sqrt(np.mean(speech**2,axis=1))
    windows=[]
    for i,(target,energy) in enumerate(zip(speech,rms)):
        if energy<.05*rms.max():continue
        expected=j+1760+i*320
        part=y[max(0,expected-360):expected+320+360]
        if len(part)<320: windows.append([i,"unknown",0.,0.]);continue
        dots=np.correlate(part,target,"valid")
        power=np.convolve(part**2,np.ones(320),"valid")
        ratios=dots/np.maximum(1e-9,np.sqrt(power)*np.linalg.norm(target))
        # Near-silent codec residue can be highly correlated. Also require energy.
        amplitude=np.sqrt(power/320)/energy
        match=float(np.max(np.where(amplitude>=.12,ratios,-1.)))
        level=float(amplitude.max())
        state="present" if match>=.45 else ("absent" if level<.12 else "unknown")
        windows.append([i,state,round(match,4),round(level,4)])
    states=[x[1] for x in windows]
    endpoints=any(x[0]<3 for x in windows) and any(x[0]>=9 for x in windows)
    reference="incomplete" if "absent" in states else ("complete" if endpoints and all(s=="present" for s in states) else "indeterminate")
    return {"reference":reference,"sync":quality,"sync_index_8khz":j,"windows":windows}

