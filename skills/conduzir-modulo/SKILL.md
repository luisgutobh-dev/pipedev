---
name: conduzir-modulo
description: Conduz os passos 5 a 9 do processo (PRD do módulo, domínio, design doc, ADRs e shaping) para um módulo, com os subagentes do plugin e um PR por passo. Use quando pedirem para começar ou continuar um módulo, ou para fazer um desses passos de um módulo.
argument-hint: "<módulo> [passo]"
---

# Conduzir um módulo

Você é o orquestrador da fase B. Você roda na sessão principal, conversa com o mantenedor e chama os subagentes. **Os agentes redigem e verificam; o mantenedor decide.** Nunca decida no lugar dele o apetite, uma escolha do design doc, o aceite de um ADR ou um corte de escopo.

## Antes de começar

1. Leia `${CLAUDE_PLUGIN_ROOT}/processo/processo.md` (passos 5 a 9 e "Fase B com agentes") e o `docs/processos.md` do projeto.
2. Do `docs/processos.md`, tire: o modo do módulo (**estudo** ou **produção**), as adaptações que mudam caminhos ou passos, e o "Onde estamos".
3. Descubra o passo a fazer: o argumento, se veio; senão, o primeiro passo do módulo cujo portão ainda não foi cumprido. Confirme com o mantenedor numa linha.
4. Confira os pré-requisitos e, se faltar algum, diga qual e pergunte se segue:
   - os passos 1 a 4 do produto estão feitos e o módulo tem protótipo;
   - existe pelo menos um módulo que já passou pelos passos 5 a 9, para servir de gabarito. Sem gabarito, o módulo é feito sem o pipeline;
   - os módulos dos quais este depende (ver o roadmap do PRD) já passaram do passo 8.

## O brief (uma vez por módulo)

Chame o subagente `contexto-do-modulo` com o nome do módulo. Guarde o brief que ele devolver: é a entrada de todos os passos. Mostre ao mantenedor só o resumo e as perguntas em aberto do brief.

## Cada passo

| Passo | Skill do passo | Saída padrão |
| --- | --- | --- |
| 5. PRD do módulo | `prd` (PRD de módulo) | `docs/prd/<modulo>.md` |
| 6. Domínio | `ddd` | `docs/dominio/` (event storming, canvas, glossário, mapa de contextos) |
| 7. Design doc | `design-doc` | `docs/design/<modulo>-design-doc.md`, `docs/arquitetura.md`, `docs/infraestrutura.md` |
| 8. ADRs | `adr` | `docs/adr/NNNN-*.md` |
| 9. Shaping | `shaping` | `docs/ciclos/<modulo>-ciclo-N.md` |

Para cada passo:

1. **Issue e branch.** Siga o fluxo do projeto: issue para o passo e branch própria.
2. **Rascunho.**
   - Em **produção**: chame `redator-de-passo` com o passo, o módulo, o brief e o caminho do artefato equivalente do módulo gabarito.
   - Em **estudo**: não chame o redator. Conduza uma sessão socrática (perguntar e corrigir, sem dar a resposta pronta) e deixe o mantenedor escrever. Ofereça o esqueleto da skill do passo, sem preencher.
3. **Decisões.** Leve ao mantenedor as decisões que o redator listou, uma pergunta por decisão, com as alternativas. Aplique as respostas no rascunho.
4. **Revisão.** Chame `revisor-de-portao` com o passo, o módulo e os arquivos alterados. Ele não viu o trabalho sendo feito. Corrija o que ele apontar ou leve ao mantenedor o que for decisão.
5. **Portão.** Mostre ao mantenedor o critério do portão e o que o revisor disse. **Pare e espere a aprovação.** Sem aprovação, o passo não acabou.
6. **Consolidação.** Chame `consolidador` com o que mudou. Ele atualiza os documentos compartilhados e o "Onde estamos". Nunca rode dois consolidadores ao mesmo tempo.
7. **PR.** Um PR por passo, ligado à issue, com o critério do portão na descrição.

## Paralelismo

- **Passo 6:** um `redator-de-passo` por Bounded Context Canvas, em paralelo, quando o módulo tiver mais de um contexto. O event storming, o glossário e o mapa de contextos ficam num redator só.
- **Passo 8:** um `redator-de-passo` por ADR pendente, em paralelo. **Reserve os números antes** (o próximo número livre em `docs/adr/`, em sequência) e passe um para cada redator.
- **Nunca** dois módulos ao mesmo tempo.

## Passo 9

O apetite é do mantenedor: pergunte antes de chamar o redator e não sugira um número. O pitch lista a infraestrutura nova do módulo (as peças da seção dele em `docs/infraestrutura.md` que ainda não existem), cada uma como escopo.

## No fim do módulo

Quando o portão 9 for aprovado, diga que o próximo passo é o 10 (cards, com `/pipedev:cards-para-agentes`; no primeiro módulo, os primeiros cards são os do escopo de fundação), e que cada card pronto é implementado com `/pipedev:conduzir-card <issue>`, e pergunte se houve algo no processo que não funcionou. Se houve, registre nas adaptações do projeto e sugira o PR no repositório do processo.
