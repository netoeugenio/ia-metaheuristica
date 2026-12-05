# Busca e otimização meta-heurística

**Instituição:** Universidade de Fortaleza (UNIFOR)

**Curso:** Ciências da Computação

**Disciplina:** Inteligência Artificial

**Professor:** Prof. Msc. Paulo Cirillo Souza Barbosa

**Integrantes:** José Eugenio; Atila Silvio
**Ano:** 2026

## Resumo

Este trabalho implementa métodos de busca local, busca aleatória e computação evolutiva para problemas contínuos e combinatórios. Foram programados Hill Climbing, Busca Local Aleatória, Busca Global Aleatória, Têmpera Simulada e dois algoritmos genéticos. Em 1.800 rodadas contínuas, a configuração ε=0,1 de Hill Climbing revelou forte dependência do ponto inicial e do passo; uma varredura suplementar encontrou sucesso na esfera com ε=0,75. A Têmpera Simulada encontrou as 92 soluções distintas das 8 rainhas em 756 reinícios. No problema do drone, um experimento adicional de 120 rodadas separou os efeitos de inserir uma rota construtiva e preservar dois elites; o cruzamento gerou dois filhos por par. A rota inicial teve efeito dominante nesta configuração; o elitismo beneficiou a condição com essa rota, mas não a condição de população inteiramente aleatória. Na função de 50 dimensões, a população 400 obteve o menor custo médio entre cinco tamanhos testados; a de 800 obteve resultado pior, apesar de usar o dobro de avaliações, no teto de 1.500 gerações. Um limite inferior independente mostra que os resultados do drone não certificam proximidade do ótimo global.

**Palavras-chave:** Meta-heurística; Otimização; Algoritmos Genéticos; Têmpera Simulada.

## 1. Introdução

Problemas de otimização procuram valores das variáveis de decisão que minimizem um custo ou maximizem uma aptidão, respeitando restrições. Métodos locais exploram vizinhanças e podem ficar presos em ótimos locais; buscas globais exploram todo o domínio, mas podem demandar muitas avaliações. Têmpera Simulada permite aceitar temporariamente movimentos desfavoráveis. Algoritmos Genéticos usam uma população de soluções com seleção, recombinação e mutação. O objetivo deste trabalho é comparar essas abordagens nos quatro problemas definidos pelo enunciado da disciplina (BARBOSA, 2026).

## 2. Metodologia

### 2.1 Ambiente e reprodutibilidade

Todas as implementações são próprias, escritas em Python. NumPy foi usado para vetores, funções matemáticas e geração aleatória; pandas para entrada do CSV e tabulação; Matplotlib exclusivamente para produzir os gráficos a partir dos resultados. Nenhuma biblioteca implementa os métodos de otimização. A semente padrão é 87897. Cada rodada usa um gerador próprio. O código e as instruções de execução estão neste repositório.

### 2.2 Otimização contínua

As seis funções do enunciado (BARBOSA, 2026), com `x=(x1,x2)`, são:

1. **Esfera:** `f(x)=x1^2+x2^2`.
2. **Duas gaussianas:** `f(x)=exp(-x1^2-x2^2)+2exp(-(x1-1,7)^2-(x2-1,7)^2)`.
3. **Ackley:** `f(x)=-20exp(-0,2sqrt((x1^2+x2^2)/2))-exp((cos(2πx1)+cos(2πx2))/2)+20+e`.
4. **Rastrigin:** `f(x)=20+x1^2+x2^2-10cos(2πx1)-10cos(2πx2)`.
5. **Função 5:** `f(x)=x1cos(x1)/20+2exp(-x1^2-(x2-1)^2)+0,01x1x2`.
6. **Função 6:** `f(x)=x1sin(4πx1)-x2sin(4πx2+π)+1`.

