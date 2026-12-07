"""Vector research figures and plotted rows for one sealed run."""
import csv,gzip,itertools,json,math,statistics,sys
from collections import defaultdict
from pathlib import Path
from reportlab.lib.colors import HexColor
from reportlab.pdfgen.canvas import Canvas
ROOT=Path(__file__).resolve().parents[2];sys.path.insert(0,str(ROOT/'src'))
from voice_control.analysis import q
from voice_control.controllers import table
from voice_control.experiments import read,verify
def build(manifest):
    raw=verify(manifest);m=read(manifest);summary=read(ROOT/'experiments/analysis'/m['run']/'summary.json')
    with gzip.open(raw/'sessions.csv.gz','rt') as fp:rows=list(csv.DictReader(fp))
    dest=ROOT/'experiments/figures'/m['run'];dest.mkdir(parents=True,exist_ok=True)
    pdf=Canvas(str(dest/'research-figures.pdf'),pagesize=(660,430))
    data=[]
    def page(title,xlabel,ylabel,series,categorical=None):
        points=[(x,y) for _,pairs in series for x,y in pairs]
        xmin=min(0,min(x for x,y in points));xmax=max(1,max(x for x,y in points))
        ymin=min(0,min(y for x,y in points));ymax=max(.001,max(y for x,y in points))
        X=lambda x:60+(x-xmin)/(xmax-xmin)*410;Y=lambda y:75+(y-ymin)/(ymax-ymin)*250
        pdf.setFillColor(HexColor('#14262e'));pdf.setFont('Helvetica-Bold',17);pdf.drawString(40,390,title)
        pdf.setFont('Helvetica',9);pdf.drawString(40,367,ylabel);pdf.drawString(325,28,xlabel)
        for k in range(6):
            y=ymin+(ymax-ymin)*k/5;pdf.setStrokeColor(HexColor('#d6dbdc'));pdf.line(60,Y(y),470,Y(y))
            pdf.drawRightString(55,Y(y)-3,format(y,'.3g'))
        ticks=list(enumerate(categorical)) if categorical else [(xmin+(xmax-xmin)*k/5,format(xmin+(xmax-xmin)*k/5,'.3g')) for k in range(6)]
        for x,label in ticks:
            pdf.saveState();pdf.translate(X(x),65);pdf.rotate(-28 if categorical else 0);pdf.drawString(0,0,str(label));pdf.restoreState()
        for i,(name,pairs) in enumerate(series):
            color=HexColor(['#234752','#c35435','#4467af','#73882c','#ae4772','#86553b','#367e71','#54617d'][i%8])
            pdf.setFillColor(color);pdf.setStrokeColor(color);pdf.drawString(489,324-i*14,name)
            last=None
            for x,y in pairs:
                data.append([title,name,x,y,m['run']])
                if last is not None and categorical is None:pdf.line(X(last[0]),Y(last[1]),X(x),Y(y))
                if categorical or len(pairs)<30:pdf.circle(X(x),Y(y),2,fill=1,stroke=0)
                last=x,y
        pdf.setFillColor(HexColor('#474f54'));pdf.setFont('Helvetica',8);pdf.drawString(40,10,'Source: '+m['run']+' | synthetic unless labeled measured');pdf.showPage()
    groups=defaultdict(list)
    for r in rows:groups[r['method']].append(r)
    series=[]
    for k in ['A','B','C','D','E','F','F-blind','oracle']:
        ov=sorted(int(r['overlap_ms']) for r in groups[k] if r['h1']=='1')
        series.append((k,[(ov[math.ceil(len(ov)*i/100)-1],i/100) for i in range(1,101)]))
    page('Overlap distribution','overlap (ms)','cumulative fraction of H1 worlds',series)
    profiles=sorted({r['profile'] for r in rows});series=[]
    for k in ['A','E','F','F-blind']:
        series.append((k,[(i,q([int(r['overlap_ms']) for r in groups[k] if r['h1']=='1' and r['profile']==p],.95)) for i,p in enumerate(profiles)]))
    page('Tail overlap across synthetic profiles','profile','p95 overlap (ms)',series,profiles)
    context=summary['context'];names=list(context)
    page('Context retained after interruption opportunities','projection method','words per session (controller A)',[(v,[(i,context[n][v]/context[n]['n']) for i,n in enumerate(names)]) for v in ['stale_words','withheld_words']],names)
    page('First stop region on the posterior grid','modeled delay (frames)','minimum grid posterior with a stop action',[(f'{h} frames remain',[(d,next((i/100 for i,b in enumerate(table(d)[h]) if b),1)) for d in range(min(h,16))]) for h in [3,8,16,32]])
    with (ROOT/'experiments/analysis/tool-factorial.csv').open() as fp:tools=list(csv.DictReader(fp))
    policies=['eager','cancel_only','barrier','causal']
    page('Release safety and progress in scripted tool schedules','policy','fraction of factorial cases',[(measure,[(i,statistics.mean(int(r[measure]) for r in tools if r['policy']==p)) for i,p in enumerate(policies)]) for measure in ['unauthorized','duplicate','completed_eligible','unknown']],policies)
    with (ROOT/'experiments/analysis/webrtc-validation.csv').open() as fp:measured=list(csv.DictReader(fp))
    page('Measured WebRTC cancellation across nine trials','up / down requested UDP hold (ms)','send-to-receive delay (ms), one browser clock',[(f'repetition {i}',[(j,float(next(r['cancel_transport_ms'] for r in measured if r['file']==f'validation-{i}-{u}-{d}.json'))) for j,(u,d) in enumerate([(0,0),(20,80),(80,20)])]) for i in range(3)],['0 / 0','20 / 80','80 / 20'])
    pdf.save()
    with (dest/'research-figures.csv').open('w',newline='') as fp:
        w=csv.writer(fp);w.writerow(['figure','series','x','y','simulation_run_context']);w.writerows(data)
if __name__=='__main__':build(Path(sys.argv[1]))
