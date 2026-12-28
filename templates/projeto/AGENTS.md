# <projeto>: instruções para agentes

Vale para qualquer agente de código. O que é só do Claude fica no `CLAUDE.md`.

- Idioma: <idioma>.
- **Processo:** este projeto segue o processo de construção descrito em `docs/processos.md`. Ao trabalhar num passo do processo (documento em `docs/`, card ou código), use a skill `pipedev:processo` ou, sem o plugin, leia as adaptações e o "Onde estamos" desse arquivo e, no processo para o qual ele aponta, só a seção do passo. Correção de texto, dúvida e tarefa fora do processo não precisam dessa leitura.
- **Fonte da verdade:** os documentos em `docs/`. Toda mudança neles entra por pull request, com issue antes. A branch principal é protegida.
- **Pull requests:** o corpo do PR liga a issue com a palavra-chave em inglês, `Closes #N`, para o GitHub fechá-la no merge. "Fecha #N" não fecha.
- **Dados:** nenhum dado pessoal real no repositório. Exemplos sempre fictícios; logs mascarados.
- **Decisões:** decisão que alguém pode questionar vira ADR em `docs/adr/`. ADR aceito não muda; um novo o substitui.
- **Consolidação:** quando um passo muda uma decisão anterior, o documento anterior é atualizado no mesmo PR.

## Comandos

_Preenchidos na fundação. São a forma de conferir o próprio trabalho: rode e mostre a saída, em vez de só dizer que passou._

- Instalar: `<comando>`
- Verificação rápida (tipos, lint, testes sem container): `scripts/verificar.sh`
- Verificação completa, igual à do CI: `scripts/verificar.sh --tudo`
- Mutação, só no domínio do núcleo e fora das duas acima: `scripts/verificar.sh --mutacao <arquivos>`
- Um arquivo de teste: `<comando> <caminho>`

## O que não dá para descobrir lendo o repositório

_Só o que engana ou não está escrito em outro lugar: decisão tomada fora do repositório, pasta que parece morta e não é, variável que os testes exigem, correção que já foi pedida duas vezes. Mapa de pastas não entra._

- <item>
