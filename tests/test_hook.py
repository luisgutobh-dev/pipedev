"""Testes do hook de dados sensíveis e da coerência de versões. CPF e cartão são fictícios."""

import json
import os
import re
import shutil
import subprocess
import tempfile
import unittest

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
HOOK = os.path.join(RAIZ, "scripts", "verificar-dados-sensiveis.sh")
CPF = "529.982.247-25"
CARTAO = "4111 1111 1111 1111"


class TesteHook(unittest.TestCase):
    def setUp(self):
        self.pasta = os.path.realpath(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, self.pasta)
        self.casa = os.path.join(self.pasta, "casa")
        self.repo = os.path.join(self.pasta, "repo")
        os.makedirs(self.casa)
        self.git("init", "-q", self.repo, onde=self.pasta)

    def git(self, *args, onde=None):
        identidade = ["-c", "user.name=Teste", "-c", "user.email=teste@example.com"]
        subprocess.run(["git"] + identidade + list(args), cwd=onde or self.repo, check=True, capture_output=True)

    def escrever(self, nome, texto):
        caminho = os.path.join(self.repo, nome)
        os.makedirs(os.path.dirname(caminho), exist_ok=True)
        with open(caminho, "w", encoding="utf-8") as f:
            f.write(texto)

    def rodar(self, entrada, args=(), **ambiente):
        env = dict(os.environ, HOME=self.casa, CLAUDE_PROJECT_DIR=self.repo, PYTHONDONTWRITEBYTECODE="1")
        env.pop("PIPEDEV_DADOS_SENSIVEIS", None)
        env.update(ambiente)
        return subprocess.run([shutil.which("bash"), HOOK] + list(args), input=entrada, env=env,
                              cwd=self.repo, capture_output=True, text=True)

    def write(self, texto, **ambiente):
        return self.rodar(json.dumps({"tool_name": "Write", "cwd": self.repo, "tool_input": {
            "file_path": os.path.join(self.repo, "a.md"), "content": texto}}), **ambiente)

    def bash(self, comando, cwd=None):
        return self.rodar(json.dumps({"tool_name": "Bash", "cwd": cwd or self.repo,
                                      "tool_input": {"command": comando}}))

    def test_texto_limpo_passa(self):
        self.assertEqual(self.write("Responsável A gastou R$ 10").returncode, 0)

    def test_cpf_e_cartao_bloqueiam_sem_mostrar_o_valor(self):
        for valor in (CPF, CARTAO):
            r = self.write("dado " + valor)
            self.assertEqual(r.returncode, 2)
            self.assertNotIn(valor, r.stderr)

    def test_cpf_invalido_passa(self):
        self.assertEqual(self.write("111.111.111-11 e 529.982.247-26").returncode, 0)

    def test_lista_do_projeto_e_variavel(self):
        self.escrever(".claude/dados-sensiveis.local.txt", "# nomes\nFulano Exemplo\n")
        self.assertEqual(self.write("oi, FULANO exemplo").returncode, 2)
        self.assertEqual(self.write("Sicrano", PIPEDEV_DADOS_SENSIVEIS="Sicrano").returncode, 2)

    def test_primeiro_commit_e_conferido(self):
        self.escrever("a.md", CPF)
        self.assertEqual(self.bash("git add . && git commit -m x").returncode, 2)
        self.git("add", ".")
        self.assertEqual(self.bash("git commit -m x").returncode, 2)
        self.assertEqual(self.bash("git commit -am x").returncode, 2)

    def test_commit_limpo_passa(self):
        self.escrever("a.md", "limpo")
        self.git("add", ".")
        self.assertEqual(self.bash("git commit -m x").returncode, 0)

    def test_commit_em_worktree_confere_o_worktree(self):
        self.escrever("a.md", "limpo")
        self.git("add", ".")
        self.git("commit", "-qm", "x")
        arvore = os.path.join(self.pasta, "arvore")
        self.git("worktree", "add", "-q", arvore)
        with open(os.path.join(arvore, "b.md"), "w", encoding="utf-8") as f:
            f.write(CPF)
        self.assertEqual(self.bash("git add . && git commit -m x", cwd=arvore).returncode, 2)

    def test_sem_python_bloqueia(self):
        so_dirname = os.path.join(self.pasta, "bin")
        os.makedirs(so_dirname)
        os.symlink(shutil.which("dirname"), os.path.join(so_dirname, "dirname"))
        r = self.write("limpo", PATH=so_dirname)
        self.assertEqual(r.returncode, 2)
        self.assertIn("Python 3", r.stderr)

    def test_entrada_invalida_bloqueia(self):
        self.assertEqual(self.rodar("isto não é json").returncode, 2)

    def test_commit_fora_de_repositorio_bloqueia(self):
        shutil.rmtree(os.path.join(self.repo, ".git"))
        self.assertEqual(self.bash("git commit -m x").returncode, 2)
        self.assertEqual(self.bash("ls").returncode, 0)

    def test_pre_commit(self):
        self.escrever("a.md", CPF)
        self.git("add", ".")
        self.assertEqual(self.rodar("", args=["--staged"]).returncode, 1)

    def test_hook_bloqueia_na_falha(self):
        with open(os.path.join(RAIZ, "hooks", "hooks.json"), encoding="utf-8") as f:
            grupos = json.load(f)["hooks"]["PreToolUse"]
        self.assertTrue(all(h.get("onFailure") == "block" for g in grupos for h in g["hooks"]))


class TesteVersao(unittest.TestCase):
    def ler(self, *partes):
        with open(os.path.join(RAIZ, *partes), encoding="utf-8") as f:
            return f.read()

    def test_versao_igual_nos_tres_lugares_e_changelog_em_ordem(self):
        plugin = json.loads(self.ler(".claude-plugin", "plugin.json"))["version"]
        processo = re.search(r"^Versão (\S+)", self.ler("processo", "processo.md"), re.M).group(1)
        changelog = re.findall(r"^## (\d+\.\d+\.\d+)", self.ler("CHANGELOG.md"), re.M)
        self.assertEqual([plugin, plugin], [processo, changelog[0]])
        self.assertEqual(changelog, sorted(changelog, key=lambda v: [int(n) for n in v.split(".")], reverse=True))


if __name__ == "__main__":
    unittest.main()
