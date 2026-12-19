"""Exemplo didático vulnerável a SQL Injection. Não usar em produção."""
import sqlite3

def autenticar(usuario: str, senha: str) -> bool:
    conexao = sqlite3.connect(":memory:")
    conexao.execute("CREATE TABLE usuarios (usuario TEXT, senha TEXT)")
    conexao.execute("INSERT INTO usuarios VALUES (?, ?)",
                    ("aluno", "senha-forte-de-laboratorio"))

    # VULNERÁVEL: os dados são concatenados à estrutura da consulta.
    consulta = (
        "SELECT 1 FROM usuarios "
        f"WHERE usuario = '{usuario}' AND senha = '{senha}'"
    )
    resultado = conexao.execute(consulta).fetchone()
    conexao.close()
    return resultado is not None
