const $=id=>document.getElementById(id);
let record={},events=[],link;
function opt(sel,values){for(const s of values)$(sel).add(new Option(s,s));}
opt('profile','ideal broadband wifi mobile bursty asymmetric loss congested partition reconnect extreme'.split(' '));$('profile').value='broadband';
opt('method',['A','B','C','D','E','F','F-blind','oracle']);
function draw(idx){
  const can=$('plot'),c=can.getContext('2d');c.clearRect(0,0,can.width,can.height);
  if(!events.length)return;
  const end=Math.max(1,...events.map(e=>e.ms)),x=t=>110+t/end*850;
  const rows=[['User / uplink','#4776a6'],['Agent / render','#16785d'],['Stop posterior','#8c5c8b'],['Cancel / ACK','#ba603d']];
  c.font='13px monospace';rows.forEach(([name,col],i)=>{c.fillStyle=col;c.fillText(name,3,41+i*50);c.fillStyle='#e1e4de';c.fillRect(110,42+i*50,850,1)});
  for(const e of events){let y,h=5,color;
    if(e.kind==='mic_block'||e.kind.startsWith('user_')){y=42;h=e.rms===undefined?12:Math.min(35,e.rms*270);color=rows[0][1];}
    else if(e.kind==='graph_block'||e.kind==='render'){y=92;h=e.rms===undefined?10:Math.min(35,e.rms*270);color=rows[1][1];}
    else if(e.kind==='observation'){y=142;h=32*e.posterior;color=rows[2][1];}
    else if(/cancel|ack|gate/.test(e.kind)){y=192;h=12;color=rows[3][1];}
    else continue;c.fillStyle=color;c.fillRect(x(e.ms),y-h,3,h);
  }
  const e=events[idx];c.strokeStyle='#142c30';c.beginPath();c.moveTo(x(e.ms),9);c.lineTo(x(e.ms),202);c.stroke();
  $('detail').textContent=JSON.stringify(e,null,2);$('position').textContent=e.ms.toFixed(1)+' ms · '+e.kind;
  for(const [i,b] of [...$('list').children].entries())b.className=i===idx?'active':'';
}
function show(d){
    $('audioSection').hidden=!d.reference_file;
  if(d.reference_file)$('sound').src='/api/audio?id='+encodeURIComponent($('runs').value);
  else $('sound').removeAttribute('src');
  $('cohort').replaceChildren();
  record=d;events=d.events||[];$('source').textContent=(d.source||'paired synthetic comparison')+' · '+(d.run||$('runs').value);
  $('cursor').max=Math.max(0,events.length-1);$('cursor').value=0;$('list').replaceChildren();$('detail').textContent='';$('position').textContent='';
  events.forEach((e,i)=>{const b=document.createElement('button');b.textContent=e.ms.toFixed(1)+' ms   '+e.kind;b.onclick=()=>{$('cursor').value=i;draw(i)};$('list').append(b)});
  const row=d.row;
  $('context').textContent=row?'Generated '+row.generated+' words · rendered prefix '+row.reference+' · acknowledged '+row.confirmed+' words':d.fixture||'Select a session to inspect individual spans.';
  $('tools').textContent=d.tool_audit?JSON.stringify(d.tool_audit,null,2):'No external-effect journal in this recording.';
  $('table').replaceChildren();if(d.summary){const t=document.createElement('table');for(const values of [['Method','H1 / H0','p95 overlap (ms)','False-stop risk'],...Object.entries(d.summary).map(([k,v])=>[k,v.h1+' / '+v.h0,v.quantiles_ms['0.95'],v.false_risk?.toFixed(3)])]){const tr=t.insertRow();for(const v of values)tr.insertCell().textContent=v;
if(values[0]!=='Method'){const b=document.createElement('button');b.textContent='View sessions';b.onclick=async()=>{
  const query=new URLSearchParams({run:d.run,method:values[0]});const item=await(await fetch('/api/cohort?'+query)).json();
  $('cohort').replaceChildren();for(const r of item.rows){const btn=document.createElement('button');btn.textContent=r.seed+' · '+r.profile;btn.onclick=async()=>{
    query.set('seed',r.seed);show(await(await fetch('/api/cohort?'+query)).json());
  };$('cohort').append(btn);}
};tr.insertCell().append(b);}}$('table').append(t);}else $('table').textContent='Choose a comparison run to inspect the measured operating points.';
  if(link)URL.revokeObjectURL(link);link=URL.createObjectURL(new Blob([JSON.stringify(d)],{type:'application/json'}));$('export').href=link;$('export').download='trace.json';draw(0);
}
async function load(){const q=new URLSearchParams({id:$('runs').value,profile:$('profile').value,method:$('method').value,seed:$('seed').value});const r=await fetch('/api/trace?'+q);if(!r.ok)throw Error('Trace request failed: '+r.status);show(await r.json());}
$('controls').onsubmit=e=>{e.preventDefault();load().catch(e=>$('source').textContent=e.message)};$('runs').onchange=()=>load();$('cursor').oninput=e=>draw(Number(e.target.value));
fetch('/api/runs').then(r=>r.json()).then(ids=>{opt('runs',ids);return load()}).catch(e=>$('source').textContent=e.message);
