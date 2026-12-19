const NOAU=/*NA*/;
{
const U=/*U*/,IK=/*IK*/,IR=/*IR*/,LV=1,LN='Level 1 · Basic';
const $=(s,e=document)=>e.querySelector(s),$$=(s,e=document)=>[...e.querySelectorAll(s)],E=s=>String(s).replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
const A=(t,v)=>`data-a="${E((v=='B'?'m:':'')+t)}"`;
const ic=e=>{const n=IK.indexOf(e);return n<0?'':`<span class="ic" aria-hidden="true" style="background-size:1600% ${IR}00%;background-position:${n%16/15*100}% ${Math.floor(n/16)/(IR-1)*100}%"></span>`};
const seg=s=>[...new Intl.Segmenter('en',{granularity:'grapheme'}).segment(s)].map(x=>x.segment);
const H=t=>E(t).replace(/\[(.*?)\]/g,'<i>$1</i>'),PL=t=>t.replace(/[\[\]]/g,'');
const pg=(a,n)=>{const k=Math.ceil(a.length/n),z=Math.ceil(a.length/k);return Array.from({length:k},(_,i)=>a.slice(i*z,i*z+z))};
const POS={n:'danh từ',v:'động từ',adj:'tính từ',adv:'trạng từ',phr:'cụm từ'};
const S=[];let u0=0,i=0,Q=null,B=1;
const add=(u,t,h,x)=>S.push({u:u.n,b:B,t,h:`<section class="s${x?.c?' '+x.c:''}">${h}</section>`,...x});
for(const u of U){B=1;
 const SC=u.sc;if(SC)u.groups=SC.map(c=>[c.t,c.w.map((w,q)=>[...w.slice(0,5),PL(c.r[q][2]),c.r[q][3],w[5]])]);
 const W=u.groups.flatMap(g=>g[1].map(w=>({g:g[0],w:w[0],pos:w[1],e:w[2],vi:w[3],tip:w[4],ex:w[5],ev:w[6],ipa:w[7]})));u.W=W;
 add(u,'Mở đầu',`<div class="g"><small>Unit</small>${u.n}</div><div><p class="n">${LN}</p><h1>${E(u.en)}</h1><p class="z">${E(u.vi)}</p>${SC?`<p class="n">${W.length} từ chính · ${SC.length} mẫu câu · 2 buổi</p>`:''}<p class="n" style="margin-top:calc(1.6*var(--u))">Học xong unit này, bạn sẽ biết:</p><ul>${u.goals.map(g=>`<li>${E(g)}</li>`).join('')}</ul></div><div class="fl">${seg(u.ic).map(e=>`<span>${ic(e)}</span>`).join('')}</div>`,{c:'cover'});
 let k=0;
 const N5=SC&&SC.length>3,c1=N5?3:2;B=1;
 const tab=(gs,h,al)=>add(u,h,`<h2>${h}: ${gs.length*4} từ theo ${gs.length} nhóm</h2><p class="sub">Xếp theo nhóm nghĩa. Bấm vào từ để nghe, rồi sang slide sau học kỹ từng từ.</p><div class="ov${gs.length>3?' o5':''}" style="--n:${gs.length}">${gs.map((g,gi)=>`<div class="og">${al?`<span class="bt b${gi<c1?1:2}">Buổi ${gi<c1?1:2}</span>`:''}<h3>${E(g[0])}</h3>${g[1].map(w=>`<button class="a o" ${A(w[0])}><b>${++k}</b>${ic(w[2])}<span class="tx"><span class="en">${E(w[0])}</span><span class="vi">${E(w[3])}</span></span></button>`).join('')}</div>`).join('')}</div>`);
 tab(u.groups,'Bảng từ vựng',1);
 const cards=V=>pg(V,2).forEach(p=>add(u,'Từ: '+p.map(x=>x.w).join(' · '),`<h2>${[...new Set(p.map(x=>E(x.g)))].join(' · ')}</h2><div class="ws">${p.map(x=>{const n=W.indexOf(x),m=Math.max(...x.w.split(' ').map(z=>z.length),x.w.length*.62);return `<div class="w"><div class="top" style="background:var(--p${n%4})"><button class="a wd ${m>12?'l4':m>8?'l3':''}" ${A(x.w)}>${E(x.w)}</button><div class="bub">${ic(x.e)}</div></div><div class="bd"><div><span class="nw">Từ ${n+1}/${W.length}</span><button class="a ln" ${A(x.w)}><span class="ip">${E(x.ipa)}</span><span class="meta">${POS[x.pos]}</span></button><p class="mn vi">${E(x.vi)}</p></div><p class="tip"><b>Ghi nhớ</b><span>${E(x.tip)}</span></p><button class="a ex" ${A(x.ex)}><span class="en">${E(x.ex)}</span><br><span class="vi">${E(x.ev)}</span></button></div></div>`}).join('')}</div>`));
 const dlg=(t,d)=>add(u,t+': '+d[0],`<h2>${t}: ${E(d[0])}</h2><div class="hd2"><button class="act" data-all>Nghe cả bài</button><span class="sub2">Hoặc bấm từng câu để nghe và nói theo</span></div><div class="fill" style="gap:calc(.8*var(--u))">${d[1].map(([w,t,v])=>`<button class="a l ${w}" ${A(t,w)}><b>${w}</b><span class="en">${E(t)}</span><span class="vi">${E(v)}</span></button>`).join('')}</div>`);
 const tst=(n,R)=>add(u,`Tự kiểm tra buổi ${n}`,`<h2>Tự kiểm tra buổi ${n}</h2><p class="sub">Nhìn câu tiếng Việt, nói to câu tiếng Anh rồi bấm xem đáp án.</p><div class="fill tst">${R.map(([e,v,m])=>`<button class="a q" data-q ${m?A(PL(e),'B'):A(PL(e))}><span class="qq">${E(v)}</span><span class="tap">Bấm xem đáp án</span><span class="an en">${H(e)}</span></button>`).join('')}</div>`);
 const q3=(c,k)=>{const r=c.r;return[[r[k%4][0],r[k%4][1],1],[r[(k+1)%4][2],r[(k+1)%4][3]]]};
 if(!SC)cards(W);else SC.forEach((c,q)=>{if(q==c1){if(N5)dlg('Hội thoại buổi 1',u.dlg1);tst(1,SC.slice(0,c1).flatMap(q3));B=2;add(u,'Buổi 2: Ôn mẫu câu buổi 1',`<h2>Buổi 2: Ôn mẫu câu buổi 1</h2><p class="sub">Nhìn công thức, tự nói mỗi mẫu 4 câu với 4 từ đã học.</p><div class="fill">${SC.slice(0,c1).map(c=>`<div class="qa hdq"><div class="fm"><small>Hỏi</small>${H(c.q)}</div><div class="fm f2"><small>Đáp</small>${H(c.a)}</div></div>`).join('')}</div>`);if(N5){k=12;tab(u.groups.slice(3),'Từ vựng buổi 2')}}cards(W.slice(q*4,q*4+4));
  add(u,`Mẫu câu ${q+1}: ${c.t}`,`<h2>Mẫu câu ${q+1}: ${E(c.t)}</h2><div class="fill"><div class="qa hdq"><div class="fm"><small>Hỏi</small>${H(c.q)}</div><div class="fm f2"><small>Đáp</small>${H(c.a)}</div></div>${c.note?`<p class="note">${E(c.note)}</p>`:''}${c.r.every(r=>r[0]==c.r[0][0])?`<div class="qa q1"><button class="a c" ${A(PL(c.r[0][0]),'B')}><span class="en">${H(c.r[0][0])}</span><span class="vi">${E(c.r[0][1])}</span></button><div class="rows">${c.r.map(r=>`<button class="a c" ${A(PL(r[2]))}><span class="en">${H(r[2])}</span><span class="vi">${E(r[3])}</span></button>`).join('')}</div></div>`:c.r.map(r=>`<div class="qa"><button class="a c" ${A(PL(r[0]),'B')}><span class="en">${H(r[0])}</span><span class="vi">${E(r[1])}</span></button><button class="a c" ${A(PL(r[2]))}><span class="en">${H(r[2])}</span><span class="vi">${E(r[3])}</span></button></div>`).join('')}</div>`);
  dlg(`Nói thử ${q+1}`,c.dlg)});
 if(SC){dlg('Hội thoại tổng hợp',u.dlg);const N=SC.slice(c1),O=N5?[]:SC.slice(0,c1);tst(2,[...O.map(c=>[c.r[3][2],c.r[3][3]]),...N.flatMap((c,k)=>[...q3(c,k),[c.r[(k+2)%4][2],c.r[(k+2)%4][3]]])])}
 u.chips.forEach(([t,X])=>{const P=pg(X,12);P.forEach((p,q)=>add(u,t+(P.length>1?` (${q+1}/${P.length})`:''),`<h2>${E(t)}${P.length>1?` (${q+1}/${P.length})`:''}</h2><p class="sub">Bấm vào từng ô để nghe</p><div class="fill"><div class="ch" style="--c:${[4,3,5].find(c=>p.length%c==0&&p.length/c<5)||(p.length>6?4:3)}">${p.map(x=>`<button class="a c" ${A(x[0])}><span class="en">${E(x[0])}</span>${x[2]?`<span class="ip">${E(x[2])}</span>`:''}<span class="vi">${E(x[1])}</span></button>`).join('')}</div></div>`))});
 (u.pats||[]).forEach((p,q)=>add(u,`Mẫu câu ${q+1}: ${p.t}`,`<h2>Mẫu câu ${q+1}: ${E(p.t)}</h2><div class="fill"><div class="fm">${E(p.f)}</div><p class="note">${E(p.n)}</p><div class="rows">${p.r.map(r=>`<button class="a r" ${A(r[0])}><span class="en">${E(r[0])}</span><span class="vi">${E(r[1])}</span></button>`).join('')}</div></div>`));
 if(!SC)dlg('Hội thoại',u.dlg);
 add(u,'Phát âm: '+u.pr[0],`<h2>Phát âm: ${E(u.pr[0])}</h2><p class="say">${E(u.pr[1])}</p><div class="fill"><div class="ch one" style="--c:${u.pr[2].length>3?3:1}">${u.pr[2].map(([t,v])=>`<button class="a c" ${A(t)}><span class="en">${E(t)}</span><span class="vi">${E(v)}</span></button>`).join('')}</div></div>`);
 add(u,'Bài tập thực hành','<div class="pr"></div>',{pr:1,c:'prs'});
 // dữ liệu bài tập
 const cp=u.chips.flatMap(c=>c[1]).filter(x=>!/[,.…?!]/.test(x[0])&&x[0].split(' ').length<3).map(x=>({w:x[0],vi:x[1]}));
 const st=[...W.map(x=>[x.ex,x.ev]),...(SC?SC.flatMap(c=>[...c.r.map(r=>[PL(r[0]),r[1],'B']),...c.dlg[1].map(x=>[x[1],x[2],x[0]])]):u.pats.flatMap(p=>p.r)),...u.dlg[1].map(x=>[x[1],x[2],x[0]])];
 u.db={w:[...W.map(x=>({w:x.w,vi:x.vi})),...cp],g:W.map(x=>{const m=x.ex.match(new RegExp('\\b('+x.w.replace(/[^\w\s'-]/g,'')+'(?:s|es|ed|ing)?)\\b','i'));return m&&{w:x.w,s:x.ex,vi:x.ev,a:m[1],i:m.index}}).filter(Boolean),s:st.map(([t,v,r])=>({s:t,vi:v,r})).filter(x=>{const n=x.s.split(' ').length;return n>3&&n<10&&!/[.?!] [A-Z]/.test(x.s)})};
}
window.__n=S.length;window.__S=S;window.__U=U;
/* âm thanh */
let AU=null,packs={},cur=null,slow=false,seq=0,fin=null,unl=0;const AE=new Audio();
const SIL='data:audio/wav;base64,UklGRiQAAABXQVZFZm10IBAAAAABAAEAQB8AAEAfAAABAAgAZGF0YQAAAAA=';
const unlock=()=>{if(unl||cur)return;unl=1;AE.src=SIL;AE.play().catch(()=>{})};['pointerdown','touchend','keydown'].forEach(t=>addEventListener(t,unlock,{capture:true,passive:true}));
const stop=()=>{seq++;if(cur)AE.pause();cur=null;fin?.();fin=null;$$('.a.on').forEach(x=>x.classList.remove('on'))};
const pack=n=>packs[n]??=fetch(`/*AP*/${n}.mp3`).then(r=>{if(!r.ok)throw 0;return r.arrayBuffer()}).catch(e=>{delete packs[n];throw e});
const play=async(el,sl)=>{const m=AU?.[el.dataset.a];if(!m)return;stop();const q=seq;el.classList.add('on');let b;try{b=await pack(m[0])}catch(e){el.classList.remove('on');return}if(q!=seq)return;const x=URL.createObjectURL(new Blob([b.slice(m[1],m[1]+m[2])],{type:'audio/mpeg'}));cur=AE;AE.src=x;AE.defaultPlaybackRate=AE.playbackRate=slow||sl?.7:1;await new Promise(r=>{fin=r;AE.onended=AE.onerror=r;AE.play().catch(e=>{if(e.name!='AbortError')r()})});URL.revokeObjectURL(x);if(q==seq){cur=null;fin=null}el.classList.remove('on');return q==seq};
fetch('/*AJ*/').then(r=>r.ok?r.json():null).then(j=>{if(j){AU=j;document.body.classList.add('snd');if(S[i]?.u)pack(S[i].u).catch(()=>{})}}).catch(()=>{});
/* khung */
let mi={};const mem=(k,v)=>{try{if(v===undefined)return localStorage.getItem('tac1-'+k);localStorage.setItem('tac1-'+k,v)}catch(e){if(v===undefined)return mi[k];mi[k]=v}};
$('#hd').innerHTML=`<button id="hm">24 unit</button><span class="lv">${LN}</span><span class="sp"></span><button class="tg pb" id="tb">Bài tập</button><button class="tg" id="tn" aria-pressed="true">Nghĩa</button><button class="tg" id="ts" aria-pressed="false" style="text-decoration:none">Đọc chậm</button>`;
const first=n=>S.findIndex(s=>s.u==n);
const over=e=>$$('.c,.c>span,.o .tx,.l>span,.r>span,.w .top,.w .wd,.w .bd,.ex,.fm,.hu>span',e).some(x=>x.scrollWidth>x.clientWidth+1&&x.clientWidth);
const fit=()=>{const e=$('#mn .s');if(!e)return;e.style.removeProperty('--u');const ch=$$('.ch',e);ch.forEach(c=>{c.dataset.n??=c.style.getPropertyValue('--c');c.style.setProperty('--c',c.dataset.n)});
 const set=f=>e.style.setProperty('--u',`min(${f}vw,${(f*1.72).toFixed(3)}vh)`),tall=()=>e.scrollHeight>e.clientHeight+1,wide=()=>e.scrollWidth>e.clientWidth+1||over(e);
 if(innerWidth<=760){ch.forEach(c=>{if(over(c))c.style.setProperty('--c',1)});return}
 ch.forEach(c=>{let n=+c.dataset.n;while(n>2&&over(c))c.style.setProperty('--c',--n)});
 if(!tall()&&!wide()){if(e.matches('.cover,.prs,.home')||$('.ws',e))return;let f=1.04;for(;f<=1.3;f+=.04){set(f);if(tall()||wide())break}set(f-.04);return}
 for(let f=.96;f>.45;f-=.04){set(f);if(!tall()&&!wide())break}};
const home=()=>{stop();u0=0;history.replaceState(null,'',location.pathname+location.search);$('#mn').innerHTML=`<section class="s home"><h2>Từ vựng và mẫu câu theo chủ đề</h2><p class="sub">${LN} · 24 unit. Chọn một unit để bắt đầu.${NOAU?' <b>Bản duyệt nội dung, chưa có âm thanh.</b>':''}</p><div class="hu">${U.map(u=>{const b=[0,1,2].filter(m=>mem(`b${u.n}-${m}`)).length;return `<button data-u="${u.n}">${ic(seg(u.ic)[0])}<span><small>Unit ${u.n}${b?` · bài tập ${b}/3`:''}</small><b>${E(u.en)}</b><span class="vi">${E(u.vi)}</span><span class="vi ct">${u.W.length} từ · ${u.sc.length} mẫu câu</span></span></button>`}).join('')}</div></section>`;$('footer').hidden=true;$('#tb').hidden=true;$('#hm').setAttribute('aria-current',true);fit()};
const go=k=>{i=Math.max(0,Math.min(S.length-1,k));stop();const s=S[i];$('#mn').innerHTML=s.h;if(s.pr)prHome();$('footer').hidden=false;$('#tb').hidden=false;$('#hm').removeAttribute('aria-current');const a=first(s.u),G=S.filter(x=>x.u==s.u);
 if(u0!=s.u){u0=s.u;$('#sel').innerHTML=U.map(u=>`<option value="u${u.n}"${u.n==s.u?' hidden':''}>Unit ${u.n}: ${E(u.en)}</option>`).join('').replace(/^/,'<optgroup label="Chuyển unit">')+`</optgroup>`+[1,2].map(b=>`<optgroup label="Buổi ${b}">${G.map((x,n)=>x.b==b?`<option value="${a+n}">${n+1}. ${E(x.t)}</option>`:'').join('')}</optgroup>`).join('');if(AU)pack(s.u).catch(()=>{})}
 $('.lv').textContent=`Level 1 · Unit ${s.u} · Buổi ${s.b}`;$('#sel').value=i;$('#cnt').textContent=`${i-a+1} / ${G.length}`;$('#pv').textContent=i==a?'24 unit':'Trước';$('#nx').textContent=i==a+G.length-1?(s.u<U.length?'Unit sau':'Xong'):'Tiếp';history.replaceState(null,'',`#u${s.u}-${i-a+1}`);fit()};
const nx=()=>i<S.length-1?go(i+1):home(),pv=()=>i==first(S[i].u)?home():go(i-1);
$('#nx').onclick=nx;$('#pv').onclick=pv;$('#hm').onclick=()=>{$('.lv').textContent=LN;home()};$('#sel').onchange=e=>{const v=e.target.value;go(v[0]=='u'?first(+v.slice(1)):+v)};
$('#tb').onclick=()=>go(S.findIndex(s=>s.u==S[i].u&&s.pr));
$('#tn').onclick=e=>{const o=document.body.classList.toggle('novi');e.target.setAttribute('aria-pressed',!o)};
$('#ts').onclick=e=>{slow=!slow;e.target.setAttribute('aria-pressed',slow);e.target.classList.toggle('onn',slow)};
addEventListener('keydown',e=>{if(/INPUT|SELECT/.test(e.target.tagName)||!u0)return;if(e.key=='ArrowRight'||e.key=='PageDown'){e.preventDefault();nx()}if(e.key=='ArrowLeft'||e.key=='PageUp'){e.preventDefault();pv()}});
let rz;addEventListener('resize',()=>{clearTimeout(rz);rz=setTimeout(fit,120)});document.fonts?.ready.then(fit);
/* bài tập */
const shuf=a=>{a=[...a];for(let n=a.length;n>1;){const j=Math.random()*n--|0;[a[n],a[j]]=[a[j],a[n]]}return a};
const nz=s=>s.toLowerCase().replace(/[’`]/g,"'").replace(/[^a-z0-9' ]/g,' ').replace(/\s+/g,' ').trim();
const MD=[['Nghe và viết từ','Nghe một từ, gõ lại đúng chính tả.','spell','từ và cụm từ'],['Nghe và điền từ vào câu','Nghe cả câu, gõ từ còn thiếu.','I get ___ at six.','câu ví dụ'],['Nghe và ghép câu','Nghe câu, bấm các từ theo đúng thứ tự.','are · you · How','mẫu câu, hội thoại']];
const prHome=()=>{Q=null;if(NOAU)return $('.pr').innerHTML=`<h2>Bài tập Unit ${S[i].u}</h2><p class="sub">Bài tập nghe sẽ mở khi có âm thanh.</p>`;const n=S[i].u;$('.pr').innerHTML=`<h2>Bài tập Unit ${n}</h2><p class="sub">Làm lần lượt từ 1 đến 3. Mỗi lượt tối đa 10 câu, câu sai được làm lại.</p><div class="md">${MD.map(([a,b,x,t],k)=>{const m=mem(`b${n}-${k}`);return `<button data-md="${k}"><b class="nb">${k+1}</b><h3>${a}</h3><p>${b}</p><span class="xx">${x}</span><span class="vi">${t}</span><span class="bs">${m?`Điểm cao nhất: ${m}`:'Bắt đầu'}</span></button>`}).join('')}</div>`};
const prStart=(m,a)=>{const d=U.find(u=>u.n==S[i].u).db;Q={m,a:a||shuf([d.w,d.g,d.s][m]).slice(0,10),n:0,ok:0,bad:[]};prQ()};
const toks=x=>x.s.replace(/[.?!]$/,'').split(' ');
const prQ=()=>{const x=Q.a[Q.n],m=Q.m;Q.done=0;Q.pick=[];const snd=m?A(x.s,x.r):A(x.w);if(m==2){const t=toks(x).map((w,n)=>n||/^I($|')/.test(w)?w:w);let z;do{z=shuf(t)}while(z.join()==t.join()&&t.length>1);Q.tiles=z}
 $('.pr').innerHTML=`<div class="ph"><button class="bk" data-ph>Đổi bài tập</button><div class="bar"><i style="width:${Q.n/Q.a.length*100}%"></i></div><b>${Q.n+1}/${Q.a.length}</b></div><div class="pc"><p class="ask">${['Nghe và gõ từ','Nghe và gõ từ còn thiếu','Nghe và ghép thành câu'][m]}</p><div class="sp2"><button class="a big" id="pa" ${snd}>Nghe</button><button class="sl" id="ps">Nghe chậm</button></div>${m==1?`<p class="gap">${E(x.s.slice(0,x.i))}<u>${'&nbsp;'.repeat(8)}</u>${E(x.s.slice(x.i+x.a.length))}</p>`:''}${m==2?'<div class="slot" id="pz"></div><div class="tl"></div>':'<input id="pi" autocomplete="off" autocapitalize="none" autocorrect="off" spellcheck="false" placeholder="Gõ ở đây" aria-label="Câu trả lời">'}<div class="opt"><button class="hn" data-hint>Gợi ý</button></div><div class="res"></div><button class="act go" data-ck>Kiểm tra</button></div>`;
 if(m==2)slots();fit();$('#mn .s').scrollTop=0;play($('#pa'));if(innerWidth>760)$('#pi')?.focus()};
const slots=()=>{$('#pz').innerHTML=Q.pick.length?Q.pick.map((j,q)=>`<button data-un="${q}">${E(Q.tiles[j])}</button>`).join(''):'<em>Bấm các từ bên dưới</em>';$('.tl').innerHTML=Q.tiles.map((t,j)=>`<button data-tl="${j}" ${Q.pick.includes(j)?'disabled':''}>${E(t)}</button>`).join('')};
const prCk=()=>{const x=Q.a[Q.n],m=Q.m;if(Q.done){Q.n++;return Q.n<Q.a.length?prQ():prEnd()}
 const g=m==2?Q.pick.map(j=>Q.tiles[j]).join(' '):$('#pi').value,w=m==2?toks(x).join(' '):m?x.a:x.w;if(!nz(g)){$('.res').className='res half';$('.res').innerHTML='<b>Bạn chưa trả lời</b>';return}
 const ok=nz(g)==nz(w);Q.done=1;ok?Q.ok++:Q.bad.push(x);$('.res').className='res '+(ok?'yes':'no');$('.res').innerHTML=`<b>${ok?'Đúng rồi!':'Chưa đúng. Đáp án:'}</b><span class="en">${E(m?x.s:x.w)}</span><span class="mv">${E(x.vi)}</span>`;
 $('[data-ck]').textContent=Q.n+1<Q.a.length?'Câu tiếp':'Xem kết quả';if($('#pi'))$('#pi').readOnly=true;$('.pc').classList.add('dn');$$('.slot button').forEach(b=>b.disabled=true);fit();const s=$('#mn .s');s.scrollTo({top:s.scrollHeight});play($('#pa'))};
const prEnd=()=>{const n=S[i].u,k=`b${n}-${Q.m}`,r=`${Q.ok}/${Q.a.length}`,o=mem(k);if(!o||eval_(r)>=eval_(o))mem(k,r);$('.pr').innerHTML=`<div class="pc"><p class="ask">Kết quả: đúng ${Q.ok}/${Q.a.length} câu</p><p class="mean">${Q.bad.length?'Các câu cần ôn lại, bấm để nghe:':'Tuyệt vời, đúng hết!'}</p>${Q.bad.length?`<div class="rows" style="width:100%">${Q.bad.map(x=>`<button class="a r" ${Q.m?A(x.s,x.r):A(x.w)}><span class="en">${E(Q.m?x.s:x.w)}</span><span class="vi">${E(x.vi)}</span></button>`).join('')}</div>`:''}<div class="pe">${Q.bad.length?'<button class="act" data-again>Làm lại câu sai</button>':''}<button class="act" data-md="${Q.m}">Làm lượt mới</button><button class="bk" data-ph>Chọn bài tập khác</button></div></div>`;fit()};
const eval_=r=>{const [a,b]=r.split('/');return a/b};
window.__q=()=>Q;
$('#mn').addEventListener('click',async e=>{const q=s=>e.target.closest(s);let b;if(b=q('[data-u]'))return go(first(+b.dataset.u));
 if(b=q('[data-md]'))return prStart(+b.dataset.md);if(q('[data-ph]')){prHome();return fit()}if(q('[data-again]'))return prStart(Q.m,shuf(Q.bad));if(q('[data-ck]'))return prCk();if(q('#ps'))return play($('#pa'),1);
 if(b=q('[data-hint]')){const x=Q.a[Q.n],w=Q.m==1?x.a:x.w;b.outerHTML=`<span class="ht">${Q.m==2?`Nghĩa: ${E(x.vi)}`:`${E(x.vi)} · bắt đầu bằng “${w[0]}”, ${w.replace(/[^a-z]/gi,'').length} chữ cái`}</span>`;return fit()}
 if(b=q('[data-tl]')){Q.pick.push(+b.dataset.tl);return slots()}if(b=q('[data-un]')){Q.pick.splice(+b.dataset.un,1);return slots()}
 if(q('[data-all]')){for(const x of $$('#mn .l')){if(!await play(x))break}return}
 if(b=q('[data-q]'))b.classList.add('open');
 if(b=q('.a'))play(b)});
$('#mn').addEventListener('keydown',e=>{if(e.key=='Enter'&&e.target.id=='pi'){e.preventDefault();prCk()}});
let tx=null;$('#mn').addEventListener('touchstart',e=>{tx=e.target.closest('input')?null:[e.touches[0].clientX,e.touches[0].clientY]},{passive:true});$('#mn').addEventListener('touchend',e=>{if(!tx||!u0||S[i].pr)return;const dx=e.changedTouches[0].clientX-tx[0],dy=e.changedTouches[0].clientY-tx[1];if(Math.abs(dx)>70&&Math.abs(dx)>2*Math.abs(dy))dx<0?nx():pv()},{passive:true});
window.__go=go;window.__home=home;
const h=location.hash.match(/^#u(\d+)-?(\d+)?/);h&&first(+h[1])>=0?go(first(+h[1])+Math.max(0,(+h[2]||1)-1)):home();
}
