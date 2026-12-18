import re,glob,json
import cmudict
def load():
    U=[]
    for f in sorted(glob.glob('src/u?.txt')):
        for ln in open(f,encoding='utf8'):
            ln=ln.rstrip('\n')
            if not ln:continue
            k,_,r=ln.partition(' ');f_=lambda s:[x.strip() for x in s.split('|')]
            if k=='#':a=f_(r);u=dict(n=int(a[0]),en=a[1],vi=a[2],ic=a[3],goals=[],groups=[],chips=[],pats=[]);U.append(u);m=None
            elif k=='>':u['goals']=[x.strip() for x in r.split(';')]
            elif k=='==':u['groups'].append([r,[]]);m=u['groups'][-1][1]
            elif k=='--':u['chips'].append([r,[]]);m=u['chips'][-1][1]
            elif k=='**':a=f_(r);u['pats'].append(dict(t=a[0],f=a[1],n=a[2],r=[]));m=u['pats'][-1]['r']
            elif k=='@@':u['dlg']=[r,[]];m=u['dlg'][1]
            elif k=='~~':a=f_(r);u['pr']=[a[0],a[1],[]];m=u['pr'][2]
            else:m.append(f_(ln))
    N=[];u=None
    for f in sorted(glob.glob('src/n?.txt')):
        for ln in open(f,encoding='utf8'):
            ln=ln.rstrip('\n')
            if not ln:continue
            k,_,r=ln.partition(' ');f_=lambda s:[x.strip() for x in s.split('|')]
            if k=='#':a=f_(r);u=dict(n=int(a[0]),en=a[1],vi=a[2],ic=a[3],goals=[],sc=[],chips=[]);N.append(u)
            elif k=='>':u['goals']=[x.strip() for x in r.split(';')]
            elif k=='=':u['sc'].append(dict(t=r,w=[],r=[]));m=u['sc'][-1]['w']
            elif k=='?':a=f_(r);c=u['sc'][-1];c['q'],c['a']=a[0],a[1];c['note']=a[2] if len(a)>2 else '';m=c['r']
            elif k=='@':c=u['sc'][-1];c['dlg']=[r,[]];m=c['dlg'][1]
            elif k=='--':u['chips'].append([r,[]]);m=u['chips'][-1][1]
            elif k=='@@':u['dlg']=[r,[]];m=u['dlg'][1]
            elif k=='~~':a=f_(r);u['pr']=[a[0],a[1],[]];m=u['pr'][2]
            else:m.append(f_(ln))
    D_={u['n']:u for u in N};O={u['n']:u for u in U}
    for u in N:u.setdefault('pr',O[u['n']]['pr'])
    X={};k=None
    for ln in open('src/x1.txt',encoding='utf8'):
        ln=ln.rstrip('\n')
        if not ln:continue
        k,_,r=ln.partition(' ')
        if k=='#':x=X[int(r)]=dict(sc=[]);continue
        if k=='>':D_[[*X][-1]]['goals']+=[z.strip() for z in r.split(';')]
        elif k=='=':x['sc'].append(dict(t=r,w=[],r=[]));m=x['sc'][-1]['w']
        elif k=='?':a=f_(r);c=x['sc'][-1];c['q'],c['a']=a[0],a[1];c['note']=a[2] if len(a)>2 else '';m=c['r']
        elif k=='@':c=x['sc'][-1];c['dlg']=[r,[]];m=c['dlg'][1]
        elif k=='@@':x['dlg']=[r,[]];m=x['dlg'][1]
        else:m.append(f_(ln))
    BO={'fall down','twist your ankle','vitamins','cut yourself','easy to talk to','get along','action movie','storm','polluted'}
    nz=lambda t:re.sub(r'^(a|an|the) ','',t.lower())
    for n,x in X.items():
        u=D_[n];u['sc']+=x['sc'];u['dlg1']=u['dlg'];u['dlg']=x['dlg']
        mw={nz(w[0]) for c in u['sc'] for w in c['w']}
        for g in u['chips']:g[1]=[w for w in g[1] if nz(w[0]) not in mw|BO]
        u['chips']=[g for g in u['chips'] if g[1]]
    return [D_.get(u['n'],u) for u in U]
