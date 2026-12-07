class Gate extends AudioWorkletProcessor {
  constructor(options) {
    super();
    this.mode=options.processorOptions.mode;
    this.first=null;
    this.previous=true;
  }
  process(inputs,outputs) {
    const x=inputs[0][0],out=outputs[0][0];
    for(let i=0;i<out.length;i++){
      const s=x?.[i]||0;
      if(this.first===null && Math.abs(s)>.075){
        this.first=currentFrame+i;
        this.port.postMessage({kind:"trigger",frame:this.first});
      }
      const t=this.first===null ? -1 : (currentFrame+i-this.first)/sampleRate;
      const muted=(this.mode==="before"&&t>=.165)||(this.mode==="mid"&&t>=.446)||
        (this.mode==="hole"&&t>=.325&&t<.445)||(this.mode==="fence-loss"&&t>=.692);
      if(this.previous===muted){
        this.port.postMessage({kind:"gate",frame:currentFrame+i,muted});
        this.previous=!muted;
      }
      out[i]=muted?0:s;
    }
    return true;
  }
}
registerProcessor("word-gate",Gate);
