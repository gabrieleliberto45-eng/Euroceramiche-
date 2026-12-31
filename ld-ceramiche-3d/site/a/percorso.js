// LD Ceramiche – Dall'idea alla posa. Percorso 3D guidato dallo scorrimento.
import * as T from './three.module.min.js';
import * as M from './materie.js';
const $=s=>document.querySelector(s),$$=s=>[...document.querySelectorAll(s)];
const B=import.meta.url.replace(/[^/]*$/,''),U=M.U,root=document.documentElement;
const quiet=matchMedia('(prefers-reduced-motion: reduce)').matches;
const V=(x,y,z)=>new T.Vector3(x,z,-y);            // coordinate di cantiere (x est, y nord, z alto)
const cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)),ss=(a,b,x)=>{x=cl((x-a)/(b-a));return x*x*(3-2*x)},mix=(a,b,t)=>a+(b-a)*t;

/* ---------- percorso della camera: [momento, posizione, punto guardato] ---------- */
// Al chiuso: stessa visita, ma il viale di lastre, la posa e i contatti stanno in uno showroom coperto (html data-luogo="chiuso")
const CHIUSO=root.dataset.luogo==='chiuso';const TAGLIO=5.96,DX=-40,DY=5.5;  // la posa si sposta dentro lo showroom
const G=-1.05;                                       // quota della corte (la casa sta a 0)
const NL=6,PX=i=>-50+6.5*i;                         // versione all'aperto: lastre protagoniste lungo il viale
const K=[
 [0,   [-73.5,2.6,.75],[-62,3.5,1.0]],
 [.34, [-70.5,.6,.7],[-60,3.4,.85]],
 [.62, [-64,-1.6,.65],[-51,4.2,.6]],
 [.86, [-59.4,1.9,.62],[-50,5.4,.55]],
 ...[...Array(NL).keys()].map(i=>[1.07+i*.135,[PX(i)-5.3,3.6+(i%2?.5:-.5),.62],[PX(i),3.6+(i%2?-1.7:1.7),.55]]),
 [1.88,[-14.5,1.2,1.3],[2,3.4,1.0]],
 [2.08,[-17,-12,7],[9,3,0]],
 [2.35,[-12,-26,12],[11.5,3,0]],
 [2.68,[-23,-17,6.5],[8,3.6,.6]],
 [2.86,[-20.5,-2,1.1],[2,4,1.1]],
 [2.95,[-14,2.9,.75],[1,3.8,1.1]],
 [3.03,[-9,3.3,1.0],[3,4.0,1.3]],
 [3.10,[-5.2,3.35,1.65],[4,4.2,1.2]],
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
 [6.0, [20.8,2.8,1.6],[29,8,1.2]],
 [6.3, [21.9,1.0,1.7],[36,14,1.0]],
 [6.62,[23.6,.5,1.75],[48,18,.6]],
 [6.86,[29.4,-1.6,1.7],[38,-2.4,-.2]],
 [7.0, [34.2,-6.0,2.2],[38,-2,-.35]],
 [7.45,[36.8,-7.2,2.0],[38,-2,-.4]],
 [7.8, [40.2,-6.6,1.8],[38,-2,-.45]],
 [7.95,[42,-10,3.4],[34,-2,.6]],
 [8.25,[18,-44,13],[14,6,1]],
 [8.6, [-24,-37,9.5],[5,-2,1]],
 [9,   [-31,-34,8],[1,-3.5,1.1]]
];
/* Al chiuso si segue una strada: andata lungo un lato, curva, ritorno lungo l'altro, poi si sale sopra l'isola centrale verso la casa.
   Le esposizioni stanno sempre a destra, lo sguardo resta fermo rispetto al passo: niente sbandate. Misure uguali a giro.py. */
const GIRO={yc:3.6,ra:4.2,xe:-17,xo:-66,via:-64,off:42*Math.PI/180};
function strada(s){const{yc,ra,xe,via}=GIRO,xf=-55,r=2.1;let l=xe-via;if(s<l)return[via+s,yc-ra,0];s-=l;l=Math.PI*ra;if(s<l){const a=s/ra;return[xe+ra*Math.sin(a),yc-ra*Math.cos(a),a]}s-=l;l=xe-xf;if(s<l)return[xe-s,yc+ra,Math.PI];
 s-=l;l=Math.PI*r;if(s<l){const a=s/r;return[xf-r*Math.sin(a),yc+ra-r+r*Math.cos(a),Math.PI+a]}s-=l;return[xf+s,yc+ra-2*r,2*Math.PI]}
function passeggiata(){const{ra,xe,via}=GIRO,A=xe-via,C=A+Math.PI*ra,D=C+(xe+55),E=D+Math.PI*2.1,N=[[.80,0,26]];
 for(let i=0;i<6;i++)N.push([1.03+i*.042,-57.5+6.6*i-via,62]);for(let i=0;i<6;i++)N.push([1.39+i*.042,C+xe+21+6.6*i,62]);N.push([1.625,D,75],[1.72,E,110],[1.875,E+39,40]);
 const o=[];for(let q=.80,i=0;q<1.8751;q+=.0075){while(i<N.length-2&&q>N[i+1][0])i++;const[a,u,m]=N[i],[b,v,n]=N[i+1],h=b-a,t=(q-a)/h,t2=t*t,t3=t2*t,s=u*(2*t3-3*t2+1)+m*h*(t3-2*t2+t)+v*(3*t2-2*t3)+n*h*(t3-t2);const[x,y,c]=strada(s);
  const su=ss(1.625,1.74,q),fine=q>1.75?ss(-20.6,-15.5,x):0,z=.62+2.95*su-1.95*fine,rad=Math.PI/180,g=q>1.24&&q<1.39?(-42+46*ss(1.24,1.29,q)+134*ss(1.302,1.39,q))*rad:c-GIRO.off*ss(.78,1.0,q)*(1-ss(1.615,1.71,q)),d=6+9*su;
  o.push([q,[x,y,z],[x+d*Math.cos(g),y+d*Math.sin(g),.55-.25*su+.75*fine]])}return o}
if(CHIUSO){const a=K.findIndex(k=>k[0]===.62),b=K.findIndex(k=>k[0]===2.08);K.splice(a,b-a,[.62,[-66.2,-1.1,.62],[-55,-.9,.6]],...passeggiata(),[1.93,[-14.3,3.1,1.5],[2,3.4,1.0]]);}
if(CHIUSO){const i=K.findIndex(k=>k[0]===5.86),dentro=K.filter(k=>k[0]>6.8&&k[0]<7.9).map(([q,a,b])=>[q,[a[0]+DX,a[1]+DY,a[2]],[b[0]+DX,b[1]+DY,b[2]]]);
 // niente terrazza: dal bagno si passa allo showroom con una dissolvenza bianca
 K.splice(i,99,[5.955,[18.0,2.5,1.55],[17.7,6.9,1.0]],[5.963,[-14.5,2.9,1.95],[-2,3.5,-.1]],[6.4,[-13,2.4,1.9],[-2,3.5,-.15]],...dentro,[8.0,[-7,-1.0,2.6],[-1,3.6,-.1]],[8.25,[-28,-.7,3.4],[-14,3.0,1.0]],[8.6,[-55,-.7,3.5],[-41,3.0,1.1]],[8.8,[-68.5,-.7,2.6],[-57,3.0,1.2]],[9,[-73,1.4,1.5],[-62,3.7,1.25]])}
const KT=K.map(k=>k[0]),KP=K.map(k=>V(...k[1])),KL=K.map(k=>V(...k[2]));
function tang(A){return A.map((a,i)=>{const p=Math.max(0,i-1),n=Math.min(A.length-1,i+1);if(p===i||n===i)return new T.Vector3();
  const d0=(KT[i]-KT[p]),d1=(KT[n]-KT[i]);const m0=a.clone().sub(A[p]).divideScalar(d0),m1=A[n].clone().sub(a).divideScalar(d1);const o=new T.Vector3();
  for(const c of'xyz'){const u=m0[c],v=m1[c];o[c]=u*v<=0?0:3*(d0+d1)/((2*d1+d0)/u+(d1+2*d0)/v)}return o})}   // senza oscillazioni: non attraversa mai i muri
