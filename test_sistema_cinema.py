import unittest

from sistema_cinema import SistemaCinema


class TestSistemaCinema(unittest.TestCase):

    def test_caminho_feliz_com_desconto_crianca(self):
        sistema = SistemaCinema()
        assentos = []

        resultado = sistema.vender_ingresso(10, 40.00, assentos)

        self.assertEqual(resultado, "Finalizado: 20.0")
        self.assertIn("A1", assentos)

    def test_valor_invalido_preco_negativo(self):
        sistema = SistemaCinema()
        assentos = []

        with self.assertRaises(ValueError):
            sistema.vender_ingresso(20, -40.00, assentos)

    def test_estoque_zerado_assento_ocupado(self):
        sistema = SistemaCinema()
        assentos = ["A1"]

        with self.assertRaises(ValueError):
            sistema.vender_ingresso(20, 40.00, assentos)


if __name__ == "__main__":
    unittest.main()
    #python -m unittest test_sistema_cinema.py