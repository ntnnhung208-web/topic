import json,re,sys
from data import load,ipa
U=load()
for u in U:
    for g in u.get('groups',[]):
        for w in g[1]:w.append(ipa(w[0]))
    for c in u.get('sc',[]):
        for w in c['w']:w.append(ipa(w[0]))
    for g in u['chips']:
        for w in g[1]:w.append(ipa(w[0]))
css=open('/home/claude/hsk/src/page.html').read();css=css[css.index('<style>')+7:css.index('</style>')]
for a,b in {'#9b4fe8':'var(--g1)','#5a1ba6':'var(--g2)','#6d28b81f':'var(--s1)','#6d28b814':'var(--s1)','#6d28b81c':'var(--s1)','#6d28b84d':'var(--s2)','#6d28b81a':'var(--s1)','#6d28b8':'var(--main)','#d79bff00':'transparent','#d79bff':'var(--k1)','#2c0a5c00':'transparent','#2c0a5c':'var(--k2)','#4a148c':'var(--k3)','#8e3fdc':'var(--k4)','#b98cf030':'var(--s2)'}.items():css=css.replace(a,b)
css=css.replace('--main:var(--main)','--main:#6d28b8')
L='--bg:#fff;--soft:#e9f3fe;--mut:#4d647a;--main:#1667c4;--line:#d3e4f7;--blue:#0c4a94;--bg2:linear-gradient(160deg,#f6fbff 0%,#dcecfd 55%,#bcdbfa 100%);--sh:0 10px 30px #1667c41f,0 2px 6px #1667c414;--p0:linear-gradient(120deg,#b9d9fb,#e9f4ff);--p1:linear-gradient(120deg,#b8e6f0,#e8f9fc);--p2:linear-gradient(120deg,#c9d0fb,#eff1ff);--p3:linear-gradient(120deg,#bfe0f7,#fdf3e4)'
Dk='--bg:#0e1a29;--soft:#1b2f47;--ink:#eaf4ff;--mut:#a9bfd6;--main:#2f7fd8;--line:#2c4664;--blue:#9fd0ff;--card:#16273b;--bg2:linear-gradient(160deg,#0e1a29,#153252);--sh:0 10px 30px #0006;--p0:linear-gradient(120deg,#1d4a7c,#1b3350);--p1:linear-gradient(120deg,#175a6b,#17364a);--p2:linear-gradient(120deg,#333d85,#222c52);--p3:linear-gradient(120deg,#1f5478,#3a3426)'
css+='\n/* Level 1: xanh dương */\n:root{'+L+';--g1:#3b9bf5;--g2:#0f56ad;--s1:#1667c41f;--s2:#1667c440;--k1:#7fd0ff;--k2:#062a5c;--k3:#0b3f86;--k4:#2d8ae6}\n@media(prefers-color-scheme:dark){:root:not([data-theme=light]){'+Dk+'}}\n:root[data-theme=dark]{'+Dk+'}\n'
css+='''
body{font-family:Montserrat,sans-serif}[hidden]{display:none!important}
.en{font-weight:600;font-size:max(20px,calc(2*var(--u)));line-height:1.3;display:inline-block;text-wrap:balance}.ip{font:500 max(16px,calc(1.45*var(--u)))/1.35 "Noto Sans","Segoe UI",system-ui,sans-serif;color:var(--t2)}
.vi{text-wrap:balance}
.lv{font-weight:600;color:var(--mut);font-size:16px;white-space:nowrap;padding:0 6px}header .onn{background:var(--soft)}
.cover .g{align-content:center;font-size:calc(17*var(--u));font-weight:800;background-image:none;border-width:0}.cover .g small{font-size:calc(3.4*var(--u));font-weight:700;line-height:1;color:#fff}.cover .z{font-weight:600}
.home .hu{display:grid;grid-template-columns:repeat(6,1fr);gap:calc(1.2*var(--u));flex:1;align-content:center}
.hu button{background:var(--card);box-shadow:var(--sh);border-radius:20px;padding:calc(1.1*var(--u));display:flex;flex-direction:column;gap:calc(.6*var(--u));align-items:flex-start;height:100%;transition:transform .18s}.hu button:hover{transform:translateY(-3px)}.hu .ic{width:max(40px,calc(4.4*var(--u)))}.hu>button>span{display:grid;gap:2px;width:100%}
.hu small{color:var(--main);font-weight:700;font-size:max(14px,calc(1.1*var(--u)))}:root[data-theme=dark] .hu small{color:var(--blue)}.hu b{font-size:max(16px,calc(1.45*var(--u)));line-height:1.2;text-wrap:balance}.hu .vi{font-size:max(14.5px,calc(1.15*var(--u)));line-height:1.3}
.o{grid-template-columns:max(20px,calc(1.7*var(--u))) max(38px,calc(3.8*var(--u))) 1fr}.o .tx{display:grid}.o .en{font-size:max(18px,calc(1.75*var(--u)));line-height:1.2}.o .vi{font-size:max(15px,calc(1.25*var(--u)))}.o{padding-block:calc(.6*var(--u))}
.w .wd{font-size:calc(4.6*var(--u));font-weight:800;line-height:1.08;color:var(--blue);border-radius:14px;padding:4px 8px;margin-left:-8px;text-align:left;overflow-wrap:normal}.w .wd.l3{font-size:calc(3.8*var(--u))}.w .wd.l4{font-size:calc(3.1*var(--u))}.w .bub{width:calc(10.5*var(--u))}
.w .ln{border-radius:12px;width:100%}.w .ip{font-size:max(20px,calc(2.2*var(--u)))}.w .mn{color:var(--ink)}.w .tip{grid-template-columns:max(84px,calc(7.4*var(--u))) 1fr}.w .ex .en{font-size:max(20px,calc(1.95*var(--u)))}
.c{display:flex;flex-direction:column;justify-content:center;gap:3px;min-height:calc(7.4*var(--u))}.c .en{font-size:max(18px,calc(1.8*var(--u)))}.c .ip{font-size:max(14.5px,calc(1.2*var(--u)))}.c .vi{font-size:max(15.5px,calc(1.35*var(--u)))}.ch.one .en{font-size:max(22px,calc(2.5*var(--u)))}.ch.one .vi{font-size:max(17px,calc(1.6*var(--u)))}
.fm{display:block;background:linear-gradient(135deg,var(--g1),var(--g2));color:#fff;font-size:max(20px,calc(2.3*var(--u)));font-weight:700;border-radius:20px;padding:calc(1.5*var(--u)) calc(2.2*var(--u));box-shadow:0 10px 22px var(--s2);line-height:1.35;text-wrap:balance}
.r .en{font-size:max(20px,calc(2.1*var(--u)))}.r .vi{color:var(--mut)}.l .en{font-size:max(19px,calc(1.95*var(--u)))}
.hd2{display:flex;align-items:center;gap:18px;flex-wrap:wrap}.sub2{color:var(--mut);font-size:max(16px,calc(1.4*var(--u)))}
.prs .pr{display:contents}.pr>h2{font-size:max(24px,calc(2.9*var(--u)));line-height:1.15;font-weight:800;color:var(--blue)}.pr>.sub{font-size:max(16px,calc(1.45*var(--u)));color:var(--mut)}
.gap{font-size:max(22px,calc(2.3*var(--u)));font-weight:600;line-height:1.5;text-wrap:balance}.gap u{text-decoration:none;border-bottom:3px solid var(--main)}
.slot button,.tl button{font-size:max(19px,calc(1.8*var(--u)));font-weight:600;min-height:52px;min-width:48px}.slot{min-height:76px}#pi{font-family:Montserrat,sans-serif}
.res .en{font-size:max(22px,calc(2.1*var(--u)))}.yes .en,.no .en{color:#14202b}
@media(max-width:1180px) and (min-width:761px){.home .hu{grid-template-columns:repeat(4,1fr)}}
@media(max-width:760px){.home .hu{grid-template-columns:1fr 1fr;gap:10px;align-content:start}.hu button{padding:12px}.w .wd{font-size:34px}.w .wd.l3{font-size:29px}.w .wd.l4{font-size:24px}.w .bub{width:78px}.cover .g{width:132px;font-size:72px;gap:2px}.cover .g small{font-size:19px}.r{gap:4px}.c{min-height:0}.lv{font-size:15px}header .sp{display:block;flex:1}}
.nw{color:var(--mut);font-size:max(14px,calc(1.15*var(--u)));font-weight:600}.w .ln{padding-inline:0}.note,.sub,.say{text-wrap:balance!important}.lv{flex:none}.md h3,.md p{text-wrap:balance}.pe{justify-content:center}
@media(max-width:400px){.c .en{font-size:16.5px}.ch.one .en{font-size:19px}.c{padding-inline:10px}}
@media(max-width:760px){.lv{display:none}.w .wd{font-size:min(34px,9vw)}.w .wd.l3{font-size:min(29px,7.2vw)}.w .wd.l4{font-size:min(24px,5.9vw)}}
.qa{display:grid;grid-template-columns:1fr 1.12fr;gap:calc(1.4*var(--u))}.qa .c{min-height:0;padding:calc(.8*var(--u)) calc(1.5*var(--u))}.qa .en{font-size:max(18px,calc(1.85*var(--u)))}.qa .c i,.ex i{font-style:normal;color:var(--big);font-weight:700}
.bt{display:inline-block;justify-self:start;align-self:start;font-size:max(14px,calc(1.15*var(--u)));font-weight:700;border-radius:99px;padding:.15em .8em;background:#dcebff;color:#0c4a94;margin-bottom:.3em}.bt.b2{background:#ffe6c7;color:#8a4300}.hu .ct{font-weight:600;color:#0c4a94}
@media(min-width:761px){.o5{columns:auto;display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:calc(1*var(--u))}.o5 .og{margin:0}.o5 .og{padding-inline:calc(.9*var(--u))}.o5 .o{grid-template-columns:max(26px,calc(2.6*var(--u))) 1fr;gap:calc(.7*var(--u));padding-inline:0}.o5 .o .en{font-size:max(15px,calc(1.6*var(--u)))}.o5 .o{padding-block:calc(1*var(--u))}.o5 .o>b{display:none}.o5 .og h3{min-height:3.4em}}
.tst{gap:0}.tst .an i{font-style:normal;color:#b85400;font-weight:700}@media(min-width:761px){.tst .q .tap{position:static;grid-area:1/2;font-size:max(16px,calc(1.4*var(--u)))}.tst .q .an{grid-area:1/2}}.tst .q{text-align:left}.tst .q .an{font-size:max(19px,calc(1.95*var(--u)));font-weight:600}
.q1>.c .en{font-size:max(21px,calc(2.3*var(--u)))}
.fm i{font-style:normal;background:#fff;color:#0c4a94;border-radius:10px;padding:0 .4em;font-weight:700;white-space:nowrap}.fm small{display:block;font-size:max(14px,calc(1.2*var(--u)));font-weight:600;opacity:.85;margin-bottom:2px}.qa .fm{font-size:max(18px,calc(1.8*var(--u)));padding:calc(1*var(--u)) calc(1.5*var(--u));line-height:1.5}.f2{background:linear-gradient(135deg,#d97a10,#a65200)!important}
@media(max-width:760px){.qa{grid-template-columns:1fr;gap:8px}.qa:not(.hdq){padding-bottom:8px}}
'''
html=f'''<!DOCTYPE html>
<html lang="vi"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Từ vựng và mẫu câu theo chủ đề</title>
<meta name="description" content="Học từ vựng và mẫu câu tiếng Anh theo 24 chủ đề, có âm thanh và bài tập nghe.">
<meta name="robots" content="noindex"><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Montserrat:wght@500;600;700;800&family=Noto+Sans:wght@500&display=swap">
<style>{css}</style></head><body>
<header id="hd"></header><main id="mn"></main>
<footer hidden><button id="pv">Trước</button><select id="sel" aria-label="Chọn slide"></select><span id="cnt"></span><button id="nx">Tiếp</button></footer>
<script>
'''
ick=json.load(open('icmap.json'));js=open('src/app.js').read()
for a,b in {'/*U*/':json.dumps(U,ensure_ascii=False,separators=(',',':')),'/*IK*/':json.dumps(ick['k'],ensure_ascii=False),'/*IR*/':str(ick['r']),'/*AP*/':'b','/*AJ*/':'audio2.json','/*NA*/':'0' if __import__('os').path.exists('site/audio2.json') else '1'}.items():js=js.replace(a,b)
open('site/index.html','w').write(html+js+'</script></body></html>');print(len(html+js))
