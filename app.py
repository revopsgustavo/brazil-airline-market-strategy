import streamlit as st
from model import *
from exibicao import minimo,teto,maximo
from compact import verify
verify()
st.set_page_config(page_title='Malha doméstica | Brasília',layout='wide')
st.caption('GUSTAVO LAZZAROTTO   /   ESTUDO INDEPENDENTE   •   GOL   /   24 DE DEZEMBRO DE 2026')
st.title('Brasília | Preservar a oferta da GOL')
st.subheader('Validar Maceió e Cuiabá sem reservar nem vender')
e=read('economia').query("caso=='Base'").set_index('r')
x=e.loc['SBMO']
def br(v):return f'{v:,.0f}'.replace(',','.')
st.write(f'Abril a junho de 2027 · 12 idas e voltas em estudo. Maceió lidera a simulação por apenas R$ {teto(x.folga)} acima da meta após descontar Cuiabá.')
for col,(l,v) in zip(st.columns(4),[('Receita de Maceió',x.total),('Alternativa sacrificada',x.oportunidade),('Teto de custo próprio',x.teto_proprio),('Folga sobre a meta',x.folga)]):col.metric(l,'R$ '+(teto(v) if l.startswith(('Teto','Folga')) else br(v)))
st.caption('Estimativas em reais de nov/26 por 24 voos • Custo assumido R$ 600 mil por rota • Meta de 10% após oportunidade • Horas livres sem uso')
st.caption('Cenário base · 24 voos de 180 lugares · Ocupação de 80% · 35% de canibalização · Receita unitária de 50% da tarifa real de venda')
st.write('Maceió lidera em contribuição própria por hora com giros, R$ 5.715 contra R$ 5.445 em Cuiabá. O teto de custo por hora antes da oportunidade é R$ 12.758 e R$ 14.907, respectivamente.')
st.write('Ocupação em Maceió • 47,75% para cobrir custos próprios • 53,051% para margem isolada de 10% • 79,031% para a meta com Cuiabá disponível. A 79% ainda falta margem.')
a,b,c=st.tabs(['Mercados','Simulador','Previsão mensal'])
z=read('jan_nov')
with a:
 st.write('Etapas domésticas regulares nos dois sentidos de Brasília • janeiro a novembro • ANAC')
 rs=st.multiselect('Aeroportos ICAO',sorted(z.r.unique()),list(names))
 year=st.select_slider('Ano',range(2022,2027),value=2026)
 if not rs:st.info('Selecione ao menos um aeroporto para comparar mercados.')
 t=z[z.r.isin(rs)&(z.y==year)].copy()
 t['r']=t.r.replace(names)
 st.dataframe(t.set_index('r')[['pax','seats','gn','lf','share','hhi','q','nom','fare']].rename(columns=dict(pax='Pagos mercado',seats='Lugares mercado',gn='Voos GOL',lf='Ocup. GOL',share='Fatia GOL',hhi='HHI',q='Vendas GOL',nom='R$ nominais',fare='R$ reais')).style.format('{:,.2f}',na_rep='—',decimal=',',thousands='.'))
 st.caption('Ocupação, fatia e concentração em escala de 0 a 1. Vendas por origem e destino do bilhete, inclusive conexões. A data de venda pode anteceder a viagem. Tarifas somente nas três finalistas.')
 if rs:st.line_chart(z[z.r.isin(rs)].pivot(index='y',columns='r',values='pax').rename(columns=names,index=str).rename_axis('Ano'),y_label='Passageiros pagos no mercado')
with b:
 r=st.radio('Destino',names.keys(),format_func=names.get,horizontal=True)
 lf=st.slider('Ocupação (%)',40,100,80)
 can=st.slider('Canibalização (%)',0,100,35)
 k=st.slider('Receita líquida como fração da tarifa (%)',0,100,50)
 cost=st.number_input('Custo hipotético por voo em R$',0,150000,25000)
 full=calc(z[(z.r==r)&(z.y==2026)].fare.item(),1,can/100,k/100)*24
 active=st.multiselect('Alternativas disponíveis, além da selecionada',[i for i in names if i!=r],default=[i for i in names if i!=r],format_func=names.get)
 st.caption('As outras rotas mantêm premissas base. Só retire uma alternativa se houver impedimento independente da margem.')
 value=st.number_input('Valor comprovado por hora livre utilizável (R$)',0,30000,0)
 sub=e.loc[[r]+active]
 rev=sub.total.copy();rev.loc[r]=full*lf/100
 costs=pd.Series(600000.,index=sub.index);costs.loc[r]=cost*24
 result=decide(rev,costs,(78-24*sub.horas)*value)
 if full:
  target=(cost*24+result.loc[r,'oportunidade']-result.loc[r,'credito'])/(.9*full)
  st.write(f'Ocupação para a meta após oportunidade na rota selecionada • {minimo(max(0,target))}')
 else:st.write('Sem receita nova. Preservar a capacidade desta rota.')
 cap=result.loc[r,'teto_proprio']/24
 if cap>=0 and rev.loc[r]>0:
  st.metric('Teto de custo próprio por voo em reais inteiros',f'R$ {teto(cap,0)}')
  st.caption(f'Com centavos, no máximo R$ {teto(cap)} por voo. Tetos e folgas são arredondados para baixo, ocupações mínimas para cima. A decisão usa o valor sem arredondamento.')
 else:st.warning('Nenhum custo não negativo atende à meta nesta rota.')
 display=result.copy()
 for key in ['teto_proprio','folga']:display[key]=display[key].map(lambda val:float(maximo(val)))
 st.dataframe(display.rename(index=names,columns={'total':'Receita','saldo':'Saldo próprio','credito':'Uso residual','oportunidade':'Oportunidade','liquido':'Após alternativa','folga':'Folga','passa':'Passa na simulação','custo':'Custo','teto_proprio':'Teto próprio'}).round(2))
 passed=result.index[result.passa]
 st.write('Validar '+names[passed[0]]+' sem compromisso comercial' if len(passed) else 'Preservar capacidade')
with c:
 st.write('Passageiros pagos de todas as empresas, abril a junho de 2027. Menor erro médio absoluto em 2024–26. Tendência em Maceió e repetição sazonal nas demais.')
 st.dataframe(read('forecast').query('y==2027').pivot(index='m',columns='r',values='projecao').round().rename(columns=names).rename_axis('Mês'))
