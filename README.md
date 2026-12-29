# pipedev

O pipedev é o processo de construção de software do problema à operação, separado de qualquer projeto: o [processo](processo/processo.md) em si, as skills de cada passo, os subagentes da fase B e um hook que barra dados pessoais reais. Tudo isso é distribuído como um plugin do Claude Code, e cada projeto o usa por referência.

O primeiro projeto que segue o processo é o [Ninho](https://github.com/luisgutobh-dev/ninho).

## O que fica aqui e o que vai para o projeto

| | Onde mora | Como chega ao projeto |
| --- | --- | --- |
| Processo, skills, subagentes e hook | Este repositório | Por referência, como plugin. Uma melhoria aqui chega a todos os projetos quando o plugin é atualizado |
| `docs/processos.md` (módulos, adaptações, onde estamos), `AGENTS.md`, `CLAUDE.md`, `.claude/settings.json` | [`templates/projeto/`](templates/projeto/) | Por cópia, uma vez. Depois disso o arquivo é do projeto. `/pipedev:atualizar-processo` traz as mudanças de versões novas |
| Contexto, stack, ADRs, documentos do produto | O projeto | Não sai de lá |

## O plugin

| Peça | Nome | Para quê |
| --- | --- | --- |
| Skill | `processo` | Lê as adaptações do projeto e a seção do passo em que o trabalho está |
| Skills dos passos | `entrevistas-de-descoberta`, `prd`, `ddd`, `design-doc`, `adr`, `shaping`, `cards-para-agentes` | Templates e checklists de cada artefato |
| Skill | `revisao-seguranca-pr` | Revisão de segurança de cada PR no passo 11: modelo de ameaças com STRIDE e OWASP Top 10:2025 |
| Skill | `conduzir-modulo` | Orquestra os passos 5 a 9 de um módulo com os subagentes, um PR por passo |
| Skill | `conduzir-card` | Conduz o passo 11 de um card: testes antes, implementação, revisão independente e PR com evidência. O merge é do mantenedor |
| Skill | `atualizar-processo` | Leva as mudanças de uma versão nova para o projeto, por PR (só quando chamada) |
| Subagente | `contexto-do-modulo` | Brief do módulo (só leitura) |
| Subagente | `redator-de-passo` | Rascunho do artefato do passo, com as decisões listadas para o mantenedor |
| Subagente | `revisor-de-portao` | Confere o portão e a coerência entre documentos, sem ter escrito o artefato (só leitura) |
| Subagente | `revisor-de-card` | Compara o diff com o card e aponta só o que afeta a correção (só leitura) |
| Subagente | `consolidador` | Atualiza os documentos compartilhados e "Onde estamos" |
| Script | `metricas_dos_cards.py` | Lead time, vazão e minutos do mantenedor por card, a partir das etiquetas das issues (só leitura) |
| Hook | `verificar_dados_sensiveis.py` | Barra dado pessoal real antes de um arquivo ser escrito ou commitado |

Todas as skills são chamadas com o prefixo do plugin, por exemplo `/pipedev:conduzir-modulo rotina`.

## Usar num projeto

1. Copie os arquivos de [`templates/projeto/`](templates/projeto/) para o projeto e preencha os `<>`. Acrescente o trecho de `gitignore.trecho` ao `.gitignore`. O `scripts/verificar.sh` e o `settings.trecho-fundacao.json` (hook `Stop`) ficam para a fundação, quando houver o que verificar.
2. O `.claude/settings.json` registra este repositório como marketplace e habilita o plugin para quem abrir o projeto. Na primeira vez, o Claude Code pede para confiar na pasta e para instalar o plugin.
3. O mesmo arquivo proíbe (`deny`) o Claude de ler os `.env` e as listas de dados sensíveis. O hook continua lendo as listas, porque roda fora das ferramentas do Claude. A regra não pega um script que abra o arquivo por conta própria.
4. Para instalar à mão: `/plugin marketplace add luisgutobh-dev/pipedev` e depois `/plugin install pipedev@pipedev`.

Para testar uma mudança no plugin antes de publicá-la: `claude --plugin-dir /caminho/deste/repositorio`.

## Hook de dados sensíveis

Antes de o Claude escrever ou editar um arquivo do projeto, e antes de um `git commit`, o hook procura:

- CPF com dígitos verificadores válidos;
- número de cartão que passa no algoritmo de Luhn;
- cada item das listas de dados sensíveis, que nunca vão para o Git:
  - `.claude/dados-sensiveis.local.txt` no projeto (ignorado pelo `.gitignore`);
  - `~/.claude/dados-sensiveis.txt`, para todos os projetos da máquina;
  - a variável de ambiente `PIPEDEV_DADOS_SENSIVEIS`, com os itens separados por `;`. É a opção para sessões do Claude Code na nuvem, que clonam o repositório do zero e não têm o arquivo local: configure a variável no ambiente da sessão.

Nas listas, cada item é um texto (comparado sem diferenciar maiúsculas nem acentos, só como palavra inteira) ou, começando com `re:`, uma expressão regular. Linhas com `#` são comentários. Exemplo:

```text
# nomes reais
Nome Sobrenome
# apelido de conta
re:conta\s+final\s+\d{4}
```

Achou algo: a ação é bloqueada e o Claude recebe o arquivo e o tipo do achado, com o valor mascarado.

O hook roda pelo `bash` e usa o primeiro Python 3 que achar (`python3`, `python` ou o lançador `py` do Windows). **Se não conseguir conferir, ele bloqueia:** sem Python 3, com erro no script ou com o git falhando, o Claude não edita arquivos, não roda comandos ou não faz o commit, conforme o caso, e recebe o motivo. O `onFailure: "block"` do `hooks.json`, que cobre também o tempo esgotado, exige o Claude Code 2.1.295 ou mais novo. No Windows, o Claude Code precisa do Git Bash. Para barrar também os commits feitos por pessoas, use o mesmo script como pre-commit do git:

```sh
# .git/hooks/pre-commit
python3 /caminho/do/plugin/scripts/verificar_dados_sensiveis.py --staged
```

Para conferir arquivos inteiros: `python3 scripts/verificar_dados_sensiveis.py --arquivos docs/*.md`.

## Conferir este repositório

```sh
pipx run ruff==0.17.8 check .
git ls-files -z '*.sh' | xargs -0 pipx run --spec shellcheck-py==0.12.0.1 shellcheck
python3 -m unittest discover -s tests
claude plugin validate .
```

O CI roda os quatro em cada PR. As regras do lint ficam em `ruff.toml` e `.shellcheckrc`.

## Mudar o processo

Ver [Como o processo muda](processo/processo.md#como-o-processo-muda). Toda mudança entra por PR aqui, com uma linha no [CHANGELOG](CHANGELOG.md) e a versão nova em `.claude-plugin/plugin.json`.
