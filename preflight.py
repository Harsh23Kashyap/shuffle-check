"""Validate both external index arrays before allocating a source view."""
from run import gate,load_source
import torch

def checked_view(perm64,perm256,*,factory=None):
 for values,size in [(perm64,64),(perm256,256)]:
  if not gate(values,size):raise ValueError(f'{size} array must contain every integer from 0 to {size*size-1} exactly once.')
 factory=load_source() if factory is None else factory
 return factory(perm64.to(dtype=torch.int64),perm256.to(dtype=torch.int64))
