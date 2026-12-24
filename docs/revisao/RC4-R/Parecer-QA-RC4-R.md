> Parecer sobre a RC4-R. Transcrição com omissões sinalizadas. SHA-256 do original privado `7c939f87128c84797832192815ea3ecde40d896e3ed9f937c6fe111f8c32aea7`.

# Parecer independente de QA • RC4-R

**Aprovado com ressalva de severidade média para publicação do pacote exato. Sem bloqueio material.** A ressalva afeta a recuperação de cache em uma falha simulada. O manifesto impediu o processamento do insumo inválido. Esta avaliação é nova e independente, sem transferência do veredito anterior.

Commit `4f6c450783f6cbe695af0d203de590bd9cdeab26` • árvore `0d282d4d8206568b272dac80de41641ce921f427` • corte de dados em 24/12/2026.

## Decisão verificada

Para a capacidade da GOL em Brasília, preservar a oferta e validar Maceió e Cuiabá até 31/01/2027. Manter Recife e demais rotas. Os testes sustentam a decisão de não reservar, vender, cortar ou ampliar permanentemente agora. A análise não cobre uma otimização de toda a malha brasileira nem comprova custos internos ou captura de demanda.

Recalculei nove cenários a partir dos agregados e das hipóteses, sem chamar a função de decisão para gerar os resultados esperados. Para cada rota, receita = 4.320 lugares × ocupação × fração incremental × fração líquida × tarifa real ponderada. Oportunidade = melhor contribuição positiva das demais alternativas. Conferi receita, contribuição por hora, teto isolado por hora, três ocupações mínimas e folga com tolerância absoluta de R$ 0,0000001 para valores monetários.

Na base, Maceió gera R$ 1.005.338 e supera Cuiabá em R$ 111.493 de contribuição. Maceió lidera a contribuição própria por hora com giros, R$ 5.715 ante R$ 5.445. O teto após oportunidade é R$ 610.959,55 e a folga R$ 10.959,55. Ocupações mínimas de 47,75% para cobrir custos, 53,051% para margem isolada e 79,031% após oportunidade. Os tetos são truncados para baixo e os mínimos exibidos de forma conservadora.

| Teste no simulador | Resultado observado |
|---|---|
| Custo de R$ 25.456 por voo | Validar Maceió, folga exibida de R$ 15,55 |
| Custo de R$ 25.457 por voo | Preservar, falta exibida de R$ 8,45 |
| Ocupação de 79% ou 70% em Maceió | Preservar, a 79% faltam R$ 350,50 |
| Crédito comum de R$ 646/h ou R$ 647/h | Validar Maceió a 646, preservar a 647 |
| Seleção vazia | Mensagem explícita, sem exceção |
| Canibalização de 100% sem alternativas | Preservar, sem divisão indevida |

O teto exibido é R$ 25.456 em reais inteiros e R$ 25.456,64 com centavos. A fronteira de aprovação foi corrigida. Painel, slides editáveis, PDF e resumo concordam nos indicadores comuns.

## Reprodução e evidências

1. Clone exclusivo de malha-publica-rc4r, checkout destacado do commit acima, status limpo antes e depois, git fsck sem achados. Linux, Python 3.12.16, venv nova, pip install -r requirements.txt e pip check sem conflito. Os 17 itens de provas/arquivos.sha256 passaram.
2. Duas chamadas de ./run.sh compacto e uma de ./run.sh dados em exportação separada inicialmente sem raw. O modo integral obteve IPCA, operações, contábeis e cinco ZIP pela rede. As tentativas automáticas superaram respostas inválidas em 2025 e 2026. Conferi individualmente os 59 CSV internos contra manifest.json. O SHA-256 da listagem produzida por sha256sum dados/* foi idêntico no clone inicial e nas três execuções, com 11 arquivos em cada uma.
   
   `13e628c8fbff794d83615c02a2e88c651b1639b2c13024bf826f4a6bc95d7b9b`
3. Em cópias separadas rodei Chromium com STREAMLIT_SERVER_PORT=8872 e CHROME=/tmp/chromium via bash ui.sh, Streamlit AppTest independente, regressao.py, teste_painel.py, audit.py e teste_distribuicao.py também com --local. A captura reproduzida tem 1380 × 1630 e difere apenas dentro de uma área de 2 × 2 pixels. O servidor foi encerrado.
4. PDF com 11 páginas, resumo com uma, nenhum anexo. PPTX íntegro, 11 notas e três planilhas de gráficos. bash render.sh regenerou o deck e o texto extraído do novo PDF coincidiu página a página. Links locais presentes e os seis links de fontes.md consultados responderam HTTP 200. Não testei PowerPoint nativo. A regeneração do deck depende do runtime de autoria.
5. Em cópia descartável modifiquei novembro de 2026 em SBMO no mensal.parquet. Sete casos, um por vez, duplicaram a linha, excluíram o mês, reduziram q a 25%, anularam q, zeraram gseats, retiraram pax ou injetaram infinito. Cada ./run.sh compacto retornou 1 por divergência do insumo antes de mudar os demais Parquet. Isso prova a proteção do corte pelos hashes, sem garantir detecção semântica de qualquer mudança futura com novos hashes. Nenhum infinito nos 11 Parquet reais.
6. Arquivos públicos limitados a 52 itens em um commit raiz. Sem brutos pesados, histórico Git anterior ou credenciais detectadas por padrões. Busca automática incluiu textos, Parquet, PDFs, XML do PPTX, planilhas internas e OCR da captura. Não consultei pareceres de terceiros. Não houve publicação ou alteração da candidata.

## Ressalva média • recuperação de download

Em fetch.get, simulei uma exceção depois de receber três bytes. O coletor fez três tentativas, levantou RuntimeError e não promoveu o temporário. Em outro teste, a resposta simulada anunciou Content-Length de 500 bytes mas encerrou normalmente após três, sem exceção. O coletor aceitou os três bytes, gravou o próprio hash em ops.meta e, na chamada seguinte, reutilizou o arquivo sem requisição. Com os demais insumos válidos, build.py interrompeu na linha 40 com AssertionError para ops. Não houve aprovação silenciosa de indicadores. O segundo teste simula um encerramento não sinalizado pela camada HTTP, sem evidência dessa ocorrência na coleta real.

**Reteste recomendado.** Validar o hash congelado dos arquivos simples antes de promover o temporário e ao consultar o cache. Para conteúdo sem compressão, conferir o tamanho declarado quando disponível. Repetir os dois testes e exigir que uma resposta válida posterior recupere automaticamente o cache inválido. Até lá, uma cópia separada sem cache evita o reaproveitamento.

## Distribuição e limites

Não localizei valores monetários mensais de venda, série ou fatores mensais explícitos. Existem 15 pares de somas nominais e reais por janela de janeiro a novembro, três por ano. Com quantidades como pesos aproximados, o sistema fica indeterminado. Em teste mais forte usei os próprios nominais mensais externos recém-baixados e confirmei as somas reais com tolerância de R$ 0,000001. O posto foi 3/11 em 2022–25 e 4/11 em 2026 incluindo a base conhecida. Testei a retirada de cada coluna. Só novembro de 2026 já normalizado ficou identificado, com 39 graus de liberdade no conjunto. Não demonstrada recuperação da série. Não é garantia contra dados auxiliares arbitrários, inferência discreta ou segredos fora dos padrões buscados. Este parecer não certifica licenças nem substitui autorização de publicação.

[Apêndice de reprodução ou localização de evidências preservado em privado.]
