from pathlib import Path
import csv, gzip, hashlib, io, json, os, platform, subprocess, sys, time, uuid
from datetime import datetime, timezone
from .simulator import ROOT, PROFILES, METHODS, simulate, world

def utc():
    return datetime.now(timezone.utc).isoformat()
def digest(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()
def write_json(path,obj):
    Path(path).parent.mkdir(parents=True,exist_ok=True)
    Path(path).write_text(json.dumps(obj,sort_keys=True,indent=2),encoding='utf-8')
def read(path):
    return json.loads(Path(path).read_text(encoding='utf-8'))
def inputs(config):
    files=[config,ROOT/'experiments/configs/profiles.json', ROOT/'research/EXPERIMENT_PROTOCOL.md',ROOT/'research/rq_matrix.csv']
    for pattern in ('src/voice_control/*.py','scripts/*.py','tests/*.py','formal/*.py'):
        files.extend(sorted(ROOT.glob(pattern)))
    return {str(p.relative_to(ROOT).as_posix()):digest(p) for p in files}
def freeze(config):
    hashes=inputs(config)
    key=hashlib.sha256(json.dumps(hashes,sort_keys=True).encode()).hexdigest()[:16]
    path=ROOT/'experiments/manifests'/('freeze-'+key+'.json')
    if not path.exists():write_json(path,dict(utc=utc(),hashes=hashes,config=str(config.relative_to(ROOT).as_posix()),key=key))
    return path

def benchmark(config,freeze_path):
    seal=read(freeze_path)
    if inputs(config)!=seal['hashes']:raise ValueError('Frozen input changed')
    cfg=read(config);run=cfg['tier']+'-'+uuid.uuid4().hex[:12]
    out=ROOT/'experiments/results'/run;out.mkdir(parents=True)
    manifest=ROOT/'experiments/manifests'/(run+'.json')
    git=subprocess.run(['git','rev-parse','--verify','HEAD'],cwd=ROOT,capture_output=True,text=True)
    meta=dict(run=run,status='running',started=utc(),config=cfg,freeze=seal['key'],python=sys.version,platform=platform.platform(),cpu=platform.processor(),cpu_count=os.cpu_count(),git=git.stdout.strip() or 'uncommitted snapshot; per-file hashes in freeze',attempted=0,rows=0)
    write_json(manifest,meta);start=time.perf_counter()
    try:
        with gzip.open(out/'sessions.csv.gz','wt',newline='',encoding='utf-8') as fp:
            writer=None
            for idx in range(cfg['sessions']):
                seed=cfg['first_seed']+idx;profile=tuple(PROFILES)[idx%len(PROFILES)]
                w=world(seed,profile)
                meta['attempted']+=1
                for method in METHODS:
                    capture=idx==0 and method=='A'
                    row,events=simulate(w,method,capture)
                    if writer is None:
                        writer=csv.DictWriter(fp,fieldnames=row);writer.writeheader()
                    writer.writerow(row);meta['rows']+=1
                    if capture:write_json(out/'trace.json',dict(source='simulation',run=run,session=seed,method=method,row=row,events=events))
        meta.update(status='complete',hashes={p.name:digest(p) for p in sorted(out.iterdir())})
    except BaseException as exc:
        meta.update(status='failed',error=repr(exc));raise
    finally:
        meta.update(ended=utc(),wall_s=time.perf_counter()-start);write_json(manifest,meta)
    return manifest

def verify(manifest):
    m=read(manifest)
    if m['status']!='complete':raise ValueError('Incomplete attempt')
    out=ROOT/'experiments/results'/m['run']
    for name,sha in m['hashes'].items():
        if digest(out/name)!=sha:raise ValueError('Digest mismatch: '+name)
    if m['rows']!=m['config']['sessions']*len(METHODS):raise ValueError('Incomplete pairs')
    return out
