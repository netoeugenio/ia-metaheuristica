"""Gera um rascunho de resultados a partir dos CSVs, sem inventar medições."""
from pathlib import Path
import pandas as pd


def tabela(df, colunas):
    x = df[colunas].copy()
    for c in x.select_dtypes('number'):
        x[c] = x[c].map(lambda v: f'{v:.4f}' if pd.notna(v) else 'não definida')
    linhas = ['| ' + ' | '.join(map(str, x.columns)) + ' |',
              '| ' + ' | '.join('---' for _ in x.columns) + ' |']
    linhas += ['| ' + ' | '.join(map(str, row)) + ' |' for row in x.itertuples(index=False, name=None)]
    return '\n'.join(linhas)


def gerar(pasta=Path('resultados')):
    secoes = ['# Resultados preliminares — Busca e otimização meta-heurística',
              '', 'Este arquivo é gerado somente com experimentos executados. Completar as seções de metodologia, discussão, referências e identificação da equipe antes da entrega.', '']
    arquivo = pasta/'continuos_resumo.csv'
    if arquivo.exists():
        df = pd.read_csv(arquivo)
        secoes += ['## Otimização contínua', '',
                   'Cem rodadas independentes por função e método. A moda foi calculada após arredondar a função objetivo a duas casas decimais.', '',
                   tabela(df, ['problema','metodo','media','desvio','melhor','moda_arredondada_2_casas','iteracoes_medias']), '']
    arquivo = pasta/'rainhas_primeira.csv'
    sens = pasta/'sensibilidade_resumo.csv'
    if sens.exists():
        secoes += ['### Sensibilidade de parâmetros', '',
                   'Taxas de sucesso com tolerâncias absolutas 0,1, 0,01 e 0,001 para funções de ótimo conhecido igual a zero.', '',
                   tabela(pd.read_csv(sens), ['problema','metodo','parametro','taxa_sucesso_0.1','taxa_sucesso_0.01','taxa_sucesso_0.001','media','melhor']), '']
    if arquivo.exists():
        secoes += ['## Oito rainhas', '', tabela(pd.read_csv(arquivo), ['solucao','aptidao','iteracoes','segundos']), '']
    arquivo = pasta/'rainhas_custo.csv'
    if arquivo.exists():
        secoes += ['### Busca das 92 soluções', '', tabela(pd.read_csv(arquivo), ['encontradas','rodadas','iteracoes','segundos']), '']
    arquivo = pasta/'caixeiro_rodadas.csv'
    if arquivo.exists():
        df = pd.read_csv(arquivo)
        secoes += ['## Caixeiro viajante 3D', '',
                   'Foram selecionados 35 pontos por região do CSV, mais a origem. O custo representa o circuito fechado em distância euclidiana.', '',
                   tabela(df.groupby('elitismo',as_index=False).agg(custo_medio=('custo','mean'),
                         melhor_custo=('custo','min'), geracoes_medias=('geracoes','mean'),
                         tempo_medio=('segundos','mean')),
                         ['elitismo','custo_medio','melhor_custo','geracoes_medias','tempo_medio']), '']
    limite = pasta/'caixeiro_limite_inferior.csv'
    if limite.exists():
        secoes += ['### Limite inferior independente', '',
                   'A 1-tree fornece limite inferior, sem provar que a melhor rota é ótima. O campo `diferenca_relativa_maxima` é um limite superior conservador para a lacuna relativa, não o erro real.', '',
                   tabela(pd.read_csv(limite), ['limite_inferior','melhor_rota','diferenca_relativa_maxima','alvo_certificado','melhor_atinge']), '']
    arquivo = pasta/'comparacao_50.csv'
    aceitabilidade = pasta/'caixeiro_aceitabilidade_resumo.csv'
    if aceitabilidade.exists():
        secoes += ['### Limiar operacional sobre o melhor conhecido', '',
                   'Referência = melhor custo das rodadas piloto; alvo = referência × 1,01. As rodadas de avaliação usam outras sementes. Não representa ótimo global comprovado.', '',
                   tabela(pd.read_csv(aceitabilidade),
                         ['elitismo','referencia','erro_relativo','alvo','sucessos','rodadas','moda_geracoes']), '']
    if arquivo.exists():
        df = pd.read_csv(arquivo)
        secoes += ['## Comparação em 50 dimensões', '',
                   tabela(df.groupby(['metodo','populacao'],as_index=False).agg(valor_medio=('valor','mean'),
                         melhor_valor=('valor','min'), avaliacoes_medias=('avaliacoes','mean'),
                         tempo_medio=('segundos','mean')),
                         ['metodo','populacao','valor_medio','melhor_valor','avaliacoes_medias','tempo_medio']), '']
    (pasta/'resultados_preliminares.md').write_text('\n'.join(secoes), encoding='utf-8')


if __name__ == '__main__':
    gerar()
