"""Hill Climbing, LRS e GRS implementados sem bibliotecas de otimização."""
from dataclasses import dataclass
import numpy as np
from .funcoes import Problema


@dataclass
class Resultado:
    x: np.ndarray
    valor: float
    iteracoes: int
    avaliacoes: int


def buscar(problema: Problema, metodo: str, rng: np.random.Generator,
           max_iter: int = 1000, paciencia: int = 200,
           epsilon: float = 0.1, sigma: float = 0.2,
           max_avaliacoes: int | None = None) -> Resultado:
    """Executa uma rodada; candidatos fora da caixa são rejeitados."""
    if metodo not in {'hill', 'lrs', 'grs'}:
        raise ValueError('Método desconhecido')
    if not 0 < epsilon <= 0.1 or not 0 < sigma < 1:
        raise ValueError('Exige 0 < epsilon <= 0.1 e 0 < sigma < 1')
    if max_avaliacoes is not None and max_avaliacoes < 1:
        raise ValueError('O orçamento de avaliações deve ser positivo')
    lo, hi = np.asarray(problema.inferior), np.asarray(problema.superior)
    atual = lo.copy() if metodo == 'hill' else rng.uniform(lo, hi)
    valor = problema.avaliar(atual)
    avaliacoes, sem_melhora = 1, 0
    for it in range(1, max_iter + 1):
        if metodo == 'hill':
            candidato = atual + rng.uniform(-epsilon, epsilon, len(atual))
        elif metodo == 'lrs':
            candidato = atual + rng.normal(0, sigma, len(atual))
        else:
            candidato = rng.uniform(lo, hi)
        if np.all((candidato >= lo) & (candidato <= hi)):
            novo = problema.avaliar(candidato)
            avaliacoes += 1
            if problema.melhor(novo, valor):
                atual, valor, sem_melhora = candidato, novo, 0
            else:
                sem_melhora += 1
        else:
            sem_melhora += 1
        if sem_melhora >= paciencia or (max_avaliacoes is not None and avaliacoes >= max_avaliacoes):
            break
    return Resultado(atual, valor, it, avaliacoes)
