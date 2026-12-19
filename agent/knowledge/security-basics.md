# Fundamentos de Segurança da Informação

## Vulnerabilidade, ameaça e risco

- **Vulnerabilidade:** fraqueza em software, configuração, processo ou controle que pode ser explorada.
- **Ameaça:** agente, evento ou condição capaz de explorar uma vulnerabilidade e causar dano.
- **Risco:** combinação da possibilidade de um evento e da consequência para o negócio ou ativo.
- **Impacto:** dimensão do dano caso a exploração ocorra.
- **Probabilidade:** estimativa fundamentada da chance de exploração no contexto analisado.

A existência de uma falha não significa que ela já tenha sido explorada.

## Tríade CIA

- **Confidencialidade:** somente pessoas e sistemas autorizados acessam a informação.
- **Integridade:** dados e sistemas permanecem corretos e não são alterados indevidamente.
- **Disponibilidade:** sistemas e informações permanecem acessíveis quando necessários.

## Priorização

Considere exposição, requisitos de exploração, privilégios, criticidade do ativo, controles compensatórios e impacto no negócio. Use categorias qualitativas baixa, média, alta e crítica quando não houver metodologia quantitativa definida. Justifique a classificação e declare incertezas. Não apresente estimativas como pontuações oficiais CVSS.

## Boas práticas

- aplicar atualizações e correções de segurança;
- validar entradas e parametrizar consultas;
- aplicar menor privilégio;
- proteger credenciais e segredos;
- segmentar redes e restringir exposição;
- manter logs, monitoramento e backups testados;
- revisar permissões e configurações;
- testar correções em ambiente controlado;
- documentar evidências, responsáveis e risco residual.

## SQL Injection

SQL Injection ocorre quando dados controlados pelo usuário são incorporados à estrutura de uma consulta SQL de forma insegura. A defesa principal é utilizar consultas parametrizadas, além de privilégios mínimos no banco e tratamento seguro de erros. Escapar caracteres manualmente não substitui parametrização.
