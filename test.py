from model import *
from exibicao import *
d=read('mensal')
e=read('economia')
f=read('forecast')
assert not d.duplicated(['r','y','m']).any()
assert d._merge.value_counts().to_dict()==dict(both=2148,right_only=1637,left_only=91)
assert d.loc[d._merge=='left_only','pax'].sum()==378538
assert d.loc[d._merge=='right_only','q'].sum()==197376
assert (d.gn>0).sum()==1653
for k,n in [('jan_nov',13),('trimestre',9)]:
 a=read(k)
 assert a.q.isna().sum()==n
 assert not np.isinf(a.growth).any()
 for x in a.dropna(subset=['growth']).itertuples():
  b=a[(a.r==x.r)&(a.y==x.y-1)]
  assert np.isclose(x.pax/b.pax.item()-1,x.growth)
assert len(e)==9 and len(f)==36 and f.observado.isna().sum()==9
assert np.allclose(e.receita,e.novos*e.unit) and np.allclose(e.limite,.9*e.total)
assert np.allclose(e.lf_meta,(e.custo+e.oportunidade-e.credito)/(.9*e.total/e.lf))
g=read('dca').query("oaci=='GLO'")
assert len(g)==4
for i,j in [('7',['5','6']),('11',['7','8','9','10'])]:
 assert np.allclose(g[i],g[j].sum(axis=1),rtol=0,atol=.01)
v=e.query("caso=='Base'").set_index('r')
m,c,r=names
assert round(v.loc[m,'liquido'])==111493 and round(v.loc[m,'folga'])==10960
assert v.saldo_h.idxmax()==m and v.por_h.idxmax()==c
assert round((read('triagem').query("r=='SBJP'").rotacao.item()-6.5)*3600)==32
for x in e.itertuples():
 for cap in (x.teto_proprio,x.teto_proprio/24,x.folga,x.por_h,x.limite):
  for p in [0,2]:
   assert maximo(cap,p)<=Decimal(str(cap))<maximo(cap,p)+Decimal(1).scaleb(-p)
 for lf in [x.lf_zero,x.lf_isolada,x.lf_meta]:
  assert Decimal(minimo(lf)[:-1].replace(',','.'))>=Decimal(str(lf))*100
for cost,expected in [(25456,True),(25457,False),(25456.64,True),(25456.65,False)]:
 assert decide(v.total,{c:600000,m:cost*24,r:600000}).loc[m,'passa']==expected
for price,win in [(277.25,[r]),(277.26,[]),(300,[]),(342.29,[]),(342.30,[c])]:
 t=decide({c:price*2246.4,r:v.loc[r,'total']},600000)
 assert list(t.index[t.passa])==win
for h,win in [(646,[m]),(647,[]),(6575,[]),(12000,[c])]:
 t=decide(v.total,600000,(78-v.horas*24)*h)
 assert list(t.index[t.passa])==win
z=v.total.copy()
z[m]*=.7/.8
assert not decide(z,600000).passa.any()
print('OK cobertura, anos, contas, fronteiras, inversões e previsão')
t=decide(v.total.drop(m),600000)
assert teto(t.loc[c,'folga'])=='112.421,72' and t.loc[c,'passa']
for ratio in [.79/.8,.64/.65]:
 z=v.total.copy()
 z[m]*=ratio
 t=decide(z,600000)
 assert not t.passa.any()
 if ratio==.79/.8:
  assert round(100*t.loc[m,'liquido']/z[m],2)==9.96
  assert round(-t.loc[m,'folga'],2)==350.50
print('OK calendário, exclusão de Maceió, ocupação e migração')
