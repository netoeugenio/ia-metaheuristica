import pandas as pd


def modas(valores, casas=None):
    serie = pd.to_numeric(pd.Series(valores), errors='coerce').dropna()
    if casas is not None:
        serie = serie.round(casas)
    if serie.empty:
        return [], 0
    frequencias = serie.value_counts()
    maxima = int(frequencias.max())
    if maxima == 1:
        return [], 1
    return sorted(frequencias.index[frequencias == maxima].tolist()), maxima


def representar_moda(valores, casas=None):
    valores, frequencia = modas(valores, casas)
    if not valores:
        return float('nan'), 0, frequencia
    formato = (lambda v: f'{v:.{casas}f}') if casas is not None else (lambda v: str(int(v)))
    return '; '.join(formato(v) for v in valores), len(valores), frequencia
