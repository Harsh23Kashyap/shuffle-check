from pathlib import Path
import collections,itertools,json
ROOT=Path(__file__).resolve().parent

def main():
 rows=json.loads((ROOT/'results/cases.json').read_text());summary=json.loads((ROOT/'results/summary.json').read_text());assert len(rows)==528
 valid=invalid_accepted=0
 for i,r in enumerate(rows):
  assert r['id']==i;size=r['resolution'];n=size*size;kind=r['kind']
  if kind=='core':
   assert r['head']==list(list(itertools.product(range(4),repeat=4))[i%264])
   inputs=r['head']+list(range(4,n));oracle=sorted(inputs)==list(range(n));counts=collections.Counter(inputs);cov=[[int(a==b) for b in r['head']]for a in r['head']];assert cov==r['covariance_block'];assert sum(v*(v-1) for v in counts.values())==r['covariance_error_squared'];assert all(cov[j][j]==1 for j in range(4));assert r['source_accepts']
  else:oracle=False;assert r['covariance_block'] is None and r['covariance_error_squared'] is None
  assert r['guard_accepts']==oracle
  if oracle:valid+=1;assert r['valid_roundtrip_exact'] is True
  else:
   assert r['valid_roundtrip_exact'] is None
   if r['source_accepts']:invalid_accepted+=1
  if not r['source_accepts']:assert r['source_exception'] in ['AssertionError','IndexError','RuntimeError','ValueError']
 assert valid==48 and summary['valid_controls']==valid and summary['valid_roundtrips_exact']==48
 assert summary['invalid_source_accepted']==invalid_accepted
 assert summary['source_accepted']==valid+invalid_accepted
 assert summary['invalid_guard_accepted']==0 and summary['valid_rejected_by_guard']==0
 assert summary['core_marginal_variances_all_one']==512 and summary['core_with_nonzero_covariance_error']==464
 print('Independent labels/counts/covariance checker passes528authoredbundles;48valid controls. No malformed inverse evaluated.')
if __name__=='__main__':main()
