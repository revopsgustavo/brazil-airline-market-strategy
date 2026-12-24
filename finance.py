import pandas as pd
rows=[]
for y in range(2022,2026):
 d=pd.read_csv('raw/'+str(y),sep=';',skiprows=1,dtype=str)
 d=d[(d.Sigla=='DCA')&d.oaci.isin(['GLO','AZU','TAM'])&d.Identificador.isin(['5','6','7','8','9','10','11'])]
 d['v']=d.ValorApuradoFinalTrimestre.str.replace('.','',regex=False).str.replace(',','.',regex=False).astype(float)
 a=d.pivot(index='oaci',columns='Identificador',values='v').reset_index()
 a['y']=y;a['margem']=a['11']/a['5']
 rows.append(a)
a=pd.concat(rows)
a.to_parquet('dados/dca.parquet',index=False)
