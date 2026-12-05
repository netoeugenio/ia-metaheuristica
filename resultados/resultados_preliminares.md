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
| 03_ackley | grs | 2.3164 | 1.0529 | 0.1782 | 14 valores empatados (f = 2) | 372.6300 |
| 03_ackley | hill | 15.9604 | 0.0010 | 15.9591 | 15.9600 | 295.4200 |
| 03_ackley | lrs | 11.1993 | 3.4505 | 0.0540 | 12.8500 | 377.0900 |
| 04_rastrigin | grs | 3.2758 | 1.6577 | 0.2150 | 2.4200 | 346.6300 |
| 04_rastrigin | hill | 49.7547 | 0.0078 | 49.7475 | 49.7500 | 352.1900 |
| 04_rastrigin | lrs | 16.5079 | 11.1182 | 0.9979 | 16.9200 | 351.8500 |
| 05_funcao_5 | grs | 1.5672 | 0.2513 | 1.9999 | 1.3900 | 344.1500 |
| 05_funcao_5 | hill | 1.4368 | 0.0002 | 1.4370 | 1.4400 | 397.9700 |
| 05_funcao_5 | lrs | 0.9581 | 0.4598 | 2.0002 | 0.9800 | 513.0100 |
| 06_funcao_6 | grs | 5.2198 | 0.4938 | 6.2522 | 5.6100; 5.6200 | 360.2300 |
| 06_funcao_6 | hill | 1.0000 | 0.0000 | 1.0000 | 1.0000 | 200.0000 |
| 06_funcao_6 | lrs | 4.3506 | 1.1128 | 6.2498 | 4.2400 | 515.4500 |

03_ackley / grs: 14 valores empatados (f = 2): 0.9900; 1.5000; 1.9600; 2.1600; 2.2000; 2.2900; 2.3100; 2.4500; 2.7200; 2.8200; 3.1200; 3.2400; 3.3600; 3.7400.

### Sensibilidade de parâmetros

Taxas de sucesso com tolerâncias absolutas 0,1, 0,01 e 0,001. Nas funções 2, 5 e 6, a referência é o melhor valor de uma malha numérica refinada, não um ótimo provado.

