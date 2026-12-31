// SerraLab: tiene una copia del programma sul dispositivo, così si apre anche senza rete.
// Alla prima apertura con rete scarica tutto; dopo usa la copia e, se c'è rete, controlla se esiste una versione nuova.
const CACHE = "serralab-v10";
const FILE = ["./", "./index.html", "./manifest.webmanifest", "./icona-180.png", "./icona-192.png", "./icona-512.png"];
self.addEventListener("install", e => { e.waitUntil(caches.open(CACHE).then(c => c.addAll(FILE)).then(() => self.skipWaiting())); });
self.addEventListener("activate", e => { e.waitUntil(caches.keys().then(k => Promise.all(k.filter(x => x!==CACHE).map(x => caches.delete(x)))).then(() => self.clients.claim())); });
self.addEventListener("fetch", e => {
  if(e.request.method!=="GET" || new URL(e.request.url).origin!==location.origin) return;
  e.respondWith(caches.open(CACHE).then(async c => {
    const salvato = await c.match(e.request, { ignoreSearch:true });
    const rete = fetch(e.request).then(r => { if(r.ok) c.put(e.request, r.clone()); return r; }).catch(() => null);
    return salvato || (await rete) || (await c.match("./index.html"));
  }));
});
