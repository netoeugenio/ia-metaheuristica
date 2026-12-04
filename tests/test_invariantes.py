import unittest
import numpy as np
from src.funcoes import CONTINUOS, COMPARACAO
from src.rainhas import aptidao, tempera
from src.caixeiro import cruzar, mutar, custo, distancia, rota_vizinho_mais_proximo, genetico
from src.limite_caixeiro import limite_1_arvore
from src.continuo import buscar


class Invariantes(unittest.TestCase):
    def test_otimos_conhecidos(self):
        for indice in (0, 2, 3):
            self.assertAlmostEqual(CONTINUOS[indice].avaliar(np.zeros(2)), 0., places=10)
        self.assertAlmostEqual(COMPARACAO.avaliar(np.zeros(50)), 0., places=10)

    def test_funcao_5_tem_divisao_por_vinte(self):
        x = np.array([np.pi, 0.])
        esperado = -np.pi/20 + 2*np.exp(-np.pi**2-1)
        self.assertAlmostEqual(CONTINUOS[4].avaliar(x), esperado, places=12)

    def test_orcamento_de_avaliacoes_conta_apenas_pontos_validos(self):
        r = buscar(CONTINUOS[0], 'lrs', np.random.default_rng(42),
                   max_iter=1000, paciencia=1001, max_avaliacoes=30)
        self.assertEqual(r.avaliacoes, 30)
        self.assertLessEqual(r.iteracoes, 1000)

    def test_hill_aceita_abertura_experimental_acima_de_01(self):
        r = buscar(CONTINUOS[0], 'hill', np.random.default_rng(7),
                   max_iter=10, epsilon=1.)
        self.assertEqual(r.iteracoes, 10)
        self.assertLess(r.valor, CONTINUOS[0].avaliar(np.array([-100., -100.])))

    def test_rainhas(self):
        self.assertEqual(aptidao(np.array([0,4,7,5,2,6,1,3])), 28)
        self.assertEqual(tempera(np.random.default_rng(42)).aptidao, 28)

    def test_rota_sem_repeticoes_e_circuito_fechado(self):
        rng = np.random.default_rng(17)
        pai, mae = np.arange(1, 11), np.arange(10, 0, -1)
        filhos = cruzar(pai, mae, rng)
        self.assertEqual(len(filhos), 2)
        self.assertFalse(np.array_equal(*filhos))
        for filho in filhos:
            self.assertEqual(set(filho), set(pai))
            self.assertEqual(set(mutar(filho, rng, prob=1.)), set(pai))
        pontos = np.array([[0,0,0], [3,0,0], [3,4,0]], dtype=float)
        self.assertAlmostEqual(custo(np.array([1,2]), distancia(pontos)), 12.)
        self.assertAlmostEqual(limite_1_arvore(distancia(pontos)), 12.)
        self.assertEqual(set(rota_vizinho_mais_proximo(distancia(pontos))), {1, 2})

    def test_ga_drone_funciona_com_e_sem_rota_inicial(self):
        pontos = np.array([[0,0,0], [1,0,0], [0,2,0], [0,0,3]], dtype=float)
        dist = distancia(pontos)
        for usar_semente in (False, True):
            r = genetico(dist, np.random.default_rng(9), populacao=8,
                         max_geracoes=2, usar_semente=usar_semente)
            self.assertEqual(set(r.rota), {1, 2, 3})
            self.assertLessEqual(r.custo, r.custo_final_populacao)


if __name__ == '__main__':
    unittest.main()
