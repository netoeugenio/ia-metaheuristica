from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib

matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.collections import LineCollection
from matplotlib.colors import Normalize
from mpl_toolkits.mplot3d.art3d import Line3DCollection
from .caixeiro import custo, distancia


def configurar():
    plt.rcParams.update({
        'figure.dpi': 130, 'savefig.dpi': 180,
        'font.size': 10, 'axes.titlesize': 12,
        'axes.spines.top': False, 'axes.spines.right': False,
        'grid.alpha': .22,
    })


def salvar(fig, caminho):
    fig.savefig(caminho, bbox_inches='tight', facecolor='white')
    plt.close(fig)


def sensibilidade(dados, destino):
    df = pd.read_csv(dados/'sensibilidade_resumo.csv')
    nomes = {'01_esfera': 'Esfera', '02_duas_gaussianas': 'Duas gaussianas',
             '03_ackley': 'Ackley', '04_rastrigin': 'Rastrigin',
             '05_funcao_5': 'Função 5', '06_funcao_6': 'Função 6'}
    fig, eixos = plt.subplots(2, 3, figsize=(13, 7), sharey=True)
    for ax, (codigo, nome) in zip(eixos.flat, nomes.items()):
        grupo = df[(df.problema == codigo) & (df.metodo == 'lrs')].sort_values('parametro')
        for tolerancia, estilo in [('0.1', '-o'), ('0.01', '--s'), ('0.001', ':^')]:
            ax.plot(grupo.parametro, 100*grupo[f'taxa_sucesso_{tolerancia}'],
                    estilo, linewidth=2, markersize=5, label=f'erro ≤ {tolerancia}')
        ax.set(title=nome, xlabel='Desvio padrão σ', ylim=(-3, 103))
        ax.grid(axis='y')
    eixos[0, 0].set_ylabel('Rodadas bem-sucedidas (%)')
    eixos[1, 0].set_ylabel('Rodadas bem-sucedidas (%)')
    eixos[0, 2].legend(loc='upper right', fontsize=8)
    fig.suptitle('Busca Local Aleatória: sensibilidade ao parâmetro σ', fontweight='bold')
    fig.subplots_adjust(bottom=.12, top=.88, hspace=.58, wspace=.23)
    fig.text(.5, .025, '100 rodadas por parâmetro; funções 2, 5 e 6 usam referência numérica de malha',
             ha='center', fontsize=9)
    salvar(fig, destino/'sensibilidade_lrs.png')

    fig, eixos = plt.subplots(2, 3, figsize=(13, 7), sharey=True)
    for ax, (codigo, nome) in zip(eixos.flat, nomes.items()):
        grupo = df[(df.problema == codigo) & (df.metodo == 'hill')].sort_values('parametro')
        for tolerancia, estilo in [('0.1', '-o'), ('0.01', '--s'), ('0.001', ':^')]:
            ax.plot(grupo.parametro, 100*grupo[f'taxa_sucesso_{tolerancia}'],
                    estilo, linewidth=2, markersize=4, label=f'erro ≤ {tolerancia}')
        ax.axvline(.1, color='black', linestyle='--', alpha=.6)
        ax.set(title=nome, xlabel='Abertura ε', xscale='log', ylim=(-3, 103))
        ax.grid(axis='y')
    eixos[0, 0].set_ylabel('Rodadas bem-sucedidas (%)')
    eixos[1, 0].set_ylabel('Rodadas bem-sucedidas (%)')
    eixos[0, 2].legend(loc='upper right', fontsize=8)
    fig.suptitle('Hill Climbing: sensibilidade à abertura ε', fontweight='bold')
    fig.subplots_adjust(bottom=.12, top=.88, hspace=.58, wspace=.23)
    fig.text(.5, .025, 'Linha vertical: ε=0,1 da execução principal; 100 rodadas por ponto',
             ha='center', fontsize=9)
    salvar(fig, destino/'sensibilidade_hill.png')


def continuos(dados, destino):
    df = pd.read_csv(dados/'continuos_rodadas.csv')
    nomes = ['Esfera (min)', 'Duas gaussianas (max)', 'Ackley (min)',
             'Rastrigin (min)', 'Função 5 (max)', 'Função 6 (max)']
    fig, eixos = plt.subplots(2, 3, figsize=(12, 7))
    for ax, (codigo, grupo), nome in zip(eixos.flat, df.groupby('problema'), nomes):
        valores = [grupo.loc[grupo.metodo == metodo, 'valor'].to_numpy()
                   for metodo in ('hill', 'lrs', 'grs')]
        caixas = ax.boxplot(valores, tick_labels=['Hill', 'LRS', 'GRS'],
                           patch_artist=True, showfliers=False)
        for caixa, cor in zip(caixas['boxes'], ('#7799b1', '#5c9d83', '#d18a52')):
            caixa.set_facecolor(cor)
        ax.set_title(nome)
        ax.grid(axis='y')
        ax.set_ylabel('Valor final da função')
    fig.suptitle('Distribuição dos resultados: 100 rodadas por método e função',
                 fontweight='bold')
    fig.tight_layout(rect=(0, 0, 1, .95))
    salvar(fig, destino/'continuos_100_rodadas.png')


