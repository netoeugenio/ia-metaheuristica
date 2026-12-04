"""GA real com SBX e mutação gaussiana; comparação com LRS."""
from dataclasses import dataclass
import numpy as np
from .funcoes import COMPARACAO


@dataclass
class ResultadoComparacao:
    valor: float
    geracoes: int
    avaliacoes: int
    historico: list[float]


def sbx(pai, mae, rng, eta=1.):
    r = rng.random(len(pai))
    gamma = np.where(r <= .5, (2*r)**(1/(eta+1)),
                     (1/(2*(1-r)))**(1/(eta+1)))
    return .5*((1+gamma)*pai+(1-gamma)*mae), .5*((1-gamma)*pai+(1+gamma)*mae)


def genetico_real(rng, populacao=100, max_geracoes=300, elitismo=2,
                  pm=.1, passo=.03, paciencia=80):
    lo, hi = np.array(COMPARACAO.inferior), np.array(COMPARACAO.superior)
    pop = rng.uniform(lo, hi, (populacao, 50))
    melhor = float('inf')
    historico, sem_melhora, avaliacoes = [], 0, 0
    for geracao in range(max_geracoes+1):
        valores = np.array([COMPARACAO.avaliar(x) for x in pop])
        avaliacoes += len(pop)
        ordem = np.argsort(valores)
        if valores[ordem[0]] < melhor:
            melhor, sem_melhora = float(valores[ordem[0]]), 0
        else:
            sem_melhora += 1
        historico.append(melhor)
        if geracao == max_geracoes or sem_melhora >= paciencia:
            return ResultadoComparacao(melhor, geracao, avaliacoes, historico)
        proxima = [pop[i].copy() for i in ordem[:elitismo]]
        def selecionar():
            idx = rng.choice(populacao, 3, replace=False)
            return pop[idx[np.argmin(valores[idx])]]
        while len(proxima) < populacao:
            filhos = sbx(selecionar(), selecionar(), rng)
            for filho in filhos:
                if rng.random() < pm:
                    filho = filho + passo*(hi-lo)*rng.normal(size=50)
                proxima.append(np.clip(filho, lo, hi))
                if len(proxima) == populacao:
                    break
        pop = np.asarray(proxima)
    raise AssertionError('Inalcançável')
