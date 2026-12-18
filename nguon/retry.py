import json,sys
from tts import *
import sherpa_onnx
W='m/sherpa-onnx-whisper-small.en/'
wr=sherpa_onnx.OfflineRecognizer.from_whisper(encoder=W+'small.en-encoder.int8.onnx',decoder=W+'small.en-decoder.int8.onnx',tokens=W+'small.en-tokens.txt',num_threads=2)
def w(a):
    x=np.concatenate([np.zeros(8000),resample_poly(a,2,3),np.zeros(12000)]).astype(np.float32);s=wr.create_stream();s.accept_waveform(16000,x);wr.decode_stream(s);return s.result.text
NUM={'13':'thirteen','30':'thirty','15':'fifteen','50':'fifty','18':'eighteen','80':'eighty','5th':'fifth','6th':'sixth','12th':'twelfth','13th':'thirteenth','30th':'thirtieth','31st':'thirtyfirst'}
def n2(h):
    h=h.strip().strip('.').lower();return NUM.get(h,nz(h))
S=json.load(open('aud.json'));out=[]
for k,v in S.items():
    if v['ok'] or len(v['t'].split())>3:continue
    t=v['t'];x,_=sf.read(f"wav/{v['i']}.wav",dtype='float32');h=w(x)
    if n2(h)==nz(t) or nz(h).replace('blonde','blond')==nz(t):continue
    best=None
    for sid in(3,2):
        for tx,sp in((t+'.',.8),(t+'.',.95),(t,.85),(t+'!',.9),(t.capitalize()+'.',.85),(t+'?',.85)):
            y=gen(tx,sid,sp);a,b2=asr(y),w(y);r=SequenceMatcher(None,nz(a),nz(t)).ratio()+2*(n2(b2)==nz(t))-.1*(sid!=3)
            if best is None or r>best[0]:best=(r,y,a,b2,sid)
        if best[0]>2.8:break
    out.append((t,'cũ:',h.strip(),'mới:',best[2],best[3].strip(),round(best[0],2),best[4]))
    if best[0]>=2:sf.write(f"wav/{v['i']}.wav",best[1],24000)
print(*out,sep='\n')
