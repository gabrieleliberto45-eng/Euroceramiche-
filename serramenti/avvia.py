# SerraLab per iPad: mini server per installare l'app la prima volta (con a-Shell).
# Uso:  python3 avvia.py      poi in Safari:  localhost:8000
import http.server, os, socketserver
os.chdir(os.path.dirname(os.path.abspath(__file__)))

class Pagina(http.server.SimpleHTTPRequestHandler):
    extensions_map = {**http.server.SimpleHTTPRequestHandler.extensions_map,
                      ".webmanifest": "application/manifest+json", ".js": "text/javascript", ".html": "text/html; charset=utf-8"}
    def log_message(self, *a): pass          # niente messaggi a ogni richiesta
    def address_string(self): return "ipad"
    def end_headers(self):
        self.send_header("Cache-Control", "no-cache"); super().end_headers()

class Server(socketserver.ThreadingMixIn, http.server.HTTPServer):
    daemon_threads = True
    allow_reuse_address = True
    def handle_error(self, request, client_address): pass   # Safari che chiude una connessione non è un errore

if not os.path.exists("index.html"):
    print("ATTENZIONE: qui non c'e' index.html. Questo file deve stare nella cartella SerraLab-iPad.")
for porta in (8000, 8001, 8002, 8003):
    try:
        srv = Server(("127.0.0.1", porta), Pagina)
    except OSError:
        continue
    print("\nSerraLab pronto.  In Safari aprite:   localhost:%d\n(lasciate aperta questa finestra; per fermare: Ctrl+C)\n" % porta)
    srv.serve_forever()
    break
else:
    print("Nessuna porta libera: chiudete e riaprite a-Shell.")
