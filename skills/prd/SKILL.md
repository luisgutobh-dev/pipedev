---
name: "prd"
description: "Escreve ou revisa PRDs: o PRD geral do produto e os PRDs por módulo, validando o problema antes da solução, com um template embutido para cada. Use quando pedirem PRD, requisitos ou especificação de produto."
---

# PRD: documento de requisitos de produto

O PRD diz **que problema resolver, para quem, o quê e por quê**, e como saber se deu certo. Ele não diz **como** construir: isso é do design doc e dos ADRs. Um bom PRD deixa claro o problema antes de qualquer solução. Com IA escrevendo código rápido, o gargalo passou a ser decidir o que vale construir; um PRD que pula o problema só produz a coisa errada mais depressa.

Escreva no idioma do projeto e siga a terminologia que ele já usa.

## De onde vem a estrutura

Não é um template pronto de terceiros. Junta práticas consolidadas:

- **Problema antes da solução:** a avaliação de oportunidade e os quatro riscos de Marty Cagan (valor, usabilidade, viabilidade técnica, viabilidade de negócio) e o "working backwards" da Amazon.
- **Evidência de comportamento, não de opinião:** entrevistas no estilo *The Mom Test* (o que a pessoa fez da última vez, não o que ela faria).
- **Jobs to be done** para descrever o que a pessoa tenta conseguir, sem citar a solução.
- **Objetivos, não objetivos e perguntas em aberto** do estilo de design doc do Google; **apetite e "no-gos"** do Shape Up.
- **Métricas com linha de base e critério de parada**, para o PRD poder dizer "não deu certo".
- **Critérios de aceite testáveis** (Dado/Quando/Então), que servem para pessoas e para agentes de IA que vão implementar.

Se o projeto já tiver um template ou um PRD anterior, ele vale mais que este. Use este só para o que faltar.

## 1. Antes de escrever: validar o problema

Esta etapa é obrigatória. Não escreva requisitos funcionais antes de passar por ela.

1. Diga para quem é o PRD e que decisão ele apoia (por exemplo: "quem mantém o projeto decide se o módulo entra na próxima etapa e em que escopo").
2. Leia as fontes do projeto: visão ou case, PRD geral, entrevistas e notas de discovery, métricas existentes, protótipos, PRDs de módulos vizinhos.
3. Escreva o **enunciado do problema sem citar solução**: quem, em que situação, o que tenta conseguir, o que atrapalha, e o que isso custa hoje. Se a frase menciona uma tela, um app ou uma tecnologia, ela descreve solução; reescreva.
4. Junte a **evidência** e classifique cada item:
   - **Fato observado:** comportamento real, de preferência recente e com número ("no último mês, 2 vezes").
   - **Estimativa:** número aproximado dado por alguém ou calculado; diga por quem.
   - **Opinião ou intenção:** "acho que usaria", "seria legal". Não conta como evidência; registre, mas não apoie decisão nela.
5. Descreva a **alternativa atual**: como as pessoas resolvem hoje (planilha, outro app, memória, não resolvem). Ela é a concorrente real e a linha de base.
6. Liste as **premissas arriscadas** pelos quatro riscos (valor, usabilidade, viabilidade técnica, viabilidade de negócio ou de projeto) e como cada uma será testada.
7. Aplique o **portão do problema**. Siga para os requisitos só se as quatro respostas forem sim:
   - O problema existe hoje e tem pelo menos um fato observado?
   - Sabemos quem sofre e com que frequência?
   - Existe uma linha de base para medir a melhora (ou um plano para medi-la antes do lançamento)?
   - Dá para dizer o que faria desistir (critério de parada)?

   Se alguma resposta for não, **pare e diga isso a quem pediu**. Proponha o passo de discovery que falta (perguntas de entrevista, medição da linha de base, protótipo descartável) e entregue o PRD com status "problema não validado", só com as seções de problema, evidência, premissas e perguntas em aberto. Não preencha requisitos para disfarçar a lacuna.
8. Anote os conflitos entre fontes. Não escolha em silêncio: eles vão para as perguntas em aberto.
9. Siga o fluxo do projeto para documentos (issue, branch, PR). Se nada estiver definido, entregue o PRD por PR.

## 2. Dois tipos de PRD: geral e por módulo

Produto com mais de um módulo tem dois níveis de PRD. Primeiro descubra qual dos dois foi pedido; se não estiver claro, pergunte. Cada tipo tem o seu template na seção 5.

