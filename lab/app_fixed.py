"""Exemplo didático corrigido com consulta parametrizada."""
import sqlite3

def autenticar(usuario: str, senha: str) -> bool:
    conexao = sqlite3.connect(":memory:")
    conexao.execute("CREATE TABLE usuarios (usuario TEXT, senha TEXT)")
    conexao.execute("INSERT INTO usuarios VALUES (?, ?)",
                    ("aluno", "senha-forte-de-laboratorio"))

    # CORRETO: valores são enviados separadamente da instrução SQL.
    consulta = "SELECT 1 FROM usuarios WHERE usuario = ? AND senha = ?"
    resultado = conexao.execute(consulta, (usuario, senha)).fetchone()
    conexao.close()
    return resultado is not None
