"""Optional local ASR -> OpenAI-compatible chat endpoint -> Piper WAV pipeline.
Install faster-whisper and a local Piper CLI and provision licensed models first.
"""
import argparse,io,json,subprocess,time,urllib.request,wave
from pathlib import Path

def transcribe(wav,model):
    from faster_whisper import WhisperModel
    recognizer=WhisperModel(str(model),device='cpu',compute_type='int8',local_files_only=True)
    parts,_=recognizer.transcribe(str(wav),beam_size=1)
    return ' '.join(s.text.strip() for s in parts).strip()

def complete(text,url,model):
    request=urllib.request.Request(url,data=json.dumps({'model':model,'messages':[{'role':'system','content':'Answer the spoken question in one brief sentence.'},{'role':'user','content':text}],'stream':False}).encode(),headers={'Content-Type':'application/json'})
    with urllib.request.urlopen(request,timeout=60) as response:
        return json.load(response)['choices'][0]['message']['content'].strip()

def run(args):
    t=time.perf_counter;start=t()
    text=transcribe(args.input,args.asr);after_asr=t()
    if not text:raise ValueError('No transcribed speech')
    answer=complete(text,args.endpoint,args.model);after_llm=t()
    args.output.parent.mkdir(parents=True,exist_ok=True)
    if args.output.exists():raise FileExistsError(args.output)
    import tempfile
    with tempfile.TemporaryDirectory() as tmp:
        wav=Path(tmp)/'voice.wav'
        subprocess.run([args.piper,'--model',str(args.voice),'--output_file',str(wav)],input=answer+'\n',encoding='utf-8',check=True,timeout=90)
        with wave.open(str(wav)) as stream:
            if stream.getnframes()<=0:raise ValueError('Empty synthesis')
        with args.output.open('xb') as fp:fp.write(wav.read_bytes())
    print(json.dumps(dict(transcript=text,response=answer,asr_s=after_asr-start,llm_s=after_llm-after_asr,tts_s=t()-after_llm,output=str(args.output))))
if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('input',type=Path);p.add_argument('output',type=Path);p.add_argument('--asr',required=True,type=Path);p.add_argument('--voice',required=True,type=Path);p.add_argument('--model',required=True);p.add_argument('--piper',default='piper');p.add_argument('--endpoint',default='http://127.0.0.1:8080/v1/chat/completions');run(p.parse_args())