| | PRD geral (produto) | PRD de módulo (ou feature) |
| --- | --- | --- |
| Responde | Por que o produto existe, para quem, que módulos tem e em que ordem | Que problema este módulo resolve, o quê exatamente e como saber se deu certo |
| Problema | O problema amplo, com a evidência geral | Um problema específico, com evidência própria do módulo |
| Métricas | Objetivos do produto, com uma métrica principal por módulo | Métricas detalhadas do módulo, que alimentam a métrica do geral |
| Usuários | Todos os papéis e o que vale para o produto inteiro | Permissões só deste módulo, dentro dos papéis do geral |
| Requisitos funcionais | Lista curta por módulo: ID e uma linha | Detalhados, com critérios de aceite e fase |
| Requisitos não funcionais | Os comuns a todos os módulos (por exemplo `RNF-P-NN`) | Só os do módulo (`RNF-<X>-NN`), citando os comuns que refinam |
| Também tem | Índice de módulos, dados e privacidade, integrações, plataformas, roadmap | Escopo por fase com apetite, linguagem do módulo, critério de parada próprio |
| Onde fica (sugestão) | `docs/prd.md` | `docs/prd/<modulo>.md` |

**Como os dois se relacionam:**

- **O geral é o índice.** Ele tem uma tabela de módulos com o prefixo de ID de cada um, o link para o PRD do módulo, o status e a fase do roadmap. Ninguém cria prefixo de ID fora dessa tabela.
- **O módulo é a fonte do detalhe.** O texto completo e os critérios de aceite de um requisito ficam só no PRD do módulo; o geral guarda o ID e uma linha. Requisito novo criado no módulo entra também na lista do geral, na mesma entrega.
- **O módulo herda e não repete.** Papéis, privacidade e requisitos não funcionais comuns continuam valendo; o PRD do módulo começa dizendo isso e cita os IDs do geral que refina.
- **O módulo pode refinar o geral, nunca contradizê-lo em silêncio.** Se a mudança afeta o geral (um requisito, uma métrica, um papel), atualize os dois na mesma entrega e registre nos dois históricos de versão.
- **As métricas sobem.** Cada métrica principal de módulo no geral aponta para a tabela de métricas do PRD do módulo, com a mesma meta.
- **Quando criar o PRD do módulo:** quando o módulo for entrar na próxima etapa e tiver problema, métricas ou fases próprios. Até lá, ele existe só como seção curta no geral. Projeto de um módulo só tem apenas o PRD geral, com o detalhe do PRD de módulo dentro dele.
- **Ordem:** o geral nasce primeiro, mesmo curto. Cada PRD de módulo passa pelo seu próprio portão do problema (etapa 1); a evidência do geral não basta para o módulo.

## 3. Regras de conteúdo

- **IDs estáveis:** `RF-<MÓDULO>-NN` para requisito funcional, `RNF-<MÓDULO>-NN` para não funcional de produto, e um prefixo próprio para outras famílias (por exemplo `RNT-NN` para requisitos técnicos ou de aprendizado). Um ID nunca é reaproveitado. Requisito removido fica riscado, com a data e o motivo.
- **Requisito diz o quê, não o como.** "A pessoa anota uma compra sem internet" é requisito; "usar IndexedDB" não é.
- **Requisito não funcional não nomeia tecnologia.** Ele traz uma meta mensurável (tempo, disponibilidade, perda zero, privacidade). Tecnologia vira decisão com alternativas no design doc e, depois, ADR.
- **Critério de aceite testável** em cada requisito do escopo atual, de preferência em Dado/Quando/Então, cobrindo pelo menos um caso de borda. Evite "rápido", "fácil", "intuitivo" sem número ou condição.
- **Toda métrica tem meta, forma de medir e linha de base.** Sem linha de base, diga como e quando ela será medida. Inclua uma métrica de proteção (o que não pode piorar) quando fizer sentido.
- **Não objetivo é escolha consciente**, com o lugar onde aquilo fica, se fica.
- Separe o que está **decidido** (com data e link para issue, PR ou registro) do que é **proposta** ou **inferência**. Não invente número, citação ou comportamento de usuário.
- Sem dados reais de usuários nos exemplos; anonimize citações de entrevista se o documento for público.
- Seções que não se aplicam ficam com uma linha dizendo por quê, em vez de sumir.
- PRD é documento vivo: toda mudança entra no histórico de versões.

## 4. Como preencher cada seção

Vale para os dois tipos, nas seções que cada um tem. No PRD geral, problema, evidência e métricas ficam no nível do produto.

