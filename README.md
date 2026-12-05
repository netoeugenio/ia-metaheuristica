# Busca e otimização meta-heurística — AV3

Projeto em Python para os experimentos do enunciado da disciplina de Inteligência Artificial da UNIFOR. Os métodos de busca, a Têmpera Simulada e os operadores genéticos foram implementados neste repositório. **NumPy** apoia operações numéricas, **pandas** lê os dados e produz tabelas, e **Matplotlib** gera os gráficos do relatório. Não se usa biblioteca com algoritmos de otimização prontos.

## Organização

```text
dados/CaixeiroGruposGA.csv   coordenadas 3D e grupo; grupo 0 é a origem
src/funcoes.py               funções objetivo, limites e sentido da otimização
src/continuo.py              Hill Climbing, LRS e GRS
src/rainhas.py               Têmpera Simulada para 8 rainhas
src/caixeiro.py              GA de permutações para o drone
src/comparacao.py            GA real com SBX e mutação gaussiana
src/experimentos.py          execução e exportação dos resultados
src/sensibilidade.py         varredura de ε e σ nas seis funções
src/estatistica.py           cálculo determinístico das modas
src/resumos.py              regeneração dos resumos sem refazer experimentos
src/graficos.py              figuras geradas dos CSVs
src/relatorio.py             tabelas do apêndice
RELATORIO.md                 relatório com métodos, resultados e conclusões
RELATORIO.pdf                versão pronta para leitura, com gráficos incorporados
scripts/gerar_relatorio_pdf.py  gerador reproduzido do PDF para revisão
resultados/                 tabelas e dados experimentais versionados
graficos/                   figuras geradas a partir dos resultados
graficos/caixeiro_trajeto_3d.png  melhor circuito do drone em 3D e projeção XY
```

## Como abrir o relatório

Abra `RELATORIO.pdf` para ler ou enviar o relatório com os gráficos incorporados. O PDF funciona mesmo sem extrair o ZIP. Para editar `RELATORIO.md`, extraia o ZIP inteiro, abra a pasta do projeto no VS Code e use **Ctrl+Shift+V** para visualizar a prévia Markdown. As imagens do Markdown usam caminhos relativos à pasta `graficos/`; ao abrir somente o `.md` de dentro do ZIP, elas podem não aparecer. Se os acentos forem exibidos incorretamente, use **Reopen with Encoding → UTF-8** no VS Code.

## Instalação e execução

```powershell
uv venv --python 3.13 .venv
uv pip install --python .venv\Scripts\python.exe -r requirements.txt
.venv\Scripts\python -m src.experimentos continuos --rodadas 100
.venv\Scripts\python -m src.experimentos rainhas --rainhas-92
.venv\Scripts\python -m src.experimentos caixeiro --rodadas 10
.venv\Scripts\python -m src.experimentos caixeiro_fatorial --rodadas 30
.venv\Scripts\python -m src.aceitabilidade
.venv\Scripts\python -m src.limite_caixeiro
.venv\Scripts\python -m src.experimentos comparacao --rodadas 10
.venv\Scripts\python -m src.sensibilidade
.venv\Scripts\python -m src.relatorio
.venv\Scripts\python -m src.consolidar
.venv\Scripts\python -m src.graficos
.venv\Scripts\python -m unittest discover -s tests
```

Para corrigir apenas os resumos a partir dos CSVs brutos existentes, execute `.venv\Scripts\python -m src.resumos` e depois `.venv\Scripts\python -m src.consolidar`. As modas usam valores arredondados a duas casas nas funções contínuas; empates são listados em ordem crescente, separados por `; `. Sem repetição, a célula do CSV fica vazia. `n_modas` e `freq_moda` registram a quantidade de modas e sua frequência máxima.

O gerador do PDF foi **recriado** a partir do script local usado na preparação anterior e incluído em `scripts/` para tornar a geração reproduzível. Com ReportLab instalado separadamente (`python -m pip install reportlab`), execute `python scripts/gerar_relatorio_pdf.py .`; ele produz `RELATORIO_novo.pdf` para comparação e não substitui `RELATORIO.pdf`.

`--semente` altera a semente inicial (padrão 87897), `--saida` escolhe a pasta de saída e `--csv` escolhe o arquivo de cidades. `--alvo-caixeiro` habilita parada por custo aceitável **somente quando esse custo tiver sido definido**. A execução completa das 92 soluções pode demorar. A função impõe limite de rodadas para evitar laço infinito e registra quantas soluções foram obtidas.

