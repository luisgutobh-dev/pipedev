# pipedev: processo de construção

Versão 2.7.0 · mudanças em [CHANGELOG.md](../CHANGELOG.md)

Como um produto de software é construído, do problema ao código e à operação. Vale para pessoas e para agentes.

Cada projeto que segue o processo tem um `docs/processos.md` próprio com três coisas: a versão do processo que segue, as adaptações do projeto e a seção "Onde estamos". Ao trabalhar num passo, o agente lê as adaptações do projeto e a seção desse passo aqui, não os dois arquivos inteiros (a skill `pipedev:processo` faz isso). **Quando os dois divergem, vale a adaptação do projeto.**

**Princípio:** quanto mais cedo no processo, mais a decisão é humana (o quê, por quê, limites). Quanto mais tarde, mais o agente executa, dentro dos trilhos definidos antes.

**Regras gerais**

- Fatias pequenas: uma story por vez, um PR por story.
- Harness antes de escala: nada de agentes em paralelo sem testes, sensores e revisor no CI.
- Toda decisão que alguém pode questionar vira ADR em `docs/adr/`.
- Nenhum dado pessoal real no repositório: exemplos sempre fictícios e logs mascarados. O hook do plugin barra os padrões genéricos (CPF, número de cartão) e os da lista local do projeto (ver [README](../README.md#hook-de-dados-sensíveis)).
- O processo muda por PR neste repositório, e não no projeto (ver [Como o processo muda](#como-o-processo-muda)).

---

## Visão geral

O processo tem três fases. A fase A acontece uma vez para o produto inteiro. A fase B se repete para cada módulo do produto. A fase C se repete para cada módulo lançado, e o que ela mostrar volta para o começo.

**A. Produto (uma vez):** 1 Problema e evidência › 2 PRD geral › 3 DDD estratégico › 4 Design system e protótipos

**B. Cada módulo:** 5 PRD do módulo › 6 Domínio do módulo › 7 Design doc › 8 ADRs › 9 Shaping › 10 Cards › 11 Ciclo de cada card

**C. Cada lançamento:** 12 Lançamento › 13 Operação › 14 Medição › volta ao 1 ou ao 5

```mermaid
flowchart TD
    CASE([Contexto do projeto]) --> P1

    subgraph A["A. Produto (uma vez)"]
        P1[1. Problema e evidência] --> P2[2. PRD geral]
        P2 --> P3[3. DDD estratégico]
        P3 --> P4[4. Design system e protótipos]
    end

    subgraph B["B. Cada módulo"]
        P5[5. PRD do módulo] --> P6[6. Domínio do módulo]
        P6 --> P7[7. Design doc]
        P7 --> P8[8. ADRs]
        P8 --> P9[9. Shaping: apetite e pitch]
        P9 --> P10[10. Cards<br/>no primeiro módulo, começa pela fundação]
        P10 --> P11[11. Ciclo de cada card]
        P11 -->|próximo card| P10
    end

    subgraph C["C. Cada lançamento"]
        P12[12. Lançamento] --> P13[13. Operação]
        P13 --> P14[14. Medição]
    end

    P4 --> P5
    P11 --> P12
    P14 -->|módulo sem uso| P1
    P14 -->|próximo módulo| P5
```

### Resumo: entrada, saída, skill e portão

O portão é o que precisa ser verdade para avançar ao passo seguinte. Toda saída em `docs/` entra por pull request revisado pelo mantenedor. Os caminhos são o padrão do processo; o projeto pode mudá-los nas adaptações.

| Passo | Entrada | Saída (artefato) | Skill que apoia | Portão para avançar |
| --- | --- | --- | --- | --- |
| 1. Problema e evidência | Contexto do projeto, hipóteses por módulo | Roteiro, registros e síntese em `docs/discovery/` | `entrevistas-de-descoberta` | Cada hipótese do módulo tem pelo menos uma conversa com fato recente que a confirma ou derruba |
| 2. PRD geral | Síntese da descoberta, contexto | `docs/prd.md` | `prd` (geral) | Problema, métricas, papéis, RNF e roadmap revisados; perguntas abertas listadas |
| 3. DDD estratégico | PRD geral | `docs/ddd/mapa-estrategico.md` | `ddd` (mapa estratégico) | Subdomínios classificados, bounded contexts e relações aprovados |
| 4. Design system e protótipos | PRD geral, mapa de DDD | Design system e protótipos versionados em `docs/design/` | (ferramenta de design do projeto) | Cada fluxo principal aprovado pelo mantenedor; o que mudou voltou ao PRD |
| 5. PRD do módulo | PRD geral, protótipos, conversas | `docs/prd/<modulo>.md` | `prd` (módulo) | Escopo do MVP, não objetivos, critério de parada e perguntas de produto respondidas |
| 6. Domínio do módulo | PRD do módulo | Event storming, BC Canvas, glossário e mapa de contextos em `docs/dominio/` | `ddd` (event storming, canvas, glossário, mapa de contextos) | Agregados, eventos e invariantes nomeados na linguagem do glossário |
| 7. Design doc | PRD do módulo, domínio | `docs/design/<modulo>-design-doc.md`; contêineres novos em `docs/arquitetura.md`; peças do módulo em `docs/infraestrutura.md` | `design-doc` | C4 (níveis 2 e 3 do módulo em diagrama), fluxos e cada RNF com uma decisão ou um ADR pendente; perguntas técnicas respondidas; testes opcionais decididos; desenho de infraestrutura atualizado |
| 8. ADRs | Decisões pendentes do design doc | `docs/adr/NNNN-*.md` | `adr` | Os ADRs que bloqueiam o primeiro ciclo estão aceitos |
| 9. Shaping | PRD do módulo, design doc, ADRs, `docs/infraestrutura.md` | Pitch do ciclo (apetite, story map, escopos, spikes, infraestrutura nova do módulo; no primeiro módulo, também o escopo de fundação) em `docs/ciclos/` | `shaping` | Apetite definido pelo mantenedor e pitch aprovado, com a infraestrutura nova listada e, no primeiro módulo, o escopo de fundação |
| 10. Cards | Pitch, escopos | Issues, uma por fatia vertical | `cards-para-agentes` | Card com IDs de requisito, Dado/Quando/Então e o que não fazer; coluna "Pronto para o agente" |
| 11. Ciclo de cada card | Card pronto | PR com testes, merge, deploy atrás de flag | `conduzir-card` e `revisao-seguranca-pr`, mais as skills do projeto em `.claude/skills/` | Sensores verdes, revisão de segurança sem achado alto aberto, revisão humana e Definition of Done |
| 12. Lançamento | Módulo completo | Checklist e release notes | | Checklist cumprido |
| 13. Operação | Módulo no ar | SLOs, runbook, postmortems | `adr` (quando um incidente gera decisão) | Contínuo |
| 14. Medição | Um mês de uso | Relatório de impacto do módulo | | Decide: próximo módulo (5) ou volta ao problema (1) |

As skills da tabela vêm deste plugin e são chamadas com o prefixo `pipedev:` (por exemplo, `/pipedev:prd`).

### O que corre junto com todos os passos

- **Revisão por PR:** todo artefato de `docs/` (inclusive as fontes dos protótipos) muda só por pull request, com issue antes. O PR é o momento de revisão do mantenedor. O corpo do PR liga a issue com a palavra-chave em inglês (`Closes #N`), para o GitHub fechá-la no merge; "Fecha #N" não fecha.
- **Aprendizados:** lições não entram nos documentos de modelo. Cada projeto diz onde elas ficam.
- **Modo estudo (opcional):** quando um módulo está em modo estudo, o mantenedor escreve o artefato e o agente pergunta e corrige, sem dar a resposta pronta. A sessão acontece antes ou durante o passo, nunca no lugar dele. O projeto diz, por módulo, se o modo é estudo ou produção.
- **Consolidação:** quando um passo posterior muda uma decisão anterior, o documento anterior é atualizado no mesmo PR (por exemplo, um protótipo que muda um requisito atualiza o PRD).

---

## Antes do passo 1: o contexto do projeto

- **O quê:** por que o projeto existe, que módulos ele tem e, se for um projeto de estudo, o que cada módulo vai exercitar.
- **Saída:** `docs/case.md` (ou o arquivo que o projeto indicar). Muda pouco; os passos seguintes o consultam.

## Fase A. Produto (uma vez)

### 1. Problema e evidência

- **O quê:** quem sofre, em que situação, como saberemos que resolvemos. Uma hipótese de problema por módulo.
- **Como:** conversas curtas com quem vai usar, no formato do *The Mom Test* (fatos recentes, nunca a ideia do produto); dados que já existem.
- **IA:** prepara o roteiro e sintetiza as conversas, mantendo as citações como evidência. Não inventa a dor.
- **Skill:** `entrevistas-de-descoberta`.
- **Saída:** `docs/discovery/` (roteiro, registro, síntese), que alimenta o problema e as métricas do PRD.
- **Portão:** cada hipótese tem evidência que a confirma ou derruba. Hipótese derrubada tira o módulo do roadmap ou muda o problema.

### 2. PRD geral

- **O quê:** problema, métricas, papéis, requisitos funcionais por módulo (`RF-*`), não funcionais de produto sem tecnologia (`RNF-*`), outras famílias de requisito que o projeto precisar (por exemplo, técnicos de estudo), fora de escopo, riscos, roadmap e perguntas em aberto.
- **IA:** sparring. Pedir riscos, contra-argumentos e casos de borda; não pedir o texto pronto.
- **Skill:** `prd` (PRD geral).
- **Saída:** `docs/prd.md`.
- **Para features de IA:** o critério de qualidade e o limite de autonomia entram aqui.

### 3. DDD estratégico

- **O quê:** subdomínios (núcleo, suporte, genérico), bounded contexts, relações entre eles e o modelo tático de cada contexto em alto nível.
- **Skill:** `ddd` (mapa estratégico).
- **Saída:** `docs/ddd/mapa-estrategico.md`.

### 4. Design system e protótipos

- **O quê:** design system (tokens, componentes, escrita) e um protótipo clicável de cada fluxo principal, mostrado para quem vai usar antes de qualquer arquitetura.
- **IA:** gera os protótipos a partir dos prompts de cada fluxo, na ferramenta de design que o projeto usa.
- **Saída:** `docs/design/README.md` e as fontes dos protótipos em `docs/design/prototipos/`. O protótipo não vira código: é referência de fluxo e de tela, e o código nasce do zero no passo 11.
- **Portão:** cada fluxo aprovado pelo mantenedor; suposições registradas; o que mudou entra no PRD.

## Fase B. Cada módulo

Os passos 5 a 9 são conduzidos pela skill `conduzir-modulo` com os subagentes do plugin (ver [Fase B com agentes](#fase-b-com-agentes)).

### 5. PRD do módulo

- **O quê:** um PRD curto que detalha só o módulo: resumo, evidência classificada, objetivos e não objetivos, cenários, requisitos, dados e privacidade, dependências, critério de parada e perguntas em aberto. O PRD geral continua valendo para o que é comum.
- **Skill:** `prd` (PRD de módulo).
- **Saída:** `docs/prd/<modulo>.md`. Fluxo novo que surgir aqui ganha protótipo (volta ao passo 4 só para ele).

### 6. Domínio do módulo

- **O quê:** event storming do módulo, Bounded Context Canvas de cada contexto envolvido, glossário (linguagem ubíqua) e mapa de contextos atualizado.
- **Skill:** `ddd` (event storming, canvas, glossário, mapa de contextos).
- **Saída:** `docs/dominio/`.

### 7. Design doc

- **O quê:**
  - C4 do módulo: o recorte do nível 2 em diagrama e o nível 3 com portas, adaptadores e as relações entre eles. Os níveis 1 e 2 do sistema inteiro ficam em `docs/arquitetura.md`, atualizado quando o módulo traz contêiner ou sistema externo novo;
  - estilo arquitetural, conforme os ADRs do projeto;
  - fluxos principais, modelo de dados e integrações;
  - cada requisito não funcional vira uma decisão (fila, cache, SQL ou NoSQL, tempo real), com estimativa de capacidade;
  - modelo de ameaças (papéis, fronteiras de confiança, dados sensíveis e riscos aceitos), que é a referência da revisão de segurança de cada PR no passo 11;
  - testes do módulo: o que cada nível da pirâmide cobre, se o módulo é do núcleo (e então tem teste de mutação) e os dois opcionais, propriedades e acessibilidade. A skill recomenda sim ou não para cada opcional, o mantenedor decide, e a resposta fica na seção de testes com o motivo. Os cards seguem o que estiver lá;
  - decisões com alternativas e perguntas técnicas em aberto.
- **IA:** propõe alternativas e aponta riscos; a escolha é humana.
- **Skill:** `design-doc`.
- **Saída:** `docs/design/<modulo>-design-doc.md`; contêineres novos em `docs/arquitetura.md`; as peças do módulo acrescentadas ao desenho de implantação de `docs/infraestrutura.md`.

### 8. ADRs

- **O quê:** cada decisão do design doc que alguém pode questionar vira um ADR, com contexto, alternativas e consequências. ADR aceito não muda; uma decisão nova o substitui.
- **Skill:** `adr`.
- **Saída:** `docs/adr/NNNN-*.md`.
- **Portão:** os ADRs que o primeiro ciclo precisa (por exemplo login, front, acesso a dados, fronteira entre módulos) estão aceitos. Os outros podem esperar o ciclo em que fazem diferença.

### 9. Shaping: apetite e pitch

- **O quê:** o mantenedor define o apetite (quantas semanas aceita investir no módulo). Com ele, o pitch do ciclo: problema, solução em alto nível, story map, corte de escopo, escopos verticais, spikes para os riscos técnicos, buracos de coelho e circuit breaker. O progresso do ciclo é acompanhado num hill chart.
- **Skill:** `shaping`.
- **Saída:** pitch em `docs/ciclos/<modulo>-ciclo-N.md`.
- **Infraestrutura do módulo:** o pitch lista as peças da seção do módulo em `docs/infraestrutura.md` que ainda não existem (por exemplo, uma fila nova, um bucket, um banco de documentos). Cada uma vira um escopo de infraestrutura, provisionado por código antes da primeira fatia que depende dela, e o tempo dela conta no apetite.
- **Fundação (só no primeiro módulo):** o pitch do primeiro ciclo do primeiro módulo tem um escopo obrigatório de fundação, descrito abaixo, e ele conta no apetite. O walking skeleton é a primeira fatia do próprio módulo, não uma tela descartável. Nos módulos seguintes, a fundação já existe e não aparece.
- **Portão:** apetite decidido e pitch aprovado, com a infraestrutura nova do módulo listada e, no primeiro módulo, o escopo de fundação. O apetite manda no escopo, não o contrário.

#### Escopo de fundação (primeiro ciclo do primeiro módulo)

Antes da primeira feature, o repositório precisa ter:

- `CLAUDE.md` e `AGENTS.md` (com a seção "Comandos" preenchida) e `docs/definition-of-done.md`;
- `scripts/verificar.sh`, a verificação num comando só: rápida por padrão e completa com `--tudo`, a mesma que o CI roda;
- o hook `Stop` de `templates/projeto/settings.trecho-fundacao.json` no `.claude/settings.json`: o agente não encerra com a verificação rápida falhando;
- o plugin deste processo habilitado em `.claude/settings.json` e as skills próprias do projeto em `.claude/skills/`;
- CI: testes, lint, fitness functions, revisor automático (com a skill `revisao-seguranca-pr` do plugin) e teto de custo por execução de agente;
- segurança automática, que bloqueia: segredo no código (o histórico inteiro uma vez, na fundação, e depois cada push ou PR) e dependência com vulnerabilidade conhecida que o PR traz. Vale o recurso da hospedagem do repositório ou um job do CI. Uma varredura agendada cobre as vulnerabilidades publicadas depois do merge. Exceção só por escrito, com motivo e prazo;
- autorização por rota: rota sem permissão declarada é negada, e um teste enumera as rotas e quebra o build se faltar uma na matriz de autorização (ver o passo 11);
- observabilidade básica: tracing, política de logs com mascaramento, telemetria de tokens dos agentes;
- feature flags e ambientes (local espelhando a nuvem, produção);
- infraestrutura base provisionada por código: contas, segredos e deploy sem credencial fixa;
- controles de custo de `docs/infraestrutura.md` ligados antes do primeiro deploy (orçamento com alerta, detecção de anomalia, alertas de cota gratuita).

Depois, um **walking skeleton**: uma fatia fina de ponta a ponta já no ar (por exemplo login → tela inicial vazia, com papéis), com deploy automático a cada merge. Toda feature nasce em cima dele. A fundação é quebrada em cards no passo 10, os primeiros do ciclo, e acompanhada no hill chart como os outros escopos.

O escopo de fundação termina quando: o deploy é automático a cada merge, os sensores estão verdes, os alertas de custo estão ligados e a fatia mínima de ponta a ponta funciona.

As ferramentas de cada item são decididas por ADR no projeto.

### 10. Cards

- **O quê:** cada escopo do pitch vira cards de fatia vertical, que servem de prompt para o agente: IDs de requisito, critérios Dado/Quando/Então, limite de camadas, o que não fazer, INVEST. Issues com label de contexto e de tipo e milestone da etapa.
- **Skill:** `cards-para-agentes`.
- **Saída:** quadro do projeto com as colunas Backlog → Pronto para o agente → Em andamento → Em revisão → Feito.
- **Etiquetas de estado:** toda issue de card leva a etiqueta `card` e, conforme anda, uma de `pronto`, `em-andamento` ou `em-revisao`. O GitHub guarda a hora de cada troca, e é dela que saem o lead time e a vazão do passo 14. Feito é a issue fechada pelo merge; card abandonado é fechado como "not planned" e não conta.

### 11. Ciclo de cada card

Conduzido pela skill `conduzir-card`: uma sessão, uma branch e um worktree por card, até o PR aberto.

1. **Spec do card:** critérios de aceite (casos normais e de borda) e design, quando o card não bastar.
2. **Testes antes do código**, com DDD tático: agregados, invariantes, eventos de domínio. Pirâmide: muitos testes de domínio, integração com containers reais, contrato entre front e API, poucos E2E. Além da pirâmide:
   - **Autorização por rota (sempre):** cada rota nova ou alterada tem uma linha na matriz: cada papel, o pedido sem sessão e, quando o dado tem dono, o pedido de outro dono, cada um com a resposta esperada. Vale o que o servidor responde, não o que a tela esconde.
   - **Mutação (só no domínio dos módulos do núcleo):** uma ferramenta altera o código de propósito e confere se algum teste falha. Quem implementa roda uma vez no fim do card, só nos arquivos de domínio alterados, e cada mutante que sobrevive ganha um teste ou uma justificativa no PR. No CI, roda no domínio inteiro numa execução agendada (semanal, por exemplo), fora dos PRs, e o projeto diz quando ligá-la. Nunca entra na verificação rápida nem na completa. A nota mínima, se houver, é do mantenedor.
   - **Propriedades e acessibilidade (opcionais por módulo):** só quando a seção de testes do design doc diz sim.
3. **O agente implementa** na ordem de camadas definida pelo projeto (por ADR), pedindo esclarecimento quando o card conflitar com os documentos do projeto.
4. **Sensores:** testes, lint, fitness functions, segurança automática (segredos e dependências), revisor automático e teto de custo. Vermelho em qualquer um é trabalho não terminado. O subagente `revisor-de-card`, que não viu o código ser escrito, compara o diff com o card. O PR traz a evidência: o comando rodado e a saída.
   - **Teto de custo:** execução sem acompanhamento sempre com `--max-turns` e `--max-budget-usd`, e só com a branch principal protegida. O padrão é 60 turnos e US$ 3 por card, com `sonnet` e esforço médio; o gasto dos subagentes revisores, que usam `opus`, entra nesse valor. O projeto pode mudar os números nas adaptações.
   - **Plano com limite de uso (Pro, Max):** o `claude -p` gasta os mesmos limites da conta, e o valor em dólar é só uma estimativa a preço de API que serve de freio. Por isso: um card por vez e no máximo um por janela de 5 horas; começar só com menos de 50% da janela e menos de 70% da semana usados no `/usage`; créditos de uso desligados.
   - **Calibrar:** os 3 primeiros cards de um projeto rodam com o mantenedor acompanhando, e o consumo de cada um é anotado para ajustar os números.
5. **Revisão de segurança** com a skill `revisao-seguranca-pr` em todo PR que cruza uma fronteira de confiança (rota nova, papel, dado pessoal, integração externa, chamada a LLM). Ela lê o modelo de ameaças do design doc; se o PR muda esse modelo, a atualização entra no mesmo PR.
6. **Revisão humana** com a rubrica de review, e merge. Antes do merge, o mantenedor preenche a linha "Minutos do mantenedor" do PR com o tempo que gastou revisando, testando e corrigindo.
7. **Deploy** atrás de feature flag.
8. **Consolidação:** as decisões do card atualizam ADRs, glossário, design doc e `CLAUDE.md`.

## Fase C. Cada lançamento

### 12. Lançamento

- Checklist de lançamento; release notes para quem usa.
- Liberação gradual por feature flag, pessoa a pessoa ou grupo a grupo, com o que observar em cada etapa e o critério do kill switch.

### 13. Operação

- SLOs com alerta e error budget (ver os RNF do PRD).
- Runbook para as falhas previstas (por exemplo, fila parada, DLQ cheia, integração fora do ar).
- Postmortem sem culpados para todo incidente real, mesmo pequeno.
- Agente de operação: investiga e propõe; ação irreversível só com aprovação humana.

### 14. Medição e aprendizado

- **Produto:** uso semanal, funil e retenção por módulo; métricas de sucesso do PRD do módulo.
- **Engenharia:** DORA do repositório; custo em tokens por PR e por módulo.
- **Fluxo dos cards:** `scripts/metricas_dos_cards.py dono/repo` calcula, pelas etiquetas de estado, sempre com a mediana:

  | Métrica | De | Até |
  | --- | --- | --- |
  | Lead time | `pronto` | Issue fechada pelo merge |
  | Tempo de execução | `em-andamento` | Issue fechada pelo merge |
  | Tempo de revisão | `em-revisao` | Issue fechada pelo merge |
  | Vazão (throughput) | Cards concluídos por semana | |
  | Minutos do mantenedor | Soma da linha dos PRs do card | |

  Não espera o fim do módulo: depois dos 3 primeiros cards, o ritmo medido substitui a hipótese do pitch e a conta do apetite é refeita. As métricas servem para calibrar o plano, não para cobrar pressa.
- **Saída:** relatório de impacto de 1 página por módulo, um mês depois do lançamento.
- **Portão:** o critério de parada do PRD do módulo decide. Módulo sem uso volta para o passo 1; módulo que cumpriu as métricas libera o próximo módulo no passo 5.

---

## Fase B com agentes

Os passos 5 a 9 de cada módulo são repetitivos o bastante para agentes. A regra do princípio continua valendo: **os agentes redigem e verificam; o mantenedor decide**, em cada portão.

| Peça | Tipo | O que faz |
| --- | --- | --- |
| `conduzir-modulo` | Skill, na sessão principal | Orquestra: chama os subagentes na ordem, para em cada portão e abre um PR por passo. É skill porque precisa conversar com o mantenedor entre os passos |
| `contexto-do-modulo` | Subagente, só leitura | Separa a fatia do módulo nos documentos do produto e entrega o brief: requisitos, contextos, termos, protótipos, evidência e dependências |
| `redator-de-passo` | Subagente | Segue a skill do passo e usa os artefatos do primeiro módulo como gabarito. Entrega rascunho, decisões do mantenedor e perguntas |
| `revisor-de-portao` | Subagente, só leitura, contexto limpo | Confere o critério do portão e a coerência entre documentos, sem ter escrito o artefato |
| `consolidador` | Subagente, roda sozinho | Leva as mudanças para os documentos compartilhados e atualiza "Onde estamos" |

**Fluxo de um passo:** brief → (sessão socrática, se o módulo estiver em modo estudo) → redator → revisor → mantenedor revisa → consolidador → PR.

**Paralelismo:** módulos em sequência, porque escrevem nos mesmos documentos (glossário, mapa de contextos, numeração de ADR). Dentro de um passo, pode: um redator por ADR no passo 8 (com os números reservados antes) e um por Bounded Context Canvas no passo 6.

**Modo estudo:** o redator não escreve; o mantenedor escreve e o agente só faz o brief, as perguntas e a revisão.

**Pré-requisito:** o primeiro módulo passa pelos passos 5 a 9 sem o pipeline. Os artefatos dele viram o gabarito dos próximos.

## Modelo de cada papel

Quem revisa usa um modelo diferente de quem escreveu, em contexto limpo, para não repetir o mesmo raciocínio. Os apelidos (`sonnet`, `opus`) acompanham as versões novas sem editar nada.

| Papel | Peça | Modelo |
| --- | --- | --- |
| Implementar um card | `conduzir-card` | `sonnet`; o mantenedor sobe para `opus` num card difícil (domínio novo, concorrência) |
| Revisar o card | `revisor-de-card` | `opus`, esforço médio |
| Revisar a segurança | `revisao-seguranca-pr` (roda num subagente) | `opus`, esforço médio |
| Revisor automático do CI | Action do projeto | `opus`, esforço médio, com o teto de custo do escopo de fundação |
| Redigir um passo | `redator-de-passo` | `opus` (design e arquitetura) |
| Conferir um portão | `revisor-de-portao` | `opus`, esforço médio |
| Brief e consolidação | `contexto-do-modulo`, `consolidador` | `sonnet` |

O projeto pode trocar um modelo nas adaptações. A troca se confirma pela medição: o custo por PR e por execução de agente (passo 14) diz se o modelo maior vale o que gasta.

## Features de IA: o que muda

- **Passo 2 e 5:** critério de qualidade e limite de autonomia no PRD; o conjunto dourado de evals nasce antes do código.
- **Passo 7:** o modelo fica atrás de uma porta, separado da lógica de negócio; dados privados, conteúdo não confiável e capacidade de agir nunca juntos no mesmo agente.
- **Fundação e passo 13:** tracing com as convenções de GenAI do OpenTelemetry, guardrails, versionamento de prompt e modelo, orçamento mensal com alerta.

---

## Como o processo muda

1. A melhoria aparece na prática de um projeto (um passo que não funcionou, um portão que faltou, uma skill que errou).
2. Enquanto não houver versão nova, o projeto registra a mudança nas suas adaptações (`docs/processos.md`), para não travar o trabalho.
3. Um PR neste repositório leva a melhoria para o processo, com uma linha no [CHANGELOG](../CHANGELOG.md) e a versão nova no `plugin.json`:
   - **major:** um passo, um portão ou o lugar de um artefato muda de sentido, e os projetos precisam se adaptar;
   - **minor:** passo, skill, agente ou regra nova que não quebra o que existe;
   - **patch:** texto, exemplo, correção.
4. No projeto, `/pipedev:atualizar-processo` compara a versão registrada com a nova e abre o PR de adaptação. A adaptação local que virou regra do processo sai do `docs/processos.md` do projeto.