| Função | Domínio de x1 | Domínio de x2 | Objetivo |
| --- | --- | --- | --- |
| 1. Esfera | [−100, 100] | [−100, 100] | Minimizar |
| 2. Duas gaussianas | [−2, 4] | [−2, 5] | Maximizar |
| 3. Ackley | [−8, 8] | [−8, 8] | Minimizar |
| 4. Rastrigin | [−5,12; 5,12] | [−5,12; 5,12] | Minimizar |
| 5. Função 5 | [−10, 10] | [−10, 10] | Maximizar |
| 6. Função 6 | [−1, 3] | [−1, 3] | Maximizar |

A leitura do denominador 20 na função 5 segue a expressão visual do PDF; essa escolha é explicitada por causa da ambiguidade de impressão. Os domínios e sentidos também estão registrados em `src/funcoes.py`. Hill Climbing parte do limite inferior de cada coordenada e sorteia um vizinho a uma distância de até ε=0,1 por coordenada. LRS parte de um ponto uniforme no domínio e usa perturbação normal com σ=0,2. GRS parte de ponto uniforme e sorteia candidatos uniformemente em toda a caixa. Uma solução só substitui a atual quando melhora estritamente o valor objetivo. Candidatos fora dos limites são rejeitados. Cada algoritmo executa até 1000 iterações, com parada antecipada após 200 tentativas sem melhora. Foram feitas 100 rodadas por combinação de função e algoritmo.

| Método | Ponto inicial | Candidatos | Limite e parada | Rodadas por função |
| --- | --- | --- | --- | --- |
| Hill Climbing | Limite inferior | Uniforme em ±ε; ε=0,1 | 1000 iterações; 200 sem melhora | 100 |
| LRS | Uniforme no domínio | Normal; σ=0,2 | 1000 iterações; 200 sem melhora | 100 |
| GRS | Uniforme no domínio | Uniforme em todo o domínio | 1000 iterações; 200 sem melhora | 100 |

Os valores contínuos raramente se repetem exatamente; para o cálculo de moda, o valor final da função foi arredondado a duas casas decimais. Quando há empate na frequência máxima, todas as modas são apresentadas em ordem crescente. Quando nenhum valor arredondado se repete, a moda é registrada como não definida. Uma moda com frequência relativa de apenas 2% tem capacidade limitada de representar o comportamento típico; aumentar artificialmente os intervalos apenas para obter uma moda perderia precisão. Média, desvio padrão, melhor valor, iterações e tempo também foram tabulados. A análise de sensibilidade testa grades explícitas de ε e σ nas seis funções. Para as funções 1, 3 e 4, o ótimo conhecido é zero; para as funções 2, 5 e 6, foi estimada uma referência independente por malha 2D refinada, sem alegar prova de ótimo global. Sucesso é apresentado em três tolerâncias absolutas: 0,1; 0,01; e 0,001. A apresentação de taxas por alvo segue a motivação metodológica de HANSEN et al. (s.d.); os valores das tolerâncias são escolhas desta equipe. Um “menor parâmetro” é informado apenas dentro da grade testada, com critérios separados de pelo menos um sucesso e de 50% de sucesso em 100 rodadas. A execução principal de Hill Climbing mantém ε=0,1, conforme o enunciado; apenas a varredura suplementar testa ε maiores para investigar o alcance do ótimo. Nenhum slide ou enunciado fixa os limiares de precisão e sucesso adotados. A função 5 é implementada com o termo `x1·cos(x1)/20`, conforme a leitura visual da fórmula impressa.

### 2.3 Oito rainhas

Cada cromossomo contém oito inteiros entre 0 e 7, indicando a linha da rainha em cada coluna. A aptidão é 28 menos o número de pares que se atacam; portanto, o problema é de **maximização**, com ótimo 28. Uma perturbação muda a linha de apenas uma rainha, sempre para uma das outras sete linhas da mesma coluna. Isso limita a vizinhança a 56 movimentos imediatos, sem percorrer livremente os `8^8` estados. O algoritmo mantém separados o estado corrente e o melhor estado conhecido; movimentos piores podem ser aceitos com probabilidade `exp(Δaptidão/T)`. Foi escolhido **resfriamento geométrico**, `T←0,995T`, uma das formas apresentadas nos slides (BARBOSA, 2026). A temperatura inicial 20 favorece exploração no começo: uma queda de um ponto de aptidão tem probabilidade inicial de aceitação `exp(-1/20)≈0,951`. Cada rodada tem até 3000 iterações e para imediatamente ao atingir aptidão 28.

