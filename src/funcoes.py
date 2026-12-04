"""Funções objetivo e limites do enunciado."""
from dataclasses import dataclass
from collections.abc import Callable
import numpy as np


@dataclass(frozen=True)
class Problema:
    nome: str
    funcao: Callable[[np.ndarray], float]
    inferior: tuple[float, ...]
    superior: tuple[float, ...]
    sentido: str  # 'min' ou 'max'
    otimo_referencia: float | None = None

    def avaliar(self, x: np.ndarray) -> float:
        return float(self.funcao(x))

    def melhor(self, novo: float, atual: float) -> bool:
        return novo < atual if self.sentido == 'min' else novo > atual


def esfera(x):
    return np.sum(x**2)


def duas_gaussianas(x):
    return np.exp(-np.sum(x**2)) + 2 * np.exp(-np.sum((x - 1.7)**2))


def ackley(x):
    return -20 * np.exp(-0.2 * np.sqrt(np.mean(x**2))) - np.exp(np.mean(np.cos(2*np.pi*x))) + 20 + np.e


def rastrigin(x):
    return 10 * len(x) + np.sum(x**2 - 10*np.cos(2*np.pi*x))


def funcao_5(x):
    # Expressão visualmente conferida no PDF: x1*cos(x1)/20 + 2e^[-x1²-(x2-1)²] + .01*x1*x2.
    return x[0] * np.cos(x[0]) / 20 + 2*np.exp(-x[0]**2-(x[1]-1)**2) + .01*x[0]*x[1]


def funcao_6(x):
    return x[0]*np.sin(4*np.pi*x[0]) - x[1]*np.sin(4*np.pi*x[1]+np.pi) + 1


CONTINUOS = (
    Problema('01_esfera', esfera, (-100., -100.), (100., 100.), 'min', 0.),
    Problema('02_duas_gaussianas', duas_gaussianas, (-2., -2.), (4., 5.), 'max'),
    Problema('03_ackley', ackley, (-8., -8.), (8., 8.), 'min', 0.),
    Problema('04_rastrigin', rastrigin, (-5.12, -5.12), (5.12, 5.12), 'min', 0.),
    Problema('05_funcao_5', funcao_5, (-10., -10.), (10., 10.), 'max'),
    Problema('06_funcao_6', funcao_6, (-1., -1.), (3., 3.), 'max'),
)


def rastrigin_50_enunciado(x):
    """Expressão da seção 2.3: o PDF imprime cos(pi*x), diferente da seção 1."""
    return 10*len(x) + np.sum(x**2 - 10*np.cos(np.pi*x))


COMPARACAO = Problema('rastrigin_50', rastrigin_50_enunciado,
                     (-5.12,)*50, (5.12,)*50, 'min', 0.)
