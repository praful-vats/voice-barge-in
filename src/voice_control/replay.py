"""Local-only trace service. All public routes have enumerated inputs."""
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import urlsplit, parse_qs
from pathlib import Path
import json, tempfile
from .simulator import ROOT, METHODS, PROFILES, world, simulate
from .effects import Journal
from .experiments import read

def replay(seed,profile,method):
    w=world(seed,profile,dual=True);row,events=simulate(w,method,True)
    with tempfile.TemporaryDirectory() as temp:
        journal=Journal(temp)
        journal.prepare('lookup','seat availability',True,0)
        journal.settle('lookup',0);journal.dispatch()
        journal.prepare('hold','hold selected booking',True,5)
        state=journal.settle('hold',row['confirmed'])
        if state=='prepared' and row['decision'] is not None:journal.settle('hold',row['confirmed'],cancel=True)
        journal.dispatch()
        audit=journal.audit()
    return dict(source='simulation',run=f'demo-{seed}-{profile}-{method}',session=seed,row=row,
                events=events,tool_audit=audit,profile_config=PROFILES[profile],backchannel_ms=[200,260])

def sources():
    choices={'demo':None}
    for p in sorted((ROOT/'testbed/traces').glob('*.json')):choices['web/'+p.stem]=p
    for p in sorted((ROOT/'experiments/analysis').glob('*/summary.json')):choices['comparison/'+p.parent.name]=p
    for p in sorted((ROOT/'experiments/results').glob('*/trace.json')):choices['trace/'+p.parent.name]=p
    return choices

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        u=urlsplit(self.path);params=parse_qs(u.query)
        try:
            if u.path in ('/','/app.js','/style.css','/words','/words.js'):
                name={'/':'index.html','/words':'words.html'}.get(u.path,u.path[1:])
                raw=(ROOT/'dashboard'/name).read_bytes()
                ct={'.html':'text/html','.js':'text/javascript','.css':'text/css'}[Path(name).suffix]
            elif u.path in ('/api/words','/api/word-audio'):
                study=read(ROOT/'experiments/configs/paper.json')['word_study']
                folder=ROOT/'experiments/word-trials'/study
                plan=read(folder/'plan.json')['trials']
                if u.path=='/api/word-audio':
                    key=params['id'][0];side=params['side'][0]
                    if key not in {r['id'] for r in plan} or side not in {'in','out'}:raise ValueError('Unknown trial or audio stream')
                    raw=(folder/(key+'-'+side+'.wav')).read_bytes();ct='audio/wav'
                else:
                    refs=read(folder/'reference.json');trials=[]
                    for r in plan:
                        journal=read(folder/(r['id']+'.json'))
                        trials.append(dict(**r,reference=refs[r['id']],**{k:journal[k] for k in ('early','guarded','journal')}))
                    raw=json.dumps(dict(run=study,trials=trials)).encode();ct='application/json'
            elif u.path=='/api/cohort':
                from .cohort import select
                seed=params.get('seed',[None])[0]
                obj=select(params['run'][0],params['method'][0],None if seed is None else int(seed))
                raw=json.dumps(obj).encode();ct='application/json'
            elif u.path=='/api/audio':
                key=params['id'][0];file=sources()[key]
                if not key.startswith('web/'):raise ValueError('A measured trace is required')
                name=read(file)['reference_file']
                if Path(name).name!=name or not name.endswith('.wav'):raise ValueError('Invalid reference')
                raw=file.with_name(name).read_bytes();ct='audio/wav'
            elif u.path=='/api/runs':
                raw=json.dumps(list(sources())).encode();ct='application/json'
            elif u.path=='/api/trace':
                key=params.get('id',['demo'])[0]
                file=sources()[key]
                if file:data=read(file)
                else:
                    seed=int(params.get('seed',['19'])[0]);method=params.get('method',['A'])[0];profile=params.get('profile',['broadband'])[0]
                    if method not in METHODS or profile not in PROFILES or not 0<=seed<=2**31:raise ValueError('Invalid configuration')
                    data=replay(seed,profile,method)
                raw=json.dumps(data).encode();ct='application/json'
            else:
                self.send_error(404);return
            self.send_response(200);self.send_header('Content-Type',ct+'; charset=utf-8');self.send_header('Content-Length',str(len(raw)));self.end_headers();self.wfile.write(raw)
        except (ValueError,KeyError) as e:self.send_error(400,str(e))
def serve(port):
    with ThreadingHTTPServer(('127.0.0.1',port),Handler) as server:
        print(f'Observatory at http://127.0.0.1:{server.server_port}',flush=True);server.serve_forever()
