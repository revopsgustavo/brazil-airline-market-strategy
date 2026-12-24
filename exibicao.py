from decimal import Decimal, ROUND_CEILING, ROUND_FLOOR
def maximo(valor, casas=2):
 return Decimal(str(valor)).quantize(Decimal(1).scaleb(-casas),rounding=ROUND_FLOOR)
def teto(valor,casas=2):
 return f'{maximo(valor,casas):,.{casas}f}'.translate(str.maketrans(',.','.,'))
def minimo(fracao):
 return str((Decimal(str(fracao))*100).quantize(Decimal('0.001'),rounding=ROUND_CEILING)).replace('.',',')+'%'
