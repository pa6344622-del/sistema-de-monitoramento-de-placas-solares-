import unittest
from io import StringIO
from unittest.mock import patch

from monitoramento.interface import executar_aplicacao, exibir_menu, saudacao_por_horario


class InterfaceTest(unittest.TestCase):
    def test_menu_mostra_todas_as_opcoes(self):
        with patch("sys.stdout", new_callable=StringIO) as saida:
            exibir_menu()

        texto = saida.getvalue()
        self.assertIn("[1]", texto)
        self.assertIn("[2]", texto)
        self.assertIn("[3]", texto)
        self.assertIn("[0]", texto)

    def test_opcao_sair(self):
        with patch("builtins.input", return_value="0"):
            with patch("sys.stdout", new_callable=StringIO) as saida:
                executar_aplicacao()

        self.assertIn("Até logo", saida.getvalue())

    def test_saudacao_usa_periodo_do_dia(self):
        class HoraMock:
            hour = 20

        with patch("monitoramento.interface.datetime") as datetime_mock:
            datetime_mock.now.return_value = HoraMock()
            self.assertEqual(saudacao_por_horario(), "Boa noite")


if __name__ == "__main__":
    unittest.main()
