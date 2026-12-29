---
name: "cards-para-agentes"
description: "Escreve cards de desenvolvimento que servem de prompt para agentes de IA: fatia vertical, INVEST, IDs de requisito, limite de camadas, Dado/Quando/Então e o que não fazer. Use ao pedirem cards, issues ou backlog."
---

# Cards para agentes de IA

Quando uma IA escreve o código, **o card vira o prompt**. Card vago gera código vago, e muito. Um bom card diz o contexto (de onde vem a regra), o limite (onde mexer e onde não mexer), o critério de aceite executável e o que **não** fazer. E ele é pequeno: digitar ficou barato, revisar não. O tamanho certo é um PR que quem mantém o projeto revisa com atenção em 20 a 30 minutos.

Escreva no idioma do projeto e siga a terminologia que ele já usa.

## De onde vem a estrutura

- **User story e INVEST** (Bill Wake): independente, negociável, valiosa, estimável, pequena e testável.
- **Critério de aceite em Dado/Quando/Então** (BDD, Dan North): exemplos concretos que viram teste.
- **Fatia vertical e walking skeleton:** cada card entrega algo de ponta a ponta, não uma camada.
- **Spike** (XP): card de investigação com prazo e pergunta fechada.
- **#NoEstimates:** sem pontos; cards quebrados até ficarem pequenos e parecidos.
- **Prática de agentes de código:** contexto explícito, limites de arquivo e de camada, teste antes, e regras de arquitetura automáticas (fitness functions) como cerca.

Se o projeto já tiver template de issue ou de card, ele vale mais que este. Use este só para o que faltar.

## 1. Antes de escrever

1. **Existe um plano aprovado?** Cards nascem de um pitch com apetite e escopos (skill `shaping`) ou, no mínimo, do plano de entrega do design doc. Sem apetite decidido, não gere o backlog do ciclo: diga isso e ofereça só o walking skeleton e os spikes.
2. Leia o PRD (requisitos e critérios de aceite), o design doc (componentes, portas, fluxos, testes), os ADRs, o modelo de domínio e o glossário. O card cita essas fontes; não as copia inteiras.
3. Leia as regras do repositório: CLAUDE.md ou AGENTS.md, convenções de teste, lint, regras de dependência entre camadas. O card não repete o que já está lá, mas aponta quando importa.
4. Confira a fundação: existe CI, suíte de testes, fitness functions? Se não, os primeiros cards são esses, antes de qualquer funcionalidade.

## 2. Regras

- **Um card, um comportamento observável**, de ponta a ponta. Card de camada ("criar tabela", "criar tela") é proibido, salvo fundação técnica que não tem como ser vertical (CI, esqueleto do repositório).
- **Primeiro card de cada caso de uso** passa por porta de entrada, caso de uso, domínio, porta de saída e um adaptador de cada lado, com o caso mais simples. Os seguintes acrescentam variações, regras e casos de borda.
- **Tamanho:** diff que se revisa em 20 a 30 minutos (como referência, até umas 300 a 400 linhas de código de produção, testes à parte). Se o critério de aceite tem mais de 5 cenários, ou o card mexe em mais de um agregado ou contexto, quebre.
- **Como quebrar:** por regra de negócio, por caso de borda, por variação de dado, por caminho feliz e caminho de erro, por papel de usuário, por operação (criar antes de editar). Nunca por camada.
- **INVEST na prática:**
  - *Independente:* pode entrar em qualquer ordem dentro do escopo, salvo dependência declarada no card.
  - *Negociável:* diz o quê e o limite; deixa o como interno para quem implementa.
  - *Valioso:* alguém consegue ver ou testar o resultado.
  - *Estimável:* se não dá para dizer o tamanho, falta informação; vira spike.
  - *Pequeno:* a regra de tamanho acima.
  - *Testável:* todo cenário vira teste automatizado.
