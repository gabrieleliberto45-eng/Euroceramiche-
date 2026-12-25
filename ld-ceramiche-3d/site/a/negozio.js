// Negozio online: prodotti, scheda con calcolo dei metri quadri, carrello e richiesta d'ordine via email.
// Funziona anche senza 3D. I prodotti stanno in prodotti.js.
import {PRODOTTI as P,PREZZI_DI_ESEMPIO} from './prodotti.js';
const $=s=>document.querySelector(s),root=document.documentElement,B=new URL('.',import.meta.url).href;
const CAT=[['','Tutti'],['pavimenti','Pavimenti'],['rivestimenti','Rivestimenti'],['lastre','Grandi lastre'],['esterni','Esterni'],['mobili','Mobili bagno'],['lavabi','Lavabi'],['vasche','Vasche'],['docce','Docce'],['rubinetteria','Rubinetteria'],['villa','Visti nella villa']];
const LAB=Object.fromEntries(CAT),ID=Object.fromEntries(P.map(p=>[p.id,p]));
const esc=t=>String(t).replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
const eur=v=>v.toLocaleString('it-IT',{style:'currency',currency:'EUR',useGrouping:'always'}),num=v=>v.toLocaleString('it-IT',{maximumFractionDigits:2});
const norm=t=>t.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g,'');
const img=p=>B+'n/'+p.img+'.webp';
const quanto=(p,q)=>p.salone?`${q} m²`:p.m2?`${q} ${q===1?p.unit:p.units} · ${num(q*p.m2)} m²`:`${q} ${q===1?'pezzo':'pezzi'}`;
const riga=(p,q)=>p.eur==null?null:q*(p.m2||1)*p.eur;
const conf=(p,m,x)=>Math.max(1,Math.ceil(m*(x?1.1:1)/p.m2-1e-9));
const prezzo=p=>p.eur==null?'<b>Prezzo su richiesta</b>':`<b>${eur(p.eur)}</b> ${p.m2?'al m²':'cad.'}`;
const quieto=matchMedia('(prefers-reduced-motion:reduce)').matches;

