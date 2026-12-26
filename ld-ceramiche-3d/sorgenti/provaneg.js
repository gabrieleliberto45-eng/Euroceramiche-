// prove del negozio: node provaneg.js <WxH> [piatto]
const {chromium}=require('playwright');const http=require('http'),fs=require('fs'),path=require('path');
const S=__dirname+'/site',MT={html:'text/html',js:'text/javascript',css:'text/css',json:'application/json',webp:'image/webp',jpg:'image/jpeg'};
(async()=>{const srv=http.createServer((q,r)=>{const u=q.url.split(/[?#]/)[0];fs.readFile(path.join(S,u==='/'?'index.html':u),(e,d)=>{if(e){r.writeHead(404);return r.end()}r.writeHead(200,{'content-type':MT[u.split('.').pop()]||'text/html'});r.end(d)})}).listen(0);
const [sz,caso]=process.argv.slice(2),[w,h]=sz.split('x').map(Number),pi=caso==='piatto',t=w+(pi?'p':'');
const b=await chromium.launch({args:pi?['--disable-gpu','--disable-3d-apis']:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});
const c=await b.newContext({viewport:{width:w,height:h},isMobile:w<600,hasTouch:w<600,ignoreHTTPSErrors:true});const g=await c.newPage(),err=[];
g.on('console',m=>{if(['error','warning'].includes(m.type())&&!/ReadPixels|WebGL|senza 3D/.test(m.text()))err.push(m.text().slice(0,160))});g.on('pageerror',e=>err.push('ERR '+e.message));
const o=(k,v)=>console.log(sz,caso||'',k,JSON.stringify(v)),foto=n=>g.screenshot({path:`${__dirname}/s/neg_${t}_${n}.png`}),att=n=>g.waitForTimeout(n);
await g.addInitScript(()=>{window.__dpr=.35;window.__ferma=1});await g.goto(`http://127.0.0.1:${srv.address().port}/${process.env.PAG||""}`);await g.waitForFunction(()=>/tre|piatto/.test(document.documentElement.className),null,{timeout:60000});
await att(2600);await foto('casa');
await g.click('header .bottega');await att(1100);await foto('elenco');
o('overflow',await g.evaluate(()=>[document.documentElement.scrollWidth-innerWidth,(n=>n.scrollWidth-n.clientWidth)(document.querySelector('#negozio'))]));
o('prodotti',await g.textContent('#n-conta'));await g.evaluate(()=>{const n=document.querySelector('#negozio');n.scrollTop=n.scrollHeight});await att(900);
o('foto rotte',await g.evaluate(async()=>{const i=[...document.querySelectorAll('.n-card img')];i.forEach(x=>x.loading='eager');await Promise.all(i.map(x=>x.decode().catch(()=>0)));return i.filter(x=>!x.naturalWidth).length}));
await g.evaluate(()=>document.querySelector('#negozio').scrollTop=0);
await g.fill('#n-q','onice');o('cerca onice',await g.textContent('#n-conta'));await g.fill('#n-q','');
await g.click('[data-c=docce]');o('docce',await g.$$eval('.n-nome',e=>e.map(x=>x.textContent)));await g.selectOption('#n-s','su');o('prezzi su',await g.$$eval('.n-pr',e=>e.map(x=>x.textContent)));await g.click('[data-c=""]');await g.selectOption('#n-s','');
await g.click('[data-id=calacatta-lume]');await att(700);await foto('scheda');await g.fill('#p-q','20');o('calcolo 20m2+10%',await g.textContent('#p-r'));await g.fill('#p-q','0');o('zero',await g.textContent('#p-r'));await g.fill('#p-q','20');await g.click('#p-ok');await att(500);
await g.click('#n-c .n-x');await g.click('[data-id=vasca-ovale]');await g.click('#p-ok');await att(200);await g.click('#n-c .n-x');await g.click('[data-c=villa]');await att(800);await foto('villa');await g.click('[data-id=v-blu]');await att(500);await foto('schedablu');await g.click('#p-ok');await att(600);await foto('carrello');
o('totale',[await g.textContent('#c-tot'),await g.textContent('#c-n'),await g.textContent('header .n-num')]);
await g.click('[data-id=vasca-ovale] [data-d="1"]');o('totale +1 vasca',await g.textContent('#c-tot'));await g.click('[data-id=vasca-ovale] [data-d="0"]');o('voci',await g.$$eval('.c-voce',e=>e.length));
await g.click('#c-avanti');await g.click('#c-avanti');o('errori campi',await g.$$eval('.err:not([hidden])',e=>e.map(x=>x.textContent)));await g.check('[value=consegna]');await g.fill('#c-nome','Prova Rossi');await g.fill('#c-email','prova@esempio.it');await g.fill('#c-tel','0933 000000');await foto('dati');await g.click('#c-avanti');o('indirizzo',await g.textContent('#e-ind'));await g.fill('#c-ind','Via Prova 1');await g.click('#c-avanti');await att(300);await foto('fatto');
o('mail',decodeURIComponent(await g.getAttribute('#c-mail','href')));
const pic=await g.evaluate(()=>[...document.querySelectorAll('#negozio button,#negozio a')].filter(e=>{const r=e.getBoundingClientRect();return r.width&&(r.height<44||r.width<44)}).map(e=>(e.textContent.trim()||e.className)+' '+Math.round(e.getBoundingClientRect().height)).slice(0,8));o('piccoli',pic);
await g.keyboard.press('Escape');await att(200);
if(!pi){await g.click('[data-id=v-blu]');await g.click('.nel-salone');await att(4500);o('salone',await g.evaluate(()=>[document.querySelector('#negozio').hidden,__ld.p,document.querySelector('#pav-nome').textContent,location.hash,document.querySelector('#percorso').inert]));await foto('salone');await g.click('#pav-neg');await att(500);o('ritorno',await g.textContent('#n-pn'));await g.goBack();await att(500);o('indietro',await g.evaluate(()=>[document.querySelector('#negozio').hidden,location.hash]))}
else{await g.click('#n-esci');await att(400);o('chiuso',await g.evaluate(()=>[document.querySelector('#negozio').hidden,location.hash]))}
await g.reload();await g.waitForFunction(()=>/tre|piatto/.test(document.documentElement.className),null,{timeout:60000});o('carrello dopo ricarica',await g.textContent('header .n-num'));
o('errori',[...new Set(err)]);await b.close();srv.close()})().catch(e=>{console.log('FALLITO',e.message.slice(0,400));process.exit(1)});
