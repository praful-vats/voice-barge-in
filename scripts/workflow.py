"""Run from any directory with a provisioned Python 3.12 interpreter."""
import argparse, importlib.util, json, os, platform, shutil, subprocess, sys, tempfile, uuid
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'src'))
from voice_control.experiments import benchmark, freeze, read, verify, write_json, digest
from voice_control.analysis import analyze, figures
from voice_control.replay import replay, serve
from voice_control.simulator import PROFILES

def call(args):
    subprocess.run([str(x) for x in args],cwd=ROOT,check=True)

def cli():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('command',choices='setup doctor test simulate-smoke simulate benchmark analyze figures formal-check testbed dashboard paper reproduce'.split())
    p.add_argument('--config',type=Path,default=ROOT/'experiments/configs/initial.json')
    p.add_argument('--manifest',type=Path)
    p.add_argument('--freeze',action='store_true')
    p.add_argument('--run-frozen',type=Path)
    p.add_argument('--tier',choices=['smoke','full'],default='smoke')
    p.add_argument('--port',type=int,default=8018)
    p.add_argument('--delay',type=int,default=0)
    p.add_argument('--seed',type=int,default=19)
    p.add_argument('--profile',choices=list(PROFILES),default='broadband')
    p.add_argument('--method',default='A')
    p.add_argument('--final',action='store_true')
    a=p.parse_args();os.chdir(ROOT)
    if a.command=='doctor':
        print(json.dumps(dict(python=sys.version,os=platform.platform(),deps={m:bool(importlib.util.find_spec(m)) for m in ['numpy','reportlab','simpy','aiortc']},programs={m:shutil.which(m) for m in ['uv','node','docker','tc','tectonic']}),indent=2))
    elif a.command=='setup':
        if sys.version_info[:2]!=(3,12):raise SystemExit('Use Python 3.12')
        if any(importlib.util.find_spec(module) is None for module in ['numpy','reportlab']):
            if sys.prefix==sys.base_prefix:raise SystemExit('Run setup inside a fresh virtualenv to install analysis dependencies')
            if shutil.which('uv'):call(['uv','pip','install','--python',sys.executable,'-r','requirements-analysis.txt'])
            else:call([sys.executable,'-m','pip','install','-r','requirements-analysis.txt'])
        call([sys.executable,'-c','import numpy,reportlab;print(numpy.__version__,reportlab.Version)'])
    elif a.command=='test':call([sys.executable,'-m','unittest','discover','-s','tests','-v'])
    elif a.command=='formal-check':call([sys.executable,'formal/check_models.py'])
    elif a.command=='simulate-smoke':
        d=replay(a.seed,a.profile,a.method)
        out=ROOT/'experiments/results'/('inspection-'+uuid.uuid4().hex[:12])/'trace.json';write_json(out,d);print(out)
    elif a.command in ('benchmark','simulate'):
        cfg=a.config.resolve()
        if a.freeze:print(freeze(cfg));return
        if a.command=='benchmark' and not a.run_frozen:raise SystemExit('Pass --freeze first, then --run-frozen PATH')
        print(benchmark(cfg,a.run_frozen or freeze(cfg)))
    elif a.command in ('analyze','figures'):
        if not a.manifest:raise SystemExit('--manifest PATH required')
        summary=analyze(a.manifest)
        print(summary if a.command=='analyze' else figures(summary))
    elif a.command=='dashboard':serve(a.port)
    elif a.command=='testbed':
        target=ROOT/'testbed/traces'/('call-'+uuid.uuid4().hex[:12]+'.json')
        os.environ.setdefault('DCVC_PYTHON',sys.executable)
        call(['node','testbed/run.cjs',target,a.delay])
    elif a.command=='paper':
        if a.final:call([sys.executable,'scripts/verify_stage.py','release'])
        from paper_build import compile_paper
        compile_paper()
    elif a.command=='reproduce':
        if a.tier=='full':
            call([sys.executable,'scripts/clean_reproduce.py'])
            return
        call([sys.executable,__file__,'test']);call([sys.executable,__file__,'formal-check'])
        cfg=ROOT/'experiments/configs'/('smoke.json' if a.tier=='smoke' else 'initial.json')
        manifest=benchmark(cfg,freeze(cfg));directory=verify(manifest);summary=analyze(manifest);print(figures(summary),flush=True)
        # Replay canonical rows independently and compare to stored paired results.
        import gzip,csv
        from voice_control.simulator import simulate,world
        with gzip.open(directory/'sessions.csv.gz','rt') as fp:
            for r in csv.DictReader(fp):
                got,_=simulate(world(int(r['seed']),r['profile']),r['method'])
                if any(str(v) != r[k] for k,v in got.items() if v is not None) or any(r[k] for k,v in got.items() if v is None):
                    raise ValueError('Replay differs from recorded row')
        print('Canonical replay verified:',read(manifest)['run'],flush=True)
if __name__=='__main__':cli()
