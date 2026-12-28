---
name: "design-doc"
description: "Escreve ou revisa o design doc de um módulo ou feature de software, com template embutido (C4, DDD, decisões com alternativas). Use quando pedirem design doc, desenho técnico ou arquitetura de um módulo."
---

# Design doc de módulo

O design doc diz **como** construir o que o documento de requisitos (PRD) do módulo pede. Ele parte do que já foi decidido, mostra as alternativas de cada decisão ainda aberta e recomenda uma. A escolha é de quem mantém o projeto.

Escreva no idioma do projeto e siga a terminologia que ele já usa.

## De onde vem a estrutura

Não é um template pronto de terceiros. O esqueleto é o design doc no estilo do Google (resumo, objetivos e não objetivos, visão geral, alternativas, segurança, observabilidade, plano, perguntas em aberto). A visão geral usa o C4, do nível 1 ao 3, descendo até as portas e os adaptadores da arquitetura hexagonal. O modelo de domínio segue o DDD tático, separado por fase. As decisões seguem o formato de ADR (alternativas, prós e contras, recomendação). As seções de versão simplificada, capacidade e testes ajudam a justificar cada peça.

Se o projeto já tiver um template ou um design doc anterior, ele vale mais que este. Use este só para o que faltar.

## 1. Antes de escrever

1. Diga para quem é o doc e que pergunta ele responde (por exemplo: quem mantém o projeto e quem vai escrever as stories; responde "que peças, em que ordem, e o que ainda falta decidir").
2. Leia as fontes do projeto: o processo de desenvolvimento, se existir; o PRD do módulo e o PRD geral; o modelo de domínio (mapa de contextos, glossário); os ADRs; os protótipos ou telas; e os design docs de módulos com que este conversa.
3. Anote os conflitos entre fontes. Não escolha em silêncio: eles vão para as perguntas em aberto ou viram pergunta para quem mantém o projeto.
4. Siga o fluxo do projeto para documentos (issue, branch, PR). Se nada estiver definido, entregue o doc por PR.

## 2. Regras de conteúdo

- Cite os requisitos pelos IDs do PRD; não copie o texto deles.
- Requisito não funcional não nomeia tecnologia. No design doc, tecnologia só aparece como **decisão com alternativas** (seção 8) ou em "já decidido", com a fonte. Cada decisão aberta vira ADR antes da etapa em que entra.
- Separe o que está **decidido** (com data e link para ADR, PR ou issue) do que é **proposta** ou **inferência**. Não invente rota, número ou comportamento sem marcar como estimativa ou proposta.
- Não diga que algo foi testado ou medido sem ter sido.
- Sem dados reais de usuários nos exemplos.
- Seções que não se aplicam ficam com uma linha dizendo por quê, em vez de sumir.

## 3. Como preencher cada seção

- **Cabeçalho e resumo:** data, versão, status e a issue ou tarefa de origem. O resumo tem um tópico por fase e cabe numa tela.
- **Objetivos e não objetivos:** cada objetivo cita os IDs do PRD. Não objetivo é uma escolha consciente, com o lugar onde aquilo fica, se fica.
- **Visão geral (C4):** use a notação do C4 em mermaid `flowchart` (caixa com nome, tipo entre colchetes com a tecnologia e uma frase; seta com o que passa e o protocolo; borda tracejada para o que entra em fase posterior). Nível 1 em diagrama. Nível 2 como recorte do diagrama de contêineres do sistema, mais uma tabela com a fase de cada contêiner. Nível 3 como diagrama hexagonal com adaptadores de entrada, casos de uso, portas, domínio e adaptadores de saída e as relações entre eles (setas no sentido da chamada), mais a árvore de pastas. Se o projeto tiver um doc de arquitetura com os níveis 1 e 2 do sistema inteiro, use os mesmos nomes de contêiner e atualize esse doc quando o módulo trouxer contêiner novo. Diga que regra automática (fitness function, lint de dependências) protege a fronteira.
- **Modelo de domínio:** por fase. Use o padrão de lógica de negócio que cabe em cada parte (Domain Model, Active Record, Transaction Script). Se o MVP usar menos agregados que o modelo estratégico, explique por quê. Para uma regra que cruza agregados, diga onde ela mora (caso de uso, serviço de domínio, saga) e como trata a concorrência. Eventos em tabela, separando evento interno, evento público e comando.
- **Dados:** uma subseção por armazenamento, com colunas principais, índices e restrições. Isolamento por tenant quando houver. Dinheiro em centavos inteiros, nunca ponto flutuante. Retenção e exclusão de cada dado.
- **Fluxos:** um por fluxo principal ou protótipo, com `sequenceDiagram` quando houver falha, fila ou modo offline.
- **API:** convenções primeiro (versão, autenticação, formato de erro, onde a permissão é conferida), depois uma linha por rota com o requisito que ela atende.
- **Decisões e alternativas:** pelo menos duas alternativas reais por decisão, com prós, contras e recomendação, e a etapa em que vira ADR. Respeite as restrições já registradas (custo, infraestrutura). Diga o que faria mudar a recomendação.
- **Versão completa e simplificada:** para cada peça que o projeto adota por escolha e não por necessidade, mostre a versão mais simples atrás da mesma porta. Se não houver nenhuma, diga isso.
- **Segurança e privacidade:** ameaça e controle em tabela; aponte para o modelo de ameaças completo, se houver.
- **Observabilidade:** SLIs ligados aos requisitos não funcionais; alertas com condição e janela; eventos de produto que medem as métricas do PRD.
- **Capacidade:** volume real de hoje e um cenário de escala alvo, com as contas visíveis e marcadas como estimativa. Conclua com o que a escala pressiona primeiro.
- **Testes:** pirâmide com muitos testes de domínio, integração com containers reais, contrato entre front e API, poucos E2E e testes de falha. Casos de borda dos protótipos entram nos testes de domínio. Mais três pontos:
  - **Autorização por rota (sempre):** a matriz cobre toda rota da seção 7 com cada papel, o pedido sem sessão e, quando o dado tem dono, o pedido de outro dono. Módulo sem rota diz isso.
  - **Mutação (só em módulo do núcleo):** confira a classificação no mapa estratégico. No núcleo, liste as pastas de domínio que entram; fora dele, escreva "não se aplica" e a classificação.
  - **Opcionais, decididos pelo mantenedor:** pergunte sobre cada um, com a sua recomendação e o motivo, e registre sim ou não. Sem resposta, deixe a linha como "a decidir" e repita a pergunta na seção 15; não escolha por ele.
    - *Propriedades* (entradas geradas): recomende sim quando houver regra com muitas combinações, como dinheiro, datas, arredondamento, rateio, conciliação ou importação. Cadastro simples não precisa.
    - *Acessibilidade* (varredura automática nos E2E): recomende sim quando o módulo tiver tela própria usada por pessoas. Ela acha só parte dos problemas, como campo sem rótulo e contraste baixo, e não substitui a conferência manual com teclado e leitor de tela.
