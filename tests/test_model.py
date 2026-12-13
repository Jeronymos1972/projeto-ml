import unittest

import pandas as pd

from projeto_ml.model import prever_preco, treinar_modelo


class ModelTests(unittest.TestCase):
    def test_predict_returns_price_for_diameter(self):
        df = pd.DataFrame({
            "diametro": [10, 20, 30],
            "preco": [20, 40, 60],
        })
        modelo = treinar_modelo(df)

        preco = prever_preco(modelo, 25)

        self.assertAlmostEqual(preco, 50)


if __name__ == "__main__":
    unittest.main()
