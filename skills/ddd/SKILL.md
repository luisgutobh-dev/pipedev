---
name: "ddd"
description: "Escreve ou revisa os documentos de DDD de um projeto (mapa estratégico, mapa de contextos, Bounded Context Canvas, event storming, glossário), com templates embutidos. Use quando pedirem modelagem de domínio, subdomínios, bounded contexts, agregados ou linguagem ubíqua."
---

# Documentos de DDD

Os documentos de DDD registram o modelo do domínio: em que partes o problema se divide, onde cada termo tem um só significado, como essas partes conversam e que regras cada uma protege. Eles vêm depois do PRD e antes do design doc: o PRD diz o quê, o DDD diz em que partes o software se divide, o design doc diz como construir cada parte.

Escreva no idioma do projeto e siga a terminologia que ele já usa. Os nomes dos padrões (Domain Model, ACL, OHS) ficam no original.

## De onde vem a estrutura

- **Mapa estratégico e DDD tático:** os conceitos do *Domain-Driven Design* de Eric Evans e do *Learning Domain-Driven Design* de Vlad Khononov (tipos de subdomínio pela complexidade da regra e pelo diferencial; padrões de lógica de negócio Transaction Script, Active Record e Domain Model).
- **Mapa de contextos:** os padrões do [Context Mapping do DDD Crew](https://github.com/ddd-crew/context-mapping).
- **Bounded Context Canvas:** o [canvas do DDD Crew](https://github.com/ddd-crew/bounded-context-canvas).
- **Event storming:** o formato de Alberto Brandolini, com a legenda de cores do [cheat sheet do DDD Crew](https://github.com/ddd-crew/eventstorming-glossary-cheat-sheet).
- **Glossário:** a linguagem ubíqua de cada contexto, com o nome no código.

Se o projeto já tiver esses documentos com outra estrutura, ela vale mais que esta. Use esta só para o que faltar.

## 1. Que documento escrever

| Documento | Responde | Um por | Quando |
| --- | --- | --- | --- |
| Mapa estratégico | Quais subdomínios, de que tipo, em quais bounded contexts; que padrão tático cada contexto usa; agregados e mensagens | Projeto | Depois do PRD geral; atualizado a cada contexto novo |
| Mapa de contextos | Como os contextos e os sistemas externos se relacionam, e por quê | Projeto | Junto com o mapa estratégico, ou separado quando crescer |
| Bounded Context Canvas | Propósito, papel, entradas, saídas, linguagem e regras de um contexto | Contexto | Antes do design doc do módulo que o contém |
| Event storming | Os eventos, comandos, atores e políticas de um processo, em ordem | Processo ou módulo | Antes do canvas, para descobrir as fronteiras |
| Glossário | O significado de cada termo dentro do seu contexto, e o nome no código | Projeto, com uma seção por contexto | Cresce a cada event storming e canvas |

Ordem natural para um módulo novo: event storming → canvas de cada contexto envolvido → termos novos no glossário → ajustes no mapa estratégico e no mapa de contextos.

## 2. Antes de escrever

1. Leia o PRD geral e o do módulo, os documentos de DDD existentes, os ADRs que tocam integração e o design doc, se já houver.
2. Confira onde o projeto guarda cada documento (por exemplo, mapa estratégico numa pasta e canvas, event storming, glossário e mapa de contextos em outra). Não mova documentos sem pedido.
3. Anote os conflitos entre fontes. Não escolha em silêncio: viram pergunta em aberto ou pergunta para quem mantém o projeto.
4. Siga o fluxo do projeto para documentos (issue, branch, PR). Se nada estiver definido, entregue por PR.

## 3. Regras para todos os documentos de DDD

- **Cabeçalho padrão:** título `# <Projeto ou contexto>: <documento>`, e logo abaixo uma linha `<DD/MM/AAAA> · <formato de referência, com link> · <status>`. Status: rascunho em revisão, aprovado, ou substituído (com link).
- Diga de quais fontes o documento parte, com links.
- Cite requisitos pelos IDs do PRD; não copie o texto deles.
- Nenhuma tecnologia como requisito. Fila, banco ou framework só aparecem citando o ADR que os decidiu.
- Decisões tomadas levam a data ("decidido em DD/MM") e, quando houver, o link para ADR ou PR.
- O mesmo termo, o mesmo nome em todos os documentos. Termo novo entra no glossário no mesmo PR.
- Um fato mora num documento só; os outros apontam para ele. Quando um trecho migra (por exemplo, o mapa de contextos sai do mapa estratégico), deixe no lugar antigo uma linha com o link e a data.
- Mensagens entre contextos dizem sempre se são **evento** (fato, no passado) ou **comando** (intenção, no imperativo), e se são **internas** ou **públicas** (contrato versionado).
- Lições de estudo e reflexões pessoais não entram nos documentos de modelo.
- Seção que não se aplica fica com uma linha dizendo por quê, em vez de sumir.

## 4. Mapa estratégico

Como preencher:

- **Subdomínios:** tipo (core, supporting, generic) decidido só por dois critérios: complexidade da regra de negócio (não a técnica) e diferencial (dá para comprar pronto?). Generic comprado também entra, marcado como "não é código do projeto".
- **Bounded contexts:** não são 1 para 1 com subdomínios; diga quando um contexto junta dois. A coluna de linguagem lista os termos que marcam a fronteira.
- **Termos que testaram as fronteiras:** palavras com o mesmo nome e sentidos diferentes em contextos diferentes, e o que isso decidiu.
- **DDD tático:** um padrão de lógica por contexto (Domain Model só onde a regra justifica, normalmente no core), o porquê, e se usa Event Sourcing. Para os contextos com Domain Model: entidades e objetos de valor (o teste é a igualdade), agregados com a invariante que cada um protege e o estado mínimo, e onde mora cada regra que cruza agregados.
- **Catálogo de mensagens:** origem, mensagem, tipo, quem recebe, alcance.

````markdown
# <Projeto>: mapa estratégico de DDD

<DD/MM/AAAA> · Conceitos de Evans e Khononov · <status>

Fontes: [PRD](<link>)<, outros>.

## Resumo

<O domínio em uma frase. Quantos subdomínios (quantos core), quantos bounded contexts, quais sistemas externos. Onde vale o melhor esforço de modelagem.>

## Subdomínios

O tipo vem de dois critérios: a complexidade da regra de negócio e o diferencial.

| Subdomínio | Tipo | Por quê |
| --- | --- | --- |
| <nome> | <core, supporting, generic> | <regra e diferencial, com IDs do PRD> |

## Bounded contexts

| Contexto | Subdomínios | Linguagem que marca a fronteira |
| --- | --- | --- |
| <contexto> | <subdomínios> | <termos> |

Termos que testaram as fronteiras:

- **<termo>.** <sentido em cada contexto e o que isso decidiu>

## Mapa de contextos

<A tabela de relações, ou uma linha com o link para o documento do mapa de contextos.>

## DDD tático

### Padrão de lógica de negócio por contexto

| Contexto | Padrão | Por quê |
| --- | --- | --- |
| <contexto> | <Domain Model, Active Record, Transaction Script> | <motivo; Event Sourcing sim ou não> |

### <Contexto com Domain Model>: entidades e objetos de valor

| Conceito | Tipo | Identidade ou motivo |
| --- | --- | --- |
| <conceito> | <Entidade, Objeto de valor> | <o que o identifica, ou por que é valor> |

### Agregados e invariantes

| Agregado (raiz) | Invariante que protege | Estado mínimo |
| --- | --- | --- |
| <agregado> | <regra, com ID> | <o que guarda> |

<Regras que cruzam agregados: em qual mora e como o outro fica sabendo.>

### Contextos supporting e generic

| Contexto | Agregado (raiz) | Dentro dele | Invariante ou regra |
| --- | --- | --- | --- |
| <contexto> | <agregado> | <VOs e entidades> | <regra> |

### Catálogo de eventos e comandos

| Origem | Mensagem | Tipo | Quem recebe | Alcance |
| --- | --- | --- | --- | --- |
| <contexto> | `<Nome>` | <Evento, Comando> | <destino e para quê> | <interno, público e versionado> |
````

## 5. Mapa de contextos

Como preencher: um diagrama com upstream em cima e downstream embaixo, e uma tabela com o porquê de cada relação. Escreva a regra que decide as relações externas (por exemplo, ACL onde protege o core, conformista onde o outro modelo basta). Padrões de organização de equipes (cliente-fornecedor, parceria) só se aplicam se houver mais de uma equipe; diga isso. Feche com os Shared Kernels (ou "nenhum") e com o que roda como serviço separado, se houver.

````markdown
# <Projeto>: mapa de contextos

<DD/MM/AAAA> · Formato do [Context Mapping do DDD Crew](https://github.com/ddd-crew/context-mapping) · <status>

Como os <N> bounded contexts do [mapa estratégico](<link>) se relacionam entre si e com os sistemas externos.

<A regra que decide cada relação externa.>

```mermaid
flowchart LR
  subgraph Externos
    EXT[<Sistema externo>]
  end
  EXT -- ACL --> A[<Contexto A>]
  A -- Conformista --> B[<Contexto B>]
```

| Upstream | Downstream | Padrão | Por quê |
| --- | --- | --- | --- |
| <upstream> | <downstream> | <ACL, Conformista, OHS + PL, Cliente-fornecedor, Parceria, Shared Kernel> | <motivo> |

<Shared Kernel: quais, ou "nenhum" e por quê.>

<Serviços separados do monólito, se houver, e por quê.>
````

## 6. Bounded Context Canvas

Como preencher: as seções do canvas do DDD Crew, nesta ordem. Classificação estratégica nos três eixos (importância, modelo de negócio, evolução). Papel do domínio pelos arquétipos do DDD Crew (execução, auditoria, gateway, especificação, rascunho, análise, aplicação de regras). Entradas e saídas com o tipo de mensagem e, se o contexto tiver fases, a fase. Decisões de negócio numeradas, cada uma com o ID do requisito.

````markdown
# Bounded Context Canvas: <Contexto>

<DD/MM/AAAA> · Formato do [Bounded Context Canvas do DDD Crew](https://github.com/ddd-crew/bounded-context-canvas) · <status><· Fase N, se o contexto inteiro for de uma fase>

Fontes: [PRD do módulo](<link>), [mapa estratégico](<link>)<, outros>.

## Propósito

<O que o contexto entrega e para quem, em uma ou duas frases, sem tecnologia.>

## Classificação estratégica

| Eixo | Valor | Por quê |
| --- | --- | --- |
| Importância | <Core, Supporting, Generic> | <motivo> |
| Modelo de negócio | <Receita, Engajamento, Conformidade, Redução de custo> | <motivo> |
| Evolução | <Gênese, Sob medida, Produto, Commodity> | <motivo> |

## Papel do domínio

- **<Papel>:** <o que faz nesse papel>

## Comunicação de entrada

| Quem envia | Mensagem | Tipo | Fase |
| --- | --- | --- | --- |
| <ator ou contexto> | `<Mensagem>` | <Comando, Evento, Consulta; canal> | <fase> |

## Comunicação de saída

| Para quem | Mensagem | Tipo | Fase |
| --- | --- | --- | --- |
| <contexto ou ator> | `<Mensagem>` | <Comando, Evento; contrato de quem> | <fase> |

## Linguagem ubíqua

<Os termos do contexto.> Definições no [glossário](<link>).

## Decisões de negócio

1. <regra> (<ID>).

## Premissas

- <o que se assume e ainda não foi comprovado>

## Métricas de verificação

<Como saber que o contexto cumpre o propósito; as métricas vêm do PRD.>

## Perguntas em aberto

- <pergunta, ou risco aceito com a data>
````

## 7. Event storming

Como preencher: diga o nível (Big Picture, Process Level ou Design Level), quem fez a sessão e de que fontes. Eventos no passado e com o nome do agregado que muda (`<Agregado><Verbo no particípio>`), comandos no imperativo. Política é "sempre que X, faça Y", sem ninguém clicando. Na tabela, uma linha por evento, numeradas em sequência. Separe as decisões da sessão dos pontos quentes (dúvida, risco, conflito, risco aceito com a data).

````markdown
# Event storming: <Processo ou módulo>

<DD/MM/AAAA> · <nível>, formato do [DDD Crew](https://github.com/ddd-crew/eventstorming-glossary-cheat-sheet) · <status>

Sessão feita por <quem>, a partir de <fontes com link>. Cobre os contextos <contextos>.

## Legenda

| Post-it | Cor | O que é |
| --- | --- | --- |
| Evento de domínio | Laranja | Um fato do negócio, no passado |
| Comando | Azul | Uma intenção, no imperativo |
| Ator | Amarelo | Quem dá o comando |
| Política | Lilás | Uma regra do tipo "sempre que X, faça Y", sem ninguém clicando |
| Sistema externo | Rosa claro | Quem está fora do sistema |
| Ponto quente | Rosa | Dúvida, risco ou conflito |

## Linha do tempo

```mermaid
flowchart LR
  classDef evento fill:#F9A64A,stroke:#B86E1E,color:#000
  classDef comando fill:#7FB3E8,stroke:#3A6EA5,color:#000
  classDef ator fill:#F7E26B,stroke:#B8A42A,color:#000
  classDef politica fill:#C9A8E8,stroke:#7A55A5,color:#000
  classDef externo fill:#F4C6D7,stroke:#B5738C,color:#000

  A1((<Ator>)):::ator --> C1[<Comando>]:::comando --> E1[<Evento>]:::evento
  E1 --> P1[[Sempre que <X>, <faça Y>]]:::politica --> C2[<Comando>]:::comando
```

## Eventos

| # | Evento | Comando ou política | Ator | Contexto | Fase |
| --- | --- | --- | --- | --- | --- |
| 1 | `<Evento>` | `<Comando>` ou política "<regra>" (<ID>) | <ator> | <contexto> | <fase> |

## Decisões da sessão

- <decisão e o motivo>

## Pontos quentes

1. **<tema> (<aberto | risco aceito em DD/MM>).** <explicação>
````

## 8. Glossário

Como preencher: uma seção por bounded context; cada termo com o significado na língua de quem usa o sistema e o nome no código (classe, comando → evento). No fim de cada seção, "Evitar:" com os termos que confundem e por quê. Um termo com dois sentidos aparece nas duas seções, cada uma com o seu.

````markdown
# <Projeto>: glossário

<DD/MM/AAAA> · Linguagem ubíqua dos bounded contexts, a mesma na interface, no código e nas tarefas · <status>

Cada termo vale dentro do seu contexto. O mesmo nome em outro contexto pode ter outro sentido (ver o [mapa estratégico](<link>)).

## <Contexto>

| Termo | Significado | No código |
| --- | --- | --- |
| <termo> | <significado> | `<Nome>` ou `<Comando>` → `<Evento>` |

Evitar: <termo> (<por quê>).
````

## 9. Antes de entregar

- [ ] Cabeçalho com data, formato de referência e status.
- [ ] Todo link relativo abre e todo ID citado (requisito, ADR, PR) existe.
- [ ] Os mesmos nomes de contexto, agregado, evento e comando em todos os documentos de DDD, nos ADRs e no design doc. O que não bate vira pergunta em aberto ou é corrigido no mesmo PR.
- [ ] Toda mensagem entre contextos diz se é evento ou comando, e se é interna ou pública.
- [ ] Termo novo está no glossário.
- [ ] Nenhuma tecnologia como requisito; as que aparecem citam o ADR.
- [ ] O índice de documentos do projeto aponta para o documento novo.