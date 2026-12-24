// LD Ceramiche – Dall'idea alla posa. Percorso 3D guidato dallo scorrimento.
import * as T from './three.module.min.js';
import * as M from './materie.js';
const $=s=>document.querySelector(s),$$=s=>[...document.querySelectorAll(s)];
const B=import.meta.url.replace(/[^/]*$/,''),U=M.U,root=document.documentElement;
const quiet=matchMedia('(prefers-reduced-motion: reduce)').matches;
const V=(x,y,z)=>new T.Vector3(x,z,-y);            // coordinate di cantiere (x est, y nord, z alto)
const cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)),ss=(a,b,x)=>{x=cl((x-a)/(b-a));return x*x*(3-2*x)},mix=(a,b,t)=>a+(b-a)*t;

/* ---------- percorso della camera: [momento, posizione, punto guardato] ---------- */
const PC=V(120,70,8),PR=38;
const K=[
 [0,   [60,-64,27],[116,66,24]],
 [.55, [60,-52,23],[112,64,14]],
 [.95, [57,-44,18],[92,40,12]],
 [1.30,[61,-28,15.5],[84,34,13]],
 [1.60,[61,-14,13],[74,40,12]],
 [1.86,[52,-14,11],[50,30,9]],
 [2.0, [40,-26,12],[20,6,1]],
 [2.35,[12,-36,13],[13,3,1.2]],
 [2.7, [-24,-25,9],[8,4,1.8]],
 [2.88,[-21,-6,3.4],[2,4,1.6]],
 [3.0, [-10,2.6,1.75],[3,4.2,1.4]],
 [3.17,[-1.6,3.1,1.65],[5,5.0,.9]],
 [3.36,[.75,1.0,1.95],[4.9,5.0,.35]],
 [3.64,[4.2,.75,1.95],[4.9,5.6,.35]],
 [3.84,[7.0,2.1,1.55],[10.6,4.3,1.1]],
 [4.0, [8.5,2.9,1.55],[12.0,5.4,1.0]],
 [4.3, [10.1,2.0,1.6],[12.2,6.2,1.0]],
 [4.62,[12.6,1.7,1.6],[12.9,6.4,1.0]],
 [4.84,[14.0,2.7,1.55],[16.8,4.6,1.0]],
 [5.0, [15.2,3.1,1.55],[17.7,6.2,1.0]],
 [5.3, [16.1,2.1,1.55],[17.5,6.8,1.0]],
 [5.66,[18.2,1.9,1.55],[17.9,6.9,1.05]],
 [5.86,[19.6,2.7,1.55],[23,4.4,1.2]],
 [6.0, [20.8,2.8,1.6],[29,8,1.6]],
 [6.3, [21.9,1.2,1.65],[40,16,3.6]],
 [6.62,[23.6,.9,1.8],[60,28,6]],
 [6.86,[29.2,-1.0,2.4],[38,-2,.4]],
 [7.0, [34.2,-6.0,3.0],[38,-2,.1]],
 [7.45,[36.8,-7.2,2.7],[38,-2,.05]],
 [7.8, [40.2,-6.6,2.5],[38,-2,.0]],
 [7.95,[42,-10,4],[34,-2,1]],
 [8.25,[18,-44,15],[16,8,2]],
 [8.6, [-34,-37,14],[14,10,3.4]],
 [9,   [-44,-41,14],[17,13,4.4]]
];
const KT=K.map(k=>k[0]),KP=K.map(k=>V(...k[1])),KL=K.map(k=>V(...k[2]));
function tang(A){return A.map((a,i)=>{const p=Math.max(0,i-1),n=Math.min(A.length-1,i+1);if(p===i||n===i)return new T.Vector3();
  const d0=(KT[i]-KT[p]),d1=(KT[n]-KT[i]);const m0=a.clone().sub(A[p]).divideScalar(d0),m1=A[n].clone().sub(a).divideScalar(d1);const o=new T.Vector3();
  for(const c of'xyz'){const u=m0[c],v=m1[c];o[c]=u*v<=0?0:3*(d0+d1)/((2*d1+d0)/u+(d1+2*d0)/v)}return o})}   // senza oscillazioni: non attraversa mai i muri
const TP=tang(KP),TL=tang(KL);
function herm(A,TT,p,out){let i=0;while(i<KT.length-2&&p>KT[i+1])i++;const h=KT[i+1]-KT[i],t=cl((p-KT[i])/h),t2=t*t,t3=t2*t;
  return out.copy(A[i]).multiplyScalar(2*t3-3*t2+1).addScaledVector(TT[i],(t3-2*t2+t)*h).addScaledVector(A[i+1],-2*t3+3*t2).addScaledVector(TT[i+1],(t3-t2)*h)}

