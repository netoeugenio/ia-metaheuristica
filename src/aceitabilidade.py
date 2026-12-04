"""Analisa geração de alcance de um custo aceitável relativo a referência piloto."""
from pathlib import Path
import numpy as np
import pandas as pd
from .caixeiro import carregar_pontos, distancia, genetico


def resumir(df: pd.DataFrame) -> pd.DataFrame:
    referencia = float(df.referencia.iloc[0])
    erro_relativo = float(df.erro_relativo.iloc[0])
    alvo = float(df.alvo.iloc[0])
    resumo = []
    for elitismo, grupo in df.groupby('elitismo'):
        atingidos = grupo.loc[grupo.atingiu, 'geracoes']
        contagens = atingidos.value_counts()
        moda = (int(contagens.index[0]) if len(contagens) and contagens.iloc[0] > 1
                else np.nan)
        resumo.append(dict(elitismo=elitismo, referencia=referencia,
                           erro_relativo=erro_relativo, alvo=alvo,
                           sucessos=len(atingidos), rodadas=len(grupo),
                           moda_geracoes=moda))
    return pd.DataFrame(resumo)


def executar(csv=Path('dados/CaixeiroGruposGA.csv'), saida=Path('resultados'),
            semente=87897, rodadas=10, erro_relativo=.01):
    piloto = pd.read_csv(saida/'caixeiro_rodadas.csv')
    referencia = float(piloto.custo.min())
    alvo = referencia*(1+erro_relativo)
    pontos = carregar_pontos(csv, 35, np.random.default_rng(semente))
    dist = distancia(pontos)
    linhas = []
    # Novas sementes: as rodadas de avaliação não participam da definição
    # da referência. Reusar as sementes piloto garantiria sucesso circular.
    for elitismo in (0, 2):
        for rodada in range(rodadas):
            r = genetico(dist, np.random.default_rng(semente+1_000_000+rodada),
                         elitismo=elitismo, alvo=alvo)
            linhas.append(dict(elitismo=elitismo, rodada=rodada+1,
                               referencia=referencia, erro_relativo=erro_relativo,
                               alvo=alvo, atingiu=r.custo <= alvo,
                               geracoes=r.geracoes, custo=r.custo))
    df = pd.DataFrame(linhas)
    df.to_csv(saida/'caixeiro_aceitabilidade.csv', index=False)
    resumir(df).to_csv(saida/'caixeiro_aceitabilidade_resumo.csv', index=False)


if __name__ == '__main__':
    executar()
