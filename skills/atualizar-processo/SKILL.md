---
name: atualizar-processo
description: Traz para um projeto as mudanças de uma versão nova do processo de construção, comparando a versão registrada no docs/processos.md do projeto com a do plugin, e abre o PR de adaptação. Use quando pedirem para atualizar o processo do projeto ou quando a skill processo avisar que o projeto está atrás.
disable-model-invocation: true
---

# Atualizar o processo de um projeto

As skills e os agentes chegam ao projeto sozinhos quando o plugin é atualizado. O que não chega sozinho é o que foi **copiado** para o projeto: `docs/processos.md`, `AGENTS.md`, `CLAUDE.md`, `.claude/settings.json` e a estrutura de `docs/`. Esta skill cuida só disso.

1. Leia a versão registrada no topo do `docs/processos.md` do projeto e a do plugin (`version` em `${CLAUDE_PLUGIN_ROOT}/.claude-plugin/plugin.json`). Se forem iguais, diga que está em dia e pare.
2. Leia `${CLAUDE_PLUGIN_ROOT}/CHANGELOG.md` e separe as entradas entre a versão do projeto e a do plugin.
3. Para cada entrada, decida se ela pede mudança no projeto:
   - pasta ou artefato novo, ou que mudou de lugar → mover ou criar no projeto;
   - regra nova que precisa estar no `AGENTS.md` ou no `CLAUDE.md` → comparar com `${CLAUDE_PLUGIN_ROOT}/templates/projeto/` e propor o trecho;
   - passo ou portão novo → conferir se "Onde estamos" precisa de linha nova;
   - só texto de skill ou agente → nada a fazer no projeto.
4. Confira as adaptações do projeto em `docs/processos.md`. A que virou regra do processo na versão nova sai de lá. A que conflita com a versão nova vai para o mantenedor decidir: manter como adaptação ou adotar a regra nova. **Não apague adaptação sem essa decisão.**
5. Mostre ao mantenedor a lista de mudanças propostas, agrupadas por arquivo, e espere a aprovação.
6. Com a aprovação: issue, branch, as mudanças, a versão nova no topo do `docs/processos.md` e um PR que cita as entradas do CHANGELOG.

Nunca sobrescreva um arquivo do projeto com o template inteiro. O template mostra a forma; o conteúdo é do projeto.
