"""Inspect actual recorded evidence. Exit 2 indicates unmet release obligations."""
import argparse, csv, json, subprocess, sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1];sys.path.insert(0,str(ROOT/'src'))
from voice_control.experiments import verify,read
from voice_control.simulator import PROFILES

def verify_webrtc():
    valid=[]
    for p in (ROOT/'testbed/traces').glob('*.json'):
        data=read(p)
        roles={s['role'] for s in data.get('stats',[]) if s['type']=='inbound-rtp' and s.get('bytesReceived',0)>0}
        kinds={e['kind'] for e in data.get('events',[])}
        if roles=={'server','client'} and {'controller_stop','cancel_received','gate_applied','ack_received'}<=kinds and data['acknowledged_markers']:
            valid.append(p.name)
    if not valid:raise ValueError('No complete measured two-way RTP and marker trace')
    return valid

def main():
    stage=argparse.ArgumentParser();stage.add_argument('stage');a=stage.parse_args().stage
    if a in ('simulator','adaptive','baselines','causal-tools','reconciliation','verification'):
        subprocess.run([sys.executable,'-m','unittest','discover','-s','tests','-v'],cwd=ROOT,check=True)
    elif a in ('proofs','stopping-model','horizon-model'):
        subprocess.run([sys.executable,'formal/check_models.py'],cwd=ROOT,check=True)
    elif a=='webrtc':print('Transport/graph subgate:',verify_webrtc())
    elif a=='charter':
        with (ROOT/'research/rq_matrix.csv').open(encoding='utf-8') as f:rows=list(csv.DictReader(f))
        assert [r['id'] for r in rows]==list('123456') and all(all(r.values()) for r in rows)
    elif a in ('statistics','experiment'):
        candidates=[]
        for p in (ROOT/'experiments/manifests').glob('exploratory-*.json'):
            m=read(p)
            if m['status']=='complete' and m['config']['sessions']>=10000:
                verify(p);candidates.append(m['run'])
        if not candidates:raise ValueError('No verified 10000-world run')
        print('Exploratory cohorts:',candidates)
    elif a in ('checkpoint','reproduction','manuscript','status'):
        from audit_checkpoint import audit
        print(json.dumps(audit(),indent=2))
    elif a=='release':
        from audit_checkpoint import audit
        print(json.dumps(audit(),indent=2))
        requirements=read(ROOT/'research/release_obligations.json')
        open_items=[x for x in requirements if x['state']!='verified' or not x.get('receipt') or not (ROOT/x['receipt']).is_file()]
        if open_items:
            for item in open_items:print(item['id'],item['reason'])
            raise SystemExit(2)
        verify_webrtc()
    else: raise SystemExit('Unimplemented or unknown gate: '+a)
if __name__=='__main__':main()
