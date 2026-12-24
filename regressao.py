from compact import verify
from model import *
from tempfile import TemporaryDirectory
from pathlib import Path
from unittest.mock import patch
import shutil,os,fetch,requests
orig=Path.cwd()
with TemporaryDirectory() as tmp:
 shutil.copytree('dados',tmp+'/dados')
 shutil.copy('insumos.sha256',tmp)
 os.chdir(tmp)
 verify()
 for key,col,value in [('mensal','q',0),('mensal','pax',np.nan),('reais_jan_nov','vr',np.inf),('reais_jan_nov','vr',np.nan)]:
  p=Path('dados/'+key+'.parquet')
  a=read(key)
  modified=a.copy()
  modified.loc[0,col]=value
  for x in [modified,a.iloc[1:],a.drop(columns=col),pd.concat([a,a])]:
   x.to_parquet(p,index=False)
   try:verify()
   except ValueError:pass
   else:raise AssertionError(p)
  shutil.copy(orig/p,p)
 Path('raw').mkdir()
 with patch('fetch.requests.get',side_effect=requests.ConnectionError('simulação')),patch('fetch.time.sleep'):
  try:fetch.get('ops')
  except RuntimeError:pass
  else:raise AssertionError('download')
 os.chdir(orig)
try:decide({'a':np.inf},0)
except ValueError:pass
else:raise AssertionError('infinito')
print('OK adulteração, interrupção e infinito')
