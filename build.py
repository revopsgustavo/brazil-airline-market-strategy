from fetch import *
from io import BytesIO
import csv,duckdb,pandas as pd,numpy as np
P=Path
P('dados').mkdir(exist_ok=True)
def save(df,key):
 df.to_parquet('dados/'+key+'.parquet',index=False)
 return df
manifest={}
for name in [*urls,*[f'{y}.zip' for y in range(2022,2027)]]:
 p=P('raw')/name
 meta=json.loads(P(str(p)+'.meta').read_text())
 assert digest(p)==meta[5]
 manifest[name]=meta
 if name.isdigit() or name=='ops':
  with p.open() as f:meta.append(f.readline().strip())
files=[]
for y in range(2022,2027):
 with zipfile.ZipFile(f'raw/{y}.zip') as z:
  for m in range(1,12+(y<2026)):
   name,=[x for x in z.namelist() if x.startswith(f'{y}{m:02}')]
   blob=z.read(name)
   manifest[name]=[y,len(blob),hashlib.sha256(blob).hexdigest()]
   hdr=next(csv.reader([blob.split(b'\n',1)[0].decode('latin1').strip()],delimiter=';'))
   assert ';'.join(hdr).lstrip(';') in ['ANO;MES;EMPRESA;ORIGEM;DESTINO;TARIFA;ASSENTOS','nr_ano_referencia;nr_mes_referencia;sg_empresa_icao;sg_icao_origem;sg_icao_destino;nr_tarifa;nr_assentos','Ano de Referência;Mês de Referência;ICAO Empresa Aérea;ICAO Aeródromo Origem;ICAO Aeródromo Destino;Tarifa-N;Assentos Comercializados']
   t=pd.read_csv(BytesIO(blob),sep=';',dtype={'price':str},encoding='latin1',header=0,names=['y','m','cia','a','b','price','q'])
   assert t.y.eq(y).all() and t.m.eq(m).all() and t.q.gt(0).all()
   t=t.loc[(t.cia=='GLO')&((t.a=='SBBR')|(t.b=='SBBR'))].copy()
   t['r']=np.where(t.a=='SBBR',t.b,t.a)
   t['price']=t.price.str.replace(',','.',regex=False).astype(float)
   assert t.price.between(0,20000).all(),name
   t['v']=t.price*t.q
   files.append(t.groupby(['y','m','r'],as_index=False)[['q','v']].sum())
ref=P('manifest.json')
if ref.exists():
 old=json.loads(ref.read_text())
 for k,v in manifest.items():
  if k.endswith('.zip'):continue
  idx=2 if k.endswith('.CSV') else 5
  assert old[k][idx]==v[idx],k
else:ref.write_text(json.dumps(manifest,ensure_ascii=False,indent=1))
i=pd.DataFrame(json.loads(P('raw/ipca').read_text()))
dt=pd.to_datetime(i.data,dayfirst=True)
i['y']=dt.dt.year;i['m']=dt.dt.month
i=i.query('y>=2022 and (y<2026 or m<=11)').sort_values(['y','m'])
assert len(i)==59
i['idx']=(1+i.valor.astype(float)/100).cumprod()
i['f']=i.idx.iloc[-1]/i.idx
i.to_parquet('raw/ipca.parquet')
t=pd.concat(files).merge(i[['y','m','f']],validate='m:1')
t['vr']=t.v*t.f
t[['r','y','m','v']].to_parquet('raw/nominais.parquet',index=False)
save(t.drop(columns=['v','vr','f']),'vendas')
duckdb.sql(P('etapas.sql').read_text())
d=pd.read_parquet('raw/legs.parquet')
save(d.groupby(['y','cia'],as_index=False).pax.sum(),'cobertura')
d=d.query("a=='SBBR' or b=='SBBR'").copy()
d['r']=np.where(d.a=='SBBR',d.b,d.a)
save(d.query("cia=='GLO'"),'sentidos')
K=['r','y','m']
cols=['pax','seats','n','h']
def agg(d):return d.groupby(K)[cols].sum()
a=agg(d)
a['hhi']=((d.groupby(K+['cia']).pax.sum()/a.pax)**2).groupby(K).sum()
g=agg(d.query("cia=='GLO'"))
w=a.join(g.add_prefix('g')).reset_index().merge(t,on=K,how='outer',indicator=True,validate='1:1')
save(w.drop(columns=['v','vr','f']),'mensal')
print(w._merge.value_counts(),w[w.gn>0]._merge.value_counts())
from agregados import windows
windows(w,True)
