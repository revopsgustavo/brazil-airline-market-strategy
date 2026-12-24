from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime,timezone
import requests,hashlib,time,zipfile,json,bs4
base='https://sistemas.anac.gov.br/dadosabertos/'
op=base+'Voos e operações aéreas/Dados Estatísticos do Transporte Aéreo/Dados_Estatisticos.csv'
fin=base+'Operador Aéreo/Demonstrações Contábeis de Empresas Brasileiras de Transporte Aéreo Público/'
tar='https://sas.anac.gov.br/sas/downloads/'
ipca='https://api.bcb.gov.br/dados/serie/bcdata.sgs.433/dados?formato=json'
urls={'ops':op,'ipca':ipca,**{str(i):fin+f'Demonstracoes_Contabeis_{i}.csv' for i in range(2022,2026)}}
def digest(p):
 with open(p,'rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
def form(r):
 r.raise_for_status()
 return {a['name']:a.get('value','') for a in bs4.BeautifulSoup(r.content,'html.parser').select('input[type=hidden][name]')}
def sas(y):
 s=requests.Session()
 r=s.get(tar,timeout=60)
 k='ctl00$MainContent$'
 d={k+'listTema':'14',k+'btnListaArquivos':'Buscar Arquivos'}
 r=s.post(r.url,data={**form(r),**d},timeout=60)
 d[k+'listAno']=str(y)
 a=s.post(r.url,data={**form(r),**d},timeout=60)
 rows=bs4.BeautifulSoup(a.content,'html.parser').select('input[type=checkbox]')
 z={b['name']:'on' for b in rows if str(y) in b.find_parent('tr').get_text()}
 if len(z)!=11+(y<2026):raise ValueError('catálogo '+str(y))
 del d[k+'btnListaArquivos']
 return s.post(r.url,data={**form(a),**d,**z,k+'btnBaixar':'Baixar Marcados'},timeout=190,stream=True),[u.find_parent('tr').get_text(strip=True) for u in rows]
from tempfile import TemporaryDirectory
MANIFEST=json.loads(Path(__file__).with_name('manifest.json').read_text())
def validate(name,p):
 size=p.stat().st_size
 if not name.endswith('.zip'):
  if size!=MANIFEST[name][4]:raise ValueError('tamanho divergente')
  h=digest(p)
  if h!=MANIFEST[name][5]:raise ValueError('hash divergente')
  return size,h
 members={k:v for k,v in MANIFEST.items() if k.endswith('.CSV') and str(v[0])==name[:4]}
 with zipfile.ZipFile(p) as z:
  if not members or sorted(z.namelist())!=sorted(members):raise ValueError('inventário divergente')
  for k,(_,n,h) in members.items():
   if z.getinfo(k).file_size!=n:raise ValueError(k)
   with z.open(k) as src:
    if hashlib.file_digest(src,'sha256').hexdigest()!=h:raise ValueError(k)
 return size,digest(p)
def get(name):
 p=Path('raw')/name
 meta=Path(str(p)+'.meta')
 if p.exists() and meta.exists():
  try:
   row=json.loads(meta.read_text())
   if isinstance(row,list) and len(row)==6 and row[0]==name and validate(name,p)==tuple(row[4:]):return
  except (OSError,ValueError,zipfile.BadZipFile,EOFError,RuntimeError):pass
 for j in range(3):
  try:
   if name.endswith('.zip'):r,stamp=sas(int(name[:4]))
   else:
    r=requests.get(urls[name],stream=True,timeout=150)
    stamp=r.headers.get('Last-Modified')
   with TemporaryDirectory(dir=p.parent) as work:
    tmp=Path(work)/name
    side=Path(work)/'meta'
    try:
     r.raise_for_status()
     with tmp.open('wb') as f:
      for b in r.iter_content(262144):f.write(b)
     length=r.headers.get('Content-Length')
     if length is not None and r.headers.get('Content-Encoding','identity').lower()=='identity' and tmp.stat().st_size!=int(length):
      raise ValueError('Content-Length divergente')
     size,h=validate(name,tmp)
     side.write_text(json.dumps([name,r.url,str(datetime.now(timezone.utc)),stamp,size,h]))
    finally:
     if hasattr(r,'close'):r.close()
    tmp.replace(p)
    side.replace(meta)
   print(name,size,h,flush=True)
   return
  except Exception as ex:
   print(name,str(ex)[:110],flush=True)
   if j<2:time.sleep(2**j)
 raise RuntimeError(name)
if __name__=='__main__':
 Path('raw').mkdir(exist_ok=True)
 with ThreadPoolExecutor(4) as t:list(t.map(get,[*urls,*[f'{y}.zip' for y in range(2026,2021,-1)]]))