| problema | metodo | parametro | referencia | taxa_sucesso_0.1 | taxa_sucesso_0.01 | taxa_sucesso_0.001 | media | melhor |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 01_esfera | hill | 0.0100 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 19335.6840 | 19266.7529 |
| 01_esfera | hill | 0.0250 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 18360.3512 | 18192.6632 |
| 01_esfera | hill | 0.0500 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 16791.1586 | 16471.2870 |
| 01_esfera | hill | 0.1000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 13864.0156 | 13285.9044 |
| 01_esfera | hill | 0.2500 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 6771.0830 | 5787.9011 |
| 01_esfera | hill | 0.5000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 565.0999 | 122.0481 |
| 01_esfera | hill | 0.7500 | 0.0000 | 1.0000 | 0.9200 | 0.2200 | 0.0036 | 0.0000 |
| 01_esfera | hill | 1.0000 | 0.0000 | 1.0000 | 0.8600 | 0.2300 | 0.0043 | 0.0000 |
| 01_esfera | hill | 2.0000 | 0.0000 | 1.0000 | 0.5200 | 0.0200 | 0.0162 | 0.0004 |
| 01_esfera | hill | 5.0000 | 0.0000 | 0.7000 | 0.1000 | 0.0200 | 0.1006 | 0.0000 |
| 01_esfera | lrs | 0.0500 | 0.0000 | 0.0200 | 0.0200 | 0.0200 | 3820.7142 | 0.0000 |
| 01_esfera | lrs | 0.1000 | 0.0000 | 0.1300 | 0.1300 | 0.1300 | 1967.3122 | 0.0000 |
| 01_esfera | lrs | 0.2000 | 0.0000 | 0.5300 | 0.5100 | 0.4400 | 254.2967 | 0.0000 |
| 01_esfera | lrs | 0.4000 | 0.0000 | 1.0000 | 1.0000 | 0.6400 | 0.0011 | 0.0000 |
| 01_esfera | lrs | 0.8000 | 0.0000 | 1.0000 | 0.9000 | 0.2400 | 0.0039 | 0.0000 |
| 02_duas_gaussianas | hill | 0.0100 | 2.0031 | 0.0000 | 0.0000 | 0.0000 | 0.7924 | 0.9537 |
| 02_duas_gaussianas | hill | 0.0250 | 2.0031 | 0.0000 | 0.0000 | 0.0000 | 1.0064 | 1.0064 |
| 02_duas_gaussianas | hill | 0.0500 | 2.0031 | 0.0000 | 0.0000 | 0.0000 | 1.0064 | 1.0064 |
| 02_duas_gaussianas | hill | 0.1000 | 2.0031 | 0.0000 | 0.0000 | 0.0000 | 1.0064 | 1.0064 |
| 02_duas_gaussianas | hill | 0.2500 | 2.0031 | 0.0000 | 0.0000 | 0.0000 | 1.0062 | 1.0064 |
| 02_duas_gaussianas | hill | 0.5000 | 2.0031 | 0.0000 | 0.0000 | 0.0000 | 1.0055 | 1.0064 |
| 02_duas_gaussianas | hill | 0.7500 | 2.0031 | 0.0100 | 0.0100 | 0.0000 | 1.0142 | 2.0015 |
| 02_duas_gaussianas | hill | 1.0000 | 2.0031 | 0.1500 | 0.1200 | 0.0100 | 1.1514 | 2.0022 |
| 02_duas_gaussianas | hill | 2.0000 | 2.0031 | 0.9700 | 0.3300 | 0.0200 | 1.9774 | 2.0031 |
| 02_duas_gaussianas | hill | 5.0000 | 2.0031 | 0.3900 | 0.0300 | 0.0000 | 1.8188 | 1.9977 |
| 02_duas_gaussianas | lrs | 0.0500 | 2.0031 | 0.7100 | 0.7100 | 0.7100 | 1.7140 | 2.0031 |
| 02_duas_gaussianas | lrs | 0.1000 | 2.0031 | 0.6900 | 0.6900 | 0.6900 | 1.6940 | 2.0031 |
| 02_duas_gaussianas | lrs | 0.2000 | 2.0031 | 0.6800 | 0.6800 | 0.6100 | 1.6837 | 2.0031 |
| 02_duas_gaussianas | lrs | 0.4000 | 2.0031 | 0.6700 | 0.6600 | 0.3100 | 1.6727 | 2.0031 |
| 02_duas_gaussianas | lrs | 0.8000 | 2.0031 | 0.9700 | 0.7100 | 0.1300 | 1.9658 | 2.0031 |
| 03_ackley | hill | 0.0100 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 15.9590 | 15.9590 |
| 03_ackley | hill | 0.0250 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 15.9591 | 15.9590 |
| 03_ackley | hill | 0.0500 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 15.9593 | 15.9590 |
| 03_ackley | hill | 0.1000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 15.9604 | 15.9590 |
| 03_ackley | hill | 0.2500 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 15.9617 | 15.9590 |
| 03_ackley | hill | 0.5000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 15.9620 | 15.9600 |
| 03_ackley | hill | 0.7500 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 15.9620 | 15.9598 |
| 03_ackley | hill | 1.0000 | 0.0000 | 0.1200 | 0.0000 | 0.0000 | 1.0422 | 0.0249 |
| 03_ackley | hill | 2.0000 | 0.0000 | 0.0300 | 0.0000 | 0.0000 | 0.6657 | 0.0223 |
| 03_ackley | hill | 5.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 1.8710 | 0.2676 |
| 03_ackley | lrs | 0.0500 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 11.1152 | 2.5799 |
| 03_ackley | lrs | 0.1000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 11.0702 | 2.5802 |
| 03_ackley | lrs | 0.2000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 11.0130 | 2.5839 |
| 03_ackley | lrs | 0.4000 | 0.0000 | 0.5300 | 0.0100 | 0.0000 | 0.9166 | 0.0077 |
| 03_ackley | lrs | 0.8000 | 0.0000 | 0.1500 | 0.0000 | 0.0000 | 0.2440 | 0.0113 |
| 04_rastrigin | hill | 0.0100 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 49.7475 | 49.7474 |
| 04_rastrigin | hill | 0.0250 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 49.7479 | 49.7474 |
| 04_rastrigin | hill | 0.0500 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 49.7493 | 49.7475 |
| 04_rastrigin | hill | 0.1000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 49.7547 | 49.7475 |
| 04_rastrigin | hill | 0.2500 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 49.7954 | 49.7474 |
| 04_rastrigin | hill | 0.5000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 49.8197 | 40.9232 |
| 04_rastrigin | hill | 0.7500 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 39.9406 | 13.2167 |
| 04_rastrigin | hill | 1.0000 | 0.0000 | 0.0700 | 0.0000 | 0.0000 | 1.2196 | 0.0110 |
| 04_rastrigin | hill | 2.0000 | 0.0000 | 0.0300 | 0.0000 | 0.0000 | 1.4861 | 0.0316 |
| 04_rastrigin | hill | 5.0000 | 0.0000 | 0.0100 | 0.0000 | 0.0000 | 2.7170 | 0.0469 |
| 04_rastrigin | lrs | 0.0500 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 16.4996 | 0.9953 |
| 04_rastrigin | lrs | 0.1000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 16.9159 | 0.9987 |
| 04_rastrigin | lrs | 0.2000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 16.8685 | 0.9955 |
| 04_rastrigin | lrs | 0.4000 | 0.0000 | 0.0600 | 0.0100 | 0.0000 | 4.9762 | 0.0078 |
| 04_rastrigin | lrs | 0.8000 | 0.0000 | 0.1000 | 0.0100 | 0.0000 | 0.9258 | 0.0039 |
| 05_funcao_5 | hill | 0.0100 | 2.0004 | 0.0000 | 0.0000 | 0.0000 | 1.4370 | 1.4370 |
| 05_funcao_5 | hill | 0.0250 | 2.0004 | 0.0000 | 0.0000 | 0.0000 | 1.4370 | 1.4370 |
| 05_funcao_5 | hill | 0.0500 | 2.0004 | 0.0000 | 0.0000 | 0.0000 | 1.4369 | 1.4370 |
| 05_funcao_5 | hill | 0.1000 | 2.0004 | 0.0000 | 0.0000 | 0.0000 | 1.4368 | 1.4370 |
| 05_funcao_5 | hill | 0.2500 | 2.0004 | 0.0000 | 0.0000 | 0.0000 | 1.4362 | 1.4370 |
| 05_funcao_5 | hill | 0.5000 | 2.0004 | 0.0000 | 0.0000 | 0.0000 | 1.4347 | 1.4368 |
| 05_funcao_5 | hill | 0.7500 | 2.0004 | 0.0000 | 0.0000 | 0.0000 | 1.4337 | 1.4369 |
| 05_funcao_5 | hill | 1.0000 | 2.0004 | 0.0000 | 0.0000 | 0.0000 | 1.4315 | 1.4369 |
| 05_funcao_5 | hill | 2.0000 | 2.0004 | 0.0000 | 0.0000 | 0.0000 | 1.4243 | 1.4369 |
| 05_funcao_5 | hill | 5.0000 | 2.0004 | 0.0000 | 0.0000 | 0.0000 | 1.4205 | 1.4366 |
| 05_funcao_5 | lrs | 0.0500 | 2.0004 | 0.0700 | 0.0700 | 0.0700 | 0.8597 | 2.0004 |
| 05_funcao_5 | lrs | 0.1000 | 2.0004 | 0.0700 | 0.0700 | 0.0700 | 0.8709 | 2.0004 |
| 05_funcao_5 | lrs | 0.2000 | 2.0004 | 0.0700 | 0.0700 | 0.0600 | 0.8697 | 2.0004 |
| 05_funcao_5 | lrs | 0.4000 | 2.0004 | 0.0800 | 0.0800 | 0.0300 | 0.8871 | 2.0003 |
| 05_funcao_5 | lrs | 0.8000 | 2.0004 | 0.0800 | 0.0700 | 0.0100 | 0.9951 | 1.9999 |
| 06_funcao_6 | hill | 0.0100 | 6.2524 | 0.0000 | 0.0000 | 0.0000 | 1.0000 | 1.0000 |
| 06_funcao_6 | hill | 0.0250 | 6.2524 | 0.0000 | 0.0000 | 0.0000 | 1.0000 | 1.0000 |
| 06_funcao_6 | hill | 0.0500 | 6.2524 | 0.0000 | 0.0000 | 0.0000 | 1.0000 | 1.0000 |
| 06_funcao_6 | hill | 0.1000 | 6.2524 | 0.0000 | 0.0000 | 0.0000 | 1.0000 | 1.0000 |
| 06_funcao_6 | hill | 0.2500 | 6.2524 | 0.0000 | 0.0000 | 0.0000 | 1.0000 | 1.0000 |
| 06_funcao_6 | hill | 0.5000 | 6.2524 | 0.0000 | 0.0000 | 0.0000 | 2.3473 | 4.4621 |
| 06_funcao_6 | hill | 0.7500 | 6.2524 | 0.0100 | 0.0000 | 0.0000 | 2.9664 | 6.1722 |
| 06_funcao_6 | hill | 1.0000 | 6.2524 | 0.0400 | 0.0000 | 0.0000 | 3.9910 | 6.2184 |
| 06_funcao_6 | hill | 2.0000 | 6.2524 | 0.0300 | 0.0000 | 0.0000 | 5.2077 | 6.2158 |
| 06_funcao_6 | hill | 5.0000 | 6.2524 | 0.0100 | 0.0000 | 0.0000 | 4.3017 | 6.2372 |
| 06_funcao_6 | lrs | 0.0500 | 6.2524 | 0.0100 | 0.0100 | 0.0000 | 3.1987 | 6.2492 |
| 06_funcao_6 | lrs | 0.1000 | 6.2524 | 0.0200 | 0.0100 | 0.0000 | 3.3816 | 6.2462 |
| 06_funcao_6 | lrs | 0.2000 | 6.2524 | 0.0700 | 0.0200 | 0.0000 | 4.3123 | 6.2474 |
| 06_funcao_6 | lrs | 0.4000 | 6.2524 | 0.1600 | 0.0100 | 0.0000 | 4.9744 | 6.2426 |
| 06_funcao_6 | lrs | 0.8000 | 6.2524 | 0.0500 | 0.0000 | 0.0000 | 5.3375 | 6.1961 |

