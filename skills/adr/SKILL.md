---
name: "adr"
description: "Escreve, revisa ou substitui um ADR (registro de decisão de arquitetura), com template embutido no formato Nygard e alternativas. Use quando pedirem ADR, registrar uma decisão técnica ou escolher uma tecnologia."
---

# ADR: registro de decisão de arquitetura

Um ADR registra **uma** decisão de arquitetura significativa: o contexto que obrigou a decidir, as alternativas que existiam, o que foi escolhido e o que muda por causa disso. Ele é escrito para quem chegar depois e perguntar "por que é assim?".

Escreva no idioma do projeto e siga a terminologia que ele já usa.

## De onde vem a estrutura

O esqueleto é o formato de Michael Nygard (título, status, contexto, decisão, consequências). Dele saiu o MADR, que acrescenta as alternativas consideradas com prós e contras; este template pega essa seção do MADR, porque sem ela o ADR não mostra que houve escolha.

Se o projeto já tiver um ADR 0001 que define o formato, ou ADRs anteriores com outra estrutura, eles valem mais que este. Use este só para o que faltar.

## 1. Quando escrever um ADR

- Escolha de tecnologia, serviço ou fornecedor (banco, fila, hospedagem, framework, provedor).
- Padrão de arquitetura ou de integração (hexagonal, outbox, extração de serviço, contrato entre contextos).
- Qualquer decisão difícil de desfazer, que custe caro mudar, ou que alguém vá questionar depois.
- Requisito não funcional não nomeia tecnologia. Quando um requisito pede uma tecnologia, a escolha vira ADR com alternativas.
- Não vira ADR: detalhe de implementação que se troca num PR, preferência de estilo já coberta por lint, decisão de produto (essa vai no PRD).

## 2. Antes de escrever

1. Leia os ADRs existentes: a numeração, o formato e quais ainda estão aceitos. Confira se a decisão já foi tomada ou se este ADR substitui outro.
2. Leia as fontes que restringem a decisão: PRD (requisitos e NFRs), design doc (a decisão pode já estar lá com alternativas e recomendação), modelo de domínio, restrições registradas (custo, infraestrutura, plataforma).
3. Separe o que é fato (requisito, limite, medição) do que é estimativa ou preferência. Marque estimativa como estimativa.
4. Siga o fluxo do projeto para documentos (issue, branch, PR). Se nada estiver definido, entregue por PR.

## 3. Regras

- Um ADR, uma decisão. Se o texto pede "e também", são dois ADRs.
- **Pelo menos duas alternativas reais**, com prós e contras honestos. "Não fazer nada" ou "a versão mais simples" conta como alternativa quando é viável.
- O contexto explica o problema e as forças em jogo sem já argumentar pela escolha.
- A decisão é afirmativa e curta ("Usar X para Y"), e depois detalha o necessário.
- Consequências trazem o bom **e** o ruim: o que fica mais fácil, o que fica mais difícil, o que passa a ser obrigatório, o risco aceito.
- Diga o que faria rever a decisão (gatilho de revisão).
- Cite requisitos e documentos pelos IDs e links; não copie o texto deles.
- **ADR aceito é imutável.** Só o status muda (e, nele, o link para quem substitui). Mudar a decisão é escrever um ADR novo que substitui o anterior, total ou parcialmente, e atualizar o status do antigo apontando para o novo.
- Correção que não muda a decisão (link quebrado, erro de digitação) pode ser feita, e o PR diz que é só isso.
- Seção que não se aplica fica com uma linha dizendo por quê, em vez de sumir.

## 4. Arquivo, número e status

- Pasta: a que o projeto usa (por exemplo `docs/adr/`). Nome `NNNN-titulo-curto-em-kebab-case.md`, número sequencial com quatro dígitos, nunca reaproveitado.
- Título: `# N. Decisão em poucas palavras`, na forma de frase ("Notificações recebe só comandos"), não de tema ("Notificações").
- Status possíveis: **Proposta** (em PR, ainda não aceita), **Aceita**, **Substituída por [ADR N](link)**, **Substituída em parte por [ADR N](link)** (diga qual parte), **Descontinuada** (deixou de valer sem substituto, com o motivo).
- O ADR entra como Proposta no PR e vira Aceita quando quem mantém o projeto aprova; se o projeto preferir, o merge do PR já é a aceitação e o status entra como Aceita.

## 5. Template

Copie para a pasta de ADRs, troque os textos entre `<>` e apague as notas em itálico.

````markdown
# <N>. <Decisão em poucas palavras>

Data: <DD/MM/AAAA>

## Status

<Proposta | Aceita | Substituída por [ADR N](NNNN-titulo.md) | Substituída em parte por [ADR N](NNNN-titulo.md): <qual parte> | Descontinuada: <motivo>>

## Contexto

<O problema que obriga a decidir agora. As forças em jogo: requisitos (com IDs), restrições (custo, prazo, plataforma, equipe), o que já foi decidido antes (com link). Fatos e estimativas marcados. Sem argumentar pela escolha ainda.>

## Alternativas consideradas

| Opção | Prós | Contras |
| --- | --- | --- |
| **<opção escolhida>** | <prós> | <contras> |
| <alternativa> | <prós> | <contras> |
| <alternativa> | <prós> | <contras> |

_Se uma alternativa foi descartada por um motivo eliminatório (custo, requisito não atendido), diga qual._

## Decisão

**<Frase afirmativa: usar X para Y.>**

<Detalhes necessários para aplicar a decisão: regras, limites, contrato, como fica a versão simplificada se houver. Tabelas quando ajudarem.>

## Consequências

- <o que fica mais fácil>
- <o que fica mais difícil ou mais caro>
- <o que passa a ser obrigatório (teste, alerta, documentação)>
- <risco aceito>

**Revisar quando:** <gatilho que faria reabrir a decisão>.
````

## 6. Substituir um ADR

1. Escreva o ADR novo com o contexto da mudança: o que aconteceu desde o anterior, e o que dele continua valendo.
2. No status do novo, nada especial; no contexto, link para o anterior.
3. No anterior, mude **só** o status: "Substituída por [ADR N](link)" ou "Substituída em parte por [ADR N](link): <qual parte>".
4. Atualize os documentos que citam a decisão antiga (PRD, design doc, modelo de domínio) no mesmo PR, ou abra uma tarefa para isso.

## 7. Revisar ADRs existentes

- Confira a forma (número, título, data, status) e a coerência com os ADRs que vieram depois: um ADR substituído precisa dizer por quem.
- Se um ADR aceito diverge do template (por exemplo, sem a seção de alternativas), **não reescreva**: aponte a divergência. O conteúdo só muda por um ADR novo, e a forma só muda se quem mantém o projeto pedir.

## 8. Antes de entregar

- [ ] Número seguinte, sem repetir; nome do arquivo e título batem.
- [ ] Pelo menos duas alternativas reais, com prós e contras.
- [ ] Consequências com o lado ruim e o gatilho de revisão.
- [ ] Todo link abre e todo ID citado existe.
- [ ] ADR substituído teve o status atualizado no mesmo PR.
- [ ] Documentos que citam a decisão estão coerentes, ou há tarefa para isso.
- [ ] O índice de documentos do projeto (README, se listar ADRs) aponta para o novo ADR.