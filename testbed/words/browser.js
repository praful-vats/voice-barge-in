async function capture(mode) {
  const sleep=ms=>new Promise(resolve=>setTimeout(resolve,ms));
  const ctx=new AudioContext({sampleRate:48000});
  const a=new RTCPeerConnection({iceServers:[]}),b=new RTCPeerConnection({iceServers:[]});
  const server=a.createDataChannel("word-receipts");
  const journal=[],gates=[],blocks=[],seen=new Set();
  let channel,gate,early=false,guarded=false;
  server.onmessage=ev=>{
    const record=JSON.parse(ev.data);
    seen.add(record.tag);early=early||record.tag===0;
    guarded=[0,1,2,3,4].every(tag=>seen.has(tag));
    journal.push({...record,received_ms:performance.now(),early,guarded});
  };
  b.ondatachannel=ev=>{channel=ev.channel;};
  async function gather(pc) {
    if(pc.iceGatheringState==="complete")return;
    await new Promise((resolve,reject)=>{
      const timer=setTimeout(()=>reject(Error("ICE timeout")),8000);
      pc.onicegatheringstatechange=()=>{if(pc.iceGatheringState==="complete"){clearTimeout(timer);resolve();}};
    });
  }
  try {
    await ctx.resume();
    await Promise.all([ctx.audioWorklet.addModule("/gate.js"),ctx.audioWorklet.addModule("/probe.js")]);
    const payload=await ctx.decodeAudioData(await (await fetch("/stimulus.wav")).arrayBuffer());
    const dest=ctx.createMediaStreamDestination(), back=ctx.createMediaStreamDestination();
    const source=ctx.createBufferSource();source.buffer=payload;source.connect(dest);
    a.addTrack(dest.stream.getAudioTracks()[0],dest.stream);
    b.addTrack(back.stream.getAudioTracks()[0],back.stream);
    const ret=ctx.createOscillator(),gain=ctx.createGain();gain.gain.value=.05;
    ret.connect(gain).connect(back);ret.start();
    b.ontrack=ev=>{
      const track=new MediaStream([ev.track]);
      const playback=document.createElement("audio");playback.srcObject=track;playback.muted=true;playback.play();
      const input=ctx.createMediaStreamSource(track);
      gate=new AudioWorkletNode(ctx,"word-gate",{processorOptions:{mode}});
      gate.port.onmessage=ev=>gates.push(ev.data);
      const observer=new AudioWorkletNode(ctx,"probe"),recorder=new AudioWorkletNode(ctx,"probe"),silent=ctx.createGain();
      silent.gain.value=0;input.connect(gate);
      gate.connect(observer).connect(silent);gate.connect(recorder).connect(silent);silent.connect(ctx.destination);
      recorder.port.onmessage=ev=>{if(ev.data.pcm)blocks.push(ev.data.pcm);};
      const counts=[0,0,0,0,0],sent=new Set();
      observer.port.onmessage=ev=>{
        const x=ev.data.pcm;if(!x)return;
        [4100,4550,5000,5450,5900].forEach((f,k)=>{
          let v=0,w=0;const c=2*Math.cos(2*Math.PI*f/ctx.sampleRate);
          for(const s of x){const q=s+c*v-w;w=v;v=q;}
          if((v*v+w*w-c*v*w)/(x.length*x.length)>.0006)counts[k]++;
          if(counts[k]>=2 && !sent.has(k) && channel?.readyState==="open"){
            channel.send(JSON.stringify({tag:k,graph_frame:ev.data.end}));
            sent.add(k);
          }
        });
      };
    };
    await a.setLocalDescription(await a.createOffer());await gather(a);
    await b.setRemoteDescription(a.localDescription);await b.setLocalDescription(await b.createAnswer());await gather(b);
    await a.setRemoteDescription(b.localDescription);
    for(let i=0;i<150&&channel?.readyState!=="open";i++)await sleep(40);
    if(channel?.readyState!=="open"||!gate)throw Error("Media/control connection incomplete");
    source.start(ctx.currentTime+.15);await sleep(2000);
    const stats=[];
    for(const [side,pc] of [["sender",a],["receiver",b]])for(const item of (await pc.getStats()).values())
      if(item.type==="inbound-rtp")stats.push({side,packets:item.packetsReceived,bytes:item.bytesReceived});
    if(!["sender","receiver"].every(side=>stats.some(s=>s.side===side&&s.bytes>0))||!blocks.length)throw Error("Missing recorded duplex media");
    const pcm=new Int16Array(blocks.length*960);
    blocks.forEach((x,j)=>x.forEach((v,i)=>pcm[j*960+i]=Math.round(32767*Math.max(-1,Math.min(1,v)))));
    const bytes=new Uint8Array(pcm.buffer);let bits="";
    for(let i=0;i<bytes.length;i+=8192)bits+=String.fromCharCode(...bytes.subarray(i,i+8192));
    return {pcm:btoa(bits),early,guarded,journal,gates,stats,rate:ctx.sampleRate,browser:navigator.userAgent};
  } finally {a.close();b.close();await ctx.close();}
}
