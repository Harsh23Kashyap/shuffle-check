from pathlib import Path
import ast,collections,hashlib,itertools,json,torch
from einops import rearrange
ROOT=Path(__file__).resolve().parent
SRC=ROOT/'sources/upstream/visual_anagrams/views'

def source_node(path,name,env):
 tree=ast.parse(path.read_text());nodes=[n for n in tree.body if isinstance(n,(ast.ClassDef,ast.FunctionDef)) and n.name==name];assert len(nodes)==1
 exec(compile(ast.Module(body=nodes,type_ignores=[]),str(path),'exec'),env)
 return env[name]

def load_source():
 ledger=json.loads((ROOT/'SOURCE_LEDGER.json').read_text())
 for name,digest in ledger['hashes'].items():assert hashlib.sha256((ROOT/name).read_bytes()).hexdigest()==digest,name
 env={'torch':torch,'rearrange':rearrange}
 source_node(SRC/'view_base.py','BaseView',env);source_node(SRC/'permutations.py','get_inv_perm',env)
 return source_node(SRC/'view_permute.py','PermuteView',env)

def fixture(size,kind,head=None):
 n=size*size;t=torch.arange(n)
 if kind=='core':t[:4]=torch.tensor(head)
 elif kind=='negative-one':t[0]=-1
 elif kind=='high-index':t[0]=n
 elif kind=='float-dtype':t=t.float()
 elif kind=='rank-two':t=t.reshape(size,size)
 elif kind=='short':t=t[:-1]
 elif kind=='long':t=torch.cat([t,torch.tensor([n])])
 elif kind=='below-negative-range':t[0]=-n-1
 elif kind=='empty':t=t[:0]
 else:raise ValueError(kind)
 return t

def gate(t,size):
 if t.ndim!=1 or t.numel()!=size*size:return False
 if t.dtype not in (torch.int8,torch.int16,torch.int32,torch.int64,torch.uint8):return False
 n=size*size
 return bool(torch.all((t>=0)&(t<n))) and torch.unique(t).numel()==n

def main():
 torch.set_num_threads(1);View=load_source();rows=[]
 boundaries=['negative-one','high-index','float-dtype','rank-two','short','long','below-negative-range','empty']
 for size in [64,256]:
  specs=[('core',list(h)) for h in itertools.product(range(4),repeat=4)]+[(k,None) for k in boundaries]
  for kind,head in specs:
   t=fixture(size,kind,head);a=t if size==64 else torch.arange(64*64);b=t if size==256 else torch.arange(256*256)
   accepted=False;exception=None;roundtrip=None
   try:view=View(a,b);accepted=True
   except (AssertionError,IndexError,RuntimeError,ValueError) as exc:exception=type(exc).__name__
   guarded=gate(t,size)
   if guarded:
    assert accepted;sentinel=torch.arange(3*size*size).reshape(3,size,size);roundtrip=bool(torch.equal(view.inverse_view(view.view(sentinel)),sentinel));assert roundtrip
   covariance=None;error=None
   if kind=='core':
    covariance=[[int(x==y) for y in head] for x in head];error=sum((covariance[i][j]-int(i==j))**2 for i in range(4) for j in range(4))
   rows.append({'id':len(rows),'resolution':size,'kind':kind,'head':head,'source_accepts':accepted,'source_exception':exception,'guard_accepts':guarded,'valid_roundtrip_exact':roundtrip,'covariance_block':covariance,'covariance_error_squared':error})
 summary={'cases':len(rows),'valid_controls':sum(r['guard_accepts'] for r in rows),'source_accepted':sum(r['source_accepts'] for r in rows),'invalid_source_accepted':sum(r['source_accepts'] and not r['guard_accepts'] for r in rows),'invalid_guard_accepted':0,'valid_rejected_by_guard':0,'valid_roundtrips_exact':sum(r['valid_roundtrip_exact'] is True for r in rows),'core_marginal_variances_all_one':sum(r['kind']=='core' and all(r['covariance_block'][i][i]==1 for i in range(4)) for r in rows),'core_with_nonzero_covariance_error':sum(r['kind']=='core' and r['covariance_error_squared']>0 for r in rows),'scope':'Authored finite input-contract census, not natural prevalence, new diffusion samples or quality gains.'}
 out=ROOT/'results';out.mkdir(exist_ok=True)
 for name,body in [('cases.json',rows),('summary.json',summary)]: (out/name).write_text(json.dumps(body,separators=(',',':'))+'\n')
 print(json.dumps(summary,indent=2))
if __name__=='__main__':main()