| Parâmetro da Têmpera Simulada | Valor |
| --- | --- |
| Temperatura inicial | 20 |
| Resfriamento | Geométrico; fator 0,995 |
| Iterações máximas por reinício | 3000 |
| Parada por solução | Aptidão 28 |

Para coletar as 92 soluções distintas, o processo é reiniciado e os vetores únicos são armazenados, registrando rodadas, iterações e tempo.

### 2.4 Caixeiro viajante em 3D

O CSV contém quatro grupos de 40 pontos e a origem. Foram escolhidos aleatoriamente 35 pontos de cada grupo. A origem é mantida fixa como índice 0, e cada indivíduo é uma permutação dos demais índices. A função custo soma distâncias euclidianas entre pontos consecutivos, incluindo o retorno à origem. Uma rota é construída pelo método do vizinho mais próximo, implementado neste projeto, e usada como um indivíduo inicial na configuração original; os outros 99 são permutações aleatórias. A seleção é por torneio de três. O cruzamento escolhe dois pontos e gera dois filhos: cada um preserva o trecho de um dos pais e completa o restante pela ordem do outro, sem duplicações. A mutação troca dois genes com probabilidade de 1% por filho. A população tem 100 indivíduos e é executada por até 500 gerações. Um experimento fatorial suplementar compara populações com e sem rota inicial e `Ne=0` ou `Ne=2`, com 30 rodadas por condição e as mesmas sementes entre condições. São registrados tanto o melhor custo da execução quanto o melhor custo da população final, para distinguir a memória externa da preservação interna de indivíduos.

| Parâmetro do GA do drone | Valor |
| --- | --- |
| Pontos escolhidos | 35 por região, mais a origem |
| População e gerações | 100 indivíduos; até 500 gerações |
| Seleção e recombinação | Torneio de 3; dois pontos, dois filhos |
| Mutação | Troca de dois genes com probabilidade de 1% por filho |
| Elitismo analisado | Ne=0 ou Ne=2 |
| Experimento adicional | Com/sem rota inicial; 30 rodadas por condição |

A regra de solução aceitável aparece na página 87 do PDF dos slides (BARBOSA, 2026): atingir uma tolerância em relação a um ótimo de referência. A expressão impressa, `Ψ(xi) ≤ |Ψ(x*) − ε|`, não é adequada, literalmente, para tolerância positiva de um custo a minimizar: se `Ψ(x*)` for o mínimo, reduzir o limiar abaixo dele pode impossibilitar a parada. A interpretação operacional matematicamente consistente é `custo(xi) ≤ custo_referência + ε`, ou `≤ (1+δ)·custo_referência` para tolerância relativa δ. Como o ótimo global do circuito não é fornecido, as rodadas piloto definem o menor custo observado como *melhor conhecido*. δ=1% mede proximidade **apenas desse valor observado**, e as rodadas de avaliação usam sementes distintas das rodadas piloto. Um limite inferior independente, calculado por árvore geradora mínima dos pontos exceto a origem mais as duas menores arestas incidentes à origem (1-tree; HELD; KARP, 1970), ajuda a avaliar o que é demonstrável sobre o ótimo. Esse limite não é um método de otimização pronto nem substitui o GA.

### 2.5 Comparação em 50 dimensões

Foi implementado um GA com indivíduos reais de 50 genes, seleção por torneio, cruzamento SBX com índice de distribuição 1, mutação gaussiana e elitismo. Foram preparados tamanhos de população de 50, 100, 200, 400 e 800, com até 1500 gerações e parada após 250 gerações sem melhora. A comparação usa LRS como método de solução única, com mais avaliações permitidas que na seção 2.2. Uma segunda configuração de LRS usa em cada rodada exatamente o mesmo número de avaliações válidas do GA de população 100 correspondente; candidatos fora do domínio não contam como avaliação da função. Como medida descritiva de aproximação ao resultado final observado, registra-se a primeira geração em que o melhor valor chega a 5% do valor final da própria rodada. Isso não certifica convergência matemática. A qualidade final é interpretada junto com número de avaliações e tempo.

