> Parecer sobre a RC4-R. Transcrição com omissões sinalizadas. SHA-256 do original privado `934289659fd516c656149009c494f83e7d554a6fce14da8bce9b3faa2201990d`.

# RC4-R | Auditoria independente de dados e FP&A

**Aprovado com ressalvas para publicação do pacote exato. Nenhum bloqueio material identificado.** A decisão defensável é manter a oferta e validar Maceió e Cuiabá em paralelo para abril–junho de 2027. Recife permanece. Não há evidência para vender, assumir compromisso permanente, retirar voos de Congonhas ou escolher uma expansão nacional. O estudo trata de uma rotação semanal da GLO em Brasília. A viabilidade de Maceió é sensível à janela, ao mix e ao custo.

Commit `4f6c450783f6cbe695af0d203de590bd9cdeab26` · árvore `0d282d4d8206568b272dac80de41641ce921f427`. Nova revisão integral, sem transferência de aprovação. Clone isolado em [caminho privado omitido], HEAD destacado, um commit raiz, 52 arquivos rastreados, nenhum objeto inalcançável no fsck. Nenhuma consulta a parecer alheio ou alteração da candidata. Resultado válido apenas para a árvore identificada.

## Evidência de integridade e reprodução

Validei os seis hashes de insumos e a lista provas/arquivos.sha256. Li diretamente os brutos locais recuperados de malha-recuperada/raw e conferi bytes e SHA-256 dos 70 itens do manifesto, inclusive 59 membros CSV. Com ambiente novo instalado de requirements.txt, usei uma cópia por git archive para rodar o modo compacto e em seguida o integral com cópias dos brutos e metadados. Os 11 Parquet bateram byte a byte com o clone nos dois modos. Não testei nova coleta pela internet ou versões retroativas das bases.

Fiz leitura CSV independente, sem intermediários do projeto, usando os sete campos finais das tarifas para acomodar o índice adicional de abril/22. Conferi as 3.876 chaves mensais, triagem dos 43 mercados, 15 janelas tarifárias, nove combinações de cenário e rota, previsão e limites. Comparei com as tabelas, slides, resumo e painel. O quadro usa o valor das tabelas à precisão indicada, salvo as três linhas de limites exibidos, em que apliquei o mesmo piso conservador ao valor independente. Diferença calculada à precisão indicada.

| Medida | Publicado | Recalculado | Diferença | Tolerância | Impacto |
|---|---:|---:|---:|---:|---|
| Pagos domésticos regulares, todas as operadoras, 2025 |98.502.124|98.502.124|0|0|escala preservada|
| SBBR–SBMO, pagos jan–nov/26 |386.236|386.236|0|0|crescimento confirmado|
| SBBR–SBMO, pagos abr–jun/26 |87.308|87.308|0|0|passa por 908 pagos|
| Vendas GLO jan–nov/26 SBMO |18.615|18.615|0|0|mix requer validação|
| Tarifa nominal R$ |880,53|880,53|0,00|0,01|base correta|
| Tarifa real nov/26 R$ |895,07|895,07|0,00|0,01|ranking mantido|
| DCA GLO 2025 linha 11 R$ |2.077.263.908,16|2.077.263.908,16|0,00|0,01|somente corporativo|
| Receita nova base Maceió R$ |1.005.338,32|1.005.338,32|0,00|0,01|maior saldo|
| Oportunidade R$ |293.844,93|293.844,93|0,00|0,01|Cuiabá|
| Teto próprio exibido R$ |610.959,55|610.959,55|0,00|0,01|passa no limite|
| Teto por voo exibido R$ |25.456,64|25.456,64|0,00|0,01|centavo seguinte falha|
| Folga exibida R$ |10.959,55|10.959,55|0,00|0,01|frágil|

Os cálculos de tarifa e cenário antes da exibição ficaram dentro de R$ 0,000001. A regra para limites não tolera arredondar um teto para cima ou um mínimo para baixo.

## Dados e decisão

Etapas domésticas regulares com lugares e decolagens positivos. Somei ida e volta uma vez cada, inclusive conexões. Doze meses em cada ano de 2022–25 e onze em 2026, sem anualização. Em 2026, 92.777.705 pagos nacionais até novembro. Maceió teve 165.327 pagos GLO para 190.985 lugares em 1.038 etapas, 521 de ida. Venda por itinerário e comercializadora pode anteceder a etapa, ter conexão ou outra operadora. Das 3.785 chaves de venda, 2.148 coincidem com operações e 1.637 são somente vendas, com 197.376 lugares. As 91 somente operacionais somam 378.538 pagos. As 1.653 chaves GLO têm venda. Sem multiplicar tarifas por embarques históricos como receita realizada.

Ponderei cada preço pela quantidade vendida e pelo produto das variações mensais em fatores unitários do IPCA SGS 433 posteriores à venda até novembro/26. Dividi pela soma de quantidades. Maceió passou de 28.059 vendas e R$ 843,03 reais em jan–nov/25 para 18.615 e R$ 895,07. Cuiabá e Recife em 2026 tiveram R$ 795,80 e R$ 616,13 reais. Queda de vendas e diferença entre universos limitam inferência.

