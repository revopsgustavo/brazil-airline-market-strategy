# Critérios e dicionário
Em cobertura, TAM, GLO e AZU tiveram respectivamente 38,93, 30,43 e 28,96 milhões de passageiros pagos domésticos em 2025. As três têm quatro DCAs. GLO combina escala intermediária, operação em Brasília e presença de venda em todos os meses operados por par. A decisão é local, com uma única rotação semanal disponível em Brasília.

## Triagem anterior à comparação financeira
mensal contém pax pagos de mercado, seats assentos, n decolagens, h horas voadas. Prefixo g para GLO. sentidos mantém a e b direcionais. vendas contém q comercializado. Em jan_nov e trimestre (abril–junho), lf = gpax/gseats, share = gpax/pax, hhi = média dos índices mensais de concentração (soma das participações ao quadrado em passageiros por operadora). growth compara pax de anos consecutivos completos na janela. v e vr somam preço vezes q nominal e corrigido. nom e fare dividem por q total.

Em triagem há 43 mercados de 2026, 12 sem operação GLO. Entre estes, Campo Grande lidera com 57.215 pagos no segundo trimestre, abaixo dos 86.400 exigidos para diluir 4.320 novos assentos em até 5%. Não imputar ocupação para entrar. Nos existentes exigir também crescimento positivo e ocupação GLO de pelo menos 85% em janeiro–novembro. Quatro passam. Exigir duas vezes a média gh/gn mais dois giros assumidos de 36 minutos em até 6,5 horas semanais. João Pessoa excede em 32 segundos. Verificar blocos, horários, slots e tripulação reais. Sem avião livre, reavaliar o custo de retirada, inclusive conexões em Congonhas.

Maceió caiu de 300 mil pagos em 2022 para 227 mil em 2023, recuperou 306 mil em 2025 e chegou a 386 mil em 2026 nas janelas comparáveis. De 2025 para 2026 os voos GLO subiram de 754 a 1.038 e a participação de 38,9% a 42,8%. HHI recuou de 0,526 a 0,514. Oferta pode explicar parte do ganho. O preço médio passou de R$ 796 para R$ 881 nominais e de R$ 843 para R$ 895 reais. Cuiabá subiu de R$ 753 a R$ 781 nominais mas caiu de R$ 798 para R$ 796 reais. Mix de itinerários pode mudar. Em Maceió, ocupação trimestral de 82,7% e pressão de 5,36% se a janela de 91 dias for ajustada linearmente para 84 dias invalidariam os cortes aplicados apenas a essas datas. Conferir feriados e reservas por sentido antes de comprometer capacidade.

## Forecast
Previsão de pagos do mercado, não de passageiros incrementais. Cortes em novembro de 2023–25 para abril–junho seguintes (5–7 meses). Repetição do mês do ano anterior versus multiplicação pelo crescimento dos seis últimos meses sobre os mesmos seis anteriores. Erro = previsão menos observado. Nove observações por rota. MAE e viés em passageiros mensais, em forecast e provas/dados.log.

|Rota|Sazonal MAE / viés|Tendência MAE / viés|Menor MAE, total previsto 2T27|
|---|---:|---:|---:|
|Maceió|3943 / −3943|3784 / −1895|Tendência 113638|
|Cuiabá|4784 / −3876|6007 / −2930|Sazonal 112628|
|Recife|6968 / −3910|11085 / +4866|Sazonal 184790|

Amostra pequena usada na escolha, sem teste independente posterior. Mantemos o sazonal em empate. O erro supera o incremento mensal simulado de 749, razão para não assumir captura ou ajustar modelo mais complexo.

## Economia simulada em reais de novembro de 2026
economia considera 12 semanas, dois sentidos, 180 assentos por voo. Hipóteses baixa, base e alta combinam ocupação de 65/80/88%, canibalização de 50/35/20% e aproveitamento de 35/50/65% do preço real de venda. Este último é uma hipótese de valor líquido por etapa, sem conversão observada do itinerário. novos = embarques vezes fração não canibalizada. receita = novos vezes unit. total = 24 receitas. Custo incremental ilustrativo de R$ 25 mil por etapa, sem rateio corporativo. Exigir orçamento com combustível, tripulação, manutenção, aeroportos e despesas variáveis antes de aprovar.

saldo = total menos custo. saldo_h divide pelas horas com giros. por_h é teto isolado de 90% da receita por hora. Maceió lidera o saldo por hora e Cuiabá o teto isolado. credito só existe com aplicação comprovada das horas restantes de 78. oportunidade = melhor saldo mais crédito entre outras alternativas, no mínimo zero. liquido = saldo + crédito menos oportunidade. teto_proprio = 90% do total + crédito menos oportunidade. folga deduz custo próprio. Exigir folga não negativa e receita positiva. lf_zero divide custo pela receita em lotação plena, lf_isolada também exige margem de 10%, lf_meta soma oportunidade ao custo e desconta crédito antes de dividir por 90% da receita plena.

Se Maceió ficar indisponível e Cuiabá render R$ 300 por novo passageiro, Recife vence por R$ 18.119 e falha na margem. Sob custos iguais e sem crédito, Recife passa até R$ 277,25 em Cuiabá, Cuiabá a partir de R$ 342,30. Não excluir concorrente apenas por falhar na meta. Se futuramente aprovado, limitar vendas a quatro semanas por lote, revisar nas semanas 4 e 8 com antecedência comercial suficiente e interromper novas vendas em caso de dúvida, honrando reservas. Só ampliar após 12 semanas com margem após oportunidade de pelo menos 10% por sentido.

## Calendário comercial e sensibilidades da RC5
Fixar antes da primeira venda o mínimo de dias entre abertura e partida pela curva de reservas de horários comparáveis, com validação comercial por sentido. Até existir essa evidência, manter fechado. Para cada lote exigir que a data de abertura mais o prazo mínimo não ultrapasse a primeira partida. Rever no fim das semanas 4 e 8 contadas da abertura comercial, antes dos lotes seguintes. Ajustar comparáveis por feriados, concorrência e antecedência. Medir a contribuição líquida de todos os voos afetados. Se faltar prazo ou margem, suspender novas vendas e honrar compromissos.

No slide 7 varia apenas a ocupação de Maceió. Margem = (receita menos custo próprio e oportunidade) / receita. A 79%, 9,96% não atingem 10%. Com 36% de migração só em Maceió a meta também falha. Cenários conjuntos em economia mantêm o cenário baixo sem vencedor e o alto com Maceió. Uma rota fraca ainda tem valor alternativo. Só uma restrição comprovada exclui Maceió da comparação e deixa Cuiabá com R$ 112.421,72 de folga na base frente a Recife.
