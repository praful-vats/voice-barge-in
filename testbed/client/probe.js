class Probe extends AudioWorkletProcessor {
  constructor() {
    super();
    this.open = true;
    this.data = new Float32Array(960);
    this.at = 0;
    this.port.onmessage = e => {
      this.open = e.data !== 'mute';
      this.port.postMessage({kind:'gate', sample:currentFrame, open:this.open});
    };
  }
  process(inputs, outputs) {
    const x = inputs[0][0], out = outputs[0][0];
    if (!out) return true;
    for(let i=0;i<out.length;i++){
      const s = x && this.open ? x[i] : 0;
      out[i]=s;
      this.data[this.at++]=s;
      if(this.at===this.data.length){
        this.port.postMessage({kind:'pcm',end:currentFrame+i+1,pcm:this.data.slice()});
        this.at=0;
      }
    }
    return true;
  }
}
registerProcessor('probe',Probe);