A função desta etapa é `f(x)=10n+sum(i=1..n)[xi^2-10cos(πxi)]`, com `n=50`, conforme a impressão da seção 2.3 do enunciado.

| Parâmetro do GA em 50 dimensões | Valor |
| --- | --- |
| Populações comparadas | 50, 100, 200, 400 e 800 |
| Seleção; cruzamento | Torneio de 3; SBX com índice 1 |
| Mutação | Gaussiana; probabilidade 0,1; escala 0,03 da largura do domínio |
| Elitismo | 2 indivíduos |
| Limite de gerações; paciência | 1500; 250 sem melhora |
| Rodadas | 10 por população e por configuração de LRS |

O enunciado não especifica limites das 50 coordenadas. Foi adotado `[-5,12; 5,12]` por coordenada como **convenção experimental**, porque é o domínio dado para a função 4 e o domínio frequentemente usado na função de Rastrigin convencional (SURJANOVIC; BINGHAM, s.d.). A função da seção 2.3, porém, imprime `cos(πxi)`, enquanto a convencional usa `cos(2πxi)`; a literatura não determina o domínio obrigatório para esta variante. O resultado deve ser lido condicionado à caixa declarada.

## 3. Resultados e discussão

As tabelas completas, calculadas diretamente dos CSVs, estão no Apêndice A e também no arquivo gerado em `resultados/resultados_preliminares.md`.

### 3.1 Seis funções contínuas

Nas 100 rodadas da função esfera, LRS obteve valor médio 268,29 e GRS 45,28; Hill Climbing terminou com média 13.864,02. Esse resultado do Hill Climbing se relaciona ao ponto inicial distante e ao passo pequeno. Na função de duas gaussianas, LRS alcançou valor máximo 2,0031 e GRS 2,0021; Hill Climbing ficou próximo de 1,0064. Essas diferenças mostram a dificuldade de escapar do primeiro pico com busca local iniciada no limite inferior.

**Limitação já demonstrada:** para a função esfera, Hill Climbing parte de `(-100,-100)`. Com deslocamento máximo de 0,1 por coordenada e 1000 iterações, cada coordenada pode avançar no máximo 100 unidades, e isso só ocorreria se todos os passos fossem na direção ideal e tivessem magnitude máxima. Na prática, a amostragem aleatória e a rejeição de movimentos ruins tornam impossível esperar convergência à origem com essa configuração. O resultado deve ser relatado como efeito dos parâmetros obrigatórios.

Na varredura suplementar de parâmetros (100 rodadas por ponto da grade), o Hill Climbing não atingiu erro de até 0,01 com ε entre 0,01 e 0,5 em nenhuma função. Com ε=0,75, a esfera teve 92 sucessos em 100 rodadas e as duas gaussianas tiveram um. Para essas duas funções, 0,75 foi o menor ε com ao menos um sucesso nessa tolerância; somente a esfera atingiu o critério de 50% de sucesso. Ackley, Rastrigin e função 6 tiveram sucessos apenas sob tolerância mais frouxa de 0,1, e a função 5 não teve sucessos em nenhuma das três tolerâncias. Com ε=0,1, o Hill Climbing não atingiu o alvo de erro 0,01 nas seis funções testadas; a varredura ampliada distingue essa limitação do comportamento com passos maiores. O resultado principal exigido pelo enunciado permanece em ε=0,1.

