import unittest
from unittest.mock import patch
from datetime import date, timedelta

from alunos import validar_cpf, ler_dados_aluno
from validacoes import validar_telefone, validar_email, inteiro_positivo
from conexao import abrir_conexao
from psycopg2 import OperationalError


class TestValidacoes(unittest.TestCase):
    def test_cpf(self):
        self.assertTrue(validar_cpf("52998224725"))
        for cpf in ("11111111111", "52998224724", "123", "abcdefghijk"):
            self.assertFalse(validar_cpf(cpf))

    def test_telefone(self):
        for telefone in ("82999990000", "(82) 99999-0000", "+55 82 99999-0000"):
            self.assertTrue(validar_telefone(telefone))
        for telefone in ("abc", "123", "8299999a000", "000000000000000000000"):
            self.assertFalse(validar_telefone(telefone))

    def test_email(self):
        self.assertTrue(validar_email("teste@example.com"))
        for email in ("teste@", "a@b", "a@@b.com", "a b@c.com"):
            self.assertFalse(validar_email(email))

    def test_inteiro(self):
        self.assertTrue(inteiro_positivo(1))
        self.assertTrue(inteiro_positivo(2147483647))
        for valor in (0, -1, 2147483648):
            self.assertFalse(inteiro_positivo(valor))

    def test_data_futura(self):
        amanha = (date.today() + timedelta(days=1)).isoformat()
        with patch("builtins.input", side_effect=["Teste", "52998224725", "82999990000", amanha, "Teste"]):
            self.assertIsNone(ler_dados_aluno())

    def test_sem_url(self):
        with patch.dict("os.environ", {"DATABASE_URL": ""}):
            with self.assertRaises(OperationalError):
                abrir_conexao()


if __name__ == "__main__":
    unittest.main()
