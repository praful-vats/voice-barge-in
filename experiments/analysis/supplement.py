"""Evidence and LaTeX for the scoped paper. All counts derive from saved observations."""
import csv
import gzip
import json
import statistics
import sys
from collections import Counter
from pathlib import Path
from delay_ablation import run as ablation
from transport import review
ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/"src"))
from voice_control.experiments import digest,read,verify,write_json
from voice_control.simulator import world

def tab(header,rows):
    return "\n".join([r"\begin{center}\begin{tabular}{l"+"r"*(len(header)-1)+r"}\toprule"," & ".join(header)+r"\\\midrule",*[" & ".join(map(str,r))+r"\\" for r in rows],r"\bottomrule\end{tabular}\end{center}"])

def build(manifest,word):
    cfg=read(manifest);out=verify(manifest);summary=read(ROOT/"experiments/analysis"/cfg["run"]/"summary.json")
    original=read(ROOT/"experiments/manifests"/("freeze-"+cfg["freeze"]+".json"))
    for name in ["src/voice_control/simulator.py","experiments/configs/profiles.json"]:
        if digest(ROOT/name)!=original["hashes"][name]:raise ValueError("Frozen onset generator differs: "+name)
    by_method=Counter();n=0
    with gzip.open(out/"sessions.csv.gz","rt") as f:
        recent=None
        for row in csv.DictReader(f):
            if row["h1"]!="1" or row["method"] not in ("A","F","F-blind"):continue
            key=(int(row["seed"]),row["profile"])
            if recent!=key:
                w=world(*key);recent=key;n+=1
                if not w.genuine:raise ValueError("onset join label mismatch")
            if row["decision"] and int(row["decision"])<w.onset:by_method[row["method"]]+=1
    abl=ablation(manifest)
    d=ROOT/"paper/generated";d.mkdir(exist_ok=True)
    scope=ROOT/"experiments/analysis"/cfg["run"]
    abl.pop("unavailable",None);abl["pre_onset_H1"]=dict(by_method);abl["pre_onset_denominator"]=n
    write_json(scope/"secondary.json",abl)
    text=[f"F and F-blind chose different decision times or stop statuses in {abl['different_decision_times_or_stop_status']} of {abl['worlds']} paired worlds. F minus F-blind was {abl['p95_overlap_delta_ms']} ms for marginal p95 overlap and {100*abl['false_stop_risk_delta']:.3f} percentage points for false stops. Equal sample quantiles do not establish equivalence.",
    f"An exploratory join against the frozen onset generator found {by_method['A']} pre-onset decisions for A, {by_method['F']} for F and {by_method['F-blind']} for F-blind among {n} genuine interruptions. An anticipatory stop can reduce subsequent overlap while missing the intended interruption.",
    r"\subsection{Retained conversational context}",
    "Each entry sums whole-word errors over the same fixed-rule sessions. The simulator supplies exact source alignment. Withheld words quantify the progress cost of a conservative prefix.",
    tab(["Projection","Unsupported","Withheld"],[(k,v["stale_words"],v["withheld_words"]) for k,v in summary["context"].items()])]
    (d/"secondary.tex").write_text("\n\n".join(text)+"\n")
    traces=sorted((ROOT/"testbed/traces").glob("validation-*.json"));tr=[review(p) for p in traces]
    groups=sorted({(r["up_requested"],r["down_requested"]) for r in tr});rows=[]
    for u,v in groups:
        obs=[r["cancel_transport_ms"] for r in tr if (r["up_requested"],r["down_requested"])==(u,v)]
        rows.append([f"{u}/{v}",len(obs),f"{min(obs):.1f}",f"{statistics.median(obs):.1f}",f"{max(obs):.1f}"])
    t=[f"The independent post-gate recording and the receipt channel agreed on the marker set in {sum(r['offline_markers']==r['acked_markers'] for r in tr)} of {len(tr)} calls. The following are measured cancellation transit times in milliseconds; the first column gives requested uplink/downlink hold.",
     tab(["Hold (ms)","Calls","Min","Median","Max"],rows)]
    (d/"transport.tex").write_text("\n\n".join(t)+"\n")
    s=read(word/"summary.json")
    with (word/"scores.csv").open() as f: rr=list(csv.DictReader(f))
    cond=[]
    for c in sorted({r["condition"] for r in rr}):
        group=[r for r in rr if r["condition"]==c]
        cond.append([c,*[sum(r["reference"]==k for r in group) for k in ["complete","incomplete","indeterminate"]],*[sum(r["reference"]=="incomplete" and r[k]=="1" for r in group) for k in ["early","guarded"]]])
    t=[f"On {s['planned']} planned digit trials the independent scorer classified {s['complete']} complete, {s['incomplete']} incomplete and {s['indeterminate']} indeterminate. {s['unrecorded']} recordings were missing. The early and guarded rules respectively committed {s['early']['unsupported']} and {s['guarded']['unsupported']} independently incomplete words. They withheld {s['early']['withheld']} and {s['guarded']['withheld']} independently complete words. Indeterminate observations remain in the table and are excluded from the error denominators.",
    tab(["Condition","Complete","Incomplete","Uncertain","Early errors","Guarded errors"],cond),
    r"The last two columns count unsupported commitments. The pilots-only control removes speech while preserving receipt tones. A pilot surviving this manipulation cannot certify the associated speech. The gate near the word ending (fence-loss) may leave a detectable fence because gate timing follows the received chirp."]
    (d/"words.tex").write_text("\n\n".join(t)+"\n")
    with (ROOT/"experiments/analysis/tool-factorial.csv").open() as stream:tools=list(csv.DictReader(stream))
    rows=[]
    for policy in ["eager","cancel_only","barrier","causal"]:
        group=[r for r in tools if r["policy"]==policy]
        rows.append([policy.replace("_"," "),len(group),*[sum(int(r[k]) for r in group) for k in ["unauthorized","duplicate","completed_eligible","eligible_case","unknown"]]])
    (d/"effects.tex").write_text(tab(["Policy","Cases","No consent","Duplicate","Done","Eligible","Unknown"],rows)+"\n")
    inputs=[manifest,out/"sessions.csv.gz",scope/"secondary.json",word/"plan.json",word/"scores.csv",word/"reference.json",word/"summary.json",ROOT/"experiments/analysis/tool-factorial.csv"]
    for p in traces:inputs.extend([p,p.with_suffix(".wav")])
    record={p.relative_to(ROOT).as_posix():digest(p) for p in inputs}
    write_json(d/"evidence.json",{"simulation":cfg["run"],"word_study":word.name,"sources":record})
if __name__=="__main__":build(Path(sys.argv[1]).resolve(),Path(sys.argv[2]).resolve())

