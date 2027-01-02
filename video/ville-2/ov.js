// node ov.js scene [k n] | node ov.js scene test t1,t2..
const {chromium}=require('playwright'),fs=require('fs');(async()=>{const [s,k,n]=process.argv.slice(2),d=__dirname;const b=await chromium.launch(),p=await b.newPage({viewport:{width:1080,height:1920}});await p.goto('file://'+d+'/ov.html?s='+s);await p.waitForFunction(()=>window.ready);fs.mkdirSync(`${d}/ov_${s}`,{recursive:true});
const L=k=='test'?n.split(',').map(x=>Math.round(x*24)):Array.from({length:420},(_,i)=>i).filter(i=>i%(+n||1)==(+k||0));
for(const i of L){const t=i/24;if(k!='test'&&((t<.4)||(t>3.3&&t<7)||(t>14.2&&t<14.7)))continue;await p.evaluate(t=>frameAt(t),t);await p.screenshot({path:`${d}/ov_${s}/${String(i).padStart(4,'0')}.png`,omitBackground:true})}await b.close()})()