const TP=tang(KP),TL=tang(KL);
function herm(A,TT,p,out){let i=0;while(i<KT.length-2&&p>KT[i+1])i++;const h=KT[i+1]-KT[i],t=cl((p-KT[i])/h),t2=t*t,t3=t2*t;
  return out.copy(A[i]).multiplyScalar(2*t3-3*t2+1).addScaledVector(TT[i],(t3-2*t2+t)*h).addScaledVector(A[i+1],-2*t3+3*t2).addScaledVector(TT[i+1],(t3-t2)*h)}

/* ---------- dettagli da toccare lungo il percorso ---------- */
const DET=[
 {p:[3.2,3.8],at:[6.9,7.74,2.2],cam:[5.9,5.2,1.7],t:'Parete a lastre',n:'v-brown',d:'Grandi lastre e poche fughe: la venatura corre libera. La luce radente, nascosta dietro il bordo, ne accende le venature.'},
 {p:[3.2,3.8],at:[3.1,3.2,.02],cam:[2.6,1.4,.95],t:'Posa e disegno',n:'*',d:'Ogni lastra ha una venatura diversa e viene ruotata: il disegno resta naturale e la fuga quasi scompare.'},
 {p:[3.2,3.8],at:[6.3,7.4,.45],cam:[5.3,5.5,1.0],t:'Base sospesa',d:'Il mobile staccato da terra lascia correre il pavimento fino al muro e fa sembrare la stanza più grande.'},
 {p:[4.05,4.75],at:[11.1,4.9,.6],cam:[10.0,2.9,1.25],t:'Isola rivestita',n:'v-gold',d:'Piano e fianchi nello stesso effetto onice: un unico blocco, facile da pulire e pronto per l’uso di ogni giorno.'},
 {p:[4.05,4.75],at:[13.3,7.95,1.25],cam:[12.9,5.9+.5,1.5],t:'Schienale',n:'v-smeraldo',d:'Tra base e pensili la lastra sostituisce le piastrelline: meno fughe, più disegno.'},
 {p:[5.02,5.76],at:[17.6,5.35,.5],cam:[16.7,3.2,1.25],t:'Vasca freestanding ovale',n:'vasca-ovale',d:'170×80 cm, bianco opaco. In abbinamento il miscelatore a pavimento, finitura bronzo spazzolato.'},
 {p:[5.02,5.76],at:[16.35,7.6,.72],cam:[16.4,5.0,1.45],t:'Mobile sospeso',n:'mobili',d:'Mobili bagno, lavabi d’appoggio e rubinetteria: dallo showroom esci con il bagno completo, non solo con le piastrelle.'},
 {p:[5.02,5.76],at:[19.7,7.2,2.5],cam:[18.7,4.5,1.75],t:'Zona doccia',n:'docce',d:'Set doccia con soffione a soffitto, finitura bronzo. Il rivestimento continua anche dentro la doccia.'},
];
if(!CHIUSO)DET.push(
 {p:[6.05,6.55],at:[23.6,1.4,.02],cam:[22.4,.0,1.2],t:'Effetto legno a spina',n:'v-miele',d:'Il disegno della spina francese su gres porcellanato: il calore del legno, la resistenza della ceramica.'},
 {p:[6.05,6.55],at:[23.6,3.3,.0],cam:[22.2,1.9,1.35],t:'Bordo vasca',n:'v-miele',d:'Il pavimento arriva fino all’acqua: una sola linea tra dentro e fuori.'});
const FL={avorio:['avorio',4,1],brown:['brown',4,1],gold:['gold',1,1],smeraldo:['smeraldo',1,1],blu:['blu',1,1],miele:['miele',1,0]};
const GAL=CHIUSO?   // [immagine, lastre affiancate, lucentezza]: i posti stanno in arredi.json
 [['avorio',4],['marquinia',1],['miele',1,.1],['smeraldo',1],['lume',1],['brown',4],['cotto',1,.06],['blu',1],['gold',1],['rovere',1,.08],['verde',1],['terrazzo',1,.12],['grigio',1],['rosa',1],['statuario',1],['quarzite',1],['travertino',1,.08],['cemento',1,.06]]
 :[['avorio',4],['brown',4],['smeraldo',1],['blu',1],['gold',1],['miele',1]];
const NUOVE=['lume','marquinia','verde','rovere','cotto','terrazzo','grigio','rosa','statuario','quarzite','travertino','cemento'],gal=n=>GAL.findIndex(g=>g[0]===n);
const FONDO=['lume','marquinia','verde','statuario','blu','quarzite'];   // parete di fondo: sei lastre giganti, da sinistra a destra
const RETRI=['brown','rosa','verde','travertino','blu','statuario'];   // il dietro delle quinte: altre lastre
const PARETI=['smeraldo','grigio','statuario','marquinia','rovere','quarzite','blu','rosa','lume','travertino','terrazzo','cemento','brown','avorio'];
const lastra=([t,c,k])=>{const m=M.lastraPiena(tiles[t],c,true);if(k)m.uniforms.uK.value=k;return m};

/* ---------- avvio ---------- */
let AR,salaG,salaC,mareM,R,cam,scene,house,wire,fuori,ombre,alberi=[],posa,logo,skyM,refRT,mcam,envs={},tiles={},floorM,ready=false;
const canvas=$('#scena');
function piatto(e){root.classList.add('piatto');root.classList.remove('carica','tre');console.warn('Versione senza 3D:',e&&e.message||e);$$('img[data-src]').forEach(i=>i.src=i.dataset.src)}
const bar=$('#barra');let got=0,tot=1;const prog=()=>{const k=cl(got/tot);bar.style.transform=`scaleX(${k})`;$('#perc').textContent=Math.round(k*100)+'%'};
const pesi={'villa.json':3e6,'arredi.json':17e5,'brown.webp':545e3,'avorio.webp':284e3,'blu.webp':283e3,'smeraldo.webp':17e4,'massetto.webp':19e4};
async function file(n){const r=await fetch(B+n);if(!r.ok)throw Error(n+' '+r.status);const x=await r.json();got+=pesi[n]||1e5;prog();return x}
async function tex(n,srgb=true,aniso=16){const im=new Image();im.crossOrigin='anonymous';im.src=B+n+'.webp';await im.decode();got+=pesi[n+'.webp']||1e5;prog();const t=new T.Texture(im);t.flipY=false;t.colorSpace=srgb?T.SRGBColorSpace:T.NoColorSpace;t.anisotropy=Math.min(aniso,R.capabilities.getMaxAnisotropy());
  if(!srgb){t.generateMipmaps=false;t.minFilter=T.LinearFilter}t.needsUpdate=true;R.initTexture(t);return t}

async function avvia(){
  R=new T.WebGLRenderer({canvas,antialias:true,powerPreference:'high-performance'});
  R.outputColorSpace=T.LinearSRGBColorSpace;R.toneMapping=T.NoToneMapping;R.autoClear=true;R.info.autoReset=false;
  canvas.addEventListener('webglcontextlost',e=>{e.preventDefault();ready=false;piatto('contesto perso')});
  cam=new T.PerspectiveCamera(50,1,.08,2600);mcam=new T.PerspectiveCamera();scene=new T.Scene();
  tot=3e6+545e3+284e3+283e3+17e4+19e4+1e5*(CHIUSO?46:15);
  const names=['avorio','brown','gold','smeraldo','blu','miele','massetto','bark','leaves','ceramic_vase_01','ceramic_vase_02','wooden_bowl_01','cielo'];
  const nuove=CHIUSO&&Promise.all(NUOVE.map(async n=>{tiles[n]=await tex('l/'+n+(tocco?'-m':''))}));
  const[H,bin,lL,lK,lB,lE,...tx]=await Promise.all([file('casa.json'),file('villa.json').then(j=>{const t=atob(j.b64),u=new Uint8Array(t.length);for(let i=0;i<u.length;i++)u[i]=t.charCodeAt(i);return u.buffer}),...['L','K','B','E'].map(g=>tex('lm_'+g,false)),...names.map(n=>tex(n))]);if(CHIUSO)await nuove;
  names.forEach((n,i)=>tiles[n]=tx[i]);for(const n of['massetto','bark','leaves']){tiles[n].wrapS=tiles[n].wrapT=T.RepeatWrapping;tiles[n].needsUpdate=true}const LM={L:lL,K:lK,B:lB,E:lE};
  tiles.cielo.wrapS=T.RepeatWrapping;tiles.cielo.needsUpdate=true;U.uSkyT.value=tiles.cielo;cielo();casa(H,bin,LM);if(CHIUSO){const t=U.uSala.value=await tex('sala',false);AR=await file('arredi.json');AR.luce=await tex('arredi',false);t.generateMipmaps=false;t.minFilter=T.LinearFilter;t.needsUpdate=true}corte();if(CHIUSO)sala();costruisciPosa();costruisciLogo();
  refRT=new T.WebGLRenderTarget(8,8,{type:T.HalfFloatType,generateMipmaps:true,minFilter:T.LinearMipmapLinearFilter});U.uRef.value=refRT.texture;
  misura();ambienti();if(CHIUSO)arredi();
  got=tot;prog();ready=true;root.classList.remove('carica');root.classList.add('tre');testi(true);requestAnimationFrame(giro);
}