/* ---------- dettagli da toccare lungo il percorso ---------- */
const DET=[
 {p:[3.2,3.8],at:[6.9,7.74,2.2],cam:[5.9,5.2,1.7],t:'Parete a lastre',d:'Grandi lastre e poche fughe: la venatura corre libera. La luce radente, nascosta dietro il bordo, ne accende le venature.'},
 {p:[3.2,3.8],at:[3.1,3.2,.02],cam:[2.6,1.4,.95],t:'Posa e disegno',d:'Ogni lastra ha una venatura diversa e viene ruotata: il disegno resta naturale e la fuga quasi scompare.'},
 {p:[3.2,3.8],at:[6.3,7.4,.45],cam:[5.3,5.5,1.0],t:'Base sospesa',d:'Il mobile staccato da terra lascia correre il pavimento fino al muro e fa sembrare la stanza più grande.'},
 {p:[4.05,4.75],at:[11.1,4.9,.6],cam:[10.0,2.9,1.25],t:'Isola rivestita',d:'Piano e fianchi nello stesso effetto onice: un unico blocco, facile da pulire e pronto per l’uso di ogni giorno.'},
 {p:[4.05,4.75],at:[13.3,7.95,1.25],cam:[12.9,5.9+.5,1.5],t:'Schienale',d:'Tra base e pensili la lastra sostituisce le piastrelline: meno fughe, più disegno.'},
 {p:[5.02,5.76],at:[17.6,5.35,.5],cam:[16.7,3.2,1.25],t:'Vasca freestanding ovale',d:'170×80 cm, bianco opaco. In abbinamento il miscelatore a pavimento, finitura bronzo spazzolato.'},
 {p:[5.02,5.76],at:[16.35,7.6,.72],cam:[16.4,5.0,1.45],t:'Mobile sospeso',d:'Mobili bagno, lavabi d’appoggio e rubinetteria: dallo showroom esci con il bagno completo, non solo con le piastrelle.'},
 {p:[5.02,5.76],at:[19.7,7.2,2.5],cam:[18.7,4.5,1.75],t:'Zona doccia',d:'Set doccia con soffione a soffitto, finitura bronzo. Il rivestimento continua anche dentro la doccia.'},
 {p:[6.05,6.55],at:[23.6,1.4,.02],cam:[22.4,.0,1.2],t:'Effetto legno a spina',d:'Il disegno della spina francese su gres porcellanato: il calore del legno, la resistenza della ceramica.'},
 {p:[6.05,6.55],at:[23.6,3.3,.0],cam:[22.2,1.9,1.35],t:'Bordo vasca',d:'Il pavimento arriva fino all’acqua: una sola linea tra dentro e fuori.'}
];
const FL={avorio:['avorio',4,1],brown:['brown',4,1],gold:['gold',1,1],smeraldo:['smeraldo',1,1],blu:['blu',1,1],miele:['miele',1,0]};
const GAL=[['avorio',4],['brown',4],['smeraldo',1],['blu',1],['gold',1],['miele',1]];

/* ---------- avvio ---------- */
let R,cam,scene,house,wire,planet,ring=[],gal=[],posa,logo,skyM,refRT,mcam,envs={},tiles={},floorM,ready=false;
const canvas=$('#scena');
function piatto(e){root.classList.add('piatto');root.classList.remove('carica','tre');console.warn('Versione senza 3D:',e&&e.message||e);$$('img[data-src]').forEach(i=>i.src=i.dataset.src)}
const bar=$('#barra');let got=0,tot=1;const prog=()=>{const k=cl(got/tot);bar.style.transform=`scaleX(${k})`;$('#perc').textContent=Math.round(k*100)+'%'};
const pesi={'villa.json':3e6,'brown.webp':545e3,'avorio.webp':284e3,'blu.webp':283e3,'smeraldo.webp':17e4,'massetto.webp':19e4};
async function file(n){const r=await fetch(B+n);if(!r.ok)throw Error(n+' '+r.status);const x=await r.json();got+=pesi[n]||1e5;prog();return x}
async function tex(n,srgb=true,aniso=8){const im=new Image();im.crossOrigin='anonymous';im.src=B+n+'.webp';await im.decode();got+=pesi[n+'.webp']||1e5;prog();const t=new T.Texture(im);t.flipY=false;t.colorSpace=srgb?T.SRGBColorSpace:T.NoColorSpace;t.anisotropy=Math.min(aniso,R.capabilities.getMaxAnisotropy());
  if(!srgb){t.generateMipmaps=false;t.minFilter=T.LinearFilter}t.needsUpdate=true;R.initTexture(t);return t}

async function avvia(){
  R=new T.WebGLRenderer({canvas,antialias:true,powerPreference:'high-performance'});
  R.outputColorSpace=T.LinearSRGBColorSpace;R.toneMapping=T.NoToneMapping;R.autoClear=true;R.info.autoReset=false;
  canvas.addEventListener('webglcontextlost',e=>{e.preventDefault();ready=false;piatto('contesto perso')});
  cam=new T.PerspectiveCamera(50,1,.08,900);mcam=new T.PerspectiveCamera();scene=new T.Scene();
  tot=3e6+545e3+284e3+283e3+17e4+19e4+1e5*14;
  const names=['avorio','brown','gold','smeraldo','blu','miele','massetto','bark','leaves','ceramic_vase_01','ceramic_vase_02','wooden_bowl_01'];
  const[H,bin,lL,lK,lB,lE,...tx]=await Promise.all([file('casa.json'),file('villa.json').then(j=>{const t=atob(j.b64),u=new Uint8Array(t.length);for(let i=0;i<u.length;i++)u[i]=t.charCodeAt(i);return u.buffer}),...['L','K','B','E'].map(g=>tex('lm_'+g,false)),...names.map(n=>tex(n))]);
  names.forEach((n,i)=>tiles[n]=tx[i]);for(const n of['massetto','bark','leaves']){tiles[n].wrapS=tiles[n].wrapT=T.RepeatWrapping;tiles[n].needsUpdate=true}const LM={L:lL,K:lK,B:lB,E:lE};
  cieloEstelle();casa(H,bin,LM);spazio();costruisciPosa();costruisciLogo();
  refRT=new T.WebGLRenderTarget(8,8,{type:T.HalfFloatType,generateMipmaps:true,minFilter:T.LinearMipmapLinearFilter});U.uRef.value=refRT.texture;
  misura();ambienti();
  got=tot;prog();ready=true;root.classList.remove('carica');root.classList.add('tre');testi(true);requestAnimationFrame(giro);
}

