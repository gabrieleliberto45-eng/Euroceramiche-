// Materiali del percorso: piastrelle, arredi, riflessi, corte, mare, cielo.
import * as T from './three.module.min.js';
export const U={ // valori condivisi da tutti i materiali
  uOut:{value:1},uMirror:{value:0},uTime:{value:0},uBuild:{value:0},uSun:{value:new T.Vector3(-.42,.50,.78).normalize()},uPaper:{value:0},uInt:{value:0},uVelo:{value:0},uSala:{value:null},uPosa:{value:new T.Vector3()},uMh:{value:0},uSkyC:{value:null},uSkyT:{value:null},uRef:{value:null},uRefM:{value:new T.Matrix4()},uRefOn:{value:0},uExp:{value:.92},uPx:{value:new T.Vector2(1,1)}
};
const COMMON=`
precision highp float;
uniform float uLg;uniform float uOut,uMirror,uTime,uBuild,uExp;uniform vec3 uSun;uniform float uPaper,uMh,uInt,uVelo;uniform samplerCube uSkyC;
float h1(vec2 p){p=fract(p*vec2(123.34,456.21));p+=dot(p,p+45.32);return fract(p.x*p.y);}
vec3 aces(vec3 c){c*=uExp;float x=min(c.r,min(c.g,c.b)),o=x<.08?x-6.25*x*x:.04;c-=o;float p=max(c.r,max(c.g,c.b));const float s=.76;if(p<s)return c;float d=1.-s,n=1.-d*d/(p+d-s);c*=n/p;float g=1.-1./(.15*(p-n)+1.);return mix(c,vec3(n),g);}
vec3 enc(vec3 c){return mix(c*12.92,1.055*pow(max(c,0.),vec3(1./2.4))-.055,step(.0031308,c));}
vec4 fin(vec3 c,float a){if(uOut<.5)return vec4(c,a);c=mix(enc(aces(c)),vec3(.98,.976,.969),uVelo);c+=(h1(gl_FragCoord.xy+fract(uTime))-.5)/255.;return vec4(c,a);}
vec3 dec(vec3 c){c=pow(c,vec3(2.2))*5.;return mix(vec3(dot(c,vec3(.3,.6,.1))),c,.5);} // luce bilanciata: i colori delle lastre restano fedeli
// la casa prende forma da ovest a est
void costruisci(vec3 p,inout vec3 glow){float f=mix(-9.,33.,uBuild)-p.x-1.6*h1(floor(vec2(p.x*.9,p.y*1.3+p.z*.8)))-.25*p.y;if(f<0.)discard;glow=vec3(1.,.66,.26)*exp(-f*5.)*2.4*step(uBuild,.999);}
// all'aperto: sole e cielo. Al chiuso (uInt=1): luce diffusa dei portali
#define SOLE (vec3(1.02,.93,.80)*(1.-uInt))
#define OMBRA mix(vec3(.44,.47,.54),vec3(.82,.79,.745),uInt)
vec3 portali(vec3 N){return uInt*vec3(1.,.93,.83)*.30*max(dot(N,vec3(-.90,.35,.25)),0.);}
vec3 carta(vec3 c){return mix(c,vec3(1.0,.965,.90),uPaper);} // il foglio su cui nasce il disegno
`;
const VS=`
attribute vec2 lm;attribute vec4 li,col,mr;varying vec3 vP,vN;varying vec2 vU,vL;varying vec4 vC,vM,vLi;
void main(){vec4 w=modelMatrix*vec4(position,1.);vP=w.xyz;vN=mat3(modelMatrix)*normal;vU=uv;vL=lm;
#ifdef COL
vC=col;vM=mr;
#endif
#ifdef VLI
vLi=li;
#endif
gl_Position=projectionMatrix*viewMatrix*w;}`;
const REFL=`
uniform samplerCube uEnv;uniform vec3 uBa,uBb,uBc;
vec3 amb(vec3 p,vec3 r,float lod){vec3 a=(uBa-p)/r,b=(uBb-p)/r;vec3 m=max(a,b);float t=max(min(min(m.x,m.y),m.z),.1);return textureLod(uEnv,p+r*t-uBc,lod).rgb;}
`;
const geomOf=(...d)=>Object.fromEntries(d.map(k=>[k,1]));
function mat(o){const m=new T.ShaderMaterial(Object.assign({vertexShader:VS},o));m.uniforms=Object.assign({uLg:{value:1}},U,o.uniforms);return m}

