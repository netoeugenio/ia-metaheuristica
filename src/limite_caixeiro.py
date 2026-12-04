from pathlib import Path
import numpy as np
import pandas as pd
from .caixeiro import distancia


def limite_1_arvore(dist: np.ndarray, raiz: int = 0) -> float:
    """Toda rota contém uma 1-árvore; seu menor custo é limite inferior."""
    n = len(dist)
    if n < 3 or dist.shape != (n, n):
        raise ValueError('Esperada matriz quadrada com pelo menos 3 pontos')
    vertices = np.array([i for i in range(n) if i != raiz])
    arvore = np.zeros(n, dtype=bool)
    arvore[vertices[0]] = True
    menor = dist[vertices[0]].copy()
    peso = 0.
    for _ in range(len(vertices)-1):
        candidatos = np.where(~arvore, menor, np.inf)
        candidatos[raiz] = np.inf
        v = int(np.argmin(candidatos))
        peso += float(candidatos[v])
        arvore[v] = True
        menor = np.minimum(menor, dist[v])
    duas = np.partition(dist[raiz, vertices], 1)[:2]
    return peso + float(duas.sum())


def analisar(saida=Path('resultados'), tolerancia=.01):
    pontos = pd.read_csv(saida/'pontos_selecionados.csv').to_numpy(float)
    lb = limite_1_arvore(distancia(pontos))
    arquivos = ('caixeiro_rodadas.csv', 'caixeiro_aceitabilidade.csv',
                'caixeiro_fatorial_rodadas.csv')
    melhor = min(float(pd.read_csv(saida/nome).custo.min())
                 for nome in arquivos if (saida/nome).exists())
    alvo_certificado = (1+tolerancia)*lb
    pd.DataFrame([dict(limite_inferior=lb, melhor_rota=melhor,
                       diferenca_relativa_maxima=(melhor/lb-1),
                       tolerancia=tolerancia,
                       alvo_certificado=alvo_certificado,
                       melhor_atinge=melhor <= alvo_certificado)]).to_csv(
                           saida/'caixeiro_limite_inferior.csv', index=False)


if __name__ == '__main__':
    analisar()
