const {chromium}=require('playwright');const http=require('http'),fs=require('fs'),path=require('path');
const S=__dirname+'/site',MT={html:'text/html',js:'text/javascript',css:'text/css',json:'application/json',webp:'image/webp',jpg:'image/jpeg'};
(async()=>{const srv=http.createServer((q,r)=>{fs.readFile(path.join(S,q.url==='/'?'index.html':q.url),(e,d)=>{if(e){r.writeHead(404);return r.end()}r.writeHead(200,{'content-type':MT[q.url.split('.').pop()]||'text/html'});r.end(d)})}).listen(0);
const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});const g=await b.newPage({deviceScaleFactor:2,viewport:{width:700,height:700},reducedMotion:'reduce'});
await g.addInitScript(()=>{window.__dpr=2;window.__ferma=1});await g.goto(`http://127.0.0.1:${srv.address().port}/`);await g.waitForFunction(()=>/tre/.test(document.documentElement.className),null,{timeout:60000});
await g.addStyleTag({content:'body>*:not(#scena){display:none!important}body::after{display:none}'});
for(const k of process.argv.slice(2)){await g.evaluate(k=>{const t=q=>document.querySelector(`#campioni [data-p=${q}]`).click();t(k==='avorio'?'blu':'avorio');t(k);__ld.fineOnda()},k);await g.evaluate(()=>__ld.fermo(3.44));await g.waitForTimeout(300);await g.evaluate(()=>__ld.fermo(3.44));await g.screenshot({path:`${__dirname}/v-${k}.png`});console.log(k)}
await b.close();srv.close()})();
