// prove di comportamento: node prova.js <WxH> <caso>
const {chromium}=require('playwright');const http=require('http'),fs=require('fs'),path=require('path');
const S=__dirname+'/site',MT={html:'text/html',js:'text/javascript',css:'text/css',json:'application/json',webp:'image/webp',jpg:'image/jpeg',bin:'application/octet-stream'};
(async()=>{const srv=http.createServer((q,r)=>{const f=path.join(S,q.url==='/'?'index.html':q.url.split('?')[0]);fs.readFile(f,(e,d)=>{if(e){r.writeHead(404);return r.end()}r.writeHead(200,{'content-type':MT[f.split('.').pop()]||'text/plain'});r.end(d)})}).listen(0);
const [sz,caso]=process.argv.slice(2),[w,h]=sz.split('x').map(Number);const noGL=caso==='piatto';
const b=await chromium.launch({args:noGL?['--disable-gpu','--disable-3d-apis']:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});
const c=await b.newContext({viewport:{width:w,height:h},isMobile:w<600,hasTouch:w<600,ignoreHTTPSErrors:true,reducedMotion:caso==='calmo'?'reduce':'no-preference'});const g=await c.newPage();const err=[];
g.on('console',m=>{if(['error','warning'].includes(m.type())&&!/ReadPixels/.test(m.text()))err.push(m.text().slice(0,160))});g.on('pageerror',e=>err.push('ERR '+e.message));
await g.addInitScript(()=>{window.__dpr=.35;window.__ferma=1});await g.goto(`http://127.0.0.1:${srv.address().port}/${process.env.PAG||""}`);await g.waitForFunction(()=>/tre|piatto/.test(document.documentElement.className),null,{timeout:60000});
const o=(k,v)=>console.log(caso,sz,k,JSON.stringify(v));const over=()=>g.evaluate(()=>document.documentElement.scrollWidth-innerWidth);
if(noGL){o('classe',await g.evaluate(()=>document.documentElement.className));o('immagini',await g.evaluate(()=>[...document.images].map(i=>i.naturalWidth)));o('overflow',await over());o('visibili',await g.evaluate(()=>[...document.querySelectorAll('.scena')].filter(e=>e.getBoundingClientRect().height>10).length));await g.waitForTimeout(2000);await g.screenshot({path:__dirname+'/s/piatto.png',fullPage:true})}
if(caso==='tocchi'){o('overflow',await over());
 // scorrimento reale con la rotella
 if(w>600){await g.mouse.move(w/2,h/2);for(let i=0;i<4;i++)await g.mouse.wheel(0,400);await g.waitForTimeout(1500);o('rotella p',await g.evaluate(()=>__ld.p))}
 if(w<600){await g.click('#apri-menu');await g.waitForTimeout(500);await g.screenshot({path:__dirname+'/s/menu.png'})}
 await g.click('#mappa a[data-v="3.36"]');await g.waitForTimeout(3500);o('salone p',await g.evaluate(()=>__ld.p));
 await g.click('#campioni [data-p=blu]');o('pavimento',await g.textContent('#pav-nome'));await g.waitForTimeout(3500);await g.screenshot({path:`${__dirname}/s/blu${w}.png`});
 const n=await g.evaluate(()=>[...document.querySelectorAll('.punto')].filter(b=>!b.hidden).length);o('punti visibili',n);
 const vis=g.locator('.punto:not([hidden]) i').first();await vis.click({force:true});await g.waitForTimeout(3000);o('scheda',await g.evaluate(()=>[document.querySelector('#scheda').className,document.querySelector('#sch-t').textContent,document.activeElement.id]));await g.screenshot({path:`${__dirname}/s/det${w}.png`});
 await g.keyboard.press('Escape');await g.waitForTimeout(2600);o('chiusa',await g.evaluate(()=>[document.querySelector('#scheda').className,document.activeElement.className]));
 const testi=await g.evaluate(()=>{const o=[];for(const e of document.querySelectorAll('a,button')){const r=e.getBoundingClientRect(),s=getComputedStyle(e);if(r.width&&s.visibility!=='hidden'&&(r.height<44||r.width<44)&&!e.classList.contains('punto'))o.push((e.textContent.trim()||e.id)+' '+Math.round(r.width)+'x'+Math.round(r.height))}return o});o('piccoli',testi.slice(0,12))}
if(caso==='guida'){await g.click('.apertura [data-guida]');const p0=await g.evaluate(()=>__ld.p);await g.waitForTimeout(6000);o('avanza',[p0,await g.evaluate(()=>__ld.p),await g.evaluate(()=>document.documentElement.className)]);
 if(w>600){await g.mouse.move(400,300);await g.mouse.wheel(0,50)}else{await g.click('header [data-guida]')}await g.waitForTimeout(300);o('si ferma',await g.evaluate(()=>document.documentElement.className));
 await g.evaluate(()=>__ld.vai(8.96));await g.waitForTimeout(1500);o('fine p',await g.evaluate(()=>[__ld.p,document.querySelector('.fine').className]));
 o('link',await g.evaluate(()=>[...document.querySelectorAll('.azioni a')].map(a=>{const r=a.getBoundingClientRect();const e=document.elementFromPoint(r.x+r.width/2,r.y+r.height/2);return [a.href.slice(0,40),e===a]})));
 await g.click('footer button');await g.waitForTimeout(2500);o('ricomincia p',await g.evaluate(()=>__ld.p))}
if(caso==='calmo'){o('p',await g.evaluate(()=>__ld.p));await g.evaluate(()=>__ld.vai(3.5));await g.waitForTimeout(800);o('p',await g.evaluate(()=>__ld.p))}
o('errori',[...new Set(err)]);await b.close();srv.close()})().catch(e=>{console.log('FALLITO',e.message.slice(0,300));process.exit(1)});
