#!/usr/bin/env python3
"""Lead time e vazão (throughput) dos cards de um projeto, a partir das issues do GitHub.

Uso: python3 scripts/metricas_dos_cards.py dono/repo   (precisa do gh autenticado; só lê)

Card é a issue com a etiqueta "card". O GitHub guarda a hora em que cada etiqueta de estado
foi posta (pronto, em-andamento, em-revisao), e o fechamento da issue marca a conclusão.
Os minutos do mantenedor saem da linha "Minutos do mantenedor: N" do PR mesclado.
Imprime um JSON com as medianas, porque com poucos cards um travado distorceria a média.
"""

import argparse
import json
import re
import statistics
import subprocess
import sys
from datetime import datetime, timedelta, timezone

ESTADOS = ("pronto", "em-andamento", "em-revisao")
MINUTOS = re.compile(r"^[^\w\n]*minutos do mantenedor[^\w\n]*(\d+)", re.IGNORECASE | re.MULTILINE)


def data(texto):
    return datetime.strptime(texto, "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=timezone.utc)


def gh(caminho):
    """Todas as páginas de uma lista da API."""
    itens, pagina = [], 1
    while True:
        junta = "&" if "?" in caminho else "?"
        url = "%s%sper_page=100&page=%d" % (caminho, junta, pagina)
        lote = json.loads(subprocess.run(["gh", "api", url], check=True, stdout=subprocess.PIPE).stdout)
        itens += lote
        if len(lote) < 100:
            return itens
        pagina += 1


def ler_card(issue, eventos, repo):
    """Resume uma issue: a primeira vez em cada estado, a conclusão e os minutos."""
    numero = issue["number"]
    card = {"numero": numero, "fim": None, "minutos": None, "cancelado": False}
    card.update({e: None for e in ESTADOS})
    ligado = re.compile(r"\b(?:close[sd]?|fix(?:e[sd])?|resolve[sd]?|refs?)\s*:?\s+#%d\b" % numero, re.IGNORECASE)
    minutos = {}
    for ev in eventos:
        if ev.get("event") == "labeled":
            nome = ev["label"]["name"]
            if nome in ESTADOS:
                quando = data(ev["created_at"])
                card[nome] = min(card[nome] or quando, quando)
        elif ev.get("event") == "cross-referenced":
            pr = (ev.get("source") or {}).get("issue") or {}
            mesmo_repo = (pr.get("repository") or {}).get("full_name", "").lower() == repo.lower()
            corpo = pr.get("body") or ""
            if mesmo_repo and (pr.get("pull_request") or {}).get("merged_at") and ligado.search(corpo):
                achado = MINUTOS.search(corpo)
                if achado:
                    minutos[pr["number"]] = int(achado.group(1))
    if minutos:
        card["minutos"] = sum(minutos.values())
    if issue["state"] == "closed":
        if issue.get("state_reason") in ("not_planned", "duplicate"):
            card["cancelado"] = True
        else:
            card["fim"] = data(issue["closed_at"])
    card["atual"] = [e["name"] for e in issue["labels"] if e["name"] in ESTADOS]
    return card


def mediana(valores):
    return {"mediana": round(statistics.median(valores), 1) if valores else None, "cards": len(valores)}


def calcular(cards, agora, fuso=-3):
    """As métricas, com a semana começando na segunda-feira do fuso do projeto."""
    cards = [c for c in cards if not c["cancelado"]]
    feitos = [c for c in cards if c["fim"]]
    abertos = [c for c in cards if not c["fim"]]

    def horas(estado):
        return [(c["fim"] - c[estado]).total_seconds() / 3600 for c in feitos if c[estado] and c[estado] <= c["fim"]]

    def segunda(quando):
        local = quando.astimezone(timezone(timedelta(hours=fuso))).date()
        return local - timedelta(days=local.weekday())

    por_semana = []
    inicios = [c["em-andamento"] or c["fim"] for c in cards if c["em-andamento"] or c["fim"]]
    if inicios:
        semana = segunda(min(inicios))
        while semana <= segunda(agora):
            por_semana.append({"inicio": semana.isoformat(), "feitos": sum(segunda(c["fim"]) == semana for c in feitos)})
            semana += timedelta(days=7)
    ritmo = None
    if feitos:
        semanas = (agora - min(inicios)).total_seconds() / (7 * 24 * 3600)
        ritmo = round(len(feitos) / max(semanas, 1), 1)
    return {
        "total": len(cards),
        "feitos": len(feitos),
        "abertos": {e: sum(e in c["atual"] for c in abertos) for e in ESTADOS},
        "leadTimeHoras": mediana(horas("pronto")),
        "execucaoHoras": mediana(horas("em-andamento")),
        "revisaoHoras": mediana(horas("em-revisao")),
        "minutosMantenedor": mediana([c["minutos"] for c in feitos if c["minutos"] is not None]),
        "ritmoPorSemana": ritmo,
        "porSemana": por_semana,
        "semEtiqueta": sorted(c["numero"] for c in feitos if not all(c[e] for e in ESTADOS)),
        "calculadoEm": agora.strftime("%Y-%m-%dT%H:%M:%SZ"),
    }


def main():
    ap = argparse.ArgumentParser(description="Lead time e vazão dos cards de um projeto.")
    ap.add_argument("repo", help="dono/repo")
    ap.add_argument("--fuso", type=int, default=-3, help="horas em relação ao UTC (padrão: -3, Brasília)")
    args = ap.parse_args()
    if not re.fullmatch(r"[\w.-]+/[\w.-]+", args.repo):
        ap.error("use dono/repo")
    try:
        issues = [i for i in gh("repos/%s/issues?state=all&labels=card" % args.repo) if "pull_request" not in i]
        cards = [ler_card(i, gh("repos/%s/issues/%d/timeline" % (args.repo, i["number"])), args.repo) for i in issues]
    except (OSError, subprocess.CalledProcessError) as erro:
        sys.exit("Não consegui ler o GitHub: %s" % erro)
    print(json.dumps(calcular(cards, datetime.now(timezone.utc), args.fuso), ensure_ascii=False))


if __name__ == "__main__":
    main()
