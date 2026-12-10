# <projeto>: instruções para agentes

Vale para qualquer agente de código. O que é só do Claude fica no `CLAUDE.md`.

- Idioma: <idioma>.
- **Processo:** este projeto segue o processo de construção descrito em `docs/processos.md`. Antes de qualquer trabalho, leia esse arquivo e o processo para o qual ele aponta.
- **Fonte da verdade:** os documentos em `docs/`. Toda mudança neles entra por pull request, com issue antes. A branch principal é protegida.
- **Pull requests:** o corpo do PR liga a issue com a palavra-chave em inglês, `Closes #N`, para o GitHub fechá-la no merge. "Fecha #N" não fecha.
- **Dados:** nenhum dado pessoal real no repositório. Exemplos sempre fictícios; logs mascarados.
- **Decisões:** decisão que alguém pode questionar vira ADR em `docs/adr/`. ADR aceito não muda; um novo o substitui.
- **Consolidação:** quando um passo muda uma decisão anterior, o documento anterior é atualizado no mesmo PR.

## Onde fica cada coisa

- <documento>: `<caminho>`