- **Cabeçalho:** data, versão, status (problema não validado, proposta em revisão, aprovado, substituído), a issue ou tarefa de origem e o histórico de versões.
- **Resumo:** três a cinco linhas: problema, para quem, aposta de solução em uma frase, e como saberemos que funcionou. Cabe numa tela.
- **Problema:** o enunciado sem solução, quem sofre, a alternativa atual e o custo de não fazer nada.
- **Evidência:** tabela com fonte, o que foi dito ou observado, e o tipo (fato, estimativa, opinião). Diga o que ainda falta perguntar.
- **Objetivos e não objetivos:** objetivos são resultados (mudança no comportamento ou no número), não entregas. Não objetivos dizem o que não será perseguido agora.
- **Métricas e critério de parada:** tabela com meta, como medir, linha de base. O critério de parada diz quando voltar para discovery em vez de seguir para a próxima fase.
- **Usuários e permissões:** papéis e o que cada um pode, inclusive o que não pode ver nem pela API.
- **Cenários (jobs):** "Quando <situação>, quero <motivação>, para <resultado>". Um por necessidade principal.
- **Escopo por fase e apetite:** que requisitos entram em cada fase, o que precisa ser verdade para começar a fase seguinte, e quanto tempo ou esforço o problema merece. Se o escopo não cabe no apetite, corte escopo, não aumente o apetite em silêncio.
- **Requisitos funcionais:** tabela com ID, requisito, prioridade ou fase, e critérios de aceite. Fases futuras podem ficar sem critério detalhado, marcadas como tal.
- **Requisitos não funcionais:** tabela com ID, requisito e meta mensurável, sem tecnologia. Referencie os do PRD geral em vez de repetir.
- **Dados e privacidade:** que dados o produto guarda, quem vê, retenção e exclusão.
- **Dependências e integrações:** sistemas externos, outros módulos, o que acontece quando cada um falha.
- **Fora de escopo:** o que alguém poderia esperar e não vem, com o motivo.
- **Riscos e premissas:** pelos quatro riscos, com como cada premissa será testada e o que muda se ela for falsa.
- **Perguntas em aberto:** numeradas; quando decididas, riscadas, com a data e onde ficou registrado. Conflitos entre fontes entram aqui.

**Seções só do PRD geral:**

- **Visão:** uma frase sobre o que o produto muda na vida de quem usa, sem citar tecnologia.
- **Módulos:** tabela com módulo, problema em uma linha, prefixo de ID, link para o PRD do módulo (ou "ainda não existe"), status e fase.
- **Requisitos funcionais por módulo:** só ID e uma linha, com o link para o detalhe. Requisitos transversais (identidade, notificações, permissões) podem ter prefixo próprio e ficar detalhados no geral se nenhum módulo for dono deles.
- **Requisitos não funcionais comuns:** valem para todos os módulos; os módulos citam esses IDs.
- **Plataformas:** onde o produto roda e o que fica de fora.
- **Roadmap:** ordem dos módulos e fases, com a condição para avançar, não com datas inventadas.

## 5. Templates

Há um template para cada tipo. Copie o que foi pedido para o lugar onde o projeto guarda PRDs, troque os textos entre `<>` e apague as notas em itálico.

### 5.1 Template do PRD geral

````markdown
# PRD: <Produto>

<DD/MM/AAAA> · <Status>, versão 0.1

<Uma ou duas frases: o que é o produto e o que este documento cobre. Os detalhes de cada módulo ficam nos PRDs de módulo; as decisões de tecnologia ficam nos design docs e nos ADRs.>

**Status:** <problema não validado | proposta em revisão | aprovado | substituído> (<issue ou tarefa>).
**Para quem e que decisão apoia:** <leitor e decisão>.

| Versão | Data | O que mudou |
| --- | --- | --- |
| 0.1 | <DD/MM/AAAA> | Proposta inicial, a partir de <fontes> |

## 1. Resumo

- **Visão:** <o que o produto muda para quem usa>
- **Problema:** <uma frase, sem solução>
- **Para quem:** <usuários>
- **Módulos:** <lista curta, na ordem do roadmap>
- **Como saberemos:** <a métrica principal do produto>

## 2. Problema e contexto

<O problema amplo, quem sofre, como resolvem hoje e o custo de não fazer nada.>

### Evidência

| Fonte | O que foi dito ou observado | Tipo |
| --- | --- | --- |
| <fonte> | <citação curta ou número> | <Fato \| Estimativa \| Opinião> |

## 3. Objetivos e não objetivos

