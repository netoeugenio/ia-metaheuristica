from dataclasses import dataclass
import numpy as np
import pandas as pd


def carregar_pontos(caminho, por_regiao: int, rng: np.random.Generator) -> np.ndarray:
    if not 30 < por_regiao < 60:
        raise ValueError('O enunciado exige 30 < Npontos < 60')
    dados = pd.read_csv(caminho, header=None, names=['x', 'y', 'z', 'grupo'])
    if dados.shape[1] != 4 or dados.isna().any().any():
        raise ValueError('CSV precisa de x,y,z,grupo sem valores ausentes')
    origem = dados.loc[dados.grupo == 0, ['x','y','z']].to_numpy(float)
    if len(origem) != 1:
        raise ValueError('Esperada uma origem no grupo 0')
    regioes = []
    for grupo in sorted(set(dados.grupo) - {0}):
        pontos = dados.loc[dados.grupo == grupo, ['x','y','z']].to_numpy(float)
        if len(pontos) < por_regiao:
            raise ValueError(f'Grupo {grupo} não tem {por_regiao} pontos')
        regioes.append(pontos[rng.choice(len(pontos), por_regiao, replace=False)])
    return np.vstack([origem, *regioes])


def distancia(pontos: np.ndarray) -> np.ndarray:
    return np.linalg.norm(pontos[:, None, :] - pontos[None, :, :], axis=2)


def custo(rota: np.ndarray, dist: np.ndarray) -> float:
    circuito = np.r_[0, rota, 0]
    return float(np.sum(dist[circuito[:-1], circuito[1:]]))


def rota_vizinho_mais_proximo(dist: np.ndarray) -> np.ndarray:
    restantes = set(range(1, len(dist)))
    rota = []
    atual = 0
    while restantes:
        proximo = min(restantes, key=lambda i: (dist[atual, i], i))
        rota.append(proximo)
        restantes.remove(proximo)
        atual = proximo
    return np.asarray(rota, dtype=int)


def torneio(pop: list[np.ndarray], custos: np.ndarray, rng: np.random.Generator, n: int = 3):
    idx = rng.choice(len(pop), n, replace=False)
    return pop[idx[np.argmin(custos[idx])]]


def cruzar(pai: np.ndarray, mae: np.ndarray,
           rng: np.random.Generator) -> tuple[np.ndarray, np.ndarray]:
    a, b = sorted(rng.choice(len(pai)+1, 2, replace=False))
    def completar(origem, complemento):
        filho = np.full(len(origem), -1, dtype=int)
        filho[a:b] = origem[a:b]
        usados = set(map(int, filho[a:b]))
        restantes = (int(g) for g in complemento if int(g) not in usados)
        for i in list(range(0, a)) + list(range(b, len(origem))):
            filho[i] = next(restantes)
        return filho
    return completar(pai, mae), completar(mae, pai)


def mutar(rota: np.ndarray, rng: np.random.Generator, prob: float = .01) -> np.ndarray:
    filho = rota.copy()
    if rng.random() < prob:
        a, b = rng.choice(len(filho), 2, replace=False)
        filho[a], filho[b] = filho[b], filho[a]
    return filho


@dataclass
class ResultadoGA:
    rota: np.ndarray
    custo: float
    geracoes: int
    historico: list[float]
    custo_final_populacao: float


def genetico(dist: np.ndarray, rng: np.random.Generator, populacao: int = 100,
             max_geracoes: int = 500, elitismo: int = 2,
             alvo: float | None = None, usar_semente: bool = True) -> ResultadoGA:
    if not 0 <= elitismo < populacao or populacao < 3:
        raise ValueError('População/elitismo inválidos')
    genes = np.arange(1, len(dist))
    pop = [rng.permutation(genes) for _ in range(populacao)]
    if usar_semente:
        pop[0] = rota_vizinho_mais_proximo(dist)
    melhor_rota, melhor_custo = None, float('inf')
    historico = []
    for geracao in range(max_geracoes+1):
        custos = np.array([custo(r, dist) for r in pop])
        ordem = np.argsort(custos)
        if custos[ordem[0]] < melhor_custo:
            melhor_rota, melhor_custo = pop[ordem[0]].copy(), float(custos[ordem[0]])
        historico.append(melhor_custo)
        if geracao == max_geracoes or (alvo is not None and melhor_custo <= alvo):
            return ResultadoGA(melhor_rota, melhor_custo, geracao, historico,
                               float(custos[ordem[0]]))
        filhos = [pop[i].copy() for i in ordem[:elitismo]]
        while len(filhos) < populacao:
            pai = torneio(pop, custos, rng)
            mae = torneio(pop, custos, rng)
            for filho in cruzar(pai, mae, rng):
                filhos.append(mutar(filho, rng))
                if len(filhos) == populacao:
                    break
        pop = filhos
    raise AssertionError('Inalcançável')