function cielo(){
  const rt=new T.WebGLCubeRenderTarget(512,{type:T.HalfFloatType,generateMipmaps:true,minFilter:T.LinearMipmapLinearFilter}),g=new T.SphereGeometry(10,32,20),m=new T.Mesh(g,M.cielo());
  const s=new T.Scene();s.add(m);U.uOut.value=0;new T.CubeCamera(.1,50,rt).update(R,s);U.uOut.value=1;U.uSkyC.value=skyM=rt.texture;m.frustumCulled=false;m.renderOrder=-10;scene.add(m);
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
    if(mt.uniforms.uLg&&m.g==='E')mt.uniforms.uLg.value=1.45;if(mt.uniforms.uEnv)setE.push([mt,m.g]);const o=new T.Mesh(g,mt);o.frustumCulled=false;o.userData.g=m.g;o.userData.x=m.k==='x';house.add(o)}
  const vt=(x0,x1,g)=>{const m=M.vetro({box:BOX[g]});setE.push([m,g]);const w=new T.Mesh(new T.PlaneGeometry(x1-x0,3.2),m);w.position.copy(V((x0+x1)/2,-.01,1.65));w.renderOrder=5;w.userData.vetro=1;house.add(w)};
  vt(0,3,'L');vt(3,6,'L');vt(6,9,'L');vt(9.2,12.1,'K');vt(12.1,15,'K');
  {const m=M.vetro({box:BOX.B});setE.push([m,'B']);const w=new T.Mesh(new T.PlaneGeometry(1.5,2.3),m);w.position.copy(V(18.75,7.25,1.16));w.rotation.y=Math.PI/2;w.renderOrder=6;w.userData.vetro=1;house.add(w)}
  const ac=new T.Mesh(new T.PlaneGeometry(7.1,6.3),M.acqua());ac.rotation.x=-Math.PI/2;ac.position.copy(V(26.45,6.35,-.002));house.add(ac);
  // al chiuso la porta verso la terrazza diventa una parete di lastre
  if(CHIUSO){ac.visible=false;ac.userData.no=1;const pm=M.lastraPiena(tiles.blu,1);pm.uniforms.uK.value=.12;for(const y of[2.285,3.515]){const w=new T.Mesh(new T.BoxGeometry(1.226,2.86,.04),pm);w.position.copy(V(20.6,y,1.42));w.rotation.y=-Math.PI/2;w.frustumCulled=false;house.add(w)}}
  house.userData.env=setE;
  // il disegno: ogni spigolo diventa una linea di spessore costante
  const n=H.e[1]/2,e=new Float32Array(bin,H.e[0],H.e[1]*3),a=new Float32Array(n*12),b=new Float32Array(n*12),t=new Float32Array(n*16),ix=new Uint32Array(n*6);
  for(let i=0;i<n;i++){const A=e.subarray(i*6,i*6+3),C=e.subarray(i*6+3,i*6+6),f=cl((A[0]+6)/36);
    for(let k=0;k<4;k++){const fine=k>1;a.set(fine?C:A,(i*4+k)*3);b.set(fine?A:C,(i*4+k)*3);t.set([fine?1:0,f,fine?-1:1,k%2?1:-1],(i*4+k)*4)}ix.set([0,1,2,2,1,3].map(v=>v+i*4),i*6)}
  const lg=new T.BufferGeometry();lg.setAttribute('position',new T.BufferAttribute(a,3));lg.setAttribute('b',new T.BufferAttribute(b,3));lg.setAttribute('t',new T.BufferAttribute(t,4));lg.setIndex(new T.BufferAttribute(ix,1));
  wire=new T.Mesh(lg,M.linee());wire.frustumCulled=false;wire.renderOrder=8;scene.add(wire);
}
function ambienti(){ // riflessi delle stanze, fotografati una volta all'avvio
  if(CHIUSO){salaG.visible=true;house.visible=ombre.visible=mareM.visible=posa.visible=logo.visible=false;U.uInt.value=1;U.uMh.value=G;const q=new T.WebGLCubeRenderTarget(256,{type:T.HalfFloatType,generateMipmaps:true,minFilter:T.LinearMipmapLinearFilter}),c=new T.CubeCamera(.05,400,q);c.position.copy(V(-38,3.6,1.2));scene.add(c);c.update(R,scene);scene.remove(c);salaC=q.texture;U.uInt.value=0;U.uMh.value=0;salaG.visible=false;house.visible=ombre.visible=mareM.visible=logo.visible=true}   // senza logo: sulle lastre scure lasciava macchie
  const b=U.uBuild.value;U.uBuild.value=1;U.uOut.value=0;U.uRefOn.value=0;house.visible=true;wire.visible=false;for(const[m,g]of house.userData.env)m.uniforms.uEnv.value=skyM;
  for(const g in BOX){const rt=new T.WebGLCubeRenderTarget(256,{type:T.HalfFloatType,generateMipmaps:true,minFilter:T.LinearMipmapLinearFilter});const c=new T.CubeCamera(.05,2600,rt);c.position.copy(BOX[g][2]);scene.add(c);house.traverse(o=>{if(o.userData.vetro)o.visible=false});c.update(R,scene);scene.remove(c);house.traverse(o=>o.visible=true);envs[g]=rt.texture}
  for(const[m,g]of house.userData.env)m.uniforms.uEnv.value=envs[g];U.uBuild.value=b;U.uOut.value=1;
}
// L'esterno: corte pavimentata sul mare, viale di grandi lastre, vasi, gradini
const SUN=[.84,1.56];                                 // di quanto si sposta l'ombra per ogni metro di altezza
function corte(){
  fuori=new T.Group();ombre=new T.Group();fuori.add(ombre);scene.add(fuori);const add=o=>{o.frustumCulled=false;fuori.add(o);return o};
  const mt=M.corte(tiles.avorio,CHIUSO&&{map:tiles.marquinia,...GIRO}),pietra=M.smalto([.60,.56,.50],0);
  for(const[x0,x1,y0,y1]of[[-92,31,-22,24],[31,46,-22,2.4]]){const g=new T.PlaneGeometry(x1-x0,y1-y0);g.rotateX(-Math.PI/2);const m=add(new T.Mesh(g,mt));m.position.copy(V((x0+x1)/2,(y0+y1)/2,G));const b=add(new T.Mesh(new T.BoxGeometry(x1-x0,4,y1-y0),pietra));b.position.copy(V((x0+x1)/2,(y0+y1)/2,G-2.01))}
  const sea=add(new T.Mesh(new T.CircleGeometry(2400,64).rotateX(-Math.PI/2),M.mare()));sea.position.y=-4.2;sea.renderOrder=-5;mareM=sea;
  // gradini verso la casa
  const gm=M.smalto([.62,.58,.52],0,{casa:1});for(let i=0;i<5;i++){const h=.175*(i+1),b=new T.Mesh(new T.BoxGeometry(.42,h,11),gm);b.position.copy(V(-7.89+i*.42,4,G+h/2));b.frustumCulled=false;house.add(b)}
  // lastre: le protagoniste e, dietro, un campo di altre lastre
  const pos=GAL.map(()=>[]),w=1.6,h=3.2;const met=(j,x,y,s)=>{const nx=s>0?-.86:-.97,ny=s>0?-.5:.24;pos[j].push([x,y,Math.atan2(nx,-ny)])};
  if(CHIUSO)for(const[n,x,y,a]of AR.lastre)pos[gal(n)].push([x,y,a]);
  else{for(let i=0;i<NL;i++)met(i,PX(i),3.6+(i%2?-2.35:2.35),i%2?-1:1);
  for(let i=0;i<7;i++)for(const[y,o]of[[12.4,1.6],[-5.4,3.4],[19.2,4.2],[-12.2,.4]])met((i*2+Math.round(o*3)+(y>0?1:4))%6,-57+i*6.5+o,y,y>0?1:-1)}
  const O=new T.Object3D(),tot=pos.flat().length,piedi=new T.InstancedMesh(new T.BoxGeometry(1.7,.06,.46),M.smalto([.62,.40,.16],1,{inst:1}),tot),sv=[],su=[],si=[];let n=0;
  GAL.forEach((g,j)=>{const m=new T.InstancedMesh(new T.BoxGeometry(w,h,.03),lastra(g),pos[j].length);pos[j].forEach(([x,y,a],i)=>{O.position.copy(V(x,y,G+.05+h/2));O.rotation.set(0,a,0);O.updateMatrix();m.setMatrixAt(i,O.matrix);O.position.y=G+.03;O.updateMatrix();piedi.setMatrixAt(n++,O.matrix);
    const ux=Math.cos(a)*w/2,uz=-Math.sin(a)*w/2,P0=V(x,y,G+.006),D=V(SUN[0]*h,SUN[1]*h,0),b=sv.length/3;sv.push(P0.x-ux,P0.y,P0.z-uz,P0.x+ux,P0.y,P0.z+uz,P0.x-ux+D.x,P0.y,P0.z-uz+D.z,P0.x+ux+D.x,P0.y,P0.z+uz+D.z);su.push(0,0,1,0,0,1,1,1);si.push(b,b+1,b+2,b+2,b+1,b+3)});add(m)});add(piedi);
  const og=new T.BufferGeometry();og.setAttribute('position',new T.Float32BufferAttribute(sv,3));og.setAttribute('uv',new T.Float32BufferAttribute(su,2));og.setIndex(si);const om=new T.Mesh(og,M.ombra());om.frustumCulled=false;om.renderOrder=1;ombre.add(om);
  // vasi con piante: la stessa pianta della casa, ripetuta
  const pi=house.children.filter(o=>o.userData.g==='E'&&o.userData.x);if(pi.length){const bb=new T.Box3();pi.forEach(o=>{o.geometry.computeBoundingBox();bb.union(o.geometry.boundingBox)});const c=bb.getCenter(new T.Vector3());
    (CHIUSO?[[-57.6,-6.9,1.5],[-68,9.6,1.5],[-43.6,-7.3,1.4],[-11,13.2,1.6],[-11.4,-7.6,1.5]]:[[-66.5,9.4,1.5],[-54,-9.6,1.7],[-41,8.6,1.6],[-27,-3.6,1.6],[-14.5,10.5,1.7]]).forEach(([x,y,k],i)=>{const g=new T.Group();pi.forEach(o=>{const m=new T.Mesh(o.geometry,o.userData.m2||(o.userData.m2=M.trama({map:o.material.uniforms.uMap.value,fuori:1})));m.position.set(-c.x,-bb.min.y,-c.z);m.frustumCulled=false;g.add(m)});g.scale.setScalar(k);g.rotation.y=i*1.9;g.position.copy(V(x,y,G+.62));scene.add(g);alberi.push(g);
      const v=add(new T.Mesh(new T.CylinderGeometry(.62,.46,.86,72),M.smalto([.035,.05,.10],0)));v.position.copy(V(x,y,G+.43))})}
}
// Lo showroom al chiuso: pareti, soffitto, portali di luce e lastre esposte a parete
function sala(){salaG=new T.Group();scene.add(salaG);const X0=-86,X1=12,Y0=-9.5,Y1=16.5,Z1=5.6,xm=(X0+X1)/2,ym=(Y0+Y1)/2,H=Z1-G,zm=(Z1+G)/2,add=o=>{o.frustumCulled=false;salaG.add(o);return o};
  const piano=(w,h,k,p,rx,ry,map)=>{const m=add(new T.Mesh(new T.PlaneGeometry(w,h),M.parete(k,map)));m.position.copy(p);m.rotation.set(rx,ry,0)};
  piano(X1-X0,Y1-Y0,0,V(xm,ym,Z1),Math.PI/2,0);piano(X1-X0,H,1,V(xm,Y1,zm),0,0);piano(X1-X0,H,2,V(xm,Y0,zm),0,Math.PI);FONDO.forEach((n,i)=>{const w=(Y1-Y0)/FONDO.length;piano(w,H,3,V(X1,Y1-w*(i+.5),zm),0,-Math.PI/2,tiles[n])});piano(Y1-Y0,H,4,V(X0,ym,zm),0,Math.PI/2);
  const lu=M.luce(),tr=[];for(let k=-4;k<10;k++){const x=-53.25+6.5*k;if(x<X0||x>X1)continue;tr.push([x,ym,Z1-.02,.16,.04,Y1-Y0],[x,Y0+.02,zm,.16,H,.04],[x,Y1-.02,zm,.16,H,.04])}
  tr.forEach(([x,y,z,a,b,c])=>{const m=add(new T.Mesh(new T.BoxGeometry(a,b,c),lu));m.position.copy(V(x,y,z))});
  // tre lastre per campata, su cornice di bronzo
  const O=new T.Object3D(),pos=GAL.map(()=>[]),cor=[];for(let k=-4;k<9;k+=2)for(const lato of[1,-1]){const x=-50+6.5*k+(lato<0?6.5:0),j=gal(PARETI[cor.length]);if(x<X0+3||x>X1-3)continue;cor.push([x,lato]);for(let q=-1;q<2;q++)pos[j].push([x+q*1.62,lato,q&&GAL[j][1]<2])}
  const by=l=>l>0?Y1-.07:Y0+.07,cm=new T.InstancedMesh(new T.BoxGeometry(5.02,3.38,.06),M.smalto([.62,.40,.16],1,{inst:1}),cor.length);cor.forEach(([x,l],i)=>{O.position.copy(V(x,l>0?Y1-.03:Y0+.03,G+2.45));O.rotation.set(0,l>0?0:Math.PI,0);O.updateMatrix();cm.setMatrixAt(i,O.matrix)});add(cm);
  GAL.forEach((g,j)=>{if(!pos[j].length)return;const m=new T.InstancedMesh(new T.BoxGeometry(1.6,3.2,.03),lastra(g),pos[j].length);pos[j].forEach(([x,l,giro],i)=>{O.position.copy(V(x,by(l),G+2.45));O.rotation.set(0,l>0?0:Math.PI,giro?Math.PI:0);O.updateMatrix();m.setMatrixAt(i,O.matrix)});add(m)});
}
// Ambienti arredati: vasca, mobili, doccia, lavabi, rubinetteria (geometria e luce da arredi.py)
const SALA=[V(-86,-9.5,G),V(12,16.5,5.6),V(-38,3.6,1.2)];{const[a,b]=SALA;SALA[0]=a.clone().min(b);SALA[1]=a.clone().max(b)}
function arredi(){const t=atob(AR.b64),u=new Uint8Array(t.length);for(let i=0;i<u.length;i++)u[i]=t.charCodeAt(i);const bin=u.buffer;delete AR.b64;const env={},vm=n=>{if(!env[n]){env[n]=[M.finitura({box:SALA,sala:1})]}return env[n][0]};const TY={f:Float32Array,B:Uint8Array};
  AR.gruppi={};const gr=n=>AR.gruppi[n]||(AR.gruppi[n]=salaG.add(new T.Group())&&salaG.children.at(-1));
  for(const m of AR.m){const g=new T.BufferGeometry();g.setAttribute('position',new T.BufferAttribute(new Float32Array(bin,m.p,m.n*3),3));g.setAttribute('normal',new T.BufferAttribute(new Int8Array(bin,m.N,m.n*4),4,true));for(const k in m.a){const[o,s,y]=m.a[k];g.setAttribute(k,new T.BufferAttribute(new TY[y](bin,o,m.n*s),s,y!=='f'))}
    g.setIndex(new T.BufferAttribute(m.i[2]===2?new Uint16Array(bin,m.i[0],m.i[1]):new Uint32Array(bin,m.i[0],m.i[1]),1));gr(m.g).add(new T.Mesh(g,m.k==='x'?M.trama({map:tiles[m.tex],fuori:1}):vm(m.g)))}
  const rg=new T.BoxGeometry(1.6,3.2,.02);
  AR.ambienti.forEach(([n,muro,pav,x,y,a],i)=>{const g=gr(n),q=new T.Group();q.position.copy(V(x,y,G));q.rotation.y=a;g.add(q);
    const lastre=(w,h,nome,py)=>{const[,c,k]=GAL[gal(nome)],m=M.quinta({map:tiles[nome],luce:AR.luce,largo:256*AR.ambienti.length,lm:[i/AR.ambienti.length,py/448,1/AR.ambienti.length,(py?192:256)/448],m:[w,h],k:k||.2,box:SALA});env[n].push(m);const o=new T.Mesh(new T.PlaneGeometry(w,h),m);q.add(o);return o};
    if(muro)lastre(3.2,3.2,muro,0).position.copy(V(0,1.2,1.66));const p=lastre(3.2,2.4,pav,256);p.rotation.x=-Math.PI/2;p.position.set(0,.06,0);
    if(!muro)return;const rm=lastra(GAL[gal(RETRI[i])]),im=new T.InstancedMesh(rg,rm,2),O=new T.Object3D();for(const k of[0,1]){O.position.copy(V(k?.8:-.8,1.312,1.66));O.rotation.set(0,Math.PI,k?Math.PI:0);O.updateMatrix();im.setMatrixAt(k,O.matrix)}q.add(im);
    if(n==='doccia'){const m=M.vetro({box:SALA});env[n].push(m);const w=new T.Mesh(new T.PlaneGeometry(1.08,2.86),m);w.position.copy(V(-1.347,.66,1.51));w.rotation.y=Math.PI/2;w.renderOrder=6;w.userData.vetro=1;q.add(w)}
  });
  salaG.traverse(o=>{if(o.isMesh)o.frustumCulled=false});
  // si disegnano solo gli ambienti vicini o inquadrati
  AR.sfere=AR.ambienti.map(([n,,,x,y])=>[AR.gruppi[n],new T.Sphere(V(x,y,.6),2.9),n]);
  // ogni ambiente ha i suoi riflessi, fotografati davanti alla quinta una volta all'avvio
  salaG.visible=true;house.visible=ombre.visible=mareM.visible=posa.visible=wire.visible=false;U.uInt.value=1;U.uMh.value=G;U.uSkyC.value=salaC;U.uExp.value=1.12;U.uOut.value=0;U.uRefOn.value=0;for(const n in env)for(const m of env[n])m.uniforms.uEnv.value=salaC;
  const fatti=[];for(const[n,,,x,y,a]of AR.ambienti){const q=new T.WebGLCubeRenderTarget(256,{type:T.HalfFloatType,generateMipmaps:true,minFilter:T.LinearMipmapLinearFilter}),c=new T.CubeCamera(.05,400,q),d=.3,px=x+d*Math.sin(a),py=y-d*Math.cos(a);c.position.copy(V(px,py,.35));scene.add(c);AR.gruppi[n].visible=false;c.update(R,scene);AR.gruppi[n].visible=true;scene.remove(c);fatti.push([n,q.texture,c.position.clone()])}
  for(const[n,t,c]of fatti)for(const m of env[n]){m.uniforms.uEnv.value=t;m.uniforms.uBc.value=c}
  U.uInt.value=0;U.uMh.value=0;U.uSkyC.value=skyM;U.uOut.value=1;salaG.visible=false;house.visible=ombre.visible=mareM.visible=true}
