"""Baixa o pi0.5 base do bucket publico do openpi."""
import json, urllib.request, urllib.parse, pathlib, concurrent.futures as cf
B="https://storage.googleapis.com"; P="checkpoints/pi05_base/"; D=pathlib.Path(__file__).resolve().parents[1]/"checkpoints/pi05_base"
it=[]; tok=""
while True:
    j=json.load(urllib.request.urlopen(f"{B}/storage/v1/b/openpi-assets/o?prefix={P}&pageToken={tok}")); it+=j.get("items",[]); tok=j.get("nextPageToken","")
    if not tok: break
def g(o):
    f=D/o["name"][len(P):]; n=int(o["size"])
    if o["name"].endswith("/") or (f.exists() and f.stat().st_size==n): return
    f.parent.mkdir(parents=True,exist_ok=True)
    for k in range(5):
        try: urllib.request.urlretrieve(f"{B}/openpi-assets/{urllib.parse.quote(o['name'])}",f)
        except Exception as e: print(o["name"],e,flush=True); continue
        if f.stat().st_size==n: return
    raise RuntimeError(o["name"])
print(len(it),"arquivos",sum(int(o["size"]) for o in it)/1e9,"GB",flush=True)
with cf.ThreadPoolExecutor(8) as ex: list(ex.map(g,it))
print("PI05_DONE")