// Superficie piastrellata: ogni lastra 60×120 è scelta e ruotata a caso, con la sua fuga.
export function piastrella(p){return mat({side:T.DoubleSide,uniforms:{uS:{value:p.s||1},uA:{value:p.a},uB:{value:p.b||p.a},uCa:{value:p.ca},uCb:{value:p.cb||p.ca},uRa:{value:p.ra},uRb:{value:p.rb??p.ra},uW:{value:0},uWc:{value:new T.Vector2(5,-3)},uLm:{value:p.lm},uGl:{value:p.gl??1},uEnv:{value:null},uBa:{value:p.box[0]},uBb:{value:p.box[1]},uBc:{value:p.box[2]}},
fragmentShader:COMMON+REFL+`
varying vec3 vP,vN;varying vec2 vU,vL;uniform sampler2D uA,uB,uLm,uRef;uniform mat4 uRefM;uniform float uCa,uCb,uRa,uRb,uW,uGl,uRefOn;uniform vec2 uWc;uniform float uS;
vec3 lastra(sampler2D t,float n,float r,vec2 u,vec2 dx,vec2 dy){vec2 c=floor(u),f=u-c;if(r>.5&&h1(c+3.7)>.5)f=1.-f;float k=floor(h1(c+1.3)*n*.999);vec2 s=vec2(1./n,1.);f=clamp(f,.002,.998);return textureGrad(t,vec2((k+f.x)/n,1.-f.y),dx*s*.7,dy*s*.7).rgb;}
void main(){vec3 gw=vec3(0.);costruisci(vP,gw);if(uMirror>.5&&vP.y<uMh+.002)discard;
bool pav=abs(vP.y)<.004&&abs(vN.y)>.9;vec2 U=vU/uS;vec2 dx=dFdx(U),dy=dFdy(U);vec3 a=lastra(uA,uCa,uRa,U,dx,dy);float ring=0.;
if(uW>0.){float d=distance(vP.xz,uWc)+1.2*h1(floor(vU));float e=uW-d;if(e>0.)a=lastra(uB,uCb,uRb,U,dx,dy);ring=exp(-abs(e)*3.)*step(uW,13.9);}
vec2 q=fract(U);q=min(q,1.-q)*vec2(.6,1.2)*uS;vec2 w=vec2(length(vec2(dx.x,dy.x))*.6,length(vec2(dx.y,dy.y))*1.2)*uS;vec2 g=smoothstep(vec2(.0009)+w*.75,vec2(.0009)-w*.25,q)*clamp(.0018/max(w,1e-5),0.,1.);float gr=max(g.x,g.y)*.5;
a*=1.-gr;vec3 L=dec(texture2D(uLm,vL).rgb)*uLg;L/=1.+.30*max(L.r,L.b);a=pow(a,vec3(1.18));vec3 V=normalize(vP-cameraPosition),N=normalize(vN);if(dot(N,V)>0.)N=-N;float nv=clamp(-dot(N,V),0.,1.);float F=.055+.80*pow(1.-nv,4.5);
vec3 R;
if(pav&&uRefOn>.5&&uMh>-.5){vec4 s=uRefM*vec4(vP,1.);vec2 t=s.xy/s.w;float l=.6+1.6*uGl*0.;R=textureLod(uRef,t,l).rgb*.6+textureLod(uRef,t,l+2.).rgb*.4;}
else R=amb(vP,reflect(V,N),pav?2.4:1.6);
vec3 c=a*L+R*F*uGl*(1.-gr)+gw+vec3(1.,.72,.32)*ring*.9;gl_FragColor=fin(c,1.);}`})}

