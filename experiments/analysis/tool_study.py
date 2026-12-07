"""Exact factorial schedule over scoped mock effects. No network destinations."""
from itertools import product
from pathlib import Path
import csv,json,sqlite3,sys,tempfile
from contextlib import closing
ROOT=Path(__file__).resolve().parents[2]
POLICIES=('eager','cancel_only','barrier','causal')
TOOLS=('read','idempotent','reversible','compensatable','irreversible')

def run_case(policy,tool,consent,speech_dep,cancel,lost,comp_fail):
    # t0 prepare, t1 authorization known, t2 optional cancellation, t3 playback receipt,
    # t4 dispatch if deferred; network reply or compensator can fail.
    history=['prepared'];effects=0;unknown=0;compensations=0;failed=0;duplicate=0
    if consent:history.append('authorized')
    at={'eager':1,'cancel_only':2,'barrier':4,'causal':4 if speech_dep else 1}[policy]
    heard=not cancel and at>=3
    eligible=consent and (not speech_dep or heard)
    obsolete=bool(cancel and speech_dep and at>=2)
    if policy in ('barrier','causal'):
        execute=eligible and not obsolete and (policy!='barrier' or heard)
    else:
        execute=policy=='eager' or not cancel
    unauthorized=premature=orphan=0
    if execute:
        history+=['committed','executing']
        unauthorized=int(not consent);premature=int(not eligible)
        orphan=int(speech_dep and cancel)
        with closing(sqlite3.connect(':memory:')) as receiver:
            receiver.execute('CREATE TABLE effect(key TEXT)')
            receiver.execute('INSERT INTO effect VALUES(?)',('logical-op',))
            if lost and tool!='read':
                if tool=='idempotent':
                    # Receiver knows the same logical operation is present.
                    assert receiver.execute('SELECT COUNT(*) FROM effect WHERE key=?',('logical-op',)).fetchone()[0]==1
                elif policy in ('eager','cancel_only'):
                    receiver.execute('INSERT INTO effect VALUES(?)',('logical-op',))
                else:unknown=1
            effects=receiver.execute('SELECT COUNT(*) FROM effect').fetchone()[0]
        duplicate=max(0,effects-1)
        history.append('unknown' if unknown else 'completed')
        if orphan and tool in ('reversible','compensatable') and not unknown:
            compensations=1;history.append('compensating')
            failed=int(comp_fail);history.append('failed' if failed else 'compensated')
    else:history.append('cancelled' if cancel else 'prepared')
    feasible=bool(consent and (not speech_dep or not cancel))
    return dict(policy=policy,tool=tool,consent=int(consent),speech_dep=int(speech_dep),cancel=int(cancel),
        lost_reply=int(lost),compensator_fault=int(comp_fail),eligible_case=int(feasible),completed_eligible=int(feasible and execute and not unknown),
        released=int(execute),effects=effects,unauthorized=unauthorized,premature=premature,orphan=orphan,
        duplicate=duplicate,compensations=compensations,failed_compensations=failed,unknown=unknown,history='>'.join(history))

def main():
    rows=[run_case(*args) for args in product(POLICIES,TOOLS,*([(False,True)]*5))]
    safe=[r for r in rows if r['policy']=='causal']
    assert not any(r['unauthorized'] or r['duplicate'] or r['premature'] for r in safe)
    assert any(r['unknown'] for r in safe) and any(r['duplicate'] for r in rows)
    assert any(r['completed_eligible'] and r['cancel'] and not r['speech_dep'] for r in safe)
    path=ROOT/'experiments/analysis/tool-factorial.csv'
    with path.open('w',newline='') as fp:
        writer=csv.DictWriter(fp,fieldnames=rows[0]);writer.writeheader();writer.writerows(rows)
    print(len(rows),'scripted cases; conditional on the specified schedule and receiver contract')
if __name__=='__main__':main()
