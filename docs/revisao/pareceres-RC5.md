# Retestes independentes da RC5

Os três pareceres se referem ao commit `8be31b198c6676064d98ba657d7e5deca02c3090`, árvore `94be494aec37f7121bbd30bc8373294308b63c26`. Os pareceres não identificaram bloqueio material para publicação do estudo. A aprovação editorial não autoriza investir, vender lugares ou retirar oferta. Esta síntese foi acrescentada depois dos retestes. Os originais privados incluem evidências técnicas e estão identificados abaixo pelo SHA-256. O registro de pendências em [RC5.md](RC5.md) é anterior a estes resultados.

## Finanças e dados

Aprovado com ressalvas. A revisão confirmou a margem de 9,96% a 79% de ocupação em Maceió, a perda da meta se a migração subir de 35% para 36% só nessa rota e a folga de R$ 112.421,72 em Cuiabá frente a Recife quando Maceió está indisponível. Uma margem menor em Maceió não basta para excluí-la.

Ressalva moderada para investimento. A pressão de 4,95% no trimestre passaria a 5,36% em 84 dias uniformes. Confirmar calendário, mix, migração, custos evitáveis, tempos e receita por sentido. A decisão é local em Brasília. A licença específica da série SGS 433 segue sem confirmação. A revisão não identificou recuperação linear direta dos fatores mensais pelos agregados. O teste não exclui inferência discreta ou com fontes externas. Série, intermediários mensais de preços e brutos ficam fora da distribuição.

Original Parecer-Financas-RC5.md · `cb97becf2ac786745dd1e4219b0742f346e151657627a45a850cc7b5e04d3dab`

## Qualidade e reprodução

Aprovado com ressalva baixa. O reteste confirmou que a resposta truncada não é promovida e que o cache curto é recuperado. Os modos compacto e integral com cache reproduziram os 11 Parquet. A revisão conferiu os 17 hashes, interface e materiais, sem repetir toda a coleta pela rede.

### Recuperação de ZIP corrompido

Um erro interno de descompressão DEFLATE em ZIP já armazenado pode produzir `zlib.error`. A execução para antes de aceitar o conteúdo, mas esse caso não inicia novo download automático. Pare a coleta e mova somente o ZIP afetado e seu arquivo .meta para uma pasta privada fora do repositório. Por exemplo, para 2022, execute na raiz do clone com o ambiente ativo.

```bash
destino=$(mktemp -d) &&
mv raw/2022.zip raw/2022.zip.meta "$destino/" &&
./run.sh dados
```

Também é possível usar um clone novo. Se as fontes tiverem mudado, preserve os hashes congelados e investigue a divergência. Não publique os arquivos separados.

Original Parecer-QA-RC5.md · `56a55333767e43df922d5947eb21a7f901ff321a13add1f1bfd0fa64057e323c`

## Diretoria

Aprovado para publicação do case. A revisão confirmou a condição de validar Maceió e Cuiabá até 31/01/2027 mantendo a oferta. As sugestões editoriais de baixa severidade permanecem registradas. O gráfico da página 7 usa ponto decimal e poderia destacar a linha de 10%. A referência a 70% no README corresponde à queda isolada da ocupação em Maceió. O reteste executivo examinou o commit local, sem nova coleta, navegação, PowerPoint nativo ou teste em projetor.

Original Parecer-executivo-independente-RC5.md · `87fc4bfed917ebcf3ee3ddf60fb417fc4cf5e2a4424c127e4214c2af5bb01132`
