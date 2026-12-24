# Matriz de retestes do autor • RC4-R
Os registros abaixo reconstituem os achados conhecidos. Os originais e suas evidências externas não foram localizados. Nenhuma aprovação foi transferida.

|Origem e achado|Correção e material|Verificação do autor|
|---|---|---|
|RC1 FP&A e diretoria, corte de 350 mil altera escolha e duração de João Pessoa|Pressão por trimestre e duração sem arredondamento em triagem e slides 3–4|test.py passou, três finalistas e excesso de 32 segundos|
|RC1 diretoria, alternativa sacrificada e venda prematura|policy.py, resumo e painel com oportunidade e preservação|test.py passou, Recife pode liderar sem atingir meta|
|RC1 QA, infinito, adulteração e download incompleto|Hashes, entradas finitas, três tentativas e falha explícita|regressao.py passou em cópia temporária|
|RC1 QA, quatro infinitos e seis anos descontínuos|agregados.py exige janelas consecutivas completas e denominador positivo|test.py passou em ambas as janelas|
|RC2 FP&A e QA, fatores recuperáveis|Valores monetários de tarifa condensados em 15 linhas|teste_distribuicao.py --local passou. Mesmo dando os pesos mensais nominais, posto 16 com base conhecida para 55 incógnitas. Teste de não unicidade linear contínua, sem garantia contra outras bases externas ou inferência discreta|
|RC2 diretoria, contribuição por hora e meta confundidas|Slides 5–7, resumo e painel distinguem três ocupações, teto e saldo|test.py passou, Maceió lidera saldo/h|
|RC3 precisão de limites|exibicao.py aplica piso para máximos, teto para mínimos|test.py e teste_painel.py passaram, R$ 25.456 aceito e R$ 25.457 rejeitado. Centavos 64 e 65 testados no motor|
|Recuperação após reconexão|Novo código, manifesto, docs, tabelas derivadas, gráficos, PDF e captura|Seis insumos com hashes anteriores, demais objetos requerem nova revisão completa|

Revisar novamente finanças e dados de origem, integridade e distribuição, e decisão executiva. Para validar o pacote exato use os hashes externos do checkpoint e provas/arquivos.sha256 antes de executar o painel automatizado.
