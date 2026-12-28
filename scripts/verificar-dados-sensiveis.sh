#!/usr/bin/env bash
# Acha um Python 3 (python3, python ou o lançador py do Windows) e roda o hook.
# Sem Python 3, bloqueia (saída 2): sem conferir, nada é escrito nem commitado.
script="$(dirname "$0")/verificar_dados_sensiveis.py"
for p in python3 python py; do
  if command -v "$p" >/dev/null 2>&1 && "$p" -c "import sys; sys.exit(0 if sys.version_info >= (3, 6) else 1)" >/dev/null 2>&1; then
    exec "$p" "$script" "$@"
  fi
done
echo "Bloqueado: o hook de dados sensíveis do pipedev precisa de Python 3 (3.6 ou mais novo) e não achou nenhum. Instale o Python 3 e tente de novo." >&2
exit 2