function costruisciPosa(){
  posa=new T.Group();posa.position.copy(CHIUSO?V(38+DX,-2+DY,-.45):V(38,-2,-.45));scene.add(posa);{const b=new T.Mesh(new T.BoxGeometry(3.3,.4,3.3),M.smalto([.04,.055,.11],0));b.position.y=-.41;posa.add(b)}
  const a=new T.Mesh(new T.BoxGeometry(3.7,.22,3.7),M.strato(0,tiles.massetto)),b=new T.Mesh(new T.BoxGeometry(3.62,.05,3.62),M.strato(1,tiles.massetto));posa.add(a,b);
  const L=[],g=new T.BoxGeometry(.594,1.194,.045);const mt=M.lastraPiena(tiles.avorio,4,true);mt.uniforms.uK.value=.1;const im=new T.InstancedMesh(g,mt,18);im.frustumCulled=false;posa.add(im);
  for(let i=0;i<6;i++)for(let j=0;j<3;j++)L.push({x:-1.5+i*.6,z:-1.2+j*1.2,o:(i+j*2.2)/11,r:((i*7+j*3)%2)});
  const gr=new T.Mesh(new T.BoxGeometry(3.585,.041,3.585),new T.ShaderMaterial({uniforms:Object.assign({uV:{value:0}},U),vertexShader:'varying vec3 o;void main(){o=position;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',fragmentShader:`precision highp float;varying vec3 o;uniform float uV,uOut;void main(){float e=-2.+uV*4.4-o.x-.25*o.z;if(e<0.)discard;vec3 c=vec3(.80,.75,.66)+vec3(1.,.6,.2)*exp(-e*5.)*step(uV,.99);gl_FragColor=vec4(c,1.);}`}));posa.add(gr);
  posa.userData={a,b,im,gr,L};
}
function costruisciLogo(){
  logo=new T.Group();const sh=pts=>{const s=new T.Shape();pts.forEach(([x,y],i)=>i?s.lineTo(x,-y):s.moveTo(x,-y));return s};const ex={depth:9,bevelEnabled:true,bevelSize:.7,bevelThickness:.9,bevelSegments:3,curveSegments:40};
  const oro=M.smalto([.95,.58,.16],1),arg=M.smalto([.030,.050,.115],0);
  const l=sh([[2,10],[16,10],[16,62],[40,62],[40,74],[2,74]]);const d=new T.Shape();d.moveTo(44,-10);d.lineTo(58,-10);d.absarc(58,-42,32,Math.PI/2,-Math.PI/2,true);d.lineTo(44,-74);d.lineTo(44,-10);const h=new T.Path();h.moveTo(56,-22);h.lineTo(56,-62);h.lineTo(58,-62);h.absarc(58,-42,20,-Math.PI/2,Math.PI/2,false);h.lineTo(56,-22);d.holes.push(h);
  const piani=[];const add=(s,m)=>{const g=new T.ExtrudeGeometry(s,ex),o=new T.Mesh(g,m);o.frustumCulled=false;logo.add(o);piani.push(new T.ShapeGeometry(s,28));return o};add(l,oro);add(d,arg);
  const c=Math.SQRT1_2,rot=(x,y)=>{x-=126;y-=42;return[126+c*x-c*y,42+c*x+c*y]};   // rombo delle quattro piastrelle
  const q=[[106,22,oro],[127.6,22,arg],[106,43.6,arg],[127.6,43.6,oro]];q.forEach(([x,y,m])=>{const w=18.4;add(sh([rot(x,y),rot(x+w,y),rot(x+w,y+w),rot(x,y+w)]),m)});
  logo.children.forEach(o=>o.position.set(-79,42,-4));
  const base=new T.Mesh(new T.BoxGeometry(168,24,20),arg);base.position.set(0,-45.5,0);base.frustumCulled=false;logo.add(base);
  const cv=document.createElement('canvas');cv.width=1024;cv.height=128;const x=cv.getContext('2d');x.fillStyle='#fff';x.font='500 84px Montserrat, sans-serif';x.textAlign='center';x.textBaseline='middle';try{x.letterSpacing='34px'}catch(e){}x.fillText('CERAMICHE',528,68);const t=new T.CanvasTexture(cv);t.anisotropy=8;
  const w=new T.Mesh(new T.PlaneGeometry(156,19.5),new T.MeshBasicMaterial({map:t,transparent:true,depthWrite:false,color:0xf1e6cf}));w.position.set(0,-45.5,10.3);w.frustumCulled=false;logo.add(w);logo.userData.w=w.material;
  // il logo è un'insegna vera: una all'ingresso del viale, una accanto alla casa
  const metti=(o,x,y,a,k)=>{o.scale.setScalar(k);o.position.copy(V(x,y,G+57.5*k));o.rotation.y=a;scene.add(o);const om=M.ombra();om.fragmentShader=om.fragmentShader.replace(/float s=[^;]+;float a=[^;]+;/,'float a=.95;');
    const ux=Math.cos(a),uz=-Math.sin(a);for(const g0 of[...piani,new T.PlaneGeometry(168,24).translate(79,-87.5,0)]){const g=g0.clone(),q=g.attributes.position;for(let i=0;i<q.count;i++){const X=(q.getX(i)-79)*k,Y=(q.getY(i)+42+57.5)*k;q.setXYZ(i,o.position.x+ux*X+SUN[0]*Y,G+.008,o.position.z+uz*X-SUN[1]*Y)}const m=new T.Mesh(g,om);m.frustumCulled=false;m.renderOrder=1;ombre.add(m);(o.userData.om||(o.userData.om=[])).push(m)}};
  const l2=logo.clone();l2.userData={};metti(logo,-62,3.6,-Math.PI/2,.034);metti(l2,-10,-13.5,-.80,.052);logo.userData.fine=l2;
}