Para LRS, na tolerância 0,01, o menor σ com ao menos um sucesso foi 0,05 na esfera, nas duas gaussianas e nas funções 5 e 6; foi 0,4 em Ackley e Rastrigin. Exigindo pelo menos 50 sucessos em 100 rodadas, o menor σ foi 0,2 na esfera e 0,05 nas duas gaussianas; nenhuma configuração da grade atingiu esse patamar nas outras quatro funções. Um sucesso isolado não demonstra confiabilidade nem determina um parâmetro mínimo universal. As tabelas do apêndice informam as taxas nas três tolerâncias e distinguem os ótimos conhecidos das referências numéricas estimadas.

![Distribuição dos valores finais das seis funções contínuas para Hill Climbing, LRS e GRS](graficos/continuos_100_rodadas.png)

**Figura 1.** Distribuição de 100 rodadas por função e método. A caixa resume mediana e quartis; valores extremos foram ocultados no gráfico para facilitar a leitura e permanecem nos CSVs.

![Taxa de sucesso da Busca Local Aleatória nas seis funções e três tolerâncias](graficos/sensibilidade_lrs.png)

**Figura 2.** Taxa de sucesso nas seis funções para diferentes σ e tolerâncias. Cada ponto resume 100 rodadas; nas funções 2, 5 e 6, a referência é uma estimativa numérica independente.

![Taxa de sucesso do Hill Climbing nas seis funções e três tolerâncias](graficos/sensibilidade_hill.png)

**Figura 3.** Variação suplementar de ε no Hill Climbing, com 100 rodadas por ponto. A linha vertical marca o valor ε=0,1 usado na execução principal exigida pelo enunciado.

### 3.2 Oito rainhas

Para as 8 rainhas, o primeiro sucesso ocorreu em 2.782 iterações. A busca completa encontrou 92 soluções válidas e distintas em 756 reinícios, 999.010 iterações e 73,82 segundos nesta execução.

![Tabuleiro com uma solução válida do problema das oito rainhas](graficos/oito_rainhas.png)

**Figura 4.** Uma solução produzida pela Têmpera Simulada, com uma rainha em cada coluna e nenhum par em ataque.

![Descoberta acumulada das 92 soluções das oito rainhas](graficos/rainhas_descoberta_92.png)

**Figura 4a.** Quantidade acumulada de soluções distintas ao longo dos 756 reinícios. Os degraus finais mostram o custo adicional para encontrar as últimas configurações.

### 3.3 Caixeiro viajante em 3D

No caixeiro viajante, a rota construtiva inicial custou 1.791,99. Em dez rodadas piloto por condição com essa rota, o custo médio foi 1.791,99 sem elitismo e 1.778,44 com dois elites. O melhor custo piloto observado foi 1.757,66, com elitismo. Uma avaliação separada, com dez novas sementes por condição e limiar de 1% sobre o melhor custo piloto (alvo 1.775,24), registrou zero sucessos sem elitismo e cinco com elitismo. Esses cinco ocorreram nas gerações 21, 63, 106, 127 e 354; como não há repetição, a moda de gerações **não é definida nesta amostra**.

Para separar os efeitos da inicialização e do elitismo, foram feitas 30 novas rodadas por cada uma das quatro combinações. Sem rota inicial, o melhor custo acumulado médio foi 4.594,29 com `Ne=0` e 4.608,56 com `Ne=2`; nenhuma rodada atingiu o limiar operacional. Com a rota inicial, essas médias foram 1.791,99 e 1.778,23, respectivamente, e `Ne=2` atingiu o limiar em 14 de 30 rodadas. O melhor custo da população final sem elitismo e com rota inicial foi, em média, 3.240,48: a rota construtiva inserida inicialmente frequentemente se perdeu da população. Com elitismo, o melhor custo da população final coincidiu com o melhor histórico. Assim, nesta configuração, o efeito da rota inicial foi grande, e o efeito do elitismo dependeu dela. As médias sem semente indicam que duas cópias preservadas não bastaram para compensar a falta de uma solução inicial forte em 500 gerações. A moda de gerações continua não definida porque as 14 rodadas bem-sucedidas atingiram o alvo pela primeira vez em gerações distintas; não se alterou a discretização apenas para produzir uma moda.