**Objetivos do produto**

1. <resultado observável>

**Não objetivos**

- <o que o produto não vai perseguir>

## 4. Métricas

| Métrica | Módulo | Meta | Como medir | Linha de base |
| --- | --- | --- | --- | --- |
| <métrica principal do módulo> | <módulo, com link para as métricas no PRD dele> | <meta> | <como medir> | <valor hoje, ou como e quando medir> |

## 5. Usuários e papéis

| Papel | Quem é | O que pode no produto |
| --- | --- | --- |
| <papel> | <descrição> | <permissões gerais; cada PRD de módulo detalha as suas> |

## 6. Módulos

| Módulo | Problema em uma linha | Prefixo de ID | PRD do módulo | Status | Fase |
| --- | --- | --- | --- | --- | --- |
| <módulo> | <problema> | `RF-<X>` / `RNF-<X>` | <link ou "ainda não existe"> | <status> | <fase> |

## 7. Requisitos funcionais por módulo

Só o ID e uma linha. O texto completo e os critérios de aceite ficam no PRD de cada módulo.

### <Módulo>

- **RF-<X>-01** <uma linha> (<fase>)

### <Requisitos transversais, se houver>

| ID | Requisito | Critério de aceite |
| --- | --- | --- |
| RF-<T>-01 | <requisito sem módulo dono> | Dado <contexto>, quando <ação>, então <resultado> |

## 8. Requisitos não funcionais comuns

Sem tecnologia. Valem para todos os módulos; os PRDs de módulo citam estes IDs.

| ID | Requisito | Meta |
| --- | --- | --- |
| RNF-P-01 | <qualidade> | <número ou condição verificável> |

## 9. Dados e privacidade

| Dado | Quem vê | Retenção e exclusão |
| --- | --- | --- |
| <dado> | <papéis> | <regra> |

## 10. Integrações e dependências

| Depende de | Para quê | Módulos | Se falhar |
| --- | --- | --- | --- |
| <sistema externo> | <uso> | <módulos> | <comportamento esperado> |

## 11. Plataformas

<Onde o produto roda e o que fica de fora.>

## 12. Fora de escopo

- <o que alguém poderia esperar e não vem, e por quê>

## 13. Riscos e premissas

| Risco | Premissa | Como testar | Se for falsa |
| --- | --- | --- | --- |
| <Valor \| Usabilidade \| Viabilidade técnica \| Viabilidade de negócio> | <premissa> | <como testar> | <o que muda> |

## 14. Roadmap

| Ordem | Módulo e fase | Entra quando |
| --- | --- | --- |
| 1 | <módulo, MVP> | <condição> |

## 15. Perguntas em aberto

1. <pergunta>
````

### 5.2 Template do PRD de módulo

````markdown
# PRD: <Módulo>

<DD/MM/AAAA> · <Status>, versão 0.1

<Uma ou duas frases. "O [PRD geral](<link>) continua valendo para tudo o que é comum (papéis, privacidade, requisitos não funcionais comuns); este documento detalha só <módulo>. As decisões de tecnologia ficam no design doc e nos ADRs.">

**Status:** <problema não validado | proposta em revisão | aprovado | substituído> (<issue ou tarefa>).
**Para quem e que decisão apoia:** <leitor e decisão>.

| Versão | Data | O que mudou |
| --- | --- | --- |
| 0.1 | <DD/MM/AAAA> | Proposta inicial, a partir do PRD geral <versão> e de <fontes> |

## 1. Resumo

- **Problema:** <uma frase, sem solução>
- **Para quem:** <quem sofre>
- **Aposta:** <a solução em uma frase>
- **Como saberemos:** <a métrica principal e a meta>

## 2. Problema

<Quem, em que situação, tenta conseguir o quê, o que atrapalha e quanto isso custa hoje. Nenhuma tela, app ou tecnologia nesta frase.>

**Quem sofre:** <papéis ou segmentos, e com que frequência>.

**Como resolvem hoje:** <a alternativa atual; ela é a concorrente e a linha de base>.

**Custo de não fazer nada:** <tempo, dinheiro, erro, risco>.

### Evidência

| Fonte | O que foi dito ou observado | Tipo |
| --- | --- | --- |
| <entrevista, dado, log> | <citação curta ou número> | <Fato \| Estimativa \| Opinião> |

**Ainda falta saber:** <perguntas para a próxima conversa ou medição>.

## 3. Objetivos e não objetivos

**Objetivos**

1. <resultado observável, não entrega>