def caixeiro(dados, destino):
    df = pd.read_csv(dados/'caixeiro_rodadas.csv')
    referencia = float(pd.read_csv(dados/'caixeiro_aceitabilidade_resumo.csv').referencia.iloc[0])
    fig, ax = plt.subplots(figsize=(8, 4.3))
    cores = ['#2f6f9f', '#d57b31']
    for i, (elitismo, grupo) in enumerate(df.groupby('elitismo')):
        ax.scatter(np.full(len(grupo), i) + np.linspace(-.13, .13, len(grupo)),
                   grupo.custo, s=45, color=cores[i], alpha=.85,
                   label=f'Ne={elitismo}')
        ax.plot([i-.2, i+.2], [grupo.custo.mean()]*2,
                color='black', linewidth=2.5)
    ax.axhline(referencia, color='#4c9c62', linestyle='--',
               label=f'Melhor piloto: {referencia:.2f}')
    ax.set(xticks=[0, 1], xticklabels=['Sem elitismo', 'Dois elites'],
           ylabel='Distância total da rota',
           title='Caixeiro viajante 3D: custo final em 10 rodadas')
    ax.grid(axis='y')
    ax.legend(loc='upper left', bbox_to_anchor=(1.01, 1), fontsize=8)
    fig.text(.5, -.02, 'Traço preto = média; pontos = rodadas individuais',
             ha='center', fontsize=9)
    salvar(fig, destino/'caixeiro_elitismo.png')


def caixeiro_fatorial(dados, destino):
    df = pd.read_csv(dados/'caixeiro_fatorial_rodadas.csv')
    grupos = [(False, 0), (False, 2), (True, 0), (True, 2)]
    valores = [df[(df.usar_semente == s) & (df.elitismo == e)].custo.to_numpy()
               for s, e in grupos]
    fig, axes = plt.subplots(1, 2, figsize=(12, 4.5), gridspec_kw={'width_ratios': [3, 2]})
    labels = ['Aleatória\nNe=0', 'Aleatória\nNe=2', 'Com rota\nNe=0', 'Com rota\nNe=2']
    cores = ('#9ab6c9', '#4e83aa', '#d5ad84', '#cc7844')
    for ax, indices, titulo in ((axes[0], range(4), 'Quatro condições'),
                                (axes[1], range(2, 4), 'Ampliação: com rota inicial')):
        caixas = ax.boxplot([valores[i] for i in indices],
                           tick_labels=[labels[i] for i in indices],
                           patch_artist=True, showfliers=False)
        for caixa, indice in zip(caixas['boxes'], indices):
            caixa.set_facecolor(cores[indice])
        ax.axhline(float(df.alvo.iloc[0]), color='#438c5e', linestyle='--',
                   label='Alvo operacional de 1%')
        ax.set(title=titulo, ylabel='Custo da melhor rota')
        ax.grid(axis='y')
    axes[1].legend(loc='upper right', fontsize=8)
    fig.suptitle(f'Drone: efeito da rota inicial e do elitismo em {len(valores[0])} rodadas',
                 fontweight='bold')
    fig.tight_layout()
    salvar(fig, destino/'caixeiro_fatorial.png')


