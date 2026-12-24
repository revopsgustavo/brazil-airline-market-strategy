set memory_limit='2GB';
set threads=3;
copy (
select ano::int y,mes::int m,empresa_sigla cia,aeroporto_de_origem_sigla a,aeroporto_de_destino_sigla b,
sum(passageiros_pagos::bigint)::bigint pax,sum(assentos::bigint)::bigint seats,sum(decolagens::int)::int n,sum(replace(horas_voadas,',','.')::double) h
from read_csv('raw/ops',skip=1,header=true,delim=';',all_varchar=true)
where ano>='2022' and natureza='DOMÉSTICA' and grupo_de_voo='REGULAR' and decolagens::int>0 and assentos::int>0
group by all order by 1,2,3,4,5
) to 'raw/legs.parquet';