function cieloEstelle(){
  const rt=new T.WebGLCubeRenderTarget(512,{type:T.HalfFloatType,generateMipmaps:true,minFilter:T.LinearMipmapLinearFilter});
  const s=new T.Scene(),g=new T.SphereGeometry(10,32,20);s.add(new T.Mesh(g,M.cielo()));new T.CubeCamera(.1,50,rt).update(R,s);skyM=rt.texture;
  const m=new T.Mesh(g,M.sfondo(skyM));m.frustumCulled=false;m.renderOrder=-10;scene.add(m);
  const n=2600,p=new Float32Array(n*3),k=new Float32Array(n*3);let sd=11;const r=()=>(sd=sd*16807%2147483647)/2147483647;
  for(let i=0;i<n;i++){const v=new T.Vector3(r()*2-1,r()*2-1,r()*2-1).normalize();if(i%3===0){const b=v.y*.86+v.x*.32-v.z*.38;v.x-=b*.32*.8;v.y-=b*.86*.8;v.z+=b*.38*.8;v.normalize()}
    v.multiplyScalar(100).toArray(p,i*3);k[i*3]=1.6+Math.pow(r(),9)*7.5;k[i*3+1]=r()<.3?1:0;k[i*3+2]=r()}
  const q=new T.BufferGeometry();q.setAttribute('position',new T.BufferAttribute(p,3));q.setAttribute('k',new T.BufferAttribute(k,3));const st=new T.Points(q,M.stelle());st.frustumCulled=false;st.renderOrder=-9;scene.add(st);
}