/* ---------- scorrimento, misure ---------- */
let sez=[],p=0,pt=0,W=1,H=1,dpr=1,fovK=1,giuA=0;
/* Risoluzione: a schermo fermo sempre piena (tutti i punti del display, fino a 3840×2160; sui monitor a densità 1 si disegna al doppio).
   Solo se il dispositivo non regge il movimento si alleggerisce MENTRE si scorre, e appena ci si ferma torna piena. */
const tocco=matchMedia('(pointer:coarse)').matches;
function piena(){if(window.__dpr)return window.__dpr;const d=devicePixelRatio||1,w=W>1?W:innerWidth,h=H>1?H:innerHeight;return Math.min(tocco?Math.min(d,3):Math.max(2,Math.min(d,3)),Math.max(1,Math.sqrt(3840*2160/(w*h))))}
let moto=1,bloccata=false,prova=null,fermoDa=0,disegnato=false,respiro=1,ora=0; // moto = quota di risoluzione durante lo scorrimento
function risoluzione(q){dpr=q;R.setPixelRatio(q);R.setSize(W,H,false);const pr=R.getDrawingBufferSize(new T.Vector2());refRT.setSize(Math.max(8,pr.x>>1),Math.max(8,pr.y>>1));U.uPx.value.set(q,1);wire.material.uniforms.uRis.value.copy(pr).multiplyScalar(.5);wire.material.uniforms.uSp.value=Math.max(.8,.75*q)}
function misura(){W=innerWidth;H=canvas.clientHeight||innerHeight;cam.aspect=W/H;disegnato=false;risoluzione(piena()*(fermoDa>.18?1:moto));fovK=cam.aspect<.75?62:cam.aspect<1.2?54:46;const s=scrollY;sez=$$('main>section').map(e=>[e.offsetTop,e.offsetHeight,+e.dataset.n])}
const ult=(k)=>CHIUSO&&k===5;                          // tappa 5 al chiuso: bagno (80%) e passaggio (20%)
const avanti=(k,t)=>ult(k)?(t<.8?5+t/.8*.9:5.9+(t-.8)/.2*1.1):k+t,dietro=(k,q)=>ult(k)?(q<5.9?(q-5)/.9*.8:.8+(q-5.9)/1.1*.2):q-k;
const quale=q=>{let i=sez.length-1;while(i>0&&sez[i][2]>q)i--;return i};
const linea=q=>!CHIUSO?q/9:(q<5.9?q:q<7?5.9+(q-5.9)/11:q-1)/8;   // avanzamento sul filo di destra
function leggi(){const y=scrollY,m=document.documentElement.scrollHeight-innerHeight;const n=sez.length;for(let i=0;i<n;i++){const[a,h,k]=sez[i];const last=i===n-1,e=last?Math.max(1,h-innerHeight):h;if(y<a+h||last)return avanti(k,cl((y-a)/e))}return 0}
export function vai(q,istant){const i=quale(q),[a,h,k]=sez[i],e=i===sez.length-1?Math.max(1,h-innerHeight):h;scrollTo({top:a+dietro(k,q)*e+1,behavior:istant||quiet?'auto':'smooth'})}

