import sqlite3


def fazer_login(usuario, senha):
    conexao = sqlite3.connect("usuarios.db")
    try:
        cursor = conexao.execute(
            "SELECT 1 FROM usuarios WHERE username = ? AND senha = ?",
            (usuario, senha),
        )
        resultado = cursor.fetchone()
    finally:
        conexao.close()

    if resultado:
        return "Login realizado com sucesso!"
    return "Credenciais inválidas."
