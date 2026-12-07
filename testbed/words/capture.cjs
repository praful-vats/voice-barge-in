const fs=require("node:fs"),path=require("node:path"),http=require("node:http");
const {chromium}=require("playwright");
async function main(){
  const dir=path.resolve(process.argv[2]), plan=JSON.parse(fs.readFileSync(path.join(dir,"plan.json")));
  let stimulus,browser;
  const srv=http.createServer((req,res)=>{
    const paths={"/browser.js":path.join(__dirname,"browser.js"),"/gate.js":path.join(__dirname,"gate.js"),"/probe.js":path.join(__dirname,"../client/probe.js"),"/stimulus.wav":stimulus};
    if(req.url==="/"){res.setHeader("Content-Type","text/html");res.end('<script src="/browser.js"></script>');return;}
    if(!Object.hasOwn(paths,req.url)){res.writeHead(404).end();return;}
    res.setHeader("Cache-Control","no-store");res.setHeader("Content-Type",req.url.endsWith("wav")?"audio/wav":"text/javascript");
    res.end(fs.readFileSync(paths[req.url]));
  });
  await new Promise(r=>srv.listen(0,"127.0.0.1",r));
  try{
    browser=await chromium.launch({channel:process.env.BROWSER_CHANNEL||"msedge",args:["--autoplay-policy=no-user-gesture-required","--allow-loopback-in-peer-connection","--disable-features=WebRtcHideLocalIpsWithMdns"]});
    for(const row of plan.trials){
      const prefix=path.join(dir,row.id);stimulus=prefix+"-in.wav";
      const page=await browser.newPage();
      try{
        await page.goto("http://127.0.0.1:"+srv.address().port);
        const result=await page.evaluate(m=>capture(m),row.condition);
        const pcm=Buffer.from(result.pcm,"base64");delete result.pcm;
        const head=Buffer.from(fs.readFileSync(stimulus).subarray(0,44));
        head.writeUInt32LE(36+pcm.length,4);head.writeUInt32LE(pcm.length,40);
        fs.writeFileSync(prefix+"-out.wav",Buffer.concat([head,pcm]),{flag:"wx"});
        fs.writeFileSync(prefix+".json",JSON.stringify(result),{flag:"wx"});
      }catch(e){
        fs.writeFileSync(prefix+"-failure.json",JSON.stringify({error:String(e)}),{flag:"wx"});
        process.exitCode=1;
      }finally{await page.close();}
    }
  }finally{if(browser)await browser.close();srv.close();}
}
main().catch(e=>{console.error(e);process.exitCode=1;});