/* ---------- sguardo libero e dettagli ---------- */
let mx=0,my=0,gx=0,gy=0,drag=null,det=null,detK=0;
addEventListener('pointermove',e=>{if(e.pointerType==='mouse'&&!drag){mx=e.clientX/W*2-1;my=e.clientY/H*2-1}if(drag&&e.pointerId===drag.id){gx=cl(drag.gx-(e.clientX-drag.x)/W*2.2,-1.5,1.5);gy=cl(drag.gy-(e.clientY-drag.y)/H*(e.pointerType==='mouse'?.9:0),-.35,.35)}},{passive:true});
$('#percorso').addEventListener('pointerdown',e=>{if(e.target.closest('a,button,summary,details,.scheda'))return;drag={id:e.pointerId,x:e.clientX,y:e.clientY,gx,gy};root.classList.add('trascina')});
const su=()=>{drag=null;root.classList.remove('trascina')};addEventListener('pointerup',su);addEventListener('pointercancel',su);
const punti=$('#punti');DET.forEach((d,i)=>{const b=document.createElement('button');b.type='button';b.className='punto';b.setAttribute('aria-label','Dettaglio: '+d.t);b.innerHTML='<i></i><span>'+d.t+'</span>';b.onclick=()=>apri(i);punti.append(b);d.b=b;d.v=V(...d.at);d.c=V(...d.cam);b.hidden=true});
function apri(i){det=DET[i];ferma();gx=gy=0;$('#sch-t').textContent=det.t;$('#sch-d').textContent=det.d;$('#sch-n').hidden=!det.n;$('#sch-n').dataset.neg=det.n==='*'?'v-'+pav:det.n||'';$('#scheda').classList.add('su');$('#scheda').inert=false;root.classList.add('dettaglio');setTimeout(()=>$('#sch-x').focus({preventScroll:true}),320)}
function chiudi(f){if(!det)return;const b=det.b;det.chiude=1;$('#scheda').classList.remove('su');$('#scheda').inert=true;root.classList.remove('dettaglio');det=null;if(f)setTimeout(()=>b.hidden||b.focus({preventScroll:true}),900)}
$('#sch-x').onclick=()=>chiudi(1);addEventListener('keydown',e=>{if(e.key==='Escape'){chiudi(1);menu(false)}});

/* ---------- cambio pavimento ---------- */
let wave=null,pav='avorio';
$$('#campioni button').forEach(b=>b.onclick=()=>{const k=b.dataset.p;if(k===pav||!floorM)return;const u=floorM.uniforms;if(wave)fineOnda();const f=FL[k];u.uB.value=tiles[f[0]];u.uCb.value=f[1];u.uRb.value=f[2];const v=V(4.6,3,0);u.uWc.value.set(v.x,v.z);wave={t:0,k};pav=k;$$('#campioni button').forEach(q=>q.setAttribute('aria-pressed',q===b));$('#pav-nome').textContent=b.dataset.n;$('#pav-neg').dataset.neg='v-'+k});
function fineOnda(){const u=floorM.uniforms;u.uA.value=u.uB.value;u.uCa.value=u.uCb.value;u.uRa.value=u.uRb.value;u.uW.value=0;wave=null}

