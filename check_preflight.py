from pathlib import Path
import json,torch
from run import fixture
from preflight import checked_view
rows=json.loads((Path(__file__).resolve().parent/'results/cases.json').read_text());calls=[]
def factory(a,b):calls.append((a.shape,b.shape));return 'validated'
for r in rows:
 t=fixture(r['resolution'],r['kind'],r['head']);a=t if r['resolution']==64 else torch.arange(4096);b=t if r['resolution']==256 else torch.arange(65536);before=len(calls)
 try:result=checked_view(a,b,factory=factory);assert r['guard_accepts'] and result=='validated' and len(calls)==before+1
 except ValueError:assert not r['guard_accepts'] and len(calls)==before
assert len(calls)==48
print('Preflight wrapper:480invalidbundles stopped before factory allocation;48valid forwarded.')
