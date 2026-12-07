"""Line-delimited local mock service. Receiver persists independently of browser."""
import json,sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'src'))
from voice_control.effects import Journal
from voice_control.dependencies import DependencyJournal
graph=DependencyJournal(sys.argv[1])
graph.prepare("availability","read","fixture-consent")
graph.prepare("hold","compensatable","fixture-consent",["marker:0","marker:1","marker:2"],["availability"])
graph.observe("fixture-consent");graph.release("availability");graph.dispatch("availability")
j=Journal(sys.argv[1]);j.prepare('read','availability',True,0);j.settle('read',0);j.dispatch()
# The contract is about named calibration markers, not inferred human consent.
j.prepare('hold','authorized demonstration hold after marker 2',True,3)
seen=set()
for line in sys.stdin:
    e=json.loads(line)
    if e['kind']=='marker':seen.add(e['marker'])
    if e['kind']=='marker':graph.observe("marker:"+str(e['marker']))
    graph.release("hold",cancel=e['kind']=="cancel")
    graph_state=graph.dispatch("hold")
    prefix=0
    while prefix in seen:prefix+=1
    j.settle('hold',prefix,cancel=e['kind']=='cancel')
    j.dispatch()
    print(json.dumps(dict(j.audit(),causal_hold=graph_state)),flush=True)
