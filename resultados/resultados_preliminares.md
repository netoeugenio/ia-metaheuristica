# Resultados experimentais — Busca e otimização meta-heurística

Tabelas geradas a partir dos CSVs. A metodologia, discussão, referências e identificação da equipe estão em `RELATORIO.md`.

## Otimização contínua

Cem rodadas independentes por função e método. A moda foi calculada após arredondar a função objetivo a duas casas decimais.

| problema | metodo | media | desvio | melhor | moda_arredondada_2_casas | iteracoes_medias |
| --- | --- | --- | --- | --- | --- | --- |
| 01_esfera | grs | 45.2800 | 49.3118 | 0.1051 | não definida | 348.4300 |
| 01_esfera | hill | 13864.0156 | 232.9344 | 13285.9044 | não definida | 1000.0000 |
| 01_esfera | lrs | 268.2924 | 518.0605 | 0.0000 | 0.0000 | 959.5500 |
| 02_duas_gaussianas | grs | 1.9245 | 0.0803 | 2.0021 | 1.9900 | 344.6100 |
| 02_duas_gaussianas | hill | 1.0064 | 0.0001 | 1.0064 | 1.0100 | 463.9800 |
| 02_duas_gaussianas | lrs | 1.6638 | 0.4744 | 2.0031 | 2.0000 | 377.5000 |
| 03_ackley | grs | 2.3164 | 1.0529 | 0.1782 | 3.3600 | 372.6300 |
| 03_ackley | hill | 15.9604 | 0.0010 | 15.9591 | 15.9600 | 295.4200 |
| 03_ackley | lrs | 11.1993 | 3.4505 | 0.0540 | 12.8500 | 377.0900 |
| 04_rastrigin | grs | 3.2758 | 1.6577 | 0.2150 | 2.4200 | 346.6300 |
| 04_rastrigin | hill | 49.7547 | 0.0078 | 49.7475 | 49.7500 | 352.1900 |
| 04_rastrigin | lrs | 16.5079 | 11.1182 | 0.9979 | 16.9200 | 351.8500 |
| 05_funcao_5 | grs | 1.5672 | 0.2513 | 1.9999 | 1.3900 | 344.1500 |
| 05_funcao_5 | hill | 1.4368 | 0.0002 | 1.4370 | 1.4400 | 397.9700 |
| 05_funcao_5 | lrs | 0.9581 | 0.4598 | 2.0002 | 0.9800 | 513.0100 |
| 06_funcao_6 | grs | 5.2198 | 0.4938 | 6.2522 | 5.6100 | 360.2300 |
| 06_funcao_6 | hill | 1.0000 | 0.0000 | 1.0000 | 1.0000 | 200.0000 |
| 06_funcao_6 | lrs | 4.3506 | 1.1128 | 6.2498 | 4.2400 | 515.4500 |

### Sensibilidade de parâmetros

Taxas de sucesso com tolerâncias absolutas 0,1, 0,01 e 0,001. Nas funções 2, 5 e 6, a referência é o melhor valor de uma malha numérica refinada, não um ótimo provado.

