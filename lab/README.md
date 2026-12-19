# Laboratório didático — SQL Injection

Este laboratório compara uma construção insegura de consulta SQL com uma implementação corrigida por parametrização. Os exemplos usam SQLite em memória e não iniciam servidor de rede.

- `app.py`: login propositalmente vulnerável, com concatenação da entrada.
- `app_fixed.py`: login corrigido com consulta parametrizada.
- `test_sql_injection.py`: demonstra, localmente, a diferença entre as duas implementações.

## Execução local opcional

Com Python 3 instalado, na pasta `lab`, execute:

```bash
python test_sql_injection.py
```

O teste é exclusivamente local e didático. Não use padrões vulneráveis em aplicações reais. A execução do Hermes não foi realizada como parte desta entrega.
