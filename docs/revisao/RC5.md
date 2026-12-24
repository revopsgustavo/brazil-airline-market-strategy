# RC4-R revisada • RC5 em reteste

Três revisores independentes aprovaram com ressalvas a RC4-R, commit 4f6c450783f6cbe695af0d203de590bd9cdeab26, árvore 0d282d4d8206568b272dac80de41641ce921f427. As transcrições identificam os originais privados por SHA-256. Foram omitidos caminhos privados e apêndices operacionais com scripts ou localizações de evidência. Os resultados, ressalvas e limites permanecem. Nenhuma aprovação da RC5 é presumida.

| Parecer da RC4-R | Evidência e ressalva | RC5 e reteste |
|---|---|---|
| [Finanças](RC4-R/Parecer-Financas-RC4-R.md) | 70 itens, 3.876 chaves, 9 cenários, 15 janelas. Custos, simetria, migração e captura sem confirmação | Dados e motor preservados. Conferir test.py, Cuiabá sem Maceió, margem e migração |
| [QA](RC4-R/Parecer-QA-RC4-R.md) | Falha média de recuperação, resposta de três bytes aceita no cache e rejeitada depois pelo manifesto | fetch.py e teste_cache.py, conferir truncamento silencioso, interrupção, hash divergente, limpeza e nova tentativa. Repetir distribuição e reprodução |
| [Executivo](RC4-R/Parecer-executivo-independente-RC4-R.md) | Escala, janela, critério de ocupação, fronteira, antecedência e legibilidade | Conferir abertura, páginas 3–4, 6–7 e 9, rodapés, escalas, resumo e método. A curva comercial ainda precisa determinar o prazo real |

Permanecem as limitações de cobertura, amostra curta de previsão, ausência de custos internos e de licença específica confirmada para SGS 433. Nenhum dado bruto ou série mensal no pacote. O teste linear não certifica impossibilidade de inferência com fontes auxiliares. O autor usou LibreOffice, sem PowerPoint nativo. A validação continua local em Brasília.
