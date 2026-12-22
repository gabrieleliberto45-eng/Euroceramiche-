"""Scarica foto NASA per id (o URL http) in una libreria comune: work/lib/<id>.jpg. Uso: python3 -I fetch_lib.py DIR id|nome=url ..."""
import json, os, sys, subprocess, urllib.request, urllib.parse
from concurrent.futures import ThreadPoolExecutor
UA = {"User-Agent": "SvelariumBot/1.0 (educational shorts)"}
out = sys.argv[1]; os.makedirs(out, exist_ok=True)
get = lambda u: urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=60).read()
def one(a):
    name, _, url = a.partition("=")
    dst = f"{out}/{name}.jpg"
    if os.path.exists(dst): return name, "ok"
    try:
        if not url:
            h = [x["href"] for x in json.loads(get("https://images-api.nasa.gov/asset/" + urllib.parse.quote(name)))["collection"]["items"]]
            im = [x for x in h if x.lower().endswith((".jpg", ".jpeg", ".png"))]
            url = next((x for k in ("~large", "~orig", "~medium") for x in im if k in x), im[0])
        open(dst + ".src", "wb").write(get(url.replace("http://", "https://").replace(" ", "%20")))
        subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", dst + ".src", "-vf", "scale='min(2800,iw)':-2", "-q:v", "2", dst], check=True)
        os.remove(dst + ".src"); return name, "ok"
    except Exception as e: return name, repr(e)[:90]
with ThreadPoolExecutor(8) as ex:
    for n, r in ex.map(one, sys.argv[2:]):
        if r != "ok": print("KO", n, r)