### Menores parâmetros observados na grade

`menor_com_sucesso` exige pelo menos 1 sucesso em 100; `menor_com_50pct` exige pelo menos 50 sucessos. "Não definida" significa que nenhum parâmetro da grade atendeu ao critério.

| problema | metodo | tolerancia | menor_com_sucesso | menor_com_50pct |
| --- | --- | --- | --- | --- |
| 01_esfera | hill | 0.1000 | 0.7500 | 0.7500 |
| 01_esfera | hill | 0.0100 | 0.7500 | 0.7500 |
| 01_esfera | hill | 0.0010 | 0.7500 | não definida |
| 01_esfera | lrs | 0.1000 | 0.0500 | 0.2000 |
| 01_esfera | lrs | 0.0100 | 0.0500 | 0.2000 |
| 01_esfera | lrs | 0.0010 | 0.0500 | 0.4000 |
| 02_duas_gaussianas | hill | 0.1000 | 0.7500 | 2.0000 |
| 02_duas_gaussianas | hill | 0.0100 | 0.7500 | não definida |
| 02_duas_gaussianas | hill | 0.0010 | 1.0000 | não definida |
| 02_duas_gaussianas | lrs | 0.1000 | 0.0500 | 0.0500 |
| 02_duas_gaussianas | lrs | 0.0100 | 0.0500 | 0.0500 |
| 02_duas_gaussianas | lrs | 0.0010 | 0.0500 | 0.0500 |
| 03_ackley | hill | 0.1000 | 1.0000 | não definida |
| 03_ackley | hill | 0.0100 | não definida | não definida |
| 03_ackley | hill | 0.0010 | não definida | não definida |
| 03_ackley | lrs | 0.1000 | 0.4000 | 0.4000 |
| 03_ackley | lrs | 0.0100 | 0.4000 | não definida |
| 03_ackley | lrs | 0.0010 | não definida | não definida |
| 04_rastrigin | hill | 0.1000 | 1.0000 | não definida |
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
| 06_funcao_6 | hill | 0.1000 | 0.7500 | não definida |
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
| 0.0000 | 1791.9919 | 1791.9919 | 500.0000 | 3.3368 |
| 2.0000 | 1778.4364 | 1757.6643 | 500.0000 | 3.3521 |