| problema | metodo | parametro | referencia | taxa_sucesso_0.1 | taxa_sucesso_0.01 | taxa_sucesso_0.001 | media | melhor |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 01_esfera | hill | 0.0100 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 19335.6840 | 19266.7529 |
| 01_esfera | hill | 0.0250 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 18360.3512 | 18192.6632 |
| 01_esfera | hill | 0.0500 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 16791.1586 | 16471.2870 |
| 01_esfera | hill | 0.1000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 13864.0156 | 13285.9044 |
| 01_esfera | lrs | 0.0500 | 0.0000 | 0.0200 | 0.0200 | 0.0200 | 3820.7142 | 0.0000 |
| 01_esfera | lrs | 0.1000 | 0.0000 | 0.1300 | 0.1300 | 0.1300 | 1967.3122 | 0.0000 |
| 01_esfera | lrs | 0.2000 | 0.0000 | 0.5300 | 0.5100 | 0.4400 | 254.2967 | 0.0000 |
| 01_esfera | lrs | 0.4000 | 0.0000 | 1.0000 | 1.0000 | 0.6400 | 0.0011 | 0.0000 |
| 01_esfera | lrs | 0.8000 | 0.0000 | 1.0000 | 0.9000 | 0.2400 | 0.0039 | 0.0000 |
| 02_duas_gaussianas | hill | 0.0100 | 2.0031 | 0.0000 | 0.0000 | 0.0000 | 0.7924 | 0.9537 |
| 02_duas_gaussianas | hill | 0.0250 | 2.0031 | 0.0000 | 0.0000 | 0.0000 | 1.0064 | 1.0064 |
| 02_duas_gaussianas | hill | 0.0500 | 2.0031 | 0.0000 | 0.0000 | 0.0000 | 1.0064 | 1.0064 |
| 02_duas_gaussianas | hill | 0.1000 | 2.0031 | 0.0000 | 0.0000 | 0.0000 | 1.0064 | 1.0064 |
| 02_duas_gaussianas | lrs | 0.0500 | 2.0031 | 0.7100 | 0.7100 | 0.7100 | 1.7140 | 2.0031 |
| 02_duas_gaussianas | lrs | 0.1000 | 2.0031 | 0.6900 | 0.6900 | 0.6900 | 1.6940 | 2.0031 |
| 02_duas_gaussianas | lrs | 0.2000 | 2.0031 | 0.6800 | 0.6800 | 0.6100 | 1.6837 | 2.0031 |
| 02_duas_gaussianas | lrs | 0.4000 | 2.0031 | 0.6700 | 0.6600 | 0.3100 | 1.6727 | 2.0031 |
| 02_duas_gaussianas | lrs | 0.8000 | 2.0031 | 0.9700 | 0.7100 | 0.1300 | 1.9658 | 2.0031 |
| 03_ackley | hill | 0.0100 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 15.9590 | 15.9590 |
| 03_ackley | hill | 0.0250 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 15.9591 | 15.9590 |
| 03_ackley | hill | 0.0500 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 15.9593 | 15.9590 |
| 03_ackley | hill | 0.1000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 15.9604 | 15.9590 |
| 03_ackley | lrs | 0.0500 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 11.1152 | 2.5799 |
| 03_ackley | lrs | 0.1000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 11.0702 | 2.5802 |
| 03_ackley | lrs | 0.2000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 11.0130 | 2.5839 |
| 03_ackley | lrs | 0.4000 | 0.0000 | 0.5300 | 0.0100 | 0.0000 | 0.9166 | 0.0077 |
| 03_ackley | lrs | 0.8000 | 0.0000 | 0.1500 | 0.0000 | 0.0000 | 0.2440 | 0.0113 |
| 04_rastrigin | hill | 0.0100 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 49.7475 | 49.7474 |
| 04_rastrigin | hill | 0.0250 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 49.7479 | 49.7474 |
| 04_rastrigin | hill | 0.0500 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 49.7493 | 49.7475 |
| 04_rastrigin | hill | 0.1000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 49.7547 | 49.7475 |
| 04_rastrigin | lrs | 0.0500 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 16.4996 | 0.9953 |
| 04_rastrigin | lrs | 0.1000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 16.9159 | 0.9987 |
| 04_rastrigin | lrs | 0.2000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 16.8685 | 0.9955 |
| 04_rastrigin | lrs | 0.4000 | 0.0000 | 0.0600 | 0.0100 | 0.0000 | 4.9762 | 0.0078 |
| 04_rastrigin | lrs | 0.8000 | 0.0000 | 0.1000 | 0.0100 | 0.0000 | 0.9258 | 0.0039 |
| 05_funcao_5 | hill | 0.0100 | 2.0004 | 0.0000 | 0.0000 | 0.0000 | 1.4370 | 1.4370 |
| 05_funcao_5 | hill | 0.0250 | 2.0004 | 0.0000 | 0.0000 | 0.0000 | 1.4370 | 1.4370 |
| 05_funcao_5 | hill | 0.0500 | 2.0004 | 0.0000 | 0.0000 | 0.0000 | 1.4369 | 1.4370 |
| 05_funcao_5 | hill | 0.1000 | 2.0004 | 0.0000 | 0.0000 | 0.0000 | 1.4368 | 1.4370 |
| 05_funcao_5 | lrs | 0.0500 | 2.0004 | 0.0700 | 0.0700 | 0.0700 | 0.8597 | 2.0004 |
| 05_funcao_5 | lrs | 0.1000 | 2.0004 | 0.0700 | 0.0700 | 0.0700 | 0.8709 | 2.0004 |
| 05_funcao_5 | lrs | 0.2000 | 2.0004 | 0.0700 | 0.0700 | 0.0600 | 0.8697 | 2.0004 |
| 05_funcao_5 | lrs | 0.4000 | 2.0004 | 0.0800 | 0.0800 | 0.0300 | 0.8871 | 2.0003 |
| 05_funcao_5 | lrs | 0.8000 | 2.0004 | 0.0800 | 0.0700 | 0.0100 | 0.9951 | 1.9999 |
| 06_funcao_6 | hill | 0.0100 | 6.2524 | 0.0000 | 0.0000 | 0.0000 | 1.0000 | 1.0000 |
| 06_funcao_6 | hill | 0.0250 | 6.2524 | 0.0000 | 0.0000 | 0.0000 | 1.0000 | 1.0000 |
| 06_funcao_6 | hill | 0.0500 | 6.2524 | 0.0000 | 0.0000 | 0.0000 | 1.0000 | 1.0000 |
| 06_funcao_6 | hill | 0.1000 | 6.2524 | 0.0000 | 0.0000 | 0.0000 | 1.0000 | 1.0000 |
| 06_funcao_6 | lrs | 0.0500 | 6.2524 | 0.0100 | 0.0100 | 0.0000 | 3.1987 | 6.2492 |
| 06_funcao_6 | lrs | 0.1000 | 6.2524 | 0.0200 | 0.0100 | 0.0000 | 3.3816 | 6.2462 |
| 06_funcao_6 | lrs | 0.2000 | 6.2524 | 0.0700 | 0.0200 | 0.0000 | 4.3123 | 6.2474 |
| 06_funcao_6 | lrs | 0.4000 | 6.2524 | 0.1600 | 0.0100 | 0.0000 | 4.9744 | 6.2426 |
| 06_funcao_6 | lrs | 0.8000 | 6.2524 | 0.0500 | 0.0000 | 0.0000 | 5.3375 | 6.1961 |

