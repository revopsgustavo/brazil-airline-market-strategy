import pandas as pd,numpy as np
def read(k):return pd.read_parquet(f'dados/{k}.parquet')
def calc(fare,lf=.8,c=.35,k=.5):return 180*lf*(1-c)*fare*k
from policy import decide
names={'SBMO':'Maceió','SBCY':'Cuiabá','SBRF':'Recife'}
if __name__=='__main__':
 z=read('jan_nov').query('y==2026')
 w=read('mensal')
 screen=z.merge(read('trimestre').query('y==2026')[['r','pax','lf']].rename(columns={'pax':'pax_q2','lf':'lf_q2'}),on='r',how='left')
 screen['pressao']=4320/screen.pax_q2.where(screen.pax_q2>0)
 screen['pressao84']=screen.pressao*91/84
 screen['rotacao']=2*(screen.gh/screen.gn.where(screen.gn>0)+.6)
 screen['viavel']=screen.rotacao.le(6.5)
 screen['triagem']=(screen.pressao<=.05)&(screen.lf>=.85)&(screen.growth>0)
 screen.to_parquet('dados/triagem.parquet',index=False)
 g=screen.query('triagem and viavel')
 assert set(g.r)==set(names)
 out=[];fc=[]
 for _,row in g.iterrows():
  r=row.r
  s=w[w.r==r].sort_values(['y','m'])
  assert len(s)==59 and s.pax.notna().all()
  for year in [2024,2025,2026,2027]:
   train=s[(s.y<year-1)|((s.y==year-1)&(s.m<=11))]
   trend=train.pax.tail(6).sum()/train.pax.iloc[-18:-12].sum()
   for m in [4,5,6]:
    last=train.query('y==@year-1 and m==@m').pax.item()
    actual=s.query('y==@year and m==@m').pax.sum() if year<2027 else np.nan
    fc.append([r,year,m,actual,last,last*trend])
  h=row.gh/row.gn+.6
  for label,lf,c,k in [('Baixo',.65,.5,.35),('Base',.8,.35,.5),('Alto',.88,.2,.65)]:
   rev=calc(row.fare,lf,c,k)
   out.append([r,label,h,lf,c,k,180*lf,180*lf*(1-c),row.fare*k,rev,rev*.9,rev*.9/h,rev*24,rev*.9*24,25000/(180*(1-c)*row.fare*k),rev*24-600000])
 e=pd.DataFrame(out,columns='r caso horas lf canib fator embarques novos unit receita teto por_h total limite lf_zero saldo'.split())
 parts=[]
 for label,group in e.groupby('caso'):
  a=group.set_index('r')
  parts.append(a.join(decide(a.total,600000).drop(columns=['total','saldo'])).reset_index())
 e=pd.concat(parts,ignore_index=True)
 e['saldo_h']=e.saldo/(24*e.horas)
 e['lf_isolada']=e.lf_zero/.9
 e['lf_meta']=(e.custo+e.oportunidade-e.credito)/(.9*e.total/e.lf)
 assert np.isfinite(e.select_dtypes('number')).all().all()
 e.to_parquet('dados/economia.parquet',index=False)
 f=pd.DataFrame(fc,columns='r y m observado sazonal tendencia'.split())
 for key in ['sazonal','tendencia']:
  err=f[key]-f.observado
  f[key+'_erro']=err
  f[key+'_abs']=err.abs()
 for r in names:
  q=f[f.r==r]
  best='tendencia' if q.tendencia_abs.mean()<q.sazonal_abs.mean() else 'sazonal'
  f.loc[f.r==r,'modelo']=best
  f.loc[f.r==r,'projecao']=q[best]
  print(r,q.iloc[:,6:10].mean(),best,q[best].tail(3).sum())
 f.to_parquet('dados/forecast.parquet',index=False)
 print(e.round(3).to_string(index=False))
