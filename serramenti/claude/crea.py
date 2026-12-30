#!/usr/bin/env python3
"""Prepara la versione di SerraLab da pubblicare come pagina privata su Claude.
Uso:  python3 claude/crea.py CARTELLA_DI_USCITA
Parte da ../index.html (unico sorgente) e scrive index.html, cloud.js e tre.js (la libreria 3D, a parte)."""
import os, re, shutil, sys

qui = os.path.dirname(os.path.abspath(__file__)); fuori = sys.argv[1]; os.makedirs(fuori, exist_ok=True)
t = open(os.path.join(qui, "..", "index.html"), encoding="utf-8").read()

def cambia(a, b):
    global t
    assert t.count(a) == 1, (t.count(a), a[:80])
    t = t.replace(a, b)

m = re.search(r'<script type="text/plain" id="lib-three">(.*?)</script>', t, re.S)
open(os.path.join(fuori, "tre.js"), "w", encoding="utf-8").write(m.group(1))
t = t[:m.start()] + t[m.end():]
for riga in ('<link rel="manifest" href="manifest.webmanifest">\n', '<link rel="apple-touch-icon" href="icona-180.png">\n', '<link rel="icon" href="icona-192.png">\n'):
    cambia(riga, "")
t = re.sub(r"(<title>.*?</title>)", r'''\1
<meta name="claude:search" content="SerraLab, programma per serramentisti: si disegna la pianta della casa con muri, finestre, porte, balconi e scale, la si vede in 3D e si ottengono misure dei vetri, distinte di taglio, ordini e preventivo. Interfaccia chiara con accento arancio. Altri nomi: configuratore finestre, gestionale serramenti, window design and quoting software.">''', t, count=1)
i = t.rindex("</style>", 0, t.index("<body"))
t = t[:i] + """
.slx-w{position:fixed;inset:0;z-index:9999;background:rgba(21,25,30,.45);display:grid;place-items:center;padding:16px}
.slx-d{background:#fff;border-radius:12px;padding:20px;width:min(440px,100%);max-height:100%;overflow:auto;box-shadow:0 20px 60px rgba(0,0,0,.3)}
.slx-d p{margin:0 0 10px;font-size:14px;line-height:1.5;overflow-wrap:anywhere}.slx-d p b{font-size:16px}
.slx-d input,.slx-d textarea{width:100%;font-size:16px;margin-bottom:10px}
.slx-b{display:flex;gap:8px;justify-content:flex-end;flex-wrap:wrap;margin-top:8px}.slx-b .btn{min-height:40px}.slx-b a.btn{text-decoration:none;display:inline-flex;align-items:center}
#slx-velo{position:fixed;inset:0;z-index:9000;background:#f4f5f7;display:grid;place-items:center;text-align:center;font-size:15px;color:#47505b}#slx-velo b{color:#ef7d1a;font-size:26px}
""" + t[i:]
i = t.index("</head>")
t = t[:i] + '<script src="cloud.js"></script>\n' + t[i:]

# frasi che cambiano significato: qui i dati non stanno solo sul dispositivo
cambia("Archivio salvato su questo computer.<br>Nessun dato viene inviato in rete.", "Archivio privato nel vostro<br>account Claude.")
cambia("Tutti i lavori salvati su questo computer.", "Tutti i vostri lavori, uguali su computer e iPad.")
cambia("verranno cancellati da questo computer.", "verranno cancellati da tutti i dispositivi.")
cambia("Tutto si salva da solo <b>su questo computer</b>, nel browser. Nessun dato va in rete.", "Tutto si salva da solo nell'<b>archivio privato di questa pagina</b>, nel vostro account Claude. In alto leggete «Salvato su Claude».")
cambia("Su un altro computer o sull'iPad: aprite SerraLab e fate <b>Ripristina da un backup</b>.", "Per portare qui i cantieri della versione sul computer o sull'iPad: là <b>Scarica backup completo</b>, qui <b>Ripristina da un backup</b>.")
cambia("<li>Non cancellate i dati di navigazione del browser senza aver fatto prima il backup.</li>", "<li>Se eliminate la pagina da Claude, si eliminano anche i cantieri: prima fate il backup.</li>")
t, n = re.subn(r'\$\{sez\("9 · Computer e iPad insieme", `.*?`\)\}', '''${sez("9 · Computer e iPad insieme", `<ol><li>Aprite questa pagina su ogni dispositivo con lo stesso account Claude: i cantieri sono gli stessi.</li><li>Le modifiche si salvano da sole dopo pochi secondi e compaiono sugli altri dispositivi.</li><li>Se lo stesso cantiere cambia su due dispositivi insieme, resta la versione più recente e l'altra viene salvata come «(copia)».</li></ol>`)}''', t, flags=re.S); assert n == 1
t, n = re.subn(r'\$\{sez\("10 · Sull\'iPad", `.*?`\)\}', '''${sez("10 · Stampe e file", `<ul><li><b>Stampa / salva PDF</b>: si salva un documento già impaginato. Apritelo: parte la stampa e da lì salvate il PDF.</li><li>I <b>DXF</b> si salvano dentro un file .zip.</li><li>Serve internet. Per lavorare senza rete usate la versione sul computer.</li></ul>`)}''', t, flags=re.S); assert n == 1
open(os.path.join(fuori, "index.html"), "w", encoding="utf-8").write(t)
shutil.copy(os.path.join(qui, "cloud.js"), fuori)
print("pronto in", fuori, {f: os.path.getsize(os.path.join(fuori, f)) for f in ("index.html", "cloud.js", "tre.js")})
