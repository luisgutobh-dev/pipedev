# Changelog

Formato: uma seção por versão, a mais nova em cima. Major, minor e patch como em [Como o processo muda](processo/processo.md#como-o-processo-muda).

## 1.1.0 (10/12/2026)

- Regra nova: o PR liga a issue com `Closes #N`, em inglês, para o GitHub fechá-la no merge ("Fecha #N" não fecha). Está em "O que corre junto com todos os passos", na skill `processo` e no template do `AGENTS.md`. Veio do Ninho, onde as issues #56 e #64 ficaram abertas depois dos PRs que as entregaram.

## 1.0.0 (07/12/2026)

Primeira versão do pipedev, extraída do `docs/processos.md` do Ninho.

- Processo genérico em três fases e 15 passos, com entrada, saída, skill e portão de cada passo. O que era do Ninho (módulos, ferramentas, ADRs, etapa em casa) ficou nas adaptações do Ninho.
- Layout padrão de `docs/`: `discovery/`, `prd.md`, `prd/`, `ddd/`, `dominio/`, `design/`, `arquitetura.md`, `infraestrutura.md`, `adr/`, `ciclos/`.
- Modo estudo opcional por módulo.
- Fase B com agentes: skill `conduzir-modulo` e os subagentes `contexto-do-modulo`, `redator-de-passo`, `revisor-de-portao` e `consolidador`.
- Skills dos passos: `entrevistas-de-descoberta`, `prd`, `ddd`, `design-doc`, `adr`, `shaping`, `cards-para-agentes`, além de `processo` e `atualizar-processo`.
- Hook de dados sensíveis: CPF, cartão (formatos impressos que passam no Luhn) e listas fora do Git (arquivo do projeto, arquivo do usuário ou a variável `PIPEDEV_DADOS_SENSIVEIS`).
- Templates do que é copiado para o projeto: `docs/processos.md`, `AGENTS.md`, `CLAUDE.md`, `.claude/settings.json` e o trecho do `.gitignore`.
