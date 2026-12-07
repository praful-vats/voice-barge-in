"""Paired local CPU cost of recording a synthetic trace. Capture once, summarize from raw."""
import csv
import json
import platform
import random
import statistics
import sys
import time
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2];sys.path.insert(0,str(ROOT/"src"))
from voice_control.experiments import digest
from voice_control.simulator import simulate,world,PROFILES
def collect(path):
    cases=[(seed,list(PROFILES)[seed%len(PROFILES)],m) for seed in range(600,700) for m in ["A","F"]]
    random.Random(411).shuffle(cases)
    with path.open("x",newline="") as f:
        writer=csv.writer(f);writer.writerow(["seed","profile","method","trace","cpu_ns","elapsed_ns","events","python","host"])
        for seed,profile,m in cases:
            w=world(seed,profile);prior=None
            for trace in ((False,True) if seed%2 else (True,False)):
                start=time.perf_counter_ns();cpu=time.process_time_ns()
                row,events=simulate(w,m,trace);use=time.process_time_ns()-cpu;elapsed=time.perf_counter_ns()-start
                writer.writerow([seed,profile,m,int(trace),use,elapsed,len(events),platform.python_version(),platform.processor()])
                if prior is not None and prior!=row:raise ValueError("Instrumented behavior changed")
                prior=row
def summarize(path):
    with path.open() as f: rows=list(csv.DictReader(f))
    if len(rows)!=400:raise ValueError("Incomplete paired timing observations")
    pairs={}
    for r in rows:
        modes=pairs.setdefault((r["seed"],r["method"]),{})
        if r["trace"] in modes:raise ValueError("Duplicate timing")
        modes[r["trace"]]=r
    if any(set(x)!={"0","1"} for x in pairs.values()):raise ValueError("Unpaired timing")
    delta=[(int(r["1"]["elapsed_ns"])-int(r["0"]["elapsed_ns"]))/1000 for r in pairs.values()]
    acks=[]
    for p in sorted((ROOT/"testbed/traces").glob("validation-*.json")):
        d=json.loads(p.read_text());packets=[{k:e[k] for k in ["marker","boundary","frame"]} for e in d["events"] if e["kind"]=="ack_received"]
        acks.append(sum(len(json.dumps(e,separators=(",",":")).encode()) for e in packets))
    text=f"On one host, {len(pairs)} paired session replays gave a median extra wall time of {statistics.median(delta):.1f} microseconds for trace collection. The browser receipt payloads reconstructed from the wire fields totaled a median of {statistics.median(acks):.0f} bytes per measured validation call. These values exclude network headers and retransmissions."
    (ROOT/"paper/generated/costs.tex").write_text(text+"\n")
if __name__=="__main__":
    mode,path=sys.argv[1],Path(sys.argv[2])
    if mode=="collect":collect(path)
    elif mode=="summarize":summarize(path)
    else:raise SystemExit("choose collect or summarize")