def trajeto_drone(dados, destino):
    pontos = pd.read_csv(dados/'pontos_selecionados.csv').to_numpy(float)
    rotas = pd.concat([pd.read_csv(dados/nome)[['custo','rota']]
                       for nome in ('caixeiro_rodadas.csv',
                                    'caixeiro_fatorial_rodadas.csv')], ignore_index=True)
    melhor = rotas.loc[rotas.custo.idxmin()]
    rota = np.fromstring(melhor.rota, sep=' ', dtype=int)
    if sorted(rota) != list(range(1, len(pontos))):
        raise ValueError('A melhor rota do drone não é uma permutação válida')
    if not np.isclose(custo(rota, distancia(pontos)), melhor.custo):
        raise ValueError('O custo da melhor rota não coincide com os pontos')
    caminho = pontos[np.r_[0, rota, 0]]
    segmentos = np.stack((caminho[:-1], caminho[1:]), axis=1)
    ordem = np.arange(len(segmentos))
    escala = Normalize(vmin=0, vmax=len(segmentos)-1)
    fig = plt.figure(figsize=(12, 5))
    ax3d = fig.add_subplot(121, projection='3d')
    axxy = fig.add_subplot(122)
    linhas3d = Line3DCollection(segmentos, cmap='viridis', norm=escala,
                               linewidths=1.25, alpha=.8)
    linhas3d.set_array(ordem)
    ax3d.add_collection3d(linhas3d)
    ax3d.scatter(*pontos[1:].T, color='#666666', s=5, alpha=.45)
    ax3d.scatter(*pontos[0], color='#c83434', marker='*', s=130,
                 label='Origem e retorno', depthshade=False)
    ax3d.auto_scale_xyz(pontos[:,0], pontos[:,1], pontos[:,2])
    ax3d.set_box_aspect(np.ptp(pontos, axis=0))
    ax3d.view_init(elev=23, azim=-62)
    ax3d.set(xlabel='X', ylabel='Y', zlabel='Z', title='Percurso em 3D')
    ax3d.legend(loc='upper left', fontsize=8)
    linhasxy = LineCollection(segmentos[:,:,:2], cmap='viridis', norm=escala,
                             linewidths=1.15, alpha=.8)
    linhasxy.set_array(ordem)
    axxy.add_collection(linhasxy)
    axxy.scatter(pontos[1:,0], pontos[1:,1], color='#666666', s=7, alpha=.45)
    axxy.scatter(*pontos[0,:2], color='#c83434', marker='*', s=140, zorder=5)
    axxy.autoscale()
    axxy.set_aspect('equal', adjustable='box')
    axxy.set(xlabel='X', ylabel='Y', title='Projeção no plano XY')
    axxy.grid()
    fig.colorbar(linhasxy, ax=[ax3d, axxy], fraction=.025, pad=.04,
                 label='Ordem do trecho no circuito')
    custo_texto = f'{melhor.custo:,.2f}'.replace(',', 'X').replace('.', ',').replace('X', '.')
    fig.suptitle(f'Melhor trajeto observado do drone: custo {custo_texto}',
                 fontweight='bold')
    salvar(fig, destino/'caixeiro_trajeto_3d.png')


