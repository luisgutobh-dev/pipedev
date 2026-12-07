@AGENTS.md

# <projeto>: o que é só do Claude

- As skills e os subagentes do processo vêm do plugin `pipedev`, habilitado em `.claude/settings.json`. Chame-os com o prefixo `pipedev:` (por exemplo, `/pipedev:conduzir-modulo <módulo>`).
- A lista de dados sensíveis do hook fica em `.claude/dados-sensiveis.local.txt`, fora do Git. Nunca mostre o conteúdo dela nem o copie para outro arquivo.
