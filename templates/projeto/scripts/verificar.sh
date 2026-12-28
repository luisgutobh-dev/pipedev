#!/usr/bin/env bash
# Verificação do projeto num comando só.
#   scripts/verificar.sh          rápida: tipos, lint, fitness functions e testes sem container
#   scripts/verificar.sh --tudo   completa: a rápida mais integração, contrato e E2E (a mesma do CI)
#   scripts/verificar.sh --mutacao <arquivos>   só a mutação, nos arquivos de domínio do núcleo; é lenta: uma vez no fim do card e no CI agendado
# Preencha com os comandos do projeto. A rápida roda sempre que o Claude tenta encerrar: mantenha em segundos.
set -euo pipefail
cd "$(dirname "$0")/.."

# Apague as duas linhas abaixo depois de preencher.
echo "Preencha scripts/verificar.sh com os comandos do projeto." >&2
exit 1

if [ "${1:-}" = "--mutacao" ]; then
  shift
  # Troque as duas linhas abaixo por: exec <comando de mutação> "$@"
  echo "Mutação ainda não configurada." >&2
  exit 1
fi

# <comando de tipos>
# <comando de lint e fitness functions>
# <comando dos testes de domínio, de casos de uso e da matriz de autorização>

if [ "${1:-}" = "--tudo" ]; then
  : # <comandos de integração, contrato e E2E>
fi
