"""Independent post-gate PCM review: decode the saved WAV without using live marker labels."""
from pathlib import Path
import csv, json, math, statistics, wave
import numpy as np
ROOT=Path(__file__).resolve().parents[2]
def review(path):
    data=json.loads(path.read_text());wpath=path.with_name(data['reference_file'])
    with wave.open(str(wpath)) as w:
        rate=w.getframerate();samples=np.frombuffer(w.readframes(w.getnframes()),dtype='<i2')/32768
    size=rate//50;windows=samples[:len(samples)//size*size].reshape(-1,size)
    amps=np.abs(np.fft.rfft(windows*np.hanning(size),axis=1))/(size/2)
    bins=np.fft.rfftfreq(size,1/rate)
    band=np.array([amps[:,np.abs(bins-f)<45].max(axis=1) for f in [720,1040,1440,1880]])
    idx=np.argmax(band,axis=0);strength=band.max(axis=0)
    offline=sorted(set(idx[strength>.025].tolist()))
    by={e['kind']:e['ms'] for e in data['events'] if e['kind'] in ['controller_stop','cancel_sent','cancel_received','gate_applied']}
    leg=data['transport'];obs=leg['forwarded_hold_samples_ms'];req=leg['requested_ms']
    return dict(file=path.name,up_requested=req['client'],down_requested=req['server'],up_observed=statistics.median(obs['client']),
      down_observed=statistics.median(obs['server']),rtt_ms=1000*statistics.mean(s['currentRoundTripTime'] for s in data['stats'] if s['type']=='candidate-pair'),
      cancel_transport_ms=by['cancel_received']-by['cancel_sent'],gate_after_decision_ms=by['gate_applied']-by['controller_stop'],
      offline_markers='|'.join(map(str,offline)),acked_markers='|'.join(map(str,data['acknowledged_markers'])),
      reference_samples=len(samples),effects=len(data['tool_audit']['effects']))
if __name__=='__main__':
    rows=[review(p) for p in sorted((ROOT/'testbed/traces').glob('validation-*.json'))]
    out=ROOT/'experiments/analysis/webrtc-validation.csv'
    with out.open('w',newline='') as fp:
        writer=csv.DictWriter(fp,fieldnames=rows[0]);writer.writeheader();writer.writerows(rows)
    print(len(rows),'captured;',sum(r['offline_markers']==r['acked_markers'] for r in rows),'exact marker-set agreements')