- **Contexto rastreável:** IDs de requisito (`RF-<X>-NN`, `RNF-<X>-NN`), seção do design doc, ADRs e termos do glossário. Cole só o trecho que o agente precisa; o resto vai por link.
- **Limite explícito:** em que contexto, módulo, porta e adaptador mexer, e quais pastas ou camadas não tocar. Em hexagonal: o domínio não importa framework nem adaptador; o card diz qual porta criar ou usar.
- **Aceite executável:** cenários Dado/Quando/Então com dados concretos (valores, datas, papéis), incluindo pelo menos um caso de borda ou de erro. Evite "funciona corretamente", "rápido", "amigável".
- **Teste antes:** o card pede que os cenários virem testes que falham antes da implementação. Se a regra de arquitetura não tem fitness function ainda, o card que a introduz vem antes.
- **Testes além dos cenários:** siga a seção de testes do design doc. Card com rota nova ou alterada pede as linhas dela na matriz de autorização (cada papel, sem sessão, outro dono quando houver). Card que mexe no domínio de um módulo do núcleo pede o teste de mutação. Propriedades e acessibilidade entram só se o design doc diz sim, e só nos cards em que se aplicam. Se lá estiver "a decidir", ou se não houver a tabela, pergunte ao mantenedor antes de publicar os cards.
- **Ordem de desenvolvimento em hexagonal (Cockburn):** em projeto hexagonal, o card manda construir nesta ordem: (1) casos de uso testados pela porta de entrada com adaptadores de saída em memória; (2) adaptador de entrada e tela sobre esses adaptadores em memória; (3) adaptador real testado com banco de teste real; (4) produção. Cada porta de saída tem uma suíte de contrato que roda contra o adaptador em memória e contra o real, e o adaptador em memória nunca vai para produção. Card sem tela pula o passo 2; card só de adaptador começa no 3. O card diz em que passo cada PR fica e só termina no passo 4. Se o projeto tiver ADR sobre a ordem de desenvolvimento, ele vale mais que esta regra.
- **O que não fazer:** a lista mais importante para agentes. Inclua o que está fora do card (outros requisitos, fases futuras), dependências novas sem ADR, mudar contrato público ou esquema sem dizer, desligar ou pular teste, refatorar fora do limite, inventar regra que o PRD não tem.
- **Dúvida não se resolve no código:** o card manda o agente parar e perguntar (ou registrar em "perguntas" no PR) quando a regra for ambígua, em vez de escolher em silêncio.
- **Sem pontos.** Cards têm tamanho padrão. O que não cabe é quebrado. A previsão é por contagem.

## 3. Tipos de card

- **Fatia (padrão):** comportamento de ponta a ponta.
- **Walking skeleton:** primeira fatia de um módulo ou caso de uso; prova arquitetura e esteira.
- **Fundação:** CI, fitness functions, esqueleto do repositório, autenticação. Única exceção à regra vertical.
- **Spike:** pergunta fechada, prazo em horas, entrega uma resposta escrita (nota ou ADR com a skill `adr`), nunca código de produção. Código de prova é descartável e não é mesclado.
- **Bug:** como reproduzir em Dado/Quando/Então, o esperado e o observado; o teste que reproduz vem primeiro.

## 4. Passo a passo

1. Pegue um escopo do pitch (ou um item do plano de entrega).
2. Escreva primeiro o walking skeleton do escopo, se ainda não houver.
3. Liste os comportamentos restantes a partir dos critérios de aceite do PRD e dos fluxos do design doc. Um comportamento, um card.
4. Para cada card, preencha o template. Confira tamanho e INVEST; quebre o que passar.
5. Ordene: fundação, walking skeleton, depois por incerteza (o mais arriscado cedo). Declare dependências.
6. Conte os cards e compare com o apetite do pitch. Se não cabe, devolva o problema para o shaping em vez de espremer cards.
7. Publique no lugar que o projeto usa (issues, quadro, arquivo em `docs/planejamento/`). Cada card vira um PR. Em issues do GitHub, ponha as etiquetas `card` e, quando o card estiver pronto para o agente, `pronto` (crie as que faltarem: `card`, `pronto`, `em-andamento`, `em-revisao`). Não ponha `pronto` num card que ainda tem pergunta aberta: o lead time começa a contar ali.

## 5. Template de card

````markdown
## <Verbo + resultado observável, na linguagem do domínio>

**Tipo:** fatia | walking skeleton | fundação | spike | bug
**Escopo:** <nome do escopo no pitch> · **Depende de:** <card ou "nenhum">

