import csv, gzip, math, random
from collections import defaultdict
from pathlib import Path
from .simulator import ROOT
from .experiments import read, verify, write_json, digest


def q(values,p):
    return sorted(values)[max(0,math.ceil(len(values)*p)-1)] if values else None


def analyze(manifest):
    import numpy as np
    out=verify(manifest);meta=read(manifest)
    with gzip.open(out/'sessions.csv.gz','rt',encoding='utf-8') as fp:
        rows=list(csv.DictReader(fp))
    groups=defaultdict(list)
    for r in rows:groups[r['method']].append(r)
    summary={}
    for method,rs in groups.items():
        h1=[r for r in rs if r['h1']=='1'];h0=[r for r in rs if r['h1']=='0']
        ov=[int(r['overlap_ms']) for r in h1]
        summary[method]=dict(h1=len(h1),h0=len(h0),false_risk=sum(int(r['false_stop']) for r in h0)/len(h0) if h0 else None,
          miss_risk=sum(int(r['miss']) for r in h1)/len(h1) if h1 else None,
          quantiles_ms={str(p):q(ov,p) for p in (.5,.9,.95,.99)})
    paired={}
    rng=np.random.default_rng(340)
    for label,metric in [('1','overlap_ms'),('0','false_stop')]:
        a=[r for r in groups['A'] if r['h1']==label];f=[r for r in groups['F'] if r['h1']==label]
        if not a:continue
        if [(r['seed'],r['profile']) for r in a]!=[(r['seed'],r['profile']) for r in f]:raise ValueError('Unpaired inputs')
        x=np.array([int(r[metric]) for r in a]);y=np.array([int(r[metric]) for r in f])
        profile=np.array([r['profile'] for r in a]);strata=[np.flatnonzero(profile==p) for p in np.unique(profile)]
        def stat(v):return np.quantile(v,.95,method='inverted_cdf') if label=='1' else np.mean(v)
        estimates=[]
        for _ in range(meta['config']['bootstrap']):
            ii=np.concatenate([rng.choice(s,len(s)) for s in strata])
            estimates.append(float(stat(y[ii])-stat(x[ii])))
        paired[metric]=dict(delta_F_A=float(stat(y)-stat(x)),ci95=list(np.quantile(estimates,[.025,.975])),n=len(a))
    context={}
    for name in ('generated','estimated','fixed','scalar','confirmed'):
        rs=groups['A']
        diff=[int(r[name])-int(r['reference']) for r in rs]
        context[name]=dict(n=len(rs),stale_words=sum(max(0,k) for k in diff),withheld_words=sum(max(0,-k) for k in diff))
    dest=ROOT/'experiments/analysis'/meta['run'];dest.mkdir(parents=True,exist_ok=True)
    summary_record=dict(run=meta['run'],source_sha256=digest(out/'sessions.csv.gz'),summary=summary,paired=paired,context=context)
    write_json(dest/'summary.json',summary_record)
    with (dest/'figure-data.csv').open('w',newline='') as fp:
        wr=csv.writer(fp);wr.writerow(['method','false_risk','p95_overlap_ms','cohort','run'])
        for k,v in summary.items():wr.writerow([k,v['false_risk'],v['quantiles_ms']['0.95'],'h0 risk; h1 nearest-rank quantile',meta['run']])
    return dest/'summary.json'


def figures(summary_file):
    from reportlab.graphics.shapes import Drawing, String
    from reportlab.graphics.charts.lineplots import LinePlot
    from reportlab.graphics import renderPDF
    from reportlab.lib.colors import HexColor
    from reportlab.graphics.widgets.markers import makeMarker
    data=read(summary_file);dest=ROOT/'experiments/figures'/data['run'];dest.mkdir(parents=True,exist_ok=True)
    d=Drawing(510,305);d.add(String(48,284,'False interruptions and overlapping speech',fontSize=16))
    graph=LinePlot();graph.x=56;graph.y=56;graph.width=365;graph.height=195
    items=[(k,v['false_risk'],v['quantiles_ms']['0.95']) for k,v in data['summary'].items() if v['false_risk'] is not None and v['quantiles_ms']['0.95'] is not None]
    graph.data=[[(x,y)] for _,x,y in items];graph.xValueAxis.valueMin=0;graph.yValueAxis.valueMin=0
    graph.xValueAxis.valueMax=max(.05,max(x for _,x,y in items)*1.08);graph.yValueAxis.valueMax=max(20,max(y for _,x,y in items)*1.1)
    colors=['#161c27','#bb4430','#365998','#65772b','#8256a3','#267c72','#8d591c','#62656a']
    for i,(name,x,y) in enumerate(items):
        graph.lines[i].symbol=makeMarker('FilledCircle',size=6,fillColor=HexColor(colors[i]));graph.lines[i].strokeColor=HexColor(colors[i])
        d.add(String(437,245-19*i,name,fillColor=HexColor(colors[i]),fontSize=10))
    d.add(graph);d.add(String(58,258,'H1 overlap p95 (ms)',fontSize=9));d.add(String(55,29,'H0 false-stop probability',fontSize=10));d.add(String(55,10,data['run']+' | synthetic opportunity cohort',fontSize=8))
    renderPDF.drawToFile(d,str(dest/'operating-points.pdf'));return dest
