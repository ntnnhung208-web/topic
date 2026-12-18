import json,subprocess,os,sys
from concurrent.futures import ThreadPoolExecutor
d=json.load(open('aud.json'));os.makedirs('mp3',exist_ok=True)
def enc(v):
    o=f"mp3/{v['i']}.mp3";f=f"wav/{v['i']}.wav"
    if os.path.exists(o) and os.path.getmtime(o)>os.path.getmtime(f):return
    subprocess.run(['ffmpeg','-y','-v','error','-i',f,'-af','highpass=f=60,loudnorm=I=-17:TP=-2:LRA=7,adelay=120,apad=pad_dur=0.08','-ar','24000','-ac','1','-b:a','48k','-write_xing','0','-id3v2_version','0',o],check=True)
list(ThreadPoolExecutor(2).map(enc,d.values()))
B={};m={}
for k,v in d.items():
    n=v['n'][0];b=B.setdefault(n,bytearray());x=open(f"mp3/{v['i']}.mp3",'rb').read();m[k]=[n,len(b),len(x)];b+=x
for n,b in B.items():open(f'site/a{n}.mp3','wb').write(b)
json.dump(m,open('site/audio1.json','w'),ensure_ascii=False,separators=(',',':'));print(len(m),sum(map(len,B.values()))/1e6,'MB')
