const sleep=ms=>new Promise(r=>setTimeout(r,ms));
const pilots=[720,1040,1440,1880];
function marker(pcm,rate){
  let best=-1,power=.0003;
  for(const [idx,f] of pilots.entries()){
    let q1=0,q2=0;
    const coeff=2*Math.cos(2*Math.PI*f/rate);
    for(const value of pcm){const q=value+coeff*q1-q2;q2=q1;q1=q;}
    const p=(q1*q1+q2*q2-coeff*q1*q2)/(pcm.length**2);
    if(p>power){power=p;best=idx;}
  }
  return best;
}
async function signal(ctx,name){
  const response=await fetch(name+'.wav');if(!response.ok)throw Error('Missing fixture '+name);
  const buf=await ctx.decodeAudioData(await response.arrayBuffer());
  const dest=ctx.createMediaStreamDestination();
  return {stream:dest.stream,play(){const source=ctx.createBufferSource();source.buffer=buf;source.connect(dest);source.start(ctx.currentTime+.07);}};
}
async function gather(pc){
  if(pc.iceGatheringState==='complete')return;
  await new Promise((resolve,reject)=>{
    const timer=setTimeout(()=>reject(Error('ICE gathering timeout')),8000);
    pc.addEventListener('icegatheringstatechange',()=>{if(pc.iceGatheringState==='complete'){clearTimeout(timer);resolve();}});
  });
}
async function trial({delay=0, mic=false}={}){
  const ctx=new AudioContext({sampleRate:48000});
  await ctx.resume();await ctx.audioWorklet.addModule('probe.js');
  const client=new RTCPeerConnection({iceServers:[]}),server=new RTCPeerConnection({iceServers:[]});
  const uplink=await signal(ctx,'user');
  const down=await signal(ctx,'agent');
  const micStream=mic?await navigator.mediaDevices.getUserMedia({audio:true}):null;
  const upStream=micStream||uplink.stream;
  const referenceBlocks=[];const entries=[],blocks=[],acknowledged=new Set(),effects=[];let effectChain=Promise.resolve();
  function effect(e){if(window.effectEvent)effectChain=effectChain.then(async()=>{const audit=await window.effectEvent(e);effects.push({ms:now(),event:e,audit});});}
  const time=performance.now(), now=()=>performance.now()-time;
  const log=(kind,data={})=>entries.push({id:entries.length,ms:now(),kind,...data});
  client.addTrack(upStream.getAudioTracks()[0],upStream);server.addTrack(down.stream.getAudioTracks()[0],down.stream);
  let rpc, remoteProbe, run=0,issued=false;
  const control=server.createDataChannel('control');
  server.ondatachannel=()=>{};
  client.ondatachannel=e=>{rpc=e.channel;rpc.onmessage=e=>{if(e.data==='cancel'){log('cancel_received');remoteProbe.port.postMessage('mute');}};};
  control.onmessage=e=>{const msg=JSON.parse(e.data);log('ack_received',msg);if(!acknowledged.has(msg.marker))effect({kind:'marker',marker:msg.marker});acknowledged.add(msg.marker);};
  function attach(ev,isDown){
    const track=new MediaStream([ev.track]);
    const sink=document.createElement('audio');sink.srcObject=track;sink.autoplay=true;sink.muted=true;document.body.append(sink);sink.play().catch(err=>log('media_error',{error:String(err)}));
    const input=ctx.createMediaStreamSource(track),node=new AudioWorkletNode(ctx,'probe');
    const output=ctx.createGain();output.gain.value=mic && isDown?1:0;
        input.connect(node);
    if(isDown){
      const reference=new AudioWorkletNode(ctx,'probe');
      node.connect(reference).connect(output);
      reference.port.onmessage=e=>{if(e.data.kind==='pcm')referenceBlocks.push(e.data.pcm);};
    }else node.connect(output);
    output.connect(ctx.destination);
    if(isDown)remoteProbe=node;
    node.port.onmessage=e=>{
      const d=e.data;
      if(d.kind==='gate'){log('gate_applied',{frame:d.sample});return;}
      const samples=d.pcm;
      let energy=0;for(const s of samples)energy+=s*s;
      const rms=Math.sqrt(energy/samples.length);
      if(isDown){
        // Short qualification window detects a named acoustic marker only.
        const k=marker(samples,ctx.sampleRate);
        blocks.push({end:d.end,meanSquare:energy/samples.length,marker:k});
        log('graph_block',{frame:d.end,rms,marker:k});
        if(k>=0 && rpc?.readyState==='open'&&!acknowledged.has(k))rpc.send(JSON.stringify({marker:k,boundary:'pre-sink graph',frame:d.end}));
      }else{
        run=rms>.02?run+1:0;
        log('mic_block',{frame:d.end,rms,run});
        if(run>=6&&!issued&&control.readyState==='open'){
          issued=true;log('controller_stop',{voiced_blocks:run});
          setTimeout(()=>{if(control.readyState==='open'){log('cancel_sent');effect({kind:'cancel'});control.send('cancel');}},delay);
        }
      }
    };
  }
  client.ontrack=e=>attach(e,true);server.ontrack=e=>attach(e,false);
  try{
    await server.setLocalDescription(await server.createOffer({offerToReceiveAudio:true}));
    await gather(server);await client.setRemoteDescription({type:'offer',sdp:window.routeSdp?await window.routeSdp('server',server.localDescription.sdp):server.localDescription.sdp});
    await client.setLocalDescription(await client.createAnswer());await gather(client);
    await server.setRemoteDescription({type:'answer',sdp:window.routeSdp?await window.routeSdp('client',client.localDescription.sdp):client.localDescription.sdp});
    for(let i=0;i<100 && (control.readyState!=='open'||rpc?.readyState!=='open');i++)await sleep(60);
    if(control.readyState!=='open'||rpc?.readyState!=='open')throw Error('No connected data channel: '+JSON.stringify([server,client].map(pc=>[pc.iceConnectionState,pc.connectionState,(pc.localDescription.sdp.match(/a=candidate:/g)||[]).length])));
    log('begin',{configured_control_hold_ms:delay});down.play();if(!mic)uplink.play();
    await sleep(2350);
    const stats=[];
    for(const [role,peer] of [['client',client],['server',server]])for(const s of (await peer.getStats()).values()){
      if(s.type==='inbound-rtp'||s.type==='outbound-rtp'||(s.type==='candidate-pair'&&s.state==='succeeded')){
        const row={role};for(const k of ['type','kind','packetsReceived','packetsSent','bytesReceived','bytesSent','jitter','jitterBufferDelay','jitterBufferEmittedCount','currentRoundTripTime','state'])if(s[k]!==undefined)row[k]=s[k];
        stats.push(row);
      }
    }
    await effectChain;const pcm=Int16Array.from(referenceBlocks.flatMap(b=>Array.from(b)),s=>Math.round(Math.max(-1,Math.min(1,s))*32767));const bytes=new Uint8Array(pcm.buffer);let binary='';for(let i=0;i<bytes.length;i+=8192)binary+=String.fromCharCode(...bytes.subarray(i,i+8192));return {reference_pcm:btoa(binary),tool_audit:effects.at(-1)?.audit||null,effect_history:effects,scripted_text:'we see you now',source:'measured-webrtc-loopback',sample_rate:ctx.sampleRate,events:entries,stats,blocks,
            acknowledged_markers:[...acknowledged].sort(),text_prefix:null,fixture:'local formant speech with spectral landmarks; marker receipt does not certify a complete spoken word',
            boundary:'worklet before gain/sink; physical playout unmeasured',browser:navigator.userAgent};
  }finally{client.close();server.close();micStream?.getTracks().forEach(t=>t.stop());await ctx.close();}
}
window.trial=trial;
document.querySelector('#start').onclick=async()=>{const status=document.querySelector('#status');try{status.textContent='Capturing…';const r=await trial({mic:document.querySelector('#source').value==='mic'});status.textContent=JSON.stringify({stats:r.stats,markers:r.acknowledged_markers},null,2);}catch(e){status.textContent=String(e);}};
