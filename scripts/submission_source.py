"""Assemble the private manuscript sources and compile only the extracted ZIP."""
import argparse
import hashlib
import os
import sys
import tempfile
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/"src"))
from paper_build import compile_paper

def package(target):
    paper=ROOT/"paper"
    with ZipFile(target,"x",compression=ZIP_DEFLATED) as archive:
        for path in [paper/"main.tex",paper/"references.bib",*sorted((paper/"sections").glob("*.tex")),*sorted((paper/"generated").glob("*.tex")),paper/"generated/operating-points.pdf"]:
            archive.write(path,path.relative_to(paper).as_posix())
        archive.write(paper/"build/main.bbl","main.bbl")
    with tempfile.TemporaryDirectory() as tmp:
        directory=Path(tmp)
        with ZipFile(target) as archive:archive.extractall(directory)
        os.environ.setdefault("DCVC_TEX_OFFLINE","1")
        compile_paper(directory)
        print("Verified isolated TeX source archive:",target,hashlib.sha256(target.read_bytes()).hexdigest())

if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("output",type=Path);package(p.parse_args().output.resolve())

