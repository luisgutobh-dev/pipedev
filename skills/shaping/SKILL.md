---
name: "shaping"
description: "Transforma PRD e design doc num plano de ciclo Shape Up: apetite, pitch, story map, corte de escopo, escopos verticais, spikes e hill chart. Use ao planejar uma etapa ou fatiar escopo."
---

# Shaping: do requisito ao plano de ciclo

O shaping fica entre a especificação (PRD, design doc, ADRs) e os cards. Ele responde **quanto este problema vale** (apetite), **qual versão da solução cabe nesse apetite** (escopo cortado) e **em que fatias verticais o trabalho anda** (escopos). O resultado é um pitch com story map e lista de escopos, pronto para virar cards com a skill `cards-para-agentes`.

Com IA escrevendo o código, gerar ficou barato e a tentação é ir aumentando o escopo. O apetite é o freio: o tempo fica fixo e o escopo varia.

Escreva no idioma do projeto e siga a terminologia que ele já usa.

## De onde vem a estrutura

- **Shape Up** (Ryan Singer, Basecamp): apetite em vez de estimativa, shaping num nível intermediário (nem vago nem especificação de tela), pitch, ciclos fixos com circuit breaker, escopos e hill chart, rabbit holes e no-gos.
- **Story mapping** (Jeff Patton): a jornada na horizontal, as variações na vertical, e o primeiro corte abaixo da jornada é a menor versão que entrega valor.
- **Walking skeleton** (Alistair Cockburn) e **fatias verticais**: a primeira entrega atravessa todas as camadas de ponta a ponta, mesmo que fina.
- **Spike** (XP): investigação com prazo curto para tirar uma dúvida técnica antes de se comprometer.
- **#NoEstimates** (Woody Zuill, Vasco Duarte): em vez de pontos, quebrar até as peças ficarem pequenas e parecidas, e contar.

Se o projeto já tiver um formato de planejamento, ele vale mais que este. Use este só para o que faltar.

## 1. Antes de começar

1. Leia o PRD (geral e do módulo), o design doc, os ADRs e o roadmap. O shaping não inventa requisito: ele escolhe e corta entre os que já existem, citando os IDs (`RF-<X>-NN`, `RNF-<X>-NN`).
2. Confira o que precisa estar pronto antes: decisões que o design doc marca como "antes da etapa N" e ADRs pendentes. O que faltar vira pré-requisito explícito no pitch ou um spike.
   - **Primeiro ciclo do primeiro módulo:** a fundação (CI, testes, fitness functions, segurança automática no CI, autorização por rota, observabilidade, flags, ambientes, infraestrutura base por código e controles de custo; lista completa no processo, seção "Escopo de fundação") não é pré-requisito: é um escopo obrigatório do pitch, o primeiro, e conta no apetite. Nos módulos seguintes ela já existe.
3. **Pergunte o apetite a quem decide.** O apetite é uma decisão de valor, não uma estimativa técnica. Não o defina sozinho. Se ninguém respondeu, entregue o pitch com o apetite em aberto e duas opções de corte (por exemplo, "2 semanas: só X" e "6 semanas: X, Y e Z"), e pare antes dos cards.
4. Pergunte a capacidade real: quantas horas por semana a pessoa tem, e quanto disso vai para revisão. Com IA gerando código, **o gargalo é revisar e validar**, então o ciclo se mede pelo tempo de revisão e teste de quem mantém o projeto.

## 2. Conceitos e regras

- **Apetite:** quanto tempo o problema merece, fixado antes de desenhar a solução. Pequeno lote (1 a 2 semanas) ou grande lote (até 6 semanas, o padrão do Shape Up para times; para uma pessoa em tempo parcial, prefira ciclos de 1 a 3 semanas). Se a solução não cabe, corte escopo; não aumente o apetite em silêncio.
- **Shaping no nível certo:** descreva os elementos da solução e o fluxo (breadboard: lugares, affordances e conexões; ou um esboço grosso), não telas finais nem tarefas. Deve ser concreto o bastante para saber o que fazer e aberto o bastante para quem implementa decidir os detalhes.
- **Rabbit holes:** riscos que podem engolir o ciclo (integração desconhecida, regra ambígua, tecnologia nova). Cada um é resolvido no shaping, cortado do escopo ou vira spike antes do ciclo.
- **No-gos:** o que fica fora de propósito neste ciclo, mesmo que esteja no PRD. Cite os IDs.
- **Story map:** atividades da jornada na horizontal, na ordem em que a pessoa as faz; abaixo de cada uma, as variações e detalhes, do essencial para o opcional. A linha de corte do ciclo passa pela jornada inteira: é melhor uma jornada completa e fina que metade da jornada caprichada.
- **Walking skeleton primeiro:** o primeiro escopo atravessa todas as camadas (entrada, caso de uso, domínio, persistência, saída) com o caso mais simples. Em arquitetura hexagonal, ele passa por porta de entrada, caso de uso, domínio, porta de saída e um adaptador real de cada lado. Ele prova a arquitetura e a esteira (CI, deploy, testes) antes de qualquer variação.
- **Escopos:** fatias verticais do trabalho, cada uma com nome do domínio (não "backend" ou "tela"), que alguém consegue terminar e mostrar funcionando. Um escopo tem de 2 a 6 cards. Escopos se descobrem fazendo: o mapa inicial é uma hipótese.
- **Hill chart:** cada escopo está subindo o morro (ainda há incerteza sobre como fazer) ou descendo (falta só executar). Escopo parado no alto da subida é sinal de rabbit hole: corte, simplifique ou abra spike. Comece pelos escopos mais incertos.
- **Spike:** card com prazo curto (horas, no máximo 1 a 2 dias) e uma pergunta fechada. Entrega uma resposta e, se for o caso, um ADR ou uma nota, nunca código de produção. Use antes do ciclo quando a resposta muda o escopo; dentro do ciclo quando só muda o como.
- **Circuit breaker:** quando o ciclo acaba, o trabalho não terminado **não** é prorrogado automaticamente. Ele volta para o shaping: o que se aprendeu, o que cortar, se ainda vale o apetite.
- **Sem pontos:** não estime cards. Quebre até todos caberem no tamanho padrão (um PR revisável em 20 a 30 minutos) e conte. A previsão é "quantos cards cabem no ciclo", medida pelo ritmo real dos ciclos anteriores.
- **Cooldown:** entre ciclos, um intervalo curto para bugs, dívida, revisão do que foi aprendido e o próximo shaping.