O limite inferior 1-tree foi 1.247,80. A melhor rota de todos os experimentos custou 1.745,57; a razão entre ela e esse limite é 1,399. Portanto, os resultados **não certificam** que a rota esteja a 5% ou 1% do ótimo. O limite inferior é conservador e essa razão não afirma que a rota esteja de fato 39,9% acima do ótimo.

![Custos finais das rotas do drone com e sem elitismo](graficos/caixeiro_elitismo.png)

**Figura 5.** Dez rodadas piloto por condição do drone com a rota inicial construtiva. Os pontos representam execuções individuais e o traço preto indica a média.

![Comparação do drone com e sem rota inicial e elitismo](graficos/caixeiro_fatorial.png)

**Figura 6.** Trinta rodadas por combinação da rota inicial com `Ne=0` ou `Ne=2`. As caixas resumem a distribuição dos melhores custos acumulados; a linha tracejada é o alvo operacional, definido sobre o melhor custo piloto observado.

![Melhor circuito do drone em três dimensões e projeção no plano XY](graficos/caixeiro_trajeto_3d.png)

**Figura 7.** Melhor rota observada nos experimentos: os 140 pontos selecionados são visitados uma vez, o circuito começa e termina na origem vermelha e a cor indica a ordem dos trechos. A projeção XY auxilia a leitura; o custo é distância euclidiana em 3D e não comprova otimalidade.

### 3.4 Comparação em 50 dimensões

Na função de 50 dimensões, as médias do GA foram 254,96, 175,80, 79,43, 42,50 e 190,23 para populações de 50, 100, 200, 400 e 800. Os tempos médios desta execução foram 2,71 s, 5,55 s, 11,15 s, 21,90 s e 47,20 s; as avaliações por rodada foram 75.050, 150.100, 300.200, 600.400 e 1.200.800, respectivamente. Todas as dez rodadas de cada população chegaram ao teto de 1.500 gerações, sem acionar a parada por 250 gerações sem melhora. A LRS padrão teve média 476,09 em 0,13 s e usou em média 8.507 avaliações. Com exatamente as mesmas 150.100 avaliações do GA de população 100 em cada rodada, a LRS obteve média 443,43 em 2,30 s.

A população 400 apresentou o menor valor médio entre as cinco, mas custou aproximadamente o dobro da população 200. O ganho médio ao passar de 200 para 400 foi 36,93 unidades, ou 12,30 unidades por 100 mil avaliações extras; o aumento de 100 para 200 havia rendido 64,20 por 100 mil avaliações extras. A população 800 foi **dominada pela de 400 neste limite experimental**: usou o dobro das avaliações, mais que o dobro do tempo e terminou com valor médio maior. Os dez valores da população 800 ficaram entre 150,77 e 258,61, acima dos dez valores da população 400, entre 25,14 e 70,10. Assim, 400 é a melhor escolha observada quando se aceita o orçamento de 600.400 avaliações por rodada; 200 oferece menor custo computacional com resultado menos preciso. A população 100 não é indicada como compromisso geral pelos dados. A curva de 400 ainda melhorava entre as gerações 1.400 e 1.500, e a de 800 também; esse ensaio não prova que 400 seja ótimo para outros limites de gerações ou operadores. A primeira geração a até 5% do resultado final da própria rodada ocorreu, em média, nas gerações 634,0, 273,6, 619,8, 1.439,2 e 1.300,4 para os cinco tamanhos. Essa medida descreve aproximação ao resultado observado, não convergência ao ótimo global.

Como referência analítica mínima de armazenamento dos genótipos `float64`, as populações de 50, 100, 200, 400 e 800 indivíduos ocupam 20, 40, 80, 160 e 320 kB; dois vetores de 50 coordenadas para a LRS ocupam 0,8 kB. Esses números excluem descendentes, históricos, objetos Python e memória temporária do NumPy; não são medições de pico de memória.

![Valor objetivo e tempo para cinco tamanhos de população em 50 dimensões](graficos/comparacao_50.png)

