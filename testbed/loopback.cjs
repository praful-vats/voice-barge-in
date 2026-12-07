/* Two private loopback UDP sockets, scoped to the two signaled ICE endpoints. */
const dgram=require('node:dgram');
const {performance}=require('node:perf_hooks');
async function createBridge(upMs,downMs){
  if(![upMs,downMs].every(n=>Number.isInteger(n)&&n>=0&&n<=1000))throw Error('Invalid hold');
  const localIPs=new Set(['127.0.0.1',...Object.values(require('node:os').networkInterfaces()).flat().filter(i=>i.family==='IPv4').map(i=>i.address)]);
  const endpoints={},legs={},samples={client:[],server:[]};
  const sockets={client:dgram.createSocket('udp4'),server:dgram.createSocket('udp4')};
  let closed=false;
  for(const role of ['server','client']){
    const sock=sockets[role];
    await new Promise((resolve,reject)=>{sock.once('error',reject);sock.bind(0,'0.0.0.0',resolve)});
    legs[role]=sock.address().port;
    sock.on('message',(packet,from)=>{
      const other=role==='server'?'client':'server';
      if(!endpoints[role]||!endpoints[other]||from.address!==endpoints[role].ip||from.port!==endpoints[role].port)return;
      const start=performance.now();
      setTimeout(()=>{
        if(closed)return;
        sockets[other].send(packet,endpoints[other].port,endpoints[other].ip,err=>{
          if(!err)samples[role].push(performance.now()-start);
        });
      },role==='client'?upMs:downMs);
    });
  }
  function rewrite(role,sdp){
    const lines=sdp.split('\r\n'),candidates=lines.filter(l=>l.startsWith('a=candidate:'));
    const selected=candidates.find(l=>{const f=l.split(' ');return f[2].toLowerCase()==='udp'&&localIPs.has(f[4])&&f[7]==='host'});
    if(!selected)throw Error('No loopback UDP host candidate; enable loopback ICE and disable mDNS masking for this local test.');
    const fields=selected.split(' ');endpoints[role]={port:Number(fields[5]),ip:fields[4]};
    fields[5]=String(legs[role==='client'?'server':'client']);
    return lines.filter(l=>!l.startsWith('a=candidate:')||l===selected).map(l=>l===selected?fields.join(' '):l).join('\r\n');
  }
  return {rewrite,report(){return {requested_ms:{client:upMs,server:downMs},socket_ports:legs,forwarded_hold_samples_ms:samples};},close(){closed=true;Object.values(sockets).forEach(s=>s.close());}};
}
module.exports={createBridge};