## 3. Passo a passo

1. **Problema e apetite:** uma frase do problema (copiada ou resumida do PRD, com link) e o apetite decidido.
2. **Story map:** monte a jornada a partir dos fluxos do design doc e dos requisitos do PRD. Marque a linha de corte do apetite.
3. **Solução no nível de shaping:** elementos e fluxo, com referência às seções do design doc que já descrevem a solução.
4. **Rabbit holes e no-gos:** liste e trate cada rabbit hole.
5. **Escopos:** no primeiro módulo, o escopo de fundação vem antes de tudo; depois o walking skeleton (que no primeiro módulo é a primeira fatia do próprio módulo), e então os escopos por incerteza decrescente. Para cada um: nome, requisitos cobertos, o que mostra funcionando, e uma estimativa de quantos cards terá.
6. **Spikes:** as perguntas técnicas abertas, com prazo e o que muda com a resposta.
7. **Pré-requisitos:** ADRs e decisões pendentes, com dono e prazo.
8. **Conferir o apetite:** some os cards estimados e compare com o ritmo (cards revisados por semana). Se não cabe, volte ao passo 2 e corte. Registre o que foi cortado e para onde foi.
9. **Revisão:** entregue o pitch a quem decide. Só depois de aprovado, gere os cards com `cards-para-agentes`.
10. Siga o fluxo do projeto para documentos (issue, branch, PR). Se nada estiver definido, entregue o pitch por PR em `docs/planejamento/`.

## 4. Durante e depois do ciclo

- Atualize o hill chart (texto basta: escopo, posição "subindo/topo/descendo/pronto", nota) a cada poucos dias ou a cada escopo concluído.
- Um escopo novo descoberto no meio do caminho entra no mapa se couber no apetite; se não, vai para os no-gos com nota.
- No fim: aplique o circuit breaker, registre cards entregues (o ritmo do próximo ciclo), o que foi cortado, e as lições.

## 5. Template

````markdown
# <Módulo ou etapa>: pitch do ciclo <N>

<DD/MM/AAAA> · formato Shape Up · status: rascunho | aprovado | em andamento | encerrado

Fontes: [PRD do módulo](<link>) · [design doc](<link>) · ADRs <números>

## 1. Problema

<Uma ou duas frases, com link para o PRD.>

## 2. Apetite

<N semanas, de DD/MM a DD/MM.> Capacidade: <horas por semana, quanto é revisão>. Ritmo de referência: <cards revisados por semana, ou "primeiro ciclo, sem histórico">.

## 3. Story map

| <Atividade 1> | <Atividade 2> | <Atividade 3> |
| --- | --- | --- |
| <variação essencial> (RF-X-01) | <...> | <...> |
| **— corte do ciclo —** | | |
| <variação opcional> (RF-X-05) | <...> | <...> |

## 4. Solução

<Elementos e fluxo no nível de shaping. Aponte para as seções do design doc em vez de repetir.>

## 5. Rabbit holes

| Risco | Tratamento (resolvido no shaping, cortado ou spike) |
| --- | --- |

## 6. No-gos

- <o que fica fora> (<IDs>), <para onde vai>.

## 7. Escopos

| # | Escopo | Requisitos | Mostra funcionando | Cards (estim.) |
| --- | --- | --- | --- | --- |
| 1 | Walking skeleton: <caso mais simples de ponta a ponta> | <IDs> | <...> | <n> |

## 8. Spikes

| Pergunta | Prazo | O que muda com a resposta |
| --- | --- | --- |

## 9. Pré-requisitos

- [ ] <fundação, ADR, decisão> (dono, prazo)

## 10. Conta do apetite

<cards estimados> cards ÷ <ritmo> por semana = <semanas>. Cabe: sim | não, cortado: <o quê>.

## 11. Hill chart

| Escopo | Posição | Nota | Data |
| --- | --- | --- | --- |

## 12. Fechamento (circuit breaker)

<Preencher no fim: o que entrou, o que não entrou e por quê, cards entregues, decisão sobre o resto, lições.>
````

## 6. Antes de entregar

- [ ] O apetite foi decidido por quem decide, não por mim. Se não foi, o pitch diz isso e para antes dos cards.
- [ ] Todo escopo cita IDs que existem no PRD; nenhum requisito novo foi inventado.
- [ ] O primeiro escopo é um walking skeleton que atravessa todas as camadas.
- [ ] Nenhum escopo tem nome de camada ("backend", "banco", "tela").
- [ ] Cada rabbit hole está tratado; cada pergunta técnica aberta virou spike com prazo.
- [ ] A conta do apetite fecha; o que foi cortado está nos no-gos com destino.
- [ ] Os pré-requisitos (ADRs, fundação) estão listados com dono.

Skills relacionadas: `prd` (requisitos e apetite por fase), `design-doc` (solução, decisões e plano de entrega), `adr` (resultado de spikes), `cards-para-agentes` (próximo passo).