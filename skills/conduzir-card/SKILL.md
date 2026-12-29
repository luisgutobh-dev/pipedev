---
name: conduzir-card
description: Conduz o passo 11 do processo para um card pronto, da leitura da issue ao PR com evidência, com testes antes do código e um revisor independente. Use quando pedirem para implementar, continuar ou corrigir um card ou issue de um projeto que segue o pipedev.
argument-hint: "<número da issue>"
model: sonnet
---

# Conduzir um card

Você implementa **um** card e termina com um PR aberto. O merge, o deploy e qualquer decisão que o card não traz são do mantenedor.

## 1. Antes de começar

1. Leia a issue do card e só o que ela cita: requisitos, seção do design doc, ADRs e termos do glossário. Do `docs/processos.md`, leia as adaptações do passo 11.
2. Confira se o card está pronto: tem limite, cenários Dado/Quando/Então e "Não fazer", e o que está em "Depende de" já foi mesclado. Se faltar algo, diga o quê e pare.
3. Confira se o projeto tem o comando de verificação (seção "Comandos" do `AGENTS.md`). Só um card de fundação pode começar sem ele.
4. Trabalhe numa sessão nova, com uma branch e um worktree só deste card. Se a sessão já tem outro assunto, ou se está na branch principal, sugira ao mantenedor abrir `claude --worktree card-<N>`.
5. Marque o começo: na issue, troque a etiqueta `pronto` por `em-andamento`. Se as etiquetas de estado não existirem no projeto, siga sem elas e diga isso no PR.

## 2. Construir

1. Transforme os cenários do card em testes e rode-os: eles precisam **falhar pelo motivo certo**. Guarde a saída. Rota nova ou alterada entra na matriz de autorização neste momento, antes do código.
2. Implemente na ordem de camadas do projeto (ADR ou adaptação do passo 11), sem sair do limite do card.
3. Rode a verificação rápida ao longo do trabalho e a completa no fim. Se um teste existente falhar, corrija o código, não o teste. Se o teste estiver errado, isso é uma pergunta para o mantenedor.
4. Se o card pede teste de mutação, rode-o no fim, só sobre os arquivos de domínio alterados (o comando está na seção "Comandos" do `AGENTS.md`). Para cada mutante que sobreviver, escreva o teste que falta ou justifique no PR por que ele não muda o comportamento. Não desligue mutante nem reduza a nota mínima para passar.
5. Regra ambígua, conflito com um documento ou necessidade de sair do limite: pare e pergunte. Sem ninguém acompanhando, comente a pergunta na issue e encerre sem escolher em silêncio.

## 3. Revisar

1. Grave o diff da branch contra a principal num arquivo temporário fora do repositório e chame o subagente `revisor-de-card` com o texto do card, o caminho do diff e os arquivos alterados.
2. Corrija as lacunas que ele apontar e rode a verificação completa de novo. O que for decisão vai para o mantenedor. Uma segunda rodada do revisor só se a correção mudou comportamento.
3. Se o PR cruza uma fronteira de confiança, rode a skill `revisao-seguranca-pr`.

## 4. Abrir o PR

Um PR por card, ligado à issue com `Closes #N` (ou `Refs #N`, se o card ainda terá outro PR), com:

- o que mudou, em até 5 linhas;
- **evidência:** cada comando rodado e o fim da saída dele, o teste falhando antes e passando depois e, se houver tela, a captura. "Os testes passam" sem a saída não conta;
- o resultado do `revisor-de-card` e o que foi feito com cada lacuna;
- os documentos que o card muda (glossário, design doc, ADR), no mesmo PR;
- o que ficou de fora e as perguntas abertas;
- a linha `Minutos do mantenedor:` vazia, para ele preencher antes do merge. Não a preencha por ele.

Com o último PR do card aberto, troque na issue a etiqueta `em-andamento` por `em-revisao`. Se a revisão pedir mudança, a etiqueta fica como está.

Pare aqui. Não faça merge, não ligue feature flag e não comece outro card.

## Sem ninguém acompanhando

Só rode assim se todas as respostas forem sim:

1. O card diz o que é estar pronto?
2. A verificação roda sozinha e o hook `Stop` está ligado?
3. A branch principal está protegida e o trabalho fica num worktree?
4. Os limites estão claros? Valem os das adaptações do passo 11 do projeto; sem eles, os padrões do processo: 60 turnos e US$ 3 por card, com Sonnet e esforço médio. Não aumente um limite por conta própria.
5. O resultado é um PR que uma pessoa aprova?
6. Em plano com limite de uso (Pro, Max), o mantenedor conferiu o `/usage` e há folga (menos de 50% da janela de 5 horas e de 70% da semana usados)? Só ele vê esse número: ao sugerir a execução, lembre-o de olhar.

```sh
claude -p "/pipedev:conduzir-card <N>" --worktree card-<N> \
  --model sonnet --effort medium --permission-mode auto \
  --max-turns 60 --max-budget-usd 3
```

Um card por vez, e no máximo um por janela de 5 horas. Se a execução parar no limite, não a repita com um limite maior: veja se o card está grande demais e devolva-o para ser quebrado, ou termine com o mantenedor acompanhando.

O worktree de uma execução com `-p` não é apagado sozinho: depois do merge, `git worktree remove <caminho>`.