### Efeito da rota inicial e do elitismo

30 rodadas por condição, com as mesmas sementes entre condições. O alvo é 1% acima do melhor custo das rodadas piloto independentes. A moda só é informada se uma geração de primeiro alcance se repetir.

| usar_semente | elitismo | rodadas | custo_medio | melhor_custo | custo_final_populacao_medio | sucessos | mediana_geracoes | moda_geracoes | tempo_medio |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| False | 0.0000 | 30.0000 | 4594.2904 | 4034.0831 | 4598.9668 | 0.0000 | não definida | não definida | 3.1352 |
| False | 2.0000 | 30.0000 | 4608.5636 | 3973.4051 | 4608.5636 | 0.0000 | não definida | não definida | 3.1015 |
| True | 0.0000 | 30.0000 | 1791.9919 | 1791.9919 | 3240.4818 | 0.0000 | não definida | não definida | 3.1722 |
| True | 2.0000 | 30.0000 | 1778.2266 | 1745.5672 | 1778.2266 | 14.0000 | 189.0000 | não definida | 3.0814 |

### Limite inferior independente

A 1-tree fornece limite inferior, sem provar que a melhor rota é ótima. O campo `diferenca_relativa_maxima` é um limite superior conservador para a lacuna relativa, não o erro real.

| limite_inferior | melhor_rota | diferenca_relativa_maxima | alvo_certificado | melhor_atinge |
| --- | --- | --- | --- | --- |
| 1247.7972 | 1745.5672 | 0.3989 | 1260.2752 | False |