### Menores parâmetros observados na grade

`menor_com_sucesso` exige pelo menos 1 sucesso em 100; `menor_com_50pct` exige pelo menos 50 sucessos. "Não definida" significa que nenhum parâmetro da grade atendeu ao critério.

| problema | metodo | tolerancia | menor_com_sucesso | menor_com_50pct |
| --- | --- | --- | --- | --- |
| 01_esfera | hill | 0.1000 | não definida | não definida |
| 01_esfera | hill | 0.0100 | não definida | não definida |
| 01_esfera | hill | 0.0010 | não definida | não definida |
| 01_esfera | lrs | 0.1000 | 0.0500 | 0.2000 |
| 01_esfera | lrs | 0.0100 | 0.0500 | 0.2000 |
| 01_esfera | lrs | 0.0010 | 0.0500 | 0.4000 |
| 02_duas_gaussianas | hill | 0.1000 | não definida | não definida |
| 02_duas_gaussianas | hill | 0.0100 | não definida | não definida |
| 02_duas_gaussianas | hill | 0.0010 | não definida | não definida |
| 02_duas_gaussianas | lrs | 0.1000 | 0.0500 | 0.0500 |
| 02_duas_gaussianas | lrs | 0.0100 | 0.0500 | 0.0500 |
| 02_duas_gaussianas | lrs | 0.0010 | 0.0500 | 0.0500 |
| 03_ackley | hill | 0.1000 | não definida | não definida |
| 03_ackley | hill | 0.0100 | não definida | não definida |
| 03_ackley | hill | 0.0010 | não definida | não definida |
| 03_ackley | lrs | 0.1000 | 0.4000 | 0.4000 |
| 03_ackley | lrs | 0.0100 | 0.4000 | não definida |
| 03_ackley | lrs | 0.0010 | não definida | não definida |
| 04_rastrigin | hill | 0.1000 | não definida | não definida |
| 04_rastrigin | hill | 0.0100 | não definida | não definida |
| 04_rastrigin | hill | 0.0010 | não definida | não definida |
| 04_rastrigin | lrs | 0.1000 | 0.4000 | não definida |
| 04_rastrigin | lrs | 0.0100 | 0.4000 | não definida |
| 04_rastrigin | lrs | 0.0010 | não definida | não definida |
| 05_funcao_5 | hill | 0.1000 | não definida | não definida |
| 05_funcao_5 | hill | 0.0100 | não definida | não definida |
| 05_funcao_5 | hill | 0.0010 | não definida | não definida |
| 05_funcao_5 | lrs | 0.1000 | 0.0500 | não definida |
| 05_funcao_5 | lrs | 0.0100 | 0.0500 | não definida |
| 05_funcao_5 | lrs | 0.0010 | 0.0500 | não definida |
| 06_funcao_6 | hill | 0.1000 | não definida | não definida |
| 06_funcao_6 | hill | 0.0100 | não definida | não definida |
| 06_funcao_6 | hill | 0.0010 | não definida | não definida |
| 06_funcao_6 | lrs | 0.1000 | 0.0500 | não definida |
| 06_funcao_6 | lrs | 0.0100 | 0.0500 | não definida |
| 06_funcao_6 | lrs | 0.0010 | não definida | não definida |

