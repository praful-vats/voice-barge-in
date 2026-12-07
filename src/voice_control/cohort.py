"""Read-only joins between figure points, raw rows and canonical event replay."""
import csv,gzip
from .experiments import ROOT,read,verify
from .simulator import simulate,world,METHODS

def select(key,method,seed=None):
    if method not in METHODS:raise ValueError('Unknown method')
    candidates={p.stem:p for p in (ROOT/'experiments/manifests').glob('*.json') if (ROOT/'experiments/results'/p.stem/'sessions.csv.gz').is_file()}
    path=candidates[key];out=verify(path)
    with gzip.open(out/'sessions.csv.gz','rt') as fp:
        selected=[]
        for r in csv.DictReader(fp):
            if r['method']!=method:continue
            if seed is None:
                selected.append(r)
                if len(selected)==20:break
            elif int(r['seed'])==seed:
                row,ev=simulate(world(seed,r['profile']),method,True)
                if any(str(v) != r[k] for k,v in row.items() if v is not None):
                    raise ValueError('Replay differs from saved row. Use original frozen source.')
                return dict(source='verified replay of recorded row',run=key,session=seed,row=row,events=ev)
        if seed is not None:raise KeyError(seed)
        return dict(run=key,method=method,rows=selected,config=read(path)['config'])
