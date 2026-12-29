# Changelog

Formato: uma seção por versão, a mais nova em cima. Major, minor e patch como em [Como o processo muda](processo/processo.md#como-o-processo-muda).

## 2.7.1 (29/12/2026)

Patch: o hook `Stop` do modelo segura o agente também quando a falha cita um arquivo que não existe.

- Com a saída padrão vazia e "No such file" na saída de erro, o Claude Code conclui que o script do hook não existe e deixa o agente encerrar. O hook agora escreve também na saída padrão.
- Adaptação nos projetos: quem já copiou `settings.trecho-fundacao.json` troca o comando do hook no `.claude/settings.json`.

## 2.7.0 (28/12/2026)

Minor: lead time e vazão dos cards, medidos pelo GitHub.

- Passo 10 e skill `cards-para-agentes`: etiquetas `card`, `pronto`, `em-andamento` e `em-revisao` nas issues.
- Passo 11 e skill `conduzir-card`: o agente troca a etiqueta ao começar e ao abrir o último PR, e deixa no PR a linha "Minutos do mantenedor", que o mantenedor preenche antes do merge.
- Passo 14: definição de cada métrica, e o ritmo medido substitui a hipótese do pitch depois dos 3 primeiros cards.
- Script novo `scripts/metricas_dos_cards.py`, só leitura, com testes.
- Adaptação nos projetos: criar as quatro etiquetas no repositório.

## 2.6.0 (28/12/2026)

Minor: limites padrão para a execução de um card sem acompanhamento.

- Passo 11 e skill `conduzir-card`: 60 turnos e US$ 3 por card, com Sonnet e esforço médio, salvo adaptação do projeto. São valores iniciais, a calibrar com os 3 primeiros cards acompanhados.
- Regras para plano com limite de uso (Pro, Max): um card por vez e no máximo um por janela de 5 horas, folga mínima no `/usage` e créditos de uso desligados.
- Adaptação nos projetos: trocar a linha do passo 11 sobre execução sem acompanhamento em `docs/processos.md`.

## 2.5.0 (28/12/2026)

Minor: três tipos de teste entram como padrão e dois como opcionais por módulo.

- **Autorização por rota (padrão):** rota sem permissão declarada é negada, e um teste enumera as rotas e exige a matriz com cada papel, sem sessão e outro dono. A regra veio do Ninho.
- **Segurança automática no CI (padrão):** o escopo de fundação ganha bloqueio de segredos e de dependências vulneráveis e uma varredura agendada.
- **Mutação (padrão só no domínio dos módulos do núcleo):** `scripts/verificar.sh --mutacao` uma vez no fim do card, nos arquivos alterados, e execução agendada no CI, fora dos PRs. Mutante que sobrevive ganha teste ou justificativa no PR.
- **Propriedades e acessibilidade (opcionais por módulo):** a skill `design-doc` pergunta sobre cada um, com uma recomendação, e a decisão do mantenedor fica na seção "13. Testes". Os cards seguem o que estiver lá.
- `cards-para-agentes`, `conduzir-card`, `revisor-de-card` e `revisor-de-portao` passam a pedir e a conferir esses testes.
- Adaptação nos projetos: nos design docs que já existem, completar a seção de testes (autorização, mutação e os dois opcionais, com a decisão do mantenedor); incluir a segurança automática e a autorização por rota no escopo de fundação; copiar o modo `--mutacao` do `verificar.sh` e a linha dele no `AGENTS.md`.

## 2.4.0 (28/12/2026)

Minor: cada agente e skill que implementa ou revisa tem modelo definido.

- Seção nova "Modelo de cada papel" no processo: quem implementa usa `sonnet` e quem revisa usa `opus` com esforço médio, em contexto limpo.
- Cabeçalhos: `revisor-de-card` e `revisor-de-portao` com `opus` e esforço médio; `redator-de-passo` com `opus`; `contexto-do-modulo` e `consolidador` com `sonnet`; `conduzir-card` com `sonnet` (e `--model sonnet` na execução sem acompanhamento).
- `revisao-seguranca-pr` passa a rodar num subagente (`context: fork`) com `opus` e esforço médio, independente da sessão que escreveu o código.
- Adaptação nos projetos: o revisor automático do CI usa `opus` com esforço médio; troca de modelo vai para as adaptações.

## 2.3.0 (28/12/2026)

Minor: o passo 11 ganha condutor, revisor e verificação obrigatória, e a leitura do processo fica menor. Também veio da avaliação contra as [boas práticas do Claude Code](https://code.claude.com/docs/en/best-practices).

- Skill nova `conduzir-card`: do card pronto ao PR aberto, uma sessão e um worktree por card. Execução sem acompanhamento só com limite de turnos e de gasto definidos pelo mantenedor.
- Subagente novo `revisor-de-card`: compara o diff com o card, só leitura, sem estilo. O template de card pede a evidência no PR.
- Fundação: `scripts/verificar.sh` (um comando, rápido por padrão, `--tudo` para o CI) e hook `Stop` que não deixa o agente encerrar com a verificação rápida falhando.
- Leitura sob demanda: a skill `processo` lê as adaptações do projeto e só a seção do passo, e tarefa fora do processo não exige leitura.
- Template do `AGENTS.md`: seção "Comandos" e "O que não dá para descobrir lendo o repositório" no lugar do mapa de pastas.
- Adaptação nos projetos: trocar o item "Processo" do `AGENTS.md` e a frase de leitura do `docs/processos.md`, enxugar o mapa de pastas, definir os limites do passo 11 e incluir a verificação e o hook `Stop` no escopo de fundação.

## 2.2.0 (28/12/2026)

Minor: o hook fica mais rígido e o template ganha permissões. Veio da avaliação do pipedev contra as [boas práticas do Claude Code](https://code.claude.com/docs/en/best-practices).

- **Hook de dados sensíveis bloqueia quando não consegue conferir** (sem Python 3, erro no script, git falhando, tempo esgotado). Antes, avisava e deixava passar. O commit passa a ser conferido no repositório da pasta atual, o que cobre worktrees, e o primeiro commit de um repositório também é conferido.
- Template `.claude/settings.json`: `deny` de leitura para `.env`, `.env.local` e as listas de dados sensíveis.
- Testes do hook e CI, que também confere se a versão do `processo.md` bate com a do `plugin.json`.
- Arrumação: versão do `processo.md` (estava em 1.0.0), ordem deste changelog e `.pyc` fora do Git.
- Adaptação nos projetos: copiar o bloco `permissions` do template para o `.claude/settings.json`.

## 2.1.0 (24/12/2026)

Minor: skill nova e um item novo no ciclo do card, sem quebrar o que existe.

- Skill nova `revisao-seguranca-pr`: revisa a segurança de um PR com o modelo de ameaças da OWASP (4 perguntas e STRIDE) e o OWASP Top 10:2025, com achado por arquivo e linha, resposta (mitigar, eliminar, transferir, aceitar) e o teste que prova a correção.
- Passo 11: revisão de segurança com a skill em todo PR que cruza uma fronteira de confiança, antes da revisão humana. O portão pede que não haja achado alto aberto.
- Passo 7: o modelo de ameaças do design doc passa a dizer o que contém (papéis, fronteiras, dados sensíveis, riscos aceitos), porque é a referência da revisão.
- Fundação: o revisor automático do CI roda a skill do plugin.
- Veio do Ninho, a partir do estudo do OWASP Threat Modeling Cheat Sheet e do Top 10.

## 2.0.0 (24/12/2026)

Major: muda a numeração dos passos, e os projetos precisam se adaptar.

- O passo 10 (Fundação) saiu da fase B. Ele aparecia como pulado em todos os módulos menos o primeiro, e no primeiro se misturava com o desenvolvimento do módulo.
- A fundação virou um **escopo obrigatório do pitch do primeiro ciclo do primeiro módulo** (passo 9), com a mesma lista de itens e o mesmo critério de término. Ela conta no apetite, é quebrada nos primeiros cards e aparece no hill chart. O walking skeleton é a primeira fatia do próprio módulo.
- Os passos seguintes foram renumerados: 10 Cards, 11 Ciclo de cada card, 12 Lançamento, 13 Operação e 14 Medição. A fase B fica igual para todos os módulos (passos 5 a 11).
- Skills: `shaping` trata a fundação como escopo do primeiro módulo (não mais como pré-requisito) e `conduzir-modulo` aponta para o passo 10 (cards) depois do portão 9.
- Adaptação nos projetos: renumerar o "Onde estamos" e as referências a passos 10 a 15 em `docs/processos.md`, e mover para o pitch do primeiro módulo o que estava em "Passo 10" nas adaptações.

## 1.1.0 (10/12/2026)

- Regra nova: o PR liga a issue com `Closes #N`, em inglês, para o GitHub fechá-la no merge ("Fecha #N" não fecha). Está em "O que corre junto com todos os passos", na skill `processo` e no template do `AGENTS.md`. Veio do Ninho, onde as issues #56 e #64 ficaram abertas depois dos PRs que as entregaram.

## 1.0.0 (07/12/2026)

Primeira versão do pipedev, extraída do `docs/processos.md` do Ninho.

- Processo genérico em três fases e 15 passos (14 a partir da 2.0.0), com entrada, saída, skill e portão de cada passo. O que era do Ninho (módulos, ferramentas, ADRs, etapa em casa) ficou nas adaptações do Ninho.
- Layout padrão de `docs/`: `discovery/`, `prd.md`, `prd/`, `ddd/`, `dominio/`, `design/`, `arquitetura.md`, `infraestrutura.md`, `adr/`, `ciclos/`.
- Modo estudo opcional por módulo.
- Fase B com agentes: skill `conduzir-modulo` e os subagentes `contexto-do-modulo`, `redator-de-passo`, `revisor-de-portao` e `consolidador`.
- Skills dos passos: `entrevistas-de-descoberta`, `prd`, `ddd`, `design-doc`, `adr`, `shaping`, `cards-para-agentes`, além de `processo` e `atualizar-processo`.
- Hook de dados sensíveis: CPF, cartão (formatos impressos que passam no Luhn) e listas fora do Git (arquivo do projeto, arquivo do usuário ou a variável `PIPEDEV_DADOS_SENSIVEIS`).
- Templates do que é copiado para o projeto: `docs/processos.md`, `AGENTS.md`, `CLAUDE.md`, `.claude/settings.json` e o trecho do `.gitignore`.