### Por quê
<Uma ou duas frases: o valor para quem usa, com o ID do requisito.>

### Contexto
- Requisitos: <RF-X-NN, RNF-X-NN> (<link para o PRD>)
- Design doc: <seção e link>
- ADRs: <números>
- Termos do glossário: <termos que o código deve usar com esses nomes>
- <Trecho curto de regra ou fluxo que o agente precisa ter à mão>

### Limite
- Mexer em: <contexto/módulo>, porta <nome>, adaptador <nome>, caso de uso <nome>
- Não tocar: <pastas, camadas, outros contextos>
- Contratos: <API, evento ou esquema criado ou alterado, ou "nenhum">

### Critérios de aceite
```gherkin
Cenário: <caminho feliz>
  Dado <estado com dados concretos>
  Quando <ação>
  Então <resultado verificável>

Cenário: <caso de borda ou erro>
  Dado <...>
  Quando <...>
  Então <...>
```

### Como validar
- Ordem (hexagonal): 1 casos de uso com adaptadores em memória → 2 tela sobre o mock → 3 adaptador real com banco de teste → 4 produção; passos que se aplicam: <...>
- Testes: <unidade do domínio, integração do adaptador, aceite do caso de uso>; escritos antes e falhando primeiro
- Além dos cenários (apague o que não se aplica): <autorização: rota e papéis; mutação: pasta do domínio; propriedades: regra; acessibilidade: tela>
- Fitness functions que precisam continuar passando: <regras de dependência entre camadas, por exemplo>
- Verificação manual, se houver: <passo curto>

### Não fazer
- Não implementar <requisito vizinho ou fase futura> (fica no card <...>)
- Não adicionar dependência nova sem ADR
- Não desligar, pular ou afrouxar teste existente
- Não refatorar fora do limite acima
- Se a regra estiver ambígua, parar e perguntar em vez de decidir

### Pronto quando
- [ ] Cenários acima automatizados e passando no CI
- [ ] Evidência no PR: comando de verificação rodado e o fim da saída (e captura de tela, se houver tela)
- [ ] Lacunas do `revisor-de-card` resolvidas ou respondidas no PR
- [ ] Fitness functions passando
- [ ] Se há rota nova ou alterada: matriz de autorização atualizada e passando
- [ ] Se mexe no domínio do núcleo: mutantes que sobreviveram têm teste ou justificativa no PR
- [ ] Em hexagonal: adaptador real testado com banco de teste e suíte de contrato passando contra ele e contra o em memória
- [ ] Diff revisável em 20 a 30 minutos
- [ ] Docs afetados atualizados (glossário, design doc), se for o caso
````

### Template de spike

````markdown
## Spike: <pergunta fechada>

**Prazo:** <horas> · **Escopo:** <...>

### Pergunta
<Uma pergunta com resposta sim/não ou escolha entre alternativas.>

### Por que importa
<O que muda no escopo ou no desenho conforme a resposta.>

### Como investigar
<Leitura, prova de conceito descartável, medição.>

### Entrega
Nota curta com a resposta e a evidência; ADR se for decisão de arquitetura. Código de prova não é mesclado.

### Não fazer
Não implementar a funcionalidade. Não passar do prazo: no fim do prazo, entregar o que se sabe e a dúvida que sobrou.
````

## 6. Antes de entregar

- [ ] Todo card é vertical (ou é fundação/spike declarado).
- [ ] Todo ID citado existe no PRD, no design doc ou nos ADRs.
- [ ] Cada card tem limite, aceite com dados concretos e pelo menos um caso de borda, e a lista "não fazer".
- [ ] Nenhum card passa do tamanho de um PR revisável em 20 a 30 minutos.
- [ ] Fundação e fitness functions vêm antes das fatias que dependem delas.
- [ ] A contagem cabe no apetite; se não, o problema voltou para o shaping.
- [ ] Nenhum card inventa regra; ambiguidades estão como pergunta, não como decisão.

Skills relacionadas: `shaping` (apetite e escopos, o passo anterior), `prd` (requisitos e aceite), `design-doc` (portas, fluxos, testes, plano de entrega), `adr` (resultado de spikes e dependências novas).