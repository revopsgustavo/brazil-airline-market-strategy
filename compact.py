from model import *
from fetch import digest
from pathlib import Path
from agregados import windows
def verify():
 if digest('insumos.sha256')!='4c701b1de30645f18ab24dbe18e63a423bbda3a6a35c1e063da4af54fd1bba78':raise ValueError('Manifesto de insumos divergente da RC4')
 for line in Path('insumos.sha256').read_text().splitlines():
  h,p=line.split()
  if digest(p)!=h:raise ValueError('Insumo divergente '+p)
if __name__=='__main__':
 verify()
 w=read('mensal')
 assert not w.duplicated(['r','y','m']).any()
 assert w.loc[w._merge!='left_only','q'].gt(0).all()
 assert w.loc[w.gn>0,'q'].notna().all()
 assert len(read('reais_jan_nov'))==15
 windows(w)
