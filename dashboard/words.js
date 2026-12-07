const get=id=>document.getElementById(id);
function row(node,values){
  const tr=node.insertRow();
  values.forEach(v=>{tr.insertCell().textContent=String(v);});
}
async function display(){
  const response=await fetch("/api/words");
  if(!response.ok)throw Error("Word-study data is unavailable.");
  const data=await response.json(),select=get("trial");
  for(const item of data.trials)select.add(new Option(item.id+" · "+item.label+" · "+item.condition,item.id));
  function draw(){
    const t=data.trials.find(t=>t.id===select.value);
    const url="/api/word-audio?id="+encodeURIComponent(t.id)+"&side=";
    get("input").src=url+"in";get("output").src=url+"out";
    get("result").textContent="Speech reference: "+t.reference.reference+" · Early rule: "+(t.early?"committed":"withheld")+" · Guarded rule: "+(t.guarded?"committed":"withheld");
    const windows=get("windows"),journal=get("journal");windows.replaceChildren();journal.replaceChildren();
    for(const [i,state,c,e] of t.reference.windows||[])row(windows,[i*40+"–"+(i+1)*40,state,c,e]);
    for(const e of t.journal)row(journal,[e.tag===4?"fence":e.tag,e.graph_frame,e.received_ms.toFixed(1),e.early,e.guarded]);
    get("run").textContent="Study "+data.run+" · Input and output audio are aligned independently by a synchronization chirp. Correlation and energy use only the speech band.";
  }
  draw();select.addEventListener("change",draw);
}
display().catch(err=>{get("result").textContent=err.message;});
