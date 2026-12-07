---
name: "entrevistas-de-descoberta"
description: "Monta o roteiro, o registro e a síntese de entrevistas de descoberta de problema no formato do The Mom Test, antes do PRD. Use quando pedirem validar um problema, conversar com usuários ou preparar entrevistas."
---

# Entrevistas de descoberta

As entrevistas de descoberta testam se o problema existe, com que frequência e quanto custa hoje, **antes** de escrever o PRD. O documento tem três partes que crescem juntas: o roteiro (antes), o registro de cada conversa (durante e logo depois) e a síntese de uma página (o que alimenta o PRD).

Escreva no idioma do projeto e siga a terminologia que ele já usa.

## De onde vem a estrutura

As perguntas seguem *The Mom Test*, de Rob Fitzpatrick: falar da vida da pessoa, não da ideia; perguntar sobre fatos recentes e específicos, não sobre opiniões e futuro; ouvir mais do que falar. A síntese segue a ideia de um portão de validação do problema: cada hipótese sai como confirmada, enfraquecida ou sem evidência, e só o que tem evidência vira requisito.

Se o projeto já tiver um roteiro ou uma síntese anterior, eles valem mais que este. Use este só para o que faltar.

## 1. Antes de escrever

1. Liste as hipóteses de problema (uma por tema ou módulo) e o que precisa ser verdade para valer a pena construir.
2. Escolha quem ouvir: as pessoas que vivem o problema, uma conversa com cada, e uma conversa em grupo se as pessoas dividem o problema.
3. Confira o processo do projeto: em que passo as entrevistas entram e qual é o entregável (por exemplo, "N conversas + síntese").
4. Siga o fluxo do projeto para documentos (issue, branch, PR). Se nada estiver definido, entregue por PR.

## 2. Regras das perguntas

- Pergunte sobre **a última vez** que aconteceu ("conta a última vez que…"), nunca "você usaria…?" nem "seria útil…?".
- Pergunte o que a pessoa **já faz hoje** para resolver, e quanto isso custa (tempo, dinheiro, esquecimento, briga).
- Não apresente a solução nem o nome do produto antes do fim. Se a pessoa perguntar, diga que conta no final.
- Elogio ("que ideia boa") e promessa ("eu usaria") não são evidência. Fato, frequência e custo são.
- Peça um compromisso concreto no fim, se couber (testar um protótipo, guardar exemplos por uma semana).
- Uma pergunta por vez, aberta; aprofunde com "por quê?" e "e o que aconteceu depois?".

## 3. Privacidade

- Se o repositório for público ou compartilhado, nas anotações use papéis (por exemplo, "usuária 1", "cônjuge"), sem nomes, valores, lugares ou dados de saúde identificáveis.
- Registre o fato e a frequência, não o dado pessoal ("esqueceu 3 gastos no mês", não os gastos).

## 4. Template

Copie para o lugar onde o projeto guarda a descoberta (por exemplo `docs/discovery/<tema>.md`), troque os textos entre `<>` e apague as notas em itálico.

````markdown
# Entrevistas de descoberta: <tema ou produto>

<DD/MM/AAAA> · Formato do *The Mom Test* · <roteiro | em andamento | síntese pronta>

<Para que servem estas conversas, em que passo do processo entram e o que alimentam (com link para o PRD ou o processo).>

> <Aviso de privacidade, se o repositório for público.>

## Hipóteses

| # | Hipótese de problema | O que confirma | O que derruba |
| --- | --- | --- | --- |
| H1 | <hipótese> | <fato que confirmaria> | <fato que derrubaria> |

## Como conduzir

- <duração, lugar, quem conduz, quem anota>
- <regras do Mom Test que valem para todas as conversas>

## Conversa 1: <papel da pessoa>

### <Tema ou hipótese>

1. <pergunta sobre a última vez>
2. <pergunta sobre o que faz hoje e quanto custa>

## Conversa <N>: <todos juntos, se houver>

<perguntas para o que é dividido entre as pessoas>

## Registro

### Conversa 1: <papel>, <DD/MM/AAAA>

| Hipótese | O que a pessoa contou (fato, frequência, custo) | Sinal |
| --- | --- | --- |
| H1 | <fato> | <confirma, enfraquece, sem evidência> |

Citações curtas que valem lembrar (sem dado pessoal): <citação>.

Surpresas (problema que não estava nas hipóteses): <surpresa>.

## Riscos depois das conversas

| Tema | Risco (valor, uso, viabilidade) | Como reduzir |
| --- | --- | --- |
| <tema> | <risco> | <ação> |

## Síntese (1 página)

| Hipótese | Resultado | Evidência | O que entra no PRD |
| --- | --- | --- | --- |
| H1 | <confirmada, enfraquecida, sem evidência> | <conversas e fatos> | <requisito, métrica, ou nada> |

**Próximo passo:** <o que segue para o PRD, o que fica fora, o que precisa de mais conversa>.
````

## 5. Antes de entregar

- [ ] Nenhuma pergunta pede opinião sobre a ideia ou previsão de uso.
- [ ] Cada hipótese tem o que a confirmaria e o que a derrubaria.
- [ ] O registro separa fato de interpretação, e não tem dado pessoal identificável.
- [ ] A síntese cabe numa página e diz o que entra no PRD.
- [ ] O índice de documentos do projeto aponta para o documento.