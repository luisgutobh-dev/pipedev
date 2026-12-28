#!/usr/bin/env bash
# Verificação do projeto num comando só.
#   scripts/verificar.sh          rápida: tipos, lint, fitness functions e testes sem container
#   scripts/verificar.sh --tudo   completa: a rápida mais integração, contrato e E2E (a mesma do CI)
# Preencha com os comandos do projeto. A rápida roda sempre que o Claude tenta encerrar: mantenha em segundos.
set -euo pipefail
cd "$(dirname "$0")/.."

# Apague as duas linhas abaixo depois de preencher.
echo "Preencha scripts/verificar.sh com os comandos do projeto." >&2
exit 1
# <comando de tipos>
# <comando de lint e fitness functions>
# <comando dos testes de domínio e de casos de uso>

if [ "${1:-}" = "--tudo" ]; then
  : # <comandos de integração, contrato e E2E>
fi