### Limiar operacional sobre o melhor conhecido

Referência = melhor custo das rodadas piloto; alvo = referência × 1,01. As rodadas de avaliação usam outras sementes. Não representa ótimo global comprovado.

| elitismo | referencia | erro_relativo | alvo | sucessos | rodadas | moda_geracoes |
| --- | --- | --- | --- | --- | --- | --- |
| 0.0000 | 1757.6643 | 0.0100 | 1775.2409 | 0.0000 | 10.0000 | não definida |
| 2.0000 | 1757.6643 | 0.0100 | 1775.2409 | 5.0000 | 10.0000 | não definida |

## Comparação em 50 dimensões

| metodo | populacao | valor_medio | melhor_valor | avaliacoes_medias | tempo_medio | geracao_5pct_media |
| --- | --- | --- | --- | --- | --- | --- |
| ga_50 | 50.0000 | 254.9613 | 181.1447 | 75050.0000 | 2.7111 | 634.0000 |
| ga_50 | 100.0000 | 175.8013 | 109.7702 | 150100.0000 | 5.5539 | 273.6000 |
| ga_50 | 200.0000 | 79.4316 | 47.0454 | 300200.0000 | 11.1458 | 619.8000 |
| ga_50 | 400.0000 | 42.5026 | 25.1412 | 600400.0000 | 21.8973 | 1439.2000 |
| ga_50 | 800.0000 | 190.2268 | 150.7695 | 1200800.0000 | 47.2020 | 1300.4000 |
| lrs_50 | 1.0000 | 476.0945 | 398.6624 | 8506.8000 | 0.1276 | não definida |
| lrs_50_mesmo_orcamento | 1.0000 | 443.4334 | 360.5510 | 150100.0000 | 2.2984 | não definida |

### Ganho por ampliação da população

Valores positivos indicam redução do custo médio; `reducao_relativa` é uma fração (0,31 = 31%). A coluna por 100 mil avaliações permite comparar o ganho marginal entre incrementos de tamanhos diferentes.

| de_populacao | para_populacao | reducao_valor | reducao_relativa | avaliacoes_extras | ganho_por_100mil_avaliacoes | segundos_extras |
| --- | --- | --- | --- | --- | --- | --- |
| 50.0000 | 100.0000 | 79.1600 | 0.3105 | 75050.0000 | 105.4763 | 2.8427 |
| 100.0000 | 200.0000 | 96.3697 | 0.5482 | 150100.0000 | 64.2037 | 5.5920 |
| 200.0000 | 400.0000 | 36.9290 | 0.4649 | 300200.0000 | 12.3015 | 10.7514 |
| 400.0000 | 800.0000 | -147.7242 | -3.4757 | 600400.0000 | -24.6043 | 25.3047 |