// Finiture senza trama (muri, metalli, tessuti) e oggetti con trama
export function finitura(p){const d={COL:1};if(p.sala)d.SALA=1;if(!p.lm)d.VLI=1;return mat({defines:d,side:T.DoubleSide,uniforms:{uLm:{value:p.lm||null},uEnv:{value:null},uBa:{value:p.box[0]},uBb:{value:p.box[1]},uBc:{value:p.box[2]}},
fragmentShader:COMMON+REFL+`
varying vec3 vP,vN;varying vec2 vL;varying vec4 vC,vM,vLi;uniform sampler2D uLm;
void main(){vec3 gw=vec3(0.);
#ifndef SALA
costruisci(vP,gw);
#endif
if(uMirror>.5&&vP.y<uMh+.002)discard;
vec3 a=pow(vC.rgb,vec3(2.2));
#ifdef VLI
vec3 L=dec(vLi.rgb);
#else
vec3 L=dec(texture2D(uLm,vL).rgb)*uLg;
#endif
vec3 V=normalize(vP-cameraPosition),N=normalize(vN);if(dot(N,V)>0.)N=-N;float nv=clamp(-dot(N,V),0.,1.);float r=vM.g;
float g=(1.-r)*(1.-r);vec3 E=amb(vP,reflect(V,N),r*7.);vec3 c=mix(a*L+E*(.04+.7*pow(1.-nv,5.))*g,a*E*1.25,step(.5,vM.r));
c+=a*L*pow(1.-nv,3.)*.25*step(.88,r);c=mix(c,a*vM.b*4.,step(.05,vM.b));
#ifdef SALA
c=carta(c);
#endif
gl_FragColor=fin(c+gw,1.);}`})}
// Quinte e pedane degli ambienti in esposizione: due lastre 160×320 affiancate, luce calcolata, riflesso della sala
export function quinta(p){return mat({uniforms:{uMap:{value:p.map},uLm:{value:p.luce},uR:{value:new T.Vector4(...p.lm)},uM:{value:new T.Vector2(...p.m)},uK:{value:p.k},uPl:{value:p.largo},uEnv:{value:null},uBa:{value:p.box[0]},uBb:{value:p.box[1]},uBc:{value:p.box[2]}},fragmentShader:COMMON+REFL+`
varying vec3 vP,vN;varying vec2 vU;uniform float uPl;uniform sampler2D uMap,uLm;uniform vec4 uR;uniform vec2 uM;uniform float uK;
void main(){if(uMirror>.5&&vP.y<uMh+.002)discard;vec2 q=vU*uM/vec2(1.6,3.2);vec2 dx=dFdx(q)*.7,dy=dFdy(q)*.7;float c=floor(q.x);vec2 f=vec2(q.x-c,q.y);float e=min(f.x,1.-f.x)*1.6;if(c>.5)f=vec2(1.-f.x,1.-f.y);
vec3 a=pow(textureGrad(uMap,vec2(clamp(f.x,.002,.998),1.-f.y),dx,dy).rgb,vec3(1.12));a*=mix(.55,1.,smoothstep(.0007,.0022,e));
vec2 A=vec2(uPl,448.),z=clamp(vU*uR.zw*A,vec2(1.),uR.zw*A-1.)/A;vec3 L=pow(textureLod(uLm,uR.xy+z,0.).rgb,vec3(2.2))*4.;L/=1.+.22*max(L.r,L.b);
vec3 V=normalize(vP-cameraPosition),N=normalize(vN);float nv=clamp(-dot(N,V),0.,1.);float F=.04+.7*pow(1.-nv,5.);vec3 R=amb(vP,reflect(V,N),2.);gl_FragColor=fin(carta(a*L+R*F*min(1.,uK*5.)),1.);}`})}

