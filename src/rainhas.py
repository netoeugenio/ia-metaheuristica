"""Têmpera Simulada para 8 rainhas: uma linha (0..7) por coluna."""
from dataclasses import dataclass
import numpy as np


def ataques(x: np.ndarray) -> int:
    return sum(x[a] == x[b] or abs(int(x[a])-int(x[b])) == b-a
               for a in range(8) for b in range(a+1, 8))


def aptidao(x: np.ndarray) -> int:
    return 28 - ataques(x)


def vizinho(x: np.ndarray, rng: np.random.Generator) -> np.ndarray:
    """Move uma única rainha dentro da própria coluna."""
    y = x.copy()
    coluna = int(rng.integers(8))
    passo = int(rng.integers(1, 8))
    y[coluna] = (y[coluna] + passo) % 8
    return y


@dataclass
class ResultadoRainhas:
    solucao: np.ndarray
    aptidao: int
    iteracoes: int


def tempera(rng: np.random.Generator, max_iter: int = 3000,
            temperatura: float = 20., decaimento: float = .995) -> ResultadoRainhas:
    atual = rng.integers(0, 8, size=8)
    f_atual = aptidao(atual)
    melhor, f_melhor = atual.copy(), f_atual
    t = temperatura
    for it in range(1, max_iter+1):
        if f_melhor == 28:
            return ResultadoRainhas(melhor, f_melhor, it-1)
        candidato = vizinho(atual, rng)
        f_candidato = aptidao(candidato)
        delta = f_candidato - f_atual
        if delta >= 0 or rng.random() < np.exp(delta / max(t, 1e-12)):
            atual, f_atual = candidato, f_candidato
            if f_atual > f_melhor:
                melhor, f_melhor = atual.copy(), f_atual
        t *= decaimento
    return ResultadoRainhas(melhor, f_melhor, max_iter)


def descobrir_92(rng: np.random.Generator, limite_rodadas: int = 200000):
    """Reinicia a têmpera até achar 92 vetores distintos; limite evita execução infinita."""
    solucoes: dict[tuple[int, ...], int] = {}
    iteracoes = 0
    for rodada in range(1, limite_rodadas+1):
        resultado = tempera(rng)
        iteracoes += resultado.iteracoes
        if resultado.aptidao == 28:
            solucoes.setdefault(tuple(map(int, resultado.solucao)), rodada)
        if len(solucoes) == 92:
            return solucoes, rodada, iteracoes
    return solucoes, limite_rodadas, iteracoes
