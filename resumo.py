from story import *
from reportlab.pdfgen.canvas import Canvas
from reportlab.lib.utils import simpleSplit
doc=Canvas('resumo.pdf',pagesize=(595,842),invariant=1)
doc.setTitle('Brasília | Decisão de capacidade')
doc.setAuthor('Gustavo Lazzarotto')
y=794
def line(t,size=12,bold=False,col='#102E43',gap=12):
 global y
 font='Helvetica-Bold' if bold else 'Helvetica'
 doc.setFont(font,size);doc.setFillColor(col)
 for l in simpleSplit(t.replace("R$ ","R$~"),font,size,505):
  doc.drawString(45,y,l.replace("~"," "));y-=size*1.32
 y-=gap
def sub(t):line(t,15,True,'#007463',5)
line('GUSTAVO LAZZAROTTO    /    PROJETO INDEPENDENTE    /    24 DE DEZEMBRO DE 2026',10,True,'#007463',18)
line('Brasília | Preservar a oferta da GOL',24,True)
line('Autorizar apenas a validação de Maceió e Cuiabá para uma ida e volta de até 6,5 horas semanais em abril–junho de 2027. Não reservar a aeronave, vender lugares ou retirar voos. Manter Recife e os demais mercados.',14)
sub('Maceió supera a meta por pouco')
line(f'Em 12 idas e voltas, Maceió geraria R$ {n(x.total)} de receita nova. Com custo simulado de R$ 600 mil por rota, a contribuição seria R$ {n(x.saldo)}, contra R$ {n(u.saldo)} em Cuiabá e R$ {n(v.saldo)} em Recife. A vantagem de R$ {n(x.liquido)} vale 11,1% da receita. [1]')
line(f'Para preservar 10% após oportunidade, custo e alternativa perdida podem somar R$ {teto(x.limite)}. Descontada Cuiabá, o teto próprio cai a R$ {teto(x.teto_proprio)} por pacote, até R$ {teto(x.teto_proprio/24)} por voo ou R$ {teto(x.teto_proprio/24,0)} em reais inteiros. A folga é de apenas R$ {teto(x.folga)}. A 70% de ocupação só em Maceió, nenhuma rota passa. [1]')
line('Maceió precisa de 47,75% de ocupação para cobrir custos próprios, 53,051% para margem isolada de 10% e 79,031% para atingir a meta após oportunidade. A 79% ainda faltam cerca de R$ 350,50. [1]')
line(f'Se o calendário impedir Maceió, validar Cuiabá. Frente a Recife, a folga seria de R$ {teto(sem)} na base. Com Maceió disponível, elevar a migração de 35% a 36% só nessa rota já elimina sua folga. [1]')
sub('O tempo livre só vale se houver outro uso')
line('Maceió lidera em contribuição por hora com giros, R$ 5.715 contra R$ 5.445 em Cuiabá. O teto de custo por hora antes da oportunidade é de R$ 12.758 e R$ 14.907, respectivamente. As 16,96 horas que Cuiabá libera frente a Maceió precisariam render R$ 6.575 por hora para empatar. A base atribui zero à sobra. A R$ 647/h ninguém passa. [2]')
sub('O que validar até 31 de janeiro')
line('Assumimos 180 lugares, ocupação de 80%, migração de 35% e receita por embarque novo igual à metade da tarifa de venda do itinerário. O volume de 2.246 embarques adicionais por rota exige comprovar procura e reservas líquidas nos voos atuais, além da receita deslocada. Em abril–junho de 2026 a GOL ocupou 82,7% em Maceió e 88,6% em Cuiabá. [1, 2]')
line('Confirmar custos, conexões, blocos e giros por sentido. Se houver aprovação posterior, limitar cada lote a quatro semanas. Fixar antes da venda o prazo mínimo pela curva de reservas e garanti-lo para todos os lotes. Rever nas semanas 4 e 8 de vendas e exigir margem após oportunidade de ao menos 10%. Na dúvida, parar e honrar reservas. Só ampliar após 12 semanas acima da meta em cada sentido.')
line('[1] economia.parquet, R$ de nov/26. [2] triagem e economia. Fontes ANAC e IBGE via BCB. Estudo independente sem vínculo com a empresa ou acesso interno.',10,False,'#456478')
assert y>5
doc.save()