export function trama(p){return mat({defines:p.fuori?{VLI:1,FUORI:1}:{VLI:1},side:T.DoubleSide,uniforms:{uMap:{value:p.map}},fragmentShader:COMMON+`
varying vec3 vP,vN;varying vec2 vU;varying vec4 vLi;uniform sampler2D uMap;
void main(){vec3 gw=vec3(0.);
#ifndef FUORI
costruisci(vP,gw);
#endif
if(uMirror>.5&&vP.y<uMh+.002)discard;vec3 a=texture2D(uMap,vU).rgb;vec3 c=a*dec(vLi.rgb)+gw;
#ifdef FUORI
c=carta(c);
#endif
gl_FragColor=fin(c,1.);}`})}
export function vetro(p){return mat({transparent:true,depthWrite:false,side:T.DoubleSide,uniforms:{uEnv:{value:null},uBa:{value:p.box[0]},uBb:{value:p.box[1]},uBc:{value:p.box[2]}},fragmentShader:COMMON+REFL+`
varying vec3 vP,vN;void main(){vec3 gw=vec3(0.);costruisci(vP,gw);vec3 V=normalize(vP-cameraPosition),N=normalize(vN);if(dot(N,V)>0.)N=-N;float F=.03+.8*pow(1.-clamp(-dot(N,V),0.,1.),5.);vec3 R=amb(vP,reflect(V,N),.5);gl_FragColor=fin(R*F*1.2+gw*.3,min(F+.03,.9));}`})}
export function acqua(){return mat({uniforms:{},fragmentShader:COMMON+`
varying vec3 vP;uniform sampler2D uRef;uniform mat4 uRefM;uniform float uRefOn;
void main(){vec3 gw=vec3(0.);costruisci(vP,gw);if(uMirror>.5)discard;vec2 p=vP.xz;float t=uTime*.7;
vec2 n=vec2(sin(p.x*3.1+t)+.6*sin(p.y*5.3-t*1.3+p.x)+.4*sin(p.x*9.+p.y*7.+t*2.1),sin(p.y*3.7-t*.9)+.6*sin(p.x*4.7+t*1.1-p.y)+.4*sin(p.y*10.-p.x*6.-t*1.8))*.012;
vec3 V=normalize(vP-cameraPosition),N=normalize(vec3(n.x,1.,n.y));float F=.09+.91*pow(1.-clamp(-dot(N,V),0.,1.),4.);
vec4 s=uRefM*vec4(vP,1.);vec2 u=s.xy/s.w+n*1.6;vec3 R=uRefOn>.5&&uMh>-.5?textureLod(uRef,u,0.8).rgb:textureLod(uSkyC,reflect(V,N),2.).rgb;
float ca=pow(.5+.5*sin(p.x*5.+n.x*90.+t)*sin(p.y*5.+n.y*90.-t),3.);vec3 c=vec3(.012,.11,.15)*(1.+ca*.9)+vec3(.01,.07,.09);gl_FragColor=fin(mix(c,R,F)+gw,1.);}`})}

// Cielo reale (Poly Haven, CC0) ruotato perché il sole coincida con quello delle ombre
export function cielo(){return new T.ShaderMaterial({side:T.BackSide,depthWrite:false,uniforms:U,vertexShader:`varying vec3 d;void main(){d=position;gl_Position=projectionMatrix*mat4(mat3(viewMatrix))*vec4(position,1.);gl_Position.z=gl_Position.w*.99999;}`,
fragmentShader:COMMON+`varying vec3 d;uniform sampler2D uSkyT;void main(){vec3 n=normalize(d);float az=atan(n.x,-n.z)-atan(uSun.x,-uSun.z);vec2 u=vec2(0.5986+az/6.2831853,1.-asin(clamp(n.y,.003,.999))/1.5707963);
vec3 c=pow(textureLod(uSkyT,u,0.).rgb,vec3(2.2))*1.25;c=mix(vec3(dot(c,vec3(.25,.6,.15))),c,.80);if(uOut<.5)c=mix(c,vec3(.50,.45,.38),smoothstep(.0,-.12,n.y));gl_FragColor=fin(carta(c),1.);}`})}