/* ---------- testi, capitoli, visita guidata ---------- */
const beats=$$('.scena').map(e=>({e,a:+e.dataset.a,b:+e.dataset.b,on:null}));const cap=$$('#mappa a[data-v]');let capN=-1;
function testi(force){for(const s of beats){const on=pt>=s.a&&pt<s.b&&!det;if(on!==s.on||force){s.on=on;s.e.classList.toggle('on',on);s.e.inert=!on;s.e.classList.toggle('via',pt>=s.b)}}
  const n=quale(CHIUSO&&pt>TAGLIO&&pt<7?7:pt+.02);if(n!==capN){capN=n;cap.forEach((c,i)=>i===n?c.setAttribute('aria-current','step'):c.removeAttribute('aria-current'));$('#cap').textContent=cap[n].textContent}
  $('#filo').style.transform=`scaleY(${cl(linea(pt))})`;root.classList.toggle('partito',pt>.06)}
cap.forEach((c,i)=>c.onclick=e=>{e.preventDefault();menu(false);chiudi();ferma();const q=+c.dataset.v;Math.abs(q-pt)>1.2?tuffo(q):vai(q)});
$$('[data-vai]').forEach(b=>b.addEventListener('click',e=>{e.preventDefault();ferma();const q=+b.dataset.vai;Math.abs(q-pt)>1.2?tuffo(q):vai(q)}));
function tuffo(q){root.classList.add('buio');setTimeout(()=>{vai(q,true);pt=leggi();p=pt;testi();setTimeout(()=>root.classList.remove('buio'),120)},quiet?0:420)}
function menu(o){root.classList.toggle('menu',o);$('#apri-menu').setAttribute('aria-expanded',o);$('#mappa').inert=!o&&matchMedia('(max-width:899px)').matches}
$('#apri-menu').onclick=()=>menu(!root.classList.contains('menu'));
let guida=false,gyy=0;const VEL=[.085,CHIUSO?.022:.045,.11,.075,.085,.08,.10,.055,.10];
function ferma(){if(!guida)return;guida=false;root.classList.remove('guidata');$$('[data-guida]').forEach(b=>{b.setAttribute('aria-pressed','false');b.querySelector('span').textContent='Visita guidata'})}
$$('[data-guida]').forEach(b=>b.onclick=()=>{if(guida)return ferma();if(pt>8.9){tuffo(0)}guida=true;gyy=scrollY;root.classList.add('guidata');chiudi();$$('[data-guida]').forEach(q=>{q.setAttribute('aria-pressed','true');q.querySelector('span').textContent='Pausa'})});
for(const e of['wheel','touchmove'])addEventListener(e,()=>{ferma()},{passive:true});addEventListener('keydown',e=>{if(/Arrow|Page|Home|End/.test(e.key))ferma()});
addEventListener('scroll',()=>{if(det&&Math.abs(scrollY-(det.y??(det.y=scrollY)))>60){det.y=undefined;chiudi()}},{passive:true});
addEventListener('resize',()=>{if(!ready)return;if(innerWidth===W&&Math.abs(innerHeight-H)<140)return;const q=pt;misura();vai(q,true)});

/* ---------- dal negozio alla villa ---------- */
addEventListener('ld:negozio',()=>{ferma();chiudi()});
addEventListener('ld:pavimento',e=>{const b=$(`#campioni [data-p="${e.detail}"]`);if(!ready||!b)return;menu(false);chiudi();tuffo(3.46);setTimeout(()=>b.click(),quiet?50:900)});

/* ---------- un fotogramma ---------- */
const P=new T.Vector3(),L=new T.Vector3(),F=new T.Vector3(),S=new T.Vector3(),UP=new T.Vector3(0,1,0),t1=new T.Vector3(),t2=new T.Vector3(),O=new T.Object3D(),bias=new T.Matrix4().set(.5,0,0,.5,0,.5,0,.5,0,0,.5,.5,0,0,0,1);
const fr=new T.Frustum(),t3m=new T.Matrix4();
let last=0,lento=16,conta=0,tempo=0,px=0,py=0;
function regola(raw){ // misura i fotogrammi solo in movimento; sotto i 25 al secondo prova ad alleggerire, e se non serve torna indietro
  if(window.__ferma||bloccata||raw>1500)return;if(++conta<=0)return;tempo+=raw;if(conta<45&&(tempo<1600||conta<5))return;lento=tempo/conta;tempo=conta=0;   // media vera della finestra
  const applica=()=>{conta=-3;risoluzione(piena()*moto)};
  if(prova!==null){if(lento>prova*.92){moto=Math.min(1,moto/.8);bloccata=true;prova=null;return applica()}prova=null}
  const minimo=Math.min(1,Math.max(.6,(tocco?2:1.25)/piena()));if(lento>40&&moto>minimo+.01){prova=lento;moto=Math.max(minimo,moto*.8);applica()}}
document.addEventListener('visibilitychange',()=>{disegnato=false});
function giro(t){requestAnimationFrame(giro);if(!ready||document.hidden||root.classList.contains('neg'))return;const raw=t-last;last=t;const dt=Math.min(.05,raw/1000);
  if(guida){const m=document.documentElement.scrollHeight-innerHeight,i=quale(pt),h=sez[i][1];gyy+=VEL[sez[i][2]]*h*dt;scrollTo({top:gyy,behavior:'instant'});if(gyy>=m)ferma()}
  pt=leggi();p=quiet?pt:mix(p,pt,1-Math.exp(-Math.min(.2,raw/1000)*5.2));if(Math.abs(p-pt)<1e-5)p=pt;
  const mosso=guida||drag||wave||Math.abs(p-pt)>2e-4||Math.abs(gx)+Math.abs(gy)>.004||Math.abs(detK-(det?1:0))>.004||Math.abs(mx-px)+Math.abs(my-py)>.002;px=mx;py=my;
  if(mosso){fermoDa=0;disegnato=false;const q=piena()*moto;if(Math.abs(q-dpr)>.01)risoluzione(q);regola(raw)}else fermoDa+=raw/1000;
  if(moto<1&&!mosso){respiro=Math.max(0,respiro-dt*6);if(fermoDa>.18&&respiro===0){if(disegnato)return;const q=piena();if(Math.abs(q-dpr)>.01)risoluzione(q);disegnato=true}}else respiro=Math.min(1,respiro+dt*2);
  ora+=dt*respiro;disegna(p,ora,dt)}
