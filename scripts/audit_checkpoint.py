"""Verify the current publication evidence, including byte hashes and trace membership."""
from collections import Counter
import csv
import gzip
import hashlib
import json
from pathlib import Path
import sys
from zipfile import ZipFile
ROOT=Path(__file__).resolve().parents[1];sys.path.insert(0,str(ROOT/"src"))
from voice_control.experiments import verify, read, digest

def check(value,message):
    if not value:raise ValueError(message)

def audit():
    cfg=read(ROOT/"experiments/configs/paper.json");simulation=cfg["simulation"];rep=cfg["replication"]
    manifests=ROOT/"experiments/manifests"
    receipts=[p for p in (manifests/"verification").glob("full-*/receipt.json") if read(p).get("replication",{}).get("published_run")==rep and read(p)["state"]=="passed"]
    if not receipts:raise ValueError("No passed clean reconstruction of both cohorts")
    receipt=max(receipts,key=lambda p:read(p)["ended"]);data=read(receipt)
    for s in data["steps"]:check(s["exit"]==0 and digest(receipt.parent/s["log"])==s["sha256"],"Invalid step: "+s["log"])
    for name,h in data["rebuilt"].items():check(digest(ROOT/name)==h,"Changed output: "+name)
    archive=receipt.parent/"manuscript-source.zip"
    check(digest(archive)==data["source_archive_sha256"],"Changed source archive")
    with ZipFile(archive) as z:
        for member in z.namelist():
            local=ROOT/"paper"/member if member!="main.bbl" else ROOT/"paper/build/main.bbl"
            check(z.read(member)==local.read_bytes(),"Source archive differs: "+member)
    for k,r,h in [(simulation,data["rows"],data["canonical_csv_sha256"]),(rep,data["replication"]["rows"],data["replication"]["csv_sha256"])]:
        directory=verify(manifests/(k+".json"))
        with gzip.open(directory/"sessions.csv.gz","rb") as f:check(hashlib.file_digest(f,"sha256").hexdigest()==h,"Canonical replay mismatch: "+k)
        check(r==read(manifests/(k+".json"))["rows"],"Cohort row count mismatch")
    specific=[p for p in manifests.glob("replication-plan-*-result.json") if read(p)["manifest"]==rep+".json"]
    check(len(specific)==1,"Missing unique prospective run mapping")
    mapping=read(specific[0]);check(digest(manifests/mapping["manifest"])==mapping["manifest_sha256"],"Prospective manifest changed")
    plan=read(manifests/mapping["plan"])
    for name,h in plan["inputs"].items():check(digest(ROOT/name)==h,"Changed replication input: "+name)
    evidence=read(ROOT/"paper/generated/evidence.json")
    for name,h in evidence["sources"].items():check(digest(ROOT/name)==h,"Changed manuscript evidence: "+name)
    w=ROOT/"experiments/word-trials"/cfg["word_study"];score=read(w/"summary.json");plan=read(w/"plan.json");refs=read(w/"reference.json")
    check(score["plan_sha256"]==digest(w/"plan.json") and score["scores_sha256"]==digest(w/"scores.csv"),"Changed word scoring")
    for name,h in plan["inputs"].items():check(digest(ROOT/name)==h,"Changed capture or scoring method: "+name)
    for trial in plan["trials"]:
        key=trial["id"];r=refs[key]
        for suffix,h in [("-in.wav",trial["stimulus_sha256"]),("-out.wav",r["recording_sha256"]),(".json",r["journal_sha256"])]:
            check(digest(w/(key+suffix))==h,"Changed word trial: "+key+suffix)
    checks={"receipt":receipt.relative_to(ROOT).as_posix(),"pdf_sha256":digest(ROOT/"paper/build/main.pdf"),"source_archive_sha256":digest(archive),
            "cohorts":[simulation,rep],"canonical_rows":data["rows"]+data["replication"]["rows"],"word_trials":len(plan["trials"]),"reproduction_steps":len(data["steps"])}
    return checks
if __name__=="__main__":print(json.dumps(audit(),indent=2))