DCA de 2022–25, sem misturar DCT, saldos iniciais ou comparativos. GLO em 2025, reais nominais, receita 22.018.405.806,93 menos custo 16.050.962.720,98 menos despesas 3.927.605.094,92 mais equivalência 37.425.917,13 fecha a linha 11. Margem de 9,4342% antes do financeiro, sem rateio por rota ou derivação da meta.

Quatro pares passaram em volume trimestral, crescimento e ocupação de onze meses. João Pessoa demanda 6,50885 horas e excede o limite em 31,87 s. Cuiabá, Maceió e Recife usam 4,497, 5,910 e 6,373 h com dois giros de 36 min. Em Maceió a pressão de 4.320 lugares passa de 4,948% para 5,360% ao ajustar linearmente 91 para 84 dias. Ocupação trimestral de 42.450/51.329 = 82,70%. Aplicar 5% estritamente às 12 semanas ou 85% ao trimestre excluiria Maceió. Validar datas, giros, reservas, slots e contribuição perdida antes de mover a oferta.

## Fronteiras financeiras

Cada alternativa tem 24 etapas × 180 assentos × 80% × 65% = 2.246,4 novos embarques, a metade da tarifa real. Com custo ilustrativo de R$ 600 mil, sobram R$ 405.338,32 em Maceió, R$ 293.844,93 em Cuiabá e R$ 92.038,72 em Recife. Sacrificar só a melhor alternativa uma vez deixa R$ 111.493,39. Teto de 90% da receita menos oportunidade = R$ 610.959,558588. Por etapa R$ 25.456,648275. O piso do pacote não precisa coincidir com 24 pisos individuais. Folga com R$ 25.456,64 por voo de R$ 0,198588 e com R$ 25.456,65 de menos R$ 0,041412. Em reais inteiros, R$ 25.456 passa e R$ 25.457 falha.

Custos próprios divididos pela receita plena exigem 47,745121% de ocupação. Com margem isolada de 10%, 53,050135%. Com Cuiabá disponível, 79,030990%. Os mínimos publicados de 47,75%, 53,051% e 79,031% são conservadores. A 79% faltam R$ 350,50, a 70% ninguém passa. Maceió rende R$ 5.715,41/h contra R$ 5.445,30/h, mas os tetos isolados por hora são R$ 12.758,06 e R$ 14.907,63 respectivamente. Cenário baixo sem vencedor, alto favorece Maceió.

Com crédito uniforme de R$ 646/h Maceió ainda passa, a R$ 647/h e R$ 6.575/h ninguém passa, a R$ 12 mil/h passa Cuiabá. Sem Maceió, Recife passa até R$ 277,25 por novo em Cuiabá, ambas falham entre R$ 277,26 e R$ 342,29 e Cuiabá passa a R$ 342,30. AppTest reproduziu as viradas de custo inteiro, 79%, 70%, R$ 647/h e R$ 12 mil/h. A regra de oportunidade não retira uma rival apenas por falhar na meta.

## Previsão, distribuição e ressalvas

Nove alvos por rota, cortes até novembro anterior, sazonal contra crescimento de junho–novembro sobre os mesmos meses do ano precedente. MAE sazonal/tendência de 3.942,56/3.784,34 em Maceió, 4.783,67/6.006,90 em Cuiabá e 6.968/11.084,62 em Recife. Projeções de 113.638,47, 112.628 e 184.790 pagos no trimestre. Sem uso de meses futuros no ajuste. Seleção retrospectiva, revisões e amostra pequena limitam extrapolação. O erro supera os 749 novos mensais e não comprova captura.

Não identifiquei série IPCA explícita ou diretamente recuperável. Verifiquei as 15 janelas de janeiro a novembro e o posto das matrizes construídas com pesos nominais externos dos próprios brutos. Há três restrições por ano para onze fatores e uma condição adicional em novembro/26. Confirmei 39 graus livres contínuos e perturbações que preservam as somas. Apenas o mês-base fica fixado. O teste complementar de distribuição passou em documentos, PPTX, planilhas, OCR e Parquet. Sem garantia para inferência discreta ou fontes auxiliares. A licença específica SGS 433 segue sem confirmação. Atribuição em fontes.md. Não estender este parecer a brutos, diretórios de trabalho, versões anteriores ou redistribuição da série.

**Ressalva moderada para investimento, sem bloqueio editorial.** Os R$ 25 mil por etapa, migração de 35%, captura líquida de 50% e simetria não têm comprovação interna. Isoladamente, a meta admite migração de até cerca de 35,787% ou exige captura de cerca de 49,394%. A validação sem reserva é proporcional à evidência. O teste não certifica a viabilidade operacional, o direito de uso de fontes externas ou a execução em todo ambiente.

[Apêndice de reprodução ou localização de evidências preservado em privado.]
