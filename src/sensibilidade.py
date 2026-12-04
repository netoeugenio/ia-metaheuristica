"""Varredura reproduzível de epsilon e sigma para problemas com ótimo conhecido."""
from pathlib import Path
import numpy as np
import pandas as pd
from .funcoes import CONTINUOS
from .continuo import buscar


def executar(saida=Path('resultados'), rodadas=100, semente=87897,
            tolerancias=(.1, .01, .001)):
    """Relata taxas por precisão; 'menor' só vale para a grade declarada."""
    saida.mkdir(parents=True, exist_ok=True)
    linhas = []
    for pi in (0, 2, 3):
        p = CONTINUOS[pi]
        for metodo, grade in (('hill', (.01, .025, .05, .1)),
                              ('lrs', (.05, .1, .2, .4, .8))):
            for parametro in grade:
                for rodada in range(rodadas):
                    rng = np.random.default_rng(semente + pi*1000000 + rodada)
                    r = buscar(p, metodo, rng,
                               epsilon=parametro if metodo == 'hill' else .1,
                               sigma=parametro if metodo == 'lrs' else .2)
                    linhas.append(dict(problema=p.nome, metodo=metodo,
                                      parametro=parametro, rodada=rodada+1,
                                      valor=r.valor))
    df = pd.DataFrame(linhas)
    for tolerancia in tolerancias:
        df[f'sucesso_{tolerancia:g}'] = df.valor.sub(0).abs() <= tolerancia
    df.to_csv(saida/'sensibilidade_rodadas.csv', index=False)
    agregado = {f'taxa_sucesso_{t:g}': (f'sucesso_{t:g}', 'mean') for t in tolerancias}
    agregado.update(media=('valor','mean'), melhor=('valor','min'))
    df.groupby(['problema','metodo','parametro'], as_index=False).agg(
        **agregado).to_csv(saida/'sensibilidade_resumo.csv', index=False)


if __name__ == '__main__':
    executar()
