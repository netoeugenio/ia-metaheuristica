"""Atualiza o apêndice do relatório a partir das tabelas produzidas."""
from pathlib import Path
from .relatorio import gerar


def main():
    raiz = Path(__file__).resolve().parents[1]
    resultados = raiz/'resultados'
    gerar(resultados)
    relatorio = raiz/'RELATORIO.md'
    texto = relatorio.read_text(encoding='utf-8')
    marcador = '## Apêndice A — Tabelas completas dos experimentos'
    base = texto.split(marcador)[0].rstrip()
    tabelas = (resultados/'resultados_preliminares.md').read_text(encoding='utf-8')
    tabelas = tabelas.split('## Otimização contínua', 1)[1]
    relatorio.write_text(base + '\n\n' + marcador + '\n\n## Otimização contínua' + tabelas,
                         encoding='utf-8')


if __name__ == '__main__':
    main()
