> Parecer sobre a RC4-R. Transcrição com omissões sinalizadas. SHA-256 do original privado `a333a8fa62dfc6b9f607fd1bd595a76157fb00c18da665d03ae9acf07f6fd865`.

# Parecer executivo independente | RC4-R
## GOL em Brasília • Gustavo Lazzarotto

**Aprovado com ressalvas para publicação do case neste pacote. Nenhum bloqueio material executivo.** Como diretor, autorizaria validar Maceió e Cuiabá até 31/01/2027, mantendo a oferta, inclusive Recife e Congonhas. Sem reserva exclusiva, venda, expansão permanente ou corte. Esta avaliação não autoriza investimento nem publicação externa por conta própria.

Commit 4f6c450783f6cbe695af0d203de590bd9cdeab26  
Árvore 0d282d4d8206568b272dac80de41641ce921f427

Nova revisão de clone individual com checkout destacado e limpo. Nenhuma conclusão herdada de outra versão. Não consultei pareceres de terceiros. O parecer refere-se à decisão local em Brasília, com uma aeronave e uma janela semanal disponíveis. Não sustenta um ranking nacional de oportunidades.

## Primeira leitura, somente apresentação

A capa pede preservação e validação. A página 2 dá o motivo e o teto. Maceió lidera o cenário para abril–junho de 2027. A melhor alternativa sacrificada é Cuiabá, contribuição estimada de R$ 293.845. A companhia dispõe de até 6,5 horas semanais durante 12 semanas. São 24 etapas, 180 lugares por etapa e 4.320 lugares adicionais. Maceió ocupa cerca de 71 das 78 horas e Cuiabá, 54. O recurso em horas só aparece na terceira página.

Com margem de 10% após oportunidade, Maceió admite R$ 610.959,55 de custo próprio. O custo simulado de R$ 600 mil deixa R$ 10.959,55 utilizáveis acima da meta. A 79% de ocupação falta margem. Sem confirmação de receita, custo e procura, manter. Se uma indisponibilidade excluir Maceió, recalcular Cuiabá contra Recife.

Minhas perguntas para a reunião seriam quanto sobra líquido por sentido depois de conexões e descontos, se o novo horário rouba passageiros dos atuais, e se há uso comprovável para as horas livres. A proposta de vender em lotes exige confirmar antecedência suficiente antes do primeiro lote.

## Contraprova e decisão

**O argumento mais forte contra Maceió é a combinação de calendário e captura.** Em abril–junho de 2026 a GOL ocupou 82,7% em Maceió e 88,6% em Cuiabá. O filtro de 85% usa janeiro–novembro. Aplicar o filtro à temporada eliminaria Maceió. O aumento de 4.320 lugares representa 4,95% do mercado trimestral. Em 84 dias de procura uniforme seriam 5,36%, acima de 5%. A linearização não prevê o comportamento do dia escolhido. O corte exploratório não basta para declarar inviabilidade operacional. Se a indisponibilidade for confirmada, Cuiabá passa contra Recife com R$ 112.421,72 de folga. Se Maceió continuar disponível e sua ocupação cair a 70%, Cuiabá lidera o saldo, mas nenhuma opção passa. Essas duas situações pedem decisões distintas.

A tarifa de itinerário não mede receita marginal de uma etapa. Usar metade é hipótese. Com 80% de ocupação, elevar a migração de 35% para 36% apenas em Maceió reduz sua receita em cerca de R$ 15,5 mil e consome mais que a folga após margem. O volume vendido não corresponde ao universo de embarques. A expansão dos voos da GOL em Maceió de 754 para 1.038 entre jan–nov/25 e jan–nov/26 também impede atribuir toda a evolução à demanda espontânea. Antes de vender, comparar reservas líquidas e contribuição de todos os voos afetados por dia, sentido e antecedência, com ajustes para feriados e concorrência. Verificar orçamento evitável e giros. Sem avião livre, incluir a contribuição perdida da rotação substituída e os riscos de slots e conexões.

## Conferência financeira independente

Recalculei receita a partir do valor real vendido por janela dividido pela quantidade e multiplicado por 4.320, ocupação, parcela não migrada e fator líquido. Para cada rota, descontei o melhor saldo alternativo disponível, inclusive crédito residual comprovado, com piso zero. Comparei as folgas com policy.py e os nove registros de economia. Nenhuma divergência. A política exige vantagem de 10% da receita sobre a alternativa. É uma escolha gerencial exigente, sem estimativa de custo de capital.

| Cenário base | Receita | Saldo próprio | Saldo/h com giros | Teto isolado/h em reais inteiros |
|---|---:|---:|---:|---:|
| Maceió | 1.005.338 | 405.338 | 5.715 | 12.758 |
| Cuiabá | 893.845 | 293.845 | 5.445 | 14.907 |
| Recife | 692.039 | 92.039 | 1.203 | 8.143 |

