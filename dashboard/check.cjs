const {chromium}=require('playwright'),{spawn}=require('node:child_process'),path=require('node:path');
(async()=>{
  const root=path.resolve(__dirname,'..');
  const proc=spawn(process.env.DCVC_PYTHON||'python',['scripts/workflow.py','dashboard','--port','0'],{cwd:root,windowsHide:true,stdio:['ignore','pipe','inherit']});
  let browser;
  try{
    const url=await new Promise((resolve,reject)=>{proc.stdout.on('data',b=>{const m=String(b).match(/http:\/\/127\.0\.0\.1:\d+/);if(m)resolve(m[0]);});proc.on('error',reject);proc.on('exit',code=>reject(Error('server exited '+code)));});
    browser=await chromium.launch({channel:process.env.BROWSER_CHANNEL||'msedge',headless:true});
    const p=await browser.newPage({viewport:{width:1250,height:860}}),errors=[];
    p.on('pageerror',e=>errors.push(e.message));await p.goto(url);
    await p.waitForSelector('#list button');await p.locator('#list button').nth(2).click();
    const selected=await p.locator('#detail').textContent();if(!selected.includes('"ms"'))throw Error('No linked observation');
    const comp=await p.locator('#runs option').evaluateAll(e=>e.map(x=>x.value).find(x=>x.startsWith('comparison/exploratory')));
    await p.selectOption('#runs',comp);await p.getByText('View sessions').first().click();await p.locator('#cohort button').first().click();
    await p.waitForFunction(()=>document.querySelector('#source').textContent.includes('verified replay'));
    await p.selectOption('#runs','web/validation-0-20-80');await p.waitForSelector('#audioSection:not([hidden])');
    await p.waitForFunction(()=>document.querySelector('#tools').textContent.includes('completed'));
    await p.goto(url+'/words');await p.waitForFunction(()=>document.querySelectorAll('#trial option').length===24);
    const midway=await p.locator('#trial option').evaluateAll(options=>options.find(el=>el.textContent.endsWith('· mid')).value);
    await p.selectOption('#trial',midway);
    await p.waitForFunction(()=>document.querySelector('#result').textContent.includes('Guarded rule: withheld'));
    if(await p.locator('#windows tr').count()===0)throw Error('No measured speech windows');
    const pcm=await p.request.get(await p.locator('#output').getAttribute('src').then(s=>url+s));
    if((await pcm.body()).toString('ascii',0,4)!=='RIFF')throw Error('Missing recorded WAV');
    if(errors.length)throw Error(errors.join('\n'));
    console.log('Browser checks passed: event selection, aggregate→raw session→canonical replay, measured PCM and durable tool journal.');
  }finally{if(browser)await browser.close();proc.kill();}
})().catch(e=>{console.error(e);process.exitCode=1});
