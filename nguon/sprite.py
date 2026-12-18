import json,re,subprocess,os,base64,regex
from data import load,emojis
from PIL import Image
P='/home/claude/hsk/ic/';c=json.load(open(P+'noto/package/chars.json'));F=json.load(open(P+'iconify-json-fluent-emoji/package/icons.json'));N=json.load(open(P+'noto/package/icons.json'))
cp=lambda e:'-'.join('%x'%ord(x) for x in e if ord(x)!=0xfe0f)
E=[]
for u in load():E+=regex.findall(r'\X',u['ic'])+emojis(u)
E=list(dict.fromkeys(E+['🏆','🔥']))
def get(n):
    for S in(F,N):
        k=n
        while k in S.get('aliases',{}) and k not in S['icons']:k=S['aliases'][k]['parent']
        if k in S['icons']:
            i=S['icons'][k];b=i['body'];pre='x%d'%get.i;get.i+=1
            for d in sorted(set(re.findall(r'id="([^"]+)"',b)),key=len,reverse=True):b=re.sub(r'(id="|#)'+re.escape(d)+r'(?=["\)])',r'\1'+pre+d,b)
            return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {i.get("width",S.get("width",16))} {i.get("height",S.get("height",16))}">{b}</svg>'
    raise KeyError(n)
get.i=0
K=E;R=-(-len(K)//16);Z=160
open('spr.html','w').write(f'<meta charset=utf-8><body style="margin:0;background:transparent;display:grid;grid-template-columns:repeat(16,{Z}px);grid-auto-rows:{Z}px">'+''.join(f'<div style="display:grid;place-items:center"><img width={Z-16} height={Z-16} src="data:image/svg+xml;base64,{base64.b64encode(get(c[cp(k)]).encode()).decode()}"></div>' for k in K))
subprocess.run(['/opt/google/chrome/chrome','--headless','--no-sandbox','--default-background-color=00000000','--virtual-time-budget=8000','--screenshot=spr.png',f'--window-size={Z*16},{Z*R}',f'file://{os.getcwd()}/spr.html'],capture_output=True)
im=Image.open('spr.png').convert('RGBA');print(im.size,R,len(K));im.save('site/icons.webp',quality=84,method=6);print(os.path.getsize('site/icons.webp'))
bg=Image.new('RGB',im.size,'#e8f2ff');bg.paste(im,mask=im);bg.resize((1280,80*R)).save('spr_s.png')
json.dump({'k':K,'r':R},open('icmap.json','w'),ensure_ascii=False)