**Não objetivos**

- <o que fica de fora de propósito, e onde fica, se fica>

## 4. Métricas

| Métrica | Meta | Como medir | Linha de base |
| --- | --- | --- | --- |
| <métrica principal> | <meta> | <evento, conta ou fonte> | <valor hoje, ou como e quando medir> |
| <métrica de proteção> | <não piorar> | <como medir> | <valor hoje> |

**Critério de parada:** <se, depois de <prazo>, <condição>, o trabalho volta para discovery antes da próxima fase>.

## 5. Usuários e permissões

| Papel | O que pode | O que não pode |
| --- | --- | --- |
| <papel> | <ações> | <ações e dados bloqueados, inclusive pela API> |

### Cenários

- Quando <situação>, quero <motivação>, para <resultado>.

### Linguagem do módulo

<Os termos do módulo usados na interface, no código e nas issues; aponte para o glossário do projeto, se existir.>

## 6. Escopo por fase

**Apetite:** <quanto tempo ou esforço este problema merece>.

| Fase | Requisitos | Entra quando |
| --- | --- | --- |
| MVP | <IDs> | <condição> |
| Fase 2 | <IDs> | <condição, por exemplo "critério de parada não disparou"> |

## 7. Requisitos funcionais

### MVP

| ID | Requisito | Prioridade |
| --- | --- | --- |
| RF-<X>-01 | <a pessoa consegue …> | <Deve \| Deveria \| Poderia> |

**Critérios de aceite de RF-<X>-01**

- Dado <contexto>, quando <ação>, então <resultado observável>.
- Dado <caso de borda>, quando <ação>, então <resultado>.

### Fase 2

| ID | Requisito | Prioridade |
| --- | --- | --- |
| RF-<X>-0N | <requisito> | <prioridade> |

_Critérios de aceite detalhados quando a fase for confirmada._

## 8. Requisitos não funcionais

Sem tecnologia: o como fica no design doc. Os comuns do PRD geral continuam valendo e não são repetidos aqui.

| ID | Requisito | Meta |
| --- | --- | --- |
| RNF-<X>-01 | <qualidade: desempenho, disponibilidade, privacidade, offline, acessibilidade> | <número ou condição verificável> (<RNF-P-NN que refina, se houver>) |

## 9. Dados e privacidade

| Dado | Quem vê | Retenção e exclusão |
| --- | --- | --- |
| <dado> | <papéis> | <regra> |

## 10. Dependências e integrações

| Depende de | Para quê | Se falhar |
| --- | --- | --- |
| <sistema ou módulo> | <uso> | <comportamento esperado> |

## 11. Fora de escopo

- <o que alguém poderia esperar e não vem, e por quê>

## 12. Riscos e premissas

| Risco | Premissa | Como testar | Se for falsa |
| --- | --- | --- | --- |
| <Valor \| Usabilidade \| Viabilidade técnica \| Viabilidade de negócio> | <premissa> | <entrevista, protótipo, spike, medição> | <o que muda> |

## 13. Perguntas em aberto

1. <pergunta>
````

## 6. Antes de entregar

- [ ] O problema está escrito sem solução e passou pelo portão da etapa 1, ou o status diz "problema não validado".
- [ ] Toda evidência está classificada; nenhuma decisão se apoia só em opinião.
- [ ] Toda métrica tem meta, forma de medir e linha de base (ou plano para medi-la), e existe critério de parada.
- [ ] Todo requisito do escopo atual tem ID e critério de aceite testável; nenhum ID foi reaproveitado.
- [ ] Nenhum requisito, funcional ou não, nomeia tecnologia.
- [ ] Coerente com o PRD geral, o modelo de domínio, os ADRs e os protótipos; o que não bate está nas perguntas em aberto.
- [ ] Propostas, estimativas e inferências estão marcadas; nada foi inventado.
- [ ] PRD de módulo: o PRD geral lista o módulo, o prefixo, o link e todos os IDs novos; a métrica principal do módulo bate com a do geral; nada contradiz o geral sem estar atualizado nos dois.
- [ ] PRD geral: todo módulo da tabela tem prefixo único e status; nenhum requisito detalhado aqui também está detalhado num PRD de módulo.
- [ ] O histórico de versões (dos dois PRDs, se os dois mudaram) e o índice de documentos do projeto foram atualizados.

Depois da revisão, as decisões tomadas atualizam o PRD e o histórico de versões. Quando o PRD for aprovado, o próximo passo é o design doc, que cita os requisitos pelos IDs.