Valores em reais de novembro de 2026. Tetos inteiros truncados. Saldo/h desconta custo próprio. Teto isolado/h usa 90% da receita antes da oportunidade. As páginas 5–6 distinguem corretamente os dois rankings. A nota 5 também distingue o empate simples.

- **Páginas 1–2.** Limite combinado R$ 904.804,49. Com a alternativa sem arredondar, o teto próprio calculado é R$ 610.959,558588. R$ 25.456,64 por etapa deixam R$ 0,1986. R$ 25.456,65 deixam déficit de R$ 0,0414. Em reais inteiros passam R$ 25.456 e falham R$ 25.457. A precisão é útil como teste do motor. O orçamento ainda não foi cotado.
- **Página 5.** A R$ 646 por hora livre, Maceió passa por R$ 5,19. A R$ 647, falha por R$ 11,77. Ninguém passa no empate próximo de R$ 6.575. A R$ 12 mil/h, Cuiabá passa por R$ 2.609. O crédito só vale se as sobras fragmentadas realmente tiverem esse uso.
- **Página 7.** Equilíbrio próprio de 47,74512%, margem isolada a 53,05013% e margem com alternativa a 79,03099%. Os mínimos apresentados de 47,75%, 53,051% e 79,031% são conservadores. A 79% faltam R$ 350,50. Em baixa conjunta nenhuma opção passa. Em alta conjunta a folga de Maceió é de R$ 19.288,82.
- **Página 8.** Sem Maceió, Recife passa a R$ 277,25 por novo em Cuiabá e falha a R$ 277,26. A R$ 300, Recife lidera por R$ 18.119 e ainda falta R$ 51.085 para sua meta. Cuiabá falha a R$ 342,29 e passa a R$ 342,30.
- **Páginas 3, 10 e 11.** Reagreguei operações e tempos. João Pessoa excede em 31,87 segundos e Recife tem só 7,6 minutos de folga. Repeti os nove alvos por rota com cortes em novembro, sazonal e tendência de jun–nov contra igual período anterior. Os menores erros absolutos médios foram 3.784, 4.784 e 6.968 para Maceió, Cuiabá e Recife, com projeções de 113.638, 112.628 e 184.790. Os próprios nove erros escolhem o modelo. O ganho de 159 passageiros de erro em Maceió não comprova captura dos 749 novos mensais. A DCA de 2025 mostra 9,434% na linha 11 sobre a 5, corretamente separada da política de margem.

## Qualidade visual e ressalvas

Inspecionei todas as páginas. Converti o PPTX por LibreOffice Impress em pasta separada e rasterizei os dois PDFs por Poppler com lado maior de 1.100 pixels. A diferença de pixels foi nula em 11 de 11 pares. Proporção 16:9, contraste forte, títulos legíveis, sem cortes ou sobreposições observados. Há notas de defesa específicas nas 11 páginas. O resumo ocupa uma página. README, resumo, imagem do painel e código de exibição repetem a recomendação e os limites. Nove slides principais são viáveis em dez minutos com leitura prévia e dois apêndices para dúvidas.

1. **Média, não bloqueante, páginas 3–4.** “Três destinos cabem” vale após a triagem. Explicitar que o crescimento é de passageiros do mercado e o piso de ocupação é da GOL. Mostrar o resultado sem Maceió na página 4 distingue impedimento real de piora econômica. A ressalva dos 84 dias já está visível.
2. **Baixa, páginas 1–2 e 7.** A decisão é clara. Anteciparia “uma rotação semanal de até 6,5 h” na abertura e substituiria parte dos centavos em fala pela perda da meta com um ponto percentual de ocupação. A página 7 contrapõe um choque isolado a um gráfico com choques combinados. A legenda esclarece a diferença, mas uma linha de margem por ocupação mostraria melhor a fronteira.
3. **Baixa, legibilidade.** Rodapés e escalas pequenas em projeção distante. No resumo, alguns símbolos monetários terminam uma linha antes do número. Não há perda de conteúdo. A página 9 condiciona os lotes de quatro semanas a revisões nas semanas 4 e 8. Fixar antecedência mínima antes de qualquer venda evitaria testar um horário sem janela comercial adequada.

## Evidência e limites

O pacote local estava disponível. Conferi os seis hashes de insumos do manifesto interno e os arquivos de entrega. Não validei o checkpoint externo de forma independente, não baixei novamente os brutos e não testei o PowerPoint nativo. A leitura do painel foi da captura e do código, sem navegação interativa. Não houve revisão jurídica ou auditoria de origem neste papel. Nenhuma alteração ou publicação da candidata.

SHA-256 da apresentação PDF  
c1e5470aa832d43bd3b6b4bb8f46daf3da25e2a5046b64cabc68ebb327ca739d

SHA-256 da apresentação editável  
51140d78f9600134f95b5ac683260c24edd72771ed879deabdbc27a829068f94

SHA-256 do resumo  
27e29c2e353817bfa2c196a8ce6e1c6334bb6683348527f6da7933d8cee0688e

[Apêndice de reprodução ou localização de evidências preservado em privado.]