- **Plano de entrega:** stories na ordem, uma por PR, atrás de feature flag, com os IDs dos requisitos.
- **Perguntas em aberto:** numeradas; quando decididas, riscadas, com a data e onde ficou registrado. Conflitos entre fontes entram aqui.

## 4. Template

Copie para o lugar onde o projeto guarda design docs (por exemplo `docs/design/<modulo>-design-doc.md`), troque os textos entre `<>` e apague as notas em itálico.

````markdown
# Design doc: <Módulo>

<DD/MM/AAAA> · Proposta, versão 0.1

<Uma ou duas frases: como construir o que o [PRD do módulo](<link>) pede. Liste do que este doc parte (ADRs, modelo de domínio, protótipos) e diga que cada decisão aberta vira ADR.>

**Status:** <proposta em revisão | aprovado | substituído> (<issue ou tarefa>).
**Para quem e que pergunta responde:** <leitor e pergunta>.

## 1. Resumo

- **MVP:** <o essencial do desenho>
- **Fase 2 (<nome>):** <o que muda>

## 2. Objetivos e não objetivos

**Objetivos**

- <objetivo, com os IDs de requisito que ele atende>

**Não objetivos**

- <o que fica de fora de propósito, e onde fica>

## 3. Visão geral

### Contexto (C4 nível 1)

```mermaid
flowchart LR
  U[<Usuário>] -- <faz o quê> --> APP[<Aplicação>]
  APP -- <protocolo> --> API[<Backend>]
```

### Contêineres envolvidos (C4 nível 2)

```mermaid
flowchart TB
  U["<b><Usuário></b><br/>[Pessoa]"]
  subgraph SIS["<Sistema> · sistema de software"]
    APP["<b><Aplicação></b><br/>[Contêiner: <tecnologia>]<br/><o que faz>"]
    DB[("<b><Banco></b><br/>[Contêiner: <tecnologia>]")]
  end
  U -- "<faz o quê> [HTTPS]" --> APP
  APP -- "lê e grava [SQL]" --> DB
```

| Contêiner | Papel neste módulo | Fase |
| --- | --- | --- |
| <contêiner> | <papel> | <MVP, Fase 2…> |

### Componentes do módulo (C4 nível 3, hexagonal)

```mermaid
flowchart LR
  subgraph ENT["Adaptadores de entrada"]
    CTRL["<b><Controller></b><br/>[Componente: <tecnologia>]"]
  end
  subgraph APL["Aplicação"]
    UC["<b>Casos de uso</b> · portas de entrada<br/><CasoDeUso>"]
    PORTA["<b><Repositorio></b> · porta"]
  end
  subgraph DOM["Domínio"]
    AG["<b><Agregado></b>"]
  end
  subgraph SAI["Adaptadores de saída"]
    ADP["<b><Repositório SQL></b><br/>[Componente]"]
  end
  CTRL -- chama --> UC
  UC -- usa --> AG
  UC -- usa --> PORTA
  PORTA -- "implementada por" --> ADP
```

Onde cada peça mora no código:

```
<modulo>/
  dominio/          <agregados, objetos de valor, eventos>
  aplicacao/        <casos de uso> e portas
  adaptadores/
    entrada/        <controllers, consumidores, jobs>
    saida/          <repositórios, clientes, publicadores>
```

<Que regra automática protege a fronteira.>

## 4. Modelo de domínio

### MVP

| Bloco | Tipo | Guarda | Regras |
| --- | --- | --- | --- |
| <nome> | <Agregado (raiz), Entidade, Objeto de valor> | <atributos> | <invariantes> |

<Regras que cruzam agregados: onde moram e como tratam a concorrência.>

```mermaid
stateDiagram-v2
  [*] --> <Estado>
```

### Fase 2

<blocos novos>

### Eventos

| Mensagem | Tipo | Alcance | Fase |
| --- | --- | --- | --- |
| `<Nome>` | <Evento ou Comando> | <interno, tópico, fila; contrato de quem> | <fase> |

## 5. Dados

| Tabela | Colunas principais | Índices e restrições |
| --- | --- | --- |
| `<tabela>` | <colunas> | <índices> |

<Retenção e exclusão de cada dado.>

## 6. Fluxos

### 6.1 <Fluxo>

```mermaid
sequenceDiagram
  participant C as <Cliente>
  participant A as <API>
```

## 7. API

<Convenções: versão, autenticação, formato de erro, onde a permissão é conferida.>

| Método e rota | Faz | Requisito |
| --- | --- | --- |
| `<MÉTODO /v1/...>` | <faz> | <ID> |

## 8. Decisões e alternativas

Cada decisão marcada com ADR é registrada antes da etapa em que entra. A recomendação é um ponto de partida, não a decisão.

### D1. <Tema> (ADR, antes da <etapa>)

| Opção | Prós | Contras |
| --- | --- | --- |
| **<opção recomendada>** | <prós> | <contras> |
| <alternativa> | <prós> | <contras> |

**Recomendação:** <qual e por quê; o que faria mudar de ideia>.

### Já decidido, sem alternativa aberta

- <decisão> (<fonte>).

## 9. Versão completa e versão simplificada

| Peça | Completa | Simplificada | Muda só o adaptador? |
| --- | --- | --- | --- |
| <peça> | <completa> | <simplificada> | <Sim (porta `<Porta>`) ou Não> |

## 10. Segurança e privacidade

| Ameaça | Controle |
| --- | --- |
| <ameaça> | <controle> |

## 11. Observabilidade

- **Traces:** <o que atravessa o quê; atributos sem dado sensível>
- **SLIs:** <ligados aos requisitos não funcionais>
- **Alertas:** <condição e janela>
- **Eventos de produto:** <os que medem as métricas do PRD>

## 12. Capacidade

**Hoje:** <volume real>.

**Escala alvo (<N usuários>):**

| Grandeza | Conta | Resultado |
| --- | --- | --- |
| <grandeza> | <conta> | <resultado (estimativa)> |

Conclusão: <o que a escala pressiona primeiro>.

## 13. Testes

- **Domínio:** <invariantes e casos de borda>
- **Integração com containers reais:** <bancos, filas>
- **Contrato:** <OpenAPI, esquema de eventos>
- **E2E (poucos):** <fluxos>
- **Falha:** <o que derrubar e o que conferir>
- **Autorização por rota:** <papéis e casos da matriz: cada papel, sem sessão, outro dono; ou "o módulo não tem rota">
- **Mutação:** <pastas de domínio, se o módulo é do núcleo; ou "não se aplica: subdomínio de suporte/genérico">

| Teste opcional | Neste módulo | Motivo |
| --- | --- | --- |
| Propriedades | <sim, não ou a decidir> | <regras cobertas, ou por que não vale> |
| Acessibilidade nos E2E | <sim, não ou a decidir> | <telas cobertas, ou por que não vale> |

## 14. Plano de entrega

Stories na ordem, uma por PR, atrás da feature flag `<flag>`:

1. <story> (<IDs>).

## 15. Perguntas em aberto

1. <pergunta>
````

## 5. Antes de entregar

- [ ] Todo link relativo abre e todo ID citado (requisito, ADR, issue) existe.
- [ ] Nenhuma tecnologia aparece como requisito; cada uma está numa decisão da seção 8 ou em "já decidido", com a fonte.
- [ ] Estimativas, propostas e inferências estão marcadas; nada foi dado como testado sem ter sido.
- [ ] Coerente com o PRD, o modelo de domínio, os ADRs e os protótipos; o que não bate está na seção 15.
- [ ] O doc cita o PRD, não o copia.
- [ ] A seção 13 cobre a autorização de toda rota da seção 7, diz se há mutação e traz sim ou não em cada teste opcional, decidido pelo mantenedor (ou "a decidir", com a pergunta na seção 15).
- [ ] O índice de documentos do projeto aponta para o novo design doc.

Depois da revisão, as decisões tomadas atualizam o doc, e as que pedem ADR ganham uma tarefa própria.