const PV=(i)=>(i?'#define USE_I\n':'')+`varying vec3 vP,vN,vL;varying vec2 vU;varying float vH;void main(){mat4 m=modelMatrix;
#ifdef USE_I
m=m*instanceMatrix;vH=fract(instanceMatrix[3].x*3.17+instanceMatrix[3].z*1.3);
#else
vH=.1;
#endif
vL=normal;vU=uv;vec4 w=m*vec4(position,1.);vP=w.xyz;vN=normalize(mat3(m)*normal);gl_Position=projectionMatrix*viewMatrix*w;}`;
// Pavimentazione della corte: lastre 120×240, lucide, con le ombre e il riflesso di quello che ci sta sopra
// con g={map,xo,xe,yc,ra}: la strada della visita, una fascia di lastre scure bordata d'ottone che gira intorno allo showroom
export function corte(map,g){return new T.ShaderMaterial({defines:g?{VIA:1}:{},uniforms:Object.assign({uMap:{value:map},uVia:{value:g?g.map:null},uG:{value:g?new T.Vector4(g.xo,g.xe,-g.yc,g.ra):new T.Vector4()}},U),vertexShader:PV(0),fragmentShader:COMMON+`varying vec3 vP,vN;uniform sampler2D uMap,uRef;uniform mat4 uRefM;uniform float uRefOn;uniform sampler2D uSala,uVia;uniform vec4 uG;uniform vec3 uPosa;
void main(){if(uMirror>.5)discard;vec2 u=vP.zx/vec2(1.2,2.4),dx=dFdx(u),dy=dFdy(u);vec2 c=floor(u),f=u-c,q=min(f,1.-f)*vec2(1.2,2.4);if(h1(c+3.7)>.5)f=1.-f;float k=floor(h1(c+1.3)*3.99);f=clamp(f,.002,.998);
vec3 a=pow(textureGrad(uMap,vec2((k+f.x)/4.,1.-f.y),dx*vec2(.175,.7),dy*vec2(.175,.7)).rgb,vec3(mix(1.25,1.12,uInt)))*(.94+.08*h1(c+9.))*mix(vec3(1.),vec3(.97,.945,.955),uInt);
vec2 w=vec2(length(vec2(dx.x,dy.x))*1.2,length(vec2(dx.y,dy.y))*2.4);vec2 g=smoothstep(vec2(.0016)+w*.75,vec2(.0016)-w*.25,q)*clamp(.0032/max(w,1e-5),0.,1.);float gr=max(g.x,g.y);
float ot=0.;
#ifdef VIA
if(uInt>.5){vec2 k=vP.xz-vec2(clamp(vP.x,uG.x,uG.y),uG.z);float l=length(k),e=l-uG.w,b=abs(e),lu=vP.x>uG.y||vP.x<uG.x?atan(vP.x>uG.y?vP.x-uG.y:uG.x-vP.x,k.y)*uG.w*.955:vP.x-uG.x+floor(step(0.,k.y))*1.3;
vec2 r=vec2((e+.6)/1.2,lu/2.4),rx=dFdx(vP.xz)/2.4,ry=dFdy(vP.xz)/2.4;float w1=max(length(rx),length(ry))*2.4;vec2 h=fract(r);float c1=floor(r.y);if(h1(vec2(c1,3.))>.5)h=1.-h;
vec3 d=pow(textureGrad(uVia,clamp(h,.002,.998),vec2(length(rx)*1.4,0.),vec2(0.,length(ry)*.8)).rgb,vec3(1.1));float fu=min(fract(r.y),1.-fract(r.y))*2.4;d*=mix(1.,.6,smoothstep(.0016+w1,.0016,fu)*clamp(.004/max(w1,1e-5),0.,1.));
float in1=smoothstep(.6+w1*.5,.6-w1*.5,b);a=mix(a,d,in1);gr*=1.-in1;ot=smoothstep(.024+w1*.5,.024-w1*.5,abs(b-.612))*min(1.,.048/max(w1,.001));}
#endif
vec3 V=normalize(vP-cameraPosition);float nv=clamp(-V.y,0.,1.),F=min(.05+.75*pow(1.-nv,5.),.62);
vec3 L=SOLE*.50+OMBRA*.72;if(uInt>.5){vec2 t=clamp(vec2((vP.x+86.)/98.,(-vP.z+9.5)/26.),.001,.999);L=pow(textureLod(uSala,vec2(t.x,t.y*544./1104.),0.).rgb,vec3(2.2))*4.;vec2 z=max(abs(vP.xz-uPosa.xy)-1.75,0.);L*=1.-.55*uPosa.z*exp(-length(z)*1.7);}else{vec2 e=max(vec2(-8.1,-9.5)-vP.xz,vP.xz-vec2(30.,1.5));float d=length(max(e,0.))+min(max(e.x,e.y),0.);L*=1.-.5*exp(-max(d,0.)*1.1)*smoothstep(0.,1.,mix(-9.,33.,uBuild)-vP.x);}
vec3 R=textureLod(uSkyC,reflect(V,vec3(0.,1.,0.)),2.5).rgb;if(uRefOn>.5&&uMh<-.5){vec4 s=uRefM*vec4(vP,1.);vec2 t=s.xy/s.w;R=textureLod(uRef,t,.7).rgb*.6+textureLod(uRef,t,2.6).rgb*.4;}
vec3 col=a*(1.-gr*.55)*L*(1.-F*.6)+R*F*(1.-gr*.6);col=mix(col,vec3(.62,.42,.17)*(L*.55+R*.7),ot);col=carta(col);col=mix(col,vec3(.50,.40,.24),gr*uPaper*.55);gl_FragColor=fin(col,1.);}`})}
// Pareti e soffitto dello showroom al chiuso, con la luce calcolata in Blender (sala.webp)
export function parete(k,map){return new T.ShaderMaterial({side:T.DoubleSide,defines:map?{LASTRE:1}:{},uniforms:Object.assign({uK:{value:k},uMap:{value:map||null}},U),vertexShader:PV(0),fragmentShader:COMMON+`varying vec3 vP,vN;uniform sampler2D uSala,uMap;uniform float uK;varying vec2 vU;
void main(){float x=(vP.x+86.)/98.,y=(-vP.z+9.5)/26.,z=(vP.y+1.05)/6.65;vec4 r;vec2 t;
if(uK<.5){r=vec4(0.,544.,1024.,272.);t=vec2(x,1.-y);}else if(uK<1.5){r=vec4(0.,816.,2048.,144.);t=vec2(x,z);}else if(uK<2.5){r=vec4(0.,960.,2048.,144.);t=vec2(1.-x,z);}else if(uK<3.5){r=vec4(1024.,544.,512.,128.);t=vec2(1.-y,z);}else{r=vec4(1536.,544.,512.,128.);t=vec2(y,z);}
vec2 u=(r.xy+clamp(t*r.zw,vec2(1.),r.zw-1.))/vec2(2048.,1104.);vec3 L=pow(textureLod(uSala,u,0.).rgb,vec3(2.2))*4.;vec3 a=uK<.5?vec3(.86,.85,.835):vec3(.83,.81,.78);
#ifdef LASTRE
// una lastra gigante per campo, a tutta altezza, con profilo di ottone
vec2 f=vec2(vU.x,.1165+vU.y*.767);a=pow(textureGrad(uMap,vec2(f.x,1.-f.y),dFdx(f)*.7,dFdy(f)*.7).rgb,vec3(1.12));vec2 d=min(vU,1.-vU)*vec2(4.3333,6.65);float w=max(fwidth(vP.z),.001),o=1.-smoothstep(.028-w*.5,.028+w*.5,min(d.x,d.y));
vec3 V=normalize(vP-cameraPosition),N=normalize(vN);if(dot(N,V)>0.)N=-N;float F=.04+.75*pow(1.-clamp(-dot(N,V),0.,1.),5.);L=vec3(dot(L,vec3(.3,.6,.1)))*1.3;
gl_FragColor=fin(carta(mix(a*L+vec3(dot(textureLod(uSkyC,reflect(V,N),3.).rgb,vec3(.3,.6,.1)))*F*.8,vec3(.62,.42,.17)*(.35+L*.5),o)),1.);return;
#endif
gl_FragColor=fin(carta(a*L),1.);}`})}
export function luce(){return new T.ShaderMaterial({uniforms:U,vertexShader:PV(0),fragmentShader:COMMON+`varying vec3 vP;void main(){if(uMirror>.5&&vP.y<uMh+.002)discard;gl_FragColor=fin(carta(vec3(2.9,2.65,2.25)),1.);}`})}
export function mare(){return new T.ShaderMaterial({uniforms:U,vertexShader:PV(0),fragmentShader:COMMON+`varying vec3 vP;float vn(vec2 p){vec2 i=floor(p),f=p-i;f=f*f*(3.-2.*f);return mix(mix(h1(i),h1(i+vec2(1.,0.)),f.x),mix(h1(i+vec2(0.,1.)),h1(i+vec2(1.,1.)),f.x),f.y);}
void main(){if(uMirror>.5)discard;vec3 D=vP-cameraPosition;float l=length(D);vec3 V=D/l;vec2 p=vP.xz;float t=uTime*.8;
vec2 n=vec2(0.);float a=.16,q=.35;mat2 m=mat2(.8,.6,-.6,.8);vec2 w=p;for(int i=0;i<4;i++){vec2 z=w*q+vec2(t*.6,-t*.35);n+=(vec2(vn(z+vec2(.25,0.))-vn(z-vec2(.25,0.)),vn(z+vec2(0.,.25))-vn(z-vec2(0.,.25))))*a*smoothstep(1.,.2,l*q*.006);w=m*w;q*=2.1;a*=.8;}vec3 N=normalize(vec3(n.x,1.,n.y));
float F=.03+.9*pow(1.-clamp(-dot(N,V),0.,1.),5.);vec3 r=reflect(V,N);r.y=abs(r.y)+.02;vec3 R=textureLod(uSkyC,r,1.5).rgb;vec3 c=mix(vec3(.012,.085,.12),R,min(F,.8));
vec3 h=textureLod(uSkyC,normalize(vec3(V.x,.02,V.z)),2.).rgb;c=mix(c,h,1.-exp(-l*l*1.1e-6));gl_FragColor=fin(carta(c),1.);}`})}
// Grandi lastre in piedi lungo il viale
export function lastraPiena(map,cols,inst){return new T.ShaderMaterial({uniforms:Object.assign({uMap:{value:map},uCols:{value:cols},uK:{value:.2}},U),vertexShader:PV(inst),
fragmentShader:COMMON+`varying vec3 vP,vN,vL;varying vec2 vU;varying float vH;uniform sampler2D uMap;uniform float uCols,uK;
void main(){if(uMirror>.5&&vP.y<uMh+.002)discard;vec3 N=normalize(vN),V=normalize(vP-cameraPosition);bool face=abs(vL.z)>.5;vec3 a=vec3(.66,.61,.54);if(face){vec2 u=vU;u.x=(floor(vH*uCols*.999)+clamp(u.x,.003,.997))/uCols;a=pow(texture2D(uMap,vec2(u.x,1.-u.y),-.5).rgb,vec3(1.12));}
float nv=clamp(-dot(N,V),0.,1.);vec3 L=SOLE*max(dot(N,uSun),0.)*.95+OMBRA*(.85+.15*N.y)+uK*nv*vec3(1.,.96,.9)*(1.-.4*uInt)+portali(N);
float F=.04+.75*pow(1.-nv,5.);vec3 R=textureLod(uSkyC,reflect(V,N),face?1.5:4.).rgb;R=mix(R,vec3(dot(R,vec3(.3,.6,.1))),.85*uInt);gl_FragColor=fin(carta(a*L+R*F*(face?1.:.3)),1.);}`})}
// Metalli e smalti (logo, basi, vasi, gradini)
export function smalto(c,met,o={}){return new T.ShaderMaterial({defines:o.casa?{CASA:1}:{},uniforms:Object.assign({uC:{value:new T.Vector3(...c)},uMet:{value:met}},U),vertexShader:PV(o.inst),
fragmentShader:COMMON+`varying vec3 vP,vN;uniform vec3 uC;uniform float uMet;void main(){vec3 gw=vec3(0.);
#ifdef CASA
costruisci(vP,gw);
#endif
if(uMirror>.5&&vP.y<uMh+.002)discard;vec3 V=normalize(vP-cameraPosition),N=normalize(vN),R=reflect(V,N);float nv=clamp(-dot(N,V),0.,1.);vec3 E=textureLod(uSkyC,R,uMet>.5?2.2:1.).rgb;vec3 L=SOLE*max(dot(N,uSun),0.)*.95+OMBRA*(.8+.2*N.y)+portali(N);
float sp=pow(max(dot(R,uSun),0.),60.)*(1.-uInt);vec3 m=uC*(E*1.15+L*.42+.08)+uC*sp*1.5,d=uC*L+E*(.05+.7*pow(1.-nv,5.))+sp*.25;vec3 c=mix(d,m,uMet);
#ifndef CASA
c=carta(c);
#endif
gl_FragColor=fin(c+gw,1.);}`})}
// Ombre portate a terra
export function ombra(){return new T.ShaderMaterial({transparent:true,depthWrite:false,side:T.DoubleSide,polygonOffset:true,polygonOffsetFactor:-2,polygonOffsetUnits:-4,uniforms:U,vertexShader:`varying vec2 u;void main(){u=uv;gl_Position=projectionMatrix*viewMatrix*vec4(position,1.);}`,
fragmentShader:COMMON+`varying vec2 u;void main(){float s=.012+.11*u.y;float a=smoothstep(-s,s,u.x)*smoothstep(1.+s,1.-s,u.x)*smoothstep(1.02,1.-s,u.y);gl_FragColor=vec4(.10,.09,.13,a*.42*(1.-uPaper));}`})}
// Il disegno tecnico: linee di spessore costante che si tracciano da sole
export function linee(){return new T.ShaderMaterial({transparent:true,depthWrite:false,side:T.DoubleSide,uniforms:Object.assign({uD:{value:0},uA:{value:1},uRis:{value:new T.Vector2(1,1)},uSp:{value:1.5}},U),vertexShader:`attribute vec3 b;attribute vec4 t;varying vec2 vT;varying float vX;uniform vec2 uRis;uniform float uSp;void main(){vT=t.xy;vX=position.x;mat4 M=projectionMatrix*viewMatrix;vec4 a=M*vec4(position,1.),c=M*vec4(b,1.);vec2 d=normalize((c.xy/c.w-a.xy/a.w)*uRis+vec2(1e-6))*t.z;a.xy+=vec2(-d.y,d.x)*t.w*uSp/uRis*a.w;gl_Position=a;}`,
fragmentShader:COMMON+`varying vec2 vT;varying float vX;uniform float uD,uA;void main(){float k=uD*1.6-vT.y*.6;float e=k-vT.x;if(e<0.)discard;float b=mix(-9.,33.,uBuild)-vX;float f=uBuild>0.?smoothstep(3.,-.5,b):1.;vec3 c=mix(vec3(.30,.16,.03),vec3(1.,.58,.10),exp(-e*9.));gl_FragColor=fin(c,uA*f*.92);}`})}