## Decisões de modelagem

- Na parte contínua, cada combinação de função e método é executada 100 vezes, com até 1000 iterações por rodada e parada após 200 iterações sem melhora. As sementes são independentes e determinísticas.
- Hill Climbing começa no limite inferior e usa perturbação uniforme por coordenada em `[-ε, ε]`, com ε=0,1. LRS usa ruído normal por coordenada com σ=0,2. GRS sorteia uniformemente no domínio. Candidatos fora da caixa são rejeitados.
- A moda de resultados reais exatos em geral não existe de modo útil; a tabela usa valores arredondados a duas casas, além de média, desvio, melhor valor, iterações e tempo. A escolha do arredondamento deve ser informada no relatório.
- A análise de sensibilidade percorre grades explícitas de ε e σ para as seis funções. A execução principal mantém ε=0,1; a varredura suplementar de Hill Climbing inclui valores maiores para verificar alcance do ótimo. Nas funções 1, 3 e 4 o ótimo conhecido é zero; nas funções 2, 5 e 6 a referência é estimada por malha numérica refinada. Relata sucesso em três precisões absolutas: 0,1; 0,01; 0,001, e os menores parâmetros observados com pelo menos 1% ou 50% de sucesso. Isso não prova um mínimo matemático global dos parâmetros.
- Em 8 rainhas, um vetor com 8 linhas (0 a 7) representa uma rainha por coluna. A aptidão é `28 - pares atacantes`; o ótimo vale 28. Estado corrente e melhor estado são mantidos separadamente.
- No drone, selecionam-se 35 pontos de cada região (140 ao todo) e a origem é fixa. Cada cromossomo é uma permutação dos índices 1 a 140; a rota sempre começa e termina em 0. A distância é euclidiana em 3D. O cruzamento de dois pontos produz dois filhos sem genes repetidos. O experimento original usa uma rota de vizinho mais próximo como semente. Um experimento fatorial adicional compara populações com e sem essa rota, cada uma com elitismo de 0 e 2 indivíduos, em 30 rodadas por condição.
- Na comparação de 50 dimensões, o GA utiliza SBX com índice de distribuição 1 e mutação gaussiana; tamanhos de população 50, 100, 200, 400 e 800 são comparados com LRS. Há também uma LRS com orçamento de avaliações igual ao GA de 100 indivíduos. A função desta seção usa `cos(πx)` conforme impresso no enunciado, diferente da função 4.
- A seção de 50 dimensões não informa limites para `x`; foi adotada a caixa `[-5,12; 5,12]` por coordenada, a mesma da função 4. O relatório identifica essa caixa como hipótese experimental, não como regra definida pelo professor.

## Decisões e limites do enunciado

1. A instrução para determinar o menor σ do GRS conflita com sua definição uniforme, que não usa σ. Não foi inventado um σ para GRS.
2. A fórmula da função 5 foi conferida visualmente na página 4 do enunciado: `x1·cos(x1)/20 + 2·exp(-x1²-(x2-1)²) + 0,01·x1·x2`. O denominador 20 não é um expoente.
3. A regra de solução aceitável foi localizada na página 87 do PDF dos slides: parar dentro de uma tolerância de um ótimo de referência. Como o ótimo do circuito não foi fornecido, `src/aceitabilidade.py` usa o melhor custo observado em rodadas piloto como referência operacional e tolerância relativa de 1%; as rodadas de avaliação usam outras sementes. Isto mede alcance do melhor valor conhecido, não prova otimalidade global. `src/limite_caixeiro.py` calcula um limite inferior 1-tree independente. `--alvo-caixeiro` permite usar outro limiar confirmado.
4. O enunciado pede o menor ε e σ que encontram o ótimo, mas não define tolerância numérica para “encontra”. A varredura relata três precisões absolutas declaradas: 0,1; 0,01; e 0,001.
5. Se o professor informar posteriormente um domínio específico para a função de 50 dimensões, atualizar a configuração e repetir essa comparação.

## Entrega

Enviar **código e relatório**. O relatório contém título, resumo, introdução, metodologia, resultados, conclusões e referências. Os exemplos de aula orientam a abordagem, mas não são apresentados como código autoral da equipe.
