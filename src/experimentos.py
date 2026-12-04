"""CLI: produz tabelas CSV reproduzíveis por sementes independentes."""
import argparse
from pathlib import Path
from time import perf_counter
import numpy as np
import pandas as pd
from .funcoes import CONTINUOS, COMPARACAO
from .continuo import buscar
from .rainhas import tempera, descobrir_92
from .caixeiro import carregar_pontos, distancia, genetico, rota_vizinho_mais_proximo, custo
from .comparacao import genetico_real


def moda_aproximada(valores, casas=2):
    serie = pd.Series(valores).round(casas)
    contagens = serie.value_counts()
    return float(contagens.index[0]) if contagens.iloc[0] > 1 else float('nan')


def executar_continuos(saida: Path, rodadas: int, semente: int):
    linhas = []
    for pi, problema in enumerate(CONTINUOS):
        for mi, metodo in enumerate(('hill','lrs','grs')):
            for rodada in range(rodadas):
                rng = np.random.default_rng(semente + pi*100000 + mi*10000 + rodada)
                inicio = perf_counter()
                r = buscar(problema, metodo, rng)
                linhas.append(dict(problema=problema.nome, metodo=metodo, rodada=rodada+1,
                                  x1=r.x[0], x2=r.x[1], valor=r.valor,
                                  iteracoes=r.iteracoes, avaliacoes=r.avaliacoes,
                                  segundos=perf_counter()-inicio))
    df = pd.DataFrame(linhas)
    df.to_csv(saida/'continuos_rodadas.csv', index=False)
    resumo = df.groupby(['problema','metodo']).agg(media=('valor','mean'),
             desvio=('valor','std'), melhor=('valor','min'),
             iteracoes_medias=('iteracoes','mean'), tempo_total=('segundos','sum')).reset_index()
    for p in CONTINUOS:
        idx = resumo.problema == p.nome
        resumo.loc[idx, 'melhor'] = df[df.problema == p.nome].groupby('metodo').valor.agg(
            'min' if p.sentido == 'min' else 'max').reindex(resumo.loc[idx,'metodo']).to_numpy()
    resumo['moda_arredondada_2_casas'] = [moda_aproximada(df[(df.problema == a)&(df.metodo == b)].valor)
                                        for a,b in zip(resumo.problema,resumo.metodo)]
    resumo.to_csv(saida/'continuos_resumo.csv', index=False)


def executar_rainhas(saida, semente, todas=False):
    rng = np.random.default_rng(semente)
    inicio = perf_counter()
    r = tempera(rng)
    pd.DataFrame([dict(solucao=' '.join(map(str,r.solucao)), aptidao=r.aptidao,
                       iteracoes=r.iteracoes, segundos=perf_counter()-inicio)]).to_csv(
                           saida/'rainhas_primeira.csv', index=False)
    if todas:
        inicio = perf_counter()
        solucoes, rodadas, iteracoes = descobrir_92(rng)
        pd.DataFrame([dict(solucao=' '.join(map(str,x)), rodada_descoberta=rd)
                      for x,rd in solucoes.items()]).to_csv(saida/'rainhas_92.csv', index=False)
        pd.DataFrame([dict(encontradas=len(solucoes), rodadas=rodadas,
                           iteracoes=iteracoes, segundos=perf_counter()-inicio)]).to_csv(
                               saida/'rainhas_custo.csv', index=False)


def executar_caixeiro(saida, csv, semente, rodadas=10, alvo=None):
    pontos = carregar_pontos(csv, 35, np.random.default_rng(semente))
    pd.DataFrame(pontos, columns=['x','y','z']).to_csv(saida/'pontos_selecionados.csv', index=False)
    dist = distancia(pontos)
    custo_semente = custo(rota_vizinho_mais_proximo(dist), dist)
    linhas = []
    for elitismo in (0, 2):
        for rodada in range(rodadas):
            inicio = perf_counter()
            r = genetico(dist, np.random.default_rng(semente+rodada),
                         elitismo=elitismo, alvo=alvo)
            linhas.append(dict(elitismo=elitismo, rodada=rodada+1,
                               custo_semente=custo_semente, custo=r.custo,
                               geracoes=r.geracoes, segundos=perf_counter()-inicio,
                               rota=' '.join(map(str,r.rota))))
    pd.DataFrame(linhas).to_csv(saida/'caixeiro_rodadas.csv', index=False)


def executar_comparacao(saida, semente, rodadas=10):
    linhas = []
    curvas = []
    for metodo in ('ga_50','lrs_50','lrs_50_mesmo_orcamento'):
        for tamanho in ((50,100,200) if metodo == 'ga_50' else (1,)):
            for rodada in range(rodadas):
                rng = np.random.default_rng(semente+10000*tamanho+rodada)
                inicio = perf_counter()
                if metodo == 'ga_50':
                    r = genetico_real(rng, populacao=tamanho)
                    valor, iteracoes, avaliacoes = r.valor, r.geracoes, r.avaliacoes
                    curvas.extend(dict(populacao=tamanho, rodada=rodada+1,
                                       geracao=i, valor=v)
                                  for i, v in enumerate(r.historico))
                else:
                    igual = metodo == 'lrs_50_mesmo_orcamento'
                    r = buscar(COMPARACAO, 'lrs', rng,
                               max_iter=100000 if igual else 30000,
                               paciencia=100001 if igual else 3000,
                               sigma=.2,
                               max_avaliacoes=30100 if igual else None)
                    if igual and r.avaliacoes != 30100:
                        raise RuntimeError('LRS não atingiu o orçamento de 30.100 avaliações')
                    valor, iteracoes, avaliacoes = r.valor, r.iteracoes, r.avaliacoes
                linhas.append(dict(metodo=metodo, populacao=tamanho, rodada=rodada+1,
                                   valor=valor, iteracoes=iteracoes,
                                   avaliacoes=avaliacoes, segundos=perf_counter()-inicio))
    pd.DataFrame(linhas).to_csv(saida/'comparacao_50.csv', index=False)
    pd.DataFrame(curvas).to_csv(saida/'comparacao_50_convergencia.csv', index=False)


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('etapa', choices=['continuos','rainhas','caixeiro','comparacao','tudo'])
    ap.add_argument('--csv', type=Path, default=Path('dados/CaixeiroGruposGA.csv'))
    ap.add_argument('--saida', type=Path, default=Path('resultados'))
    ap.add_argument('--semente', type=int, default=87897)
    ap.add_argument('--rodadas', type=int, default=100)
    ap.add_argument('--rainhas-92', action='store_true')
    ap.add_argument('--alvo-caixeiro', type=float, default=None)
    args = ap.parse_args()
    args.saida.mkdir(parents=True, exist_ok=True)
    if args.etapa in ('continuos','tudo'):
        executar_continuos(args.saida, args.rodadas, args.semente)
    if args.etapa in ('rainhas','tudo'):
        executar_rainhas(args.saida, args.semente, args.rainhas_92)
    if args.etapa in ('caixeiro','tudo'):
        executar_caixeiro(args.saida, args.csv, args.semente, args.rodadas, args.alvo_caixeiro)
    if args.etapa in ('comparacao','tudo'):
        executar_comparacao(args.saida, args.semente, args.rodadas)


if __name__ == '__main__':
    main()
