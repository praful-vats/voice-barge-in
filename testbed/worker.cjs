const {spawn}=require('node:child_process'), readline=require('node:readline'),path=require('node:path');
function startJournal(directory){
  const p=spawn(process.env.DCVC_PYTHON||'python',[path.join(__dirname,'effect_worker.py'),directory],{stdio:['pipe','pipe','inherit'],windowsHide:true});
  const requests=[];let failure=null;
  function fail(e){failure=e;while(requests.length)requests.shift().reject(e);}
  p.on('error',fail);p.on('exit',code=>fail(Error('Journal exited '+code)));
  readline.createInterface({input:p.stdout}).on('line',line=>{try{requests.shift().resolve(JSON.parse(line))}catch(e){fail(e)}});
  return {send(e){return new Promise((resolve,reject)=>{if(failure){reject(failure);return;}requests.push({resolve,reject});p.stdin.write(JSON.stringify(e)+'\n')})},close(){p.stdin.end()}};
}
module.exports={startJournal};
