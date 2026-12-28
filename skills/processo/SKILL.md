---
name: processo
description: O processo de construção (fases, passos, portões, artefatos e agentes). Use ao trabalhar num passo do processo (documento, card ou código) em projeto que tem docs/processos.md, e quando perguntarem em que passo o projeto está, o que vem depois ou qual skill usar.
---

# Processo de construção

1. Leia o `docs/processos.md` do projeto: a versão do processo que ele segue, as adaptações e "Onde estamos". **A adaptação do projeto vale sobre o processo genérico.**
2. Do processo genérico, `${CLAUDE_PLUGIN_ROOT}/processo/processo.md`, leia só a linha do passo na tabela "Resumo" e a seção dele. Ache as duas com `Grep` pelo número do passo (`^\| 7\.` e `^### 7\.`, por exemplo). O arquivo inteiro só quando a pergunta for sobre o processo como um todo.
3. Compare a versão do projeto com a do plugin (`version` em `${CLAUDE_PLUGIN_ROOT}/.claude-plugin/plugin.json`). Se o projeto estiver atrás, diga numa linha e sugira `/pipedev:atualizar-processo`, sem parar o trabalho.
4. Antes de agir, situe o pedido: em que passo e de que módulo ele está, qual skill do passo usar (`conduzir-modulo` nos passos 5 a 9, `conduzir-card` no 11) e qual portão precisa ser verdade antes de avançar.
5. Se o pedido pular um portão (por exemplo, código antes do pitch aprovado), diga qual portão falta e pergunte se o mantenedor quer seguir mesmo assim.

Regras que valem em todo passo:

- Toda mudança em `docs/` entra por pull request, com issue antes. O corpo do PR liga a issue com a palavra-chave em inglês (`Closes #N`), para o GitHub fechá-la no merge; "Fecha #N" não fecha.
- Nenhum dado pessoal real no repositório. Exemplos sempre fictícios.
- Decisão que alguém pode questionar vira ADR.
- Quando um passo muda uma decisão anterior, o documento anterior é atualizado no mesmo PR.
- Lição aprendida não entra nos documentos de modelo.
- Quando a prática mostrar que o processo precisa mudar, registre a mudança nas adaptações do projeto e sugira o PR no repositório do processo (seção "Como o processo muda").