function disegna(p,time,dt){
  U.uTime.value=quiet?0:time%1000;
  if(!drag){gx*=Math.exp(-dt*.7);gy*=Math.exp(-dt*.7)}
  herm(KP,TP,p,P);herm(KL,TL,p,L);
  // sui telefoni si sta un passo più indietro dal logo e dalla casa vista da fuori
  {const st=cl((1.15-cam.aspect)/.6),k=st*(.62*ss(1.9,2.1,p)*(1-ss(2.62,2.86,p))+(CHIUSO?.42:.75)*ss(7.95,8.3,p));if(k>0)P.sub(L).multiplyScalar(1+k).add(L);
   if(CHIUSO&&st>0&&p>.9&&p<1.7)P.sub(L).multiplyScalar(1+.14*st*ss(.92,1.02,p)*(1-ss(1.605,1.66,p))).add(L);
   if(st>0&&p<.5)P.sub(L).multiplyScalar(1+.13*st*(1-ss(.1,.5,p))).add(L);
   if(st>0&&p>6.8&&p<8)P.sub(L).multiplyScalar(1+.55*st*ss(6.86,7,p)*(1-ss(7.85,7.98,p))).add(L)}
  detK=mix(detK,det?1:0,1-Math.exp(-dt*3.2));if(det){t1.copy(det.c);t2.copy(det.v);disegna.c=(disegna.c||P.clone()).lerp(t1,detK<.05?1:.12);disegna.l=(disegna.l||L.clone()).lerp(t2,detK<.05?1:.12)}
  if(detK>.001&&disegna.c){const k=ss(0,1,detK);P.lerp(disegna.c,k);L.lerp(disegna.l,k)}
  F.copy(L).sub(P);const D=F.length();F.normalize();S.crossVectors(F,UP).normalize();
  const inn=ss(2.95,3.1,p)*(1-ss(6.8,7,p)),wob=quiet?0:1;const yaw=-(gx+mx*.045*wob)-Math.sin(time*.23)*.012*wob,pit=-(gy+my*.03*wob)+Math.sin(time*.31)*.006*wob;
  F.applyAxisAngle(UP,yaw).applyAxisAngle(S,pit);
  // sul telefono la scena si alza per lasciare posto ai testi
  cam.fov=mix(fovK,fovK+(cam.aspect<.75?12:14),inn);cam.position.copy(P);cam.up.set(0,1,0);cam.lookAt(t1.copy(P).add(F));const lift=cam.aspect<.75?mix(.11,.24,ss(8.1,8.5,p)):.17*(1-ss(.08,.4,p)),side=cam.aspect>1.2?-(.10*ss(.08,.4,p)+.11*ss(8.1,8.5,p)+.06*ss(6.9,7.05,p)*(1-ss(7.9,8.1,p))):0;cam.setViewOffset(W,H,side*W*(det?.4:1),lift*H,W,H);cam.updateMatrixWorld();
  // attori
  const bu=ss(2.38,2.86,p);U.uBuild.value=p>2.86?1:bu;const inSala=CHIUSO&&(p<1.96||p>TAGLIO);house.visible=p>2.4&&!inSala;if(CHIUSO)logo.rotation.y=p>1&&p<2?Math.PI/2:-Math.PI/2;   // l'insegna si legge anche tornando
  if(CHIUSO&&inSala){fr.setFromProjectionMatrix(t3m.multiplyMatrices(cam.projectionMatrix,cam.matrixWorldInverse));for(const[g,f,n]of AR.sfere)g.visible=fr.intersectsSphere(f)&&(n!=='tonda'||p<2)}
  if(CHIUSO){salaG.visible=inSala;mareM.visible=!inSala;U.uInt.value=inSala?1:0;U.uSkyC.value=inSala?salaC:skyM;U.uVelo.value=ss(5.86,5.945,p)*(1-ss(5.975,6.2,p));U.uPosa.value.set(posa.position.x,posa.position.z,1)}const wu=wire.material.uniforms;wu.uD.value=ss(CHIUSO?1.835:1.74,2.36,p);wu.uA.value=1-ss(2.86,2.98,p);wire.visible=p>(CHIUSO?1.835:1.7)&&p<2.99;
  U.uPaper.value=CHIUSO?ss(1.835,1.97,p)*(1-ss(3.09,3.22,p)):ss(1.93,2.12,p)*(1-ss(2.46,2.84,p));fuori.visible=true;for(const a of alberi)a.visible=!(p>3.2&&p<5.7);
  logo.userData.w.opacity=1-U.uPaper.value;{const l2=logo.userData.fine,v=!CHIUSO&&(p<1.8||p>7);l2.visible=v;l2.userData.om.forEach(m=>m.visible=v)}
  // posa
  const on=p>(CHIUSO?TAGLIO:6.3)&&p<(CHIUSO?9.1:8.4);posa.visible=on;if(on){const u=posa.userData,q=p-7;const k0=ss(-.12,.14,q),k1=ss(.16,.34,q),k3=ss(.70,.86,q);u.a.material.uniforms.uV.value=mix(-.08,1,k0);u.b.material.uniforms.uV.value=k1;u.gr.material.uniforms.uV.value=k3;u.a.position.y=-.11;u.b.position.y=.025;u.b.visible=k1>0;u.gr.visible=k3>0;u.gr.position.y=.071;
    u.L.forEach((l,i)=>{const e=cl((q-.36-l.o*.20)/.12),f=1-Math.pow(1-e,3);const h=(1-f)*(3.2+(i%4)*.5);O.position.set(l.x+(1-f)*(i%2?.9:-.9),.073+h,l.z+(1-f)*-.6);O.rotation.set((1-f)*1.1*(i%3-1),(l.r?Math.PI:0)+(1-f)*.9,(1-f)*.7*(i%2?1:-1));O.rotateX(-Math.PI/2);O.scale.setScalar(e>0?1:1e-4);O.updateMatrix();u.im.setMatrixAt(i,O.matrix)});u.im.instanceMatrix.needsUpdate=true}
  if(wave){wave.t+=dt;floorM.uniforms.uW.value=wave.t*(3+wave.t*4.5);if(floorM.uniforms.uW.value>14)fineOnda()}
  U.uExp.value=.92+.30*ss(3.8,4.1,p)*(1-ss(5.72,5.96,p));if(inSala)U.uExp.value=1.12;
  // riflesso del pavimento
  const est=p<2.99||p>(CHIUSO?TAGLIO:6.93);U.uMh.value=est?G:0;const mh=U.uMh.value;R.info.reset();const rif=cam.position.y>mh+.02&&(est?cam.position.y<16&&U.uPaper.value<.97:cam.position.y<6)&&!(window.__norif);U.uRefOn.value=rif?1:0;
  if(rif){mcam.copy(cam,false);t1.copy(cam.position);t1.y=2*U.uMh.value-t1.y;cam.getWorldDirection(t2);t2.y*=-1;mcam.position.copy(t1);mcam.up.set(0,-1,0);const u=new T.Vector3(0,1,0).applyQuaternion(cam.quaternion);u.y*=-1;mcam.up.copy(u);mcam.lookAt(t1.add(t2));mcam.updateMatrixWorld();mcam.matrixWorldInverse.copy(mcam.matrixWorld).invert();
    // la vista riflessa è speculare: si ribalta in orizzontale la proiezione solo nella lettura
    mcam.projectionMatrix.copy(cam.projectionMatrix);mcam.projectionMatrix.elements[8]*=-1;mcam.projectionMatrixInverse.copy(mcam.projectionMatrix).invert();U.uRefM.value.copy(bias).multiply(mcam.projectionMatrix).multiply(mcam.matrixWorldInverse);
    U.uMirror.value=1;U.uOut.value=0;U.uRefOn.value=0;U.uRef.value=null;ombre.visible=false;R.setRenderTarget(refRT);R.clear();R.render(scene,mcam);R.setRenderTarget(null);U.uRef.value=refRT.texture;ombre.visible=true;U.uMirror.value=0;U.uOut.value=1;U.uRefOn.value=1}
  if(inSala)ombre.visible=false;R.render(scene,cam);ombre.visible=true;segna(p);testi();
}
function segna(p){for(const d of DET){const vis=p>d.p[0]&&p<d.p[1]&&!det&&Math.abs(p-pt)<.12;let ok=false;if(vis){t1.copy(d.v).project(cam);ok=t1.z<1&&Math.abs(t1.x)<.92&&t1.y<.72&&t1.y>(cam.aspect<.75?-.30:-.82);if(ok&&cam.aspect>.75&&(t1.x*.5+.5)*W<470&&(-t1.y*.5+.5)*H>H-300)ok=false;if(ok){d.b.style.transform=`translate(${((t1.x*.5+.5)*W).toFixed(1)}px,${((-t1.y*.5+.5)*H).toFixed(1)}px)`;d.b.classList.toggle('sx',t1.x>(W<600?.1:.35))}}if(d.b.hidden===ok)d.b.hidden=!ok}}
window.__ld={fineOnda,vai:(q)=>{vai(q,true);pt=leggi();p=q;pt=q},fermo:(q,time=3)=>{window.__ferma=1;ready=false;vai(q,true);pt=p=q;detK=det?1:0;if(det){disegna.c=det.c.clone();disegna.l=det.v.clone()}disegna(q,time,.016);return R.info.render},apri,dpr:x=>{window.__dpr=x;misura()},qualita:()=>({dpr,moto,bloccata,fermoDa,lento,piena:piena(),px:[canvas.width,canvas.height]}),get p(){return p},info:()=>({...R.info.render,tex:R.info.memory.textures})};

menu(false);
dpr=piena();
history.scrollRestoration='manual';
(document.fonts?Promise.race([document.fonts.load('500 84px Montserrat'),new Promise(r=>setTimeout(r,2500))]):Promise.resolve()).catch(()=>{}).then(avvia).catch(piatto);
