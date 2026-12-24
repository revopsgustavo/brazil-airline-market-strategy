from model import *
import subprocess,sys,zipfile,io,fitz,os
from pathlib import Path
def archive(buf):
 with zipfile.ZipFile(buf) as z:
  return '\n'.join(archive(io.BytesIO(z.read(k))) if k.endswith('.xlsx') else z.read(k).decode('utf8') for k in z.namelist() if k.endswith(('.xml','.rels','.xlsx')))
files=[p for p in Path('.').rglob('*') if p.is_file() and not set(p.parts)&{'.git','raw','node_modules','.venv','__pycache__'}]
def extract(p):
 if p.suffix=='.pptx':return archive(p)
 if p.suffix=='.pdf':
  with fitz.open(p) as doc:return ''.join(page.get_text() for page in doc)
 if p.suffix=='.png':return subprocess.check_output(['tesseract',str(p),'stdout','-l','eng']).decode()
 if p.suffix=='.parquet':
  a=pd.read_parquet(p)
  assert not set(a)&{'idx','f','price','ipca'}
  if set(a)&{'v','vr','nom','fare'}:assert p.stem in ['jan_nov','triagem','reais_jan_nov']
  if 'm' in a:assert not set(a)&{'v','vr','nom','fare','unit'}
  return a.to_csv(index=False)
 return p.read_text()
assert {p.stem for p in files if p.suffix=='.parquet'}==set('mensal sentidos vendas dca cobertura reais_jan_nov jan_nov trimestre triagem economia forecast'.split())
text='\n'.join(map(extract,files))
assert 'BEGIN '+'PRIVATE KEY' not in text and '/work'+'space/scratch/' not in text
b=read('reais_jan_nov').set_index(['r','y']).sort_index()
for k in ['jan_nov','triagem']:
 a=read(k).dropna(subset=['vr']).set_index(['r','y'])
 assert np.allclose(a.vr,b.loc[a.index].vr)
assert len(b)==15
print('OK inventário e agregação, incluindo PDF, apresentação, planilhas e OCR')
if '--local' in sys.argv:
 base=Path(os.getenv('DIRETORIO_RAW','raw'))
 w=pd.read_parquet(base/'nominais.parquet')
 i=pd.read_parquet(base/'ipca.parquet')
 for y in range(2022,2027):
  q=b.xs(y,level='y')
  a=w.query('y==@y and m<=11').pivot(index='r',columns='m',values='v').loc[q.index].to_numpy()
  f=i.query('y==@y and m<=11').sort_values('m').f.to_numpy()
  assert np.allclose(a@f,q.vr,rtol=0,atol=1e-6)
  for x in f:
   if x!=1:assert f'{x:.9f}' not in text.replace(',','.')
  if y==2026:a=np.vstack([a,np.eye(11)[-1]])
  a=a/np.linalg.norm(a,axis=1)[:,None]
  rank=np.linalg.matrix_rank(a)
  null=np.linalg.svd(a,full_matrices=True)[2][rank:]
  assert rank==3+(y==2026) and np.all(np.linalg.norm(null[:,:10+(y!=2026)],axis=0)>1e-7)
  assert np.allclose(a@(f+null[0]*.0001),a@f,rtol=0,atol=1e-10)
 print('OK 55 fatores, posto 16 com base conhecida, 39 graus livres')
