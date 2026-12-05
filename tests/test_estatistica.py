import tempfile
import unittest
from pathlib import Path
import numpy as np
import pandas as pd
from src.estatistica import modas, representar_moda
from src.experimentos import resumir_continuos, resumir_caixeiro_fatorial


class Estatistica(unittest.TestCase):
    def test_moda_unica(self):
        self.assertEqual(modas([2, 1, 2]), ([2], 2))

    def test_multimodal_e_ordem(self):
        self.assertEqual(modas([3, 1, 3, 1]), ([1, 3], 2))
        self.assertEqual(modas([1, 3, 1, 3]), ([1, 3], 2))
        self.assertEqual(representar_moda([3, 1, 1, 3]), ('1; 3', 2, 2))

    def test_sem_repeticao(self):
        self.assertEqual(modas([1, 2, 3]), ([], 1))

    def test_vazio(self):
        self.assertEqual(modas([]), ([], 0))

    def test_nan(self):
        self.assertEqual(modas([np.nan, np.nan]), ([], 0))
        self.assertEqual(modas([np.nan, 4, 4]), ([4.], 2))

    def test_arredondamento(self):
        self.assertEqual(modas([5.614, 5.606], 2), ([5.61], 2))

    def test_geracoes_inteiras(self):
        self.assertEqual(representar_moda([21, 63, 21]), ('21', 1, 2))

    def test_agregacoes_em_diretorio_temporario(self):
        with tempfile.TemporaryDirectory() as pasta:
            destino = Path(pasta)
            pd.DataFrame([dict(problema='01_esfera', metodo='hill', valor=v,
                               iteracoes=2, segundos=.1) for v in (1., 1., 2.)]).to_csv(
                                   destino/'continuos_rodadas.csv', index=False)
            resumir_continuos(destino)
            resumo = pd.read_csv(destino/'continuos_resumo.csv')
            self.assertEqual(resumo.freq_moda.iloc[0], 2)
            pd.DataFrame([dict(usar_semente=True, elitismo=2, custo=10.,
                               custo_final_populacao=10., atingiu=True,
                               geracao_atingimento=v, segundos=.1)
                          for v in (3, 3, 4)]).to_csv(
                              destino/'caixeiro_fatorial_rodadas.csv', index=False)
            resumir_caixeiro_fatorial(destino)
            fatorial = pd.read_csv(destino/'caixeiro_fatorial_resumo.csv')
            self.assertEqual(fatorial.freq_moda.iloc[0], 2)


if __name__ == '__main__':
    unittest.main()
