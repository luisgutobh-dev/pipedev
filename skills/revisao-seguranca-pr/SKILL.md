---
name: "revisao-seguranca-pr"
description: "Revisa a segurança de um pull request com o modelo de ameaças da OWASP (4 perguntas, STRIDE) e o OWASP Top 10:2025. Use ao pedirem revisão de segurança de PR, diff ou branch."
context: fork
model: opus
effort: medium
---

# Revisão de segurança de PR

Revisa um PR do ponto de vista de segurança, usando duas fontes da OWASP:
- Threat Modeling Cheat Sheet: https://cheatsheetseries.owasp.org/cheatsheets/Threat_Modeling_Cheat_Sheet.html
- OWASP Top 10:2025: https://owasp.org/Top10/2025/

A revisão faz um modelo de ameaças só da parte que o PR muda, e depois passa o diff pelo Top 10 como checklist. Fale no idioma do projeto.

## Antes de começar

1. Leia o diff inteiro e a descrição do PR (issue, card ou spec ligados a ele).
2. Procure o modelo de ameaças do projeto (por exemplo `docs/seguranca/`, `docs/modelo-de-ameacas.md`, o design doc ou os ADRs). Se existir, ele é a referência: papéis, fronteiras de confiança, dados sensíveis e riscos já aceitos. Se não existir, diga isso no resultado e siga só com o diff.
3. Leia as regras do projeto (CLAUDE.md, AGENTS.md, constitution). Regras de acesso e de sigilo escritas ali valem como requisito de segurança.

## Passo 1: o que este PR constrói?

Primeira pergunta do modelo de ameaças. Em poucas linhas, liste o que o diff acrescenta ou muda:
- **Entradas:** rotas, handlers, consumidores de fila, webhooks, uploads, formulários, chamadas a LLM.
- **Armazenamentos:** tabelas, coleções, cache, arquivos, filas.
- **Entidades externas:** APIs de terceiros, provedores de login, serviços de nuvem, modelos de IA.
- **Fronteiras de confiança cruzadas:** cliente para servidor, entre módulos ou serviços, para fora da rede, entre papéis de usuário.

Se o PR não cruza nenhuma fronteira nem toca dado sensível, diga isso e faça só o passo 3, de forma curta.

## Passo 2: o que pode dar errado? (STRIDE)

Aplique cada letra a cada elemento listado no passo 1, e só a eles:

| Letra | Ameaça | Pergunta no diff |
| --- | --- | --- |
| S | Falsificação de identidade | Alguém pode se passar por outro usuário ou serviço? Token, sessão, assinatura de webhook. |
| T | Adulteração | Dá para alterar dados em trânsito ou guardados sem autorização? Validação no servidor, integridade de mensagens. |
| R | Repúdio | A ação fica registrada com quem, quando e o quê? Dá para apagar o rastro? |
| I | Vazamento de informação | Algum dado sai para quem não devia, inclusive em logs, erros, respostas de API e prompts de LLM? |
| D | Negação de serviço | Há limite de tamanho, de taxa e de tempo? Um loop, uma fila ou uma chamada externa pode travar o sistema? |
| E | Elevação de privilégio | Um papel menor consegue fazer o que só um maior pode? A checagem de papel está no servidor e em toda rota nova? |

Priorize por probabilidade × impacto. Anote o esforço da correção.

## Passo 3: checklist do OWASP Top 10:2025

Passe o diff por cada categoria. Marque "não se aplica" quando o PR não toca o tema.

- **A01 Broken Access Control:** autorização por objeto e por papel em cada rota nova (IDOR), filtro por dono ou tenant nas consultas, SSRF em URLs vindas do usuário.
- **A02 Security Misconfiguration:** CORS, cabeçalhos, modo debug, permissões de bucket ou fila, variáveis de ambiente com valor padrão inseguro.
- **A03 Software Supply Chain Failures:** dependência nova ou atualizada (procedência, versão fixada, lockfile), actions de CI fixadas por SHA, scripts de install.
- **A04 Cryptographic Failures:** dado sensível sem criptografia, hash de senha fraco, segredo no código, aleatoriedade insegura para tokens.
- **A05 Injection:** SQL ou NoSQL montado com string, comando de shell, XSS em HTML gerado, template injection, prompt injection quando a entrada vai para um LLM.
- **A06 Insecure Design:** regra de negócio que só o cliente garante, falta de limite em fluxo sensível, decisão que contradiz o modelo de ameaças.
- **A07 Authentication Failures:** sessão sem expiração, token sem validação de assinatura, audiência ou validade, recuperação de conta fraca, falta de limite de tentativas.
- **A08 Software or Data Integrity Failures:** desserialização sem validação, webhook sem verificação de assinatura, evento ou mensagem aceito sem checar a origem.
- **A09 Security Logging & Alerting Failures:** ação sensível sem log, log com dado pessoal ou segredo, falha de autorização sem registro.
- **A10 Mishandling of Exceptional Conditions:** erro que libera acesso (fail open), exceção engolida, mensagem de erro com detalhes internos, transação deixada pela metade.

Se o PR chama um LLM ou um agente, também passe pelo OWASP Top 10 for LLM Applications: prompt injection, saída do modelo usada sem validação, dado sensível no prompt e ferramenta com permissão demais.

## Passo 4: o que fazer a respeito?

Para cada achado, escolha uma resposta:
- **Mitigar:** a mudança no código que reduz a chance (a preferida).
- **Eliminar:** tirar o recurso ou o caminho que cria a ameaça.
- **Transferir:** passar a responsabilidade a outro sistema ou parte, dizendo quem fica com o risco que sobra.
- **Aceitar:** só com motivo, e registrado no modelo de ameaças ou num ADR.

Toda mitigação diz que teste prova que ela funciona (por exemplo: "teste de integração: papel X recebe 403 em GET /recurso/{id} de outro dono").

## Passo 5: fizemos o suficiente?

- Diga se o PR muda o modelo de ameaças (fronteira nova, dado sensível novo, papel novo, integração nova) e o que deve ser acrescentado a ele. A atualização entra no mesmo PR ou num PR logo em seguida.
- Diga o que esta revisão não cobriu (por exemplo infraestrutura fora do repo, configuração do provedor).

## Formato do resultado

```
## Revisão de segurança

**Veredito:** bloqueia | ajustar antes do merge | ok com observações | ok
**Escopo:** o que o PR constrói, em 2 ou 3 linhas (passo 1)

### Achados
1. [Alta | Média | Baixa] Título curto. STRIDE: E. Top 10: A01.
   Onde: caminho/arquivo.ts:42
   Problema: o que acontece e quem consegue explorar.
   Resposta: mitigar. O que mudar.
   Teste que prova: ...

### Top 10:2025
A01 ✔ | A02 não se aplica | A03 ⚠ achado 2 | ...

### Modelo de ameaças
Muda? Sim ou não, e o que acrescentar.

### Fora do escopo desta revisão
...
```

## Regras

- Todo achado aponta arquivo e linha do diff. Sem evidência no código, vira pergunta, não achado.
- Severidade alta só quando dá para explicar quem explora e o que ganha.
- Não liste problema anterior ao PR, a menos que o PR o piore ou dependa dele. Nesse caso, marque como "já existia".
- Não repita o achado de estilo ou de bug comum que outra revisão já cobre. Foque em segurança.
- Nunca copie um segredo, token ou dado pessoal encontrado no diff para o comentário: diga onde está e que deve ser removido e trocado.
- Ao postar no GitHub, um comentário por achado na linha certa e um resumo no PR. Só aprove ou bloqueie o PR se quem pediu a revisão disse para fazer isso.