// Posa: massetto, adesivo pettinato, lastre
export function strato(kind,map){return new T.ShaderMaterial({uniforms:Object.assign({uMap:{value:map},uV:{value:0},uKind:{value:kind}},U),vertexShader:`varying vec3 vP,vN,vL;void main(){vL=position;vec4 w=modelMatrix*vec4(position,1.);vP=w.xyz;vN=normalize(mat3(modelMatrix)*normal);gl_Position=projectionMatrix*viewMatrix*w;}`,
fragmentShader:COMMON+`varying vec3 vP,vN,vL;uniform sampler2D uMap;uniform float uV,uKind;void main(){vec3 N=normalize(vN);if(uMirror>.5&&vP.y<uMh+.002)discard;vec3 a=texture2D(uMap,vL.xz*.28+vL.y).rgb;float m=dot(a,vec3(.33));
if(uKind<.5){a=mix(vec3(m),a,.25)*1.5*vec3(1.,.97,.92);if(-1.8+uV*3.8<vL.x+.18*sin(vL.z*3.)+.06*sin(vL.z*17.))discard;}
else{if(-1.8+uV*3.8<vL.x+.10*sin(vL.z*5.)+.05*sin(vL.z*23.))discard;float s=vL.z*46.+.25*sin(vL.x*2.);a=vec3(.60,.585,.55)*(.86+.28*m);if(N.y>.5){N=normalize(vec3(0.,1.,cos(s)*1.1));a*=.72+.28*smoothstep(-1.,.6,sin(s));}}
float nl=max(dot(N,uSun),0.);gl_FragColor=fin(carta(a*(SOLE*nl*1.0+OMBRA*(.6+.4*N.y))),1.);}`})}
