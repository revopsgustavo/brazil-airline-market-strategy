# Brasília • preservar a oferta da GOL
**Validar Maceió e Cuiabá até 31/01/2027.** Manter Recife e as demais rotas. Sem reserva exclusiva, venda, corte ou investimento autorizado. Uma ida e volta por semana, até 6,5 horas com giros. Decisão em 24/12/2026 para abril a junho de 2027. Gustavo Lazzarotto • projeto independente sem vínculo, informação interna ou resultados realizados.

Na simulação de 24 voos, Maceió gera R$ 1.005.338. Com custo próprio hipotético de R$ 600 mil e sem uso residual, a contribuição supera Cuiabá em R$ 111.493. Após exigir 10% da receita, sobram somente R$ 10.959,55. Teto próprio de R$ 610.959,55 ou R$ 25.456,64 por voo, **R$ 25.456 em reais inteiros**. Tetos e folgas para baixo, mínimos para cima. O cálculo mantém a precisão original.

Ocupação mínima de Maceió de 47,75% para cobrir custo, 53,051% para margem isolada e 79,031% após oportunidade. A 79% faltam R$ 350,50. A 70%, nenhuma opção passa. Se as datas excluírem Maceió, validar Cuiabá, com R$ 112.421,72 de folga frente a Recife na base. Com R$ 647 por hora livre nas três opções, também não há vencedora. Ver dados/economia.parquet, cenário Base, e test.py. A procura nas datas e a receita líquida por sentido ainda precisam de confirmação.

[Apresentação editável](malha.pptx) · [PDF](malha.pdf) · [Resumo de uma página](resumo.pdf) · [Método e indicadores](metodo.md) · [Fontes](fontes.md) · [Histórico recuperado](docs/revisao/historico.md) · [Retestes](docs/revisao/matriz.md)

![Painel em Chromium](dashboard.png)

## Reproduzir RC5
Linux, Python 3.12, ambiente isolado. Em arquivo ZIP, use bash run.sh se não houver permissão de execução.

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
sha256sum -c provas/arquivos.sha256
chmod +x run.sh
./run.sh compacto
./run.sh painel
```

Abra localhost na porta indicada pelo Streamlit. Em outra sessão com o ambiente ativo, rode os testes abaixo. O teste de distribuição usa Tesseract com inglês. O de navegador atualiza dashboard.png e aceita CHROME com o caminho de um Chromium instalado.

```bash
python regressao.py
python teste_cache.py
python teste_painel.py
python audit.py
python teste_distribuicao.py
python -m playwright install chromium
bash ui.sh
```

Para reconstruir desde a origem use `./run.sh dados` em cópia separada e depois `python teste_distribuicao.py --local`. Baixa e reutiliza arquivos em raw/. As fontes mudam. Uma revisão do CSV consolidado, da série, dos membros ou do catálogo pode impedir repetir o corte. Não substitua hashes para aceitar uma versão divergente. O compacto reconstitui indicadores, previsão, economia e resumo a partir dos seis insumos congelados, sem rede. O painel lê esses resultados. O deck entregue pode ser regenerado separadamente com `bash render.sh` no ambiente de autoria com Node, @oai/artifact-tool, LibreOffice e Liberation Sans. Essa biblioteca específica não é garantida em instalação externa. O PDF foi validado em LibreOffice, sem teste no PowerPoint nativo.

[Pareceres independentes da RC4-R e correções da RC5](docs/revisao/RC5.md). [Pareceres finais da RC5 e ressalvas](docs/revisao/pareceres-RC5.md). Em caso de erro de descompressão, [separe o ZIP e seu .meta antes de repetir a coleta](docs/revisao/pareceres-RC5.md).
