"""Build in a new directory. Install a PDF only after inspecting the run's own logs."""
import os
import shutil
import subprocess
import tempfile
from pathlib import Path
from voice_control.experiments import ROOT,read

def compile_paper(paper=None):
    exe=os.environ.get("DCVC_TECTONIC") or shutil.which("tectonic")
    if not exe:raise RuntimeError("Set DCVC_TECTONIC to the Tectonic executable")
    bundle=os.environ.get("DCVC_TEX_BUNDLE") or read(ROOT/"experiments/configs/paper.json")["tex_bundle"]
    env=os.environ.copy()
    local=Path(tempfile.gettempdir())/"voice-tex-bundle"
    if local.is_dir():env.setdefault("TECTONIC_CACHE_DIR",str(local))
    args=[exe,"-X","compile","--keep-logs","--keep-intermediates","--bundle",bundle]
    if env.get("DCVC_TEX_OFFLINE")=="1":args+=["--only-cached"]
    paper=Path(paper) if paper is not None else ROOT/"paper"
    with tempfile.TemporaryDirectory(dir=paper) as temp:
        folder=Path(temp)
        subprocess.run(args+["--outdir",str(folder),"main.tex"],cwd=paper,env=env,check=True)
        log=(folder/"main.log").read_text(errors="replace")
        pdf=folder/"main.pdf"
        if not pdf.read_bytes().startswith(b"%PDF-") or "Citation " in log and "undefined" in log or "undefined references" in log:
            raise ValueError("Invalid PDF or unresolved references")
        if not (folder/"main.bbl").stat().st_size:raise ValueError("Empty bibliography")
        target=paper/"build";target.mkdir(exist_ok=True)
        for name in ["main.pdf","main.bbl","main.log","main.blg"]:
            shutil.copy2(folder/name,target/name)
        print("Verified manuscript and bibliography:",target/"main.pdf",flush=True)

