import numpy as np
import pandas as pd
def decide(revenues,costs,residual=None):
 a=pd.DataFrame({'total':revenues,'custo':costs})
 a['credito']=0. if residual is None else residual
 if not np.isfinite(a).all().all() or (a<0).any().any():raise ValueError('Entradas inválidas')
 a['saldo']=a.total-a.custo
 value=a.saldo+a.credito
 a['oportunidade']=[max([0,*value.drop(i)]) for i in value.index]
 a['liquido']=value-a.oportunidade
 a['teto_proprio']=.9*a.total+a.credito-a.oportunidade
 a['folga']=a.teto_proprio-a.custo
 a['passa']=(a.total>0)&(a.folga>=0)
 return a
