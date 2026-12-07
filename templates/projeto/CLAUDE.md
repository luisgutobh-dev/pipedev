@AGENTS.md

# <projeto>: o que é só do Claude

- As skills e os subagentes do processo vêm do plugin `processo`, habilitado em `.claude/settings.json`. Chame-os com o prefixo `processo:` (por exemplo, `/processo:conduzir-modulo <módulo>`).
- A lista de dados sensíveis do hook fica em `.claude/dados-sensiveis.local.txt`, fora do Git. Nunca mostre o conteúdo dela nem o copie para outro arquivo.
