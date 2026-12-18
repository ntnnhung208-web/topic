import json,re,os,sys,time
from difflib import SequenceMatcher
import numpy as np,soundfile as sf,sherpa_onnx
from data import load,texts
M='m/kokoro-multi-lang-v1_0/'
T=sherpa_onnx.OfflineTts(sherpa_onnx.OfflineTtsConfig(model=sherpa_onnx.OfflineTtsModelConfig(kokoro=sherpa_onnx.OfflineTtsKokoroModelConfig(model=M+'model.onnx',voices=M+'voices.bin',tokens=M+'tokens.txt',data_dir=M+'espeak-ng-data',dict_dir=M+'dict',lexicon=M+'lexicon-us-en.txt,'+M+'lexicon-zh.txt'),num_threads=2)))
A='/home/claude/hsk/m/sherpa-onnx-sense-voice-zh-en-ja-ko-yue-2024-07-17/'
R=sherpa_onnx.OfflineRecognizer.from_sense_voice(model=A+'model.int8.onnx',tokens=A+'tokens.txt',num_threads=2,language='en',use_itn=False)
from scipy.signal import resample_poly
def asr(a):
    x=np.concatenate([np.zeros(4800),resample_poly(a,2,3),np.zeros(4800)]).astype(np.float32);s=R.create_stream();s.accept_waveform(16000,x);R.decode_stream(s);return s.result.text
nz=lambda s:re.sub(r"[^a-z0-9]",'',s.lower())
def gen(t,sid,sp):
    a=T.generate(t,sid=sid,speed=sp);x=np.array(a.samples,np.float32);e=np.abs(x);ix=np.where(e>.015*e.max())[0];x=x[max(0,ix[0]-1200):ix[-1]+2400];return x/np.abs(x).max()*.85
def items():
    for u in load():
        for t,v in texts(u):yield u['n'],t,v
def say(t):
    t=t.replace('trang@mail.com','Trang at mail dot com').replace('555-0142','five five five, zero one four two')
    t=t.replace('...','').strip();return t if re.search(r'[.?!]$',t) else t+'.'
def key(t,v):return ('m:' if v=='m' else '')+t
if __name__=='__main__':
    S=json.load(open('aud.json')) if os.path.exists('aud.json') else {};US=set(map(int,sys.argv[2].split(','))) if len(sys.argv)>2 else None;L=[x for x in items() if not US or x[0] in US];t0=time.time()
    for n,t,v in L:
        if len(S)%50==49:json.dump(S,open('aud.json','w'),ensure_ascii=False)
        k=key(t,v)
        if k in S:
            if n not in S[k]['n']:S[k]['n'].append(n)
            continue
        if time.time()-t0>float(sys.argv[1]):break
        sid=16 if v=='m' else 3;best=None
        b=say(t);b0=b.rstrip('.')
        for tx,sp in((b,.9),(b,.8),(b0,.9),(b0+'!' if b.endswith('.') else b,.85),(b,1),(b0+',',.8)):
            x=gen(tx,sid,sp);h=asr(x);r=SequenceMatcher(None,nz(h),nz(t)).ratio()
            if best is None or r>best[0]+.001:best=(r,x,h)
            if r==1:break
        r,x,h=best;ok=r==1
        i=len(S);sf.write(f'wav/{i}.wav',x,24000);S[k]=dict(i=i,n=[n],t=t,v=v,h=h,ok=ok,r=round(r,2),d=len(x)/24000)
    json.dump(S,open('aud.json','w'),ensure_ascii=False);tot=len({key(t,v) for _,t,v in L});print(len(S),'/',tot,'lệch',sum(not x['ok'] for x in S.values()),round(sum(x['d'] for x in S.values())),'s',round(time.time()-t0))