const BOX={L:[V(0,0,0),V(9,7.8,3.3),V(4.5,2.6,1.4)],K:[V(9.2,0,0),V(15,8,3.3),V(12,2.4,1.5)],B:[V(15.2,0,0),V(20.5,8,3.3),V(17.8,2.6,1.4)],E:[V(-60,-60,0),V(90,60,60),V(23,1,1.5)]};
for(const k in BOX){const[a,b,c]=BOX[k];BOX[k]=[a.clone().min(b),a.clone().max(b),c]}
function casa(H,bin,LM){
  house=new T.Group();scene.add(house);const TY={f:Float32Array,H:Uint16Array,B:Uint8Array};const setE=[];
  const pick={pick:'avorio',brown:'brown',gold:'gold',smer:'smeraldo',blue:'blu',deck:'miele'};
  for(const m of H.m){const g=new T.BufferGeometry();
    g.setAttribute('position',new T.BufferAttribute(new Float32Array(bin,m.p,m.n*3),3));g.setAttribute('normal',new T.BufferAttribute(new Int8Array(bin,m.N,m.n*4),4,true));
    for(const k in m.a){const[o,s,t]=m.a[k];g.setAttribute(k,new T.BufferAttribute(new TY[t](bin,o,m.n*s),s,t!=='f'))}
    g.setIndex(new T.BufferAttribute(m.i[2]===2?new Uint16Array(bin,m.i[0],m.i[1]):new Uint32Array(bin,m.i[0],m.i[1]),1));
    let mt;const box=BOX[m.g];
    if(m.k==='t'){const f=FL[pick[m.s]];mt=M.piastrella({a:tiles[f[0]],ca:f[1],ra:f[2],lm:LM[m.g],box,s:m.s==='brown'&&m.g!=='B'?2.667:m.s==='smer'||m.s==='blue'&&m.g==='B'?2.667:1,gl:m.s==='deck'?.6:1.5});if(m.s==='pick')floorM=mt}
    else if(m.k==='x')mt=M.trama({map:tiles[m.tex]});else mt=M.finitura({lm:m.k==='f'?LM[m.g]:null,box});
    if(mt.uniforms.uEnv)setE.push([mt,m.g]);const o=new T.Mesh(g,mt);o.frustumCulled=false;o.userData.g=m.g;house.add(o)}
  const vt=(x0,x1,g)=>{const m=M.vetro({box:BOX[g]});setE.push([m,g]);const w=new T.Mesh(new T.PlaneGeometry(x1-x0,3.2),m);w.position.copy(V((x0+x1)/2,-.01,1.65));w.renderOrder=5;w.userData.vetro=1;house.add(w)};
  vt(0,3,'L');vt(3,6,'L');vt(6,9,'L');vt(9.2,12.1,'K');vt(12.1,15,'K');
  {const m=M.vetro({box:BOX.B});setE.push([m,'B']);const w=new T.Mesh(new T.PlaneGeometry(1.5,2.3),m);w.position.copy(V(18.75,7.25,1.16));w.rotation.y=Math.PI/2;w.renderOrder=6;w.userData.vetro=1;house.add(w)}
  const ac=new T.Mesh(new T.PlaneGeometry(7.1,6.3),M.acqua());ac.rotation.x=-Math.PI/2;ac.position.copy(V(26.45,6.35,-.002));house.add(ac);
  house.userData.env=setE;
  // disegno in oro
  const e=new Float32Array(bin,H.e[0],H.e[1]*3),t=new Float32Array(H.e[1]*2);
  for(let i=0;i<H.e[1];i++){t[i*2]=i%2;t[i*2+1]=cl((e[(i-i%2)*3]+6)/36)}
  const lg=new T.BufferGeometry();lg.setAttribute('position',new T.BufferAttribute(e,3));lg.setAttribute('t',new T.BufferAttribute(t,2));wire=new T.LineSegments(lg,M.linee());wire.frustumCulled=false;wire.renderOrder=8;scene.add(wire);
}
function ambienti(){ // riflessi delle stanze, fotografati una volta all'avvio
  const b=U.uBuild.value;U.uBuild.value=1;U.uOut.value=0;U.uRefOn.value=0;house.visible=true;wire.visible=false;for(const[m,g]of house.userData.env)m.uniforms.uEnv.value=skyM;
  for(const g in BOX){const rt=new T.WebGLCubeRenderTarget(256,{type:T.HalfFloatType,generateMipmaps:true,minFilter:T.LinearMipmapLinearFilter});const c=new T.CubeCamera(.05,400,rt);c.position.copy(BOX[g][2]);scene.add(c);house.traverse(o=>{if(o.userData.vetro)o.visible=false});c.update(R,scene);scene.remove(c);house.traverse(o=>o.visible=true);envs[g]=rt.texture}
  for(const[m,g]of house.userData.env)m.uniforms.uEnv.value=envs[g];U.uBuild.value=b;U.uOut.value=1;
}
function spazio(){
  planet=new T.Group();planet.position.copy(PC);const g=new T.SphereGeometry(PR,96,64);const pm=new T.Mesh(g,M.pianeta(tiles.blu));planet.add(pm);
  const a=new T.Mesh(new T.SphereGeometry(PR*1.13,64,40),M.alone());planet.add(a);scene.add(planet);
  // anello di lastre
  const rg=new T.Group();rg.position.copy(PC);rg.rotation.set(.42,0,-.16);scene.add(rg);let sd=5;const r=()=>(sd=sd*16807%2147483647)/2147483647;const o=new T.Object3D();
  GAL.forEach(([n,c],j)=>{const N=330,m=new T.InstancedMesh(new T.BoxGeometry(1,2,.035),M.lastraSpazio(tiles[n],c,true),N);m.material.uniforms.uK.value=.22;
    for(let i=0;i<N;i++){const q=Math.floor(r()*7),R0=[49,52,55,59.5,63,66.5,70][q]+(r()-.5)*.7,a=r()*6.2832;o.position.set(Math.cos(a)*R0,(r()+r()-1)*.55,Math.sin(a)*R0);o.rotation.set(-Math.PI/2+(r()-.5)*.55,(r()-.5)*.55,-a+(r()<.5?Math.PI/2:0),'YXZ');o.rotation.set(-Math.PI/2+(r()-.5)*.5,-a,(r()-.5)*.3,'YXZ');const s=.45+Math.pow(r(),3)*1.35;o.scale.set(s,s,1);o.updateMatrix();m.setMatrixAt(i,o.matrix)}
    m.frustumCulled=false;rg.add(m)});ring=rg;
  // polvere dell'anello
  const n=2400,p=new Float32Array(n*3),k=new Float32Array(n*3);for(let i=0;i<n;i++){const a=r()*6.2832,R0=(r()<.6?49+r()*12:62+r()*11);p.set([Math.cos(a)*R0,(r()+r()-1)*1.0,Math.sin(a)*R0],i*3);k[i*3]=.09+r()*.16;k[i*3+1]=r();k[i*3+2]=r()}
  const dg=new T.BufferGeometry();dg.setAttribute('position',new T.BufferAttribute(p,3));dg.setAttribute('k',new T.BufferAttribute(k,3));
  const dm=new T.ShaderMaterial({transparent:true,depthWrite:false,blending:T.AdditiveBlending,uniforms:U,vertexShader:`attribute vec3 k;varying vec3 c;uniform vec2 uPx;void main(){vec4 m=modelViewMatrix*vec4(position,1.);gl_Position=projectionMatrix*m;float s=k.x*uPx.y/-m.z;gl_PointSize=clamp(s,1.,9.*uPx.x);c=mix(vec3(.9,.75,.5),vec3(.6,.7,1.),k.y)*min(s,1.)*.5*smoothstep(1.,6.,-m.z);}`,fragmentShader:`precision highp float;varying vec3 c;void main(){vec2 p=gl_PointCoord-.5;gl_FragColor=vec4(c*exp(-dot(p,p)*14.),1.);}`});
  const dp=new T.Points(dg,dm);dp.frustumCulled=false;rg.add(dp);
  // lastre protagoniste
  const bg=new T.BoxGeometry(2.2,4.4,.05);GAL.forEach(([n,c],i)=>{const m=new T.Mesh(bg,M.lastraSpazio(tiles[n],c,false));m.userData={k:1.07+i*.135,s:i%2?1:-1};m.frustumCulled=false;scene.add(m);gal.push(m)});
}
function costruisciPosa(){
  posa=new T.Group();posa.position.copy(V(38,-2,0));scene.add(posa);
  const a=new T.Mesh(new T.BoxGeometry(3.7,.22,3.7),M.strato(0,tiles.massetto)),b=new T.Mesh(new T.BoxGeometry(3.62,.05,3.62),M.strato(1,tiles.massetto));posa.add(a,b);
  const L=[],g=new T.BoxGeometry(.594,1.194,.045);const mt=M.lastraSpazio(tiles.avorio,4,true);mt.uniforms.uK.value=.45;const im=new T.InstancedMesh(g,mt,18);im.frustumCulled=false;posa.add(im);
  for(let i=0;i<6;i++)for(let j=0;j<3;j++)L.push({x:-1.5+i*.6,z:-1.2+j*1.2,o:(i+j*2.2)/11,r:((i*7+j*3)%2)});
  const gr=new T.Mesh(new T.BoxGeometry(3.585,.041,3.585),new T.ShaderMaterial({uniforms:Object.assign({uV:{value:0}},U),vertexShader:'varying vec3 o;void main(){o=position;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',fragmentShader:`precision highp float;varying vec3 o;uniform float uV,uOut;void main(){float e=-2.+uV*4.4-o.x-.25*o.z;if(e<0.)discard;vec3 c=vec3(.80,.75,.66)+vec3(1.,.6,.2)*exp(-e*5.)*step(uV,.99);gl_FragColor=vec4(c,1.);}`}));posa.add(gr);
  posa.userData={a,b,im,gr,L};
}
function costruisciLogo(){
  logo=new T.Group();const sh=pts=>{const s=new T.Shape();pts.forEach(([x,y],i)=>i?s.lineTo(x,-y):s.moveTo(x,-y));return s};const ex={depth:9,bevelEnabled:true,bevelSize:.7,bevelThickness:.9,bevelSegments:3,curveSegments:40};
  const oro=M.metallo([1,.70,.28]),arg=M.metallo([.86,.89,.98]);
  const l=sh([[2,10],[16,10],[16,62],[40,62],[40,74],[2,74]]);const d=new T.Shape();d.moveTo(44,-10);d.lineTo(58,-10);d.absarc(58,-42,32,Math.PI/2,-Math.PI/2,true);d.lineTo(44,-74);d.lineTo(44,-10);const h=new T.Path();h.moveTo(56,-22);h.lineTo(56,-62);h.lineTo(58,-62);h.absarc(58,-42,20,-Math.PI/2,Math.PI/2,false);h.lineTo(56,-22);d.holes.push(h);
  const add=(s,m)=>{const g=new T.ExtrudeGeometry(s,ex),o=new T.Mesh(g,m);logo.add(o);return o};add(l,oro);add(d,arg);
  const c=Math.SQRT1_2,rot=(x,y)=>{x-=126;y-=42;return[126+c*x-c*y,42+c*x+c*y]};   // rombo delle quattro piastrelle
  const q=[[106,22,oro],[127.6,22,arg],[106,43.6,arg],[127.6,43.6,oro]];q.forEach(([x,y,m])=>{const w=18.4;add(sh([rot(x,y),rot(x+w,y),rot(x+w,y+w),rot(x,y+w)]),m)});
  logo.children.forEach(o=>{o.position.set(-79,42,-4)});logo.scale.setScalar(.034);logo.userData.m=[oro,arg];scene.add(logo);
  const cv=document.createElement('canvas');cv.width=1024;cv.height=128;const x=cv.getContext('2d');x.fillStyle='#fff';x.font='500 84px Montserrat, sans-serif';x.textAlign='center';x.textBaseline='middle';try{x.letterSpacing='34px'}catch(e){}x.fillText('CERAMICHE',528,68);const t=new T.CanvasTexture(cv);t.anisotropy=4;
  const w=new T.Mesh(new T.PlaneGeometry(156,19.5),new T.MeshBasicMaterial({map:t,transparent:true,depthWrite:false,color:0xe9e4da}));w.position.set(0,-52,2);logo.add(w);logo.userData.w=w;
}

