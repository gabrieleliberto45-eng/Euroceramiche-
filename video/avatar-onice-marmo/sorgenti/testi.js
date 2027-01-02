const {chromium}=require('playwright');const fs=require('fs');
const G=JSON.parse(fs.readFileSync(__dirname+'/gruppi.json'));
const src=fs.readFileSync(__dirname+'/../ld/reel/firma_euro.js','utf8');
(async()=>{const b=await chromium.launch(),g=await b.newPage({viewport:{width:1080,height:1920}});
const F='<link href="https://fonts.googleapis.com/css2?family=EB+Garamond:wght@500&family=Instrument+Sans:wght@500;600;700&display=swap" rel=stylesheet>';
await g.setContent(F+`<style>body{margin:0;width:1080px;height:260px}#c{position:absolute;left:0;right:0;top:40px;text-align:center}span.p{display:inline-block;background:rgba(36,26,19,.9);border-radius:26px;padding:20px 38px 24px;font:700 72px/1.05 'Instrument Sans';color:#fbf6ee;letter-spacing:-1px}b{font-weight:700;color:#f0c05e}</style><div id=c></div>`,{waitUntil:'networkidle'});
for(let i=0;i<G.length;i++)for(let j=0;j<G[i].length;j++){await g.evaluate(([w,j])=>{document.getElementById('c').innerHTML='<span class=p>'+w.map((x,k)=>k==j?`<b>${x}</b>`:x).join(' ')+'</span>'},[G[i],j]);await g.evaluate(()=>document.fonts.ready);
await g.screenshot({path:`${__dirname}/cap_${i}_${j}.png`,omitBackground:true,clip:{x:0,y:0,width:1080,height:220}})}
console.log(await g.evaluate(()=>document.fonts.check('700 72px "Instrument Sans"')));
await g.evaluate(()=>{document.getElementById('c').innerHTML='<span class=p style="font-size:38px;padding:14px 28px 16px;border-radius:40px;font-weight:600;letter-spacing:0"><i style="display:inline-block;width:20px;height:20px;border-radius:50%;background:#e5483a;margin-right:14px"></i>dietro le quinte</span>'});
await g.screenshot({path:`${__dirname}/dietro.png`,omitBackground:true,clip:{x:0,y:0,width:1080,height:220}});
function star(x,y,r){let p='';for(let i=0;i<10;i++){const a=-Math.PI/2+i*Math.PI/5,q=i%2?r*.42:r;p+=(i?'L':'M')+(x+q*Math.cos(a))+' '+(y+q*Math.sin(a))}return `<path d="${p}Z"/>`}
const c='#2b2019',o='#b07d1c';
await g.setContent(F+`<style>body{margin:0;color:${c};text-align:center}div{position:absolute;left:0;right:0}</style><div style="top:130px"><svg width=640 height=375 viewBox="0 0 820 480"><g fill=none stroke="${c}" stroke-width=7 stroke-linejoin=round stroke-linecap=round><path d="M410 24 492 66V160L410 206 328 160V66Z"/><path d="M328 66 410 110 492 66M410 110V206"/></g><text x=410 y=318 text-anchor=middle fill="${c}" font-family="EB Garamond" font-weight=500 font-size=86 letter-spacing=1>EUROCERAMICHE</text><text x=410 y=380 text-anchor=middle fill="${c}" font-family="EB Garamond" font-weight=500 font-size=52>progettare insieme...</text><g fill="${o}">${star(345,446,26)+star(410,438,34)+star(475,446,26)}</g></svg></div><div style="top:545px;font:600 36px/1 'Instrument Sans'">Render 3D gratuito · Showroom a Niscemi</div>`,{waitUntil:'networkidle'});await g.evaluate(()=>document.fonts.ready);
await g.screenshot({path:__dirname+'/firma.png',omitBackground:true});await b.close()})()
