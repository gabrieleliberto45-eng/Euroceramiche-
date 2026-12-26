// node shot.js <larghezza>x<altezza> <dpr> <prefisso> p1 p2 ...
let n;
const {chromium}=require('playwright');const http=require('http'),fs=require('fs'),path=require('path');
const S=__dirname+'/site',MT={html:'text/html',js:'text/javascript',css:'text/css',json:'application/json',webp:'image/webp',jpg:'image/jpeg',bin:'application/octet-stream'};
(async()=>{const srv=http.createServer((q,r)=>{const f=path.join(S,q.url==='/'?'index.html':decodeURI(q.url.split('?')[0]));fs.readFile(f,(e,d)=>{if(e){r.writeHead(404);return r.end()}r.writeHead(200,{'content-type':MT[f.split('.').pop()]||'text/plain'});r.end(d)})}).listen(0);
const port=srv.address().port,[sz,d,pre,...ps]=process.argv.slice(2),[w,h]=sz.split('x').map(Number);
const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});const c=await b.newContext({viewport:{width:w,height:h},deviceScaleFactor:+d,isMobile:w<600,hasTouch:w<600,ignoreHTTPSErrors:true});const g=await c.newPage();
g.on('console',m=>{if(m.type()!=='log'&&!/ReadPixels/.test(m.text())&&(n=(global.n||0)+1,global.n=n)<5)console.log(m.type(),m.text().slice(0,900))});g.on('pageerror',e=>console.log('ERR',e.message,e.stack&&e.stack.split('\n')[1]));g.on('requestfailed',r=>console.log('REQ',r.url().slice(0,90)));
await g.addInitScript(x=>{window.__dpr=x;window.__ferma=1},+d);const t0=Date.now();await g.goto(`http://127.0.0.1:${port}/${process.env.PAG||''}`,{waitUntil:'domcontentloaded'});await g.waitForFunction(()=>document.documentElement.classList.contains('tre')||document.documentElement.classList.contains('piatto'),null,{timeout:150000});console.log('pronto',Date.now()-t0,'ms');
for(const s of ps){const[p,det]=s.split(':');const i=await g.evaluate(([p,det])=>{if(det!==undefined)__ld.apri(+det);const i=__ld.fermo(+p);return i.calls+' calls '+i.triangles+' tri'},[p,det]);await g.waitForTimeout(1100);await g.evaluate(p=>__ld.fermo(p),+p);await g.screenshot({path:`${__dirname}/s/${pre}_${s.replace(':','d')}.png`});console.log(p,i)}
await b.close();srv.close()})();