/* ---------- struttura ---------- */
const N=document.createElement('div');N.id='negozio';N.hidden=true;
N.innerHTML=`<div class="n-top"><button type="button" class="n-tasto" id="n-esci"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M15 5l-7 7 7 7"/></svg><span></span></button>
 <svg class="n-logo" viewBox="0 0 250 80" role="img" aria-label="LD Ceramiche"><use href="#logo"/></svg>
 <button type="button" class="n-tasto" data-carrello><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 8h14l-1 12H6L5 8Z"/><path d="M9 10V6.500a3 3 0 0 1 6 0V10"/></svg><span>Carrello</span><em class="n-num" hidden></em></button></div>
<div class="n-in"><div class="n-testa"><h2 id="n-tit" tabindex="-1">Il negozio</h2><p>Pavimenti, rivestimenti e arredo bagno. Scegli, calcola i metri quadri e invia l’ordine.</p>${PREZZI_DI_ESEMPIO?'<p class="n-nota">Prezzi di esempio, IVA inclusa: listino in aggiornamento.</p>':'<p class="n-nota">Prezzi IVA inclusa.</p>'}</div>
<div class="n-barra"><label class="n-cerca"><span class="n-vh">Cerca nel negozio</span><svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="11" cy="11" r="6.500"/><path d="M16 16l4.500 4.500"/></svg><input type="search" id="n-q" placeholder="Cerca" autocomplete="off" enterkeyhint="search"></label>
<label class="n-ord"><span class="n-vh">Ordina per</span><select id="n-s"><option value="">In evidenza</option><option value="su">Prezzo crescente</option><option value="giu">Prezzo decrescente</option><option value="az">Nome A–Z</option></select></label></div>
<div class="n-cat" role="group" aria-label="Categorie">${CAT.map(([k,l])=>`<button type="button" data-c="${k}" aria-pressed="${!k}">${l}</button>`).join('')}</div>
<p class="n-conta" id="n-conta" role="status"></p><div class="n-griglia" id="n-g"></div>
<div class="n-vuoto" id="n-vuoto" hidden><p>Nessun prodotto trovato.</p><button type="button" class="tasto" data-tutti>Mostra tutti i prodotti</button></div>
<div class="n-piede"><p>Non trovi quello che cerchi? In showroom c’è molto altro: <a href="tel:+393919113023">391 911 3023</a> · <a href="mailto:info@ldceramiche.it">info@ldceramiche.it</a></p><p>LD Ceramiche S.r.l.s. · Via Paolo VI, 9 · 93015 Niscemi (CL) · P.IVA 02184610851</p></div></div>
<dialog id="n-p" aria-labelledby="n-pn"></dialog>
<dialog id="n-c" aria-labelledby="n-ct"><div class="c-testa"><h2 id="n-ct">Il tuo carrello</h2><button type="button" class="n-x" data-chiudi aria-label="Chiudi il carrello">×</button></div>
<div class="c-corpo"><div id="c-lista"></div><div id="c-vuoto"><p>Il carrello è vuoto.</p><button type="button" class="tasto" data-chiudi>Guarda i prodotti</button></div>
<form id="c-form" novalidate hidden><fieldset><legend>Consegna</legend><label class="c-sc"><input type="radio" name="sp" value="ritiro" checked><span><b>Ritiro in showroom</b>Via Paolo VI, 9, Niscemi. Gratuito.</span></label><label class="c-sc"><input type="radio" name="sp" value="consegna"><span><b>A domicilio o in cantiere</b>Il costo dipende da indirizzo e quantità.</span></label></fieldset>
${[['nome','Nome e cognome','text','name'],['email','Email','email','email'],['tel','Telefono','tel','tel'],['ind','Indirizzo di consegna','text','street-address']].map(([k,l,t,a])=>`<div class="campo" id="f-${k}"><label for="c-${k}">${l}</label><input id="c-${k}" type="${t}" autocomplete="${a}" aria-describedby="e-${k}"><p class="err" id="e-${k}" hidden></p></div>`).join('')}
<div class="campo"><label for="c-note">Note (facoltative)</label><textarea id="c-note" rows="3"></textarea></div></form>
<div id="c-fatto" hidden><p>Manca un passo: invialo con la tua email. Ti rispondiamo con disponibilità, consegna e totale.</p><pre id="c-testo" tabindex="0"></pre><div class="c-az"><a class="tasto oro" id="c-mail" href="#">Invia via email</a><button type="button" class="tasto" id="c-copia">Copia il testo</button></div><button type="button" class="c-link" id="c-svuota">L’ho inviato, svuota il carrello</button></div></div>
<div class="c-piede" id="c-piede"><p class="c-tot"><span>Totale prodotti</span><b id="c-tot"></b></p><p class="c-n" id="c-n"></p><button type="button" class="tasto oro" id="c-avanti"></button></div></dialog><p class="n-vh" id="n-dice" role="status"></p>`;
document.body.append(N);const dp=$('#n-p'),dc=$('#n-c'),dice=t=>$('#n-dice').textContent=t;

/* ---------- elenco ---------- */
let cat='',q='',ord='';
function elenco(){
 let r=P.filter(p=>(!cat||p.cats.includes(cat))&&(!q||norm([p.name,p.fmt,p.desc,...p.cats.map(c=>LAB[c])].join(' ')).includes(norm(q))));
 const v=p=>p.eur==null?Infinity:p.eur;
 if(ord==='su')r.sort((a,b)=>v(a)-v(b)||0);else if(ord==='giu')r.sort((a,b)=>(b.eur??-1)-(a.eur??-1));else if(ord==='az')r.sort((a,b)=>a.name.localeCompare(b.name,'it'));
 $('#n-g').innerHTML=r.map((p,i)=>`<button type="button" class="n-card" data-id="${p.id}" style="--i:${Math.min(i,11)}"><span class="n-foto"><img loading="lazy" decoding="async" width="600" height="600" src="${img(p)}" alt=""></span><span class="n-nome">${esc(p.name)}</span><span class="n-fmt">${esc(p.fmt)}</span><span class="n-pr">${prezzo(p)}</span></button>`).join('');
 $('#n-conta').textContent=r.length+(r.length===1?' prodotto':' prodotti');$('#n-vuoto').hidden=!!r.length;
 N.querySelectorAll('[data-c]').forEach(b=>b.setAttribute('aria-pressed',b.dataset.c===cat))}
