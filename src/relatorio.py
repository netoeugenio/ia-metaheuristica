from pathlib import Path
import pandas as pd


def tabela(df, colunas):
    x = df[colunas].copy()
    for c in x.select_dtypes('number'):
        x[c] = x[c].map(lambda v: f'{v:.4f}' if pd.notna(v) else 'não definida')
    for c in x.select_dtypes(exclude='number'):
        if c.startswith('moda_'):
            def mostrar(v, indice):
                if pd.isna(v) or v == 'não definida':
                    return 'não definida'
                partes = str(v).split('; ')
                if len(partes) > 8:
                    return f'{len(partes)} valores empatados (f = {int(df.loc[indice, "freq_moda"])})'
                return '; '.join(f'{float(p):.4f}' for p in partes)
            x[c] = pd.Series((mostrar(v, i) for i, v in x[c].items()), index=x.index)
        else:
            x[c] = x[c].fillna('não definida')
    linhas = ['| ' + ' | '.join(map(str, x.columns)) + ' |',
              '| ' + ' | '.join('---' for _ in x.columns) + ' |']
    linhas += ['| ' + ' | '.join(map(str, row)) + ' |' for row in x.itertuples(index=False, name=None)]
    return '\n'.join(linhas)


def gerar(pasta=Path('resultados')):
    secoes = ['# Resultados experimentais — Busca e otimização meta-heurística',
              '', 'Tabelas geradas a partir dos CSVs. A metodologia, discussão, referências e identificação da equipe estão em `RELATORIO.md`.', '']
    arquivo = pasta/'continuos_resumo.csv'
    if arquivo.exists():
        df = pd.read_csv(arquivo)
        notas_modas = []
        for linha in df.itertuples():
            if pd.notna(linha.moda_arredondada_2_casas) and int(linha.n_modas) > 8:
                lista = '; '.join(f'{float(v):.4f}' for v in
                                  str(linha.moda_arredondada_2_casas).split('; '))
                notas_modas.append(f'{linha.problema} / {linha.metodo}: {linha.n_modas} valores empatados (f = {linha.freq_moda}): {lista}.')
        secoes += ['## Otimização contínua', '',
                   'Cem rodadas independentes por função e método. A moda foi calculada após arredondar a função objetivo a duas casas decimais.', '',
                   tabela(df, ['problema','metodo','media','desvio','melhor','moda_arredondada_2_casas','iteracoes_medias']), '',
                   *notas_modas, '']
    arquivo = pasta/'rainhas_primeira.csv'
    sens = pasta/'sensibilidade_resumo.csv'
    if sens.exists():
        secoes += ['### Sensibilidade de parâmetros', '',
                   'Taxas de sucesso com tolerâncias absolutas 0,1, 0,01 e 0,001. Nas funções 2, 5 e 6, a referência é o melhor valor de uma malha numérica refinada, não um ótimo provado.', '',
                   tabela(pd.read_csv(sens), ['problema','metodo','parametro','referencia','taxa_sucesso_0.1','taxa_sucesso_0.01','taxa_sucesso_0.001','media','melhor']), '']
    menores = pasta/'sensibilidade_menores.csv'
    if menores.exists():
        secoes += ['### Menores parâmetros observados na grade', '',
                   '`menor_com_sucesso` exige pelo menos 1 sucesso em 100; `menor_com_50pct` exige pelo menos 50 sucessos. "Não definida" significa que nenhum parâmetro da grade atendeu ao critério.', '',
                   tabela(pd.read_csv(menores), ['problema','metodo','tolerancia','menor_com_sucesso','menor_com_50pct']), '']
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
    fatorial = pasta/'caixeiro_fatorial_resumo.csv'
    if fatorial.exists():
        dados_fatoriais = pd.read_csv(fatorial)
        rodadas = int(dados_fatoriais.rodadas.iloc[0])
        secoes += ['### Efeito da rota inicial e do elitismo', '',
                   f'{rodadas} rodadas por condição, com as mesmas sementes entre condições. O alvo é 1% acima do melhor custo das rodadas piloto independentes. A moda só é informada se uma geração de primeiro alcance se repetir.', '',
                   tabela(dados_fatoriais,
                         ['usar_semente','elitismo','rodadas','custo_medio','melhor_custo',
                          'custo_final_populacao_medio','sucessos','mediana_geracoes',
                          'moda_geracoes','tempo_medio']), '']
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
                         tempo_medio=('segundos','mean'),
                         geracao_5pct_media=('geracao_5pct','mean')),
                         ['metodo','populacao','valor_medio','melhor_valor','avaliacoes_medias',
                          'tempo_medio','geracao_5pct_media']), '']
        ga = df[df.metodo == 'ga_50'].groupby('populacao', as_index=False).agg(
            valor=('valor','mean'), avaliacoes=('avaliacoes','mean'),
            segundos=('segundos','mean')).sort_values('populacao')
        incrementos = []
        for i in range(1, len(ga)):
            anterior, atual = ga.iloc[i-1], ga.iloc[i]
            ganho = anterior.valor-atual.valor
            extra = atual.avaliacoes-anterior.avaliacoes
            incrementos.append(dict(de_populacao=int(anterior.populacao),
                                    para_populacao=int(atual.populacao),
                                    reducao_valor=ganho,
                                    reducao_relativa=ganho/anterior.valor,
                                    avaliacoes_extras=extra,
                                    ganho_por_100mil_avaliacoes=ganho/extra*100000,
                                    segundos_extras=atual.segundos-anterior.segundos))
        secoes += ['### Ganho por ampliação da população', '',
                   'Valores positivos indicam redução do custo médio; `reducao_relativa` é uma fração (0,31 = 31%). A coluna por 100 mil avaliações permite comparar o ganho marginal entre incrementos de tamanhos diferentes.', '',
                   tabela(pd.DataFrame(incrementos),
                          ['de_populacao','para_populacao','reducao_valor',
                           'reducao_relativa','avaliacoes_extras',
                           'ganho_por_100mil_avaliacoes','segundos_extras']), '']
    (pasta/'resultados_preliminares.md').write_text('\n'.join(secoes), encoding='utf-8')


if __name__ == '__main__':
    gerar()
