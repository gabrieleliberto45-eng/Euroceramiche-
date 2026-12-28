// controlla la strada: velocità, rotazione dello sguardo, distanza da lastre e ambienti
const fs=require('fs');let s=fs.readFileSync(__dirname+'/site/a/percorso.js','utf8');const a=s.indexOf('const GIRO='),b=s.indexOf('if(CHIUSO){const a=K.find');
const cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)),ss=(a,b,x)=>{x=cl((x-a)/(b-a));return x*x*(3-2*x)};const K=eval('(()=>{'+s.slice(a,b)+';return passeggiata()})()');
const G=JSON.parse(fs.readFileSync(__dirname+'/out/giro.json'));const O=[...G.lastre.map(l=>[l[0],l[1],l[2],1.0]),...G.ambienti.map(l=>[l[0],l[3],l[4],2.1])];
let py=null,mr=0;for(let i=0;i<K.length;i++){const[p,c,l]=K[i];let y=Math.atan2(l[1]-c[1],l[0]-c[0]),d=0;if(py!==null){d=((y-py)*180/Math.PI+540)%360-180}const v=i?Math.hypot(c[0]-K[i-1][1][0],c[1]-K[i-1][1][1])/.0075:0;let m=[99];if(c[2]<2.6)for(const o of O){const q=Math.hypot(c[0]-o[1],c[1]-o[2])-o[3];if(q<m[0])m=[q,o[0]]}
 if(i%4==0||m[0]<1.2||Math.abs(d)>14)console.log(p.toFixed(3),c.map(x=>x.toFixed(1)).join(' '),'sguardo',(y*180/Math.PI).toFixed(0),'giro',d.toFixed(1),'vel',v.toFixed(0),'libero',m[0].toFixed(1),m[1]||'');py=y}