/* ---------- scorrimento, misure ---------- */
let sez=[],p=0,pt=0,W=1,H=1,dpr=1,fovK=1,giuA=0;
function misura(){W=innerWidth;H=canvas.clientHeight||innerHeight;R.setPixelRatio(dpr);R.setSize(W,H,false);cam.aspect=W/H;const pr=R.getDrawingBufferSize(new T.Vector2());refRT.setSize(Math.max(8,pr.x>>1),Math.max(8,pr.y>>1));U.uPx.value.set(dpr,pr.y/(2*Math.tan(.44)));fovK=cam.aspect<.75?62:cam.aspect<1.2?54:46;const s=scrollY;sez=$$('main>section').map(e=>[e.offsetTop,e.offsetHeight,+e.dataset.n])}
function leggi(){const y=scrollY,m=document.documentElement.scrollHeight-innerHeight;const n=sez.length;for(let i=0;i<n;i++){const[a,h,k]=sez[i];const last=i===n-1,e=last?Math.max(1,h-innerHeight):h;if(y<a+h||last)return k+cl((y-a)/e)}return 0}
export function vai(q,istant){const i=Math.min(sez.length-1,Math.floor(q)),[a,h]=sez[i],e=i===sez.length-1?Math.max(1,h-innerHeight):h;scrollTo({top:a+(q-i)*e+1,behavior:istant||quiet?'auto':'smooth'})}

