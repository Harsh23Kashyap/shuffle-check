from pathlib import Path
import concurrent.futures,hashlib,json,time,urllib.request
ROOT=Path(__file__).resolve().parent
ledger=json.loads((ROOT/'SOURCE_LEDGER.json').read_text())
def fetch(item):
 name,digest=item;p=ROOT/name
 if p.exists() and hashlib.sha256(p.read_bytes()).hexdigest()==digest:return
 url=f'https://raw.githubusercontent.com/{ledger["repository"]}/{ledger["commit"]}/'+name.removeprefix('sources/upstream/')
 for attempt in range(3):
  try:
   with urllib.request.urlopen(url,timeout=45)as r:body=r.read()
   assert hashlib.sha256(body).hexdigest()==digest,name;p.parent.mkdir(parents=True,exist_ok=True);p.write_bytes(body);return
  except Exception:
   if attempt==2:raise
   time.sleep(2)
with concurrent.futures.ThreadPoolExecutor(max_workers=4)as pool:list(pool.map(fetch,ledger['hashes'].items()))
print('Pinned source files verified.')
