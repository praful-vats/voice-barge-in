import argparse
import csv
import json
import random
import subprocess
import uuid
from pathlib import Path
from study import ROOT,HERE,LABELS,CONDITIONS,classify,digest,stimulus,write_wav

def save(path,obj):
    path.write_text(json.dumps(obj,sort_keys=True,indent=2)+"\n",encoding="utf-8")

def sources():
    paths=[*HERE.glob("*.py"),*HERE.glob("*.js"),*HERE.glob("*.cjs"),HERE/"PROTOCOL.md",HERE.parent/"client/probe.js",*(ROOT/"datasets/fsdd").glob("*.wav")]
    return {p.relative_to(ROOT).as_posix():digest(p) for p in sorted(paths)}

def score(directory):
    plan=json.loads((directory/"plan.json").read_text())
    for rel,h in plan["inputs"].items():
        if digest(ROOT/rel)!=h:raise ValueError("Study input changed: "+rel)
    rows=[];evidence={}
    for trial in plan["trials"]:
        base=directory/trial["id"]
        if digest(base.with_name(base.name+"-in.wav"))!=trial["stimulus_sha256"]:raise ValueError("Stimulus changed")
        raw=base.with_suffix(".json"); capture=base.with_name(base.name+"-out.wav")
        row={**trial,"reference":"unrecorded","early":None,"guarded":None}
        if raw.is_file() and capture.is_file():
            verdict=classify(capture,trial["label"])
            data=json.loads(raw.read_text())
            row.update(reference=verdict["reference"],early=int(data["early"]),guarded=int(data["guarded"]))
            evidence[trial["id"]]={"recording_sha256":digest(capture),"journal_sha256":digest(raw),**verdict}
        rows.append(row)
    with (directory/"scores.csv").open("w",newline="") as f:
        writer=csv.DictWriter(f,fieldnames=rows[0]);writer.writeheader();writer.writerows(rows)
    save(directory/"reference.json",evidence)
    summary={"study":directory.name,"plan_sha256":digest(directory/"plan.json"),"scores_sha256":digest(directory/"scores.csv"),"planned":len(rows)}
    for state in ["complete","incomplete","indeterminate","unrecorded"]:
        summary[state]=sum(r["reference"]==state for r in rows)
    for rule in ["early","guarded"]:
        summary[rule]={"unsupported":sum(r["reference"]=="incomplete" and r[rule]==1 for r in rows),"withheld":sum(r["reference"]=="complete" and r[rule]==0 for r in rows)}
    save(directory/"summary.json",summary)
    print(json.dumps(summary),flush=True)
    return summary

if __name__=="__main__":
    ap=argparse.ArgumentParser();ap.add_argument("stage",choices=["pilot","evaluation","score"]);ap.add_argument("directory",nargs="?",type=Path)
    a=ap.parse_args()
    if a.stage=="score":score(a.directory)
    else:
        out=ROOT/"experiments/word-trials"/(a.stage+"-"+uuid.uuid4().hex[:12]);out.mkdir(parents=True)
        trials=[(label,c) for label in (["1_jackson_5"] if a.stage=="pilot" else LABELS) for c in CONDITIONS]
        random.Random(20261205).shuffle(trials)
        plan={"protocol":"WORD-GRAPH-1","stage":a.stage,"inputs":sources(),"trials":[]}
        for i,(label,c) in enumerate(trials):
            voice,base,_=stimulus(label);name=f"trial-{i:02}";p=out/(name+"-in.wav")
            write_wav(p,base if c=="pilots-only" else base+voice)
            plan["trials"].append(dict(id=name,label=label,condition=c,stimulus_sha256=digest(p)))
        save(out/"plan.json",plan);print(out,flush=True)
        status=subprocess.run(["node",str(HERE/"capture.cjs"),str(out)]).returncode
        score(out);raise SystemExit(status)

