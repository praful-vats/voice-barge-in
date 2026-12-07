"""Regenerate the manuscript table and provenance from one explicit manifest."""
from pathlib import Path
import json,shutil,sys
ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/'src'))
from voice_control.analysis import analyze,figures
from voice_control.experiments import read,verify,digest
def build(manifest):
    out=verify(manifest);s=read(analyze(manifest));figure=figures(ROOT/'experiments/analysis'/s['run']/'summary.json')/'operating-points.pdf'
    directory=ROOT/'paper/generated';directory.mkdir(exist_ok=True)
    shutil.copyfile(figure,directory/'operating-points.pdf')
    lines=[r'\begin{tabular}{lrrr}\toprule',r'Method & Overlap p50 (ms) & Overlap p95 (ms) & False stops (\%)\\\midrule']
    for name,r in s['summary'].items():
        lines.append(f"{name} & {r['quantiles_ms']['0.5']} & {r['quantiles_ms']['0.95']} & {r['false_risk']*100:.1f}"+r'\\')
    lines+=[r'\bottomrule\end{tabular}',r'\par']
    for key,scale,unit in [('overlap_ms',1,'ms'),('false_stop',100,'percentage points')]:
        p=s['paired'][key];lo,hi=p['ci95'];lines.append(f"Adaptive minus fixed ({key.replace('_',' ')}): {p['delta_F_A']*scale:.1f} {unit} (paired bootstrap 95\\% interval {lo*scale:.1f} to {hi*scale:.1f}; {p['n']} worlds).")
    lines.extend([r'\par\includegraphics[width=.88\linewidth]{generated/operating-points.pdf}',r'\par Run \texttt{'+s['run']+'}.'])
    (directory/'results.tex').write_text('\n'.join(lines)+'\n')
    (ROOT/'paper/claim_index.csv').write_text('claim,run,query,source_sha256\n'+''.join(f"{k},{s['run']},paired/{k},{s['source_sha256']}\n" for k in s['paired']))
if __name__=='__main__':build(Path(sys.argv[1]))
