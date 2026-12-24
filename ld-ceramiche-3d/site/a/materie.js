// Materiali del percorso: piastrelle, arredi, riflessi, pianeta, cielo.
import * as T from './three.module.min.js';
export const U={ // valori condivisi da tutti i materiali
  uOut:{value:1},uMirror:{value:0},uTime:{value:0},uBuild:{value:0},uSun:{value:new T.Vector3(-.42,.50,.78).normalize()},uSunP:{value:new T.Vector3(-.80,.34,-.12).normalize()},
  uRef:{value:null},uRefM:{value:new T.Matrix4()},uRefOn:{value:0},uExp:{value:.92},uPx:{value:new T.Vector2(1,1)}
};
const COMMON=`
precision highp float;
uniform float uOut,uMirror,uTime,uBuild,uExp;uniform vec3 uSun,uSunP;
float h1(vec2 p){p=fract(p*vec2(123.34,456.21));p+=dot(p,p+45.32);return fract(p.x*p.y);}
vec3 aces(vec3 c){c*=uExp;float x=min(c.r,min(c.g,c.b)),o=x<.08?x-6.25*x*x:.04;c-=o;float p=max(c.r,max(c.g,c.b));const float s=.76;if(p<s)return c;float d=1.-s,n=1.-d*d/(p+d-s);c*=n/p;float g=1.-1./(.15*(p-n)+1.);return mix(c,vec3(n),g);}
vec3 enc(vec3 c){return mix(c*12.92,1.055*pow(max(c,0.),vec3(1./2.4))-.055,step(.0031308,c));}
vec4 fin(vec3 c,float a){if(uOut<.5)return vec4(c,a);c=enc(aces(c));c+=(h1(gl_FragCoord.xy+fract(uTime))-.5)/255.;return vec4(c,a);}
vec3 dec(vec3 c){c=pow(c,vec3(2.2))*5.;return mix(vec3(dot(c,vec3(.3,.6,.1))),c,.5);} // luce bilanciata: i colori delle lastre restano fedeli
// la casa prende forma da ovest a est
void costruisci(vec3 p,inout vec3 glow){float f=mix(-9.,33.,uBuild)-p.x-1.6*h1(floor(vec2(p.x*.9,p.y*1.3+p.z*.8)))-.25*p.y;if(f<0.)discard;glow=vec3(1.,.66,.26)*exp(-f*5.)*2.4*step(uBuild,.999);}
vec3 studio(vec3 d){float a=smoothstep(.35,.75,d.y)*1.5;float s=smoothstep(.86,.97,dot(d,normalize(vec3(-.6,.25,.76))));float k=smoothstep(.02,.0,abs(d.y-.12))*.7;return vec3(1.,.93,.82)*(a*.55+s*2.2+k*.8)+vec3(.05,.07,.15)*(1.-d.y)*.6;}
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
function mat(o){const m=new T.ShaderMaterial(Object.assign({vertexShader:VS},o));m.uniforms=Object.assign({},U,o.uniforms);return m}

// Superficie piastrellata: ogni lastra 60×120 è scelta e ruotata a caso, con la sua fuga.
export function piastrella(p){return mat({side:T.DoubleSide,uniforms:{uS:{value:p.s||1},uA:{value:p.a},uB:{value:p.b||p.a},uCa:{value:p.ca},uCb:{value:p.cb||p.ca},uRa:{value:p.ra},uRb:{value:p.rb??p.ra},uW:{value:0},uWc:{value:new T.Vector2(5,-3)},uLm:{value:p.lm},uGl:{value:p.gl??1},uEnv:{value:null},uBa:{value:p.box[0]},uBb:{value:p.box[1]},uBc:{value:p.box[2]}},
fragmentShader:COMMON+REFL+`
varying vec3 vP,vN;varying vec2 vU,vL;uniform sampler2D uA,uB,uLm,uRef;uniform mat4 uRefM;uniform float uCa,uCb,uRa,uRb,uW,uGl,uRefOn;uniform vec2 uWc;uniform float uS;
vec3 lastra(sampler2D t,float n,float r,vec2 u,vec2 dx,vec2 dy){vec2 c=floor(u),f=u-c;if(r>.5&&h1(c+3.7)>.5)f=1.-f;float k=floor(h1(c+1.3)*n*.999);vec2 s=vec2(1./n,1.);f=clamp(f,.002,.998);return textureGrad(t,vec2((k+f.x)/n,1.-f.y),dx*s,dy*s).rgb;}
void main(){vec3 gw=vec3(0.);costruisci(vP,gw);if(uMirror>.5&&vP.y<.002)discard;
bool pav=abs(vP.y)<.004&&abs(vN.y)>.9;vec2 U=vU/uS;vec2 dx=dFdx(U),dy=dFdy(U);vec3 a=lastra(uA,uCa,uRa,U,dx,dy);float ring=0.;
if(uW>0.){float d=distance(vP.xz,uWc)+1.2*h1(floor(vU));float e=uW-d;if(e>0.)a=lastra(uB,uCb,uRb,U,dx,dy);ring=exp(-abs(e)*3.)*step(uW,13.9);}
vec2 q=fract(U);q=min(q,1.-q)*vec2(.6,1.2)*uS;vec2 w=vec2(length(vec2(dx.x,dy.x))*.6,length(vec2(dx.y,dy.y))*1.2)*uS;vec2 g=smoothstep(vec2(.0009)+w*.75,vec2(.0009)-w*.25,q)*clamp(.0018/max(w,1e-5),0.,1.);float gr=max(g.x,g.y)*.5;
a*=1.-gr;vec3 L=dec(texture2D(uLm,vL).rgb);L/=1.+.30*max(L.r,L.b);a=pow(a,vec3(1.18));vec3 V=normalize(vP-cameraPosition),N=normalize(vN);if(dot(N,V)>0.)N=-N;float nv=clamp(-dot(N,V),0.,1.);float F=.055+.80*pow(1.-nv,4.5);
vec3 R;
if(pav&&uRefOn>.5){vec4 s=uRefM*vec4(vP,1.);vec2 t=s.xy/s.w;float l=.6+1.6*uGl*0.;R=textureLod(uRef,t,l).rgb*.6+textureLod(uRef,t,l+2.).rgb*.4;}
else R=amb(vP,reflect(V,N),pav?2.4:1.6);
vec3 c=a*L+R*F*uGl*(1.-gr)+gw+vec3(1.,.72,.32)*ring*.9;gl_FragColor=fin(c,1.);}`})}

// Finiture senza trama (muri, metalli, tessuti) e oggetti con trama
export function finitura(p){const d={COL:1};if(!p.lm)d.VLI=1;return mat({defines:d,side:T.DoubleSide,uniforms:{uLm:{value:p.lm||null},uEnv:{value:null},uBa:{value:p.box[0]},uBb:{value:p.box[1]},uBc:{value:p.box[2]}},
fragmentShader:COMMON+REFL+`
varying vec3 vP,vN;varying vec2 vL;varying vec4 vC,vM,vLi;uniform sampler2D uLm;
void main(){vec3 gw=vec3(0.);costruisci(vP,gw);if(uMirror>.5&&vP.y<.002)discard;
vec3 a=pow(vC.rgb,vec3(2.2));
#ifdef VLI
vec3 L=dec(vLi.rgb);
#else
vec3 L=dec(texture2D(uLm,vL).rgb);
#endif
vec3 V=normalize(vP-cameraPosition),N=normalize(vN);if(dot(N,V)>0.)N=-N;float nv=clamp(-dot(N,V),0.,1.);float r=vM.g;
float g=(1.-r)*(1.-r);vec3 E=amb(vP,reflect(V,N),r*7.);vec3 c=mix(a*L+E*(.04+.7*pow(1.-nv,5.))*g,a*E*1.25,step(.5,vM.r));
c+=a*L*pow(1.-nv,3.)*.25*step(.88,r);c=mix(c,a*vM.b*4.,step(.05,vM.b));gl_FragColor=fin(c+gw,1.);}`})}
export function trama(p){return mat({defines:{VLI:1},side:T.DoubleSide,uniforms:{uMap:{value:p.map}},fragmentShader:COMMON+`
varying vec3 vP,vN;varying vec2 vU;varying vec4 vLi;uniform sampler2D uMap;
void main(){vec3 gw=vec3(0.);costruisci(vP,gw);if(uMirror>.5&&vP.y<.002)discard;vec3 a=texture2D(uMap,vU).rgb;gl_FragColor=fin(a*dec(vLi.rgb)+gw,1.);}`})}
export function vetro(p){return mat({transparent:true,depthWrite:false,side:T.DoubleSide,uniforms:{uEnv:{value:null},uBa:{value:p.box[0]},uBb:{value:p.box[1]},uBc:{value:p.box[2]}},fragmentShader:COMMON+REFL+`
varying vec3 vP,vN;void main(){vec3 gw=vec3(0.);costruisci(vP,gw);vec3 V=normalize(vP-cameraPosition),N=normalize(vN);if(dot(N,V)>0.)N=-N;float F=.03+.8*pow(1.-clamp(-dot(N,V),0.,1.),5.);vec3 R=amb(vP,reflect(V,N),.5);gl_FragColor=fin(R*F*1.2+gw*.3,min(F+.03,.9));}`})}
export function acqua(){return mat({uniforms:{},fragmentShader:COMMON+`
varying vec3 vP;uniform sampler2D uRef;uniform mat4 uRefM;uniform float uRefOn;
void main(){vec3 gw=vec3(0.);costruisci(vP,gw);if(uMirror>.5)discard;vec2 p=vP.xz;float t=uTime*.7;
vec2 n=vec2(sin(p.x*3.1+t)+.6*sin(p.y*5.3-t*1.3+p.x)+.4*sin(p.x*9.+p.y*7.+t*2.1),sin(p.y*3.7-t*.9)+.6*sin(p.x*4.7+t*1.1-p.y)+.4*sin(p.y*10.-p.x*6.-t*1.8))*.012;
vec3 V=normalize(vP-cameraPosition),N=normalize(vec3(n.x,1.,n.y));float F=.09+.91*pow(1.-clamp(-dot(N,V),0.,1.),4.);
vec4 s=uRefM*vec4(vP,1.);vec2 u=s.xy/s.w+n*1.6;vec3 R=uRefOn>.5?textureLod(uRef,u,0.8).rgb:vec3(.02,.03,.07);
float ca=pow(.5+.5*sin(p.x*5.+n.x*90.+t)*sin(p.y*5.+n.y*90.-t),3.);vec3 c=vec3(.004,.022,.052)*(1.+ca*1.4)+vec3(.004,.030,.052);gl_FragColor=fin(mix(c,R,F)+gw,1.);}`})}

// Cielo: nebulosa blu notte con un filo d'oro (calcolata una volta sola)
export function cielo(){return new T.ShaderMaterial({side:T.BackSide,depthWrite:false,uniforms:U,vertexShader:`varying vec3 d;void main(){d=position;gl_Position=projectionMatrix*mat4(mat3(viewMatrix))*vec4(position,1.);gl_Position.z=gl_Position.w*.99999;}`,
fragmentShader:COMMON+`varying vec3 d;
float h3(vec3 p){p=fract(p*.3183+.1);p*=17.;return fract(p.x*p.y*p.z*(p.x+p.y+p.z));}
float ns(vec3 x){vec3 i=floor(x),f=fract(x);f=f*f*(3.-2.*f);return mix(mix(mix(h3(i),h3(i+vec3(1,0,0)),f.x),mix(h3(i+vec3(0,1,0)),h3(i+vec3(1,1,0)),f.x),f.y),mix(mix(h3(i+vec3(0,0,1)),h3(i+vec3(1,0,1)),f.x),mix(h3(i+vec3(0,1,1)),h3(i+vec3(1,1,1)),f.x),f.y),f.z);}
float fb(vec3 p){float a=.5,s=0.;for(int i=0;i<6;i++){s+=a*ns(p);p=p*2.03+7.1;a*=.5;}return s;}
void main(){vec3 n=normalize(d);float b=n.y*.86+n.x*.32-n.z*.38;float band=exp(-b*b*7.);float w=fb(n*2.2+fb(n*3.+4.)*1.4);float k=fb(n*5.+w*2.);
vec3 c=vec3(.0035,.0055,.016)+vec3(.010,.022,.070)*pow(w,3.)*1.6;c+=band*(vec3(.018,.036,.10)*pow(k,2.)*1.6+vec3(.42,.21,.075)*pow(max(k-.40,0.),1.7)*1.5);c*=1.-.65*band*smoothstep(.5,.68,fb(n*4.+9.));
gl_FragColor=vec4(c,1.);}`})}
export function sfondo(env){return new T.ShaderMaterial({side:T.BackSide,depthWrite:false,uniforms:Object.assign({uSky:{value:env}},U),vertexShader:`varying vec3 d;void main(){d=position;gl_Position=projectionMatrix*mat4(mat3(viewMatrix))*vec4(position,1.);gl_Position.z=gl_Position.w*.99999;}`,fragmentShader:COMMON+`varying vec3 d;uniform samplerCube uSky;void main(){gl_FragColor=fin(textureCube(uSky,d).rgb,1.);}`})}
export function stelle(){return new T.ShaderMaterial({transparent:true,depthWrite:false,blending:T.AdditiveBlending,uniforms:U,vertexShader:`attribute vec3 k;varying vec3 c;uniform vec2 uPx;uniform float uTime;void main(){gl_Position=projectionMatrix*mat4(mat3(viewMatrix))*vec4(position,1.);gl_Position.z=gl_Position.w*.9999;gl_PointSize=k.x*uPx.x;c=mix(vec3(.72,.82,1.),vec3(1.,.82,.55),k.y)*(1.5+.4*sin(uTime*(.6+k.z*2.)+k.z*60.));}`,
fragmentShader:`precision highp float;varying vec3 c;void main(){vec2 p=gl_PointCoord-.5;float a=exp(-dot(p,p)*22.);gl_FragColor=vec4(c*a,a);}`})}

// Pianeta rivestito di lastre: fughe dorate che si accendono nella parte in ombra
export function pianeta(map){return new T.ShaderMaterial({uniforms:Object.assign({uMap:{value:map}},U),vertexShader:`varying vec3 vP,vN,vO;void main(){vO=position;vec4 w=modelMatrix*vec4(position,1.);vP=w.xyz;vN=normalize(mat3(modelMatrix)*normal);gl_Position=projectionMatrix*viewMatrix*w;}`,
fragmentShader:COMMON+`varying vec3 vP,vN,vO;uniform sampler2D uMap;
void main(){vec3 o=normalize(vO),a=abs(o);vec2 u;float f;if(a.x>a.y&&a.x>a.z){u=o.zy/a.x;f=o.x>0.?1.:2.;}else if(a.y>a.z){u=o.xz/a.y;f=o.y>0.?3.:4.;}else{u=o.xy/a.z;f=o.z>0.?5.:6.;}
u=atan(u)*1.27324;vec2 g=(u*.5+.5)*vec2(8.,4.);vec2 dx=dFdx(g),dy=dFdy(g);float jump=step(.4,max(length(dx),length(dy)));dx*=1.-jump;dy*=1.-jump;vec2 c=floor(g),q=g-c;float r=h1(c+f*7.);if(r>.5)q=1.-q;
vec3 t=textureGrad(uMap,vec2(q.x,q.y),dx,dy).rgb;t=pow(t,vec3(1.35))*(.85+.4*h1(c+f*3.1))*1.5;
vec2 e=min(fract(g),1.-fract(g))*vec2(.5,1.);float w=max(length(dx),length(dy))*.7;float gl=smoothstep(.0045+w,.0015,min(e.x,e.y))*clamp(.012/w,.0,1.)*(1.-jump*.8);
vec3 N=normalize(vN),V=normalize(vP-cameraPosition);float nl=dot(N,uSunP);float D=smoothstep(-.10,1.,nl);float rim=pow(1.-clamp(-dot(N,V),0.,1.),3.);
vec3 H=normalize(uSunP-V);float sp=pow(max(dot(N,H),0.),60.)*(1.-gl)*.9;
vec3 C=t*(D*1.9+.012)*vec3(1.,.95,.88)+sp*vec3(1.,.85,.62)*smoothstep(0.,.2,nl)*.5;C=mix(C,vec3(1.,.60,.22)*(.16+1.15*smoothstep(.30,-.20,nl)*(.25+.75*h1(c+f))),gl*.85);
C+=rim*(vec3(.10,.20,.55)*smoothstep(-.5,.5,nl)*.7+vec3(1.,.55,.2)*smoothstep(-.1,.9,nl)*.18);gl_FragColor=fin(C,1.);}`})}
export function alone(){return new T.ShaderMaterial({side:T.BackSide,transparent:true,depthWrite:false,blending:T.AdditiveBlending,uniforms:U,vertexShader:`varying vec3 vP,vN;void main(){vec4 w=modelMatrix*vec4(position,1.);vP=w.xyz;vN=normalize(mat3(modelMatrix)*normal);gl_Position=projectionMatrix*viewMatrix*w;}`,
fragmentShader:COMMON+`varying vec3 vP,vN;void main(){vec3 V=normalize(vP-cameraPosition),N=normalize(vN);float k=clamp(dot(N,V),0.,1.);float a=pow(smoothstep(.0,.62,k),3.2);float nl=smoothstep(-.55,.9,dot(N,uSunP));vec3 c=(vec3(.06,.13,.42)+vec3(.70,.38,.12)*nl*.5)*a*nl*.55;gl_FragColor=vec4(uOut<.5?c:enc(aces(c)),1.);}`})}

// Lastre dell'anello e lastre protagoniste
export function lastraSpazio(map,cols,inst){return new T.ShaderMaterial({uniforms:Object.assign({uMap:{value:map},uCols:{value:cols},uK:{value:1},uSkyE:{value:null}},U),defines:inst?{USE_I:1}:{},vertexShader:`varying vec3 vP,vN,vL;varying vec2 vU;varying float vH;void main(){mat4 m=modelMatrix;
#ifdef USE_I
m=m*instanceMatrix;vH=fract(instanceMatrix[3].x*3.17+instanceMatrix[3].z*1.3);
#else
vH=.1;
#endif
vL=normal;vU=uv;vec4 w=m*vec4(position,1.);vP=w.xyz;vN=normalize(mat3(m)*normal);gl_Position=projectionMatrix*viewMatrix*w;}`,
fragmentShader:COMMON+`varying vec3 vP,vN,vL;varying vec2 vU;varying float vH;uniform sampler2D uMap;uniform float uCols,uK;uniform samplerCube uSkyE;
void main(){vec3 N=normalize(vN),V=normalize(vP-cameraPosition);bool face=abs(vL.z)>.5;vec3 a=vec3(.62,.58,.52);if(face){vec2 u=vU;u.x=(floor(vH*uCols)+clamp(u.x,.003,.997))/uCols;a=texture2D(uMap,vec2(u.x,1.-u.y)).rgb;}
float nl=max(dot(N,uSun),0.),bk=max(dot(-N,uSun),0.);float F=.05+.75*pow(1.-clamp(-dot(N,V),0.,1.),5.);vec3 R=reflect(V,N);
vec3 L=vec3(1.,.95,.88)*nl*.72+vec3(.10,.12,.19)*(.6+.4*N.y)+uK*vec3(.46,.44,.41)*clamp(-dot(N,V),0.,1.);
vec3 c=a*L+studio(R)*F*(face?1.:.4)+pow(max(dot(R,uSun),0.),220.)*vec3(1.,.8,.5)*1.6;if(!face)c+=vec3(1.,.62,.24)*.4*uK;
float d=distance(vP,cameraPosition);if(d<1.1)discard;gl_FragColor=fin(c,1.);}`})}
export function metallo(c){return new T.ShaderMaterial({uniforms:Object.assign({uC:{value:new T.Color(...c)},uF:{value:1}},U),transparent:true,vertexShader:`varying vec3 vP,vN;void main(){vec4 w=modelMatrix*vec4(position,1.);vP=w.xyz;vN=normalize(mat3(modelMatrix)*normal);gl_Position=projectionMatrix*viewMatrix*w;}`,
fragmentShader:COMMON+`varying vec3 vP,vN;uniform vec3 uC;uniform float uF;void main(){vec3 V=normalize(vP-cameraPosition),N=normalize(vN),R=reflect(V,N);R.x+=.35*sin(vP.y*.5+uTime*.25);R=normalize(R);vec3 E=studio(R);float sw=smoothstep(.55,1.,sin(vP.x*.32+vP.y*.5-uTime*.8));vec3 c=uC*uC*(E*.62+.13+.22*max(dot(N,uSun),0.)+sw*.16);gl_FragColor=fin(c,uF);}`})}
export function linee(){return new T.ShaderMaterial({transparent:true,depthWrite:false,blending:T.AdditiveBlending,uniforms:Object.assign({uD:{value:0},uA:{value:1}},U),vertexShader:`attribute vec2 t;varying vec2 vT;varying float vX;void main(){vT=t;vX=position.x;gl_Position=projectionMatrix*viewMatrix*modelMatrix*vec4(position,1.);}`,
fragmentShader:COMMON+`varying vec2 vT;varying float vX;uniform float uD,uA;void main(){float k=uD*1.6-vT.y*.6;float e=k-vT.x;if(e<0.)discard;float b=mix(-9.,33.,uBuild)-vX;float f=uBuild>0.?smoothstep(3.,-.5,b):1.;vec3 c=vec3(1.,.70,.32)*(.55+2.2*exp(-e*14.));gl_FragColor=vec4(c*uA*f,1.);}`})}

// Posa: massetto, adesivo pettinato, lastre
export function strato(kind,map){return new T.ShaderMaterial({uniforms:Object.assign({uMap:{value:map},uV:{value:0},uKind:{value:kind}},U),vertexShader:`varying vec3 vP,vN,vL;void main(){vL=position;vec4 w=modelMatrix*vec4(position,1.);vP=w.xyz;vN=normalize(mat3(modelMatrix)*normal);gl_Position=projectionMatrix*viewMatrix*w;}`,
fragmentShader:COMMON+`varying vec3 vP,vN,vL;uniform sampler2D uMap;uniform float uV,uKind;void main(){vec3 N=normalize(vN);vec3 a=texture2D(uMap,vL.xz*.28+vL.y).rgb;float m=dot(a,vec3(.33));
if(uKind<.5){a=mix(vec3(m),a,.25)*1.5*vec3(1.,.97,.92);if(-1.8+uV*3.8<vL.x+.18*sin(vL.z*3.)+.06*sin(vL.z*17.))discard;}
else{if(-1.8+uV*3.8<vL.x+.10*sin(vL.z*5.)+.05*sin(vL.z*23.))discard;float s=vL.z*46.+.25*sin(vL.x*2.);a=vec3(.60,.585,.55)*(.86+.28*m);if(N.y>.5){N=normalize(vec3(0.,1.,cos(s)*1.1));a*=.72+.28*smoothstep(-1.,.6,sin(s));}}
float nl=max(dot(N,uSun),0.);gl_FragColor=fin(a*(vec3(1.,.93,.84)*nl*1.05+vec3(.24,.26,.33)*(.6+.4*N.y)),1.);}`})}
