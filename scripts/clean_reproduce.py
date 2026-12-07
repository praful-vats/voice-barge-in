"""Rebuild from source and raw evidence in an isolated, previously empty directory."""
import csv
import gzip
import hashlib
import json
import os
import shutil
import subprocess
import sys
import tempfile
import uuid
from datetime import datetime,timezone
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()
def utc():return datetime.now(timezone.utc).isoformat()
def sealed_rows(path):
    with gzip.open(path,"rb") as file:return hashlib.file_digest(file,"sha256").hexdigest()
def main():
    dest=ROOT/"experiments/manifests/verification"/("full-"+uuid.uuid4().hex[:12])
    dest.mkdir(parents=True)
    record={"started":utc(),"state":"running","steps":[]};report=dest/"receipt.json"
    def save():report.write_text(json.dumps(record,indent=2)+"\n")
    save()
    settings=json.loads((ROOT/"experiments/configs/paper.json").read_text())
    pub=settings["simulation"];study=settings["word_study"];rep=settings["replication"]
    manifest=f"experiments/manifests/{pub}.json"
    try:
        with tempfile.TemporaryDirectory(prefix="dcvc-clean-") as tmp:
            new=Path(tmp)/"research"
            def ignore(directory,names):
                rel=Path(directory).relative_to(ROOT).as_posix()
                skip=set(names)&{".git",".venv","__pycache__","node_modules",".uv-cache","build"}
                if rel=="paper":skip.update(["generated","claim_index.csv"])
                elif rel=="experiments":skip.add("figures")
                elif rel=="experiments/analysis":skip.update(x for x in names if not x.endswith(".py"))
                elif rel=="experiments/manifests":skip.update(x for x in names if not (x in {pub+".json",rep+".json"} or x.startswith(("freeze-","replication-plan-"))))
                elif rel=="experiments/results":skip.update(x for x in names if x not in {pub,rep,"costs-word-v1.csv"})
                elif rel=="experiments/word-trials":skip.update(x for x in names if x!=study)
                elif rel==f"experiments/word-trials/{study}":skip.update(["scores.csv","reference.json","summary.json"])
                return skip
            shutil.copytree(ROOT,new,ignore=ignore)
            assert not (new/"paper/build").exists() and not (new/"paper/generated").exists()
            env=os.environ.copy();env.setdefault("DCVC_TEX_OFFLINE","1");env["PYTHONUNBUFFERED"]="1"
            def step(*args):
                path=dest/f"{len(record['steps']):02d}.log"
                with path.open("wb") as log:
                    r=subprocess.run([sys.executable,*map(str,args)],cwd=new,env=env,stdout=log,stderr=subprocess.STDOUT)
                record["steps"].append({"command":["python",*map(str,args)],"exit":r.returncode,"log":path.name,"sha256":sha(path)})
                save();print(r.returncode,*args,flush=True)
                if r.returncode:raise RuntimeError(path.read_text(errors="replace")[-1800:])
                return path
            step("scripts/workflow.py","test");step("scripts/workflow.py","formal-check")
            frozen=Path(step("scripts/workflow.py","benchmark","--freeze").read_text().strip().splitlines()[-1])
            fresh=Path(step("scripts/workflow.py","benchmark","--run-frozen",frozen).read_text().strip().splitlines()[-1])
            regenerated=new/"experiments/results"/fresh.stem/"sessions.csv.gz"
            original=new/"experiments/results"/pub/"sessions.csv.gz"
            rows=sealed_rows(original)
            if rows!=sealed_rows(regenerated):raise ValueError("Canonical rows differ from published cohort")
            with gzip.open(regenerated,"rt") as stream:count=sum(1 for _ in csv.DictReader(stream))
            record.update(canonical_csv_sha256=rows,rows=count,published_run=pub,replayed_run=fresh.stem);save()
            rep_cfg="experiments/configs/replication.json"
            seal=Path(step("scripts/workflow.py","benchmark","--config",rep_cfg,"--freeze").read_text().strip().splitlines()[-1])
            replay=Path(step("scripts/workflow.py","benchmark","--config",rep_cfg,"--run-frozen",seal).read_text().strip().splitlines()[-1])
            original_rep=new/"experiments/results"/rep/"sessions.csv.gz"
            rep_hash=sealed_rows(original_rep)
            if rep_hash!=sealed_rows(new/"experiments/results"/replay.stem/"sessions.csv.gz"):
                raise ValueError("Prospectively registered replication differs")
            record["replication"]={"published_run":rep,"replayed_run":replay.stem,"rows":json.loads(replay.read_text())["rows"],"csv_sha256":rep_hash}
            step("scripts/replication.py","analyze",f"experiments/manifests/{rep}.json")
            word=f"experiments/word-trials/{study}"
            step("testbed/words/run.py","score",word)
            for name in ["scores.csv","reference.json","summary.json"]:
                if sha(new/word/name)!=sha(ROOT/word/name):raise ValueError("Word analysis differs: "+name)
            step("experiments/analysis/transport.py");step("experiments/analysis/tool_study.py")
            step("experiments/analysis/paper_assets.py",manifest)
            step("experiments/analysis/supplement.py",manifest,word)
            step("experiments/analysis/costs.py","summarize","experiments/results/costs-word-v1.csv")
            shutil.copyfile(new/"experiments/analysis"/rep/"result.tex",new/"paper/generated/replication.tex")
            step("experiments/analysis/figures_extra.py",manifest)
            step("scripts/workflow.py","paper")
            step("scripts/submission_source.py",dest/"manuscript-source.zip")
            record["source_archive_sha256"]=sha(dest/"manuscript-source.zip")
            output=["paper/build/main.pdf","paper/build/main.bbl","paper/generated/results.tex","paper/generated/secondary.tex","paper/generated/words.tex","paper/generated/transport.tex","paper/generated/effects.tex","paper/generated/evidence.json","paper/claim_index.csv"]
            output.extend(["paper/generated/replication.tex","paper/generated/costs.tex"])
            record["rebuilt"]={f:sha(new/f) for f in output}
            # Publish derived material only after all evidence, row and TeX checks passed.
            for rel in ["paper/generated","paper/build","experiments/analysis/"+pub,"experiments/figures/"+pub]:
                shutil.copytree(new/rel,ROOT/rel,dirs_exist_ok=True)
            for rel in ["paper/claim_index.csv","experiments/analysis/tool-factorial.csv","experiments/analysis/webrtc-validation.csv"]:
                shutil.copy2(new/rel,ROOT/rel)
            record["state"]="passed"
    except BaseException as error:
        record["state"]="failed";record["error"]=repr(error);raise
    finally:
        record["ended"]=utc();save();print(report,flush=True)
if __name__=="__main__":main()

