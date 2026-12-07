# Processo de construção

O jeito de construir software do problema à operação, separado de qualquer projeto: o [processo](processo/processo.md) em si, as skills de cada passo, os subagentes da fase B e um hook que barra dados pessoais reais. Tudo isso é distribuído como um plugin do Claude Code, e cada projeto o usa por referência.

O primeiro projeto que segue o processo é o [Ninho](https://github.com/luisgutobh-dev/ninho).

## O que fica aqui e o que vai para o projeto

| | Onde mora | Como chega ao projeto |
| --- | --- | --- |
| Processo, skills, subagentes e hook | Este repositório | Por referência, como plugin. Uma melhoria aqui chega a todos os projetos quando o plugin é atualizado |
| `docs/processos.md` (módulos, adaptações, onde estamos), `AGENTS.md`, `CLAUDE.md`, `.claude/settings.json` | [`templates/projeto/`](templates/projeto/) | Por cópia, uma vez. Depois disso o arquivo é do projeto. `/processo:atualizar-processo` traz as mudanças de versões novas |
| Contexto, stack, ADRs, documentos do produto | O projeto | Não sai de lá |

## O plugin

| Peça | Nome | Para quê |
| --- | --- | --- |
| Skill | `processo` | Lê o processo e o `docs/processos.md` do projeto antes de qualquer trabalho |
| Skills dos passos | `entrevistas-de-descoberta`, `prd`, `ddd`, `design-doc`, `adr`, `shaping`, `cards-para-agentes` | Templates e checklists de cada artefato |
| Skill | `conduzir-modulo` | Orquestra os passos 5 a 9 de um módulo com os subagentes, um PR por passo |
| Skill | `atualizar-processo` | Leva as mudanças de uma versão nova para o projeto, por PR (só quando chamada) |
| Subagente | `contexto-do-modulo` | Brief do módulo (só leitura) |
| Subagente | `redator-de-passo` | Rascunho do artefato do passo, com as decisões listadas para o mantenedor |
| Subagente | `revisor-de-portao` | Confere o portão e a coerência entre documentos, sem ter escrito o artefato (só leitura) |
| Subagente | `consolidador` | Atualiza os documentos compartilhados e "Onde estamos" |
| Hook | `verificar_dados_sensiveis.py` | Barra dado pessoal real antes de um arquivo ser escrito ou commitado |

Todas as skills são chamadas com o prefixo do plugin, por exemplo `/processo:conduzir-modulo rotina`.

## Usar num projeto

1. Copie os arquivos de [`templates/projeto/`](templates/projeto/) para o projeto e preencha os `<>`. Acrescente o trecho de `gitignore.trecho` ao `.gitignore`.
2. O `.claude/settings.json` registra este repositório como marketplace e habilita o plugin para quem abrir o projeto. Na primeira vez, o Claude Code pede para confiar na pasta e para instalar o plugin.
3. Para instalar à mão: `/plugin marketplace add luisgutobh-dev/processo-de-construcao` e depois `/plugin install processo@luisgutobh-processo`.

Para testar uma mudança no plugin antes de publicá-la: `claude --plugin-dir /caminho/deste/repositorio`.

## Hook de dados sensíveis

Antes de o Claude escrever ou editar um arquivo do projeto, e antes de um `git commit`, o hook procura:

- CPF com dígitos verificadores válidos;
- número de cartão que passa no algoritmo de Luhn;
- cada linha das listas locais, que nunca vão para o Git: `.claude/dados-sensiveis.local.txt` no projeto e `~/.claude/dados-sensiveis.txt` para todos os projetos.

Nas listas, cada linha é um texto (comparado sem diferenciar maiúsculas nem acentos, só como palavra inteira) ou, começando com `re:`, uma expressão regular. Linhas com `#` são comentários. Exemplo:

```text
# nomes reais
Nome Sobrenome
# apelido de conta
re:conta\s+final\s+\d{4}
```

Achou algo: a ação é bloqueada e o Claude recebe o arquivo e o tipo do achado, com o valor mascarado.

O hook precisa de `python3` no PATH. Para barrar também os commits feitos por pessoas, use o mesmo script como pre-commit do git:

```sh
# .git/hooks/pre-commit
python3 /caminho/do/plugin/scripts/verificar_dados_sensiveis.py --staged
```

Para conferir arquivos inteiros: `python3 scripts/verificar_dados_sensiveis.py --arquivos docs/*.md`.

## Mudar o processo

Ver [Como o processo muda](processo/processo.md#como-o-processo-muda). Toda mudança entra por PR aqui, com uma linha no [CHANGELOG](CHANGELOG.md) e a versão nova em `.claude-plugin/plugin.json`.
