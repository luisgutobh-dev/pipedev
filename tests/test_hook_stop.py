"""Testes do hook Stop que os projetos copiam de templates/projeto/."""

import json
import os
import subprocess
import tempfile
import unittest
from pathlib import Path

MODELO = Path(__file__).parent.parent / "templates/projeto/settings.trecho-fundacao.json"


def encerrar_com(verificar: str) -> subprocess.CompletedProcess[str]:
    comando = json.loads(MODELO.read_text())["hooks"]["Stop"][0]["hooks"][0]["command"]
    with tempfile.TemporaryDirectory() as projeto:
        (Path(projeto) / "scripts").mkdir()
        (Path(projeto) / "scripts/verificar.sh").write_text(verificar)
        return subprocess.run(
            ["sh", "-c", comando],
            capture_output=True,
            text=True,
            env={**os.environ, "CLAUDE_PROJECT_DIR": projeto},
        )


class HookStop(unittest.TestCase):
    def test_falha_segura_e_mostra_a_saida(self):
        r = encerrar_com('echo "teste quebrado"; exit 1')
        self.assertEqual(r.returncode, 2)
        self.assertIn("teste quebrado", r.stderr)

    def test_falha_que_cita_arquivo_inexistente_tambem_segura(self):
        # Com a saída padrão vazia e "No such file" no erro, o Claude Code conclui
        # que o script do hook não existe e deixa o agente encerrar.
        r = encerrar_com('echo "ENOENT: No such file or directory"; exit 1')
        self.assertEqual(r.returncode, 2)
        self.assertNotEqual(r.stdout.strip(), "")

    def test_verificacao_passando_libera(self):
        self.assertEqual(encerrar_com("exit 0").returncode, 0)


if __name__ == "__main__":
    unittest.main()
