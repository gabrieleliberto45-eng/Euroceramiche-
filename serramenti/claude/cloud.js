/* SerraLab su Claude: archivio della pagina, file, stampa e finestre di conferma.
   Caricato prima di index.html solo nella versione pubblicata su Claude (vedi crea.py).

   ARCHIVIO. Il browser del dispositivo tiene una copia di lavoro; quella che fa fede è nel database privato della pagina.
     schede/<id>        testata: { agg, parti:[chiavi], img:{impronta:id} }
     corpi/<id>__<k>    il contenuto in JSON, a pezzi (un documento non può superare 256 KB)
     schede/_azienda, _listino, _catalogo come un cantiere; schede/_eliminati = { m:{ id:quando } }
   Le immagini stanno a parte (assets) e nel JSON resta solo il riferimento.
   Vince la versione più recente; se due dispositivi hanno cambiato lo stesso cantiere, l'altra versione resta come copia. */
window.SLX = (() => {
  // alcuni browser negano la memoria locale dentro la pagina: si continua in memoria
  try{ localStorage.setItem("slx.prova", "1"); localStorage.removeItem("slx.prova"); }
  catch{ const M = new Map(); Object.defineProperty(window, "localStorage", { configurable:true, value:{ getItem:k => M.has(k) ? M.get(k) : null, setItem:(k, v) => { M.set(k, String(v)); }, removeItem:k => { M.delete(k); }, clear:() => M.clear(), key:i => [...M.keys()][i] ?? null, get length(){ return M.size; } } }); }

  const attesa = ms => new Promise(r => setTimeout(r, ms));
  const usa = async n => { try{ return await window.claude?.use(n) ?? null; }catch{ return null; } };
  const el = (html) => { const d = document.createElement("div"); d.innerHTML = html; return d.firstElementChild; };
  const scappa = s => String(s ?? "").replace(/[&<>"']/g, c => ({ "&":"&amp;", "<":"&lt;", ">":"&gt;", '"':"&quot;", "'":"&#39;" }[c]));

  /* ---------- finestre ---------- */
  let coda = Promise.resolve();
  function finestra({ testo, campo, si="OK", no, corpo="" }){
    return coda = coda.then(() => new Promise(res => {
      const prima = document.activeElement, [tit, ...resto] = String(testo).split("\n\n");
      const w = el(`<div class="slx-w"><div class="slx-d" role="dialog" aria-modal="true" aria-labelledby="slx-t"><p id="slx-t"><b>${scappa(tit)}</b></p>${resto.map(r => `<p>${scappa(r).replace(/\n/g, "<br>")}</p>`).join("")}${corpo}${campo!==undefined ? `<input id="slx-c" aria-labelledby="slx-t">` : ""}<div class="slx-b">${no ? `<button class="btn" data-r="no">${no}</button>` : ""}<button class="btn btn--accent" data-r="si">${si}</button></div></div></div>`);
      const c = w.querySelector("#slx-c"), fine = ok => { w.remove(); prima?.focus?.(); res(campo!==undefined ? (ok ? c.value : null) : ok); };
      if(c) c.value = campo;
      w.addEventListener("click", e => { e.stopPropagation(); const r = e.target.closest("[data-r]")?.dataset.r; if(r) fine(r==="si"); });
      w.addEventListener("keydown", e => { e.stopPropagation(); if(e.key==="Escape") fine(false); if(e.key==="Enter" && e.target===c){ e.preventDefault(); fine(true); }
        if(e.key==="Tab"){ const f = [...w.querySelectorAll("button,input,a[href],textarea")], i = f.indexOf(document.activeElement), n = f[(i + (e.shiftKey ? -1 : 1) + f.length) % f.length]; e.preventDefault(); n.focus(); } });
      document.body.append(w); (c || w.querySelector("[data-r=si]")).focus(); c?.select();
    }));
  }
  const conferma = t => finestra({ testo:t, si:/^Elimin/.test(t) ? "Elimina" : /^Svuot/.test(t) ? "Svuota" : /^Rimuov/.test(t) ? "Rimuovi" : "Sì", no:"Annulla" });
  const avviso = t => finestra({ testo:t });
  const domanda = (t, v) => finestra({ testo:t, campo:v ?? "", no:"Annulla" });

  /* ---------- file ---------- */
  const PERMESSI = /\.(png|jpe?g|webp|txt|json|csv|svg|pdf|xlsx|zip|ics|html|docx)$/i;
  function daDataURL(u){ const [t, b] = u.split(","), s = atob(b), a = new Uint8Array(s.length); for(let i = 0; i < s.length; i++) a[i] = s.charCodeAt(i); return new Blob([a], { type:t.match(/^data:([^;,]+)/)?.[1] || "application/octet-stream" }); }
  // archivio .zip con un solo file non compresso: serve per i formati che la pagina non può salvare direttamente (DXF)
  async function zip(nome, dati){
    const e = new TextEncoder(), n = e.encode(nome), d = dati instanceof Blob ? new Uint8Array(await dati.arrayBuffer()) : e.encode(dati); let c = ~0; for(const b of d){ c ^= b; for(let k = 0; k < 8; k++) c = c & 1 ? (c >>> 1) ^ 0xEDB88320 : c >>> 1; } c = ~c >>> 0;
    const blocco = (l, f) => { const v = new DataView(new ArrayBuffer(l)); f(v); return new Uint8Array(v.buffer); }, comuni = (v, o) => { v.setUint16(o, 20, true); v.setUint16(o+2, 0x800, true); v.setUint32(o+10, c, true); v.setUint32(o+14, d.length, true); v.setUint32(o+18, d.length, true); v.setUint16(o+22, n.length, true); v.setUint16(o+8, 33, true); };
    const a = blocco(30, v => { v.setUint32(0, 0x04034b50, true); comuni(v, 4); }), z = blocco(46, v => { v.setUint32(0, 0x02014b50, true); v.setUint16(4, 20, true); comuni(v, 6); });
    const f = blocco(22, v => { v.setUint32(0, 0x06054b50, true); v.setUint16(8, 1, true); v.setUint16(10, 1, true); v.setUint32(12, 46+n.length, true); v.setUint32(16, 30+n.length+d.length, true); });
    return new Blob([a, n, d, z, n, f], { type:"application/zip" });
  }
  let dl = null;
  async function salva(nome, dati){
    let d = typeof dati==="string" && dati.startsWith("data:") ? daDataURL(dati) : dati;
    if(!PERMESSI.test(nome)){ d = await zip(nome, d); nome += ".zip"; }
    dl ||= await usa("downloads");
    if(!dl) return avviso("Qui non si possono salvare file.\n\nAprite la pagina da claude.ai, con il vostro account.");
    try{ await dl.save({ filename:nome, data:d }); return true; }
    catch(e){ if(e?.code==="declined") return false; if(e?.code==="rate_limited") return avviso("C'è già un salvataggio da confermare. Riprovate tra un momento."); return avviso("Il file non è stato salvato.\n\nProvate dal browser del computer: in questa app il salvataggio può non essere disponibile."); }
  }

  /* ---------- stampa: la pagina non può aprire la stampante, quindi si salva un documento già impaginato ---------- */
  function stampa(v){
    const testa = [...document.querySelectorAll("style")].map(s => s.textContent).join("\n").replace(/@media print\s*\{/g, "@media all{"), c = v.cloneNode(true);
    const vivi = v.querySelectorAll("canvas"), campi = v.querySelectorAll("input,select,textarea");
    c.querySelectorAll("canvas").forEach((x, i) => { const g = document.createElement("img"); try{ g.src = vivi[i].toDataURL("image/jpeg", .92); }catch{} g.style.cssText = x.style.cssText; g.style.maxWidth = "100%"; x.replaceWith(g); });
    c.querySelectorAll("input,select,textarea").forEach((x, i) => { const o = campi[i]; if(x.matches("[type=checkbox],[type=radio]")) x.toggleAttribute("checked", o.checked); else if(x.matches("select")) [...x.options].forEach((p, k) => p.toggleAttribute("selected", k===o.selectedIndex)); else if(x.matches("textarea")) x.textContent = o.value; else x.setAttribute("value", o.value); });
    c.querySelectorAll("details").forEach(x => { if(!x.classList.contains("no-print")) x.open = true; }); c.querySelectorAll("script,.no-print").forEach(x => x.remove());
    const cosa = { "view-misure":"Misure", "view-preventivo":"Preventivo", "view-pianta":"Planimetria", "view-officina":"Officina", "view-taglio":"Distinta di taglio", "view-materiali":"Vetri e accessori", "view-ordini":"Costi e ordini", "view-documenti":"Documenti", "view-commessa":"Dati cantiere" }[v.id] || "Stampa", nome = `${cosa} ${P.commessa.numero || ""}`.trim().replace(/[^\wàèéìòù .-]+/gi, "-");
    const doc = `<!DOCTYPE html><html lang="it"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>${scappa(nome)}</title><style>${testa}\nhtml{background:#fff}body{max-width:190mm;margin:0 auto!important;padding:6mm}@media print{body{max-width:none;padding:0}}</style></head><body class="${scappa(document.body.className)}"><main>${c.outerHTML}</main><script>addEventListener("load",function(){setTimeout(function(){print()},300)})<\/script></body></html>`;
    salva(nome + ".html", doc).then(ok => ok===true && toast("Aprite il file salvato: si apre la stampa, da lì potete salvare il PDF"));
  }

  function invia(op, c, oggetto, testo){
    let n = (c.telefono || "").replace(/\D/g, ""); if(n.length >= 9 && n.length <= 10) n = "39"+n;
    const link = op==="mail" ? `mailto:${encodeURIComponent(c.email || "")}?subject=${encodeURIComponent(oggetto)}&body=${encodeURIComponent(testo)}` : `https://wa.me/${n.length >= 11 ? n : ""}?text=${encodeURIComponent(testo)}`;
    setTimeout(() => { const b = document.querySelector(".slx-w [data-copia]"); if(b) b.onclick = async () => { try{ await navigator.clipboard.writeText(testo); b.textContent = "Copiato"; }catch{ document.querySelector("#slx-m").select(); } }; }, 50);
    return finestra({ testo:op==="mail" ? `Email per ${c.email || "il cliente"}` : `WhatsApp per ${c.telefono || "il cliente"}`, si:"Chiudi",
      corpo:`<textarea id="slx-m" rows="8" readonly>${scappa(testo)}</textarea><p class="muted">Prima salvate il preventivo con «Stampa / salva PDF» e allegatelo.</p><div class="slx-b" style="justify-content:flex-start"><a class="btn btn--accent" target="_blank" rel="noopener" href="${scappa(link)}">${op==="mail" ? "Apri la posta" : "Apri WhatsApp"}</a><button class="btn" data-copia>Copia il testo</button></div>` });
  }

  let l3;
  const libreria3D = () => l3 ||= new Promise((res, rej) => { const s = document.createElement("script"); s.src = "tre.js"; s.onload = res; s.onerror = () => { l3 = null; rej(new Error("libreria 3D non caricata")); }; document.head.append(s); });

  /* ---------- archivio ---------- */
  const LS_BASE = "slx.base", LS_CAT = "slx.catalogoAgg";
  let db = null, assets = null, teste = new Map(), pronto = false, unisco = false, timer = null, busy = false, ancora = false, prove = 0, ultimo = 0, stato = "attesa", errore = "";
  const base = () => { try{ return JSON.parse(localStorage.getItem(LS_BASE)) || {}; }catch{ return {}; } };
  const segnaBase = (id, a) => { const b = base(); if(a===undefined) delete b[id]; else b[id] = a; localStorage.setItem(LS_BASE, JSON.stringify(b)); };
  const num = k => +localStorage.getItem(k) || 0;
  const FERMI = { quota_exceeded:"L'archivio su Claude è pieno: eliminate i cantieri vecchi dopo averli esportati.", revoked:"Collegamento con l'archivio interrotto: ricaricate la pagina.", not_granted:"Questa pagina non può usare l'archivio: apritela da claude.ai con il vostro account." };

  function impronta(s){ let a = 0xdeadbeef, b = 0x41c6ce57; for(let i = 0; i < s.length; i++){ const c = s.charCodeAt(i); a = Math.imul(a ^ c, 2654435761); b = Math.imul(b ^ c, 1597334677); } a = Math.imul(a ^ (a >>> 16), 2246822507) ^ Math.imul(b ^ (b >>> 13), 3266489909); b = Math.imul(b ^ (b >>> 16), 2246822507) ^ Math.imul(a ^ (a >>> 13), 3266489909); return (b >>> 0).toString(36)+(a >>> 0).toString(36)+s.length.toString(36); }
  const IMM = /^data:image\/(png|jpeg|webp|gif);base64,/, RIF = /^asset:([\w-]+):(\w+)$/;
  const note = new Map();   // impronta -> id, da tutte le testate
  async function volta(f){ try{ return await f(); }catch(e){ if(!["unavailable","store_unavailable","rate_limited","resource_exhausted"].includes(e?.code)) throw e; await attesa(1200 + Math.random()*1200); return f(); } }

  async function manda(id, agg, dati, extra={}){
    const trovate = new Map(), img = {};
    if(assets) JSON.stringify(dati, (k, v) => { if(typeof v==="string" && v.length > 3000 && IMM.test(v)) trovate.set(v, impronta(v)); return v; });
    for(const [u, h] of trovate){ if(!note.has(h)){ const r = await volta(() => assets.upload(daDataURL(u))); note.set(h, r.id); } img[h] = note.get(h); }
    const testo = JSON.stringify(dati, (k, v) => typeof v==="string" && trovate.has(v) ? `asset:${note.get(trovate.get(v))}:${trovate.get(v)}` : v);
    const parti = []; for(let i = 0; i*60000 < testo.length; i++){ const k = `${agg}-${i}`; await volta(() => db.doc(`corpi/${id}__${k}`).set({ t:testo.slice(i*60000, (i+1)*60000) })); parti.push(k); }
    const vecchia = teste.get(id), nuova = { agg, parti, img, ...extra };
    await volta(() => db.doc("schede/"+id).set(nuova)); teste.set(id, nuova); segnaBase(id, agg);
    for(const k of vecchia?.parti || []) if(!parti.includes(k)) await db.doc(`corpi/${id}__${k}`).delete().catch(() => {});
  }
  async function immagine(id){ const r = await fetch("/_blob/"+id); if(!r.ok) throw new Error("immagine non disponibile"); const b = await r.blob(); return new Promise((res, rej) => { const f = new FileReader(); f.onload = () => res(f.result); f.onerror = rej; f.readAsDataURL(b); }); }
  async function prendi(id){
    const t = teste.get(id); let testo = "";
    for(const k of t.parti || []){ const s = await volta(() => db.doc(`corpi/${id}__${k}`).get()); if(!s.exists) throw Object.assign(new Error("in arrivo"), { code:"parziale" }); testo += s.data().t; }
    const imm = {}; for(const [h, a] of Object.entries(t.img || {})){ try{ imm[h] = await immagine(a); }catch{ await attesa(800); imm[h] = await immagine(a); } }
    return JSON.parse(testo, (k, v) => { const m = typeof v==="string" && v.length < 120 && v.match(RIF); return m ? imm[m[2]] ?? v : v; });
  }
  async function togli(id){
    const t = teste.get(id); if(!t) return; await volta(() => db.doc("schede/"+id).delete()); teste.delete(id); segnaBase(id);
    for(const k of t.parti || []) await db.doc(`corpi/${id}__${k}`).delete().catch(() => {});
    const usate = new Set([...teste.values()].flatMap(x => Object.values(x.img || {})));
    for(const [h, a] of Object.entries(t.img || {})) if(assets && !usate.has(a)){ note.delete(h); await assets.delete(a).catch(() => {}); }
  }
  async function copiaDi(p){   // la versione che perderebbe resta come cantiere a parte
    const c = JSON.parse(JSON.stringify(p)); c.id = "c"+Date.now().toString(36)+Math.random().toString(36).slice(2, 6); c.agg = Date.now(); delete c.libero;
    c.commessa = { ...c.commessa, numero:(c.commessa?.numero || "Cantiere")+" (copia)" }; await DB.put(c); return c;
  }

  // un giro completo: prima si prende quello che è cambiato altrove, poi si manda quello che è cambiato qui
  async function giro(){
    if(!db || !pronto) return; if(busy){ ancora = true; return; } busy = true; ancora = false; clearTimeout(timer); timer = null;
    let cambi = 0, copie = 0, riprova = false; const apertoPrima = aperto && P.id, aggPrima = P.agg;
    try{
      if(aperto && (await DB.get(P.id))?.agg !== P.agg) await salvaOra();
      const re = teste.get("_eliminati")?.m || {}, b = () => base();
      unisco = true;
      const tolti = await unisciDati({ eliminati:re }); cambi += tolti.tolti;
      const el2 = eliminati();
      for(const id of [...teste.keys()]) if(id[0]!=="_" && el2[id] >= teste.get(id).agg) await togli(id);
      // prendere
      for(const [id, t] of [...teste]){
        if(id[0]==="_") continue; const loc = await DB.get(id), bs = b()[id];
        if(loc && (loc.agg || 0) >= t.agg){ if(loc.agg===t.agg) segnaBase(id, t.agg); continue; }
        try{ const p = await prendi(id); if(loc && loc.agg !== bs){ await copiaDi(loc); copie++; } const r = await unisciDati({ cantieri:[p] }); cambi += r.nuovi + r.agg; segnaBase(id, t.agg); }
        catch(e){ if(e?.code && e.code!=="parziale") throw e; riprova = true; }
      }
      for(const [id, k, campo] of [["_azienda","serralab.aziendaAgg","azienda"],["_listino","serralab.listinoAgg","listino"]]){ const t = teste.get(id); if(t && t.agg > num(k)){ await unisciDati({ [campo]:await prendi(id), [campo+"Agg"]:t.agg }); segnaBase(id, t.agg); cambi++; } }
      const tc = teste.get("_catalogo");
      if(tc && tc.agg !== b()._catalogo){ const c = await prendi("_catalogo"); await unisciDati({ articoli:c.articoli, documenti:c.documenti }); segnaBase("_catalogo", tc.agg);
        const qui = (await DB.st("articoli").all()).length + (await DB.st("documenti").all()).length; localStorage.setItem(LS_CAT, qui > c.articoli.length + c.documenti.length ? Date.now() : tc.agg); cambi++; }
      unisco = false;
      // mandare
      const tutti = await DB.all();
      for(const p of tutti){ const t = teste.get(p.id), a = p.agg || p.creato || 1; if(t && t.agg >= a) continue;
        if(t && t.agg !== b()[p.id]){ await copiaDi(await prendi(p.id)); copie++; }
        stato = "invio"; mostraStato(); await manda(p.id, a, p); }
      if(num("serralab.aziendaAgg") > (teste.get("_azienda")?.agg || 0)) await manda("_azienda", num("serralab.aziendaAgg"), AZ());
      if(num("serralab.listinoAgg") > (teste.get("_listino")?.agg || 0)) await manda("_listino", num("serralab.listinoAgg"), LBASE);
      if(num(LS_CAT) > (teste.get("_catalogo")?.agg || 0)) await mandaCatalogo();
      const ora = eliminati(); if(Object.keys(ora).some(k => !(re[k] >= ora[k]))){ const m = { ...re, ...ora }; await volta(() => db.doc("schede/_eliminati").set({ agg:Date.now(), m })); teste.set("_eliminati", { agg:Date.now(), m }); }
      stato = "ok"; errore = ""; ultimo = Date.now(); prove = 0;
      if(copie){ ancora = true; toast(copie===1 ? "Un cantiere è stato cambiato su due dispositivi: l'altra versione è salvata come «(copia)»" : `${copie} cantieri cambiati su due dispositivi: le altre versioni sono salvate come «(copia)»`); }
    }catch(e){ unisco = false; console.warn("archivio", e); stato = "errore"; errore = FERMI[e?.code] || "Non riesco a salvare su Claude. Riprovo da solo: per ora i dati sono su questo dispositivo."; if(!FERMI[e?.code] || e.code==="quota_exceeded") riprova = true; }
    busy = false; velo(false);
    if(cambi || copie) ridisegna(apertoPrima, aggPrima); mostraStato();
    if(ancora) giro(); else if(riprova) timer = setTimeout(giro, Math.min(60000, 3000 * 2**prove++));
  }
  // i file dei cataloghi (PDF, CSV) si caricano una volta e si scaricano solo quando si aprono
  const TIPI = { pdf:"application/pdf", csv:"text/csv", txt:"text/plain", png:"image/png", jpg:"image/jpeg", jpeg:"image/jpeg", webp:"image/webp" };
  async function mandaCatalogo(){
    const documenti = await DB.st("documenti").all(), articoli = await DB.st("articoli").all(); unisco = true;
    for(const d of documenti) if(d.blob instanceof Blob && !d.file && assets){ const tipo = TIPI[d.nome.split(".").pop().toLowerCase()]; if(!tipo || d.blob.size > 32*1048576) continue; try{ d.file = (await assets.upload(d.blob, { type:tipo })).id; await DB.st("documenti").put(d); }catch(e){ console.warn("catalogo", e); } }
    unisco = false; await manda("_catalogo", num(LS_CAT), { articoli, documenti:documenti.map(({ blob, ...x }) => x) });
  }
  async function apriDoc(d){
    if(!d) return; let b = d.blob instanceof Blob ? d.blob : null;
    if(!b && d.file) try{ b = await (await fetch("/_blob/"+d.file)).blob(); }catch{}
    if(!b) return avviso("Questo file è solo sul dispositivo da cui l'avete caricato.\n\nGli articoli e i prezzi ci sono anche qui.");
    return salva(d.nome, b);
  }

  function ridisegna(id, agg){
    if(id && aperto && P.id===id && P.agg!==agg){ if(!P.items.some(i => i.id===sel)) sel = P.items[0]?.id; PV.selez = null; PV.draw = null; usaListino(); show(vista); toast("Cantiere aggiornato da un altro dispositivo"); return; }
    if(id && !aperto){ show("cantieri"); toast("Questo cantiere è stato eliminato da un altro dispositivo"); return; }
    if(document.activeElement?.matches("input,select,textarea")) return; if(GLOBALI.includes(vista)) show(vista); else aggiornaTesta();
  }
  function mostraStato(){
    const t = { attesa:["Collegamento…","busy"], invio:["Salvataggio su Claude…","busy"], ok:[timer || busy ? "Salvataggio su Claude…" : "Salvato su Claude", timer || busy ? "busy" : ""], errore:["Salvato solo qui","err"], senza:["Salvato solo qui","err"] }[stato];
    statoSalv(...t); const e = document.querySelector("#savestate"); if(e) e.title = errore; const s = document.querySelector("#slx-stato"); if(s) s.innerHTML = riga();
  }
  const riga = () => stato==="ok" ? `<div class="alert ok">Tutto salvato su Claude${ultimo ? ", ultimo controllo alle "+new Date(ultimo).toLocaleTimeString("it-IT", { hour:"2-digit", minute:"2-digit" }) : ""}. ${[...teste.keys()].filter(k => k[0]!=="_" && k!=="libero").length} cantieri nell'archivio.</div>` : stato==="invio" || stato==="attesa" ? `<div class="alert warn">Collegamento con l'archivio in corso…</div>` : `<div class="alert err">${scappa(errore)}</div>`;
  const box = () => `<div class="card"><h2>Archivio su Claude</h2><p class="muted" style="margin:4px 0 12px">I cantieri, il listino, i cataloghi e i dati dell'azienda sono nell'archivio privato di questa pagina, nel vostro account Claude. Computer e iPad vedono gli stessi dati e si aggiornano da soli.</p><div id="slx-stato">${riga()}</div><p class="muted" style="font-size:12px;margin-top:10px">Lavorate allo stesso cantiere da un dispositivo alla volta. Se cambia su due, resta la versione più recente e l'altra viene salvata come «(copia)».</p></div>`;
  function velo(si){ let v = document.querySelector("#slx-velo"); if(!si) return v?.remove(); if(v) return; document.body.append(el(`<div id="slx-velo" role="status"><div><b>SerraLab</b><p>Apro il vostro archivio…</p></div></div>`)); }

  // chiamato dal programma a ogni scrittura
  function toccato(nome){
    if(unisco){ ancora = true; return; } if(nome==="articoli" || nome==="documenti") localStorage.setItem(LS_CAT, Date.now());
    if(!db || !pronto){ mostraStato(); return; } if(busy){ ancora = true; return; }
    if(!timer) timer = setTimeout(giro, 2500); mostraStato();
  }
  async function avvio(){
    mostraStato(); let vuoto = true; try{ vuoto = !(await DB.all()).length; }catch{} if(vuoto) velo(true);
    const senza = t => { stato = "senza"; errore = t; velo(false); mostraStato(); };
    const limite = setTimeout(() => { if(!pronto) senza("Non raggiungo ancora l'archivio su Claude. Potete lavorare: appena torna il collegamento i dati si allineano."); }, 12000);
    [db, assets] = await Promise.all([usa("db"), usa("assets")]); usa("downloads").then(d => dl = d);
    if(!db){ clearTimeout(limite); return senza("Archivio non disponibile: aprite la pagina da claude.ai con il vostro account. Intanto fate un backup da «Azienda e backup»."); }
    db.collection("schede").onSnapshot(s => {
      if(s.metadata.fromCache) return; clearTimeout(limite);
      if(!s.metadata.hasPendingWrites || !pronto) { teste = new Map(s.docs.map(d => [d.id, d.data()])); teste.forEach(t => Object.entries(t.img || {}).forEach(([h, a]) => note.set(h, a))); }
      pronto = true; if(busy) ancora = true; else giro();
    }, e => { clearTimeout(limite); senza(FERMI[e?.code] || "Collegamento con l'archivio interrotto: ricaricate la pagina."); });
    addEventListener("visibilitychange", () => { if(document.hidden && timer) giro(); });
  }
  return { salva, stampa, conferma, avviso, domanda, invia, libreria3D, apriDoc, toccato, avvio, mostraStato, box, get stato(){ return stato; }, giro };
})();