def emojis(u):return [w[2] for g in u.get('groups',[]) for w in g[1]]+[w[2] for c in u.get('sc',[]) for w in c['w']]
def plain(t):return t.replace('[','').replace(']','')
def texts(u):
    o=[]
    for g in u.get('groups',[]):
        for w in g[1]:o+=[(w[0],'f'),(w[5],'f')]
    for c in u.get('sc',[]):
        o+=[(w[0],'f') for w in c['w']]
        for r in c['r']:o+=[(plain(r[0]),'m'),(plain(r[2]),'f')]
        o+=[(r[1],'f' if r[0]=='A' else 'm') for r in c['dlg'][1]]
    for g in u['chips']:o+=[(w[0],'f') for w in g[1]]
    for p in u.get('pats',[]):o+=[(r[0],'f') for r in p['r']]
    if 'dlg1' in u:o+=[(r[1],'f' if r[0]=='A' else 'm') for r in u['dlg1'][1]]
    o+=[(r[1],'f' if r[0]=='A' else 'm') for r in u['dlg'][1]]+[(r[0],'f') for r in u['pr'][2]]
    return o
V='AA AE AH AO AW AY EH ER EY IH IY OW OY UH UW'.split()
MP=dict(AA='ɑː',AE='æ',AO='ɔː',AW='aʊ',AY='aɪ',EH='e',EY='eɪ',IH='ɪ',OW='oʊ',OY='ɔɪ',UH='ʊ',UW='uː',CH='tʃ',DH='ð',HH='h',JH='dʒ',NG='ŋ',SH='ʃ',TH='θ',Y='j',ZH='ʒ',G='ɡ')
ON={tuple(x.split()) for x in 'P R|P L|B R|B L|T R|D R|K R|K L|G R|G L|F R|F L|TH R|SH R|S P|S T|S K|S M|S N|S L|S W|S P R|S P L|S T R|S K R|S K W|K W|T W|P Y|B Y|F Y|K Y|M Y|HH Y|V Y'.split('|')}
D=cmudict.dict()
OV=dict(line.split(' ',1) for line in '''blond blɑːnd
windsurf ˈwɪndsɝːf
heart-shaped ˈhɑːrt ʃeɪpt
star-shaped ˈstɑːr ʃeɪpt
stomachache ˈstʌməkeɪk
windsurfing ˈwɪndsɝːfɪŋ
rollerblading ˈroʊlərbleɪdɪŋ
comfortable ˈkʌmftərbəl
vegetables ˈvedʒtəbəlz
the ðə
a ə
an ən
and ən
to tə
of əv
for fər
at ət
or ər
mp3 ˌempiːˈθriː
tv ˌtiːˈviː
t-shirt ˈtiːʃɝːt
easygoing ˌiːziˈɡoʊɪŋ
windbreaker ˈwɪndbreɪkər
hardworking ˌhɑːrdˈwɝːkɪŋ
sunburn ˈsʌnbɝːn
nightclubs ˈnaɪtklʌbz
snowball ˈsnoʊbɔːl
snowy ˈsnoʊi
footbridge ˈfʊtbrɪdʒ
doorknob ˈdɔːrnɑːb
bookcase ˈbʊkkeɪs
bookshelf ˈbʊkʃelf
newsstand ˈnuːzstænd
backpack ˈbækpæk
nightlife ˈnaɪtlaɪf
stationery ˈsteɪʃəneri
salesperson ˈseɪlzpɝːsən
salespeople ˈseɪlzpiːpəl
businessperson ˈbɪznəspɝːsən
mattress ˈmætrəs
refrigerator rɪˈfrɪdʒəreɪtər
jewelry ˈdʒuːəlri
interesting ˈɪntrəstɪŋ
temperature ˈtemprətʃər
live lɪv
read riːd
your jər
you juː
twins twɪnz
smartphone ˈsmɑːrtfoʊn
checked tʃekt
striped straɪpt
appetizer ˈæpɪtaɪzər
bedside ˈbedsaɪd
stir-fry ˈstɝː fraɪ
part-time ˌpɑːrt ˈtaɪm
good-looking ˌɡʊd ˈlʊkɪŋ
shoulder-length ˈʃoʊldər leŋθ
well-paid ˌwel ˈpeɪd
left-handed ˌleft ˈhændɪd
cheap-looking ˈtʃiːp lʊkɪŋ
fast-moving ˌfæst ˈmuːvɪŋ
great-grandfather ˌɡreɪt ˈɡrænfɑːðər
mother-in-law ˈmʌðər ɪn lɔː
thirty-first ˌθɝːti ˈfɝːst
address əˈdres
thirteenth ˌθɝːˈtiːnθ
you're jər
her hər
perfect ˈpɝːfɪkt
into ˈɪntə
around əˈraʊnd
garage ɡəˈrɑːʒ
career kəˈrɪr
terrific təˈrɪfɪk
parrot ˈpærət
narrow ˈnæroʊ
initials ɪˈnɪʃəlz
bathtub ˈbæθtʌb
radio ˈreɪdioʊ
video ˈvɪdioʊ
library ˈlaɪbreri
company ˈkʌmpəni
graduate ˈɡrædʒueɪt
bedroom ˈbedruːm
bathroom ˈbæθruːm
passport ˈpæspɔːrt
downtown ˌdaʊnˈtaʊn
sightseeing ˈsaɪtsiːɪŋ
arrive əˈraɪv
tuition tuˈɪʃən
awesome ˈɔːsəm
awful ˈɔːfəl
boss bɔːs
coffee ˈkɔːfi
incredible ɪnˈkredəbəl
humid ˈhjuːmɪd
grandparents ˈɡrænperənts
museum mjuˈziːəm
hospital ˈhɑːspɪtəl
electrician ɪˌlekˈtrɪʃən'''.split('\n'))
miss=set()
def w(x):
    x=x.lower()
    if x in OV:return OV[x]
    if x not in D:
        if x.endswith("'s") and x[:-2] in D:return w(x[:-2])+('s' if D[x[:-2]][0][-1] in('P','T','K','F','TH') else 'z')
        miss.add(x);return None
    ph=D[x][0];vs=[i for i,p in enumerate(ph) if p[:2] in V];o=[]
    for i,p in enumerate(ph):
        b,s=p[:2],p[-1]
        if b in V:
            o.append({'AH':'ə' if s=='0' else 'ʌ','ER':'ər' if s=='0' else 'ɝː','IY':'i' if s=='0' else 'iː'}.get(b) or MP[b])
        else:o.append(MP.get(p,p.lower()))
    if len(vs)>1:
        for q,i in reversed(list(enumerate(vs))):
            s=ph[i][-1]
            if s=='0':continue
            lo=0 if q==0 else vs[q-1]+1;j=i
            if q==0:j=0
            else:
                while j>lo and (j-1==i-1 and ph[j-1]!='NG' or tuple(ph[j-1:i]) in ON):j-=1
            o.insert(j,'ˈ' if s=='1' else 'ˌ')
    r=''.join(o);i=r.find('ˈ');return r if i<0 else r[:i+1]+r[i+1:].replace('ˌ','').replace('ˈ','')
def ipa(t):
    t=re.sub(r'[.?!,]','',t).strip()
    ws=t.split()
    if len(ws)>4 or re.search(r'\d',t) and 'MP3' not in t:return ''
    z=[w(x) for x in ws]
    return '' if None in z else '/'+' '.join(z)+'/'
if __name__=='__main__':
    for u in load():
        if 'sc' not in u:continue
        for c in u['sc']:
            sl=lambda t:re.findall(r'\[(.*?)\]',t);fx=lambda t:re.sub(r'\[.*?\]','_',t)
            assert len(c['w'])==4==len(c['r']),(u['n'],c['t'])
            assert len({fx(r[0]) for r in c['r']})==1 and len({fx(r[2]) for r in c['r']})==1,(c['t'],[fx(r[2]) for r in c['r']])
            for x_,r in zip(c['w'],c['r']):assert x_[0].lower() in [z.lower() for z in sl(r[2])],(x_[0],r)
            print(u['n'],c['t'],[x_[0]+ipa(x_[0]) for x_ in c['w']],fx(c['r'][0][0]),'|',fx(c['r'][0][2]))
        for g in u['chips']:[ipa(x_[0]) for x_ in g[1]]
    print('thiếu ipa',miss)
