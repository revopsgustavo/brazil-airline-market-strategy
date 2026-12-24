import pandas as pd
import numpy as np
def annual(w,expected):
 g=w.groupby(['r','y'])
 z=g.sum(numeric_only=True,min_count=1).drop(columns=['m','f'],errors='ignore')
 z['meses']=g.pax.count()
 z['meses_venda']=g.q.count()
 z['lf']=z.gpax/z.gseats.where(z.gseats>0)
 z['share']=z.gpax/z.pax.where(z.pax>0)
 z['hhi']=g.hhi.mean()
 prior=z.groupby(level=0).shift()
 valid=(z.index.get_level_values('y').to_series(index=z.index).groupby(level=0).diff()==1)&(prior.pax>0)&(prior.meses==expected)&(z.meses==expected)
 z['growth']=z.pax/prior.pax.where(valid)-1
 z['comparavel']=valid
 return z.reset_index()
def windows(w,build=False):
 w=w.query("_merge!='right_only'")
 for key,x,n in [('jan_nov',w.query('m<=11'),11),('trimestre',w.query('4<=m<=6'),3)]:
  z=annual(x,n)
  path='dados/reais_'+key+'.parquet'
  if build:
   if key=='jan_nov':
    keep=z.meses_venda.eq(n)&z.q.gt(0)&z.r.isin(['SBMO','SBCY','SBRF'])
    z.loc[keep,['r','y','v','vr']].to_parquet(path,index=False)
   z=z.drop(columns=['v','vr'])
  if key=='jan_nov':
   z=z.merge(pd.read_parquet(path),on=['r','y'],how='left',validate='1:1')
   z['fare']=z.vr/z.q.where(z.q>0)
   z['nom']=z.v/z.q.where(z.q>0)
  if np.isinf(z.select_dtypes('number')).any().any():raise ValueError(key)
  z.to_parquet('dados/'+key+'.parquet',index=False)