/* ---------- sguardo libero e dettagli ---------- */
let mx=0,my=0,gx=0,gy=0,drag=null,det=null,detK=0;
addEventListener('pointermove',e=>{if(e.pointerType==='mouse'&&!drag){mx=e.clientX/W*2-1;my=e.clientY/H*2-1}if(drag&&e.pointerId===drag.id){gx=cl(drag.gx-(e.clientX-drag.x)/W*2.2,-1.5,1.5);gy=cl(drag.gy-(e.clientY-drag.y)/H*(e.pointerType==='mouse'?.9:0),-.35,.35)}},{passive:true});
$('#percorso').addEventListener('pointerdown',e=>{if(e.target.closest('a,button,summary,details,.scheda'))return;drag={id:e.pointerId,x:e.clientX,y:e.clientY,gx,gy};root.classList.add('trascina')});
const su=()=>{drag=null;root.classList.remove('trascina')};addEventListener('pointerup',su);addEventListener('pointercancel',su);
const punti=$('#punti');DET.forEach((d,i)=>{const b=document.createElement('button');b.type='button';b.className='punto';b.setAttribute('aria-label','Dettaglio: '+d.t);b.innerHTML='<i></i><span>'+d.t+'</span>';b.onclick=()=>apri(i);punti.append(b);d.b=b;d.v=V(...d.at);d.c=V(...d.cam);b.hidden=true});
function apri(i){det=DET[i];ferma();gx=gy=0;$('#sch-t').textContent=det.t;$('#sch-d').textContent=det.d;$('#scheda').classList.add('su');$('#scheda').inert=false;root.classList.add('dettaglio');setTimeout(()=>$('#sch-x').focus({preventScroll:true}),320)}
function chiudi(f){if(!det)return;const b=det.b;det.chiude=1;$('#scheda').classList.remove('su');$('#scheda').inert=true;root.classList.remove('dettaglio');det=null;if(f)setTimeout(()=>b.hidden||b.focus({preventScroll:true}),900)}
$('#sch-x').onclick=()=>chiudi(1);addEventListener('keydown',e=>{if(e.key==='Escape'){chiudi(1);menu(false)}});

/* ---------- cambio pavimento ---------- */
let wave=null,pav='avorio';
$$('#campioni button').forEach(b=>b.onclick=()=>{const k=b.dataset.p;if(k===pav||!floorM)return;const u=floorM.uniforms;if(wave)fineOnda();const f=FL[k];u.uB.value=tiles[f[0]];u.uCb.value=f[1];u.uRb.value=f[2];const v=V(4.6,3,0);u.uWc.value.set(v.x,v.z);wave={t:0,k};pav=k;$$('#campioni button').forEach(q=>q.setAttribute('aria-pressed',q===b));$('#pav-nome').textContent=b.dataset.n});
function fineOnda(){const u=floorM.uniforms;u.uA.value=u.uB.value;u.uCa.value=u.uCb.value;u.uRa.value=u.uRb.value;u.uW.value=0;wave=null}

/* ---------- testi, capitoli, visita guidata ---------- */
const beats=$$('.scena').map(e=>({e,a:+e.dataset.a,b:+e.dataset.b,on:null}));const cap=$$('#mappa a');let capN=-1;
function testi(force){for(const s of beats){const on=pt>=s.a&&pt<s.b&&!det;if(on!==s.on||force){s.on=on;s.e.classList.toggle('on',on);s.e.inert=!on;s.e.classList.toggle('via',pt>=s.b)}}
  const n=Math.min(8,Math.floor(pt+.02));if(n!==capN){capN=n;cap.forEach((c,i)=>i===n?c.setAttribute('aria-current','step'):c.removeAttribute('aria-current'));$('#cap').textContent=cap[n].textContent}
  $('#filo').style.transform=`scaleY(${cl(pt/9)})`;root.classList.toggle('partito',pt>.06)}
cap.forEach((c,i)=>c.onclick=e=>{e.preventDefault();menu(false);chiudi();ferma();const q=+c.dataset.v;Math.abs(q-pt)>1.2?tuffo(q):vai(q)});
$$('[data-vai]').forEach(b=>b.addEventListener('click',e=>{e.preventDefault();ferma();const q=+b.dataset.vai;Math.abs(q-pt)>1.2?tuffo(q):vai(q)}));
function tuffo(q){root.classList.add('buio');setTimeout(()=>{vai(q,true);pt=leggi();p=pt;testi();setTimeout(()=>root.classList.remove('buio'),120)},quiet?0:420)}
function menu(o){root.classList.toggle('menu',o);$('#apri-menu').setAttribute('aria-expanded',o);$('#mappa').inert=!o&&matchMedia('(max-width:899px)').matches}
$('#apri-menu').onclick=()=>menu(!root.classList.contains('menu'));
let guida=false,gyy=0;const VEL=[.10,.045,.11,.075,.085,.08,.10,.055,.10];
function ferma(){if(!guida)return;guida=false;root.classList.remove('guidata');$$('[data-guida]').forEach(b=>{b.setAttribute('aria-pressed','false');b.querySelector('span').textContent='Visita guidata'})}
$$('[data-guida]').forEach(b=>b.onclick=()=>{if(guida)return ferma();if(pt>8.9){tuffo(0)}guida=true;gyy=scrollY;root.classList.add('guidata');chiudi();$$('[data-guida]').forEach(q=>{q.setAttribute('aria-pressed','true');q.querySelector('span').textContent='Pausa'})});
for(const e of['wheel','touchmove'])addEventListener(e,()=>{ferma()},{passive:true});addEventListener('keydown',e=>{if(/Arrow|Page|Home|End/.test(e.key))ferma()});
addEventListener('scroll',()=>{if(det&&Math.abs(scrollY-(det.y??(det.y=scrollY)))>60){det.y=undefined;chiudi()}},{passive:true});
addEventListener('resize',()=>{if(!ready)return;if(innerWidth===W&&Math.abs(innerHeight-H)<140)return;const q=pt;misura();vai(q,true)});

