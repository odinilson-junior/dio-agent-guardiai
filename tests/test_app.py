import os
import sqlite3
import tempfile
import unittest

from agent.app import fazer_login


class FazerLoginTests(unittest.TestCase):
    def setUp(self):
        self.diretorio_original = os.getcwd()
        self.diretorio_temporario = tempfile.TemporaryDirectory()
        os.chdir(self.diretorio_temporario.name)

        conexao = sqlite3.connect("usuarios.db")
        try:
            conexao.execute(
                "CREATE TABLE usuarios (username TEXT, senha TEXT)"
            )
            conexao.execute(
                "INSERT INTO usuarios (username, senha) VALUES (?, ?)",
                ("ana", "senha-valida"),
            )
            conexao.commit()
        finally:
            conexao.close()

    def tearDown(self):
        os.chdir(self.diretorio_original)
        self.diretorio_temporario.cleanup()

    def test_credencial_com_aspas_e_tratada_como_dado(self):
        self.assertEqual(
            fazer_login("ana'", "senha-valida"),
            "Credenciais inválidas.",
        )

    def test_credenciais_validas_sao_aceitas(self):
        self.assertEqual(
            fazer_login("ana", "senha-valida"),
            "Login realizado com sucesso!",
        )


if __name__ == "__main__":
    unittest.main()
