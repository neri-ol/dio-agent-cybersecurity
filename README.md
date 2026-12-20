# DIO Agent - Especialização em Cibersegurança

Evolução do repositório base `dio-agent` com foco em **análise de vulnerabilidades e AppSec**, ensinando o agente a perguntar o contexto antes de agir e padronizar a avaliação de riscos.

## O que foi criado/alterado
- **`AGENTS.md`**: registro da skill `vulnerability-analysis` na tabela de skills.
- **`agent/persona.md`**: adição da postura de mentor de AppSec que pergunta antes de responder.
- **`agent/knowledge/security-basics.md`**: base de conhecimento com vulnerabilidade, ameaça, risco, tríade CIA e boas práticas.
- **`skills/vulnerability-analysis/SKILL.md`**: roteiro defensivo em 4 etapas (coleta de contexto, análise técnica, risco padronizado e correção).
- **`skills/vulnerability-analysis/README.md`**: explicação da skill para humanos.

## Melhoria escolhida
Padronização do formato de saída da análise com **Impacto**, **Probabilidade** e **Severidade** (baseados na tríade CIA), permitindo comparar diferentes cenários de vulnerabilidade de forma consistente.

## Como rodar no harness (Hermes)
1. Clone o repositório e abra o terminal **na raiz do projeto**.
2. Inicie o `hermes` nessa pasta para que ele carregue `AGENTS.md`, `agent/` e `skills/`.
3. Envie um cenário de laboratório (ex.: um login com SQL concatenado ou um servidor Ubuntu exposto) e verifique se o agente faz perguntas de contexto antes de sugerir qualquer correção.
