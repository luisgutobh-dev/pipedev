#!/usr/bin/env bash
# Acha um Python 3 (python3, python ou o lançador py do Windows) e roda o hook.
# Sem Python 3, avisa e deixa passar: o hook nunca trava o trabalho por falta dele.
script="$(dirname "$0")/verificar_dados_sensiveis.py"
for p in python3 python py; do
  if command -v "$p" >/dev/null 2>&1 && "$p" -c "import sys; sys.exit(0 if sys.version_info >= (3, 6) else 1)" >/dev/null 2>&1; then
    exec "$p" "$script" "$@"
  fi
done
echo "Aviso: o hook de dados sensíveis do pipedev precisa de Python 3 e não conferiu nada." >&2
exit 0
