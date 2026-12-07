const fs=require('node:fs'),http=require('node:http'),path=require('node:path');
const {chromium}=require('playwright');
async function main(){
  const dest=process.argv[2],hold=Number(process.argv[3]||0);
  if(!dest || !Number.isFinite(hold)||hold<0)throw Error('usage: node testbed/run.cjs OUTPUT [control_hold_ms]');
  const files=new Map([['/','index.html'],['/probe.js','probe.js'],['/call.js','call.js'],['/agent.wav','agent.wav'],['/user.wav','user.wav']]);
  const srv=http.createServer((req,res)=>{
    const f=files.get(req.url);
    if(!f){res.writeHead(404).end();return;}
    res.setHeader('Content-Type',f.endsWith('.wav')?'audio/wav':f.endsWith('.js')?'text/javascript':'text/html');res.end(fs.readFileSync(path.join(__dirname,'client',f)));
  });
  await new Promise(r=>srv.listen(0,'127.0.0.1',r));let browser,bridge,worker;
  try{
    browser=await chromium.launch({channel:process.env.BROWSER_CHANNEL||'msedge',headless:true,args:['--autoplay-policy=no-user-gesture-required','--allow-loopback-in-peer-connection','--disable-features=WebRtcHideLocalIpsWithMdns']});
    const page=await browser.newPage();worker=require('./worker.cjs').startJournal(dest+'.journal');await page.exposeFunction('effectEvent',e=>worker.send(e));
    if(process.argv[4]!==undefined){bridge=await require('./loopback.cjs').createBridge(Number(process.argv[4]),Number(process.argv[5]));await page.exposeFunction('routeSdp',bridge.rewrite);}
    await page.goto('http://127.0.0.1:'+srv.address().port);
    const r=await page.evaluate(d=>window.trial({delay:d}),hold);
        if(r.reference_pcm){
      const pcm=Buffer.from(r.reference_pcm,'base64'),header=Buffer.alloc(44);
      header.write('RIFF');header.writeUInt32LE(36+pcm.length,4);header.write('WAVEfmt ',8);header.writeUInt32LE(16,16);header.writeUInt16LE(1,20);header.writeUInt16LE(1,22);header.writeUInt32LE(r.sample_rate,24);header.writeUInt32LE(2*r.sample_rate,28);header.writeUInt16LE(2,32);header.writeUInt16LE(16,34);header.write('data',36);header.writeUInt32LE(pcm.length,40);
      fs.mkdirSync(path.dirname(dest),{recursive:true});const filename=dest.replace(/\.json$/,'.wav');
      fs.writeFileSync(filename,Buffer.concat([header,pcm]),{flag:'wx'});r.reference_file=path.basename(filename);delete r.reference_pcm;
    }
    r.hold_ms=hold;if(bridge)r.transport=bridge.report();
    fs.mkdirSync(path.dirname(dest),{recursive:true});fs.writeFileSync(dest,JSON.stringify(r),{flag:'wx'});
    const received=r.stats.filter(x=>x.type==='inbound-rtp'&&x.bytesReceived>0);
    if(new Set(received.map(s=>s.role)).size!==2||!r.acknowledged_markers.length||!r.events.some(x=>x.kind==='gate_applied'))throw Error('Incomplete duplex/cancel/ACK evidence: '+dest);
    console.log(dest, received.map(x=>[x.role,x.bytesReceived]),r.acknowledged_markers);
  }finally{if(worker)worker.close();if(bridge)bridge.close();if(browser)await browser.close();srv.close();}
}
main().catch(e=>{console.error(e);process.exitCode=1;});
