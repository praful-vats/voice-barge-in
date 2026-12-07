"""Freeze supplementary analysis inputs and execute a prospectively registered seed block."""
import json
import sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1];sys.path.insert(0,str(ROOT/"src"))
from voice_control.experiments import freeze,benchmark,verify,digest,read,write_json
from voice_control.analysis import analyze
cfg=ROOT/"experiments/configs/replication.json"
if __name__=="__main__":
    import argparse
    ap=argparse.ArgumentParser();ap.add_argument("mode",choices=["execute","analyze"]);ap.add_argument("manifest",nargs="?",type=Path)
    args=ap.parse_args()
    if args.mode=="execute":
        import uuid
        dest=ROOT/"experiments/manifests"/("replication-plan-"+uuid.uuid4().hex[:12]+".json")
        seal=freeze(cfg)
        sources=[ROOT/"research/REPLICATION_PROTOCOL.md",ROOT/"src/voice_control/analysis.py",Path(__file__),cfg]
        write_json(dest,{"freeze":read(seal)["key"],"inputs":{p.relative_to(ROOT).as_posix():digest(p) for p in sources}})
        print("Sealed",dest,flush=True)
        manifest=benchmark(cfg,seal);print("Run",manifest,flush=True)
        if any(digest(ROOT/k)!=v for k,v in read(dest)["inputs"].items()):raise ValueError("Replication inputs changed during execution")
        write_json(dest.with_name(dest.stem+"-result.json"),{"plan":dest.name,"manifest":manifest.name,"manifest_sha256":digest(manifest)})
    else:manifest=args.manifest
    if read(manifest)["config"]!=read(cfg):raise ValueError("Unexpected replication configuration")
    summary=read(analyze(manifest))
    estimates=summary["paired"]
    lines=["An out-of-seed replication preserved the generator, thresholds, cost function and profile mixture. A disjoint block of "+
           str(read(cfg)["sessions"])+" worlds was prospectively fixed after observing the original results. "]
    for key,factor,unit in [("overlap_ms",1,"ms"),("false_stop",100,"percentage points")]:
        s=estimates[key];lo,hi=s["ci95"]
        lines.append(f"For {key.replace('_',' ')}, F minus A was {factor*s['delta_F_A']:.1f} {unit} (paired 95\\% interval {factor*lo:.1f} to {factor*hi:.1f}, {s['n']} worlds). ")
    lines.append(r"Run \texttt{"+summary["run"]+"}.")
    target=ROOT/"experiments/analysis"/summary["run"]/"result.tex"
    target.write_text("".join(lines)+"\n")
    print(target,flush=True)

