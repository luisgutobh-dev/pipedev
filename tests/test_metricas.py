"""Testes do cálculo de lead time e vazão, com issues fictícias."""

import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "scripts"))

from metricas_dos_cards import calcular, data, ler_card  # noqa: E402

REPO = "dono/projeto"


def etiqueta(nome, quando):
    return {"event": "labeled", "label": {"name": nome}, "created_at": quando}


def pr(numero, corpo, repo=REPO, mesclado="2027-01-06T12:00:00Z"):
    return {"event": "cross-referenced", "source": {"issue": {
        "number": numero, "body": corpo, "repository": {"full_name": repo}, "pull_request": {"merged_at": mesclado}}}}


def card(numero, eventos, fim=None, motivo="completed", etiquetas=()):
    issue = {"number": numero, "state": "closed" if fim else "open", "closed_at": fim,
             "state_reason": motivo if fim else None, "labels": [{"name": e} for e in etiquetas]}
    return ler_card(issue, eventos, REPO)


def completo(numero, pronto, inicio, revisao, fim, *extras):
    eventos = [etiqueta("pronto", pronto), etiqueta("em-andamento", inicio), etiqueta("em-revisao", revisao)]
    return card(numero, eventos + list(extras), fim)


class TesteMetricas(unittest.TestCase):
    def test_tempos_e_ritmo(self):
        cards = [
            completo(1, "2027-01-04T12:00:00Z", "2027-01-05T12:00:00Z", "2027-01-05T20:00:00Z", "2027-01-06T12:00:00Z"),
            completo(2, "2027-01-04T12:00:00Z", "2027-01-06T12:00:00Z", "2027-01-07T10:00:00Z", "2027-01-07T12:00:00Z"),
            completo(3, "2027-01-04T12:00:00Z", "2027-01-11T12:00:00Z", "2027-01-12T08:00:00Z", "2027-01-14T12:00:00Z"),
            card(4, [etiqueta("pronto", "2027-01-04T12:00:00Z")], etiquetas=["card", "pronto"]),
        ]
        m = calcular(cards, data("2027-01-19T12:00:00Z"))
        self.assertEqual((m["total"], m["feitos"], m["abertos"]["pronto"]), (4, 3, 1))
        self.assertEqual(m["leadTimeHoras"], {"mediana": 72.0, "cards": 3})
        self.assertEqual(m["execucaoHoras"]["mediana"], 24.0)
        self.assertEqual(m["revisaoHoras"]["mediana"], 16.0)
        self.assertEqual(m["ritmoPorSemana"], 1.5)
        self.assertEqual([s["feitos"] for s in m["porSemana"]], [2, 1, 0])
        self.assertEqual(m["semEtiqueta"], [])

    def test_semana_segue_o_fuso(self):
        # Segunda-feira 01h UTC ainda é domingo em Brasília.
        c = completo(1, "2027-01-08T12:00:00Z", "2027-01-08T13:00:00Z", "2027-01-08T14:00:00Z", "2027-01-11T01:00:00Z")
        m = calcular([c], data("2027-01-12T12:00:00Z"))
        self.assertEqual(m["porSemana"], [{"inicio": "2027-01-04", "feitos": 1}, {"inicio": "2027-01-11", "feitos": 0}])

    def test_volta_de_estado_conta_a_primeira_vez(self):
        extra = etiqueta("em-andamento", "2027-01-06T10:00:00Z")
        c = completo(1, "2027-01-04T12:00:00Z", "2027-01-05T12:00:00Z", "2027-01-05T20:00:00Z", "2027-01-06T12:00:00Z", extra)
        self.assertEqual(calcular([c], data("2027-01-07T12:00:00Z"))["execucaoHoras"]["mediana"], 24.0)

    def test_cancelado_nao_conta(self):
        c = card(1, [etiqueta("pronto", "2027-01-04T12:00:00Z")], "2027-01-05T12:00:00Z", "not_planned")
        m = calcular([c], data("2027-01-07T12:00:00Z"))
        self.assertEqual((m["total"], m["feitos"], m["ritmoPorSemana"], m["porSemana"]), (0, 0, None, []))

    def test_minutos_somam_os_prs_do_card(self):
        def fechado(*prs):
            return card(12, list(prs), "2027-01-06T12:00:00Z")
        self.assertEqual(fechado(pr(20, "Refs #12\nMinutos do mantenedor: 40"),
                                 pr(21, "Closes #12\r\n**Minutos do mantenedor:** 75")).get("minutos"), 115)
        self.assertIsNone(fechado(pr(20, "Closes #12\nMinutos do mantenedor: \n\n30 linhas")).get("minutos"))
        self.assertIsNone(fechado(pr(20, "Closes #123\nMinutos do mantenedor: 40")).get("minutos"))
        self.assertIsNone(fechado(pr(20, "Closes #12\nMinutos do mantenedor: 40", mesclado=None)).get("minutos"))
        self.assertIsNone(fechado(pr(20, "Closes #12\nMinutos do mantenedor: 40", repo="outro/projeto")).get("minutos"))

    def test_sem_etiqueta_aparece_na_lista(self):
        m = calcular([card(7, [], "2027-01-06T12:00:00Z")], data("2027-01-07T12:00:00Z"))
        self.assertEqual((m["semEtiqueta"], m["leadTimeHoras"]), ([7], {"mediana": None, "cards": 0}))


if __name__ == "__main__":
    unittest.main()
