"""Teste local controlado para comparar a versão vulnerável e a corrigida."""
from app import autenticar as autenticar_vulneravel
from app_fixed import autenticar as autenticar_corrigido

def main():
    usuario_teste = "aluno"
    senha_correta = "senha-forte-de-laboratorio"
    entrada_injetada = "' OR '1'='1' -- "

    assert autenticar_vulneravel(usuario_teste, senha_correta)
    assert autenticar_corrigido(usuario_teste, senha_correta)

    # A concatenação permite alterar a lógica da consulta neste exemplo.
    assert autenticar_vulneravel("nao-existe", entrada_injetada)
    # A parametrização trata a entrada como dado literal.
    assert not autenticar_corrigido("nao-existe", entrada_injetada)

    print("OK: login legítimo funciona nas duas versões.")
    print("OK: entrada SQL maliciosa altera a consulta vulnerável.")
    print("OK: consulta parametrizada rejeita a mesma entrada.")

if __name__ == "__main__":
    main()