**Figura 8.** Na função de 50 dimensões, qualidade e tempo médios por tamanho de população. As linhas mostram a LRS padrão e a LRS com o mesmo número de avaliações válidas do GA de população 100 na rodada correspondente.

![Qualidade por orçamento e ganho marginal na função de 50 dimensões](graficos/comparacao_50_eficiencia.png)

**Figura 9.** Qualidade média do GA em função do número de avaliações, com desvio padrão entre dez rodadas, e redução do custo médio por 100 mil avaliações adicionais em cada aumento de população.

![Curvas de convergência do algoritmo genético em 50 dimensões](graficos/comparacao_50_convergencia.png)

**Figura 10.** Média do melhor valor acumulado em dez rodadas por população ao longo de até 1.500 gerações. Se uma rodada termina antes pelo critério de paciência, seu valor final é mantido na curva para calcular a média.

## 4. Conclusões

**Seis funções contínuas.** Com os parâmetros principais do enunciado, Hill Climbing foi limitado pelo ponto inicial e pelo passo ε=0,1. A varredura suplementar encontrou na esfera o menor ε testado com sucesso robusto de 0,75 sob tolerância 0,01; os menores σ da LRS dependem da função e da tolerância declaradas. As modas sem repetição após arredondamento a duas casas permanecem não definidas.

**Oito rainhas.** A Têmpera Simulada maximizou a aptidão até 28 e encontrou as 92 soluções distintas em 756 reinícios, usando resfriamento geométrico. O custo de busca foi registrado em iterações e tempo.

**Caixeiro viajante em 3D.** O GA produziu circuitos válidos e o cruzamento gerou dois filhos sem repetição de pontos. A rota inicial construtiva teve forte influência; com ela, Ne=2 melhorou o custo médio e atingiu o limiar operacional em 14 de 30 rodadas do experimento fatorial. Sem ela, nenhum dos dois valores de Ne atingiu esse limiar. A geração de primeiro alcance não apresentou moda nessa amostra. A melhor rota observada custou 1.745,57, mas o limite inferior 1-tree não permite afirmar proximidade de 1% ou 5% do ótimo global.

**Comparação em 50 dimensões.** Entre cinco populações, 400 obteve o menor valor médio (42,50) com 600.400 avaliações por rodada; 200 exigiu metade das avaliações, com média 79,43. A população 800 usou o dobro das avaliações da 400 e teve média pior (190,23) no limite de 1.500 gerações. Assim, 400 foi a melhor das configurações testadas para qualidade dentro desse orçamento, e 200 oferece a opção de menor custo. A curva de 400 ainda melhorava no fim; o resultado não define um tamanho universal. O domínio adotado e as tolerâncias permanecem hipóteses experimentais explícitas.

## Referências

- BARBOSA, Paulo Cirillo Souza. *Inteligência Artificial Computacional: Busca e Otimização*. Slides da disciplina. Fortaleza: UNIFOR, 2026.
- BARBOSA, Paulo Cirillo Souza. *Trabalho AV3: Busca/Otimização Meta-heurística*. Enunciado da disciplina, UNIFOR, 2026.
- HELD, Michael; KARP, Richard M. The traveling-salesman problem and minimum spanning trees. *Operations Research*, v. 18, n. 6, p. 1138–1162, 1970. DOI: 10.1287/opre.18.6.1138.
- SURJANOVIC, Sonja; BINGHAM, Derek. *Rastrigin Function*. Virtual Library of Simulation Experiments, Simon Fraser University, s.d. https://www.sfu.ca/~ssurjano/rastr.html. Consulta para o domínio convencional; não determina o domínio da variante do enunciado.
- HANSEN, Nikolaus et al. *COCO: Performance Assessment*. s.d. https://numbbo.github.io/coco-doc/perf-assessment/. Referência metodológica para alvos de precisão e proporção de rodadas bem-sucedidas; os valores de tolerância deste trabalho são escolhas declaradas da equipe.

## Apêndice A — Tabelas completas dos experimentos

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