function categoria(c){cat=c;q='';$('#n-q').value='';elenco();const b=N.querySelector(`[data-c="${c}"]`),w=b.parentNode;w.scrollLeft=b.offsetLeft-w.clientWidth/2+b.offsetWidth/2}
$('#n-q').oninput=e=>{q=e.target.value.trim();if(q&&cat){cat=''}elenco()};$('#n-s').onchange=e=>{ord=e.target.value;elenco()};

/* ---------- apertura e chiusura ---------- */
let prima=null,fermi=[],nostro=false;
const url=h=>{try{history.pushState({neg:1},'',h);nostro=true}catch(e){}};
function mostra(){if(!N.hidden)return;prima=document.activeElement;fermi=[...document.body.children].filter(e=>e!==N&&!e.inert&&e.tagName!=='SCRIPT');fermi.forEach(e=>e.inert=true);
 $('#n-esci span').textContent=root.classList.contains('tre')?'Torna alla visita':'Torna al sito';N.hidden=false;N.scrollTop=0;root.classList.add('neg');dispatchEvent(new Event('ld:negozio'));$('#n-tit').focus({preventScroll:true})}
function nascondi(){if(N.hidden)return;[dp,dc].forEach(d=>d.open&&d.close());N.hidden=true;root.classList.remove('neg');fermi.forEach(e=>e.inert=false);prima&&prima.isConnected&&prima.focus({preventScroll:true})}
function apri(v){const nuovo=N.hidden,p=ID[v];if(nuovo){categoria(p||!(v in LAB)?'':v);mostra();url('#negozio')}else if(!p)categoria(v in LAB?v:'');if(p)prodotto(p)}
function chiudi(){nascondi();if(nostro){nostro=false;try{history.back()}catch(e){}}else if(/^#negozio/.test(location.hash))try{history.replaceState(null,'',location.pathname+location.search)}catch(e){}}
addEventListener('popstate',()=>{if(location.hash==='#negozio')N.hidden&&(categoria(cat),mostra());else{nostro=false;nascondi()}});
try{history.scrollRestoration='manual'}catch(e){}

/* ---------- scheda prodotto ---------- */
function prodotto(p){const sup=!!p.m2;
 dp.innerHTML=`<div class="p-foto"><img src="${img(p)}" alt="${esc(p.name)}, ambientazione"></div><div class="p-testo"><button type="button" class="n-x" data-chiudi aria-label="Chiudi la scheda">×</button><p class="n-fmt">${esc(p.fmt)}</p><h2 id="n-pn">${esc(p.name)}</h2><p class="p-prezzo">${prezzo(p)}${p.eur!=null&&PREZZI_DI_ESEMPIO?'<small>Prezzo di esempio, IVA inclusa</small>':''}</p><p class="p-desc">${esc(p.desc)}</p>
 <dl>${p.specs.map(([k,v])=>`<div><dt>${esc(k)}</dt><dd>${esc(v)}</dd></div>`).join('')}</dl>
 ${p.salone?`<button type="button" class="tasto nel-salone" data-salone="${p.salone}">Vedilo nel salone 3D</button>`:''}
 <div class="p-calc">${sup?`<div class="campo"><label for="p-q">Metri quadri da coprire</label><input id="p-q" type="number" inputmode="decimal" min="0.5" step="0.5" value="20"></div><label class="p-ex"><input type="checkbox" id="p-ex" checked>Aggiungi il 10% per tagli e scarti</label>`:`<div class="campo"><label for="p-q">Quantità</label><input id="p-q" type="number" inputmode="numeric" min="1" step="1" value="1"></div>`}<p id="p-r" role="status"></p></div>
 <button type="button" class="tasto oro" id="p-ok">Aggiungi al carrello</button></div>`;
 const n=()=>parseFloat(String($('#p-q').value).replace(',','.'))||0,q=()=>{const m=n();if(!(m>0))return 0;return sup?conf(p,m,$('#p-ex').checked):Math.max(1,Math.round(m))};
 const calc=()=>{const k=q();$('#p-r').innerHTML=!k?(sup?'Scrivi quanti metri quadri ti servono.':'Scrivi la quantità.'):p.eur==null?`Servono <b>${quanto(p,k)}</b>. Ti diamo prezzo e formati disponibili.`:sup?`Servono <b>${quanto(p,k)}</b>, in tutto <b>${eur(riga(p,k))}</b>`:`In tutto <b>${eur(riga(p,k))}</b>`};
 dp.oninput=calc;calc();$('#p-ok').onclick=()=>{const k=q();if(!k)return $('#p-q').focus();carrello[p.id]=(carrello[p.id]||0)+k;salva();dp.close();dice(p.name+' aggiunto al carrello');apriCarrello()};
 if(!dp.open)dp.showModal();dp.scrollTop=0}

/* ---------- carrello ---------- */
let carrello={},passo='lista';try{carrello=JSON.parse(localStorage.getItem('ld-cart')||'{}')||{}}catch(e){}
for(const k in carrello)if(!ID[k]||!(carrello[k]>0))delete carrello[k];
function salva(){try{localStorage.setItem('ld-cart',JSON.stringify(carrello))}catch(e){}disegna()}
const voci=()=>Object.entries(carrello).map(([k,n])=>[ID[k],n]),totale=()=>voci().reduce((a,[p,n])=>a+(riga(p,n)||0),0),daDire=()=>voci().filter(([p])=>p.eur==null).length,sped=()=>N.querySelector('[name=sp]:checked').value;
const testoTot=()=>daDire()===voci().length&&voci().length?'Su richiesta':eur(totale());
function disegna(){const v=voci(),n=v.length;if(!n)passo='lista';
 document.querySelectorAll('.n-num').forEach(e=>{e.textContent=n;e.hidden=!n});document.querySelectorAll('[data-carrello]').forEach(b=>b.setAttribute('aria-label',n?`Carrello, ${n} ${n===1?'prodotto':'prodotti'}`:'Carrello, vuoto'));
 $('#c-lista').innerHTML=v.map(([p,k])=>`<div class="c-voce" data-id="${p.id}"><img src="${img(p)}" alt="" width="84" height="84"><div><b>${esc(p.name)}</b><span>${quanto(p,k)}</span><div class="c-q"><button type="button" data-d="-1" aria-label="Meno ${esc(p.name)}">−</button><i>${k}</i><button type="button" data-d="1" aria-label="Più ${esc(p.name)}">+</button><button type="button" class="c-link" data-d="0" aria-label="Togli ${esc(p.name)}">Togli</button></div></div><strong>${p.eur==null?'Su richiesta':eur(riga(p,k))}</strong></div>`).join('');
 $('#c-lista').hidden=passo!=='lista';$('#c-vuoto').hidden=!!n;$('#c-form').hidden=passo!=='dati';$('#c-fatto').hidden=passo!=='fatto';$('#c-piede').hidden=!n||passo==='fatto';$('#f-ind').hidden=sped()!=='consegna';
 $('#n-ct').textContent={lista:'Il tuo carrello',dati:'I tuoi dati',fatto:'Ordine pronto'}[passo];$('#c-tot').textContent=testoTot();
 $('#c-n').textContent=[PREZZI_DI_ESEMPIO&&totale()?'Prezzi di esempio, IVA inclusa.':'',daDire()&&totale()?'Più i prodotti con prezzo su richiesta.':'','Ora non paghi nulla.'].filter(Boolean).join(' ');$('#c-avanti').textContent=passo==='dati'?'Prepara l’ordine':'Procedi all’ordine'}
function apriCarrello(){if(N.hidden)apri('');if(passo==='fatto')passo='lista';disegna();if(!dc.open)dc.showModal()}
$('#c-lista').onclick=e=>{const b=e.target.closest('[data-d]');if(!b)return;const k=b.closest('.c-voce').dataset.id,d=+b.dataset.d;if(d)carrello[k]+=d;if(!d||carrello[k]<1)delete carrello[k];salva();
 (dc.querySelector(`[data-id="${k}"] [data-d="${d}"]`)||dc.querySelector('.n-x')).focus()};
N.querySelectorAll('[name=sp]').forEach(r=>r.onchange=disegna);
const errore=(k,m)=>{const e=$('#e-'+k);e.textContent=m;e.hidden=!m;$('#c-'+k).setAttribute('aria-invalid',!!m);return !m},val=k=>$('#c-'+k).value.trim();
$('#c-form').oninput=e=>{const k=e.target.id.slice(2);if(e.target.getAttribute('aria-invalid')==='true')errore(k,'')};
$('#c-form').onsubmit=e=>{e.preventDefault();avanti()};$('#c-avanti').onclick=avanti;
function avanti(){if(passo==='lista'){passo='dati';disegna();dc.querySelector('.c-corpo').scrollTop=0;$('#n-ct').tabIndex=-1;return $('#n-ct').focus()}
 const ok=[errore('nome',val('nome')?'':'Scrivi nome e cognome.'),errore('email',/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(val('email'))?'':'Scrivi un’email valida, ad esempio nome@esempio.it.'),errore('tel',val('tel').replace(/\D/g,'').length>=6?'':'Scrivi un numero di telefono.'),errore('ind',sped()!=='consegna'||val('ind')?'':'Scrivi l’indirizzo di consegna.')];
 if(ok.includes(false))return $('#c-form [aria-invalid=true]').focus();
 const t=`Ordine dal sito LD Ceramiche\n\n${voci().map(([p,k])=>`- ${p.name} (${p.fmt}): ${quanto(p,k)}, ${p.eur==null?'prezzo su richiesta':eur(riga(p,k))}`).join('\n')}\n\nTotale prodotti: ${testoTot()}${totale()&&daDire()?' + prodotti su richiesta':''}${totale()&&PREZZI_DI_ESEMPIO?' (prezzi di esempio)':''}\nConsegna: ${sped()==='ritiro'?'ritiro in showroom':'a domicilio o in cantiere, '+val('ind')}\n\nNome: ${val('nome')}\nEmail: ${val('email')}\nTelefono: ${val('tel')}${val('note')?'\nNote: '+val('note'):''}`;
 $('#c-testo').textContent=t;$('#c-mail').href='mailto:info@ldceramiche.it?subject='+encodeURIComponent('Ordine dal sito')+'&body='+encodeURIComponent(t);$('#c-copia').textContent='Copia il testo';passo='fatto';disegna();dc.querySelector('.c-corpo').scrollTop=0;$('#c-mail').focus({preventScroll:true})}
$('#c-copia').onclick=async()=>{let ok=false;try{await navigator.clipboard.writeText($('#c-testo').textContent);ok=true}catch(e){getSelection().selectAllChildren($('#c-testo'))}$('#c-copia').textContent=ok?'Copiato':'Selezionato: ora copia'};
$('#c-svuota').onclick=()=>{carrello={};passo='lista';salva();dc.close()};
dc.addEventListener('close',()=>{if(passo==='fatto'){passo='lista';disegna()}});

/* ---------- comandi ---------- */
addEventListener('click',e=>{const t=e.target;if(!t.closest)return;let b;
 if(t===dp||t===dc)return t.close();
 if(b=t.closest('[data-chiudi]'))return b.closest('dialog').close();
 if(b=t.closest('[data-salone]')){const k=b.dataset.salone;chiudi();return setTimeout(()=>dispatchEvent(new CustomEvent('ld:pavimento',{detail:k})),80)}
 if(b=t.closest('[data-neg]')){e.preventDefault();return apri(b.dataset.neg)}
 if(t.closest('[data-carrello]'))return apriCarrello();
 if(t.closest('#n-esci'))return chiudi();
 if(t.closest('[data-tutti]'))return categoria('');
 if(b=t.closest('#negozio [data-c]'))return categoria(b.dataset.c);
 if(b=t.closest('.n-card'))return prodotto(ID[b.dataset.id])});
addEventListener('keydown',e=>{if(e.key==='Escape'&&!N.hidden&&!dp.open&&!dc.open&&!e.defaultPrevented)chiudi()});
elenco();disegna();
if(location.hash==='#negozio')mostra();
window.__neg={apri,chiudi};
