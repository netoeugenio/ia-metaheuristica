from pathlib import Path
import pandas as pd
from .experimentos import resumir_continuos, resumir_caixeiro_fatorial
from .aceitabilidade import resumir


def gerar(pasta=Path('resultados')):
    resumir_continuos(pasta)
    resumir_caixeiro_fatorial(pasta)
    resumir(pd.read_csv(pasta/'caixeiro_aceitabilidade.csv')).to_csv(
        pasta/'caixeiro_aceitabilidade_resumo.csv', index=False)


if __name__ == '__main__':
    gerar()