/* ---------- un fotogramma ---------- */
const P=new T.Vector3(),L=new T.Vector3(),F=new T.Vector3(),S=new T.Vector3(),UP=new T.Vector3(0,1,0),t1=new T.Vector3(),t2=new T.Vector3(),O=new T.Object3D(),bias=new T.Matrix4().set(.5,0,0,.5,0,.5,0,.5,0,0,.5,.5,0,0,0,1);
let last=0,lento=0,conta=0,pausa=0;
function giro(t){requestAnimationFrame(giro);if(!ready||document.hidden)return;const raw=t-last;last=t;const dt=Math.min(.05,raw/1000);
  // qualità: se il telefono fatica, si alleggerisce da sola
  if(raw<250){lento=mix(lento,raw,.04);if(++conta>90&&lento>25&&dpr>.8&&!window.__ferma){dpr=Math.max(.8,dpr*.82);conta=0;lento=16;misura()}}
  if(guida){const m=document.documentElement.scrollHeight-innerHeight,i=Math.min(8,Math.floor(pt)),h=sez[i][1];gyy+=VEL[i]*h*dt;scrollTo({top:gyy,behavior:'instant'});if(gyy>=m)ferma()}
  pt=leggi();p=quiet?pt:mix(p,pt,1-Math.exp(-dt*5.2));if(Math.abs(p-pt)<1e-5)p=pt;disegna(p,t/1000,dt)}