## Oito rainhas

| solucao | aptidao | iteracoes | segundos |
| --- | --- | --- | --- |
| 3 7 0 4 6 1 5 2 | 28.0000 | 2782.0000 | 0.1679 |

### Busca das 92 soluções

| encontradas | rodadas | iteracoes | segundos |
| --- | --- | --- | --- |
| 92.0000 | 756.0000 | 999010.0000 | 73.8218 |

## Caixeiro viajante 3D

Foram selecionados 35 pontos por região do CSV, mais a origem. O custo representa o circuito fechado em distância euclidiana.

| elitismo | custo_medio | melhor_custo | geracoes_medias | tempo_medio |
| --- | --- | --- | --- | --- |
| 0.0000 | 1791.9919 | 1791.9919 | 500.0000 | 13.6405 |
| 2.0000 | 1781.1151 | 1762.5340 | 500.0000 | 6.3631 |

### Limite inferior independente

A 1-tree fornece limite inferior, sem provar que a melhor rota é ótima. O campo `diferenca_relativa_maxima` é um limite superior conservador para a lacuna relativa, não o erro real.

| limite_inferior | melhor_rota | diferenca_relativa_maxima | alvo_certificado | melhor_atinge |
| --- | --- | --- | --- | --- |
| 1247.7972 | 1762.5340 | 0.4125 | 1260.2752 | False |

### Limiar operacional sobre o melhor conhecido

Referência = melhor custo das rodadas piloto; alvo = referência × 1,01. As rodadas de avaliação usam outras sementes. Não representa ótimo global comprovado.

| elitismo | referencia | erro_relativo | alvo | sucessos | rodadas | moda_geracoes |
| --- | --- | --- | --- | --- | --- | --- |
| 0.0000 | 1762.5340 | 0.0100 | 1780.1593 | 0.0000 | 10.0000 | não definida |
| 2.0000 | 1762.5340 | 0.0100 | 1780.1593 | 3.0000 | 10.0000 | não definida |

## Comparação em 50 dimensões

| metodo | populacao | valor_medio | melhor_valor | avaliacoes_medias | tempo_medio |
| --- | --- | --- | --- | --- | --- |
| ga_50 | 50.0000 | 279.8686 | 239.2220 | 15050.0000 | 0.4543 |
| ga_50 | 100.0000 | 182.0359 | 119.8645 | 30100.0000 | 0.9664 |
| ga_50 | 200.0000 | 140.8123 | 103.2691 | 60200.0000 | 2.1414 |
| lrs_50 | 1.0000 | 476.0945 | 398.6624 | 8506.8000 | 0.1298 |
| lrs_50_mesmo_orcamento | 1.0000 | 458.7424 | 390.9554 | 30100.0000 | 0.4521 |
