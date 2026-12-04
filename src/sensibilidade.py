"""Varredura reproduzível de epsilon e sigma para as seis funções."""
from pathlib import Path
import numpy as np
import pandas as pd
from .funcoes import CONTINUOS
from .continuo import buscar


def referencia_numerica(indice):
    """Melhor valor de uma malha 2D refinada; referência, não prova de ótimo."""
    problema = CONTINUOS[indice]
    if problema.otimo_referencia is not None:
        return problema.otimo_referencia
    lo, hi = np.array(problema.inferior), np.array(problema.superior)
    melhor_x = None
    for rodada in range(4):
        eixo1 = np.linspace(lo[0], hi[0], 401 if rodada == 0 else 101)
        eixo2 = np.linspace(lo[1], hi[1], 401 if rodada == 0 else 101)
        x1, x2 = np.meshgrid(eixo1, eixo2)
        if indice == 1:
            valores = np.exp(-(x1*x1+x2*x2)) + 2*np.exp(-((x1-1.7)**2+(x2-1.7)**2))
        elif indice == 4:
            valores = x1*np.cos(x1)/20 + 2*np.exp(-x1*x1-(x2-1)**2) + .01*x1*x2
        elif indice == 5:
            valores = x1*np.sin(4*np.pi*x1)-x2*np.sin(4*np.pi*x2+np.pi)+1
        else:
            raise ValueError('Referência numérica prevista para funções 2, 5 e 6')
        linha, coluna = np.unravel_index(np.argmax(valores), valores.shape)
        melhor_x = np.array([eixo1[coluna], eixo2[linha]])
        passo = (hi-lo)/((len(eixo1)-1, len(eixo2)-1))
        lo = np.maximum(melhor_x - 2*passo, problema.inferior)
        hi = np.minimum(melhor_x + 2*passo, problema.superior)
    return problema.avaliar(melhor_x)


def executar(saida=Path('resultados'), rodadas=100, semente=87897,
            tolerancias=(.1, .01, .001)):
    """Relata taxas por precisão; 'menor' só vale para a grade declarada."""
    saida.mkdir(parents=True, exist_ok=True)
    linhas = []
    for pi in range(len(CONTINUOS)):
        p = CONTINUOS[pi]
        referencia = referencia_numerica(pi)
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
                                      valor=r.valor, referencia=referencia,
                                      sentido=p.sentido))
    df = pd.DataFrame(linhas)
    for tolerancia in tolerancias:
        df[f'sucesso_{tolerancia:g}'] = np.where(
            df.sentido == 'min', df.valor <= df.referencia+tolerancia,
            df.valor >= df.referencia-tolerancia)
    df.to_csv(saida/'sensibilidade_rodadas.csv', index=False)
    agregado = {f'taxa_sucesso_{t:g}': (f'sucesso_{t:g}', 'mean') for t in tolerancias}
    agregado.update(referencia=('referencia','first'), media=('valor','mean'))
    resumo = df.groupby(['problema','metodo','parametro'], as_index=False).agg(**agregado)
    melhores = df.groupby(['problema','metodo','parametro']).valor.agg('min')
    para_maximizar = [p.nome for p in CONTINUOS if p.sentido == 'max']
    melhores.loc[para_maximizar] = df[df.problema.isin(para_maximizar)].groupby(
        ['problema','metodo','parametro']).valor.max()
    resumo['melhor'] = melhores.to_numpy()
    resumo.to_csv(saida/'sensibilidade_resumo.csv', index=False)
    escrever_menores(resumo, saida, tolerancias)


def escrever_menores(resumo, saida=Path('resultados'), tolerancias=(.1, .01, .001)):
    """Resume taxas já calculadas sem repetir as rodadas de busca."""
    menores = []
    for (problema, metodo), grupo in resumo.groupby(['problema','metodo']):
        for tolerancia in tolerancias:
            taxa = f'taxa_sucesso_{tolerancia:g}'
            qualquer = grupo.loc[grupo[taxa] > 0, 'parametro']
            robusto = grupo.loc[grupo[taxa] >= .5, 'parametro']
            menores.append(dict(problema=problema, metodo=metodo,
                                tolerancia=tolerancia,
                                menor_com_sucesso=qualquer.min() if len(qualquer) else np.nan,
                                menor_com_50pct=robusto.min() if len(robusto) else np.nan))
    pd.DataFrame(menores).to_csv(saida/'sensibilidade_menores.csv', index=False)


if __name__ == '__main__':
    executar()
