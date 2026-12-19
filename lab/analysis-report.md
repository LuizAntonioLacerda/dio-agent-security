# Relatório didático — SQL Injection

## Escopo

Revisão de dois exemplos locais em Python/SQLite em memória. Não há serviço de rede nem alvo externo.

## Achado

**SQL Injection por concatenação de entrada (CWE-89).**

Em `app.py`, os campos de usuário e senha são interpolados diretamente na string SQL. Isso permite que uma entrada especialmente construída altere a lógica da consulta.

## Impacto (CIA)

- **Confidencialidade:** pode permitir contornar a autenticação e acessar dados que deveriam estar protegidos, conforme permissões da aplicação e do banco.
- **Integridade:** dependendo das consultas e permissões disponíveis, entradas manipuladas podem alterar dados.
- **Disponibilidade:** consultas manipuladas podem causar erros ou consumo indevido de recursos.

## Probabilidade e severidade

- **Probabilidade: alta no exemplo**, pois a entrada é concatenada diretamente e o teste local controlado demonstra alteração da condição SQL.
- **Impacto: alto como risco potencial**, dependendo dos dados e privilégios reais.
- **Severidade didática: alta**, considerando a possibilidade de contornar autenticação. Em um sistema real, a classificação deve ser recalculada com exposição, privilégios, dados e controles existentes.

## MITRE ATT&CK

**T1190 — Exploit Public-Facing Application** só é uma associação pertinente se o cenário envolver exploração de uma aplicação exposta publicamente. O exemplo local, isoladamente, não comprova esse contexto. CWE-89 é a classificação mais direta da fraqueza de SQL Injection.

## Correção

Em `app_fixed.py`, a consulta utiliza placeholders (`?`) e envia os valores separadamente por parâmetros. Assim, a entrada é tratada como dado, não como parte da estrutura SQL.

## Validação realizada

O teste `test_sql_injection.py` foi executado localmente:
- login legítimo aceito nas duas versões;
- entrada SQL de teste alterou a consulta vulnerável;
- a mesma entrada foi rejeitada pela versão parametrizada.

## Limitações

Resultado restrito ao exemplo SQLite em memória. Não representa auditoria de aplicação real, não avalia autenticação, autorização, configuração do banco ou exposição de rede. A execução e a conversa com Hermes não foram realizadas.