function disegna(p,time,dt){
  U.uTime.value=quiet?0:time%1000;
  if(!drag){gx*=Math.exp(-dt*.7);gy*=Math.exp(-dt*.7)}
  herm(KP,TP,p,P);herm(KL,TL,p,L);
  // sui telefoni si sta un passo più indietro dal logo e dalla casa vista da fuori
  {const st=cl((1.15-cam.aspect)/.6),k=st*(.62*ss(1.9,2.1,p)*(1-ss(2.62,2.86,p))+.75*ss(7.95,8.3,p));if(k>0)P.sub(L).multiplyScalar(1+k).add(L);
   if(st>0&&p>6.8&&p<8)P.sub(L).multiplyScalar(1+.55*st*ss(6.86,7,p)*(1-ss(7.85,7.98,p))).add(L)}
  detK=mix(detK,det?1:0,1-Math.exp(-dt*3.2));if(det){t1.copy(det.c);t2.copy(det.v);disegna.c=(disegna.c||P.clone()).lerp(t1,detK<.05?1:.12);disegna.l=(disegna.l||L.clone()).lerp(t2,detK<.05?1:.12)}
  if(detK>.001&&disegna.c){const k=ss(0,1,detK);P.lerp(disegna.c,k);L.lerp(disegna.l,k)}
  F.copy(L).sub(P);const D=F.length();F.normalize();S.crossVectors(F,UP).normalize();
  const inn=ss(2.95,3.1,p)*(1-ss(6.8,7,p)),wob=quiet?0:1;const yaw=-(gx+mx*.045*wob)-Math.sin(time*.23)*.012*wob,pit=-(gy+my*.03*wob)+Math.sin(time*.31)*.006*wob;
  F.applyAxisAngle(UP,yaw).applyAxisAngle(S,pit);
  // sul telefono la scena si alza per lasciare posto ai testi
  cam.fov=mix(fovK,fovK+(cam.aspect<.75?12:14),inn);cam.position.copy(P);cam.up.set(0,1,0);cam.lookAt(t1.copy(P).add(F));const lift=cam.aspect<.75?mix(.11,.24,ss(8.1,8.5,p)):0,side=cam.aspect>1.2?-(.10+.06*ss(6.9,7.05,p)*(1-ss(7.9,8.1,p))):0;cam.setViewOffset(W,H,side*W*(det?.4:1),lift*H,W,H);cam.updateMatrixWorld();
  // attori
  const bu=ss(2.38,2.86,p);U.uBuild.value=p>2.86?1:bu;house.visible=p>2.36;const wu=wire.material.uniforms;wu.uD.value=ss(1.74,2.36,p);wu.uA.value=1-ss(2.86,2.98,p);wire.visible=p>1.7&&p<2.99;
  planet.rotation.y=.5+(quiet?0:time*.004)+p*.05;ring.rotation.y=(quiet?0:time*.006)+p*.02;const fuori=p<2.99||p>5.2;planet.visible=ring.visible=fuori||p<3.2;ring.visible=p<2.2||p>5.9;
  // logo: apre il viaggio e torna alla fine
  const L1=1-ss(.42,.72,p),L2=ss(8.45,8.8,p);logo.visible=L1>0.01||L2>.01;
  if(logo.visible){if(L2>0){t1.copy(V(9.0,3.6,9.3));logo.position.copy(t1);logo.quaternion.copy(cam.quaternion);logo.scale.setScalar(.076*mix(.8,1,L2));logo.userData.m.forEach(m=>m.uniforms.uF.value=L2);logo.userData.w.material.opacity=L2}
    else{const dl=mix(11.5,2.2,ss(.12,.72,p)),wd=2*dl*Math.tan(cam.fov*Math.PI/360)*cam.aspect;cam.getWorldDirection(t2);logo.position.copy(cam.position).addScaledVector(t2,11.5-ss(.1,.72,p)*9).addScaledVector(UP,1.55*(1-ss(0,.7,p)));logo.quaternion.copy(cam.quaternion);logo.rotateY(Math.sin((quiet?0:time)*.35)*.22-.12);
      const sc=Math.min(.040,2*11.5*Math.tan(cam.fov*Math.PI/360)*cam.aspect*.80/158);logo.scale.setScalar(sc);logo.userData.m.forEach(m=>m.uniforms.uF.value=L1);logo.userData.w.material.opacity=L1}}
  // galleria: ogni lastra arriva, si mostra e passa di lato
  gal.forEach((m,i)=>{const q=p-m.userData.k;m.visible=q>-.30&&q<.20;if(!m.visible)return;const pk=m.userData.k;herm(KP,TP,pk+.0,t1);herm(KL,TL,pk+.0,t2);t2.sub(t1).normalize();const sd=S.crossVectors(t2,UP).normalize();const s=m.userData.s,near=mix(40,7.2,ss(-.30,-.03,q)),off=s*(.25+9*ss(.035,.16,q)+7*(1-ss(-.30,-.06,q)));
    m.position.copy(t1).addScaledVector(t2,near).addScaledVector(sd,off+(cam.aspect>1.2?1.5:0)).addScaledVector(UP,(cam.aspect<.75?.0:0)+Math.sin(time*.5+i)*.06*wob);
    m.lookAt(P);m.rotateY(s*(-.42+1.9*(1-ss(-.30,-.02,q))+.35*ss(-.02,.12,q)));m.rotateZ(s*.05)});
  // posa
  const on=p>6.3&&p<8.4;posa.visible=on;if(on){const u=posa.userData,q=p-7;const k0=ss(-.12,.14,q),k1=ss(.16,.34,q),k3=ss(.70,.86,q);u.a.material.uniforms.uV.value=k0;u.b.material.uniforms.uV.value=k1;u.gr.material.uniforms.uV.value=k3;u.a.position.y=-.11;u.b.position.y=.025;u.b.visible=k1>0;u.gr.visible=k3>0;u.gr.position.y=.071;
    u.L.forEach((l,i)=>{const e=cl((q-.36-l.o*.20)/.12),f=1-Math.pow(1-e,3);const h=(1-f)*(3.2+(i%4)*.5);O.position.set(l.x+(1-f)*(i%2?.9:-.9),.073+h,l.z+(1-f)*-.6);O.rotation.set((1-f)*1.1*(i%3-1),(l.r?Math.PI:0)+(1-f)*.9,(1-f)*.7*(i%2?1:-1));O.rotateX(-Math.PI/2);O.scale.setScalar(e>0?1:1e-4);O.updateMatrix();u.im.setMatrixAt(i,O.matrix)});u.im.instanceMatrix.needsUpdate=true}
  if(wave){wave.t+=dt;floorM.uniforms.uW.value=wave.t*(3+wave.t*4.5);if(floorM.uniforms.uW.value>14)fineOnda()}
  U.uExp.value=.92+.30*ss(3.8,4.1,p)*(1-ss(5.72,5.96,p));
  // riflesso del pavimento
  R.info.reset();const rif=house.visible&&cam.position.y<6&&cam.position.y>.02&&p>2.9&&p<7&&!(window.__norif);U.uRefOn.value=rif?1:0;
  if(rif){mcam.copy(cam,false);t1.copy(cam.position);t1.y*=-1;cam.getWorldDirection(t2);t2.y*=-1;mcam.position.copy(t1);mcam.up.set(0,-1,0);const u=new T.Vector3(0,1,0).applyQuaternion(cam.quaternion);u.y*=-1;mcam.up.copy(u);mcam.lookAt(t1.add(t2));mcam.updateMatrixWorld();mcam.matrixWorldInverse.copy(mcam.matrixWorld).invert();
    // la vista riflessa è speculare: si ribalta in orizzontale la proiezione solo nella lettura
    mcam.projectionMatrix.copy(cam.projectionMatrix);mcam.projectionMatrix.elements[8]*=-1;mcam.projectionMatrixInverse.copy(mcam.projectionMatrix).invert();U.uRefM.value.copy(bias).multiply(mcam.projectionMatrix).multiply(mcam.matrixWorldInverse);
    U.uMirror.value=1;U.uOut.value=0;U.uRefOn.value=0;U.uRef.value=null;R.setRenderTarget(refRT);R.clear();R.render(scene,mcam);R.setRenderTarget(null);U.uRef.value=refRT.texture;U.uMirror.value=0;U.uOut.value=1;U.uRefOn.value=1}
  R.render(scene,cam);segna(p);testi();
}
function segna(p){for(const d of DET){const vis=p>d.p[0]&&p<d.p[1]&&!det&&Math.abs(p-pt)<.12;let ok=false;if(vis){t1.copy(d.v).project(cam);ok=t1.z<1&&Math.abs(t1.x)<.92&&t1.y<.72&&t1.y>(cam.aspect<.75?-.30:-.82);if(ok&&cam.aspect>.75&&(t1.x*.5+.5)*W<470&&(-t1.y*.5+.5)*H>H-300)ok=false;if(ok){d.b.style.transform=`translate(${((t1.x*.5+.5)*W).toFixed(1)}px,${((-t1.y*.5+.5)*H).toFixed(1)}px)`;d.b.classList.toggle('sx',t1.x>.35)}}if(d.b.hidden===ok)d.b.hidden=!ok}}
window.__ld={vai:(q)=>{vai(q,true);pt=leggi();p=q;pt=q},fermo:(q,time=3)=>{window.__ferma=1;ready=false;vai(q,true);pt=p=q;detK=det?1:0;if(det){disegna.c=det.c.clone();disegna.l=det.v.clone()}disegna(q,time,.016);return R.info.render},apri,dpr:x=>{dpr=x;misura()},get p(){return p},info:()=>({...R.info.render,tex:R.info.memory.textures})};

menu(false);
dpr=Math.min(devicePixelRatio||1,matchMedia('(pointer:coarse)').matches?1.8:2);if(window.__dpr)dpr=window.__dpr;
history.scrollRestoration='manual';
(document.fonts?Promise.race([document.fonts.load('500 84px Montserrat'),new Promise(r=>setTimeout(r,2500))]):Promise.resolve()).catch(()=>{}).then(avvia).catch(piatto);