def comparacao(dados, destino):
    df = pd.read_csv(dados/'comparacao_50.csv')
    resumo = df.groupby(['metodo', 'populacao'], as_index=False).agg(
        valor=('valor', 'mean'), desvio=('valor', 'std'), tempo=('segundos', 'mean'),
        avaliacoes=('avaliacoes', 'mean'))
    ga = resumo[resumo.metodo == 'ga_50'].sort_values('populacao')
    lrs = resumo[resumo.metodo == 'lrs_50'].iloc[0]
    lrs_igual = resumo[resumo.metodo == 'lrs_50_mesmo_orcamento'].iloc[0]
    nome_orcamento = f"LRS, {lrs_igual.avaliacoes:,.0f} avaliações".replace(',', '.')
    fig, axes = plt.subplots(1, 2, figsize=(10, 4))
    x = np.arange(len(ga))
    axes[0].bar(x, ga.valor, color='#326f9e', width=.6)
    axes[0].axhline(lrs.valor, color='#c65353', linestyle='--',
                    label=f'LRS padrão: {lrs.valor:.1f}')
    axes[0].axhline(lrs_igual.valor, color='#7f5195', linestyle=':',
                    label=f'{nome_orcamento}: {lrs_igual.valor:.1f}')
    axes[0].set(ylabel='Valor médio da função (menor é melhor)',
                title='Qualidade', xticks=x,
                xticklabels=[str(int(v)) for v in ga.populacao])
    axes[0].legend(loc='upper right', fontsize=8)
    axes[1].bar(x, ga.tempo, color='#d57b31', width=.6)
    axes[1].axhline(lrs.tempo, color='#c65353', linestyle='--',
                    label=f'LRS padrão: {lrs.tempo:.2f} s')
    axes[1].axhline(lrs_igual.tempo, color='#7f5195', linestyle=':',
                    label=f'{nome_orcamento}: {lrs_igual.tempo:.2f} s')
    axes[1].set(ylabel='Tempo médio (s)', title='Custo computacional',
                xticks=x, xticklabels=[str(int(v)) for v in ga.populacao])
    axes[1].legend(loc='upper left', bbox_to_anchor=(1.01, 1), fontsize=8)
    for ax in axes:
        ax.set_xlabel('Tamanho da população do GA')
        ax.grid(axis='y')
    fig.suptitle('Otimização em 50 dimensões: qualidade e tempo', fontweight='bold')
    salvar(fig, destino/'comparacao_50.png')

    fig, axes = plt.subplots(1, 2, figsize=(10, 4))
    avaliacoes = ga.avaliacoes.to_numpy()
    valores = ga.valor.to_numpy()
    axes[0].errorbar(avaliacoes/1000, valores, yerr=ga.desvio.to_numpy(),
                     marker='o', capsize=4, linewidth=2, color='#326f9e')
    for tamanho, n, valor in zip(ga.populacao, avaliacoes, valores):
        axes[0].annotate(f'N={int(tamanho)}', (n/1000, valor),
                         xytext=((-43, 7) if tamanho == ga.populacao.max() else (4, 7)),
                         textcoords='offset points', fontsize=8)
    axes[0].set(xlabel='Avaliações da função (milhares)',
                ylabel='Valor final médio ± desvio padrão',
                title='Qualidade por orçamento')
    ganho = (valores[:-1]-valores[1:]) / (avaliacoes[1:]-avaliacoes[:-1]) * 100000
    axes[1].bar(range(len(ganho)), ganho, color='#d57b31')
    axes[1].set(xticks=range(len(ganho)),
                xticklabels=[f'{int(a)}→{int(b)}' for a, b in
                             zip(ga.populacao.iloc[:-1], ga.populacao.iloc[1:])],
                xlabel='Aumento da população',
                ylabel='Redução do valor por 100 mil avaliações extras',
                title='Ganho marginal')
    for ax in axes:
        ax.grid(axis='y')
    fig.suptitle('GA em 50 dimensões: custo e ganho marginal', fontweight='bold')
    salvar(fig, destino/'comparacao_50_eficiencia.png')

    curvas = pd.read_csv(dados/'comparacao_50_convergencia.csv')
    fig, ax = plt.subplots(figsize=(8, 4.5))
    for tamanho, grupo in curvas.groupby('populacao'):
        media = grupo.groupby('geracao').valor.mean()
        ax.plot(media.index, media.values, linewidth=2, label=f'População {tamanho}')
    ax.set(xlabel='Geração', ylabel='Melhor valor médio acumulado',
           title='GA em 50 dimensões: evolução do melhor valor')
    ax.grid(axis='both')
    ax.legend()
    salvar(fig, destino/'comparacao_50_convergencia.png')


def rainhas(dados, destino):
    descobertas = pd.read_csv(dados/'rainhas_92.csv').sort_values('rodada_descoberta')
    total = int(pd.read_csv(dados/'rainhas_custo.csv').rodadas.iloc[0])
    acumulado = np.bincount(descobertas.rodada_descoberta.to_numpy(int), minlength=total+1).cumsum()
    fig, ax = plt.subplots(figsize=(8, 4.5))
    ax.step(np.arange(total+1), acumulado, where='post', color='#326f9e', linewidth=2)
    ax.set(xlabel='Reinícios da Têmpera Simulada', ylabel='Soluções distintas encontradas',
           title='Descoberta acumulada das 92 soluções das oito rainhas',
           xlim=(0,total), ylim=(0,94))
    ax.grid()
    salvar(fig, destino/'rainhas_descoberta_92.png')
    texto = pd.read_csv(dados/'rainhas_primeira.csv').solucao.iloc[0]
    linhas = np.array([int(v) for v in texto.split()])
    fig, ax = plt.subplots(figsize=(5, 5))
    tabuleiro = (np.indices((8, 8)).sum(axis=0) % 2)
    ax.imshow(tabuleiro, cmap='Blues', vmin=0, vmax=2)
    for coluna, linha in enumerate(linhas):
        ax.text(coluna, linha, '♛', ha='center', va='center',
                fontsize=29, color='#1c2630')
    ax.set(xticks=range(8), yticks=range(8),
           xticklabels=range(1, 9), yticklabels=range(1, 9),
           xlabel='Coluna', ylabel='Linha',
           title='Uma solução válida: 8 rainhas, zero ataques')
    ax.tick_params(length=0)
    salvar(fig, destino/'oito_rainhas.png')


def main():
    raiz = Path(__file__).resolve().parents[1]
    dados, destino = raiz/'resultados', raiz/'graficos'
    destino.mkdir(exist_ok=True)
    configurar()
    continuos(dados, destino)
    sensibilidade(dados, destino)
    caixeiro(dados, destino)
    caixeiro_fatorial(dados, destino)
    trajeto_drone(dados, destino)
    comparacao(dados, destino)
    rainhas(dados, destino)


if __name__ == '__main__':
    main()
