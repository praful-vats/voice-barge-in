"""Reference playout schedule at 20 ms; simulation time is scored offline."""
import json
import random
from dataclasses import dataclass
from itertools import groupby
from pathlib import Path
from .controllers import Detector
from .horizons import Coverage

ROOT = Path(__file__).resolve().parents[2]
PROFILES = json.loads((ROOT/'experiments/configs/profiles.json').read_text())
WORDS = "I can hold the booking until tomorrow morning".split()
STEP, FRAMES = 20, 64
ENDS = [(i+1)*160 for i in range(len(WORDS))]
METHODS = ('A','B','C','D','E','F','F-blind','oracle')


@dataclass
class World:
    seed: int
    profile: str
    genuine: bool
    onset: int
    offset: int
    start: int
    rtt: int
    uplink: list
    downlink: list
    acks: list
    cues: list
    control: list
    epoch_end: int


def world(seed, profile, dual=False):
    up, down, jitter, loss, buf = PROFILES[profile]
    user, net, audio = [random.Random(seed*101+k) for k in (1,2,3)]
    genuine = True if dual else user.random() < .55
    onset = (32 if dual else user.randrange(14,34))*STEP
    offset = onset + STEP*(user.randrange(12,28) if genuine else user.randrange(3,9))
    uplink, downlink, acks, cues, control = [],[],[],[],[]
    burst = False
    prev = False
    for i in range(FRAMES+40):
        t = i*STEP
        burst = net.random() < (.76 if burst else .09)
        extra = jitter*(3 if burst else 1)
        offline = profile in ('partition','reconnect') and 440 <= t < 720
        def sample(base):
            return base + net.randint(0, extra)
        uplink.append(None if offline or net.random()<loss else t+sample(up))
        downlink.append(None if offline or net.random()<loss else t+sample(down))
        acks.append(None if offline or net.random()<loss else sample(up))
        control.append(sample(down))
        active = onset <= t < offset
        prob = (.78 if genuine else .5) if active else .012
        if dual and 200 <= t < 260:
            prob = .45
        cue = prev if audio.random()<.2 else audio.random()<prob
        cues.append(bool(cue))
        prev = cue
    # Playout origin anchored to first delivered source packet, independent of policy.
    first = next((i for i in range(FRAMES) if downlink[i] is not None), None)
    origin = down + buf if first is None else downlink[first] - first*STEP + buf
    ping = up + down + net.randint(0,2*jitter)
    return World(seed,profile,genuine,onset,offset,origin,ping,uplink,downlink,acks,cues,control,720 if profile=='reconnect' else 100000)


def ranges(indices):
    return [(g[0]*STEP,(g[-1]+1)*STEP) for _,group in groupby(enumerate(indices),lambda x:x[1]-x[0])
            if (g:=[i for _,i in group])]


def simulate(w, method, trace=False):
    events = []
    def emit(t, kind, **fields):
        if trace:
            events.append(dict(ms=t, kind=kind, **fields))
    det = Detector(method if method!='oracle' else 'A')
    local = method == 'E'
    arrivals = [(i*STEP if local else a,i) for i,a in enumerate(w.uplink[:FRAMES]) if local or a is not None]
    decision = None
    started = False
    if method == 'oracle' and w.genuine:
        decision = w.onset
    for t,i in sorted(arrivals):
        if method == 'oracle' or t >= w.epoch_end or decision is not None:
            break
        if not started and not w.cues[i]:
            continue
        started = True
        stop,p = det.step(w.cues[i], w.rtt, (FRAMES*STEP-t)//STEP)
        emit(t,'observation',source_frame=i,cue=int(w.cues[i]),posterior=round(p,6),rtt_ms=w.rtt,action='stop' if stop else 'wait')
        if stop:
            decision=t
    if decision is not None:
        issue = decision
        apply = issue if local or method=='oracle' else issue + w.control[min(issue//STEP,len(w.control)-1)]
        if not local and method!='oracle' and w.profile in ('partition','reconnect') and 440<=apply<720:
            apply=720+w.control[36]
        emit(issue,'cancel_issued',method=method)
        emit(apply,'cancel_applied')
    else:
        apply=10**6
    cutoff = min(apply+12, w.epoch_end+12)
    heard = Coverage(1,FRAMES*STEP)
    ack = Coverage(1,FRAMES*STEP)
    full = []
    overlap = 0
    last_output = None
    receipts = []
    for i in range(FRAMES):
        src = i*STEP
        play = w.start + src
        arrival = w.downlink[i]
        emit(src,'send',frame=i)
        if arrival is not None:
            emit(arrival,'receive',frame=i)
        if arrival is not None and arrival<=play and play<cutoff and play<w.epoch_end:
            length = min(STEP,cutoff-play)
            heard.accept(1,[(src,src+length)])
            emit(play,'render',frame=i,length_ms=length)
            last_output=play+length
            overlap += max(0,min(play+length,w.offset)-max(play,w.onset))
            if length==STEP:
                full.append(i)
        if i%4==3 or i==FRAMES-1:
            time = play+STEP
            lag = w.acks[min(time//STEP,len(w.acks)-1)]
            if lag is not None and time<w.epoch_end:
                receipts.append((time+lag, tuple(heard.ranges)))
    snap = min(w.start+FRAMES*STEP,apply,w.epoch_end)+80
    for t,coverage in sorted(receipts):
        emit(t,'ack',ranges_ms=coverage)
        if t<=snap:
            ack.accept(1,coverage)
    reconciled=ack.words(ENDS)
    reference=heard.words(ENDS)
    scalar=max((b for a,b in ack.ranges),default=0)//160
    est=max(0,min(FRAMES*STEP,min(apply,w.epoch_end)-w.rtt//2))//160
    cut=max(0,min(FRAMES*STEP,min(apply,w.epoch_end))-160)//160
    emit(snap,'snapshot',confirmed_words=reconciled,rendered_words=reference,words=WORDS)
    valid_stop=decision is not None and w.onset<=decision<w.offset and apply<w.start+FRAMES*STEP
    row=dict(seed=w.seed,profile=w.profile,method=method,h1=int(w.genuine),overlap_ms=overlap,
             false_stop=int(not w.genuine and apply<min(w.start+FRAMES*STEP,w.epoch_end)),
             miss=int(w.genuine and not valid_stop),decision=decision,apply=None if decision is None else apply,
             reference=reference,confirmed=reconciled,scalar=scalar,generated=len(WORDS),estimated=est,
             fixed=cut,ack_prefix_ms=ack.prefix,render_prefix_ms=heard.prefix,
             device_tail_ms=None if decision is None else max(0,(last_output or apply)-apply))
    if trace:
        emit(w.onset,'user_onset',label='interruption' if w.genuine else 'backchannel')
        emit(w.offset,'user_offset')
        for seq,e in enumerate(sorted(events,key=lambda e:e['ms'])):
            e['id']=seq
        events.sort(key=lambda e:e['id'])
    return row, events
